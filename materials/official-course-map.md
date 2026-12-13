# Official course map: learn-data-studio-with-phoebe

"Looker Studio for Data & AI Teams". Bucket viz, difficulty 2, audience both, format interactive. Two tracks, 14
sessions x 45 min: Leader a1-a6 (no account needed, no build: judges sources, cost, credentials, AI and report
governance) and Builder b1-b8 (free Looker Studio with any Google account; data path (a) BigQuery sandbox with the Tea
Club tables, or (b) the SAME CSVs uploaded, or a Google Sheet; every build-along works on path (b); b8 is the bench).

**Fast-moving product. Re-verify the name, the Pro price, Gemini and Conversational Analytics tiers, and BigQuery
prices before delivery** (section 7). Everything below was read on 2026-12-13.

## 0. The rename (a correction to the brief; say it on every page)

The brief and the approved titles say "Looker Studio". On 2026-12-13 every official page says **Data Studio**:
welcome.txt "In April 2026, the Looker Studio product name returned to its original name: Data Studio." and
"The product URL is <https://datastudio.google.com/>." and "lookerstudio.google.com will automatically redirect to
the new domain." Release notes 2026-04-16 "We've rebranded Looker Studio as Data Studio." and "Gemini in Looker is now
Gemini in Data Studio." Blog (blog-renamed, 2026-04-11): "All existing reports, data sources, assets and users will
be transitioned to the new experience with no action on your part." Older names survive in IAM roles
(`roles/lookerstudio.proManager`), the BigQuery job label `requestor:looker_studio`, the alert sender
looker-studio-noreply@google.com, and the Terms link text.

