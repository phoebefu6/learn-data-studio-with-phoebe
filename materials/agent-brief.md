# Agent brief - shared by every fan-out page of learn-data-studio-with-phoebe

Internal build document; never linked from an audience page. Filled from
~/.claude/skills/course-builder/references/agent-brief.template.md on 2026-12-13.

You are writing ONE static HTML session page. No servers, no npm. **If your target file already
exists on disk, do not write it; report that and stop.** Write the file, return its path and one
line of coverage. No HTML in your reply. Never launch sub-agents.

R = `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-data-studio-with-phoebe`

## Read first, in this order

1. The template page for YOUR track. Copy its structure, classes, SVG grammar and quiz markup
   EXACTLY, including 4 options per question:
   - Leader: `R/courses/a1-reports-data-sources-and-owners.html`
   - Builder: `R/courses/b1-first-report-on-tea-club.html`
   (`R/courses/b8-the-dashboard-bill-bench.html` is the capstone; read it if your page cites bench numbers.)
2. The course map (source map): `R/materials/official-course-map.md`. Section 0 (the rename: say it once in the
   intro, as the templates do), 1 (evidence tiers), 2 (running case and the FIXED reporting estate), 3 (free / Pro /
   needs BigQuery billing verdicts, docs disagree, who pays, prices), 5 (bench canon), 6 (build-along outputs), 8
   (seams), 9 (per-session), 10 (not covered), 11 (citations). Use ONLY its numbers; never invent a statistic.
3. Your outline: `R/materials/outlines/<id>.md`
4. The digest(s) your outline names, in `R/materials/sources/digest-*.md` (`digest-connect-cost.md`,
   `digest-fields-blend.md`, `digest-share-pro-ai.md`). **A digest is a pointer, not the source: before you put any
   sentence in quotation marks, grep the raw `R/materials/sources/<slug>.txt` file and copy the words exactly as they
   appear there.** The exports wrap lines and put links and bold inside markdown, so search with
   `tr '\n' ' ' < file.txt | grep -o '...'` and quote the rendered words (drop `**`, `[`, `](url)`). If the raw
   file does not contain the words, do not quote them. The help pages now say "Data Studio": quote them as written
   (that is why the rename note is in the intro); your own prose says "Looker Studio".
5. The stylesheet `:root` block: `R/assets/style.css`

## Page skeleton (keep every component)

toolbar (crumb EXACTLY "Leader session N of 6" or "Builder session N of 8", #toggle-all, #zoom-toggle) ·
masthead (eyebrow "Learn Data Studio with Phoebe · Leader track · Session N of 6" or "... · Builder track · Session N
of 8", h1 with one `<span class="accent">` around the bracketed word from the map's section 9 title, .sub, .chip-row
with the level chip "🟢 Foundations" (sessions 1-2), "🟡 Intermediate" (3-4), "🟠 Hands-on" (Leader 5, Builder 5-7),
"🔴 Capstone" (Leader 6) plus audience chips and "45 min", .agenda a1-a4) · main.wrap · section#intro (Part 0:
kicker, .lede, the one-line rename `.callout.tip` as in the templates, .legend pills, .callout.win "★ What you walk
out with tonight") · 3 Parts, each `section.section#part-N` with section-kicker (klabel "Part N · covers ...", h2,
`.tag.concept "N min live"`), a `.lede`, ONE figure, `details.card` accordions (summary: `.mode.live` or
`.mode.self`, title, `.mini`, `.caret ▶`), one `.callout.example` with `span.ex-pill` "Real world" per Part ·
section#demo-1 Build-along (kicker `.tag.demo "★ 22 min · everyone builds"`, .lede, ONE figure, `.steps > .step`,
each with a `.prompt-box.good` carrying a `span.label`; one `.prompt-box.bad` after the steps; one `.callout.tip`) ·
section#exercise Homework (ol, 4 items) · section#quiz (3 x `.quiz-q data-answer="0-based"`, `p.qtext`, 4 x
`button.qopt` "A · ...", `p.qwhy`; one `p.quiz-score` after the last; vary the correct letter) · section#official,
h2 EXACTLY "What this session teaches, and where it came from", `.covered > .covered-row` (pill solid ✓ / light ◐ +
name + note), then the `.mono` line EXACTLY "Every fact on this page, and its verification tier, is recorded in the
course's source map." · section.cheat#cheatsheet (h3 "Leader session N cheat sheet <span>· pin this</span>" or
"Builder session N ...", .grid-2 of six .cheat-item) · `.callout.next` with `.nx-pill` "Next session" ·
footer.pagefoot · `<script src="../assets/app.js?v=1">`.

