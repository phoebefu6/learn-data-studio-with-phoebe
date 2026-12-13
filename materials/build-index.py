"""Writes index.html for learn-data-studio-with-phoebe (adapted from learn-bigquery). Session cards, paths and the knowledge map data come from one list;
the map data is serialised with json.dumps (never an f-string). Run: python3 materials/build-index.py"""
import json, os, sys, html
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STYLE = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "index-style.txt")).read()

LEADER = [('a1-reports-data-sources-and-owners.html', '🗂️', 'Reports, data sources and who owns them', '#34D399', 'Free Data Studio, Pro and Looker told apart; reports, data sources and connectors; and who owns each one when its creator leaves.', 'start', ['Free, Pro or Looker', 'Ownership']), ('a2-where-the-numbers-come-from.html', '🔎', "Where a dashboard's numbers come from", '#34D399', 'Live connections, extracts and uploads; what data freshness really caches; and why one shared data source beats five copies of a field.', None, ['Live vs extract', 'Data freshness']), ('a3-what-a-dashboard-costs.html', '🧾', 'What a dashboard costs', '#FBBF24', 'Every chart on a live BigQuery source is a query: viewers, filters and freshness multiply it. A mini bill prices one revenue scorecard.', None, ['Charts as queries', 'Mini bill']), ('a4-whose-credentials-whose-data.html', '🔐', 'Whose credentials, whose data', '#FBBF24', "Owner's against viewer's credentials, filter by email, public links that expose data sources, and Pro team workspaces.", None, ['Credentials', 'Filter by email']), ('a5-ai-in-reports.html', '🤖', 'AI in reports', '#FB923C', 'Gemini in Data Studio (Pro, in Preview) and Conversational Analytics on BigQuery data agents: what each sees, costs and needs.', None, ['Gemini features', 'Conversational Analytics']), ('a6-running-reporting-well.html', '🛡️', 'Running reporting well', '#F87171', 'A report catalogue, a retirement rule, an ownership hand-over and a scorecard for the Tea Club reporting estate.', 'capstone', ['Catalogue', 'Scorecard'])]
BUILDER = [('b1-first-report-on-tea-club.html', '🧱', 'First report on Tea Club', '#34D399', 'Connect through BigQuery, a CSV upload or a Google Sheet, read the fields panel, and build four scorecards with a computed answer key.', 'start', ['Connectors', 'Scorecards']), ('b2-fields-and-calculated-fields.html', '🧮', 'Fields and calculated fields', '#34D399', 'Dimensions and metrics, types and aggregation, CASE for a Market field, and the ratio that goes wrong when it is averaged.', None, ['Aggregation', 'CASE']), ('b3-charts-that-answer-one-question.html', '📊', 'Charts that answer one question', '#FBBF24', 'Scorecard, time series, table and bar chart set up to answer one question each, with the limits that bite and the numbers to match.', None, ['Chart setup', 'Chart limits']), ('b4-filters-controls-and-parameters.html', '🎚️', 'Filters, controls and parameters', '#FBBF24', 'Date range and drop-down controls, cross-filtering, filter properties at three levels, and a parameter that drives a daily target.', None, ['Controls', 'Parameters']), ('b5-blending-without-wrong-numbers.html', '🔗', 'Blending without wrong numbers', '#FB923C', 'Join types, how each source is aggregated before the join, the fan-out that doubles installs, and cost per install done right.', None, ['Join types', 'Fan-out']), ('b6-custom-queries-and-extracts.html', '⏱️', 'Custom queries and extracts', '#FB923C', 'Custom SQL with @DS_START_DATE and @DS_END_DATE, partitioned tables as date range dimension, and extracts against their row limit.', None, ['Date parameters', 'Extracts']), ('b7-sharing-scheduling-and-embedding.html', '📮', 'Sharing, scheduling and embedding', '#FB923C', 'Credential modes in practice, the share dialog, scheduled email delivery, filter by email and embedding, with what Pro adds.', None, ['Sharing', 'Scheduling']), ('b8-the-dashboard-bill-bench.html', '🎛️', 'The dashboard bill bench', '#F87171', 'A 12-chart Tea Club report on 18 months of constructed history: five rungs from a raw custom query to a mart, five levers, three breaks.', 'capstone', ['Cost ladder', 'Breaks and levers'])]

