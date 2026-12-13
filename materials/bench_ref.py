"""Python reference for the dashboard bill bench (learn-data-studio-with-phoebe, b8 and the a3 mini bill).

Reads materials/bench-data.json (built by build_bench_data.py) and recomputes EVERY number the browser engine
assets/data-studio-bench.js prints. compare-canon.py checks the two agree value by value.

Documented inputs (read 2026-12-13; materials/sources/digest-connect-cost.md):
  BigQuery on-demand $6.25 per TiB, first 1 TiB a month free, "rounded up to the nearest MB, with a minimum 10 MB data
  processed per table referenced by the query, and with a minimum 10 MB data processed per query" (bq-pricing);
  Data Studio serves a repeated query from memory while the data freshness threshold applies; "a new, previously
  unstored query" goes to the dataset (manage-data-freshness); BigQuery freshness options every 1-50 minutes or
  1-12 hours, default 12 hours; a blend takes the minimum freshness of its sources; Google Sheets default 15 minutes;
  extracts hold up to 750,000 rows (more is truncated) and requests go to the snapshot, not the dataset
  (extract-data-for-faster-performance, improve-performance); BigQuery partitioned tables used as the date range
  dimension (connect-to-bq-partitioned-tables).

Our modelling (labelled on the widget):
  one query per data source read per chart (a blend issues one read per source); every filter change is a query
  never seen before in the window (an upper bound); default views of a chart are fetched at most once per freshness
  window; rungs 1 and 2 run at 1-minute freshness (every view queries); each viewer opens the report once a day and
  views two pages (Overview, then Acquisition or Retention); extra charts on a page cost what the page's average
  chart costs; extracts and mart builds refresh once a day over a 90-day window; 30-day months; growth as
  learn-bigquery (month 18 = 2,000 x September).
Run: python3 materials/bench_ref.py [--json out.json]
"""
import json, math, os, sys

H = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(H, "bench-data.json")))
P, T, REP = D["P"], D["tables"], D["report"]
MB, TIB = 1 << 20, 1 << 40
G = P["growth_x"] ** (1.0 / (P["growth_months"] - 1))
RUNGS = ["raw", "part", "cache", "extract", "mart"]
RUNG_LABEL = {"raw": "1. Live custom query on the raw export", "part": "2. + date-range partition filter",
              "cache": "3. + data freshness cache", "extract": "4. + extract data source",
              "mart": "5. + pre-aggregated mart table"}
BREAKS = ["custom_nodate", "blend_live", "drop_date"]
PAGE_W = {p["id"]: p["weight"] for p in REP["pages"]}
N_SPEC = {p["id"]: sum(1 for c in REP["charts"] if c["page"] == p["id"]) for p in REP["pages"]}
FMIN = {"1min": 1, "15min": 15, "1h": 60, "4h": 240, "12h": 720}


def month_rows(t, m):
    return T[t]["base_rows"] * G ** (m - 1)


def window_rows(t, months, days):
    """Rows in the last `days` days of a history `months` long (30-day months)."""
    tb = T[t]
    have = min(days, P["days"] * months)
    if "fixed_rows_per_day" in tb:
        return tb["fixed_rows_per_day"] * have
    if "fixed_rows" in tb:
        return tb["fixed_rows"]
    rem, m, tot = have, months, 0.0
    while rem > 0 and m >= 1:
        take = min(P["days"], rem)
        tot += month_rows(t, m) / P["days"] * take
        rem -= take
        m -= 1
    return tot


def all_rows(t, months):
    return window_rows(t, months, P["days"] * months)


def col_bytes(t, cols):
    d = {c[0]: c[2] for c in T[t]["cols"]}
    return sum(d[c] for c in cols)


def billed(b):
    return max(math.ceil(b / MB), P["min_mb"]) * MB


def uniq(seq):
    out = []
    for x in seq:
        if x not in out:
            out.append(x)
    return out