Head: the template's social meta block with this page's own title/description/url (og:url
https://phoebefu6.github.io/learn-data-studio-with-phoebe/courses/<file>); `<title>Leader session N · <Title> -
learn looker studio with phoebe</title>` (Builder likewise); `<link rel="stylesheet" href="../assets/style.css?v=1">`.
Nothing else external (a3 adds the two bench scripts, see its outline; b8 owns the full bench).

First `details.card` in the FIRST Part is `open`; no other. Sentence case headings. Warm practitioner voice,
concrete, never dry. Inside prompt-boxes escape `&` `<` `>`. 450 to 650 lines is guidance about depth, never a
target: never collapse whitespace, dissolve a list into a paragraph, or drop a component to fit.

## Hard rules (a violation is rework)

- NEVER an em dash or en dash, anywhere (prose, code, aria-labels, comments). Hyphen only.
- No meta text: never "this course", "in this course", "the course teaches", "banned here". The two exact estate
  phrases above are the only self-references; "session 5" cross-references are fine.
- Attribution "by Phoebe Fu". Never "built with" a tool.
- Every number comes from the map or is labelled constructed. Bench numbers are ONLY the map section 5 canon (full
  tables in `R/materials/canon.md`). Never invent output as if run.
- **Menu labels, field types, function names, parameter names, control names, aggregation names and limits are copied
  from the raw help pages exactly. Never invent a menu item, option, function or field.** If the pages you have do
  not show it, do not write it. Calculated field formulas use Looker Studio's function syntax as the function list
  prints it (e.g. `CASE WHEN ... THEN ... ELSE ... END`, `SUM(x) / SUM(y)`, `COUNT_DISTINCT(x)`); custom queries use
  BigQuery GoogleSQL with backtick-quoted `kettle-teaclub-prod.dataset.table` names and the parameters exactly
  `@DS_START_DATE`, `@DS_END_DATE`, `@DS_USER_EMAIL`.
- **No Google account was used to build these pages.** Never invent a screenshot, a measured byte count, a query time
  or a UI state. UI is drawn as a schematic SVG and labelled "schematic, as documented; not a screenshot". Steps are
  "as documented".
- **Answer keys** are ONLY what is in `R/materials/buildalong/outputs/` (b1_first_report, b2_fields, b3_charts,
  b4_filters, b5_blend, b6_custom_query, b7_email_filter). Paste as printed (you may trim; say "trimmed"), label the
  box "computed in DuckDB 1.5.3 on the same file", and say what the learner's chart should show. Name a DuckDB
  difference when it matters (map section 6: `strptime` stands in for `PARSE_DATE`; DuckDB weeks start Monday).
- **Free vs Pro honesty**: every feature the map's section 3.1 marks PRO ONLY gets a `.callout` labelled "Pro only"
  and is never in a free build-along step. NOT STATED tiers say "the documentation read does not say". Every
  Builder build-along works on the CSV upload route; a step that needs BigQuery says so and gives the CSV
  alternative.
- Contested or missing evidence: teach the disagreement (map section 3.2), naming both pages; never resolve it.
- Citations in the covered rows: "<page title>, Data Studio Help (docs.cloud.google.com/data-studio/<slug>), read 13
  December 2026", as in the template pages. The URL is the `SOURCE:` line at the top of the raw `.txt` if present,
  else the slug.
- Prices carry "as read on 13 December 2026, re-verify".
- NEVER "draw" or "draws". Never mention choosing.
- Default to the English word. Any Chinese term carries its English in brackets right after it, every time.
- Never use Phoebe's own projects or employers; Kettle & Co is constructed and the page says "constructed".
  People are roles (the reporting analyst, the marketing lead, the finance partner, the data team of three analysts,
  the mobile developer, the backend developer, customer care), never names. Emails in examples are constructed
  role addresses like `finance.partner@kettle.example`.
- Light surfaces only. No dark panels.
- Ids and classes: the bench owns `ls-*`; your figure prefix is your page id (see below). Do not reuse `bq-*`,
  `af-*`, `fb-*`.
- Leader pages: no code blocks except one short read-only illustration if the outline asks; Leader build-alongs
  produce a written artifact (register, checklist, scorecard, question list), not code.
- Seams (map section 8): one sentence and one absolute link for a sibling's topic, never teach it. Chart-choice and
  dashboard-design principles: link learn-dashboard-design / learn-dataviz, do not teach.

## Figure grammar (hand-drawn, every figure)

Palette, ONLY these hexes: ink `#1B1A29`, muted `#4A4858`, deep `#48448A`, accent `#716DB0`, mid `#8A86C6`,
soft `#DBDAF3`, wash `#F5F4FC`, sky band `#AECBFA`, sky wash `#EAF1FE`, sun `#5E97F6` (strokes and small marks only),
petal `#F3A6C4`, warm ink `#99245A`, warm wash `#FDF0F5`, faint `#C9C8D4`, hairline `#E9E8F1`, `#FFFFFF` · universal
reds `#991B1B` `#FEF2F2` `#FCA5A5` only for a wrong-way panel.

- `<figure class="zoomable">` > `<svg viewBox="0 0 880 H" xmlns="http://www.w3.org/2000/svg" role="img"
  aria-label="the data, not the shape">` > `<defs>` + `<style>` + content, then
  `<figcaption>🔍 Click to zoom - takeaway</figcaption>`. Grow H, never W.
- Prefix unique per figure, used for every class and id: page id + letter, e.g. `a3`, `a3b`, `a3c`, `a3d` (first
  figure plain page id). Classes `.a3H .a3L .a3S .a3A .a3N .a3W` as in the templates.
- Copy the template's defs exactly (wobble filter `PSk` with feTurbulence + feDisplacementMap scale 2.2, arrowhead
  `PAr`). ALL shapes in ONE `<g filter="url(#PSk)" fill="none" stroke="#1B1A29" stroke-width="2"
  stroke-linecap="round" stroke-linejoin="round">`; extra plain strokes may sit in an unfiltered `<g>`.