**Page rule (fixed):** keep the approved course name and titles (Looker Studio is what learners search for). Every
page carries the one-line rename note in its intro ("Google renamed Looker Studio back to Data Studio in April 2026;
the app now lives at datastudio.google.com and the old address redirects. Same product, same reports."). Body text
then says "Looker Studio"; Pro is "Looker Studio Pro (now Data Studio Pro)" on first mention per page, "Pro" after.
UI steps quote menu labels as documented. Phoebe may want a slug or title rename: flagged in the lead report.

## 1. Evidence tiers (use these words on pages)

- **read at source**: the official page text, read 2026-12-13 through the docs' own markdown export
  (`https://docs.cloud.google.com/data-studio/<slug>.md.txt`); BigQuery pricing and the product page as HTML. Raw
  text: `materials/sources/<slug>.txt`; fetch log `materials/sources/_fetched.txt` (112 Data Studio pages + 6 others).
- **digest**: three digests hold the verified facts with verbatim quotes: `digest-connect-cost.md` (data sources,
  connectors, BigQuery connector, freshness, extracts, CSV, performance), `digest-fields-blend.md` (fields, function
  list, calculated fields, parameters, controls, cross-filtering, blending, chart limits, alerts),
  `digest-share-pro-ai.md` (credentials, sharing, email filter, scheduling, embedding, ownership, Pro, Gemini,
  Conversational Analytics, release notes). Page agents MUST grep the raw `.txt` before quoting; if a digest says
  NOT STATED, the page says "the documentation read does not say".
- **docs disagree**: section 3.2. The page teaches the disagreement and names both pages.
- **constructed**: Kettle & Co, the Tea Club app, every row, the report spec, people (as roles), emails.
- **computed**: build-along numbers from `materials/buildalong/run_buildalong.py` (DuckDB 1.5.3, Python 3.11.11) on
  the same CSV files learners upload. Pages say "computed in DuckDB on the same CSV; your scorecard should match".
- **modelled**: the bench's query-count and cache model and the growth curve (section 4), labelled on the widget.
- **as documented**: every Looker Studio UI step. No invented screenshots; UI drawn as schematic inline SVG.

## 2. The running case (constructed; every page that uses it says "constructed")

**Kettle & Co "Tea Club"**, FIXED in the official-course-map.md of learn-appsflyer, learn-firebase and learn-bigquery.
Reused, never contradicted:
- Kettle & Co: fictional direct-to-consumer tea brand (UK, entering Japan; GBP; Japan storefront JPY; constructed
  rate 1 GBP = 190 JPY; 1 USD = 0.80 GBP). People are ROLES, never names: the marketing lead, the data team of three
  analysts, the finance partner, the mobile developer, the backend developer.
- App "Kettle & Co: Tea Club" (Android `co.kettleandco.teaclub`, iOS `id1620000042`), UK launch 2026-08-01, Japan
  from 2026-08-15, time zone Europe/London. September 2026 canon.
- Google Cloud project **`kettle-teaclub-prod`**, datasets in the **`EU`** multi-region: `analytics_412000042`
  (Firebase export, `events_YYYYMMDD`, nested; 9,779 daily rows in September), `appsflyer_raw` (`installs` 891 rows =
  859 installs + 32 reinstalls; `cost` 180 rows), `kettle_ops` (`customers`, `orders`), `teaclub_mart`
  (**`events_flat` 9,122 rows**, `PARTITION BY event_date`, `CLUSTER BY event_name`; **`customer` 588 rows**).
- Mart event counts (September): session_start 4,313, brew_timer_started 1,075, add_to_cart 943, first_open 891,
  begin_checkout 563, sign_up 556, purchase 476, first_visit 150, reorder_tapped 91, trial_start 64.

**New here (fixed; do not vary): the Tea Club reporting estate**
- ONE headline report: **"Tea Club weekly growth"** in Looker Studio, owned by **the reporting analyst** (one of the
  data team's three analysts). Free Looker Studio, so the report is owned by that person, not by Kettle (a1, a6).
- **14 viewers by role:** leadership 3; marketing team 6 (incl. the marketing lead); finance 2 (incl. the finance
  partner); customer care 1; the mobile developer 1; the backend developer 1. About 10 open it on a normal day.
- **3 pages, 12 charts (4 a page):**
  - Overview: c1 Installs (scorecard), c2 Revenue GBP (scorecard), c3 Daily active users (time series),
    c4 Revenue by platform (table).
  - Acquisition: c5 Cost by media source (bar), c6 Installs by media source (bar), c7 Cost per install (BLENDED
    scorecard: AppsFlyer cost + AppsFlyer installs), c8 Revenue vs cost by media source (BLENDED table: AppsFlyer
    cost + teaclub_mart.customer revenue).
  - Retention: c9 Reorder taps (time series), c10 Weekly cohort (table from a CUSTOM QUERY with
    @DS_START_DATE / @DS_END_DATE), c11 Brew timer starts by country (bar), c12 Subscribers (scorecard).
- **Filters:** date range control (report default "last 28 days", our setting), Platform and Country drop-downs, a
  Media source drop-down on Acquisition. **Data freshness: 12 hours** (the BigQuery default, never changed).
- **Data sources:** reusable BigQuery data sources on `teaclub_mart.events_flat` (with "Use event_date as date range
  dimension"), `appsflyer_raw.cost`, `appsflyer_raw.installs`, `teaclub_mart.customer`, and the cohort custom query.
  **Owner's credentials** (the reporting analyst's), billing project `kettle-teaclub-prod`.
- **Blends:** c7 and c8 only (cost with installs; cost with customer revenue), both on media_source, left outer.
- Access table (b7, a4 only): `kettle_ops.report_access` (email, country), constructed; finance.partner@kettle.example GB, jp.partner@kettle.example JP, marketing.lead@kettle.example GB + JP.
- Two pre-aggregated mart tables appear only on the bench's rung 5 and in a6: `teaclub_mart.daily_growth` (date x
  event_name x platform x country x traffic_source; 66.13 rows a day in September) and `teaclub_mart.weekly_cohort`
  (78 rows), built by nightly scheduled queries.
- Builders' own copy: their Looker Studio report on path (a) their BigQuery sandbox project (pages show
  `teaclub-sandbox-<you>`, loading taught in learn-bigquery b1: link, do not re-teach) or path (b) uploaded CSVs:
  `materials/data/teaclub_events_mart.csv` (the 9,122 mart rows; generated by build_bench_data.py with the sibling's
  dedupe/debug rule), `appsflyer_cost_sept.csv`, `appsflyer_installs_sept.csv`, `teaclub_customer.csv`.
  On public pages link the files from the GitHub repo (raw URLs), never "materials/" wording on the landing page.

