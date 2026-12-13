# Digest: credentials, sharing, governance, Pro, AI

Source set: official Data Studio (formerly Looker Studio) docs, read 2026-12-13 from local exports only (no web fetch).
URL pattern: https://docs.cloud.google.com/data-studio/<slug>. Exceptions: `pro-pricing-page.clean.txt` = https://cloud.google.com/looker-studio product page text; `blog-renamed.txt` = Google Cloud blog "Looker Studio is Data Studio" (published 2026-04-11 per page metadata).

Verdict tags: [FREE] = works in the no-cost product; [PRO ONLY] = docs mark it Data Studio Pro; [NEEDS BIGQUERY BILLING] = docs require a BigQuery billing project / jobs permission; [NOT STATED] = these files do not say.

Naming note for the whole course: the docs now say "Data Studio" everywhere, but IAM role IDs, audit log service names and some release notes still say "Looker Studio" (for example `roles/lookerstudio.proManager`, "Looker Studio Pro Manager"). Both names are correct depending on the date of the source.

---

## 1. Owner's vs viewer's vs service account credentials

### Definitions

- Owner's credentials: "Owner's Credentials uses the credentials of a specific person to authorize access to the dataset." (data-credentials-article) [FREE]
- Credential owner is not always the data source owner: "Data sources that use this credential type have a credential owner who may be be a different user than the data source owner." (data-credentials-article; the "be be" typo is in the source) [FREE]
- Short-form definition (glossary): "**Owner's credentials** uses the credentials of the data source owner to authorize access to the dataset." (data-credentials; same text in about-connectors-data-sources-and-credentials). Note the glossary says "data source owner" while the full article says "credential owner" who may differ. Teach the full-article version.
- Viewer's credentials: "This option requires each user of the data source (or reports that are built using the data source) to provide their own credentials to access the dataset." (data-credentials-article) [FREE]
- Service account credentials: "*Service Account Credentials* rely on a special type of Google Account that represents a non-human user, which can be authenticated and authorized to access data." (data-credentials-article) [NOT STATED as Pro; requires Workspace or Cloud Identity org, see below]

### Which connectors support each

- Service accounts, BigQuery only: "Service Account Credentials are available only for BigQuery data sources." (data-credentials-article)
- Service accounts, managed orgs only: "The **Service Account Credentials** option is available only for Google Workspace or Cloud Identity managed organizations." (data-credentials-article)
- Service accounts set up by an admin: "Service accounts must be set up by a Google Workspace or Cloud Identity administrator." (data-credentials-article)
- Owner's credentials, not universal: "If a data source supports Owner's Credentials, then **Owner's Credentials** is selected and you are the data credential owner by default." (data-credentials-article). The full list of connectors that support Owner's vs Viewer's credentials: [NOT STATED].
- Viewer's credentials with BigQuery triggers an email consent dialog: "When a viewer runs a report that is based on a BigQuery data source, Data Studio displays a dialog that asks for consent to collect their email address as part of [audit logging]" (data-credentials-article)
- Owner's credentials caveat on Drive-linked BigQuery external tables: "Owner's Credentials may not work correctly when you query BigQuery external tables that are linked to Google Drive, such as Google Sheets." (data-credentials-article)

### Who is billed for BigQuery queries under each

[NOT STATED]. None of the credentials files (data-credentials, data-credentials-article, about-connectors-data-sources-and-credentials) mention billing. Do not teach a billing rule from these files.

### Risk statement

- "**Important:** Before sharing a report or data source that uses Owner's credentials, be sure that you trust the person or persons with whom you share them." (data-credentials; also about-connectors-data-sources-and-credentials)
- Reassurance line: "**Note:** Using the Owner's Credentials option does not grant other people the right to access the dataset directly. The Owner's Credentials are never displayed or transmitted \"in the clear.\"" (data-credentials-article; quote marks around "in the clear" are in the source)
- Credentials outlive edit access: "Data sources that use your credentials continue to retrieve data even if you can no longer edit the data source." (data-credentials-article)
- Switching type can break viewers: "**Important:** Changing data source credentials may cause people who don't have access to the underlying dataset to see errors in reports." (data-credentials-article)
- Viewer's credentials side effect: "**Warning:** When you enable Viewer's Credentials for a data source, Data Studio won't render [hyperlinks] or [images] in dimensions from that data source." (data-credentials-article)

### Which is default

- Owner's is default where supported: "If a data source supports Owner's Credentials, then **Owner's Credentials** is selected and you are the data credential owner by default." (data-credentials-article) [FREE]
- Admins can change it: "**Note:** Cloud Identity and Google Workspace administrators can change the default credentials or disable the Owner's credentials option." (about-connectors-data-sources-and-credentials)

### Who can change credentials (docs disagree)

- Article: "Editors of a data source can update its credentials" and "Editors can become the new credential owner." (data-credentials-article); roles table lists "Change data source credentials" for Editor and Owner (roles-and-permissions).
- Glossary contradicts: "Data source editors can [refresh the fields], but they can't edit the [data source connection], or change the [data source credentials]." (editor-user-type)
- Teacher call: follow data-credentials-article and roles-and-permissions (both newer and more specific); flag the glossary as inconsistent.