def live_read(rd, ri, st, brk, filt):
    """One live query of a chart read. ri: 0 raw custom query, >= 1 partitioned tables. Returns table, cols, rows,
    partition flag, bytes processed."""
    t = rd["t"]
    if ri == 0 and t == "flat":
        t = "raw"
        cols = uniq(sum((D["rawmap"][c] for c in rd["cols"]), []))
    else:
        cols = list(rd["cols"])
    if filt:
        cols = uniq(cols + [c for c in D["filter_cols"][t] if c not in cols])
    full = (ri == 0 or not rd["dated"] or brk == "drop_date" or (brk == "custom_nodate" and rd.get("custom")))
    if T[t]["cumulative"]:
        rows, part = all_rows(t, st["months"]), False
    elif full:
        rows, part = all_rows(t, st["months"]), False
    else:
        rows, part = window_rows(t, st["months"], REP["date_range_days"]), True
    return {"table": t, "cols": cols, "rows": rows, "partition": part, "processed": rows * col_bytes(t, cols)}


def eff_fresh(c, ri, st, brk):
    if ri < 2:
        return "1min"
    f = st["freshness"]
    if c.get("blend") and brk == "blend_live" and FMIN[P["blend_sheet_freshness"]] < FMIN[f]:
        f = P["blend_sheet_freshness"]
    return f


def chart(c, ri, st, brk):
    views = st["viewers"] * P["visits_per_viewer_day"] * PAGE_W[c["page"]]
    mult = st["charts_per_page"] / N_SPEC[c["page"]]
    live = ri < 3 or (bool(c.get("blend")) and brk == "blend_live")
    qri = ri if ri < 3 else 2
    out = {"id": c["id"], "live": live, "reads": [], "queries_month": 0.0, "cache_hits_month": 0.0,
           "filter_queries_month": 0.0, "billed_month": 0.0, "filter_billed_month": 0.0}
    if not live:
        return out
    f = eff_fresh(c, qri, st, brk)
    fetch = min(views, P["windows"][f])
    fq = views * st["filter_changes"]
    for rd in c["reads"]:
        a, b = live_read(rd, qri, st, brk, False), live_read(rd, qri, st, brk, True)
        bd, bf = billed(a["processed"]), billed(b["processed"])
        out["reads"].append({"table": a["table"], "cols": a["cols"], "partition": a["partition"], "billed": bd,
                             "billed_filter": bf, "processed": a["processed"]})
        out["queries_month"] += P["days"] * mult * (fetch + fq)
        out["cache_hits_month"] += P["days"] * mult * (views - fetch)
        out["filter_queries_month"] += P["days"] * mult * fq
        out["billed_month"] += P["days"] * mult * (fetch * bd + fq * bf)
        out["filter_billed_month"] += P["days"] * mult * fq * bf
    out["freshness"] = f
    return out


def extracts(ri, st, brk):
    """Rungs 4-5: one extract per data source, refreshed once a day over the extract window."""
    if ri < 3:
        return []
    ds = {}
    for c in REP["charts"]:
        for rd in c["reads"]:
            src = rd["mart"] if (ri == 4 and "mart" in rd) else rd
            e = ds.setdefault(rd["ds"], {"ds": rd["ds"], "t": src["t"], "cols": [], "dated": rd["dated"],
                                         "custom": bool(rd.get("custom"))})
            e["cols"] = uniq(e["cols"] + src["cols"])
    out = []
    for k in sorted(ds):
        e = ds[k]
        t = e["t"]
        if T[t]["cumulative"]:
            rows = all_rows(t, st["months"])
        elif e["dated"] and not (brk == "custom_nodate" and e["custom"] and ri == 3):
            rows = window_rows(t, st["months"], P["extract_window_days"])
        else:
            rows = all_rows(t, st["months"])
        b = billed(rows * col_bytes(t, e["cols"]))
        xr = D["extract_rows"][k]
        days_in = min(P["extract_window_days"], P["days"] * st["months"])
        if ri == 4 and t == "daily_growth":
            need = window_rows(t, st["months"], P["extract_window_days"])
        elif xr["kind"] == "user_level":
            need = P["extract_user_level_ratio"] * window_rows("flat", st["months"], P["extract_window_days"])
        elif xr["kind"] == "per_day":
            need = xr["per_day"] * days_in
        else:
            need = xr["rows"]
        out.append({"ds": k, "table": t, "cols": e["cols"], "billed": b,
                    "billed_month": b * P["extract_refreshes_per_day"] * P["days"],
                    "rows_needed": need, "truncated": need > P["extract_row_limit"]})
    return out