**Traps in the data (taught):** value_gbp is filled on add_to_cart (943 rows, 14,871.68), begin_checkout (563,
8,630.90) AND purchase (410 of 476 rows, 6,213.94): **Revenue = SUM(value_gbp) on purchase rows only = GBP 6,213.94**;
summing every row gives 29,716.52 (b2). 66 purchases carry no value (NULL is not zero). Firebase `traffic_source`
values ((direct), google-play, kettle_email, brew_buddy_web, teabox_qr) do NOT match AppsFlyer `media_source`, so the
revenue blend uses `teaclub_mart.customer.media_source` (b5). Facebook Ads has 3 campaigns in cost, others 1 (fan-out).

## 3. Free vs Pro vs needs BigQuery billing (per feature; quote on the page)

### 3.1 Verdicts

| Feature | Verdict | Source (slug) and key line |
|---|---|---|
| Looker Studio itself | FREE | welcome "is a **no-cost** tool"; product page "available at no charge for creators and report viewers" |
| Viewing a report | FREE, no Google account needed | what-you-need "A Google Account is **not required** to view reports." |
| Google connectors (BigQuery, Sheets, CSV) | FREE (connector); community connectors "may cost money" | about-data-sources |
| Connector count | "more than 1,400 data sources" (product page, marketing) | pro-pricing-page.clean.txt; docs give no count |
| BigQuery connector | NEEDS BIGQUERY BILLING project | connect-to-google-bigquery "you must provide a Google Cloud project that has an associated Google Cloud Billing account" |
| BigQuery sandbox as the source | DOCS DISAGREE / not stated | bq-sandbox (no card, 1 TiB/month) vs connect-to-google-bigquery (billing account). Path (b) avoids it |
| CSV file upload | FREE | upload-csv-files "Uploading data to Data Studio using file upload is free." Limits: 1000 datasets/user, 2GB/user, 100 uploads/dataset/day, 100MB/dataset; appended, never deduplicated |
| Google Sheets connector | FREE; one worksheet per data source; header a single row; default freshness 15 minutes | connect-to-google-sheets, manage-data-freshness |
| Data freshness | FREE; BigQuery every 1-50 minutes or 1-12 hours, **default 12 hours**; Sheets 15 min (default), 1, 4, 12 h | manage-data-freshness |
| Report auto refresh | PRO ONLY (5/10/15/30 min, 1/2/4/8/12 h, daily); "does not trigger a cache refresh" | manage-auto-refresh-for-a-report |
| Extract data | NOT STATED tier (no Pro banner); up to 750,000 rows (truncates) and 100 MB (fails); schedule options not stated | extract-data-for-faster-performance |
| Blending | NOT STATED tier (no Pro banner); up to 5 data sources; inner, left outer, right outer, full outer, cross + union (union added 2026-11-05); equality joins only; max 10 dimensions per join condition | how-blends-work, blending-tips-and-advanced-concepts, release-notes |
| Calculated fields (data source and chart-specific) | NOT STATED tier (no banner) | about-calculated-fields |
| Parameters | NOT STATED tier; Text, Number, Boolean only | parameters |
| Custom query + @DS_START_DATE / @DS_END_DATE / @DS_USER_EMAIL | FREE feature; BigQuery billing applies | use-parameters-in-a-custom-query (exact names; text values; enable in Parameters; uppercase) |
| Owner's / Viewer's credentials | FREE; Owner's is default where supported | data-credentials-article |
| Service account credentials | BigQuery only, Workspace/Cloud Identity orgs only, admin sets up | data-credentials-article |
| Filter by email | FREE for report viewing ("available for any kind of data source"); viewers must sign in and consent | filter-by-email-address |
| Filter by recipient email in scheduled delivery | PRO ONLY | schedule-automatic-report-delivery |
| Scheduled email delivery | FREE: 1 schedule per report, at most daily, 50 recipients, individual quota 200/day 800/month (Workspace 500/3000). PRO: 200 schedules, hourly, no quota, Send now, custom subject, Chat and Slack | schedule-automatic-report-delivery |
| Embedding | FREE; iframe; must use the embed link; private embeds need sign-in; watermark cannot be removed | embed-a-report |
| Report publishing (draft vs published) | NOT STATED tier (no banner) | report-publishing |
| Chart alerts | PRO ONLY; 50 recipients, in-org only | create-alerts-on-a-chart |
| Team workspaces, org-owned content | PRO ONLY; roles Viewer, Contributor, Content manager, Manager | about-team-workspaces, about-pro-content |
| Ownership transfer (free) | one-way, same domain, CSV sources cannot transfer; deleted user's free assets deleted after 20 days | transfer-ownership |
| Cloud Audit Logs | PRO ONLY | audit-logging |
| Measure report usage (GA4 ID) | NOT STATED tier (no banner) | measure-report-usage |
| Gemini in Data Studio (calculated fields "Help me write", Slides with chart summaries) | PRO ONLY, Preview, English only, not on Workspace-purchased Pro; may become paid after Preview | gemini-overview, enable-and-disable-gemini-in-data-studio, troubleshooting-gemini |
| Conversational Analytics (new) | FREE to all users, GA 2026-07-30; only with BigQuery data agents built in BigQuery; needs bigquery.jobs.create on a billing project | conversational-analytics-overview, -setup, release-notes |
| Conversational Analytics Code Interpreter | PRO ONLY + Gemini enabled | conversational-analytics-overview |
| Gemini / CA regions | NOT STATED (CA: "supports multi-region BigQuery data agents", 2026-06-01) | release-notes |
| Pro price | **"$9 per user per project per month"** (product page, read 2026-12-13); "varies depending on the length of the customer's subscription"; 30-day trial converts to paid; viewers need no licence; licences billed even if unused | pro-pricing-page.clean.txt, about-pro, pro-subscription-overview |
| Looker (LookML) | not taught; one seam line to learn-business-intelligence | |