- ALL `<text>` outside any filtered group, sans stack, never below 11px. White text (`#FFFFFF`) only on `#716DB0`
  or `#48448A`. On `#AECBFA`, `#F3A6C4`, `#DBDAF3`, `#8A86C6`, `#5E97F6` every text is INK `#1B1A29` (set
  `style="fill:#1B1A29"` on muted-class text placed on a fill, as the template does): muted on a coloured fill fails
  the text-on-fill check. Warm ink `#99245A` text only on white, `#FDF0F5` or `#F5F4FC`.
- Fit: max chars ≈ (box width - 20) / 7 at 12px, 6.4px/char at 11px; full-width note under 110 chars; at least
  14px baseline gap between 11px lines and 16px between 12px lines; text must stay inside the box it labels, and
  boxes must not overlap (the gate flags rect-overlap, text-out-of-box and text-collision); bottom note 22px below
  the last row, H clears it by 8px. When in doubt, shorten.
- Floor: one figure per Part plus one in the build-along (4 figures). Draw the MECHANISM (what flows where, which
  credential runs which query, which rows a join duplicates), never a metaphor literally, never decoration.

## Voice and honesty

Every Part gets a real-world story: either the constructed Kettle & Co case or a clearly marked "constructed scene".
Never invent a real company's incident.

## Cross-links (absolute URLs)

- BigQuery (loading, cost, partitioning): https://phoebefu6.github.io/learn-bigquery-with-phoebe/ (Builder session 1
  loading page: courses/b1-sandbox-datasets-and-loading.html)
- Dashboard design: https://phoebefu6.github.io/learn-dashboard-design-with-phoebe/
- Business intelligence (Looker, LookML, metric charters): https://phoebefu6.github.io/learn-business-intelligence-with-phoebe/
- Analytics engineering (modelling the mart): https://phoebefu6.github.io/learn-analytics-engineering-with-phoebe/
- Data visualisation: https://phoebefu6.github.io/learn-dataviz-with-phoebe/
- Information design: https://phoebefu6.github.io/learn-information-design-with-phoebe/
- Firebase: https://phoebefu6.github.io/learn-firebase-with-phoebe/
- AppsFlyer: https://phoebefu6.github.io/learn-appsflyer-with-phoebe/
- Hub: https://phoebefu6.github.io/learn-with-phoebe/

## Footer chains and session titles

Leader: a1 Reports, data sources and who owns them → a2 Where a dashboard's numbers come from → a3 What a dashboard
costs → a4 Whose credentials, whose data → a5 AI in reports → a6 Running reporting well.
Builder: b1 First report on Tea Club → b2 Fields and calculated fields → b3 Charts that answer one question → b4
Filters, controls and parameters → b5 Blending without wrong numbers → b6 Custom queries and extracts → b7 Sharing,
scheduling and embedding → b8 The dashboard bill bench.
Footer left: "Leader session N of 6 · learn-data-studio-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a
href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a>" (Builder likewise).
Footer right: `<a href="<prev file>">← Previous: <title></a> &nbsp;·&nbsp; <a href="<next file>">Next: <title> →</a>`
(a6: Previous + "Course home →" to ../index.html).
File names: exactly as in map section 9.

## Before you return

Run `grep -c '—\|–' <your file>` (must be 0), `grep -ci 'draw\|this course' <your file>` (must be 0), and check
every `<details>` and `<section>` opens and closes.
