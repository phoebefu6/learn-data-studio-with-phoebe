# Digest - data sources, connectors and what reports cost

Read date: 2026-12-13. Source base URL: https://docs.cloud.google.com/data-studio/<slug> (BigQuery pages: bq-* files are BigQuery docs exports).
Every quote below is copied verbatim from the local `<slug>.txt` file. Verdict tags: [FREE] / [PRO ONLY] / [NEEDS BIGQUERY BILLING] / [NOT STATED].

> WARNING for the course build: `bq-pricing.txt` is NOT a pricing page. It is a saved Google 404 page ("The requested URL /bigquery/pricing.md.txt was not found on this server."). No BigQuery price per TiB can be sourced from these files. See section 8.

---

## 1. The rename to Data Studio

- "In April 2026, the Looker Studio product name returned to its original name: Data Studio." - welcome
- "The product URL is <https://datastudio.google.com/>." - welcome
- "You don't need to update your reports for this change. [lookerstudio.google.com](https://lookerstudio.google.com) will automatically redirect to the new domain. However, if your company uses proxies to restrict access to external sites, your IT administrator will need to add the new domain to your ACL." - welcome
- "[Data Studio (formerly known as Looker Studio)](https://datastudio.google.com/) is a **no-cost** tool" - welcome [FREE]
- Allowlist both domains: "`datastudio.google.com` (Primary application URL)" and "`lookerstudio.google.com` (Legacy application URL)" - what-you-need
- Teacher note: the Terms of Service link text still reads "Accept the [Looker Studio Terms of Service and Policies]" - what-you-need. Screenshots and alt text in several pages still say "Looker Studio".

## 2. Reports, data sources, embedded vs reusable, ownership, connector count

- Report: "A Data Studio asset that contains a collection of **components** whose purpose is to present to viewers information and insights that are derived from your data." - quick-start-guide
- Data source role: "Data sources provide the structure (schema) of the fields you or other report editors can use to create your reports." - about-data-sources
- Connectors: "Data sources use *connectors* to fetch your data from a specific platform, system, or product. You can use free connectors built by Google" - about-data-sources [FREE for Google connectors]
- "**Note:** Community connectors may cost money to use." - about-data-sources [NOT STATED price; third party]
- Embedded: "**Data sources that you create while editing a report are embedded** in the report. ... Anyone who can edit the report can also edit the data source as well as modify its connection. When you share or copy the report, any embedded data sources are shared or copied as well." - about-data-sources (same text in embedded-data-sources, about-connectors-data-sources-and-credentials)
- Reusable: "**Data sources that you create from the home page are reusable**. You can reuse these data sources in different reports. ... Only people with whom you share the reusable data source can edit it. Only the owner of the data source's credentials can modify the connection." - about-data-sources
- "Reusable data sources aren't copied or shared when you copy or share a report." - about-data-sources
- "Note that you don't need to share a reusable data source in order for viewers of the report to see the data" - about-data-sources
- One-way conversion: "It's not possible to convert an existing reusable data source into an embedded data source." - embedded-data-sources; "You must own the data credentials for an embedded data source in order to make it reusable." - embedded-data-sources
- Copy trap: "If an embedded data source uses Owner's credentials but the person who copies the report is not the owner of those credentials, that data source isn't copied." - embedded-data-sources
- Governance: "While embedded data sources simplify collaboration, they can also let viewers access potentially sensitive data and metadata." - embedded-data-sources
- Credentials (who pays/who sees): "**Owner's credentials** uses the credentials of the data source owner to authorize access to the dataset." / "**Viewer's credentials** require anyone who attempts to view the data that is provided by this data source to have their own access to the dataset." / "**Service account credentials** use a special type of Google account" - about-data-sources
- Admin control: "Cloud Identity and Google Workspace administrators can change the default credentials or disable the Owner's credentials option." - about-connectors-data-sources-and-credentials
- Sharing never grants data: "Sharing a data source never grants access to the underlying [data set]" and "Only the data source owner can [edit the data source connection]" - share-reusable-data-sources. Note the slight conflict: edit-the-data-source-connection says "Anyone who can edit the data source can edit its connection. For embedded data sources, this includes report editors. For reusable data sources, you must have [Can Edit permission]". Teach: reusable = owner of credentials (two pages) vs Can Edit (one page); flag as inconsistent in docs.
- Reconnect side effect: "If there are changes to the fields or the underlying dataset, you become the new [credentials owner]" - edit-the-data-source-connection
- Viewing: "A Google Account is **not required** to view reports." - what-you-need. Creating needs "Be signed into a Google Account" - what-you-need.
- Connector count: [NOT STATED]. available-connectors lists categories (BI, Database and Cloud Storage, Spreadsheet/CSV/extract, Google Marketing Platform, Developer) with about 24 Google rows but no total count is written. Do not quote "800+" or similar.
- Who "owns" a report: [NOT STATED] in these files beyond credential ownership and "The datasets that you create belong to you and are not shareable" (upload-csv-files).