### Other workarounds documented

- Service account as workaround when Owner's credentials are blocked by policy: "You can use Service Account Credentials as a workaround if your organization restricts the use of Owner's Credentials through Google Workspace policy" (data-credentials-article)
- Service account recommended for scheduled email behind VPC-SC: "**Use service account credentials (recommended)**" (schedule-automatic-report-delivery)

---

## 2. Filter by email address (row-level security)

- How it works: "When users consent to sharing their email address with that report, the underlying data source can use that to return only the data associated with that email address. This is known as \"row-level data security.\"" (filter-by-email-address) [FREE]
- Any data source: "Filtering by email is available for any kind of data source." (filter-by-email-address) [FREE]
- Data requirement: "To use filtering by email address, your underlying data must contain a field that stores the email address for your report viewers." (filter-by-email-address)
- Setup path: "Check the **Filter data by viewer email** checkbox." (filter-by-email-address)
- Sign-in required: "**Warning:** You must be signed in to a Google Account to view a report that uses email filtering." (filter-by-email-address)
- Even for public reports: "Viewers must sign in to view a report with email filtering applied, even if the report is shared publicly." (filter-by-email-address)
- Consent required: "Viewers must consent to providing their email address." (filter-by-email-address). Without consent, components "will show only the consent request. They won't show any data." (filter-by-email-address)
- Viewer's credentials required? [NOT STATED]. The page never ties email filtering to a credential type.
- @DS_USER_EMAIL: "In a BigQuery data source, you can filter by email address using the `@DS_USER_EMAIL` parameter in a custom query." (filter-by-email-address) [FREE for the parameter itself; BigQuery usage costs NOT STATED]
- Limits: "Your underlying dataset must contain the full email address of the viewers who will be accessing your report." and case sensitivity: "The case of the email addresses in your data must match the case in the users' accounts." (filter-by-email-address)
- Multiple emails per row: handled by blending, linked as "Use data blending to filter by multiple email addresses per row" (filter-by-email-address)
- In scheduled delivery: the filter-by-email page does not say Pro, but the scheduling page section is titled "Filter by recipient email address (Pro feature)" (schedule-automatic-report-delivery); release note 2023-07-13 "Pro feature: Filter by email address for scheduled reports" (release-notes). [PRO ONLY] for the schedule option. Not available for Chat or Slack: "**Note:** Filter by recipient email address isn't available for Chat schedules and Slack schedules." (schedule-automatic-report-delivery)

---

## 3. Sharing

### Roles

- Basic roles (all users): Viewer "Can view the report and interact with controls"; Editor adds "Can modify the report", "Can share the report"; Owner adds "Can delete the report or data source" and "Can make someone else the owner of the report or data source" (roles-and-permissions) [FREE]
- Roles do not control data visibility: "Roles and permissions don't govern who can actually see the data that is provided by a data source. This is governed by [data credentials]." (roles-and-permissions)
- No custom roles: "Note that Data Studio does not support custom roles." (roles-and-permissions)
- IAM propagation lag: "report content may temporarily be visible to users whose access has been removed." (roles-and-permissions)
- Share dialog wording: "**Can edit**: Users can edit the asset, create and edit schedules and alerts, and share the asset with others." and "**Can view**: Users can see the asset but can't edit or share it with others." (invite-others-to-your-reports)
- Contradiction: glossary says "Viewers can share the report or data source with other people, but only with **Can View** permission. This can be prevented by Editors and Owners." (viewer-user-type). The invite page (above) says viewers can't share. Flag; prefer the invite page.
- Who can share: "To share a report, you must have the Owner or Editor role for the report." (invite-others-to-your-reports)
- Pro extra permission: Pro users can grant Viewers "the **Can create schedules** permission" (invite-others-to-your-reports) [PRO ONLY]
- Reusable data sources are separate: "Sharing a report doesn't automatically share any reusable data sources that are added to that report." (invite-others-to-your-reports)
- Sharing cap: "You can share Data Studio and Data Studio Pro assets with a maximum of 1,500 *principals*." (invite-others-to-your-reports)

### Link sharing / public

- Standard user options (invite-others-to-your-reports) [FREE]:
  - "**Anyone on the Internet can find and view**"
  - "**Anyone on the Internet can find and edit**"
  - "**Anyone with the link can view**"
  - "**Anyone with the link can edit**"
  - "**Off - Only specific people can access**"
- Workspace restriction: "If you are a Google Workspace user, your link-sharing options may be restricted to users who are in your domain." (invite-others-to-your-reports)
- No login for public link: "No login is required for a user to view a report that is shared with [public link sharing]." (invite-others-to-your-reports)
- Editing always needs an account: "A Google account is always required to **edit** reports and data sources." (ways-to-share-your-reports)
- Embedded data source exposure: "**Important:** When you share a report using a public link, any embedded data sources within that report will also be accessible to anyone who has the link. To prevent viewers from accessing the data source, you should make the data source reusable instead of embedded." (invite-others-to-your-reports)
- Org sharing policies with Policy User (Pro): "For assets located in a team workspace or folder, Data Studio may use a *Policy User* to check for and enforce these sharing policies." (invite-others-to-your-reports) [PRO ONLY]
- Access requests: "For reports in the no-cost version of Data Studio, or Data Studio Pro reports in a user's Sandbox location, the request is sent to the report Owner." and "For reports in a Data Studio Pro team workspace, the request is sent to **all** Managers of that workspace." (invite-others-to-your-reports)

