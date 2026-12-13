"""Build-along outputs for learn-data-studio-with-phoebe, run locally in DuckDB on the SAME files learners upload.

Looker Studio (now Data Studio) runs in a browser with a Google account; we have none, so every number a build-along
page shows is computed here with the same field logic, and the page says "computed in DuckDB on the same CSV; your
Looker Studio scorecard should show the same value". UI steps are "as documented", citing the help page.
Blends are emulated the way the documentation describes them: each table is grouped and aggregated by its own
dimensions BEFORE the join (how-blends-work), then joined.
Run: python3 materials/buildalong/run_buildalong.py  -> materials/buildalong/outputs/b*.txt
"""
import os, sys, platform
import duckdb

H = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(H, "..", "data")
O = os.path.join(H, "outputs")
os.makedirs(O, exist_ok=True)
con = duckdb.connect()
con.execute(f"CREATE TABLE ev AS SELECT * FROM read_csv_auto('{D}/teaclub_events_mart.csv', header=true)")
con.execute(f"CREATE TABLE cost AS SELECT * FROM read_csv_auto('{D}/appsflyer_cost_sept.csv', header=true)")
con.execute(f"CREATE TABLE inst AS SELECT * FROM read_csv_auto('{D}/appsflyer_installs_sept.csv', header=true)")
con.execute(f"CREATE TABLE cust AS SELECT * FROM read_csv_auto('{D}/teaclub_customer.csv', header=true)")
STAMP = "Run %s with DuckDB %s, Python %s on the repo's materials/data files.\n" % (
    "2026-12-13", duckdb.__version__, platform.python_version())


def q(sql):
    return con.execute(sql).fetchall()


def tab(sql, head=None):
    rel = con.execute(sql)
    cols = [d[0] for d in rel.description]
    rows = rel.fetchall()
    w = [max(len(str(c)), *(len(str(r[i])) for r in rows)) if rows else len(str(c)) for i, c in enumerate(cols)]
    out = [" | ".join(str(c).ljust(w[i]) for i, c in enumerate(cols))]
    out += [" | ".join(str(r[i]).ljust(w[i]) for i in range(len(cols))) for r in rows]
    return (head + "\n" if head else "") + "\n".join(out) + "\n"


def write(name, text):
    open(os.path.join(O, name), "w").write(STAMP + "\n" + text)
    print("wrote", name)


# ---------- b1: first report: row counts and the first scorecards ----------
t = tab("SELECT COUNT(*) AS record_count, COUNT(DISTINCT user_pseudo_id) AS users, MIN(event_date) AS first_day, "
        "MAX(event_date) AS last_day FROM ev", "teaclub_events_mart.csv as a data source (Record Count, users):")
t += tab("SELECT COUNT(*) FILTER (WHERE event_name='first_open') AS installs_first_open, "
         "COUNT(*) FILTER (WHERE event_name='purchase') AS purchases, ROUND(SUM(value_gbp) FILTER (WHERE event_name='purchase'), 2) AS revenue_gbp "
         "FROM ev", "\nFirst scorecards (whole September):")
t += tab("SELECT COUNT(*) AS cost_rows, ROUND(SUM(cost), 2) AS cost_gbp FROM cost", "\nappsflyer_cost_sept.csv:")
t += tab("SELECT COUNT(*) AS install_rows, COUNT(*) FILTER (WHERE event_name='install') AS installs, "
         "COUNT(*) FILTER (WHERE event_name='reinstall') AS reinstalls FROM inst", "\nappsflyer_installs_sept.csv:")
write("b1_first_report.txt", t)

# ---------- b2: fields and calculated fields ----------
t = tab("""SELECT CASE WHEN country = 'GB' THEN 'UK' WHEN country = 'JP' THEN 'Japan' ELSE 'Other' END AS market,
           COUNT(*) AS events, COUNT(*) FILTER (WHERE event_name='purchase') AS purchases,
           ROUND(SUM(value_gbp) FILTER (WHERE event_name='purchase'), 2) AS revenue_gbp
           FROM ev GROUP BY 1 ORDER BY 1""", "Calculated dimension Market = CASE WHEN country = \"GB\" THEN \"UK\" WHEN country = \"JP\" THEN \"Japan\" ELSE \"Other\" END:")