## 3. BigQuery connector

**Billing**
- "To access BigQuery data in Data Studio, you must provide a Google Cloud project that has an associated [Google Cloud Billing account]" - connect-to-google-bigquery [NEEDS BIGQUERY BILLING]
- "BigQuery is a paid analytics platform. You might incur query processing or storage costs when you access BigQuery data through Data Studio reports." - connect-to-google-bigquery
- "BigQuery is a paid product and you will incur BigQuery usage costs when accessing BigQuery through Data Studio." - tutorial-create-a-bigquery-data-source
- Public data still bills: "To query public data, you must choose a billing project to pay for query processing costs." - connect-to-google-bigquery
- Free limits mentioned: "Projects organize your Google Cloud resources and determine where query costs are billed when your reports exceed BigQuery's free limits." - connect-to-google-bigquery
- Roles: "**BigQuery Data Viewer** (`roles/bigquery.dataViewer`)" and "**BigQuery Job User** (`roles/bigquery.jobUser`): Lets you run query jobs in the billing project." - connect-to-google-bigquery

**How queries are issued**
- "when Data Studio runs a query job, BigQuery writes the query results to a temporary table in the billing project." - connect-to-google-bigquery
- "Most data sources maintain a **live connection** to your data. Your data remains in the underlying dataset and is not imported into Data Studio except as needed to answer a specific request." - about-data-sources
- "When you view this report for the first time, Data Studio issues a query to fetch only the data that is needed to display the table." - manage-data-freshness
- Multi-day sharded tables: "When you create a chart from a multi-day table, Data Studio automatically queries only the last 28 days of data." - connect-to-google-bigquery

**Custom query**
- "The **CUSTOM QUERY** option lets you connect to your data by writing SQL ... Custom query syntax follows the [Standard SQL dialect]. To use the legacy SQL syntax, select **Use Legacy SQL**." - connect-to-google-bigquery
- Billing override: "The **Billing Project** setting lets you specify which Google Cloud project pays for custom query execution costs." - connect-to-google-bigquery

**Built-in parameters (exact names)**
- Table in use-parameters-in-a-custom-query: "`@DS_START_DATE` | Gets the beginning of the report date range." / "`@DS_END_DATE` | Gets the end of the report date range." / "`@DS_USER_EMAIL` | Gets the email address of the logged-in user." - use-parameters-in-a-custom-query
- No other built-in parameters are listed. Custom parameters: "You can use any parameters that you create in the Data Studio user interface inside your custom query." - use-parameters-in-a-custom-query
- Must enable: "In the **Parameters** section of the connection panel, enable the parameters that you want to use." and "In your query, use uppercase formatting when typing the parameter names." - use-parameters-in-a-custom-query
- Type/format: "Data Studio passes all parameter values as text strings. To handle parameter strings as calendar dates, numbers, or other data types, use an appropriate SQL conversion function, such as `PARSE_DATE`, `PARSE_TIMESTAMP`, or `CAST`." - use-parameters-in-a-custom-query
- Date format shown in the example: "WHERE creation_date > PARSE_DATE('%Y%m%d', @DS_START_DATE)" - use-parameters-in-a-custom-query (so the string is YYYYMMDD)
- Syntax: "replace a hard-coded value with an identifier that begins with the `@` character (for example, `@param_name`)." Multi-select: "Notice how `UNNEST` flattens the array list of multi-select parameter values" - use-parameters-in-a-custom-query
- Email consent: "If the viewer doesn't consent, all charts in the report that are based on this data source display an authorization error." - use-parameters-in-a-custom-query

