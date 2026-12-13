"""Build the data for the dashboard bill bench (learn-data-studio-with-phoebe, b8 and the a3 mini bill).

ONE source for both engines: writes
  materials/bench-data.json                 read by materials/bench_ref.py (Python reference)
  assets/data-studio-bench-data.js        the same object for the browser (json.dumps, never string building)
  materials/data/teaclub_events_mart.csv    the 9,122-row mart table as a CSV, for learners with no Google Cloud project

Inputs, never retyped:
  materials/bigquery-warehouse-stats.json   copied byte for byte from learn-bigquery-with-phoebe/materials/warehouse-stats.json
                                            (per-column logical bytes from BigQuery's documented data-type sizes, base
                                            rows of the constructed September 2026 tables, read 2026-12-12)
  materials/data/events_flat.csv            the sibling's Firebase flat export (byte-identical to learn-firebase / learn-bigquery)

New here (constructed, fixed in official-course-map.md section 1): the Tea Club weekly growth report spec, the two
pre-aggregated mart tables (teaclub_mart.daily_growth, teaclub_mart.weekly_cohort) and their sizes.
Run: python3 materials/build_bench_data.py
"""
import csv, json, os
from collections import defaultdict

H = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(H)
BQ = json.load(open(os.path.join(H, "bigquery-warehouse-stats.json")))
FX_JPY_PER_GBP = 190.0          # Tea Club canon (AppsFlyer / Firebase maps): 1 GBP = 190 JPY


def size(typ, v):
    """BigQuery logical bytes (pricing / storage page, data-types table): STRING 2 + UTF-8 length; INT64, FLOAT64,
    DATE, TIMESTAMP 8; BOOL 1; NULL 0 (same rule as learn-bigquery build_warehouse.py)."""
    if v == "" or v is None:
        return 0
    if typ == "STRING":
        return 2 + len(str(v).encode("utf-8"))
    if typ == "BOOL":
        return 1
    return 8


# ---------- 1. the mart rows (teaclub_mart.events_flat): same rule as learn-bigquery build_warehouse.py ----------
flat = [r for r in csv.DictReader(open(os.path.join(H, "data", "events_flat.csv"))) if r["_table"].startswith("events_2")]
seen, mart = set(), []
for r in flat:
    k = tuple(r[c] for c in r if c != "_table")
    if k in seen:
        continue
    seen.add(k)
    if r["debug_mode"] == "1":
        continue
    v = r["value"]
    r["value_gbp"] = "" if v == "" else round(float(v) / (FX_JPY_PER_GBP if r["currency"] == "JPY" else 1), 2)
    r["event_date"] = r["event_date"][:4] + "-" + r["event_date"][4:6] + "-" + r["event_date"][6:]
    mart.append(r)
assert len(mart) == BQ["counts"]["mart_rows"] == 9122, len(mart)
OUTCOLS = ["event_date", "event_timestamp", "event_name", "user_pseudo_id", "user_id", "platform", "app_version",
           "country", "traffic_source", "transaction_id", "currency", "value", "value_gbp", "item_id", "quantity"]