t += tab("""SELECT platform, COUNT(*) FILTER (WHERE event_name='purchase') AS purchases, ROUND(SUM(value_gbp) FILTER (WHERE event_name='purchase'), 2) AS revenue_gbp,
           ROUND(SUM(value_gbp) FILTER (WHERE event_name='purchase') / COUNT(*) FILTER (WHERE event_name='purchase'), 2) AS revenue_per_purchase
           FROM ev GROUP BY 1 ORDER BY 1""", "\nRevenue per purchase by platform = SUM(value_gbp) FILTER (WHERE event_name='purchase') / COUNT purchases:")
ros = q("SELECT ROUND(SUM(value_gbp) FILTER (WHERE event_name='purchase') / COUNT(*) FILTER (WHERE event_name='purchase'), 2) FROM ev")[0][0]
sor = q("""SELECT ROUND(AVG(r), 2), ROUND(SUM(r), 2) FROM (SELECT SUM(value_gbp) FILTER (WHERE event_name='purchase') / COUNT(*) FILTER (WHERE event_name='purchase') AS r
           FROM ev GROUP BY platform)""")[0]
t += "\nRatio of sums (all platforms) = %s GBP per purchase. Average of the three platform ratios = %s; their SUM (what a summary row of a row-level ratio shows) = %s.\n" % (ros, sor[0], sor[1])
t += tab("""SELECT event_name, COUNT(value_gbp) AS rows_with_value, ROUND(SUM(value_gbp), 2) AS sum_value_gbp FROM ev
           WHERE value_gbp IS NOT NULL GROUP BY 1 ORDER BY 1""", "\nTrap: SUM(value_gbp) with no purchase filter adds cart and checkout values too:")
t += tab("""SELECT ROUND(SUM(value_gbp), 2) AS sum_all_rows, ROUND(SUM(value_gbp) FILTER (WHERE event_name='purchase'), 2) AS purchase_revenue FROM ev""")
t += tab("""SELECT COUNT(*) FILTER (WHERE event_name='purchase') AS purchases, COUNT(value_gbp) FILTER (WHERE event_name='purchase') AS purchases_with_value,
           COUNT(*) FILTER (WHERE event_name='purchase' AND value_gbp IS NULL) AS purchases_value_null FROM ev""", "\nNULL is not zero: purchases with no value:")
t += tab("""SELECT COUNT(*) FILTER (WHERE value_gbp IS NULL) AS rows_value_null, COUNT(*) FILTER (WHERE value_gbp IS NOT NULL) AS rows_with_value
           FROM ev""", "\nNULL is not zero (value_gbp is empty on non-purchase rows):")
write("b2_fields.txt", t)

# ---------- b3: charts: daily active users and revenue by platform ----------
t = tab("""SELECT event_date, COUNT(DISTINCT user_pseudo_id) AS active_users FROM ev GROUP BY 1 ORDER BY 2 DESC LIMIT 3""",
        "Daily active users, top 3 days:")
t += tab("""SELECT ROUND(AVG(n), 1) AS avg_daily_active_users, MIN(n) AS min_day, MAX(n) AS max_day FROM
           (SELECT event_date, COUNT(DISTINCT user_pseudo_id) AS n FROM ev GROUP BY 1)""", "\nAcross the 30 days:")
dau_sum = q("SELECT SUM(n) FROM (SELECT event_date, COUNT(DISTINCT user_pseudo_id) n FROM ev GROUP BY 1)")[0][0]
mau = q("SELECT COUNT(DISTINCT user_pseudo_id) FROM ev")[0][0]
t += "\nSum of the 30 daily counts = %s; distinct users in September = %s (a scorecard of COUNT_DISTINCT over the month is NOT the sum of daily values).\n" % (dau_sum, mau)
t += tab("""SELECT platform, ROUND(SUM(value_gbp) FILTER (WHERE event_name='purchase'), 2) AS revenue_gbp, COUNT(*) FILTER (WHERE event_name='purchase') AS purchases
           FROM ev GROUP BY 1 ORDER BY 2 DESC""", "\nRevenue by platform (table):")