**Partitioned tables**
- "Using partitioned tables helps your charts render more quickly while minimizing query costs." - connect-to-google-bigquery
- Checkbox name: "select the **Use** *fieldname* **as date range dimension** checkbox" - connect-to-bq-partitioned-tables
- "If the table doesn't require a partition filter in the BigQuery table, the **Use** *fieldname* **as date range dimension** option is cleared by default." - connect-to-bq-partitioned-tables
- "If the BigQuery table requires a **Partition filter** , then the **Use** *fieldname* **as date range dimension** checkbox is automatically selected and can't be cleared." - connect-to-bq-partitioned-tables
- "Charts using this data source will always have a **Default date range** filter applied. You can apply a custom date range, or you can use the **Auto** option to filter for the last 28 days." - connect-to-bq-partitioned-tables
- "Data Studio supports date partitions only when the **Partition by** option in BigQuery is set to **DAY**." - connect-to-bq-partitioned-tables
- Integer partitions: "you must explicitly filter on that field in a custom query. Otherwise, Data Studio will display an error." - connect-to-bq-partitioned-tables

**BigQuery sandbox**
- "The BigQuery sandbox lets you experience BigQuery without providing a credit card or creating a billing account for your project." - bq-sandbox [FREE]
- "You are granted the same free compute limit as the BigQuery [free tier] of 1 TiB of processed query data each month." - bq-sandbox
- "You are granted a lifetime limit of 10 GiB of storage. This quota is not refunded upon data deletion." - bq-sandbox
- "all [tables], [views], and [partitions] automatically expire after 60 days." - bq-sandbox
- Usability from Data Studio: [NOT STATED]. bq-sandbox never mentions Data Studio, and connect-to-google-bigquery says a project with a billing account is required. These two pages conflict for a learner; do not promise sandbox works with the Data Studio connector without testing it.

**Job labels / finding Data Studio jobs**
- "Every query that is sent from Data Studio to BigQuery includes the job label `requestor:looker_studio`." - bigquery-monitor (note: label value still says looker_studio after the rename)
- "You can inspect the exact SQL queries that are generated by Data Studio directly inside the [BigQuery Query History console]" - bigquery-monitor
- Chart dialog: "Hover over the chart and click the icon to open the **Powered by BigQuery** dialog" showing "Diagnostics including runtimes, bytes billed, and slot usage" - bigquery-monitor (only when "your data source uses owner credentials and you hold owner permissions on the underlying BigQuery project")
- A label like `looker_studio_report_id`: [NOT STATED].

**BigQuery cache vs Data Studio cache**
- BigQuery side: "When query results are retrieved from a cached results table, the job statistics property `statistics.query.cacheHit` returns as `true`, and you are not charged for the query." - bq-cached-results [FREE when cache hit]
- BigQuery cache lifetime: "typical cache lifetime is 24 hours, but the cached results are best-effort and may be invalidated sooner." - bq-cached-results
- Data Studio side ("memory"): "Data freshness works by temporarily storing in memory the queries and result generated by your reports." - manage-data-freshness
- Costs when Data Studio goes to BigQuery: "BigQuery users should be aware that the usual [query costs] apply whenever Data Studio queries the underlying project. This includes queries that bypass Data Studio's memory as well as manual and automatic data refreshes." - manage-data-freshness [NEEDS BIGQUERY BILLING]
- The two layers are documented on separate pages; no page states how they interact. Teach as two layers: Data Studio memory first, then BigQuery result cache.

**BI Engine (one line)**
- "**BigQuery BI Engine** is a fast, high-concurrency, in-memory analysis service built into BigQuery." - bigquery-performance; requires "an active BI Engine capacity reservation (`SIZE_IN_GB`)" (bigquery-performance) and "You incur costs for the reservation that you create for BI Engine capacity." - bq-bi-engine-intro [NEEDS BIGQUERY BILLING]

## 4. Data freshness and auto refresh