### Preventing editors from changing access; disabling download/copy

- Owner-only controls: "If you are the owner of the asset, you can also prevent someone you've shared with from:" sharing, changing access, "Copying or printing the report or data source." and "Exporting data from the charts in the report." (stop-sharing-your-reports-and-data-sources) [FREE]
- Checkbox text: "Prevent editors from changing access and adding new people." (stop-sharing-your-reports-and-data-sources)
- Checkbox text: "Disable options to download, print, and copy for viewers." (stop-sharing-your-reports-and-data-sources)
- Admin override: "**Note:** Admins can override this setting in the [Download Controls] section of the Google Admin console." (stop-sharing-your-reports-and-data-sources)
- Gemini Slides block (Pro context): sharing option "**Disable viewers from generating Google Slides with Gemini in Data Studio**" (add-slides-gemini) [PRO ONLY]

### Report publishing (draft vs published)

- "Report publishing lets editors work on a draft version of a report while viewers see the published version." (report-publishing)
- Default: "By default, viewers see changes in real-time." (report-publishing)
- Path: "Select **File \> Publishing settings**." then "Turn on **report publishing**." (report-publishing)
- Caveat: "**Important:** Similar edits to **reusable data sources** will appear in both the draft and published versions." (report-publishing)
- Tier: [NOT STATED]. The page carries no Pro banner; treat as available in the no-cost product but do not claim it explicitly.

### Stop sharing / delete

- Link off: set link sharing to "**Off - only specific people can access**" (stop-sharing-your-reports-and-data-sources) [FREE]
- After trashing: "People who can view or edit the asset can make a copy until you permanently delete it." (stop-sharing-your-reports-and-data-sources)

### Other share routes (ways-to-share-your-reports)

- Personal report link: "A personal report link creates a copy of your report that is only accessible to the person who opens the link." (ways-to-share-your-reports). Listed without tier there, but about-pro lists it under Pro: "Empower exploration with personal report links" (about-pro). Release note 2023-07-20: "Pro feature: Get a personal report link" (release-notes). [PRO ONLY]
- Data residency regional reports for non-Pro recipients: "Recipients without a Data Studio Pro subscription can open a shared report that's stored in a [data residency] region by using its regional link." (invite-others-to-your-reports)

---

## 4. Scheduled email delivery

- What it sends: "You can regularly send a PDF of your Data Studio report to yourself and your stakeholders by setting up a delivery schedule." (schedule-automatic-report-delivery) [FREE]
- Email contents: "Scheduled email delivery lets you regularly send an email with the report attached as a PDF file." (schedule-automatic-report-delivery)
- Who can create: "you must have [scheduling permissions] on the report, be an editor of the report, or be the owner of the report." (schedule-automatic-report-delivery)
- Number of schedules: "If you don't have Data Studio Pro, each report can have no more than one schedule. If you have Data Studio Pro, each report can have up to 200 schedules." (schedule-automatic-report-delivery) [FREE: 1 / PRO ONLY: 200]
- Frequency: "If you don't have Data Studio Pro, the highest frequency you can set a schedule is once per day. If you have Data Studio Pro, you can send a schedule up to once per hour." (schedule-automatic-report-delivery) [FREE: daily / PRO ONLY: hourly]
- Repeat options: "To create a personalized schedule for sending a report" ... "select **Custom**." (schedule-automatic-report-delivery)
- Recipients per schedule: "You can include no more than 50 recipient addresses." (schedule-automatic-report-delivery)
- Creator always included: "The person who created the schedule must be included in the recipient list." (schedule-automatic-report-delivery)
- Quotas (table, schedule-automatic-report-delivery): Individual "Daily email limit | 200" and "Monthly email limit | 800"; Google Workspace 500 / 3000; Data Studio Pro "Unlimited". Quote: "If you have Data Studio Pro, no such quotas apply."
- Preview pages: "Scheduled emails can include no more than 5 pages as a preview of the report. The attached PDF includes all selected pages." (schedule-automatic-report-delivery)
- Timezone: "The delivery schedule is based on your operating system's timezone. You can't change this inside Data Studio." (schedule-automatic-report-delivery)
- Pro-only extras: "You can select **Send now** only if you have Data Studio Pro." and "You can set a custom subject and message only if you have Data Studio Pro." (schedule-automatic-report-delivery) [PRO ONLY]
- "Owned by me" excluded from Pro features: "Any reports in the **Owned by me** folder are considered to be personal reports and will be subject to quotas." (schedule-automatic-report-delivery)
- Downgrade: "If you downgrade from Data Studio Pro to Data Studio, the oldest created email schedule remains active for each report. Additional schedules for that report become Inactive." (schedule-automatic-report-delivery)
- Google Chat: "You must be a Data Studio Pro user to schedule delivery using Chat." and "You can schedule delivery using Google Chat to a maximum of 10 individual users and 10 Chat spaces." (schedule-automatic-report-delivery) [PRO ONLY]
- Slack: "You must be a Data Studio Pro user to schedule delivery using Slack." and "For a single report, you can schedule delivery using Slack to a maximum of 5 Slack channels or 10 Slack users." (schedule-automatic-report-delivery) [PRO ONLY]
- Formatting: "When you schedule a report delivery, the content of the report, such as numbers, currency, and dates, appears using US English formatting, even if your Google Account is set to another language." (schedule-automatic-report-delivery)
- Sender identity: "The user who most recently edited a schedule, including toggling the **Active** switch, is the sender of the schedule." (schedule-automatic-report-delivery)
- Deleted schedules: "**Important:** You can't restore a deleted schedule." (schedule-automatic-report-delivery)
- Data residency effect: "For email delivery, PDF reports are not embedded in scheduled emails. Instead, the email will contain a link to a PDF which will be available for 30 days." (data-residency) [PRO ONLY context]