def cards(rows, track):
    out = []
    for i, (f, icon, title, diff, blurb, flag, _) in enumerate(rows, 1):
        label = f"{track} session {i}" + (" · start here" if flag == "start" else "")
        meta = ""
        if flag == "start":
            meta = '\n        <span class="meta"><span class="pill amber">▶ Start here</span></span>'
        elif flag == "capstone":
            meta = f'\n        <span class="meta"><span class="pill amber">the {track.lower()} capstone</span></span>'
        out.append(f'''      <a class="course-card" href="courses/{f}" style="--diff:{diff}">
        <span class="cicon">{icon}</span>
        <span class="cnum">{label}</span>
        <h3>{html.escape(title)}</h3>
        <p>{html.escape(blurb)}</p>{meta}
      </a>''')
    return "\n".join(out)

SHORT = {'Reports, data sources and who owns them': 'Owners', "Where a dashboard's numbers come from": 'The numbers', 'What a dashboard costs': 'Costs', 'Whose credentials, whose data': 'Credentials', 'AI in reports': 'AI in reports', 'Running reporting well': 'Running it well', 'First report on Tea Club': 'First report', 'Fields and calculated fields': 'Fields', 'Charts that answer one question': 'Charts', 'Filters, controls and parameters': 'Filters + controls', 'Blending without wrong numbers': 'Blending', 'Custom queries and extracts': 'Queries + extracts', 'Sharing, scheduling and embedding': 'Sharing', 'The dashboard bill bench': 'The bench'}
mm = {"title": "Data Studio for\nData & AI Teams", "centerColor": "#48448A", "sessions": []}
for rows in (LEADER, BUILDER):
    for f, icon, title, diff, blurb, flag, concepts in rows:
        mm["sessions"].append({"label": SHORT.get(title, title), "href": "courses/" + f, "color": diff,
                               "concepts": [{"label": c, "href": "courses/" + f} for c in concepts]})

L = lambda i: "courses/" + LEADER[i - 1][0]
B = lambda i: "courses/" + BUILDER[i - 1][0]
def path(name, steps, note):
    parts = []
    for i, (href, lab) in enumerate(steps):
        if i: parts.append('        <span class="parr">→</span>')
        parts.append(f'        <a class="pstep" href="{href}">{lab}</a>')
    return f'      <div class="path"><b>{name}</b>\n' + "\n".join(parts) + f'\n        <span style="font-size:.82rem;color:var(--muted)">{note}</span>\n      </div>'

PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Fourteen sessions on Data Studio for data and AI teams: reports and data sources, who owns them, what a dashboard costs on BigQuery, credentials and sharing, AI in reports, calculated fields, blending, custom queries and extracts, with a bench that prices a real-shaped report rung by rung.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Data Studio for Data &amp; AI Teams - Learn with Phoebe">
<meta property="og:description" content="A constructed 12-chart report on BigQuery costs $57.82 a month as a raw custom query and $0.38 on a pre-aggregated mart. The bench shows which fix moved it, and which habit undoes it.">
<meta property="og:url" content="https://phoebefu6.github.io/learn-data-studio-with-phoebe/">
<meta property="og:image" content="https://phoebefu6.github.io/learn-data-studio-with-phoebe/assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Data Studio for Data &amp; AI Teams - Learn with Phoebe">
<meta name="twitter:description" content="Free Data Studio, from the first scorecard to a bench that prices every chart's query.">
<meta name="twitter:image" content="https://phoebefu6.github.io/learn-data-studio-with-phoebe/assets/og-cover.png">
<!-- social:end -->
<title>Learn Data Studio with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
{STYLE}
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Data Visualisation</div>
    <h1>Data Studio for <span class="accent">Data &amp; AI Teams</span></h1>
    <p class="sub">Data Studio is the free report builder most teams already use, and the one nobody budgets for: every chart on a live BigQuery source is a query, and every report belongs to the person who built it. Six leader sessions cover ownership, cost, credentials and AI with no account and no build. Eight builder sessions use free Data Studio and a CSV upload anyone can do, and end on a bench that prices a 12-chart report rung by rung. Data Studio was called Looker Studio until April 2026; same product, same reports.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="14">14</b><span>sessions, two tracks</span></div>
      <div class="stat"><b data-count="12">12</b><span>charts on the bench</span></div>
      <div class="stat"><b data-count="5">5</b><span>rungs on the bill ladder</span></div>
      <div class="stat"><b data-count="7">7</b><span>answer keys computed</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>