t += tab("""SELECT event_name, COUNT(*) AS events FROM ev GROUP BY 1 ORDER BY 2 DESC""", "\nEvents by name (bar, sorted):")
write("b3_charts.txt", t)

# ---------- b4: filters, controls, parameters ----------
t = tab("""SELECT platform, ROUND(SUM(value_gbp) FILTER (WHERE event_name='purchase'), 2) AS revenue_gbp FROM ev WHERE event_date BETWEEN DATE '2026-09-17' AND DATE '2026-09-30'
           GROUP BY 1 ORDER BY 1""", "Date range control set to 2026-09-17 .. 2026-09-30 (last 14 days of September):")
t += tab("""SELECT ROUND(SUM(value_gbp) FILTER (WHERE event_name='purchase'), 2) AS revenue_gbp_ios_japan FROM ev WHERE platform = 'IOS' AND country = 'JP'""",
         "\nDrop-down filters Platform = IOS and Country = JP (whole month):")
t += tab("""SELECT COUNT(*) AS days, COUNT(*) FILTER (WHERE rev >= 200) AS days_at_or_above_target FROM
           (SELECT event_date, SUM(value_gbp) FILTER (WHERE event_name='purchase') AS rev FROM ev GROUP BY 1)""",
         "\nParameter Daily target (Number, default 200) in a calculated field: IF(revenue >= Daily target, ...):")
t += tab("""SELECT event_date, ROUND(SUM(value_gbp) FILTER (WHERE event_name='purchase'), 2) AS revenue_gbp FROM ev GROUP BY 1 ORDER BY 2 DESC LIMIT 3""", "\nTop 3 revenue days:")
write("b4_filters.txt", t)

# ---------- b5: blending: pre-aggregate each side, then join (how-blends-work) ----------
t = "Blend = each table grouped and aggregated by its own dimensions first, then joined (how-blends-work).\n\n"
t += tab("""WITH c AS (SELECT media_source, SUM(cost) AS cost FROM cost GROUP BY 1),
                i AS (SELECT media_source, COUNT(*) AS installs FROM inst GROUP BY 1)
           SELECT c.media_source, ROUND(c.cost, 2) AS cost_gbp, i.installs, ROUND(c.cost / i.installs, 2) AS cost_per_install
           FROM c LEFT JOIN i ON c.media_source = i.media_source ORDER BY 1""",
         "Left table cost, right table installs, join on media_source (Left outer). Cost per install per source:")
r = q("""WITH c AS (SELECT media_source, SUM(cost) AS cost FROM cost GROUP BY 1),
              i AS (SELECT media_source, COUNT(*) AS installs FROM inst GROUP BY 1),
              j AS (SELECT c.media_source, c.cost, i.installs FROM c LEFT JOIN i USING (media_source))
         SELECT ROUND(SUM(cost) / SUM(installs), 2), ROUND(AVG(cost / installs), 2), SUM(installs) FROM j""")[0]
t += "\nPaid CPI as ratio of sums SUM(cost)/SUM(installs) = %s GBP; average of the four per-source CPIs = %s GBP; paid installs matched = %s.\n" % r
t += tab("""WITH c AS (SELECT media_source, campaign, SUM(cost) AS cost FROM cost GROUP BY 1, 2),
                i AS (SELECT media_source, COUNT(*) AS installs FROM inst GROUP BY 1)
           SELECT COUNT(*) AS blended_rows, SUM(i.installs) AS installs_after_join, ROUND(SUM(c.cost), 2) AS cost_after_join
           FROM c LEFT JOIN i ON c.media_source = i.media_source""",
         "\nFan-out trap: cost keeps campaign as a dimension, installs only media_source; join on media_source only:")
t += tab("""SELECT media_source, COUNT(DISTINCT campaign) AS campaigns FROM cost GROUP BY 1 ORDER BY 1""",
         "\nCampaigns per media source in cost (why installs repeat):")
t += tab("""SELECT COUNT(*) AS installs_true FROM inst WHERE media_source IN (SELECT DISTINCT media_source FROM cost)""",
         "\nTrue paid installs (sources that have cost):")