---

## 5. Embedding

- Any iframe host: "You can embed a report in any site or app that supports the HTML [iframe] tag." (embed-a-report) [FREE]
- Also Google Sites and oEmbed: "You can also embed in the new Google sites, and in any site that uses the oEmbed format." (embed-a-report)
- Public vs private: "If the report is shared publicly, then anyone viewing your page can see the embedded report." (embed-a-report)
- Sign-in for private: "If the report is shared with specific users, groups, or domains, then only those people can see the embedded report. These viewers must be logged into a Google account." (embed-a-report)
- Must use embed link: "**Note:** You must use the link generated by this dialog. You can't embed a report using the standard shareable link." (embed-a-report)
- Path: "Select **File \> Embed report**" then "Click **Enable embedding**" (embed-a-report)
- Viewer limits: "users can't edit, copy, or share the report, as there is no menu bar." (embed-a-report)
- Watermark: "Embedded reports always contain the Data Studio watermark and full-screen option. You can't remove these." (embed-a-report)
- Refresh: "Viewers can't manually refresh the data in an embedded report." (embed-a-report). Note: release note 2026-06-18 adds an editor-enabled "Viewer data refresh" option for reports generally; whether it applies to embedded reports is [NOT STATED].
- Bookmark links: "[Bookmark links] can't be used with embedded reports." (embed-a-report)
- Embed and credentials: [NOT STATED]. The embed page does not discuss credential types. Teach only the sharing rule above; the credential behaviour follows the data source settings in section 1 (inference, not a doc quote).
- Embed and email filtering: combine with section 2 quote "Viewers must sign in to view a report with email filtering applied, even if the report is shared publicly." (filter-by-email-address)

---

## 6. Ownership

- Free assets owned by individuals: "Data Studio content is owned by the person who created that content." (about-pro-content) [FREE]
- Owner leaves (free): "If you're using Data Studio in an organization, and the owner of some Data Studio content leaves the org, you may lose access to the content unless the original owner transfers that content to a new, active owner in your organization." (about-pro-content)
- Deleted user, 20-day window: "**Warning:** If you don't restore a deleted user account or transfer its no-cost Data Studio assets within 20 days of deletion, Data Studio permanently deletes the assets." (transfer-ownership)
- Deletion hides assets: "In the no-cost version of Data Studio, deleting a user hides their assets from all views (including **Trash**) and blocks access by direct link." (transfer-ownership)
- Transfer prerequisite: "Before you can make someone else the owner of an asset, you must first [share that asset with the new intended owner]." (transfer-ownership)
- One-way: "Once the new owner is assigned, you won't be able to transfer ownership again, even back to yourself." (transfer-ownership)
- Same domain: "You can transfer ownership only within your domain." (transfer-ownership). Standard users: "For standard users (who aren't Google Workspace or Cloud Identity users), transfer ownership to another standard user." (transfer-ownership)
- CSV uploads: "You can't transfer ownership of [CSV file upload data sources] to another user. File upload data sources must be recreated by the new owner." (transfer-ownership)
- Credentials survive transfer: "When you transfer ownership of a data source, the data credentials remain intact." (transfer-ownership)
- Claiming step: "Transferring ownership is a 3 step process" ending "The new owner \"claims\" (transfers their credentials to) the data source by reconnecting it." (complete-data-source-ownership-transfer)
- Admin transfer gotcha: "**Note:** Asset ownership transfer doesn't update the data source credential owner. Data sources that use owner's credentials from the deleted account stop loading data because the credential owner isn't active." (transfer-ownership)
- Pro content owned by org via project: "Pro content is owned by your organization through a Google Cloud project." (pro-subscription-overview) [PRO ONLY]
- Pro survives departures: "Data Studio Pro content, on the other hand, is owned by your organization. That content will continue to work even if the creator of that content leaves the organization." (about-pro-content) [PRO ONLY]
- Sandbox visibility: "However, organization administrators and project owners can see the content within your Sandbox." (about-team-workspaces) [PRO ONLY]

### Team workspace roles (exact names)

