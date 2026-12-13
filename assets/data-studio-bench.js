/* learn-data-studio-with-phoebe - the dashboard bill bench (b8) and the mini bill (a3).
   One engine. Twin: materials/bench_ref.py (compare-canon.py checks every value).
   Data: assets/data-studio-bench-data.js (window.DATA_STUDIO_BENCH_DATA), built by materials/build_bench_data.py.
   Page API: window.DATA_STUDIO_BENCH.setRung(id) / .setLever(name, value) / .setBreak(name, on) / .setAnti(on)
   / .reset() / .canon(); window.DATA_STUDIO_BILL.set(rungId) on a3. */
(function (root) {
  "use strict";
  var MB = 1048576, TIB = 1099511627776;
  var RUNGS = ["raw", "part", "cache", "extract", "mart"];
  var RUNG_LABEL = { raw: "Live custom query on the raw export", part: "+ date-range partition filter",
    cache: "+ data freshness cache", extract: "+ extract data source", mart: "+ pre-aggregated mart table" };
  var BREAKS = ["custom_nodate", "blend_live", "drop_date"];
  var FMIN = { "1min": 1, "15min": 15, "1h": 60, "4h": 240, "12h": 720 };

  function make(D) {
    var P = D.P, T = D.tables, REP = D.report;
    var G = Math.pow(P.growth_x, 1.0 / (P.growth_months - 1));
    var PAGE_W = {}, N_SPEC = {};
    REP.pages.forEach(function (p) {
      PAGE_W[p.id] = p.weight;
      N_SPEC[p.id] = REP.charts.filter(function (c) { return c.page === p.id; }).length;
    });
    function monthRows(t, m) { return T[t].base_rows * Math.pow(G, m - 1); }
    function windowRows(t, months, days) {
      var tb = T[t], have = Math.min(days, P.days * months);
      if (tb.fixed_rows_per_day !== undefined) return tb.fixed_rows_per_day * have;
      if (tb.fixed_rows !== undefined) return tb.fixed_rows;
      var rem = have, m = months, tot = 0.0;
      while (rem > 0 && m >= 1) {
        var take = Math.min(P.days, rem);
        tot += monthRows(t, m) / P.days * take;
        rem -= take; m -= 1;
      }
      return tot;
    }
    function allRows(t, months) { return windowRows(t, months, P.days * months); }
    function colBytes(t, cols) {
      var d = {}; T[t].cols.forEach(function (c) { d[c[0]] = c[2]; });
      var s = 0; cols.forEach(function (c) { s += d[c]; }); return s;
    }
    function billed(b) { return Math.max(Math.ceil(b / MB), P.min_mb) * MB; }
    function uniq(a) { var o = []; a.forEach(function (x) { if (o.indexOf(x) < 0) o.push(x); }); return o; }
    function liveRead(rd, ri, st, brk, filt) {
      var t = rd.t, cols;
      if (ri === 0 && t === "flat") {
        t = "raw"; var c2 = []; rd.cols.forEach(function (c) { c2 = c2.concat(D.rawmap[c]); }); cols = uniq(c2);
      } else cols = rd.cols.slice();
      if (filt) cols = uniq(cols.concat(D.filter_cols[t].filter(function (c) { return cols.indexOf(c) < 0; })));
      var full = (ri === 0 || !rd.dated || brk === "drop_date" || (brk === "custom_nodate" && !!rd.custom));
      var rows, part;
      if (T[t].cumulative || full) { rows = allRows(t, st.months); part = false; }
      else { rows = windowRows(t, st.months, REP.date_range_days); part = true; }
      return { table: t, cols: cols, rows: rows, partition: part, processed: rows * colBytes(t, cols) };
    }
    function effFresh(c, ri, st, brk) {
      if (ri < 2) return "1min";
      var f = st.freshness;
      if (c.blend && brk === "blend_live" && FMIN[P.blend_sheet_freshness] < FMIN[f]) f = P.blend_sheet_freshness;
      return f;
    }
    function chart(c, ri, st, brk) {
      var views = st.viewers * P.visits_per_viewer_day * PAGE_W[c.page];
      var mult = st.charts_per_page / N_SPEC[c.page];
      var live = ri < 3 || (!!c.blend && brk === "blend_live");
      var qri = ri < 3 ? ri : 2;
      var out = { id: c.id, live: live, reads: [], queries_month: 0.0, cache_hits_month: 0.0,
        filter_queries_month: 0.0, billed_month: 0.0, filter_billed_month: 0.0 };
      if (!live) return out;
      var f = effFresh(c, qri, st, brk);
      var fetch = Math.min(views, P.windows[f]), fq = views * st.filter_changes;
      c.reads.forEach(function (rd) {
        var a = liveRead(rd, qri, st, brk, false), b = liveRead(rd, qri, st, brk, true);
        var bd = billed(a.processed), bf = billed(b.processed);
        out.reads.push({ table: a.table, cols: a.cols, partition: a.partition, billed: bd, billed_filter: bf, processed: a.processed });
        out.queries_month += P.days * mult * (fetch + fq);
        out.cache_hits_month += P.days * mult * (views - fetch);
        out.filter_queries_month += P.days * mult * fq;
        out.billed_month += P.days * mult * (fetch * bd + fq * bf);
        out.filter_billed_month += P.days * mult * fq * bf;
      });
      out.freshness = f;
      return out;
    }
    function extracts(ri, st, brk) {
      if (ri < 3) return [];
      var ds = {};
      REP.charts.forEach(function (c) {
        c.reads.forEach(function (rd) {
          var src = (ri === 4 && rd.mart) ? rd.mart : rd;
          var e = ds[rd.ds] || (ds[rd.ds] = { ds: rd.ds, t: src.t, cols: [], dated: rd.dated, custom: !!rd.custom });
          e.cols = uniq(e.cols.concat(src.cols));
        });
      });
      return Object.keys(ds).sort().map(function (k) {
        var e = ds[k], t = e.t, rows;
        if (T[t].cumulative) rows = allRows(t, st.months);
        else if (e.dated && !(brk === "custom_nodate" && e.custom && ri === 3)) rows = windowRows(t, st.months, P.extract_window_days);
        else rows = allRows(t, st.months);
        var b = billed(rows * colBytes(t, e.cols)), xr = D.extract_rows[k];
        var daysIn = Math.min(P.extract_window_days, P.days * st.months), need;
        if (ri === 4 && t === "daily_growth") need = windowRows(t, st.months, P.extract_window_days);
        else if (xr.kind === "user_level") need = P.extract_user_level_ratio * windowRows("flat", st.months, P.extract_window_days);
        else if (xr.kind === "per_day") need = xr.per_day * daysIn;
        else need = xr.rows;
        return { ds: k, table: t, cols: e.cols, billed: b, billed_month: b * P.extract_refreshes_per_day * P.days,
          rows_needed: need, truncated: need > P.extract_row_limit };
      });
    }
    function builds(ri, st, brk) {
      if (ri < 4) return [];
      return D.mart_builds.map(function (m) {
        var rows = (brk === "custom_nodate" && m.custom) ? allRows(m.t, st.months) : windowRows(m.t, st.months, m.days);
        var b = billed(rows * colBytes(m.t, m.cols));
        return { id: m.id, billed: b, billed_month: b * P.days };
      });
    }
    function bill(rung, st, brk) {
      var ri = RUNGS.indexOf(rung);
      var ch = REP.charts.map(function (c) { return chart(c, ri, st, brk || null); });
      var ex = extracts(ri, st, brk || null), bu = builds(ri, st, brk || null);
      var by = 0, q = 0, ch_hits = 0, fq = 0, fb = 0;
      ch.forEach(function (c) { by += c.billed_month; q += c.queries_month; ch_hits += c.cache_hits_month; fq += c.filter_queries_month; fb += c.filter_billed_month; });
      ex.forEach(function (e) { by += e.billed_month; q += P.days; });
      bu.forEach(function (b) { by += b.billed_month; q += P.days; });
      var tib = by / TIB;
      return { charts: ch, extracts: ex, builds: bu, query_tib: tib, queries_month: q, cache_hits_month: ch_hits,
        filter_queries_month: fq, filter_tib: fb / TIB, list_usd: tib * P.tib_usd,
        free_usd: Math.max(tib - P.free_tib, 0) * P.tib_usd,
        truncated: ex.filter(function (e) { return e.truncated; }).map(function (e) { return e.ds; }) };
    }
    function canon() {
      var st = JSON.parse(JSON.stringify(P["default"])), c = { G: G, ladder: {}, breaks: {}, levers: {}, mini: {} };
      RUNGS.forEach(function (r) { c.ladder[r] = bill(r, st); });
      BREAKS.forEach(function (b) { var o = {}; RUNGS.forEach(function (r) { o[r] = bill(r, st, b); }); c.breaks[b] = o; });
      Object.keys(P.levers).forEach(function (name) {
        P.levers[name].forEach(function (v) {
          var s2 = JSON.parse(JSON.stringify(st)); s2[name] = v; var o = {};
          RUNGS.forEach(function (r) {
            var x = bill(r, s2);
            o[r] = { query_tib: x.query_tib, list_usd: x.list_usd, free_usd: x.free_usd, queries_month: x.queries_month,
              cache_hits_month: x.cache_hits_month, filter_queries_month: x.filter_queries_month, truncated: x.truncated };
          });
          c.levers[name + "_" + v] = o;
        });
      });
      RUNGS.forEach(function (r) {
        var x = chart(REP.charts[1], RUNGS.indexOf(r), st, null);
        c.mini[r] = { billed: x.reads.length ? x.reads[0].billed : 0, queries_month: x.queries_month, tib_month: x.billed_month / TIB };
      });
      return c;
    }
    return { canon: canon, bill: bill, chart: chart, G: G, P: P, REP: REP, RUNGS: RUNGS };
  }

  if (typeof module !== "undefined" && module.exports) { module.exports = { make: make, RUNGS: RUNGS }; return; }

  /* ------------------------------ browser UI ------------------------------ */
  var D = root.DATA_STUDIO_BENCH_DATA;
  if (!D) return;
  var E = make(D), P = D.P, REP = D.report;
  var READ = "BigQuery on-demand price read " + P.read + " at cloud.google.com/bigquery/pricing ($6.25 per TiB, 10 MB minimum per query, the page's default region); re-verify before delivery.";
  var RAIL = "Queries per chart and cache behaviour are modelled from Data Studio's documentation; tables are constructed for Kettle & Co and scaled up as shown. Real bytes billed are in BigQuery's job history.";
  var BREAK_LABEL = { custom_nodate: "Custom query without the date parameter", blend_live: "Blend across two live sources",
    drop_date: "Drop the date control" };
  var BREAK_NOTE = {
    custom_nodate: "The weekly cohort's custom SQL loses WHERE event_date BETWEEN PARSE_DATE('%Y%m%d', @DS_START_DATE) AND PARSE_DATE('%Y%m%d', @DS_END_DATE), so every run reads all of history: each query on rungs 2 and 3, the daily extract refresh on rung 4, the nightly cohort build on rung 5.",
    blend_live: "The two blended charts add a live Google Sheet of monthly targets (Sheets freshness 15 minutes). A blend takes the shortest freshness of its sources, so their BigQuery reads refresh every 15 minutes; on the extract and mart rungs they leave the extract and query BigQuery live.",
    drop_date: "No date range control and no default range: charts on partitioned tables read every partition. On the extract rungs the charts read the 90-day snapshot instead, so BigQuery does not notice (the charts now show 90 days, not 28)."
  };
  var LEVER_LABEL = { viewers: "Viewers a day", charts_per_page: "Charts per page", filter_changes: "Filter changes per page view",
    freshness: "Data freshness", months: "Months of history" };
  var TABLE_NAME = { raw: "analytics_412000042.events_*", flat: "teaclub_mart.events_flat", installs: "appsflyer_raw.installs",
    cost: "appsflyer_raw.cost", customer: "teaclub_mart.customer", daily_growth: "teaclub_mart.daily_growth", weekly_cohort: "teaclub_mart.weekly_cohort" };
  var DS_LABEL = { ds_events: "Events (events_flat)", ds_cost: "AppsFlyer cost", ds_installs: "AppsFlyer installs",
    ds_customer: "Customers", ds_cohort: "Weekly cohort (custom query)" };

  function usd(v) { return "$" + v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
  function bytes(b) {
    if (b >= TIB) return (b / TIB).toFixed(2) + " TiB";
    if (b >= 1073741824) return (b / 1073741824).toFixed(2) + " GiB";
    return Math.round(b / MB).toLocaleString("en-US") + " MB";
  }
  function tib(v) { return v.toFixed(3) + " TiB"; }
  function num(v) { return Math.round(v).toLocaleString("en-US"); }
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function clone(o) { return JSON.parse(JSON.stringify(o)); }

  var benchEl = document.getElementById("ls-bench");
  var BASE = { rung: 0, viewers: P["default"].viewers, charts_per_page: P["default"].charts_per_page,
    filter_changes: P["default"].filter_changes, freshness: P["default"].freshness, months: P["default"].months,
    anti: false, brk: null };
  var state = clone(BASE);
  function stObj() { return { viewers: state.viewers, charts_per_page: state.charts_per_page, filter_changes: state.filter_changes,
    freshness: state.freshness, months: state.months }; }

  function changed(a, b) {
    var n = 0;
    a.charts.forEach(function (c, i) {
      if (Math.abs(c.billed_month - b.charts[i].billed_month) > 1e-6) n += 1;
      if (Math.abs(c.queries_month - b.charts[i].queries_month) > 1e-9) n += 1;
    });
    var ea = {}; a.extracts.concat(a.builds).forEach(function (e) { ea[e.ds || e.id] = e.billed_month; });
    b.extracts.concat(b.builds).forEach(function (e) { var k = e.ds || e.id; if (ea[k] === undefined || Math.abs(ea[k] - e.billed_month) > 1e-6) n += 1; });
    ["list_usd", "query_tib", "queries_month"].forEach(function (k) { if (Math.abs(a[k] - b[k]) > 1e-9) n += 1; });
    return n;
  }
  function sel(id, name, vals, cur, lab) {
    return '<label>' + LEVER_LABEL[name] + ' <select id="' + id + '">' + vals.map(function (v) {
      return '<option value="' + v + '"' + (String(v) === String(cur) ? " selected" : "") + ">" + (lab ? lab(v) : v) + "</option>";
    }).join("") + "</select></label>";
  }

  function render() {
    if (!benchEl) return null;
    var st = stObj(), rung = RUNGS[state.rung], b = state.brk;
    var res = E.bill(rung, st, b);
    var html = '<div class="ls-scope">The constructed Tea Club weekly growth report: ' + REP.pages.length + " pages, " + state.charts_per_page +
      " charts a page, " + state.viewers + " viewers a day (each opens Overview and one other page), on " + state.months + " month" + (state.months > 1 ? "s" : "") +
      " of history (each month is the one before x " + E.G.toFixed(4) + ", so month 18 holds 2,000 x September 2026). <span class=\"ls-dim\">" + READ + "</span></div>";
    html += '<div class="ls-row">';
    html += sel("ls-viewers", "viewers", P.levers.viewers, state.viewers);
    html += sel("ls-cpp", "charts_per_page", P.levers.charts_per_page, state.charts_per_page);
    html += sel("ls-fc", "filter_changes", P.levers.filter_changes, state.filter_changes);
    html += sel("ls-fresh", "freshness", P.levers.freshness, state.freshness, function (v) { return P.freshness_label[v]; });
    html += sel("ls-months", "months", P.levers.months, state.months);
    html += "</div>";

    html += '<h3 class="ls-h">The ladder: the report\'s BigQuery bill at each rung</h3>';
    html += '<div class="ls-tablewrap"><table class="clean ls-costs" id="ls-ladder"><thead><tr><th>Rung</th><th class="num">Queries to BigQuery a month</th><th class="num">TiB billed a month</th><th class="num">List price</th><th class="num">After the free 1 TiB</th></tr></thead><tbody>';
    RUNGS.forEach(function (r, i) {
      var x = E.bill(r, st, b);
      html += '<tr data-rung="' + r + '"' + (state.rung === i ? ' class="ls-on"' : "") + "><td><b>" + (i + 1) + ". " + RUNG_LABEL[r] + "</b>" +
        (x.truncated.length ? '<span class="ls-doc">extract truncated: wrong numbers</span>' : "") + '</td><td class="num">' + num(x.queries_month) +
        '</td><td class="num">' + tib(x.query_tib) + '</td><td class="num">' + usd(x.list_usd) + '</td><td class="num">' + usd(x.free_usd) + "</td></tr>";
    });
    html += "</tbody></table></div>";
    html += '<p class="ls-note">Click a rung; each rung keeps the fixes above it. List price: every byte at $6.25 per TiB. "After the free 1 TiB" holds only if this report were the project\'s only BigQuery work; the free tier is shared by every query in the billing account.</p>';

    html += '<div class="ls-row"><button type="button" class="btn ls-anti' + (state.anti ? " is-on" : "") + '" id="ls-anti">The cache makes it free</button>';
    BREAKS.forEach(function (k) { html += '<button type="button" class="btn ls-break' + (state.brk === k ? " is-on" : "") + '" data-break="' + k + '">' + BREAK_LABEL[k] + "</button>"; });
    html += '<button type="button" class="btn" id="ls-reset">Reset</button></div>';

    var notes = [];
    if (b) {
      var base = E.bill(rung, st, null);
      notes.push("<b>" + BREAK_LABEL[b] + ":</b> " + esc(BREAK_NOTE[b]) + " " + changed(base, res) + " results change. List price " + usd(base.list_usd) + " becomes " + usd(res.list_usd) + "; TiB a month " + tib(base.query_tib) + " becomes " + tib(res.query_tib) + ".");
    }
    if (state.anti) {
      notes.push("<b>The cache makes it free?</b> On this rung " + num(res.cache_hits_month) + " chart queries a month are served from Data Studio's memory, and " + num(res.filter_queries_month) +
        " filter-change queries still go to BigQuery (" + tib(res.filter_tib) + " a month). The documentation: when \"a new, previously unstored query is issued\", Data Studio fetches from the dataset; changing a filter or the date range is a new query even inside the freshness window.");
    }
    if (res.truncated.length) {
      notes.push("<b>Extract row limit:</b> " + res.extracts.filter(function (e) { return e.truncated; }).map(function (e) { return DS_LABEL[e.ds] + " needs " + num(e.rows_needed) + " rows"; }).join("; ") +
        ". Extracts hold up to 750,000 rows and Data Studio truncates the rest: the bill is small and the charts on that extract are wrong.");
    }
    if (notes.length) html += '<div class="ls-stamp" id="ls-notes">' + notes.join("<br>") + "</div>";

    html += '<div class="ls-two" id="ls-head">';
    if (state.anti) {
      html += '<div class="ls-big"><b>' + num(res.cache_hits_month) + "</b><span>queries a month served from cache</span></div>";
      html += '<div class="ls-big"><b>' + num(res.filter_queries_month) + "</b><span>filter changes a month that still query BigQuery</span></div>";
    }
    html += '<div class="ls-big"><b>' + usd(res.list_usd) + "</b><span>a month at list price</span></div>";
    html += '<div class="ls-big"><b>' + tib(res.query_tib) + "</b><span>billed a month</span></div>";
    html += '<div class="ls-big"><b>' + num(res.queries_month) + "</b><span>queries to BigQuery a month</span></div>";
    html += "</div>";

    html += '<h3 class="ls-h">Per chart, rung ' + (state.rung + 1) + ": " + RUNG_LABEL[rung] + (b ? " (break on)" : "") + "</h3>";
    html += '<div class="ls-tablewrap"><table class="clean ls-cases" id="ls-charts"><thead><tr><th>Chart</th><th>Reads</th><th class="num">Partition filter</th><th class="num">Billed per query</th><th class="num">Queries a month</th><th class="num">TiB a month</th></tr></thead><tbody>';
    res.charts.forEach(function (r, i) {
      var c = REP.charts[i];
      var reads = r.live ? r.reads.map(function (x) { return TABLE_NAME[x.table] + " (" + x.cols.length + " col" + (x.cols.length > 1 ? "s" : "") + ")"; }).join(" + ") : "the extract (no BigQuery query)";
      var part = r.live ? r.reads.map(function (x) { return x.partition ? "yes" : "no"; }).join(" + ") : "-";
      var bp = r.live ? r.reads.map(function (x) { return bytes(x.billed); }).join(" + ") : "-";
      var tag = r.live && r.freshness && r.freshness !== state.freshness && state.rung >= 2 ? "blend freshness " + P.freshness_label[r.freshness] : "";
      html += '<tr data-c="' + c.id + '"><td>' + esc(c.label) + (tag ? '<span class="ls-doc">' + esc(tag) + "</span>" : "") + "</td><td>" + esc(reads) +
        '</td><td class="num">' + part + '</td><td class="num">' + bp + '</td><td class="num">' + num(r.queries_month) + '</td><td class="num">' + (r.billed_month / TIB).toFixed(4) + "</td></tr>";
    });
    res.extracts.forEach(function (e) {
      html += '<tr data-x="' + e.ds + '"><td>Extract refresh: ' + esc(DS_LABEL[e.ds]) + (e.truncated ? '<span class="ls-doc">needs ' + num(e.rows_needed) + " rows; 750,000 kept</span>" : "") +
        "</td><td>" + esc(TABLE_NAME[e.table]) + " (" + e.cols.length + ' cols)</td><td class="num">90 days</td><td class="num">' + bytes(e.billed) + '</td><td class="num">' + num(P.days) + '</td><td class="num">' + (e.billed_month / TIB).toFixed(4) + "</td></tr>";
    });
    res.builds.forEach(function (m) {
      var lab = m.id === "build_daily_growth" ? "Scheduled query: append yesterday to daily_growth" : "Scheduled query: rebuild weekly_cohort (84 days)";
      html += '<tr data-x="' + m.id + '"><td>' + esc(lab) + '</td><td>teaclub_mart.events_flat</td><td class="num">yes</td><td class="num">' + bytes(m.billed) + '</td><td class="num">' + num(P.days) + '</td><td class="num">' + (m.billed_month / TIB).toFixed(4) + "</td></tr>";
    });
    html += "</tbody></table></div>";
    html += '<p class="ls-rail">' + RAIL + " Modelled, not measured: one query per data source read, every filter change a new query, two pages a visit, one fetch per chart per freshness window, daily extract refreshes over 90 days, and the growth curve.</p>";
    benchEl.innerHTML = html;
    wire();
    return res;
  }
  function wire() {
    Array.prototype.forEach.call(benchEl.querySelectorAll("tr[data-rung]"), function (tr) {
      tr.addEventListener("click", function () { API.setRung(tr.getAttribute("data-rung")); });
    });
    Array.prototype.forEach.call(benchEl.querySelectorAll("[data-break]"), function (bt) {
      bt.addEventListener("click", function () { var k = bt.getAttribute("data-break"); API.setBreak(k, state.brk !== k); });
    });
    benchEl.querySelector("#ls-anti").addEventListener("click", function () { API.setAnti(!state.anti); });
    benchEl.querySelector("#ls-reset").addEventListener("click", function () { API.reset(); });
    [["ls-viewers", "viewers", true], ["ls-cpp", "charts_per_page", true], ["ls-fc", "filter_changes", true],
      ["ls-fresh", "freshness", false], ["ls-months", "months", true]].forEach(function (x) {
      benchEl.querySelector("#" + x[0]).addEventListener("change", function (e) { API.setLever(x[1], x[2] ? +e.target.value : e.target.value); });
    });
  }
  var API = {
    setRung: function (id) { var i = typeof id === "number" ? id : RUNGS.indexOf(id); if (i < 0 || i > 4) return null; state.rung = i; return render(); },
    setLever: function (name, value) {
      if (!P.levers[name]) return null;
      if (P.levers[name].map(String).indexOf(String(value)) < 0) return null;
      state[name] = name === "freshness" ? String(value) : +value;
      return render();
    },
    setBreak: function (name, on) { if (BREAKS.indexOf(name) < 0) return null; state.brk = on ? name : null; return render(); },
    setAnti: function (on) { state.anti = !!on; return render(); },
    reset: function () { state = clone(BASE); return render(); },
    state: function () { return clone(state); },
    bill: function (rung, st, b) { var s = clone(P["default"]); Object.keys(st || {}).forEach(function (k) { s[k] = st[k]; }); return E.bill(rung, s, b || null); },
    canon: function () { return E.canon(); }
  };
  root.DATA_STUDIO_BENCH = API;
  if (benchEl) render();

  /* ------------------------------ a3 mini bill ------------------------------ */
  var mini = document.getElementById("ls-mini");
  var mstate = { rung: "raw" };
  function renderMini() {
    if (!mini) return null;
    var st = clone(P["default"]), x = E.chart(REP.charts[1], RUNGS.indexOf(mstate.rung), st, null);
    var r = { billed: x.reads.length ? x.reads[0].billed : 0, queries_month: x.queries_month, tib_month: x.billed_month / TIB };
    var html = '<div class="ls-scope">One chart: the Revenue scorecard on the Overview page of the constructed Tea Club report, ' + st.viewers +
      " viewers a day, one filter change a visit, 18 months of constructed history. <span class=\"ls-dim\">" + READ + "</span></div>";
    html += '<div class="ls-row">' + RUNGS.map(function (k, i) {
      return '<button type="button" class="btn ls-break' + (mstate.rung === k ? " is-on" : "") + '" data-mrung="' + k + '">' + (i + 1) + ". " + RUNG_LABEL[k] + "</button>";
    }).join("") + "</div>";
    html += '<div class="ls-two" id="ls-mini-head"><div class="ls-big"><b>' + (r.billed ? bytes(r.billed) : "0 MB") + '</b><span>billed per query</span></div><div class="ls-big"><b>' +
      num(r.queries_month) + '</b><span>queries to BigQuery a month</span></div><div class="ls-big"><b>' + r.tib_month.toFixed(4) + " TiB</b><span>a month for this one chart</span></div></div>";
    html += '<p class="ls-note">Same engine as the Builder bench (b8). On rungs 4 and 5 the chart reads an extract, so it sends BigQuery no query at all; the daily extract refresh is billed to the whole report, shown on the bench.</p>';
    html += '<p class="ls-rail">' + RAIL + "</p>";
    mini.innerHTML = html;
    Array.prototype.forEach.call(mini.querySelectorAll("[data-mrung]"), function (bt) {
      bt.addEventListener("click", function () { BILL.set(bt.getAttribute("data-mrung")); });
    });
    return r;
  }
  var BILL = { set: function (k) { if (RUNGS.indexOf(k) < 0) return null; mstate.rung = k; return renderMini(); } };
  root.DATA_STUDIO_BILL = BILL;
  if (mini) renderMini();
})(typeof window !== "undefined" ? window : this);