<main class="wrap">

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Leader track 🧭 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· six sessions, no build, no account</span></h2>
      <p class="plede">For data, analytics and business leaders whose teams live in dashboards. Who owns each report, where its numbers come from, what it costs to view, whose login it runs on, what the AI features see, and how to run a report estate that outlives the people who built it.</p>
    </div>

    <div class="course-grid">
{cards(LEADER, "Leader")}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Builder track 🔬 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· eight sessions, free Data Studio, a CSV upload</span></h2>
      <p class="plede">Builders work in free Data Studio on the constructed Tea Club data, uploaded as CSV files or loaded into a BigQuery sandbox. Every build-along works on the CSV route. Each one comes with an answer key computed in DuckDB on the same files, so your chart has a number to match; Pro-only features are marked where they appear.</p>
    </div>

    <div class="course-grid">
{cards(BUILDER, "Builder")}
    </div>
    <p class="bench-link"><a href="courses/b8-the-dashboard-bill-bench.html#bench">🎛️ Open the dashboard bill bench →</a></p>

    <div class="diff-legend">
      <span><i style="background:#34D399"></i>start here</span>
      <span><i style="background:#FBBF24"></i>foundations</span>
      <span><i style="background:#FB923C"></i>hands-on</span>
      <span><i style="background:#F87171"></i>advanced and capstone</span>
    </div>
  </section>

  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Three doors into the same report. Each track starts at its own session 1, because knowing who owns a report decides who can fix everything else about it.</p>
{path("💼 I own the budget", [(L(1), "L1"), (L(3), "L3"), (L(6), "L6"), (B(8), "B8")], "owners, the cost of a view, the estate, then the bench")}
{path("🔐 I own the data", [(L(1), "L1"), (L(4), "L4"), (B(1), "B1"), (B(7), "B7")], "owners, credentials, connecting, then sharing")}
{path("🧱 I build the reports", [(B(1), "B1"), (B(2), "B2"), (B(3), "B3"), (B(4), "B4"), (B(5), "B5"), (B(6), "B6"), (B(8), "B8")], "fields, charts, controls, blends, queries, the bench")}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Fourteen stamps across both tracks, and they live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is real here 🧾</h2>
      <p class="plede">Pages about reports should be exact about which of their own numbers are documented, which are computed, and which are constructed.</p>
    </div>
    <table class="clean">
      <tr><th>Claim</th><th>Status</th></tr>
      <tr><td>Limits, menus, free and Pro features, function and parameter names</td><td>Quoted from the Data Studio help centre (the product's name since April 2026) as read on 13 December 2026, with the page named where it is used. Where two official pages disagree, both are shown. Pro features and the AI tools change often: re-verify before relying on them</td></tr>
      <tr><td>Prices</td><td>BigQuery's on-demand price and the Pro list price as printed on Google's pages on 13 December 2026, with the date beside every use</td></tr>
      <tr><td>Data Studio steps</td><td>As documented, drawn as schematics rather than screenshots. No screen, byte count or query time is invented</td></tr>
      <tr><td>Answer keys</td><td>Computed in DuckDB 1.5.3 on the same constructed CSV files learners upload, with outputs pasted as printed</td></tr>
      <tr><td>The bench</td><td>Computed in the page from the constructed tables' statistics, documented byte sizes and the published price. A Python twin recomputes every figure and the two agree. Queries per chart and cache behaviour are modelled from the documentation; the real bytes are in BigQuery's job history</td></tr>
      <tr><td>Kettle &amp; Co and the Tea Club app</td><td>Constructed: a fictional tea brand, its app, project, people and every row. The same app is the running case of the AppsFlyer, Firebase and BigQuery courses</td></tr>
    </table>
  </section>

  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">Both tracks at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>

  <footer class="pagefoot">
    <span>learn-data-studio-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Neighbours on the shelf: <a href="https://phoebefu6.github.io/learn-bigquery-with-phoebe/">BigQuery ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-dashboard-design-with-phoebe/">Dashboard design ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-business-intelligence-with-phoebe/">Business intelligence ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-firebase-with-phoebe/">Firebase ↗</a></span>
  </footer>

</main>

<script>
window.MINDMAP_DATA = {json.dumps(mm, indent=2, ensure_ascii=False)};
</script>
<script src="assets/app.js?v=1"></script>
<script src="assets/mindmap.js?v=1"></script>
</body>
</html>
'''
open(os.path.join(REPO, "index.html"), "w").write(PAGE)
print("index.html written", len(PAGE))