Exact names: Viewer, Contributor, Content manager, Manager. [PRO ONLY]
- "**Viewers** can view all assets and folders in the workspace." (about-team-workspaces)
- "**Contributors** can view and modify all the assets in the workspace." (about-team-workspaces)
- "**Content managers** have all Contributor capabilities and can also rename folders and remove assets to the Trash." (about-team-workspaces)
- "**Managers** have complete control over the assets in the workspace and can add, remove, and define roles for all the members of the workspace." (about-team-workspaces)
- At least one Manager: "A workspace must have at least one Manager." (roles-and-permissions)
- Capitalisation varies: about-pro writes "Manager, Content Manager, or Contributor" (capital M, and omits Viewer); roles-and-permissions writes "**Content manager**". Use "Content manager" (the roles table).
- Pro admin IAM roles (separate from workspace roles): "Looker Studio Pro Manager (`roles/lookerstudio.proManager`)" and "Project Lien Modifier (`roles/resourcemanager.lienModifier`)" (about-pro-roles-and-permissions)

---

## 7. Data Studio Pro

### Feature list as documented (about-pro, section headings verbatim)

[PRO ONLY] for all of the following:
1. "Own your organization's content"
2. "Collaborate at scale with team workspaces"
3. "Automate report delivery" (quote: "you can add up to 200 delivery schedules to a report and deliver reports to Google Chat and Slack. You can also set up alerts")
4. "Empower exploration with personal report links"
5. "Security and compliance" (CMEK, customer-managed storage, data residency)
6. "Looker mobile app"
7. "Get help with Cloud Customer Care"
8. "Gemini in Data Studio" (quote: "Gemini in Data Studio provides AI assistance to help Data Studio Pro users ask questions about their data, create calculated fields by using natural language prompts, and add Data Studio content to a Slides presentation.")

Also Pro per other pages: Cloud Audit Logs (audit-logging banner), data residency (data-residency banner), organizational sharing policies / Policy User (invite-others-to-your-reports banner), unlimited email quotas, Send now, custom subject, hourly schedules (schedule-automatic-report-delivery).

Note: about-pro's Gemini line ("ask questions about their data") predates the 2026 change that made new Conversational Analytics available to all users (see section 8).

### Price snapshot (pro-pricing-page.clean.txt)

- Exact: "$9 per user per project per month" (pro-pricing-page.clean.txt) [PRO ONLY]
- Context line in the same table: "Data Studio Pro (Project subscription) Department level reports and visualizations with Google Cloud support and system administration." (pro-pricing-page.clean.txt)
- Price varies: "Pricing per user per month for Data Studio Pro varies depending on the length of the customer’s subscription." (pro-pricing-page.clean.txt; curly apostrophe is in the source)
- Free tier: "Data Studio is available at no charge for creators and report viewers." (pro-pricing-page.clean.txt) [FREE]
- Docs defer price to marketing page: "For Data Studio Pro pricing, [visit our Marketing page]" (pro-subscription-overview)

### Trial

- "You can try Data Studio Pro in your organization at no cost for 30 days." (about-pro)
- "There is no limit to the number of users that you can add to your trial subscription." (about-pro)
- Auto-billing: "After the 30-day trial, billing will begin automatically." (about-pro)

### Subscription types and licenses

- Self-service eligibility: "Data Studio Pro is available as a self-service upgrade for Google Workspace or Cloud Identity organizations." (pro-subscription-overview)
- Licenses billed whether used or not: "You'll be billed monthly for the number of Pro licenses in the subscription, regardless of whether or not those licenses are used." (pro-subscription-overview)
- MAU: "Billing is based on the number of monthly active users of Data Studio Pro." and "MAU subscriptions are available only for large organizations, and they require a [Google Cloud sales specialist] to set them up." (pro-subscription-overview)
- One project per subscription: "Every Data Studio Pro subscription is associated with one (and only one) Google Cloud project." (pro-subscription-overview)
- Viewers need no license: "Users who only need to view reports that are created within a Data Studio Pro environment don't require a Pro license." (pro-subscription-overview)
- Who needs a license: "each user who needs to create, edit, or manage content within Pro workspaces requires one Pro license." (pro-subscription-overview)
- Purchase routes (blog): "Pro licenses can be purchased directly from the Google Cloud console or the Google Workspace Admin Console." (blog-renamed). Release note 2026-02-05: "You can purchase a Looker Studio Pro subscription from the Google Workspace Admin console." (release-notes)

### Pro support

- "To receive technical support for Data Studio Pro issues, you'll need both a Google Cloud support plan and a Data Studio Pro subscription." (about-pro)
- Free users: "Users of no-cost Data Studio can report issues in the [Data Studio Community]" (troubleshooting-gemini)

### Audit logging tier

- [PRO ONLY]: audit-logging page carries "**Data Studio Pro feature**" banner; content: "Cloud Audit Logs for Looker Studio let you track administrative and data-access operations on your resources" (audit-logging)
- Query: `protoPayload.serviceName="datastudio.googleapis.com"` (audit-logging)
- Released: 2025-11-06 "Pro feature: Cloud Audit Logs" / "Looker Studio Pro logs are now available in the Logs Explorer within the Google Cloud console." (release-notes)
- Cost: page links "Cloud Logging pricing summary" (audit-logging); actual cost [NOT STATED].

### Report usage measurement tier