def builds(ri, st, brk):
    if ri < 4:
        return []
    out = []
    for m in D["mart_builds"]:
        if brk == "custom_nodate" and m.get("custom"):
            rows = all_rows(m["t"], st["months"])
        else:
            rows = window_rows(m["t"], st["months"], m["days"])
        b = billed(rows * col_bytes(m["t"], m["cols"]))
        out.append({"id": m["id"], "billed": b, "billed_month": b * P["days"]})
    return out


def bill(rung, st, brk=None):
    ri = RUNGS.index(rung)
    ch = [chart(c, ri, st, brk) for c in REP["charts"]]
    ex, bu = extracts(ri, st, brk), builds(ri, st, brk)
    by = sum(c["billed_month"] for c in ch) + sum(e["billed_month"] for e in ex) + sum(b["billed_month"] for b in bu)
    tib = by / TIB
    out = {"charts": ch, "extracts": ex, "builds": bu, "query_tib": tib,
           "queries_month": sum(c["queries_month"] for c in ch) + sum(P["days"] for e in ex) + sum(P["days"] for b in bu),
           "cache_hits_month": sum(c["cache_hits_month"] for c in ch),
           "filter_queries_month": sum(c["filter_queries_month"] for c in ch),
           "filter_tib": sum(c["filter_billed_month"] for c in ch) / TIB,
           "list_usd": tib * P["tib_usd"], "free_usd": max(tib - P["free_tib"], 0) * P["tib_usd"],
           "truncated": [e["ds"] for e in ex if e["truncated"]]}
    return out


def canon():
    st = dict(P["default"])
    c = {"G": G, "ladder": {}, "breaks": {}, "levers": {}, "mini": {}}
    for r in RUNGS:
        c["ladder"][r] = bill(r, st)
    for b in BREAKS:
        c["breaks"][b] = {r: bill(r, st, b) for r in RUNGS}
    for name, vals in P["levers"].items():
        for v in vals:
            s2 = dict(st)
            s2[name] = v
            c["levers"]["%s_%s" % (name, v)] = {r: {k: bill(r, s2)[k] for k in ("query_tib", "list_usd", "free_usd",
                                                                                 "queries_month", "cache_hits_month",
                                                                                 "filter_queries_month", "truncated")}
                                                for r in RUNGS}
    # a3 mini bill: the Revenue scorecard (c2) alone, default levers, per rung
    for r in RUNGS:
        x = chart(REP["charts"][1], RUNGS.index(r), st, None)
        c["mini"][r] = {"billed": x["reads"][0]["billed"] if x["reads"] else 0, "queries_month": x["queries_month"],
                        "tib_month": x["billed_month"] / TIB}
    return c


if __name__ == "__main__":
    c = canon()
    if "--json" in sys.argv:
        json.dump(c, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)
    for r in RUNGS:
        b = c["ladder"][r]
        print("%-42s %9.3f TiB  list $%8.2f  after free $%8.2f  queries %10.0f  cache hits %9.0f  truncated %s" % (
            RUNG_LABEL[r], b["query_tib"], b["list_usd"], b["free_usd"], b["queries_month"], b["cache_hits_month"],
            b["truncated"]))
    for k in BREAKS:
        print("break", k, " | ".join("%s $%.2f" % (r, c["breaks"][k][r]["list_usd"]) for r in RUNGS))
    print("mini", {r: (round(v["billed"] / MB), round(v["tib_month"], 4)) for r, v in c["mini"].items()})