### 3.2 Docs disagree (teach the disagreement; never resolve silently)
1. BigQuery sandbox (no billing) vs the connector page (billing account required).
2. Google Analytics freshness "can't be changed" vs a 1/4/12-hour option row (manage-data-freshness).
3. Who can edit a reusable data source's connection: credential owner (about-data-sources, share-reusable-data-sources) vs anyone with Can Edit (edit-the-data-source-connection).
4. Editors can change credentials (data-credentials-article, roles-and-permissions) vs cannot (editor-user-type).
5. Viewers can share with Can View (viewer-user-type) vs cannot (invite-others-to-your-reports).
6. Slides summaries need "fewer than three" vs "at least four rows" (add-slides-gemini): say four.
7. Conversational Analytics pages still say Preview vs release note GA 2026-07-30.
8. Auto-blend ratio rule (first chart = numerator) vs the ratio tutorial's click order.
9. Personal report links listed without tier (ways-to-share) vs under Pro (about-pro).
10. Report usage in GA4: measure-report-usage says GA4 shows report views, while its limits list says only the copy-report event is collected (taught in a6).
11. Filter by recipient email for Google Chat schedules: filter-by-email-address says it works, schedule-automatic-report-delivery says it does not (taught in b7).

### 3.3 Who pays for BigQuery queries
The documentation read does not tie billing to a credential type. What it says: queries run as jobs in the data
source's **billing project** ("BigQuery Job User ... Lets you run query jobs in the billing project"); under Owner's
credentials "Only the data source owner needs these roles", under Viewer's credentials "Every report viewer must have
these roles" (connect-to-google-bigquery); custom queries have a **Billing Project** setting. Viewer's credentials
also give "each viewer of the report their own data freshness settings" (manage-data-freshness): one cache per viewer.
Every Looker Studio query carries the job label **`requestor:looker_studio`** (bigquery-monitor), so the real bill is
in BigQuery's job history filtered on that label.