- Uses Google Analytics 4: "To begin measuring your Data Studio report usage, follow these steps to add your Google Analytics 4 (GA4) measurement ID to a report" (measure-report-usage)
- GA described as free: "Google Analytics is a free digital analytics service" (measure-report-usage)
- One ID: "Your reports can have only one Google Analytics 4 measurement ID." (measure-report-usage)
- Tier: no Pro banner on the page. [NOT STATED explicitly; no Pro gate shown]

### Data residency (Pro)

- Only at subscription creation: "You can enable data residency only when you create a new subscription." (data-residency) [PRO ONLY]
- Regions (data-residency table): `asia-east1` Taiwan, `europe-west4` Netherlands, `southamerica-west1` Santiago, `us-central1` Iowa, `us-east4` Northern Virginia.
- Downgrade risk: "regionalized assets will be deleted after a 30-day grace period" (data-residency)

---

## 8. Gemini in Data Studio and Conversational Analytics

### Status and cost (Gemini in Data Studio)

- "**Note:** Gemini in Data Studio Preview features are available at no additional cost for a limited time only. At the end of this Preview period, you may be required to purchase Gemini in Data Studio features for an additional fee." (gemini-overview)
- Pro only: "When Gemini in Data Studio is enabled for a Data Studio Pro subscription, users under that subscription can perform the following tasks" (gemini-overview) [PRO ONLY]
- Workspace-purchased Pro excluded: "Gemini in Data Studio isn't supported for Data Studio Pro subscriptions that are purchased from the Google Workspace Admin console." (enable-and-disable-gemini-in-data-studio)
- Language: "Gemini in Data Studio supports English-language prompts and responses only." (troubleshooting-gemini)
- Supported regions for Gemini: [NOT STATED].
- Accuracy caution (all AI pages): "As an early-stage technology, Gemini for Google Cloud products can generate output that seems plausible but is factually incorrect." (create-calculated-fields-gemini and others)

### Feature by feature

| Feature | Exists? | Tier | Status | Evidence |
|---|---|---|---|---|
| Calculated fields with Gemini ("Help me write") | Yes | [PRO ONLY] | Preview | "You must be a user under a [Data Studio Pro subscription]" (create-calculated-fields-gemini); "**Create calculated fields by using natural language** ... \[Preview\]" (gemini-overview) |
| Generate / add to Google Slides (with per-chart text summaries) | Yes | [PRO ONLY] | Preview | "You must be a user under a [Data Studio Pro subscription]" (add-slides-gemini) |
| Standalone "report summaries" feature | Not found | [NOT STATED] | [NOT STATED] | Only summaries documented are per-chart text in Slides: "generates a textual summary of each chart" (add-slides-gemini) |
| Conversational Analytics, new experience | Yes | [FREE] (all users) but [NEEDS BIGQUERY BILLING] | GA (2026-07-30) | "Available to all Data Studio users" (conversational-analytics-overview); "Conversational Analytics in Data Studio is now generally available." (release-notes) |
| Conversational Analytics, legacy experience | Yes (transitional) | [PRO ONLY] | [NOT STATED] | "Available only to users of a Data Studio Pro (née Looker Studio Pro) subscription, with Gemini in Data Studio (née Gemini in Looker) enabled" (conversational-analytics-overview) |
| Code Interpreter | Yes | [PRO ONLY] + Gemini enabled | Preview per 2025-07-25 note; current GA status [NOT STATED] | "Use of the Code Interpreter requires that [Gemini in Data Studio is enabled] for a Data Studio Pro subscription." (conversational-analytics-overview) |
| Data agents | Yes | New: created in BigQuery, chat in Data Studio; Legacy: created in Data Studio (Pro) | Sharing BigQuery agents to Data Studio announced "Available in preview" 2026-04-16 (release-notes) | "You cannot create data agents within Data Studio." (conversational-analytics-overview) |

### Calculated fields with Gemini, details

- Role: "To create calculated fields, users must be assigned an [Editor] role." (gemini-overview)
- Data source setting: "[Field Editing in Reports] must be enabled in the data source." (create-calculated-fields-gemini)
- Limitation: "Data Studio won't suggest [parameters] or a [NATIVE_DIMENSION] when it suggests a calculated field." (create-calculated-fields-gemini)
- What is sent: the prompt, the formula being changed, and "The schema of the underlying data source" (create-calculated-fields-gemini)

### Slides with Gemini, details

- "Data Studio inserts the report charts as images, generates a textual summary of each chart, and inserts the summaries as text elements." (add-slides-gemini)
- API needed: "The [Gemini for Google Cloud API] must be enabled in your Google Cloud project." (add-slides-gemini)
- Permissions: "users must be assigned a Viewer or Editor role in Data Studio and have the [Editor or Owner] permission level for the Slides presentation." (gemini-overview)
- No summaries for blends: "Summaries won't be generated for visualizations that are based on [blends]." (add-slides-gemini)
- Row minimum (doc disagrees with itself): "Summaries won't be generated for visualizations with fewer than three data rows" vs error table "Data Studio requires at least four rows of data to generate a summary." (add-slides-gemini). Tell learners "at least four rows" is the safe rule.
- Timeout: "Summary generation may time out for reports with more than 75 visualizations." (add-slides-gemini)
- Previews expire: "Data Studio deletes slide previews after 24 hours, or if you close the **Gemini** panel." (add-slides-gemini)

