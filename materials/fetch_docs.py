"""Fetch Data Studio (formerly Looker Studio) docs at source via the docs' own .md.txt export.
Run: python3 materials/fetch_docs.py  -> materials/sources/<slug>.txt (read date in sources/_fetched.txt)."""
import os, subprocess, datetime
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "sources")
DS = """welcome about-data-sources about-connectors-data-sources-and-credentials available-connectors connect-to-google-bigquery
connect-to-bq-partitioned-tables bigquery-performance bigquery-monitor bigquery-security-governance connect-to-google-sheets
upload-csv-files manage-data-freshness extract-data-for-faster-performance blended-data how-blends-work blending-tips-and-advanced-concepts
create-edit-and-manage-blends use-blending-to-reaggregate-data blending-example-classes-students-and-grades join-key
about-calculated-fields add-edit-and-troubleshoot-calculated-fields function-list case-searched case-simple if sum count countdistinct
avg datetimetrunc datediff parsedate todate nullif ifnull coalesce aggregation data-types parameters use-parameters-in-a-custom-query
about-controls add-edit-controls date-range-control drop-down-list-and-fixed-size-list-control chart-cross-filtering about-filter-properties
filter-by-email-address data-credentials data-credentials-article ways-to-share-your-reports invite-others-to-your-reports
schedule-automatic-report-delivery embed-a-report about-pro about-pro-content about-team-workspaces pro-subscription-overview
gemini-overview enable-and-disable-gemini-in-data-studio create-calculated-fields-gemini conversational-analytics-overview
conversational-analytics-setup conversational-analytics-data troubleshooting-gemini add-slides-gemini improve-performance
transfer-ownership complete-data-source-ownership-transfer share-reusable-data-sources embedded-data-sources measure-report-usage
manage-auto-refresh-for-a-report scorecard-reference time-series-reference table-reference bar-chart-and-column-chart-reference
types-of-charts report-settings set-report-date-ranges what-does-the-unable-to-aggregate-ratio-metrics-error-mean
tutorial-create-a-bigquery-data-source tutorial-create-a-google-sheets-data-source tutorial-report-intro tutorial-calculated-fields-intro
tutorial-create-a-ratio-field-based-on-filtered-metrics quick-start-guide data-residency audit-logging roles-and-permissions
about-pro-roles-and-permissions enterprise-administrator-feature-overview optional-metrics editor-user-type viewer-user-type
stop-sharing-your-reports-and-data-sources report-publishing pause-report-updates release-notes edit-the-data-source-connection
create-a-report-from-google-sheets view-underlying-data what-you-need create-alerts-on-a-chart dimension metric""".split()
EXTRA = {"bq-visualize-data-studio": "https://docs.cloud.google.com/bigquery/docs/visualize-data-studio.md.txt",
         "bq-pricing": "https://cloud.google.com/bigquery/pricing.md.txt",
         "bq-cached-results": "https://docs.cloud.google.com/bigquery/docs/cached-results.md.txt",
         "bq-bi-engine-intro": "https://docs.cloud.google.com/bigquery/docs/bi-engine-intro.md.txt",
         "bq-sandbox": "https://docs.cloud.google.com/bigquery/docs/sandbox.md.txt",
         "pro-pricing-page": "https://cloud.google.com/looker-studio",
         "blog-renamed": "https://cloud.google.com/blog/products/data-analytics/looker-studio-is-data-studio"}
log = []
def get(slug, url):
    p = os.path.join(OUT, slug + ".txt")
    r = subprocess.run(["curl", "-sL", "-m", "30", "-o", p, "-w", "%{http_code} %{url_effective}", url], capture_output=True, text=True)
    log.append(f"{slug}\t{r.stdout}\t{os.path.getsize(p) if os.path.exists(p) else 0}")
for s in DS:
    get(s, f"https://docs.cloud.google.com/data-studio/{s}.md.txt")
for s, u in EXTRA.items():
    get(s, u)
open(os.path.join(OUT, "_fetched.txt"), "w").write("read " + datetime.date.today().isoformat() + "\n" + "\n".join(log) + "\n")
print("\n".join(log))