### 3.4 Prices (read 2026-12-13; re-verify before delivery)
BigQuery on-demand **$6.25 per TiB**, "The first 1 TiB per month is free", "rounded up to the nearest MB, with a
minimum 10 MB data processed per table referenced by the query, and with a minimum 10 MB data processed per query"
(bq-pricing, HTML, the page's default region; same values learn-bigquery read on 2026-12-12). Cached BigQuery results
are not charged (bq-cached-results). BI Engine: one line only, "a fast, high-concurrency, in-memory analysis service
built into BigQuery" with a paid capacity reservation (bigquery-performance, bq-bi-engine-intro).
Looker Studio Pro (now Data Studio Pro): "$9 per user per project per month" (product page).

## 4. The bench (b8) and the mini bill (a3)

Engine `assets/data-studio-bench.js` (data `assets/data-studio-bench-data.js`, generated by
`materials/build_bench_data.py` from `materials/bigquery-warehouse-stats.json`, a byte copy of learn-bigquery's
per-column logical-byte table; never retyped). Python twin `materials/bench_ref.py`; `compare-canon.py` checks 4,502
values (planted 0.1% fault exits 1); node runner `run-bench-node.js`. API `window.DATA_STUDIO_BENCH.setRung(id)`,
`.setLever(name, value)`, `.setBreak(name, on)`, `.setAnti(on)`, `.reset()`, `.canon()`; a3
`window.DATA_STUDIO_BILL.set(rungId)`. Element ids: `#ls-bench` (b8), `#ls-mini` (a3). Class prefix `ls-`.

- Rung ids: `raw` 1. Live custom query on the raw export (no date parameter, 1-minute freshness) / `part` 2. +
  date-range partition filter (events_flat partitioned, last 28 days) / `cache` 3. + data freshness cache /
  `extract` 4. + extract data source (daily refresh, 90-day window; charts send BigQuery nothing) / `mart` 5. +
  pre-aggregated mart table (extracts built from daily_growth and weekly_cohort, plus two nightly scheduled queries).
- Levers: viewers a day (5, **10**, 14, 50, 200), charts per page (2, **4**, 6, 8, 10), filter changes per page view
  (0, **1**, 2, 4, 8), data freshness (1min, 15min, 1h, 4h, **12h**), months of history (1, 6, 12, **18**).
- Anti-lever "The cache makes it free": two-number headline (queries served from cache vs filter-change queries
  that still reach BigQuery). Breaks: `custom_nodate`, `blend_live`, `drop_date`.
- Model (labelled on the widget): one query per data source read per chart; every filter change is a query not seen
  before (upper bound); default views fetched at most once per freshness window; rungs 1-2 at 1-minute freshness;
  one visit per viewer a day, two pages a visit (Overview + Acquisition or Retention); extra charts cost the page's
  average chart; 30-day months; growth as learn-bigquery (G = 1.5638, month 18 = 2,000 x September).
- Honesty rail (verbatim on the widget): "Queries per chart and cache behaviour are modelled from Looker Studio's
  documentation; tables are constructed for Kettle & Co and scaled up as shown. Real bytes billed are in BigQuery's
  job history."

## 5. Bench canon (full tables in `materials/canon.md`; pages quote ONLY these values, in these formats)

Defaults: 10 viewers a day, 4 charts a page, 1 filter change per page view, 12-hour freshness, 18 months.

| Rung | Queries to BigQuery a month | TiB a month | List price | After the free 1 TiB |
|---|---|---|---|---|
| 1. Live custom query on the raw export | 5,400 | 9.251 TiB | $57.82 | $51.57 |
| 2. + date-range partition filter | 5,400 | 1.872 TiB | $11.70 | $5.45 |
| 3. + data freshness cache | 3,540 | 1.277 TiB | $7.98 | $1.73 |
| 4. + extract data source | 150 | 0.128 TiB | $0.80 (events extract TRUNCATED: needs 36,354,955 rows, 750,000 kept) | $0.00 |
| 5. + pre-aggregated mart table | 210 | 0.060 TiB | $0.38 | $0.00 |

Rung 3 cache: 1,860 chart queries a month served from cache; 2,700 filter-change queries still go to BigQuery.
Breaks (list price, by rung raw / part / cache / extract / mart): custom_nodate $57.82 / $15.06 / $10.43 / $0.92 /
$0.51; blend_live $57.82 / $11.70 / $8.06 / $1.10 / $0.68; drop_date $57.82 / $34.17 / $23.26 / $0.80 / $0.38.
Lever highlights (list price, raw / part / cache / extract / mart): viewers 50: $289.08 / $58.51 / $34.50 / $0.80 /
$0.38; viewers 200: $1,156.32 / $234.03 / $133.92 / $0.80 / $0.38; filter changes 0: $24.35 / $5.07 / $1.35 / $0.80 /
$0.38; filter changes 8: $292.06 / $58.10 / $54.38 / $0.80 / $0.38; freshness 1 minute: rung 3 $11.70 (same as rung
2); months 12: $4.01 / $0.90 / $0.61 / $0.06 / $0.03. Per chart (default query, rung 1 / 2): Revenue scorecard 3.24
GiB / 393 MB; Weekly cohort 2.80 GiB / 866 MB. a3 mini (Revenue scorecard c2 alone): raw 3.24 GiB per query, 600
queries a month, 2.1941 TiB a month; part 393 MB, 600, 0.2749 TiB; cache 393 MB, 360, 0.1850 TiB; extract and mart 0
queries (the chart reads the extract).
**Rule: a page may quote a bench number only if it appears in canon.md (regenerate with print-canon.py).**

## 6. Build-along outputs (computed in DuckDB 1.5.3 on the same files; `materials/buildalong/outputs/`)

- b1: mart CSV 9,122 rows, 985 users, 2026-09-01 to 2026-09-30; installs (first_open) 891, purchases 476, revenue
  GBP 6,213.94; cost 180 rows GBP 2,278.85; installs file 891 rows (859 install + 32 reinstall).
- b2: Market CASE: Japan 2,882 events, 146 purchases, 2,131.94; UK 6,240, 330, 4,082.00. Revenue per purchase:
  ANDROID 201 / 3,045.29 / 15.15; IOS 200 / 2,074.04 / 10.37; WEB 75 / 1,094.61 / 14.59; ratio of sums 13.05;
  average of ratios 13.37; summary-row sum of ratios 40.12. Trap: SUM(value_gbp) all rows 29,716.52 vs purchase
  revenue 6,213.94; 66 purchases have NULL value; 7,206 rows NULL value_gbp.
- b3: daily active users avg 135.6, min 34, max 179 (2026-09-27); sum of daily counts 4,069 vs 985 distinct users;
  revenue by platform as b2; events by name as section 2.
- b4: date range 2026-09-17..30 revenue ANDROID 1,641.38, IOS 1,349.66, WEB 594.09; Platform IOS + Country JP
  451.04; parameter Daily target 200: 16 of 30 days at or above; top day 2026-09-23 339.63.
- b5: CPI by source (cost / installs): Apple Search Ads 361.42 / 78 / 4.63; Facebook Ads 1,393.51 / 288 / 4.84;
  brewreach_int 223.27 / 111 / 2.01; steepmedia_int 300.65 / 151 / 1.99; ratio of sums 3.63 vs average of CPIs
  3.37; 628 paid installs. Fan-out: cost by campaign joined to installs on media_source only: 6 rows, installs
  1,204 (true 628), cost unchanged 2,278.85 (Facebook Ads has 3 campaigns). c8 ROAS (customer revenue / cost):
  ASA 288.00 / 0.80; Facebook 1,108.97 / 0.80; brewreach 573.10 / 2.57; steepmedia 448.50 / 1.49. Full outer: 8
  rows, 4 revenue-only sources.
- b6: custom query 20260917..20260930 weekly active users 2026-W38 426, W39 650, W40 408; cohort first rows
  2026-08-31 week 0 187, 1 163, 2 108, 3 89, 4 30; 2026-09-07 week 0 203, 1 182, 2 135. Extract sizes September:
  user-level 8,874 rows, aggregated 1,984 rows (limit 750,000).
- b7: constructed access table: finance.partner (GB) 6,240 rows, 4,082.00; jp.partner (JP) 2,882 rows, 2,131.94;
  marketing.lead (GB+JP) 9,122 rows, 6,213.94.
- Shown "as documented", no output: every Looker Studio UI step, connector dialogs, share dialogs, schedule dialog,
  embed dialog, Gemini, Conversational Analytics, BigQuery job history. DuckDB differences to name: DuckDB
  `strptime(..., '%Y%m%d')` stands in for BigQuery `PARSE_DATE('%Y%m%d', @DS_START_DATE)`; DuckDB `date_trunc('week')`
  starts Monday (Looker Studio WEEK starts Sunday, ISOWEEK Monday, per datetimetrunc).

## 7. Re-verify before delivery
The product name and URL; Pro price ($9) and term-length variation; Gemini Preview status and any new fee;
Conversational Analytics tier and data agents; freshness options; extract limits; blend operators (union is new,
2026-11-05); scheduled delivery quotas; BigQuery $6.25/TiB and the 10 MB minimum.

## 8. Seams (teach only our side; one line and one absolute link each)

| Sibling | They own | We own |
|---|---|---|
| learn-dashboard-design-with-phoebe https://phoebefu6.github.io/learn-dashboard-design-with-phoebe/ | dashboard design principles | Looker Studio mechanics; link for principles |
| learn-business-intelligence-with-phoebe https://phoebefu6.github.io/learn-business-intelligence-with-phoebe/ | BI theory, metric charters, Looker and LookML | the free tool in depth |
| learn-bigquery-with-phoebe https://phoebefu6.github.io/learn-bigquery-with-phoebe/ | warehouse cost, partitioning, loading, BigQuery ML | how reports generate queries and what they cost |
| learn-analytics-engineering-with-phoebe https://phoebefu6.github.io/learn-analytics-engineering-with-phoebe/ | dbt, modelling the mart | consuming the mart |
| learn-dataviz-with-phoebe https://phoebefu6.github.io/learn-dataviz-with-phoebe/ and learn-information-design-with-phoebe https://phoebefu6.github.io/learn-information-design-with-phoebe/ | chart choice theory | chart configuration |
| learn-firebase-with-phoebe https://phoebefu6.github.io/learn-firebase-with-phoebe/ and learn-appsflyer-with-phoebe https://phoebefu6.github.io/learn-appsflyer-with-phoebe/ | meaning of their data | reporting it |
| GA4 sibling | none exists in the estate (grep 2026-12-13) | Looker Studio over GA4 at most one line |

## 9. Per-session coverage (outlines: `materials/outlines/<id>.md`)

Accent word in [brackets]. Difficulty: Leader a1-a2 🟢 Foundations, a3-a4 🟡 Intermediate, a5 🟠 Hands-on, a6 🔴
Capstone; Builder b1-b2 🟢, b3-b4 🟡, b5-b7 🟠, b8 🔴.

| id | file | title | covers |
|---|---|---|---|
| a1 | a1-reports-data-sources-and-owners.html | Reports, data sources and who [owns] them | free vs Pro vs Looker; rename; reports vs data sources (embedded vs reusable); connectors; ownership |
| a2 | a2-where-the-numbers-come-from.html | Where a dashboard's [numbers] come from | live vs extract vs upload, data freshness and the two caches, shared reusable sources, one source of truth |
| a3 | a3-what-a-dashboard-costs.html | What a dashboard [costs] | each chart is a BigQuery query; viewers x filters x freshness; job label; mini bill widget (#ls-mini) |
| a4 | a4-whose-credentials-whose-data.html | Whose credentials, whose [data] | owner's vs viewer's vs service account, filter by email, sharing risk, public links + embedded sources, Pro team workspaces |
| a5 | a5-ai-in-reports.html | AI in [reports] | Gemini in Data Studio (Pro, Preview), Conversational Analytics (all users, BigQuery agents), what a leader asks first |
| a6 | a6-running-reporting-well.html | Running reporting [well] | report catalogue, retiring reports, ownership hand-over, Tea Club reporting scorecard |
| b1 | b1-first-report-on-tea-club.html | First report on [Tea Club] | connect BigQuery or upload CSV, build the data source, first scorecards |
| b2 | b2-fields-and-calculated-fields.html | Fields and calculated [fields] | dimensions vs metrics, aggregation, CASE, field types, the value_gbp trap |
| b3 | b3-charts-that-answer-one-question.html | Charts that answer one [question] | scorecard, time series, table, bar mechanics; limits; design principles link |
| b4 | b4-filters-controls-and-parameters.html | Filters, controls and [parameters] | date range, drop-downs, cross-filtering, filter properties, parameters |
| b5 | b5-blending-without-wrong-numbers.html | Blending without wrong [numbers] | join operators, pre-aggregation, fan-out, ratio of sums, AppsFlyer cost + mart |
| b6 | b6-custom-queries-and-extracts.html | Custom queries and [extracts] | custom SQL with @DS_START_DATE / @DS_END_DATE, partitioned tables, extract limits |
| b7 | b7-sharing-scheduling-and-embedding.html | Sharing, scheduling and [embedding] | credential modes, share dialog, scheduled email, embed; Pro deltas |
| b8 | b8-the-dashboard-bill-bench.html | The dashboard bill [bench] | THE BENCH + capstone |

## 10. Not covered (say so where relevant)
Looker and LookML (seam: learn-business-intelligence); community connector development; Apps Script; Power BI /
Tableau beyond one line; BI Engine in depth; GA4 reporting beyond one line; data residency and CMEK beyond one line.
Official learning: Google Cloud Skills Boost Looker Studio content is NAMED, not read (not fetched); the help-centre
tutorials WERE read: tutorial-create-a-bigquery-data-source, tutorial-create-a-google-sheets-data-source,
tutorial-calculated-fields-intro, tutorial-create-a-ratio-field-based-on-filtered-metrics, quick-start-guide.

## 11. Citation appendix (all read 2026-12-13; raw text in materials/sources/<slug>.txt)
Data Studio help (https://docs.cloud.google.com/data-studio/<slug>): welcome, what-you-need, quick-start-guide,
about-data-sources, about-connectors-data-sources-and-credentials, available-connectors, connect-to-google-bigquery,
connect-to-bq-partitioned-tables, bigquery-performance, bigquery-monitor, bigquery-security-governance,
connect-to-google-sheets, upload-csv-files, manage-data-freshness, manage-auto-refresh-for-a-report,
extract-data-for-faster-performance, improve-performance, pause-report-updates, view-underlying-data,
use-parameters-in-a-custom-query, edit-the-data-source-connection, share-reusable-data-sources, embedded-data-sources,
about-calculated-fields, add-edit-and-troubleshoot-calculated-fields, function-list, case-searched, case-simple, if,
sum, count, countdistinct, avg, datetimetrunc, datediff, parsedate, todate, nullif, ifnull, coalesce, aggregation,
data-types, dimension, metric, parameters, about-controls, add-edit-controls, date-range-control,
drop-down-list-and-fixed-size-list-control, chart-cross-filtering, about-filter-properties, optional-metrics,
scorecard-reference, time-series-reference, table-reference, bar-chart-and-column-chart-reference, types-of-charts,
report-settings, set-report-date-ranges, what-does-the-unable-to-aggregate-ratio-metrics-error-mean, how-blends-work,
blending-tips-and-advanced-concepts, create-edit-and-manage-blends, use-blending-to-reaggregate-data,
blending-example-classes-students-and-grades, join-key, create-alerts-on-a-chart, data-credentials,
data-credentials-article, filter-by-email-address, ways-to-share-your-reports, invite-others-to-your-reports,
stop-sharing-your-reports-and-data-sources, schedule-automatic-report-delivery, embed-a-report, report-publishing,
about-pro, about-pro-content, about-team-workspaces, pro-subscription-overview, about-pro-roles-and-permissions,
roles-and-permissions, editor-user-type, viewer-user-type, transfer-ownership, complete-data-source-ownership-transfer,
measure-report-usage, audit-logging, data-residency, enterprise-administrator-feature-overview, gemini-overview,
enable-and-disable-gemini-in-data-studio, create-calculated-fields-gemini, conversational-analytics-overview,
conversational-analytics-setup, conversational-analytics-data, troubleshooting-gemini, add-slides-gemini,
release-notes, tutorial-create-a-bigquery-data-source, tutorial-create-a-google-sheets-data-source,
tutorial-calculated-fields-intro, tutorial-create-a-ratio-field-based-on-filtered-metrics.
Other: https://cloud.google.com/bigquery/pricing (bq-pricing); https://docs.cloud.google.com/bigquery/docs/sandbox
(bq-sandbox), /cached-results (bq-cached-results), /bi-engine-intro (bq-bi-engine-intro);
https://cloud.google.com/looker-studio product page (pro-pricing-page.clean.txt);
https://cloud.google.com/blog/products/data-analytics/looker-studio-is-data-studio (blog-renamed); product icons
https://ssl.gstatic.com/analytics-lego/svg/ic_looker_studio.svg and ic_data_studio.svg (palette).
Page citation form: "<page title>, Data Studio Help (docs.cloud.google.com/data-studio/<slug>), read 2026-12-13".