**Option values per connector** (table in manage-data-freshness; asterisk marks default)
- "| BigQuery | - Minutes: Every 1 to 50 minutes - Hours: Every 1 to 12 hours\* |" - manage-data-freshness. Default confirmed by Example 1: "a BigQuery data source with the default data freshness setting of 12 hours" - manage-data-freshness
- "| Google Sheets | - Every 15 minutes\* - Every 1 hour - Every 4 hours - Every 12 hours |" - manage-data-freshness (default 15 minutes)
- "| Google Analytics | - Every 1 hour - Every 4 hours - Every 12 hours\* |" - manage-data-freshness
- "| Amazon Redshift | - Minutes: Every 1 to 50 minutes - Hours: Every 1 to 12 hours\* |"; Spanner, Cloud Storage, and "MySQL, PostgreSQL, MS SQL Server, CloudSQL for MySQL" have the same minutes/hours range - manage-data-freshness
- "| Community connectors | Varies |", "| Other connectors | Varies |", "| Other Google ad and measurement products | Every 12 hours |" - manage-data-freshness
- Fixed rate: "Google marketing and measurement products, such as Google Ads, Google Analytics, Campaign Manager 360, Search Console, YouTube Analytics, and others, refresh every 12 hours. That rate can't be changed." - manage-data-freshness (note: this conflicts with the Google Analytics row offering 1/4/12 hours; flag it)
- File upload: not in the table. "File upload data sources behave in many ways like extracted data sources, except you can't update them automatically. You must import new data manually." - about-data-sources
- Extracts: "Most data source types have a data freshness option (the exception to this is extracted data sources)." - manage-data-freshness
- Sheets nuance: "Data Studio will automatically check for any changed data values and new rows every time a query is run on any report that uses the sheet." - connect-to-google-sheets

**What "cache" means, what invalidates it**
- "When Data Studio encounters a query that it has seen before and the data freshness threshold for the data source still applies, Data Studio serves the data that is needed by your report from its memory." - manage-data-freshness
- Invalidation: "Once a data source's freshness threshold has been exceeded, or a new, previously unstored query is issued, Data Studio fetches data from the underlying dataset." - manage-data-freshness
- Not guaranteed: "there is no guarantee that the data will be served from memory for the entire freshness interval." - manage-data-freshness
- Manual refresh resets: "When data is refreshed, Data Studio resets data freshness for every data source that is added to the report or to the specific component being refreshed." - manage-data-freshness
- Cooldown: "The cooldown period between data refreshes is one minute." - manage-data-freshness
- Viewer refresh needs a setting: "Report viewers can also refresh data if the **Viewer data refresh** option is enabled in [report settings]." - manage-data-freshness
- Embedded reports: "Viewers can't manually refresh the data in an embedded report." - manage-data-freshness
- Blends: "the data freshness setting will be the minimum refresh time for all the data sources that are included in the blend." - manage-data-freshness
- Per report: "Every report has its own data freshness settings." and reusable data sources "don't share data freshness settings" - manage-data-freshness
- Credentials matter: "For data sources that use Viewer's Credentials, each viewer of the report has their own data freshness settings." / "For data sources that use Owner's Credentials, all viewers of the report are governed by a single data freshness setting." - manage-data-freshness
- Cost tip: "To maximize efficiency in terms of query costs and performance, consider using a reusable data source and Owner's Credentials." - manage-data-freshness

**Does a new filter combination trigger a new query?** Yes.
- "Even though you're within the data freshness threshold, since this is a new query, Data Studio goes to the data source to fetch that data." - manage-data-freshness (Example 2, changing date range and filter)

**Report auto refresh**
- Tier: "**Data Studio Pro feature**" and "Your organization must have Data Studio Pro, and the report must be a [Pro report]" - manage-auto-refresh-for-a-report [PRO ONLY]
- Default: "Auto refresh is disabled by default on each report." - manage-auto-refresh-for-a-report
- Intervals: "Minutes: Every 5, 10, 15, or 30 minutes" / "Hourly: Every 1, 2, 4, 8, or 12 hours" / "Days: Once a day" - manage-auto-refresh-for-a-report
- "An auto refresh does not trigger a cache refresh. However, if there is no cached data available for a query, auto refresh triggers a new query to run." - manage-auto-refresh-for-a-report
- "If a report triggers an auto refresh more frequently than the data source triggers a data refresh, the report returns [cached results]" - manage-auto-refresh-for-a-report