### Admin enable / disable

- Where: "click settings **User settings** and select the **Gemini settings** tab." (enable-and-disable-gemini-in-data-studio)
- Who (self-service): "you must be assigned a role that contains the `lookerstudio.pro.manage` IAM permission for the Google Cloud project that you use for your Data Studio Pro subscription." (enable-and-disable-gemini-in-data-studio)
- Who (MAU): "you must be assigned a role that contains the `Manage Data Studio Settings` Workspace privilege" (enable-and-disable-gemini-in-data-studio)
- Default on: "Gemini in Data Studio is enabled by default for all Data Studio Pro subscriptions that are created on or after June 3, 2025." (enable-and-disable-gemini-in-data-studio)
- Default off when cancelled: "Gemini in Data Studio is disabled by default for Google Cloud projects that are associated with a canceled Data Studio Pro subscription." (enable-and-disable-gemini-in-data-studio)
- Preview gate: "**This setting must be enabled to allow users to access the Gemini features that are in Preview.**" (enable-and-disable-gemini-in-data-studio, about Trusted Tester features)
- Code Interpreter toggle: "This setting can be enabled only when the **Enabled** setting is on for Gemini in Data Studio." (enable-and-disable-gemini-in-data-studio)
- Optional data use consent: "**Enable Trusted Tester Data Use** : When this setting is enabled, you consent to your data being used by Google" (enable-and-disable-gemini-in-data-studio)

### Conversational Analytics, details

- Does not need Gemini in Data Studio: "Conversational Analytics is a chat with your data feature powered by [Gemini for Google Cloud] that doesn't require Gemini in Data Studio to be enabled." (gemini-overview)
- New experience data sources: "Supported data sources | CSV, Sheets, Looker, BigQuery data sources or agents | BigQuery data agents" (conversational-analytics-overview, legacy column then new column)
- New experience: "All conversations happen with a [data agent] that was built in BigQuery and published to Data Studio." (conversational-analytics-data)
- Legacy sources: "Looker Explores", "BigQuery tables", "Google Sheets", "CSV files in Data Studio" (conversational-analytics-setup, Legacy tab)
- Looker not in new: "**Important:** Looker data sources aren't supported in the [new Conversational Analytics experience]." (conversational-analytics-data)
- BigQuery permissions [NEEDS BIGQUERY BILLING]: "The `bigquery.jobs.create` IAM permission on the billing project" and "The `roles/bigquery.dataViewer` IAM role on the project, dataset, or table that is being queried" (conversational-analytics-setup)
- Needs a Cloud project: "To use Conversational Analytics in Data Studio, you must have access to a Google Cloud project." (conversational-analytics-setup)
- No migration: "you won't be able to migrate your legacy conversations or data agents to the new Conversational Analytics experience." (conversational-analytics-overview)
- Limits: "Conversational Analytics can return a maximum of 5,000 rows per query." (Looker sources) and "You can converse with only one BigQuery table at a time." (conversational-analytics-data)
- Not supported questions: "Prediction and forecasting" and "Advanced statistical analysis, including correlation and anomaly detection" unless Code Interpreter is on (conversational-analytics-data)
- Charts not addable to reports: "While you can't directly add a chart to a Data Studio report, you can manually recreate the visualization in your report." (conversational-analytics-data)
- Multi-region agents: "Conversational Analytics in Data Studio now supports multi-region BigQuery data agents." (release-notes, 2026-06-01). Specific supported region list: [NOT STATED].
- Leftover wording: CA pages still carry "**Note:** Gemini in Data Studio features are in preview with limited support." (conversational-analytics-overview), which conflicts with the 2026-07-30 GA note. Treat CA (new) as GA per release notes.
- Billing for CA itself: [NOT STATED]. Only the BigQuery billing-project permission is documented.

---

## 9. Release notes, 2026 entries that matter (release-notes)

| Date | Entry (verbatim heading or line) | Why it matters |
|---|---|---|
| 2026-01-15 | "Show and hide individual charts and components" | Viewer-visibility control |
| 2026-02-05 | "Looker Studio Pro for Google Workspace" / "You can purchase a Looker Studio Pro subscription from the Google Workspace Admin console." | New Pro purchase route (but no Gemini on this route, per enable-and-disable-gemini-in-data-studio) |
| 2026-02-05 | "Now displaying Conversational Analytics reasoning" | CA transparency |
| 2026-02-12 | "Pro feature: Change the billing account" | Pro admin |
| 2026-03-06 | "Correction: CSV connector enhancement available to all users" | Was announced Pro, now free |
| 2026-04-16 | "We've rebranded Looker Studio as Data Studio." | Rename (welcome page: "In April 2026, the Looker Studio product name returned to its original name: Data Studio.") |
| 2026-04-16 | "Gemini in Looker is now Gemini in Data Studio." | AI rename |
| 2026-04-16 | "Share your BigQuery data agents to Data Studio" (preview) | Agents now built in BigQuery |
| 2026-04-16 | "Conversational Analytics is now available to all Data Studio users." and "Conversational Analytics no longer requires that Gemini in Data Studio (formerly, Gemini in Looker) is enabled." | CA moves out of Pro-only |
| 2026-04-16 | "Pro feature: Manage sharing policy for assets in team workspaces" | Policy User |
| 2026-06-01 | "Regionalization in CA in Data Studio" | Multi-region BigQuery agents |
| 2026-06-11 | "Pro feature: Security and compliance enhancements" (CMEK, customer-managed storage, data residency) | Pro security |
| 2026-06-18 | "Viewer data refresh" | Editors can let viewers refresh |
| 2026-07-30 | "Conversational Analytics is generally available" | CA GA |
| 2026-07-30 | "Email notifications when sharing Conversational Analytics data agents" | Agent sharing |
| 2026-11-05 | Blends gain "**Union** merge operator" | Not governance but a big 2026 change |