with open(os.path.join(H, "data", "teaclub_events_mart.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(OUTCOLS)
    for r in mart:
        w.writerow([r[c] for c in OUTCOLS])

# ---------- 2. pre-aggregated mart tables (constructed design, sized from the September rows) ----------
DIMS = ["event_name", "platform", "country", "traffic_source"]
combos = defaultdict(set)
for r in mart:
    combos[r["event_date"]].add(tuple(r[d] for d in DIMS))
n_days = len(combos)
rows_per_day = sum(len(s) for s in combos.values()) / n_days
dim_bytes = {d: 0.0 for d in DIMS}
n_combo = 0
for day, s in combos.items():
    for c in s:
        n_combo += 1
        for d, v in zip(DIMS, c):
            dim_bytes[d] += size("STRING", v)
daily_growth_cols = [["event_date", "DATE", 8.0]] + [[d, "STRING", round(dim_bytes[d] / n_combo, 4)] for d in DIMS] + \
                    [["events", "INT64", 8.0], ["users", "INT64", 8.0], ["revenue_gbp", "FLOAT64", 8.0]]
# weekly cohort: first_open week x weeks since (12 cohort weeks x up to 12 offsets, rebuilt on the last 84 days)
cohort_rows = sum(range(1, 13))
weekly_cohort_cols = [["cohort_week", "DATE", 8.0], ["week_offset", "INT64", 8.0], ["users", "INT64", 8.0],
                      ["cohort_size", "INT64", 8.0]]

# extract rows: aggregated data sources hold one row per date x media source (cost, installs) or per value (customer:
# 8 media sources x is_subscriber true/false = 16);
# the events data source needs user_pseudo_id (daily active users), so it holds one row per date x dims x user
cost_rows = list(csv.DictReader(open(os.path.join(H, "data", "appsflyer_cost_sept.csv"))))
inst_rows = list(csv.DictReader(open(os.path.join(H, "data", "appsflyer_installs_sept.csv"))))
cost_per_day = len({(r["date"], r["media_source"]) for r in cost_rows}) / len({r["date"] for r in cost_rows})
inst_per_day = len({(r["install_time"][:10], r["media_source"]) for r in inst_rows}) / len({r["install_time"][:10] for r in inst_rows})
EXTRACT_ROWS = {"ds_events": {"kind": "user_level"}, "ds_cost": {"kind": "per_day", "per_day": round(cost_per_day, 4)},
                "ds_installs": {"kind": "per_day", "per_day": round(inst_per_day, 4)},
                "ds_customer": {"kind": "fixed", "rows": 16}, "ds_cohort": {"kind": "fixed", "rows": cohort_rows}}
# extract density: rows a user-level extract needs per mart row (distinct date x dims x user / rows)
ext_dims = ["event_date", "event_name", "platform", "country", "traffic_source", "user_pseudo_id"]
ratio_user_level = len({tuple(r[d] for d in ext_dims) for r in mart}) / len(mart)

tables = {t: BQ["tables"][t] for t in ("raw", "flat", "installs", "cost", "customer")}
tables["daily_growth"] = {"name": "kettle-teaclub-prod.teaclub_mart.daily_growth", "partition": "event_date",
                          "cluster": [], "cumulative": False, "fixed_rows_per_day": round(rows_per_day, 4),
                          "cols": daily_growth_cols}
tables["weekly_cohort"] = {"name": "kettle-teaclub-prod.teaclub_mart.weekly_cohort", "partition": None, "cluster": [],
                           "cumulative": False, "fixed_rows": cohort_rows, "cols": weekly_cohort_cols}

# ---------- 3. the Tea Club weekly growth report (constructed spec; ONE spec reused on every page and the bench) ----------
# Each chart lists the data source reads it issues. A blended chart issues one read per blended source (modelled:
# "Before merging, Data Studio groups and aggregates rows in each table based on its dimensions" - how-blends-work).
# t: table on rungs 2-4; raw: the matching raw-export leaves on rung 1; dated: the read carries the report date range;
# ds: the data source it belongs to (one extract per data source on rung 4); mart: what it reads on rung 5.
F_DATE = ["event_date"]
REPORT = {
    "name": "Tea Club weekly growth",
    "owner": "the reporting analyst (one of the data team's three analysts)",
    "viewers": 14,
    "viewer_roles": [["leadership", 3], ["marketing team, incl. the marketing lead", 6],
                     ["finance, incl. the finance partner", 2], ["customer care", 1], ["the mobile developer", 1],
                     ["the backend developer", 1]],
    "date_range_days": 28,
    "freshness_default": "12h",
    "filters": ["Date range control (default: last 28 days)", "Platform drop-down", "Country drop-down",
                "Media source drop-down (Acquisition page)"],
    "pages": [
        {"id": "overview", "label": "Overview", "weight": 1.0},
        {"id": "acquisition", "label": "Acquisition", "weight": 0.5},
        {"id": "retention", "label": "Retention", "weight": 0.5},
    ],
    "charts": [
        {"id": "c1", "page": "overview", "label": "Installs (scorecard)",
         "reads": [{"t": "flat", "ds": "ds_events", "dated": True, "cols": ["event_date", "event_name"],
                    "mart": {"t": "daily_growth", "cols": ["event_date", "event_name", "events"]}}]},
        {"id": "c2", "page": "overview", "label": "Revenue, GBP (scorecard)",
         "reads": [{"t": "flat", "ds": "ds_events", "dated": True, "cols": ["event_date", "event_name", "value_gbp"],
                    "mart": {"t": "daily_growth", "cols": ["event_date", "event_name", "revenue_gbp"]}}]},
        {"id": "c3", "page": "overview", "label": "Daily active users (time series)",
         "reads": [{"t": "flat", "ds": "ds_events", "dated": True, "cols": ["event_date", "user_pseudo_id"],
                    "mart": {"t": "daily_growth", "cols": ["event_date", "users"]}}]},
        {"id": "c4", "page": "overview", "label": "Revenue by platform (table)",
         "reads": [{"t": "flat", "ds": "ds_events", "dated": True,
                    "cols": ["event_date", "event_name", "platform", "value_gbp"],
                    "mart": {"t": "daily_growth", "cols": ["event_date", "event_name", "platform", "revenue_gbp"]}}]},
        {"id": "c5", "page": "acquisition", "label": "Cost by media source (bar)",
         "reads": [{"t": "cost", "ds": "ds_cost", "dated": True, "cols": ["date", "media_source", "cost"]}]},
        {"id": "c6", "page": "acquisition", "label": "Installs by media source (bar)",
         "reads": [{"t": "installs", "ds": "ds_installs", "dated": True, "cols": ["install_time", "media_source"]}]},
        {"id": "c7", "page": "acquisition", "label": "Cost per install (blended scorecard)", "blend": True,
         "reads": [{"t": "cost", "ds": "ds_cost", "dated": True, "cols": ["date", "media_source", "cost"]},
                   {"t": "installs", "ds": "ds_installs", "dated": True, "cols": ["install_time", "media_source"]}]},
        {"id": "c8", "page": "acquisition", "label": "Revenue vs cost by media source (blended table)", "blend": True,
         "reads": [{"t": "cost", "ds": "ds_cost", "dated": True, "cols": ["date", "media_source", "cost"]},
                   {"t": "customer", "ds": "ds_customer", "dated": False, "cols": ["media_source", "revenue_gbp_sept"]}]},
        {"id": "c9", "page": "retention", "label": "Reorder taps (time series)",
         "reads": [{"t": "flat", "ds": "ds_events", "dated": True, "cols": ["event_date", "event_name"],
                    "mart": {"t": "daily_growth", "cols": ["event_date", "event_name", "events"]}}]},
        {"id": "c10", "page": "retention", "label": "Weekly cohort (table, custom query)",
         "reads": [{"t": "flat", "ds": "ds_cohort", "dated": True, "custom": True,
                    "cols": ["event_date", "event_name", "user_pseudo_id"],
                    "mart": {"t": "weekly_cohort", "cols": ["cohort_week", "week_offset", "users", "cohort_size"]}}]},
        {"id": "c11", "page": "retention", "label": "Brew timer starts by country (bar)",
         "reads": [{"t": "flat", "ds": "ds_events", "dated": True, "cols": ["event_date", "event_name", "country"],
                    "mart": {"t": "daily_growth", "cols": ["event_date", "event_name", "country", "events"]}}]},
        {"id": "c12", "page": "retention", "label": "Subscribers (scorecard)",
         "reads": [{"t": "customer", "ds": "ds_customer", "dated": False, "cols": ["customer_id", "is_subscriber"]}]},
    ],
}
# rung 1 reads the raw Firebase export through a custom query: the flat column -> the raw leaves it needs
RAWMAP = {"event_date": ["event_date"], "event_name": ["event_name"], "user_pseudo_id": ["user_pseudo_id"],
          "platform": ["platform"], "country": ["geo.country"], "traffic_source": ["traffic_source.source"],
          "value_gbp": ["event_params.key", "event_params.value.string_value", "event_params.value.int_value",
                        "event_params.value.double_value"]}
# filter changes re-query with the drop-down columns added where the table has them
FILTER_COLS = {"flat": ["platform", "country"], "raw": ["platform", "geo.country"], "installs": ["platform", "country_code"],
               "cost": [], "customer": ["platform", "country"], "daily_growth": ["platform", "country"],
               "weekly_cohort": []}
# rung 5: nightly scheduled queries that build the mart tables (modelled: one run a day each)
MART_BUILDS = [
    {"id": "build_daily_growth", "label": "Scheduled query: append yesterday to daily_growth", "t": "flat", "days": 1,
     "cols": ["event_date", "event_name", "platform", "country", "traffic_source", "user_pseudo_id", "value_gbp"]},
    {"id": "build_weekly_cohort", "label": "Scheduled query: rebuild weekly_cohort from the last 84 days", "t": "flat",
     "days": 84, "custom": True, "cols": ["event_date", "event_name", "user_pseudo_id"]},
]
P = {
    "read": "2026-12-13",
    "tib_usd": 6.25, "free_tib": 1.0, "min_mb": 10,
    "price_note": "BigQuery on-demand list price $6.25 per TiB, first 1 TiB a month free, rounded up to the nearest MB "
                  "with a 10 MB minimum per table referenced and per query (cloud.google.com/bigquery/pricing, read "
                  "2026-12-13, the page's default region).",
    "days": 30, "growth_x": 2000, "growth_months": 18,
    "pages_viewed": 2, "visits_per_viewer_day": 1,
    "extract_window_days": 90, "extract_refreshes_per_day": 1, "extract_row_limit": 750000,
    "extract_user_level_ratio": round(ratio_user_level, 6),
    "blend_sheet_freshness": "15min",
    "windows": {"1min": 1440, "15min": 96, "1h": 24, "4h": 6, "12h": 2},
    "freshness_label": {"1min": "every 1 minute", "15min": "every 15 minutes", "1h": "every hour",
                        "4h": "every 4 hours", "12h": "every 12 hours (BigQuery default)"},
    "levers": {"viewers": [5, 10, 14, 50, 200], "charts_per_page": [2, 4, 6, 8, 10], "filter_changes": [0, 1, 2, 4, 8],
               "freshness": ["1min", "15min", "1h", "4h", "12h"], "months": [1, 6, 12, 18]},
    "default": {"viewers": 10, "charts_per_page": 4, "filter_changes": 1, "freshness": "12h", "months": 18},
}
OUT = {"P": P, "tables": tables, "extract_rows": EXTRACT_ROWS, "report": REPORT, "rawmap": RAWMAP, "filter_cols": FILTER_COLS,
       "mart_builds": MART_BUILDS,
       "sept": {"mart_rows": len(mart), "days": n_days, "daily_growth_rows_per_day": round(rows_per_day, 4),
                "weekly_cohort_rows": cohort_rows, "bigquery_stats_read": BQ["read"]}}
json.dump(OUT, open(os.path.join(H, "bench-data.json"), "w"), indent=1)
js = ("/* Generated by materials/build_bench_data.py - do not edit by hand. */\nvar LSD = " + json.dumps(OUT) +
      ";\nif (typeof module !== \"undefined\" && module.exports) { module.exports = LSD; } else { window.DATA_STUDIO_BENCH_DATA = LSD; }\n")
open(os.path.join(R, "assets", "data-studio-bench-data.js"), "w").write(js)
print("mart rows", len(mart), "| daily_growth rows/day", round(rows_per_day, 2), "| cohort rows", cohort_rows,
      "| user-level extract ratio", round(ratio_user_level, 4), "| js bytes", len(js))