t += tab("""WITH c AS (SELECT media_source, SUM(cost) AS cost FROM cost GROUP BY 1),
                u AS (SELECT media_source, SUM(revenue_gbp_sept) AS revenue FROM cust GROUP BY 1)
           SELECT c.media_source, ROUND(c.cost, 2) AS cost_gbp, ROUND(u.revenue, 2) AS revenue_gbp, ROUND(u.revenue / c.cost, 2) AS roas
           FROM c LEFT JOIN u ON c.media_source = u.media_source ORDER BY 1""",
         "\nChart c8: cost blended with teaclub_mart.customer revenue on media_source (Left outer):")
t += tab("""WITH c AS (SELECT media_source, SUM(cost) AS cost FROM cost GROUP BY 1),
                u AS (SELECT media_source, SUM(revenue_gbp_sept) AS revenue FROM cust GROUP BY 1)
           SELECT COUNT(*) AS rows_full_outer, COUNT(*) FILTER (WHERE c.media_source IS NULL) AS revenue_only_sources
           FROM c FULL OUTER JOIN u ON c.media_source = u.media_source""",
         "\nSame blend as Full outer join (sources with revenue but no cost appear):")
write("b5_blend.txt", t)

# ---------- b6: custom query with date parameters, and extracts ----------
start, end = "20260917", "20260930"
t = "Custom query with @DS_START_DATE / @DS_END_DATE (passed as text, YYYYMMDD), emulated by substituting the strings:\n"
t += tab(f"""SELECT strftime(event_date, '%G-W%V') AS iso_week, COUNT(DISTINCT user_pseudo_id) AS active_users FROM ev
           WHERE event_date BETWEEN strptime('{start}', '%Y%m%d')::DATE AND strptime('{end}', '%Y%m%d')::DATE
           GROUP BY 1 ORDER BY 1""", f"Date range {start} .. {end}:")
t += tab("""WITH f AS (SELECT user_pseudo_id, MIN(event_date) AS d0 FROM ev WHERE event_name = 'first_open' GROUP BY 1)
           SELECT date_trunc('week', f.d0)::DATE AS cohort_week, (date_diff('day', date_trunc('week', f.d0), e.event_date) // 7) AS week_offset,
                  COUNT(DISTINCT e.user_pseudo_id) AS users
           FROM f JOIN ev e USING (user_pseudo_id) GROUP BY 1, 2 ORDER BY 1, 2 LIMIT 8""",
         "\nWeekly cohort custom query (first_open week x weeks since, Monday weeks), first 8 rows:")
n_user = q("SELECT COUNT(*) FROM (SELECT DISTINCT event_date, event_name, platform, country, traffic_source, user_pseudo_id FROM ev)")[0][0]
n_agg = q("SELECT COUNT(*) FROM (SELECT DISTINCT event_date, event_name, platform, country, traffic_source FROM ev)")[0][0]
t += "\nExtract sizes for September: a user-level extract (date, event, platform, country, source, user) needs %s rows; an aggregated one (no user) needs %s rows. Limit 750,000 rows.\n" % (n_user, n_agg)
write("b6_custom_query.txt", t)

# ---------- b7: filter by viewer email (row-level) ----------
con.execute("""CREATE TABLE access AS SELECT * FROM (VALUES
  ('marketing.lead@kettle.example', 'GB'), ('marketing.lead@kettle.example', 'JP'),
  ('jp.partner@kettle.example', 'JP'), ('finance.partner@kettle.example', 'GB')) t(viewer_email, country)""")
t = "Constructed access table (viewer_email, country); filter by viewer email keeps the rows whose email matches:\n"
t += tab("""SELECT a.viewer_email, COUNT(*) AS rows_visible, ROUND(SUM(e.value_gbp) FILTER (WHERE e.event_name='purchase'), 2) AS revenue_gbp_visible
           FROM access a JOIN ev e ON e.country = a.country GROUP BY 1 ORDER BY 1""")
t += "\nNote: Looker Studio needs the viewer to be signed in and to consent to sharing their email; addresses must match case.\n"
write("b7_email_filter.txt", t)