Pricing changes in 2026 release notes: [NOT STATED] (no pricing entry found). Relevant 2025 context: 2025-06-03 "Pro feature: Gemini in Looker is enabled by default"; 2025-07-25 "Pro feature: The Code Interpreter is now available in Preview"; 2025-09-11 "[Pro feature] Number of scheduled reports increased to 200"; 2025-11-06 "Pro feature: Cloud Audit Logs"; 2025-12-05 "Pro feature: Schedule hourly report delivery and alerts".

Rename domain: "The product URL is <https://datastudio.google.com/>." and "[lookerstudio.google.com] will automatically redirect to the new domain." (welcome). Blog: "All existing reports, data sources, assets and users will be transitioned to the new experience with no action on your part." (blog-renamed)

Blog positioning line: "Data Studio continues to offer powerful, no-cost individual analysis and visualization, serving as the on-ramp for creating and sharing ad-hoc reports, transforming data to an interactive dashboard in minutes." (blog-renamed)

---

## 10. Things a teacher must not get wrong

1. Roles are not data access. Credentials decide who sees data: "Roles and permissions don't govern who can actually see the data that is provided by a data source." (roles-and-permissions)
2. Owner's credentials is the default where supported, and it lets anyone with report access see data through your login. Teach the risk line verbatim (section 1).
3. Service accounts are BigQuery only and need a Workspace or Cloud Identity org; never present them as a general option.
4. BigQuery query billing per credential type is NOT in these docs. Do not state who pays.
5. Public link plus embedded data source = the data source is exposed. Use reusable data sources for public reports.
6. Email filtering forces sign-in even on public reports, and email case must match.
7. Free scheduling = 1 schedule per report, max daily, 50 recipients, 200/day and 800/month (individual). Pro = 200 schedules, hourly, unlimited quota, Chat and Slack.
8. Pro features do not apply to content in "Owned by me", even for Pro users. Content must be in a team workspace or Sandbox.
9. Ownership transfer is one-way, same domain only, and CSV upload sources cannot be transferred. Deleted users' free assets are deleted after 20 days.
10. Team workspace role names: Viewer, Contributor, Content manager, Manager (no "Owner" or "Editor" at workspace level).
11. Pro viewers need no license; creators/editors in Pro workspaces do. Licenses are billed even if unused.
12. Price: quote "$9 per user per project per month" as a snapshot from the product page (read 2026-12-13), together with "varies depending on the length of the customer’s subscription".
13. Pro trial is 30 days and converts to paid automatically.
14. Gemini in Data Studio (calculated fields, Slides) is Pro only, Preview, English only, and not available on Workspace-purchased Pro. It may become a paid add-on after Preview.
15. Conversational Analytics (new) is available to all users and GA since 2026-07-30, but works only with BigQuery data agents built in BigQuery, and needs BigQuery job permission on a billing project. Code Interpreter still needs Pro plus Gemini enabled.
16. Do not invent a "report summary" or "formula assistant" feature beyond what is documented: the documented items are "Help me write" calculated fields and per-chart summaries in generated Slides.
17. Support for Pro needs BOTH a Google Cloud support plan and a Pro subscription.
18. The rename is April 2026 (blog dated 2026-04-11, release note 2026-04-16). Older material, IAM roles and audit logs still say "Looker Studio".

---

## Not found in these files

- Who is billed for BigQuery queries under Owner's, Viewer's, or Service account credentials.
- A full list of connectors that support Owner's vs Viewer's credentials.
- Whether email filtering requires Viewer's credentials.
- Tier label for report publishing and for report usage measurement (no Pro banner, but no explicit "free" statement either, except GA itself described as free).
- How embedding interacts with credential types.
- Supported regions for Gemini in Data Studio; supported region list for Conversational Analytics beyond "multi-region BigQuery data agents".
- Current launch stage (Preview vs GA) of the Code Interpreter after 2025-07-25.
- Launch stage of the legacy Conversational Analytics experience and its retirement date.
- Any price or billing for Conversational Analytics or Gemini features (beyond "may require an additional fee" after Preview).
- Any 2026 pricing change in the release notes.
- Pro price for MAU subscriptions, discounts by term length (only "varies depending on the length of the customer’s subscription").
- A standalone "report summaries" Gemini feature.
- Cost of Cloud Audit Logs (only a link to Cloud Logging pricing).