## 5. Extract data

- "Extracted data sources can contain up to 100 MB of data. If your extract contains more than 100 MB of data, Data Studio will fail to extract and will display an error message." - extract-data-for-faster-performance
- "Extracted data sources can contain up to 750,000 rows. If your extract contains more than 750,000 rows, Data Studio will truncate the extract." - extract-data-for-faster-performance (teach: rows truncate silently-ish, size fails loudly)
- Field limit: [NOT STATED].
- Schedule: "(Optional) To automatically refresh your data, in the lower right, turn on **Auto update** and set an update schedule." - extract-data-for-faster-performance. The schedule options (daily/weekly/monthly) are [NOT STATED] in these files.
- Which connectors: "you select an existing data source of any type" - extract-data-for-faster-performance (any connector)
- Date range: "Date ranges are required by some connectors, such as Analytics, but are optional for other connector types." - extract-data-for-faster-performance
- Storage: "The extracted data is stored securely in Data Studio" - about-data-sources
- Requests go to snapshot: "Once created, data requests from your report go to this snapshot, not to the underlying dataset." - improve-performance
- Owner only to re-extract: "You must be the data source owner to see this option." - extract-data-for-faster-performance
- Free: [NOT STATED] explicitly for extracts. (Data Studio overall is "**no-cost**" per welcome; the extraction itself queries the source, cost of that run not stated.)
- VPC-SC caveat: "scheduled data extracts---don't work with datasets that are protected solely by IP-based access levels" - bigquery-security-governance (quoted with the source's own triple hyphen)

## 6. Upload CSV and Google Sheets limits

- "**Note:** Uploading data to Data Studio using file upload is free." - upload-csv-files [FREE]
- Limits, verbatim list: "1000 datasets per user" / "2GB total storage per user" / "100 uploads per dataset per day" / "100MB file size limit per dataset" - upload-csv-files
- Row limit for CSV: [NOT STATED].
- Appending: "You can upload multiple files to a dataset, as long as the column headers match. When you add new files, that data gets appended to the dataset." - upload-csv-files
- Duplicates: "Uploaded data is appended (added) to existing data, not merged with it. Data Studio does not remove duplicate records that may be shared across your CSV files." - upload-csv-files
- Structure change: "If you need to add or delete fields in an existing dataset, you must delete all the previously uploaded files before uploading files with the new structure." - upload-csv-files
- Storage location: "Your uploaded data is stored in Cloud Storage." - upload-csv-files
- Rollout: "**Important:** This feature is being released gradually. You might not see it right away." - upload-csv-files (applies to the new dataset UI)
- Header rules: "Contain only letters, numbers, or underscores." / "Be at most 128 characters long" - upload-csv-files
- Encoding: "Your upload file should be in UTF-8 encoding." - upload-csv-files
- Line breaks: "File upload does not support line breaks in your data even if these are escaped by quotes." - upload-csv-files
- Google Sheets: "A Google Sheets data source can connect to a single worksheet in a Google Sheet." - connect-to-google-sheets. Cell/row limits: [NOT STATED].
- Sheets: "The header row must be a **single row**." and "Data Studio does not support accessing files on Team Drive." - connect-to-google-sheets
- Sheets tip: "**Long is better than wide.**" - tutorial-create-a-google-sheets-data-source

## 7. Performance practices that change query count or cost

- Pause updates: "Pausing updates lets you edit your report while minimizing the number of data requests, potentially saving on query costs." - pause-report-updates; "Pausing updates only applies to your view of the report." - pause-report-updates
- Default behaviour: "By default, adding a component to a report or modifying a component's data settings causes Data Studio to request data." - pause-report-updates
- Freshness: "This option lets you balance your need for up-to-date information against report performance and potential query costs or quotas." - improve-performance
- "**Leverage caching**: Utilize Data Studio's data freshness settings to cache data and reduce direct queries to the source." - improve-performance
- Concurrency: "Data Studio itself does not impose hard limits on the number of concurrent users viewing reports." - improve-performance
- Materialize heavy views: "This avoids re-running the complex calculations for every request from Data Studio." - improve-performance
- Underlying data costs too: "You may incur query costs, if applicable, by viewing the underlying data." - view-underlying-data
- Storage Read API: "Data Studio automatically uses the Storage Read API when doing so improves query runtimes." - bigquery-performance
- Charts per page guidance, or "one chart = N queries": [NOT STATED] in these files. Closest: Example 1 says Data Studio "issues a query to fetch only the data that is needed to display the table" (manage-data-freshness), and freshness "applies to every data source in your report".

## 8. BigQuery pricing re-read

- `bq-pricing.txt` is a 404 page: "The requested URL /bigquery/pricing.md.txt was not found on this server." - bq-pricing
- On-demand price per TiB: [NOT STATED]. Minimum bytes billed per query/table: [NOT STATED]. Price region/date: [NOT STATED].
- Free tier, from another page: "the BigQuery [free tier] of 1 TiB of processed query data each month." - bq-sandbox [FREE up to the tier]
- Cached results not billed: "you are not charged for the query. Though you are not charged for queries that use cached results, the queries are subject to the BigQuery [quota policies]." - bq-cached-results [FREE]
- Cached storage: "You aren't charged for storing cached result tables, unlike permanent tables that incur [storage costs]" - bq-cached-results
- Action: re-download https://cloud.google.com/bigquery/pricing (the HTML page, not the .md.txt export) before writing any price figure.

## 9. Things a teacher must not get wrong

- Changing a filter or date range is a NEW query even inside the freshness window (manage-data-freshness Example 2). Freshness only saves money on repeats.
- BigQuery freshness default is 12 hours; Sheets default is 15 minutes (manage-data-freshness).
- Auto refresh is Pro only and does not bypass freshness: "An auto refresh does not trigger a cache refresh." (manage-auto-refresh-for-a-report).
- Viewer's credentials multiply cost: each viewer has their own freshness memory, so the same chart is queried per viewer (manage-data-freshness).
- Job label value is still `requestor:looker_studio`, not data_studio (bigquery-monitor).
- Parameters arrive as strings; date params need `PARSE_DATE('%Y%m%d', ...)` and must be enabled and typed in uppercase (use-parameters-in-a-custom-query).
- Partition support requires DAY partitioning on DATE/DATETIME/TIMESTAMP (connect-to-bq-partitioned-tables).
- Multi-day sharded tables default to the last 28 days (connect-to-google-bigquery).
- Extract: over 750,000 rows truncates, over 100 MB fails (extract-data-for-faster-performance).
- CSV append never dedupes; structure must match exactly (upload-csv-files).
- Viewing a report needs no Google Account (what-you-need); viewers cannot refresh embedded reports (manage-data-freshness).
- Copying a report drops embedded Owner's-credential data sources if you are not the credential owner (embedded-data-sources).
- Unsupported regions include "People's Republic of China\*" with "You may view but not create reports in this country." (what-you-need) - relevant for an Asia audience.
- Docs inconsistencies to flag rather than resolve: (a) Google Analytics freshness "can't be changed" vs 1/4/12 hour options; (b) who can edit a reusable data source's connection (credential owner vs Can Edit); (c) BigQuery sandbox (no billing) vs connector page (billing account required).

## Not found in these files

- Connector total count (none stated in available-connectors or elsewhere).
- Who owns a report as an asset (only credential ownership and CSV dataset ownership are stated).
- Any built-in parameter other than `@DS_START_DATE`, `@DS_END_DATE`, `@DS_USER_EMAIL`.
- A per-report job label such as `looker_studio_report_id` (only `requestor:looker_studio` is stated).
- Whether the BigQuery sandbox works with the Data Studio connector.
- Explicit statement of how Data Studio memory and the BigQuery result cache interact.
- Extract data: field limit, schedule option values (daily/weekly/monthly), and whether extracts are free.
- CSV upload row limit; Google Sheets cell/row limits.
- Charts-per-page guidance and number of queries per chart or page.
- BigQuery on-demand price per TiB, minimum bytes billed, price region or effective date (bq-pricing.txt is a 404 page).
