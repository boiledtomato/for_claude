# Zscaler Help — ZIA — Internet & SaaS (part 7)

Source: https://help.zscaler.com / help.zscaler.com
Generated: 2026-12-14 18:01 UTC
Articles in this file: 95

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-assets-report-assets-with-incidents","lastmod":"2026-11-30T03:43Z","nid":"1401971"} -->
## Understanding the Assets Report: Assets with Incidents

- Source: https://help.zscaler.com/zia/understanding-assets-report-assets-with-incidents
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Dashboard & Analytics > Reports > SaaS Security > Understanding the Assets Report: Assets with Incidents
- Last modified: 2026-11-30T03:43Z
- Summary: Information about the Assets with Incidents page, which is part of the Assets Report. It provides a comprehensive view for each selected application and tenant in the main report page.

When you click to further analyze an application or tenant in the main [Assets Report](https://help.zscaler.com/zia/saas-assets-report) page, you are redirected to the Assets with Incidents page, which provides a comprehensive view of each selected application and tenant. The filters are preset to the application or tenant, and time frame you choose to further analyze, but you can click **Clear** to reset the filtersat any time. You can also go back to the main Assets Report page by clicking the **SaaS Security Assets**link next to the page's title.

For GitLab and Bitbucket, file-deletion behavior differs from other apps. Deleting a file from the repository does not remove the file from the Assets with Incidents page. The original asset entry remains visible, and the delete event is logged as a new transaction in [SaaS Security Insights Logs](https://help.zscaler.com/zia/about-saas-security-insights-logs). The delete transaction is not linked to the original asset because its File ID and File Source Location differ from the original file.

To view your assets with incidents:

1. Select the individual **Application** you’d like to analyze.
2. Select which **Tenant** you’d like to analyze. You can choose **All Tenants** or specific ones. You can also search for tenants.
3. Select to view a **Current Scan**, a **Previous Scan**, or **All Scans**.
4. Select to view the scans for a particular time frame. You can choose to view scans for the current day, the current week, the last 24 hours, the last 7 days, or choose a custom time frame.
5. Once you select your **Application**, **Tenant**, **Scan**, and scan time, click **Apply** to update the page with your selections. You can click **Reset** at any time.
6. You can export the data.

[Image: The filters and export button in the Assets with Incidents page, which is part of the SaaS Assets Report]

## Collaboration Applications and Tenants

The following tabs and advanced filters appear on your generated page:

- Messages
- Senders
- Show Advanced Filters

## CRM Applications and Tenants

The following tabs and advanced filters appear on your generated page:

- Objects
- Owners
- Collaborators
- Show Advanced Filters

## Email Applications and Tenants

The following tabs and advanced filters appear on your generated page:

- Email Messages
- Senders
- Recipients
- Show Advanced Filters

## File Sharing Applications and Tenants

The following tabs and advanced filters appear on your generated page:

- Files
- Owners
- Collaborators
- Show Advanced Filters

## Gen AI Applications and Tenants

The following tabs and advanced filters appear on your generated page:

- Messages
- Senders
- Show Advanced Filters

## ITSM Applications and Tenants

The following tabs and advanced filters appear on your generated page:

- Objects
- Owners
- Collaborators
- Show Advanced Filters

## Source Code Repository Applications and Tenants

The following tabs and advanced filters appear on your generated page:

- Objects
- Owners
- Collaborators
- Show Advanced Filters

## Public Cloud Storage Applications and Tenants

To enable Amazon S3, Google Cloud Platform, and Microsoft Azure for your organization, contact your Zscaler Account team.

The following tabs and advanced filters appear on your generated page:

- Objects
- Owners
- Collaborators
- Show Advanced Filters

You can select to view one of the following tiles:

- Messages with Incidents Matching a Rule
- Messages with DLP Violation
- Messages with Malware
- Messages with External Collaborators
- Externally Sent Messages with DLP Violation
- Quarantined Messages

See image.

Each tile has the following columns:

- **File Name**: The name of the file.
- **Message ID**: The message ID of the file.
- **Last Scan Time**: The last time, by time and date, a file was scanned. You can sort this column.
- **File MD5**: The MD5 hash of the file.
- **File Size**: The size of the file.
- **Workspace Name**: The workspace name for the collaboration application.
- **Internal Recipients**: The recipients within your organization.
- **External Recipients**: Therecipients outside your organization.
- **Run ID**: The ID of the run. A run is when a scan is stopped and started. Every run is identified and tracked with a run ID.
- **Collaboration Scope**: The collaboration scope and permissions for the SaaS application tenant files (e.g., External Collaborators - Edit). This column is currently only available for MS Teams.
- **Remediation Action**: You can take the following remediation actions when you click on the ellipsis:
  - **View Scan History**: You can view the scan history. You'll be redirected to the [SaaS Security Insights Logs](https://help.zscaler.com/zia/saas-security-insights-logs) page.
  - **Quarantine**: You can quarantine a message or file that is malware-reported, with incidents, or DLP violations.
  - **Remove**: You can permanently remove a message or file that is quarantined, malware-reported, with incidents, or DLP violations. When you select **Quarantine** or **Remove** as a remediation action, it appears as a separate incident entry. The new entry has the most current Last Scan Time value, and the Action category is updated to reflect the remediation action you selected.
  - **Restore**: You can restore a quarantined message or file that is malware-reported, with incidents, or DLP violations (for Slack only).
- **File Type**: The type of file (e.g., CSV, TXT, etc.).
- **Severity**: The severity level of the incidents detected by the Data at Rest Scanning DLP policy.
- **Shared Channel Hostname**: The hostname of the Slack, Webex Teams, Microsoft Teams, or Zoom shared channel.
- **Channel Name**: The name of the Slack, Webex Teams, Microsoft Teams, or Zoom channel.
- **SHA**: The secure hash algorithm (SHA).
- **Sender**: The sender of the file.
- **Scan ID**: The ID of a scan. Every scan that is defined in the Historic Scan Configuration has a unique identifier associated with it.
- **Non-Provisioned Owner**: The file owners (inside or outside your organization) that are not provisioned to the Internet & SaaS (ZIA) services.

When a non-provisioned file owner within your organization is later provisioned to the Internet & SaaS services, the service begins to log the file owner under the **User**column.

- **Owner**: The owner of the file.
- **DLP Dictionary**: The [DLP dictionary](https://help.zscaler.com/zia/about-dlp-dictionaries) that was triggered.
- **DLP Engine**: The [DLP engine](https://help.zscaler.com/zia/about-dlp-engines) that was detected.
- **Document Type**: The type of document uploaded or downloaded during the transaction.
- **Rule Name**: The name of the rule that triggered the session or aggregated sessions.
- **Advanced Threat Category**: The detected viruses and spyware for a specific advanced threat category (e.g., Trojan).
- **Threat Super Category**: The detected viruses and spyware for a specific super threat category (i.e., Malware, Sandbox, Spyware, and Virus).
- **Policy Type**: The type of policy that took action (e.g., DLP).
- **Download Time**: The download time, in milliseconds, of the file.
- **Threat Name**: The name of the threat.
- **Action**: The Data at Rest Scanning DLP policy rule action.
- **Label**: The Microsoft Information Protection (MIP) label applied to the asset.
- **Accessibility Flag**: A multivalue flag that provides the accessibility information of the asset.
  - **Accessible by MS Copilot**: Indicates if the asset is accessible by Microsoft Copilot.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Messages tab in the Collaboration app category in the Assets with Incidents page]

For each email message, you can click **See Scan History**; you're redirected to the [SaaS Security Insights Logs](https://help.zscaler.com/zia/saas-security-insights-logs) page.

[Image: The Messages tab in the Collaboration app category]

You can select to view one of the following tiles:

- Senders Affected with Incidents Matching a Rule
- Senders of Messages with DLP Violations
- Senders of Messages with Malware

See image.

Each tile has the following columns:

- **Sender**: The sender of the message.
- **Number of Messages with Incidents**: The number of messages that contain incidents.

You can click on a number, and the **Messages with Incidents - Senders** window appears for that particular owner. In the **Messages with Incidents - Owners window**, the columns shown are the same ones in the **Senders** tab.

Hover over the **Column Menu** icon on the top right of the table to customize these columns by checking and unchecking the ones you want to view or hide on the page and arranging them in the order you want to view them. You can also search for columns. You can export the list.

- **Number of External Recipients**: The number of recipients outside your organization.
- **Number of Internal Recipients**: The number of recipients within your organization.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Senders tab in the Collaboration app category in the Assets with Incidents page]

[Image: The Senders tab in the Collaboration app category]

You can add advanced filters to tailor certain fields with your specific searches. For example, you might want to filter your page to include a specific file name; in that case, you can add the advanced filter **File Name** and include the operator **Equals**. You can also select or add other operators to your fields:

- Equals
- Ends with
- Starts with
- Contains
- Does not equal
- Does not start with
- Does not end with
- Does not contain

You can add or remove multiple advanced filters, and you can select, add, or remove operators to best tailor your filtering. Click **Apply** to update the page to reflect your filters or **Reset** to start over.

See image.

The following are the advanced filters you can use:

- **Number of Internal Recipients**: The recipients within your organization.
- **Number of External Recipients**: The number of recipients outside your organization.
- **Internal Recipients**: The recipients within your organization.
- **File Name**: The name of the file.
- **External Recipients**: The recipients outside your organization.
- **File MD5**: The MD5 hash of the file.
- **File Size**: The size of the file.
- **Channel Name**: The name of the Slack, Webex Teams, Microsoft Teams, or Zoom channel.
- **Collaboration Message**: The message that was collaborated on.
- **Shared Channel Hostname**: The hostname of the Slack, Webex Teams, Microsoft Teams, or Zoom shared channel.
- **SHA**: The secure hash algorithm (SHA).
- **Sender Name**: The sender of the file.
- **Action**: The Data at Rest Scanning DLP policy rule action.
- **Severity**: The severity level of the incidents detected by the Data at Rest Scanning DLP policy.
- **Advanced Threat Category**: The detected viruses and spyware for a specific advanced threat category (e.g., Trojan).
- **Threat Super Category**: The detected viruses and spyware for a specific super threat category (i.e., Malware, Sandbox, Spyware, and Virus).
- **Scan Time**: The amount of time, in milliseconds, the Data at Rest Scanning policy took to scan content within the tenant.
- **Document Type**: The type of document uploaded or downloaded during the transaction.
- **Download Time**: The download time, in milliseconds, of the file.
- **Threat Name**: The name of the threat.
- **Owner Name**: The owner of the account where the questionable message is located. It can be a sender (DLP) or a recipient (Malware).
- **DLP Engine**: The [DLP engine](https://help.zscaler.com/zia/about-dlp-engines) that was detected.
- **DLP Dictionary**: The [DLP dictionary](https://help.zscaler.com/zia/about-dlp-dictionaries) that was triggered.
- **Label**: The Microsoft Information Protection (MIP) label applied to the asset.
- **Accessibility Flag**: A multivalue flag that provides the accessibility information of the asset.
  - **Accessible by MS Copilot**: Indicates if the asset is accessible by Microsoft Copilot.

[Image: The Advanced Filters section in the Assets with Incidents page]

You can select to view one of the following tiles:

- Messages with Incidents Matching a Rule
- Messages with DLP Violation
- Messages with Malware

See image.

Each tile has the following columns:

- **Bot Name**: The name of the bot that triggered a DLP response.
- **Component**: The name of the component (i.e., file or message).
- **File Name**: The name of the file.
- **Message ID**: The message ID of the file.
- **Last Scan Time**: The last time, by time and date, a file was scanned. You can sort this column.
- **File MD5**: The MD5 hash of the file.
- **File Size**: The size of the file.
- **File Type**: The type of file (e.g., CSV, TXT, etc.).
- **Sender Type**: The type of sender (i.e., bot, system, or user).
- **Severity**: The severity level of the incidents detected by the Data at Rest Scanning DLP policy.
- **Run ID**: The ID of the run. A run is when a scan is stopped and started. Every run is identified and tracked with a run ID.
- **Remediation Action**: You can take the following remediation action when you click on the ellipsis:
  - **View Scan History**: You can view the scan history. You'll be redirected to the [SaaS Security Insights Logs](https://help.zscaler.com/zia/saas-security-insights-logs) page.
- **Scan ID**: The ID of a scan. Every scan that is defined in the Historic Scan Configuration has a unique identifier associated with it.
- **Non-Provisioned Owner**: The file owners (inside or outside your organization) that are not provisioned to the Internet & SaaS services.

When a non-provisioned file owner within your organization is later provisioned to the Internet & SaaS services, the service begins to log the file owner under the **User**column.

- **Owner**: The owner of the file.
- **DLP Dictionary**: The [DLP dictionary](https://help.zscaler.com/zia/about-dlp-dictionaries) that was triggered.
- **DLP Engine**: The [DLP engine](https://help.zscaler.com/zia/about-dlp-engines) that was detected.
- **Document Type**: The type of document uploaded or downloaded during the transaction.
- **Rule Name**: The name of the rule that triggered the session or aggregated sessions.
- **Advanced Threat Category**: The detected viruses and spyware for a specific advanced threat category (e.g., Trojan).
- **Threat Super Category**: The detected viruses and spyware for a specific super threat category (i.e., Malware, Sandbox, Spyware, and Virus).
- **Policy Type**: The type of policy that took action (e.g., DLP).
- **Download Time**: The download time, in milliseconds, of the file.
- **Threat Name**: The name of the threat.
- **Action**: The Data at Rest Scanning DLP policy rule action.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for column names.

[Image: This image shows the Gen AI Messages Tab Column menu]

[Image: This image shows the Gen AI Messages tab.filters]

You can select to view one of the following tiles:

- Senders Affected with Incidents Matching a Rule
- Senders of Messages with DLP Violations
- Senders of Messages with Malware

See image.

Each tile has the following columns:

- **Sender**: The sender of the message.
- **Number of Messages with Incidents**: The number of messages that contain incidents.

You can click on a number, and the **Messages with Incidents - Senders** window appears for that particular sender.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can search for columns.

[Image: This image shows the Gen AI Senders tab.]

You can add advanced filters to tailor certain fields with your specific searches. For example, you might want to filter your page to include a specific file name; in that case, you can add the advanced filter **File Name** and include the operator **Equals**. You can also select or add other operators to your fields:

- Equals
- Ends with
- Starts with
- Contains
- Does not equal
- Does not start with
- Does not end with
- Does not contain

You can add or remove multiple advanced filters, and you can select, add, or remove operators to best tailor your filtering. Click **Apply** to update the page to reflect your filters or **Reset** to start over.

See image.

The following are the advanced filters you can use:

- **Action**: The Data at Rest Scanning DLP policy rule action.
- **Advanced Threat Category**: The detected viruses and spyware for a specific advanced threat category (e.g., Trojan).
- **Bot Name**: The name of the bot that triggered the DLP response.
- **DLP Dictionary**: The [DLP dictionary](https://help.zscaler.com/zia/about-dlp-dictionaries) that was triggered.
- **DLP Engine**: The [DLP engine](https://help.zscaler.com/zia/about-dlp-engines) that was detected.
- **Document Type**: The type of document uploaded or downloaded during the transaction.
- **Download Time**: The download time, in milliseconds, of the file.
- **File Name**: The name of the file.
- **File MD5**: The MD5 hash of the file.
- **File Size**: The size of the file.
- **Message ID**: The message ID of the file.
- **Owner Name**: The owner of the account where the questionable message is located. It can be a sender (DLP) or a recipient (Malware).
- **Scan Time**: The amount of time, in milliseconds, the Data at Rest Scanning policy took to scan content within the tenant.
- **Sender Type**: The name of the sender (i.e., bot, system, or user).
- **Severity**: The severity level of the incidents detected by the Data at Rest Scanning DLP policy.
- **Tenant**: The name of the SaaS application tenant.
- **Threat Name**: The name of the threat.
- **Threat Super Category**: The detected viruses and spyware for a specific super threat category (i.e., Malware, Sandbox, Spyware, and Virus).

[Image: This image shows the advanced filters]

You can select to view one of the following tiles:

- Objects with Incidents Matching a Rule
- Objects with DLP Violation
- Objects with Malware
- Objects with External Collaborators

See image.

Each tile has the following columns:

- **Object ID**: The ID of the object.
- **Object Name**: The name of the object.
- **Object Type**: The type of object (e.g., report, campaign, dashboard).
- **File Name**: The name of the suspicious file detected by the Data at Rest Scanning policy.
- **Scan Time**: The amount of time, in milliseconds, the Data at Rest Scanning policy took to scan content within the tenant
- **Severity**: The severity level of the incidents detected by the Data at Rest Scanning DLP policy.
- **Owner**: The owner of the file.
- **External Collaborators**: The collaborators outside your organization.
- **Policy Type**: The type of policy that took action (e.g., DLP).
- **Rule Name**: The name of the rule that triggered the session or aggregated sessions.
- **DLP Identifier**: The ID number used to search for records. Whenever a DLP rule is hit, and the appropriate alert is configured, an email containing this ID is sent to your auditors.
- **Document Type**: The type of document uploaded or downloaded during the transaction.
- **Action**: The Data at Rest Scanning DLP policy rule action.
- **Threat Name**: The name of the threat.
- **Public URL**: The public URL used to access a shared file.
- **Advanced Threat Category**: The detected viruses and spyware for a specific advanced threat category (e.g., Trojan).
- **Threat Super Category**: The detected viruses and spyware for a specific super threat category (i.e., Malware, Sandbox, Spyware, and Virus).
- **DLP Dictionary**:The [DLP dictionary](https://help.zscaler.com/zia/about-dlp-dictionaries) that was triggered.
- **DLP Engine**: The [DLP engine](https://help.zscaler.com/zia/about-dlp-engines) that was detected.
- **Number of Internal Collaborators**: The number of collaborators within your organization.
- **Number of External Collaborators**: The number of collaborators outside your organization.
- **File Modification Time**: The last time, by time and date, a file was modified. You can sort this column.
- **Internal Collaborators**: The internal collaborators within your organization.
- **File Size**: The size of the file.
- **File Path**: The path of the file.
- **File Type**: The type of file (e.g., CSV, TXT, etc.).
- **Collaboration Scope**: The collaboration scope and permissions for SaaS application tenant files (e.g., Edit).
- **Last Scan Time**: The last time, by time and date, a file was scanned. You can sort this column.
- **Download Time**: The download time, in milliseconds, of the file.
- **Remediation Action**: You can take the following remediation actions when you click the **Remediation Action** icon:
  - **Restore:** You can restore a quarantined malware file to its original location provided the file was initially quarantined using the Quarantine Malware action in the DLP Malware policy. This option is currently available only for Salesforce.
  - **Go to File**: You're redirected to the file in question. This feature is currently available only for Salesforce.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Objects tab in the CRM app category in the Assets with Incidents page]

[Image: The Objects tab in the CRM app category]

You can select to view one of the following tiles:

- Owners of Files with Incidents Matching a Rule
- Owners of Files with DLP Violation
- Owners of Files with Malware
- Owners of Files with External Collaborators

See image.

Each tile has the following columns:

- **Owner**: The owner of the file.
- **Number of Files with Incidents**: The number of files that contain incidents.

You can click on a number, and the **Objects with Incidents - Owners** window appears for that particular owner. In the **Objects with Incidents - Owners** window, the columns shown are the same ones in the **Objects** tab.

Hover over the **Column Menu** icon on the top right of the table to customize these columns by checking and unchecking the ones you want to view or hide on the page and arranging them in the order you want to view them. You can also search for columns. You can export the list.

- **Number of External Collaborators**: The number of collaborators outside your organization.
- **Number of Internal Collaborators**: The number of collaborators within your organization.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Owners tab in the CRM app category in the Assets with Incidents page]

[Image: The Owners tab in the CRM app category]

You can view the External Collaborators of Files with Incidents Matching a Rule tile.

See image.

The tile has the following columns:

- **External Collaborator**: The collaborator outside your organization.
- **Number of Files with Incidents**: The number of files that contain incidents.

You can click on a number, and the **Objects with Incidents - Collaborators** window appears for that particular external collaborator. In the **Objects with Incidents - Collaborators** window, the columns shown are the same ones in the **Objects** tab.

Hover over the **Column Menu** icon on the top right of the table to customize these columns by checking and unchecking the ones you want to view or hide on the page and arranging them in the order you want to view them. You can also search for columns. You can export the list.

- **Owners**: The owners of the files.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Collaborators tab in the CRM app category in the Assets with Incidents page]

[Image: The Collaborators tab in the CRM app category]

You can add advanced filters to tailor certain fields with your specific searches. For example, you might want to filter your page to include a specific thread name; in that case, you can add the advanced filter **File Name** and include the operator **Equals**. You can also select or add other operators to your fields:

- Equals
- Ends with
- Starts with
- Contains
- Does not equal
- Does not start with
- Does not end with
- Does not contain

You can add or remove multiple advanced filters, and you can select, add, or remove operators to best tailor your filtering. Click **Apply** to update the page to reflect your filters or **Reset** to start over.

See image.

The following are the advanced filters you can use:

- **File Name**: The name of the suspicious file detected by the Data at Rest Scanning policy.
- **Number of External Collaborators**: The number of collaborators outside your organization.
- **External Collaborators**: The collaborators outside your organization.
- **Number of Internal Collaborators**: The number of collaborators within your organization.
- **Internal Collaborators**: The internal collaborators within your organization.
- **File MD5**: The MD5 hash of the file.
- **File Size**: The size of the file.
- **Collaboration Scope**: The collaboration scope and permissions for SaaS application tenant files (e.g., External Collaborators - Edit).
- **Object Name**: The name of the object.
- **Object ID**: The ID of the object.
- **Object Type**: The type of object (e.g., report, campaign, dashboard).
- **Action**: The Data at Rest Scanning DLP policy rule action.
- **Severity**: The severity level of the incidents detected by the Data at Rest Scanning DLP policy.
- **Advanced Threat Category**: The detected viruses and spyware for a specific advanced threat category (e.g., Trojan).
- **Threat Super Category**: The detected viruses and spyware for a specific super threat category (i.e., Malware, Sandbox, Spyware, and Virus).
- **Scan Time**: The amount of time, in milliseconds, the Data at Rest Scanning policy took to scan content within the tenant.
- **Document Type**: The type of document uploaded or downloaded during the transaction.
- **Download Time**: The download time, in milliseconds, of the file.
- **Threat Name**: The name of the threat.
- **Owner Name**: The owner of the mailbox where the questionable email is located. It can be a sender (DLP) or a recipient (Malware).
- **DLP Engine**: The [DLP engine](https://help.zscaler.com/zia/about-dlp-engines) that was detected.
- **DLP Dictionary**: The [DLP dictionary](https://help.zscaler.com/zia/about-dlp-dictionaries) that was triggered.
- **DLP Identifier**: The ID number used to search for records. Whenever a DLP rule is hit, and the appropriate alert is configured, an email containing this ID is sent to your auditors.

[Image: The Advanced Filters section in the Assets with Incidents page]

You can select to view one of the following tiles:

- Email Messages with Incidents Matching a Rule
- Email Messages with DLP Violation
- Email Messages with Malware
- Externally Sent Email Messages with DLP Violation

See image.

Each tile has the following columns:

- **Document Type**: The type of document uploaded or downloaded during the transaction.
- **Message ID**: The email message identifier. Every email message has a unique ID. An Exchange or Gmail administrator can log in to their admin portals and search and pull a specific message with this ID if needed.
- **Thread Name**: The name of the email thread.
- **Attachments**: The attachments within the email message.

You can click on the attachment, click **View Details**, and the **Attachments for Message**window appears.

In the **Attachments for Message** window, you can view the following columns:

- **File Name**: The name of the email attachment.
- **File Size**: The size of the email attachment.
- **File MD5**: The MD5 hash of the email attachment.
- **File Type**: The type of email attachment (e.g., CSV, TXT, etc.).

Hover over the **Column Menu** icon on the top right of the table to customize these columns by checking and unchecking the ones you want to view or hide on the page and arranging them in the order you want to view them. You can also search for columns.

- **Mail Sent Time**: The time and date the email was sent.
- **Last Scan Time**: The last time, by time and date, a file was scanned. You can sort this column.
- **Sender**: The email sender.
- **Internal Recipients**: The email recipients within your organization.
- **External Recipients**: The email recipients outside your organization.
- **Scan Time**: The amount of time, in milliseconds, the Data at Rest Scanning policy took to scan content within the tenant.
- **Message Size**: The size of the email message.
- **Severity**: The severity level of the incidents detected by the Data at Rest Scanning DLP policy.
- **DLP Identifier**: The ID number used to search for records. Whenever a DLP rule is hit, and the appropriate alert is configured, an email containing this ID is sent to your auditors.
- **Advanced Threat Category**: The detected viruses or spyware.
- **Threat Super Category**: The detected viruses and spyware for a specific super threat category (i.e., Malware, Sandbox, Spyware, and Virus).
- **Non-Provisioned Owner**: The mailbox owners (inside or outside your organization) that are not provisioned to the Internet & SaaS services.

When a non-provisioned file owner within your organization is later provisioned to the Internet & SaaS services, the service begins to log the file owner under the **User**column.

- **DLP Dictionary**:The [DLP dictionary](https://help.zscaler.com/zia/about-dlp-dictionaries) that was triggered.
- **DLP Engine**: The [DLP engine](https://help.zscaler.com/zia/about-dlp-engines) that was detected.
- **Threat Name**: The name of the threat.
- **Label**: The Microsoft Information Protection (MIP) label applied to the asset.
- **Accessibility Flag**: A multivalue flag that provides the accessibility information of the asset.
  - **Accessible by MS Copilot**: Indicates if the asset is accessible by Microsoft Copilot.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: Screenshot of the Column Menu for the Email Messages tab in the Email app category in the Assets with Incidents page]

For each email message, you can click **See Scan History**; you're redirected to the [SaaS Security Insights Logs](https://help.zscaler.com/zia/saas-security-insights-logs) page.

[Image: The Email Messages tab in the Email app category]

You can select to view one of the following tiles:

- Senders Affected with Incidents Matching a Rule
- Senders of Messages with DLP Violations
- Senders of Messages with Malware

See image.

Each tile has the following columns:

- **Sender**: The email sender.
- **Number of Email Messages with Incidents**: The number of email messages that contain incidents.

You can click on a number, and the **Email Messages with Incidents - Senders**window appears for that particular sender. In the **Email Messages with Incidents - Senders** window, the columns shown are the same ones in the **Email Messages** tab.

Hover over the **Column Menu** icon on the top right of the table to customize these columns by selecting and deselecting the ones you want to view or hide on the page and arranging them in the order you want to view them. You can also search for columns. You can export the list.

- **Number of External Recipients**: The number of email recipients outside your organization.
- **Number of Internal Recipients**: The number of email recipients within your organization.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Senders tab in the Email app category in the Assets with Incidents page]

[Image: The Senders tab in the Email app category]

You can select to view one of the following tiles: External Recipients on Messages with DLP Violations or Users Who Received Messages with Malware.

See image.

Each tile has the following columns:

- **External Recipients**: The email recipients outside your organization.
- **Number of Email Messages with Incidents**: The number of email messages that contain incidents.

You can click on a number, and the **Email Messages with Incidents - Recipients**window appears for that particular external recipient. In the **Email Messages with Incidents - Recipients** window, the columns shown are the same ones in the **Email Messages** tab.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns. You can export the list.

- **Senders**: The email senders that sent the email messages with incidents.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Recipients tab in the Email app category in the Assets with Incidents page]

[Image: The Recipients tab in the Email app category]

You can add advanced filters to tailor certain fields with your specific searches. For example, you might want to filter your page to include a specific thread name; in that case, you can add the advanced filter **Thread Name** and include the operator **Equals**. You can also select or add other operators to your fields:

- Equals
- Ends with
- Starts with
- Contains
- Does not equal
- Does not start with
- Does not end with
- Does not contain

You can add or remove multiple advanced filters, and you can select, add, or remove operators to best tailor your filtering. Click **Apply** to update the page to reflect your filters or **Reset** to start over.

See image.

The following are the advanced filters you can use:

- **Threat Name**: The name of the threat.
- **Attachment File Name**: The name of the attached file in the email message.
- **Attachment File MD5**: The MD5 hash of the attached file.
- **Message ID**: The email message identifier. Every email message has a unique ID. An Exchange or Gmail administrator can log in to their admin portals and search and pull a specific message with this ID if needed.
- **Thread Name**: The name of the email thread.
- **Number of Internal Recipients**: The email recipients within your organization.
- **Number of External Recipients**: The number of email recipients outside your organization.
- **Attachment File Size**: The size of the email attachment.
- **Sender Name**: The email sender.
- **Internal Recipients**: The email recipients within your organization.
- **External Recipients**: The email recipients outside of your organization.
- **Action**: The Data at Rest Scanning DLP policy rule action.
- **Severity**: The severity level of the incidents detected by the Data at Rest Scanning DLP policy.
- **Advanced Threat Category**: The detected viruses or spyware.
- **Threat Super Category**: The detected viruses and spyware for a specific super threat category (i.e., Malware, Sandbox, Spyware, and Virus).
- **Scan Time**: The amount of time, in milliseconds, the Data at Rest Scanning policy took to scan content within the tenant.
- **Document Type**: The type of document uploaded or downloaded during the transaction.
- **Download Time**: The download time, in milliseconds, of the file.
- **Threat Name**: The name of the threat.
- **Owner Name**: The owner of the mailbox where the questionable email is located. It can be a sender (DLP) or a recipient (Malware).
- **DLP Engine**: The [DLP engine](https://help.zscaler.com/zia/about-dlp-engines) that was detected.
- **DLP Dictionary**:The [DLP dictionary](https://help.zscaler.com/zia/about-dlp-dictionaries) that was triggered.
- **DLP Identifier**: The ID number used to search for records. Whenever a DLP rule is hit, and the appropriate alert is configured, an email containing this ID is sent to your auditors.
- **Label**: The Microsoft Information Protection (MIP) label applied to the asset.
- **Accessibility Flag**: A multivalue flag that provides the accessibility information of the asset.
  - **Accessible by MS Copilot**: Indicates if the asset is accessible by Microsoft Copilot.

[Image: The Advanced Filters section in the Assets with Incidents page]

You can select to view one of the following tiles:

- Files with Incidents Matching a Rule
- Files with DLP Violation
- Files with Malware
- Files with External Collaborators
- Publicly Shared Files with DLP Violations
- Quarantined Files

See image.

Each tile has the following columns:

- **Document Type**: The type of document uploaded or downloaded during the transaction.
- **File ID**: The ID of the file. For example, if a file is scanned multiple times, an admin can use the file ID to view the scan trail.
- **File Name**: The name of the suspicious file detected by the Data at Rest Scanning policy.
- **Last Scan Time**: The last time, by time and date, a file was scanned. You can sort this column.
- **Last Modified User**: The email address of the user who last modified the file. For Smartsheet, only the user who performed the first activity, from the time of the file scan, is displayed even though the file might have had multiple activities thereafter.
- **Last Shared User**: The email address of the user who last shared the file. This column does not populate user details for the following applications as it is not supported: For Dropbox, only the user who last modified a shared file is displayed, even if another user shared it and modified it immediately.
  - Google Drive
  - Box
  - ShareFile
  - Confluence
  - Smartsheet
- **Last Shared On**: The date and time when the file was shared. This column does not populate timeline details for the following applications as it is not supported:
  - Google Drive
  - ShareFile
  - Confluence
  - Smartsheet
- **File Path**: The path of the file.
- **Severity of Last Incident**: The severity level of the file's last incidents detected by the Data at Rest Scanning DLP policy.
- **Owner**: The owner of the file.
- **External Collaborators**: The collaborators outside your organization.
- **External Collaborator Group**: The group of collaborators outside your organization with whom the user shares assets. A group can have both internal and external members. Individual members of a group are logged under either Internal Collaborator or External Collaborators, depending upon the type of domain they belong to. A group is classified as an external collaborator group if even one member is an external collaborator, regardless of how many internal members it contains (e.g., 1 external member in a group of 100, where 99 are internal).
- **Scan Time**: The amount of time, in milliseconds, the Data at Rest Scanning policy took to scan content within the tenant.
- **File Modification Time**: The last time, by time and date, a file was modified. You can sort this column.
- **Action**: The Data at Rest Scanning DLP policy rule action.
- **Remediation Action**: You can take the following remediation actions when you click on the ellipsis: Remediation actions are currently not supported for the Smartsheet application.
  - **View Scan History**: You can view the scan history. You're redirected to the [SaaS Security Insights Logs](https://help.zscaler.com/zia/saas-security-insights-logs) page.
  - **Go to File**: You're redirected to the file in question.
  - **Remove Public Link**: You can remove the file's public link. This option will be grayed out after selecting it.
  - **Remove Collaborators**: You can remove the file's collaborators. When you select this option, the **Remove Collaborators** window appears, where you can choose from the following options: See image.
    - **Remove All Collaborators**: Removes all external and internal collaborators of the file.
    - **Remove All External Collaborators**: Removes all external collaborators of the file.
    - **Remove Specific External Collaborators**: Remove specific external collaborators from the file. From the **Collaborators** field, select the collaborators you want to remove and click **Done**, then **Remove**.
  - **Remove Public Link and External Collaborators**: You can remove both the file's public link and the external collaborators.
  - **Remove**: You can permanently remove a quarantined malware file or a malware reported file.
  - **Remove Watermark**: You can remove a watermark that was applied to a file via a [watermark profile](https://help.zscaler.com/zia/adding-editing-watermark-profiles). This option is not available for image files.
  - **Restore**: You can restore a quarantined file to its original location. The subsequent policy scans bypass the restored file until the file is modified. This action is available only for quarantined files.
  - **Quarantine to User Root Folder**: You can quarantine an incident-reported file to the user's root folder by selecting a Tombstone Template that is used to create a tombstone file that replaces the quarantined file in its original location.
  - **Restore Most Recent Redacted Version**: You can restore the most recent file to which redaction characters were applied via a redaction profile. Zscaler stores both the original file version and the redacted file version for possible recovery by administrators in the event of any inadvertent file deletions. To learn more, see [About Redaction](https://help.zscaler.com/zia/about-redaction) and [Adding and Editing Redaction Profiles](https://help.zscaler.com/zia/adding-editing-redaction-profiles).
  - **Admin Quarantine**: An admin can quarantine sensitive files to a specific file location. Users must refer to the Tombstone template for admin contact details to request access to the file. This option is currently available only for Google Drive, Microsoft OneDrive, and Microsoft SharePoint.
  - **Restore Admin Quarantine**: You can restore a file that was previously quarantined to the admin-specified location.
  - **Apply MIP Label (SDK)**: You can apply a Microsoft Information Protection (MIP) label to Excel, Word, PPT, and PDF files within MIP onboarded OneDrive and SharePoint tenants. This action is not applicable to files that have had quarantine, redaction, or watermark actions applied previously.
  - **Apply MIP Label (Metered API)**: You can apply a Microsoft Information Protection (MIP) label to Excel, Word, PPT, and PDF files or override an existing privileged label for OneDrive and SharePoint tenants onboarded with MIP Metered API Labeling. This action is not applicable to files that have had quarantine, redaction, or watermark actions applied previously.
  - **Remove Internal Sharing Links After Expiry**: You can set a manual expiration period to remove access to a file’s internal shareable links after expiration. This option is currently available only for Google Drive.
  - **Remove External Sharing Links After Expiry**: You can set a manual expiration period to remove access to a file’s external shareable links after expiration. This option is currently available only for Google Drive.
  - **Remove Collaborators After Expiry**: You can set a manual expiration period to remove a file’s collaborators after expiration, including collaborator groups after expiration. This option is currently available only for Google Drive.
  - **Remove Sharing After Expiry**: You can set a manual expiration period to remove access to any shareable links after expiration. This option is currently available only for Google Drive. Manual file expiration dates must meet or exceed the original expiration period. For instance, if a link was initially set to expire in 30 days, the system restricts you from selecting any manual expiration date that falls before that 30-day threshold.
- **Advanced Threat Category**: The detected viruses or spyware.
- **Threat Super Category**: The detected viruses and spyware for a specific super threat category (i.e., Malware, Sandbox, Spyware, and Virus).
- **Non-Provisioned Owner**: The file owners (inside or outside your organization) that are not provisioned to the Internet & SaaS services.

When a non-provisioned file owner within your organization is later provisioned to the Internet & SaaS services, the service begins to log the file owner under the **User**column.

- **File MD5**: The MD5 hash of the file.
- **Collaboration Scope**: The collaboration scope and permissions for SaaS application tenant files (e.g., Edit).
- **DLP Dictionary**:The [DLP dictionary](https://help.zscaler.com/zia/about-dlp-dictionaries) that was triggered.
- **DLP Engine**: The [DLP engine](https://help.zscaler.com/zia/about-dlp-engines) that was detected.
- **Public URL**: The public URL used to access a shared file.
- **Download Time**: The download time, in milliseconds, of the file.
- **Internal Collaborators**: The internal collaborators within your organization.
- **Internal Collaborator Group**: The group of collaborators within your organization with whom the user shares assets. A group can have both internal and external members. Individual members of a group are logged under either Internal Collaborator or External Collaborators, depending upon the type of domain they belong to.
- **Number of Internal Collaborators**: The number of collaborators within your organization.
- **Number of External Collaborators**: The number of collaborators outside your organization.
- **Rule Name**: The name of the rule that triggered the session or aggregated sessions.
- **Policy Type**: The type of policy that took action (e.g., DLP).
- **File Size**: The size of the file.
- **File Type**: The type of file (e.g., CSV, TXT, etc.).
- **Threat Name**: The name of the threat.
- **Label**: The Microsoft Information Protection (MIP) label applied to the asset.
- **Accessibility Flag**: A multivalue flag that provides the accessibility information of the asset.
  - **Accessible by MS Copilot**: Indicates if the asset is accessible by Microsoft Copilot.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Files tab in the File Sharing app category in the Assets with Incidents page]

[Image: The Files tab in the File Sharing app category]

You can select to view one of the following tiles:

- Owners of Files with Incidents Matching a Rule
- Owners of Files with DLP Violation
- Owners of Files with Malware
- Owners of Files with External Collaborators
- Owners of Publicly Shared Files

See image.

Each tile has the following columns:

- **Owner**: The owner of the file.
- **Number of Files with Incidents**: The number of files that contain incidents.

You can click on a number, and the **Files with Incidents - Owners**window appears for that particular owner. In the **Files with Incidents - Owners** window, the columns shown are the same ones in the **Files** tab.

Hover over the **Column Menu** icon on the top right of the table to customize these columns by checking and unchecking the ones you want to view or hide on the page and arranging them in the order you want to view them. You can also search for columns. You can export the list.

- **Number of External Collaborators**: The number of collaborators outside your organization.
- **Number of Internal Collaborators**: The number of collaborators within your organization.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Owners tab in the File app category in the Assets with Incidents page]

[Image: The Owners tab in the File Sharing app category]

You can view the External Collaborators of Files with Incidents Matching a Ruletile.

See image.

The tile has the following columns:

- **External Collaborator**: The collaborator outside your organization.
- **Number of Files with Incidents**: The number of files that contain incidents.

You can click on a number, and the **Files with Incidents - Collaborators** window appears for that particular external collaborator. In the **Files with Incidents - Collaborators** window, the columns shown are the same ones in the **Files** tab.

Hover over the **Column Menu** icon on the top right of the table to customize these columns by checking and unchecking the ones you want to view or hide on the page and arranging them in the order you want to view them. You can also search for columns. You can export the list.

- **Owners**: The owners of the files.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Collaborators tab in the File Sharing app category in the Assets with Incidents page]

[Image: The Collaborators tab in the File Sharing app category]

You can add advanced filters to tailor certain fields with your specific searches. For example, you might want to filter your page to include a specific file name; in that case, you can add the advanced filter **File Name** and include the operator **Equals**. You can also select or add other operators to your fields:

- Equals
- Ends with
- Starts with
- Contains
- Does not equal
- Does not start with
- Does not end with
- Does not contain

You can add or remove multiple advanced filters, and you can select, add, or remove operators to best tailor your filtering. Click **Apply** to update the page to reflect your filters or **Reset** to start over.

See image.

The following are the advanced filters you can use:

- **File Name**: The name of the suspicious file detected by the Data at Rest Scanning policy.
- **File ID**: The ID of the file. For example, if a file was scanned multiple times, an admin can use the file ID to view the scan trail.
- **File Path**: The path of the file.
- **File MD5**: The MD5 hash of the file.
- **Number of Internal Collaborators**: The number of collaborators within your organization.
- **Number of External Collaborators**: The number of collaborators outside your organization.
- **File Size**: The size of the file.
- **Collaboration Scope**: The collaboration scope and permissions for SaaS application tenant files (e.g., External Collaborators - Edit).
- **Internal Collaborators**: The interna collaborators within your organization.
- **External Collaborators**: The collaborators outside your organization.
- **External Collaborator Group**: The group of collaborators outside your organization with whom the user shares assets.
- **Internal Collaborator Group**: The group of collaborators within your organization with whom the user shares assets.
- **Action**: The Data at Rest Scanning DLP policy rule action.
- **Severity**: The severity level of the incidents detected by the Data at Rest Scanning DLP policy.
- **Advanced Threat Category**: The detected viruses or spyware.
- **Threat Super Category**: The detected viruses and spyware for a specific super threat category (i.e., Malware, Sandbox, Spyware, and Virus).
- **Scan Time**: The amount of time, in milliseconds, the Data at Rest Scanning policy took to scan content within the tenant.
- **Last Modified User**: Use this filter to view the records pertaining to the user who last modified the file that triggered the DLP violation. The default option for this filter is **None**.
- **Last Shared User**: Use this filter to view the records pertaining to the user who last shared the file that triggered the DLP violation. The default option for this filter is **None**.
- **Document Type**: The type of document uploaded or downloaded during the transaction.
- **Download Time**: The download time, in milliseconds, of the file.
- **Threat Name**: The name of the threat.
- **Owner Name**: The owner of the mailbox where the questionable email is located. It can be a sender (DLP) or a recipient (Malware).
- **DLP Engine**: The [DLP engine](https://help.zscaler.com/zia/about-dlp-engines) that was detected.
- **DLP Dictionary**:The [DLP dictionary](https://help.zscaler.com/zia/about-dlp-dictionaries) that was triggered.
- **DLP Identifier**: The ID number used to search for records. Whenever a DLP rule is hit, and the appropriate alert is configured, an email containing this ID is sent to your auditors.
- **Label**: The Microsoft Information Protection (MIP) label applied to the asset.
- **Accessibility Flag**: A multivalue flag that provides the accessibility information of the asset.
  - **Accessible by MS Copilot**: Indicates if the asset is accessible by Microsoft Copilot.

[Image: The Advanced Filters section in the Assets with Incidents page]

You can select to view one of the following tiles:

- Objects with Incidents Matching a Rule
- Objects with DLP Violation
- Objects with Malware
- Objects with External Collaborators

See image.

Each tile has the following columns:

- **Document Type**: The type of document uploaded or downloaded during the transaction.
- **Object ID**: The ID of the object.
- **Object Name**: The name of the object.
- **Object Type**: The type of object (e.g., report, campaign, dashboard).
- **File Name**: The name of the suspicious file detected by the Data at Rest Scanning policy.
- **Scan Time**: The amount of time, in milliseconds, the Data at Rest Scanning policy took to scan content within the tenant
- **Severity**: The severity level of the incidents detected by the Data at Rest Scanning DLP policy.
- **Owner**: The owner of the file.
- **External Collaborators**: The collaborators outside your organization.
- **Policy Type**: The type of policy that took action (e.g., DLP).
- **Rule Name**: The name of the rule that triggered the session or aggregated sessions.
- **DLP Identifier**: The ID number used to search for records. Whenever a DLP rule is hit, and the appropriate alert is configured, an email containing this ID is sent to your auditors.
- **Action**: The Data at Rest Scanning DLP policy rule action.
- **Threat Name**: The name of the threat.
- **Public URL**: The public URL used to access a shared file.
- **Advanced Threat Category**: The detected viruses and spyware for a specific advanced threat category (e.g., Trojan).
- **Threat Super Category**: The detected viruses and spyware for a specific super threat category (i.e., Malware, Sandbox, Spyware, and Virus).
- **DLP Dictionary**: The [DLP dictionary](https://help.zscaler.com/zia/about-dlp-dictionaries) that was triggered.
- **DLP Engine**: The [DLP engine](https://help.zscaler.com/zia/about-dlp-engines) that was detected.
- **Number of Internal Collaborators**: The number of collaborators within your organization.
- **Number of External Collaborators**: The number of collaborators outside your organization.
- **File Modification Time**: The last time, by time and date, a file was modified. You can sort this column.
- **Internal Collaborators**: The internal collaborators within your organization.
- **File Size**: The size of the file.
- **File Path**: The path of the file.
- **File Type**: The type of file (e.g., CSV, TXT, etc.).
- **Collaboration Scope**: The collaboration scope and permissions for SaaS application tenant files (e.g., Edit).
- **Last Scan Time**: The last time, by time and date, a file was scanned. You can sort this column.
- **Download Time**: The download time, in milliseconds, of the file.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Objects tab in the ITSM app category in the Assets with Incidents page]

[Image: The Objects tab in the ITSM app category]

You can select to view one of the following tiles:

- Owners of Files with Incidents Matching a Rule
- Owners of Files with DLP Violation
- Owners of Files with Malware
- Owners of Files with External Collaborators

See image.

Each tile has the following columns:

- **Owner**: The owner of the file.
- **Number of Files with Incidents**: The number of files that contain incidents.

You can click on a number, and the **Objects with Incidents - Owners** window appears for that particular owner. In the **Objects with Incidents - Owners** window, the columns shown are the same ones in the **Objects** tab.

Hover over the **Column Menu** icon on the top right of the table to customize these columns by checking and unchecking the ones you want to view or hide on the page and arranging them in the order you want to view them. You can also search for columns. You can export the list.

- **Number of External Collaborators**: The number of collaborators outside your organization.
- **Number of Internal Collaborators**: The number of collaborators within your organization.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Owners tab in the ITSM app category in the Assets with Incidents page]

[Image: The Owners tab in the ITSM app category]

You can view the External Collaborators of Files with Incidents Matching a Rule tile.

See image.

The tile has the following columns:

- **External Collaborator**: The collaborator outside your organization.
- **Number of Files with Incidents**: The number of files that contain incidents.

You can click on a number, and the **Objects with Incidents - Collaborators** window appears for that particular external collaborator. In the **Objects with Incidents - Collaborators** window, the columns shown are the same ones in the **Objects** tab.

Hover over the **Column Menu** icon on the top right of the table to customize these columns by checking and unchecking the ones you want to view or hide on the page and arranging them in the order you want to view them. You can also search for columns. You can export the list.

- **Owners**: The owners of the files.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Collaborators tab in the ITSM app category in the Assets with Incidents page]

[Image: The Collaborators tab in the ITSM app category]

You can add advanced filters to tailor certain fields with your specific searches. For example, you might want to filter your page to include a specific thread name; in that case, you can add the advanced filter **File Name** and include the operator **Equals**. You can also select or add other operators to your fields:

- Equals
- Ends with
- Starts with
- Contains
- Does not equal
- Does not start with
- Does not end with
- Does not contain

You can add or remove multiple advanced filters, and you can select, add, or remove operators to best tailor your filtering. Click **Apply** to update the page to reflect your filters or **Reset** to start over.

See image.

The following are the advanced filters you can use:

- **File Name**: The name of the suspicious file detected by the Data at Rest Scanning policy.
- **Number of External Collaborators**: The number of collaborators outside your organization.
- **External Collaborators**: The collaborators outside your organization.
- **Number of Internal Collaborators**: The number of collaborators within your organization.
- **Internal Collaborators**: The internal collaborators within your organization.
- **File MD5**: The MD5 hash of the file.
- **File Size**: The size of the file.
- **Collaboration Scope**: The collaboration scope and permissions for SaaS application tenant files (e.g., External Collaborators - Edit).
- **Object Name**: The name of the object.
- **Object ID**: The ID of the object.
- **Object Type**: The type of object (e.g., report, campaign, dashboard).
- **Action**: The Data at Rest Scanning DLP policy rule action.
- **Severity**: The severity level of the incidents detected by the Data at Rest Scanning DLP policy.
- **Advanced Threat Category**: The detected viruses and spyware for a specific advanced threat category (e.g., Trojan).
- **Threat Super Category**: The detected viruses and spyware for a specific super threat category (i.e., Malware, Sandbox, Spyware, and Virus).
- **Scan Time**: The amount of time, in milliseconds, the Data at Rest Scanning policy took to scan content within the tenant.
- **Document Type**: The type of document uploaded or downloaded during the transaction.
- **Download Time**: The download time, in milliseconds, of the file.
- **Threat Name**: The name of the threat.
- **Owner Name**: The owner of the mailbox where the questionable email is located. It can be a sender (DLP) or a recipient (Malware).
- **DLP Engine**: The [DLP engine](https://help.zscaler.com/zia/about-dlp-engines) that was detected.
- **DLP Dictionary**: The [DLP dictionary](https://help.zscaler.com/zia/about-dlp-dictionaries) that was triggered.
- **DLP Identifier**: The ID number used to search for records. Whenever a DLP rule is hit, and the appropriate alert is configured, an email containing this ID is sent to your auditors.

[Image: The Advanced Filters section in the Assets with Incidents page]

You can select to view one of the following tiles:

- Objects with Incidents Matching a Rule
- Objects with DLP Violation
- Objects with Malware
- Objects with External Collaborators

See image.

Each tile has the following columns:

- **Document Type**: The type of document uploaded or downloaded during the transaction.
- **File ID**: The ID of the file. For example, if a file was scanned multiple times, an admin can use the file ID to view the scan trail.
- **File Name**: The name of the suspicious file detected by the Data at Rest Scanning policy.
- **Repository**: The name of the repository.
- **Project**: The name of the project.
- **Scan Time**: The amount of time, in milliseconds, the Data at Rest Scanning policy took to scan content within the tenant.
- **Severity**: The severity level of the incidents detected by the Data at Rest Scanning DLP policy.
- **Owner**: The owner of the file.
- **Collaboration Scope**: The collaboration scope and permissions for SaaS application tenant files (e.g., Edit).
- **Policy Type**: The type of policy that took action (e.g., DLP).
- **File MD5**: The MD5 hash of the file.
- **File Path**: The path of the file.
- **Non-Provisioned Owner**: The file owners (inside or outside your organization) that are not provisioned to the Internet & SaaS services.

When a non-provisioned file owner within your organization is later provisioned to the Internet & SaaS services, the service begins to log the file owner under the **User**column.

- **Threat Name**: The name of the threat.
- **Advanced Threat Category**: The detected viruses and spyware for a specific advanced threat category (e.g., Trojan).
- **Threat Super Category**: The detected viruses and spyware for a specific super threat category (i.e., Malware, Sandbox, Spyware, and Virus).
- **DLP Dictionary**: The [DLP dictionary](https://help.zscaler.com/zia/about-dlp-dictionaries) that was triggered.
- **DLP Engine**: The [DLP engine](https://help.zscaler.com/zia/about-dlp-engines) that was detected.
- **File Size**: The size of the file.
- **File Type**: The type of file (e.g., CSV, TXT, etc.).
- **Rule Name**: The name of the rule that triggered the session or aggregated sessions.
- **Action**: The Data at Rest Scanning DLP policy rule action.
- **DLP Identifier**: The ID number used to search for records. Whenever a DLP rule is hit, and the appropriate alert is configured, an email containing this ID is sent to your auditors.
- **External Collaborators**: The collaborators outside your organization.
- **Number of External Collaborators**: The number of collaborators outside your organization.
- **File Modification Time**: The last time, by time and date, a file was modified. You can sort this column.
- **Download Time**: The download time, in milliseconds, of the file.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Objects tab in the Source Code Repository app category in the Assets with Incidents page]

For each file, you can click **See Scan History**; you're redirected to the [SaaS Security Insights Logs](https://help.zscaler.com/zia/saas-security-insights-logs) page.

[Image: The Objects tab in the Source Code Repository app category]

You can select to view one of the following tiles:

- Owners of Files with Incidents Matching a Rule
- Owners of Files with DLP Violation
- Owners of Files with Malware
- Owners of Files with External Collaborators

See image.

Each tile has the following columns:

- **Owner**: The owner of the file.
- **Number of Files with Incidents**: The number of files that contain incidents.

You can click on a number, and the **Objects with Incidents - Owners** window appears for that particular owner. In the **Objects with Incidents - Owners** window, the columns shown are the same ones in the **Objects** tab.

Hover over the **Column Menu** icon on the top right of the table to customize these columns by checking and unchecking the ones you want to view or hide on the page and arranging them in the order you want to view them. You can also search for columns. You can export the list.

- **Number of External Collaborators**: The number of collaborators outside your organization.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Owners tab in the Source Code Repository app category in the Assets with Incidents page]

[Image: The Owners tab in the Source Code Repository app category]

You can view the External Collaborators of Files with Incidents Matching a Rule tile.

See image.

The tile has the following columns:

- **External Collaborator**: The collaborator outside your organization.
- **Number of Files with Incidents**: The number of files that contain incidents.

You can click on a number, and the **Objects with Incidents - Collaborators** window appears for that particular external collaborator. In the **Objects with Incidents - Collaborators** window, the columns shown are the same ones in the **Objects** tab.

Hover over the **Column Menu** icon on the top right of the table to customize these columns by checking and unchecking the ones you want to view or hide on the page and arranging them in the order you want to view them. You can also search for columns. You can export the list.

- **Owners**: The owners of the files.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Collaborators tab in the Source Code Repository app category in the Assets with Incidents page]

[Image: The Collaborators tab in the Source Code Repository app category]

You can add advanced filters to tailor certain fields with your specific searches. For example, you might want to filter your page to include a specific thread name; in that case, you can add the advanced filter **File Name** and include the operator **Equals**. You can also select or add other operators to your fields:

- Equals
- Ends with
- Starts with
- Contains
- Does not equal
- Does not start with
- Does not end with
- Does not contain

You can add or remove multiple advanced filters, and you can select, add, or remove operators to best tailor your filtering. Click **Apply** to update the page to reflect your filters or **Reset** to start over.

See image.

The following are the advanced filters you can use:

- **File Name**: The name of the suspicious file detected by the Data at Rest Scanning policy.
- **Number of External Collaborators**: The number of collaborators outside your organization.
- **External Collaborators**: The collaborators outside your organization.
- **File MD5**: The MD5 hash of the file.
- **File Size**: The size of the file.
- **Collaboration Scope**: The collaboration scope and permissions for SaaS application tenant files (e.g., External Collaborators - Edit).
- **File Path**: The path of the file.
- **Project Name**: The name of the project.
- **Repository Name**: The name of the repository.
- **Action**: The Data at Rest Scanning DLP policy rule action.
- **Severity**: The severity level of the incidents detected by the Data at Rest Scanning DLP policy.
- **Advanced Threat Category**: The detected viruses and spyware for a specific advanced threat category (e.g., Trojan).
- **Threat Super Category**: The detected viruses and spyware for a specific super threat category (i.e., Malware, Sandbox, Spyware, and Virus).
- **Scan Time**: The amount of time, in milliseconds, the Data at Rest Scanning policy took to scan content within the tenant.
- **Document Type**: The type of document uploaded or downloaded during the transaction.
- **Download Time**: The download time, in milliseconds, of the file.
- **Threat Name**: The name of the threat.
- **Owner Name**: The owner of the mailbox where the questionable email is located. It can be a sender (DLP) or a recipient (Malware).
- **DLP Engine**: The [DLP engine](https://help.zscaler.com/zia/about-dlp-engines) that was detected.
- **DLP Dictionary**: The [DLP dictionary](https://help.zscaler.com/zia/about-dlp-dictionaries) that was triggered.
- **DLP Identifier**: The ID number used to search for records. Whenever a DLP rule is hit, and the appropriate alert is configured, an email containing this ID is sent to your auditors.

[Image: The Advanced Filters section in the Assets with Incidents page]

You can select to view one of the following tiles:

- Objects with Incidents Matching a Rule
- Objects with DLP Violation
- Objects with Malware

Each tile has the following columns:

- **Document Type**: The type of document uploaded or downloaded during the transaction.
- **File ID**: The ID of the file. For example, if a file was scanned multiple times, an admin can use the file ID to view the scan trail.
- **File Name**: The name of the suspicious file detected by the Data at Rest Scanning policy.
- **File Path**: The path of the file.
- **Last Scan Time**: The last time, by time and date, a file was scanned. You can sort this column.
- **Severity of Last Incident**: The severity level of the file's last incidents detected by the Data at Rest Scanning DLP policy.
- **Bucket Owner**: The name of the owner of the bucket.
- **Bucket Name**: The name of the bucket.
- **Owner**: The owner of the files.
- **Scan Time**: The amount of time, in milliseconds, the Data at Rest Scanning policy took to scan content within the tenant.
- **File Modification Time**: The last time, by time and date, a file was modified. You can sort this column.
- **Non-Provisioned Owner**: The file owners (inside or outside your organization) that are not provisioned to the Internet & SaaS services.

When a non-provisioned file owner within your organization is later provisioned to the Internet & SaaS services, the service begins to log the file owner under the **User**column.

- **File MD5**: The MD5 hash of the file.
- **Collaboration Scope**: The collaboration scope and permissions for SaaS application tenant files (e.g., Edit).
- **Public URL**: The public URL used to access a shared file.
- **File Size**: The size of the file.
- **File Type**: The type of file (e.g., CSV, TXT, etc.).
- **SHA**: The secure hash algorithm (SHA).
- **Number of Collaborators**: The number of file collaborators.
- **Collaborators**: All the file collaborators.
- **DLP Dictionary**: The [DLP dictionary](https://help.zscaler.com/zia/about-dlp-dictionaries) that was triggered.
- **DLP Engine**: The [DLP engine](https://help.zscaler.com/zia/about-dlp-engines) that was detected.
- **Rule Name**: The name of the rule that triggered the session or aggregated sessions.
- **Advanced Threat Category**: The detected viruses or spyware.
- **Policy Type**: The type of policy that took action (e.g., DLP).
- **Download Time**: The download time, in milliseconds, of the file.
- **Threat Name**: The name of the threat.
- **Action**: The Data at Rest Scanning DLP policy rule action.

See image.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Owners tab in the Public Cloud Storage app category in the Assets with Incidents page]

For each file, you can click **See Scan History**; you're redirected to the [SaaS Security Insights Logs](https://help.zscaler.com/zia/saas-security-insights-logs) page.

[Image: The Objects tab in the Public Cloud Storage app category]

You can select to view one of the following tiles:

- Owners of Files with Incidents Matching a Rule
- Owners of Files with DLP Violation
- Owners of Files with Malware
- Owners of Files with External Collaborators

See image.

Each tile has the following columns:

- **Owner**: The owner of the files.
- **Number of Files with Incidents**: The number of files that contain incidents.

You can click on a number, and the **Objects with Incidents** window appears for that particular external collaborator. In the **Objects with Incidents** window, the columns shown are the same ones in the **Objects** tab.

Hover over the **Column Menu** icon on the top right of the table to customize these columns by checking and unchecking the ones you want to view or hide on the page and arranging them in the order you want to view them. You can also search for columns. You can export the list.

- **Collaborators**: The collaborators of the files.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Owners tab in the Public Cloud Storage app category in the Assets with Incidents page]

[Image: The Owners tab in the Public Cloud Storage app category]

You can view the External Collaborators of Files with Incidents Matching a Rule tile.

See image.

The tile has the following columns:

- **Collaborator**: The collaborator of the files.
- **Number of Files with Incidents**: The number of files that contain incidents.

You can click on a number, and the **Objects with Incidents - Collaborators** window appears for that particular external collaborator. In the **Objects with Incidents - Collaborators** window, the columns shown are the same ones in the **Objects** tab.

Hover over the **Column Menu** icon on the top right of the table to customize these columns by checking and unchecking the ones you want to view or hide on the page and arranging them in the order you want to view them. You can also search for columns. You can export the list.

- **Owners**: The owners of the files.

Hover over the **Column Menu** icon on the top right of the table to customize these columns. You can select and deselect the ones you want to view or hide on the page. You can also arrange them in the order you want to view them. You can search for columns.

[Image: The Column Menu for the Collaborators tab in the Public Cloud Storage app category in the Assets with Incidents page]

[Image: The Collaborators tab in the Public Cloud Storage app category]

You can add advanced filters to tailor certain fields with your specific searches. For example, you might want to filter your page to include a specific thread name; in that case, you can add the advanced filter **File Name** and include the operator **Equals**. You can also select or add other operators to your fields:

- Equals
- Ends with
- Starts with
- Contains
- Does not equal
- Does not start with
- Does not end with
- Does not contain

You can add or remove multiple advanced filters, and you can select, add, or remove operators to best tailor your filtering. Click **Apply** to update the page to reflect your filters or **Reset** to start over.

See image.

The following are the advanced filters you can use:

- **File Name**: The name of the file.
- **File ID**: The ID of the file. For example, if a file was scanned multiple times, an admin can use the file ID to view the scan trail.
- **File Path**: The path of the file.
- **SHA**: The secure hash algorithm (SHA).
- **Bucket Name**: The name of the bucket.
- **Non-Provisioned Owner**: The file owners (inside or outside your organization) that are not provisioned to the Internet & SaaS services.

When a non-provisioned file owner within your organization is later provisioned to the Internet & SaaS services, the service begins to log the file owner under the **User**column.

- **File MD5**: The MD5 hash of the file.
- Number of Collaborators
- **File Size**: The size of the file.
- **Action**: The Data at Rest Scanning DLP policy rule action.
- **Severity**: The severity level of the incidents detected by the Data at Rest Scanning DLP policy.
- **Advanced Threat Category**: The detected viruses and spyware for a specific advanced threat category (e.g., Trojan).
- **Threat Super Category**: The detected viruses and spyware for a specific super threat category (i.e., Malware, Sandbox, Spyware, and Virus).
- **Scan Time**: The amount of time, in milliseconds, the Data at Rest Scanning policy took to scan content within the tenant.
- **Document Type**: The type of document uploaded or downloaded during the transaction.
- **Download Time**: The download time, in milliseconds, of the file.
- **Threat Name**: The name of the threat.
- **Owner Name**: The owner of the account where the questionable message is located. It can be a sender (DLP) or a recipient (Malware).
- **DLP Engine**: The [DLP engine](https://help.zscaler.com/zia/about-dlp-engines) that was detected.
- **DLP Dictionary**: The [DLP dictionary](https://help.zscaler.com/zia/about-dlp-dictionaries) that was triggered.

[Image: The Advanced Filters section in the Assets with Incidents page]

[Image: Remove Collaborators window]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-basic-authentication","lastmod":"2026-07-30T09:42Z","nid":"1498526"} -->
## Understanding Basic Authentication

- Source: https://help.zscaler.com/zia/understanding-basic-authentication
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Authentication & Administration > User Management & Authentication Settings > Basic Authentication > Understanding Basic Authentication
- Last modified: 2026-07-30T09:42Z
- Summary: Information on using Basic authentication for Internet & SaaS, and how it works with user enrollment and traffic authentication.

Zscaler supports Basic authentication, a simple authentication scheme built into the HTML protocol. Basic authentication prompts users for a username and password, which are sent as a Base64 encoded string in the HTTP request header.

Basic authentication is not enabled by default. To access this feature, submit a support ticket from the Zscaler Admin Console.

## How Basic Authentication Works with Zscaler

The following diagram provides an overview of the Basic authentication flow with Zscaler:

[Image: Basic Authentication traffic flow]

1. The client sends a request along with the authentication credentials of its corresponding user enrolled with Zscaler.
2. A Public Service Edge for Internet & SaaS (ZIA) calculates the HA1 value for the given credentials and authenticates the user upon successful validation.
3. The traffic proceeds to its destination and a 200 OK verification code is sent back to the Zscaler service and client.

## Basic Authentication Overview

Basic authentication can be integrated with the following Zscaler workflows:

- User Enrollment
- Authenticating Traffic

Basic authentication works with an HA1 value that must be initialized. Therefore, users need to be enrolled to the Zscaler Admin Console via API. This is necessary because Basic authentication is often used for workloads, which may not be able to interactively perform user enrollment on a browser.

For more information about user enrollment, see [Deploying Basic Authentication](https://help.zscaler.com/zia/deploying-basic-authentication).

After users are enrolled, they can browse the internet through an Internet & SaaS proxy and one of several forwarding proxy methods such as Static IP, DPCC, Virtual Service Edge for Internet & SaaS, or with transparent proxy such as GRE and VPN. User traffic from [locations](https://help.zscaler.com/zia/about-locations) can be configured for Basic authentication and the desired forwarding method.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-business-continuity-cloud-components","lastmod":"2026-07-01T12:02Z","nid":"1529488"} -->
## Understanding the Business Continuity Cloud Components

- Source: https://help.zscaler.com/zia/understanding-business-continuity-cloud-components
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > Business Continuity > Understanding the Business Continuity Cloud Components
- Last modified: 2026-07-01T12:02Z
- Summary: Information on Business Continuity Cloud components: Private Policy Cache and Private PAC Servers, and their benefits and functionalities.

The Zscaler-managed Business Continuity Cloud service includes two components, Private Policy Cache and Private PAC Servers, working with the Private Service Edges for Internet & SaaS (ZIA). These components apply the last known good policy configurations to the outgoing traffic and redirect traffic to the dedicated private cloud infrastructure during business continuity mode. Both Private Policy Cache and Private PAC Servers are deployed in redundant pairs in each Business Continuity Cloud site. They are managed by Zscaler and are subject to ongoing updates and enhancements at any time.

The Internet & SaaS Business Continuity Cloud only supports Z-Tunnel 1.0, PAC files, and GRE tunnel connectivity.

To learn more, see [Understanding Zscaler-Managed Business Continuity Cloud](https://help.zscaler.com/zia/understanding-zscaler-managed-business-continuity-cloud).

## Private Policy Cache

This component is integrated into the Private Service Edge infrastructure and acts as a local repository for policy configurations, ensuring business continuity when Zscaler cloud is unreachable.

During public cloud software upgrades, the Business Continuity Cloud upgrade is delayed on purpose to prevent upgrade-related issues. This also delays the update of any new policies or configurations to support fault isolation.

### Key Benefits

Private Policy Cache provides the following benefits:

- Ensures the last known good policies are available when the Zscaler cloud is inaccessible.
- Continuously fetches and syncs tenant-specific configurations (location, users, groups, etc.) during normal operations.
- Automatically integrates version upgrades to ensure consistency in functionality.
- Supports a seamless switch between public and private clouds in business continuity mode.

### Functionality

Private Policy Cache supports the following functionalities:

- During normal operations:
  - Fetches and stores tenant-specific configurations from the cloud and syncs them regularly to be readily available in business continuity mode.
  - Serves as the primary control path for local Service Edge instances, ensuring up-to-date policy availability for business continuity.
- During business continuity:
  - Facilitates access to applications with full cyber and data protection.
  - Operates independently of public clouds to maintain security policies.

## Private PAC Servers

This component hosts the client's PAC files and reroutes traffic to the business continuity private cloud during critical failures.

### Functionality

Private PAC Servers support the following functionalities:

- During normal operations:
  - Receives and locally stores PAC files from the public cloud for each Business Continuity Cloud site.
  - Ensures stored PAC files are geographically and health-aware for seamless failover.
- During business continuity:
  - Hosts disaster recovery PAC files to redirect client requests to the appropriate Business Continuity Cloud.
  - Provides geo-awareness, allowing Zscaler Client Connector to connect to the nearest Business Continuity Cloud based on its IP address or location.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-cipa-compliance","lastmod":"2026-10-28T03:58Z","nid":"1401271"} -->
## Understanding CIPA Compliance

- Source: https://help.zscaler.com/zia/understanding-cipa-compliance
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > URL Filtering > Understanding CIPA Compliance
- Last modified: 2026-10-28T03:58Z
- Summary: Information about the CIPA Compliance rule.

The Children's Internet Protection Act (CIPA) is aimed to prevent children from accessing obscene or harmful content over the internet. To learn more, refer to the [Children's Internet Protection Act (CIPA)](https://www.fcc.gov/sites/default/files/childrens_internet_protection_act_cipa.pdf). Schools or libraries are required to be CIPA compliant to receive discounts on internet access or internal connections through the E-rate program.

To aid schools and organizations to be compliant with the CIPA requirements, Zscaler provides a predefined URL filtering rule ([CIPA Compliance Rule](https://help.zscaler.com/zia/about-cipa-compliance#view-CIPA-comp-rule)) and a control ([Enable CIPA Compliance](https://help.zscaler.com/zia/about-cipa-compliance#Enable-CIPA-Compliance)) to enable the predefined rule. It also provides a [CIPA Compliance Report](https://help.zscaler.com/zia/cipa-compliance-report) which gives insights into the traffic and users that are blocked from accessing the prohibited content based on the CIPA Compliance Rule.

- Enabling CIPA Compliance
- Viewing CIPA Compliance Rule

To activate the **CIPA Compliance Rule**, enable the **Enable CIPA Compliance** option from the **Data Security**> **Inline CASB** > **Advanced Policy Settings**. To learn more, see [Configuring Advanced Policy Settings](https://help.zscaler.com/zia/configuring-advanced-policy-settings).

- Effects of Enabling CIPA Compliance
- Effects of Disabling CIPA Compliance

You cannot enable the **Enable CIPA Compliance** option when:

- The number of URL filtering policy rules exceeds the [limit](https://help.zscaler.com/unified/ranges-limitations).
- A rule with rule order 1 exists with a higher admin rank.

- The **CIPA Compliance Rule** is activated under **Internet Access**> **Policy** > **URL Filtering**.
- The following **Advanced URL Filtering** **Options** under **Data Security**> **Inline CASB** > **Advanced Policy Settings** are enabled. You cannot disable the following options:
  - Enable Suspicious New Domains Lookup
  - Enable AI/ML-based Content Categorization
  - Enable Embedded Sites Categorization
  - Enforce SafeSearch

To learn more, see [Configuring Advanced Policy Settings](https://help.zscaler.com/zia/configuring-advanced-policy-settings).

- The **CIPA Compliance Report** option is enabled under the following locations:
  - Liability Exposure
  - Scheduled Reports

See image.

To learn more, see [CIPA Compliance Report](https://help.zscaler.com/zia/cipa-compliance-report).

- When you disable the **Enable CIPA Compliance**option, a warning message appears and we can add an image. You can get the image in beta; just disable the toggle in **Advanced Settings** and the warning appears.
- The **CIPA Compliance Rule** gets disabled under **Internet Access**> **Policy** > **URL Filtering**. However, you can view the disabled rule.
- The **Advanced URL Filtering** **Options** under the **Data Security**> **Inline CASB** > **Advanced Policy Settings** are set to the recommended policy settings. To learn more, see [Recommended URL & Cloud App Control Policy](https://help.zscaler.com/zia/recommended-url-cloud-app-control-policy#adv-url-policy-settings).

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to**Analytics**> **Reports**> **Interactive Reports**.
2. On the **Standard Reports** tab, go to the **Liability Exposure** section to view the report.

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Analytics**> **Reports**> **Interactive Reports**.
2. On the **Scheduled Reports** tab, click **Add**. The **Add Scheduled Report**window appears.
3. In the **Add Scheduled Report**window, for **Report**, select **CIPA Compliance Report**, and configure the rest of the window.
4. Save and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).

You can view the **CIPA Compliance Rule** under **Internet Access**> **Policy** > **URL Filtering** if you select the **Enable CIPA Compliance** option at least once. To learn more, see Enabling CIPA Compliance.

You can delete the CIPA Compliance Ruleonlywhen you disable the **Enable CIPA Compliance**toggle.

The attributes defined for the rule are as follows:

| Attributes | Value | Description |
| --- | --- | --- |
| Rule Order | 1 | (Editable) Order of precedence of the rule. When the CIPA Compliance Rule is activated for the first time, it takes the highest precedence (rule order 1) by default. The rule order is automatically incremented by 1 for the other rules. You can edit the rule order based on your preference. |
| Admin Rank | 0 to 7 | (Editable) Admin rank of the logged-in user. If the logged-in user does not have an admin rank, then the rule is created with an admin rank 7. |
| Rule Name | CIPA Compliance Rule | (Non-editable) Name of the rule. You cannot create any custom URL filtering rule with the name CIPA Compliance Rule. |
| Rule Status | Disabled/Enabled | (Non-editable) Status of the rule. |
| URL Categories | Adult Sex Education, Adult Themes, Alcohol/Tobacco, Anonymizer, Computer Hacking, Copyright Infringement, Drugs, Gambling, K-12 Sex Education, Lingerie/Bikini, Mature Humor, Militancy/Hate and Extremism, Newly Registered and Observed Domains, Nudity, Other Adult Material, Other Illegal or Questionable, Pornography, Profanity, Questionable, Body Art, Social Networking Adult, Tasteless, Violence, Weapons/Bombs | (Non-editable) List of all the predefined categories under the URL super category, **Legal Liabilities** with predefined URLs and keywords. The custom categories under **Legal Liabilities**are excluded. You cannot add or delete URL categories from the predefined list. However, you can add or delete custom URLs and keywords (CIPA related) from any predefined category under **Legal Liabilities**. |
| HTTP Requests | OPTIONS, GET, HEAD, POST, PUT, DELETE, TRACE, CONNECT, OTHER, ALL | (Non-editable) List of predefined HTTP requests. |
| Users | --- | (Non-editable) Applicable to all the users in the organization. |
| Groups | --- | (Non-editable) Applicable to all the groups in the organization. |
| Departments | --- | (Non-editable) Applicable to all the departments in the organization. |
| Locations | --- | (Non-editable) Applicable to all the locations of the organization. |
| Location Groups | --- | (Non-editable) Applicable to all the location groups of the organization. |
| Time | --- | (Non-editable) Applicable at any time. |
| Protocols | Any | (Non-editable) Applicable to all protocols. |
| Web Traffic | Block | (Non-editable) Access is denied to all the sites that fall under the specified URL categories. |
| Allow Override | Disabled | (Non-editable) No exception is allowed for the blocked sites. |
| Redirect URL | --- | (Non-editable) No redirect URL is configured. |
| Description | --- | (Editable) Additional notes or information about the rule. |

[Image: CIPA Compliance Report]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-cloud-app-categories","lastmod":"2026-10-09T00:12Z","nid":"1399341"} -->
## Understanding Cloud App Categories

- Source: https://help.zscaler.com/zia/understanding-cloud-app-categories
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Cloud Apps > Cloud App Control Policies > Understanding Cloud App Categories
- Last modified: 2026-10-09T00:12Z
- Summary: Information on the Cloud App categories available with Internet & SaaS (ZIA) and which cloud apps are included in the categories.

Cloud app categories are a key part of [Cloud App Control](https://help.zscaler.com/zia/about-cloud-app-control). The service organizes cloud applications into 19 categories. For 11 of the categories, you can [create rules](https://help.zscaler.com/zia/adding-rules-cloud-app-control-policy) to allow or block applications per category. For the other 8 categories, in addition to creating rules to allow or block applications per category, you can also apply granular controls (i.e., the specific actions a user can take within the application) as per your organizational requirements.

## Cloud App Categories with Allow or Block Options

Following are the cloud application categories with the allow or block options. To learn how to view the list of supported cloud applications for each category, see Viewing Supported Cloud Applications.

- **Consumer**
- **Custom Applications**
- **DNS Over HTTPS Services**
- **Finance**
- **Health Care**
- **Hosting Providers**
- **Human Resources**
- **IT Services**
- **Legal**
- **Productivity & CRM Tools**
- **Sales & Marketing**

## Cloud App Categories with Granular Controls

Following are the cloud application categories with granular controls. To learn how to view the list of supported cloud applications for each category, see Viewing Supported Cloud Applications.

- **AI & ML Applications**: Granular controls appear when ChatGPT or Microsoft Copilot are chosen with Application Access set to Allow.
- **Collaboration & Online Meetings**: Granular controls appear when Microsoft Teams, SharePoint Online, Slack, or Webex Meetings are chosen with Application Access set to Allow.
- **File Sharing**: Granular controls appear for all the applications and additional granular controls appear when Box, Dropbox, OneDrive, OneDrive for Business, or Google Drive are chosen with Viewing set to Allow.
- **Instant Messaging**: Granular controls appear for all the applications with Chatting set to Allow.
- **Social Networking**: Granular controls appear for all the applications and additional granular controls appear when LinkedIn is chosen with Viewing set to Allow.
- **Streaming Media**: Granular controls appear for all the applications with Viewing/Listening set to Allow.
- **System & Development**: Granular controls appear for all the applications and additional granular controls appear when GitHub is chosen with Viewing set to Allow.
- **Webmail**: Granular controls appear for all the applications with Viewing Mail set to Allow.

If more than one cloud application with granular controls is selected for a category, then only the actions that are common among the selected applications are displayed.

## Viewing Supported Cloud Applications

To view the supported cloud applications for a cloud app category from the Zscaler Admin Console:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Data Security** > **Inline CASB**> **SaaS/Cloud App Policy**.
2. In the left-side menu, select a cloud app category, then click **Add Rule**.
3. In the **Add Rule** window, click and open the **Cloud Applications**drop-down menu. The drop-down menu lists the supported cloud applications for the selected cloud app category. You can look up a cloud application for a URL using the [URL Lookup](https://help.zscaler.com/zia/looking-up-urls-zscaler-admin-console) tool or the [urlLookup](https://help.zscaler.com/zia/url-categories#/urlLookup-post) API.

[Image: Add Cloud App Control Rule Window]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-customer-notifications","lastmod":"2026-12-02T06:15Z","nid":"1399226"} -->
## Understanding Customer Notifications

- Source: https://help.zscaler.com/zia/understanding-customer-notifications
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Understanding Customer Notifications
- Last modified: 2026-12-02T06:15Z
- Summary: Provides information regarding customer notifications available through the Zscaler Trust Portal or Zscaler Admin Console.

Zscaler provides different types of communications to ensure that you are always well informed. You can view or receive notifications on new service locations or scheduled maintenance windows, product updates, security advisories, and other operational activities, as well as view up-to-date cloud status through the following portals:

- Zscaler Trust Portal
- Zscaler Admin Console

## Service Continuity Customer Notification Protocol

The following table provides information on the Zscaler Service Continuity Customer Notification Protocol:

| Change Type | Typical Frequency | Summary | Notice On Trust | Email Notification |  |
| --- | --- | --- | --- | --- | --- |
| Planned | Security Update | Continous | Real-time threat updates to the cloud | No | No |
| Service Update | Weekly | Cloud optimizations, feature enablement, and service tuning | Standard published maintenance window | No |  |
| Service Upgrade | 3–6 Months | New platform capabilities and enhancements | Yes (minimum 24 hours prior) | Yes (minimum 7 days prior) |  |
| Infrastructure Update | Weekly | Data center and network maintenance. No customer-visible IP address addition or removal. | Yes (minimum 24 hours prior) | No |  |
| Infrastructure Upgrade | Monthly | Customer-visible additions or removals of service locations and IP addresses | Yes (minimum 24 hours prior) | Yes (minimum 60 days prior) |  |
| Secrets Management | Quarterly | SAML Certificate Update | Yes (minimum 2 weeks prior) | Yes (minimum 2 weeks prior) |  |
| Unplanned | Service Incident | N/A | Imminent or occurring service issue impacting multiple customers | Yes (during incident period) | No |

Zscaler's Service Continuity Policy governs how and when we make changes to our services. Our End-of-Sale (EOS) and End-of-Life (EOL) Policy is separate from our Service Continuity Policy. To learn more, see [EOS and EOL Policy](https://help.zscaler.com/eos-eol/eos-and-eol-policy).

You can go to the Zscaler Trust Portal at [https://trust.zscaler.com](https://trust.zscaler.com/) to view insights into cloud operation status, upcoming maintenance, and security updates.

The information on this site is continually updated and maintained through the combined efforts of the Zscaler Operations, Engineering, and Security teams. The site provides a histogram that shows cloud platform issues, and indicators and explanations to help you better understand incidents. You also have access to 90 days of historical data. The subscription service gives you granular control over which service locations and services you want to receive updates for and the ability to add a mailing list to receive the updates.

To have more granular control over what you see, go to [https://trust.zscaler.com](https://trust.zscaler.com/) and create an account:

1. Click **Sign In**or**Subscribe**located on the top-right corner of the page.
2. Click **Sign Up** and fill out the fields.
3. Click **Submit**. You receive an email to verify your account.

To add a group email, after you create your account, do the following:

1. Log in to the Zscaler Trust Portal, select the **drop-down** icon next to your login email, and go to **Settings**. See image.
2. Under the **Group Settings**section, enter your group email. Your group receives the same subscriptions based on your subscriptions.
3. Click **Save Changes**.

You can subscribe to receive notifications on maintenance and cloud status. To control your subscriptions, sign in to your Zscaler Trust Portal account, select the **drop-down** icon next to your login email, and go to the **Subscriptions** page.

See image.

On the Subscriptionspage:

1. Select the cloud you want to manage subscriptions for.
2. **Subscribe All** or **Unsubscribe All** for all notifications on the page.
3. Subscribe to **Scheduled** and **Completed** maintenance notifications.
4. Subscribe to **In Progress**and **Resolved**advisory notifications.
5. Subscribe to notifications for **All** core cloud services, or select which core cloud services you want to subscribe to.
6. Subscribe to **All** service locations, or select which service locations you want to subscribe to.

[Image: The Zscaler Trust Subscriptions page]

In addition to the notifications and bulletins that are posted or subscribed to on the Zscaler Trust Portal, Zscaler also sends the following notifications to the Technical and Business contacts listed on the [Organization](https://help.zscaler.com/unified/configuring-organization-profile) page (Administration > Administration > Organization > Contacts) in the Zscaler Admin Console:

- **Security Updates**: Latest information on vulnerabilities and threats that might affect your organization.
- **Service Updates**: New service and product enhancements, including new service location notifications and cloud release information.
- **Product Updates**: Communication regarding important changes and updates to our service.

Ensure that these contacts are always current. You can enter a group email address to send the notification to an entire team instead of an individual. Additionally, an admin can be subscribed to these updates [when adding or editing an admin](https://help.zscaler.com/zia/adding-zia-admins).

[Image: Navigating to the Settings page in the Zscaler Trust Portal]

[Image: Navigating to the Subscriptions page in the Zscaler Trust Portal]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-data-rest-scanning-policy","lastmod":"2026-04-28T07:49Z","nid":"1401626"} -->
## Understanding the Data at Rest Scanning Policy

- Source: https://help.zscaler.com/zia/understanding-data-rest-scanning-policy
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > SaaS Security > Data at Rest Scanning Policies > Understanding the Data at Rest Scanning Policy
- Last modified: 2026-04-28T07:49Z
- Summary: How to configure Zscaler SaaS Security Data at Rest Scanning policy, which includes the Data Loss Prevention (DLP) and Malware Detection policies.

To enable Amazon S3, Google Cloud Platform, and Microsoft Azure for your organization, contact your Zscaler Account team.

The Data at Rest Scanning policy consists of the [Data Loss Prevention (DLP)](https://help.zscaler.com/zia/about-saas-security-api-dlp) and [Malware Detection](https://help.zscaler.com/zia/about-saas-security-api-malware-detection) policies. You can configure these policies for the following SaaS application types:

- Collaboration
- CRM
- Email
- File sharing
- Gen AI
- ITSM
- Public cloud storage
- Source code repository

## Policy Execution

The Data at Rest Scanning rules consist of a series of logical operators between their criteria. The rules are triggered based on the result of the following logical operations between the criteria:

DLP Engines (`AND`) SaaS Application Tenants (`AND`) [Owners (`OR`) Groups (`OR`) Departments] (`AND`) Collaboration Scope (`AND`) File Type (`AND`) [Trusted Domains (`OR`) Trusted Users].

## Configuring the Data at Rest Scanning Policy

To configure the Data at Rest Scanning policy:

1. Configure the resources that the policies reference:
  - [SaaS application tenants](https://help.zscaler.com/zia/adding-saas-application-tenants) for both your DLP and Malware Detection policies.
  - [Users](https://help.zscaler.com/zia/about-users), [groups](https://help.zscaler.com/zia/about-groups), [departments](https://help.zscaler.com/zia/about-departments), and [DLP engines](https://help.zscaler.com/zia/about-dlp-engines) for your Data at Rest Scanning DLP policies.
2. Define the rules for each policy:
  - [SaaS Security DLP](https://help.zscaler.com/zia/configuring-saas-security-api-dlp-policy)
  - [SaaS Security Malware Detection](https://help.zscaler.com/zia/configuring-saas-security-api-malware-detection-policy)
3. [Configure SaaS Security Scan Schedules](https://help.zscaler.com/zia/configuring-saas-security-api-scan-schedules) for the DLP and Malware Detection policies to inspect content in sanctioned SaaS applications.

When you define a DLP or Malware Detection rule for public cloud storage applications, you can specify buckets or blob containers for inspection. To specify buckets or blob containers for the Zscaler service to inspect:

- When you first define a policy rule for a public cloud storage application, the following fields can’t be changed: Buckets, Bucket Owner, Blob Containers, and Blob Container Owner. You must create and save the rule without configuring these fields.
- After saving the policy rule, create a scan schedule for the tenant. In the table, select the bucket or blob container names to create a list of available buckets or blob containers for the DLP and Malware Detection policies.
- After you create the list and save the scan schedule, you can edit the rule and configure the Buckets, Bucket Owner, Blob Containers, or Blob Container Owner fields.

1. Start scheduled scans from the [SaaS Security Scan Configuration page](https://help.zscaler.com/zia/about-saas-security-api-scan-configuration).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-dedicated-geolocalized-ip","lastmod":"2026-12-02T06:15Z","nid":"1529310"} -->
## Understanding Dedicated Geolocalized IP

- Source: https://help.zscaler.com/zia/understanding-dedicated-geolocalized-ip
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Forwarding Control > Dedicated IP > Zscaler-Managed Dedicated IP > Understanding Dedicated Geolocalized IP
- Last modified: 2026-12-02T06:15Z
- Summary: Information on the Internet & SaaS (ZIA)-dedicated Geolocalized IP feature in the Zscaler Admin Console

For users in a country not serviced by Zscaler Point-of-Presence (PoP), the dedicated geolocalized IP feature can be used to access local content or destinations that restrict access based on the source IP address. However, you must consult with your compliance or legal team to ensure the configuration complies with applicable local laws.

Organizations that are located across the globe often access destinations (local government websites or other restricted entities) that allow access only if the traffic's source IP address is local to the country from where the traffic originates. When the users access these destinations through Zscaler, the client's source IP address reaching the destination is replaced with a Zscaler IP address, which leads to traffic being blocked. This occurs when Zscaler does not host a service location in the origin country and the traffic is routed to the geographically closest Zscaler service location outside the country.

As a solution, Zscaler offers the Dedicated Geolocalized IP (dedicated GeoIP) service that provides you with an egress source IP address that is both dedicated to your organization and mapped to countries of your choice. This enables organizations to maintain full security inspection while ensuring their traffic arrives at the destination with an organization-specific IP address with their correct geographic origin.

For example, let's consider a user in Morocco, where a Zscaler service location is not present, accessing a local government website that allows access only to the local source IP address of the origin country. The traffic is forwarded to the geographically nearest Zscaler service locations located in France. However, by using the geolocalized IP feature, the traffic egresses with a source IP address dedicated to the organization and geographically mapped to the origin country (Morocco), allowing the user to access the local content.

The geolocalized IP feature does not work if the traffic origin country and the destination country are different. For example, when a user in Germany wants to access content in Morocco with an IP address that is dedicated to their tenant and local to Morocco, the traffic is dropped. In such scenarios, Zscaler recommends deploying the Virtual Service Edges for Internet & SaaS, or Private Service Edges for Internet & SaaS, or leveraging Source IP Anchoring with App Connectors deployed in the country of interest.

You can also use the [Geolocalization IP](https://help.zscaler.com/zia/understanding-geolocalization-ip) (GeoIP) feature that assigns a GeoIP address to the user's traffic. However, these GeoIP addresses are shared between multiple organizations and are not dedicated to a specific organization.

The following is a comparison table between the Dedicated IP, Geolocalization IP, and Geolocalized IP features:

| Feature | Dedicated IP | Geolocalization IP (GeoIP) | Geolocalized IP (Dedicated GeoIP) |
| --- | --- | --- | --- |
| **Unique Source IP address** | Yes | No IPs are shared among Zscaler customers. | Yes |
| **IP addresses mapped to the country in the geolocation DBs** | No IPs are local to the city or country of Zscaler service location. | Yes | Yes |
| **Number of IP addresses** | Two IPs assigned per SKU (one pair of IPs assigned per quantity of SKU). | NA IPs are shared among Zscaler customers. | Two pairs of IPs assigned per country chosen by the customer. |
| **Paid license/SKU** | Yes. To learn more, contact your Zscaler Account team. | Only a licensing option is available to all Zscaler customers. Contact Zscaler Support to enable the feature. | Yes. Requires two quantities of the SKU for each country of choice. This is to ensure redundancy within and across service locations. |
| **Forwarding method** | Dedicated IP | GeoIP | GeoIP |
| **Forwarding gateway** | User-defined or default gateway | Automatic. No user configuration needed. | Automatic. No user configuration needed. |

## Traffic Forwarding

The dedicated GeoIP feature leverages Forwarding policies to steer traffic processed by Internet & SaaS to the destination servers, ensuring that the traffic is secure and that the egress source IP address is dedicated to the organization and mapped to the source country. Use the [GeoIP forwarding method](https://help.zscaler.com/zia/configuring-forwarding-policy) to forward traffic via the dedicated GeoIP address as the egress source IP address.

The following steps are the primary process of using a dedicated GeoIP address to forward traffic:

1. Contact the Zscaler Account team to enable the dedicated GeoIP feature for your Internet & SaaS tenant.
2. After you are subscribed, Zscaler assigns two pairs of dedicated GeoIPs to your tenant in the Zscaler Admin Console.
3. Configure GeoIP Forwarding policies and specify all the criteria to be met before forwarding the traffic. The criteria include location, users, network service, applications, source IPs, destination, etc. If you choose no criteria, all the traffic egresses with GeoIP addresses based on the source country.
4. The forwarding gateway configuration is not required. If Zscaler detects a dedicated GeoIP address assigned to the location, the Zscaler service automatically forwards the traffic with a dedicated GeoIP address mapped to the country as the source IP address of the traffic. If you are not subscribed to the dedicated geolocalized IP addresses, Zscaler automatically forwards the traffic using a shared GeoIP address mapped to the country from where the traffic originates.

Zscaler recommends testing destination reachability with the GeoIP forwarding rule (shared IP addresses) before subscribing to the Dedicated GeoIP feature. The dedicated GeoIP addresses assigned to your tenant come from the same IP pools as the [GeoIP](https://help.zscaler.com/zia/understanding-geolocalization-ip) feature. Destinations might not allowlist every dedicated GeoIP address, even if they are mapped to the target country in the [Zscaler Geofeed list](https://config.zscaler.com/downloads/geofeed.csv).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-dlp-engines","lastmod":"2026-11-12T01:34Z","nid":"1401611"} -->
## Understanding DLP Engines

- Source: https://help.zscaler.com/zia/understanding-dlp-engines
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Data Loss Prevention > DLP Dictionaries & Engines > Understanding DLP Engines
- Last modified: 2026-11-12T01:34Z
- Summary: Information on Data Loss Prevention (DLP) engines, including how to build expressions and how to configure the match count for DLP dictionaries in an engine.

A [Data Loss Prevention (DLP) engine](https://help.zscaler.com/zia/about-dlp-engines) is a collection of one or more DLP dictionaries. The Zscaler service provides predefined DLP engines and supports custom DLP engines:

- Predefined DLP Engines: The Zscaler service provides 5 predefined engines (HIPAA, GLBA, PCI, Offensive Language, and Self-Harm & Cyberbullying). These engines contain default DLP dictionaries. For example, the PCI engine contains the Credit Cards and Social Security Number dictionaries. You can also edit predefined engines. To learn more, see [Editing DLP Engines](https://help.zscaler.com/zia/editing-dlp-engines). The Self-Harm & Cyberbullying engine is intended for use by K-12 educators. If you’re an educator, contact your Zscaler Account team to enable this feature.
- Custom DLP Engines: You can create custom DLP engines to detect content that is relevant to your organization on the DLP Engines page or through the cloud service API. You can create a maximum of 512 custom DLP engines. To learn more, see [Adding Custom DLP Engines](https://help.zscaler.com/zia/adding-custom-dlp-engine) and [Understanding Cloud Service and Sandbox Submission APIs.](https://help.zscaler.com/zia/about-api)
- If you use a parent dictionary to configure the engine, you have the option to select a subdictionary, as well. If the parent dictionary doesn't have patterns or phrases defined (i.e., it is being used simply as a container for subdictionaries), then you must select a subdictionary from the drop-down menu. See image. When you use parent and subdictionaries as part of an engine, the Zscaler service evaluates them separately (i.e., parent and subdictionaries can match independently of one another). To learn more about configuring parent and subdictionaries, see [Adding Custom DLP Dictionaries](https://help.zscaler.com/zia/adding-custom-dlp-dictionaries).

## Building Expressions for DLP Engines

When configuring a predefined or custom DLP engine, you can combine DLP dictionaries with operators to create a logical expression. The operators include All (AND), Any (OR), Exclude (AND NOT), and Sum. The Sum operator allows you to specify the sum total of matches that trigger a group of dictionaries specified in the DLP engine.

See image.

To build a DLP engine expression, create subexpressions with operators and dictionaries. Subexpressions determine the logic for how the engine’s dictionaries must trigger in order for the engine to trigger. You can use the Sum operator as part of a subexpression; however, you cannot add a subexpression to an expression or subexpression that uses the Sum operator.

See image.

For example, the following expressions use the same dictionaries. However, because the subexpressions are applied differently, the logic for each expression is different.

- `((ABA Bank Routing Numbers > 0) AND (Credit Cards > 0)) OR (Financial Statements > 0)`
- `(ABA Bank Routing Numbers > 0) AND ((Credit Cards > 0) OR (Financial Statements > 0))`

The following expression uses subdictionaries, which appear in brackets within the expression:

`((Parent Container (Canada) [Canadian Driver License] > 0) AND ((Parent Container (Canada) [Canadian Passport Pattern] > 0)))`

## Configuring the Match Count

Depending on the operator and the dictionary you select, you must also configure the match count value for a dictionary or group of dictionaries when adding them to a DLP engine. The match count is the threshold that triggers a dictionary or group of dictionaries.

See image.

The dictionary or dictionaries trigger only if they find more matches than the number specified. For example:

- If you use the Sum operator in your expression with 3 dictionaries, and you enter a match count of 6, then the policy triggers only if there are 7 or more matches across the 3 dictionaries.
- Similarly, if you use any of the other operators (All, Any, or Exclude) with a dictionary that requires a match count, and you enter a match count of 6, the dictionary triggers only upon finding 7 or more matches in that dictionary. If you select multiple dictionaries with individual match counts, the dictionary is triggered only when the threshold is reached for an individual dictionary.

You can add a dictionary to multiple engines and specify a different match count value each time you add a dictionary to an engine. For example, consider that you want to create a DLP policy rule to block all file uploads containing 5 or more instances of personally identifiable information (PII), and another policy rule to send an email notification whenever a file upload contains at least one instance of PII. In this scenario, you can:

- For your block policy rule, create one DLP engine with PII dictionaries that each have a match count value of 4. You must also ensure that this rule’s order number is before the notification policy rule.
- For your notification policy rule, create a second DLP engine with PII dictionaries that each have a match count value of 0.

To modify the Confidence Score Threshold of a predefined dictionary, you must configure this setting in the dictionary itself. To learn more, see [Configuring the Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

[Image: The DLP Engine expression builder using a parent and subdictionary]

[Image: The DLP Engine expression builder using logical operators for creating an expression]

[Image: The DLP Engine expression builder using a sum operator]

[Image: Subexpressions for the DLP Engine]

[Image: The Match Count for the DLP Dictionary in the DLP Engine]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-edm-index-templates","lastmod":"2026-11-22T06:03Z","nid":"1468391"} -->
## Understanding Exact Data Match Index Templates

- Source: https://help.zscaler.com/zia/understanding-edm-index-templates
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Data Loss Prevention > DLP Exact Data Match > Understanding Exact Data Match Index Templates
- Last modified: 2026-11-22T06:03Z
- Summary: Information about Exact Data Match (EDM) templates and how they are configured, evaluated, and reported as part of your Data Loss Prevention (DLP) policy.

When creating an [Exact Data Match (EDM)](https://help.zscaler.com/zia/about-exact-data-match) index template, you must define your tokens (i.e., criteria) for your data records, and specify at least one primary field. The primary field is a unique key that your DLP policy rules are based on. It is a required field that must be unique based on your data records.

You can configure EDM to function without primary or secondary fields. To learn more, see [Configuring DLP Advanced Settings](https://help.zscaler.com/zia/configuring-dlp-advanced-settings).

The primary field can include any recognized standard format with variable lengths (e.g., credit card numbers) or any custom formats with fixed lengths (e.g., alphabetical values). To learn more, see [Creating an Exact Data Match Template](https://help.zscaler.com/zia/creating-exact-data-match-template).

To learn more about creating and using EDM templates, see:

- Evaluating Your Data and DLP Policies
- Identifying Primary Fields Within Your EDM Index Template
- Evaluating Your Data Records With Your EDM Index Template
- Understanding EDM Template Processing
- Understanding EDM Reporting

Zscaler recommends considering the following before creating an EDM index template:

- Review the DLP policy you want to create and the data you want to protect.
- As you review the DLP policy, consider the data that must be included in your EDM index template.
- Try to create a template where your data records need to be indexed once, and avoid the need to re-index whenever possible.
- Review your data records to avoid potential duplication.

Let's use the following example:

You're a bank with an employee database, and you want to protect your employees' personally identifiable information (PII), as well as their company credit card information.

Your database records contain the following data fields: First Name (Fname), Last Name (Lname), Social Security Number (SSN), Credit Card Number (CCN), Mobile Phone Number, Postal Code, Street Address, and so on.

The DLP dictionaries or engines you need to create within the Zscaler Admin Console, which can then be used in your DLP policies, must cover a series of field combinations to adequately protect your employees' information. So, based on your records in this example, any of the following data field combinations could be used to create a DLP dictionary:

- SSN, Fname, Lname
- CCN, Fname, Lname
- SSN, CCN, Lname
- SSN, CCN, Fname, Lname

However, the EDM index template you create using the Index Tool must allow the dictionary to cover the field combination you require. You can do this by selecting a primary field based on the data field combination you need.

Using the example described in the previous section, specifying a primary field allows you to create a single EDM index template to protect your employees' information, where:

- All the data field combinations you require for an employee PII DLP dictionary and associated policies are covered.
- All the data field combinations you require for a credit card DLP dictionary and associated policies are covered whenever a company credit card is issued to an employee.
- Your employee data records only need to be indexed once.

So, using the Index Tool, you would create an EDM index template that includes the following fields:

- SSN
- CCN
- Fname
- Lname

To create the employee PII DLP dictionary you require, you'd select SSN as a primary field. However, in order to create the company-issued employee credit card DLP dictionary using the same template, you also need to select CCN as a secondary primary field. The other included fields (i.e., Fname, Lname) are applied as Secondary Fields for both dictionaries.

Finally, in this example, BankNum is not a required data field for the DLP policies we want to create later, so it is not included within the template.

See image.

When you create the PII-specific DLP dictionary within the Zscaler Admin Console, it needs to cover a data field combination that includes: SSN with Fname and LNname. So you would select **Exact Data Match** as your **Dictionary Type**, and add the following definition based on the EDM index template you created:

- Employee PII Definition
  - **SSN** selected as the **Primary Field**
  - **Fname** and **Lname** selected as the **Secondary Fields**
  - **All Fields** selected for **Secondary Match On**

See image.

The Zscaler service assumes an AND Boolean operation between the **Primary Field** and the **Secondary Fields**. Also, for **Secondary Match On**, "Any" (i.e., **At Least 1 Field**, **At Least 2 Fields**) assumes an OR operation, while "All" (i.e., **All Fields**) assumes an AND operation.

In other words, the definition above is evaluated by the Zscaler service as: "SSN AND (Fname AND Lname)."

Because CCN is included as your secondary primary field within the EDM index template, you can use the same template for your company credit card-specific DLP dictionary. In this example, it needs to cover the data field combination that includes: CCN with Fname or Lname. So, you can add the following definition without having to re-index your employees' data records:

- Company-Issued Employee CCN Definition See image.
  - **CCN** selected as the **Primary Field**
  - **Fname** and **Lname** selected as the **Secondary Fields**
  - **At Least 1 Field** selected for **Secondary Match On**

In other words, the definition above is evaluated by the Zscaler service as: "CCN AND (Fname OR Lname)."

Using these two DLP dictionaries, the service can then evaluate the following data field combinations when they are added to a DLP engine, which is used to create your DLP policy rules:

- SSN AND (Fname AND Lname)
- CCN AND (Fname OR Lname)

To learn more, see [About DLP Engines](https://help.zscaler.com/zia/about-dlp-engines).

When the Zscaler service evaluates your data records, it only evaluates strings with three characters or more. The service ignores any blank cells (i.e., the service does not consider blank cells to be implicit matches).

For example, you need a PII-specific DLP dictionary that includes SSN with First Name, Last Name, and Date of Birth (DD MM YYYY). First, you create an EDM index template with the following CSV file:

| SSN | First Name | Last Name | Date of Birth |
| --- | --- | --- | --- |
| 123-45-6789 | John | Smith |  |
| 234-56-7891 | Mary |  | 01 01 1990 |
| 354-67-8912 |  | Brown | 02 02 1985 |

You then create a dictionary with the following definition based on your EDM index template:

- Employee PII Definition See image.
  - **SSN**selected as the **Primary Field**
  - **Fname** and **Lname** selected as the **Secondary Fields**
  - **At Least 1 Field** selected for **Secondary Match On**

With this definition, the match occurs when the primary field and at least one secondary field are present. However, if the secondary field is blank, then the match doesn't occur.

If an employee uploads a file containing the SSN "123456789" and First Name "John," the match occurs. If the employee uploads a file containing the SSN "345678912" instead, the match doesn't occur because no secondary fields were matched. In this example, the only available secondary field was "Brown" and it was not present in the document.

You decide to increase the number of secondary fields for your definition:

- Employee PII Definition See image.
  - **SSN** selected as the **Primary Field**
  - **Fname**, **Lname**, and **File Number** selected as the **Secondary Fields**
  - **At Least 2 Fields** selected for **Secondary Match On**

With this definition, the match occurs when the primary field and at least two secondary fields are present. However, if at least one of the secondary fields is blank, then the match doesn't occur.

If an employee uploads a file containing the SSN “234567891,” the First Name “Mary,” and the Date of Birth “01 01 1990,” then the match occurs. If the employee uploads a file containing the SSN “123456789” and the First Name “John” instead, the match doesn’t occur, because the Last Name isn’t present and the Date of Birth is blank.

When you click the Submit button during the creation of an EDM template in the Index Tool, the Zscaler service processes the EDM template to ensure that the template was created properly. The processing by the Zscaler service checks for any issues related to the EDM template such as data errors, primary field duplication errors, and communication errors. If the Zscaler service does not find any issues, then a status of **Completed** is displayed for the EDM template in the Index Tool and the template is available for use in the Zscaler Admin Console. If the Zscaler service does find issues, then an error status is displayed for the EDM template in the Index Tool.

You can view the process details for an EDM template on the Template Details page. This page is accessed by selecting an EDM template row in the Index Tool. The Template Details page displays different information depending on whether the EDM Template process was completed successfully or if there were errors during the process. For completed EDM templates, the following information is displayed on the page:

- Template Detail
- Template Definition

For EDM templates in error, some or all of the following information is displayed on the page:

- Type
- Cause
- Recommended Action
- Log Detail
- Template Detail
- Template Definition

This information provides insight on how to correct an EDM template that is in error.

#### Examples of Primary Duplicate Keys Being Exceeded for EDM Templates

The following examples illustrate how primary duplicate keys can be exceeded across one or multiple EDM templates. All the examples use the 512 duplicate key limit for an individual EDM template and the 2,048 duplicate key limit across multiple EDM templates.

- Example of Duplicate Primary Keys Being Exceeded with One EDM Template
- Example of Duplicate Primary Keys Being Exceeded Across Multiple EDM Templates Using a Single Field
- Example of Duplicate Primary Keys Being Exceeded Across Multiple EDM Templates Using More Than One Field

In this example, the duplicates occur within one EDM template.

| Template Name | Fields in Template |  |  |  |
| --- | --- | --- | --- | --- |
| EDM Template 1 | SSN (Primary Key) 600 Duplicates | CCN (Primary Key) No Duplicates | Fname No Duplicates | Lname No Duplicates |

For this example, after EDM Template 1 is processed, it receives an error status in the Index Tool with *Too many primary key duplicates* as the error type. This template contains 600 duplicates, which exceeds the 512 duplicate limit for an individual EDM template.

In this example, the duplicates are the same for one type of field across multiple EDM templates. The same SSN is duplicated across all the EDM templates.

| Template Name | Fields in Template |  |  |  |
| --- | --- | --- | --- | --- |
| EDM Template 1 | SSN (Primary Key) 400 Duplicates | CCN (Primary Key) No Duplicates | Fname No Duplicates | Lname No Duplicates |
| EDM Template 2 | SSN (Primary Key) 300 Duplicates | CCN (Primary Key) No Duplicates | Fname No Duplicates | Lname No Duplicates |
| EDM Template 3 | SSN (Primary Key) 400 Duplicates | CCN (Primary Key) No Duplicates | Fname No Duplicates | Lname No Duplicates |
| EDM Template 4 | SSN (Primary Key) 300 Duplicates | CCN (Primary Key) No Duplicates | Fname No Duplicates | Lname No Duplicates |
| EDM Template 5 | SSN (Primary Key) 400 Duplicates | CCN (Primary Key) No Duplicates | Fname No Duplicates | Lname No Duplicates |
| EDM Template 6 | SSN (Primary Key) 300 Duplicates | CCN (Primary Key) No Duplicates | Fname No Duplicates | Lname No Duplicates |

For this example, after the EDM templates are processed, EDM Template 1 through EDM Template 5 receive a completed status in the Index Tool. Each of these templates does not exceed the 512 primary duplicate limit for an individual EDM template and the combined number of primary duplicates across your organization is 1,800, which is below the 2,048 duplicate key limit across multiple EDM templates.

EDM Template 6 receives an error status in the Index Tool with a *primary key limit* error type and an EDM Indexing Failed Schemas notification is displayed on the Notification pane of the Zscaler Admin Console listing this template name. This template does not exceed the 512 primary duplicate limit for an individual template, but with the addition of this template, the 2,048 primary duplicate key limit across multiple EDM templates has been exceeded for your organization. There were 1,800 duplicates after EDM Template 5 was processed, but now with the addition of EDM Template 6 of 300, that would make 2,100 duplicates.

To correct the primary duplicate error that occurred in EDM Template 6, you need to analyze not only that template but all the other templates that preceded it to identify how to correct and rectify the primary duplicate error.

In this example, the duplicates are the same for different types of fields across multiple EDM templates. The same number is duplicated across SSN, Account Number, Gambler Number, and Patient ID.

| Template Name | Fields in Template |  |  |  |
| --- | --- | --- | --- | --- |
| EDM Template 1 | SSN (Primary Key) 400 Duplicates | CCN (Primary Key) No Duplicates | Fname No Duplicates | Lname No Duplicates |
| EDM Template 2 | Account Number (Primary Key) 300 Duplicates | CCN (Primary Key) No Duplicates | Fname No Duplicates | Lname No Duplicates |
| EDM Template 3 | SSN (Primary Key) 400 Duplicates | CCN (Primary Key) No Duplicates | Fname No Duplicates | Lname No Duplicates |
| EDM Template 4 | Gambler Number (Primary Key) 300 Duplicates | CCN (Primary Key) No Duplicates | Fname No Duplicates | Lname No Duplicates |
| EDM Template 5 | SSN (Primary Key) 400 Duplicates | CCN (Primary Key) No Duplicates | Fname No Duplicates | Lname No Duplicates |
| EDM Template 6 | Patient ID (Primary Key) 300 Duplicates | CCN (Primary Key) No Duplicates | Fname No Duplicates | Lname No Duplicates |

For this example, after the EDM templates are processed, EDM Template 1 through EDM Template 5 receive a completed status in the Index Tool. Each of these templates does not exceed the 512 primary duplicate limit for an individual EDM template and the combined number of primary duplicates across your organization is 1,800, which is below the 2,048 duplicate key limit across multiple EDM templates.

EDM Template 6 receives an error status in the Index Tool with a *primary key limit* error type and an EDM Indexing Failed Schemas notification is displayed on the Notification pane of the Zscaler Admin Console listing this template name. This template does not exceed the 512 primary duplicate limit for an individual template, but with the addition of this template, the 2,048 primary duplicate key limit across multiple EDM templates has been exceeded for your organization. There were 1,800 duplicates after EDM Template 5 was processed, but now with the addition of EDM Template 6 of 300, that would make 2,100 duplicates.

To correct the primary duplicate error that occurred in EDM Template 6, you would need to analyze not only that template but all thecriteria other templates that preceded it to identify how to correct and rectify the primary duplicate error.

[Image: Defining an Exact Data Match dictionary type for employee PII CCN criteria on the Add DLP Dictionary page]

[Image: Defining an Exact Data Match dictionary type for employee PII SSN criteria on the Add DLP Dictionary Page]

[Image: Defining an Exact Data Match dictionary type for employee PII SSN criteria on the Add DLP Dictionary Page]

For reporting purposes, the Zscaler service provides a total `matchCount`, as well as the `triggers` that help determine that count. Total `matchCount` logic is based on the number of unique sets of matches found in the content. The logic also applies to multiple templates used in the same dictionary.

- Example 1
- Example 2
- Example 3
- Example 4
- Example 5

Use the following CSV file for the following example:

```
AlphaNum1, AlphaNum2, AlphaNum3
aaa, 111, abc
bbb, 222, cde
aaa, 444, 111
```

Dictionary logic:

- `AlphaNum1`: The primary field.
- `AlphaNum2`and `AlphaNum3`: The secondary field.
- Primary field AND any 1 out of 2 secondary field matches needed.

Upload Text:

```
aaa, 111
```

Dictionary matches rows:

```
aaa
,
111
, abc
aaa
, 444,
111
```

`matchCount` is 1 because the upload text has 1 unique match (`aaa, 111`).

Using the same CSV file, index, and dictionary as the previous example:

```
AlphaNum1, AlphaNum2, AlphaNum3
aaa, 111, abc
bbb, 222, cde
aaa, 444, 111
```

Dictionary logic:

- `AlphaNum1`: The primary field.
- `AlphaNum2`and `AlphaNum3`: The secondary fields.
- Primary field AND any 1 out of 2 secondary field matches needed.

Upload Text:

```
aaa, 111, abc
```

Dictionary matches rows:

```
aaa, 111
,
abc
aaa
, 444,
111
```

`matchCount` = 1 because the upload text has 1 unique match (`aaa, 111, abc`).

Use the following CSV file for the following example:

```
LASTNAME, SSN, ACCOUNT NUMBER, ZIP CODE
DOE,111222333,123456789000, 95132
DOE,111222444,123456789000, 95134
DOE,111222555,123456789000, 95135
```

Dictionary logic:

- 2 out of 4 field matches needed.

Upload text:

```
DOE 123456789000
```

Dictionary matches rows:

```
DOE
,111222333,
123456789000
, 95132
DOE
,111222444,
123456789000
, 95134
DOE
,111222555,
123456789000
, 95135
```

MatchCount = 1 because the upload text has 1 unique match (`DOE``,``123456789000`).

Use the following CSV file for the following example:

```
ssn, FirstName, LastName
123, abc, xyz
123, xyz, abc
```

Dictionary logic:

- Dictionary A: Match primary AND match all secondary fields.
- Dictionary B: Match primary AND match any one secondary field.

Upload Text 1:

```
123, abc
```

Dictionary matches:

Dictionary B, `matchCount`= 1.

Upload Text 2:

```
123, xyz
```

Dictionary matches:

Dictionary B, `matchCount`= 1.

Upload Text 3:

```
123, abc, xyz
```

Dictionary matches:

Dictionary A, `matchCount` = 1 AND dictionary B, `matchCount`= 1.

Upload Text 4:

```
123, abc, xyz
123, abc
123, xyz
```

Dictionary matches rows:

```
ssn, FirstName, LastName
123, abc, xyz
123, xyz, abc
```

Dictionary A, `matchCount` = 1 AND dictionary B, `matchCount`= 1.

For the following example, see how the logic applies to multiple templates in the same dictionary.

CSV1 file to index:

```
AlphaNum1, AlphaNum2, AlphaNum3
aaa, 111, abc
bbb, 222, cde
aaa, 444, 111
```

CSV2 file to index:

```
AlphaNum1, AlphaNum2
111, abc
bbb, 222
```

Dictionary logic:

- Template 1
  - `AlphaNum1`: The primary field.
  - `AlphaNum2`and `AlphaNum3`: The secondary fields.
- Template 2:
  - `AlphaNum1`: The primary field.
  - `AlphaNum2`: The secondary field.

Dictionary:

- Template 1
  - `AlphaNum1`: The primary field.
  - `AlphaNum2` and `AlphaNum3`: The secondary fields.
  - 1 out of 2 matches needed.
- Template 2
  - `AlphaNum1`: The primary field.
  - `AlphaNum2`: The secondary field.
  - All matches needed.

Upload Text:

```
aaa, 111, abc
```

Dictionary 1 matches rows:

```
aaa, 111, abc
aaa
, <444>,
111
```

- Template A, `matchCount` = 1 because the upload text has 1 unique match (`aaa, 111, abc`),
- Template B, `matchCount` = 1 because the upload text has 1 unique match (`111, abc`).

[Image: Zscaler Index Tool on EDM Index Template field selection page]

[Image: Defining an Exact Data Match dictionary type for employee PII SSN criteria on the Add DLP Dictionary page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-end-user-reports","lastmod":"2026-05-27T03:00Z","nid":"1533607"} -->
## Understanding End User Reports

- Source: https://help.zscaler.com/zia/understanding-end-user-reports
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Endpoint Data Loss Prevention > Endpoint Data Scan > Understanding End User Reports
- Last modified: 2026-05-27T03:00Z
- Summary: This article provides information about where the End User Report configuration and how to view the generated report after the endpoint data scan is run.

The Endpoint Data Scan feature is designed to help users identify sensitive files stored locally and to highlight instances of improperly stored sensitive data on their local devices. To encourage secure data storage practices, reduce security risks, and promote a culture of compliance throughout the organization, end users can receive daily reports and actionable guidance regarding any sensitive files found. Admins can configure the message to guide the user and provide best practices for storing sensitive files on their endpoints. This allows end users to clean up or secure sensitive information and take an active role in protecting organizational data.

## Configuring End User Reports

While configuring End User Reports, admins can do the following:

- Exclude scanning based on entities, files, or folders. This allows admins to avoid scanning user profiles based on user groups, departments, or individual endpoints, as well as excluding system directories, temporary folders, or specific files that do not contain business data.
- Enable an End User Report to show users which files on their devices were stored and classified as sensitive. A file is considered sensitive if it contains at least one of the DLP Engines or AI & ML Categories. They can customize the message, set a schedule, and include guidelines or best practices on how end users should handle or relocate sensitive files.

End User Reports are hidden by default. Admins can configure End User Reports from Analytics > Endpoint Data Scan > Configurations. End User Reports can be enabled and configured to appear only if a specified file count threshold (ranging from 1 to 100,000, with a default of 10) is met. Admins can define specific days (default Monday to Friday) and hours (default 09:00 to 17:00) for report display. They can choose whether to expose sensitive data categories like Dictionaries, DLP Engines, and AI & ML Categories, all of which are disabled by default. A customizable message can also be displayed to end users, with a default option provided. To learn more, see [Configuring Endpoint Data Scan, Endpoint Settings, and Channels](https://help.zscaler.com/zia/configuring-endpoint-data-scan-endpoint-settings).

See image.

## Viewing End User Reports

After the Endpoint Data Scan is completed, the end user receives a notification with the number of sensitive files found locally. End users can click View Filesto see a full list of locally stored sensitive files and open them directly from the report to easily locate, move, or delete them according to best practices.

See image.

End users can also access the latest report using the Context menu by right-clicking the desktop > Zscaler > Open Data Scan Report. End users can filter the report based on date, file type, or file content.

End users can view the following information in the report:

- **Number of sensitive files found**: Displays the list of detected sensitive files along with a graphical representation showing last week's progress.
- **Customized message:**The customized message is available in the Attention Required section of the report.
- **File Name**
- **File Path**
- **File Size**
- **DLP Engines**: Displays the DLP engine details, if configured by the admin.
- **AI & ML Categories:** Displays the AI & ML categories, if configured by admin.
- **Access Time**
- **SHA 256**

See image.

[Image: End User Reports shows the number of sensitive files detected, DLP engines, AI & ML categories etc.]

[Image: Notification Message showing the customized message and the View Files button, which users can click to view the sensitive files identified on their device.]

[Image: The Configuration Page allows the admin to configure the End User Report.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-endpoint-policy-enforcement","lastmod":"2026-07-09T12:30Z","nid":"1463201"} -->
## Understanding Endpoint Policy Enforcement

- Source: https://help.zscaler.com/zia/understanding-endpoint-policy-enforcement
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Endpoint Data Loss Prevention > Understanding Endpoint Policy Enforcement
- Last modified: 2026-07-09T12:30Z
- Summary: Information on how the Zscaler Endpoint Data Loss Prevention (DLP) uses rules to inspect and enforce policies on the activities that end users take with sensitive data on endpoints.

Zscaler Endpoint Data Loss Prevention (DLP) uses DLP engines consisting of rules and exception rules to inspect and enforce policies that monitor activities that users take on endpoints. Your Endpoint DLP policy can monitor activities across multiple channels (i.e., printing, saving to removable storage, uploading to personal cloud accounts, or saving to network shares) that involve sensitive data on endpoints.

At a high level, Endpoint DLP monitors activity and enforces policy in the following ways:

- At startup, Endpoint DLP runs inventory and classification scans on an endpoint to identify and categorize data. Classification scans always run after inventory scans. Each time the Endpoint DLP policy changes, an inventory and classification scan runs on the endpoint.
- When a user performs a monitored activity that involves sensitive data, the rule engine evaluates all rules. If multiple rules match, the rule engine selects the rule with the most restrictive action and the highest rule order.
- Before executing the matching rule, however, the rule engine looks for exception rules, which inherit rule order from parent rules. The engine evaluates exception rules according to rule order and selects the first matching exception rule, which then takes the place of the parent rule.

To learn more, see [Step-by-Step Configuration Guide for Zscaler Endpoint DLP](https://help.zscaler.com/zia/step-by-step-endpoint-dlp).

## Endpoint Policy Enforcement Examples

Knowing how the Zscaler service applies your policies in different scenarios helps you understand why certain policies do or do not trigger based on end-user activity. It also ensures that your organization's data is secured as expected. Consider the following policy enforcement examples:

### Example 1 (Rules)

Consider an Endpoint DLP policy that consists of the following rules:

| **Rule ID** | **Rule Order** | Channel | Description | User/Group | Action | Severity | **Email Notification** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | 1 | Removable Storage | Request user confirmation when copying files that contain Payment Card Industry (PCI) data | Any | Confirm | Low | Yes |
| R2 | 2 | Removable Storage | Block copying of source code | Engineering | Block | Medium | No |
| R3 | 3 | Removable Storage | Block copying of HIPAA information | Any | Block | High | No |

#### Rules Scenario 1

An end user in the Engineering department copies a ZIP file that includes files with PCI data, source code, and HIPAA information. Endpoint DLP determines the following:

- All three rules match, but R2 and R3 have the most restrictive action.
- R2 has a higher rule order, so the service executes that rule, with a severity of Medium and no email notification.
- R1 and R3 are logged as having matched.

#### Rules Scenario 2

An end user in the HR department copies a ZIP file that includes files with PCI data, source code, and HIPAA information. Endpoint DLP determines the following:

- R1 and R3 match, but R3 has the most restrictive action.
- The service executes R3, with a severity of High and no email notification.
- R1 is logged as having matched.

### Example 2 (Exception Rules)

Now, consider the following exception rules associated with the same Endpoint DLP rules:

| **Rule ID** | **Rule Order** | Channel | Description | User/Group | Action | Severity | **Email Notification** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | 1 | Removable Storage | Request user confirmation when copying files that contain Payment Card Industry (PCI) data | Any | Confirm | Low | Yes |
| *R1.1* | 1.1 | Removable Storage | Block if contains data marked *Confidential* | Any | Block | High | Yes |
| *R1.2* | 1.2 | Removable Storage | Exclude VP of Finance and CFO | VP Finance, CFO | Allow | Info | No |
| R2 | 2 | Removable Storage | Block copying of source code | Engineering | Block | Medium | No |
| *R2.1* | 2.1 | Removable Storage | Request user confirmation if Director or VP | Director or VP | Confirm | Medium | No |
| R3 | 3 | Removable Storage | Block copying of HIPAA information | Any | Block | High | No |

#### Exception Rules Scenario 1

The Director of Engineering copies a ZIP file that includes files with PCI data, source code, and HIPAA information. Endpoint DLP determines the following:

- All three rules match, but R1 and R2 have exception rules.
- R1.1 does not match (ZIP does not contain files marked *Confidential*).
- R1.2 does not match (user is not a VP or CEO).
- R2.1 matches (user is Director of Engineering), so R2.1 replaces R2.
- The matched rules are R1, R2.1, and R3; however, R3 has the most restrictive action, so the engine executes R3. The incident has a severity of High and does not trigger an email notification.
- Rules R1 and R2.1 are logged as having matched.

#### Exception Rules Scenario 2

The Chief Financial Officer (CFO) copies a ZIP file that includes files with PCI data, source code, and HIPAA information. Endpoint DLP determines the following:

- R1 and R3 match.
- R1 has exception rules.
- R1.1 does not match (ZIP does not contain files marked *Confidential*).
- R1.2 matches (user is CFO), so R1.2 replaces R1.
- The matched rules are R1.2 and R3; however, R3 has the most restrictive action, so the engine executes R3. The incident has a severity of High and does not trigger an email notification.
- Rule R1.2 is logged as having matched.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-exact-data-matching","lastmod":"2026-11-02T07:46Z","nid":"1547094"} -->
## Understanding Exact Data Matching

- Source: https://help.zscaler.com/zia/understanding-exact-data-matching
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Endpoint Data Loss Prevention > Endpoint Data Scan > Sensitive Information > Understanding Exact Data Matching
- Last modified: 2026-11-02T07:46Z
- Summary: This article describes the working of the Exact Data Matching in Endpoint Data Scan.

Exact Data Matching (EDM) is an advanced data loss prevention (DLP) technique that finds specific data values that are important to the organization and need to be protected rather than finding general data patterns or formats only. For example, an organization can detect the exact match of a customer's credit card number, rather than detecting only the pattern, to enhance detection accuracy and reduce false positives.

Using [Exact Data Match (EDM) index templates](https://help.zscaler.com/zia/creating-exact-data-match-template) allows the Zscaler service to identify a record from a structured data source that matches predefined criteria. In either case, identifying and correlating multiple tokens that contribute to a particular record, to identify ownership of that data, is crucial. To learn more, see [Understanding Exact Data Match Index Templates](https://help.zscaler.com/zia/understanding-edm-index-templates) and [About Exact Data Match](https://help.zscaler.com/zia/about-exact-data-match).

The following is the EDM workflow:

1. Use the Index Tool and Configure EDM: Create EDM entries using the [Index Tool](https://help.zscaler.com/zia/about-index-tool). Follow the same process as inline web DLP, as the rule evaluation for endpoint EDM occurs in the cloud. Define a dictionary with the EDM type, add it to a DLP engine, and select it within your Endpoint DLP rules. To learn more, see[Creating an Exact Data Match Template](https://help.zscaler.com/zia/creating-exact-data-match-template).
2. Configure EDM on the Endpoint Data Scan page:
  1. Authorize Users to Run the Optimizer Tool: Go to Data Security > Endpoint DLP > Endpoint Data Scan > Sensitive Information > Exact Data Match (EDM) > Settings and assign user permissions to run the EDM Optimizer. To learn more, see [About Endpoint Data Scan Sensitive Information: Exact Data Match](https://help.zscaler.com/zia/about-endpoint-data-scan-sensitive-information-exact-data-match).
  2. Enable EDM Settings: On the Endpoint Settings page (Data Security > Endpoint DLP > Endpoint Data Scan > Configuration > Endpoint Settings), enable Continuous Classification and EDM settings, then activate the policy. To learn more, see [Configuring Endpoint Settings](https://help.zscaler.com/zia/configuring-endpoint-data-scan-endpoint-settings-channels).
3. Create the Prefilter Criteria on the Endpoint Using the EDM Optimizer:
  1. Launch EDM Optimizer: On an endpoint used by an authorized user, right-click the CSV file used for indexing and select Zscaler> EDM Optimizer. See image. You must use the exact same CSV file that was uploaded to the Index Tool.
  2. Select Columns and Define Column Types: Select at least three columns to serve as the prefiltering criteria. Designate each column as either a Dictionary (for named entities) or a Regular Expression (for pattern-based data like IDs). Using Regular Expressions improves performance when data, such as a Customer ID, follows a predictable pattern.
  3. Validate and Create EDM**:** Click **Create Exact Data Matching**. The tool validates that the selected column types match at least 90% of the CSV data to ensure accuracy. See image. If the match rate is below 90%, then you must fine-tune the regular expression, switch to a dictionary type, or select different columns. The tool generates the local prefiltering criteria file after validation.
4. Activation and Distribution:
  1. Activate the Prefilter File: After the EDM file is created via the optimizer, the admin must [activate](https://help.zscaler.com/zia/activating-device-control-policy-rules-configuration-indexed-documents-changes) the newly created EDM. See image.
  2. Distribute to Endpoints: After the EDM is activated, the EDM prefilter criteria are automatically pushed to all managed endpoints.
5. Inspection and Enforcement:
  1. Continuous Classification: As part of the continuous classification scan, Endpoint DLP evaluates the prefilter criteria. If a file matches these criteria, then it is flagged as an EDM candidate.
  2. Cloud Inspection: Flagged candidate files are sent to the cloud for full EDM inspection. After the cloud confirms a match, the classification result is stored locally on the endpoint.
  3. Policy Enforcement: The endpoint uses the stored classification to enforce DLP policies across supported channels (i.e., removable storage, network shares, personal cloud storage, application file access and printing). Enforcement works even when the device is offline.

Limitations include:

- EDM is not supported for Clipboard.
- Printing is only supported on Windows when using Microsoft Office or Adobe Reader.

[Image: Launch the EDM Optimizer from the Context Menu]

[Image: Create Exact Data Match by setting the columns in the EDM Optimizer]

[Image: Activate the EDM file in the Activation Status tab]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-extranet-application-support","lastmod":"2026-12-09T09:43Z","nid":"1508696"} -->
## Understanding Extranet Application Support

- Source: https://help.zscaler.com/zia/understanding-extranet-application-support
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > Extranet > Understanding Extranet Application Support
- Last modified: 2026-12-09T09:43Z
- Summary: Information on Extranet Application Support and how it is implemented for the Zscaler service.

Zscaler Extranet Application Support leverages both Internet & SaaS (ZIA) and Private Access (ZPA) to provide organizations with a secure way to access resources that are not secured with the Zscaler service. It also allows your business partners to access applications secured with the Zscaler service on your organization's network. This is typically accomplished by building site-to-site VPN tunnels that present several challenges including:

- Preventing lateral threat movement.
- Limiting access to authorized apps.
- Multiple solutions are needed for on-premises and remote employees.
- Organizations looking to access resources from multiple partners face additional organizational and financial difficulty.

Zscaler Extranet Application Support enables bidirectional resource access between your organization and a partner through secure [IPSec tunnels](https://help.zscaler.com/zia/understanding-ipsec-vpns) without requiring partners to install any additional hardware or software.

Extranets are created on the [Extranet page](https://help.zscaler.com/zia/about-extranet) in the Zscaler Admin Console and then assigned to [locations](https://help.zscaler.com/zia/about-locations). Each extranet has traffic selectors and DNS servers specified for it. A traffic selector is an IPSec traffic-steering rule for forwarding traffic between tunnels. Each traffic selector can contain multiple IP address ranges and uses the industry standard IKEv2 protocol. You can select specific traffic selectors and DNS servers when assigning an extranet to a location or use defaults that are designated during configuration.

Extranet Application Support does not support NULL encryption for IPSec IKE Phase 2 configuration. Zscaler recommends using the AES-GCM-based encryption algorithm instead.

The Zscaler service facilitates the creation and management of extranets, and Private Access manages user access to extranet resources. Extranet resources can be designated in Private Access when configuring [server groups](https://help.zscaler.com/zpa/configuring-server-groups) and [application segments](https://help.zscaler.com/zpa/configuring-application-segments). You can [configure access policies](https://help.zscaler.com/zpa/configuring-access-policies) to manage extranet applications.

## Traffic Flow for Extranet Application Support

This is the typical traffic flow for users accessing extranet resources:

1. A user with Zscaler Client Connector initiates their connection to an extranet application. User eligibility is checked by a Public Service Edge for Private Access.
2. After the user is authorized, the Public Service Edge for Private Access sends a request to a Public Service Edge for Internet & SaaS which forwards the request through an IPSec tunnel to the extranet partner's IPSec gateway.
3. The request is forwarded to the designated DNS server and then sent through the right tunnel to the partner service location based on the designated traffic selector.
4. After DNS resolution, the application payload is sent by the Public Service Edge for Internet & SaaS back to the Public Service Edge for Private Access.
5. Private Access forwards the application payload to the Zscaler Client Connector user.

[Image: Extranet organization to partner traffic flow]

This is the typical traffic flow for partners accessing resources on your organization's network:

1. The partner user initiates a DNS resolution request over the IPSec tunnel.
2. If the DNS request is valid, the Public Service Edge for Internet & SaaS sends an ephemeral DNS response back to the partner user.
3. The partner user's traffic is forwarded to the Zero Trust Exchange (ZTE) through the IPSec tunnel.
4. The partner user's traffic is inspected by Internet & SaaS policies and validated by the Private Access access policy.
5. The application is delivered to the partner from your organization's service location through the App Connector, ZTE, and IPSec tunnel.

[Image: Extranet partner to organization traffic flow]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-firewall-capabilities","lastmod":"2026-12-02T06:15Z","nid":"1402371"} -->
## Understanding Firewall Capabilities

- Source: https://help.zscaler.com/zia/understanding-firewall-capabilities
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Firewall > Understanding Firewall Capabilities
- Last modified: 2026-12-02T06:15Z
- Summary: Information on Zscaler's Firewall capabilities and policies.

The Zscaler cloud provides integrated cloud-based next-generation firewall capabilities that allow granular control over your organization's outbound TCP, UDP, and ICMP traffic.

Zscaler works with multiple firewall partners, and [provides a separate deployment guide for each partner](https://help.zscaler.com/zscaler-technology-partners/zscaler-and-firewall-technology-partner-deployment-guides).

You can configure the following Firewall policies:

- [Firewall Filtering Policy](https://help.zscaler.com/zia/about-firewall-control): Add rules to allow or block specified types of traffic from your network to the internet. You can also specify how the sessions are logged.
- [NAT Control Policy](https://help.zscaler.com/zia/about-nat-control): Add rules to perform destination NAT. You can redirect traffic to specific IP addresses or ports.
- [DNS Control Policy](https://help.zscaler.com/zia/about-dns-control): Add rules to allow or block DNS requests, redirect requests to a different DNS server, or redirect DNS responses by substituting the IP address in a DNS response with a preconfigured IP address.
- [IPS Control Policy](https://help.zscaler.com/zia/about-ips-control): Add rules to control and protect your traffic from intrusion over all ports and protocols using signature-based detection.

[Configuring Firewall policies](https://help.zscaler.com/zia/configuring-firewall-policies) requires configuring the 4 policies in the preceding list as applicable and [enabling the firewall](https://help.zscaler.com/zia/enabling-firewall-locations) for your locations. You might also need to enable [IPv6 configuration](https://help.zscaler.com/zia/understanding-ipv6-support), create [source](https://help.zscaler.com/zia/how-do-i-configure-source-ip-groups) and [destination IP](https://help.zscaler.com/zia/how-do-i-configure-destination-ip-groups) groups, modify [network services](https://help.zscaler.com/zia/about-network-services), create [network application groups](https://help.zscaler.com/zia/about-network-application-groups), and configure [custom ports](https://help.zscaler.com/zia/configuring-custom-ports).

Configuring a Firewall policy also requires the following:

- An organization must forward its IP traffic from a known location.
- If your organization wants to apply Firewall policies at the user level, user authentication and surrogate IP must be enabled. Otherwise, the Zscaler Firewall service applies organization and location policies.

## Standard and Advanced Firewall

The following table lists the features and functionalities offered by Standard and Advanced Firewall:

| Features and Functionalities | Standard Firewall | Advanced Firewall |
| --- | --- | --- |
| Firewall policies based on the following criteria: [Network and Application Services](https://help.zscaler.com/zia/about-network-services): Manage your traffic based on network services and application services that are designated to use specific IP addresses, ports, and protocols (5-tuple firewall).; **FQDN Filtering**:Control your network traffic based on fully qualified domain names (FQDN) and wildcard FQDN*.; [Location Awareness](https://help.zscaler.com/zia/about-locations): Enforce policies on internet traffic from known locations (locations configured in the Zscaler Admin Console), sublocations, and remote users.; **User Awareness**: Define granular policies based on [users](https://help.zscaler.com/zia/about-users), [groups](https://help.zscaler.com/zia/about-groups), and [departments](https://help.zscaler.com/zia/about-departments).; [Application Awareness](https://help.zscaler.com/zia/about-network-applications): Identify and control traffic that belongs to network applications using deep packet inspection (DPI). | Supported with limitations: User Awareness and Application Awareness criteria are notsupported; Only 10 Firewall Filtering rules are allowed | Supported |
| [Destination NAT](https://help.zscaler.com/zia/about-nat-control): Create rules to redirect your traffic to specific IP addresses and ports within a network using destination NAT. | Supported | Supported |
| [FTP Traffic Control](https://help.zscaler.com/zia/understanding-ftp-control): Use configuration settings to manage native FTP traffic and FTP over HTTP traffic. Configure policies to allow access to specific FTP sites. | Supported | Supported |
| [DNS Security and Control](https://help.zscaler.com/zia/about-dns-control): Define granular DNS filtering policies to control DNS attributes, requests, and responses. Optimize DNS resolution using Zscaler Trusted DNS Resolver hosted in Zscaler service locations. | Supported (only 64 rules are allowed) | Supported |
| [DNS Tunnel and DNS Application Control](https://help.zscaler.com/zia/detecting-and-controlling-dns-tunnels): Secure your DNS traffic from DNS tunneling, malicious domains, malware, and phishing attacks. Control DNS applications including web pages, social networking sites, search engines, and network services at the DNS level. | N/A | Supported |
| [IPS Control](https://help.zscaler.com/zia/about-ips-control): Use signature-based IPS to monitor your traffic in real time and protect your network against identified threats over all ports and protocols. In addition to the signatures managed by Zscaler, create and deploy custom IPS signature rules to identify unique threats that are specific to your organization's requirements and threat landscape. | N/A | Supported |
| [Non-Standard Traffic Redirection](https://help.zscaler.com/zia/about-advanced-settings#auto-proxy-forwarding): Identify outbound HTTP, HTTPS, FTP, DNS, RTSP, and PPTP traffic that is destined for non-standard ports and redirect the traffic to the web proxy (secure web gateway) for full web visibility and security. | N/A | Supported |
| **Firewall & IPS Dashboards, Insights, and Logs**:Analyze your traffic information using customizable dashboards, interactive charts, and real-time logs. | Supported. Limitations in logging in Standard Firewall include full logging for each blocked flow but aggregated logging every 15 minutes for allowed flows. | Supported |
| **DNS Dashboards, Insights, and Logs**: Analyze your traffic information using customizable dashboards, interactive charts, and real-time logs. | Supported. Limitations in logging: DNS tunnel and DNS application information are not populated in DNS logs. | Supported |
| **Miscellaneous**: Forwarding Control policy (including Source IP Anchoring) | Supported with limitations: Users, groups, departments, custom application service groups, or device groups criteria are not supported in the Forwarding Control policy. | Supported |

*Wildcard FQDN support for non-web traffic requires an Internet & SaaS (ZIA) edition that includes parsing of DNS traffic via DNS Control/Security. This capability is available across all new Internet & SaaS editions (2023 editions) and earlier Internet & SaaS editions with Advanced Firewall. Wildcard FQDN match against web traffic (HTTP and TLS/SNI) can function without the need for parsing DNS packets.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-ftp-control","lastmod":"2026-11-09T11:00Z","nid":"1398756"} -->
## Understanding FTP Control

- Source: https://help.zscaler.com/zia/understanding-ftp-control
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Firewall > FTP Control > Understanding FTP Control
- Last modified: 2026-11-09T11:00Z
- Summary: Information about FTP Control supported by Internet & SaaS (ZIA) that provides additional control over your FTP traffic.

[Watch a video about FTP Control Policy.](https://fast.wistia.net/embed/iframe/slkgryvr00)

By default, the Zscaler service doesn't allow users from a location to upload or download files from FTP sites that use FTP over HTTP. Only native FTP traffic is allowed. With FTP Control, Zscaler provides access control for native FTP and FTP over HTTP traffic. This can be particularly useful if you are using a Zscaler Client Connector or PAC-based deployment, as they only support FTP over HTTP traffic. FTP Control also extracts files and runs a security scan.

There are multiple levels of FTP Control:

- You can configure the FTP Control policy to allow access to specific FTP sites.
- If you have [Malware Protection](https://help.zscaler.com/zia/about-malware-protection), you can scan FTP over HTTP traffic and native FTP traffic in real time. To learn more, see [Configuring the FTP Control Policy](https://help.zscaler.com/zia/configuring-ftp-control-policy).
- If you have [Data Loss Prevention (DLP)](https://help.zscaler.com/zia/configuring-policy-using-zscaler-dlp-engines#protocols), [Sandbox](https://help.zscaler.com/zia/how-do-i-add-rules-sandbox-policy#protocols), [File Type Control](https://help.zscaler.com/zia/configuring-file-type-control-policy), [URL Filtering](https://help.zscaler.com/zia/configuring-url-filtering-policy), and [Bandwidth Control](https://help.zscaler.com/zia/adding-rules-bandwidth-control-policy), you can configure those policies based on protocols (e.g., FTP over HTTP and native FTP).
- Complete FTP logging in [Firewall Insights](https://help.zscaler.com/zia/about-insights).

Using FTP Control, you can manage your organization's FTP traffic by monitoring users' access to FTP servers using FTP (only passive FTP), FTPS, and FTP over HTTPS protocol. You can inspect your users' FTP traffic, including passive FTP, FTPS, and FTP over HTTPS traffic, and protect the traffic against malicious software using the Malware Protection policy.

The FTP Control policy applies to traffic from the known locations of an organization. However, if a remote user uses a dedicated port, then the service supports FTP over HTTP for them. When they use a dedicated port, if their browser connects to FTP sites and downloads files, the service is able to scan the content for viruses and spyware.

URL Filtering policy rules take precedence over the FTP Control policy. For example, if you have a URL Filtering Policy rule that blocks access to gambling sites, the Zscaler service blocks users who try to transfer files from `ftp://ftp.site.com`. Also, user-, department-, or group-level URL filtering rules blocking access to specific sites are not enforced for FTP sites because FTP does not support cookies. Only rules applied to all users are enforced. For example, if you have a catch-all URL filtering rule that blocks access to gambling sites, users trying to FTP to `ftp://ftp.site.com` would be blocked. To learn how the FTP policy fits into the overall order of policy enforcement, see [Understanding Policy Enforcement](https://help.zscaler.com/zia/understanding-policy-enforcement).

The service supports only passive FTP. If the destination server does not support passive FTP, the service generates an alert message to this effect in the end user's browser. The service also supports FTPS (FTP over TLS) in passive mode. You can either set up implicit or explicit FTPS. To use explicit FTPS, set a proxy in the FTP client.

To learn how to configure FTP Control settings, see [Configuring the FTP Control Policy](https://help.zscaler.com/zia/configuring-ftp-control-policy).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-generic-routing-encapsulation-gre","lastmod":"2026-05-24T22:34Z","nid":"1399106"} -->
## Understanding Generic Routing Encapsulation (GRE)

- Source: https://help.zscaler.com/zia/understanding-generic-routing-encapsulation-gre
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > GRE > Understanding Generic Routing Encapsulation (GRE)
- Last modified: 2026-05-24T22:34Z
- Summary: Information on Generic Routing Encapsulation (GRE) tunnel and its benefits, traffic forwarding recommendations, and bandwidth supported by Zscaler for GRE tunnels.

## GRE Tunnel Overview

A Generic Routing Encapsulation (GRE) tunnel is ideal for forwarding internet-bound traffic from your corporate network to the Zscaler service. GRE is a tunneling protocol for encapsulating packets inside a transport protocol. A GRE-capable router encapsulates a payload packet inside a GRE packet. It further encapsulates the GRE packet in a transport protocol, such as IP, as shown in the following diagram.

[Image: Diagram showing GRE tunneling]

A GRE tunnel functions like a VPN but without encryption; it transports packets from one endpoint to another through the public network.

GRE tunnels typically use keepalive packets to determine if a tunnel is up. The GRE tunnel source creates the keepalive request and response packets that are encapsulated and sent together to the tunnel destination. When the tunnel destination receives an encapsulated packet, it just decapsulates the original packet and sends the inner response packet back to the originating peer. To learn more, refer to [RFC 2784 Generic Routing Encapsulation (GRE)](https://tools.ietf.org/html/rfc2784).

## Benefits of Using GRE Tunnel

If your corporate router supports GRE and its egress port has a static IP address, Zscaler recommends that you configure a GRE tunnel to forward internet traffic from your corporate network to the Zscaler service. It provides the following benefits:

- Supports internet traffic
- Supports failover if the primary Public Service Edge for Internet & SaaS (ZIA) becomes unavailable
- Requires minimal overhead
- Requires no configuration on computers or laptops
- Does not allow the users on your corporate network to bypass the service
- Provides internal IP address information to Zscaler which can be used for enforcing policies and source IP logging

## Best Practices for Traffic Forwarding Using GRE Tunnels

Zscaler recommends the following traffic forwarding rules for organizations that use the Zscaler service:

- Use a combination of GRE tunneling, [PAC files](https://help.zscaler.com/zia/understanding-pac-file), [Surrogate IP](https://help.zscaler.com/zia/about-surrogate-ip), and [Zscaler Client Connector](https://help.zscaler.com/zscaler-client-connector/what-is-zscaler-client-connector)to forward traffic to the Zscaler service.
- Configure two GRE tunnels from an internal router behind the firewall to provide visibility into internal IP addresses, which can be used for enforcing security policies and source-IP logging. To learn more, see [GRE Deployment Scenarios](https://help.zscaler.com/zia/gre-deployment-scenarios).
- Deploy mechanisms such as IP SLA to monitor tunnel health and enable fast failover for your organization.
- Install a PAC file for each user to ensure coverage outside the corporate network.

To learn more about traffic forwarding and best practices, see [Best Practices for Traffic Forwarding.](https://help.zscaler.com/zia/best-practices-traffic-forwarding)

## Supported Bandwidth for GRE Tunnels

Zscaler supports a maximum bandwidth of 1 Gbps for each GRE tunnel if the internal tunnel endpoint IP addresses are not source network address translated (NATed). If the internal tunnel endpoint IP addresses are source NATed, then Zscaler can only support up to 250 Mbps of traffic for each tunnel. This is because the Zscaler service uses the internal IP addresses of the GRE tunnel to load-balance GRE traffic over multiple servers. If the internal source IP address is the same for all traffic across multiple GRE tunnels, then the load-balancer cannot be effective in balancing the traffic across different nodes, resulting in lesser throughput for each tunnel.

If your organization wants to forward more than 1 Gbps of traffic, Zscaler recommends configuring more GRE tunnels with different public source IP addresses. For example, if your organization forwards 2 Gbps of traffic, you can configure two primary GRE tunnels and two backup GRE tunnels. If your organization forwards 3 Gbps of traffic, you can configure three primary GRE tunnels and three backup GRE tunnels. To learn more, see [Configuring GRE Tunnels](https://help.zscaler.com/zia/configuring-gre-tunnels).

Zscaler set the bandwidth limit to 1 Gbps because a significant part of the internet infrastructure uses network links that are 1 Gbps. Multilink technologies such as Link Aggregation Control Protocol (LACP) still rely on aggregating multiple 1 Gbps interfaces, so having more than 1 Gbps of traffic from a single source IP address results in a bottleneck.

GRE tunnels configured on Virtual Service Edges are dynamically established with no internal IP addresses, similar to unnumbered GRE tunnels. To learn more, see [About Virtual Service Edges for Internet & SaaS](https://help.zscaler.com/zia/about-virtual-service-edges-internet-saas)and [Forwarding Traffic to Virtual Service Edges for Internet & SaaS](https://help.zscaler.com/zia/forwarding-traffic-virtual-service-edges-internet-saas).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-geolocalization-ip","lastmod":"2026-12-02T06:15Z","nid":"1499521"} -->
## Understanding Geolocalization IP

- Source: https://help.zscaler.com/zia/understanding-geolocalization-ip
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Forwarding Control > Geolocalization IP > Understanding Geolocalization IP
- Last modified: 2026-12-02T06:15Z
- Summary: Information on using the Zscaler Geolocalization IP in the Forwarding Control policy.

For users in a country not serviced by Zscaler Point-of-Presence (PoP), the Geolocalization IP (GeoIP) feature can be used to access local content or destinations that restrict access based on the source IP address. However, you must consult with your compliance or legal team to ensure the configuration complies with applicable local laws.

Organizations that are located across the globe often access destinations (local government websites or other restricted entities) that allow access only if the source IP address of the traffic is local to the country from where the traffic originates. When the users access these destinations through Zscaler, the client's source IP address reaching the destination is replaced with a Zscaler IP address. This leads to traffic being blocked if the Zscaler IP address is not native to the country.

When Zscaler does not host a service location in a country and a user from that country accesses a local destination with source IP address-based access restrictions, the traffic is routed to the geographically closest Zscaler service location outside the country. As the egress source IP address is not local to the country from where the traffic originates, the user is either denied access to the destination or the results displayed are not localized to the user's location.

To avoid bypassing security checks when traffic is routed to Zscaler service locations outside the country, Zscaler offers a cloud-based service that allows organizations to forward their traffic via the egress source IP address (GeoIP address) mapped to the country from where the traffic originates for countries that Zscaler does not host a service location in. This ensures that the user is able to access specific destinations which have source IP address-based restrictions, and localized content is displayed if the destination renders content based on the country of the originating request.

Additionally, Zscaler also offers a dedicated geolocalized IP, a feature that provides you with an egress source IP address that is both dedicated to your organization and mapped to countries of your choice. This enables users to access destinations with a dedicated geo-source IP address local to the country of the originating request. To learn more, see [Understanding Dedicated Geolocalized IP](https://help.zscaler.com/zia/understanding-dedicated-geolocalized-ip).

The following steps are the primary process of using a GeoIP address to forward traffic:

1. If not already available on your Internet & SaaS (ZIA) tenant, [contact Zscaler Support](https://help.zscaler.com/contact-support) to enable GeoIP for your Internet & SaaS tenant.
2. After the feature is enabled, Zscaler enables GeoIP as a traffic forwarding method in the Zscaler Admin Console.
3. Configure GeoIP forwarding policies and specify all the criteria to be met before forwarding the traffic. The criteria include location, users, network service, applications, source IPs, destination, etc. If you choose no criteria, all the traffic egresses with GeoIP addresses based on the source country.
4. The forwarding gateway configuration is not required. Zscaler automatically forwards the traffic with a source IP address mapped to the country from where the traffic originates.

The GeoIP feature leverages forwarding policies to steer traffic processed by Internet & SaaS to the destination servers, ensuring that the traffic is secure and that the egress source IP address is mapped to the source country. The Zscaler service determines the country that the user is in based on the user's source IP. You can configure granular policies in the Zscaler Admin Console to forward traffic using the GeoIP addresses to destinations that require an IP address native to the country of traffic's origin for access. To learn more about forwarding traffic via GeoIP, see [Configuring Forwarding Control Policy](https://help.zscaler.com/zia/configuring-forwarding-control-policy).

For example, a GeoIP forwarding rule is applied to the traffic of a user located in Czechia, so the traffic is forwarded towards the destination with a Czechian source IP address. If the user moves to Serbia, then the traffic is forwarded to the destination with a Serbian local source IP address. The Zscaler service recognizes that the user is in Czechia or Serbia based on their source IP address. If the user is in a country which hosts a Zscaler service location, the traffic is serviced by the local service location and egresses with a country-local source IP address, and the GeoIP rule does not apply.

When the GeoIP forwarding rule is triggered, Zscaler egresses the traffic with a local source IP address. In some cases, destination websites might not honor the source IP for country mapping to determine the location of the user and provide access. In such scenarios, you could deploy [App Connectors](https://help.zscaler.com/zpa/about-connectors) in the region for [Source IP Anchoring](https://help.zscaler.com/zia/understanding-source-ip-anchoring) with local IP addresses or deploy the Virtual Service Edges for Internet & SaaS or Private Service Edges for Internet & SaaS in the region for local IP addresses.

## Supported Countries

The following table lists the currently supported countries for the GeoIP feature:

This table includes pagination. Use the Search function in the table to find your desired country.

| Country Name | Region |
| --- | --- |
| Albania | Europe |
| Algeria | Africa |
| American Samoa | Americas |
| Armenia | Middle East |
| Aruba | Africa |
| Azerbaijan | Europe |
| Bahamas | Americas |
| Bahrain | Middle East |
| Bangladesh | APJ |
| Belarus | Europe |
| Benin | Africa |
| Bolivia | Americas |
| Bosnia and Herzegovina | Europe |
| Bulgaria | Europe |
| Burkina Faso | Africa |
| Cambodia | APJ |
| Cameroon | Africa |
| Costa Rica | Americas |
| Croatia | Europe |
| Cyprus | Europe |
| Czechia | Europe |
| Djibouti | Africa |
| Dominican Republic | Americas |
| Ecuador | Americas |
| Egypt | Africa |
| El Salvador | Americas |
| Equatorial Guinea | Africa |
| Estonia | Europe |
| Ethiopia | Africa |
| Fiji | APJ |
| French Guiana | Americas |
| French Polynesia | Oceania |
| Gabon | Africa |
| Georgia | Europe |
| Ghana | Africa |
| Greece | Europe |
| Guadeloupe | Americas |
| Guam | APJ |
| Guatemala | Americas |
| Guinea | Africa |
| Honduras | Americas |
| Hungary | Europe |
| Indonesia | APJ |
| Ireland | Europe |
| Jamaica | Americas |
| Jersey | Europe |
| Jordan | Middle East |
| Kazakhstan | APJ |
| Kenya | Africa |
| Kuwait | Middle East |
| Kyrgyzstan | Middle East |
| Laayoune | Africa |
| Latvia | Europe |
| Lebanon | Middle East |
| Liberia | Africa |
| Libya | Africa |
| Lithuania | Europe |
| Luxembourg | Europe |
| Madagascar | Africa |
| Malawi | Africa |
| Maldives | Africa |
| Mali | Africa |
| Malta | Europe |
| Mauritania | Africa |
| Mauritius | APJ |
| Moldova | Europe |
| Monaco | Europe |
| Mongolia | APJ |
| Montenegro | Africa |
| Morocco | Africa |
| Mozambique | Africa |
| Myanmar | APJ |
| Namibia | Africa |
| Nepal | APJ |
| New Caledonia | APJ |
| Nicaragua | Americas |
| Niger | Africa |
| Oman | Middle East |
| Pakistan | APJ |
| Panama | Americas |
| Papua New Guinea | Africa |
| Paraguay | Americas |
| Peru | Americas |
| Philippines | APJ |
| Puerto Rico | Americas |
| Qatar | Middle East |
| Republic of Côte d'Ivoire | Africa |
| Romania | Europe |
| Russia | Europe |
| Rwanda | Africa |
| Saint Martin | Americas |
| Samoa | APJ |
| Senegal | Africa |
| Serbia | Europe |
| Sierra Leone | Africa |
| Slovakia | Europe |
| Slovenia | Europe |
| Somalia | Africa |
| South Sudan | Africa |
| Sri Lanka | APJ |
| Sudan | Africa |
| Suriname | Africa |
| Tajikistan | APJ |
| Tanzania | Africa |
| Thailand | APJ |
| Togo | Africa |
| Trinidad and Tobago | Americas |
| Tunisia | Africa |
| Turkey | Europe |
| Turkmenistan | APJ |
| Uganda | Africa |
| Ukraine | Europe |
| Uruguay | Americas |
| Uzbekistan | Europe |
| Venezuela | Americas |
| Vietnam | APJ |
| Yemen | Africa |
| Zambia | Africa |
| Zimbabwe | Africa |

## Benefits of GeoIP Address

The following are a few benefits of using a GeoIP address:

- Eliminates the need for organizations to maintain PAC files to bypass the Zscaler service to access certain destinations.
- Eliminates the need to deploy on-premises infrastructure to provide a local source IP address.
- Applies uniform Zscaler security policies throughout the organization's traffic irrespective of the user's location.
- Provides you with the ability to granularly control the egress source IP address based on specified forwarding policy criteria.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-global-public-service-edges-internet-saas","lastmod":"2026-10-12T21:06Z","nid":"1400866"} -->
## Understanding Global Public Service Edges for Internet & SaaS

- Source: https://help.zscaler.com/zia/understanding-global-public-service-edges-internet-saas
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > Service Edges > Public Service Edge > Understanding Global Public Service Edges for Internet & SaaS
- Last modified: 2026-10-12T21:06Z
- Summary: Information on Global Public Service Edges for Internet & SaaS (ZIA).

Zscaler has configured several Global, or Ghost, Public Service Edges for Internet & SaaS (ZIA) across its clouds. The addresses of these Public Service Edges do not listen for traffic but are dummy addresses that all Public Service Edges know about. They can be useful when working in no default route environments. To learn more, see [Implementing Zscaler in No Default Route Environments](https://help.zscaler.com/zia/implementing-zscaler-no-default-route-environments).

You can use the following as Global Public Service Edge IP addresses:

- 185.46.212.88
- 185.46.212.89
- 185.46.212.90
- 185.46.212.91
- 185.46.212.92
- 185.46.212.93
- 185.46.212.97
- 185.46.212.98

## No Default Route Example

In order to send packets to a Global Public Service Edge (185.46.212.88), a user's traffic with PAC configured first resolves their PAC server address to http://pac.<Zscaler Cloud Name>.net/<your organization's domain>/No-Default-Route. Because the user is coming from a Public Service Edge IP via a tunnel, the PAC server returns the Zscaler Global IP.

You can find the <Zscaler Cloud Name> in the [Account Settings](https://help.zscaler.com/unified/customizing-your-account-settings) menu. To learn more about Zscaler cloud names, see [Understanding Zscaler Cloud Names.](https://help.zscaler.com/unified/understanding-zscaler-cloud-names) ​​​​​​

[Image: Diagram showing flow for using Service Edges for Internet & SaaS in no default route environments]

Use PAC files to direct the corporate user traffic to the Global Public Service Edge IP address.

Ensure that you route the traffic destined to the Global Public Service Edge IP address through a GRE or an IPSec tunnel.

[Image: Diagram of using Global Service Edges for Internet & SaaS with no default route environments with DNAT]

If the user is outside the corporate network and is coming from a non-Zscaler Public Service Edge IP and non-customer public IP, then the PAC file uses the "${GATEWAY_FX}" variable instead.

[Image: Diagram showing how to use Global Service Edges for Internet & SaaS in no default route environments as a remote user]

In the above solution, each of the customer location configurations remains the same, providing a simple method of deploying configuration without differences between locations. This minimizes configuration and deployment complexity. In addition, a single PAC can accommodate both internal and external scenarios.

You can also detect whether the user is present on premises (by resolving an internal domain) and then return the Global Public Service Edge IP. A sample PAC file is given below:

```
var egressip = "${SRCIP}";
/*Assuming HQ source IP is 172.16.1.1*/
if (shExpMatch(egressip,"172.16.1.1")) {
/* User is in the HQ*/
return "PROXY 185.46.212.88:80;  PROXY ${COUNTRY_GATEWAY_FX}:80; PROXY ${COUNTRY_SECONDARY_GATEWAY_FX}:80   ";
}
return "PROXY ${COUNTRY_GATEWAY_FX}:80; PROXY ${COUNTRY_SECONDARY_GATEWAY_FX}:80";
```
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-icap-communication-between-zscaler-and-dlp-servers","lastmod":"2026-10-08T21:06Z","nid":"1400106"} -->
## Understanding ICAP Communication Between Zscaler and DLP Servers

- Source: https://help.zscaler.com/zia/understanding-icap-communication-between-zscaler-and-dlp-servers
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Data Loss Prevention > DLP Incident Receiver > Understanding ICAP Communication Between Zscaler and DLP Servers
- Last modified: 2026-10-08T21:06Z
- Summary: How to enable ICAP communication between Zscaler and an organization's Data Loss Prevention (DLP) server by configuring for enabling secure or unencrypted ICAP.

When you configure Data Loss Prevention (DLP) policy rules in the Zscaler Admin Console, you can specify whether you want the Zscaler service to send information about policy violations via ICAP to your organization's on-premises or cloud-based DLP server. Your organization can then use the information sent to follow standard data loss prevention or remediation workflows.

When the Zscaler service sends information to your DLP server, it does not do so from a Public Service Edge for Internet & SaaS (ZIA) on the cloud that initially inspects your users' transaction. If a Service Edge finds that a transaction violates a DLP policy rule and further, the rule specifies that the service sends violation information to the organization's DLP server, that Service Edge forwards the transaction information to another Service Edge. The second Service Edge is on a different cloud that the service uses for sending communications to your DLP servers.

The second Service Edge actually sends the following information about the transaction to your organization's DLP server:

- Client IP and username via ICAP X-headers.
- A copy of the HTTP POST request that contains the file that violated the DLP policy, or if the content is from HTTP Forms data, a copy of the content that violated the DLP policy. The host URL to which the user was attempting to send content would also be included here.

You must configure your organization's firewall to allow communications from the second Service Edge. Further, to protect your organization's data, Zscaler recommends that you have the Service Edge send the preceding information in encrypted form via secure ICAP. However, because most DLP servers can only read unencrypted information, Zscaler recommends installing an open-source application called the stunnel application on your DLP server. After installation, the stunnel application and the Service Edge can establish an SSL communication, and the Service Edge can send transaction information in encrypted form to the DLP server. The stunnel application then decrypts the transaction information for the DLP server.

Zscaler recommends that you use secure ICAP, however, you can use unencrypted ICAP if your organization requires it. The same process would apply, with the following exceptions:

- The second Service Edge does not encrypt the transaction information it sends to your DLP server.
- You do not need to install the stunnel application. The DLP server can accept the information from the Service Edge as is.

Configuration requirements differ depending on whether you're using secure ICAP or unencrypted ICAP. Select the appropriate configuration option for your organization.

- [Enabling Secure ICAP](https://help.zscaler.com/zia/how-do-i-configure-secure-icap)
- [Enabling Unencrypted ICAP](https://help.zscaler.com/zia/how-do-i-configure-unencrypted-icap)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-identity-provider-criteria","lastmod":"2026-07-01T21:06Z","nid":"1534286"} -->
## Understanding Identity Provider Criteria

- Source: https://help.zscaler.com/zia/understanding-identity-provider-criteria
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Authentication & Administration > User Management & Authentication Settings > SAML & SCIM > Understanding Identity Provider Criteria
- Last modified: 2026-07-01T21:06Z
- Summary: Information on identity provider (IdP) criteria and how the Zscaler service determines which IdP to use based on the connection method and which IdP to use if you've configured multiple IdPs.

The Zscaler service redirects users to different [identity providers](https://help.zscaler.com/zia/about-identity-providers) (IdPs) based on the configured criteria. When [adding an IdP](https://help.zscaler.com/zia/adding-identity-providers), the only required criteria for the IdP configuration are the user authentication domains. You must assign at least one authentication domain to a non-default IdP; otherwise, you can't enable it. This restriction doesn't apply to the default IdP. The default IdP is automatically assigned to all domains that aren't associated with an IdP. If a new user attempts to authenticate, the Zscaler service checks the user's domain, and then redirects the user to the appropriate IdP for authentication.

Optionally, you can assign known locations to an IdP. This allows you to map IdPs to specific office locations in your organization. For example, you can assign all locations in Europe to a European AD FS server, but then assign all US locations to a US AD FS server. When a location is assigned to an IdP, location-based policies are enforced even when users are not authenticated. Users are not required to enter a username and domain when they are redirected to a location-mapped or default IdP. Any locations that aren't assigned to a specific IdP are automatically mapped to the default IdP.

The following diagram illustrates how the Zscaler service decides which IdP to use based on the user's connection method:

[Image: Flow chart illustrating how the Zscaler service decides which IdP to use based on the unauthenticated user's connection method]

## Understanding the Default IdP

You can set only one IdP as your organization's default IdP. The default IdP serves as the catchall IdP if you haven't mapped a location or domain to an IdP. For example, you can assign a location or domain to any configured IdP. However, if a location or domain isn't assigned to a specific IdP, it's automatically assigned to the default one. This ensures that there is at least one IdP responsible for authenticating all users in your organization.

The following diagram illustrates how the Zscaler service handles user authentication if you've configured multiple IdPs:

[Image: Flow chart illustrating how the Zscaler service handles user authentication if there are multiple IdPs configured]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-ipsec-vpns","lastmod":"2026-07-16T05:42Z","nid":"1399021"} -->
## Understanding IPSec VPNs

- Source: https://help.zscaler.com/zia/understanding-ipsec-vpns
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > IPSec > Understanding IPSec VPNs
- Last modified: 2026-07-16T05:42Z
- Summary: Information on Internet Security Protocols (IPSec) for Virtual Private Networks (VPNs) and the Zscaler-supported IPSec VPN parameters.

Internet Protocol Security (IPSec) is a suite of protocols that provides network-layer security to a Virtual Private Network (VPN). A VPN is a virtual network connection that provides a secure communication path between two peers on a public network. The peers can be two hosts, a remote host and a network gateway, or the gateways of two networks, such as the gateway of your corporate network and a Public Service Edge for Internet & SaaS (ZIA).

IPSec provides the following types of protection:

- Confidentiality: Ensures that data cannot be read by unauthorized parties.
- Integrity: Verifies that data was not modified during transit.
- Authentication: Verifies the identity of the peers.

IPSec provides several options for applying each type of protection. The peers in the IPSec VPN use a negotiation process called Internet Key Exchange (IKE) to define the security mechanisms they use to protect their communications. There are two versions of IKE: Internet Key Exchange Version 1 (IKEv1) and Internet Key Exchange Version 2 (IKEv2).

Zscaler recommends using IKEv2 because it is a newer standard and is widely deployed. It is faster than IKEv1 and provides better security and supports newer encryption algorithms.

## Supported IPSec VPN Parameters

The following IPSec VPN parameters for IKEv2 and IKEv1 are supported:

- IKEv2 Supported Parameters
- IKEv1 Supported Parameters

## Zscaler Interoperability List

Zscaler has verified the following vendors' products for establishing VPN tunnels using IKEv2:

| Vendor | Series/OS |
| --- | --- |
| Cisco | ASA |
| Cisco | ISR |
| Juniper | SRX |
| Juniper | SSG |
| FortiGate | FortiOS |
| Palo Alto Networks | PAN-OS |
| SonicWall | TZ |

## About the IPSec Security Components

The following are the types of protection that IPSec provides and their corresponding algorithms:

- Ensures Confidentiality
- Verifies Packet Integrity
- Authenticates Peers

## About IPSec Components

The following is general information about the different IPSec components:

- IPSec Protocols
- IKE
- NAT-Traversal
- Dead Peer Detection

## Configuring an IPSec VPN Tunnel

When configuring an IPSec VPN tunnel, the local ID of the peer device on the client side can be a private IP address if the [VPN credential](https://help.zscaler.com/zia/adding-vpn-credentials) configured in the Zscaler Admin Console is a fully qualified domain name (FQDN). Otherwise, the local ID should be a public IP address. The public IP address is provisioned as a [static IP address](https://help.zscaler.com/zia/about-static-ip), which is then used to add a VPN credential to the Zscaler Admin Console. If the local ID is a private IP address and a public IP address is configured in the Zscaler Admin Console, then the negotiation fails.

To learn more about configuring an IPSec VPN tunnel with the Zscaler service and to see a list of configuration guides, see [Configuring an IPSec VPN Tunnel](https://help.zscaler.com/zia/configuring-ipsec-vpn-tunnel).

Zscaler supports NAT-Traversal if the device initiating the IPSec VPN is behind another firewall or router performing NAT. Zscaler recommends disabling Perfect Forward Secrecy (PFS) for Phase 2. This option enables each Child or IPSec SA to generate a new shared secret in a Diffie-Hellman exchange. For better security, Zscaler recommends AES-GCM, which requires you to purchase a separate subscription. Zscaler also recommends using AES-GCM ciphers.

- For Phase 1, if you use SHA-384 or SHA-512 data integrity, you must use Diffie-Hellman group 14. If you use 3DES encryption, you must use Diffie-Hellman group 2 and SHA-1 or SHA-256 for data integrity.
- For Phase 2, Zscaler recommends using AES-GCM-based ciphers if you have purchased a separate subscription. If you do not have a separate subscription, Zscaler recommends using NULL encryption.

The following table shows the supported IPSec VPN parameters for IKEv2. Zscaler recommends using the bolded parameters in blue.

| IKEv2 Supported Parameters |  |  |
| --- | --- | --- |
| **Components** | **Phase 1** | **Phase 2** |
| Confidentiality | **AES-256** AES-192 AES-128 3DES | **AES-256-GCM** **AES-192-GCM** **AES-128-GCM** NULL AES-256 AES-192 AES-128 |
| Integrity | SHA-512 SHA-384 **SHA-256** **SHA-1** | MD5 SHA-512 SHA-384 **SHA-256** **SHA-1** |
| Authentication | Pre-Shared Key (PSK) | N/A |
| Protocol | N/A | AH ESP |
| Encapsulation Mode | N/A | Tunnel Mode |
| Key Exchange Method | Diffie-Hellman | Diffie-Hellman |
| Diffie-Hellman Group | **2** 5 14 19 (ECP256) 20 (ECP384) 21 (ECP521) | 2 5 **14** 19 (ECP256) 20 (ECP384) 21 (ECP521) |
| Total Child SAs Supported | N/A | 8 |
| SA Lifetime | 24 Hours | 8 Hours |
| SA Lifebytes | Unlimited | Unlimited |
| NAT-Traversal | **Enabled** Disabled | N/A |
| NAT Keepalive Interval | 20 Seconds | N/A |
| Dead Peer Detection (DPD) | **Enabled** Disabled | N/A |
| DPD Timeout Interval | 20 Seconds | N/A |
| DPD Maximum Retries | 5 | N/A |
| Perfect Forward Secrecy (PFS) | N/A | Enabled **Disabled** |
| Maximum Transmission Unit (MTU) | N/A | [Your Optimal MTU](https://help.zscaler.com/zia/determining-the-optimal-mtu-for-gre-or-ipsec-tunnels) 1400 Bytes |
| Maximum Segment Size (MSS) | N/A | 1360 Bytes |
| VPN Type | N/A | Route-Based VPN Policy-Based VPN |

New tenants cannot establish IKEv1 IPSec VPN tunnels from a [vendor product](https://help.zscaler.com/zia/understanding-ipsec-vpns#zscaler-interoperability-list) to forward traffic to Internet & SaaS. To enable IKEv1 support for new tenants, contact Zscaler Support.

If you use a pre-shared key (PSK) for authentication and an FQDN for the peer, you must use Aggressive mode. If you use a PSK for authentication and a static IP address for the peer, you must use the Main mode. For better security, Zscaler recommends AES-GCM, which requires you to purchase a separate subscription. Zscaler also recommends using AES-GCM ciphers.

The following table shows the supported IPSec VPN parameters for IKEv1. Zscaler recommends using the bolded parameters in blue.

| IKEv1 Supported Parameters |  |  |
| --- | --- | --- |
| **Components** | **Phase 1** | **Phase 2** |
| IKE Mode | Main Aggressive | Quick |
| Confidentiality | AES-256 AES-192 **AES-128** 3DES | **AES-256-GCM** **AES-192-GCM** **AES-128-GCM** NULL AES-256 AES-192 AES-128 |
| Integrity | SHA-1 | MD5 **SHA-1** |
| Authentication | **Pre-Shared Key (PSK)** RSA Digital Signature External Authentication with PSK External Authentication with RSA | N/A |
| Protocol | N/A | AH ESP |
| Encapsulation Mode | N/A | Tunnel Mode |
| Key Exchange Method | Diffie-Hellman | Diffie-Hellman |
| Diffie-Hellman Group | 2 | 14 |
| Total IPSec SAs Supported | N/A | 8 |
| SA Lifetime | 24 Hours | 8 Hours |
| SA Lifebytes | Unlimited | Unlimited |
| NAT-Traversal | **Enabled** Disabled | N/A |
| NAT Keepalive Interval | 20 Seconds | N/A |
| Dead Peer Detection (DPD) | **Enabled** Disabled | N/A |
| DPD Timeout Interval | 20 Seconds | N/A |
| DPD Maximum Retries | 5 | N/A |
| Perfect Forward Secrecy (PFS) | N/A | Enabled **Disabled** |
| Maximum Transmission Unit (MTU) | N/A | [Your Optimal MTU](https://help.zscaler.com/zia/determining-the-optimal-mtu-for-gre-or-ipsec-tunnels) 1400 Bytes |
| Maximum Segment Size (MSS) | N/A | 1360 Bytes |
| VPN Type | N/A | Route-Based VPN Policy-Based VPN |

IPSec uses algorithms such as the Advanced Encryption Standard (AES) to encrypt IP packets. These algorithms use symmetric key cryptography to provide encryption.

In this type of cryptography, the peers use the same key to encrypt and decrypt packets. When peer A sends a packet to peer B, it first encrypts the data by dividing it into blocks and then uses the key and data blocks to perform multiple rounds of cryptographic operations. When peer B receives the packet, it uses the same key and performs the same operations in reverse order to decrypt the data.

AES has a large block size and key length and uses a 128-bit block size and keys of 128, 192, and 256 bits.

IPSec provides authentication and integrity protection through a hash message authentication code (HMAC) algorithm, such as Message Digest Algorithm-5 (MD5) or Secure Hash Algorithm (SHA). This type of algorithm generates a hash, or message digest, from the message and a key known to both peers. When peer A sends a message to peer B, it generates the hash and adds it to the packet it sends to peer B. When peer B receives the packet, it uses the shared key to generate the hash and verifies the authenticity and integrity of the packet when the two hashes match.

SHA-1 and SHA-2 are generally considered more secure than MD5 because they generate a larger hash. MD5 generates a 128-bit hash, SHA-1 generates a 160-bit hash, and SHA-2 is a set of four algorithms whose names refer to the size of the hashes they produce, i.e., SHA-224, SHA-256, SHA-384, and SHA-512.

IPSec peers can use the *Pre-Shared Keys (PSK)* method to authenticate each other. The Pre-Shared Key authentication uses a key that the peers agree on beforehand. The key, also known as a secret, is a text string similar to a password. Peer A uses the pre-shared key and additional data to generate a hash value. Peer B uses the same key and additional data to generate a hash value. Peer B authenticates peer A when the two hash values match. Zscaler supports PSKs for IKEv1 and IKEv2.

Zscaler does not support Extended Sequence Number (ESN) based proposals during IPSec tunnel negotiations.

IPSec has two main protocols: Authentication Header (AH) and Encapsulating Security Payload (ESP). The IPSec peers determine which protocol they use to encode the data packets in Phase 2 of the IKE negotiations. The selected protocol then uses the algorithms and authentication method defined in the IPSec SA to encode the data packets.

AH provides authentication and integrity protection through a keyed hash algorithm as described in [Verifies Packet Integrity](https://help.zscaler.com/zia/about-ipsec-vpns#verifies-packet-integrity). ESP encrypts IP packets as described in [Ensures Confidentiality](https://help.zscaler.com/zia/about-ipsec-vpns#ensures-confidentiality)*.* The earlier version of ESP did not provide authentication and integrity protection, so most IPSec implementations used AH and ESP. But since the current version of ESP can also use a keyed hash algorithm to verify the authenticity and integrity of packets, most IPSec implementations use ESP, but not necessarily AH.

ESP can operate in either of two modes: transport mode or tunnel mode.

[Image: A diagram showing how packets are encoded in ESP Transport Mode and ESP Tunnel Mode.]

As shown in the diagram, ESP adds a header, a trailer, and if authentication is used, an authentication section at the end. The ESP header contains a Security Parameter Index (SPI) value, which is a unique identifier, and a sequence number. The ESP trailer contains fields such as additional bytes for padding and the padding length.

In transport mode, ESP encrypts the data payload and ESP trailer. It uses the original IP header with the original source and destination IP addresses. In implementations that involve communications from or to a gateway, the source and/or destination IP addresses need to be changed to the gateway IP addresses. Since the transport mode does not alter the IP header, this mode is used specifically for host-to-host communications.

In tunnel mode, ESP encapsulates the entire packet, including the original IP header. It adds a new IP header that lists the IPSec peers as the source and destination of the packet. ESP tunnel mode is used in VPNs that include at least one gateway because the gateway address can be specified as the source and/or destination in the new IP header.

IKE is an IPSec protocol that establishes and maintains Security Associations (SAs) to protect peer communication and performs mutual authentication. There are two versions of IKE:

- IKEv2
- IKEv1

During the IKE negotiations, the peers agree on the Diffie-Hellman group number that they use to generate the shared key. Diffie-Hellman is a method for peers to generate a shared key securely without having to exchange shared secrets in the first place. Diffie-Hellman specifies group numbers that correspond to a key length and an encryption generator type. To learn more, refer to [RFC 2631 Diffie-Hellman Key Agreement Method](https://tools.ietf.org/html/rfc2631).

Zscaler recommends using IKEv2 because it's faster and simpler than IKEv1 and fixes IKEv1 vulnerabilities.

IKEv2 is a fast, less complicated control protocol for negotiating IPSec VPN tunnels. IKEv2 improves on IKEv1 and simplifies the SA negotiation process. IKEv2 has two initial exchanges and two later exchanges.

#### The Initial Exchanges

The two initial IKEv2 exchanges are IKE_SA_INIT and IKE_AUTH. The initial exchanges are equivalent to the IKEv1 Phase 1 exchange.

- IKE_SA_INIT
- IKE_AUTH

#### The Later Exchanges

The two later IKEv2 exchanges are CREATE_CHILD_SA and INFORMATIONAL.

- CREATE_CHILD_SA
- INFORMATIONAL

To learn more about IKEv2, refer to [RFC 7296 Internet Key Exchange Protocol Version 2 (IKEv2)](https://tools.ietf.org/html/rfc7296).

In the IKE_SA_INIT exchange, the peers negotiate cryptographic algorithms for the IKE SA, exchange nonces, and exchange Diffie-Hellman keys. They negotiate the following IKE SA parameters:

- encryption algorithm
- hash function
- authentication method
- Diffie-Hellman group
- pseudo-random function

The initiator sends a list of supported IKE SA proposals, its Diffie-Hellman value, and its nonce. The responder then chooses an IKE SA proposal, sends a Diffie-Hellman value to complete the Diffie-Hellman exchange, and sends its nonce. If the IKE_SA_INIT exchange is successful, the peers can independently generate the IKE SA key information. This key information is used in later exchanges to authenticate the peers, authenticate or encrypt IKE SA messages, and establish the first Child SA.

Unlike IKEv1, the peers can choose their authentication method; IKE SA lifetime and IKE SA lifesize.

This exchange has one request-response pair and isn't encrypted. After the peers establish a secure connection, all other exchanges are encrypted.

[Image: The IKE_SA_INIT exchange]

In the IKE_AUTH exchange, the peers authenticate the messages in the IKE_SA_INIT exchange, exchange their identities and certificates, and create the first Child SA.

To activate the IKE SA, the initiator sends an IKE_AUTH request with its identity and the authentication information defined in the IKE_SA_INIT exchange. It also includes the SA proposals and traffic selectors for the first Child SA. The initiator doesn't send the Diffie-Hellman key information or nonce in the request. The peers use the key information and nonce defined in the IKE_SA_INIT exchange for the first Child SA. If a signature-based authentication method is used, they can exchange certificates. The responder then sends its identity information, authenticates the initiator, and activates the first Child SA. This exchange has one encrypted request-response pair.

[Image: The IKE_AUTH exchange]

The CREATE_CHILD_SA exchange is used to create new Child SAs or rekey IKE SAs and Child SAs. The peers negotiate the following SA parameters:

- encryption algorithm
- hash function
- encapsulation mode
- protocol
- Diffie-Hellman group

The initiator sends the SA proposals, traffic selectors, and nonce in the request. When creating new Child SAs, the initiator optionally can include a Diffie-Hellman value. The responder then activates the Child SA and completes the Diffie-Hellman exchange. Using the Diffie-Hellman exchange provides perfect forward secrecy (PFS) for the Child SA and ensures the Child SA and IKE SA are derived independently. The CREATE_CHILD_SA exchange has one encrypted request-response pair and is equivalent to the IKEv1 Phase 2 exchange (Quick mode). It repeats for every rekey or new SA.

[Image: The CREATE_CHILD_SA exchange]

In the INFORMATIONAL exchange, peers can share control messages regarding errors or notifications of specific events during the operation of an IKE SA. The messages in an INFORMATIONAL can include any of the following payloads:

- **Notification Payload**: Carries error or status information regarding the SAs.
- **Delete Payload**: Informs the peer that the initiator deleted one or more of its SAs. The responder must delete the SAs and send a response message with the deleted payloads.
- **Configuration Payload**: Negotiates configuration data between peers.

The INFORMATIONAL exchange message can include any combination of the preceding payloads. The responder must reply with a response, or the initiator assumes that the message was lost and retransmits it. The response can also be an empty message with no payload. This is a common method for a peer to check the other peer's liveliness. This exchange has one encrypted request-response pair.

[Image: The INFORMATIONAL exchange]

IKEv1 has two phases: Phase 1 and Phase 2. In Phase 1, the peers negotiate the security parameters used to communicate for Phase 2. This first set of parameters is referred to as the ISAKMP SA. The ISAKMP SA is bidirectional, so only one SA is established for both directions of traffic. In Phase 2, the peers negotiate the parameters used to protect the actual exchange of IP packets. The second set of parameters is referred to as the IPSec SA. The IPSec SA is uni-directional, so one SA is established for each connection. To learn more, see the following:

- IKEv1 Phase 1
- IKEv1 Phase 2

IKEv1 Phase 1 can operate in either the main mode or the aggressive mode. In the main mode, there are three pairs of message exchanges (i.e., six messages total), and in the aggressive mode, there are three message exchanges.

- Main Mode
- Aggressive Mode

1. In the first pair of messages, the peers negotiate the following:
  - encryption algorithm
  - hash algorithm
  - authentication method
  - The Diffie-Hellman group that the peers use to generate a shared key.
  - The SA lifetime, that is the time period that an SA is valid. Peers must establish a new SA when it expires.
2. In the second pair of messages, the peers exchange the Diffie-Hellman keys.
3. In the third pair of messages, the two peers authenticate each other.

[Image: A network diagram of main mode in IKE Phase 1.]

Because the Main mode uses the IP address as part of the exchange for identification, it cannot be used in a configuration where the IP address of the peer may change.

1. In the first message, peer A sends the security parameters, its Diffie-Hellman key, a pseudo-random number, and its IKE identity to peer B.
2. In the second message, peer B confirms the security parameters, and sends its Diffie-Hellman key, a pseudo-random number, its IKE identity, and authentication parameters.
3. In the third message, peer A sends its authentication parameters.

[Image: A network diagram of aggressive mode in IKE Phase 1.]

Aggressive Mode is useful when the IP address of the remote device is not known beforehand.

For Phase 1, Zscaler supports AES-128 for the encryption algorithm and SHA-1 or MD5 for the authentication algorithm. Zscaler recommends using AES-128 with SHA-1.

IKEv1 Phase 2 establishes an SA for each direction of traffic. It operates only in Quick mode, which uses three messages. The negotiations in Phase 2 are protected by IKE SA.

The Phase 2 negotiations are similar to those in Phase 1, wherein the peers negotiate security parameters that include the encryption and keyed hashed algorithms, and authentication method. Additionally, in this phase, the peers negotiate the IPSec protocol to be applied to the IP packets. They determine whether to use AH, ESP and AH, or ESP. As stated earlier, most VPNs today use ESP.

After IPSec SA is established, the peers then exchange the IP packets using the security parameters defined in IPSec SA.

For Phase 2, Zscaler supports NULL or AES for the encryption algorithm and SHA-1 or MD5 for the authentication algorithm. Zscaler recommends using AES-GCM-based ciphers if you have purchased a separate subscription.

Network Address Translation Traversal (NAT-Traversal) provides a method for passing IPSec traffic between two peers when one peer is behind a NAT device. When NAT-Traversal is enabled, the peers detect if there is a NAT device between them and verify that they both support NAT-Traversal during the IKE Phase 1 negotiations.

After both peers determine that they support NAT-Traversal, and it is required, they encapsulate the IPSec packets. The new IP header retains the data from the original IPSec packet, except that the protocol changes to User Datagram Protocol (UDP). In the UDP header, the source port is set to 4500 and the destination port is that of the IPSec peer. Therefore, the NAT device processes the encapsulated packet as a UDP packet. The IPSec peer then removes the UDP header and processes the packets as an IPSec packet.

[Image: A diagram showing how IPSec packets are encapsulated in NAT-T.]

NAT-T is integrated into IKEv2 but is an optional extension to IKEv1. To learn more about NAT-T, refer to [RFC 3947 Negotiation of NAT-Traversal in the IKE](https://tools.ietf.org/html/rfc3947).

Dead Peer Detection (DPD) is a more scalable method used to detect if an IKE peer is online. In this method, Zscaler expects the peers to do explicit periodic liveliness checks to confirm that the DPD flow is continuous, if it is supported on the devices. If the periodic liveliness check is not supported (i.e., only on-demand check is supported), you must ensure to allowlist the Zscaler IP address so that DPD initiated by Zscaler is not blocked, and a response is received. If there is no response, Zscaler cleans up the connection. DPD decreases the number of messages needed to determine whether a peer is alive. Each peer defines its own DPD interval, which is implementation-specific. Zscaler recommends a minimum of 10-second to a maximum of 20-second DPD intervals with at least 3 retries. To learn more, refer to [RFC 3706 A Traffic-Based Method of Detecting Dead Internet Key Exchange (IKE) Peers](https://tools.ietf.org/html/rfc3706).

Zscaler does not consider the ongoing flow of traffic between two peers as proof of the liveliness of a peer.

The DPD behavior is the same for the IKEv1 and the IKEv2 protocols. DPD is integrated into IKEv2 but is an optional extension to IKEv1.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-ipv6-support","lastmod":"2026-12-02T06:15Z","nid":"1404786"} -->
## Understanding IPv6 Support

- Source: https://help.zscaler.com/zia/understanding-ipv6-support
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > IPv6 > Understanding IPv6 Support
- Last modified: 2026-12-02T06:15Z
- Summary: Information on how to configure the Zscaler Admin Console to support security policies for IPv6 traffic.

IPv6 support is in limited availability. To learn more, contact Zscaler Support.

As Internet Protocol version 6 (IPv6) gradually replaces its predecessor Internet Protocol version 4 (IPv4), enterprises and service providers are migrating their internal networks to IPv6 to overcome IPv4 exhaustion and other IPv4 shortcomings, such as performance, scalability, security, and more. Mobile internet access has accelerated the depletion of IPv4 address space, leading service providers to deploy IPv6-only addresses to mobile devices.

IPv6 support is extended by Zscaler based on the [traffic forwarding method](https://help.zscaler.com/zia/choosing-traffic-forwarding-methods) and also whether the client device is inside a [location](https://help.zscaler.com/zia/about-locations).

- **For clients inside a location:** Forward IPv6 traffic inside an IPv4 tunnel to Service Edges for Internet & SaaS (ZIA) using a [GRE tunnel](https://help.zscaler.com/zia/about-generic-routing-encapsulation-gre) or [IPSec tunnel](https://help.zscaler.com/zia/about-ipsec-vpns). Both web and non-web traffic can be forwarded using these tunneling methods.
- **For clients outside a location (web requests only):**
  - Forward web traffic from IPv6 clients to Service Edges using [PAC files](https://help.zscaler.com/zia/about-pac-file) via a self-hosted or ISP-provided NAT64 gateway.
  - Forward web traffic from IPv6 clients to Service Edges directly using [Zscaler Client Connector](https://help.zscaler.com/client-connector/what-is-zscaler-client-connector) Z-Tunnel 1.0.
- **For clients outside a location (web and non-web requests)**: Forward all traffic from IPv6 clients to Service Edges directly using Zscaler Client Connector Z-Tunnel 2.0.

To forward IPv6 traffic directly to the destination via Zscaler Client Connector Z-Tunnel 1.0 and Z-Tunnel 2.0, ensure that you have enabled the [Enable IPv6 Resolution for Zscaler Domains](https://help.zscaler.com/zscaler-client-connector/about-platform-settings) field in the Zscaler Admin Console. Otherwise, an ISP-provided NAT64 gateway is required for using Zscaler Client Connector. To learn more, see the prerequisites section of this article.

Zscaler highly recommends using Zscaler Client Connector as your preferred forwarding method for IPv6 traffic whenever feasible.

## Recommendations

The following recommendations are best practices for forwarding IPv6 traffic:

- When forwarding your organization's Z-Tunnel 1.0 and Z-Tunnel 2.0 IPv6 traffic to Zscaler's service locations without an intermediate NAT64 service, you must ensure that the traffic is forwarded only to IPv6-enabled service locations. If you use an intermediate NAT64 service to forward traffic to Zscaler, check if a Zscaler service location is IPv6-enabled. Go to the [Zscaler config page](https://config.zscaler.com/) and verify that the service location has an IPv6 virtual IP address associated with it.
  - IPv6-enabled Zscaler service locations
- When using Zscaler Client Connector without an intermediate NAT64 service, you must forward your users' IPv6 traffic only to service locations in the IPv6-enabled subcloud managed by Zscaler. To learn how to do this, see [Configuring IPv6 Settings](https://help.zscaler.com/zia/configuring-ipv6-settings#client-connector).
- Zscaler's My IP Address service is [ipv6.zscaler.com](https://ipv6.zscaler.com/).

The following link provides the list of IPv6-enabled Zscaler service locations:

[https://config.zscaler.com/zscaler.net/cenr](https://config.zscaler.com/zscaler.net/cenr)

## Prerequisites

To configure IPv6, the following prerequisites must be met:

- This feature requires Zscaler Client Connector version 4.8 or later for Windows and Zscaler Client Connector version 4.7 or later for macOS.
- Allowlist the IPv6 addresses for the Zscaler infrastructure for your on-premises firewalls. For information specific to Zscaler's service locations, see [Cloud Enforcement Node Ranges](https://config.zscaler.com/zscaler.net/cenr).
- Ensure **Enable IPv6 Resolution for Zscaler Domains** is enabled on the **Platform Settings** page of the Zscaler Admin Console. Then select **Packet Filter Based** for **Tunnel Driver Type** when configuring forward profiles. To learn more, see [Enabling IPv6 Resolution for Zscaler Domains](https://help.zscaler.com/zscaler-client-connector/enabling-ipv6-resolution-zscaler-domains), [About Platform Settings](https://help.zscaler.com/client-connector/about-platform-settings), and [Configuring Forwarding Profiles for Zscaler Client Connector](https://help.zscaler.com/client-connector/configuring-forwarding-profiles-zscaler-client-connector#windows-driver-selection).
- Allow IPv6 traffic to pass through on-premises firewalls to the following domains: The <cloudname> is the name of your Zscaler cloud. To learn more, see[config.zscaler.com](https://config.zscaler.com/zscaler.net/cenr).
  - gateway6.<cloudname>.net
  - secondary.gateway6.<cloudname>.net
  - pac6.<cloudname>.net
  - login6.<cloudname>.net
  - logout6.<cloudname>.net
  - speedtest6.zscaler.com
  - any6.broker.<cloudname>.net
  - mobile6.<cloudname>.net
- Configure your SAML identity provider (IdP) **Reply URL (Assertion Consumer Service URL)**field for the following IPv6 authentication hosts: To learn more, see [SAML & SCIM Configuration Guide for Microsoft Entra ID](https://help.zscaler.com/zia/saml-scim-configuration-guide-microsoft-entra-id).
  - https://login6.<cloudname>.net/sfc_sso
  - https://logout6.<cloudname>.net/sfc_sso (if applicable)
- Disable **Drop IPv6 Packets**for the [forwarding profile](https://help.zscaler.com/client-connector/about-forwarding-profiles) to prevent Zscaler Client Connector from dropping IPv6 addresses.

## Explaining IPv6 Traffic Configuration

The following sections explain how IPv6 traffic is forwarded and processed by the Zscaler service, the configuration workflow, and logging:

- Forwarding IPv6 Traffic from Clients Inside a Location
- Forwarding IPv6 Traffic from Clients Outside a Location
- Processing of IPv6 Traffic
- IPv6 Configuration Workflow
- Logging for IPv6 Traffic

You can forward your organization's IPv6 traffic from a location to the Zscaler service and enforce security policies on IPv6 traffic. Although Zscaler's cloud infrastructure can handle IPv6 traffic, the outer packets arriving in a tunnel at the Service Edges must be IPv4 packets. Therefore, to apply policies on your organization’s IPv6 traffic, the Zscaler service requires you to forward the IPv6 traffic inside IPv4 tunnels to the Service Edges. You can establish an IPv4 tunnel between your organization’s network from a specific location and the Service Edges using one of the following traffic forwarding methods:

- [Generic Routing Encapsulation (GRE) Tunnel](https://help.zscaler.com/zia/about-generic-routing-encapsulation-gre)
- [IPSec Tunnel](https://help.zscaler.com/zia/about-ipsec-vpns)

In addition to enforcing security policies on IPv6 traffic, the Zscaler service also provides customized DNS64/NAT64 mechanisms to establish connections between IPv6 clients and IPv4 destinations (IPv4-only or dual-stack destinations).

With this IPv6 support for clients inside a location, the Zscaler service supports the following use cases:

- IPv6 Client Accessing an IPv4-Only/Dual-Stack Destination
- IPv6 Client Accessing an IPv6-Only Destination
- IPv4 Client Accessing an IPv6-Only Destination

The IPv6 traffic from a client inside a location with IPv4 internet access is forwarded to the Service Edge inside an IPv4 tunnel. The Zscaler service establishes an IPv4 connection with an IPv4-only/dual-stack destination using the DNS64/NAT64 mechanism.

[Image: Flow of IPv6 traffic from organization's location to IPv4 destinations through GRE/IPSec Tunnel]

The IPv6 traffic from a client inside a location with IPv4 internet access is forwarded to Service Edge inside an IPv4 tunnel. The Zscaler service establishes an IPv6 connection with the destination.

[Image: Flow of IPv6 traffic from organization's location to IPv6 destinations through GRE/IPSec Tunnel]

The Zscaler service establishes an IPv6 connection with the destination.

Clients from unknown locations (remote users) can use Zscaler Client Connector or PAC files to forward their traffic to Service Edges. To forward IPv6 traffic from unknown locations:

- PAC file users must use a self-hosted or ISP-provided NAT64 gateway to forward IPv6 traffic to Service Edges.
- Zscaler Client Connector users must enable the [Enable IPv6 Resolution for Zscaler Domains](https://help.zscaler.com/zscaler-client-connector/enabling-ipv6-resolution-zscaler-domains)field in the Zscaler Admin Console. Otherwise, a NAT64/DNS64 service is needed.

With this IPv6 support for clients outside a location, the Zscaler service supports the following use cases:

- IPv6 Client Accessing an IPv4-Only/Dual-Stack Destination
- IPv6 Client Accessing an IPv6-Only Destination

The IPv6 traffic from a client outside a location is forwarded to the Service Edge using Zscaler Client Connector or PAC file to an IPv4-Only/Dual-Stack destination.

- **PAC Files**: The Zscaler service establishes an IPv4 connection with the destination using the regular DNS resolution for PAC files web traffic. See image.
- **Z-Tunnel 1.0**: The Zscaler service establishes an IPv4 connection with the destination using the regular DNS resolution for Z-Tunnel 1.0 web traffic. See image.
- **Z-Tunnel 2.0**: The Zscaler service establishes an IPv4 connection with the destination using the DNS64/NAT64 mechanism for Z-Tunnel 2.0 web traffic. For non-web traffic, an IPv4 connection is established if the destination IPv6 contains a NAT64 prefix recognized by Zscaler. Otherwise, an IPv6 connection is established. See image.

To forward IPv6 traffic via Z-Tunnel 1.0 and Z-Tunnel 2.0 to the Zscaler service, you must enable the **Enable IPv6 Resolution for Zscaler Domains** field in the Zscaler Admin Console. Otherwise, an ISP-provided NAT64 gateway is required.

[Image: Flow of IPv6 traffic from remote location to IPv4 destinations through PAC files]

[Image: Flow of IPv6 traffic from remote location to IPv4 destinations through Z-Tunnel 1.0]

[Image: Flow of IPv6 traffic from remote location to IPv4 destinations through Z-Tunnel 2.0]

The IPv6 traffic from a client outside a location is forwarded to the Service Edge using Zscaler Client Connector or PAC file to an IPv6-Only destination.

- **PAC Files**: The Zscaler service establishes an IPv6 connection with the destination using the DNS64/NAT64 mechanism for PAC files web traffic. See image.
- **Z-Tunnel 1.0**: The Zscaler service establishes an IPv6 connection with the destination directly for Z-Tunnel 1.0 web traffic. See image.
- **Z-Tunnel 2.0**: The Zscaler service establishes an IPv6 connection with the destination directly for Z-Tunnel 2.0 web and non-web traffic. See image.

To forward IPv6 traffic via Z-Tunnel 1.0 and Z-Tunnel 2.0 to the Zscaler service, you must enable the **Enable IPv6 Resolution for Zscaler Domains** field in the Zscaler Admin Console. Otherwise, an ISP-provided NAT64 gateway is required.

[Image: Flow of IPv6 traffic from remote location to IPv6 destinations through PAC files]

[Image: Flow of IPv6 traffic from remote location to IPv6 destinations through Z-Tunnel 1.0]

[Image: Flow of IPv6 traffic from remote location to IPv6 destinations through Z-Tunnel 2.0]

The Zscaler service prefers an IPv4 connection whenever possible, and an IPv6 connection is established for IPv6-only destinations. The preference for IPv4 connections (via NAT64) has the following advantages:

- Better utilization of existing IPv4 infrastructure
- Applying rich-security policies on IPv6 traffic
- Accessing IPv4 services from the IPv6 network

The following sections explain how the traffic forwarded from IPv6 clients using different proxy modes is handled by the Zscaler service:

- Processing of Explicit Proxy-Traffic from IPv6 Clients
- Processing of Transparent Proxy-Traffic from IPv6 Clients

When web traffic from IPv6 clients arrives at a Service Edge in [explicit proxy mode](https://help.zscaler.com/zia/what-proxy-mode) via Zscaler Client Connector over Z-Tunnel 1.0 or using PAC files, the Zscaler service establishes an IPv4 or IPv6 connection to the destination based on how the server can be reached, as described in the following bullet points:

- If the destination is reachable only via IPv4, then the Zscaler service establishes an IPv4 connection.
- If the destination is reachable via IPv4 or IPv6, then the Zscaler service establishes an IPv4 connection.
- If the destination is reachable only via IPv6, then the Zscaler service establishes an IPv6 connection.

When traffic from IPv6 clients arrives at a Service Edge in [transparent proxy mode](https://help.zscaler.com/zia/what-proxy-mode) using an IPv4 tunnel (GRE or IPSec) or via Zscaler Client Connector (Z-Tunnel 2.0 only), the Zscaler service establishes an IPv4 or IPv6 connection to the destination based on how the server can be reached, as described in the following bullet points:

- If the destination IPv6 address has a prefix match with [NAT64 prefixes](https://help.zscaler.com/zia/about-nat64-prefixes) supported by the organization, then the IPv4 address is extracted from the destination IPv6 address and an IPv4 connection is established.
- If the destination IPv6 address is a regular IPv6 address, an IPv6 connection is established.

For establishing an IPv4 connection with the destination, the Zscaler service employs the NAT64/DNS64 mechanism to translate IPv6 packets of the inbound traffic to IPv4 packets. This translation depends on the following parameters:

- Type of traffic (DNS queries or non-DNS traffic)
- The prefix used in the inbound IPv6 packets
- DNS64/NAT64 prefix configurations in the Zscaler Admin Console

For DNS queries, the Zscaler service tries to resolve the domain name for an A record. If an A record is not available, an AAAA record is synthesized using DNS64 and an IPv4 connection is established using NAT64. If an A record is not available, an AAAA record is used to establish an IPv6 connection.

- DNS Responses for IPv4 and IPv6 Client Configurations

The Zscaler service uses the well-known prefix and its default NAT64 and DNS64 prefixes for the DNS64/NAT64 mechanism and organizations do *not* require any additional configuration. However, organizations can configure their network-specific NAT64/DNS64 prefixes in the Zscaler Admin Console. To learn more, see [About NAT64 Prefixes](https://help.zscaler.com/zia/about-nat64-prefixes) and [About the DNS64 Prefix](https://help.zscaler.com/zia/about-dns64-prefix).

This table shows the expected types of DNS responses with different client configurations:

| Client | Destination | DNS A Response | DNS AAAA Response |
| --- | --- | --- | --- |
| IPv4 + IPv6 | IPv4 + IPv6 | Yes | Empty |
| IPv4 + IPv6 | IPv4 | Yes | Empty |
| IPv4 + IPv6 | IPv6 | Empty | Native IPv6 |
| IPv6 | IPv4 + IPv6 | IPv4 | Native IPv6 |
| IPv6 | IPv4 | IPv4 | DNS64 |
| IPv6 | IPv6 | Empty | Native IPv6 |
| IPv6 (CGNAT) | IPv4 + IPv6 | IPv4 | DNS64 |
| IPv6 (CGNAT) | IPv4 | IPv4 | DNS64 |
| IPv6 (CGNAT) | IPv6 | Empty | Native IPv6 |

To enable IPv6 support for your organization and obtain access to IPv6 configurations and settings, contact Zscaler Support.

To allow the Zscaler service to handle your organization’s IPv6 traffic, you need to enable IPv6 support for your organization under Infrastructure > Internet & SaaS > IPv6 Configuration. Enabling IPv6 support for your organization allows you to route your users’ IPv6 traffic to the Zscaler cloud using one of the supported forwarding methods.

- **GRE/IPSec**: To allow and process IPv6 traffic that is tunneled using GRE or IPSec within an outer IPv4 tunnel, you need to enable IPv6 support for the locations from where the traffic originates. If IPv6 support is not enabled for a location, the IPv6 traffic arriving at the location is dropped. To learn more, see [Configuring Locations](https://help.zscaler.com/zia/configuring-locations).
- **Zscaler Client Connector**: If you are using Zscaler Client Connector set up with Z-Tunnel 1.0 and Z-Tunnel 2.0 to forward your IPv6 traffic, you need to configure the Zscaler Client Connector application appropriately. To learn more, see the [Zscaler Client Connector documentation](https://help.zscaler.com/client-connector).

After enabling IPv6 support, you can optionally configure your network-specific NAT64 and DNS64 prefixes under Infrastructure > Internet & SaaS > IPv6 Configuration. To learn more, see [Configuring IPv6 Settings](https://help.zscaler.com/zia/configuring-ipv6-settings).

The Zscaler service allows you to configure and enforce limited policies on IPv6 server-bound connections. You can configure these policies in the following ways:

- Using Locations or Location Groups
- Using URL Categories
- Using IP Address Groups

You can configure policies based on [Locations](https://help.zscaler.com/zia/about-locations) or [Location Groups](https://help.zscaler.com/zia/about-location-groups) criteria to be enforced on all IPv6 traffic that originates from those locations. When a sublocation is added to a location with the IPv6 option enabled, the Zscaler service automatically creates a new **Other6** sublocation that identifies all the IPv6 addresses in that location. Using**Other6** as the location criteria, you can define policies for all the IPv6 traffic that originates from that location. To learn more, see [Understanding Sublocations](https://help.zscaler.com/zia/understanding-sublocations).

The Locations and Location Groups criteria are supported in various web and firewall policies.

You can configure policies based on URL Categories to be enforced on traffic bound to specific IPv6 sites or destinations. The Zscaler service allows you to add individual domains or IP addresses to URL categories, which can then be used in policies to control the traffic bound to those IPv6 destinations. To learn more, see [Configuring Custom URL Categories](https://help.zscaler.com/zia/adding-custom-url-categories).

The URL Categories criterion is supported in various web and firewall policies.

You can configure policies based on Source or Destination IP Address Groups to be enforced on traffic originating from or destined to any IPv6 device. The Zscaler service provides predefined source and destination IPv6 address groups, All IPv6, which encompasses all IPv6 source or destination addresses. Using All IPv6 as the source or destination group criteria, you can define policies for all traffic originating from or destined to an IPv6 device. To learn more, see About [Source](https://help.zscaler.com/zia/about-source-ip-groups) or [Destination IP Address Groups](https://help.zscaler.com/zia/about-destination-groups).

The Source and Destination IPv6 Address Groups criteria are supported in various web and firewall policies.

The Zscaler service records and displays logs for your IPv6 traffic on the respective Insights Logs page:

- Web Insights Logs: [Filters](https://help.zscaler.com/zia/web-insights-logs-filters) and [Columns](https://help.zscaler.com/zia/web-insights-logs-columns)
- Firewall Insights Logs: [Filters](https://help.zscaler.com/zia/firewall-insights-logs-filters) and [Columns](https://help.zscaler.com/zia/firewall-insights-logs-columns)
- DNS Insights Logs: [Filters](https://help.zscaler.com/zia/dns-insights-logs-filters) and [Columns](https://help.zscaler.com/zia/dns-insights-logs-columns)

In addition, the [Nanolog Streaming Service (NSS)](https://help.zscaler.com/zia/about-nanolog-streaming-service) allows you to stream your logs in real time from the [Zscaler Nanolog](https://help.zscaler.com/zia/about-zscaler-cloud-architecture) to your security information and event management (SIEM) system. To learn more, see [About NSS Feeds](https://help.zscaler.com/zia/about-nss-feeds).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-jwt-authentication","lastmod":"2026-06-02T05:29Z","nid":"1530875"} -->
## Understanding JWT Authentication

- Source: https://help.zscaler.com/zia/understanding-jwt-authentication
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Authentication & Administration > User Management & Authentication Settings > JWT Authentication > Understanding JWT Authentication
- Last modified: 2026-06-02T05:29Z
- Summary: Information on using JSON Web Token (JWT) authentication for Internet & SaaS.

Zscaler supports JSON Web Token (JWT) authentication for cloud workloads. JWTs generated for cloud workloads are authenticated by token validators configured with the Authentication Service.

JWT authentication can be enabled when [configuring locations](https://help.zscaler.com/zia/configuring-locations). You can also bypass JWT authentication on the [Advanced Settings page](https://help.zscaler.com/zia/configuring-advanced-settings). Token validators are configured with the Authentication Service.

Sessions that include JWT authentication are logged in the [Insights Logs](https://help.zscaler.com/zia/about-insights-logs) with the user ID from the JWT.

JWT authentication is not enabled by default. To access this feature, submit a provisioning ticket to [Zscaler Support](https://help.zscaler.com/submit-ticket-links).

## How JWT Authentication Works with Zscaler

The following diagram provides an overview of the JWT authentication flow with Zscaler:

1. The workload requests a JWT from the token provider.
2. After the workload receives the JWT, the workload sends a request along with the JWT through Zscaler Cloud & Branch Connector or GRE and IPSec tunnels.
3. The Zscaler service checks the JWT against the token validators configured through the Authentication Service and authenticates it if the token is validated.
4. The traffic proceeds to its destination and a 200 OK verification code is sent back to the client and Zscaler service.

[Image: Traffic flow for JWT authentication]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-kerberos-authentication","lastmod":"2026-11-13T20:06Z","nid":"1399556"} -->
## Understanding Kerberos Authentication

- Source: https://help.zscaler.com/zia/understanding-kerberos-authentication
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Authentication & Administration > User Management & Authentication Settings > Kerberos Authentication > Understanding Kerberos Authentication
- Last modified: 2026-11-13T20:06Z
- Summary: Information on using Kerberos authentication, an industry standard secure protocol, and how it works with the Zscaler service.

Zscaler supports authentication using Kerberos, an industry standard secure protocol. Unlike the other supported authentication mechanisms, Kerberos doesn't use cookies for authentication. It is a ticket-based authentication protocol that is widely used to authenticate users to network services. To learn more about the Kerberos protocol, see [RFC 4120 The Kerberos Network Authentication Service (V5)](https://tools.ietf.org/html/rfc4120).

## How Kerberos Authentication Works With Zscaler

The Zscaler service uses Kerberos cross-realm authentication, enabling clients from your organization’s domain to authenticate themselves to the Public Service Edges for Internet & SaaS (ZIA) in the Zscaler domain. Your organization and the Zscaler domain establish a one-way trust relationship based on a shared password, eliminating the need to upload and manage keytab files or to join the Public Service Edges to your domain.

The following diagram shows a simplified view of the authentication process after the trust relationship is established. Review the following:

- In the organization's domain, the Kerberos Key Distribution Center (KDC) is integrated in the domain controller on the Windows server.
- In the Zscaler domain, the Central Authority (CA) hosts the KDC.
- The user is logged in to the corporate domain.
- The user's browser uses the default Kerberos PAC file to identify the primary Public Service Edge.

[Image: An illustration showing the relationship between the organizational realm and the Zscaler realm]

1. The user's browser sends the request to the Public Service Edge (HTTPS requests are also sent as HTTP CONNECT method requests to the Public Service Edge). If the Public Service Edge doesn't find a Zscaler cookie for the domain in the HTTP request, it issues a 407 Negotiate challenge.
2. Because the user has already logged into the domain, the user has a session ticket for the domain controller. Using this session ticket, the client sends the domain controller an authentication request for the Zscaler service. The domain controller issues a cross-realm ticket. See image.
3. The client sends the cross-realm ticket to Zscaler KDC, which issues a ticket for the Public Service Edge.
4. The client sends the HTTP request with the proxy authorization header and ticket, which contains the client information. The Public Service Edge decrypts the ticket, and after verifying the username, sends the request to the website.

As shown in the diagram, users authenticate themselves only once when they log in to the corporate domain. They don't need to log in separately to the Zscaler service. Additionally, the Zscaler service is able to identify users through the proxy authorization header. This allows the service to then apply user, group, and department policies on FTP and HTTPS transactions without decrypting them.

## Kerberos Authentication Overview

You can review the features, benefits, requirements, and limitations for your organization:

- Features
- Benefits
- Requirements
- Limitations

Before deploying Kerberos, see [Kerberos Deployment Guidelines](https://help.zscaler.com/zia/kerberos-deployment-guidelines). To deploy Kerberos, see [Deploying Kerberos](https://help.zscaler.com/zia/how-do-i-deploy-kerberos).

Using Kerberos to authenticate users provides the following benefits:

- It enables the Zscaler service to authenticate users when they use applications that do not support cookies, such as Office 365 and Windows Metro apps.
- It enables transparent Single Sign-On (SSO) authentication for users. Users authenticate themselves once, when they log in to their corporate domain. They do not need to explicitly authenticate to the Zscaler service, because authentication occurs transparently with Kerberos.
- The service can enforce granular user, group, and department policies on proxied FTP transactions as well as HTTPS transactions, without having to decrypt the HTTPS transactions.
- Your organization doesn't need to configure its firewall to allow incoming connections from Public Service Edges.
- Kerberos is a secure, open standard protocol that most operating systems support, including Windows 11, macOS, Linux, and FreeBSD. Additionally, most browsers support Kerberos authentication, including Microsoft Edge and Google Chrome.

The Zscaler Kerberos implementation provides the following features:

- It is simple to configure and manage. Your organization and the Zscaler service establish a one-way trust that is based on a shared password, eliminating the need to upload and manage keytab files or to join the Public Service Edges to your domain.
- It offers various deployment options. Your organization can use Kerberos as its sole authentication method or combine it with another method, such as SAML or LDAP. To learn more, see [Kerberos Deployment Guidelines](https://help.zscaler.com/zia/kerberos-deployment-guidelines#Kerberos-Deployment-Options).
- It can be used to authenticate road warriors as well. DirectAccess is required (to learn more, see [Kerberos Deployment Guidelines](https://help.zscaler.com/zia/kerberos-deployment-guidelines#Kerberos-Deployment-Options)).

The Zscaler service doesn't support Kerberos on Windows XP, Apple iOS, or Android devices.

To use Kerberos as an authentication mechanism, your organization must do the following:

- Provision users on the Zscaler service. Kerberos is an authentication mechanism. It is not a provisioning method, like [SAML](https://help.zscaler.com/zia/configuring-saml) or [LDAP synchronization](https://help.zscaler.com/zia/configuring-zscaler-service-synchronize-data). Users must be provisioned on the Zscaler service before they can use Kerberos for authentication. For supported provisioning methods, see [About Provisioning and Authentication Methods](https://help.zscaler.com/zia/choosing-provisioning-and-authentication-methods).
- Use a [PAC file](https://help.zscaler.com/zia/how-do-i-use-default-pac-files-forward-traffic-zia) to forward traffic to the Zscaler service.

The service supports Kerberos authentication only for traffic forwarded in explicit mode. It doesn't support Kerberos for traffic forwarded in transparent mode, which is traffic forwarded through a [GRE](https://help.zscaler.com/zia/configuring-gre-tunnels) or [IPSec](https://help.zscaler.com/zia/how-do-i-configure-ipsec-vpn-tunnels) tunnel and the browser isn't configured to use a PAC file to forward traffic. To learn more, see [Using the Default Zscaler Kerberos PAC File](https://help.zscaler.com/zia/using-default-zscaler-kerberos-pac-file).

- Ensure that the DNS server on site can resolve the Zscaler service host names (Zscaler PAC servers; Central Authority, which hosts the Zscaler Key Distribution Center (KDC); and Public Service Edges). If this isn't possible from the location, then your organization must conditionally forward Zscaler cloud domain resolution to the Zscaler DNS servers.
- Ensure that your firewall allows connections to port 88/8800 to enable Kerberos authentication.
- Ensure that the domain suffix of either the client or server, in the Kerberos ticket obtained from your organization's domain controller, is a registered domain in the Zscaler account. In the example below, the domain suffix is SAFEMARCH.COM. To see the Kerberos tickets, open Windows PowerShell and run the command klist. See image.

Additionally, the following are required in a Windows environment:

- A domain controller that runs Windows Server 2008 or higher
- Client devices must run Windows Vista or higher
- Client devices must be joined to the domain

[Image: Authentication request for Kerberos authentication on Windows]

[Image: The klist command and the Kerberos ticket in Windows PowerShell]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-ldap-user-synchronization","lastmod":"2026-08-20T11:38Z","nid":"1399606"} -->
## Understanding LDAP User Synchronization

- Source: https://help.zscaler.com/zia/understanding-ldap-user-synchronization
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Authentication & Administration > User Management & Authentication Settings > Active Directory & LDAP > Understanding LDAP User Synchronization
- Last modified: 2026-08-20T11:38Z
- Summary: Information on what happens when you use the Zscaler service to synchronize users from an Active Directory server.

When you configure the Zscaler service to synchronize user information from the directory server to the Zscaler database, it uses Lightweight Directory Access Protocol (LDAP) to synchronize user, group, and department information. To learn more about LDAP, refer to [RFC 2251 Lightweight Directory Access Protocol (v3)](https://tools.ietf.org/html/rfc2251). The Zscaler service performs an LDAP search based on the configured customer's directory parameters and imports users who have a user or email attribute and who are part of the domain that is configured for the account.

The Zscaler service synchronizes data as follows:

- It adds users, groups and departments that are in the directory server, but not in the service. It can synchronize up to 128 groups per user.
- It deletes users, groups and departments that are in the service, but not in the directory server.

Zscaler does not delete but deactivates users. It invalidates the authentication cookies of the users that were deleted and they are no longer allowed to authenticate.

- It modifies its data to match what's in the directory, if there's a discrepancy between the information that's in the service and in the directory server.

If your organization cannot allow the Zscaler service to connect directly to your internal directory servers or if you want to bypass any firewall constraints on your network, your organization can install an on-site [Zscaler Authentication Bridge (ZAB)](https://help.zscaler.com/zia/about-zscaler-authentication-bridge). The ZAB, which is typically located in your DMZ, is an appliance that communicates with your internal directory servers. The Zscaler service communicates only with the ZAB, which then queries your organization's directory server. To learn more about obtaining a ZAB, contact your Zscaler representative.

The Zscaler service by default performs an LDAP query to the directory server to authenticate users whose data was synchronized with a directory server (described in the next section.) You can configure the service to use another authentication method, as described in [Choosing Provisioning and Authentication Methods](https://help.zscaler.com/zia/choosing-provisioning-and-authentication-methods).

## Authenticating Synchronized Users

The Zscaler service by default performs an LDAP query to the directory server to authenticate users whose data was synchronized from a directory server. It performs an LDAP Bind to the directory server to validate a user’s password and authenticate a user. Therefore, passwords are always stored and maintained on your directory server. They are never synchronized.

Zscaler highly recommends the option to use secure LDAP, to ensure the privacy of the LDAP communications between the service and your directory server, as shown in the diagram when a user logs in to the Zscaler service:

1. A synchronized user logs in to the Zscaler service.
2. The Zscaler Central Authority (CA) searches for the user in the Zscaler database by the login attribute and email address specified by the user.
3. If the CA finds the user, it displays the password request form.
4. When the user submits the password request form, the CA retrieves the Distinguished Name and tries to perform an LDAP Bind to the directory server using the Distinguished Name and password of the user.
5. If the LDAP Bind succeeds, user authentication is successful.

[Image: LDAP User Synchronization]

To learn more, see [Synchronizing User Data with an Active Directory or OpenLDAP](https://help.zscaler.com/zia/synchronizing-user-data-active-directory-openldap).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-microsoft-365","lastmod":"2026-12-02T06:15Z","nid":"1399291"} -->
## Understanding Microsoft 365

- Source: https://help.zscaler.com/zia/understanding-microsoft-365
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Cloud Apps > Office 365 > Understanding Microsoft 365
- Last modified: 2026-12-02T06:15Z
- Summary: Information on Microsoft 365 and how Zscaler simplifies your network architecture to use your current network to proxy Office 365 traffic.

Zscaler enables direct-to-cloud access for internet-based cloud applications, like Microsoft 365. This is achieved by enabling organizations to send traffic directly to application servers over the internet, instead of backhauling traffic over costly MPLS circuits. Zscaler simplifies your Microsoft 365 deployment by taking advantage of our global direct-to-cloud network, which will improve user experience and application performance for your organization. To learn more, see [Configuring Source IP Anchoring for Microsoft 365 Conditional Access](https://help.zscaler.com/zia/source-ip-anchoring-configuration-guide-microsoft-365-conditional-access).

The Zscaler service complies with Microsoft 365 connectivity principles:

- Differentiate Traffic: Identify and differentiate Microsoft 365 traffic using Microsoft-published endpoints data.
- Egress Connections: Egress Microsoft 365 data connections as close to the user as practical with matching DNS resolution.
- Optimize Route Length: Avoid network hairpins and optimize connectivity directly to the nearest entry point into Microsoft’s network.
- Assess Network Security: Assess inspecting traffic with proxies and traffic inspection devices.

In general, for cloud-based applications going direct-to-cloud, having local internet breakouts for your branch office locations is key. Because Microsoft Office 365 is a trusted enterprise cloud application, Zscaler can securely connect users to our cloud service. Zscaler's direct peering relationship with Microsoft allows us to extend our secure connectivity to Microsoft 365, using their principles and recommendations.

## Understanding Microsoft Office 365 Applications

Deploying Microsoft 365 using the traditional appliance model has certain challenges, but the Zscaler service has solutions to help alleviate these issues:

| Apps | Appliance Model Challenges | Zscaler Service Solutions |
| --- | --- | --- |
| Exchange Online | Latency due to distance/operations; Outlook requires around 5 to 20 TCP connections per user; Designed for transient rather than persistent connections | Directing peering with Microsoft 365 backbone network; Unlimited persistent connections without worrying about scale |
| Skype for Business; Microsoft Teams | Traditional proxies do not handle UDP traffic; Additional persistent connections by client; Media traffic can add high load | Identify and automate IP/FQDN ports and protocols related to Skype and Microsoft Teams; Bandwidth management controls |
| SharePoint Online; OneDrive for Business | Additional persistent connections by client; Large amount of data movement; Same IP address used for all connections | TCP optimizations to support higher window sizes for faster file uploads and downloads |

## Managing Microsoft 365 Authentication and Directory Services

User authentication is required to implement group and user policies and to leverage the Microsoft 365 application usage and reporting capabilities of the Zscaler service. Zscaler supports authentication using:

- Microsoft Active Directory Domain Services (AD)
- Microsoft Azure Active Directory (Azure AD) for SAML-based Single Sign-On (SSO)
- Microsoft Active Directory Federation Services (ADFS) for SAML-based SSO

Zscaler supports authentication with an organization’s AD infrastructure using various methods, including AD synchronization, SAML-based SSO using ADFS, and Kerberos.

With Microsoft 365, mail servers and other collaboration services are located in service locations managed by Microsoft. Deploying ADFS along with Directory Synchronization (DirSync) is necessary to enable login to Microsoft 365. This allows Microsoft 365 to read and understand user/groups/departments and other directory objects from your organization’s on-premises AD. Microsoft Office 365 uses Azure AD in the cloud, which is capable of syncing with an on-premises AD. Therefore, your organization does not need to replace its on-premises AD to use Microsoft 365. To learn more, refer to the [Microsoft Technical documentation](https://docs.microsoft.com/en-us/office365/enterprise/deploy-office-365-directory-synchronization-dirsync-in-microsoft-azure).

## Managing Microsoft 365 Content Inspection and Security

Microsoft 365 applications rely on tunnel protocols like MAPI/RPC over HTTPS (Outlook) and on non-web protocols like RTMP, SIP (Lync), and Autodiscover (for all Office apps) for data transfers. To be in compliance with Microsoft's connectivity principles and recommendations, you can enable the [Microsoft-Recommended One Click Office 365 Configuration](https://help.zscaler.com/zia/understanding-microsoft-one-click-options) for all Microsoft 365 application URLs.

If your organization has a requirement to inspect Microsoft 365 web apps, such as SharePoint, Yammer, and Office online, which run within a web browser, then content inspection and [SSL Inspection](https://help.zscaler.com/zia/understanding-ssltls-inspection) can be enabled using the [Office 365 One Click Configuration](https://help.zscaler.com/zia/understanding-microsoft-one-click-options) option, where you can choose individual cloud applications. However, Zscaler strongly recommends using the [Microsoft-Recommended One Click Office 365 Configuration](https://help.zscaler.com/zia/understanding-microsoft-one-click-options) for better performance.

In addition, you can also use Zscaler's [Advanced Threat Protection](https://help.zscaler.com/zia/configuring-advanced-threat-protection-policy) (ATP), [File Type Control](https://help.zscaler.com/zia/about-file-type-control), [Data Loss Prevention (DLP)](https://help.zscaler.com/zia/about-data-loss-prevention), and [Sandbox](https://help.zscaler.com/zia/about-sandbox) to report any suspicious files and detect potential malware in your traffic.

### Managing Bandwidth Control

Deploying a local internet breakout for Microsoft 365 takes the load off backhauled MPLS networks. It also makes sense to use the same internet breakout for general internet-bound traffic. However, you must ensure that the general browsing traffic doesn’t saturate the internet link and cause congestion for Microsoft 365 traffic. Zscaler provides granular bandwidth controls to define guaranteed bandwidth for applications and constrain recreational traffic (e.g., streaming media traffic, social media traffic) when internet links are saturated. To define a bandwidth management policy for Microsoft 365, Zscaler recommends that you add Office 365 to a bandwidth class and then define the appropriate bandwidth rule for that class. To learn more, see [Adding Rules to the Bandwidth Control Policy](https://help.zscaler.com/zia/adding-rules-bandwidth-control-policy) and [About Bandwidth Classes](https://help.zscaler.com/zia/about-bandwidth-classes). If you plan to deploy the OneDrive sync app and want to estimate the bandwidth users will need for syncing, refer to the [Microsoft Technical documentation](https://docs.microsoft.com/en-us/onedrive/network-utilization-planning#create-a-windows-qos-policy-for-the-onedrive-sync-client).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-microsoft-one-click-options","lastmod":"2026-12-02T06:15Z","nid":"1400881"} -->
## Understanding Microsoft One Click Options

- Source: https://help.zscaler.com/zia/understanding-microsoft-one-click-options
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Cloud Apps > Office 365 > Understanding Microsoft One Click Options
- Last modified: 2026-12-02T06:15Z
- Summary: Information on the Microsoft-Recommended Microsoft 365 One Click option and Microsoft 365 One Click available for Internet & SaaS (ZIA) in the Zscaler Admin Console.

If your organization uses any of the Microsoft 365 applications, you can send all Microsoft 365 traffic from all your locations, including remote user traffic, through the Zscaler service to the Microsoft cloud. Currently, Zscaler has two configuration options to choose from for Microsoft 365 traffic:

- Microsoft-Recommended One Click Microsoft 365 Configuration
- Microsoft 365 One Click Configuration

Microsoft recommends using their preferred configuration because it incorporates [their connectivity principles and recommendations](https://help.zscaler.com/zia/understanding-microsoft-365).

## Microsoft-Recommended One Click Microsoft 365 Configuration

Microsoft strongly recommends that any proxy should transparently forward end user Microsoft 365 traffic to their cloud. Zscaler does not identify all Microsoft 365 application traffic based on IP address and FQDN. It exempts a select list of FQDNs and IP address ranges listed by Microsoft from SSL/TLS Inspection. To learn more, refer to the [Microsoft Technical documentation](https://docs.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-network-connectivity-principles?view=o365-worldwide#new-office-365-endpoint-categories).

The Microsoft-Recommended Microsoft 365 One Click Configuration option allows Zscaler to map several but not all Microsoft IP address ranges and domains for most Microsoft 365 apps listed in [Microsoft 365 URLs and IP Address Ranges](https://support.office.com/en-us/article/Office-365-URLs-and-IP-address-ranges-8548a211-3fe7-47cb-abb1-355ea5aa88a2?ui=en-US&rs=en-US&ad=US&fromAR=1). Zscaler leverages the REST-based web service published by Microsoft to keep this mapping up to date.

Zscaler excludes specific Microsoft-listed FQDNs and IP address ranges from SSL/TLS Inspection, as outlined in the following Microsoft 365 endpoints:

- [Microsoft 365 Worldwide (+GCC)](https://docs.microsoft.com/en-us/microsoft-365/enterprise/urls-and-ip-address-ranges?view=o365-worldwide)
- [Microsoft 365 operated by 21 Vianet](https://docs.microsoft.com/en-us/microsoft-365/enterprise/urls-and-ip-address-ranges-21vianet?view=o365-worldwide)
- [Microsoft 365 U.S. Government DoD](https://docs.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-u-s-government-dod-endpoints?view=o365-worldwide)
- [Microsoft 365 U.S. Government GCC High](https://docs.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-u-s-government-gcc-high-endpoints?view=o365-worldwide)

- Enabling the Microsoft-Recommended Microsoft 365 One Click Configuration
- Effects of Enabling the Microsoft-Recommended Microsoft 365 One Click Configuration

To learn about enabling Microsoft Tenant Restrictions, see [Adding Tenant Profiles](https://help.zscaler.com/zia/adding-tenant-profiles#microsoft-login-services).

Zscaler does not publish the complete list of IP address ranges and FQDNs or wildcard domain names exempted from SSL/TLS Inspection. If further exemptions are required, you can define [SSL/TLS Inspection](https://help.zscaler.com/zia/configuring-ssltls-inspection-policy) rules.

## Microsoft 365 One Click Configuration

The following configuration was built prior to Microsoft's current [connectivity principles and recommendations](https://help.zscaler.com/zia/understanding-microsoft-365). Microsoft advises using the Microsoft-Recommended One Click Office 365 Configuration detailed in the previous section.

With the Office 365 One Click Configuration feature, the Zscaler service automatically configures authentication exemption and decryption exemption rules required for the service to seamlessly support and secure your Microsoft 365 traffic. If this option is enabled, the Zscaler service exempts select Microsoft 365 applications from SSL/TLS Inspection. These exemptions are continuously evaluated based on Zscaler's assessment of risk exposure and to ensure that anything exempted is as specific as possible to the delivery of Microsoft 365 for corporate users and no wider.

Zscaler does not publish the complete list of IP address ranges and FQDNs or wildcard domain names exempted from SSL/TLS Inspection. If further exemptions are required, you can define [SSL/TLS Inspection](https://help.zscaler.com/zia/configuring-ssltls-inspection-policy) rules.

To enable Microsoft365 One Click Configuration:

The **Enable Microsoft-Recommended Office 365 One Click Configuration** option should be disabled.

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console), go to**Internet Access**>**Setting**> **Advanced Settings**.
2. Click **Edit**.
3. Select the **Enable Office 365 One Click Configuration**option.
4. Click **Save** and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).

The **Office 365 One Click Configuration**option should be disabled.

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console), go to**Data Security**>**Inline CASB**> **Advanced Policy Settings**.
2. Click **Edit**.
3. Select **Enable Microsoft-Recommended One Click Office 365 Configuration**.
4. Click **Save** then [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).

If you get an error message after trying to enable this option, this relates to your admin rank. We compare your admin rank to that of two existing custom Firewall and DNS rules with top order. If your admin rank is less than those two ranks, you don't have permission to enable the option.

- The **Office 365 One Click Configuration** option is grayed out.
- The Zscaler service automatically configures authentication exemption for Microsoft domains.
- A predefined **Office 365 One Click Rule** is enabled in the following policies: SSL/TLS Inspection Policy You can modify the Rule Order, Admin Rank, Rule Status, Rule Label, and Description, and choose Evaluate Other Policies (i.e., URL Filtering and Cloud App Control) or Bypass Other Policies under the Do Not Inspect action for this rule and cannot edit other attributes. To learn more, see [Configuring SSL/TLS Inspection Policy](https://help.zscaler.com/zia/configuring-ssltls-inspection-policy).; If Evaluate Other Policies is selected and a block (or similar) rule exists in the URL Filtering policy, Cloud App Control policy, or other policies, then the system allows these rules to match on SSL/TLS bypassed traffic. However, with the SSL/TLS bypass, the policy application is limited due to the lack of decryption. This would mean that subsequent policy action is likely limited to only the domain portion and not the full URL. For example, for the website sample.com/chatBotAI, only sample.com is seen. So, users can access sample.com, and it's classified under IT Services, and do not separate the fact that sample.com/chatBotAI is classified under General AI and ML Applications.
  - Firewall Control Policy
  - DNS Control Policy
  - Cloud App Control Policy
- When Microsoft 365 traffic is sent to the firewall, the service fingerprints the application. All the fingerprinted information is logged and is viewable on the [Microsoft 365 dashboard](https://help.zscaler.com/zia/about-dashboards#o365).
- Zscaler overrides the destination IP address of Microsoft 365 traffic with the closest CDN destination for the Microsoft 365 application and leverages DNS servers at each of our service locations to provide a better user experience and improved application performance.
  - DNS optimization is done automatically when the **Microsoft-Recommended Office 365 One Click Configuration**option is enabled.
  - Microsoft's peering partnership with Zscaler allows for minimal hops into the Microsoft backbone for Microsoft 365 traffic, resulting in a better user experience.
  - Zscaler exempts some IP addresses, FQDNs, or URLs from One Click if they are part of the Default category. Default category endpoints can be treated like regular destinations, which allows customers to apply the appropriate security controls. To learn more about Microsoft categories, refer to the [Microsoft Technical documentation](https://docs.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-network-connectivity-principles?view=o365-worldwide#new-office-365-endpoint-categories).

The rule isn't configurable and can't be deleted. It's automatically created to handle Microsoft 365 traffic through our Firewall module without inspecting the traffic. The rule allows Microsoft 365 traffic whose destination IP address matches Microsoft 365 categories.

- If your admin rank is greater than or equal to that of the Firewall rule with top order, then the rule appears at rule order one with your rank. Going forward, only an admin with an equal or higher rank than yours can edit the rule order.
- If admin rank is disabled, then the rule appears at rule order one with rank 7.

The rule allows DNS traffic destined to Microsoft 365. The rule isn't configurable and can't be deleted, but its rule order can be changed, if necessary.

- If your admin rank is greater than or equal to that of the DNS rule with top order, then the rule appears at rule order one with your rank. Going forward, only an admin with an equal or higher rank than yours can edit the rule order.

A predefined rule is created under each of the following cloud app categories on the [Cloud App Control Policy page](https://help.zscaler.com/zia/about-cloud-app-control):

- **Collaboration & Online Meetings**: The predefined rule in this category allows the Cloud App Control traffic destined to the following Microsoft 365 cloud applications:
  - Yammer
  - SharePoint Online
  - Microsoft Teams
  - Microsoft Sway
- **Productivity and CRM Tools**: The predefined rule in this category allows the Cloud App Control traffic destined to the following Microsoft 365 cloud applications:
  - Common Microsoft 365 Applications
  - Microsoft Dynamics 365
  - Microsoft Delve
  - Microsoft Power BI
  - Microsoft Planner
- **File Sharing**: The predefined rule in this category allows the Cloud App Control traffic destined to the OneDrive cloud application.
- **Hosting Providers**: The predefined rule in this category allows the Cloud App Control traffic destined to the Microsoft Azure cloud application.
- **IT Services**: The predefined rule in this category allows the Cloud App Control traffic destined to the following Microsoft 365 cloud applications:
  - Microsoft Azure AD
  - Microsoft Intune
- **Webmail**: The predefined rule in this category allows the Cloud App Control traffic destined to the Outlook cloud application.

Cascading to URL filtering does not apply to the preceding predefined Cloud App Control policy rules when you enable the Allow Cascading to URL Filtering option on the [Advanced Settings page](https://help.zscaler.com/zia/configuring-advanced-settings). To perform URL cascading for Office 365 One Click, create a new rule with a higher rank than the existing predefined rule and use the cascading feature in that new rule.

The rules aren't configurable and can't be deleted, but their rule orders can be changed, if necessary.

If your admin rank is greater than or equal to that of the Cloud App Control rule with top order, then the rules appear at rule order one with your rank. Going forward, only an admin with an equal or higher rank than yours can edit the rule order.

The rule isn't configurable and can't be deleted. If this rule is enabled, any Microsoft 365 traffic is exempted from SSL/TLS Inspection and other web policies, such as URL Filtering and Cloud App Control. For example, if you created a URL policy to block OneDrive, Sharepoint, etc., it's not applied.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-mobile-malware-protection","lastmod":"2026-06-11T10:17Z","nid":"1398751"} -->
## Understanding Mobile Malware Protection

- Source: https://help.zscaler.com/zia/understanding-mobile-malware-protection
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Mobile Security > Mobile Malware Protection > Understanding Mobile Malware Protection
- Last modified: 2026-06-11T10:17Z
- Summary: Information on the Mobile Malware Protection policy, which protects users from inadvertently downloading malicious apps or apps with known vulnerabilities.

The Mobile Malware Protection policy protects users from inadvertently downloading or using mobile applications that contain vulnerabilities, perform malicious activities, send or receive information from malicious websites, or leak personal, device-specific, or other sensitive information from their devices.

Mobile Malware Protection includes two mobile app security actions:

- **Malicious Activity**: Blocks apps that are known to be malicious, compromised, or perform activities unknown to, or hidden from, the user. Examples include:
  - Known malware (e.g., signature, hash, or YARA rule)
  - Communication with malicious websites or command and control (C2) infrastructure
  - Performing device or personal information collection and harvesting (e.g., phone number, SMS messages, email address, or location coordinates)
  - Performing suspicious actions or displaying suspicious behavioral indicators
- **Known Vulnerabilities**: Blocks apps which contain vulnerabilities or are using insecure features, modules, or protocols. Examples include:
  - Common vulnerabilities and exposures (CVEs)
  - Use of insecure operations or features, such as vulnerable version of SSL/TLS

Mobile Malware Protection includes 6 mobile app privacy actions:

- **Unencrypted User Credentials**: Blocks an application from leaking a user's credentials in an unencrypted format (e.g., a username and password sent in clear text).
- **Location Information**: Blocks an application from leaking device location details via communication in an unencrypted format or for an unknown purpose.
- **Personally Identifiable Information**: Blocks an application from leaking a user's personally identifiable information (PII) via communication in an unencrypted format or for an unknown purpose.
- **Device Identifiers**: Blocks an application from leaking device identifiers via communication in an unencrypted format or for an unknown purpose.
- **Communication with Ad Servers**: Blocks an application from communicating with known ad servers.
- **Communication with Unknown Servers**: Blocks an application from communicating with unknown servers (e.g., servers not normally or historically associated with the application).

If a mobile app performs any blocked privacy action, Zscaler prevents that app from working at all. The apps can also be blocked on tablets, laptops, and desktop computers when the same indicators are present on the tablet, laptop, or desktop version of the apps.

By default, the Mobile Malware Protection policy blocks all of these actions. You can customize the Mobile Malware Protection policy for your organization. To learn more, see [Configuring the Mobile Malware Protection Policy](https://help.zscaler.com/zia/configuring-mobile-malware-protection-policy).

## How It Works

Zscaler blocks suspicious apps using URL information, network traffic data, content signatures, and other app information. This information is gathered from Zscaler's proprietary threat intelligence and data gathered from [ThreatLabZ](https://www.zscaler.com/threatlabz/cloud-activity-dashboard) to identify exploits, threats, or malicious communication.

If your organization has a Mobile Security subscription, you can also define policies to restrict mobile app downloads to specific app stores. To learn more, see [About Mobile App Store Control](https://help.zscaler.com/zia/about-mobile-app-store-control).

To see how this policy fits into the overall order of policy enforcement, see [Understanding Policy Enforcement](https://help.zscaler.com/zia/understanding-policy-enforcement).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-multi-cluster-load-sharing","lastmod":"2026-12-02T06:13Z","nid":"1402116"} -->
## Understanding Multi-Cluster Load Sharing

- Source: https://help.zscaler.com/zia/understanding-multi-cluster-load-sharing
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > Understanding Multi-Cluster Load Sharing
- Last modified: 2026-12-02T06:13Z
- Summary: Information about the Multi-Cluster Load Sharing feature.

The Multi-Cluster Load Sharing feature allows multiple Public Service Edge for Internet & SaaS (ZIA) clusters in different network address blocks to participate in a Virtual IP (VIP) address from any network address block in a service location. The ingress traffic will enter a given VIP address and access the end destination via any instance of the Service Edge clusters from any of the network address blocks listed for the service location (DC). To view the complete list of service location information, go to config.zscaler.com/<Zscaler Cloud Name>/cenr.

You can find the name of your cloud in the URL your admins use to log in to the Zscaler service. For example, if an organization logs in to admin.zscalertwo.net, then that organization's cloud name is zscalertwo.net. In this case, you should go to config.zscaler.com/zscalertwo.net/cenr. To learn more, see [Understanding Zscaler Cloud Names](https://help.zscaler.com/unified/understanding-zscaler-cloud-names).

All the traffic is distributed across every participating cluster load balancer (LB) instance, and they can forward traffic to any service node in any participating cluster.

[Image: Schematic Diagram of Multi-Cluster Load Sharing]

This feature allows Zscaler to scale its DCs without the need to migrate your clusters while using the same existing VIP addresses.

For example, in the following table, ZSC Cluster 1 resides in the `165.225.80.0/23` network address block, and ZSC Cluster 3 in the `147.161.166.0/23` network address block. Both these clusters can serve the GRE VIP address `165.225.80.36`, allowing us to add more Service Edge capacity without impacting your GRE VIP address destination. So, you no longer need to move your GRE tunnels to a new VIP address when a new cluster is added to a DC.

| Cluster | VIP Address | Cluster Type | Network Address Block |
| --- | --- | --- | --- |
| ZSC Cluster 1 | 165.225.80.36 | GRE | 165.225.80.0/23 |
| 165.225.80.37 | VPN | 165.225.80.0/23 |  |
| 165.225.81.247 | PAC | 165.225.80.0/23 |  |
| ZSC Cluster 3 (Shared VIP addresses with Cluster 1) | 165.225.80.36 | GRE | 147.161.166.0/23 |
| 165.225.80.37 | VPN | 147.161.166.0/23 |  |
| 165.225.81.247 | PAC | 147.161.166.0/23 |  |

This feature rollout follows the monthly infrastructure upgrade schedule as per the [Zscaler service Continuity Customer Notification Protocol](https://help.zscaler.com/zia/zscaler-service-continuity-customer-notification-protocol).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-nanolog-streaming-service","lastmod":"2026-11-28T06:06Z","nid":"1399061"} -->
## Understanding Nanolog Streaming Service (NSS)

- Source: https://help.zscaler.com/zia/understanding-nanolog-streaming-service
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Nanolog Streaming Service > Understanding Nanolog Streaming Service (NSS)
- Last modified: 2026-11-28T06:06Z
- Summary: Information on Nanolog Streaming Service (NSS).

Zscaler's Nanolog Streaming Service (NSS) is a family of products that enable Zscaler cloud communication with third-party security solution devices for exchanging event logs.

## Log Streaming

This provision allows streaming of all logs from the Zscaler [Nanolog](https://help.zscaler.com/zia/about-zscaler-cloud-architecture) to your security information and event management (SIEM) system with the following offerings:

- **Virtual machine (VM)-based NSS**: Uses a VM set within your network to stream logs to your SIEM over a raw TCP connection or HTTP connection.
- **Cloud NSS**: Uses an HTTPS API feed to push logs to an HTTPS API-based log collector on your SIEM.

Through SIEM integration, you can leverage VM-based NSS or Cloud NSS to enable real-time alerting on security events of your choice, correlate Zscaler's logs with the logs from your other devices, and locally set up long-term log archival.

To learn more, see:

- About VM-based NSS
- About Cloud NSS
- Comparison between VM-based NSS and Cloud NSS

## Log Collection

This provision allows for near real-time log collection from third-party vendors' firewall and web proxy devices inside your network perimeter and streaming of the logs to the Zscaler cloud by using the [NSS Collector](https://help.zscaler.com/zia/about-nss-collector-servers). The log data collected from third-party security solutions is integrated with Zscaler Admin Console to provide a comprehensive [SaaS Security Report](https://help.zscaler.com/zia/about-saas-security-report) for a broad range of cloud application discovery and analysis.

The NSS Collector functionality and the data collected using this functionality are exclusive to the SaaS Security Report. To enable this feature for your organization, contact Zscaler Support.

To learn more, see:

- About NSS Collector

The NSS uses a [deployed virtual machine (VM)](https://help.zscaler.com/zia/deploying-nss-virtual-appliances) to stream logs to your SIEM system. Zscaler offers the following NSS subscriptions:

- **NSS for Web**: Streams web and mobile traffic logs.
- **NSS for Firewall**: Streams logs from the Zscaler Firewall.

As shown in the following diagram, the web and Firewall logs are stored in the Nanolog in the Zscaler cloud. When you deploy one NSS for web and another for Firewall logs, each NSS opens a secure tunnel to the Nanolog in the Zscaler cloud. The Nanolog then streams copies of the logs to each NSS in a highly compressed format to reduce bandwidth footprint. The original logs are retained in the Nanolog.

When an NSS receives the logs from the Nanolog, it decompresses and detokenizes them, applies the configured filters to exclude unwanted logs, and converts the filtered logs to the configured output format so that they can be consumed and parsed by your SIEM. There are two types of NSS feeds:

- **TCP Feed**: Uses a TCP connection to stream the logs between NSS and your SIEM.
- **HTTPS Feed**: Uses the TLS protocol to load-balance and encrypt syslog feeds between NSS and your SIEM.

[Image: Diagram of the VM-based Nanolog Streaming Service, which streams web and Firewall logs from the Zscaler Nanolog to your SIEM system]

As part of VM-based deployment, you add NSS servers and configure NSS feeds in the Zscaler Admin Console to specify the data that the NSS sends to your SIEM. To learn more, see [About NSS Servers](https://help.zscaler.com/zia/about-nss-servers) and [About NSS Feeds](https://help.zscaler.com/zia/about-nss-feeds).

After deployment, the NSS requires minimal administration and automatically polls the Zscaler service for updates and installs them. For monitoring purposes, you can [configure a separate feed for NSS alerts](https://help.zscaler.com/zia/adding-nss-feeds-alerts). The service sends the alerts in an [RFC-compliant Syslog format](https://help.zscaler.com/zia/syslog-overview) to the specified IP address and port.

The NSS has the following reliability mechanisms:

1. **NSS to SIEM**: The NSS buffers the logs in the VM memory to increase its resiliency to transient network issues between the SIEM and NSS. If the connection drops, the NSS replays logs from the buffer, according to the Duplicate Logs setting.
2. **Nanolog to SIEM**: If the connectivity between the Zscaler cloud and NSS is interrupted, the NSS misses logs that arrived at the Nanolog cluster during the interruption, and they are not delivered to the SIEM. When the connection is restored, the NSS one-hour recovery allows the Nanolog to replay logs up to one hour back. To enable the NSS one-hour recovery for your organization, contact Zscaler Support.

Additionally, if you have [Advanced Sandbox](https://help.zscaler.com/zia/about-sandbox), you can open a [Sandbox Detail Report](https://help.zscaler.com/zia/viewing-sandbox-reports-data) based on the MD5 parameter that you retrieve from your logs in the SIEM.

### About NSS Deployment Guides

The following guides detail the requirements and steps to deploy NSS via the appropriate platform:

- [NSS Deployment Guide for Amazon Web Services](https://help.zscaler.com/zia/nss-deployment-guide-aws)
- [NSS Deployment Guide for Google Cloud Platform](https://help.zscaler.com/zia/nss-deployment-guide-google-cloud-platform)
- [NSS Deployment Guide for Hyper-V](https://help.zscaler.com/zia/nss-deployment-guide-hyper-v)
- [NSS Deployment Guide for Microsoft Azure](https://help.zscaler.com/zia/nss-deployment-guide-microsoft-azure)
- [NSS Deployment Guide for Nutanix](https://help.zscaler.com/zia/nss-deployment-guide-nutanix)
- [NSS Deployment Guide for VMware vSphere](https://help.zscaler.com/zia/nss-deployment-guide-vsphere)

The architecture remains the same regardless of the deployment method selected.

### About SIEM Integration for NSS

You can integrate NSS with any SIEM system. For a list of SIEMs verified for compatibility, see [Integrating VM-Based NSS with SIEMs](https://help.zscaler.com/zia/integrating-vm-based-nss-siems).

You can optionally subscribe to Cloud NSS, enabling direct cloud-to-cloud log streaming for all [Internet & SaaS (ZIA) log types](https://help.zscaler.com/zia/adding-cloud-nss-feeds) into a compatible cloud-based SIEM without any on-premises connectors. Zscaler offers Cloud NSS for Web and Cloud NSS for Firewall subscriptions.

Instead of deploying, managing, and monitoring NSS VMs, you can configure an HTTPS API feed to push logs from the Zscaler cloud into an HTTPS API-based log collector on your SIEM. As a result, you can focus on meaningful log analysis activities (e.g., detection, hunting, investigation, alerting), rather than the administration of logging infrastructure.

[Image: Diagram of Cloud NSS, which enables direct cloud-to-cloud log streaming without any on-premises connectors]

Cloud NSS supports a customizable HTTPS outbound connector, allowing interoperability with most private and public cloud-based SIEMs that support a stateless log ingestion API. Zscaler can `POST` batches of logs if the SIEM exposes a publicly routable HTTPS log collection API (e.g., Splunk HTTP Event Collector). HTTPS is the more reliable and preferred approach for log delivery over the internet.

If the connection between the Nanolog cluster and the SIEM is interrupted, logs are not delivered to the SIEM. When the connection is restored, the Cloud NSS one-hour recovery, provided by a separate Zscaler capability, allows the Nanolog to replay logs up to one hour back.

You can create one Cloud NSS feed per Internet & SaaS log type per Cloud NSS instance. When configuring a Cloud NSS feed, you can customize the feed format; Zscaler recommends using JSON. To learn more, see [About Cloud NSS Feeds](https://help.zscaler.com/zia/about-cloud-nss-feeds).

After deployment, you have access to continuous monitoring and alerting with Zscaler CloudOps.

To learn more about the geo-availability and qualifications for Cloud NSS, contact Zscaler Support.

### About SIEM Integration for Cloud NSS

You can integrate Cloud NSS with any SIEM system that exposes a publicly routable HTTPS log collection API. To see a list of SIEMs verified for compatibility, see [Integrating Cloud NSS with Cloud-Based SIEMs](https://help.zscaler.com/zia/integrating-cloud-nss-cloud-based-siems).

The following table summarizes the benefits, limitations, and requirements of the offerings:

|  | **Benefits** | **Limitations** | **Requirements** |
| --- | --- | --- | --- |
| VM-based NSS | Operates with minimal administration after deployment.; Automatically polls the Zscaler service for updates and installs them.; Supports a customizable feed format.; Supports a separate alert feed for monitoring purposes.; Buffers logs in the VM memory for increased resiliency.; Supports TCP and HTTP(S) connection, allowing interoperability with most SIEMs. | Supports up to 16 [NSS feeds](https://help.zscaler.com/zia/adding-tcp-nss-feeds) per NSS server. To ensure optimal performance, [Web](https://help.zscaler.com/zia/adding-nss-feeds-web-logs) and [Firewall](https://help.zscaler.com/zia/adding-nss-feeds-firewall-logs) log types are each limited to 8 feeds per server and the HTTP logs are restricted to 2 feeds within the total. | Requires a virtual appliance for deployment. To learn more, see [Deploying NSS Virtual Appliances](https://help.zscaler.com/zia/deploying-nss-virtual-appliances). |
| Cloud NSS | Operates without an additional VM within your network.; Supports a customizable HTTPS outbound connector, allowing interoperability with most SIEMs.; Supports a customizable feed format (JSON recommended).; Includes CloudOps 24/7 monitoring and alerting. | Supports one Cloud NSS feed per [Internet & SaaS log type](https://help.zscaler.com/zia/adding-cloud-nss-feeds) per Cloud NSS instance. | Requires a separate concurrent subscription. To learn more, contact Zscaler Support. |

The NSS Collector collects traffic logs from third-party syslog feeds, processes the log data, and securely pushes the logs to the Zscaler cloud over HTTPS. The NSS Collector requires a subscription to the NSS VM or Cloud NSS. The NSS Collector must be deployed on VMware within your organization’s network perimeter. The deployment involves installing the NSS Collector server using the [packaged software](https://help.zscaler.com/zia/adding-nss-collector-servers) (VM image) obtained from the Zscaler Admin Console and configuring the client certificate issued by Zscaler for the NSS Collector server.

The following diagram shows the NSS Collector’s deployment and workflow used in the third-party log integration with Zscaler:

[Image: A diagram of log collection from third-party security devices using NSS Collector]

When the NSS Collector service is started, it listens on a fixed port configured on your firewall to forward the logs. The firewall must also be configured to use a syslog feed format for forwarding logs to the NSS Collector’s IP address and predesignated port. The NSS Collector can collect the syslog feeds from one or many firewall devices in the CEF format over a TCP connection. Upon receiving the logs, the NSS Collector performs the following actions to process the log data:

- Resolves user information based on integration with IdP. Unmanaged Zscaler users are categorized as Unidentified Users.
- Resolves the URL information to facilitate cloud application discovery and analysis by Zscaler.
- Securely transmits processed log data to the Zscaler cloud over HTTPS.

The third-party device logs are processed by Zscaler and retained for 6 months. This data is integrated with Zscaler and is made available for cloud application discovery and analytics through the SaaS Security Report.

The NSS Collector maintains a one-hour buffer to ensure no data loss due to communication issues with the Zscaler cloud or during maintenance procedures. If the connection between the NSS Collector and the Zscaler cloud is disrupted, the NSS Collector buffers the third-party firewall or web proxy logs and sends them when the connection is re-established. To learn about the amount of memory required to buffer the logs, see the [prerequisites in NSS Collector Deployment Guide for VMware vSphere](https://help.zscaler.com/zia/nss-collector-deployment-guide-vmware-vsphere#step1-prerequisites). The buffer size increases proportionally to the amount of RAM allocated to the NSS Collector.

- An organization can have up to 4 NSS Collector servers.
- The NSS Collector does not support historical load from the source. Records older than one hour are dropped from the stream.

The NSS Collector restricts the log events streaming to the Zscaler cloud to 10K events per second. Events that exceed the rate limit are dropped.

### About NSS Collector Deployment Guides

To learn more about the requirements and steps to deploy the NSS Collector via the VMware vSphere platform, see [NSS Collector Deployment Guide for VMware vSphere](https://help.zscaler.com/zia/nss-collector-deployment-guide-vmware-vsphere).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-outbound-email-policy-enforcement","lastmod":"2026-11-12T08:47Z","nid":"1492686"} -->
## Understanding Outbound Email Policy Enforcement

- Source: https://help.zscaler.com/zia/understanding-outbound-email-policy-enforcement
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Outbound Email Data Loss Prevention > Understanding Outbound Email Policy Enforcement
- Last modified: 2026-11-12T08:47Z
- Summary: Information on how the Zscaler service uses rules to inspect and enforce policies on sensitive data contained in outbound email traffic.

Zscaler Outbound Email Data Loss Prevention (DLP) lets you monitor and act on sensitive data in outbound email sent to external domains. You can use Zscaler custom and predefined DLP engines to detect sensitive data and to specify DLP actions (i.e., Allow, Block, and Custom Header Insertion) when an email triggers an outbound email policy rule. If you don't use Zscaler DLP engines, the service functions instead as a filter, only flagging content based on specific criteria.

At a high level, the Zscaler Outbound Email Policy monitors activity and enforces policy in the following ways:

- Secure email gateways (SEG), Gmail, and Microsoft Exchange use Simple Mail Transfer Protocol (SMTP) to send mail to and receive mail from the Zscaler smart host.
- The Zscaler service evaulates all outbound email policy rules on a per-recipient basis. If multiple rules match for a recipient, the Zscaler service applies the rule with most restrictive action.
- If multiple rules with the same restrictive action match for a recipient, then the Zscaler service matches the rule with most restrictive action and the highest rule order.
- Before executing the matching rule, however, the Zscaler service checks whether the matching rule contains any exception rules. When evaluating exception rules, the Zscaler service uses rule order and stops evaluating rules at the first match. A matching exception rule takes the place of the parent rule.
- When content triggers outbound email policy rules, the Zscaler service adds headers to those emails and sends them back to the email server for enforcement. Depending on how outbound email policy rules are configured, the headers instruct the email server to take a default action (i.e., allow or block content), or an action mapped to a custom header configured on the server.

As a result, the Zscaler service enforces your outbound email policy at a granular level, meaning that an email with sensitive information sent to multiple users isn't necessarily be blocked outright. Instead, the Zscaler service can allow one user to receive the same email that's blocked for another user.

The Zscaler Data Security Add-in for Outlook provides users with real-time feedback on policy violations before they send messages to external domains. To learn more, see [Configuring the Zscaler Data Security Add-in for Outlook](https://help.zscaler.com/zia/configuring-zscaler-data-security-add-outlook).

To learn more about configuring your outbound email policy, see [Step-by-Step Configuration Guide for Zscaler Outbound Email DLP](https://help.zscaler.com/zia/step-step-configuration-guide-zscaler-outbound-email-dlp).

## Outbound Email Policy Enforcement Examples

Knowing how the Zscaler service applies your policies in different scenarios helps you understand why certain policy rules do or do not trigger based on sensitive content. It also ensures that your organization's data is secured as expected. The following examples provide an overview of how outbound email policy works as part of basic use cases.

- Example with Basic Rules
- Example with Recipient Profiles
- Example with Exception Rules

Consider the following policy enforcement example that uses Zscaler DLP engines and consists of the following rules:

| **Rule ID** | **Rule Order** | Description | Content Locations | User/Group | Action | Severity |
| --- | --- | --- | --- | --- | --- | --- |
| R1 | 1 | Allow emails from Finance Department that contain HIPAA info | Email Attachments, Email Body, Email Subject | Finance | Allow | Low |
| R2 | 2 | Add custom header to emails sent from HR Department that contain PII information | Email Attachments, Email Body, Email Subject | HR | Custom Header Insertion | Medium |
| R3 | 3 | Block all emails that contain GLBA information | Email Attachments, Email Body, Email Subject | Any | Block | High |

### Rules Scenario 1

A member of the Finance department emails an attachment that includes HIPAA and GLBA data. The Zscaler service determines the following:

- R1 and R3 match. R1 has a higher rule order, but R3 has the most restrictive action.
- The Zscaler service executes R3, with an action of Block and a severity of High.
- R1 is logged as having matched.

### Rules Scenario 2

A member of the HR department emails an attachment that includes HIPAA and PII data. The Zscaler service determines the following:

- R2 is matched.
- The Zscaler service executes R2, with an action of Custom Header Insertion with a severity of Medium.
- No other rules are logged as having matched.

Now, consider the following policy enforcement example that adds recipient profiles, which give you granular control over your outbound email policy (i.e., a single email that contains sensitive data can be allowed for one recipient and blocked for another). To learn more, see [About Email Profiles](https://help.zscaler.com/zia/about-email-profiles).

| **Rule ID** | **Rule Order** | Description | Content Locations | Email Recipient Profile | User/Group | Action | Severity |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | 1 | Allow emails that contain HIPAA information sent to benefits.admin@safemarch.com | Email Attachments, Email Body, Email Subject | Recipient profile includes benefits.admin@safemarch.com | Any | Allow | Low |
| R2 | 2 | Add custom header to emails that contain PII information | Email Attachments, Email Body, Email Subject | None | Any | Custom Header Insertion | Medium |
| R3 | 3 | Block all emails that contain GLBA information | Email Attachments, Email Body, Email Subject | Recipient profile includes sysadmin@safemarch.com | Any | Block | High |

### Recipient Profiles Scenario

An employee emails an attachment that includes HIPAA and GLBA data to two recipients: sysadmin@safemarch.com and benefits.admin@safemarch.com. The Zscaler service determines the following:

- R1 matches for benefits.admin@safemarch.com, and R3 matches for sysadmin@safemarch.com. R2 is not matched.
- The Zscaler service executes R1 with an action of Allow for the email sent to benefits.admin@safemarch.com.
- The Zscaler service executes R3 with an action of Block for the email sent to sysadmin@safemarch.com.
- R1 and R3 are both logged as having matched.

Now, consider the following exception rules to exclude specific users that must perform tasks as part of a necessary workflow that would otherwise violate outbound email policy:

| **Rule ID** | **Rule Order** | Description | Content Locations | User/Group | Action | Severity |
| --- | --- | --- | --- | --- | --- | --- |
| R1 | 1 | Allow emails from the Finance Department that contain HIPAA information | Email Attachments, Email Body, Email Subject | Finance | Allow | Low |
| R2 | 2 | Add custom header to emails sent from Finance Department that contain PII information | Email Attachments, Email Body, Email Subject | HR | Custom Header Insertion | Medium |
| R2.1 | 2.1 | Exclude Director of HR (Jeff Doyle) | Email Attachments | jeffrey.doyle@safemarch.com | Allow | Info |
| R3 | 3 | Block all emails that contain GLBA information | Email Attachments, Email Body, Email Subject | Any | Block | High |
| R3.1 | 3.1 | Exclude Executive Director of Finance (Megan Williams) | Email Attachments, Email Body, Email Subject | megan.williams@safemarch.com | Allow | Info |
| R3.2 | 3.2 | Exclude Executive Committee | Email Attachments, Email Body, Email Subject | Executive Committee | Custom Header Insertion | Medium |

### Exception Rules Scenario 1

The Director of HR (Jeff Doyle) emails an attachment that includes PII data. The Zscaler service determines the following:

- R2 is matchced, with an action of Custom Header Insertion. However, R2 has an exception rule (R2.1) that's also matched.
- The Zscaler service executes R2.1, with an action of Allow and a severity of Info.
- R2 and R2.1 are logged as having matched.

### Exception Rules Scenario 2

The Executive Director of Finance (Megan Williams) sends an email that contains GLBA information in the body text. The Zscaler service determines the following:

- R3 matches but has two exception rules. The Zscaler service determines that R3.1 matches and stops evaluating exception rules (even though R3.2 also matches, as Megan Williams is a member of the Executive Committee group).
- The Zscaler service executes R3.1, with an action of Allow and a severity of Info.
- R3 and R3.1 are logged as having matched.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-pac-file","lastmod":"2026-10-28T11:37Z","nid":"1399376"} -->
## Understanding PAC Files

- Source: https://help.zscaler.com/zia/understanding-pac-file
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > PAC Files > Understanding PAC Files
- Last modified: 2026-10-28T11:37Z
- Summary: Information on proxy auto-configuration (PAC) files and how it forwards internet traffic to the Zscaler service.

A proxy auto-configuration (PAC) file is a text file that instructs a browser to forward traffic to a proxy server instead of directly to the destination server. It contains JavaScript that specifies the proxy server and, optionally, additional parameters that specify when and under what circumstances a browser forwards traffic to the proxy server. For example, a PAC file can specify on what days of the week or what hours of the day traffic is sent to a proxy, or for which domains and URLs traffic is not sent to a proxy.

All major browsers support PAC files. Browsers simply require the address of the PAC file so they can fetch the file from the specified address and execute the JavaScript in the file. PAC files can be hosted on a workstation, on an internal web server, or on a server outside the corporate network. The Zscaler service hosts a default PAC file that uses geolocation technology to forward traffic to the nearest Public Service Edge for Internet & SaaS. You can also upload custom PAC files to the Zscaler service.

In the following diagram, the URL of the Zscaler default PAC file is configured on the user's browser. When the user opens the browser:

1. The browser sends a request for the default PAC file.
2. The Zscaler service uses geolocation technology to find the Public Service Edges that are closest to the user.
3. The service inserts the Public Service Edge IP addresses in the PAC file that is returned to the browser.
4. The browser follows the instructions in the PAC file and forwards its web traffic to the primary Public Service Edge.

[Image: Network diagram of the Zscaler PAC file process]

Because it is the browser itself that is configured to retrieve the PAC file and forward traffic accordingly, traffic is forwarded to the Zscaler service, regardless of the user's network.

Zscaler recommends that organizations use a combination of tunneling, PAC files, [Surrogate IP](https://help.zscaler.com/zia/understanding-surrogate-ip), and [Zscaler Client Connector](https://help.zscaler.com/zscaler-client-connector/what-is-zscaler-client-connector) to forward traffic to the Zscaler service. If your organization has a static public IP address on its egress port and uses an internal router, switch, or firewall that supports GRE, Zscaler recommends configuring a [GRE tunnel](https://help.zscaler.com/zia/configuring-gre-tunnels) to forward all outbound traffic from your location to the Zscaler service. If your gateway device does not support GRE or uses a dynamic IP address, you can deploy an [IPSec VPN tunnel](https://help.zscaler.com/zia/configuring-ipsec-vpn-tunnel) instead.

IPSec tunnels have additional processing overhead on your equipment, compared to GRE tunnels. Zscaler also recommends that organizations deploy mechanisms such as IP SLA to monitor tunnel health and enable fast failover. In addition to the GRE or IPSec VPN tunnel, Zscaler recommends that you install a PAC file for each user to ensure coverage outside the corporate network.

To learn more about how to use PAC files to forward traffic to the Zscaler service, see [Using Default PAC Files to Forward Traffic to Internet & SaaS](https://help.zscaler.com/zia/using-default-pac-files-forward-traffic-internet-saas) and [Using Custom PAC Files to Forward Traffic to Internet & SaaS](https://help.zscaler.com/zia/using-custom-pac-file-forward-traffic-internet-saas).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-partner-integrations","lastmod":"2026-12-02T14:10Z","nid":"1400581"} -->
## Understanding Partner Integrations

- Source: https://help.zscaler.com/zia/understanding-partner-integrations
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Partner Integrations > Understanding Partner Integrations
- Last modified: 2026-12-02T14:10Z
- Summary: Information on the available partner integrations with the Zscaler service.

You can integrate the Zscaler service with the following partners and services from the Zscaler Admin Console:

- Microsoft Cloud App Security (MCAS)
- Software-Defined Wide Area Networking (SD-WAN)
- Microsoft Azure Virtual WAN (VWAN)
- CrowdStrike
- Microsoft Defender for Endpoint
- Votiro CDR for Zero Trust Browser (formerly Isolation)

## Microsoft Cloud App Security (MCAS)

[Integrate with MCAS](https://help.zscaler.com/zia/integrating-microsoft-cloud-app-security) (Internet Access > Resources > Microsoft Defender SaaS App *or* Data Security > Inline CASB > Microsoft Defender SaaS App) to allow the Zscaler service to discover and sync cloud apps.

Integrating with MCAS allows you to utilize the Zscaler service's policy management functionality (i.e., URL Filtering, Custom category, and Cloud App Control) for blocking non-sanctioned applications. Your policies within the Zscaler service include the list of applications to be blocked as provided by MCAS. The list consists of the following applications:

- Applications known to the Zscaler service that have app IDs and can be added as Cloud App Control policies without the need to specify the explicit URLs to block.
- Applications not known to the Zscaler service and provided as a list of URLs. The service initially treats these URLs as unsanctioned cloud apps to denylist them using a custom category with a block policy rule applied to it.

To learn more about Zscaler and MCAS, see the [Zscaler and Microsoft Defender for Cloud Apps Deployment Guide](https://help.zscaler.com/zscaler-technology-partners/zscaler-and-microsoft-defender-cloud-apps-deployment-guide).

To learn more about Zscaler's SaaS Security technology partners, see the [SaaS Security partners site](https://www.zscaler.com/partners/technology/cloud-access-security-broker) or contact Zscaler Business Development.

## Software Defined-Wide Area Networking (SD-WAN)

[Integrate SD-WAN partner API access](https://help.zscaler.com/zia/configuring-sdwan-integration) (Internet Access > Partner Integrations > SDWAN) for your organization's locations and VPN credential information.

An SD-WAN partner key enables partner access to the following resources within the [cloud service API](https://help.zscaler.com/zia/about-api#SDWAN):

- [Locations](https://help.zscaler.com/zia/location-management): Allows an SD-WAN partner to export all attributes of a Zscaler service-defined location as a request. Partners can also make resource requests to add, update, and delete locations instead of manually adding them or importing them via CSV file to the Zscaler Admin Console.
- [VPN Credentials](https://help.zscaler.com/zia/traffic-forwarding-0#/vpnCredentials-get): Allows an SD-WAN partner to configure IPSec tunnel parameters including pre-shared keys, FQDNs, and their associated location names as a request.

Zscaler works with multiple SD-WAN partners, and [provides a separate deployment guide for each partner](https://help.zscaler.com/zscaler-technology-partners/zscaler-and-sd-wan-technology-partner-deployment-guides).

To learn more, see the [SD-WAN partner site](https://www.zscaler.com/partners/technology/sd-wan) or contact Zscaler Business Development.

## Microsoft Azure Virtual WAN (VWAN)

[Integrate with Azure VWAN](https://help.zscaler.com/zia/integrating-microsoft-azure-virtual-wan) (Internet Access > Partner Integrations > Azure Virtual WAN) to forward traffic to the Zscaler service.

Azure VWAN is a networking service that provides optimized and automated branch connectivity to, and through, Azure. Azure regions serve as hubs that you can connect your branches to. To learn more, refer to the [Microsoft documentation](https://docs.microsoft.com/en-us/azure/virtual-wan/virtual-wan-about).

Zscaler's integration leverages Microsoft's Azure VWAN APIs to discover and configure Azure hubs. The integration provides a one-click configuration to create outbound IPSec tunnels from Azure hubs to Zscaler service locations. This allows you to secure internet-bound traffic from virtual networks (VNets) and branch offices without needing to set up any security appliances or use virtualized alternatives on Azure internet-as-a-service platforms.

## CrowdStrike

[Integrate with CrowdStrike](https://help.zscaler.com/zia/integrating-crowdstrike) (Cyberthreat Protection > Partner Integrations > CrowdStrike) to enable immediate visibility, response, and containment to zero-day, [Sandbox](https://help.zscaler.com/zia/about-sandbox)-detected malware with the CrowdStrike endpoint protection platform.

Zscaler's integration leverages CrowdStrike APIs to identify traces of Sandbox-detected malware on CrowdStrike endpoint devices. This integration not only complements the Zscaler [patient 0 alerting and reporting](https://help.zscaler.com/zia/configuring-patient-0-alert) but provides network visibility for malware that spreads east-west or via a medium that doesn't traverse the Zscaler service (e.g., USB flash drives). Identified file traces include whether the malware execution was detected or prevented by the CrowdStrike Falcon agent. The integration calls the CrowdStrike Falcon API and provides a one-click action to quarantine or contain any endpoints that might be impacted by malware. You can also go to the CrowdStrike portal to further investigate an endpoint device.

To learn more about the Zscaler and CrowdStrike integration, see the [Zscaler and CrowdStrike Deployment Guide](https://help.zscaler.com/zscaler-technology-partners/zscaler-and-crowdstrike-deployment-guide).

## Microsoft Defender for Endpoint

[Integrate with Microsoft Defender for Endpoint](https://help.zscaler.com/zia/integrating-microsoft-defender-endpoint) (Cyberthreat Protection > Partner Integrations > Microsoft Defender for Endpoint) to enable immediate visibility, response, and containment to zero-day, [Sandbox](https://help.zscaler.com/zia/about-sandbox)-detected malware with the Microsoft Defender for Endpoint security platform.

Zscaler's integration leverages Microsoft Defender for Endpoint APIs to provide immediate visibility and containment for advanced persistent threats detected in the Zscaler Sandbox. Through the API integration between Zscaler and Microsoft Defender for Endpoint, malware detected by the Sandbox is correlated with Microsoft Defender for Endpoint data to identify all endpoints with this file present. Malware can spread laterally across endpoints via malware propagation vectors such as USB or Bluetooth file transfer.

The integration presents Zscaler's patient 0 alerting and reporting alongside a list of identified Microsoft Defender for Endpoint devices, enabling you to quickly assess the impact to the endpoint environment and take action. The Zscaler service shares the Sandbox data with Microsoft Defender for Endpoint so you can generate an alert and trigger an automated investigation. These investigations can expand their scope based on devices that the malicious file has spread to. You can then instruct Microsoft Defender for Endpoint to stop all ongoing process executions associated with the malicious file and quarantine it across all endpoint devices. The Zscaler service creates an indicator of compromise (IOC) in Microsoft Defender for Endpoint to prevent future executions of the file.

To learn more about the Zscaler and Microsoft Defender integration, see the [Zscaler and Microsoft Defender Deployment Guide](https://help.zscaler.com/zscaler-technology-partners/zscaler-and-microsoft-defender-deployment-guide).

## Votiro

[Integrate with Votiro CDR](https://help.zscaler.com/zero-trust-browser/understanding-votiro-integration-zero-trust-browser) (Zero Trust Browser > Chrome Enterprise Browser > Votiro) to further sanitize files accessed through Zero Trust Browser.

Zero Trust Browser provides the necessary security coverage for organizations accessing internet content. As part of the security coverage provided, files downloaded from the internet are subjected to inline scanning to ensure that any malicious content is blocked. However, users who are consumers of Zero Trust Browser also use CDR services such as [Votiro](https://votiro.com/resource-center/?fwp_resource_categories=guides). Votiro allows any file downloaded or uploaded to or from internet destinations to be sanitized by the CDR services. These CDR services consume the original file being transacted, and return a file in the same format as the original file, but sanitized. This ensures that either the active content is stripped out, or active content itself is replaced with a sanitized model, ensuring the file itself cannot be used for malicious purposes.

To learn more about the Zscaler and Votiro integration, see the [Zscaler and Votiro Deployment Guide](https://help.zscaler.com/zscaler-technology-partners/zscaler-and-votiro-deployment-guide).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-policy-enforcement","lastmod":"2026-09-16T21:06Z","nid":"1399856"} -->
## Understanding Policy Enforcement

- Source: https://help.zscaler.com/zia/understanding-policy-enforcement
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Understanding Policy Enforcement
- Last modified: 2026-09-16T21:06Z
- Summary: Information on how the Zscaler service uses Public Service Edges to inspect and enforce policies on inbound and outbound traffic.

Zscaler uses full-featured inline proxies called [Public Service Edges](https://help.zscaler.com/zia/about-public-service-edges-internet-saas) for Internet & SaaS (ZIA), which feature Single Scan Multi-Action (SSMA) technology, to inspect and enforce policies on traffic leaving and coming into your organization. SSMA technology handles the traffic inspection. The policy enforcement takes place in the Public Service Edge's web and Firewall modules.

SSMA allows inspection engines to scan all content in a single pass. Packets are placed in shared memory in highly optimized custom servers that can be accessed by all CPUs on a Public Service Edge at the same time. By having dedicated CPUs for each function, all engines can inspect the same packets at the same time. This approach is starkly different from the chained model of physical or virtual appliances, whereby each security service independently processes packets, adding incremental latency at each hop. Due to SSMA technology, the Zscaler service applies policies based on a variety of security engines with minimal latency. After the SSMA inspection process is complete, the Public Service Edge executes policies with specific precedence.

Each Public Service Edge has two main modules for applying policies: a web module and a Firewall module. The following section shows how traffic flows through the modules:

- **Outbound web traffic**: When the Public Service Edge receives outbound web traffic from your organization to the internet, it sends the traffic to its Firewall module for policy evaluation. If the traffic violates a Firewall policy, it blocks the transaction. If the traffic does not violate any Firewall policies, it sends the traffic to the web module for policy evaluation. In the web module, if the traffic violates a Web policy, it blocks the transaction. If the traffic does not violate any Web policies, it allows the traffic to the internet.
- **Outbound non-web traffic**: When the Public Service Edge receives outbound non-web traffic going to ports other than 80/443 (or other HTTP or HTTPS ports), it sends the traffic directly to the Firewall module for policy evaluation. If the traffic violates a Firewall policy, it blocks the transaction. If the traffic does not violate any Firewall policies, it allows the traffic to the internet.
- **Inbound web traffic**: When the Public Service Edge receives inbound web traffic (HTTP or HTTPS traffic for ports 80/443) from the internet in response to HTTP GET or POST requests, it sends the traffic to its web module for policy evaluation. If the traffic violates a Web policy, it blocks the transaction. If the traffic does not violate any Web policies, it allows the traffic into your organization.

When the web traffic violates a Firewall policy, both the Firewall and the Web Insights Logs indicate that the traffic is blocked. However, if the traffic passes the Firewall policy but violates a Web policy, the Firewall Insights Logs indicate that the traffic is allowed, whereas the Web Insights Logs indicate it as blocked.

## Policy Enforcement for Web Traffic

All web traffic is first evaluated in the Firewall module and only if it passes the Firewall module (i.e., if it didn't violate any Firewall policies), it's forwarded to the web module where the traffic is evaluated against the Web policies.

- Policy Enforcement in the Firewall Module
- Policy Enforcement in the Web Module
- Summary of Policy Evaluation and Logging

The following conditions must be true for the policy enforcement for web traffic in the Firewall module. If these conditions are met, the Firewall module enforces policies on web traffic:

- The traffic is outbound, going from the user to the web.
- The organization has enabled a Firewall policy for the location.

If your organization's Web policy allows a transaction but has a conflicting Firewall policy that blocks it, the service applies the Firewall policy. For example, if the web [Cloud App Control](https://help.zscaler.com/zia/about-cloud-app-control) policy allows the application Box.com, but the Firewall policy blocks it, the service blocks the transaction.

For remote users using explicit forwarding traffic, Zscaler evaluates both the inner and outer tuples. To learn more, see [Firewall HTTP Tunnel Connectivity](https://help.zscaler.com/zia/firewall-http-tunnel-connectivity).

If the user's HTTP or HTTPS transaction is not blocked by the Firewall module, the Public Service Edge sends the traffic to the web module for policy enforcement.

When the Public Service Edge receives web traffic (HTTP or HTTPS traffic on port 80/443), the web module first inspects the traffic and applies your organization's Web policies. The web module has a specific order in which it applies policies for different types of web traffic. As it inspects the traffic, when the service finds a policy violation, it immediately blocks the transaction and does not apply any of the pending Web policies.

The Public Service Edge applies policies to your traffic depending upon the type of web traffic received, if the traffic is encrypted, and whether you have SSL/TLS Inspection enabled or not.

To learn more about the order of policy enforcement by the type of web traffic, see the following sections:

- HTTP Traffic Policies and Order of Enforcement
- SSL/TLS Traffic Policies and Order of Enforcement

The following table summarizes how the protocol and the request methods are evaluated and recorded in the logs based on different connection types:

| **Traffic type** | **Protocol used for policy evaluation and web logging** | **Request method used for policy evaluation** | **Request method used for web logging** |
| --- | --- | --- | --- |
| CONNECT to Public Service Edge | HTTP-PROXY | CONNECT | CONNECT |
| CONNECT to third-party proxy | HTTP | CONNECT | CONNECT |
| Binary after CONNECT | TUNNEL | Any | NA |
| SSL/TLS Client Hello | SSL/TLS | GET, POST, etc. | GET, POST, etc. |
| HTTP after SSL/TLS | HTTPS | Any | NA |
| Binary after SSL/TLS | TUNNEL-SSL/TLS | Any | NA |

The following is some important information about policy evaluation and logging:

- A CONNECT request destined to a Public Service Edge is evaluated and recorded using a special protocol category called [HTTP-PROXY](https://help.zscaler.com/zia/configuring-url-filtering-policy#protocols). This special protocol is used to differentiate the request destined to Zscaler from an HTTP CONNECT request that is destined to a third-party proxy. This allows you to define granular policies to selectively allow or block only those CONNECT requests that are destined for third-party proxies.
- When an SSL/TLS connection is inspected, the Public Service Edge evaluates the policy on the SNI, but does not record an aggregate web log for the full session.

## Policy Enforcement for Non-Web Traffic

If the Public Service Edge receives outbound, non-web traffic going to ports other than 80/443, and the organization has Firewall policy enabled on the user's location, the Public Service Edge inspects the traffic and applies the policy using only the Firewall module. If the organization has not enabled Firewall policy for the location, the Public Service Edge neither scans nor applies any policy to the traffic.

### Policy Enforcement Examples

Knowing how the Zscaler service applies your policies in different scenarios helps you understand why certain policies do or do not trigger your users' traffic. It also ensures that your organization's traffic is secured as expected. The following are some policy enforcement scenario examples:

- Example 1
- Example 2

Consider an organization that does the following:

- Under the Firewall policy, the organization allows the cloud application Box.net.
- Under the Web policy, the organization blocks the same application.

When a user from the organization opens a browser and requests the application Box.net, the user is blocked. Even though the Firewall module which first performs inspection allows the traffic, the web module still inspects and enforces Web policy on that traffic.

Consider an organization that does the following:

- Under the File Type Control policy, the organization blocks PDFs from being sent out of its corporate network.
- Under the DLP policy, the organization blocks documents containing US Social Security numbers and specifies that the Zscaler service send notifications to auditors when it detects users attempting to do so.

If a user in this organization attempts to send a PDF that contains credit card numbers, the service blocks the transaction, but it does so because of the File Type Control policy, rather than the DLP policy. The DLP policy itself is never triggered, and the service does not send a notification alerting the auditor that a user has attempted to send Social Security numbers out of the organization.

The policies enforced depend on whether the transaction is an HTTP GET request, HTTP POST request, or an HTTP GET or POST response. In each case, when the web module determines that a transaction violates a specific policy, the Public Service Edge immediately blocks that transaction and does not continue enforcing the policies that follow. The Public Service Edge also does not send the traffic to the Firewall module for policy evaluation. However, your Firewall logs show that the user's web transaction is blocked.

- HTTP GET Request
- HTTP POST Request
- HTTP GET or POST Response

The following diagram summarizes the order of policy enforcement for different HTTP traffic types: 
[Image: Diagram showing the policy order]

This is a user request to retrieve a resource from the web (e.g., a web page). The Public Service Edge scans the GET request and applies policies in the following order:

1. **Custom Malicious URLs (Advanced Threat Protection)**:The Public Service Edge checks if the requested URL has malicious content using our extensive URL database that is updated daily with feeds from various partners (i.e., The Public Service Edge checks if the URL exists on the organization's custom [Advanced Threat Protection](https://help.zscaler.com/zia/about-advanced-threat-protection) denylist).
2. **Cloud App Control**:The Public Service Edge checks if the requested application violates the [Cloud App Control](https://help.zscaler.com/zia/about-cloud-app-control) policy configured by your organization. By default, if a user requests a cloud app that you explicitly allow with the Cloud App Control policy, the service only applies the Cloud App Control policy and not the URL Filtering policy. The service then proceeds to evaluate Browser Control. For example, if you have a Cloud App Control policy rule that allows viewing Facebook, but a URL Filtering policy rule that blocks www.facebook.com, a user is still allowed to view Facebook. This is because, by default, the service does not apply the URL Filtering policy if a Cloud App Control policy rule allows the transaction. However, this behavior changes if you enable **Allow** **Cascading to URL Filtering** in [Advanced Settings](https://help.zscaler.com/zia/about-advanced-settings). If you do, the service applies the URL Filtering policy even if it applies a Cloud App Control policy rule allowing the transaction. Therefore, in the preceding example, with cascading enabled, the service applies the URL Filtering policy and blocks the user from Facebook. However, if the example changed so that you had a Cloud Control Policy rule that blocked Facebook, while URL Filtering allowed it, Facebook would be blocked even if **Allow Cascading to URL Filtering** is enabled. If a user requests a cloud app for which you have not configured a Cloud App Control policy rule (for example, the user requests eBay.com, and you don't have a Cloud App Control rule for eBay.com), the service still evaluates and applies the URL filtering policy.
3. **URL Filtering**:The Public Service Edge checks if the requested URL belongs to [URL categories](https://help.zscaler.com/zia/about-url-categories) or [custom URL categories](https://help.zscaler.com/zia/adding-custom-url-categories) blocked by your organization's [URL Filtering](https://help.zscaler.com/zia/about-url-filtering) policy. If the user's requested URL is for a cloud app that is explicitly allowed by a Cloud App Control rule, the service skips this policy and moves to the next one. The only exception is if your organization has enabled **Cascading to URL Filtering** in Advanced Settings. When enforcing URL Filtering policy rules containing a wildcard, the Public Service Edge always looks for a specific match first. For example, let's consider that you have configured Custom Category 1 containing the wildcard entry `.example.com`, Custom Category 2 containing `abc.example.com`, and a URL Filtering policy rule that states, "for Location X, block everything in Custom Category 1". In this case, if a user tries to access `abc.example.com` from Location X, they aren't blocked because that exact domain name is in Custom Category 2, which is not blocked.
4. **Security Exceptions**: If exceptions are configured for your organization, the Public Service Edge checks if the requested URL is included in your organization's [allowlist](https://help.zscaler.com/zia/adding-urls-allowlist). The URLs are configured in the Security Exceptions tab of the [Malware Protection](https://help.zscaler.com/zia/about-malware-protection) or [Advanced Threat Protection](https://help.zscaler.com/zia/about-advanced-threat-protection) policies. If the URL is included under Security Exceptions, the Public Service Edge skips over the Malware Protection, Advanced Threat Protection, and [Sandbox](https://help.zscaler.com/zia/about-sandbox) policies listed.
5. **Browser Control**:The Public Service Edge checks if a user's browser, or the plug-ins and applications within a user's browser, violates your organization's [Browser Control](https://help.zscaler.com/zia/about-browser-control) policy.
6. **Country-Based Blocking (Advanced Threat Protection)**:The Public Service Edge checks if the request is being sent to a server in a country you've blocked as a suspicious destination under your Advanced Threat Protection policy. If the user's requested URL falls under Security Exceptions, the service skips this policy and moves to the next one.
7. **IPS Signature Detection (Advanced Threat Protection)**:The Public Service Edge checks the request using signature-based detection and provides protection against botnets, XSS, phishing, malicious active content, and other advanced threats. If the user's requested URL falls under Security Exceptions, the service skips this policy and moves to the next one.
8. **Suspicious Content Protection (Advanced Threat Protection)**: The Public Service Edge calculates the [Suspicious Content Protection](https://help.zscaler.com/zia/about-advanced-threats-protection) (Page RiskTM) value and blocks the page if the value exceeds the value set in the Advanced Threat Protection policy. If the user's requested URL falls under Security Exceptions, the service skips this policy and moves to the next one.
9. **P2P Control (Advanced Threat Protection)**:The Public Service Edge checks if the requested application is a prohibited P2P file sharing, anonymizer, or VoIP application. This check falls under the Advanced Threat Protection policy.
10. **Bandwidth Control**:The Public Service Edge checks if the request is allowed full or reduced bandwidth based on your organization's [Bandwidth Control](https://help.zscaler.com/zia/about-bandwidth-control) policy and the current bandwidth usage at the user's location.

This is a user request to submit or post data to the web (for example, emails sent through webmail or posts on social networking sites).The Public Service Edge scans the POST request and applies policies in the following order:

1. **Custom Malicious URLs**: The Public Service Edge checks if the requested URL exists on the organization's custom [Advanced Threat Protection](https://help.zscaler.com/zia/about-advanced-threat-protection) denylist.
2. **Cloud App Control**:The Public Service Edge checks if the requested application violates the [Cloud App Control](https://help.zscaler.com/zia/about-cloud-app-control) policy configured by your organization.
3. **URL Filtering**:The Public Service Edge checks if the requested URL belongs to URL categories or [custom URL categories](https://help.zscaler.com/zia/adding-custom-url-categories) blocked by your organization's [URL Filtering](https://help.zscaler.com/zia/about-url-filtering) policy.
4. **Security Exceptions**: If exceptions are configured for your organization, the Public Service Edge checks if the requested URL is included in your organization's [allowlist](https://help.zscaler.com/zia/adding-urls-allowlist). These are configured in the Security Exceptions tab of the [Malware Protection](https://help.zscaler.com/zia/about-malware-protection) or [Advanced Threat Protection](https://help.zscaler.com/zia/about-advanced-threat-protection) policies. If the URL is included under Security Exceptions, the Public Service Edge skips over the Malware Protection, Advanced Threat Protection, and [Sandbox](https://help.zscaler.com/zia/about-sandbox) policies listed.
5. **Browser Control**:The Public Service Edge checks if a user's browser, or the plug-ins and applications within a user's browser, violates your organization's [Browser Control](https://help.zscaler.com/zia/about-browser-control) policy.
6. **Country-Based Blocking (Advanced Threat Protection)**:The Public Service Edge checks if the request is being sent to a server in a country you've blocked as a suspicious destination under your Advanced Threat Protection policy. If the user's requested URL falls under Security Exceptions, the service skips this policy and moves to the next one.
7. **Malicious URL Block (Advanced Threat Protection)**: The Public Service Edge checks if the requested URL is known to have malicious content using an extensive URL database that is updated daily with feeds from various partners. This check falls under the Advanced Threat Protection policies. If the user's requested URL falls under Security Exceptions, the service skips this policy and moves to the next one.
8. **IPS Signature Detection (Advanced Threat Protection):**The Public Service Edge checks the request using signature-based detection and provides protection against botnets, XSS, phishing, malicious active content, and other advanced threats. If the user's requested URL falls under Security Exceptions, the service skips this policy and moves to the next one**.**The Public Service Edge checks the request using signature-based detection and provides protection against botnets, XSS, phishing, malicious active content, and other advanced threats.
9. **Suspicious Content Protection (Advanced Threat Protection)**: ThePublic Service Edge calculates the [Suspicious Content Protection](https://help.zscaler.com/zia/about-advanced-threats-protection) (Page RiskTM) value and blocks the page if the value exceeds the value you set in the Advanced Threat Protection policy. If the user's requested URL falls under Security Exceptions, the service skips this policy and moves to the next one.
10. **Malware Protection**: The Public Service Edge checks files in the request against anti-virus and anti-spyware signatures. The service has dedicated threads for processing files that are larger than 10 MB to ensure that the evaluation of large files does not cause a bottleneck and delay the evaluation of smaller files. This check falls under the [Malware Protection policy](https://help.zscaler.com/zia/about-malware-protection). If the user's requested URL falls under Security Exceptions, the service skips this policy and moves to the next one.
11. **File Type Control**:The Public Service Edge checks if the POST request violates your [File Type Control](https://help.zscaler.com/zia/about-file-type-control)policy.
12. **Data Loss Prevention**:The Public Service Edge checks if the POST request includes content that violates your organization's [DLP policy](https://help.zscaler.com/zia/about-data-loss-prevention).
13. **P2P Controls**:The Public Service Edge checks if the requested application is a prohibited P2P file sharing, anonymizer, or VoIP application. This check falls under the Advanced Threat Protection policy.
14. **Bandwidth Control**:The Public Service Edge checks if the request is allowed full or reduced bandwidth based on your organization's [Bandwidth Control](https://help.zscaler.com/zia/about-bandwidth-control) policy and the current bandwidth usage at the user's location.

This is data sent from the destination host back to the user in response to an HTTP GET or POST request. The Public Service Edge scans the response and applies policies in the following order:

1. **Security Exceptions**:If exceptions are configured for your organization, the Public Service Edge checks if the responding URL is included in your organization's [allowlist](https://help.zscaler.com/zia/adding-urls-allowlist). These are configured in the Security Exceptions tab of the [Malware Protection](https://help.zscaler.com/zia/about-malware-protection) or [Advanced Threat Protection](https://help.zscaler.com/zia/about-advanced-threat-protection) policies. If the URL is included under Security Exceptions, the Public Service Edge skips over the Malware Protection, Advanced Threat Protection, and [Sandbox](https://help.zscaler.com/zia/about-sandbox) policies listed.
2. **IPS Signature Detection (Advanced Threat Protection):**The Public Service Edge checks the response using signature-based detection and provides protection against botnets, XSS, phishing, malicious active content, and other advanced threats. If the user's requested URL falls under Security Exceptions, the service skips this policy and moves to the next one.The Public Service Edge checks the request using signature-based detection and provides protection against botnets, XSS, phishing, malicious active content, and other advanced threats.
3. **Suspicious Content Protection**: The Public Service Edge calculates the [Suspicious Content Protection](https://help.zscaler.com/zia/about-advanced-threats-protection) (Page RiskTM) value and blocks the page if the value exceeds the value you set in the Advanced Threat Protection policy. This entire check falls under the Advanced Threat Protection policy. If the user's requested URL falls under Security Exceptions, the service skips this policy and moves to the next one.
4. **Sandbox (check for known malicious files)**:The Public Service Edge checks if the response contains any malicious files that are previously identified by the Sandbox engine. If the responding URL falls under Security Exceptions, the service skips this policy and moves to the next one.
5. **Malware Protection**:The Public Service Edge checks the files in the response against anti-virus and anti-spyware signatures. The service has dedicated threads for processing files that are larger than 10 MB to ensure that the evaluation of large files does not cause a bottleneck and delay the evaluation of smaller files. This check falls under the [Malware Protection](https://help.zscaler.com/zia/about-malware-protection) policy. If the user's requested URL falls under Security Exceptions, the service skips this policy and moves to the next one.
6. **File Type Control**:The Public Service Edge checks if any files in the response violate your [File Type Control](https://help.zscaler.com/zia/about-file-type-control) policy.
7. **Sandbox (check for unknown files)**:If a file in the response has not been previously identified as a malicious file by the Sandbox engine, the service conducts an analysis of the file to detect any malicious behavior. If the responding URL falls under Security Exceptions, the service skips this policy and moves to the next one.
8. **AI/ML-based Content Categorization**:The Public Service Edge checks the responding URL for any content that could place the website into one of the following categories using AI/ML tools:

| URL Categories | URL Super Categories |
| --- | --- |
| Alcohol/Tobacco | Society and Lifestyle |
| Anonymizer | Illegal or Questionable |
| Art/Culture | Society and Lifestyle |
| Blogs | Internet Communication |
| Classifieds | Business and Economy |
| Continuing Education/College | Education |
| Dining/Restaurant | Society and Lifestyle |
| FileHost | Information Technology |
| Finance | Business and Economy |
| Gambling | Gambling |
| Government | Government and Politics |
| Health | Health |
| Job/Employment Search | Job/Employment Search |
| K-12 | Education |
| Online and Other Games | Games |
| Online Auctions | Shopping and Auctions |
| Online Shopping | Shopping and Auctions |
| Other Adult Material | Adult Material |
| Other Drugs | Drugs |
| Other Religion | Religion |
| Radio Stations | Entertainment/Recreation |
| Real Estate | Shopping and Auctions |
| Social Networking | Society and Lifestyle |
| Special Interests/Social Organizations | Special Interests/Social Organizations |
| Sports | Sports |
| Travel | Travel |
| Vehicles | Vehicles |
| Weapons/Bombs | Weapons/Bombs |
| Webmail | Internet Communication |

If the Public Service Edge determines that the website belongs in one of these categories, it checks your URL filtering policy to see if the response must be allowed or blocked. If the responding URL does not belong to any of those four super categories, the Public Service Edge categorizes the page as belonging to the Miscellaneous super category and allows or blocks based on your policy. AI/ML-based Content Categorization must be enabled in the [Advanced URL Policy Settings](https://help.zscaler.com/zia/configuring-advanced-url-policy-settings#Dynamic).

1. **Bandwidth Control**:The Public Service Edge checks if the request is allowed full or reduced bandwidth based on your organization's [Bandwidth Control](https://help.zscaler.com/zia/about-bandwidth-control) policy and the current bandwidth usage at the user's location.

When the Public Service Edge receives SSL/TLS traffic, the evaluation and execution of the policies that are enforced follows a workflow depending on the traffic forwarding method, SSL/TLS Inspection scenarios (enabled, disabled, disable and show end user notification), and URL or cloud application policy evaluation on the CONNECT request and SNI.

The following diagram shows the SSL/TLS policy evaluation workflow:

[Image: Diagram showing the SSL/TLS policy evaluation workflow]

1. In the explicit proxy mode, the URL filtering and cloud application policies are evaluated against the first CONNECT request.
2. The SSL/TLS Inspection policy is evaluated against the CONNECT request.
  - When SSL/TLS Inspection is disabled
  - When SSL/TLS Inspection is enabled
3. The policies are evaluated on the incoming SSL/TLS connection based on the SNI. This is the first step of policy evaluation for the traffic in transparent proxy mode.
  - When SSL/TLS Inspection is disabled
  - When SSL/TLS Inspection is enabled

### Important Notes on Policy Evaluation Workflow​​​

- If SSL/TLS Inspection is disabled, but [Show EUN for Blocked Traffic](https://help.zscaler.com/zia/configuring-ssl-inspection-policy#show-eun-block) is enabled, then the Public Service Edge performs SSL/TLS Inspection on the first HTTPS transaction to respond with an end user notification (EUN). In the SSL/TLS Policy Evaluation Workflow diagram, this case is considered under the scenario where SSL/TLS Inspection is enabled.
- When the destination domain is known to contain an advanced threat, the connection terminates immediately without showing an EUN even if SSL/TLS Inspection is enabled (or even if SSL/TLS Inspection is disabled with [Show EUN for Blocked Traffic](https://help.zscaler.com/zia/configuring-ssl-inspection-policy#show-eun-block) enabled). If the block happens on the CONNECT host header, the service responds with a 403 error. If the block happens on the SNI, the service resets the connection.
- You must enable [Surrogate IP](https://help.zscaler.com/zia/what-surrogate-ip) or use Zscaler Client Connector for the Public Service Edge to have the user context during the CONNECT request or the Client Hello SNI. If there is no user context and if authentication is enabled for the location, then the Public Service Edge skips the policy evaluation to avoid an incorrect decision. However, when the user context is missing, but the [policy for unauthenticated traffic](https://help.zscaler.com/zia/configuring-policies-for-unauthenticated-traffic) is enabled, then the Public Service Edge evaluates the policy on the CONNECT request and Client Hello SNI.
- During a CONNECT request or an incoming SSL/TLS connection (SNI), only the destination domain is available and not the full URL. So, the Public Service Edge applies only the following set of policies, which are based only on the requested domain and not the full URL or HTTP header. These policies are only a subset of the [policies enforced on the HTTP traffic](https://help.zscaler.com/zia/about-policy-enforcement#http):
  - **Known Malicious URLs (Advanced Threat Protection)**: The Public Service Edge checks if the requested URL is known to have malicious content, using an extensive URL database. This check falls under the Advanced Threat Protection policies.
  - **Cloud App Control**: The Public Service Edge checks if the request violates the [Cloud App Control](https://help.zscaler.com/zia/about-cloud-app-control) policy configured by your organization.
  - **URL Filtering**: The Public Service Edge checks if the requested URL belongs to [URL categories](https://help.zscaler.com/zia/about-url-categories) or custom URL categories blocked by your organization's [URL Filtering](https://help.zscaler.com/zia/about-url-filtering) policy.
  - **Bandwidth Control**: The Public Service Edge checks how much bandwidth to allocate the request based on your organization's [Bandwidth Control](https://help.zscaler.com/zia/about-bandwidth-control) policy and the current bandwidth usage at the user's location.

- If the host header is included in the list of URLs, URL categories, or hosts or applications that are [exempted from SSL/TLS Inspection and other policies](https://help.zscaler.com/zia/about-ssl-inspection#configure-ssl-inspection-policy), then the Public Service Edge neither inspects nor enforces policy on the traffic. Instead, it sends the traffic directly to the internet.
- If the request hits the block rule, then the Public Service Edge closes the connection and returns a 403 error.
- If the request is allowed, then the Public Service Edge continues for another round of policy evaluation against the SNI.

- The Public Service Edge continues with another round of policy evaluation on the SNI irrespective of whether the request hits the allow or block rule.

- If the requested SNI is included in the list of URLs, URL categories, or hosts or applications that are exempted from SSL/TLS Inspection and other policies, then the Public Service Edge neither inspects nor enforces policy on the traffic and sends the traffic to the internet.
- If the traffic hits the block rule, then the Public Service Edge resets the connection.
- If the connection is allowed, then the Public Service Edge sends the traffic to the internet without inspecting the traffic further.

- If the traffic hits the block rule, then the Public Service Edge continues with decrypting the first HTTP transaction to show EUN. Rarely, the policy action might change after decrypting the first HTTP transaction due to additional information discovery after decrypting the first transaction (such as user identity).
- If the traffic is allowed, then the Public Service Edge decrypts the further HTTP transactions and enforces the policies on them.

[Image: Diagram showing the policy order image]

By default, if a user requests a cloud app that you explicitly allow with Cloud App Control, the service only applies the Cloud App Control policy and it skips the URL Filtering Policy.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-post-quantum-cryptography-visibility-report","lastmod":"2026-12-09T09:13Z","nid":"1532146"} -->
## Understanding the Post-Quantum Cryptography Visibility Report

- Source: https://help.zscaler.com/zia/understanding-post-quantum-cryptography-visibility-report
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Dashboard & Analytics > Reports > Understanding the Post-Quantum Cryptography Visibility Report
- Last modified: 2026-12-09T09:13Z
- Summary: Information on Post-Quantum Cryptography and key features and benefits of PQC logging in the Zscaler Admin Console.

Quantum computers pose a significant future threat to current cryptographic systems used in TLS, SSH, and IPSec, enabling adversaries to store encrypted data today and decrypt it later. This is driving a global push for Post-Quantum Cryptography (PQC). PQC is a new class of cryptographic algorithms designed to protect data and communications against potential attacks from advanced, large-scale quantum computers. Organizations require visibility into traffic flows to determine PQC compliance and readiness.

To mitigate threats from quantum computing, the National Institute of Standards and Technology (NIST) has approved and standardized the following key PQC algorithms:

- Module Lattice-Based Key Encapsulation Mechanism (ML-KEM) for key exchange
- Module Lattice-Based Digital Signature Algorithm (ML-DSA)/Stateless Hash-based Digital Signature Standard (SLH-DSA) for digital signatures

A TLS handshake involves both key exchange for symmetric encryption to establish a shared secret and authentication for identity verification between the client and server. The cryptographic algorithms used in TLS handshakes are no longer considered secure in the post-quantum era. PQC addresses this by offering new key exchange and certificate signature algorithms designed to resist quantum attacks. This information is crucial for IT departments to make informed decisions regarding software and hardware upgrades and to prepare for future PQC mandates, thereby ensuring business continuity and maintaining a competitive edge.

TLS version 1.3 can be extended to offer support for various key exchange methods, including Elliptic Curve Cryptography (ECC), PQC, and Hybrid PQC.

PQC key exchange is already supported in major browsers such as Chromium-based, Firefox, and Safari, and services.

## Key Features of PQC Logging in Zscaler

As organizations prepare for the transition to PQC, it is critical to have logging and visibility into PQC-related security events. PQC logging Internet & SaaS (ZIA) ensures security teams can monitor and analyze PQC-related traffic and threats. The following are the key features of PQC logging:

- **Comprehensive Logging**: Logs the TLS server's chosen cryptographic parameters (key exchange and signature algorithms) and client proposals (supported groups and signature algorithms) for both SSL-intercepted and bypassed traffic as the following:
  - Client Digital Signature Proposal
  - Client Key Exchange Proposal
  - Client-Side Key Exchange Algorithm
  - Server-Side Key Exchange Algorithm
  - Client-Side Digital Signature Algorithm
  - Server-Side Digital Signature Algorithm
- **Algorithm Classification**: Client key exchange and signature algorithm offers are classified as PQC, Non-PQC, Hybrid (PQC combined with classical algorithms like ECC), or Unknown to both Zscaler-inspected and bypass traffic to provide visibility into your organization's PQC readiness.

To learn more, see [Web Insights Logs: Filters](https://help.zscaler.com/zia/web-insights-logs-filters), [Web Insights Logs: Columns](https://help.zscaler.com/zia/web-insights-logs-columns), and [Web Data Types and Filters](https://help.zscaler.com/zia/web-data-types-and-filters).

## Key Benefits

The Post-Quantum Cryptography Visibility Report provides the following benefits and enables customers to:

- Capture logs and generate reports for all sessions that are negotiated using PQC, Classical, and Hybrid algorithms, and facilitates real-time and historical search capabilities through the Zscaler Admin Console.
- Gain clear visibility into the cryptographic algorithms used within their TLS traffic, specifically highlighting PQC usage with visibility into their networks' PQC readiness.
- Analyze PQC adoption trends within enterprises by offering insights into traffic patterns, comparing PQC and classical encryption methods.

To learn more about how to view and analyze the Post-Quantum Visibility Report, see [Viewing the Post-Quantum Cryptography Visibility Report](https://help.zscaler.com/zia/viewing-post-quantum-cryptography-visibility-report).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-predefined-dlp-dictionaries","lastmod":"2026-12-13T06:06Z","nid":"1447026"} -->
## Understanding Predefined DLP Dictionaries

- Source: https://help.zscaler.com/zia/understanding-predefined-dlp-dictionaries
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Data Loss Prevention > DLP Dictionaries & Engines > Understanding Predefined DLP Dictionaries
- Last modified: 2026-12-13T06:06Z
- Summary: Information about the predefined Data Loss Prevention (DLP) dictionaries in the Zscaler Admin Console.

Zscaler provides the following Data Loss Prevention (DLP) dictionaries. Dictionaries marked with an asterisk (*) are *not*supported for Endpoint Data Loss Prevention (DLP). To learn more, see [About Endpoint DLP](https://help.zscaler.com/zia/about-endpoint-dlp). To learn more about configuring predefined DLP dictionaries, see [Editing Predefined DLP Dictionaries](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries).

- Aadhaar Card Number (India)
- ABA Bank Routing Numbers
- Addresses (Japan)
- Adult Content
- Argentina National Identity Document (DNI)
- Argentina Uniform Bank Code: Detect Leakage of CBU
- Australia Passport Number
- Bulgaria Uniform Civil Number
- Cambodian National ID: Detect Leakage of KIdC
- Citizen Service Numbers (Netherlands)
- CNPJ Number (Brazil)
- Corporate Finance Document
- Corporate Legal Document
- Corporate Number (Japan)
- Court Document
- Credentials and Secrets
- Credit Cards
- Credit Card Image
- Czech Republic Personal Identification Number
- Diseases Information
- Driver’s License (United States)
- Drugs Information
- Enhanced Driver's License (United States)
- Enhanced Credentials and Secrets
- Enhanced International Bank Account Number - Europe (IBAN)
- Enhanced Passport Number (Asia)
- Enhanced Passport Number (European Union)
- Financial Statements
- First Names (Japan)
- Fiscal Code (Italy)
- Full Names (Japan)
- Gambling
- HR Document
- ID Card
- Identity Card Number (China)
- Identity Card Number (Hong Kong)
- Identity Card Number (Malaysia)
- Identity Card Number (Thailand)
- Illegal Drugs
- Immigration Document
- Individual Taxpayer Registry ID (Brazil)
- Insurance Document
- International Bank Account Number (IBAN)
- Invoice Document
- Israel National Identification Number
- Kenya Passport Number
- KRA Tax Registration PIN (Kenya)
- Latvia Personal Identification Number
- Last Names (Japan)
- Legal Document
- Medical Document
- Medical Imaging
- Medical Information
- Medicare Numbers (Australia)
- Mexico Unique Population Registration Code
- Mexico Business Tax ID: Detect Leakage of BRFC
- Mexico Individual Tax ID: Detect Leakage of IRFC
- Mexico Social Security Number: Detect Leakage of NSS
- My Number (Japan)
- National Document ID (Uruguay)*
- Names (Canada)
- Names (Spain)
- Names (US)
- National Economic Registry Number (Poland)
- National Health Index Number (New Zealand)
- National Health Service Number (UK)
- National Identification Card Number (Taiwan)
- National Identification Number (Chile)*
- National Identification Number (France)
- National Identification Number (Kenya)
- National Identification Number (Poland)
- National Identification Number (Spain)
- National Identification Number (Turkey)
- National Insurance Number (UK)
- National Provider Identifier
- NDC Number (Package)
- NDC Number (Product)
- NRIC Numbers (Singapore)
- Passport Number (Asia)
- Passport Number (European Union)
- Permanent Account Number (India)
- Personal Identification Number (Croatia)
- Portugal Social Security Number (SSN)
- QR Code
- Real Estate Document
- Resident Registration Number (Korea)
- Romanian Personal Identification Number
- Salesforce.com Data
- Satellite Data
- Schematic Data
- Self-Harm & Cyberbullying
- Social Insurance Numbers (Canada)
- Social Security Number (Austria)
- Social Security Number (Spain)
- Social Security Number (Switzerland)
- Social Security Numbers (US)
- Source Code
- Standardized Bank Code (Mexico)
- Tax Document
- Tax File Numbers (Australia)
- Tax Identification Number (Austria)
- Tax Identification Number (Belgium)
- Tax Identification Number (Cyprus)
- Tax Identification Number (Denmark)
- Tax Identification Number (Finland)
- Tax Identification Number (France)
- Tax Identification Number (Germany)
- Tax Identification Number (Greece)
- Tax Identification Number (Hungary)
- Tax Identification Number (Indonesia)
- Tax Identification Number (Ireland)
- Tax Identification Number (Luxembourg)
- Tax Identification Number (New Zealand)
- Tax Identification Number (Peru)
- Tax Identification Number (Poland)
- Tax Identification Number (Portugal)
- Tax Identification Number (Spain)
- Tax Identification Number (Sweden)
- Tax Identification Number (US)
- Technical Document
- Telephone Number (Asia)
- Transportation and Motor Department Document
- Treatments Information
- Unique Identification Code (Peru)*
- Unique Master Citizen Number
- United Kingdom Tax Identification Number
- VAT Number (Austria)
- VAT Number (Belgium)
- VAT Number (France)
- VAT Number (Germany)
- VAT Number (Ireland)
- VAT Number (Luxembourg)
- VAT Number (Netherlands)
- Venezuela Personal Identification Number
- Weapons

This dictionary detects the Turkish National Identification Number.

The popular format for the national ID is an 11-digit numeric string with no spaces or separators. For example, 27491583638.

This dictionary uses the *Mod 10* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if: The national identification number is in a popular format.; The national identification number can be validated by Mod 10 checksum. | The number formats that can trigger the dictionary are: 53816492750; 27491583638; 81537264950The number formats that do not trigger the dictionary are: 00000000000; 12345678901; 11111111111 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Turkish national identification number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *Türkiye Cumhuriyeti Kimlik Numarası and T.C. Kimlik No.* | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: Türkiye Cumhuriyeti Kimlik Numarası 53816492750The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: Turkey PII Türkiye Cumhuriyeti Kimlik Numarası 12345678901 found in the document |

This dictionary detects Permanent Account Numbers (PAN) from India.

The popular format for a PAN is a 10-digit number that has no delimiters.

An example of a popular format is AAAPL1234C.

This dictionary does not use a checksum.

The following table lists the confidence score threshold criteria for this dictionary. To learn more, see [Configuring the Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if the PAN has 10-digit alphanumeric characters that satisfy the criteria in the description (e.g., AAAPL1234C), and the PAN is in a popular format. | The number formats that can trigger the dictionary are: CVKPR4095M; KADFG5827GThe number formats that do not trigger the dictionary are: NNZDA6728H; HAKD1628K |
| **High** | The dictionary counts an instance as a violation if the requirements of Medium Confidence are met and the PAN is accompanied by any of the dictionary's default or custom High Confidence phrases. For example, *PAN*, *PAN#*, *Permanent Account Number*. | The number formats that can trigger the dictionary are: PAN CVKPR4095M; PAN# KADFG5827GThe number formats that do not trigger the dictionary are: CVKPR4095M; PAN NNZDA6728H |

This dictionary detects United Kingdom (UK) Tax Identification Numbers. It has two popular formats:

- **UK Unique Taxpayer Reference (UTR)**: The UTR-style is a 10-digit number (0-9) written as one continuous number or grouped in pairs. For example, 12 34 56 78 90.
- **UK National Insurance Number (NINO)**: The NINO-style is a 9-digit number written as 2 letters + 6 digits + 1 letter. For example. AB 12 34 56 C.

The UTR-style and NINO-style use specific procedures for checksum validation.

- **Checksum (UTR)**: Multiply the last 9 digits by fixed weights: 6, 7, 8, 9, 10, 5, 4, 3, and 2, respectively, and then add the results. Divide the total by 11, and use the remainder to pick the first digit from this list: 2, 1, 9, 8, 7, 6, 5, 4, 3, 2, 1.
- **Checksum (NINO)**: There is no mathematical checksum for this format. The validity is checked by the alphanumeric combinations, i.e., the first 2 digits are alphabets, the middle 6 digits are numbers grouped in pairs, and the final suffix alphabet is limited to A, B, C, or D.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if: The number is in one of the popular formats.; The checksum can be validated. | The number formats that can trigger the dictionary are: AB385271C; 5916283047The number formats that do not trigger the dictionary are: DA123456A; AO123456A; GB123456A; 5748949890 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The UK tax identification number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *tax number, tax file, tax identification number, tax no#, tax registration number, taxid#, taxidno#, taxidnumber#, taxno#, taxnumber#, taxnumber, tin#*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: tax identification number AB385271CThe number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: taxidnumber# GB123456A found in the document; tax identification number 2955839661 found in the document; tax identification number 1111111111 found in the document |

This dictionary detects the Israel Personal Identification Number (PIN), also known as *Mispar Zehut*. The popular format is a unique 9 or 10-digit number with a hyphen as the delimiter. For example, 12345678-9.

There are two popular formats:

- Plain format: NNNNNNNNN (9 digits with checksum as the 9th digit)
- Hyphenated format: NNNNNNNN-C (8 digits + hyphen + checksum digit).

The checksum for the Israel PIN uses the Israeli check-digit rule, which is a left-to-right Luhn variant.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if: The Israel PIN is in popular format and the pattern matches against regex \b(\d{9}\|\d{8}[-]\d)\b; The checksum can be validated. | The number formats that can trigger the dictionary are: 330470469; 255345340; 54370042-1The number formats that do not trigger the dictionary are: abc_255345340_xyz; 54370042---1; 54370042 1 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Israel PIN is accompanied by any of the dictionary’s default or custom high confidence phrases. For example:Mispar Zehut; idnumber#; identitynumber#; identity number; israeliidentitynumber; תעודת זהות | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: Mispar Zehut 255345340; idnumber# 255345340; תעודת זהות 255345340The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: 54370042-1 |

This dictionary detects Aadhaar Unique Identification (UID) numbers from India.

The popular format for an Aadhaar UID number is a 12-digit number, separated at the 4th and 8th digits by a delimiter. The delimiter can be a period, hyphen, or space.

The following are examples of popular formats:

- NNNNNNNNNNNN
- NNNN-NNNN-NNNN

This dictionary uses the *Verhoeff*checksum.

The Predefined dictionary only counts unique Aadhaar card UID numbers; multiple instances of the number are blocked.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the Aadhaar UID number matches a valid range. The Aadhaar UID number can contain: A period, hyphen, or space as delimiters. Multiple periods, hyphens, and spaces are allowed.; An alphabetical boundary. | The number formats that can trigger the dictionary are: Q2161 6729 3627O; 8384-2795-9970A number format like 2@075-8515-612d5 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The Aadhaar UID number is in a popular format.The Aadhaar UID number can contain a non-alphanumeric boundary. It cannot be bound by alphabetical characters. The Aadhaar UID number must use the same delimiters for the full number. | The number formats that can trigger the dictionary are: @216167293627@; 8384-2795-9970The number formats that do not trigger the dictionary are: 2075-8515/6125; F838427959970B |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Aadhaar UID number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *Aadhaar Card*, *UID*, or *UIDAI number.* | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: @216167293627@; 8384-2795-9970The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 2075-8515/6125; F838427959970B |

This dictionary detects ABA routing transit numbers from the United States.

The popular format for an ABA routing transit number is a 9-digit number that has no delimiters.

An example of a popular format is NNNNNNNNN.

This dictionary uses repeating weights {3, 7, 1} to compute checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the ABA routing transit number matches a valid range. The ABA routing transit number can contain a period, hyphen, or space as delimiters. Multiple periods, hyphens, and spaces are allowed. | The number formats that can trigger the dictionary are: 021---302---567; 053 9021 97; QQ036001808//; 011...600...033The number formats that do not trigger the dictionary are: 50dd86d97067; aa8543210bb74 |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The ABA routing transit number is in a popular format.The ABA routing transit number can not contain a period, hyphen, or space as delimiters. No delimiters are allowed. | The number formats that can trigger the dictionary are: 053902197; 036001808; 011600033The number formats that do not trigger the dictionary are: 021---302---567; 50dd86d97067; aa8543210bb74 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The ABA routing transit number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *aba routing number,* *aba number*, *american bank association routing number*, *bank routing number*, or *routing transit number*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 021302567; 053902197; 036001808; 011600033The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 50dd86d97067; aa8543210bb74 |

This dictionary is disabled by default. To access this feature, contact your Zscaler Account team.

This dictionary detects content related to addresses from Japan.

This dictionary does not use a checksum.

The following are examples of acceptable formats for Japanese Addresses:

- 〒064-0807 北海道札幌市中央区南七条西２ー４ー４ (full address with hyphen as delimiter)
- 〒064-0807 北海道札幌市中央区南七条西２丁目４番４号 (full address with kanji)
- 札幌市中央区南七条西2の4の4 (postal code optional)
- 札幌市中央区南七条西2丁目4-4 (postal code is optional)
- 新宿区高田馬場1-7-2 (postal code and prefecture are optional)
- 新宿区高田馬場1丁目7の2 (postal code and prefecture are optional)

You can also specify an Action to configure how the dictionary evaluates matching names:

- **Count All**: The dictionary counts all matches of the name, including identical names, toward the match count.
- **Count Unique**: The dictionary counts each unique match of the name toward the match count only once, regardless of how many times the name appears.

This dictionary detects adult or mature content.

The popular format for adult or mature content is sexually explicit keywords, as well as foul language words.

This dictionary does not use a checksum.

You can modify the Confidence Score Threshold. Confidence scores inform the dictionary how high it must raise the bar, or threshold, for identifying violations and triggering them. To learn more, see [Configuring the Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

This dictionary detects Argentina's Clave Bancaria Uniforme (CBU).

This code is used to identify bank accounts for electronic transfers. It combines bank, branch, and account details into a single identifier.

This dictionary uses the *Modulo 10* checksum. This checksum is similar to the [Luhn checksum](https://docs.d24.com/cashouts/countries-validations/american-countries/argentina).

The popular format is 22-digits (no delimiter).

The CBU has the following structure:

- 3 digits: Banck Code
- 4 digits: Branch Code
- 1 digit: Check Digit (bank/branch)
- 13 digits: Account Number
- 1 digit: Check Digit (account)

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if: The CBU is in a popular format.; The CBU can be validated by Luhn checksum. | The number formats that can trigger the dictionary are: 12 345674 12345678901233; 12.345674.12345678901233; 12 -345674 .12345678901233A number format like 1234567412345678901234 does not trigger the dictionary. |
| **Medium** | This dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The CBU is in a popular format. | A number format like 1234567412345678901233 can trigger the dictionary. The number formats that do not trigger the dictionary are: 12 345674 12345678901233; 12.345674.12345678901233; 12 -345674 .12345678901233 |
| **High** | This dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The CBU is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *CBU*, *Clave Bancaria Uniforme*, *Bank Code*, *Argentina*, or *Account#*. | A number format like 1234567412345678901233 can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 12 345674 12345678901233; 12.345674.12345678901233; 12 -345674 .12345678901233 |

This dictionary detects passport numbers (AUPP) from Australia.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the AUPP number matches a valid range. | Number formats that trigger the dictionary: N1234567; NN123456; N 1234567The number formats that do not trigger the dictionary are: N12345 67; Q1234567 (invalid first letter); PG123456 (invalid letter combination) |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The AUPP number is in a popular format. | A number format like N1234567 or NN123456 triggers the dictionary. The number formats that do not trigger the dictionary are: N 1234567; N12345 67; PA123-456 (delimiter in wrong place) |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The AUPP number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *passport, passport number, passportno*,*passport num*,*immigration and citizenship*,*issuing authority*,*national identity card*,*passport details*,and *travel document.* | A number format like N1234567 or NN123456 triggers the dictionary. The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: N 1234567; N12345 67; PG 123456 |

This dictionary detects uniform civil numbers (EGN) from Bulgaria.

This dictionary uses the *Modulo 11* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the EGN number matches a valid range. | The number formats that can trigger the dictionary are: 752 316 9263; 7 -52/.316 926...- 3A number format like 7523169264 (invalid checksum) does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The EGN number is in a popular format. | A number format like 7523169263 triggers the dictionary. The number formats that do not trigger the dictionary are: 752 316 9263; 7 -52/.316 926...- 3 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The EGN number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *bucn*, *egn*, *vim*, *uniform civil number*, and *unified civil number*. | A number format like 7523169263 triggers the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases. The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 752 316 9263; 7 -52/.316 926...- 3 |

This dictionary detects Cambodia/Khmer Identification Code (KIdC).

This is a unique personal identification code that is a 9-digit number followed by a checksum letter.

Specific checksum calculation details are not public. However, the [National Strategic Plan of Identification 2017-2026](https://grd.sgs.gov.kh/home/wp-content/uploads/sites/2/2023/06/National-Strategic-Plan-of-Identification.pdf) indicates that *Mod 11* checksum is used.

The popular format is 10-digits (no delimiter) or 9-digits followed by a hyphen and check digit.

The following are examples of popular formats:

- 1234567890
- 123456789-0

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if: The Cambodia Identification Code (KIdC) is in a popular format.; The Cambodia Identification Code (KIdC) can be validated by Luhn checksum. | The number formats that can trigger the dictionary are: 42 845 678 96; 42.845.678..96; 42 -845 .678 9...-6A number format like 4284567891 does not trigger the dictionary. |
| **Medium** | This dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The Cambodia Identification Code (KIdC) is in a popular format. | The number formats that can trigger the dictionary are: 4284567896; 428456789-6The number formats that do not trigger the dictionary are: 42 845 678 96; 42.845.678..96; 42 -845 .678 9...-6 |
| **High** | This dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Cambodia Identification Code (KIdC) is accompanied by any of the dictionary’s default or custom High cConfidence phrases. For example, *KIdC*, *National Identification*, *Identification Code*, *Cambodia*, *Khmer*, or *ID#*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 4284567896; 428456789-6The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 42 845 678 96; 42.845.678..96; 42 -845 .678 9...-6 |

This dictionary detects citizen service numbers (BSN) from the Netherlands.

The popular format for a citizen service number is a 9-digit number that can be separated by a hyphen after 3 digits.

An example of a popular format is NNNNNNNNN.

This dictionary uses the *Mod 11 Check Digit*checksum. This checksum is similar to the Luhn checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the citizen service number matches a valid range. | The number formats that can trigger the dictionary are: 132...240774; 096195435; 25 8662700; 2444--52155; 041143401 |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The citizen service number is in a popular format. | The number formats that can trigger the dictionary are: 096195435; @244452155@; 041143401The number formats that do not trigger the dictionary are: 132...240774; 25 8662700 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The citizen service number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *Citizen service number*, *BSN*, *Burgersservicenumber*, *Sofinummer*, *Persoonsgebonden nummer*, *Persoonsnummer*, or *Personal Number*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 096195435; @244452155@; 041143401The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 132...240774; 25 8662700 |

This dictionary detects the 14-digit Brazilian National Registry of Legal Entities (CNPJ) number.

This dictionary uses the *Mod 11*checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the CNPJ number matches a valid range. | The number formats that can trigger the dictionary are: 44 455 566 0001 88; 44.455/5660001...88; 44 -455/ .566 0001...-88A number format like 44455566000185 does not trigger the dictionary (bad checksum). |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The CNPJ number is in a popular format. | A number format like 44.455.566/0001-88 triggers the dictionary. The number formats that do not trigger the dictionary are: 44455566000188; 44 455 566 0001 88; 44 -455/ .566 0001...-88; 44.455.566/0001 88 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The CNPJ number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *CNPJ*, *Cadastro Nacional da Pessoa Jurídica*, *National Registry of Legal Entities*, and *CNPJ#*. | A number format like 44.455.566/0001-88 triggers the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases. The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 44455566000188; 44 455 566 0001 88; 44 -455/ .566 0001...-88; 44.455.566/0001 88 |

This dictionary detects corporate finance documents, like earnings reports, Form 10-K, etc.

Zscaler supports only the following document types for corporate finance documents: RTF, PDF, MSG, DOC, DOCX, DOCM, DOTX, DOTM, XLS, XLSX, XLSM, XLTM, PPT, PPTX, PPSX, PPTM, POTM, POTX, and IWORK (pages, numbers, and keynote). To detect sensitive content, this dictionary requires at least 1 KB of extracted content from a supported corporate finance document file.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary detects corporate legal documents, like LLC operational agreements, Secretary of State forms, etc.

Zscaler supports only the following document types for corporate legal documents: RTF, PDF, MSG, DOC, DOCX, DOCM, DOTX, DOTM, XLS, XLSX, XLSM, XLTM, PPT, PPTX, PPSX, PPTM, POTM, POTX, and IWORK (pages, numbers, and keynote). To detect sensitive content, this dictionary requires at least 1 KB of extracted content from a supported corporate legal document file.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary detects Corporate Numbers from Japan.

You can modify the Confidence Score Threshold. Confidence scores inform the dictionary how high it must raise the bar, or threshold, for identifying violations and triggering them. To learn more, see [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence):

- **Low**: The dictionary counts an instance as a violation if it matches a valid range.
- **Medium**: The dictionary counts an instance as a violation if:
  - The requirements of Low Confidence are met.
  - The Corporate Number is in a popular format.
- **High**: The dictionary counts an instance as a violation if:
  - The requirements of Medium Confidence are met.
  - The Corporate Number is accompanied by any of the dictionary’s default or custom High Confidence phrases.

This dictionary detects court documents, like attorney forms, witness subpoenas, etc.

Zscaler supports only the following document types for court documents: RTF, PDF, MSG, DOC, DOCX, DOCM, DOTX, DOTM, XLS, XLSX, XLSM, XLTM, PPT, PPTX, PPSX, PPTM, POTM, POTX, and IWORK (pages, numbers, and keynote). To detect sensitive content, this dictionary requires at least 1 KB of extracted content from a supported court document file.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary allows you to select one or more credentials and secrets dictionaries (i.e., tokens, keys, and passwords) for the following:

- Amazon MWS Auth Token
- Git Token
- GitHub Token
- Google API Key
- Google OAuth Access Token
- Google OAuth ID
- JWT Token
- PayPal Braintree Access Token
- Picatic API Key
- Private Key
- SendGrid API Key
- Slack Access Token
- Slack Webhook
- Square Access Token
- Square OAuth Secret
- Stripe API Key

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Medium** | This dictionary counts an instance as a violation if any of the selected sensitive credentials and secrets are matched. |
| **High** | This dictionary counts an instance as a violation if any of the selected sensitive credentials and secrets are matched with a custom High Confidence phrase. If you set the Confidence Score Threshold to High, you must specify at least one custom High Confidence Phrase. |

This dictionary detects content related to credit card numbers.

When you add the Credit Cards dictionary to a DLP engine, you must configure the match count. To learn more, see [Configuring the Match Count](https://help.zscaler.com/zia/understanding-dlp-engines#match-count).

See image.

The popular format for a credit card number is a range from 12-19 numeric digits, separated after every 4 digits by a delimiter that is checked for similarity and is correctly spaced. The delimiter can be a slash, period, hyphen, or space.

The following are examples of popular formats:

- AMEX (15 digits)
  - NNNN<delimiter>NNNNNN<delimiter>NNNNN
- Diner's Club (14 digits)
  - NNNN<delimiter>NNNNNN<delimiter>NNNN
- Other Credit Cards (16 digits)
  - NNNN<delimiter>NNNN<delimiter>NNNN<delimiter>NNNN
  - NNNN NNNN NNNN NNNN

This dictionary uses the *Luhn*checksum.

To use this dictionary to detect credit card numbers, the following guidelines apply:

These guidelines might not apply to certain use cases. You can adjust your dictionary configurations according to your DLP needs.

- To catch a small exfiltration of numbers in documents:
  - Set a **Confidence Score Threshold** of **High** for the dictionary.
  - When adding a dictionary to an engine, set a low value for the dictionary's match count.
- To catch a large exfiltration of numbers in spreadsheets or other file types:
  - Set a **Confidence Score Threshold** of **Medium** for the dictionary.
  - When adding a dictionary to an engine, set a high value for the dictionary’s match count.
- In general, configuring a dictionary with a **Low Confidence Score Threshold** and a low match count value results in too many false positives. Zscaler recommends setting a **Confidence Score Threshold** of **High** when its match count value is low.
- Rich Text Format (RTF) files contain formatting code that can mimic credit card and social security numbers, affecting when a DLP rule is triggered. Plain text files do not contain this formatting code, therefore the DLP rule triggers as expected. So that the DLP policy triggers if confidential numbers are leaked in RTF files, do one of the following steps:
  - Set any value greater than **1** for the dictionary’s match count in the engine.
  - Set a **Confidence Score Threshold** value of **High**.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if: The credit card number matches the length of at least one provider.; The credit card number can be validated by Luhn checksum.The credit card number can contain a period, hyphen, or space as delimiters. Multiple periods, hyphens, and spaces are allowed. | The number formats that can trigger the dictionary are: 491-6710478214413; 491-67...104782 14413; 47 1697--47625799...21; 36839-32 9773518; 53721 653983--86508; 4716 7361 13842732 (Valid length and can be validated by Luhn checksum)The number formats that do not trigger the dictionary are: aa5269946762375011aa; 4716 7361 1384 2731 (Cannot be validated by the Luhn checksum) |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The credit card number is in a popular format.; The credit card number, the length, and starting range of the number match that of the credit card providers.The credit card number must use the same delimiters for the full number. Plus, the delimiters must be equally spaced. | The number formats that can trigger the dictionary are: 4716-9747-6257-9921; 5372165398386508; 4716 7361 1384 2732The number formats that do not trigger the dictionary are: 4916:7104-7821 4413; 49167-104-7821-4413; a3683:9329:773-518a |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The credit card number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *Amex*, *MasterCard*, *Visa*, *CVV Code*, *CCV Number*, *select card type*, *Discover*, *Diners Club*, *jcb*, *pay with checking account*, *pay check money order*, *credit card number*, *card holder name*, or *expiration date*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 4716-9747-6257-9921; 5269:9467:6237:5011; 5372165398386508; 4716 7361 1384 2732A number like a3683:9329:773-518a does not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases. |

If a violation is enough to trigger a DLP policy and you have configured a [DLP email notification](https://help.zscaler.com/zia/about-dlp-notification-templates), your auditors receive an email. If you have also included the ${DLPTRIGGERS} macro, the email includes what content triggered the violation.

See image.

[Image: The Match Count for the Credit Cards DLP Dictionary]

[Image: DLP email notification]

This dictionary detects images of credit cards for file types such as JPEG and PNG. To detect sensitive content, this dictionary requires at least 1 KB to 8 MB from a supported file type.

This DLP identifier does not use a checksum because it classifies content based on image categories rather than numerical patterns.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the ML match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary uses phrase matching to detect content related to diseases information.

This dictionary does not use a checksum.

You can specify an Action to configure how the dictionary evaluates matching disease names:

- **Count All**: The dictionary counts all matches of the disease name, including identical disease names, toward the match count.
- **Count Unique**: The dictionary counts each unique match of the disease name toward the match count only once, regardless of how many times the disease name appears.

This dictionary allows you to select driver's license dictionaries for one or more of the 50 U.S. states plus the District of Columbia.

See image.

This legacy dictionary has been replaced, but not deprecated, by the Enhanced Driver's License (United States) predefined dictionary, which allows you to customize sub-dictionaries for each of the 50 U.S. states, plus the District of Columbia.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Medium** | This dictionary counts an instance as a violation if the selected driver's license is matched. |
| **High** | The requirements of Medium Confidence are met and the driver's license is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *Driver's License, Driver's License number, DL#, 2-letter state codes (e.g., CA for California or WA for Washington).* |

The **Proximity Length** field appears when the dictionary’s Confidence Score Threshold is High. The proximity length defines how close a High Confidence phrase must be to an instance of the pattern (that the dictionary detects) to count as a match. The phrase can be located in any direction from the pattern within the document. Enter a value from 0 to 10,000 bytes. A proximity length of 0 disables this option (i.e., the phrase can be any distance from the pattern).

[Image: The Selection Options for the United States Driver's License DLP Dictionary]

This dictionary uses phrase matching to detect content related to drug information. It does not use a checksum.

You can specify an Action to configure how the dictionary evaluates matching drug names:

- **Count All**: The dictionary counts all matches of the drug name, including identical drug names, toward the match count.
- **Count Unique**: The dictionary counts each unique match of the drug name toward the match count only once, regardless of how many times the drug name appears.

This dictionary allows you to select driver's license dictionaries for one or more of the 50 U.S. states, plus the District of Columbia. Additionally, you can set the Confidence Score Threshold, Proximity Length, and Custom High Confidence phrases for each state sub-dictionary.

See image.

The following table lists the Confidence Score Threshold criteria for this dictionary, using the Alabama and Alaska sub-dictionaries as an example. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | This dictionary counts an instance as a violation if the selected state's driver's license number is matched. | For an engine that uses the Alabama and Alaska sub-dictionaries with Medium Confidence Score: 1234567 triggers both sub-dictionaries; 12345678 triggers the Alabama sub-dictionary only |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The driver's license number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *Drivers License, Drivers License Number, DL#*,and *State*name(i.e., *Alabama, Alaska*, etc.)for the corresponding sub-dictionary*.* | For an engine that uses the Alabama and Alaska sub-dictionaries with High Confidence Score: 1234567 does not trigger either sub-dictionary; Driver's License 1234567 triggers both sub-dictionaries; Driver's License 12345678 triggers the Alabama sub-dictionary only; Alabama 1234567 triggers the Alabama sub-dictionary only; Alaska 1234567 triggers the Alaska sub-dictionary only |

[Image: The Selection Options for the Alabama Driver's License DLP Sub-dictionary]

This dictionary allows you to select one or more credentials and secrets dictionaries (e.g., tokens, keys, passwords) for the following:

- Amazon MWS Auth Token
- Git Token
- GitHub Token
- Google API Key
- Google OAuth Access Token
- Google OAuth ID
- JWT Token
- PayPal Braintree Access Token
- Picatic API Key
- Private Key
- SendGrid API Key
- Slack Access Token
- Slack Webhook
- Square Access Token
- Square OAuth Secret
- Stripe API Key

Additionally, you can set the Confidence Score Threshold, Proximity Length, and Custom High Confidence Phrases for each item's sub-dictionary.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | This Dictionary counts an instance as a violation if the selected category Token subdictionary is matched. | For dictionaries or sub-dictionaries with a Medium Confidence Score, custom phrases that trigger the subdictionaries include: GitHub token: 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; Google OAuth Access token: ya29.zyxwvutsrqpnmolkjihgfedcbad; Google API key: AIzaSyAOVYRIgupAurZup5y1PRh8Ismb1A3lLao |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The selected category Token sub-dictionary is matched with a Custom Phrase. For example, the custom phrase, "access_id" and the access token "ya29.zyxwvutsrqpnmolkjihgfedcbad" trigger the sub-dictionary for Google OAuth. | For a dictionary that uses the custom phrase: "access_id" for sub-dictionaries with a High Confidence Score, the following entries trigger the sub-dictionaries: GitHub token: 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; Google OAuth Access token: ya29.zyxwvutsrqpnmolkjihgfedcbad; Google API key: AIzaSyAOVYRIgupAurZup5y1PRh8Ismb1A3lLao |

This dictionary allows you to select IBAN dictionaries for one or more of the following countries:

- Andorra (AD)
- Austria (AT)
- Bosnia (BA)
- Belgium (BE)
- Bulgaria (BG)
- Switzerland (CH)
- Cyprus (CY)
- Czechia (CZ)
- Germany (DE)
- Denmark (DK)
- Estonia (EE)
- Spain (ES)
- Finland (FI)
- Faroe Islands (FO)
- France (FR)
- United Kingdom (GB)
- Gibraltar (GI)
- Greenland (GL)
- Greece (GR)
- Croatia (HR)
- Hungary (HU)
- Ireland (IE)
- Israel (IL)
- Iceland (IS)
- Italy (IT)
- Liechtenstein (LI)
- Lithuania (LT)
- Luxembourg (LU)
- Latvia (LV)
- Monaco (MC)
- Montenegro (ME)
- Malta (MT)
- Netherlands (NL)
- North Macedonia (MK)
- Norway (NO)
- Poland (PL)
- Portugal (PT)
- Romania (RO)
- Serbia (RS)
- Sweden (SE)
- Slovenia (SI)
- Slovakia (SK)
- San Marino (SM)
- Tunisia (TN)
- Turkey (TR)

Additionally, you can set the Confidence Score Threshold, Proximity Length, and Custom High Confidence Phrases for each country's sub-dictionary.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | This dictionary counts an instance as a violation if any of the selected IBAN numbers are matched. | For a dictionary that uses the Andorra and Austria sub-dictionaries with a Medium Confidence Score: AD1400080001001234567890 triggers Andorra; AT483200000012345864 triggers Austria |
| **High** | The requirements of Medium Confidence are met.; The credential or secret is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *IBAN*, *IBAN code*, *IBAN#, International Bank Account Numbers*, *IBAN number*, and EU *country name*(e.g., *Andorra*, *Austria*) for the corresponding sub-dictionary*.* | For a dictionary that uses the Andorra and Austria sub-dictionaries with a High Confidence Score: AD1400080001001234567890 does not trigger any sub-dictionary; IBAN AD1400080001001234567890 triggers Andorra; IBAN AT483200000012345864 triggers Austria; Andorra AD1400080001001234567890 triggers Andorra; Austria AT483200000012345864 triggers Austria |

This dictionary allows you to select passport number dictionaries for one or more of the following countries:

- China (CN)
- Japan (JP)
- South Korea (KR)
- Malaysia (MY)
- Philippines (PH)
- Singapore (SG)
- Taiwan (TW)
- Turkey (TR)

Additionally, you can set the Confidence Score Threshold, Proximity Length, and Custom High Confidence Phrases for each country's sub-dictionary.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | This dictionary counts an instance as a violation if the selected Asian country's passport number is matched. | For a dictionary that uses the China and Japan sub-dictionaries with a Medium Confidence Score: g12345678 triggers China; aa1234567 triggers Japan |
| **High** | The requirements of Medium Confidence are met.; The requirements of Medium Confidence are met and the passport number is accompanied by any of the dictionary’s default or custom high confidence phrases. For example, *Passport, Passport number, passport#*, and asian *country* name (e.g., *China*, *Japan*).; The passport number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, XXfor the corresponding sub-dictionary*.* | For a dictionary that uses the China and Japan sub-dictionaries with a High Confidence Score: g12345678 does not trigger either sub-dictionary; Passport g12345678 triggers China; Passport aa1234567 triggers Japan; China g12345678 triggers China; Japan aa1234567 triggers Japan |

This dictionary allows you to select passport number dictionaries for one or more European Union countries.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | This dictionary counts an instance as a violation if the selected European country's passport number is matched. | For a dictionary that uses the Austria and Belgium sub-dictionaries with a Medium Confidence Score: A1234567 triggers Austria; AB123456 triggers Belgium |
| **High** | The requirements of Medium Confidence are met.; The requirements of Medium Confidence are met and the passport number is accompanied by any of the dictionary’s default or custom high confidence phrases. For example, *Passport, Passport number, passport#*, and *EU country* name (e.g., *Austria*, *Belgium*). | For a dictionary that uses the Austria and Belgium sub-dictionaries with a High Confidence Score: A1234567 does not trigger either sub-dictionary; Passport A1234567 triggers Austria; Passport AB123456 triggers Belgium; Austria A1234567 triggers Austria; Belgium AB123456 triggers Belgium |

This dictionary detects content related to financial statements. It detects a financial document based on machine learning which clusters keywords that typically occur in financial documents. Examples of keywords are *Accounts Payable*, *Common Stock*, *Current Liabilities*, and so on.

This dictionary does not use a checksum.

You can modify the Confidence Score Threshold. Confidence scores inform the dictionary how high it must raise the bar, or threshold, for identifying violations and triggering them. To learn more, see [Configuring the Confidence Score Threshold.](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence)

This dictionary detects content related to First Names from Japan.

This dictionary does not use a checksum.

The following are examples of acceptable formats for Japanese First Names:

- 三郎
- 清子
- 美代子
- 四郎

You can also specify an Action to configure how the dictionary evaluates matching names:

- **Count All**: The dictionary counts all matches of the name, including identical names, toward the match count.
- **Count Unique**: The dictionary counts each unique match of the name toward the match count only once, regardless of how many times the name appears.

This dictionary detects Italian fiscal codes from Italy.

The popular format for an Italian fiscal code is a 16-character alphanumeric code that has no delimiters.

An example of a popular format is FFF-NNN-YYMDD-RRRRC. It has the following structure:

- FFF: Represents the first three letters of the last name.
- NNN: Represents the first three letters of the first name.
- YYMDD: Represents the date of birth.
  - YY: Represents the year.
  - M: Represents the month. It is represented by a letter that maps to a month.
  - DD: Represents the date.
- RRRR: Represents the town of birth. It is represented by alphanumeric characters.
- C: Represents the checksum value. It is represented by a letter.

This dictionary uses the *Mod 26 Check Digit* checksum (maps to a letter A-Z).

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The Fiscal Code (Italy) dictionary is a regex-based dictionary. It is stricter in formatting, even in Low Confidence. The special characters must be in the right positions. There could be a mix of different special characters, and there may even be consecutive special characters at the right positions, but they cannot be in the wrong positions. The dictionary counts an instance as a violation if the Italian fiscal code matches a valid range. The Italian fiscal code can contain only a period, hyphen, or space as delimiters. Multiple periods are allowed for a Low Confidence Score. | The number formats that can trigger the dictionary are: RSS MRA 70A41 F205Z; KAYSAN92D03L246A; RSS MRA- ... 70A41F205Z; KAYSAN 92D03L246 ... AThe number formats that do not trigger the dictionary are: RSS MRA70A41F20 5Z; KAYSAN9 2D03L246A |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The Italian fiscal code is in a popular format. | The number formats that can trigger the dictionary are: RSS MRA 70A41 F205Z; KAYSAN92D03L246AThe number formats that do not trigger the dictionary are: RSS MRA- ... 70A41F205Z; KAYSAN 92D03L246 ... A |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Italian fiscal code is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *codice fiscal, repubblica italiana, Italian fiscal code,*or*Italian tax code.* | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: RSS MRA 70A41 F205Z; KAYSAN92D03L246AThe number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: RSS MRA- ... 70A41F205Z; KAYSAN 92D03L246 ... A |

This dictionary detects content related to Full Names from Japan.

This dictionary does not use a checksum.

For example, if the First Name is 富市, and the Last Name is 村山, the following are examples of acceptable formats for Japanese Full Names:

- 村山富市 (no delimiters)
- 村山 富市 (spaces as delimiter)
- 村山 富市 (unicode space as delimiter)
- 村山,富市 (ASCII comma as delimiter)

You can also specify an Action to configure how the dictionary evaluates matching names:

- **Count All**: The dictionary counts all matches of the name, including identical names, toward the match count.
- **Count Unique**: The dictionary counts each unique match of the name toward the match count only once, regardless of how many times the name appears.

This dictionary detects content related to gambling. It detects documents that have keywords related to both online and physical gambling and betting.

This dictionary does not use a checksum.

You can modify the Confidence Score Threshold. Confidence scores inform the dictionary how high it must raise the bar, or threshold, for identifying violations and triggering them. To learn more, see [Configuring the Confidence Score Threshold.](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence)

This dictionary detects images of ID Cards, such as licenses and passports.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary detects Resident Identity Card numbers from China.

The popular format for a Resident Identity Card number is an 18-character number, but the last character can either be a digit or the character *X* (case-insensitive).

The following are examples of popular formats:

- NNNNNNNNNNNNNNNNNX
- NNNNNNNNNNNNNNNNNN

This dictionary uses the *Mod 11 Check Digit* checksum. This checksum is similar to the Luhn checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the Resident Identity Card number matches a valid range. | The number formats that can trigger the dictionary are: 36--2331198--00322524X; 3607 2719830115027X; 3425011992...07064058A number format like 1404011998vv05055835 does not trigger the dictionary. It contains alphabetical characters. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The Resident Identity Card number is in a popular format. | The number formats that can trigger the dictionary are: 36072719830115027X; 342501199207064058The number formats that do not trigger the dictionary are: a36233119800322524X (Starts with a character); a1404011998vv05055835 (Starts with a character) |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Resident Identity Card number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *Chinese identity card number.* | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 36233119800322524X; 36072719830115027X; 342501199207064058; 140401199805055835 |

This dictionary detects Hong Kong identity card (HKID) numbers from Hong Kong.

The popular format for an HKID number is 8 or 9 alphanumeric characters without delimiters. It starts with either 1 or 2 alphabet letters, followed by 6 random digits, and ends with a checksum character that must be enclosed in parentheses. The checksum character can be either a digit or the letter "A" (case-insensitive). For example, P553722(7), MR427885(6), and FK057839(A).

This dictionary uses the *Mod 11 Check Digit* checksum. This checksum is similar to the Luhn checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the HKID number matches a valid range. HKID is a regex-based dictionary, and is strict in formatting, even in low confidence. No special characters are allowed other than parentheses. If the parentheses are not balanced, it does not trigger the dictionary. There can be only a single pair of parentheses. Nested parentheses do not trigger the dictionary. | The number formats that can trigger the dictionary are: P5537227; P553722(7); P553722(A)The number formats that do not trigger the dictionary are: P553722-7-; P553722(7; P5537227); P553722((7)) |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The HKID number is in a popular format. | The number format that can trigger the dictionary is P553722(7). The number format that does not trigger the dictionary is P5537227. |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The HKID number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *Hong Kong Identity Card, HKIC, HKID, Identity Card, or Hong Kong Permanent Resident ID Card.* | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: P553722(7); P553722(A) |

This dictionary detects National Identity Card (MyKad) numbers from Malaysia.

The popular format for a MyKad number is a 12-digit number. The first group of numbers is the date of birth (YYMMDD). The second group of numbers (SS) represents the place of birth of the holder: the states (01-13), the federal territories (14-16), or the country of origin (60-85). The last group of numbers (###G) is a serial number in an unidentified pattern which is randomly generated. The last digit (G) is an odd number for a male and an even number for a female.

This dictionary does not use a checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the MyKad number matches a valid range. | The number formats that can trigger the dictionary are: 13...0125281813; 261231129312; 170 726145727; @240921167814@; 16022--5148988A number format like 1007192dd33724 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The MyKad number is in a popular format. | The number formats that can trigger the dictionary are: 261231129312; @240921167814@The number formats that do not trigger the dictionary are: 13...0125281813; 170 726145727; 16022--5148988; A100719233724A |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The MyKad number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *mykad, Malaysian nric, or mypr.* | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 261231129312; @240921167814@; 100719233724The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 13...0125281813; 170 726145727; 16022--5148988 |

This dictionary detects National Identity Card numbers from Thailand.

The popular format for a National Identity Card number is a 13-digit string in the format of N-NNNN-NNNNN-NN-N. In the Popular Format Checking process, it checks for 4 delimiters.

This dictionary uses the *Luhn* *variation* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the National Identity Card number matches a valid range. The National Identity Card number can contain only a period, hyphen, or space as delimiters. | The number formats that can trigger the dictionary are: @9082208241537@; 1-1964-43062-03-2; 5-40 42-291 43-14-9; 8161427577191; 3-5887-693...20-66-7A number format like 070ww7389561584 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The National Identity Card number is in a popular format. | The number formats that can trigger the dictionary are: @9082208241537@; 1-1964-43062-03-2; 8161427577191The number formats that do not trigger the dictionary are: 070ww7389561584; 5-40 42-291 43-14-9; 3-5887-693...20-66-7 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The National Identity Card number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *thailand identity card number*, *thailand national*,*date issue*,*or date expiry*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: @9082208241537@; 1-1964-43062-03-2; 8161427577191The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 07ss07389561584; 5-4042-291cc43-14-9 |

This dictionary detects content related to illegal drugs. It detects the names of illegal drugs such as Cocaine, Heroin, Ketamine, and so on.

This dictionary does not use a checksum.

You can modify theConfidence Score Threshold. Confidence scores inform the dictionary how high it must raise the bar, or threshold, for identifying violations and triggering them. To learn more, see [Configuring the Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

This dictionary detects immigration documents, like passport renewal forms, I-485, I-856, I-907, etc.

Zscaler supports only the following document types for immigration documents: RTF, PDF, MSG, DOC, DOCX, DOCM, DOTX, DOTM, XLS, XLSX, XLSM, XLTM, PPT, PPTX, PPSX, PPTM, POTM, POTX, and IWORK (pages, numbers, and keynote). To detect sensitive content, this dictionary requires at least 1 KB of extracted content from an immigration document file.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary detects Individual Taxpayer Registry ID numbers (CPF) from Brazil. If you use an Exact Data Match (EDM) Index Template to try and detect a CPF number, the format ddd.ddd.ddd-dd does not work because the period (.) is an EDM delimiter. However, if you include this dictionary in a rule, the format ddd.ddd.ddd-dd is detected.

The popular format for an Individual Taxpayer Registry ID number is different for individuals versus legal persons. For individuals, it is an 11-digit number with the last 2 numbers being the result of an arithmetic operation from the 9 previous ones. For legal persons, it is a 14-digit string formatted as XX.XXX.XXX/XXXX-XX. The first 8 digits identify the company, the 4 digits after the slash identify the branch or subsidiary, and the last 2 digits are the result of an arithmetic operation from the previous ones.

This dictionary uses the *Mod 11 Check Digit* checksum. This checksum is similar to the Luhn checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the Individual Taxpayer Registry ID number matches a valid range. The Individual Taxpayer Registry ID number can contain: A period, hyphen, or space as delimiters. Multiple periods, hyphens, and spaces are allowed.; An alphabetical boundary. | The number formats that can trigger the dictionary are: 088.258.987-38; 103.015.819-32The number formats that do not trigger the dictionary are: 989.786.5232-27; 286.648.5a71-80; 345.543.66@5-02 |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The Individual Taxpayer Registry ID number is in a popular format.The Individual Taxpayer Registry number can contain a non-alphanumeric boundary. It cannot be bound by alphabetical characters. | The number formats that can trigger the dictionary are: 286.648.571-80; 088.258.987-38; @345.543.665-02@; 103.015.819-32A number format like 989.786.523-2--7 does not trigger the dictionary. |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Individual Taxpayer Registry ID number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *Natural Persons Register*or*Registration Number*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 286.648.571-80; 088.258.987-38; @345.543.665-02@; 103.015.819-32A number format like 989.786.523-2--7 does not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases. |

This dictionary detects insurance documents, like employee insurance, home insurance, commercial insurance, medical insurance, etc.

Zscaler supports only the following document types for insurance documents: RTF, PDF, MSG, DOC, DOCX, DOCM, DOTX, DOTM, XLS, XLSX, XLSM, XLTM, PPT, PPTX, PPSX, PPTM, POTM, POTX, and IWORK (pages, numbers, and keynote). To detect sensitive content, this dictionary requires at least 1 KB of extracted content from an insurance document file.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary allows you to select IBAN dictionaries for one or more of the following countries:

- Andorra (AD)
- Austria (AT)
- Bosnia (BA)
- Belgium (BE)
- Bulgaria (BG)
- Switzerland (CH)
- Cyprus (CY)
- Czechia (CZ)
- Germany (DE)
- Denmark (DK)
- Estonia (EE)
- Spain (ES)
- Finland (FI)
- Faroe Islands (FO)
- France (FR)
- United Kingdom (GB)
- Gibraltar (GI)
- Greenland (GL)
- Greece (GR)
- Croatia (HR)
- Hungary (HU)
- Ireland (IE)
- Israel (IL)
- Iceland (IS)
- Italy (IT)
- Liechtenstein (LI)
- Lithuania (LT)
- Luxembourg (LU)
- Latvia (LV)
- Monaco (MC)
- Montenegro (ME)
- Malta (MT)
- Netherlands (NL)
- North Macedonia (MK)
- Norway (NO)
- Poland (PL)
- Portugal (PT)
- Romania (RO)
- Serbia (RS)
- Sweden (SE)
- Slovenia (SI)
- Slovakia (SK)
- San Marino (SM)
- Tunisia (TN)
- Turkey (TR)

See image.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Medium** | This dictionary counts an instance as a violation if any of the selected IBAN numbers are matched. |
| **High** | This dictionary counts an instance as a violation if any of the selected IBAN numbers are matched by any of the dictionary’s default or custom High Confidence phrases. |

[Image: The Selection Options for the International Bank Account Number (IBAN) DLP Dictionary]

This dictionary detects invoice documents, like Bill of Sale forms, purchase orders, etc.

Zscaler supports only the following document types for invoice documents: RTF, PDF, MSG, DOC, DOCX, DOCM, DOTX, DOTM, XLS, XLSX, XLSM, XLTM, PPT, PPTX, PPSX, PPTM, POTM, POTX, and IWORK (pages, numbers, and keynote). To detect sensitive content, this dictionary requires at least 1 KB of extracted content from a supported invoice document file.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary detects content related to Last Names from Japan.

This dictionary does not use a checksum.

The following are examples of acceptable formats for Japanese Last Names:

- 村山
- 佐久間
- 平山
- 五十嵐
- 佐藤
- 鈴木

You can also specify an Action to configure how the dictionary evaluates matching names:

- **Count All**: The dictionary counts all matches of the name, including identical names, toward the match count.
- **Count Unique**: The dictionary counts each unique match of the name toward the match count only once, regardless of how many times the name appears.

This dictionary detects legal documents, like living wills, name change certificates, etc.

Zscaler supports only the following document types for legal documents: RTF, PDF, MSG, DOC, DOCX, DOCM, DOTX, DOTM, XLS, XLSX, XLSM, XLTM, PPT, PPTX, PPSX, PPTM, POTM, POTX, and IWORK (pages, numbers, and keynote). To detect sensitive content, this dictionary requires at least 1 KB of extracted content from a legal document file.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary detects medical documents, like medical consent forms, HIPAA forms, medical record forms, etc.

Zscaler supports only the following document types for medical documents: RTF, PDF, MSG, DOC, DOCX, DOCM, DOTX, DOTM, XLS, XLSX, XLSM, XLTM, PPT, PPTX, PPSX, PPTM, POTM, POTX, and IWORK (pages, numbers, and keynote). To detect sensitive content, this dictionary requires at least 1 KB of extracted content from a medical document file.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary detects instances of medical imaging, such as x-rays and scans.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary detects content related to medical information. It detects the drug and disease names based on the ICD 10 code.

This dictionary does not use a checksum.

You can modify the Confidence Score Threshold. Confidence scores inform the dictionary how high it must raise the bar, or threshold, for identifying violations and triggering them. To learn more, see [Configuring the Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

This dictionary detects Medicare numbers from Australia.

The popular format for a Medicare number is an 11-digit number. In the Popular Format Checking process, the Mod 10 checksum is performed and the number has to pass the checksum.

This dictionary uses the *Mod 10*checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the Medicare number matches a valid range. | The number formats that can trigger the dictionary are: @6014812406@; 59...89916...497; 39--388984 01A number format like 24//2877813//2 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The Medicare number is in a popular format. | The number formats that can trigger the dictionary are: @6014812406@; 5989916497; 3938898401A number format like A2428778132B does not trigger the dictionary. |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Medicare number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *bank account details*, *medicare payments*, *mortgage account*, *bank payments*, *information branch*, *credit card loan*, *department human services*, *medicare*, or *medi care*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: @6014812406@; 5989916497; 3938898401A number format like A2428778132B does not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases. |

This dictionary detects Mexico Unique Population Registration Code numbers.

This dictionary uses the *Mod 11* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the Mexico Unique Population Registration Code number matches a valid range. | The number formats that can trigger the dictionary are: HEGG.560427MVZRRL04; HEGG 560427MVZRRL04; HEGG-560427MVZRRL04; HEGG.- 560427MVZRRL04; HEGG560427 MVZRRL04; HEGG560427.MVZRRL04; HEGG560427-MVZRRL04; HEGG560427 -MVZRRL04; HEGG 560427-MVZRRL04The number formats that do not trigger the dictionary are: HEGG560427MVZRRL03 (bad checksum); HE GG560427MVZRRL04 (unpopular format; doesn't match regex); HEGG560427MVZRRL 04 (unpopular format; doesn't match regex); HE GG 560427 MVZRRL 04 (unpopular format; doesn't match regex) |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The Mexico Unique Population Registration Code number is in a popular format. | The number formats that can trigger the dictionary are: HEGG560427MVZRRL04; hEGG560427MVZRRL04; hegg560427mvzrrl04A number format like HEGG-560427MVZRRL04 does not trigger the dictionary. |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Mexico Unique Population Registration Code number is accompanied by any of the dictionary’s default High Confidence phrases. For example, *Clave Única de Registro de Población*, *CURP*, *clave única*, *ClaveÚnica#*, and *clavepersonalIdentidad#*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: HEGG560427MVZRRL04; hEGG560427MVZRRL04; hegg560427mvzrrl04A number format like HEGG-560427MVZRRL04 does not trigger the dictionary. |

This dictionary detects the Mexico Registro Federal de Contribuyentes (RFC) for Individuals.

The popular format is 13-digit without delimiters.

This dictionary does not use a checksum.

The acceptable format (XXXXYYYYYYZZZ), where X are letters, Y are numbers, and Z are alphanumeric characters and is derived as follows:

- X = First letter of the first surname.
- X = First vowel of the first surname.
- X = First letter of the second surname.
- X = First letter of the first name.
- YY = Last two numbers of the year of birth.
- YY = Two numbers of the month of birth.
- YY = Two numbers of the day of birth.
- ZZZ = Alphanumeric digits randomly assigned.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold.](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence)

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if the Mexico Individual Tax ID (RFC) is in a popular format. | A number format like CARI920514A31 can trigger the dictionary. The number formats that do not trigger the dictionary are: CARI-92-05-14-A31; CARI.920514.A31; C R I A 92 05 14 A31; CXRI920514A31; CARI921314A31 |
| **High** | This dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Mexico Individual Tax ID (RFC) is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *RFC*, *Registro Federal de Contribuyentes*, *Tax Identification Number*, *Mexico*, or *TIN*. | A number format like CARI920514A31 can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases. The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: CARI-92-05-14-A31; CARI.920514.A31; C R I A 92 05 14 A31 |

This dictionary detects the Mexico Registro Federal de Contribuyentes (RFC) for Businesses.

The popular format is 12-digit without delimiters. For example, ABC010203XYZ.

This dictionary does not use a checksum.

The acceptable format (XXXYYYYYYZZZ), where X are letters, Y are numbers, and Z are alphanumeric characters and is derived as follows:

- XXX = First three letters of the company name.
- YY = Last two numbers of the year of incorporation.
- YY = Two numbers of the month of incorporation.
- YY = Two numbers of the day of incorporation.
- ZZZ = Alphanumeric digits randomly assigned.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold.](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence)

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if the Mexico Business Tax ID (RFC) is in a popular format. | A number format like XYZ221029B8a can trigger the dictionary. The number formats that do not trigger the dictionary are: XYZ-22-10-29-B8a; XYZ.221029.B8a; X Y Z 22 10 29 B8a; XY221029B8a; XYZ221035B8a |
| **High** | This dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Mexico Business Tax ID (RFC) is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *RFC*, *Registro Federal de Contribuyentes*, *Tax Identification Number*, *Mexico*, or *TIN*. | A number format like XYZ221029B8a can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases. The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: XYZ-22-10-29-B8a; XYZ.221029.B8a; X Y Z 22 10 29 B8a |

Mexico's equivalent to a U.S. Social Security Number is the Número de Seguridad Social (NSS).

This is an 11-digit number issued by the Mexican Social Security Institute (IMSS) that is used for accessing social security benefits like healthcare and pensions for those who work in Mexico.

This dictionary uses the *Modulo 10*checksum. This checksum is similar to the [Luhn checksum](https://docs.d24.com/cashouts/countries-validations/american-countries/mexico).

The popular format is 11-digits (no delimiter) or 11-digits delimited by a hyphen.

The following are examples of popular formats:

- 12345678901
- 12-34-56-7890-1

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if: The Mexico National Social Security number (NSS) is in a popular format.; The Mexico National Social Security number (NSS) can be validated by Luhn checksum. | The number formats that can trigger the dictionary are: 12 34 56 7890 7; 12.34.56.7890..7; 12 -34 .56 7890...-7A number format like 12345678908 does not trigger the dictionary. |
| **Medium** | This dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The Mexico National Social Security number (NSS) is in a popular format. | The number formats that can trigger the dictionary are: 12345678907; 12-34-56-7890-7The number formats that do not trigger the dictionary are: 12 34 56 7890 7; 12.34.56.7890..7; 12 -34 .56 7890...-7 |
| **High** | This dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Mexico National Social Security number (NSS) is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *NSS*, *Numero de Seguridad Social*, *Social Security Number*, *Mexico*, or *SSN*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High cConfidence phrases are: 12345678907; 12-34-56-7890-7The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 12 34 56 7890 7; 12.34.56.7890..7; 12 -34 .56 7890...-7 |

This dictionary detects My Numbers (also referred to as Individual Numbers) from Japan. The popular format for a My Number (Japan) instance is NNNN-NNNN-NNNN or N (12).

This dictionary uses the *Mod 11-2* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the My Number occurrence is 12 digits with a valid checksum and does not match any popular format. | The number formats that can trigger the dictionary are: 67 56 16 14 81 73; 6756-1614.8173; 675616148173A number format like 6756 1614 8174 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The My Number instance is in a popular format. | The number formats that can trigger the dictionary are: 6756 1614 8173; 675616148173The number formats that do not trigger the dictionary are: 6756-1614.8173; 67 56 16 14 81 73 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The My Number instance is accompanied by any of the dictionary’s default High Confidence phrases. For example, *individual number* or *my number*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 6756 1614 8173; 675616148173A number format like 67 56 16 14 81 73 does not trigger the dictionary. |

This dictionary detects content related to Uruguay-issued Document ID numbers.

The popular format for a Uruguay-issued Document ID number is a 7- or 8-character ID formatted as NNNNNN-C, NNNNNNN-C, or N.NNN.NNN-C, where N is a number (0 to 9) and C is the verification digit.

This dictionary uses the *MOD 10*checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the Document ID number matches a valid range. The Document ID number can contain periods or hyphens as delimiters. Multiple periods and hyphens are allowed. | The number formats that can trigger the dictionary are: 2449848; 23876157; 244984-8; 2.387.615-7; 2387615-7 |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The Document ID number is in a popular format. | The number formats that can trigger the dictionary are: 244984-8; 2.387.615-7; 2387615-7The number formats that do not trigger the dictionary are: 8123476; 1.234.567; 2.387.615-7 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Document ID number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *Numero de CedulaI Documento de Identidad* or *Cedula de Identidad Uruguaya*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: Numero de CedulaI Documento de Identidad 244984-8; Numero de CedulaI Documento de Identidad 2.387.615-7; Cedula de Identidad Uruguaya 2387615-7The number formats that do not trigger the dictionary are: 244984-8; 2.387.615-7; 2387615-7 |

This dictionary detects content related to names from Canada.

This dictionary does not use a checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | The dictionary counts an instance as a violation if the content contains either a first name or a last name that is in the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if the content contains a first name and last name that is in the dictionary. |

You can also specify an Action to configure how the dictionary evaluates matching names:

- **Count All**: The dictionary counts all matches of the name, including identical names, toward the match count.
- **Count Unique**: The dictionary counts each unique match of the name toward the match counts only once, regardless of how many times the name appears.

This dictionary detects content related to names from Spain.

This dictionary does not use a checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | The dictionary counts an instance as a violation if the content contains either a first name or a last name that is in the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if the content contains a first name and last name that is in the dictionary. |

You can also specify an Action to configure how the dictionary evaluates matching names:

- **Count All**: The dictionary counts all matches of the name, including identical names, toward the match count.
- **Count Unique**: The dictionary counts each unique match of the name toward the match counts only once, regardless of how many times the name appears.

This dictionary detects content related to names from the United States. It detects first and last names.

This dictionary does not use a checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | The dictionary counts an instance as a violation if the content contains either a first name or a last name that is in the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if the content contains a first name and last name that is in the dictionary. |

You can also specify an Action to configure how the dictionary evaluates matching names:

- **Count All**: The dictionary counts all matches of the name, including identical names, toward the match count.
- **Count Unique**: The dictionary counts each unique match of the name toward the match counts only once, regardless of how many times the name appears.

This dictionary detects the 9- or 14-digit Polish National Economic Registry Number (REGON) number.

This dictionary uses the *Mod 11*checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the REGON number matches a valid range. | The number formats that can trigger the dictionary are: 13 3456783; 13345678 3; 13 345678-3; 13 345678312340; 13 34567831234-0; 13 4567831234 /-0A number format like 133456788 does not trigger the dictionary (bad checksum). |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The REGON number is in a popular format. | The number formats that can trigger the dictionary are: 133456783; 13 345678 3; 13345678312340; 13/34567831234/0The number formats that do not trigger the dictionary are: 13 3456783; 13345678 3; 13 345678-3; 13 345678312340; 13 34567831234-0; 13 4567831234 /-0 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The REGON number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *regon*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 133456783; 13 345678 3; 13345678312340; 13/34567831234/0The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 13 3456783; 13345678 3; 13 345678-3; 13 345678312340; 13 34567831234-0; 13 4567831234 /-0 |

This dictionary detects New Zealand National Health Index Numbers (NZNHIN).

NZNHINs have two formats, both of which are undelimited with no special characters in between:

- Old format: `AAANNNC`
- New format: `AAANNAC`

The old format uses *Modulo 11* checksum; the new format uses the *Modulo 24* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the NZNHIN number matches a valid range. | A number format like WLD-9413 can trigger the dictionary. The number formats that do not trigger the dictionary are: WL-D9413 (doesn't match regex); WLD9-413 (doesn't match regex); WLD94-13 (doesn't match regex) |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The NZNHIN number is in a popular format. | The number formats that can trigger the dictionary are: WLD9413; aDh48zjA number format like WLD-9413 does not trigger the dictionary. |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The NZNHIN number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *National Health Index Number*, *National Health Index Num*, *NHI number*, or *NHI#*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: WLD9413; aDh48zjA number format like WLD-9413 does not trigger the dictionary. |

This dictionary detects National Health Service (NHS) numbers from the United Kingdom.

The popular format for an NHS number is a 10-digit number formatted as NNN <delimiter>NNN<delimiter>NNNN. The delimiters can be a period, hyphen, or space.

This dictionary uses the *Mod 11 Check Digit*checksum. This checksum is similar to the Luhn checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the NHS number matches a valid range. The NHS number can contain: A period, hyphen, or space as delimiters. Multiple periods, hyphens, and spaces are allowed.; An non-alphanumeric boundary. | The number formats that can trigger the dictionary are: 566 8018326; 5431043544; 808619--0226; 5878649888; 130323...3851 |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The NHS number is in a popular format.The NHS number can contain a non-alphanumeric boundary. It cannot be bound by alphabetical characters. The NHS number must use the same delimiters for the full number. | The number formats that can trigger the dictionary are: @5878649888@; 1303233851The number formats that do not trigger the dictionary are: 5@668018326; 543!1043!544; A8086190226A |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The NHS number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *NHS Number* or *National Health Services Number*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 5668018326; 5431043544; A8086190226A; @5878649888@; 1303233851 |

This dictionary detects National Identification Card numbers from Taiwan.

The popular format for a National Identification Card number is a 10-digit string that contains 1 letter and 9 digits. It can also contain a period, hyphen, or space as delimiters.

This dictionary uses the *Luhn* checksum, but the leading alphabet letter gets converted to a numerical equivalent.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the National Identification Card number matches a valid range. The National Identification Card number can contain a period, hyphen, or space as delimiters. Multiple periods, hyphens, and spaces are allowed. The National Identification Card number can not contain a delimiter between the first alphabet letter and the next number. | The number formats that can trigger the dictionary are: D146. 665-645; --I145639659; !!F172388317VV; Z258578175DDThe number formats that do not trigger the dictionary are: Z...222063149; !!X14234881733 |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The National Identification Card number is in a popular format.The National Identification Card number can only have a non-alphanumeric character for the end delimiter. | The number formats that can trigger the dictionary are: I145639659; !!X142348817@@; Z258578175The number formats that do not trigger the dictionary are: Z...222063149; F172388317VV |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The National Identification Card number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *taiwanese national identification card number.* | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: I145639659; Z222063149; !!X142348817@@; Z258578175A number format like F172388317VV does not trigger the dictionary if accompanied by any of the dictionary's default or custom High Confidence phrases. |

This dictionary detects National Identity Card (RUN) numbers from Chile.

The popular format for a RUN number is an 8- or 9-digit number following the format NNNNNNN-C, NNNNNNNN-C, N.NNN.NNN-C, or NN.NNN.NNN-C, where N is a number (0 to 9) and C is a checksum of a number (0 to 9) or a letter (A to K).

The dictionary uses the *Mod 11* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the RUN number matches a valid range. The RUN number can contain periods or hyphens as delimiters. Multiple periods and hyphens are allowed. | The number formats that can trigger the dictionary are: 12.345.678-9; 17.317.684-8The number formats that do not trigger the dictionary are: 6141076; 6.141.076 |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The RUN number is in a popular format. | The number formats that can trigger the dictionary are: 2211011-K; 6.141.076-7; 6141076-7; 12.450.547-KThe number formats that do not trigger the dictionary are: 61410767; 17.317.684-8 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The RUN number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *RUN*, *Rol Unico Nacional*, *RUT*, or *Rol Unico Tributario.* | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: RUN 6.141.076-7; RUT 17.317.684-8; Rol Unico Tributario 12.450.547-kThe number formats that do not trigger the dictionary are: 12.345.678; 123456789-K |

This dictionary detects National Institute of Statistics and Economic Studies (INSEE) numbers from France.

The popular format for an INSEE number is a 15-digit number with the first 13 digits and last 2 digits separated by a space.

This dictionary uses the *Mod by 97* checksum. The last two digits are check digits.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the INSEE number matches a valid range. The INSEE number can contain: A period, hyphen, or space as delimiters. Multiple periods, hyphens, and spaces are allowed.; An alphabetical boundary. | The number formats that can trigger the dictionary are: @113103115324014@; 127...1139450--100 58; #23--0036713141980# |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The INSEE number is in a popular format.The INSEE number can contain: A non-alphanumeric boundary.; Only one space between N (13) and N (2).The INSEE number can not contain a period or a hyphen as a delimiter. | The number formats that can trigger the dictionary are: 2430966952225 59; 1160568707959 73; %1271139450100 58$; #2300367131419 80#The number formats that do not trigger the dictionary are: A138057773213587c; 113103115324014 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The INSEE number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *insee*, *national id*, *national identification*, *social security number*, *social security code*, and *social insurance number*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 2430966952225 59; 1160568707959 73 |

This dictionary detects National Identification (PESEL) numbers from Poland.

The popular format for a PESEL number is an 11-digit number. The PESEL number has the form of YYMMDDZZZXQ, where YYMMDD is the date of birth (with century encoded in month field), ZZZX is the personal identification number where X codes the sex (even number for females and odd number for males), and Q is a check digit which is used to verify whether a given PESEL is correct or not.

This dictionary uses the *Luhn* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the PESEL number matches a valid range. | The number formats that can trigger the dictionary are: .14.1017...04491; -82-12270--5195-; 971 0050 7364The number formats that do not trigger the dictionary are: 2302130d3028; (55111304237) |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The PESEL number is in a popular format. | The number formats that can trigger the dictionary are: 97100507364; @23021303028$The number formats that do not trigger the dictionary are: .14.1017...04491; -82-12270--5195-; A55111304237G |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The PESEL number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *pesel liczba*or*peselliczba*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 14101704491; 82122705195; 97100507364; @23021303028$; 55111304237 |

This dictionary detects National Identity Card numbers (DNI) from Spain.

The popular format for a National Identity Card number is a 9-character number with 8 digits and one letter for security.

This dictionary uses the *Mod by 23* checksum. This checksum is similar to the Luhn checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the National Identity Card number matches a valid range. The National Identity Card number can contain: A period, hyphen, or space as delimiters. Multiple periods, hyphens, and spaces are allowed.; An alphanumeric character as a lead boundary. | The number formats that can trigger the dictionary are: 20---222624N; a22369319WThe number formats that do not trigger the dictionary are: 0 1311947@G; 33052840-T |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The National Identity Card number is in a popular format.The National Identity Card number can contain an alphabetical character as an ending boundary. The National Identity Card number can not have a delimiter between the last alphabet character and the number. | The number formats that can trigger the dictionary are: 01311947G; 20222624N; 33052840TA number format like a22369319W does not trigger the dictionary. |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The National Identity Card number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *national identification number*, *national identity number*, *insurance number*, *personal identification number*, *national identity*, *personal identity no*, or *unique identity number*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 20222624N; 22369319W; 33052840TA number format like d01311947G does not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases. |

This dictionary detects National Insurance Numbers (NINO) from the United Kingdom.

The popular format for a NINO is a 9-character number. The format of the number is 2 prefix letters, 6 digits, and 1 suffix letter. Either of the first two prefix letters cannot be D, F, I, Q, U, or V. The second letter cannot also be O. The prefixes BG, GB, NK, KN, TN, NT, and ZZ are not allocated.

This dictionary does not use a checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the NINO matches a valid range. | The number formats that can trigger the dictionary are: AA-123456.C; @#AA876589C@; BB...123456...DA number format like RR65------3456 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The NINO is in a popular format. | The number formats that can trigger the dictionary are: AA123456C; AA876589CThe number formats that do not trigger the dictionary are: BB123456...D; AA-127456.G |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The NINO is accompanied by any of the dictionary’s default High Confidence phrases. For example, *national insurance number* or *national insurance*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: AA123465C; RK765432CThe number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: rh123456U; AA56432D |

This dictionary detects National Provider Identifier (NPI) numbers from the United States.

This dictionary uses the *Luhn* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the NPI number matches a valid range. | The number formats that can trigger the dictionary are: 123 456 7893; 12.345-6789 3; 1 -23/ .456 78...- 9 3A number format like 1234567894 does not trigger the dictionary (bad checksum). |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The NPI number is in a popular format. | A number format like 1234567893 can trigger the dictionary. The number formats that do not trigger the dictionary are: 123 456 7893; 12.345-6789 3; 1 -23/ .456 78...- 9 3 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The NPI number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *national provider identifier number*, *national provider identifier*, and *npi*. | A number format like 1234567893 can trigger the dictionary. The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 123 456 7893; 12.345-6789 3; 1 -23/ .456 78...- 9 3 |

This dictionary detects content related to National Drug Code (NDC) package codes.

This dictionary does not use a checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if it matches a key in the hash table. | The number formats that can trigger the dictionary are: 0002080001; 0990-925739; 10014001-08; 99528---606--45The number formats that do not trigger the dictionary are: 000-20800-01 (first hyphen at wrong position); 0990-925-739 (second hyphen at wrong position); 0002-08-00-01 (too many non-adjacent hyphens); 99528---6-06--45 (too many non-adjacent hyphens) |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The NDC package code is in a popular format. | The number formats that can trigger the dictionary are: 0002-0800-01; 10014-001-08; 86157-0014-1The number formats that do not trigger the dictionary are: 0002080001; 0990-925739; 10014001-08; 99528---606--45 |

You can also specify an Action to configure how the dictionary evaluates matching package codes:

- **Count All**: The dictionary counts all matches of the package code, including identical codes, toward the match count.
- **Count Unique**: The dictionary counts each unique match of the package code, so the match counts only once, regardless of how many times the code appears.

This dictionary detects content related to National Drug Code (NDC) product codes.

This dictionary does not use a checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if it matches a key in the hash table. | The number formats that can trigger the dictionary are: 00020800; 0990--9257The number formats that do not trigger the dictionary are: 000-20800 (hyphen at wrong position); 00020-800 (hyphen at wrong position); 0990-925-7 (too many non-adjacent hyphens) |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The NDC package code is in a popular format. | The number formats that can trigger the dictionary are: 0002-0800; 10014-001; 86157-0014The number formats that do not trigger the dictionary are: 00020800; 0990--9257 |

You can also specify an Action to configure how the dictionary evaluates matching product code:

- **Count All**: The dictionary counts all matches of the product code, including identical codes, toward the match count.
- **Count Unique**: The dictionary counts each unique match of the product code toward the match count only once, regardless of how many times the code appears.

This dictionary detects National Registration Identity Card Numbers (UIN and FIN) from Singapore.

The popular format for a National Registration Identity Card number is a 9-character number that includes 7 digits, with the first character being either S, T, F, G, or M and the last character is a checksum calculated with respect to the first letter and the 7 digits.

This dictionary uses the *Mod 11 Check Digit*checksum. This checksum is similar to the Luhn checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the National Registration Identity Card number matches a valid range. The National Identity Card number can contain a period, hyphen, or space as delimiters. Multiple periods, hyphens, and spaces are allowed. | The number formats that can trigger the dictionary are: T156--2546A; G545...8130R; aS8879619EdThe number formats that do not trigger the dictionary are: F2d397111U; T0v75 8616C |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The National Registration Identity Card number is in a popular format.The National Registration Identity Card number can not contain any delimiters. The boundary check is not performed for the National Registration Identity Card number as both the start and end have a character. | The number formats that can trigger the dictionary are: T1562546A; G5458130R; aS8879619EdThe number formats that do not trigger the dictionary are: F2d397111U; T0v758616C |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The National Registration Identity Card number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *nric*, *national registration identity card*, *guin*, *fin*, *passport number*, or *birth certificate*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: T1562546A; G5458130R; F2397111U; T0758616C; aS8879619Ed |

This dictionary allows you to select passport number dictionaries for one or more of the following countries:

- China (CN)
- Japan (JP)
- South Korea (KR)
- Malaysia (MY)
- Philippines (PH)
- Singapore (SG)
- Taiwan (TW)
- Turkey (TR)

See image.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Medium** | This dictionary counts an instance as a violation if any of the selected passport numbers match. |
| **High** | This dictionary counts an instance as a violation if any of the selected passport numbers are matched by any of the dictionary’s default or custom High Confidence phrases. |

[Image: The Selection Options for the Passport Number (Asia) DLP Dictionary]

This dictionary allows you to select passport number dictionaries for one or more European Union countries.

See image.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Medium** | This dictionary counts an instance as a violation if the selected country's passport number matches. |
| **High** | The requirements of Medium Confidence are met, and the passport number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *Passport, Passport number, passport#.* |

[Image: The Selection Options for the European Union Passport DLP Dictionary]

This dictionary detects Personal Identification Number (Croatia) numbers.

The popular format for a Croatian Personal Identification Number (PIN) is an 11- or a 13-digit number beginning with HR and followed by 11 numbers with no delimiters.

The following are examples of popular formats:

- NNNNNNNNNNN
- HRNNNNNNNNNNN
- hrNNNNNNNNNNN

This dictionary uses the *ISO/IEC 7064, Mod 11,10* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the PIN (Croatia) number matches a valid range. | The number formats that can trigger the dictionary are: hr 94577403194; hr.- 12345678911; HR..9942692209 6The number formats that do not trigger the dictionary are: HR69435151531 (bad checksum); H R69435151538 (unpopular format; doesn't match regex); HR69435 151538 (unpopular format; doesn't match regex); 8684 9310 961 (unpopular format; doesn't match regex) |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The PIN (Croatia) number is in a popular format. | The number formats that can trigger the dictionary are: HR69435151531; HR 69435151531; 24631579813The number formats that do not trigger the dictionary are: 94 577 403194; hr.-12345678911; HR69435 151538; hr.- 12345678911 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The PIN (Croatia) number is accompanied by any of the dictionary’s default High Confidence phrases. For example, *OIB*, *Osobni identifikacijski broj*, and *Personal identification number*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: HR69435151531; HR 69435151531; 24631579813The number formats that do not trigger the dictionary are: 94 577 403194; hr.-12345678911; HR69435 151538; hr.- 12345678911 |

This dictionary detects images of QR codes for file types such as JPEG and PNG. To detect sensitive content, this dictionary requires at least 1 KB to 8 MB from a supported file type.

This DLP identifier does not use a checksum because it classifies content based on image categories rather than numerical patterns.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the machine learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary detects real estate documents, like personal or commercial lease agreements, property buying or selling agreements, etc.

Zscaler supports only the following document types for real estate documents: RTF, PDF, MSG, DOC, DOCX, DOCM, DOTX, DOTM, XLS, XLSX, XLSM, XLTM, PPT, PPTX, PPSX, PPTM, POTM, POTX, and IWORK (pages, numbers, and keynote). To detect sensitive content, this dictionary requires at least 1 KB of extracted content from a real estate document file.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary detects Resident Registration Numbers (RRN) from South Korea.

The popular format for an RRN is a 13-digit number with each digit providing specific information.

This dictionary uses the *Luhn variation*checksum*.*

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the RNN matches a valid range. The RNN can contain: A period, hyphen, or space as delimiters. Multiple periods are allowed.; An alphabetical boundary. | The number formats that can trigger the dictionary are: 9 70403-2966211; 780220-1296377; #840...719-2145299@; D921009-5664079DA number format like 720590-2208919 does not trigger the dictionary because it fails the popular format check. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The RRN is in a popular format.The RRN can contain: A non-alphanumeric boundary.; Only a hyphen as a delimiter. | The number formats that can trigger the dictionary are: 970403-2966211; !780220-1296377@The number formats that do not trigger the dictionary are: 720590-2208919; #840...719-2145299@; D921009-5664079D |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The RNN is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *korean resident registration number*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 970403-2966211; !780220-1296377@; 890320-1104929; 840719-2145299; 921009-5664079; 940219-5027845 |

This dictionary detects HR documents.

Zscaler supports only the following document types for HR documents: RTF, PDF, MSG, DOC, DOCX, DOCM, DOTX, DOTM, XLS, XLSX, XLSM, XLTM, PPT, PPTX, PPSX, PPTM, POTM, POTX, and IWORK (pages, numbers, and keynote). To detect sensitive content, this dictionary requires at least 1 KB of extracted content from an HR document file.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary detects content related to Salesforce.com data. It detects keywords that are embedded in a Saleforce report, such as Copyright and Saleforce.com.

This dictionary does not use a checksum.

You can modify the Confidence Score Threshold. Confidence scores inform the dictionary how high it must raise the bar, or threshold, for identifying violations and triggering them. To learn more, see [Configuring the Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

This dictionary detects images that contain satellite data.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary detects images of schematic data, such as blueprints.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

The Self-Harm and Cyberbulling dictionary is intended for use by K-12 educators. If you’re an educator, contact your Zscaler Account team to enable this dictionary.

This dictionary detects when students use public search engines to search for self-harm-related content, or when they post bullying-related content on social media.

You can modify the Confidence Score Threshold. Confidence scores inform the dictionary how high it must raise the bar, or threshold, for identifying violations and triggering them. To learn more, see [Configuring the Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

This dictionary detects Social Insurance Numbers (SIN) from Canada.

The popular format for an SIN is a 9-digit number, separated at the 3rd and 6th digits by a delimiter. The delimiter can be a period, hyphen, or space.

The following are examples of popular formats:

- NNNNNNNNN
- NNN-NNN-NNN

This dictionary uses the *Luhn*checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the SIN matches a valid range. The SIN can contain only a period, hyphen, or space as delimiters. Multiple periods, hyphens, and spaces are allowed. | The number formats that can trigger the dictionary are: CC036964 310CC; @054120 373$; @620301 192%; AA021574 728A number format like 650------72...aa...7266 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The SIN is in a popular format.The SIN can contain delimiters only after the 3rd and 6th digits. The delimiters must be the same character. It cannot contain different delimiters. The SIN can have a boundary but the characters immediately before and after the SIN cannot be alphanumeric. | The number formats that can trigger the dictionary are: 054120373; 650-727-266The number formats that do not trigger the dictionary are: @620 301 192; AA021574 728; 650-72.7266 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The SIN is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *social insurance number* or *national identification number*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 036 964 310; 054120373; @620 301 192; 650-72.7266; 369 893 144A number format like AA021574 728 does not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases. |

This dictionary detects Social Security numbers (ATSSN) from Austria.

This dictionary uses the *Modulo 11* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the ATSSN number matches a valid range. | The number formats that can trigger the dictionary are: 123 701 0180; 1237--010180; 1 -23/.701 -. 0 ... -180A number format like 1238010180 does not trigger the dictionary (bad checksum). |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The ATSSN number is in a popular format. | The number formats that can trigger the dictionary are: 1237010180; 1237 010180The number formats that do not trigger the dictionary are: 123 701 0180; 1237--010180; 1 -23/.701 -. 0 ... -180 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The ATSSN number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *sozialversicherungsnummer*, *Austria SSN*, *soziale sicherheit kein*, *sozialversicherungsnummer#*, and *sozialesicherheitkein#*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 1237010180; 1237 010180The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 123 701 0180; 1237--010180; 1 -23/.701 -. 0 ... -180 |

This dictionary detects social security numbers from Spain.

You can modify the Confidence Score Threshold. Confidence scores inform the dictionary how high it must raise the bar, or threshold, for identifying violations and triggering them. To learn more, see [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence):

- **Low**: The dictionary counts an instance as a violation if it matches a valid range.
- **Medium**: The dictionary counts an instance as a violation if:
  - The requirements of Low Confidence are met.
  - The social security number is in a popular format.
- **High**: The dictionary counts an instance as a violation if:
  - The requirements of Medium Confidence are met.
  - The social security number is accompanied by any of the dictionary’s default or custom High Confidence phrases.

This dictionary detects social security numbers (AHV) from Switzerland.

The popular format for an AHV number is a 13-digit number. The AHV number has the form of 756.XXXX.XXXX.XY, where 756 is the ISO 3166-1 code for Switzerland, XXXX.XXXX.X is a random number, and Y is an EAN-13 check digit.

This dictionary uses the *Luhn variation*checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the AHV number matches a valid range. | The number formats that can trigger the dictionary are: 756.52--30.6913.27; 756.88 85.8748.24; 756.3594.2833.18; @7.56.7811.8967.63@A number format like 756.2...487.40cc93.09 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The AHV number is in a popular format. | The number formats that can trigger the dictionary are: 756.3594.2833.18; 756.2487.4093.09; @7.56.7811.8967.63@The number formats that do not trigger the dictionary are: 756.52--30.6913.27; 756.88 85.8748.24 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The AHV number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *identifiant national*, *insurance number*, *national identifier*, *national insurance number*, *AHV number*, *AHV-Nummer*, *Personenidentifikationsnummer*, *Schweizer Registrierungsnummer*, *Swiss registration number*, or *AVS*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 756.3594.2833.18; @7.56.7811.8967.63@The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 756.52--30.6913.27; 756.88 85.8748.24; A756.2487.4093.09A |

This dictionary detects Social Security Numbers (SSN) from the United States.

When you add the Social Security Numbers (US) dictionary to a DLP engine, you must configure the match count. To learn more, see [Configuring the Match Count](https://help.zscaler.com/zia/understanding-dlp-engines#match-count).

See image.

The popular format for an SSN is a 9-digit number. It can contain periods, hyphens, or spaces as delimiters.

The following are examples of popular formats:

- NNNNNNNNN
- NNN-NN-NNNN
- NNN.NN.NNNN
- NNN NN NNNN

This dictionary does not use a checksum.

You can also specify whether to include or exclude specific SSNs. You can configure up to 512 SSNs to include or exclude. To learn more, see [Editing Predefined DLP Dictionaries](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries).

To use this dictionary to detect SSNs, the following guidelines apply:

These guidelines might not apply to certain use cases. You can adjust your dictionary configurations according to your DLP needs.

- To catch a small exfiltration of numbers in documents:
  - Set a **Confidence Score Threshold** of **High** for the dictionary.
  - When adding a dictionary to an engine, set a low value for the dictionary's match count.
- To catch a large exfiltration of numbers in spreadsheets or other file types:
  - Set a **Confidence Score Threshold** of **Medium** for the dictionary.
  - When adding a dictionary to an engine, set a high value for the dictionary’s match count.
- In general, configuring a dictionary with a **Low Confidence Score Threshold** and a low match count value results in too many false positives. Zscaler recommends setting a **Confidence Score Threshold** of **High** when its match count value is low.
- Rich Text Format (RTF) files contain formatting code that can mimic credit card and social security numbers, affecting when a DLP rule is triggered. Plain text files do not contain this formatting code, therefore the DLP rule triggers as expected. So that the DLP policy triggers if confidential numbers are leaked in RTF files, do one of the following steps:
  - Set any value greater than **1** for the dictionary’s match count in the engine.
  - Set a **Confidence Score Threshold** value of **High**.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if: The SSN is issued regardless of formatting. You can confirm that the group number is within the range issued for a given area at [Social Security Administration](https://www.ssa.gov/employer/ssnweb.htm).; The SSN matches a valid range. | The number formats that can trigger the dictionary are: SA_332831997@@##; SA408456050@; 15...21----587---44; ---23527 1165; ...688781663... |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The SSN number is in a popular format. | The number formats that can trigger the dictionary are: SA_332831997@@; SA@408456050@; ...688781663...; ??292108209//; 269865658The number formats that do not trigger the dictionary are: 15...21----587---44; ---23527 1165 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The SSN is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *date of birth*, *social security number*, or *tax payer*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: SA_332831997@@; 408456050; 292108209//; 269865658The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: 15...21----587---44; ---23527 1165 |

If a violation is enough to trigger a DLP policy, and you have configured a [DLP email notification](https://help.zscaler.com/zia/about-dlp-notification-templates), your auditors receive an email. If you have also included the ${DLPTRIGGERS} macro, the email includes what content triggered the violation.

[Image: The Match Count for the Social Security Numbers (US) DLP Dictionary]

This dictionary detects content related to source code. It detects typical source code and programming phrases such as class implements, class extends, and private void.

This dictionary does not trigger unless the data size of the detected content is at least 1 KB.

This dictionary does not use a checksum.

You can modify the Confidence Score Threshold. Confidence scores inform the dictionary how high it must raise the bar, or threshold, for identifying violations and triggering them. To learn more, see [Configuring the Confidence Score Threshold.](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence)

This dictionary detects Standardized Bank Code numbers (CLABE) from Mexico.

The popular format for a Standardized Bank Code number is an 18-character number. The Standardized Bank Code number has the following structure:

- 3 digits: Bank Code
- 3 digits: Brach Office Code
- 11 digits: Account Number
- 1 digit: Control Digit

This dictionary uses the *Luhn variation*checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the Standardized Bank Code number matches a valid range. The Standardized Bank Code number can contain: A period, hyphen, or space as delimiters. Multiple periods are allowed.; An alphabetical boundary. | The number formats that can trigger the dictionary are: 014027000005555558; 00201007--777777-7771A number format like 032180aaa000118359719 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The Standardized Bank Code number is in a popular format.The Standardized Bank Code number must contain a non-alphanumeric boundary. The starting delimiter and ending delimiter can not be an alphabet. | The number formats that can trigger the dictionary are: 014027000005555558; 002010077777777771A number format like A032180aaa000118359719S does not trigger the dictionary. |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Standardized Bank Code number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *CLABE*, *CLABE interbancaria*, or *standardized bank code*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 014027000005555558; 002010077777777771A number format like @032180aaa000118359719A does not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases. |

This dictionary detects tax documents, such as 1040 forms, 1099 forms, 1998-T forms, 3921 forms, etc.

Zscaler supports only the following document types for tax documents: RTF, PDF, MSG, DOC, DOCX, DOCM, DOTX, DOTM, XLS, XLSX, XLSM, XLTM, PPT, PPTX, PPSX, PPTM, POTM, POTX, and IWORK (pages, numbers, and keynote). To detect sensitive content, this dictionary requires at least 1 KB of extracted content from a tax document file.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary detects Tax File Numbers (TFN) from Australia. The TFN is issued by the Australian Taxation Office (ATO) to each taxpaying entity such as an individual, company, superannuation fund, partnership, or trust.

The popular format for a TFN is a unique 8- or 9-digit number.

This dictionary uses the *Mod 11 Check Digit*checksum. This checksum is similar to the Luhn checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the TFN matches a valid range. The TFN can contain a period, hyphen, or space as delimiters. | The number formats that can trigger the dictionary are: 371 186 29; 459 - 599- .-230; 112.474-082; 565051603; 85655805'; '123456782A number format like 23456782 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The TFN is in a popular format. | The number formats that can trigger the dictionary are: 371 186 29d; 459599230; 565051603*; '123456782The number formats that do not trigger the dictionary are: 112.474-082; D85655805D |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The TFN is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *australian business number*, *marginal tax rate*, *medicare levy*, *portfolio number*, *service veterans*, *withholding tax*, *individual tax return*, or *tax file number*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 371 186 29d; 459599230; 565051603*; '123456782The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: 112.474-082; D85655805D |

This dictionary detects Austrian Tax Identification Numbers (ATTIN), which are 9-digit unique identifiers issued by the Directorate-General Taxation and Customs Union (DG TAXUD) to all taxpaying individuals of a member state.

This dictionary uses the *Luhn*checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the number matches a valid range. | The number formats that can trigger the dictionary are: 93-173-6581; 93/173/6581; 93--173/6581A number format like 931736582 does not trigger the dictionary because it uses an invalid checksum. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The number is in a popular format. | The number formats that can trigger the dictionary are: 931736581; 93-173/6581The number formats that do not trigger the dictionary are: 93-173-6581; 93/173/6581; 93--173/6581 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The ATTIN is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *österreich*, *Steuernummer*, *TIN*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 931736581; 93-173/6581The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 93-173-6581; 93/173/6581; 93--173/6581 |

This dictionary detects Belgian Tax Identification Numbers (BTIN), which are 11-digit unique identifiers issued by the Directorate-General Taxation and Customs Union (DG TAXUD) to all taxpaying individuals of a member state.

This dictionary uses the *Mod 97* checksum, which is similar to the Luhn checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the BTIN matches a valid range. | The number formats that can trigger the dictionary are: 00.0125-111.19; 00.01.2511.1.48; 0001251111-9The number formats that do not trigger the dictionary are: 00.01.25-111.18 (invalid checksum); 00.67.25-111.48 (invalid month) |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The BTIN is in a popular format. | The number formats that can trigger the dictionary are: 00.01.25-111.19; 00012511119The number formats that do not trigger the dictionary are: 00.0125-111.19; 00.01.2511.1.48; 0001251111-9 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The BTIN is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *belasting aantal*, *numéro d'identification fiscale*, *bnn#*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 00.01.25-111.19; 00012511119The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 00.0125-111.19; 00.01.2511.1.48; 0001251111-9 |

This dictionary detects Danish Tax Identification Numbers (DTIN), which are 10-digit unique identifiers issued by the Directorate-General Taxation and Customs Union (DG TAXUD) to all taxpaying individuals of a member state.

This dictionary uses the *Mod 11* checksum, which is similar to the Luhn checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the DTIN number matches a valid range. | The number formats that can trigger the dictionary are: 010-111-1113; 01016011-11A number format like 010111-1116 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The DTIN number is in a popular format. | The number formats that can trigger the dictionary are: 010111-1113; 0101601111The number formats that do not trigger the dictionary are: 010-111-1113; 01016011-11 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The DTIN is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *centrale personregister*, *civilt registreringssystem*, *cpr*, *cpr#*, *gesundheitskarte nummer*, *gesundheitsversicherungkarte nummer*, *TIN*, *TAX ID*, *skat id*, *skattenummer*, *skat identifikationsnummer*, and*skat kode*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 010-111-1113; 01016011-11The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 010111-1113; 0101601111 |

This dictionary detects Finland Tax Identification Numbers (FITIN), which are 10-digit unique identifiers issued by the Directorate-General Taxation and Customs Union (DG TAXUD) to all taxpaying individuals of a member state.

This dictionary uses the *Modulo 31* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the FITIN number matches a valid range. | The number formats that can trigger the dictionary are: 13 1052-308T; 1310 52-308T; 13 10 52-308TThe number formats that do not trigger the dictionary are: 131052-308U (bad checksum); 131352-3087 (invalid birth month); 321052-3082 (invalid birth date) |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The FITIN number is in a popular format. | The number formats that can trigger the dictionary are: 131052-308T; 131052+308T; 131052a308T; 131052A308TThe number formats that do not trigger the dictionary are: 13 1052-308T; 1310 52-308T; 13 10 52-308T |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The FITIN is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *Tunnus Kod*, *tunnistenumero*, *tunnus numero*, *tunnusluku*, *tunnusnumero*, and *TIN*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 131052-308T; 131052+308T; 131052a308T; 131052A308TThe number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 13 1052-308T; 1310 52-308T; 13 10 52-308T |

This dictionary detects French Tax Identification Numbers (FRTIN), which are 13-digit unique identifiers issued by the Directorate-General Taxation and Customs Union (DG TAXUD) to all taxpaying individuals of a member state.

This dictionary uses the *Mod 511* checksum, which is similar to the Luhn checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the FRTIN number matches a valid range. | The number formats that can trigger the dictionary are: 3 023 217 600 053; 30--23-217-600-053; 30 23-217.600/053A number format like 3 023 217 600 054 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The FRTIN number is in a popular format. | The number formats that can trigger the dictionary are: 3023217600053; 30 23 217 600 053; 30-23-217-600-053; 30.23.217.600.053; 30/23/217/600/053The number formats that do not trigger the dictionary are: 3 023 217 600 053; 30--23-217-600-053; 30 23-217.600/053 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The FRTIN is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *tax identification number* and *numéro SPI*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 30 23 217 600 053; 30-23-217-600-053; 30.23.217.600.053; 30/23/217/600/053The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 3 023 217 600 053; 30--23-217-600-053; 30 23-217.600/053 |

This dictionary detects German Tax Identification Numbers (GTIN), which are 11-digit unique identifiers issued by the Directorate-General Taxation and Customs Union (DG TAXUD) to all taxpaying individuals of a member state.

This dictionary uses the *Mod 11* checksum, which is similar to the Luhn checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the GTIN matches a valid range. | The number formats that can trigger the dictionary are: 65929 970 489; 86-095742-719A number format like 65 929 970 480 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The GTIN is in a popular format. | The number formats that can trigger the dictionary are: 65 929 970 489; 65929970489The number formats that do not trigger the dictionary are: 65929 970 489; 86-095742-719 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The GTIN is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *identifikationsnummer*, *steueridentifikationsnummer*, and *steuernummer*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 3023217600053; 30 23 217 600 053; 30-23-217-600-053; 30.23.217.600.053; 30/23/217/600/053The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 3 023 217 600 053; 30--23-217-600-053; 30 23-217.600/053 |

This dictionary detects Greek Tax Identification numbers (GRTIN).

This dictionary uses a variation of the *Modulo 11* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the GRTIN number matches a valid range. | The number formats that can trigger the dictionary are: 19 86 02 355; 19 86-02355; 19 8602355A number format like 198602356 does not trigger the dictionary (bad checksum). |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The GRTIN number is in a popular format. | A number format like 198602355 can trigger the dictionary. The number formats that do not trigger the dictionary are: 19 86 02 355; 19 86-02355; 19 8602355 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The GRTIN number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *afm*, *afm#*, *tax identification number*, and *tin*. | A number format like 198602355 can trigger the dictionary. The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 19 86 02 355; 19 86-02355; 19 8602355 |

This dictionary detects Hungarian Tax Identification Numbers (HUTIN), which are 10-digit unique identifiers issued by the Directorate-General Taxation and Customs Union (DG TAXUD) to all taxpaying individuals of a member state.

This dictionary uses the *Mod 97* checksum, which is similar to the *Luhn* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the HUTIN matches a valid range. | The number formats that can trigger the dictionary are: 80 71 592 153; 807159215 3; 8 071592153A number format like 8071592154 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The HUTIN is in a popular format. | A number format like 8071592153 triggers the dictionary. The number formats that do not trigger the dictionary are: 80 71 592 153; 807159215 3; 8 071592153 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The HUTIN is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *adószám* and *adóazonosító szám*. | A number format like 8071592153 triggers the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases. The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 80 71 592 153; 807159215 3; 8 071592153 |

This dictionary detects Tax Identification numbers (NPWP) from Indonesia.

The popular format for a Tax Identification number is a 15-digit number. The Tax Identification number has the following structure:

- The first 9 digits (1-9) are the unique identity of the taxpayer.
- The next 3 digits (10-12) are the code for the tax office where the taxpayer registered for the first time.
- The last 3 digits (13-15) are the code for central or branch status.

This dictionary uses the *Luhn variation*checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | The dictionary counts an instance as a violation if the Tax Identification number matches a valid range. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The Tax Identification number is in a popular format. |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Tax Identification number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *npwp*, *indonesia tax number*, and *indonesian tax number*. |

This dictionary detects Irish Tax Identification Numbers (IETIN), which are 8- or 9-character unique identifiers issued by the Department of Social Protection. The IETIN is also used by the Revenue Commissioners to identify taxpayers.

This dictionary uses the *Modulo 23* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the IETIN matches a valid range. | The number formats that can trigger the dictionary are: 1234567 T; 1234567 TWThe number formats that do not trigger the dictionary are: 1234567Y (bad checksum); 123456-7TW (doesn't match regex) |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The IETIN is in a popular format. | A number format like 1234567T triggers the dictionary. The number formats that do not trigger the dictionary are: 1234567 T; 1234567 TW |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The IETIN is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *Personal Public Service Number*, *PPS num*, *Tax Identification Number*, *TIN*, *pps number*, *ppsn*, *ppsno*, *uimhir phearsanta seirbhíse poiblí*, *pps uimh*, and *Uimhir aitheantais phearsanta*. | A number format like 1234567T triggers the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases. The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 1234567 T; 1234567 TW |

This dictionary detects Luxembourg Tax Identification Numbers (LUTIN), which are 11- or 13-digit unique identifiers issued by the Directorate-General Taxation and Customs Union (DG TAXUD) to all taxpaying individuals of a member state.

This dictionary uses the *Luhn*and *Mod 11* checksums.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the LUTIN matches a valid range. | The number formats that can trigger the dictionary are: 189 312 010 5732; 1 893120105732; 189312010573 2; 81 738 480 120; 81 738 480.120; 81 -738/ .4 80...-120The number formats that do not trigger the dictionary are: 1893120105732; 61432208511 (bad checksum) |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The LUTIN is in a popular format. | The number formats that can trigger the dictionary are: 1893120105732; 81.738.480.120; 81-738-480-120; 81738480120The number formats that do not trigger the dictionary are: 189 312 010 5732; 1 893120105732; 189312010573 2; 81 738 480 120; 81 738 480.120; 81 -738/ .4 80...-120; 81 738 480.120 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The LUTIN is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *sécurité sociale*, *zinn nummer*, *carte sécurité sociale*, *étain*, *numéro d'étain*, *étain non*, *Numéro d'identification fiscal luxembourgeois*, *tin*, *zinn*, *Luxembourg Tax Identifikatiounsnummer*, and *steier*. | The number formats that trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 1893120105732; 81.738.480.120; 81-738-480-120; 81738480120The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 189 312 010 5732; 1 893120105732; 189312010573 2; 81 738 480 120; 81 738 480.120; 81 -738/ .4 80...-120; 81 738 480.120 |

This dictionary detects New Zealand Tax Identification Numbers (NZTIN), which are 8- or 9-digit unique identifiers issued by the Inland Revenue Department (IRD).

This dictionary uses the *Mod 11 algorithm* for validation.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the NZTIN matches a valid range. | The number formats that can trigger the dictionary are: 136-410132; 136-4-10-132; 49091 850A number format like 136-410-134 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The NZTIN is in a popular format. | The number formats that can trigger the dictionary are: 49 091 850; 136410132; 136-410-132The number formats that do not trigger the dictionary are: 136-410132; 136-4-10-132; 49091 850 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The NZTIN is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *IRD Number* and *Inland Revenue Department*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 49 091 850; 136410132; 136-410-132The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 136-410132; 136-4-10-132; 49091 850 |

This dictionary detects Tax Identification numbers (PERUC) from Peru.

This dictionary uses a variation of the *Modulo 11* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the PERUC number matches a valid range. | The number formats that can trigger the dictionary are: 20 503644-968; 20--503644-968; 2 -05/ .036 449...- 68A number format like 20503644969 does not trigger the dictionary (bad checksum). |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The PERUC number is in a popular format. | The number formats that can trigger the dictionary are: 20503644968; 20 503644 968The number formats that do not trigger the dictionary are: 20 503644-968; 20--503644-968; 2 -05/ .036 449...- 68 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The PERUC number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *Registro Unico Contribuyentes*, *tax identification number*, *peru tax identification number*, *peruvian tax identification number*, *peru tin*, and *peruvian tin*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 20503644968; 20 503644 968The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 20 503644-968; 20--503644-968; 2 -05/ .036 449...- 68 |

This dictionary detects Tax Identification numbers (PLTIN) from Poland, which are 10- or 11-digit unique identifiers issued by the Directorate-General Taxation and Customs Union (DG TAXUD) to all taxpaying individuals of a Member State.

This dictionary uses the *Modulo 11* checksum for the 10-digit number, and the *Luhn* checksum for the 11-digit number.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the PLTIN number matches a valid range. | The number formats that can trigger the dictionary are: 2234 567895; 0207080 3628A number format like 2234567894 does not trigger the dictionary (bad checksum). |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The PLTIN number is in a popular format. | The number formats that can trigger the dictionary are: 2234567895; 02070803628The number formats that do not trigger the dictionary are: 2234 567895; 0207080 3628 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The PLTIN number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *nip*, *nip#*, *numer identyfikacji podatkowej*, *numeridentyfikacjipodatkowej*, *tax identification number*, *tax number*, and *tin*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 2234567895; 02070803628The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 2234 567895; 0207080 3628 |

This dictionary detects Portuguese Tax Identification Numbers (PTIN), which are 9-digit unique identifiers issued by the Directorate-General Taxation and Customs Union (DG TAXUD) to all taxpaying individuals of a member state.

This dictionary uses the *Mod 11 algorithm* for validation.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the PTIN number matches a valid range. | The number formats that can trigger the dictionary are: 299 999998; 2544964.40; 2544.96350A number format like 299999991 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The PTIN number is in a popular format. | A number format like 299999998 triggers the dictionary. The number formats that do not trigger the dictionary are: 640130.3331; 640823 3234; 640 8233234 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The PTIN is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *cpf#*, *cpf*, *nif#*, *nif*, *numero fiscal*, and *tin*. | A number format like 299999998 triggers the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases. The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 640130.3331; 640823 3234; 640 8233234 |

This dictionary detects Tax Identification numbers (CIF) from Spain.

This dictionary uses the *Luhn* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the CIF number matches a valid range. | A number format like A58818501 can trigger the dictionary. The number formats that do not trigger the dictionary are: A 58818501; A588 18501; A588185-01; A58818502 (bad checksum) |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The CIF number is in a popular format. | A number format like A58818501 can trigger the dictionary. The number formats that do not trigger the dictionary are: A 58818501; A588 18501; A588185-01 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The CIF number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *tax identification code*, *Código identificación fiscal*, *CIF*, and *CIF número*. | A number format like A58818501 can trigger the dictionary. The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: A 58818501; A588 18501; A588185-01 |

This dictionary detects Swedish Tax Identification Numbers (STIN), which are 10-digit unique identifiers issued by the Directorate-General Taxation and Customs Union (DG TAXUD) to all taxpaying individuals of a member state.

This dictionary uses the *Luhn*checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the STIN matches a valid range. | The number formats that can trigger the dictionary are: 640130.3331; 640823 3234; 640 8233234A number format like 640823-3235 does not trigger the dictionary. |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The STIN is in a popular format. | The number formats that can trigger the dictionary are: 640130-3331; 6408233234The number formats that do not trigger the dictionary are: 640130.3331; 640823 3234; 640 8233234 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The STIN is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *personnummer*, *skatt identifikation*, *skattebetalarens*, *identifikationsnummer*, and *sverige tin*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 640130-3331; 6408233234The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 640130.3331; 640823 3234; 640 8233234 |

This dictionary detects Tax Identification numbers (USITIN) from the United States.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the USITIN number matches a valid range. | The number formats that can trigger the dictionary are: 927 70-5828; 927 70 5828; 927 70 58 28A number format like 827705828 does not trigger the dictionary (first digit must be a 9). |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The USITIN number is in a popular format. | A number format like 927705828 can trigger the dictionary. The number formats that do not trigger the dictionary are: 927 70-5828; 927 70 5828; 927 70 58 28 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The USITIN number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *ITIN*, *USITIN*, *tax identification number*, and *taxpayer identification number*. | A number format like 927705828 can trigger the dictionary. The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 927 70-5828; 927 70 5828; 927 70 58 28 |

This dictionary detects technical documents, like computer user manuals, white papers, technical publications, etc.

Zscaler supports only the following document types for technical documents: RTF, PDF, MSG, DOC, DOCX, DOCM, DOTX, DOTM, XLS, XLSX, XLSM, XLTM, PPT, PPTX, PPSX, PPTM, POTM, POTX, and IWORK (pages, numbers, and keynote). To detect sensitive content, this dictionary requires at least 1 KB of extracted content from a technical document file.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary detects transportation and motor department documents, like sale or transfer of a vehicle, license forms, driving records, etc.

Zscaler supports only the following document types for transportation and motor department documents: RTF, PDF, MSG, DOC, DOCX, DOCM, DOTX, DOTM, XLS, XLSX, XLSM, XLTM, PPT, PPTX, PPSX, PPTM, POTM, POTX, and IWORK (pages, numbers, and keynote). To detect sensitive content, this dictionary requires at least 1 KB of extracted content from a transportation and motor department document file.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria |
| --- | --- |
| **Low** | This dictionary counts an instance as a violation if the Machine Learning (ML) match score is 50 or more. |
| **Medium** | This dictionary counts an instance as a violation if the ML match score is 70 or more. |
| **High** | This dictionary counts an instance as a violation if the ML match score is 90 or more. |

This dictionary uses phrase matching to detect content related to treatments information. It does not use a checksum.

You can specify an Action to configure how the dictionary evaluates matching treatment names:

- **Count All**: The dictionary counts all matches of the treatment name, including identical treatment names, toward the match count.
- **Count Unique**: The dictionary counts each unique match of the treatment name toward the match counts only once, regardless of how many times the treatment name appears.

This dictionary detects Unique Identification Code (CUI) numbers from Peru.

The popular format for a CUI number is an 8- or 9-digit number using the format NNNNNNNN, NNNNNNNN-C, or NNNNNNNNC, where N is a number (0 to 9) and C is a checksum of either a number (0 to 9) or the letter K.

This dictionary uses the *Mod 11* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the CUI number matches a valid range. The number can be either 8 digits with no checksum or 9 digits with a valid checksum. The CUI number can contain periods or hyphens as delimiters. Multiple periods and hyphens are allowed. | The number formats that can trigger the dictionary are: 42388604; 245004601The number formats that do not trigger the dictionary are: 42388604-21; 1234567 |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The CUI number is in a popular format.; The CUI number is either 8 digits with no checksum or 9 digits with a valid checksum.The CUI number can contain an alphabetical character (A to K) as an ending boundary. | The number formats that can trigger the dictionary are: 42388604-3; 24500460-1; 12345678-KThe number formats that do not trigger the dictionary are: 42388604; 12 345 678 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The CUI number is either 8 digits with no checksum or 9 digits with a valid checksum.; The CUI number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *CUI*, *Codigo Unico Identificacion*, *DNI*, or *Documento Nacional de Identidad*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: Documento Nacional de Identidad 42388604-3; CUI 24500460-1The number formats that do not trigger the dictionary are: DNI 423-886-04; 245004601; 123 456 78K |

This dictionary detects the 13-digit Unique Master Citizen Number.

This dictionary uses the *Mod 11*checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the Unique Master Citizen Number matches a valid range. | The number formats that can trigger the dictionary are: 0407 9894 04655; 04.0798-940 4655; 04 -07/ .989 404...-655A number format like 0407989404651 does not trigger the dictionary (bad checksum). |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The Unique Master Citizen Number is in a popular format. | A number format like 0407989404655 triggers the dictionary. The number formats that do not trigger the dictionary are: 0407 9894 04655; 04.0798-940 4655; 04 -07/ .989 404...-655 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Unique Master Citizen Number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *JMBG*, *ЈМБГ*, *ЕМБГ*, *Jedinstveni matični broj građana*, and *EMŠO*. | A number format like 0407989404655 triggers the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases. The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: 0407 9894 04655; 04.0798-940 4655; 04 -07/ .989 404...-655 |

This dictionary detects Austrian value-added tax (VAT) numbers, which are alphanumeric identifiers used to identify taxable persons (business) or non-taxable legal entities.

This dictionary uses a variation of the *Mod 10* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the VAT number matches a valid range. | The number formats that can trigger the dictionary are: AT U10223006; AT-U10223006; AT.U10223006; AT -. U10223006The number formats that do not trigger the dictionary are: ATU10223007 (invalid checksum); A TU10223006; ATU 10223006; ATU10 223 00 6 |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The VAT number is in a popular format. | The number formats that can trigger the dictionary are: ATU10223006; AT U10223006The number formats that do not trigger the dictionary are: AT U10223006; AT-U10223006; AT.U10223006; AT -. U10223006 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The VAT number is accompanied by phrases such as: *Umsatzsteuer-Identifikationsnummer*, *Ust-Identifikationsnummer*, *umsatzsteuer*, *vat number*, *vat num*, and *vat*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: ATU10223006; AT U10223006The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: AT U10223006; AT-U10223006; AT.U10223006; AT -. U10223006 |

This dictionary detects Belgian value-added tax (VAT) numbers, which are alphanumeric identifiers used to identify taxable persons (business) or non-taxable legal entities.

This dictionary uses the *Mod 97* checksum, which is similar to the Luhn checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the VAT number matches a valid range. | The number formats that can trigger the dictionary are: BE 0776091951; BE-0776091951; BE.0776091951; BE -. 0776091951The number formats that do not trigger the dictionary are: BE0776091952 (invalid checksum); B E0776091951; BE0 776091951; BE077 609 195 1 |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The VAT number is in a popular format. | The number formats that can trigger the dictionary are: BE0776091951; BE 0776091951The number formats that do not trigger the dictionary are: BE 0776091951; BE-0776091951; BE.0776091951; BE -. 0776091951 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The VAT number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *vat number* and *vat num*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: BE0776091951; BE 0776091951The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: BE 0776091951; BE-0776091951; BE.0776091951; BE -. 0776091951 |

This dictionary detects French value-added tax (VAT) numbers, which are alphanumeric identifiers used to identify taxable persons (business) or non-taxable legal entities.

This dictionary uses the *Mod 97* checksum, which is similar to the Luhn checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the VAT number matches a valid range. | The number formats that can trigger the dictionary are: FR 00300076965; FR-00300076965; FR.00300076965; FR -. 00300076965The number formats that do not trigger the dictionary are: FR00300076964 (invalid checksum); F R00300076965; FR0 0300076965; FR003 000 769 65 |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The VAT number is in a popular format. | The number formats that can trigger the dictionary are: FR00300076965; FR 00300076965The number formats that do not trigger the dictionary are: FR 00300076965; FR-00300076965; FR.00300076965; FR -. 00300076965 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The VAT number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *Numéro TVA intracommunautaire*, *TVA intracommunautaire*, *TVA*, and *vat*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: FR00300076965; FR 00300076965The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: FR 00300076965; FR-00300076965; FR.00300076965; FR -. 00300076965 |

This dictionary detects Irish value-added tax (VAT) numbers, which are alphanumeric identifiers used to identify taxable persons (business) or non-taxable legal entities.

This dictionary uses the *Modulo 23* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the VAT number matches a valid range. | The number formats that can trigger the dictionary are: IE 8Z49289F; IE-8Z49289F; IE.8Z49289F; IE -. 8Z49289FThe number formats that do not trigger the dictionary are: IE8Z49289G (bad checksum); I E8Z49289F (doesn't match regex); IE8Z 49289F (doesn't match regex); IE8-Z4-92-89F (doesn't match regex) |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The VAT number is in a popular format. | The number formats that can trigger the dictionary are: IE8Z49289F; IE 8Z49289FThe number formats that do not trigger the dictionary are: IE 8Z49289F; IE-8Z49289F; IE.8Z49289F; IE -. 8Z49289F |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The VAT number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *vat num* and *vat number*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: IE8Z49289F; IE 8Z49289FThe number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: IE 8Z49289F; IE-8Z49289F; IE.8Z49289F; IE -. 8Z49289F |

This dictionary detects German value-added tax (VAT) numbers, which are alphanumeric identifiers used to identify taxable persons (business) or non-taxable legal entities.

This dictionary uses a combination of the *Mod 10* and *Mod 11* checksums.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the VAT number matches a valid range. | The number formats that can trigger the dictionary are: DE 111111125; DE-111111125; DE.111111125; DE -. 111111125The number formats that do not trigger the dictionary are: D E111111125; DE1 11111125; DE 111 111 125 |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The VAT number is in a popular format. | The number formats that can trigger the dictionary are: DE111111125; DE 111111125The number formats that do not trigger the dictionary are: DE 111111125; DE-111111125; DE.111111125; DE -. 111111125 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The VAT number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *mwst*, *mehrwertsteuer identifikationsnummer*, *mehrwertsteuer nummer*, *vat num*, and *vat#*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: DE111111125; DE 111111125The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: DE 111111125; DE-111111125; DE.111111125; DE -. 111111125 |

This dictionary detects Luxembourg value-added tax (VAT) numbers, which are alphanumeric identifiers used to identify taxable persons (business) or non-taxable legal entities.

This dictionary uses the *Mod 89* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the VAT number matches a valid range. | The number formats that can trigger the dictionary are: LU 13669580; LU-13669580; LU.13669580; LU -. 13669580The number formats that do not trigger the dictionary are: LU13669581 (invalid checksum); L U13669580; LU1 3669580; LU136 695 80 |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The VAT number is in a popular format. | The number formats that can trigger the dictionary are: LU13669580; LU 13669580The number formats that do not trigger the dictionary are: LU 13669580; LU-13669580; LU.13669580; LU -. 13669580 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The VAT number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *tva*, *vat num*, and *vat*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: LU13669580; LU 13669580The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: LU 13669580; LU-13669580; LU.13669580; LU -. 13669580 |

This dictionary detects Netherlands value-added tax (VAT) numbers, which are alphanumeric identifiers used to identify taxable persons (business) or non-taxable legal entities.

This dictionary uses the *Mod 11* checksum, which is similar to the Luhn checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Low** | The dictionary counts an instance as a violation if the VAT number matches a valid range. | The number formats that can trigger the dictionary are: NL 123456782B01; NL-123456782B01; NL.123456782B01; NL -. 123456782B01The number formats that do not trigger the dictionary are: NL123456783B01 (invalid checksum); N L123456782B01; NL1 23456782B01; NL123 456 78 2B0 1 |
| **Medium** | The dictionary counts an instance as a violation if: The requirements of Low Confidence are met.; The VAT number is in a popular format. | The number formats that can trigger the dictionary are: NL123456782B01; NL 123456782B01The number formats that do not trigger the dictionary are: NL 123456782B01; NL-123456782B01; NL.123456782B01; NL -. 123456782B01 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The VAT number is accompanied by any of the dictionary’s default or custom High Confidence phrases. For example, *Btw-nummer*, *Btw-num*, *vat num*, and *vat*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: NL123456782B01; NL 123456782B01The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom High Confidence phrases are: NL 123456782B01; NL-123456782B01; NL.123456782B01; NL -. 123456782B01 |

This dictionary detects content related to weapons. It detects weapons such as firearms and other military weapons.

This dictionary does not use a checksum.

You can modify the Confidence Score Threshold. Confidence scores inform the dictionary how high it must raise the bar, or threshold, for identifying violations and triggering them. To learn more, see [Configuring the Confidence Score Threshold.](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence)

This dictionary detects the Kenya Revenue Authority Number, also known as the Tax Registration PIN.

The popular format is an 11-digit alphanumeric code. The first character is a letter followed by a 9-digit number and it ends with a letter.

This dictionary does not use a checksum. The validation of the PIN is based on a fixed letter-digit-letter structure of 11-digits. The PIN is invalid if it has trivial numbers.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if the Kenya tax registration PIN is in a popular format. | The number formats that can trigger the dictionary are: A038527149JThe number formats that do not trigger the dictionary are: B001234567J; A000000000J; A111111111K; A123456789L; A987654321M; A121212121N |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Kenya tax registration PIN is accompanied by any of the dictionary’s default or custom high confidence phrases. For example:KRA PIN; Kenya Revenue Authority; Tax Registration; PIN Number; Taxpayer PIN; Personal Identification Number; PIN Certificate; iTax PIN; Kenya Revenue Authority; KRA; iTax; Commissioner of Domestic Taxes; PIN Certificate; Tax Compliance Certificate; TCC; Acknowledgement Receipt; P9 Form; VAT Certificate; Income Tax; Value Added Tax; VAT; PAYE; Turnover Tax; TOT; Excise Duty; Certificate of Incorporation; CR12; Business Registration; Trading Name | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: KRA PIN A038527149JThe number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: Order number B001234567J; KRA PIN A000000000J (has trivial repeated zeros); KRA PIN A123456789L (has trivial ascending digits); KRA PIN A987654321M (has trivial descending digits) |

This dictionary detects Kenya's National ID number. The popular format is entirely numeric, a 7- to 9-digit number with no spaces or separators.

This dictionary does not use a checksum. The national ID validation is based on the number length and numeric only structure. The dictionary invalidates fake or trivial patterns.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if Kenya's national ID is in a popular format. | The number formats that can trigger the dictionary are: 38527194The number formats that do not trigger the dictionary are: 1111111; 0000000; 1234567; 7654321; 1212121; 111111111; 123456789; 987654321; 121212121 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Kenya's national ID is accompanied by any of the dictionary’s default or custom high confidence phrases. For example, *ID Card No*,*National ID No*,*Holder's ID Number*,*Identification Number*,or *Copy of ID.* | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: Holder's ID Number 38527194The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: Letter-prefixed AB1234567 is not a National ID.; National ID 1111111 has repeated trivial digits |

This dictionary detects Kenya Passport Number.

The popular format is 7-digit to 9-digit character. The first and sometimes the second character is a letter followed by the numbers. For example, BN483726.

This dictionary does not use a checksum. The passport number validation is based on the letter followed by numbers structure and the overall length. The dictionary invalidates fake or trivial patterns.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if the Kenya passport number is in a popular format. | The number formats that can trigger the dictionary are: A3852719; BN483726; EF385271The number formats that do not trigger the dictionary are: 1111111; 0000000; 1234567; 7654321; 1212121; 111111111; 123456789; 987654321; AAAAAAA; ABCDEFG; ZZZZZZZZZ; ABCDEFGHI |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Kenya passport number is accompanied by any of the dictionary’s default or custom high confidence phrases. For example, *Passport No.*, *Nambari ya Pasi*, *Republic of Kenya*, *KEN*, *Passport Holder*, or *Travel Document*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: Travel Document BN483726; Nambari ya Pasi EF385271; KEN CD847295The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: ABC123; A12345678901; Passport 1111111 (has repeated digits); Passport 1234567 (has ascending digits) |

This dictionary detects the Argentina National Identity Document (DNI) number.

There are two popular formats:

- An 8-digit number without delimiters. For example, 67278182.
- An 8-digit number with dot (`.`) as delimiters. For example, 67.278.182.

This dictionary does not use a checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if the Argentina DNI numbers are in a popular format. | The number formats that can trigger the dictionary are: 14262032; 62.971.791The number formats that do not trigger the dictionary are: 629.717.91; 43257187911 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Argentina DNI number is accompanied by any of the dictionary’s default or custom high confidence phrases. For example:documento nacional de identidad; cédula; dni; registro nacional de las persona; registro nacional de las personas; argentina national identity number; documento numero; rnp; nic national registry of persons; documento número | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: dni 14262032; argentina national identity number 62.971.791The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: 629.717.91; 14262032 |

This dictionary detects telephone numbers for Asian countries. There are 12 Asian countries under the predefined parent dictionary and each Asian country is a subdictionary.

The 12 Asian countries are:

- Cambodia
- China
- Hong Kong
- Indonesia
- Japan
- Laos
- Malaysia
- Philippines
- Singapore
- Taiwan
- Thailand
- Vietnam

The popular format is all Asian countries' telephone numbers. For example, +85512-345-678 is Cambodia’s telephone number.

This dictionary does not use a checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if the telephone numbers of the Asian countries' (subdictionary) are in a popular format. | The numbers that can trigger the dictionary when you create an engine with Cambodia and China as a subdictionary are: +85512-345-678 (Cambodia); +86 10 12345678 (China)The number formats that do not trigger the dictionary are: +91 0134-765-497 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The telephone numbers of the Asian countries' (subdictionary) are accompanied by any of the dictionary’s default or custom high confidence phrases. For example, *Cellular number*,*Telephone number*,*Cellular telephone number*,*Phone number*,*Phone#*,*Telephone#*, or*Cellular#*. | The numbers that can trigger the dictionary if accompanied by the dictionary’s high confidence phrases when you create an engine with Cambodia and China as a subdictionary are: Cellular number +85512-345-678 (Cambodia); Cellular number +86 10 12345678 (China)The numbers that do not trigger the dictionary if accompanied by the dictionary’s default or custom high confidence phrases when you create an engine with Cambodia and China as a subdictionary are: +85512-345-678; +86 10 12345678 |

This dictionary detects Cyprus Tax Identification Numbers.

The popular format is an 8-digit number followed by a checksum letter at the end. It has no delimiter. For example, 01234567U.

This dictionary uses the *Mod 26* checksum, which is similar to *Luhn* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if the Cyprus tax identification number is in the popular format. | The number formats that can trigger the dictionary are: 01234567U; 99010203LThe number formats that do not trigger the dictionary are: 012 3456 7U; 012345671; 0123.456.7U |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Cyprus tax identification number is accompanied by any of the dictionary’s default or custom high confidence phrases. For example:vergi kimlik kodu; vergi kimlik numarası; αριθμός φορολογικού μητρώου; κωδικός φορολογικού μητρώου; φορολογική ταυτότητα; φορολογικού κωδικού | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: vergi kimlik kodu 01234567U; vergi kimlik numarası 99010203LThe number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: 01234567U; vergi kimlik numarası 990.102.03L |

This dictionary detects leakage of Latvian Personal Identification Number. The popular format is `DDMMYY-XNNNZ`, an 11-digit number with a hyphen as a delimiter after the first 6 digits where:

- DD = Day of birth (01–31)
- MM = Month of Birth (01–12)
- YY = Last two digits of birth year
- X = Century code
  - 0 for years 1800–1899
  - 1 for years 1900–1999
  - 2 for years 2000–2099
- NNN = Individual birth serial number
- Z = Checksum digit

This dictionary uses the *Weighted Modulo 11* checksum.

For people born after July 1, 2017, checksum validation is not required.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if the Latvian personal ID is in a popular format. | The number formats that can trigger the dictionary are: 010190-10001; 15068512347; 290200-21001The number formats that do not trigger the dictionary are: 290200/21001; 29.02.00.21001 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Latvian personal ID is accompanied by any of the dictionary’s default or custom high confidence phrases. For example:personas kods; Latvijas personas kods; personas kods Latvijā; personas koda numurs; personas koda; Latvian personal code; Latvia personal code; Latvian Personal Code; Latvian personal ID code; Latvia personal identification number; Personas kods:; Personas kods- | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: personas kods; 010190-10001; 15068512347The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: Latvijas personas kods; 010190-10005 (Invalid checksum); 011390-10006 (Valid checksum; incorrect month >12) |

This dictionary detects the Romanian Personal Identification Numbers, also known as the Personal Numerical Code.

The popular format is `S YY MM DD JJ NNN C`, a 13-digit unique identifier (for example, 7991231520017) where:

- S = Gender or Century code (1–9; cannot be 0)
- YY = Birth year (00–99)
- MM = Birth month (01–12)
- DD = Birth day (01–31)
- JJ = County code (01–52 or 99)
- NNN = Individual unquie sequence (000–999)
- C = Checksum digit

This dictionary uses *Mod 11* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if the Romanian personal identification numbers are in a popular format. | The number formats that can trigger the dictionary are: 6010101529990; 7991231520017The number formats that do not trigger the dictionary are: 19605234211411; 19605234211 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Romanian personal identification number is accompanied by any of the dictionary’s default or custom high confidence phrases. For example, *cnp#*, *cnp*,*cod identificare personal*,*cod numeric personal*,*cod unic identificare*,*codnumericpersonal#*, or*codul fiscal nr*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: cnp 6010101529990; cnp# 7991231520017The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: 6010101529990; 19605234211 |

This dictionary detects the Venezuelan Personal Identification Number.

The popular format is an 8-digit number with a period `(.)` as a delimiter. For example, 51.833.451.

The first digit of the personal ID cannot be `0`.

This dictionary does not use a checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if the Venezuelan personal ID are in a popular format. | The number formats that can trigger the dictionary are: 25.618.268; 43.257.181The number formats that do not trigger the dictionary are: 43257181; 25.6182.68 |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Venezuelan personal ID is accompanied by any of the dictionary’s default or custom high confidence phrases. For example, *numero de cédula*,*cédula de identidad*,*cédula única de identidad*, or *cui*. | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: cui 25.618.268; numero de cédula 43.257.181The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: 25.618.268; numero de cédula 432.571.81 |

This dictionary detects Portugal's Social Security Number (SSN).

The popular format is a single 11-digit number with no spaces, dashes, or other separators and the last digit is the checksum. For example, 12345678902.

This dictionary uses the *Mod 10* checksum.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if the Portugal SSN is in a popular format and checksum validation. | The number formats that can trigger the dictionary are: 21345678906; 14378256904; 73829164506; 53124867209; 82461573807; 46039518275; 11122233301The number formats that do not trigger the dictionary are: 12345 678902; 53124867203; 10000000001A |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Portugal SSN is accompanied by any of the dictionary’s default or custom high confidence phrases. For example:nic; portugal bi number; niss; nic#; niss#; número de identificação civil; documento de identidade; número de cartão de cidadão; bilhete de identidade; civil id no; número nacional de identificação; documento de identificação; número bi de portugal; número de identificação de segurança social; número do documento | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: número bi de portugal82461573807; número de identificação segurança so 14378256904The number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: NISS 53124867203; niss# 10000000000 |

This dictionary detects the Czech Republic Personal Identification Number. It is also known as the rodné číslo (birth number).

The popular format is a unique 9- or 10-digit code:

- 9 digits for people born before 1954. For example, YYMMDD/NNN or YYMMDDNNN.
- 10 digits for people born on or after January 1, 1954. For example, YYMMDD/NNNN or YYMMDDNNNN.

where:

- YY = Year of birth
- MM = Month of birth For women, number 50 added to the month's value. For example, the code for January is 51.
- DD = Day of birth
- NNN/NNNN = Individual unique suffix (NNN for a 9-digit code and NNNN for a 10-digit code).

This dictionary only validates checksum for a 10-digit personal ID. If the 10-digit ID is divisible by 11, the checksum is valid.

There is no checksum required for a 9-digit personal ID.

The following table lists the Confidence Score Threshold criteria for this dictionary. You can modify the [Confidence Score Threshold](https://help.zscaler.com/zia/editing-predefined-dlp-dictionaries#confidence).

| Confidence Score | Threshold Criteria | Examples of Data |
| --- | --- | --- |
| **Medium** | The dictionary counts an instance as a violation if the Czech Republic personal ID is in a popular format and the checksum is valid for the 10-digit ID. | The number formats that can trigger the dictionary are: 9082121246 (10-digit); 907112/1235 (10-digit); 515312/123 (9-digit); 407212/123 (9-digit)The number formats that do not trigger the dictionary are: 90 82 121246 (not in popular format); 907112/1234 (10-digit ID, not divisible by 11); 907143/1235 (10-digit ID, incorrect date); 90-71-12/1235 (not in popular format); 40-81-12123 (not in popular format) |
| **High** | The dictionary counts an instance as a violation if: The requirements of Medium Confidence are met.; The Czech Republic personal ID is accompanied by any of the dictionary’s default or custom high confidence phrases. For example:pojištění číslo; personal identification number; tin id; ssn#; identifikační číslo; taxidnumber#; insurance number; tax no; pid#; taxidno#; taxnumber#; identityno; identity number; tin no; birth number; national identification number; czechidno#; identityno#; tax identification no; pid; tax no#; taxno#; personal number; personal id number; rč; ssn; tax id; tax registration number; nationalnumber#; national number; taxid#; social security number; tax number; czech republic id; tin#; personalidnumber#,; průkaz totožnosti; taxnumber osobní identifikační číslo; czechidno; daňové číslo; osobní číslo; unique identification number; rodné číslo; tax identification number; identity no | The number formats that can trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: Need examplesThe number formats that do not trigger the dictionary if accompanied by any of the dictionary’s default or custom high confidence phrases are: Need examples |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-predefined-firewall-filtering-rules","lastmod":"2026-12-02T06:15Z","nid":"1401671"} -->
## Understanding Predefined Firewall Filtering Rules

- Source: https://help.zscaler.com/zia/understanding-predefined-firewall-filtering-rules
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Firewall > Firewall Control > Firewall Filtering > Understanding Predefined Firewall Filtering Rules
- Last modified: 2026-12-02T06:15Z
- Summary: Information on predefined Firewall Filtering rules in the Zscaler service, including Office 365 One Click Rule, Zscaler Proxy Traffic, Block Malicious IPs and Domains, and Block All IPv6 rules.

Zscaler provides a few predefined Firewall Filtering rules on the Firewall Filtering Policy page. These rules are used to allow or block specific types of traffic from your network to the internet. To learn more, see [About Firewall Control](https://help.zscaler.com/zia/about-firewall-control).

Some predefined Firewall Filtering rules are visible only after you enable certain related settings for the first time. For example, the Office 365 One Click Rule is predefined. It appears on the Firewall Filtering Policy page, only after the Enable Microsoft-Recommended One Click Office 365 Configuration option on the Advanced Policy Settings page is enabled for the first time.

Zscaler provides the following predefined Firewall Filtering rules:

- Office 365 One Click Rule
- Zscaler Proxy Traffic
- Block Malicious IPs and Domains
- Block All IPv6

If your organization uses any of the Microsoft 365 applications, you can send all Microsoft 365 traffic from all your locations, including remote user traffic, through the Zscaler service to the Microsoft cloud. Currently, Zscaler has two configuration options to choose from for Microsoft 365 traffic:

- Microsoft-Recommended One Click Microsoft 365 Configuration
- Microsoft 365 One Click Configuration

Microsoft recommends using their preferred configuration because it incorporates [their connectivity principles and recommendations](https://help.zscaler.com/zia/understanding-microsoft-365).

## Microsoft-Recommended One Click Microsoft 365 Configuration

Microsoft strongly recommends that any proxy should transparently forward end user Microsoft 365 traffic to their cloud. Zscaler does not identify all Microsoft 365 application traffic based on IP address and FQDN. It exempts a select list of FQDNs and IP address ranges listed by Microsoft from SSL/TLS Inspection. To learn more, refer to the [Microsoft Technical documentation](https://docs.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-network-connectivity-principles?view=o365-worldwide#new-office-365-endpoint-categories).

The Microsoft-Recommended Microsoft 365 One Click Configuration option allows Zscaler to map several but not all Microsoft IP address ranges and domains for most Microsoft 365 apps listed in [Microsoft 365 URLs and IP Address Ranges](https://support.office.com/en-us/article/Office-365-URLs-and-IP-address-ranges-8548a211-3fe7-47cb-abb1-355ea5aa88a2?ui=en-US&rs=en-US&ad=US&fromAR=1). Zscaler leverages the REST-based web service published by Microsoft to keep this mapping up to date.

Zscaler excludes specific Microsoft-listed FQDNs and IP address ranges from SSL/TLS Inspection, as outlined in the following Microsoft 365 endpoints:

- [Microsoft 365 Worldwide (+GCC)](https://docs.microsoft.com/en-us/microsoft-365/enterprise/urls-and-ip-address-ranges?view=o365-worldwide)
- [Microsoft 365 operated by 21 Vianet](https://docs.microsoft.com/en-us/microsoft-365/enterprise/urls-and-ip-address-ranges-21vianet?view=o365-worldwide)
- [Microsoft 365 U.S. Government DoD](https://docs.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-u-s-government-dod-endpoints?view=o365-worldwide)
- [Microsoft 365 U.S. Government GCC High](https://docs.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-u-s-government-gcc-high-endpoints?view=o365-worldwide)

- Enabling the Microsoft-Recommended Microsoft 365 One Click Configuration
- Effects of Enabling the Microsoft-Recommended Microsoft 365 One Click Configuration

To learn about enabling Microsoft Tenant Restrictions, see [Adding Tenant Profiles](https://help.zscaler.com/zia/adding-tenant-profiles#microsoft-login-services).

Zscaler does not publish the complete list of IP address ranges and FQDNs or wildcard domain names exempted from SSL/TLS Inspection. If further exemptions are required, you can define [SSL/TLS Inspection](https://help.zscaler.com/zia/configuring-ssltls-inspection-policy) rules.

## Microsoft 365 One Click Configuration

The following configuration was built prior to Microsoft's current [connectivity principles and recommendations](https://help.zscaler.com/zia/understanding-microsoft-365). Microsoft advises using the Microsoft-Recommended One Click Office 365 Configuration detailed in the previous section.

With the Office 365 One Click Configuration feature, the Zscaler service automatically configures authentication exemption and decryption exemption rules required for the service to seamlessly support and secure your Microsoft 365 traffic. If this option is enabled, the Zscaler service exempts select Microsoft 365 applications from SSL/TLS Inspection. These exemptions are continuously evaluated based on Zscaler's assessment of risk exposure and to ensure that anything exempted is as specific as possible to the delivery of Microsoft 365 for corporate users and no wider.

Zscaler does not publish the complete list of IP address ranges and FQDNs or wildcard domain names exempted from SSL/TLS Inspection. If further exemptions are required, you can define [SSL/TLS Inspection](https://help.zscaler.com/zia/configuring-ssltls-inspection-policy) rules.

To enable Microsoft365 One Click Configuration:

The **Enable Microsoft-Recommended Office 365 One Click Configuration** option should be disabled.

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console), go to**Internet Access**>**Setting**> **Advanced Settings**.
2. Click **Edit**.
3. Select the **Enable Office 365 One Click Configuration**option.
4. Click **Save** and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).

The **Office 365 One Click Configuration**option should be disabled.

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console), go to**Data Security**>**Inline CASB**> **Advanced Policy Settings**.
2. Click **Edit**.
3. Select **Enable Microsoft-Recommended One Click Office 365 Configuration**.
4. Click **Save** then [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).

If you get an error message after trying to enable this option, this relates to your admin rank. We compare your admin rank to that of two existing custom Firewall and DNS rules with top order. If your admin rank is less than those two ranks, you don't have permission to enable the option.

- The **Office 365 One Click Configuration** option is grayed out.
- The Zscaler service automatically configures authentication exemption for Microsoft domains.
- A predefined **Office 365 One Click Rule** is enabled in the following policies: SSL/TLS Inspection Policy You can modify the Rule Order, Admin Rank, Rule Status, Rule Label, and Description, and choose Evaluate Other Policies (i.e., URL Filtering and Cloud App Control) or Bypass Other Policies under the Do Not Inspect action for this rule and cannot edit other attributes. To learn more, see [Configuring SSL/TLS Inspection Policy](https://help.zscaler.com/zia/configuring-ssltls-inspection-policy).; If Evaluate Other Policies is selected and a block (or similar) rule exists in the URL Filtering policy, Cloud App Control policy, or other policies, then the system allows these rules to match on SSL/TLS bypassed traffic. However, with the SSL/TLS bypass, the policy application is limited due to the lack of decryption. This would mean that subsequent policy action is likely limited to only the domain portion and not the full URL. For example, for the website sample.com/chatBotAI, only sample.com is seen. So, users can access sample.com, and it's classified under IT Services, and do not separate the fact that sample.com/chatBotAI is classified under General AI and ML Applications.
  - Firewall Control Policy
  - DNS Control Policy
  - Cloud App Control Policy
- When Microsoft 365 traffic is sent to the firewall, the service fingerprints the application. All the fingerprinted information is logged and is viewable on the [Microsoft 365 dashboard](https://help.zscaler.com/zia/about-dashboards#o365).
- Zscaler overrides the destination IP address of Microsoft 365 traffic with the closest CDN destination for the Microsoft 365 application and leverages DNS servers at each of our service locations to provide a better user experience and improved application performance.
  - DNS optimization is done automatically when the **Microsoft-Recommended Office 365 One Click Configuration**option is enabled.
  - Microsoft's peering partnership with Zscaler allows for minimal hops into the Microsoft backbone for Microsoft 365 traffic, resulting in a better user experience.
  - Zscaler exempts some IP addresses, FQDNs, or URLs from One Click if they are part of the Default category. Default category endpoints can be treated like regular destinations, which allows customers to apply the appropriate security controls. To learn more about Microsoft categories, refer to the [Microsoft Technical documentation](https://docs.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-network-connectivity-principles?view=o365-worldwide#new-office-365-endpoint-categories).

The rule isn't configurable and can't be deleted. It's automatically created to handle Microsoft 365 traffic through our Firewall module without inspecting the traffic. The rule allows Microsoft 365 traffic whose destination IP address matches Microsoft 365 categories.

- If your admin rank is greater than or equal to that of the Firewall rule with top order, then the rule appears at rule order one with your rank. Going forward, only an admin with an equal or higher rank than yours can edit the rule order.
- If admin rank is disabled, then the rule appears at rule order one with rank 7.

The rule allows DNS traffic destined to Microsoft 365. The rule isn't configurable and can't be deleted, but its rule order can be changed, if necessary.

- If your admin rank is greater than or equal to that of the DNS rule with top order, then the rule appears at rule order one with your rank. Going forward, only an admin with an equal or higher rank than yours can edit the rule order.

A predefined rule is created under each of the following cloud app categories on the [Cloud App Control Policy page](https://help.zscaler.com/zia/about-cloud-app-control):

- **Collaboration & Online Meetings**: The predefined rule in this category allows the Cloud App Control traffic destined to the following Microsoft 365 cloud applications:
  - Yammer
  - SharePoint Online
  - Microsoft Teams
  - Microsoft Sway
- **Productivity and CRM Tools**: The predefined rule in this category allows the Cloud App Control traffic destined to the following Microsoft 365 cloud applications:
  - Common Microsoft 365 Applications
  - Microsoft Dynamics 365
  - Microsoft Delve
  - Microsoft Power BI
  - Microsoft Planner
- **File Sharing**: The predefined rule in this category allows the Cloud App Control traffic destined to the OneDrive cloud application.
- **Hosting Providers**: The predefined rule in this category allows the Cloud App Control traffic destined to the Microsoft Azure cloud application.
- **IT Services**: The predefined rule in this category allows the Cloud App Control traffic destined to the following Microsoft 365 cloud applications:
  - Microsoft Azure AD
  - Microsoft Intune
- **Webmail**: The predefined rule in this category allows the Cloud App Control traffic destined to the Outlook cloud application.

Cascading to URL filtering does not apply to the preceding predefined Cloud App Control policy rules when you enable the Allow Cascading to URL Filtering option on the [Advanced Settings page](https://help.zscaler.com/zia/configuring-advanced-settings). To perform URL cascading for Office 365 One Click, create a new rule with a higher rank than the existing predefined rule and use the cascading feature in that new rule.

The rules aren't configurable and can't be deleted, but their rule orders can be changed, if necessary.

If your admin rank is greater than or equal to that of the Cloud App Control rule with top order, then the rules appear at rule order one with your rank. Going forward, only an admin with an equal or higher rank than yours can edit the rule order.

The rule isn't configurable and can't be deleted. If this rule is enabled, any Microsoft 365 traffic is exempted from SSL/TLS Inspection and other web policies, such as URL Filtering and Cloud App Control. For example, if you created a URL policy to block OneDrive, Sharepoint, etc., it's not applied.

Zscaler Proxy Traffic allows all HTTP Tunnel traffic, such as HTTP CONNECT requests to flow through the Zscaler Firewall engine, without bypassing the Proxy engine. By default, this rule is enabled and has the highest precedence (rule order 1).

Zscaler recommends keeping this rule enabled if your organization uses HTTP CONNECT requests. You can disable it if your organization doesn't use HTTP CONNECT requests.

This Firewall Filtering rule uses certain predefined values for the following attributes:

- **Network Services**: This attributeis preset to **Zscaler Proxy Network Service**. It includes all Zscaler specific web proxy ports and customer-specific DPPC ports.
- **URL Categories**: This attribute is preset to**Zscaler Proxy IPs**. It includes IP addresses owned by Zscaler's service locations, and services such as IP addresses of the Public Service Edge for Internet & SaaS (ZIA) on a cloud and global VIP service, respectively.

Zscaler recommends not to edit the attributes of this rule.

To learn more about the Firewall Filtering rule attributes, see [Configuring the Firewall Filtering Policy](https://help.zscaler.com/zia/configuring-firewall-filtering-policy)

When [IPv6 support is enabled](https://help.zscaler.com/zia/configuring-ipv6-settings) at the organization level, a default Firewall Filtering rule (Block All IPv6) is automatically created to block IPv6 traffic from your organization to any destination through the Zscaler service.

You must edit this Firewall Filtering rule to allow IPv6 traffic through the Zscaler service.

The Block All IPv6 rule is created in an enabled state and has the highest precedence (i.e., top Rule Order) among rules that are assigned an admin rank of 7. By default, this rule blocks traffic from all IPv6 clients, directed to any destination.

The Block All IPv6 rule uses predefined values for the following attributes:

- **Rule Order**: The rule is assigned the top rule order among rules that are assigned an admin rank of 7.
- **Rule Status**: The rule is enabled by default.
- **Action**: The action is set to **Block/Drop**.
- **Logging**: Logging is set to **Aggregate**.

You can modify these attributes to suit your organization's requirements. To learn more about the Firewall Filtering rule attributes, see [Configuring the Firewall Filtering Policy](https://help.zscaler.com/zia/configuring-firewall-filtering-policy).

When IPv6 support is disabled, the Block All IPv6 rule is deleted from the Zscaler Admin Console. The rule is recreated in an enabled state with the Block/Drop action when IPv6 support is enabled again. Therefore, the Block All IPv6 rule exists *only* when IPv6 support is enabled.

This rule blocks traffic in the Zscaler Firewall directed to destinations that are malicious IP addresses or domains (FQDNs) categorized as malicious. By default, this rule is created in an enabled state, with a higher rule order, and the admin can prioritize the rule as needed.

In the event of false positives triggered by this rule, you can either create custom rules using higher ranks or disable the rule.

The Block Malicious IPs and Domains rule uses predefined values for the following attributes. While some of these fields are modifiable by admins to suit their organization’s requirements, other fields are read-only and can only use preset values, indicated as follows:

- **Rule Order**: (Modifiable) By default, the rule is assigned a higher rule order, which can be modified by the admins as needed.
- **Rule Label**: (Modifiable) No default value is set. You can configure a value for this field per requirements.
- **Rule Status**: (Modifiable) The rule is enabled by default.
- **Destination IP Criteria**: (Non-modifiable) URL categories corresponding to malicious IP addresses and domains are configured as the rule criteria.
- **Action**: (Modifiable) Under this section, Logging option is set to **Full Logging** by default. Additionally, if [Traffic Capture is enabled](https://help.zscaler.com/zia/configuring-traffic-capture), the **Capture** option appears. By enabling this option, you can capture blocked traffic and store it in PCAP files for later analysis. To learn more, see [About Traffic Capture Settings](https://help.zscaler.com/zia/about-traffic-capture).

To learn more about the attributes of Firewall Filtering rules, see [Configuring the Firewall Filtering Policy](https://help.zscaler.com/zia/configuring-firewall-filtering-policy).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-private-service-edge-internet-saas","lastmod":"2026-12-02T06:13Z","nid":"1401236"} -->
## Understanding Private Service Edge for Internet & SaaS

- Source: https://help.zscaler.com/zia/understanding-private-service-edge-internet-saas
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > Service Edges > Private Service Edge > Understanding Private Service Edge for Internet & SaaS
- Last modified: 2026-12-02T06:13Z
- Summary: Information on the prerequisites and deployment methods for properly configuring and installing Private Service Edge for Internet & SaaS (ZIA) on the Zscaler cloud.

Zscaler can extend its patented cloud architecture to an organization's premises by providing Private Service Edge for Internet & SaaS (ZIA). Private Service Edge is part of the Zscaler cloud and performs the same service as the [Public Service Edge for Internet & SaaS](https://help.zscaler.com/zia/about-public-service-edges-internet-saas). It includes support for features such as Firewall, Sandbox, and Data Loss Prevention (DLP). It communicates with other nodes in the cloud, such as the Zscaler Central Authority (CA) for user authentication and policy updates, and the cloud routers and Nanolog clusters for logging and reporting.

Zscaler also offers Advanced DLP Private Service Edges as a complementary dedicated hardware role within the Zscaler cloud that you can deploy to provide on-premises support for Private Service Edge customers who also require Advanced DLP product features, such as [Exact Data Match (EDM)](https://help.zscaler.com/zia/about-exact-data-match) and [Indexed Data Match (IDM)](https://help.zscaler.com/zia/about-indexed-document-match). To learn more, see [Understanding Advanced DLP Private Service Edge for Internet & SaaS](https://help.zscaler.com/zia/understanding-advanced-dlp-private-service-edge) and [Installing Advanced DLP Private Service Edge for Internet & SaaS](https://help.zscaler.com/zia/installing-advanced-dlp-private-service-edge).

Private Service Edges are installed in an organization’s service location and are dedicated to the organization’s traffic, but they are managed and maintained by Zscaler Cloud Operations. Zscaler monitors and maintains the Private Service Edges with a near-zero touch from your organization.

You can monitor the health of your Private Service Edges on the ZIA PSE Health Dashboard page if you have a Digital Experience (ZDX) subscription. To learn more, see [Monitoring the ZIA Private Service Edge Dashboard](https://help.zscaler.com/zdx/monitoring-zia-private-service-edge-dashboard).

Zscaler treats Private Service Edge as an extension of the Internet & SaaS service. Even when you install and maintain it on your service location, Private Service Edge is subject to maintenance or alterations, updates, enhancements, additions, or improvements at any time. To learn more, see [Hardware Usage Terms](https://help.zscaler.com/product-usage-terms/hardware-usage-terms-policy).

Private Service Edges typically benefit organizations that have certain geopolitical requirements or those that use applications that require an organization's IP address as the source IP address.

If your organization needs dual-stack IPv6 traffic support, you must provide IPv6 addresses. To learn more about the IPv6 traffic-forwarding mechanisms supported by Internet & SaaS, see [Understanding IPv6 Support](https://help.zscaler.com/zia/understanding-ipv6-support). You must also ensure that the upstream path of your organization's network supports IPv6.

[Image: Diagram showing a Private Service Edge deployment]

Private Service Edge comprises two Zscaler components, Service Edge instances and Zscaler load balancers (LBs). The Service Edge instance processes the following transactions:

- Upload (Request): Transmission of user traffic from the LB instance to the destination.
- Download (Response): Transmission of traffic from the destination to the user.

The LB instance processes the upload transactions from the users evenly across the Service Edge instances. Standard deployments of all the Private Service Edge models consist of integrated LB instances and process upload and download transactions within the same hardware. However, larger deployments require significant upload and download throughput, which requires the Private Service Edge 5 with the Dedicated LB cluster design.

The Private Service Edge is available in both hardware and virtual form. Virtual Service Edge can be deployed on [VMware ESX/ESXi](https://help.zscaler.com/zia/configuring-virtual-service-edge-clusters-internet-saas), [Microsoft Azure](https://help.zscaler.com/zia/configuring-virtual-service-edge-internet-saas-microsoft-azure), [Amazon Web Services (AWS) EC2](https://help.zscaler.com/zia/configuring-virtual-service-edge-internet-saas-amazon-web-services), [Microsoft Hyper-V](https://help.zscaler.com/zia/configuring-virtual-service-edge-internet-saas-microsoft-hyper-v), and [Google Cloud Platform (GCP)](https://help.zscaler.com/zia/configuring-virtual-service-edge-internet-saas-google-cloud-platform). To learn more, see [About Virtual Service Edge for Internet & SaaS](https://help.zscaler.com/zia/about-virtual-service-edges-internet-saas).

The following table shows the details and throughput capabilities of the Private Service Edge hardware platform:

| Cluster Design | Description | Sized for ISP Link Speeds of Download |
| --- | --- | --- |
| Private Service Edge 3 with Integrated LB | An annual subscription to Private Service Edge with 3 Service Edge instances, an integrated LB, and a 1GE network interface. | 1 Gbps |
| Private Service Edge 5 with Integrated LB | An annual subscription to Private Service Edge with 5 Service Edge instances, an integrated LB, and a 10GE network interface. | 2 Gbps |
| Private Service Edge 5 with Dedicated LB | An annual subscription to Private Service Edge with 6 Service Edge instances, a dedicated LB with up to 4 LB instances, and a 10GE network interface. | Greater than 5 Gbps |

The preceding sizing suggestion is based on the assumption that the upload throughput is around 30% of the download throughput. The maximum upload throughput per cluster is limited to 800 Mbps on Private Service Edge 3, 2.5 Gbps on Private Service Edge 5, and 6 Gbps per LB instance on Private Service Edge 5 with Dedicated LB.

## Private Service Edge Architecture

All Private Service Edge cluster designs are built with high availability, resiliency, and scalability in mind. To ensure redundancy, they are deployed with a minimum of N+1 hardware. The LB instances are configured for active-passive fault tolerance and share a virtual IP (VIP) address using Common Address Redundancy Protocol (CARP). All Service Edge instances are active-active behind the cluster VIP address and are automatically removed from the load balancing pool via active health monitoring if an instance or node were to fail.

All traffic destined for the Private Service Edge cluster must be sent to the cluster VIP addresses. The active LB instance listening on behalf of the VIP address then forwards the packet to one of the Service Edge instances in the cluster pool for processing. The Service Edge instance requests the web server, which then responds to the Service Edge instance that processed the original request, which forwards the response directly to the user.

The Zscaler service uses the Direct Server Return (DSR) method of load balancing, so the response doesn't traverse through the LB on the return path.

The following are examples of Private Service Edge cluster designs and their packet flow:

- Private Service Edge 3 with Integrated LB
- Private Service Edge 5 with Integrated LB
- Private Service Edge 5 with Dedicated LB

The following diagram illustrates a cluster of two Private Service Edge 3 servers with a total of two Zscaler LB instances and 6 Service Edge instances that are all connected to the same L2 switching fabric. All traffic sent to the cluster VIP address is forwarded to the active LB instance. For example, a user sends a request to access a web server on the internet. The VIP address sends the request to the active LB instance (LB (A)), which then forwards the request to one of the Service Edge instances (Service Edge 3) on one of the Private Service Edge 3 servers (Private Service Edge 3 (B)) of the cluster. The Service Edge instance makes the request to the web server. The web server then responds to the Service Edge instance that made the request, which forwards the response directly to the user. The Zscaler service uses the DSR method of load balancing, so the response doesn't traverse through the LB.

[Image: Diagram illustrating the request and response traffic flow for Private Service Edge 3]

The following diagram illustrates a cluster of two Private Service Edge 5 servers with a total of two Zscaler LB instances and 10 Service Edge instances that are all connected to the same L2 switching fabric. All traffic sent to the VIP address is forwarded to the active LB instance. For example, a user sends a request to access a web server on the internet. The VIP sends the request to the active LB instance (LB (A)), which then forwards the request to one of the Service Edge instances (Service Edge 1) on one of the Private Service Edge 5 servers (Private Service Edge 5 (B)) of the cluster. The Service Edge instance makes the request to the web server. The web server then responds to the Service Edge instance that made the request, which forwards the response directly to the user. The Zscaler service uses the DSR method of load balancing, so the response doesn't traverse through the LB.

[Image: Diagram illustrating the request and response traffic flow for Private Service Edge 5]

The following diagram illustrates a cluster of 4 Private Service Edge 5 servers and two Zscaler Dedicated LBs with a total of 4 LB instances and 24 Service Edge instances that are all connected to the same L2 switching fabric. All traffic sent to the VIP address is forwarded to an active LB instance, in one of the Dedicated LBs. For example, a user sends a request to access a web server on the internet. The VIP address sends the request to the active LB instance (LB 1), in one of the Dedicated LBs (Dedicated LB (Y)), which then forwards the request to one of the Service Edge instances (Service Edge 1) on one of the Private Service Edge 5 servers (Private Service Edge 5 (A)). The Service Edge instance makes the request to the web server. The web server then responds to the Service Edge instance that made the request, which forwards the response directly to the user. The Zscaler service uses the DSR method of load balancing, so the response doesn't traverse through the LB.

[Image: Diagram illustrating the request and response traffic flow for Private Service Edge 5 with Dedicated LB]

Zscaler does not support standalone Private Service Edge deployments. Each Private Service Edge cluster must have a minimum of two Private Service Edges to ensure redundancy. If dedicated LBs are included in the design, they also must be deployed in a minimum of two.

## Network and IP Address Requirements

Private Service Edge is part of the Zscaler cloud. It communicates with other nodes in the cloud, such as the CA for user authentication and policy updates, and the cloud routers and Nanolog clusters for logging and reporting. Zscaler Cloud Operations also needs remote access to the Private Service Edge for monitoring and maintenance, as well as updates as the cloud expands.

Therefore, Zscaler recommends that an organization deploy the Private Service Edge inside their DMZ and restrict access to Zscaler IP addresses listed in config.zscaler.com/<Zscaler Cloud Name>/zia-sedge. In this scenario, your organization configures your firewall to allow Zscaler cloud communications and remote access to Zscaler Cloud Operations. An organization can deploy a Private Service Edge:

- Inside the DMZ
- Outside the corporate firewall
- Behind the network firewall

The following table shows the IP addresses and switch port requirements for Private Service Edge 3 and Private Service Edge 5 with Integrated LB:

|  | Private Service Edge 3 | Private Service Edge 5 |
| --- | --- | --- |
| Service IP Addresses IPv6 addresses are required only if your organization needs IPv6 traffic to egress their Private Service Edges. | 3 IPv4 and 3 IPv6 addresses per Private Service Edge node | 5 IPv4 and 5 IPv6 addresses per Private Service Edge node |
| Management IP Addresses | 1 | 1 |
| IPMI IP Address | 1 | 1 |
| Integrated LB IP Address | 1 IPv4 and 1 IPv6 address per Private Service Edge node | 1 IPv4 and 1 IPv6 address per Private Service Edge node |
| Virtual IP Address per Cluster | 1 IPv4 and 1 IPv6 address per Private Service Edge node | 1 IPv4 and 1 IPv6 address per Private Service Edge node |
| Switch Ports | 6 x 1GE | 2 x 10GE, 3 x 1GE |

The following table shows the IP addresses and switch port requirements for Private Service Edge 5 with Dedicated LB:

|  | Private Service Edge 5 |
| --- | --- |
| Service IP Addresses IPv6 addresses are required only if your organization needs IPv6 traffic to egress their Private Service Edges. Dedicated LB doesn't require any IPv6 address. | 6 IPv4 and 6 IPv6 addresses per Private Service Edge node |
| LB IP Address | 1:1 mapping of IPv4 and IPv6 addresses, up to 4 IP addresses in total |
| MTS IP Address | 1 |
| Management IP Addresses | 1 |
| IPMI IP Address | 1 |
| Virtual IP Address per Cluster | 1:1 mapping of IPv4 and IPv6 addresses, up to 4 IP addresses in total |
| Switch Ports | 3 x 1GE, up to 8 x 10GE |

These IP addresses must be public. Forwarding IPv6 traffic via the IPv4-based IPSec tunnel requires an additional IPv4 or IPv6 address for each Private Service Edge node. You can also forward IPv6 native traffic to the cluster VIP addresses. To learn more, see [Understanding IPv6 Support](https://help.zscaler.com/zia/understanding-ipv6-support).

If the deployment requires RFC 1918 IP addresses and NAT, the IP addresses for the Private Service Edges must be with 1:1 static NAT to a public IP address. IPv6 is not supported in this type of deployment.

Additionally, you must provide the following network information to Zscaler:

- The gateway address
- The IP addresses of your organization's NTP servers. Otherwise, Zscaler uses public NTP servers.
- The IP addresses of your organization's DNS servers. Otherwise, Zscaler uses public DNS servers.
- The installation location address and contact details

To learn more, see [Deploying Private Service Edge for Internet & SaaS](https://help.zscaler.com/zia/deploying-private-service-edge) and [Installing Private Service Edge for Internet & SaaS](https://help.zscaler.com/zia/installing-private-service-edge).

## Sizing Guidelines

The following table shows the specifications for the available Private Service Edge and Dedicated LB hardware platforms:

|  | Private Service Edge 3 with Integrated LB | Private Service Edge 5 with Integrated LB | Private Service Edge 5 with Dedicated LB |
| --- | --- | --- | --- |
| Number of Service Edge Instances | 3 | 5 | 6 |
| Number of LB Instances | 1 | 1 | Up to 4 |
| Maximum Upload Throughput per Cluster | 800 Mbps | 2.5 Gbps | Up to 24 Gbps |
| Maximum Private Service Edge per Cluster | 3 | 3 | 10 |
| Minimum Private Service Edge per Cluster | 2 | 2 | 2 |
| Dedicated LB per Cluster | N/A | N/A | 2 |
| Network Interface | 1GE | 10GE | 10GE |

For more than 1 Gbps of download throughput, Zscaler recommends deploying Private Service Edges. Any deployment requiring more than 5 Gbps of total throughput must include the Dedicated LB hardware. Contact your Zscaler Sales representative for further details.

Private Service Edge sizing is based on throughput. You must consider both upload and download throughput when sizing a Private Service Edge deployment. If the upload throughput is unknown, 30% of the expected download throughput is considered as upload throughput based on the industry average.

The following is an example of Private Service Edge 3 deployment based on an organization's throughput:

An organization has a service location with a 1GE switch port and requires a network with 800 Mbps of download throughput. In this scenario, the upload throughput required is 240 Mbps, which is 30% of the 800 Mbps download throughput. The total throughput that the Private Service Edge cluster must support is 1.04 Gbps (800 Mbps + 240 Mbps = 1.04 Gbps). Also, the deployment must be on Private Service Edge hardware supporting 1GE network interfaces. To meet these sizing requirements, Zscaler recommends deploying two nodes of Private Service Edge 3 because:

- Private Service Edge 3 is always quoted with N+1 redundancy to meet the Zscaler SLA requirements and ensure service continuity. The two instances of Private Service Edge 3 provide additional support for traffic bursts and redundancy in case of a hardware failure.
- Private Service Edge 3 cluster handles up to 1.2 Gbps of download throughput and 2 Gbps of total throughput.
- Private Service Edge 3 hardware supports 1GE network interfaces.

The following is an example of Private Service Edge 5 deployment based on an organization's throughput:

An organization has a service location with a 10GE switch port and requires a network with 1.8 Gbps of download throughput. In this scenario, the upload throughput required is 540 Mbps, which is 30% of the 1.8 Gbps download throughput. The total throughput that the Private Service Edge cluster must support is 2.34 Gbps (1.8 Gbps + 540 Mbps = 2.34 Gbps). Also, the deployment must be on Private Service Edge hardware supporting 10GE network interfaces. To meet these sizing requirements, Zscaler recommends deploying two nodes of Private Service Edge 5 because:

- Private Service Edge 5 is always quoted with N+1 redundancy to meet the Zscaler SLA requirements and ensure service continuity. The two instances of Private Service Edge 5 provide additional support for traffic bursts and redundancy in case of a hardware failure.
- Private Service Edge 5 cluster services up to a maximum of 3.9 Gbps of download throughput and 5 Gbps of total throughput.
- Private Service Edge 5 hardware supports 10GE network interfaces.

SFPs are not shipped with the server. To learn more about the SFP requirements, refer to the [Intel product support](https://www.intel.com/content/www/us/en/support/articles/000007045/ethernet-products/700-series-network-adapters-up-to-40gbe.html) page.

The following table shows the Private Service Edge deployment options for other sizing requirements:

| Required Download Throughput | Required Upload Throughput | Total Throughput | Deployment Options |
| --- | --- | --- | --- |
| 560 Mbps | 170 Mbps | 730 Mbps | 2 x Private Service Edge 3 |
| 700 Mbps | 210 Mbps | 1 Gbps | 2 x Private Service Edge 3 |
| 1 Gbps | 300 Mbps | 1.3 Gbps | 2 x Private Service Edge 3 |
| 1.75 Gbps | 525 Mbps | 2.27 Gbps | 2 x Private Service Edge 5 |
| 2.45 Gbps | 735 Mbps | 3.18 Gbps | 3 x Private Service Edge 5 |
| 3.5 Gbps | 1.05 Gbps | 4.55 Gbps | 3 x Private Service Edge 5 |

For more than 1 Gbps of download throughput, Zscaler recommends deploying Private Service Edge 5. Any deployment requiring more than 5 Gbps of total throughput must be reviewed by Zscaler Cloud Operations.

## Locations for Private Service Edges

Adding a [location](https://help.zscaler.com/zia/configuring-locations) to a Private Service Edge cluster allows you to:

- View, categorize, and generate reports of transaction logs for their clusters.
- Manage various settings (Authentication settings, IP Surrogacy settings, XFF consumption, and Location group settings for SSL inspection & web filtering policies).
- Map traffic and enforcement in a NAT environment.

However, creating a new location for the Private Service Edges can make the cluster an open proxy, as the CA doesn't have an automatic link between the newly created Private Service Edge locations and your organization's actual Private Service Edge clusters. If you choose to make the Private Service Edge a part of a location, then here are a few best practices:

- Use the Static IP addresses provisioned by you in the Zscaler Admin Console for the locations. One Static IP address per cluster.
- The public IP must be owned by your organization and must not be in use or assigned in any way to the Private Service Edge cluster.
- Share your organization's known traffic forwarding ranges for the allowlist with Zscaler.
- Contact Zscaler Support to ensure the locations are mapped to the Private Service Edges. Zscaler adds the location IP address and known traffic forwarding ranges to all the Private Service Edge instances for the respective cluster.

Zscaler Support ensures that the Private Service Edge cluster is not an open proxy by configuring the location IP address and adding your organization's known traffic forwarding ranges, so that only your organization's traffic is mapped to the respective Private Service Edge location policies. Any traffic not coming from your organization's allowlist is treated as a remote user and forced to authenticate.

There can be disruption in service while Zscaler maps the location to their Private Service Edges, and you must follow standard Network Operations Center (NOC) change protocols if the cluster is already in production.

## Deployable Locations

Zscaler can deploy Private Service Edges in locations that meet the following requirements:

Lower bandwidths can be considered as exceptions.

- Locations with certain geopolitical requirements and regulations.
- Locations that experience high latency when connecting to Public Service Edges.
- Applications that require an organization's IP address as the source IP address.
- Users who need to see localized content.
- Organizations and locations where the overall upload throughput traffic is beyond 1 Gbps or download throughput traffic is beyond 2 Gbps.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-provisioning-authenticating-users","lastmod":"2026-08-07T13:04Z","nid":"1399496"} -->
## Understanding User Provisioning and Authentication

- Source: https://help.zscaler.com/zia/understanding-provisioning-authenticating-users
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Authentication & Administration > User Management & Authentication Settings > Understanding User Provisioning and Authentication
- Last modified: 2026-08-07T13:04Z
- Summary: Information on provisioning and authenticating users for the Zscaler service.

The Zscaler service can enforce web and firewall policies by [location](https://help.zscaler.com/zia/about-locations), [department](https://help.zscaler.com/zia/about-departments), [group](https://help.zscaler.com/zia/about-groups), and [user](https://help.zscaler.com/authentication-service/about-users), and it can track internet usage by location, department, and user. To leverage the ability to enforce granular policies and the [reporting capabilities](https://help.zscaler.com/zia/about-interactive-reports) of the Zscaler service, provisioning and authenticating users are required. Provisioning must be done first and involves uploading users, groups, and departments to the service database. Enabling authentication allows the Zscaler service to identify the traffic that it receives so it can enforce the configured location, department, group and user policies, as well as provide user and department logging and reporting.

When a user from an organization with Zscaler deployed opens a browser and sends an HTTP request to a site, the request is redirected to the nearest Zscaler gateway, the Public Service Edge for Internet & SaaS (ZIA). The Public Service Edge first checks if the request is from a location defined in the Zscaler Admin Console (that is, a known location), or from a location that was not configured on the Zscaler Admin Console (that is, an unknown location).

When the Zscaler service receives traffic from a known location or at a [dedicated proxy port](https://help.zscaler.com/zia/configuring-dedicated-proxy-ports) that is associated with a location, the service automatically applies the location's policies and tracks internet activity by location. In order to leverage granular department, group, and user policies as well as enable the ability to track usage trends by department and user, an organization must provision its users and enable authentication.

If [authentication is disabled](https://help.zscaler.com/zia/configuring-locations#EnforceAuthentication) for a known location, users are able to access any website, unless there are location-based category or website block policies configured. Also, if users are coming through a location with an unregistered domain, the service still knows the location because the IP address is registered with Zscaler. So, location-based policies are still applied to these users. However, the service does not know who the users are and to which domain they belong to because authentication is disabled. Yet, in some deployments from known locations, by mapping a user to a private IP address, Zscaler can apply the user's policies instead of the location's policies to traffic that it cannot authenticate. This is known as a Surrogate IP. To learn more about this, including how to enable it, see [Understanding Surrogate IP](https://help.zscaler.com/zia/understanding-surrogate-ip).

When the Zscaler service receives traffic from a location that it cannot identify, it automatically requires users to authenticate themselves because it cannot associate the traffic with a location. In this case, users must be provisioned on the service so it can successfully authenticate them, apply the appropriate department, group, and user policies, and track internet usage.

The following sections provide additional information on provisioning and authenticating users:

- About Provisioning
- Authenticating Users from Known Locations
- Authenticating Users from Unknown Locations

Provisioning involves uploading user, group, and department information to the Zscaler service database. The Zscaler service supports various provisioning mechanisms, as described in [Choosing Provisioning and Authentication Methods](https://help.zscaler.com/zia/choosing-provisioning-and-authentication-methods). Following guidelines apply when provisioning users, groups, and departments:

- Users: Users can be included as criteria in policies, and in reports and analytics as well. The user ID must be in the form of an email address. It does not have to be a valid email address, but it must be unique, and its domain must belong to the organization.
- Groups: Groups can be included as criteria in policies in order to control access. For example, you can define groups and policies based on the apps that users are allowed to access. You could create a facebook-users group and a twitter-users group, define a policy that allows access to Facebook and apply it to the facebook-users group, then define another policy that allows access to Twitter and apply it to the twitter-users group. Depending on their business needs, the users could belong to one or both groups. A user can belong to up to 128 groups.
- Departments: Like users, departments can be included as criteria in policies, and in reports and analytics as well. Therefore, consider your reporting needs when defining departments in the Zscaler service. Ensure that the departments are structured correctly so that you get the correct department-based reports. Unlike groups, a user can belong to only one department. The service tracks usage at the user-level. If a user belonged to multiple departments, then they would be reported upon multiple times. Additionally, using [role-based administration](https://help.zscaler.com/zia/how-do-i-configure-role-based-administration), administrators can have control over a set of users in a department. When you set up administrators, you can define their scope by department. However, if users belong to more than one department, this can cause conflicts.

The following diagram illustrates how Public Service Edges handle HTTP traffic from known locations:

[Image: Authenticating Users from Known Locations Diagram]

1. Authentication is always enabled for dedicated proxy ports. To learn more, see [Configuring Dedicated Proxy Ports](https://help.zscaler.com/zia/configuring-dedicated-proxy-ports).
2. For traffic from unknown locations, the Zscaler service always enforces Kerberos authentication on all explicitly forwarded traffic it receives on port 8800.
3. For example, when applications don't support cookies or when an unknown user agent is used.
4. To learn how to enable IP surrogacy, see [Understanding Surrogate IP](https://help.zscaler.com/zia/understanding-surrogate-ip).
5. To learn more, see [Understanding SAML](https://help.zscaler.com/zia/understanding-saml).
6. To learn about authentication and provisioning, see [Choosing Provisioning and Authentication Methods](https://help.zscaler.com/zia/choosing-provisioning-and-authentication-methods).

The following diagram illustrates how Public Service Edges handle HTTP traffic from locations that are not configured on the Zscaler service:

[Image: Authenticating Users from Unknown Locations]

1. To learn more about dedicated proxy ports, see [Configuring Dedicated Proxy Ports](https://help.zscaler.com/zia/configuring-dedicated-proxy-ports).
2. For example, when applications don't support cookies or when an unknown user agent is used.
3. To learn more about authentication methods, see [Choosing Provisioning and Authentication Methods](https://help.zscaler.com/zia/choosing-provisioning-and-authentication-methods).
4. As shown in the diagrams, the Zscaler service uses cookies to determine whether a user has been authenticated. To learn more about cookies, see [About Zscaler Cookies](https://help.zscaler.com/zia/about-zscaler-cookies).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-proxy-mode","lastmod":"2026-05-21T21:06Z","nid":"1398836"} -->
## Understanding Proxy Mode

- Source: https://help.zscaler.com/zia/understanding-proxy-mode
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > Understanding Proxy Mode
- Last modified: 2026-05-21T21:06Z
- Summary: Information on proxy modes that are supported by Zscaler service for traffic forwarding.

You can use Explicit proxy mode or Transparent proxy mode to forward your traffic to the Zscaler service.

## Explicit Mode

In Explicit mode, a browser is configured to send its traffic directly to a Public Service Edge for Internet & SaaS (ZIA). The user either manually configures the browser’s settings or configures the browser to use a [PAC file](https://help.zscaler.com/zia/understanding-pac-file) to send traffic to a Service Edge. When the browser sends an HTTPS request, it inserts the Service Edge IP address as the destination IP address in the IP header and sends the HTTP CONNECT method request directly to the Service Edge, before it initiates the SSL handshake.

The CONNECT request includes the requested domain, as shown in the following command, allowing the Zscaler service to immediately identify the destination host.

```
HTTP      270 CONNECT mail.google.com:443 HTTP/1.1
```

## Transparent Mode

In Transparent mode, the browser is not configured to send traffic to a Service Edge. Instead, the traffic is directed to a Service Edge through some other means, such as a [GRE](https://help.zscaler.com/zia/configuring-gre-tunnels) or [IPSec](https://help.zscaler.com/zia/configuring-ipsec-vpn-tunnel) tunnel configured at your organization’s egress router. In this case, the destination IP address in the IP header of the request contains the IP address of the destination server.

The Service Edge identifies the destination host in one of the following ways:

- Using the Server Name Indication (SNI) extension if the initial HTTPS request (client hello) includes SNI, which is an extension to the TLS protocol. The SNI includes the requested hostname. See image. Most browsers use SNI when a server uses a common certificate for multiple sites. For example, a Service Edge might use SNI to apply a policy to block traffic to drive.google.com, but allow traffic to mail.google.com and google.com. All sites use a common *.google.com certificate.
- Using the server certificate sent by the destination server during the SSL handshake, if the HTTPS request does not include the SNI extension.

[Image: The HTTPS request that includes the Server Name Indication extension for transparent mode]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-public-service-edges-internet-saas","lastmod":"2026-12-02T06:15Z","nid":"1401041"} -->
## Understanding Public Service Edges for Internet & SaaS

- Source: https://help.zscaler.com/zia/understanding-public-service-edges-internet-saas
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > Service Edges > Public Service Edge > Understanding Public Service Edges for Internet & SaaS
- Last modified: 2026-12-02T06:15Z
- Summary: Information on Public Service Edges for Internet & SaaS, an integral part of the Zscaler cloud.

A key component of the Zscaler cloud, Public Service Edges for Internet & SaaS (ZIA) are full-featured secure internet gateways that provide integrated internet security. They inspect all web traffic bidirectionally for malware and enforce security, compliance, and firewall policies. Each Public Service Edge has two main modules for inspecting traffic and applying policies: a web module and a firewall module. To learn more about how Public Service Edges apply policy, see [Understanding Policy Enforcement](https://help.zscaler.com/zia/understanding-policy-enforcement).

Public Service Edges are deployed in Zscaler service locations around the world and can handle hundreds of thousands of concurrent users with millions of concurrent sessions. Because of this, regardless of where your users are, they can access the internet from any device and the Public Service Edges protect their traffic and apply your corporate policies. Except for sandboxing, all inspection engines run within the Public Service Edge.

Public Service Edges have significant fault tolerance capabilities. They are deployed in active-active mode to ensure availability and redundancy, and Zscaler monitors and maintains its Public Service Edges to ensure continuous availability.

Customer traffic is not passed to any other component within the Zscaler infrastructure, and Public Service Edges never store any data to disk. Packet data is held in memory for inspection and then, based on policy, is either forwarded or dropped. Log data generated for every transaction is compressed, tokenized, and exported over secure TLS connections to Log Routers that direct the logs to the Nanolog cluster, hosted in the appropriate geographical region, for each organization. Further, Public Service Edges are all located in Zscaler service locations, which provide the highest level of data privacy and network security.

Zscaler typically recommends that organizations forward traffic to the Public Service Edges in the Zscaler cloud. However, there are occasionally times when a Public Service Edge is not the right choice. To learn more about alternatives, see [Understanding Private Service Edge for Internet & SaaS](https://help.zscaler.com/zia/understanding-private-service-edge) and [About Virtual Service Edges for Internet & SaaS](https://help.zscaler.com/zia/about-virtual-service-edges-internet-saas).

Zscaler has also configured several Global (or Ghost) Public Service Edges across its clouds. These are dummy addresses known by every Public Service Edge that can be used in no default route environments. To learn more, see [About Global Public Service Edges for Internet & SaaS](https://help.zscaler.com/zia/about-global-public-service-edges).

[Image: Diagram showing Public Service Edges in the Zscaler cloud architecture]

## Public Service Edges and the Central Authority

The Zscaler Central Authority (CA) hosts all customer policy and configuration settings. It monitors the cloud and provides a central location for software and database updates, and threat intelligence. To learn more about its function in the Zscaler architecture, see [Understanding Zscaler Cloud Architecture for Internet & SaaS](https://help.zscaler.com/zia/understanding-zscaler-cloud-architecture).

Given the multi-tenant Zscaler architecture, the CA is redundant and backed up in multiple different Zscaler service locations. Public Service Edges establish a persistent connection to the CA in order to download all policy configurations. When a new user connects to a Public Service Edge, a policy request is sent to the CA through this connection. The CA then calculates the policies that apply to that user and sends the policy to the Public Service Edge as a highly compressed bitmap.

After it's downloaded, your policy is cached until a policy change is made in the Zscaler Admin Console. When this happens, all of your organization's cached policies are purged and the Public Service Edge requests the new policy when the user next makes a request. Because the Zscaler cloud “heartbeats” every second, all nodes are informed when there is a policy change. Any Public Service Edge can then pull the change in policy when it sees a new request from your organization. For your users, this means that no matter where they are, they use the new policy when they next connect to the Public Service Edge.

If there is a network failure or any other event that prevents the Public Service Edge from reaching or downloading the configuration from the CA, the Public Service Edge immediately switches to Safe mode. In Safe mode, Public Service Edges enforce all cached policies and log user access for user and location configurations (this information is already available in the cache). The node attempts to re-establish a connection to the CA every second. As soon as a healthy connection is restored, the node moves out of Safe mode.

While running in Safe mode, full security inspection is enforced. When a request is made for which the Zscaler service cannot download the user or location policy, a default URL policy is applied. This default policy blocks access to all URLs in the Legal Liability URL Category. To learn more about what's included in the Legal Liability category, see [About URL Categories](https://help.zscaler.com/zia/about-url-categories). No authentication is requested when running in this mode.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-saas-security-posture-management-policy","lastmod":"2026-09-17T07:38Z","nid":"1486721"} -->
## Understanding the SaaS Security Posture Management Policy

- Source: https://help.zscaler.com/zia/understanding-saas-security-posture-management-policy
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > SaaS Security > Posture Management > Posture Management - Essentials > Understanding the SaaS Security Posture Management Policy
- Last modified: 2026-09-17T07:38Z
- Summary: Information on SaaS Security Posture Management (SSPM) and how to view the SSPM policies.

SaaS Security Posture Management (SSPM) refers to the practice of systematically assessing, monitoring, and improving the security posture of SaaS applications within an organization. It is a collection of recommended security policies that are enabled for your business requirements.

These policies are included in the [SaaS Security Posture Report](https://help.zscaler.com/zia/saas-security-posture-report) that provides you with the evaluation of the enabled policies against your organization's security posture. By default, all the policies are enabled. You can disable or re-enable any of the supported policies. The disabled policies are not evaluated in the subsequent scans. To learn more about the SSPM policy statuses, see [Viewing and Managing the Supported SSPM Policies](https://help.zscaler.com/zia/viewing-and-managing-supported-sspm-policies) and [SaaS Security Posture Report](https://help.zscaler.com/zia/saas-security-posture-report).

SSPM is a vital function for any organization. Enabling SSPM provides the following advantages:

- Data Protection: SaaS applications often handle sensitive data, including customer information, financial data, and intellectual property. Ensuring a robust security posture helps protect this data from unauthorized access, breaches, and data loss.
- Compliance Requirements: Many industries are subject to strict regulatory requirements for data security and privacy (e.g., GDPR, HIPAA). Maintaining a strong security posture helps organizations comply with these regulations, avoiding penalties, legal issues, and damage to organizational reputation.
- Risk Mitigation: Identifying and addressing vulnerabilities within SaaS applications reduce the risk of security incidents, such as data breaches, malware infections, or insider threats.
- Visibility and Control: Security posture management provides visibility into the security status of SaaS applications, allowing organizations to monitor for anomalies, enforce security policies, and take proactive measures to address potential threats or vulnerabilities.

The SaaS Security Posture Management page shows you a list of all predefined policies for the chosen SaaS application and the tenant. You can also search for a specific policy using the Search bar.

See image.

You can configure SSPM while onboarding tenants for the following SaaS applications:

- Bitbucket
- Confluence
- GitHub
- Google Workspace
- Jira
- Microsoft 365
- Okta
- Salesforce
- ServiceNow

[Image: SSPM page displaying policies]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-saas-security-scan-schedules","lastmod":"2026-08-27T00:12Z","nid":"1401631"} -->
## Understanding SaaS Security Scan Schedules

- Source: https://help.zscaler.com/zia/understanding-saas-security-scan-schedules
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > SaaS Security > Data at Rest Scanning Policies > Understanding SaaS Security Scan Schedules
- Last modified: 2026-08-27T00:12Z
- Summary: Information about the Zscaler SaaS Security API scan schedules, including how to configure and use them.

This article provides information about [SaaS Security Scan Schedules](https://help.zscaler.com/zia/about-saas-security-api-scan-configuration), including how to configure and use them.

## About Active and Historical Data

When a SaaS Security scan inspects content, it uses a specific date to determine how much data is considered active or historical. The date that a scan uses depends on if you're starting the scan or if you're modifying the policy for a running scan.

- Starting a Stopped Scan
- Modifying the Policy for a Running Scan

## Configuring a Scan to Inspect Historical Data

When you start a configured scan, it automatically inspects active content continuously. To inspect historical content, you must configure the amount of content the scan inspects. You can inspect historical data from up to 6 years ago. For example, if you start the historical scan for data from May 1, 2024, the retro scan date that you can set would be from May 1, 2018.

You can add a scan with the following configurations:

- Inspect All Historical Content
- Inspect Historical Content Within a Specific Time Frame
- Ignore All Historical Content

To learn more, see [Configuring SaaS Security Scan Schedules](https://help.zscaler.com/zia/configuring-saas-security-api-scan-schedules).

## Stopping a SaaS Security Scan

From the [SaaS Security Scan Configuration page](https://help.zscaler.com/zia/about-saas-security-api-scan-configuration), you can start and stop the scan. Stopping a scan causes it to flush its processing queue. If you stop the scan, you must use one of the following options to start it again:

- Configure the scan to inspect all historical data and the scan processes all data from the beginning. This might result in duplicate results for data that the scan has already inspected.
- First, analyze your [SaaS Security Insights logs](https://help.zscaler.com/zia/saas-security-insights-logs) to find when the scan stopped processing your historical data. Next, configure the scan to inspect data starting from that date, so it ignores already processed data.

When you start a scan, the scan uses its start date to determine how much data is considered active or historic. Active content is any content created, modified, sent, or received after the scan’s start date. Only inactive content created, modified, sent, or received before this date is historical content.

For example, you create a Data Loss Prevention (DLP) policy rule for a file sharing tenant on May 1, 2021, and then start the scan for the rule on the same day. All files created or modified after May 1, 2021 are active data files. All files created or modified before this date are historic data files. If a historic data file is modified after this date, it’s considered active.

[Image: A SaaS Security API scan using its start date to determine which data files are active or historic.]

If you start a scan on a date later than a policy rule’s creation date, the scan still uses its start date. For example, instead of May 1, 2021, you start the scan on July 1, 2021. The scan uses July 1, 2021 to determine which data files are active or historic.

[Image: A SaaS Security API scan using a later start date to determine which data files are active or historic.]

When a scan is running, you can still add a new policy rule, edit an existing rule, or delete an existing rule. If you add a new policy rule or edit an existing policy rule while the scan is on, the scan uses this new date to determine how much data is considered active or historic.

Deleting a policy rule does not change the date the scan uses for active and historical data.

Active content is any content created, modified, sent, or received after the new date. Only inactive content created, modified, sent, or received before this date is historical content. The new or edited rule does not apply to the content that the scan already processed, and therefore this content is considered historical data.

For example, you create and start a scan for a file sharing tenant on April 1, 2021. On July 1, 2021, you add a new rule to the scan. All files created or modified after July 1, 2021 are active data files. Any files created or modified before July 1, 2021 are historic data files. Any content the scan processed between April 1, 2021 and July 1, 2021 is considered historical content. If a historic data file is modified after this date, it's considered active.

[Image: A SaaS Security API scan using the policy date to determine which data files are active or historic.]

To inspect all historical content, select the **All Data**option when [configuring a scan](https://help.zscaler.com/zia/configuring-saas-security-api-scan-schedules).

For example, you create and start a scan for a file sharing tenant on May 1, 2021. The scan inspects any historic data files created or modified before May 1, 2021. When the scan processes historic data files, the scan continuously inspects active data files at the same time. All the SaaS application tenants support inspecting the historical data and support both DLP and Malware scanning. The DLP and Malware scan actions depend on the selected application. Report action for DLP and malware remain same across all tenants, but other actions such as remove, quarantine, remove collaborators, etc. change based on the selected tenant for each application.

[Image: A SaaS Security API scan configured to inspect all historic data files.]

To inspect historical content within a specific time frame, select the **Data Created or Modified After**option and select the starting date of the time frame when [configuring a scan](https://help.zscaler.com/zia/configuring-saas-security-api-scan-schedules). This allows you to narrow down the amount of historical content the scan inspects. All the SaaS application tenants support inspecting the historical data within a specific time frame and support both DLP and Malware scanning. The DLP and Malware scan actions depend on the selected application. Report action for DLP and malware remain same across all tenants, but other actions such as remove, quarantine, remove collaborators, etc. change based on the selected tenant for each application.

For example, you create and start a scan for a file sharing tenant on May 1, 2021. For the scan, you select February 1, 2021 as the starting date of the time frame. The scan inspects any historic data files created or modified between February 1, 2021 to May 1, 2021. When the scan processes historic data files, the scan continuously inspects active data files at the same time. Another example includes, when you select January 1, 2024 as the date to start scanning from that date until today, any data present before January 1, 2024 is not scanned.

[Image: A SaaS Security API scan configured to inspect historic data files within a time frame.]

To ignore all historical content, select the **New Data Only**option when [configuring a scan](https://help.zscaler.com/zia/configuring-saas-security-api-scan-schedules). When you start the scan, the scan only inspects active data.

For example, you create and start a scan for a file sharing tenant on May 1, 2021. The scan ignores all historic data files created or modified before May 1, 2021. The scan continuously inspects active data files.

[Image: A SaaS Security API scan configured to ignore all historic data files.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-saas-security-supported-capabilities","lastmod":"2026-11-22T23:30Z","nid":"1529918"} -->
## Understanding SaaS Security Supported Capabilities

- Source: https://help.zscaler.com/zia/understanding-saas-security-supported-capabilities
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > SaaS Security > SaaS Application Tenants > Understanding SaaS Security Supported Capabilities
- Last modified: 2026-11-22T23:30Z
- Summary: Information on the supported administrative capabilities and actions for all SaaS Security apps.

This article lists the supported administrative capabilities and actions for all SaaS Security applications:

## Administrative Capabilities

The following is a list of supported administrative capabilities for SaaS Security applications:

- Collaboration Apps
- File Share Apps
- Public Cloud Storage
- Source Code Repository
- Email
- CRM
- ITSM
- Gen AI

## Actions

The following is a list of supported actions for SaaS Security applications:

- Collaboration Apps
- File Share Apps
- Public Cloud Storage
- Source Code Repository
- Email
- CRM
- ITSM
- Gen AI

## Activities

Activities is currently not supported for the Smartsheet application.

The following is a list of supported activities for SaaS Security applications:

- Collaboration Apps
- File Share Apps Apps
- Public Cloud Storage Apps
- Source Code Repository Apps
- Email Apps
- CRM Apps
- ITSM Apps
- Gen AI Apps

| Application | Onboarding Privileges | Webhooks | Historical Scan | Malware Support | Incident Management (Workflow Automation) | Activity Alerts and Monitoring | Licensing |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Zoom | Owner | Supported | 1 month | Supported | Supported | Supported | Zoom Pro or above |
| MS Teams | Admin, Teams, and SharePoint Admin | Supported | 6 months | Supported | Supported | Supported | Min - Microsoft 365 Business Standard with Teams Activity Report would work if Audit (Standard) is bundled Works with E3 and E5 also |
| Slack | Org Admin | Not Supported | 6 years | Supported | Supported | Supported | Slack Enterprise Grid |
| Cisco Webex | Admin | Supported | 15 days | Supported | Supported | Supported | Webex calling License, Webex Real Time Support : Webex Pro License |

| Application | Onboarding Privileges | Webhooks | Historical Scan | Malware Support | Incident Management (Workflow Automation) | Activity Alerts and Monitoring | Licensing |
| --- | --- | --- | --- | --- | --- | --- | --- |
| OneDrive | Global Admin, SharePoint Admin | Supported | 6 years | Supported | Supported | Supported | Min - Microsoft 365 Business Standard with Teams Activity Report would work if Audit (Standard) is bundled Works with E3 and E5 also |
| SharePoint | Global Admin, SharePoint Admin | Supported | 6 years | Supported | Supported | Supported | Min - Microsoft 365 Business Standard with Teams Activity Report would work if Audit (Standard) is bundled Works with E3 and E5 also |
| Google Drive | Super Admin, Custom Role Admin (check custom connector) | Supported | 6 years | Supported | Supported | Supported | Google Enterprise or above |
| Box | Admin | Not Supported | 1 year | Supported | Supported | Supported | Box Enterprise License |
| ShareFile | Admin | Not Supported | 4 years | Supported | Supported | Supported | ShareFile Enterprise Industry License |
| Smartsheet | Admin | Not Supported | 30 days | Supported | Supported | Supported (Alerts and Monitoring only) | Smartsheet Enterprise with event reporting plugin |
| Confluence | Admin | Supported | 5 years | Supported | Supported | Supported | Confluence Enterprise |
| Dropbox | Admin | Supported | 5 years | Supported | Supported | Supported | Dropbox Enterprise |

| Application | Onboarding Privileges | Webhooks | Historical Scan | Malware Support | Incident Management (Workflow Automation) | Activity Alerts and Monitoring | Licensing |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Amazon S3 Bucket | Admin | Supported | 1 year | Supported | Supported | Supported | Free Tier and above |
| Azure Storage Account | Storage Account Contributions | Not Supported | 1 year | Supported | Supported | Supported | Pay as you go |
| GCP | Org Admin | Supported | 1 year | Supported | Supported | Supported | Free Tier and above |

| Application | Onboarding Privileges | Webhooks | Historical Scan | Malware Support | Incident Management (Workflow Automation) | Activity Alerts and Monitoring | Licensing |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GitHub | Admin | Not Supported | 5 years | Supported | Supported | Supported | GitHub Enterprise Cloud |
| GitLab | Admin | Supported | 5 years | Supported | Supported | Supported | GitLab Premium License |
| Bitbucket | Admin | Supported | 5 years | Supported | Supported | Supported | Bitbucket Premium License |

| Application | Onboarding Privileges | Webhooks | Historical Scan | Malware Support | Incident Management (Workflow Automation) | Activity Alerts and Monitoring | Licensing |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Exchange | Admin, Exchange Admin | Supported | 6 years | Supported | Supported | Supported | Min - Microsoft 365 Business Standard with Exchange Works with E3 and E5 |
| Gmail | Super Admin, Custom Role | Supported | 6 years | Supported | Supported | Supported | Google Enterprise or Above |

| Application | Onboarding Privileges | Webhooks | Historical Scan | Malware Support | Incident Management (Workflow Automation) | Activity Alerts and Monitoring | Licensing |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Salesforce | Admin | Not Supported | 6 years | Supported | Supported | Supported | Works with Enterprise, Unlimited, Performance, Developer, and SandBox Editions For Activity Report, Event Monitoring add-on |
| Dynamics 365 CRM | Admin | Not Supported | 6 years | Supported | Supported | Supported | Microsoft 365 E3 and above |

| Application | Onboarding Privileges | Webhooks | Historical Scan | Malware Support | Incident Management (Workflow Automation) | Activity Alerts and Monitoring | Licensing |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Jira | Admin | Supported | 1 year | Supported | Supported | Supported | Jira Enterprise |
| ServiceNow | Not Necessary | Not Supported | 6 years | Supported | Supported | Supported | Works with All Licenses |

| Application | Onboarding Privileges | Webhooks | Historical Scan | Malware Support | Incident Management (Workflow Automation) | Activity Alerts and Monitoring | Licensing |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ChatGPT | Admin | Not Supported | 1 month | Supported | Supported | Not Supported | ChatGPT Enterprise |
| Claude | Admin | Not Supported | 6 years | Supported | Supported | Supported | Claude Enterprise |

| Application | Scan Content | Automatic Remediation Actions | Manual Remediation Actions | Malware Actions | Watermarking |
| --- | --- | --- | --- | --- | --- |
| Zoom | Zoom Chat: Messages and Attachments; Zoom Meeting: Messages and Attachments; Transcripts; AI transcripts; AI meeting summary | Remove Content; Report Incident | Remove (messages only) | Remove Malware; Report Malware | Supported |
| MS Teams | Channels: Messages and Attachments | Notify Users; Report Incident | None | Quarantine Malware (Files); Remove Malware; Report Malware | Supported |
| Slack | Channels: Messages and Attachments; 1:1 Chats | Notify Users; Report Incident; Quarantine | Restore Quarantine | Quarantine Malware; Remove Malware; Report Malware | Supported |
| Cisco Webex | Messages; Files | Notify Users; Report Incident | Remove Quarantine | Quarantine Malware; Remove Malware; Report Malware | Supported |

| Application | Scan Content | Automatic Remediation Actions | Manual Remediation Actions | Malware Actions | Watermarking |
| --- | --- | --- | --- | --- | --- |
| OneDrive | Files and Folders | Admin Quarantine; Apply MIP Labels; Quarantine to User Root Folder; Remove External Collaborators; Remove External Collaborators and Shareable Link; Remove Internal Collaborators and Shareable Link; Remove Public Shareable Link; Revoke Sharing; Report Incident | Restore; Quarantine to User Root Folder; Remove; Remove Collaborators; Restore Admin Quarantine | Quarantine Malware; Remove Malware; Report Malware | Supported |
| SharePoint | Files and Folders | Admin Quarantine; Apply MIP Labels; Quarantine to User Root Folder; Remove External Collaborators; Remove External Collaborators and Shareable Link; Remove Internal Collaborators and Shareable Link; Remove Sharing; Report Incident | Restore; Quarantine to User Root Folder; Remove; Remove Collaborators; Restore Admin Quarantine | Quarantine Malware; Remove Malware; Report Malware | Supported |
| Google Drive | Files and Folders | Admin Quarantine; Apply Google Drive Label; Quarantine to User Root Folder; Remove Collaborators After Expiry; Remove External Collaborators; Remove External Collaborators and Shareable Link; Remove External Sharing Links After Expiry; Remove Internal Collaborators and Shareable Link; Remove Internal Sharing Links After Expiry; Remove Public Shareable Link; Remove Internal Shareable Link; Remove Sharing After Expiry; Remove Sharing; Report Incident; Update to Not Discoverable for All | Quarantine to User Root Folder; Remove Collaborators; Remove Collaborators After Expiry; Remove External Sharing Links After Expiry; Remove Internal Sharing Links After Expiry; Remove Sharing After Expiry; Remove; Restore Admin Quarantine | Quarantine Malware; Remove Malware; Report Malware | Supported |
| Box | Files and Folders | Admin Quarantine; Apply Box Classification Label; Change to Read Only; Change to Read Only for External Collaborators; Change to Read Only for Internal Collaborators; Quarantine to User Root Folder; Remove External Collaborators; Remove External Collaborators and Shareable Link; Remove Internal Collaborators and Shareable Link; Remove Public Shareable Link; Remove Sharing; Report Incident | Quarantine to User Root Folder; Remove External Collaborators; Remove External Collaborators and Shareable Link; Remove Public Shareable Link; Remove Sharing | Quarantine Malware; Remove Malware; Report Malware | Supported |
| ShareFile | Files and Folders | Admin Quarantine; Quarantine to User Root Folder; Remove External Collaborators; Remove External Collaborators and Shareable Link; Remove Internal Collaborators and Shareable Link; Remove Public Shareable Link; Remove Sharing; Report Incident | Quarantine to User Root Folder; Remove External Collaborators; Remove External Collaborators and Shareable Link; Remove Public Shareable Link; Remove Sharing | Quarantine Malware; Remove Malware; Report Malware | Supported |
| Smartsheet | Files and Folders | Remove; Remove External Collaborators; Remove Internal Collaborators and Shareable Link; Remove Sharing; Report Incident | Remove | Remove Malware; Report Malware | Supported |
| Confluence | Files and Folders | Admin Quarantine; Apply Atlassian Classification Label; Apply Jira Classification Label; Quarantine to User Root Folder; Remove; Remove External Collaborators; Report Incident | Quarantine-Restored; Quarantine to User Root Folder; Remove; Remove External Collaborators; Remove Collaborators; Revoke Sharing/Make Private; Apply Atlassian Classification Label; Apply Jira Classification Label; Restore First Original Copy; Restore Recent Original Copy | Quarantine Malware; Remove Malware; Report Malware | Supported |
| Dropbox | Files and Folders | Admin Quarantine; Apply Box Classification Label; Change to Read Only; Quarantine to User Root Folder; Remove External Collaborators; Remove External Collaborators and Shareable Link; Remove Internal Collaborators and Shareable Link; Remove Public Shareable Link; Remove Sharing; Report Incident | Quarantine to User Root Folder; Remove External Collaborators; Remove External Collaborators and Shareable Link; Remove Public Shareable Link; Remove Sharing | Quarantine Malware; Remove Malware; Report Malware | Supported |

| Application | Scan Content | Automatic Remediation Actions | Manual Remediation Actions | Malware Actions | Watermarking |
| --- | --- | --- | --- | --- | --- |
| Amazon S3 Bucket | Buckets; Files | Remove Public Shareable Link; Report Incident | None | Quarantine Malware; Remove Malware; Report Malware | Supported |
| Azure Storage Account | Storage Accounts; Containers; Files (blobs) | Report Incident | None | Quarantine Malware; Remove Malware; Report Malware | Supported |
| GCP | Projects; Buckets; Files | Change to Read Only for All Collaborators; Change to Read Only for External Collaborators; Change to Read Only for Internal Collaborators; Remove All Collaborators; Remove External Collaborators and Shareable Link; Remove Internal Collaborators and Shareable Link; Remove Public Shareable Link; Remove Sharing; Report Incident | None | Remove Malware; Report Malware; Report Malware | Supported |

| Application | Scan Content | Automatic Remediation Actions | Manual Remediation Actions | Malware Actions | Watermarking |
| --- | --- | --- | --- | --- | --- |
| GitHub | Commit Files Within Those Repos; Repositories Only with Organizations | Report Incident | Report Incident | Report Malware | Supported |
| GitLab | Commit Files Within Those Repos; Repositories Only with Organizations | Report Incident; Remove Sharing | Report Incident | Report Malware | Supported |
| Bitbucket | Commit Files Within Those Repos; Repositories Only with Organizations | Report Incident; Remove Sharing | Report Incident | Report Malware | Supported |

| Application | Scan Content | Automatic Remediation Actions | Manual Remediation Actions | Malware Actions | Watermarking |
| --- | --- | --- | --- | --- | --- |
| Exchange | Email Content; Attachments | Apply Mail Tag; Report Incident | None | Report Malware; Apply Mailtag | Supported |
| Gmail | Email Content; Attachments | Apply Mail Tag; Report Incident | None | Report Malware; Apply Mailtag | Supported |

| Application | Scan Content | Automatic Remediation Actions | Manual Remediation Actions | Malware Actions | Watermarking |
| --- | --- | --- | --- | --- | --- |
| Salesforce | Files; Cases; Chatter Body | Change to Read Only for All Collaborators; Change to Read Only for External Collaborators; Change to Read Only for Internal Collaborators; Quarantine; Remove Content; Remove External Collaborators and Shareable Link; Remove Internal Collaborators and Shareable Link; Remove Public Shareable Link; Remove Sharing; Report Incident | None | Quarantine Malware; Remove Malware; Report Malware | Supported |
| Dynamics 365 CRM | Files | Report Incident; Quarantine; Remove | None | Quarantine Malware; Remove Malware; Report Malware | Supported |

| Application | Scan Content | Automatic Remediation Actions | Manual Remediation Actions | Malware Actions | Watermarking |
| --- | --- | --- | --- | --- | --- |
| Jira | Issue Descriptions; Comments; Attachments; Projects | Quarantine; Remove Content; Report Incident | None | Report Malware; Quarantine; Report Incident | Supported |
| ServiceNow | Tables (Tasks, Incident, Change, Problem, etc.); Attachments | Quarantine; Remove Content; Report Incident | None | Report Malware; Quarantine; Report Incident | Supported |

| Application | Scan Content | Automatic Remediation Actions | Manual Remediation Actions | Malware Actions | Watermarking |
| --- | --- | --- | --- | --- | --- |
| ChatGPT | Messages, Files Uploaded, and Files Generated by ChatGPT | Report Incident | None | Report Malware | Not Supported |
| Claude | Messages, Files Uploaded, and Files Generated by Claude | Remove; Report Incident | None | Remove Malware; Report Malware | Not Supported |

| SaaS Application | Supported Activities For User Role | Supported Activities For Admin Role |
| --- | --- | --- |
| Box | Create; Delete; Download; Edit; Login Fail; Login Pass; Move; Risky Share; Share; Upload | Add; Create; Delete; Download; Edit; Login; Update |
| Dropbox | Create; Collaboration Revoke; Collaboration Changed; Delete; Download; Edit; Login Fail; Login Pass; Move; Share; Upload | Add; Create; Delete; Fail; Remove; Reset; Update |
| ShareFile | Create; Delete; Download; Edit; Login Fail; Login Pass; Move; Share Link; Upload | NA |
| Google Drive | Add; Change; Create; Collaboration Accept; Collaboration Change; Collaboration Revoked; Delete; Download; Edit; Login Fail; Login Pass; Move; Share; Upload | Add; Assign; Create; Delete; Disable; Edit; Enable; Move; Remove; Restore; Revoke; Suspend; Unassign; Unsuspend; Update |
| Microsoft SharePoint | Delete; Download; Download Sync; Edit; Login Fail; Login Pass; Move; Upload; Upload Sync; Share Link | Create; Delete; Update; Unregistered |
| Microsoft OneDrive | Create; Delete; Download; Download Sync; Edit; Login Fail; Login Pass; Move; Share Link; Upload; Upload Sync | Create; Delete; Update; Unregistered |
| Confluence | Create; Delete; Login Fail; Login Pass | NA |

| SaaS Application | Supported Activities for User Role | Supported Activities for Admin Role |
| --- | --- | --- |
| Salesforce | Download; Login Pass; Login Fail; Share; Upload | Create; Delete; Disable; Enable; Update |

| SaaS Application | Supported Activities For User Role | Supported Activities for Admin Role |
| --- | --- | --- |
| Bitbucket | Pull Request | NA |
| GitHub | Create; Fork; Pull Request; Share | NA |
| GitLab | Share; Pull Request | NA |

| Supported Activities for Admin Role | Supported Activities for User Role | Supported Activities for Admin Role |
| --- | --- | --- |
| ServiceNow | Create; Delete; Download; Edit; Login Fail; Login Pass; Move; Upload | NA |
| Jira | Create; Delete; Login Fail; Login Pass | NA |
| Okta | Assign; Blocked; Create; Detected; Delete; Deny Access; Deactivate; Login Fail; Login Pass; Revoke | NA |

| SaaS Application | Supported Activities for User Role | Supported Activities for Admin Role |
| --- | --- | --- |
| Slack | Create; Delete; Download; Login Fail; Login Pass; Move; Upload; Share Link | Accept; Add; Approve; Assign; Create; Delete; Disable; Edit; Join; Logout Compromised; Move; Session Reset; Transfer; Reactivate; Reset; Resource Grant; Restrict; Unverify; Verify |
| Cisco Webex | Create; Delete; Download; Login Pass | NA |
| MS Teams | Create; Edit; Delete; Download Sync; Login Fail; Login Pass; Upload Sync | Disable; Enable |

| SaaS Application | Supported Activities For User Role | Supported Activities for Admin Role |
| --- | --- | --- |
| GMail | Login Fail; Login Pass | Add; Assign; Create; Delete; Disable; Drop; Edit; Enable; Reject; Release; Remove; Restore; Revoke; Suspend; Unassign; Unsuspend; Update |
| Exchange | Login Fail; Login Pass | Add; Remove |

| SaaS Application | Supported Activities For User Role | Supported Activities for Admin Role |
| --- | --- | --- |
| AWS | Create; Delete; Download; Login Fail; Login Pass; Upload | NA |
| GCP | Collaboration Change; Collaboration Revoked; Delete; Download; Edit; Login Fail; Login Pass; Risk Share; Upload | NA |

| **SaaS Application** | **Supported Activities for User Role** | **Supported Activities for Admin Role** |
| --- | --- | --- |
| Claude | Upload; Create User | NA |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-saml","lastmod":"2026-07-14T09:51Z","nid":"1399681"} -->
## Understanding SAML

- Source: https://help.zscaler.com/zia/understanding-saml
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Authentication & Administration > User Management & Authentication Settings > SAML & SCIM > Understanding SAML
- Last modified: 2026-07-14T09:51Z
- Summary: Information on Security Assertion Markup Language (SAML) and how it can be used to provision and authenticate users in the Zscaler service.

Zscaler can deploy Identity Federation using Security Assertion Markup Language (SAML) for provisioning and authenticating users. Zscaler recommends deploying System for Cross-domain Identity Management (SCIM) for provisioning and SAML for authentication. This article provides an overview of using SAML for provisioning and authenticating users for the Zscaler service.

The Zscaler service supports SAML 2.0 and above. To learn how to configure SAML for your organization, see [Configuring SAML](https://help.zscaler.com/zia/configuring-saml).

SAML is an XML-based structure that is used to organize users’ security and identity information and to distribute this information across the organization’s boundaries to other entities. It enables the following entities to exchange identity, authentication, attribute, and authorization information:

- A principal, which is a user who is trying to access a service or application online
- A SAML authority, also referred to as the identity provider (IdP), that authenticates the user
- A relying party, which is the service provider (SP) that relies on the IdP to authenticate the user before it allows access to the service or application

SAML provides for a federated identity wherein partner services use the same name identifier to refer to a user. It also enables Single Sign-On (SSO) so users can authenticate only once to an IdP and then access various services.

SAML achieves this through a collection of assertions, protocols, bindings, and profiles:

- **Assertions**: A SAML authority creates statements regarding any of the following information:
  - The authentication of a subject
  - A subject’s attribute information
  - Data of a subject in regard to a specific resource
- **Protocols**: Request/response protocols allow the SPs to:
  - Request one or more assertions from a SAML authority
  - Request an IdP’s authentication for a principal and return the corresponding assertion
  - Request the registration of a name identifier
  - Request the termination of an identifier’s use
  - Get back a protocol message requested by means of an artifact
  - Request a single logout for a collection of related sessions
  - Request mapping of a name identifier
- **Bindings**: A binding defines how the SAML protocol messages are sent over transport and messaging protocols. The Zscaler service supports the HTTP Post Binding, which defines how SAML protocol messages can be transported within the base 64-encoded content of an HTML form control.
- **Profiles**: A profile defines the assertions, protocols, and bindings used for specific use cases.

To learn more about SAML, refer to [OASIS Security Services (SAML) TC](https://www.oasis-open.org/committees/tc_home.php?wg_abbrev=security).

The service supports both SP-initiated and IdP-initiated SAML deployments, as well as SAML auto-provisioning.

## Service Provider-Initiated SAML

The most common deployment is the SP-initiated SAML deployment where the user tries to access a website and is redirected to the Zscaler service, which then sends a SAML request to the IdP. The IdP validates the user’s credentials, gets the user attributes like group membership, and returns the SAML response assertion to the Zscaler service through the user's browser. The diagram below shows the SP-initiated SAML process:

1. A user opens a browser and tries to reach a website.
2. The Zscaler service generates a SAML authentication request, which is encoded and embedded into the URL for the IdP.
3. The service sends a redirect to the user's browser. It includes the encoded SAML authentication request to be submitted to the IdP.
4. The user's browser submits the authentication request to the IdP.
5. The IdP does the following:
  1. Decodes the SAML request.
  2. Extracts the URL for the Customer Assertion Service (CAS) of Zscaler.
  3. Authenticates the user by login credentials or by checking for valid Active Directory session.
  4. Generates a SAML response with digitally signed public/private DSA/RSA keys, encodes it, and sends it to browser.
6. The browser forwards the SAML response to the service. The CAS of Zscaler uses the IdP's public key to verify the response.
7. After the service successfully verifies the response, it logs in the user and redirects the user's browser to the destination URL.

[Image: Diagram of the process for service provider-initiated SAML]

## Identity Provider-Initiated SAML

In IdP-initiated SAML, a user can log in directly from an SSO provider's portal by clicking the Zscaler application icon. When the user clicks the Zscaler application icon, the IdP generates a SAML response that is posted to Zscaler at
https://login.<Zscaler Cloud Name>:443/sso_upd/<organization_id>. For example, if your organization is on the zscaler.net cloud, the SAML response is posted to Zscaler at https://login.zscaler.net:443/sso_upd/123456.

The service obtains the login name and optionally the group, department, and username from the SAML response. The SAML response must be 4 MB at the most. To ensure security and prevent man-in-the-middle attacks, the Zscaler service requires the SAML response to be digitally signed by the IdP. Also, if required by the IdP, the service can digitally sign its request.

[Image: IdP-initiated SSO Diagram]

## SAML Auto-Provisioning

You can enable SAML auto-provisioning to allow the service to automatically retrieve information related to users, groups, and departments from the SAML response and automatically add the information to the database. It can also automatically update a user's group membership based on the information retrieved from the SAML response. The SAML response must be 4 MB at the most.

- If the user doesn't exist in the database, the user is added in the database along with the group and the department values. This new user is activated, and all relevant policies are enforced.
- If the user exists in the database, the user display name, group, and department values in the SAML response are updated in the database.
- If the user display name, group, and department values don't exist in the SAML response, then these values are removed from the database too.

To learn more, see [Configuring SAML](https://help.zscaler.com/zia/configuring-saml).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-sandbox-end-user-notifications","lastmod":"2026-10-29T09:34Z","nid":"1400381"} -->
## Understanding Sandbox End User Notifications

- Source: https://help.zscaler.com/zia/understanding-sandbox-end-user-notifications
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Sandbox > Understanding Sandbox End User Notifications
- Last modified: 2026-10-29T09:34Z
- Summary: Information on the end user notifications for the Zscaler Sandbox.

When [configuring](https://help.zscaler.com/zia/configuring-sandbox-policy) the Sandbox policy, you can choose the action the Sandbox takes when users download a file. Depending on the following action you choose, your users might see a particular end user notification (EUN).

- Allow
- Quarantine
- Block

To learn about the recommended Sandbox actions, see [Recommended Sandbox Policy](https://help.zscaler.com/zia/recommended-sandbox-policy).

- If you choose **Allow** for **Action for Subsequent Downloads**, users can download a file if it's known to be malicious, and no EUN is displayed.
- If you choose **Allow and do not scan** for **First-Time Action**, users can download an unknown file, and it's not sent for behavioral analysis. No EUN is displayed.
- If you choose **Allow and scan**for **First-Time Action**, users can download an unknown file, and it's sent for behavioral analysis. No EUN is displayed.

If your organization has Advanced Sandbox, you can add rules to the Sandbox policy and choose **Quarantine** for **First-Time Action**. When a user attempts to download an unknown file, the Zscaler service quarantines the file and then sends it to the Sandbox for analysis. The service also displays the following quarantine notification for the user:

****[Image: The Sandbox quarantine end user notification (EUN)]****

You can customize this quarantine notification on the End User Notifications page. To learn more, see [Configuring Browser-Based Global End User Notifications](https://help.zscaler.com/zia/configuring-browser-based-global-end-user-notifications).

The Sandbox analysis might take a few minutes, depending on the size and type of the file. If the file is safe, the download begins automatically. If the file is unsafe, then based on your configured Sandbox policy, the download might be blocked.

If a user manually refreshes this page or the service automatically refreshes it, a new quarantine transaction log is created for the file. However, the wait time for the Sandbox analysis isn't affected.

If you choose **Block** for **Action for Subsequent Downloads**, users are unable to download the file if it's known to be malicious, and the block EUN is displayed:

****[Image: The Sandbox block end user notification (EUN)]****

You can customize this block notification on the End User Notifications page under Security Violation Notifications. To learn more, see [Configuring Browser-Based Global End User Notifications](https://help.zscaler.com/zia/configuring-browser-based-global-end-user-notifications).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-scim","lastmod":"2026-07-13T21:06Z","nid":"1400826"} -->
## Understanding SCIM

- Source: https://help.zscaler.com/zia/understanding-scim
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Authentication & Administration > User Management & Authentication Settings > SAML & SCIM > Understanding SCIM
- Last modified: 2026-07-13T21:06Z
- Summary: Information on using SCIM provisioning with Internet & SaaS (ZIA), including details on supported operations and attribute mapping.

System for Cross-domain Identity Management (SCIM) is a standard protocol that you can use for provisioning and user and group management. Zscaler provides an easy and consistent mechanism for customers to use SCIM to manage the lifecycle of user and group accounts in the Zscaler cloud.

You can use SCIM for:

- Provisioning users and groups onto Zscaler. To learn more about provisioning, see [Choosing Provisioning and Authentication Methods](https://help.zscaler.com/zia/choosing-provisioning-authentication-methods).
- Automatically updating a user's group and department on the Zscaler user database to reflect changes in your user directory.
- Deprovisioning users from the Zscaler database when users are deleted from your user directory.

There are two ways you can use SCIM with the Zscaler service. Firstly, you can use custom SCIM clients to make REST API calls to Zscaler. To learn more, see [SCIM API Examples](https://help.zscaler.com/zia/scim-api-examples). Secondly, you can use one of the IdPs partnered with Zscaler.

For IdP configuration guides, see:

- [SAML & SCIM Configuration Guide for Microsoft Entra ID (formerly Azure Active Directory)](https://help.zscaler.com/zia/saml-scim-configuration-guide-microsoft-entra-id)
- [SAML & SCIM Configuration Guide for Okta](https://help.zscaler.com/zia/saml-scim-configuration-guide-okta)
- [SAML & SCIM Configuration Guide for PingFederate](https://help.zscaler.com/zia/saml-scim-configuration-guide-pingfederate)

When creating users, the domain included in the username must be preregistered with Zscaler. For example, if a user has the username of "test@safemarch.com," the domain "safemarch.com" needs to be registered to your tenant on Zscaler. Zscaler Support can assist you with the process. In addition, the total number of groups associated with a single user cannot exceed 128.

Zscaler supports only SCIM version 2.0 and SAML must be used as your authentication method to use SCIM for provisioning.

## Operations Supported by Zscaler SCIM Servers

| **Operation** | **HTTP Request** |
| --- | --- |
| **Endpoint /Users** |  |
| Create User | POST /Users |
| Retrieve All Users (up to 1,000 entries) | GET /Users |
| Retrieve All Users (1,000 users from specified index value) | GET /Users?startIndex=<value> |
| Retrieve a Specific User | GET /Users/{UserID} |
| Filter Users by Username | GET /Users?filter=userName eq <value> |
| Filter Users by External ID | GET /Users?filter=externalID eq <value> |
| Filter Users by ID | GET /Users?filter=id eq <value> |
| Filter Users by Date Created After | GET /Users?filter=meta.lastModified gt <value> |
| Update User | PUT /Users/{UserID} or PATCH /Users/{UserID} |
| Delete User | DELETE /Users/{UserID} |

| **Endpoint /Groups** |  |
| --- | --- |
| Create Group | POST /Groups |
| Retrieve All Groups (up to 1,000 entries) | GET /Groups |
| Retrieve All Groups (1,000 groups from specified index value) | GET /Groups?startIndex=<value> |
| Retrieve a Specific Group | GET /Groups/{GroupID} |
| Filter by Group's Display Name and Members | GET /Groups?filter=displayName eq <value> and members.value eq <value> |
| Update Group | PUT /Groups/{GroupID} or PATCH /Groups/{GroupID} |
| Delete Group | DELETE /Groups/{GroupID} |

| **Endpoint /Bulk** |  |
| --- | --- |
| Bulk Modify Resources | POST |

| **Endpoint /Schemas** |  |
| --- | --- |
| Retrieve All Resource Schemas | GET /Schemas |
| Retrieve a Specific Resource Schema | GET /Schemas/{SchemaID} |

| **Endpoint /ServiceProviderConfig** |  |
| --- | --- |
| Retrieve the Service Provider's Configuration | GET |

| **Endpoint /ResourceTypes** |  |
| --- | --- |
| Retrieve All Resource Types | GET /ResourceTypes |
| Retrieve a Specific Resource Type | GET /ResourceTypes/{ResourceTypeID} |

| **Endpoint [prefix]/.search** |  |
| --- | --- |
| Search for Resource Types | POST |

## Attribute Mapping

### User Information

| **SCIM User** | **Zscaler User** | **Description** |
| --- | --- | --- |
| id | <unique_id> | Unique ID generated by Zscaler. For example, 1a234567-1b23-1200-1234-123c |
| externalId | scim_externalid | External ID provided by the client populates onto the Zscaler user database |
| userName | User ID (login_name) | The actual user ID used for authentication. The expected format is user@domain. For example, user1@safemarch.com |
| displayName | User display Name (user_name) | The display name of the user |
| groups | Groups | The Groups the user belongs to |
| active |  | When "active=false," Zscaler disables this user When "active=true," Zscaler enables this user |
| department | Department | The department the user belongs to |
| name.givenName | firstname | The first name of the user |
| name.familyName | lastname | The last name of the user |
| emails.value | scim_emails | The email address of the user |

### Group Information

| **SCIM Group** | **Zscaler Group** | **Description** |
| --- | --- | --- |
| id | <unique_id> | Unique ID generated by Zscaler. For example, 1a234567-1b23-1200-1234-123c |
| externalId | scim_externalid | External ID provided by the client that is kept in the Zscaler database |
| displayName | Name | Display name of the Group |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-sharing-files-externally","lastmod":"2026-12-07T22:49Z","nid":"1547095"} -->
## Understanding Sharing Files Externally

- Source: https://help.zscaler.com/zia/understanding-sharing-files-externally
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Endpoint Data Loss Prevention > Endpoint Data Scan > Sensitive Information > Understanding Sharing Files Externally
- Last modified: 2026-12-07T22:49Z
- Summary: This article describes the Share File Externally workflow in the Endpoint Data Scan page in Endpoint Data Scan.

The Sharing Files Externally workflow can be broken down as follows:

1. Admin Configuration: On the Share Files Externally page, the admin can:
  1. Choose to allow specific domains, any domain, or none.
  2. Select which users, groups, or departments are authorized to share files externally.
  3. Activate the policy to enable the feature for the designated endpoints. To learn more, see [About Endpoint Data Scan Sensitive Information: Share Files Externally](https://help.zscaler.com/zia/about-endpoint-data-scan-sensitive-information-share-files-externally) and [Configuring Share File Externally Settings](https://help.zscaler.com/zia/configuring-share-file-externally-settings).
2. User Execution on the Endpoint:
  1. An authorized user right-clicks the desired file on their endpoint, and selects **Zscaler > Share File Externally**. The **Secure File for External Sharing** window appears.
  2. In the **Secure File for External Sharing** window, the user can add up to 10 email recipients and clicks **Protect File**. See image. Recipients must belong to the authorized domains configured in the Share Files Externally Settings page.
  3. The system encrypts the file locally and converts it into a secure HTML format; the file is not transported by Zscaler during this step.
  4. The user then shares the secure HTML file using any preferred method, such as email, Slack, instant message, or removable storage.
3. External Recipient Access:
  1. Upon opening the encrypted HTML file, the recipient is notified that the content is protected by Zscaler.
  2. To view the content, the recipient must download the **Zscaler Secure File Viewer** tool for their specific operating system. See image.
  3. Using the tool, the recipient browses the encrypted file within the viewer and enters their email address.
  4. The system verifies the email’s authorization and sends a One-Time Password (OTP) to the recipient’s inbox.
  5. The recipient enters the OTP into the viewer and clicks **Unlock File.**
  6. The file is then decrypted and ready for use by the external recipient.
4. Admin Visibility and Control: In the Share Files Externally page, the admin can:
  1. View a comprehensive list of all shared files.
  2. Review the file owner, recipient list, and file sensitivity details (including DLP engines and AI/ML categories).
  3. Monitor all decryption attempts and successful access events.
  4. Revoke access to any file at any time by deleting it from the list or editing the authorized recipient list.

[Image: Download the Zscaler Secure File Viewer Tool to access the protected files]

[Image: Secure File for External Sharing protects the file from inadvertent sharing of sensitive files.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-source-ip-anchoring","lastmod":"2026-06-18T12:38Z","nid":"1401401"} -->
## Understanding Source IP Anchoring

- Source: https://help.zscaler.com/zia/understanding-source-ip-anchoring
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Forwarding Control > Dedicated IP > Customer-Managed Dedicated IP (Source IP Anchoring) > Understanding Source IP Anchoring
- Last modified: 2026-06-18T12:38Z
- Summary: Information about Source IP Anchoring in Zscaler Admin Console.

Forwarding policies for Source IP Anchoring allow organizations to steer selective traffic processed by Internet & SaaS (ZIA) to the internal or external destination servers of their choice. This ensures that Zscaler secures the traffic and that the source IP address is the organization's choice.

The source IP address of the traffic reaching the destination is the IP address of the Private Access (ZPA) App Connector deployed as part of Source IP Anchoring.

The application traffic is forwarded through the *intranet* to the internal destination servers and through the *internet*to the external destination servers.

Source IP Anchoring does not support the Real Time Streaming Protocol (RTSP).

Source IP Anchoring uses [forwarding policies](https://help.zscaler.com/zia/about-forwarding-policies) and Private Access [App Connectors](https://help.zscaler.com/zpa/about-connectors) to selectively forward the application traffic to the appropriate destination servers. You can configure granular policies in the Zscaler Admin Console and forward the selected traffic to Private Access through Internet & SaaS threat and data protection engines. To learn more, see [Configuring Source IP Anchoring](https://help.zscaler.com/zia/configuring-source-ip-anchoring).

You don't need a Private Access license to access the Source IP Anchoring feature. However, a Source IP Anchoring subscription is required. For more information, contact Zscaler Support.

[Image: Flow Diagram of Source IP Anchored Traffic]

Source IP Anchoring supports ICMP requests for ICMP-enabled Private Access application segments. The following limitations apply:

- Only ICMP echo requests or responses are supported.
- The ICMP protocol traceroute functionality is not supported. Therefore, you must use Digital Experience (ZDX) to trace the path of your traffic flow.
- The maximum payload size for the ICMP traffic is restricted to 990 bytes.

To learn how to enable ICMP access for Private Access application segments, see [Configuring Defined Application Segments](https://help.zscaler.com/zpa/configuring-application-segments).

The technology used for Source IP Anchoring is also leveraged for the following additional use cases for Private Access traffic:

- Data protection
- Threat scanning
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-ssltls","lastmod":"2026-03-26T23:31Z","nid":"1399176"} -->
## Understanding SSL/TLS

- Source: https://help.zscaler.com/zia/understanding-ssltls
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > SSL/TLS Inspection > Understanding SSL/TLS
- Last modified: 2026-03-26T23:31Z
- Summary: Information on Secure Sockets Layer (SSL)/Transport Layer Security(TLS), Public Key Infrastructure (PKI), and Perfect Forward Secrecy (PFS).

Secure Sockets Layer (SSL)/Transport Layer Security (TLS) is a client-server protocol that creates a secure channel over the internet. SSL/TLS is used to validate the identity of the destination server and (optionally) the client and to encrypt information sent across the internet between the client and server.

When a client, such as a browser, first sends an HTTPS request to a web server, it starts a series of message exchanges called the SSL/TLS handshake. During the SSL/TLS handshake:

1. The server sends its digital certificate to the client to authenticate itself.
2. The client and server agree on the SSL/TLS protocol version and algorithms to use.
3. The client and server generate the symmetric keys they will use to encrypt their messages.

The following is an illustration of the SSL/TLS handshake showing typical TLS 1.2 and TLS 1.3 message flow.
See image.

After the SSL/TLS handshake is successfully completed, the browser and web server continue with the standard HTTP communications in a secure manner.

1. The client sends its HTTPS request in the Client Hello. The entire HTTPS message is encrypted, including the headers and the request/response load. The actual hostname and domain name being accessed are not visible. How the Zscaler service determines the destination host name depends on whether it is operating in transparent mode or explicit mode.
2. The server responds with its Hello message and its certificate. (A certificate is an electronic form that verifies the identity and public key of the subject of the certificate.) SSL/TLS uses the Public Key Infrastructure (PKI) to ensure the trustworthiness of the certificates.
3. The client and server continue with the SSL/TLS negotiation.
4. After the SSL/TLS tunnel is established, the application data is sent securely through the tunnel.

The following packet capture shows the SSL/TLS packets as they are exchanged between the browser, which is the client, and the web server.
See image.

[Image: TLS 1.2 message flow]

[Image: TLS 1.3 message flow]

[Image: The SSL/TLS packet capture showing the SSL packets exchanged between the client and web server]

## Public Key Infrastructure (PKI)

SSL/TLS uses Public Key Infrastructure (PKI) to ensure the trustworthiness of the certificates. PKI uses a trusted third party, called a certificate authority (CA) to guarantee the identity of an entity. When a CA verifies an entity’s identity, it uses an algorithm, such as RSA, to generate a public and private key. It gives the private key to the requesting entity, and the public key is made available to the public. To authenticate itself to another party, the entity uses its private key to encrypt its certificate and the other party uses the corresponding public key to decrypt it.

A CA issues certificates in a tree structure, with the root certificate as the top-most certificate. The CA signs the root certificate, which is considered trustworthy in many software applications, such as web browsers. Web browsers have the root certificates of many CAs.

A root certificate can sign and designate a certificate as an intermediate CA certificate, which can sign and designate other certificates as intermediate certificates as well. A certificate chain refers to the list of certificates that complete the chain of trust, from the trusted root CA certificate to any intermediate certificates and the certificate of an entity. The following image is an example of a certificate chain:
See image.

The certificate of mail.google.com was signed by Google Internet Authority G2.
See image.

The certificate of Google Internet Authority G2 was signed by GeoTrust Global CA.
See image.

The certificate of GeoTrust Global was signed by Equifax Secure Certificate Authority.
See image.

The certificate of GeoTrust Global CA and Equifax Secure Certificate Authority are in the certificate store of the browser.
See image.

### Public Key Pinning (PKP)

Public Key Pinning (PKP), also known as certificate pinning, is the process of associating a host with its expected public key. This is typically seen only if a web service (or Web Application) provider owns both the server-side code and the client-side code. To learn more, see [Public Key Pinning (PKP) and Zscaler](https://help.zscaler.com/zia/public-key-pinning-and-zscaler).

## Perfect Forward Secrecy (PFS)

Perfect Forward Secrecy (PFS) is a feature of secure communication protocols that prevents compromised session keys.

In the commonly used RSA key exchange, SSL/TLS sessions between the client and web server are encrypted with the public key and decrypted with the private key. If attackers access the server's private key, they can uncover the session keys and decrypt all your conversations from past and future sessions.

In contrast, PFS uses either the standard Diffie-Hellman ephemeral key exchange (DHE) or the Elliptic Curve Diffie-Hellman ephemeral key exchange (ECDHE). DHE uses public-key cryptography, which generates keys with modular arithmetic. In DHE, there isn't a link between the server's private key and session key, so the confidentiality of session keys aren't dependent on the private keys. If attackers access the server's private key, they are unable to uncover the session key and decrypt the conversation. Furthermore, the server generates different session keys for each conversation with the client. If attackers compromise the session key, they are only able to decrypt the conversation for that particular session. To decrypt all conversations, they must compromise the session keys for every session.

ECDHE is like DHE but uses elliptic-curve cryptography. Elliptic-curve cryptography generates keys using algebraic curves. It is significantly faster than DHE and provides better performance. Elliptic-curve cryptography achieves equivalent security as RSA with smaller keys.

For a list of the supported DHE and ECDHE cipher suites, see [Zscaler SSL/TLS Support](https://help.zscaler.com/zia/supported-cipher-suites-ssltls-inspection).

To learn more about how the Zscaler service can protect your organization from the potential misuse of SSL/TLS by attackers for malicious activity, see [Understanding SSL/TLS Inspection](https://help.zscaler.com/zia/understanding-ssltls-inspection#how-zscaler-protects-ssl-traffic).

[Image: The certificate chain of mail.google.com Windows]

[Image: The certificate is signed by Google Authority G2]

[Image: The certificate is signed by GeoTrust Global CA]

[Image: The certificate is signed by Equifax Secure Certificate Authority]

[Image: A list of trusted root certification authorities in Windows]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-ssltls-inspection","lastmod":"2026-10-27T10:37Z","nid":"1399966"} -->
## Understanding SSL/TLS Inspection

- Source: https://help.zscaler.com/zia/understanding-ssltls-inspection
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > SSL/TLS Inspection > Understanding SSL/TLS Inspection
- Last modified: 2026-10-27T10:37Z
- Summary: Information on protecting SSL/TLS traffic using Zscaler service and deployment scenarios for SSL/TLS Inspection.

HTTPS is an aggregate of HTTP and the Secure Sockets Layer (SSL)/Transport Layer Security (TLS) protocol, wherein the authentication and encryption capabilities of SSL/TLS protect HTTP communications. This is vital because the information that you send on the internet is passed along from one device to another before it reaches the destination server. Therefore, sensitive information, such as credit card numbers, usernames, and passwords might be seen by intermediate devices if the information is sent in clear text over HTTP. When the information is encrypted and protected by the SSL/TLS protocol, only the intended recipient can read the information. To learn more about SSL/TLS, see [Understanding SSL/TLS](https://help.zscaler.com/zia/understanding-secure-sockets-layer-ssl-transport-layer-security-tls).

Unfortunately, the security provided by SSL/TLS is also being misused in a number of ways:

- SSL/TLS encryption is used to hide dangerous content such as viruses, spyware, and other malware.
- Attackers build their own websites with SSL/TLS encryption.
- Attackers inject their malicious content into well-known and trusted SSL/TLS-enabled sites.
- SSL/TLS can be used to hide data leakage; for example, the transmission of sensitive financial documents from an organization.
- SSL/TLS can be used to hide the browsing of websites that belong to legal-liability classes.

As more and more websites use HTTPS, including social media such as Facebook and X, the ability to control and inspect traffic to and from these sites has become an important piece of the security posture of an organization.

The Zscaler service can inspect HTTPS traffic from your organization. The service can scan data transactions and apply policies to it. It functions as a full SSL/TLS proxy, or SSL/TLS man-in-the-middle (MITM) proxy.

The Zscaler service does not support SSL/TLS inspection websites that mandate Mutual TLS.

## Protecting SSL/TLS Traffic

When you enable SSL/TLS Inspection, the Zscaler service establishes a separate SSL/TLS tunnel with the user’s browser and with the destination server. The diagram below shows the Zscaler SSL/TLS Inspection process:

1. A user opens a browser and sends an HTTPS request.
2. The Zscaler service intercepts the HTTPS request. Through a separate SSL/TLS tunnel, the service sends its own HTTPS request to the destination server and conducts SSL/TLS negotiations.
3. The destination server sends the Zscaler service its certificate with its public key.
4. The Zscaler service and destination server complete the SSL/TLS handshake. The application data and subsequent messages are sent through the SSL/TLS tunnel.
5. The Zscaler service conducts SSL/TLS negotiations with the user’s browser. It sends the browser the Zscaler intermediate certificate or your organization’s custom intermediate root, as well as a server certificate signed by the Zscaler intermediate Certificate Authority (CA). The browser validates the certificate chain in the browser's certificate store. To learn more, see [Choosing the CA Certificate for SSL/TLS Inspection](https://help.zscaler.com/zia/choosing-ca-certificate-ssl-inspection).

Zscaler issued certificates (leaf or short-lived issuing CA) contain a CRL Distribution Point (CRLDP) hosted by Zscaler that provides a mechanism for certification revocation.

1. The Zscaler service and the browser complete the SSL/TLS handshake. The application data and subsequent messages are sent through the SSL/TLS tunnel.

[Image: Diagram of the Zscaler SSL/TLS Inspection process]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-subclouds","lastmod":"2026-12-02T06:15Z","nid":"1398841"} -->
## Understanding Subclouds

- Source: https://help.zscaler.com/zia/understanding-subclouds
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > Understanding Subclouds
- Last modified: 2026-12-02T06:15Z
- Summary: Information on what a subcloud is and how to use it.

A [subcloud](https://help.zscaler.com/zia/about-subclouds) is a subset of [Public Service Edges for Internet & SaaS](https://help.zscaler.com/zia/about-zscaler-cloud-architecture) (ZIA), which are full-featured secure internet gateways that inspect all web traffic bidirectionally for malware, and enforce security, compliance, and next-generation firewall (NGFW) policies. Public Service Edges are deployed in Zscaler service locations around the globe, so when your users move to a different location, they can access the internet from any device and the Public Service Edges protect their traffic and apply your corporate policies.

If certain requirements make forwarding traffic to Public Service Edges less than ideal, you can extend Zscaler's patented cloud architecture to your organization's premise by deploying [Private Service Edges for Internet & SaaS](https://help.zscaler.com/zia/understanding-private-service-edge-internet-saas) or [Virtual Service Edges for Internet & SaaS](https://help.zscaler.com/zia/about-virtual-service-edge).

A subcloud can be a subset of Public Service Edges, a subset of Private Service Edges, or a subset of both Public Service Edges and Private Service Edges. A subcloud cannot be a subset of Public Service Edges in only one service location.

## Using a Subcloud

Zscaler always recommends that organizations forward traffic to the Public Service Edges in the Zscaler cloud. They are deployed in active-active mode all over the world, to ensure availability and redundancy. Zscaler monitors and maintains its Public Service Edges worldwide to ensure 24/7 availability.

The service uses geolocation technology to find the Public Service Edge closest to the user and forwards web traffic to that Public Service Edge, which in some cases might be less than ideal. For example, you might be required to forward web traffic to Public Service Edges in a specific region only, but if a remote user has traveled outside of it, then web traffic might be forwarded to a Public Service Edge located outside of your preferred region. In such a case, an organization can use a subcloud to ensure that traffic is forwarded to your preferred Public Service Edges.

Following are the different types of subclouds that Zscaler can set up, depending on an organization's requirements:

- Public Service Edges
- Private Service Edges
- Public Service Edges and Private Service Edges

The illustrations used in these sections are for example purposes only and the locations listed are subject to change.

## Setting Up a Subcloud

If you are interested in having a subcloud for your organization, submit a ticket to Zscaler Support. The Zscaler service sets up the subcloud if your organization has access only to limited, restricted, or private service locations.

The subcloud name can contain up to 32 characters, including alphabet (both upper and lower cases), numerals, or hyphens (-). The first and last character must always be an alphabet or a numeral.

## Using PAC File Variables

If you want to use a PAC file to forward your web traffic to a subcloud, you must use a custom PAC file that doesn't use the variables `gateway.``<Zscaler cloud>` and `${GATEWAY}` in its return statement. Otherwise, web traffic is forwarded to the nearest Public Service Edge, which might not be a Public Service Edge in your subcloud.

To ensure your web traffic is always forwarded to the Public Service Edges specified in the subcloud:

- Use the following variables for applications that don't support PAC files:

```
gateway.
<Subcloud>
.
<Zscaler cloud>
secondary.gateway.
<Subcloud>
.
<Zscaler cloud>
```

- Use the following variables in PAC files:

```
${GATEWAY.
<Subcloud>
.
<Zscaler cloud>
}
${SECONDARY.GATEWAY.
<Subcloud>
.
<Zscaler cloud>
}
```

- Use the following variables for Kerberos:

```
${GATEWAY.
<Subcloud>
.
<Zscaler cloud>
_HOST}
${SECONDARY.GATEWAY.
<Subcloud>
.
<Zscaler cloud>
_HOST}
```

Each subcloud is associated with a DNS name, which resolves the Public Service Edges in that subcloud. Replace `<Subcloud>` with the DNS name of the subcloud, and replace `<Zscaler cloud>` with your cloud name. To learn how to find your Zscaler cloud name, see [Understanding Zscaler Cloud Names.](https://help.zscaler.com/unified/understanding-zscaler-cloud-names)

For example, if you want to restrict the traffic forwarding within the service locations only in the US, then configure your PAC files to use the Zscaler-managed subcloud CONUS for any of the following clouds:

- zscaler.net
- zscalertwo.net
- zscalerthree.net

Use the variables `${GATEWAY.CONUS.``<Zscaler cloud>``}` and `${SECONDARY.GATEWAY.CONUS.``<Zscaler cloud>``}` in the return statement of your PAC file.

## Subcloud Failover

After you edit the service location list for a subcloud from the Subclouds page on the Zscaler Admin Console, it takes about 5 minutes for the changes to be reflected in Zscaler Hosted PAC files. Zscaler Client Connector automatically refreshes the Application Profile PAC every 15 minutes and picks up the subcloud change on the next sync which overlaps with the Application Profile PAC being updated. Users should be redirected about 10–20 minutes after the subcloud changes are activated.

Ensure that the Application Profile PAC has been updated to reflect the subcloud changes prior to requesting an app policy update.

To update the app policy:

1. Open Zscaler Client Connector on the client machine.
2. Go to **More**.
3. Click **Update Policy** next to**App Policy** to immediately sync the Application Profile PAC.

See image.

For organizations that need to forward web traffic to Public Service Edges in a specific region only, a subcloud that consists of only Public Service Edges located in that region can be created. For example, if you need to forward web traffic to Public Service Edges that are located in Europe only (for compliance or regulatory requirements), you can use a subcloud that consists of Public Service Edges in Europe, as shown in the following illustration.

[Image: Geographical map of Zscaler Public Service Edges]

If you want your web traffic to be forwarded to only Private Service Edges, a subcloud that consists of only your Private Service Edges can be created. This ensures that your traffic does not get forwarded to Public Service Edges. In the following illustration, the subcloud's name is *Safemarch*.

[Image: Map of Public Service Edges and Private Service Edges for Internet & SaaS]

If you want your web traffic to be forwarded to certain Public Service Edges and Private Service Edges, a subcloud that consists of only your preferred Public Service Edges and Private Service Edges can be created. This ensures that your traffic is only forwarded to the Public Service Edges in that subcloud. In the following illustration, the subcloud's name is *Safemarch2*.

[Image: Map of Public Service Edges and Private Service Edges for Internet & SaaS]

[Image: Zscaler Client Connector configurations for subcloud failover]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-sublocations","lastmod":"2026-10-15T00:34Z","nid":"1399271"} -->
## Understanding Sublocations

- Source: https://help.zscaler.com/zia/understanding-sublocations
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > Location Management > Understanding Sublocations
- Last modified: 2026-10-15T00:34Z
- Summary: Information on sublocations and how they are used within the Zscaler service.

Sublocations enable an organization to create new locations that reference IP addresses that are encapsulated within a [GRE](https://help.zscaler.com/zia/configuring-gre-tunnels) or [IPSec](https://help.zscaler.com/zia/configuring-ipsec-vpn-tunnel) tunnel, or that are passed to the Zscaler service through X-Forwarded-For (XFF) headers.

For example, an organization can define one sublocation for its corporate network and another sublocation for its guest network, even if their traffic goes through the same GRE or IPSec tunnel. The organization can then use these sublocations to do the following:

- Implement different policies based on IP addresses.
- Enforce authentication on the internal corporate network, while disabling it for the guest network.
- Enforce bandwidth control for sublocations while ensuring that unused bandwidth remains available at the parent location.
- Provide reporting information for different internal networks or offices when they share the same egress IP address.

Key considerations while using sublocations:

- Sublocations cannot have overlapping IP addresses within a location.
- Sublocations can reference IP address ranges (e.g., 10.10.20.2 to 10.10.20.250).
- After you add a sublocation, the Zscaler service automatically creates a sublocation named **other** on the Locations page. The **other** sublocation is created, by default, for IP addresses that are sent to the cloud from a location that is not already defined in the sublocation. You can rename the **other** sublocation if desired. If the **Enable IPv6** option is enabled for your location, the Zscaler service automatically creates a sublocation named **other6** in addition to the **other** sublocation. You can rename the **other6** sublocation if desired. See image.
- After you add a sublocation to a location created in the Zscaler Admin Console, the **Workload traffic type** and **Workload Traffic Group** are applied as the default location type and the location group for the sublocation, respectively.
- When you add a sublocation to an **Extranet**-type location, the **Extranet** location type is applied automatically. The extranet sublocation uses the DNS serverand traffic selectorof the extranet location it was created for. To learn more, see [Configuring an Extranet](https://help.zscaler.com/zia/configuring-extranet).
- You can use a previously deleted sublocation name when you create a new sublocation, but you cannot use a deleted name when you edit an existing one. To learn more, see [Naming Locations & Sublocations](https://help.zscaler.com/zia/about-locations#naming-locations-sublocations).
- Although IP addresses within a location cannot overlap, the same IP address can exist in multiple locations.

To learn more, see [Viewing Sublocations](https://help.zscaler.com/zia/viewing-sublocations) and [Configuring Sublocations](https://help.zscaler.com/zia/configuring-sublocations).

[Image: Other and other6 sublocations added automatically to the Sublocations table on the Locations page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-surrogate-ip","lastmod":"2026-06-09T10:48Z","nid":"1399531"} -->
## Understanding Surrogate IP

- Source: https://help.zscaler.com/zia/understanding-surrogate-ip
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Authentication & Administration > User Management & Authentication Settings > Understanding Surrogate IP
- Last modified: 2026-06-09T10:48Z
- Summary: Information on surrogate IP and the requirements necessary to enable it for the Zscaler service.

In certain deployments from known locations, you can enable the Zscaler surrogate IP service to map a user to a private IP address so it applies the user's policies, instead of the location's policies, to traffic that it cannot authenticate, which includes:

- Applications that do not support cookies, such as Google Earth and SkyDrive.
- HTTPS transactions that are not decrypted.
- Transactions that use unknown user agents.

If a user browses the internet from multiple private IP addresses, the surrogate IP service maps all the private IP addresses to the user. The service also associates the transactions with the user in the logs.

The surrogate IP service maps a private IP address to only one user at a time and retains the mapping until:

- The configured idle time ends.
- The user logs out of a session or logs out of the Zscaler service.
- Another user sends authenticated transactions from the same private IP address.

Zscaler does not recommend using the surrogate IP service with multi-session Virtual Desktop Infrastructure (VDI) environments because the service maps the same private IP address to all users sharing that virtual machine (VM). This can lead to associating traffic transactions to incorrect users in the Zscaler logs.

This service maps the private IP address to a new user if a different user logs in to the Zscaler service from the same private IP address. If the mapping changes more than 3 times a minute (i.e., 3 different users log in and surf the internet from the same private IP address within a minute), the service stops mapping users to the private IP address for 5 minutes and applies location policies to the transactions that do not support authentication during these 5 minutes.

Additionally, an organization can subscribe to one or more [dedicated proxy ports](https://help.zscaler.com/zia/configuring-dedicated-proxy-ports) and associate them with a location. If you enable this feature on a location with at least one subscribed port, the service maps the public IP address and not the internal or private IP address to the user, so it can apply user-level policies to remote user traffic that it cannot authenticate.

Zscaler recommends that you enable surrogate IP for non-browser apps, such as Windows Store apps.

## Benefits

With surrogate IP, a user can authenticate to the service in one web browser and does not have to authenticate again if they open another web browser or use non-browser applications.

## Requirements

To use this feature, your organization must use one of the following methods to forward traffic to the service:

- A [GRE](https://help.zscaler.com/zia/configuring-gre-tunnels) or [IPSec](https://help.zscaler.com/zia/configuring-ipsec-vpn-tunnel) tunnel without NAT.
- Forward [proxy chaining](https://help.zscaler.com/zia/configuring-proxy-chaining) with the **Enable XFF Forwarding** option turned on for the location or sublocation.
- Your organization subscribes to a dedicated proxy port.

Also, the location or sublocation must have **Enforce Authentication** turned on. To learn more about enabling surrogate IP on locations and sublocations, see [Configuring Locations](https://help.zscaler.com/zia/configuring-locations) and [Understanding Sublocations](https://help.zscaler.com/zia/understanding-sublocations).

## Limitations

- If you disable this feature, Zscaler cannot tag all user traffic as authenticated after the user has authenticated successfully in at least one web browser. For example, if the user authenticates to the Zscaler service in Chrome and opens Firefox, then the user is prompted to authenticate again in Firefox.
- This service should not be used with multi-session VDI machines because all users sharing the VM have the same private IP address. This can lead to associating the transactions with an incorrect user in the Zscaler logs.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-third-party-proxy-chaining","lastmod":"2026-06-24T04:50Z","nid":"1401541"} -->
## Understanding Third-Party Proxy Chaining

- Source: https://help.zscaler.com/zia/understanding-third-party-proxy-chaining
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Forwarding Control > Third-Party Proxy Chaining > Understanding Third-Party Proxy Chaining
- Last modified: 2026-06-24T04:50Z
- Summary: Information on third-party proxy chaining.

Users who use the Zscaler service can also use other cloud security, archival or services. For example, organizations that require Zscaler’s security service for all of their outbound traffic might still want to use third-party services for additional layers of security or compliance purposes. The Third-Party Proxy Chaining feature allows Zscaler to successfully integrate with these services.

This feature uses forwarding policies, which allow you to define what traffic needs to be forwarded to a third-party proxy service. Based on the forwarding rules configured, Zscaler forwards the matching web traffic to the proxies specified in the policy for further processing. Zscaler functions as a child proxy or a downstream proxy to the third-party service.

To learn the step-by-step configuration of this feature, see [Configuring Third-Party Proxy Chaining](https://help.zscaler.com/zia/configuring-third-party-proxy-chaining).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-user-authentication-frequency","lastmod":"2026-06-10T11:07Z","nid":"1399521"} -->
## Understanding User Authentication Frequency

- Source: https://help.zscaler.com/zia/understanding-user-authentication-frequency
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Authentication & Administration > User Management & Authentication Settings > Understanding User Authentication Frequency
- Last modified: 2026-06-10T11:07Z
- Summary: Information on user authentication frequency and why Zscaler recommends having the authentication frequency set to only once.

Zscaler offers multiple options for how often users are required to authenticate to the Zscaler service. The authentication frequency options are:

- Daily
- Only Once
- Once Per Session
- Custom

These options don't apply to users with Zscaler Client Connector.

To learn more about these options and how to configure them, see [About Authentication Default Settings](https://help.zscaler.com/zia/about-authentication-default-settings).

Zscaler recommends that you choose **Only Once** as your authentication frequency. This is the default authentication interval. Choosing **Only Once**as the authentication frequencyallows for a seamless experience for the end user. The Zscaler service only needs to authenticate users once to set the cookie. After users have logged in, they do not need to authenticate again as long as the cookie is saved in the browser. Typically, the cookie expires in about two years. However, to log out of Zscaler, users must log out of the service explicitly or delete the cookie from their browser.

See below for information regarding concerns you might have when choosing **Only Once**as your authentication frequency.

## Security Concerns

The following information addresses security concerns when setting the authentication frequency to only once.

### Zscaler Authentication Cookies

The Zscaler service uses cookies to determine if a user has been authenticated. To learn more about the types of cookies the Zscaler service uses, see [About Zscaler Cookies](https://help.zscaler.com/zia/about-zscaler-cookies).

Zscaler issues an authentication cookie encrypted with SSL for the gateway cloud; therefore, that cookie can only be set and read from the gateway SSL site. It also can't be sniffed on the network. When a user browses to a website, the proxy can only get cookies from that website. It issues a redirect to the gateway to fetch the cookie, and then validates it. If the gateway cookie is valid, the proxy generates a new domain cookie for that website and issues a redirect to it. So the cookie, for the website to which the user browsed, provides the user identity for the Zscaler proxy. This domain cookie is rotated for every 12 hours.

If a user steals a domain cookie, that user can browse the internet through Zscaler to that website for up to 12 hours maximum. They cannot browse to another website if they do no have the gateway SSL cookie and the cookie generation algorithm for domain cookies.

### Stolen Device & User Termination

If the user's device is stolen, the culprit can use it to browse the internet through Zscaler as that user. Alternatively, if a user is terminated, but has authenticated to the Zscaler service on a personal device, then that user can browse the internet through Zscaler. However, this is not a security issue because the Zscaler cookie does not give access to any privileged resources. The culprit might first try to disable the Zscaler traffic redirection because all of their actions on the stolen device are logged.

Private Access (ZPA) and [Zscaler Client Connector](https://help.zscaler.com/zscaler-client-connector/what-is-zscaler-client-connector) do not use cookies for authentication. This is the recommended mechanism for companies that use Private Access or use Zscaler as an identity proxy.

## Active Directory Server Reliability and Scalability

The following information addresses the Active Directory (AD) server reliability and scalability when setting the authentication frequency to more than once.

### Authenticating More Than Once

If you choose **Only Once**as the authentication frequency, authentication is completely transparent to your end users during maintenance or a downtime window of your AD server. If you choose an authentication frequency that requires users to authenticate to the Zscaler service more than once, your users are authenticated against your AD server on a regular basis. For example, if you choose **Daily** as the authentication frequency, all of your users must authenticate themselves against the AD server everyday when they access the internet. You must ensure that your server can scale to service these requests.

## Updating Information

The following information addresses information updates when setting the authentication frequency to more than once.

### Adding, Updating, and Deactivating Users & Groups

[User information](https://help.zscaler.com/zia/about-users) and [group information](https://help.zscaler.com/zia/about-groups) is updated when either a user is authenticated or the Zscaler server synchronizes data from the directory server.

If you choose **Only Once** as the authentication frequency, user and group information is only updated when synchronization is performed. If you do not synchronize the information with a directory server, you can either add and delete users manually, update the group information, or modify the group in the Zscaler Admin Console.

Zscaler also exposes the API to update the information via third-party IdP vendors, such as Okta.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-user-risk-score","lastmod":"2026-11-05T20:06Z","nid":"1474841"} -->
## Understanding User Risk Score

- Source: https://help.zscaler.com/zia/understanding-user-risk-score
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Advanced Threat Protection > Understanding User Risk Score
- Last modified: 2026-11-05T20:06Z
- Summary: Information on the User Risk Score functionality, how User Risk Score is evaluated, and how customers can use it.

Zscaler analyzes your organization's user behavior trends and builds a risk profile dynamically by assigning a User Risk Score to each user. The User Risk Score allows you to tailor your access control policies and security policies to individual users and gain visibility into your organization's user behavioral patterns to determine the security risk associated with those behaviors. By defining policies based on the User Risk Score criteria, you can identify and prevent high-risk users from gaining access to crown jewel applications and other sensitive applications until their risk profile improves. Zscaler evaluates a wide range of users' risky behavior trends, including behaviors that have resulted in past victimization by cyberattacks, near-miss malware infections, and suspicious behaviors, to determine the future risk posed by individual users to the organization's security.

Following are some of the core applications of the User Risk Score:

- Implement dynamic access control policies.
- Monitor organization's overall risk, assess key factors that can be improved, and prioritize remediation efforts.
- Monitor risky users on an individual basis and understand how (and why) their risk is trending.

The User Risk Score serves as a powerful tool for network and security teams to drive zero-trust dynamic access control policies, safeguarding inbound and outbound internal application traffic and internet traffic. It also provides insightful information into an organization's risk posture and helps them adapt their security posture dynamically to the ever-evolving threat landscape. The User Risk Score plays a crucial role in Zscaler's Advanced Threat Protection by providing security intelligence and information on how users can be a threat to an organization's network security and helping organizations identify and eliminate threats. To learn how the User Risk Score is calculated, see the User Risk Score Evaluation.

## Benefits of Using User Risk Score

The User Risk Score offers the following benefits and enables you to:

- Implement low-maintenance, zero-trust dynamic access control policies based on individual users' risk scores to enhance your organization's security posture and adapt your security infrastructure to evolving threats.
- Enforce a combination of dynamic rulesets (e.g., [access policy](https://help.zscaler.com/zpa/about-access-policy) and [device posture profiles](https://help.zscaler.com/zscaler-client-connector/about-device-posture-profiles)) and static rulesets (e.g., [URL Filtering](https://help.zscaler.com/zia/about-url-filtering) and [Cloud App Control](https://help.zscaler.com/zia/about-cloud-app-control)) based on User Risk Score to secure access to crown jewel applications and other high-risk, sensitive applications without placing broad restrictions on user access.
- Accelerate threat detection and response by leveraging the data collected on individual users' risky behaviors recorded for malware infections or suspicious activities.
- Gain deep visibility into your organization's overall risk posture by using the analytics report generated by Zscaler and take preventive measures to safeguard your network against cyberthreats.
- Take advantage of the User Risk Score's usage across the Zscaler platform, driving policies for Internet & SaaS (ZIA) and Private Access (ZPA) and feeding data into [Risk360](https://help.zscaler.com/risk360/what-risk360) for comprehensive risk visibility and management. Leverage Zscaler's integrations with leading [security operations tools](https://help.zscaler.com/zscaler-technology-partners/operations) to share the same telemetry and incident alert context with third-party tools.

## User Risk Score Evaluation

Zscaler analyzes user behaviors and quantifies the security risk exhibited by individual users by using a metric called User Risk Score. The User Risk Score computation happens in Internet & SaaS and then it is propagated to Private Access. Each user authenticated to Internet & SaaS is dynamically assigned a risk score value after it's calculated using a proprietary algorithm. In Private Access, you can use the computed User Risk Score without any change, or you can override the risk score for users at the individual level to allow more flexibility in access policies.

Internet & SaaS provides an option to reset the User Risk Score to **Low** for individual users. To learn more, see [About Users](https://help.zscaler.com/zia/about-internet-saas-users).

The User Risk Score consists of two components:

- **Static (baseline) Risk Score**: A static score is established based on a user's behavior over the past 7 days and is updated every 24 hours.
- **Real-time Risk Score**: The real-time score updates the baseline (i.e., static score) every two minutes throughout the day, changing whenever a user interacts with known or suspected malicious content. The real-time risk score is reset to the static baseline score at a 24-hour window and the process continues.

To determine the User Risk Score for each user, Zscaler tracks and evaluates a wide range of user behaviors. Zscaler considers over 65 indicators of risky behaviors and classifies them into three major categories to assign appropriate risk scores. User behaviors that fall into one of the following categories affect the risk score:

- **Post-infection behavior**: Includes user behaviors that have resulted in past victimization by cyberattacks (e.g., presence of botnet traffic or command-and-control traffic indicates that the user or the device has already been compromised). See the list of indicators under this category.
- **Pre-infection behavior**: Includes a range of user behaviors that lead to near-miss malicious infections (e.g., blocked malware, known or suspected malicious URLs, phishing sites, pages with browser exploits, and more). See the list of indicators under this category.
- **Suspicious behavior**: Includes user engagement in suspicious behavior that could lead to a breach in security (e.g., policy violations, risky activities such as browsing URLs placed on the allowlist or denylist, DLP compliance violations, anonymizing sites, and more). Suspicious behaviors are similar to pre-infection behaviors but are less severe and are less likely to lead to a malicious infection. See the list of indicators under this category.

The user risk scoring varies across the categories due to the different levels of threat impact presented by the indicators within each category. For example, a blocked malicious URL (i.e., suspicious behavior) does not pose a serious threat to a security breach compared to an active malware infection (i.e., post-infection behavior). When users exhibit these behaviors, a threat is typically detected in the user's traffic during the security policy evaluation and the transaction is logged against the policy blocking the traffic. The policy match information in the log data serves as a basis for identifying whether a user has engaged in a risky behavior, and then it is subsequently used in the User Risk Score computation process.

When the log data is collected and aggregated by a user, the risk score computation begins. During risk score computation, various factors that influence the impact and effectiveness of each indicator are taken into consideration and scaling factors are used where necessary to ensure a more accurate risk assessment for the users. Examples of these variables include but are not limited to:

- The category to which the indicator belongs
- The severity of the imminent threat or the actual threat detected
- The frequency of the threat occurrence and the length of infection

## Enforcing Dynamic Policies Based on User Risk Score

This section provides information on how organizations can take advantage of the dynamic nature of the User Risk Score to implement dynamic access policies and security policies, customized to individual users' risk profiles.

By defining the User Risk Score as a policy criterion, you can configure the following policies in Private Access and Internet & SaaS to provide controlled user access to applications and services and safeguard your critical assets and data:

- Access Policy in Private Access
- URL Filtering Policy in Internet & SaaS
- Cloud App Control Policy in Internet & SaaS
- Data Loss Prevention (DLP) Policy in Internet & SaaS

To learn more about the individual policies and how the User Risk Score can be used as the policy criteria, see the policy configuration articles.

## Data Visualization and Analytics

You can view the Risk Score Report, a graphical representation of the User Risk Score metrics generated by Zscaler to perform data analysis, by going to Analytics > Risk360 in the Zscaler Admin Console. On the Risk360 page, a comprehensive view of the organization's overall risk score metrics is displayed, including the top risky users with the highest User Risk Scores. Using the Top Risky Users widget, you can drill down the metrics for individual users to gather information, including but not limited to:

- User's current risk score and risk score trend over a specific timeline
- List of events that influenced the risk score in a chronological order
- DLP violations made by the user
- List of unsanctioned cloud applications accessed by the user
- List of risky URLs that the user attempted to access

Furthermore, the risk score assigned to the users influences your organization's overall risk score. By using the Company Risk Score Report, you can examine how risk scores are distributed across your users and locations and also compare your organization's risk score distribution with your peer organizations and benchmark against industry standards. To learn more, see [About the User Risk Report](https://help.zscaler.com/zia/user-risk-report) and [About the Company Risk Score Report](https://help.zscaler.com/zia/about-company-risk-score-report).

In addition to accessing the built-in analytics report, you can set up configurations to feed the log data into [Risk360](https://help.zscaler.com/risk360/what-risk360) for comprehensive, real-time risk management and gain actionable insights into investigating and remediating critical issues. You can also leverage Zscaler's integrations with leading [security operations tools](https://help.zscaler.com/zscaler-technology-partners/operations) to allow the same telemetry and incident alert context that feeds into risk scoring to be shared with tools like security information and event management, Security Orchestration, Automation and Response (SOAR), and Extended Detection and Response (XDR) to streamline workflows.

Access control policies are generally static and do not automatically adapt to the constantly changing threat landscape, therefore demanding broad, restrictive policies for users. In contrast, Zscaler allows you to create dynamic access control policies by leveraging the User Risk Score, which assigns a dynamic risk score to individual users and keeps it updated periodically based on the users' latest behavior trends, while taking advantage of Zscaler's latest threat intelligence. By understanding the different types of user risks and behaviors associated with cyberthreats, organizations can implement dynamic access control policies and proactively protect their critical assets and data. Moreover, policies based on user risk profiles can be combined with other dynamic rulesets (e.g., [device posture profiles](https://help.zscaler.com/zscaler-client-connector/about-device-posture-profiles)) and static rulesets (e.g., [URL Filtering](https://help.zscaler.com/zia/about-url-filtering) and [Cloud App Control](https://help.zscaler.com/zia/about-cloud-app-control)) to protect an organization from potential breaches without placing broad restrictions on user access to resources, and therefore strike the right balance between security and end-user productivity. To learn more about dynamic policy configuration, see the Enforcing Dynamic Policies based on User Risk Score.

The User Risk Score provides deep visibility into an organization's risk posture and allows them to monitor the organization's risk exposure over time, focus on high-risk operation areas, prioritize remediation efforts, and improve their key risk management strategies. Organizations also compare their user risk distribution metrics with peer organizations and benchmark against industry standards. To learn more about the data insights presented by the User Risk Score metrics, see Data Visualization and Analytics.

On the user level, you can examine the risk score trend for individual users, proactively act on sudden spikes in a user's risk score, review the events or user activities that contributed to the risk score, initiate threat response to an active threat instantaneously, and more. Based on the User Risk Score trends observed, you can also take passive measures to educate and train users on security awareness and risky user behaviors that can be potentially exploited by adversaries. To learn more about the data insights presented by the User Risk Score metrics, see Data Visualization and Analytics.

Indicators of post-infection behavior include blocked actions that were attempted after a user was infected, such as:

- Botnet traffic
- Command-and-control traffic

Indicators of pre-infection behavior include a range of blocked actions that would likely have led a user to be infected, such as:

- Malware blocked by Zscaler's Advanced Threat Protection or inline Sandbox
- Blocked known or suspected malicious URLs
- Blocked websites with known or suspected phishing content
- Blocked pages with known browser exploits
- Blocked known or suspected adware and spyware
- Blocked pages with a high [Page Risk Index score](https://help.zscaler.com/zia/configuring-advanced-threat-protection-policy#pagerisk)
- Quarantined pages
- Blocked files with known vulnerabilities
- Blocked emails containing viruses
- Detected mobile app vulnerabilities

Indicators of suspicious behavior include policy violations and attempts to access risky sites, files, etc. that could lead to an infection, such as:

- URLs placed on the denylist
- DLP compliance violations
- Pages with known dangerous ActiveX controls
- Pages vulnerable to cross-site scripting (XSS) attacks
- Possible browser cookie theft
- Use of Internet Relay Chat (IRC) tunneling
- Anonymizing sites
- Blocks or warnings from secure browsing about an outdated/disallowed component
- Peer-to-peer (P2P) site denials
- Webspam sites
- Attempts to browse blocked URL categories
- Mobile app issues including denial of the mobile app, insecure user credentials, location information leaks, personally identifiable information (PII), information identifying the device, or communication with unknown servers
- Tunnel blocks
- Fake proxy authentication
- SMTP (email) issues including rejected password-encrypted attachments, unscannable attachments, detected or suspected spam, rejected recipients, DLP blocks or quarantines, or blocked attachments
- Intrusion Prevention System (IPS) blocks of crypto mining and blockchain traffic
- Reputation-based blocks of suspected adware/spyware sites
- Disallowed use of a DNS-over-HTTPS site

Access policies allow you to define granular access controls for your organization's users. You can use different parameters and attributes as criteria to determine which user can access which applications. By using the User Risk Score as a criterion, you can choose to allow only low-risk users to access crown jewel applications. For example, you can add a low-risk score criterion to all rules with Rule Action set to Allow Access. To learn more, see [Configuring Access Policies](https://help.zscaler.com/zpa/configuring-access-policies).

URL filtering allows you to apply granular policies to restrict access to malicious websites, control bandwidth usage and user productivity, and limit an organization's exposure to liability. By defining the User Risk Score as a policy criterion, you can choose to prevent users from accessing certain web content unless they meet the required risk score. For example, you can configure a policy to block access to URLs belonging to the Newly Registered and Observed Domains category for users with a high risk score. To learn more, see [Configuring the URL Filtering Policy](https://help.zscaler.com/zia/configuring-url-filtering-policy).

This policy allows you to control access to cloud applications at a granular level, based on users, tenants, domains, and activities. By defining the User Risk Score as a policy criterion, you can choose to block access to high-risk applications for users unless they meet the required User Risk Score. For example, you can configure a policy to restrict users with high and medium risk scores from accessing File Sharing applications, such as OneDrive or Dropbox. To learn more, see [Adding Rules to the Cloud App Control Policy](https://help.zscaler.com/zia/adding-rules-cloud-app-control-policy).

Data Loss Prevention (DLP) policy allows you to monitor, detect, and prevent the leakage of sensitive data from your organization. By defining the User Risk Score as a policy criterion, you can choose to restrict users from transmitting sensitive data unless they meet the required User Risk Score. For example, you can configure a policy to block traffic of users with high risk scores when they access or transmit sensitive data (e.g., Social Security Numbers, Passport Number, etc.) matching a pattern. To learn more, see [Configuring DLP Policy Rules with Content Inspection](https://help.zscaler.com/zia/configuring-dlp-policy-rules-content-inspection) and [Configuring DLP Policy Rules without Content Inspection](https://help.zscaler.com/zia/configuring-dlp-policy-rules-without-content-inspection).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-workload-groups","lastmod":"2026-07-15T21:06Z","nid":"1468556"} -->
## Understanding Workload Groups

- Source: https://help.zscaler.com/zia/understanding-workload-groups
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Workload Groups > Understanding Workload Groups
- Last modified: 2026-07-15T21:06Z
- Summary: Information on what is a workload group in the Zscaler Admin Console.

A workload group is a collection of resources deployed on the public cloud service provider, such as the Amazon Web Services (AWS) platform managed by an organization. A workload can be a virtual machine (VM) instance, serverless functions, and containers. It can be associated with user-defined tags and cloud service provider-generated attributes. These tags or attributes are key-value pairs. You can view the deployed workloads and their respective tags discovered on the Cloud & Branch Connector [Partner Integrations](https://help.zscaler.com/cloud-branch-connector/about-partner-integrations) page in the Zscaler Admin Console.

You can define a workload group by building an expression using different tag types and key-value pairs in the Zscaler Admin Console. A workload group is used to logically group all the workloads with user-defined tags and cloud service provider-defined attributes that align with the tag expression of that workload group. The first line of each workload group expression is always defined by a tag type followed by suitable key-value pairs. While building an expression, you should ensure that the key-value pair used aligns with the tags and attributes defined for the workload on the public cloud service provider platform. The expression build can have multiple tag types and key-value pairs connected using AND or OR operations.

You can use a maximum of 8 key-value pairs to build the expression for a workload group.

A workload group can be used as a criterion in Internet & SaaS (ZIA) policies such as SSL/TLS Inspection, Firewall Filtering, URL Filtering, and Data Loss Prevention (DLP) to apply security policies to the workload traffic.

For example, consider workload group A with the following expression:

```
VM[(Environment = Prod) OR (SecurityGroup = Load Balancer)]
AND
VPC[(Region = Europe)]
```

The workloads with user-defined tags and attributes that match the expression are considered a part of workload group A. Therefore, when workload group A is added as a criterion in the Internet & SaaS policies, the traffic from the workloads under workload group A is forwarded by Cloud Connectors to the Zero Trust Exchange (ZTE), and the selected security policies are applied.

Ensure that your organization has a subscription to one of the Workloads SKUs and an account with Cloud & Branch Connector in the Zscaler Admin Console. When subscribed, contact Zscaler Support to enable the Workload Discovery Service Endpoint to access the Workload Groups feature.

## Workload Resources

Workload groups are created using hierarchical scopes, meaning each workload inherits the tags (key-value pair) from the VPC, subnet, VM, and Network Interface resources. When creating [workload groups](https://help.zscaler.com/zia/about-workload-groups), if you select the tag type **Any**, you can add tags from any of the resources. However, if there is a conflict with the tags such as duplication of tag keys, you need to choose the appropriate resource to specify that tag.

For example, let us consider a Bastion host having different tags (key-value pair) than the other workloads you have configured. The VPC resource tag type has a tag APP=ACME (key-value pair). However, for the same tag type, the Bastion host has the tag APP=Bastion. In this case, the workload inherits both the tags, and the tag key is duplicated. To resolve this conflict, you can provide alternate permissions by selecting the tag on the VM resource tag type. Then, specify the VM as the tag type for the workload. The tag APP=Bastion is only considered based on the hierarchical scopes.

Zscaler supports the following tag types or resources:

- Network Interface
- Subnet
- VM
- VPC

Zscaler also provides an **Attribute** as a tag type. The user does not define an attribute through tags. However, it is defined by a cloud service provider such as AWS. Zscaler supports the following attributes:

- **GroupId**: The ID of the security group assigned to the attached Elastic Network Interface (ENI). This can identify the AWS Lambda function workload.
- **GroupName**: The name of the security group assigned to the attached ENI.
- **ImageId**: The ID of the image used to launch the instance.
- **PlatformDetails**: The platform. Zscaler also supports AWS Lambda and other services when not used in the context of EC2.
- **Vpc-id**: The ID of the virtual private cloud (VPC) that ENI runs in. The Vpc-id attribute as a tag type is different from the VPC resource tag type. When configuring a workload expression, if you select the **Attribute** tag type, and then select Vpc-id as the tag key, then you must add the VPC ID given by AWS as the tag value. However, if you select the **VPC** resource tag type instead of Attribute, and then select Vpc-id as the tag key, you can add any user-defined tag value for the Vpc-id key.
- **IamInstanceProfile-Arn**: The Amazon Resource Name (ARN) of the IAM instance profile.

Every IP address discovered on an ENI contains all the user-defined tags from the tag types that Zscaler supports: `Network Interface`, `Subnet`, `VM`. and `VPC`. Additionally, the attributes derived from the workload are added to the Attributes list.

The final expression of the workload group built using different tag types and key-value pairs displays a 2-dimensional table with a single operator in each row and column.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-zscaler-authoritative-dns-servers","lastmod":"2026-12-02T06:13Z","nid":"1402121"} -->
## Understanding Zscaler Authoritative DNS Servers

- Source: https://help.zscaler.com/zia/understanding-zscaler-authoritative-dns-servers
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > Understanding Zscaler Authoritative DNS Servers
- Last modified: 2026-12-02T06:13Z
- Summary: Information on Zscaler Authoritative DNS servers and their features.

Zscaler authoritative DNS servers support EDNS0 client subnet options of the EDNS0 protocol. To learn more, refer to [RFC 7871: Client Subnet in DNS Queries](https://tools.ietf.org/html/rfc7871) and [RFC 2671: Extension Mechanisms for DNS (EDNS0)](https://tools.ietf.org/html/rfc2671). These authoritative DNS servers can accurately identify the origin of the DNS requests by looking into the client subnet options and return precise DNS responses based on the user's location.

For example, let's consider a client from a remote location in South Africa requesting DNS resolution for `gateway.zscalertwo.net` using Google public DNS (8.8.8.8). The request is routed to the nearest Google service location in Switzerland. The DNS recursive resolver in Switzerland then contacts the zscalertwo authoritative name servers located in Washington D.C. If the client request includes the client subnet options, then the authoritative DNS server in Washington D.C. identifies the client's origin. It then returns the Virtual IP (VIP) address of the Zscaler service location in Johannesburg or Capetown, whichever is the closest one to the client in South Africa.

This feature helps significantly reduce the latency between the users and Zscaler PoP by routing the users to the nearest PoP. It widely benefits the end users who use public DNS servers such as OpenDNS, Google, Infoblox, and so on.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-zscaler-cloud-architecture","lastmod":"2026-09-29T17:31Z","nid":"1399756"} -->
## Understanding the Zscaler Cloud Architecture for Internet & SaaS

- Source: https://help.zscaler.com/zia/understanding-zscaler-cloud-architecture
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Understanding the Zscaler Cloud Architecture for Internet & SaaS
- Last modified: 2026-09-29T17:31Z
- Summary: Information on the Zscaler Central Authority (CA), Public Service Edges for Internet & SaaS (ZIA) and Nanolog Clusters.

Zscaler operates the world's largest security-as-a-service (SECaaS) cloud platform to provide the industry's only 100% cloud-delivered web and mobile security solution. The highly scalable, global, multi-cloud infrastructure features three key components: the Zscaler Central Authority (CA), Public Service Edges for Internet & SaaS (ZIA), and Nanolog clusters.

## Zscaler Central Authority

The Internet & SaaS Central Authority (CA) is the brain and nervous system of a Zscaler cloud. It monitors the cloud and provides a central location for software and database updates, policy and configuration settings, and threat intelligence. The CA consists of one active server and two servers in passive standby mode. The active CA replicates data in real time to the two standby CAs, so any of them can become active at any time. Each server is hosted in a separate location to ensure fault tolerance.

## Public Service Edges for Internet & SaaS

Public Service Edges for Internet & SaaS are full-featured, inline internet security gateways that inspect all internet traffic bidirectionally for malware, and enforce security and compliance policies. An organization can forward its traffic to any Public Service Edge in the world or use the advanced Geolocalization IP resolution capability of Zscaler to direct its users' traffic to the nearest Public Service Edge. When the user moves to a different location, the policy follows the user, with the Public Service Edge downloading the appropriate policy. Customer traffic is not passed to any other component within the Zscaler infrastructure. The TCP stack on the Public Service Edge runs in user mode, and is specially crafted to ensure multitenancy and data security. Public Service Edges never store any data to disk. Log data generated for every transaction is compressed, tokenized, and exported over secure TLS connections to Log Routers that direct the logs to the Nanolog cluster, hosted in the appropriate geographical region, for each organization. Public Service Edges are always deployed in active-active load balancing mode all over the world, and the CA monitors the health of Public Service Edges to ensure availability. To learn more, see [Understanding Public Service Edges for Internet & SaaS](https://help.zscaler.com/zia/about-public-service-edges).

## Nanolog Clusters

Nanolog clusters store transaction logs and provide reports. Each cluster consists of one active server and two servers in passive standby mode. The active Nanolog immediately replicates data to the other two servers, so any of them can become active at any time, with no data loss. Each Nanolog server is hosted in a separate location to ensure fault tolerance. Every second, a Nanolog cluster receives logs from all over the world, correlates them to a specific customer organization, and writes them to disk for high-speed retrieval of reporting and analytics. A Nanolog cluster processes up to 1.2+ billion logs per day. Additionally, Zscaler offers a [Nanolog Streaming Service (NSS)](https://help.zscaler.com/zia/understanding-nanolog-streaming-service), which uses a virtual appliance to stream web and firewall traffic logs in real time from the Zscaler Nanolog to the customer’s security information and event management (SIEM) system.

[Image: Zscaler Cloud Architecture Image]

Additionally, each cloud has various support systems and servers, including:

- Sandbox servers, where files selected for behavioral analysis are sent for analysis and reports are stored. To learn more, see [Viewing Sandbox Reports and Data](https://help.zscaler.com/zia/viewing-sandbox-reports-data).
- PAC file servers, which host Zscaler PAC files and custom PAC files uploaded to Zscaler. Configuring browsers to use PAC files is one of the traffic forwarding methods that Zscaler supports. To learn more, see [About Hosted PAC Files](https://help.zscaler.com/zia/about-hosted-pac-files).
- The Zscaler Admin Console, which provides an intuitive, multi-tenant interface for policy management and reporting.
- Log Routers, which ensure logs for each organization are stored in the appropriate Nanolog cluster.

All components communicate with each other over an encrypted SSL/TLS tunnel.

Finally, Zscaler Feed Central is a separate Zscaler cloud that is used solely for the centralized distribution of various feeds to the Zscaler clouds. Zscaler has a number of partnerships with Microsoft, Google, RSA, Verisign, and others for getting data feeds, including feeds for URL filtering, anti-virus definitions, and IP reputation. Zscaler Feed Central distributes its threat intelligence and other feeds to the CA, which then sends updates to the Public Service Edges, ensuring that every Public Service Edge has the latest version of the URL database and the latest malware and threat information.

An organization is provisioned on one cloud and its traffic is processed by that cloud only. To learn more, see [Understanding Zscaler Cloud Names](https://help.zscaler.com/unified/understanding-zscaler-cloud-names).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-zscaler-cookies","lastmod":"2026-06-17T08:14Z","nid":"1399511"} -->
## Understanding Zscaler Cookies

- Source: https://help.zscaler.com/zia/understanding-zscaler-cookies
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Authentication & Administration > User Management & Authentication Settings > Understanding Zscaler Cookies
- Last modified: 2026-06-17T08:14Z
- Summary: Information on the different cookies the Zscaler service uses.

The Zscaler service uses cookies to determine whether a user has been authenticated. A cookie is a text file that is set by a website and stored by a user's web browser on the local disk for future use. Websites use cookies for a number of reasons, including user authentication, internet activity tracking, or session information storage (so the website can show relevant content in the future).

The Zscaler service uses the following types of cookies:

- **Gateway cookie**: This cookie contains a string that provides login information, including if the user is logged in to the Zscaler service and the number of times the user logged in.
- **Domain cookie**: After a user logs in to the Zscaler service, the service sets an additional cookie for each domain to which a user browses. This enables the service to identify which domains a user has visited, so it won’t require the user to log in again. This cookie is set by the Public Service Edge for Internet & SaaS (ZIA).
- **Acceptable Usage Policy (AUP) cookie**: The Zscaler service sets this cookie when a user accepts the AUP. This cookie is set by the Public Service Edge.

The service needs to authenticate users only once to set the gateway cookie. However, you can require users to authenticate more often based on your organization's needs.

The Zscaler service marks the following user traffic against the user's location instead of the user due to the absence of authentication cookies:

- All the CONNECT method requests.
- Requests from UNKNOWN user agents that do not support cookies.
- Traffic destined to globally exempted websites, i.e., all the websites that are included in the Exempted URL Categories.
- Traffic destined to locally exempted websites, i.e., all the websites that are included in the Exempted URLs list.
- SSL traffic that is not decrypted.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-zscaler-managed-business-continuity-cloud","lastmod":"2026-12-02T06:15Z","nid":"1529409"} -->
## Understanding Zscaler-Managed Business Continuity Cloud

- Source: https://help.zscaler.com/zia/understanding-zscaler-managed-business-continuity-cloud
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > Business Continuity > Understanding Zscaler-Managed Business Continuity Cloud
- Last modified: 2026-12-02T06:15Z
- Summary: Information on the Zscaler-managed Business Continuity Cloud service and its components used to provide seamless business transactions during critical failures of Zscaler service locations.

This feature is in limited availability. To learn more, contact your Zscaler Account team.

Critical outages of cloud services, such as Zscaler service locations, might lead to interruption of business activities, resulting in financial and productivity issues, and damage to the company’s reputation. To maintain traffic flow during outages, organizations are focusing on business continuity planning (BCP) to ensure critical services are available at all times.

To support BCP for organizations, Zscaler offers a secure service, Business Continuity Cloud, that allows users to access the internet and private applications when the Internet & SaaS (ZIA) and Private Access (ZPA) clouds are unreachable. The Business Continuity Cloud is a fully isolated and dedicated private cloud that is hosted in a third-party service location to ensure cyber and data protection during critical failures. This private cloud maintains your organization's entire traffic flow, adhering to the configured Zscaler policies, eliminating the need to maintain on-premises business continuity infrastructure.

This service has two components: a private data plane and a private control plane. The private data plane leverages the functionalities of Private Service Edges for Internet & SaaS and Private Service Edges for Private Access. The private control plane leverages the Zero Trust Exchange (ZTE) components, such as Private Policy Cache and Private PAC Server, and Private Cloud Controllers for Private Access.

Failure scenarios of Zscaler cloud can be classified as follows:

- **Blackouts**: Blackout scenarios include service location outages or severe connectivity issues in which organizations cannot forward traffic to the impacted Zscaler service location.
- **Brownouts**: Brownout scenarios include unexpected technical issues or internet failure that could be caused by events such as physical damage to the internet cable.
- **Critical Failure**: Critical failure scenarios include global Zscaler cloud outages or other issues with Internet & SaaS and Private Access clouds. Though the probability of a critical failure is low, it could severely affect organizational operations. The Business Continuity Cloud service mainly helps organizations stay connected and protected during critical failure scenarios, where public clouds are unreachable.

To subscribe to the Business Continuity Cloud service, contact your Zscaler Sales Representative.

The following sections provide more details on the Internet & SaaS and the Private Access business continuity mode:

- Internet & SaaS Business Continuity Cloud
- Private Access Business Continuity Cloud

The Internet & SaaS Business Continuity Cloud leverages the functions of the Private Service Edges and extends its capabilities by adding a Private Policy Cache service and Private PAC Server during business continuity mode.

- **Private Service Edge**: Private Service Edges provides the functionality of a Public Service Edge. The Business Continuity Cloud service provides dedicated private cloud infrastructure to ensure consistent security policies are applied to an organization’s traffic during critical events.
- **Private Policy Cache**: The Private Policy Cache stores full policy configurations for the organization and updates them regularly, ensuring they are accessible during critical outages. It is integrated into the existing Private Service Edges to apply the last known good policies to the traffic flow during failover to the private cloud.
- **Private PAC Server**: The Private PAC Server helps clients retrieve PAC files and reroute traffic to back up private cloud infrastructure during failures.

The following prerequisites and limitations apply to the business continuity mode:

- Prerequisites
- Limitations

The Internet & SaaS Business Continuity Cloud supports Zscaler Client Connector Z-Tunnel 1.0, PAC files, IPSec tunnel, and GRE tunnel connectivity. The following limits apply:

- Only GRE tunnels with [cookie authentication](https://help.zscaler.com/zia/about-zscaler-cookies) disabled continue to work seamlessly in business continuity mode. No additional configuration is required in the Zscaler Admin Console. If you have [cookie authentication](https://help.zscaler.com/zia/about-zscaler-cookies) enabled, you need to configure GRE tunnels with a separate source IP address, and have cookie authentication disabled for Business Continuity Cloud for each user location.
- Zscaler Tunnel (Z-Tunnel) 2.0 is not supported in business continuity mode.
- Configuration limitations:
  - New user authentication or new user enrollment is not supported in business continuity mode.
  - Any recent organizational policy updates might not take immediate effect. Only the last known good policy configurations apply to outgoing traffic in business continuity mode.
  - After a public cloud software upgrade, the Business Continuity Cloud upgrade is intentionally delayed to provide additional isolation against upgrade-related issues. This results in a delayed update of any new organization policies or configurations for fault isolation reasons.

Ensure that the following prerequisites are met for Internet & SaaS business continuity:

- The end users' machines are running Zscaler Client Connector versions 4.6 and later for Windows.
- Zscaler disaster recovery is enabled in Zscaler Client Connector for end users.
- All security policies are configured before entering business continuity.
- The GRE tunnel locations are configured with authentication disabled to support business continuity.
- (optional) A customer-hosted PAC server is available for hosting the Disaster Recovery for Internet & SaaS PAC file to redirect traffic to the Private Service Edge.

The Private Access Business Continuity Cloud leverages the functions of the Private Service Edges, App Connectors, and Private Cloud Controller to ensure continued access to private applications in business continuity mode. To learn more, contact your Zscaler Account team.

For prerequisites and limitations, see [Understanding Business Continuity](https://help.zscaler.com/zpa/understanding-business-continuity).

- **Private Access Private Cloud**: Private Access Private Clouds are the logical grouping of Private Cloud Controller groups, App Connector groups, Private Service Edge groups, and log receivers. It helps with uninterrupted access to applications without any manual intervention in business continuity mode. To learn more, see [About Private Clouds](https://help.zscaler.com/zpa/about-private-clouds).
- **Private Service Edge**: Private Service Edges and App Connector leverage private clouds and Private Cloud Controller when the Private Access cloud is unavailable. The Private Service Edges contacts the Private Cloud Controller associated with the private cloud for the control channel, configuration updates, and logging.
- **Private Cloud Controller**: Private Cloud Controller work with the Private Service Edges to keep services running when the Private Access cloud is unavailable. In business continuity mode, the Private Cloud Controller helps download and distribute customer configurations and redirect traffic to the private cloud. To learn more, see [About Private Cloud Controllers](https://help.zscaler.com/zpa/about-private-cloud-controllers).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/understanding-zscaler-managed-dedicated-ip","lastmod":"2026-12-11T08:57Z","nid":"1468221"} -->
## Understanding Zscaler-Managed Dedicated IP

- Source: https://help.zscaler.com/zia/understanding-zscaler-managed-dedicated-ip
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Forwarding Control > Dedicated IP > Zscaler-Managed Dedicated IP > Understanding Zscaler-Managed Dedicated IP
- Last modified: 2026-12-11T08:57Z
- Summary: Information on Zscaler's cloud-based service that allows organizations to obtain IP addresses managed by Zscaler and use them as their dedicated source IP address for applications.

Zscaler's customers often access destinations that require traffic to egress from a specific IP address that is unique to the organization for authentication. However, when the traffic is forwarded through Zscaler, the client IP address reaching the destination is replaced with a Zscaler IP address, which leads to the traffic being blocked. In such scenarios, organizations might have to risk bypassing some traffic from the Zscaler service, creating a security gap.

To avoid bypassing security checks, Zscaler offers a cloud-based service that allows organizations to be provisioned with dedicated IP addresses and use them as the source IP addresses for their traffic. This enables your users to access SaaS applications or domains that restrict access based on the traffic's source IP address. To learn more about the use cases, see [Using Dedicated IP](https://help.zscaler.com/zia/using-dedicated-ip).

To enable dedicated IP addresses for your tenant, follow these steps:

1. Contact your Zscaler Account team to enable the Dedicated IP feature for your Internet & SaaS (ZIA) tenant.
2. Provide a list of Zscaler service locations where dedicated IP addresses are needed.
3. Zscaler provisions dedicated IP addresses for selected Zscaler service locations in the Zscaler Admin Console. An organization is assigned two IP addresses for each service location they are subscribed to. It is possible to increase the number of IP addresses to be allocated at each service location based on your entitlement.
4. After provisioning, you can [configure dedicated IP gateways](https://help.zscaler.com/zia/configuring-dedicated-ip-gateways). These dedicated IP gateways are used to forward traffic through the assigned dedicated source IP address.
5. [Configure dedicated IP forwarding policies](https://help.zscaler.com/zia/configuring-forwarding-policy#dedicated-Ip) and specify all the criteria to be met for forwarding the traffic. Choose the appropriate dedicated IP gateway configured in the previous step to forward traffic using your dedicated egress source IP addresses.

Zscaler recommends subscribing to the Dedicated IP service at a minimum of two Zscaler service locations for redundancy.

Zscaler-Managed Dedicated IPs are not offered in China. For users in China, use the [China Premium and China Premium Plus services](https://help.zscaler.com/zia/managing-internet-saas-use-china). Contact your Zscaler Account team for more information.

You can view the IP addresses provisioned for your organization on the Infrastructure > Internet & SaaS > Network Policies > Dedicated IP > IP Addresses page in the Zscaler Admin Console. Configure granular [forwarding policies](https://help.zscaler.com/zia/configuring-forwarding-policy) in the Zscaler Admin Console to forward traffic using the dedicated IP addresses. Zscaler ensures the traffic is secure and that the source IP address is a dedicated IP address assigned to you.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/updating-app-finding-status","lastmod":"2024-05-15T07:06Z","nid":"1479481"} -->
## Updating the App Finding Status

- Source: https://help.zscaler.com/zia/updating-app-finding-status
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > SaaS Security > 3rd-Party App Governance > Using 3rd-Party App Governance > Updating the App Finding Status
- Last modified: 2024-05-15T07:06Z
- Summary: How to update an app's finding status

html PUBLIC "-//W3C//DTD HTML 4.0 Transitional//EN" "http://www.w3.org/TR/REC-html40/loose.dtd"

Findings indicate security or posture issues identified and associated with an app or a user. Each finding has a short background, recommendation, MITRE mappings, and a severity level that impacts the app risk score. You can set the status of an app finding to one of the following:

- **Unattended**: The finding has yet to be dismissed or resolved. This is the default status of any new finding.
- **Dismissed**: The finding has been dismissed.
- **Resolved**: The recommended action is taken on the app and the finding has been resolved.

You can view and update the app finding status on the [App Panel Overview tab](https://help.zscaler.com/zia/about-app-panel#app-panel-overview).

To update the app finding status:

1. Select an app.

The App Panel opens.

1. On the **Overview** tab, go to the finding for which you want to update the status.
2. From the drop-down menu next to the finding, select the appropriate status for the finding. See image.

The **Update Finding Status** window appears.

1. (Optional) Enter the reason for changing the app's finding status, and click **Save**. See image.

The finding status is updated successfully, and the app risk score is recalculated and updated. After the status is updated, the finding is removed from **Unattended**list and added to **Resolved** or **Dismissed** list on the App Panel **Overview** tab.

The update of the app finding status is recorded as an activity on the[Activities tab](https://help.zscaler.com/zia/about-app-panel#app-panel-activities) and the audit log.

You can revert the finding to its default status by setting the status back to **Unattended**.

[Image: Screenshot of App Finding Drop Down]

[Image: Screenshot of Update Finding Status Window]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/updating-app-risk-score","lastmod":"2025-10-17T05:18Z","nid":"1479546"} -->
## Updating the App Risk Score

- Source: https://help.zscaler.com/zia/updating-app-risk-score
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > SaaS Security > 3rd-Party App Governance > Using 3rd-Party App Governance > Updating the App Risk Score
- Last modified: 2025-10-17T05:18Z
- Summary: How to update the risk score for an app.

The risk score represents the risk an app poses to your environment. It is automatically calculated by the system based on the compounded risk the app poses, app attributes, findings, and blast radius. You can view and change the risk score for an app in the [App Inventory](https://help.zscaler.com/zia/about-app-inventory) or the [App Panel](https://help.zscaler.com/zia/about-app-panel)header. You can also influence the risk score by dismissing or resolving findings. To learn more, see [Updating the App Finding Status](https://help.zscaler.com/zia/updating-app-finding-status).

- Update the App Risk Score in App Inventory
- Update the App Risk Score in the App Panel Header

To update the app risk score:

1. In the left-side navigation, go to **Inventory**.
2. In the App Inventory, hover over the risk score you want to update, and click on it.
3. From the drop-down menu, select the risk score for the app. See image.

The**Update App Risk Score** window appears.

1. (Optional) Enter the reason for changing the risk score, and click **Save**. See image.

The risk score is updated successfully, and the update is recorded on the [Activities tab](https://help.zscaler.com/zia/about-app-panel#app-panel-activities) and the audit log.

To update the app risk score:

1. Select an app.

The App Panel opens.

1. In the App Panel header, click the risk score to update it.
2. From the drop-down menu, select the risk score for the app. See image.

The**Update App Risk Score** window appears.

1. (Optional) Enter the reason for changing the risk score, and click **Save**.

The risk score is updated successfully, and the update is recorded on the [Activities tab](https://help.zscaler.com/zia/about-app-panel#app-panel-activities) and the audit log.

The defined risk score will override any future system recalculations. You can revert to the default score.

To revert to the default risk score from the App Panel header or the App Inventory:

1. Click the **Refresh** icon next to the risk score. To view the default risk score, hover over the **Refresh** icon. See image.

A confirmation window appears.

1. Click **Yes** to proceed.

See image.

[Image: App Panel showing Risk Score Drop-Down Menu]

[Image: Screenshot of Refresh Icon]

[Image: Screenshot of Revert Risk Score Confirmation Window]

[Image: Screenshot of Update Risk Score Window]

[Image: App Inventory showing the Risk Score Drop-Down Menu]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/updating-control-severity","lastmod":"2025-04-09T23:51Z","nid":"1514926"} -->
## Updating the Control Severity

- Source: https://help.zscaler.com/zia/updating-control-severity
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > SaaS Security > Posture Management > Posture Management - Advanced > Updating the Control Severity
- Last modified: 2025-04-09T23:51Z
- Summary: How to update the control severity in Advanced SSPM.

The control severity is determined using the MITRE technique severity score, whose calculation considers actual prevalence and risk level of associated Common Vulnerabilities and Exposures (CVEs) to evaluate the technique’s true risk. You can view and change the severity level of a control on the [Posture page](https://help.zscaler.com/zia/about-posture) or the [Control Panel](https://help.zscaler.com/zia/about-control-panel) header.

- Update the Control Severity on the Posture Page
- Update the Control Severity on the Control Panel Header

To update the control severity:

1. On the Posture page, hover over the control severity you want to update and click it.
2. From the drop-down menu, select the severity level for the control. See image.

The **Update Control Severity Level**window appears.

1. (Optional) Enter the reason for changing the severity level and click **Save**.

See image.

The severity level is updated successfully, and the update is recorded on the [Audit Log](https://help.zscaler.com/zia/about-control-panel#Audit-Log) tab.

To update the control severity:

1. Select a control.

The Control Panel opens.

1. On the Control Panel header, click the control severity to update it.
2. From the drop-down menu, select the severity level for the control. See image.

The **Update Control Severity Level** window appears.

1. (Optional) Enter the reason for changing the severity level and click **Save**.

The severity level is updated successfully, and the update is recorded on the [Audit Log](https://help.zscaler.com/zia/about-control-panel#Audit-Log)tab.

The defined control severity will override any future system recalculations. You can revert to the default severity.

To revert to the default severity from the Control Panel header or the Posture page:

1. Click the **Refresh** icon next to the severity. See image. A confirmation window appears.
2. Click **Yes** to proceed. See image.

[Image: Screenshot of Update Control Severity Level Window]

[Image: Screenshot of Control Severity Posture Page Drop-Down Menu]

[Image: Screenshot of Control Severity Control Panel Drop-Down Menu]

[Image: screenshot of Refresh Icon]

[Image: screenshot of Revert Severity Confirmation Window]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/uploading-apps-bulk","lastmod":"2024-07-04T07:17Z","nid":"1450396"} -->
## Uploading Apps in Bulk

- Source: https://help.zscaler.com/zia/uploading-apps-bulk
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > SaaS Security > 3rd-Party App Governance > Using 3rd-Party App Governance > Uploading Apps in Bulk
- Last modified: 2024-07-04T07:17Z
- Summary: How to upload apps in bulk in 3rd-Party App Governance.

If you have multiple apps to manually add to the App Inventory, you can save time by uploading them in bulk using their client IDs.

To upload apps in bulk:

1. In the left-side navigation, go to**Inventory**.
2. Click the **Upload Apps** icon in the upper-right corner.

See image.

The **Upload Applications** window appears.

1. In the **Upload Applications** window, enter the client IDs you want to add, separated by commas.

See image.

You can use any delimiter, not just a comma (`,)`.

1. Click **Upload**.

A summary appears. Apps in **Pending** mode are submitted for sandboxing. After some time, you receive an email when they are uploaded.

See image.

You can also manually upload apps from 3rd-Party App Governance's App Catalog to your inventory. To learn more, see [Searching for Apps](https://help.zscaler.com/zia/searching-apps).

[Image: Screenshot of the Upload Apps icon]

[Image: Screenshot of the Upload Applications window]

[Image: Screenshot of applications pending upload]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/uploading-new-client-certificate-index-tool-configuration","lastmod":"2026-11-06T06:10Z","nid":"1546796"} -->
## Uploading New Client Certificate for an Index Tool Configuration

- Source: https://help.zscaler.com/zia/uploading-new-client-certificate-index-tool-configuration
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Data Loss Prevention > DLP Index Tool > Uploading New Client Certificate for an Index Tool Configuration
- Last modified: 2026-11-06T06:10Z
- Summary: Information on uploading a new client certification for the Index Tool configuration in the Zscaler Admin Console.

To upload a new client certificate for an Index Tool configuration:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Data Security**> **Common Resources**> **Index Tool**.
2. Click the **Upload New Client Certificate** icon next to the Index Tool configuration in the table. See image. The **New Client Certificate** drawer appears.
3. In the **New Client Certificate** drawer, you can do the following: See image.
  1. Click **Download Config** to download the instance information required for generating a new client certificate.
  2. **Upload Provisioning Blob**:
    - Click **Enter Blob Data** to enter the provisioning blob data manually.
    - Click **Upload Blob File** to upload the provisioning blob data as a file.
  3. Click **Upload**.
4. View the provisioning blob details in the **View Details** section.
5. Click**Close**.

The uploaded client certificate is required for deploying new virtual instances.

[Image: The Upload icon for uploading new client certificate for the Index Tool configuration]

[Image: The New Client Certificate drawer for the Index Tool configuration]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/url-format-guidelines","lastmod":"2026-06-25T01:48Z","nid":"1399316"} -->
## URL Format Guidelines

- Source: https://help.zscaler.com/zia/url-format-guidelines
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > URL Filtering > URL Format Guidelines
- Last modified: 2026-06-25T01:48Z
- Summary: Formatting guidelines for entering URLs when configuring policies or settings in the Zscaler Admin Console.

The following guidelines are for entering URLs when configuring policies or settings in the Zscaler Admin Console.

- Enter URLs in lowercase letters only. Enter www.safemarch.com, and not www.Safemarch.com.
- The URL must not contain the protocol schema. Do not enter http://www.safemarch.com; instead, enter www.safemarch.com.
- URLs should have the host.domain format.
- The URL must not contain an underscore ("_") in the top-level domain (TLD) or the second-level domain (SLD). However, it's allowed in the subdomain or the subdirectories of a URL. For example, the URLs www.safemarch.c_om or www.safe_march.com aren't valid, but ww_w.safemarch.com or www.safemarch.com/resources_1 are valid.

If a URL doesn't have a subdomain, then underscore ("_") is allowed in the SLD. For example, the URL safe_march.com is valid, but www.safe_march.com is not. The underscore ("_") alone cannot be a subdomain. For example, www_.safemarch.com is valid, but _.safemarch.com is not.

- You cannot add a URL that is only a TLD. For example, you cannot add ".gov" as a URL. As TLDs are so widely used, including them in policies has the potential to cause major disruption.
- Only use ASCII characters.

When adding URLs to a custom URL category, if a single URL uses an invalid format, the request is rejected and produces an error code. A valid URL must meet the following requirements:

- The URL must use a standard URI format.
- The URL length cannot exceed 1,024 characters.
- The URL cannot contain non-ASCII characters.
- The domain name before the colon (":") cannot exceed 255 characters.
- The domain name between periods (".") cannot exceed 63 characters.

- A leading period (".") functions as a wildcard to the left of the named URL up to 5 subdomain levels deep (i.e., the same policies are applied to the subdomains, as well) or matches exactly to the named URL or matches to the named URL with any directory or file to its right. Thus, the entry .safemarch.com also applies to: To exactly match only with the stated domain or subdomain entry, avoid the leading period. For example, the entry safemarch.com applies to safemarch.com or safemarch.com/company/webinars.
  - atlanta.safemarch.com
  - serv3.serv2.serv1.atlanta.safemarch.com
  - safemarch.com
  - safemarch.com/company/webinars
  - serv3.serv2.serv1.atlanta.safemarch.com/company/webinars

The exact match takes priority over the wildcard matches. For example, when a user requests for atlanta.safemarch.com, a category that contains the exact match, atlanta.safemarch.com takes priority over another category that contains the wildcard match, .atlanta.safemarch.com or .safemarch.com.

- Do not use an asterisk ("*") as a wildcard character at the beginning of a domain. For example, .safemarch.com is permitted, while *safemarch.com and *.safemarch.com are not. An asterisk that's included in the URL is treated as a literal character and not as a wildcard.
- Wildcard characters addressing the right side of a stated URL are not explicitly used; they are always assumed. Because of this, the URL entry safemarch.com applies to:
  - safemarch.com:10443
  - safemarch.com/index.htm
  - safemarch.com/work/mail?=next
- If you want to categorize a specific file or directory under the root domain (for example, safemarch.com/resources/ftp.htm or safemarch.com/resources), be aware:
  - safemarch.com/resources or safemarch.com/resources/ftp.htm (with no trailing forward slash) matches the exact string.
  - safemarch.com/resources/ (with trailing forward slash) matches any file or directory underneath it.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/user-provisioning-and-authentication-zscaler-services","lastmod":"2023-05-18T07:06Z","nid":"1451371"} -->
## User Provisioning and Authentication to Zscaler Services

- Source: https://help.zscaler.com/zia/user-provisioning-and-authentication-zscaler-services
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Reference Architecture > User Provisioning and Authentication to Zscaler Services
- Last modified: 2023-05-18T07:06Z
- Summary: The User Provisioning and Authentication to Zscaler Services reference architecture guide steers you through the architecture process, and provides technical deep dives into specific platform functionality and integrations.

The Zscaler Reference Architecture series delivers best practices based on real-world deployments. The recommendations in this series were developed by Zscaler's transformation experts from across the company. This guide will steer you through the architecture process and provide technical deep dives into specific platform functionality and integrations. The Zscaler Reference Architecture series is designed to be modular, so this guide will show you how to configure a different aspect of the platform in order to allow you meet your specific policy goals.

With Zscaler Internet Access (ZIA), you can enable zero trust access to internet sites and web applications. This least-privilege access model gives you the controls to enforce your acceptable use policy (AUP). Unlike traditional firewalls and other controls, Zscaler builds policy based on more than just user credentials. Instead of building and fitting a user into roles, you can design policies with conditions that must be true for your users to be granted access to resources.

[User Provisioning and Authentication to Zscaler Services: Reference Architecture Guide](https://help.zscaler.com/downloads/zia/reference-architecture/user-provisioning-and-authentication-zscaler-services/User-Provisioning-and-Authentication-to-Zscaler-Services-Reference-Architecture.pdf) [Download PDF](https://help.zscaler.com/downloads/zia/reference-architecture/user-provisioning-and-authentication-zscaler-services/User-Provisioning-and-Authentication-to-Zscaler-Services-Reference-Architecture.pdf)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/using-custom-pac-file-forward-traffic-internet-saas","lastmod":"2026-09-02T07:28Z","nid":"1399446"} -->
## Using Custom PAC Files to Forward Traffic to Internet & SaaS

- Source: https://help.zscaler.com/zia/using-custom-pac-file-forward-traffic-internet-saas
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > PAC Files > Using PAC Files > Using Custom PAC Files to Forward Traffic to Internet & SaaS
- Last modified: 2026-09-02T07:28Z
- Summary: How to use a custom PAC file to forward internet traffic to the Internet & SaaS (ZIA).

Zscaler allows you to host up to 10 versions of your custom PAC files at a time in the Zscaler Admin Console. You can create multiple versions for the same PAC file and can stage them for testing before deployment. When you add a PAC file, you can check its syntax and correct any errors before you save it.

Default PAC file limits:

- The number of PAC files allowed per organization is 256. Contact Zscaler Support to increase the limit of allowed PAC files to 1,024.
- The size limit of each PAC file that you can upload is 256 KB. Contact Zscaler Support to increase the PAC file size limit to a maximum of 2 MB.

PAC file changes immediately impact your organization's traffic. If you're editing a PAC file, verify the changes and apply them during your organization's maintenance window. Zscaler highly recommends that you save a copy of your current PAC file before applying any changes.

## Prerequisites

- Ensure that you review the [best practices](https://help.zscaler.com/zia/best-practices-writing-pac-files).
- Test the newly edited or created PAC file on a local machine before production deployment.

On the Hosted PAC Files page, you can:

- Add a Custom PAC File
- Create a Branch for the Custom PAC File
- Manage Different Versions of the Custom PAC File
- Delete a Custom PAC File Version

To add a PAC file to the Zscaler service:

1. Go to **Infrastructure** > **Internet & SaaS** > **Traffic Forwarding** > **Hosted PAC Files**. The page lists the default PAC files and any other custom files that were uploaded to the Zscaler service.
2. Click **Add PAC File**. See image.
3. In the **Add PAC File** window:
  - **PAC File Name:** Enter a name for the PAC file. The name you enter here applies to all the additional versions of the PAC file. The name cannot exceed 255 characters and cannot include spaces.
  - **Description:** Enter a description of the PAC file. The description cannot exceed 255 characters.
  - **Domain:** This field displays the domain name that your organization provided when it first registered. If there are multiple domain names, select the domain to which the PAC file applies. This selection applies to all the additional versions of the PAC file.
  - **Obfuscate URL**: Enable this field to obfuscate the PAC file URL. This selection applies to all the additional versions of the PAC file. You cannot modify (enable or disable) the Obfuscate URL field for a saved PAC file as it changes the Hosted URL and causes a network shortage because the new Hosted URL must be redistributed to all your users. Users using the old Hosted URL are served by the default proxy PAC file instead of the intended custom PAC file. To prevent a shortage and ensure all users are using the new Hosted URL, follow these instructions.
  - **PAC File Contents:**Type or copy and paste your JavaScript. To learn more, see [Writing a Pac File](https://help.zscaler.com/zia/writing-pac-file) and [Best Practices for Writing PAC Files](https://help.zscaler.com/zia/best-practices-writing-pac-files). You can also copy and expand the PAC file contents.
4. Click **Verify PAC File** to check for errors in the syntax. See image. An error message is displayed if the PAC file has errors. You can correct the PAC file and click **Verify PAC File** again to ensure that there are no errors, or you can save the PAC file with errors.
5. Click **Save & Deploy** and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).
  - If the PAC file has no verification errors, enter a commit message in the window that appears and click **Confirm**. The message cannot exceed 255 characters. See image.
  - If the PAC file has verification errors, complete the following sections in the window that appears: See image.
    1. Enter a commit message under the **Save** section. The message cannot exceed 255 characters.
    2. Select `I accept the risk` under the **Deploy** section.
    3. Click **Confirm**.

You can create multiple branches or versions for your PAC file. Zscaler allows you to host up to 10 versions of the PAC file at a time.

When you create more than 10 versions, you are prompted to delete an older version of the PAC file. The versions that are deployed, staged for deployment, or marked as last known good are not available for selection.

To create a new branch for the custom PAC file:

1. On the **Hosted PAC Files**page, click the **View** icon corresponding to the PAC file. See image.
2. On the **Preview Version Details**page, select the version in the **Preview** field of the custom PAC file for which you want to view details. See image.
3. Click **Create Branch**. See image.
4. On the **Create Branch** page:
  1. Select the version that you want to use as a template to create a new branch. You can also click the **Menu** icon to do the following actions: See image.
    - Deploy
    - Mark as Last Known Good
    - Create Branch
    - Export
    - Stage Deployment
  2. View the following information for the selected PAC file version: See image.
    - **PAC File Name**: The name of the PAC file.
    - **Description**: Additional notes or information about the PAC file.
    - **Domain**: The Zscaler domain in which the PAC file is hosted.
    - **Obfuscate URL**: Displays whether the PAC file URL is obfuscated or not.
    - **Status**: Displays the verification and deployment status of the PAC file.
    - **Last Modified On**: The date the PAC file was last modified.
    - **Last Modified By**: The last admin username who modified the PAC file.
    - **Commit Message**: The message entered while saving this version of the PAC file.
  3. Edit the PAC file contents.
  4. Click **Verify PAC File**. You can save the PAC file with or without verification errors.
  5. After PAC file verification, save and activate the changes:
    - Click**Save**. Enter a commit message in the window that appears, and click **Confirm** to save the new version of the PAC file. The message cannot exceed 255 characters. See image.
    - Click **Save & Stage Deployment**. Enter a commit message in the window that appears, and click **Confirm** to stage the new version for testing before deployment. The message cannot exceed 255 characters. See image. You can stage only one PAC file version for deployment at a time, and the hosted URL for that PAC file is different from the deployed version. If you deploy the staged PAC file, then the hosted URL changes to the previously deployed version.
    - Click **Save & Deploy** to deploy the PAC file with immediate effect.
      - If the PAC file has no verification errors, enter a commit message in the window that appears and click **Confirm**. The message cannot exceed 255 characters. See image.
      - If the PAC file has verification errors, complete the following sections in the window that appears: See image.
        1. Enter a commit message under the **Save** section. The message cannot exceed 255 characters.
        2. Select `I accept the risk` under the **Deploy** section.
        3. Click **Confirm**.

You can manage all branches of your PAC file in the Zscaler Admin Console. You can view the deployed version or any other version of the PAC file. You can also compare the contents of any two PAC file versions.

To manage the custom PAC file versions:

1. On the **Hosted PAC Files**page, click the **Manage Versions** icon corresponding to the PAC file. See image. The **Manage PAC File** page appears.
2. On the **Manage Versions** tab, you can do the following:
  1. Compare any two versions of the PAC file:
    1. Click **Compare Two Versions**.
    2. Select any two PAC file versions and then click **Compare Two Versions** again. See image. The comparison table for the selected versions is displayed, and the differences are highlighted.
  2. View the following information:
    - **Version**: The version number of the PAC file.
    - **Date Saved**: Timestamp of when the content in the PAC file was last saved or when a new branch was saved.
    - **Last Updated:**Timestamp of when the PAC file was last updated.
    - **Last Modified By**: The last admin username who modified the PAC file.
    - **Commit Message**: The message entered while saving this version of the PAC file.
    - **Hosted URL**: The hosted URL of the PAC file.
    - **Status**: Indicates the verification status of the PAC file.
    - **Action**: Deploy, mark or remove the **Last Known Good** tag, create a branch, delete, or stage deployment for the PAC file version.
  3. Click the version number to view more details of the PAC file. You are redirected to the **Preview Version Details** page for the selected PAC file version. See image.
3. On the **View Deployed Version** tab, you can view the details of the currently deployed PAC file version. See image.

Zscaler allows you to host up to 10 versions of the PAC file at a time. If you want to create an additional PAC file version (i.e., 11th version), you must delete an older version of that PAC file.

To delete a custom PAC file version:

1. On the**Hosted PAC Files** page, click the **Manage Versions** icon corresponding to the PAC file. See image. The **Manage PAC File** page appears.
2. On the **Manage Versions** tab, locate the PAC file version you want to delete. In the **Action** column, click the **Column** **Menu** icon and select **Delete**. The versions that are tagged as **Deployed**, **Staged for Deployment**, or **Last Known Good** cannot be deleted. See image.
3. In the **Delete PAC Version** window that appears, read the warning message and click **Delete**. See image.

To delete all versions of a custom PAC file, click the **Delete** icon corresponding to that PAC file in the hosted PAC files table.

See image.

## Next Steps

After adding the custom PAC file to the Zscaler Admin Console, you must:

1. [Distribute the PAC file URL to your users.](https://help.zscaler.com/zia/distributing-pac-file-url-my-users)
2. Review the [firewall requirements](https://help.zscaler.com/zia/viewing-firewall-requirements-using-pac-files), and ensure that you have made the necessary configuration changes.

1. On the **Hosted PAC Files** page, click the **View** icon corresponding to the PAC file for which you want to enable or disable the **Obfuscate URL** field.
2. On the **Preview Version Details** page, select the required version of the PAC file and copy the content to the clipboard.
3. Click **Add PAC File**on the **Hosted PAC Files** page.
4. In the **Add PAC File** window, enter the necessary information, such as name, description, and domain for the PAC file.
5. Ensure that you enable or disable **Obfuscate URL**.
6. In the **PAC File Contents** section, paste the content copied from the old PAC file.
7. Click **Save** and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).
8. [Distribute the new PAC file URL to your users](https://help.zscaler.com/zia/distributing-pac-file-url-my-users).

[Image: The Add PAC File button on the Hosted PAC Files page]

[Image: The Add PAC File page with the Verify PAC File button]

[Image: The commit message on the Save & Deploy window]

[Image: The commit message for the PAC file with verification errors on the Save & Deploy window]

[Image: The View icon for a custom PAC file on the Hosted PAC File page]

[Image: The Preview Version selection on the Preview version Details page]

[Image: The Create Branch button in the Preview Version Details page]

[Image: The Menu icon to mark the new version of the PAC file in the Create Branch page]

[Image: The PAC file details on the Create Branch page]

[Image: The commit message for saving the new PAC file branch on the Save window]

[Image: The commit message on the Save & Deploy window]

[Image: The commit message for saving and deploying the new PAC file branch on the Save & Deploy window]

[Image: The commit message for saving and deploying the new PAC file branch with verification errors on the Save & Deploy window]

[Image: The Manage Versions icon on the Hosted PAC Files page]

[Image: The PAC file version numbers on the Manage Versions tab]

[Image: The View Deployed Version tab on the Manage PAC File page]

[Image: The Compare Two Versions button on the Manage Versions tab]

[Image: The Manage Versions icon for deleting PAC Files on the Hosted PAC Files page]

[Image: The Delete button on the Manage Versions tab]

[Image: The confirmation message for deleting PAC Files in the Delete PAC Version window]

[Image: The Delete icon on the Hosted PAC Files page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/using-dedicated-ip","lastmod":"2026-12-02T06:13Z","nid":"1468216"} -->
## Using Dedicated IP

- Source: https://help.zscaler.com/zia/using-dedicated-ip
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Forwarding Control > Dedicated IP > Using Dedicated IP
- Last modified: 2026-12-02T06:13Z
- Summary: Information on Zscaler's offerings for organizations to use unique, dedicated source IP addresses for applications, including customer-managed and Zscaler-managed Dedicated IP services.

When organizations forward their network traffic to the Zscaler cloud, the IP address of the client devices is automatically translated (via Network Address Translation) into a Zscaler-managed IP address from a common pool due to Zscaler's proxy architecture, before the traffic is forwarded to the destination. Although masking client devices' IP addresses behind Zscaler's IP addresses serves as one of the core tenets of Zero Trust Network Access (ZTNA), organizations in the enterprise landscape sometimes need to use their own IP addresses to authenticate and access certain resources.

For example, third-party SaaS applications and domains might use the source IP address of the traffic they receive as a filtering mechanism and restrict access based on the source IP address of the traffic. These applications require the traffic to originate from a preregistered unique IP address, which usually belongs to the organization. These applications deny access to user traffic that originates from other IP addresses within or outside the organization, such as the Zscaler service location's IP address that is not preregistered with the service.

In some cases, applications allow access only if the traffic originates from specific countries where Zscaler's service location might not be present. For example, some government sites hosted in a country might be accessible only from within that country, and if Zscaler does not have a service location within that country, the users of that country would not have access to those government sites.

In such scenarios, organizations might have to risk bypassing some traffic from the Zscaler service, creating a security gap. To overcome this issue, organizations can use [geolocalization IP](https://help.zscaler.com/zia/understanding-geolocalization-ip) [forwarding policies](https://help.zscaler.com/zia/about-forwarding-policies) to forward traffic using IP addresses mapped to the location of the originating request.

In scenarios where the IP address of the source must be fixed and unique for an organization, you can use dedicated IP addresses. These dedicated source IP addresses can either be self-managed or provisioned by Zscaler for your organization.

Zscaler recommends using dedicated IP addresses only for applications that mandate IP-based authentication.

Zscaler offers the following solutions for organizations to use dedicated source IP addresses:

- [Zscaler-Managed Dedicated IP](https://help.zscaler.com/zia/understanding-zscaler-managed-dedicated-ip)
- [Customer-Managed Dedicated IP (or Source IP Anchoring)](https://help.zscaler.com/zia/understanding-source-ip-anchoring)
- [Private Service Edge for Internet & SaaS (ZIA)](https://help.zscaler.com/zia/understanding-private-service-edge)
- [Virtual Service Edge for Internet & SaaS (ZIA)](https://help.zscaler.com/zia/about-virtual-service-edges)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/using-default-pac-files-forward-traffic-internet-saas","lastmod":"2026-10-28T11:56Z","nid":"1399461"} -->
## Using Default PAC Files to Forward Traffic to Internet & SaaS

- Source: https://help.zscaler.com/zia/using-default-pac-files-forward-traffic-internet-saas
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > PAC Files > Using PAC Files > Using Default PAC Files to Forward Traffic to Internet & SaaS
- Last modified: 2026-10-28T11:56Z
- Summary: How to use default PAC files to forward traffic to Internet & SaaS (ZIA).

The Zscaler service hosts 4 non-editable default PAC files, recommended.pac, proxy.pac, mobile_proxy.pac, and kerberos.pac, which are all configured to automatically forward all browser traffic to the nearest Public Service Edge for Internet & SaaS (ZIA).

The service recommends that you deploy the **recommended.pac** file to your organization's devices. If necessary, your organization can use more than one PAC file. For example, you can use one PAC file for mobile devices and another for all other devices. Use the [Kerberos PAC file](https://help.zscaler.com/zia/using-default-zscaler-kerberos-pac-file) if you are deploying [Kerberos authentication](https://help.zscaler.com/zia/about-kerberos-authentication). You can also use a [custom PAC file](https://help.zscaler.com/zia/using-custom-pac-file-forward-traffic-internet-saas) to forward web traffic to the Zscaler service.

[Image: Zscaler's default PAC files]

To use the default PAC file that is hosted by the Zscaler service:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Infrastructure** > **Internet & SaaS** > **Hosted PAC Files**.
2. Copy the **Hosted URL** of the default PAC file. See image.
3. [Distribute the PAC file URL to your users.](https://help.zscaler.com/zia/distributing-pac-file-url-my-users)

[Image: Recommended PAC file's hosted URL]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/using-default-zscaler-kerberos-pac-file","lastmod":"2026-11-13T20:06Z","nid":"1399586"} -->
## Using the Default Zscaler Kerberos PAC File

- Source: https://help.zscaler.com/zia/using-default-zscaler-kerberos-pac-file
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Authentication & Administration > User Management & Authentication Settings > Kerberos Authentication > Using the Default Zscaler Kerberos PAC File
- Last modified: 2026-11-13T20:06Z
- Summary: How to use the default Kerberos PAC file to forward user traffic to the Zscaler service when using Kerberos authentication.

All users who leverage Kerberos for authentication must configure their browsers to use PAC files to forward their traffic to the Zscaler service, even if their location has established an IPSec or VPN tunnel to forward traffic to the service.

Zscaler provides a default Kerberos PAC file. The following is information and tips about using the Keberos PAC file:

- Kerberos requires that the Public Service Edges for Internet & SaaS (ZIA) be addressed as FQDNs. To accommodate this requirement, the Kerberos PAC file contains the variables ${GATEWAY_HOST} and ${SECONDARY_GATEWAY_HOST}, which the service substitutes with the domain names of the primary and secondary Public Service Edges.
- The Keberos PAC file forwards web traffic to port 8800 of the Public Service Edge. The Public Service Edges challenge all traffic that they receive on port 8800 for a Negotiate Authentication (Kerberos) ticket for the Zscaler service.
- If your organization has a KDC proxy (with Microsoft DirectAccess) deployed for remote user access, the KDC proxy traffic is also sent to the Public Service Edge, resulting in authentication failure. Therefore, you must create a new PAC file that includes a line to bypass the KDC proxy:

```
if shExpMatch(host,"kdcproxy.domain.com") return "DIRECT";
```

- Traffic destined within the realm must not be forwarded to the Zscaler service, so the Public Service Edge does not challenge any traffic within the realm. Create a new PAC file that includes a line to bypass your organization's realm.
- If the location has Kerberos enabled, then traffic can be forwarded to the proxy ports (80, 443, 9400, 9443) or to the dedicated port associated with that location. The service automatically challenges all explicitly forwarded proxy traffic from that location for a Kerberos ticket for the Zscaler domain.

Zscaler strongly recommends that you either use the Zscaler Kerberos PAC file or copy and paste it to a new PAC file and then add any necessary arguments and exceptions.

Before deploying Kerbero authentication, see [Kerberos Authentication Deployment Guidelines](https://help.zscaler.com/zia/kerberos-authentication-deployment-guidelines) and [Kerberos Requirements](https://help.zscaler.com/zia/about-kerberos-authentication#kerberos-requirements). To learn how to deploy Kerberos, see [Deploying Kerberos Authentication](https://help.zscaler.com/zia/deploying-kerberos-authentication).

## Using the Default Zscaler Kerberos PAC File

To use the default Kerberos PAC file hosted by the Zscaler service:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Infrastructure**> **Internet & SaaS** >**Hosted PAC Files**.
2. Copy the **Hosted URL** of the default Kerberos PAC file. See image.
3. [Distribute the Keberos PAC file URL to your users](https://help.zscaler.com/zia/how-do-i-distribute-pac-file-url-my-users)

[Image: The default Kerberos PAC File on the Hosted PAC Files page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/using-external-load-balancer-virtual-service-edge-clusters-internet-saas","lastmod":"2026-12-08T23:38Z","nid":"1420291"} -->
## Using an External Load Balancer with Virtual Service Edge Clusters for Internet & SaaS

- Source: https://help.zscaler.com/zia/using-external-load-balancer-virtual-service-edge-clusters-internet-saas
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > Service Edges > Virtual Service Edge > Using an External Load Balancer with Virtual Service Edge Clusters for Internet & SaaS
- Last modified: 2026-12-08T23:38Z
- Summary: Information about using an external load balancer for Virtual Service Edge clustering for Internet & SaaS (ZIA) instead of the built-in load balancer.

Zscaler recommends deploying Virtual Service Edge for Internet & SaaS (ZIA) in cluster mode with a minimum of two Virtual Service Edges to ensure redundancy. The virtual machine (VM) images include a load balancer (LB) along with the Virtual Service Edge. Zscaler recommends using the built-in LB. The benefits of using the Zscaler built-in LB are:

- Distributing the traffic to Virtual Service Edges on a per-session basis.
- Monitoring the health of the Virtual Service Edges and pruning those that fail health checks, automatically adding them to the LB when they report good health.
- Updating Virtual Service Edges in a cluster consecutively, resulting in zero downtime during updates.

Using the built-in LB requires enabling Promiscuous mode on the virtualization platform.

Promiscuous mode can instead be restricted to a dedicated port group, which contains just the Zscaler VMs.

If your organization's compliance requirements do not allow you to make the required changes to the virtual switches to use the built-in LB, an external LB can be used instead. There are two options for configuring Virtual Service Edges to use an external LB:

- Clustered Virtual Service Edges Without the Required Switches (Recommended)
- Standalone Virtual Service Edges

## Monitoring

Zscaler recommends using one of the following methods to monitor Virtual Service Edges using an external LB:

- ICMP ping to the service IP. This will ensure services are up and running
- TCP portcheck to the proxy ports
- HTTP probes to an external hosted web server via proxy can also be used. This method will need a suitable policy on the Virtual Service Edge to allow the probes.

You can configure Virtual Service Edges in cluster mode without enabling the required switches. In this mode, because the Virtual Service Edge cannot talk to each other, each one assumes that it is the only member of the cluster and becomes the primary member of the cluster. As a result, all Virtual Service Edges in the cluster declare themselves as primary members of the cluster and own the cluster IP.

To configure an external LB for clustered Virtual Service Edges:

1. Configure your external LB to forward traffic directly to the Virtual Service Edge IP (not the cluster IP).
2. Set the load balancing method to per session basis.
3. (Optional) Enable Client IP based persistence.
4. Configure the external LB to use one of the monitoring methods listed in the Monitoring section of this article. Monitor the Virtual Service Edge IP address (not the cluster IP).

### Updates

Though all members of the cluster declare themselves as primary members of the cluster, from the cloud point of view, they are considered individual members of the same cluster. Therefore, updates occur to the Virtual Service Edges consecutively, resulting in zero downtime when the cluster is updated. Updates can also be scheduled at your convenience. To learn more, see [Configuring Virtual Service Edge Clusters for Internet & SaaS](https://help.zscaler.com/zia/configuring-virtual-service-edge-clusters-internet-saas#Scheduling-Virtual-Service-Edge-Cluster-Updates).

You can deploy the Virtual Service Edges in standalone mode and use an external LB to distribute the load.

To configure an external LB for standalone Virtual Service Edges:

1. Set the load balancing method to per session basis.
2. (Optional) Enable Client IP based persistence.
3. Configure the external LB to use one of the monitoring methods listed in the Monitoring section of this article.

### Updates

Updates for Virtual Service Edges in standalone mode using an external LB should be scheduled to avoid downtime. To learn more, see [Configuring Virtual Service Edge Clusters for Internet & SaaS](https://help.zscaler.com/zia/configuring-virtual-service-edge-clusters-internet-saas#Scheduling-Virtual-Service-Edge-Cluster-Updates).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/using-pac-files-private-service-edge-internet-saas-deployments","lastmod":"2026-10-07T21:06Z","nid":"1400576"} -->
## Using PAC Files: Private Service Edge for Internet & SaaS Deployments

- Source: https://help.zscaler.com/zia/using-pac-files-private-service-edge-internet-saas-deployments
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > Service Edges > Using PAC Files: Private Service Edge for Internet & SaaS Deployments
- Last modified: 2026-10-07T21:06Z
- Summary: Information on how to use PAC files to forward traffic to Private Service Edge for Internet & SaaS (ZIA).

Following are some additional requirements if your organization uses PAC files to forward traffic to Private Service Edge for Internet & SaaS (ZIA):

- Enable a policy on the corporate firewall to allow devices to retrieve PAC files from the Zscaler PAC servers. To learn more, see [Firewall Configuration Requirements: Private Service Edge for Internet & SaaS Deployments](https://help.zscaler.com/zia/firewall-configuration-requirements-private-service-edge-internet-saas-deployments). If the PAC files are used only when users are remote or telecommuting, this step is not required.
- When an organization uses Private Service Edges, the Zscaler service creates a subcloud that maps the domain names `GATEWAY.``<Subcloud Name>``.``<Cloud Name>` and `SECONDARY.GATEWAY.``<Subcloud Name>``.``<Cloud Name>` to the IP addresses of the Private Service Edges and any Public Service Edges for Internet & SaaS that you want to use. This ensures that your web traffic is sent to the specified Public Service Edges only.

Because of this, ensure that the PROXY statement in your PAC file specifies the following:

```
${GATEWAY.
<Subcloud Name>
.
<Cloud Name>
_FX}
${SECONDARY.GATEWAY.
<Subcloud Name>
.
<Cloud Name>
_FX}
```

For example:

```
return "PROXY ${GATEWAY.
example
.
zscaler.net
_FX}:80; PROXY ${SECONDARY.GATEWAY.
example
.
zscaler.net
_FX}:80; DIRECT"
```

To learn more, see [Writing a PAC File](https://help.zscaler.com/zia/writing-pac-file).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/using-sandbox-scanning-portal","lastmod":"2026-10-29T23:25Z","nid":"1399831"} -->
## Using the Sandbox Scanning Portal

- Source: https://help.zscaler.com/zia/using-sandbox-scanning-portal
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Sandbox > Using the Sandbox Scanning Portal
- Last modified: 2026-10-29T23:25Z
- Summary: Information on the Zscaler Sandbox Scanning Portal and how to view the status of files uploaded to the portal.

With Advanced Sandbox, you can manually submit suspicious files for behavioral analysis by uploading them to the [Sandbox Scanning Portal](https://filecheck.zscaler.com).

See image.

After you upload a file, the Sandbox engine performs the following actions:

- Executes and monitors suspicious objects in a controlled sandbox
- Records and analyzes any malicious behaviors
- Applies the [Malware Protection](https://help.zscaler.com/zia/configuring-malware-protection-policy) and [Sandbox](https://help.zscaler.com/zia/configuring-sandbox-policy) policies configured by your organization

## About the Sandbox Scanning Portal Results

After the Sandbox analysis is complete, you can see the following results:

- **File Name**: Displays the name of the file you uploaded.

The file name cannot contain spaces.

- **MD5**:Displays the MD5 value you need to search for the file in the Zscaler Admin Console [Insight logs](https://help.zscaler.com/zia/about-insights-logs) and view the [Sandbox Detail Report](https://help.zscaler.com/zia/viewing-sandbox-reports-data#about-sandbox-detail-report).

The Zscaler service doesn't perform Sandbox analysis if the file is blocked by the [Malware Protection policy](https://help.zscaler.com/zia/configuring-malware-protection-policy), is clean, or was previously analyzed by the Sandbox engine.

- **Uploaded URL**: Displays the URL you need to search for either single or multiple files in the Zscaler Admin Console.
- **Size(bytes)**: Displays the size (in bytes) of the file you uploaded.
- **Status**:This column can display one of the following statuses:
  - **Blocked**: If you see a blocked sign, it indicates that the file was blocked based on the Malware Protection or Sandbox policies. This column also displays why the file was blocked (e.g., due to a virus or malicious behavior).
  - **Check Mark**:If you see a check mark, it indicates one of the following results:
    - The file was clean.
    - The file was unknown and sent for analysis.

Besides the previously mentioned results, no other information about the file is viewable. All files are treated as confidential and the information they contain is not viewable in the Sandbox Scanning Portal.

To check whether the file was clean or sent for analysis, you must view the Sandbox logs, which you can access from the Zscaler Admin Console.

See image.

## Checking the File Status

To check whether the file was clean or sent for analysis:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Data Explorer**>**Internet & SaaS** > **Web Insights**.
2. Select the**Logs** tab.
3. Under **Timeframe**, choose the appropriate time frame. For example, if you sent your files to the Sandbox Scanning Portal within the last day, you can select **Current Day**.
4. Under **Select Filters**, you can choose to verify the status for a single file or for multiple files at once:
  - Check the Status for One File
  - Check the Status for Multiple Files

To learn more about the Sandbox Detail Report, see [About the Sandbox Detail Report](https://help.zscaler.com/zia/viewing-sandbox-reports-and-data#about-the-sandbox-detail-report).

[Image: Sandbox  detail report on the Scanning Portal]

[Image: Sandbox Scanning Portal results]

To check the status of a single file, do one of the following actions:

- Filter by MD5 Value
- Filter by Uploaded URL

1. Under**Select Filters**, choose **Sandbox MD5**.
2. Enter the MD5 value for the file you uploaded to the Sandbox Scanning Portal. If you're pasting the MD5 value, ensure that you haven’t copied any extra spacing before the value, or the search won’t work.
3. Choose **Exact Match** from the drop-down menu.
4. Click **Run Query**.
5. If a log isn’t generated, then the file is clean. If a log is generated, then the file is unknown and sent for analysis.
6. In the **MD5** column, click MD5 to view the Sandbox Detail Report for additional data from the analysis.

If you don't see the **MD5** column, click the **Column** **Menu** icon in the top-right corner of the table, and select **MD5** to add the column.

1. Under **Select Filters**, choose **URL Search**.
2. Ensure the **URL** tab is selected.
3. Enter `https://filecheck.zscaler.com/``<Uploaded URL>`.

Replace <Uploaded URL> with the Uploaded URL that the Sandbox Scanning Portal provided for the file you uploaded. For example, if the Uploaded URL for a file is app/upload?timestamp_load=1477429427028&timestamp_upload=1477436826011, enter `https://filecheck.zscaler.com/app/``upload?timestamp_load=1477429427028&timestamp_upload=1477436826011`.

1. Choose **Contains** or **Starts With** from the drop-down menu.
2. Click **Run Query**.
3. The **Threat Category**column lists the status of the file. If it displays **None**, the file is clean. If it displays **Sent for Analysis**, the Sandbox engine is analyzing the file.

If you don't see the **Threat Category** column, click the **Column** **Menu** icon in the top-right corner of the table, and select **Threat Category** to add the column.

1. In the **MD5** column, click MD5 to view the Sandbox Detail Report for additional data from the analysis. If the file is clean, you won’t see a link.

If you don't see the **MD5** column, click the **Column** **Menu** icon in the top-right corner of the table, and select **MD5** to add the column.

To check the status of multiple files that were uploaded simultaneously:

1. Under **Select Filters**, choose **URL Search**.
2. Ensure **URL** is selected.
3. Enter `https://filecheck.zscaler.com/``<Uploaded URL>`.

Replace <Uploaded URL component> with the first segment of the Uploaded URL. For example, if the Uploaded URL for a file is app/upload?timestamp_load=1477429427028&timestamp_upload=1477436826011, enter `https://filecheck.zscaler.com/``app/upload?timestamp_load=1477429427028`. The first segment of the Uploaded URL is the same for files you upload simultaneously to the Sandbox Scanning Portal.

1. Choose **Contains** or **Starts With** from the drop-down menu.
2. Click **Run Query**.
3. The **Threat Category**column lists the status of the file. If it displays **None**, the file is clean. If it displays **Sent for Analysis**, the Sandbox engine is analyzing the file.

If you don't see the **Threat Category** column, click the **Column** **Menu** icon in the top-right corner of the table, and select **Threat Category** to add the column.

1. In the **MD5** column, click MD5 to view the Sandbox Detail Report for additional data from the analysis. If the file is clean, you won’t see a link.

If you don't see the **MD5** column, click the **Column** **Menu** icon in the top-right corner of the table, and select **MD5** to add the column.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/using-zscaler-cloud-performance-test-tool","lastmod":"2026-12-02T06:16Z","nid":"1402306"} -->
## Using the Zscaler Cloud Performance Test Tool

- Source: https://help.zscaler.com/zia/using-zscaler-cloud-performance-test-tool
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Troubleshooting > Using the Zscaler Cloud Performance Test Tool
- Last modified: 2026-12-02T06:16Z
- Summary: Information on how to use the Zscaler Cloud Performance Test speed test tool.

The Zscaler Cloud Performance Test is a browser-based tool for collecting performance troubleshooting information for end users when connecting to the internet through Internet & SaaS (ZIA). This tool runs several performance tests, such as download or upload bandwidth, between the browser and the [Public Service Edge for Internet & SaaS (ZIA)](https://help.zscaler.com/zia/about-public-service-edges-internet-saas) or [Private Service Edge for Internet & SaaS (ZIA)](https://help.zscaler.com/zia/understanding-private-service-edge-internet-saas) to which the traffic is forwarded.

Zscaler recommends you use our proprietary Cloud Performance Test tool powered by [Digital Experience (ZDX)](https://help.zscaler.com/zdx/what-is-zscaler-digital-experience)over third-party speed test tools, such as Speedtest.net, because these tools introduce additional latency and variables that make it difficult to troubleshoot issues.

## Accessing and Running the Zscaler Cloud Performance Test Tool

Ensure that you are authenticated to Internet & SaaS to access this tool. If you are not authenticated (i.e., working remotely with Zscaler Client Connector enabled), you are prompted to enter your user ID and password.

To access and run the Zscaler Cloud Performance Test tool:

The Zscaler Cloud Performance Test tool is hosted only on HTTP and not on HTTPS. The username is hidden, and only the domain part of the traffic or email is visible. For example, johndoe@zscaler.com is visible as xxxxxxx@zscaler.com.

1. Open your browser and enter [http://speedtest.zscaler.com](http://speedtest.zscaler.com) in the address bar. You are automatically redirected to your Public Service Edge or Private Service Edge instance, which acts as the server for the speed test tool. This tool displays the following information:
  - User Details
  - Service Location Details
  - Geolocation Map
2. Click **Start Speed Test**. The tool calculates the performance parameters and displays the results. To learn more, see Viewing and Downloading the Results.

See image.

You can view the following information about the service location:

- **Service Location Name**: The name of the service location.
- **Location**: The physical location of the service location.
- **Proxy Hostname**: The name of the proxy server.
- **IP**: The IP address of the service location.
- **Cloud Name**: The name of your Zscaler cloud.

You can view the following information about the user:

- **User Name**: The email ID of the user with the hidden username.
- **Location**: The physical location of the user.
- **IP**: The IP address of the user.

The geolocation map displays the geographic location of the user and the connected service location. You can zoom in and out of the map to view regions of interest. You can also view your traffic forwarding method at the bottom of this map.

## Viewing and Downloading the Results

The tool calculates and displays the following results after you initiate the speed test:

- **HTTP Ping**: Displays the average HTTP round-trip time observed in the application layer between the browser and the test server hosted on the Public Service Edge or Private Service Edge. The average time is calculated based on multiple subsequent small HTTP requests. It is measured in milliseconds.
- **HTTP Jitter**: Displays the variation across the HTTP ping measurements. A lower jitter value indicates that the network connectivity is more consistent. It is measured in milliseconds.
- **Download Bandwidth**: Displays the average bandwidth value in Mbps between your device and the Public Service Edge or Private Service Edge based on multiple simultaneous large file downloads from a Zscaler-hosted HTTP test server, excluding outliers. You can hover over the graph to view the average, maximum, and minimum download bandwidth in a particular instance.
- **Upload Bandwidth**: Displays average bandwidth value in Mbps between your device and the Public Service Edge or Private Service Edge based on multiple simultaneous large file uploads to a Zscaler-hosted HTTP test server, excluding outliers. You can hover over the graph to view the average, maximum, and minimum upload bandwidth in a particular instance.
- **Cloud Path (Probe: Zscaler Service Edge to Client)**: Displays the **ICMP Traceroute Latency** in milliseconds and a summarized ZDX path calculated based on a *reverse* ICMP traceroute initiated from the Public Service Edge or Private Service Edge to your device. To learn more, see [What Is Zscaler Digital Experience?](https://help.zscaler.com/zdx/what-is-zscaler-digital-experience) You can use the following views to analyze the Cloud Path from the user's device to the destination:
  - **Hop View**: Click the **magnifying glass** icon to expand the path. Hover over different sections of the path to see details such as latency and packet loss. See image.
  - **Command Line View**: Click this tab to view further details about the Cloud Path, including the hop direction, packet loss in percentage, number of failed and total packets, and latency metrics. See image.
- **Download Results**: Click **Download Results** to download your speed test results as a CSV file.
- **More Diagnostics**: Click **More Diagnostics** to view additional details of your internet performance. To learn more, see Viewing Additional Diagnostics.

See image.

## **Viewing Additional Diagnostics**

You can view additional information about your internet's performance by clicking the **More Diagnostics** option under the Results section. The resulting information differs depending on the Zscaler Client Connector Zscaler Tunnel (Z-Tunnel) you are using.

Irrespective of the Z-Tunnel version, clicking **More Diagnostics** displays the Cloud Path with a change in direction, which is calculated using a *forward* ICMP traceroute.

- Z-Tunnel 1.0
- Z-Tunnel 2.0

When you click **More Diagnostics**, and if you are connected via Z-Tunnel 1.0, you can view the following information:

- **Cloud Path (Probe: Client to Zscaler Service Edge)**: Displays the **ICMP Traceroute Latency** in milliseconds and a summarized path calculated based on the *forward* ICMP traceroute initiated from your device to the Public Service Edge or Private Service Edge. The **Hop View** and **Command Line View** tabs also display a *forward* ICMP traceroute Cloud Path with details such as latency and packet loss, latency metrics, etc.

See image.

When you click **More Diagnostics**, and if you are connected via Z-Tunnel 2.0, the **More Client Connector Diagnostics** section appears.

The **More Client Connector Diagnostics** section displays the following information:

- **File Download Speed**: Displays the Z-Tunnel and direct download speed between your device and the Zscaler service location. The speed is calculated based on a single large file download from a Zscaler-hosted HTTP test server.
- **UDP Throttling**: Displays the speed throttling information such as latency, jitter, packet loss percentage, etc.
- **Cloud Path (Probe: Client to Zscaler Service Edge)**: Displays the **ICMP Traceroute Latency** in milliseconds and a summarized path calculated based on the *forward* ICMP traceroute initiated from your device to the Public Service Edge or Private Service Edge. The **Hop View** and **Command Line View** tabs also display a *forward* ICMP traceroute Cloud Path with details such as latency and packet loss, latency metrics, etc.

See image.

You can view the date and time of the last test executed at the bottom of the page.

[Image: Zscaler Cloud Performance Test tool with details about the service location, the user and a geolocation map]

[Image: The Results in the Zscaler Cloud Performance Test tool]

[Image: The Hop View in Zscaler Cloud Performance Test]

[Image: The Command Line View in the Zscaler Cloud Performance Test tool]

[Image: The changes in cloud path, hop view, command line view with forward ICMP throttling for Z-Tunnel 1.0]

[Image: The changes in cloud path, hop view, command line view with forward ICMP throttling for Z-Tunnel 2.0]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/verifying-users-traffic-being-forwarded-zscaler-service","lastmod":"2026-05-21T21:06Z","nid":"1398991"} -->
## Verifying a User's Traffic is Being Forwarded to the Zscaler Service

- Source: https://help.zscaler.com/zia/verifying-users-traffic-being-forwarded-zscaler-service
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > Verifying a User's Traffic is Being Forwarded to the Zscaler Service
- Last modified: 2026-05-21T21:06Z
- Summary: How to check if a user's traffic is being forwarded to the Zscaler service.

To check if a user's traffic is going to the Zscaler service, on the user's device, go to [ip.zscaler.com](http://ip.zscaler.com). The My IP Address page provides details about the Zscaler cloud to which the device is sending its traffic and links to additional tools you can use to check connectivity.

Zscaler's My IP Address service ([ip.zscaler.com](http://ip.zscaler.com)) might not recognize IPv6 traffic passing through the Zscaler cloud. Exercise caution when using the My IP Address service for troubleshooting or verifying connectivity to the Zscaler cloud [when IPv6 is enabled on the client](https://help.zscaler.com/zia/configuring-ipv6-settings).

On the My IP Address page, you can view the following information:

- The Zscaler cloud and the location of the Public Service Edge for Internet & SaaS (ZIA) to which your traffic is going
- The egress IP address of the Public Service Edge
- The virtual IP address of the Public Service Edge
- The Zscaler hostname of the Public Service Edge instance that is processing your traffic
- The egress IP address of the network from which the Public Service Edge receives traffic
- The IP address of your gateway

[Image: The ip.zscaler.com page that provides labeled details about the Zscaler cloud to which the device is sending its traffic to]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/viewing-and-managing-supported-sspm-policies","lastmod":"2026-10-06T03:51Z","nid":"1486726"} -->
## Viewing and Managing the Supported SSPM Policies

- Source: https://help.zscaler.com/zia/viewing-and-managing-supported-sspm-policies
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > SaaS Security > Posture Management > Posture Management - Essentials > Viewing and Managing the Supported SSPM Policies
- Last modified: 2026-10-06T03:51Z
- Summary: Information on viewing, enabling, or disabling a SaaS Security Posture Management (SSPM) policy.

The SaaS Security Posture Management (SSPM) page allows you to view or manage the supported policies for each application.

If you have Advanced Posture Management enabled via a license, the Posture Management page redirects to the 3rd-Party App Governance Admin Portal. Access the 3rd-Party App Governance Admin Portal for detailed posture reports on supported SaaS applications. To learn more, see [What Is Advanced Posture Management?](https://help.zscaler.com/zia/what-advanced-posture-management) and [About Posture](https://help.zscaler.com/zia/about-posture).

To view the list of supported SSPM policies for each tenant and to manage the status of the policies:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Data Security >** **SaaS Security >** **Posture Management**.
2. From the **Application**drop-down menu, choose the SaaS application you want to view the recommended security policies for. See image.
3. From the **Tenant**drop-down menu, choose the application tenant you want to view the recommended security policies for. See image.
4. Click the **Add**icon (**+**) to further filter the policies by **Compliance Check**, **Risk Level**, and **Status**. Click **Clear**to reset the filters back to the application and tenant. See image.
5. The policy table displays the list of policies based on the set filters. The following columns appear for each policy in the policy table: See image.
  - **Policy**: The name of the policy. You can sort this column. Click a policy name to view the **Policy Details** drawer. The **Policy Details** drawer displays general information about the selected policy including the policy name, resource type, the risk level, the description, the potential threat if the policy is not implemented, policy status, and the applicable compliance. Disable or re-enable the policy based on your organization's required security posture using the toggle button. Click **Save** after disabling or re-enabling the policy status and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console). See image.
  - **Resource Type**: The resource type of the policy. You can sort this column.
  - **Compliance**: The applicable compliance type of the policy. The SSPM policies support FFIEC, GDPR, HIPAA, PCI DSS v3.2, ISO 27001:2013, SOC2 AICPA TSC 2017, NIST 800-53 Rev.5, CIS Microsoft 365 v1.4, CIS Microsoft 365 v3.0, and CIS Google Workspace V1.0.0 compliance types based on the selected tenant.
  - **Risk Level**: The risk level (High, Medium, Low) of the policy. You can sort this column.
  - **Policy Status**: The status of the policy. By default, all the policies are enabled. To learn more about policy statuses, see [About Posture Management Report](https://help.zscaler.com/zia/about-posture-management-report).
    - If enabled, the Zscaler SSPM evaluates the policy for the selected SaaS application and the tenant, and displays the policy’s current status (Pass, Fail, Partial) on the [SaaS Security Reports](https://help.zscaler.com/zia/about-saas-security-posture-report) page.
    - If disabled, the Zscaler SSPM does not evaluate the policy for the selected SaaS application and the tenant, and displays the Disabled status for the policy on the [SaaS Security Reports](https://help.zscaler.com/zia/about-saas-security-posture-report) page.

[Image: Posture Management Page showing list of supported policies]

[Image: The SSPM Policy Details drawer displays the details of the selected policy]

[Image: SSPM Application Filter for Policies]

[Image: SSPM Policy Table Filters]

[Image: SSPM Tenant Filter for Policies]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/viewing-crowdstrike-endpoint-hits-report","lastmod":"2026-09-24T07:06Z","nid":"1401301"} -->
## Viewing the CrowdStrike Endpoint Hits Report

- Source: https://help.zscaler.com/zia/viewing-crowdstrike-endpoint-hits-report
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Partner Integrations > Viewing the CrowdStrike Endpoint Hits Report
- Last modified: 2026-09-24T07:06Z
- Summary: How to view the CrowdStrike Endpoints Hits report in the Zscaler Admin Console.

If you [integrated with CrowdStrike](https://help.zscaler.com/zia/configuring-crowdstrike-integration), you can view information on endpoints that have been exposed to a potentially malicious file. After the Sandbox analyzes a file, you can click the **MD5** hash and choose **View CrowdStrike Endpoint Hits**. The CrowdStrike Endpoint Hits report provides visibility into all the endpoints installed and detected with CrowdStrike Falcon. The CrowdStrike integration leverages the CrowdStrike Falcon endpoint detection and response (EDR) capabilities and allows you to quarantine endpoints detected with the indicator of compromise (IOC). This IOC enrichment is important for:

- Tracing [patient 0 events](https://help.zscaler.com/zia/configuring-patient-0-alert) if the Zscaler service is configured to allow unknown files while sandboxing.
- Threat hunting to prevent attackers from spreading malware and moving laterally across your network.
- Incident responses from an infection caused by lateral movement or an out-of-band channel (e.g., USB).

After the integration is configured, admins can switch to the CrowdStrike Falcon Console to get more contextual information about the detection of the IOC or indicator of attack (IOA) before deciding to quarantine the endpoint or take remedial action with CrowdStrike's Real Time Response (RTR) capabilities.

Zscaler and CrowdStrike are technology partners. To learn more about integrating Zscaler and CrowdStrike, see [the Zscaler and CrowdStrike Deployment Guide](https://help.zscaler.com/zscaler-technology-partners/zscaler-and-crowdstrike-deployment-guide).

## Viewing the CrowdStrike Endpoint Hits Report

To view the CrowdStrike Endpoint Hits report, click the **MD5** hash for any file analyzed by Sandbox and choose **View CrowdStrike Endpoint Hits**.

See image.

## About the CrowdStrike Endpoint Hits Report

In the CrowdStrike Endpoint Hits report, you can view file and endpoint information from the Zscaler service and CrowdStrike.

### Zscaler SandboxFile Properties

In this section, you can view general information about the file from the [Zscaler Sandbox](https://help.zscaler.com/zia/about-sandbox) analysis. The following information appears:

- **Sandbox Category**: The type of file. The following categories appear:
  - **Sandbox Adware**: Files that automatically render advertisements/install adware.
  - **Sandbox Malware/Botnet**: Files that behave like APTs, exploits, botnets, trojans, keyloggers, spyware, and other malware.
  - **Sandbox P2P/Anonymizer**: Files that contain anonymizers and P2P clients.
- **Sandbox Score**: The threat score determined from the Sandbox analysis.
- **Threat Name**: The threat name of the file. Click to go to the [Zscaler Threat Library](https://threatlibrary.zscaler.com/) to learn more about the file.
- **File Type**: The type of file (e.g., Windows Executable).
- **File Size**: The total bytes of the file.
- **MD5**: The MD5 hash of the file. Click to view the [Sandbox Detail Report](https://help.zscaler.com/zia/viewing-sandbox-reports-data#about-sandbox-detail-report).
- **SHA-1**: The SHA-1 hash of the file. You can use it to find identical files.
- **SHA-256**: The SHA-256 hash of the file. You can use it to find identical files.
- **SSDEEP**: The ssdeep hash of the file. You can use it to find partial matches with other suspicious files.

See image.

### File Detected on Endpoints (CrowdStrike)

A list of endpoints on which the file was detected via CrowdStrike.

- **CrowdStrike Agent ID**: The Agent ID (aid) on CrowdStrike. Click to view more information about the endpoint and host in the CrowdStrike portal.
- **Hostname**: The name of the host.
- **Internal IP**: The internal IP address of the host.
- **External IP**: The external IP address of the host.
- **OS Version**: The operating system and version of the host.
- **First Seen**: The first time the file was detected on the endpoint.
- **Last Seen**: The last time the file was detected on the endpoint. You can sort this column.
- **File Status**: The status of the file.
  - **Seen**: The CrowdStrike Falcon agent saw the file on the host.
  - **Detected**: The CrowdStrike Falcon agent triggered a detection based on a process or an operation associated with the file.
  - **Prevented**: The CrowdStrike Falcon agent blocked a process or an operation associated with the file.
- **Endpoint Status**: The status of the endpoint. The following states appear:
  - **Normal**: The endpoint is active and not quarantined. Click **Contain** to call the CrowdStrike API to quarantine the endpoint. This action only appears if the endpoint status is **Normal**.
  - **Contained**: The endpoint is quarantined.
  - **Containment Pending**: The endpoint is being quarantined.
  - **Lift Containment Pending**: The endpoint is being removed from quarantine.

See image.

[Image: View CrowdStrike Endpoint Hits option for the MD5 in Insights Logs.]

[Image: Sandbox File Properties (Zscaler) section in the CrowdStrike Endpoint Hits report.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/viewing-data-discovery-details","lastmod":"2026-12-03T07:26Z","nid":"1443091"} -->
## Viewing Data Discovery Details

- Source: https://help.zscaler.com/zia/viewing-data-discovery-details
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Dashboard & Analytics > Reports > Viewing Data Discovery Details
- Last modified: 2026-12-03T07:26Z
- Summary: Information on viewing drill-down data from the Data Discovery Report.

The Data Discovery Details page allows you to drill down to further analyze your organization's Data Loss Prevention (DLP) data. You can access the Data Discovery Details page from the [Data Discovery Report.](https://help.zscaler.com/zia/about-data-discovery-dashboard)

To open the Data Discovery Details page:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Data Security** > **Inline DLP**> **Data Discovery Report**.
2. Click an item on an interactive chart, or click **Analyze** **More**on a widget. The **Data Discovery Details**page opens.

On the Data Discovery Details page, you can view the following information about your organization's DLP data:

- Time Frame
- Types of Data
- Content Type
- Sub Category
- Applications
- Users

See image.

Additionally, you can take the following actions:

- Export Data
- Customize Column Order

[Image: The Data Discovery Details page shows a drilldown of your DLP data]

Choose a different [time frame](https://help.zscaler.com/zia/about-data-discovery-dashboard#data-discovery-timeframe) from the menu.

Set [filters](https://help.zscaler.com/zia/about-data-discovery-dashboard#data-discovery-filters) to determine the data shown, then click **Apply**.

When the Data Discovery Details page opens, the **Content Type**column is already populated. Each item in the column shows each content type as determined by the filters set at the top of the page, as well as the percentage that the number of objects represents as it relates to the total number of objects in the column. Click an item in the column to drill down further.

If you set the **Content Type**to **ML Categories**, an additional column, Sub Category, is populated with specific subdocument classification of the detected sensitive file.

See image.

Each item in the column shows the number of subcategories associated with the content type selected in the first column, as well as the percentage that the number of objects represents as it relates to the total number of objects in the column. If you have customized the column order, then this number also shows the number of users for each application. If you haven't customized the column order, you can click an item in the column to drill down further. Select **View in Logs** to be redirected to the Web Insights Logs page. To learn more, see [Web Insights Logs: Filters](https://help.zscaler.com/zia/web-insights-logs-filters/#download-document-type).

See image.

Each item in the column shows the number of applications associated with the content type selected in the first column, as well as the percentage that the number of objects represents as it relates to the total number of objects in the column. If you have customized the column order, then this number also shows the number of users for each application. If you haven't customized the column order, you can click an item in the column to drill down further.

See image.

Each item in the column shows the number of users associated with the content type selected in the first column, as well as the percentage that the number of objects represents as it relates to the total number of objects in the column. If you haven't customized the column order, then this number also shows the number of applications associated with the selected user. If you have customized the column order, you can click an item in the column to drill down further.

See image.

Export column information as a comma-separated value CSV file. When you select an item in a column, the option to export as a CSV file is no longer available for the column.

See image.

Rearrange the columns on the page. **Content Type** is always the first column, but you can switch the order of the **Applications** and **Users** columns. Rearranging the columns resets the data on the page.

See image.

[Image: Subcategory Column in the Data Discovery Details page]

[Image: The Content Type column on the Data Discovery Details page]

[Image: The Applications column on the Data Discovery Details page]

[Image: The Users column on the Data Discovery Details page]

[Image: The Customize Columns icon on the Data Discovery Details page]

[Image: The Export Data icon on the Data Discovery Details page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/viewing-drill-down-all-assets","lastmod":"2026-12-02T21:28Z","nid":"1535300"} -->
## Viewing Drilldown of All Assets

- Source: https://help.zscaler.com/zia/viewing-drill-down-all-assets
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Dashboard & Analytics > Reports > Viewing Drilldown of All Assets
- Last modified: 2026-12-02T21:28Z
- Summary: Information about how to view a drilldown of data for assets discovered per application and owner in the MS Copilot Readiness Assessment in the Zscaler Admin Console.

You can drill down data from applications to sensitive assets discovered by clicking**View All** for any widget on the MS Copilot Readiness Assessment page. To learn more, see [About MS Copilot Readiness Assessment](https://help.zscaler.com/zia/viewing-microsoft-copilot-readiness-assessment-report).

To drill down for specific assets:

- **TIme Range**: Select the time period for which you want to see the data. You can select data for **Current Day**, **Current Week**, **Last 24 Hours**, **Last 7 Days**, **Last 15 Days**, or **Custom**.
- **Applications**: Filter the data for any application (**OneDrive**, **Sharepoint**, or **MS Teams**).
- **Exposure**: Select the exposure level(**Org-Wide**, **External Link**, **<10 Users**, **10–99 Users**, **100–999 Users**, **1000–9999 Users**, and **>=10000 Users**).

The page displays the **Sensitive Assets**table. For each asset, you can view:

- **Asset Name**: The name of the asset.
- **DLP Engine**: The DLP engine matched for the asset.
- **Tenant**: The name of the application tenant.
- **Exposure**: The exposure level.
- **Risk**: The risk posed by the asset.
- **DLP Classification**: The DLP classification for the asset.
- **Internal Collaborators**: The number of internal collaborators.
- **External Collaborators**: The number of external collaborators.

You can [modify the columns](https://help.zscaler.com/unified/using-tables) or search for a specific asset by its name.

See image.

[Image: View All Assets page provides a drilldown to the assets from the perspective of an application and owner for the type of exposure.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/viewing-firewall-configuration-requirements-using-pac-files","lastmod":"2026-10-09T07:06Z","nid":"1399436"} -->
## Viewing Firewall Configuration Requirements for Using PAC Files

- Source: https://help.zscaler.com/zia/viewing-firewall-configuration-requirements-using-pac-files
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > PAC Files > Using PAC Files > Viewing Firewall Configuration Requirements for Using PAC Files
- Last modified: 2026-10-09T07:06Z
- Summary: Information on how to view firewall configuration requirements for using PAC files.

This article guides you on how to review the required firewall configurations for using [PAC files](https://help.zscaler.com/zia/about-hosted-pac-files) and the destination IP addresses of the service to make the necessary firewall configuration changes.

To review the firewall configuration requirements:

1. Go to [https://config.zscaler.com](https://config.zscaler.com).
2. From the **Cloud** drop-down menu, ensure your actual Zscaler cloud is selected (e.g., zscaler.net).
3. In the left-side navigation, select**Firewall Config Requirements**.
4. On the **Firewall Configuration Requirements** page, review the T**raffic Forwarding Requirements** section. See image. To restrict web access entirely to the Zscaler service, configure your firewalls to allow outbound traffic from the clients only to the Zscaler service.

Ensure that you configure firewall policies to prevent traffic from bypassing the Zscaler service and accessing the internet directly, unless explicitly allowed. Additionally, to prevent users with admin rights from installing non-standard browsers to bypass Zscaler, implement firewall rules that force admins to browse through the Zscaler service only. To learn more, see [Configuring the Firewall Filtering Policy](https://help.zscaler.com/zia/configuring-firewall-filtering-policy).

[Image: The Zscaler Config page displaying the Firewall Configuration Requirements]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/viewing-industry-peer-comparison-report","lastmod":"2026-12-03T14:37Z","nid":"1400376"} -->
## Viewing the Industry Peer Comparison Report

- Source: https://help.zscaler.com/zia/viewing-industry-peer-comparison-report
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Dashboard & Analytics > Reports > Viewing the Industry Peer Comparison Report
- Last modified: 2026-12-03T14:37Z
- Summary: Information about the Industry Peer Comparison Report. It compares your organization's performance and effectiveness for the preceding month to that of both peer organizations and all companies using Zscaler.

The Industry Peer Comparison Report compares your organization's performance and effectiveness for the preceding month to that of both peer organizations and all companies using the Zscaler cloud service. By accessing Industry Peer Comparison features, you provide Zscaler the right to compare your organization's performance and effectiveness of using Zscaler products for the preceding month to other peer organizations and all companies using the Zscaler cloud service. Peers are chosen based on business vertical, geographic region, and business size.

To view the Peer Comparison Report, from the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Analytics**> **Reports** > **Industry Peer Comparison**.

See image.

[Image: The Industry Peer Comparison Report shows your organization's performance in comparison to to other companies using Zscaler]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/viewing-microsoft-defender-endpoint-hits-report","lastmod":"2026-04-24T04:59Z","nid":"1402161"} -->
## Viewing the Microsoft Defender Endpoint Hits Report

- Source: https://help.zscaler.com/zia/viewing-microsoft-defender-endpoint-hits-report
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Partner Integrations > Viewing the Microsoft Defender Endpoint Hits Report
- Last modified: 2026-04-24T04:59Z
- Summary: How to view the Microsoft Defender Endpoints Hits report in the Zscaler Admin Console.

If you [integrated with Microsoft Defender for Endpoint](https://help.zscaler.com/zia/integrating-microsoft-defender-endpoint), you can view information on endpoints that have been exposed to a potentially malicious file. After the Sandbox analyzes a file, you can click the **MD5** hash and choose **View Microsoft Defender Endpoint Hits**. The Microsoft Defender Endpoint Hits report provides visibility into all the endpoints installed and detected with Microsoft Defender for Endpoint. The Microsoft Defender for Endpoint integration leverages the Microsoft advanced threat hunting, incident response, and EDR capabilities and allows you to quarantine endpoints detected with the indicator of compromise (IOC). This IOC enrichment is important for:

- Tracing [patient 0 events](https://help.zscaler.com/zia/configuring-patient-0-alert) if the Zscaler service is configured to allow unknown files while sandboxing.
- Threat hunting to prevent attackers from spreading malware and moving laterally across your network.
- Incident responses from an infection caused by lateral movement or an out-of-band channel (e.g., USB).

After the integration is configured, admins can go to the Microsoft Defender for Endpoint portal to get more contextual information about the detection of the IOC or indicator of attack (IOA) before deciding to quarantine the endpoint or take remedial action.

Zscaler and Microsoft are technology partners. To learn more about the Zscaler and Microsoft Defender Integration, see the [Zscaler and Microsoft Defender Deployment Guide](https://help.zscaler.com/zscaler-technology-partners/zscaler-and-microsoft-defender-deployment-guide).

## Viewing the Microsoft Defender Endpoint Hits Report

To view the Microsoft Defender Endpoint Hits report, click the **MD5** hash for any file analyzed by Sandbox and choose **View Microsoft Defender Endpoint Hits**.

See image.

## About the Microsoft Defender Endpoint Hits Report

In the Microsoft Defender Endpoint Hits report, you can view file and endpoint information from the Zscaler service and Microsoft Defender for Endpoint.

### Sandbox File Properties (Zscaler)

In this section, you can view general information about the file from the [Zscaler Sandbox](https://help.zscaler.com/zia/about-sandbox) analysis. The following information appears:

- **Sandbox Category**: The type of file. The following categories appear:
  - **Sandbox Adware**: Files that automatically render advertisements/install adware.
  - **Sandbox Malware/Botnet**: Files that behave like APTs, exploits, botnets, trojans, keyloggers, spyware, and other malware.
  - **Sandbox P2P/Anonymizer**: Files that contain anonymizers and P2P clients.
- **Sandbox Score**: The threat score determined from the Sandbox analysis.
- **Threat Name**: The threat name of the file. Click to go to the [Zscaler Threat Library](https://threatlibrary.zscaler.com/) to learn more about the file.
- **File Type**: The type of file (e.g., Windows Executable).
- **File Size**: The total bytes of the file.
- **MD5**: The MD5 hash of the file. Click to view the [Sandbox Detail Report](https://help.zscaler.com/zia/viewing-sandbox-reports-data#about-sandbox-detail-report).
- **SHA-1**: The SHA-1 hash of the file. You can use it to find identical files.
- **SHA-256**: The SHA-256 hash of the file. You can use it to find identical files.
- **SSDEEP**: The ssdeep hash of the file. You can use it to find partial matches with other suspicious files.

See image.

### File Detected on Endpoints (Microsoft Defender for Endpoint)

A list of endpoints on which the file was detected via Microsoft Defender for Endpoint.

- **Microsoft Defender Agent ID**: The ID of Microsoft Defender agent installed on the host.
- **Hostname**: The name of the host.
- **Internal IP**: The internal IP address of the host.
- **External IP**: The external IP address of the host.
- **OS Version**: The operating system and version of the host.
- **First Seen**: The first time the file was detected on the endpoint.
- **Last Seen**: The last time the file was detected on the endpoint. You can sort this column.
- **File Status**: The status of the file.
  - **Seen**: The Microsoft Defender agent saw the file on the host.
  - **Detected**: The Microsoft Defender agent triggered a detection based on a process or an operation associated with the file.
  - **Quarantined**: The Microsoft Defender agent stopped the ongoing processes of the file and removed it from the host.
  - **Remediated**: The Microsoft Defender agent used [automated investigation and remediation (AIR) capabilities](https://docs.microsoft.com/en-us/microsoft-365/security/defender-endpoint/automation-levels?view=o365-worldwide#levels-of-automation) to remediate the file.
- **Endpoint Status**: The status of the endpoint. The following states appear:
  - **Active**: The endpoint is not quarantined.
  - **Isolated**: The endpoint is quarantined.
- **Actions**: Call the Microsoft Defender for Endpoint API to perform one of the following actions.
  - **Isolate**: Click to quarantine the endpoint. This option only appears if the endpoint status is **Active**.
  - **Stop Current Executions**: Click to stop any ongoing processes associated with the file on the endpoint.
  - **Trigger Alert & Start AIR**: Click to trigger an alert and start AIR on the endpoint. To learn more about configuring AIR, see the [Microsoft Defender for Endpoint documentation](https://docs.microsoft.com/en-us/microsoft-365/security/defender-endpoint/configure-automated-investigations-remediation?view=o365-worldwide).
- **Prevent Future Executions**: Click to stop any future processes of the file on all endpoints.

See image.

[Image: Screenshot of the View Microsoft Defender Endpoint Hits option for the MD5 in Insights Logs.]

[Image: Screenshot of the Sandbox File Properties (Zscaler) section in the Microsoft Defender Endpoint Hits report.]

[Image: Screenshot of the File Detected on Endpoints (Carbon Black) section in the Carbon Black Endpoint Hits report.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/viewing-post-quantum-cryptography-visibility-report","lastmod":"2026-12-09T09:14Z","nid":"1532188"} -->
## Viewing the Post-Quantum Cryptography Visibility Report

- Source: https://help.zscaler.com/zia/viewing-post-quantum-cryptography-visibility-report
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Dashboard & Analytics > Reports > Viewing the Post-Quantum Cryptography Visibility Report
- Last modified: 2026-12-09T09:14Z
- Summary: Information on the Post-Quantum Cryptography Visibility report on the Interactive Reports page in the Zscaler Admin Console.

To view the [Post-Quantum Cryptography Visibility Report](https://help.zscaler.com/zia/understanding-post-quantum-cryptography-visibility-report), from the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Analytics**>**Reports**> **Interactive Reports**> **Standard Reports**> **Web** **Activity**> **Post-Quantum Cryptography Visibility**.

You can hover over the chart’s data in the report and click on it to gain more insights. To view information either in the form of logs or charts:

- Click **View Logs** to view the chart’s logs on the [Insights Logs](https://help.zscaler.com/zia/about-insights-logs) page. To go back to the report, click **Back to Original**.
- Click **Analyze Chart** to view the chart on the [Insights Logs](https://help.zscaler.com/zia/about-insights-logs) page. To go back to the report, click **Back to Original**.

The Post-Quantum Cryptography Visibility Report allows you to view information from the following perspectives:

- 1. PQC vs. Classical Key Exchange
- 2. Top PQC Key Exchange Algorithms
- 3. Top Users with PQC Key Exchange
- 4. TLS Version - Client
- 5. TLS Version - Server

You can gain insights into the distribution of transactions showing the customer Post-Quantum Cryptography (PQC) readiness. The graphs show a comparison between the PQC algorithm and the Classical Key Exchange algorithm of your organization's web traffic.

- **Classical**: When you click within the **Classical**section, you can view all transactions where the Client Key Exchange has either the **Classical**or **Unknown**type set.
- **PQC**: When you click within the **PQC**section of the chart, you can view all transactions where the Client Key Exchange offer has either the **PQC**or the **Hybrid**type set.

You can gain insights into the client-side negotiated PQC or Hybrid Key Exchange algorithms that are ranked by their frequency in your transactions. This chart allows you to see which quantum-safe cryptographic methods are most prevalent in your network traffic.

You can gain insights into user activity related to PQC or Hybrid Key Exchange algorithms. The data presented ranks users based on their total transaction count, offering a clear overview of who is most frequently engaging with these advanced cryptographic methods.

You can view insights into the TLS versions used for communications between the client and Public Service Edge for Internet & SaaS (ZIA). The charts help you analyze trends over time to identify any potential vulnerabilities or areas for improvement in security posture.

PQC support requires TLS 1.3 and cannot be negotiated in TLS 1.2 and earlier versions.

You can view insights into the TLS versions used for communications between the Public Service Edge and the server. The charts help you analyze trends over time to identify any potential vulnerabilities or areas for improvement in security posture.

PQC support requires TLS 1.3 and cannot be negotiated in TLS 1.2 and earlier versions.

[Image: The Post-Quantum Cryptography Visibility Report showing the different charts with respect to the PQC]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/viewing-quarterly-business-review-reports","lastmod":"2026-09-18T03:54Z","nid":"1400536"} -->
## Viewing Quarterly Business Review Reports

- Source: https://help.zscaler.com/zia/viewing-quarterly-business-review-reports
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Dashboard & Analytics > Reports > Viewing Quarterly Business Review Reports
- Last modified: 2026-09-18T03:54Z
- Summary: Information on the features of the Zscaler Quarterly Business Review Report (QBR).

The Quarterly Business Review (QBR) Report provides customers with extensive insight into how Zscaler is helping protect their network quarter to quarter. It helps customers observe emerging traffic trends and the types of threats that Zscaler is blocking.

A new QBR is generated on the first weekend of every month. However, if the first weekend falls on the first or second day of the month, then the QBR is generated on the following weekend. The QBRs are securely stored as a PowerPoint file in the Zscaler cloud. Up to 15 reports are stored. Admins can download their reports in the Zscaler Admin Console (**Analytics** > **Reports** > **QBR Reports**). If you don't see the QBR, contact your support team or open a Zscaler Support ticket to have it enabled.

If you want to include or exclude remote user traffic, contact your Zscaler Account team.

## Viewing the QBR Report

The report is divided into different sections and shows the following information:

- Highlights of Zscaler in Your Environment
- Access to the Internet and SaaS Apps
- Global Traffic Distribution
- Quarterly Snapshot
- Company Risk Posture
- Protection Against Advanced Threats
- Protection with SSL/TLS Inspection
- Threats and Locations by Botnet Callbacks
- Phishing Attempts
- Top Cloud Applications
- Top Application Categories
- Office 365 Growth
- Standard or Advanced Sandbox
- Zscaler Support Incidents
- Subscription Information

An architectural overview of your internet, SaaS, and Private App traffic. Additionally, it provides an overview of your end users' digital experience data.

The growth graph of your internet-bound traffic on a monthly basis for the last 12 months. The donut chart breaks down the proxy latency percentage for your organization's overall transactions.

A geospatial distribution of your users around the world by showing the number of users and the traffic percentage originating from each location.

The growth in your organization's transaction count, bandwidth per user, threats stopped, and policy blocks for the current, previous, and last year's same quarter. You can also see how your organization compares to your peers. Peers are defined by analyzing your industry, geography, and company size.

Your company's risk score, computed based on different types of risky events. To gain more insights about your most infectious users and locations, log in to the Zscaler Admin Console. To learn more, see [About the Company Risk Score Report](https://help.zscaler.com/zia/about-company-risk-score-report).
The company risk scores are calculated with the help of Advanced Threat Protection. The risk scores are calculated on a 7-day moving window of risk events. For a risk score to be calculated, there needs to be at least 100 risky users in the 7-day window. If there aren't at least 100 authenticated users in the organization, each with at least one risky transaction within that window, then the risk score isn't computed for that day.

The most advanced threats blocked by Zscaler can't be detected by firewall, proxy, or anti-virus solutions. Zscaler blocks botnet calls from reaching your command and control centers. Cyber criminals trick your employees into clicking on malicious links to infect their devices and transforming them into botnets. To drill down further into this data, log in to the Zscaler Admin Console.

How Zscaler solutions can provide the best value for SSL/TLS Inspection by blocking highly sophisticated threats which are usually hidden in encrypted traffic. Over 85% of attacks are encrypted. To learn more, see [Spoiler: New ThreatLabz Report Reveals Over 85% of Attacks Are Encrypted](https://www.zscaler.com/blogs/security-research/2022-encrypted-attacks-report) on the Zscaler website.
The qualified SSL/TLS in this section refers to the SSL/TLS traffic that excludes UCaaS traffic and O365 (when O365 is enabled) traffic which must be inspected to the fullest extent possible. SSL/TLS inspection can be a complex and complicated process for certain organizations. Hence, to learn about trade-offs and privacy considerations, see [Encryption, Privacy, and Data Protection: A Balancing Act](https://www.zscaler.com/resources/white-papers/encryption-privacy-data-protection.pdf) on the Zscaler website.

The advanced threats that Zscaler blocked which can't be detected by firewall, proxy, or anti-virus solutions. Zscaler's Advanced Threats Protection policy protects your traffic from fraud, unauthorized communications, and other malicious objects and scripts. To ensure your organization's web security, the Zscaler service identifies a variety of these objects and scripts and prevents them from downloading in the end user's browser.

The real examples of phishing attempts on your users that were blocked by Zscaler.

The growth in the cloud application traffic on a monthly basis for the last 12 months and the breakdown in the amount of data transferred by each cloud application.

The category-wise data transfer breakdown of cloud applications for allowed traffic.

The Office 365 growth by month for the last 12 months and the data transfer breakdown for each Office 365 service. Zscaler simplifies Office 365 deployment and provides fast and secure access for all users.

The amount of data protected using Standard or Advanced Sandbox. The following distribution is displayed:

- **Total Transactions**: The total number of transactions performed by users in your organization in the last quarter
- **Transactions with Files**: The total number of transactions where users attempted to download files
- **Files required Sandbox**: The total number of files that were sent to the Sandbox for analysis. They were either known files with a unique MD5 and a verdict associated with it, or unknown files that were submitted to the Sandbox for offline analysis.
- **Files unique to your org**: The total number of files submitted by your organization to the sandbox for offline analysis
- **Malicious Files Seen**: The total number of files sent for sandbox analysis and were found to be malicious.

The number of incidents and their breakdown by priority over the last 90 days and their user impact.

An overview of the Zscaler service you are subscribed to.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/viewing-resource-discovery-report","lastmod":"2026-11-03T06:49Z","nid":"1509001"} -->
## Viewing the Resource Discovery Report

- Source: https://help.zscaler.com/zia/viewing-resource-discovery-report
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Dashboard & Analytics > Reports > Viewing the Resource Discovery Report
- Last modified: 2026-11-03T06:49Z
- Summary: Information about the Resource Discovery report, which enables organizations to monitor and review resource instances accessed by users at the resource hierarchical levels.

The Resource Discovery Report provides an overview into the instances discovered and the mapping between the instances based on the SaaS application selected. The SaaS applications are categorized based on the level of discovery that is allowed. To learn more, see [Instance Discovery Report](https://help.zscaler.com/zia/about-instance-discovery-report).

To view insights on the Resource Discovery Report page:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Analytics**> **Reports** >**Instance Discovery Report**.
2. Choose a time frame from the menu. The options available are last 1 day, last 7 days, last 15 days, last month, and last quarter.
3. Select the application you want to view the Instance Discovery Report for from the drop-down menu. The Instance Discovery Report with insights is displayed. To learn more, see [Instance Discovery Report](https://help.zscaler.com/zia/about-instance-discovery-report).
4. Click **Analyze More**. The Resource Discovery Report page opens with data populated for the time frame and the SaaS application you selected in the previous steps. The SaaS applications are categorized based on the level of discovery that is allowed:
  - Applications Supporting One Level of Discovery
  - Applications Supporting Two Levels of Discovery
  - Applications Supporting Three Levels of Discovery

Additionally, you can take the following actions:

- 1. Time Frame
- 2. Select Applications
- 3. Search
- 4. Export Data
- 5. More Details

Click **More Details** in any of the columns to analyze further. The **Users**drawer displays details of the organization ID, project ID, resource type, domain name, workspace ID, domain name, site name, or tenant ID, in hierarchical order depending on the column you selected.

For example, for Google Cloud Platform, click **More Details** in the **Organizations**, **Projects**, or **Resources**column to analyze further. The **Users**drawer displays details of the organization ID, project ID, or resource type in hierarchical order depending on the column you selected. If you selected **More Details** on any of the resource cards, then the details are shown in the format: <organization ID>/<project ID>/<resource type>.

You can do the following in the **Users**drawer:

- **Select Users**: You can search and select one or more users. You can view the list of users who have accessed any of the instance types for a particular application.
- **Download CSV**: You can export the **Instance Discovery Report** data to a comma-separated value CSV file.
- **View Logs**: You are redirected to the [Web Insights Logs](https://help.zscaler.com/zia/about-insights-logs) page, which shows the data filtered, for example for Google Cloud Platform, for organization ID (App Instance Level 1), project ID (App Instance Level 2), or resource type (App Instance Level 3). The data shown depends on the hierarchical level you select to view the details on the Resource Discovery Report page. To learn more about the filters, see [Web Insights Logs: Filters](https://help.zscaler.com/zia/web-insights-logs-filters). Click **Back to Original** to go to the **Instance Discovery Report** page. See image.
- **User table**: This table displays the **User Name**, **Total Bytes**, **Download Bytes**, **No. of Transactions**, and **Last Accessed** columns. For example, for Google Cloud Platform, when you click the hyperlink in any user name, you are redirected to the [Web Insights Logs](https://help.zscaler.com/zia/about-insights-logs) page which is filtered by organization ID (App Instance Level 1), project ID (App Instance Level 2), or resource type (App Instance Level 3) with the user name. The data shown depends on the hierarchical level you select to view details on the Resource Discovery Report page. To learn more about the filters, see [Web Insights Logs: Filters](https://help.zscaler.com/zia/web-insights-logs-filters). You can click **Back to Original** to go to the **Instance Discovery Report** page.

**[Image: This image shows the Web Insights Logs]**

Download data in CSV format. The **Download**icon ([Image: Download icon in the Drill Down View]) is available in every column. When you select an item in a column, the option to export as a CSV file is no longer available for that column.

Search by any instance type, such as organization ID, project ID, or resource type in the respective columns.

Choose a time frame from the menu to reset the existing data. The options available are last 1 day, last 7 days, last 15 days, last month, and last quarter.

Choose an application from the drop-down menu to reset the existing data.

[Image: This image shows the Web Insights Logs]

[Image: The Resource Discovery Report showing three levels of discovery, how they connect, and other report areas]

Either the **Domains**or**Tenants**cards are displayeddepending on the SaaS application you selected in the Instance Discovery Report page. Each card in every column displays the number of transactions for the discovered instances. The percentage indicates the number of transactions for the discovered instance relative to the total number of transactions. The instance types and the associated applications that support level one type of instance discovery are as follows:

- Domains: Box, Google Drive, Google Gemini, Gmail, Microsoft Outlook, Microsoft Teams, Microsoft Azure, Microsoft Copilot, and OneDrive.
- Tenants: Salesforce and ServiceNow.

[Image: Resource Discovery Report with the domains cards for Level 1 of instance Discovery.]

For the applications that support two levels of instance discovery, select the card for which you want to drill down the data, and subsequently, the level two column is updated based on the level one selection. Each card in every column displays the number of transactions for the discovered instances. The percentage indicates the number of transactions for the discovered instance relative to the total number of transactions. For example, for Slack, when you select any of the cards in the **Domains**column, you can drill down to the corresponding card in the **Workspaces**or **Tenant**column, thereby showing the mapping between two instance types. The instance types and the associated applications that support level two type of instance discovery are as follows:

- Workspaces: Slack
- Sites: SharePoint
- Tenants: Microsoft Azure

[Image: Resource Discovery Report for level 2 type apps.]

1. The **Organizations** column displays the list of organizations discovered for the application. Each organizationcard displays the number of transactions for the organization discovered. The percentage indicates the number of transactions for the organization relative to the total number of transactions.
2. (Optional) Choose a time frame from the menu to reset the existing data. The options available are last 1 day, last 7 days, last 15 days, last month, and last quarter.
3. Select the organization for which you want to view the project data. The **Projects**column displays the list of projects discovered from the selected organization. Each project card displays the number of transactions for the projects discovered. The percentage indicates the number of transactions for the projects relative to the total number of transactions.
4. Select the project for which you want to further drill down the data. The **Resources**column is updated for the selected project. Each resource card displays the number of transactions for the resources discovered. The percentage indicates the number of transactions for the resource relative to the total number of transactions.

[Image: Resource Discovery Report showing all the three levels of instances for Google Cloud Platform]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/viewing-restoring-policies-configurations-from-restore-point","lastmod":"2026-11-05T14:35Z","nid":"1398996"} -->
## Viewing or Restoring Policies and Configurations from a Restore Point

- Source: https://help.zscaler.com/zia/viewing-restoring-policies-configurations-from-restore-point
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Authentication & Administration > Backup & Restore > Viewing or Restoring Policies and Configurations from a Restore Point
- Last modified: 2026-11-05T14:35Z
- Summary: How to view or restore policies and configurations from a restore point in the Zscaler Admin Console.

[Watch a video about Backup & Restore including viewing or restoring policies and Configurations from a restore point.](https://fast.wistia.net/embed/iframe/t0q87g3oly)

When you restore policies and configuration settings from a [restore point](https://help.zscaler.com/zia/about-backup-and-restore), it overwrites all your current policies and configuration settings, including all the rules and their components, such as URL categories and time intervals. If your current configuration has a component that is not in the restore point, such as a URL category, that component is removed when the restore point is restored. Therefore, you might want to review the policies in the restore point before restoring them.

This article covers the following topics:

- Viewing Stored Policies and configurations
- Verifying and Restoring Policies and Configuration from a Restore Point

To view policies in a restore point:

1. Go to**Administration**>**Backup & Restore**>**Internet & SaaS**.
2. Locate the **Restore Point Name** within the table and click the **Edit**icon.

The **Edit Restore Point**window appears.

1. In the **Edit Restore Point**window, click the **View Stored Policy**button to see the stored policies. See image.
2. On the **Stored Policies**tab:

- Select any of the stored policies listed by type (e.g., Sandbox, Firewall Control, DLP) to see their rules.
- Click **Expand All**toexpand all policies and see the rules under the respective policy. You can also click the **View**icon to see the rule's configuration.
- Click **Collapse All**to collapse all the expanded policies.
- Click **Back**to go back to the **Backup & Restore** page. See image.

All the stored policies that appear here are read-only.

If the restore point was created before some of the additional features were introduced, then that legacy restore point can only be used to restore the policies and configurations that have been persisted in it. Applying a legacy restore point does not override policies and configurations that were not supported in the platform version at the time of the restore point creation.

To verify and restore policies and configurations from a restore point:

1. Go to**Administration**>**Backup & Restore**>**Internet & SaaS**.
2. Locate the **Restore Point Name** within the table and click the **Edit**icon.

The **Edit Restore Point**window appears.

1. In the **Edit Restore Point**window, click the **Verify and Restore**button torestore the policies and configurations from the restore point. See image.
2. In the **Verify & Restore** window, verify the restore point to check for any error message or warning and click **Confirm**. See image.

This action verifies certain conditions (e.g., ensuring that all provisioned static IP addresses in the restore point are still associated with the current tenant, ensuring that the expiration timestamp for all certificates persisted in the restore point) before applying the restore point.

[Image: View Stored Policy button on the Edit Restore Point window]

[Image: Stored Polices tab where you can check the list of stored policies]

[Image: Verify and Restore button on the Edit Restore Point window]

[Image: Verify the restore point for any errors or messages from the Verify and Restore window]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/viewing-sandbox-reports-data","lastmod":"2026-10-29T09:19Z","nid":"1399821"} -->
## Viewing Sandbox Reports and Data

- Source: https://help.zscaler.com/zia/viewing-sandbox-reports-data
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Policies > Sandbox > Viewing Sandbox Reports and Data
- Last modified: 2026-10-29T09:19Z
- Summary: How to view reports, logs, and data for the Zscaler Sandbox.

You can view a variety of [Sandbox](https://help.zscaler.com/zia/about-sandbox) data and reports under Dashboard and Analytics:

- Security Dashboard
- Web Insights
- Sandbox Detail Report
- [Sandbox Activity Report](https://help.zscaler.com/zia/about-sandbox-activity-report)
- [Sandbox Files Found Malicious Report](https://help.zscaler.com/zia/about-sandbox-files-found-malicious-report)
- [CrowdStrike Endpoint Hits Report](https://help.zscaler.com/zia/viewing-crowdstrike-endpoint-hits-report)
- [Microsoft Defender Endpoint Hits Report](https://help.zscaler.com/zia/viewing-microsoft-defender-endpoint-hits-report)

You can monitor malware detected by the Sandbox on the [Security dashboard](https://help.zscaler.com/zia/about-dashboards#security). You can edit the dashboard and add widgets that display transaction information for the Sandbox, Sandbox Action, and Top Users/Locations for Sandbox.

See image.

If you have Advanced Sandbox, you can also see the Sandbox Patient 0 Events widget. It displays patient 0 events that occurred in your organization within the chosen time frame. To learn more about patient 0 events and the widget, see [Configuring the Patient 0 Alert](https://help.zscaler.com/zia/configuring-patient-0-alert).

See image.

[Image: Sandbox related widgets on the Security Dashboard.]

[Image: Sandbox Patient 0 Events widget.]

In [Web Insights Logs](https://help.zscaler.com/zia/about-insights-logs), the Sandbox logs provide additional information about malicious transactions.

See image.

The following are some popular columns used for troubleshooting Sandbox transactions:

- **Threat Name**: Indicates the exact malware name (e.g., Trojan.Zbot, Backdoor.Caphaw) or the malware category, based on the behavior recognized by the Zscaler service. You can click the threat to view more information about it in the Zscaler Threat Library. If you have Standard Sandbox and a malicious file is allowed because it doesn't match criteria of the default Sandbox rule, the service displays Not Subscribed in the **Threat Name** column.

See image.

- **Policy Action**: Displays what the Sandbox engine has done with suspicious files. The Sandbox engine takes the following actions with suspicious files:
  - **Sent to Analysis**:The file was sent to the Sandbox for behavioral analysis, and the user can download the file.
  - **Quarantined**:The file was sent to the Sandbox for behavioral analysis, and the user cannot download the file until the analysis is completed.
  - **Blocked**:The file was blocked immediately based on previous Sandbox analysis with a known MD5 hash.
- **MD5**: Displays the hash of suspicious files. If you have Advanced Sandbox, you can click the value to view the [Sandbox Detail Report](https://help.zscaler.com/zia/viewing-sandbox-reports-data#about-sandbox-detail-report).
- **Threat Category**: Displays the threat type of the file. The following categories appear under this column:
  - **Benign**: A known non-malicious file.
  - **Sandbox Adware**:A known malicious file that automatically renders advertisements and installs adware.
  - **Sandbox Anonymizer**: A known malicious file that contains anonymizers and P2P clients.
  - **Sandbox Malware**: A known malicious file that behaves like APTs, exploits, botnets, trojans, keyloggers, spyware, and other malware.
  - **Sent for Analysis**: An unknown file that is sent to the Sandbox for behavioral analysis. After analysis, if the Sandbox classifies the file as malicious, the new malicious threat category is appended to Sent for Analysis (e.g., Sent for Analysis - Sandbox Malware/Anonymizer/Adware).

See image.

- **Suspicious Content**: Displays the raw Page Risk Index score of the file. If the file is blocked for other security reasons, the score is set to 100.

[Image: Sandbox logs on the Web Insights Logs page]

[Image: Sandbox malware transaction with the Not Subscribed appended in the Threat Name column.]

[Image: Sent for Analysis - Sandbox Malware in the Threat Category column.]

If your organization has Advanced Sandbox, you can click the MD5 hash of the file in the logs and view the Sandbox Detail Report. It provides different types of information about a file and its behavior, including forensic details such as which registry keys were changed, which network connections were initiated, and which files were read.

For each category, you can view additional details by clicking the **Expand** icon in the top-right corner of each widget.

See image.

You can print the report by clicking the **Print** icon and a printer-friendly version of the report appears.

See image.

You can also download the original file sample, dropped files, and network packet capture from the Download Summary widget.

See image.

The Sandbox is augmented with machine learning capabilities. Machine learning improves malware detection and increases the accuracy of Sandbox verdicts. You can view the machine learning results in the Machine Learning Analysis widget.

See image.

For Advanced Sandbox users, all malicious samples are analyzed twice automatically, first through an unpatched vulnerable VM (Zero Day Report or Fully Patched VM Report) and then a second time through the fully patched secured VM (Regular Report). This allows you to compare the report outputs to identify mitigation effectiveness and potential risk.

See image.

When configuring the Sandbox policy, you also can enable AI Quarantine to analyze an unknown file in quarantine and determine the likelihood of it being benign or suspicious while the file is undergoing Sandbox analysis. To learn more, see [Configuring the Sandbox Policy](https://help.zscaler.com/zia/configuring-sandbox-policy).

[Image: Expand icon in the Sandbox Detail Report]

[Image: Print icon highlighted in the Sandbox Detail Report][Image: printer-friendly output of the Sandbox Detail Report.]

[Image: Download Summary widget details in the Sandbox Detail Report]

[Image: An unpatched, vulnerable report with the Threat Score, Zero Day Report, and Virus and Malware highlighted.] [Image: A patched, secure analysis with Threat Score, Regular Report, and Virus and Malware highlighted.]

[Image: Machine Learning Analysis widget in the Sandbox Detail Report.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/viewing-sublocations","lastmod":"2026-10-30T21:06Z","nid":"1531209"} -->
## Viewing Sublocations

- Source: https://help.zscaler.com/zia/viewing-sublocations
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > Location Management > Viewing Sublocations
- Last modified: 2026-10-30T21:06Z
- Summary: Information on viewing the Sublocations table on the Locations page in the Zscaler Admin Console

You can add sublocations to an existing parent location using your organization's internal IP address range. Organizations can leverage sublocations to implement various policies based on IP addresses, enforce authentication for selective networks, and enforce bandwidth control to ensure unused bandwidth is available for the parent location. To learn more, see [Understanding Sublocations](https://help.zscaler.com/zia/understanding-sublocations).

You can [add sublocations](https://help.zscaler.com/zia/configuring-sublocations) individually or import [multiple locations and sublocations](https://help.zscaler.com/zia/configuring-multiple-locations-and-sublocations) using a CSV file. You can view up to 100 sublocations per page.

To view the sublocations created for the location:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Infrastructure > Location Management > Legacy Locations**.
2. On the**Locations** page, click the sublocation number in the **Sublocations**column within the locations table. The **View Sublocation** page appears, displaying all the sublocations created for the location.
3. On the **View Sublocation** page, you can view the following for each sublocation:
  - **Name**: The name of the sublocation.
  - **IP Addresses**: The internal IP addresses for the sublocation.
  - **Description**: Additional notes or information about the location.
  - **Proxy Ports**: The [subscribed proxy ports](https://help.zscaler.com/zia/configuring-dedicated-proxy-ports) for the parent location, if applicable.
  - **Use XFF from Client Request**: Whether the XFF header is enabled for the parent location.
  - **Authentication**: Whether the **Authentication** feature is enabled for the sublocation. If you are also using the **Enable IP Surrogates** feature, this column displays the specified **Idle Time to Disassociation**.
  - **Firewall Filtering**: Whether the **Firewall Control** feature is enabled for the location.
  - **Bandwidth**: Bandwidth limitations for the sublocation. If the **Enforce Bandwidth Control**option is enabled for the sublocation, the download and upload bandwidth limits are displayed in Mbps.
  - **IPS Control**: Whether the **IPS Control** feature is enabled for the sublocation.
  - **Group**: The location group assigned to the sublocation.
  - **Location Type**: The primary traffic type of the sublocation.
  - **Scope Type**: The scope type of the sublocation. This field is only available for the**Workload traffic type**location type.

You can use the search bar to search for and select a specific sublocation.

See image.

[Image: Locations page with sublocations displayed within table]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/viewing-user-reports-web-insights","lastmod":"2026-11-01T23:59Z","nid":"1401081"} -->
## Viewing User Reports in Web Insights

- Source: https://help.zscaler.com/zia/viewing-user-reports-web-insights
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Dashboard & Analytics > Insights > Viewing User Reports in Web Insights
- Last modified: 2026-11-01T23:59Z
- Summary: Information on how to view top user reports in Web Insights in the Zscaler Admin Console.

To get the most out of viewing user traffic in [Web Insights](https://help.zscaler.com/zia/about-insights), you can view the top users and can also see how much time users spend on the internet.

## Top Users Reports

To view and export a list of top users:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to Data Explorer > Internet & SaaS > Web Insights.
2. Select **User** as the data type to list the top users. You can also click **Export All Active Users** to export the list of active users to a CSV file.

See image.

By default, user reports also include locations. You can [exclude locations](https://help.zscaler.com/zia/how-do-i-exclude-locations-user-related-reports) in user reports by creating new or editing existing widgets.

## Time-Based Reports

You can check how much time users spend browsing the internet. Zscaler calculates the user's browsing time by adding the overall time spend on the internet across all tabs and devices within the filtered time period. For example, if a user logs in to www.facebook.com from multiple tabs or devices, the total time spend by the user is calculated by adding all the sessions from each tab or device. Other factors such as traffic running via scripts, throttling by servers when pushing updates, etc. contribute to an inflated time spend data.

This report provides data for the last seven days only.

To create a time-based report:

1. Go to Data Explorer > Internet & SaaS > Web Insights.
2. Select **User** as the data type.
3. Expand **Add Filter** and choose **Received Bytes**.

See image.

1. Leave the **Received Bytes** values as is and click **Apply Filters**.
2. Click **Time** to view the users who have spent the most time browsing.

See image.

1. You can drill down and get more information about the user's internet activities and view the logs as well. To learn more about drilling down, see [Analyzing Traffic Using Insights](https://help.zscaler.com/zia/analyzing-traffic-using-insights).

[Image: Export All Active Users icon in the Web Insights Page]

[Image: The Web Insights data type User and the filter Received Bytes]

[Image: The Web Insights data type User with the unit Time selected]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zia/virtual-service-edge-internet-saas-configuration-guide-dual-arm-mode","lastmod":"2026-12-09T00:15Z","nid":"1401151"} -->
## Virtual Service Edge for Internet & SaaS: Configuration Guide for Dual Arm Mode

- Source: https://help.zscaler.com/zia/virtual-service-edge-internet-saas-configuration-guide-dual-arm-mode
- Product: Internet & SaaS (ZIA)
- Path: Internet & SaaS (ZIA) Help > Traffic Forwarding > Service Edges > Virtual Service Edge > Virtual Service Edge for Internet & SaaS: Configuration Guide for Dual Arm Mode
- Last modified: 2026-12-09T00:15Z
- Summary: Information on how to create a dual arm configuration for Virtual Service Edges for Internet & SaaS (ZIA).

Use a dual arm configuration for your Virtual Service Edges for Internet & SaaS (ZIA) if you have an environment that requires your Virtual Service Edges to use two zones: a disconnected network or isolate the internet zone from the internal users and another that faces the internet.

The dual arm configurations of Virtual Service Edges for your organization might be required in the following scenarios:

- Deploying Virtual Service Edge using the dual arm configuration in standalone mode with external or no load balancer
- Deploying Virtual Service Edge using the dual arm configuration in cluster mode with user traffic on one arm
- Deploying Virtual Service Edge using the dual arm configuration in cluster mode with user traffic on both arms

## Configuring Cluster IP

This configuration applies only to the dual arm configuration in cluster mode with user traffic in both arms.

After configuring the dual arm for Virtual Service Edge, you must configure cluster IP based on the preceding scenarios.

To configure cluster IP for Virtual Service Edges with dual arm configuration:

- 1. Add cluster IP parameters to the LB interface.
- 2. Add cluster IP parameters to the proxy interface.
- 3. Enable promiscuous mode for the LB interface.
- 4. Reboot Virtual Service Edge and start the services.

After the new interfaces are assigned, ensure they are mapped to the correct VLAN by checking the MAC addresses, as the order might be different on the VM. Also, ensure the proper format is followed while assigning the custom routes in the vzen_custom.conf file so that the next hops are reachable.

You can test whether the cluster IP addresses are available and active for the following interfaces:

- For the LB interface, run the following command: `/sc/smlb/bin/smmgr -ys smnet="ifconfig :type any"`
  - See a sample output of this command
- For the proxy interface, run the following command: `/sc/sme/bin/smmgr -ys smnet="ifconfig :type any"`
  - See a sample output of this command

```
[root@perf-vzen ]:-$/sc/smlb/bin/smmgr -ys smnet="ifconfig :type any"
//+SHARED MEMORY KEY 17 (/sc/smlb/)
SMNET Interface Table
-----------------------
zs0:    flags=8903<UP,BROADCAST,PROMISC,SIMPLEX,MULTICAST>
        (zs0)=em2 metric 0 mtu 1500 type 6 [0x80be00020/0xb91013fe010]
        capabilities=db<RXCSUM,TXCSUM,VLAN_MTU,VLAN_HWTAGGING,POLLING,VLAN_HWCSUM>
        capenable=9b<RXCSUM,TXCSUM,VLAN_MTU,VLAN_HWTAGGING,VLAN_HWCSUM>
        HWassist 0x6    ether: 00:50:56:9b:5f:50
        inet 10.66.105.68 netmask 0xffffff00 broadcast 10.66.105.255
        media: [no carrier] Ethernet autoselect
        Rx: Packets 18082863 Bytes 2776690390 Multicast 654535
        Tx: Packets 78884 Bytes 7362836 Multicast 11195
        Error: Rx 0 Tx 0 RxMC_drop 0 Dropped 0 Collision 0 Unsup_Proto 0
        Send queue: 0 of 50000 (0 drops) drv side 0 of 50000
zs1:    flags=8903<UP,BROADCAST,PROMISC,SIMPLEX,MULTICAST>
        (zs1)=em4 metric 0 mtu 1500 type 6 [0x80be004d0/0xb91013fde90]
        capabilities=db<RXCSUM,TXCSUM,VLAN_MTU,VLAN_HWTAGGING,POLLING,VLAN_HWCSUM>
        capenable=9b<RXCSUM,TXCSUM,VLAN_MTU,VLAN_HWTAGGING,VLAN_HWCSUM>
        HWassist 0x6    ether: 00:50:56:9b:15:43
        inet 10.66.2.71 netmask 0xffffff00 broadcast 10.66.2.255
        media: [no carrier] Ethernet autoselect
        Rx: Packets 326381 Bytes 26002247 Multicast 261962
        Tx: Packets 107367 Bytes 10527037 Multicast 9411
        Error: Rx 0 Tx 0 RxMC_drop 0 Dropped 0 Collision 0 Unsup_Proto 0
        Send queue: 0 of 50000 (0 drops) drv side 0 of 50000
CARP-71:        flags=9<UP,LOOPBACK>
        (carp127)(MASTER vhid=71 advbase=1 advskew=132 sc2ifp(flags/drv_flags 0x9/0x40)
        vmac=00:00:5e:00:01:47
        initial sha1 0xd1ca7dc7:0x9f0f47e9:0x9c48b1d5:0x7de0dff6:0x185ac373 counter 0x1/0x640aee2e7163cff3
        cldname zscalerone.net sc_key )
        metric 0 mtu 1500 type 248=0xf8 [0x80be00980/0xb91087ffad0]
        HWassist 0x0    inet 10.66.105.71 netmask 0xffffffff
        Rx: Packets 0 Bytes 0 Multicast 0
        Tx: Packets 11193 Bytes 626808 Multicast 0
        Error: Rx 0 Tx 0 RxMC_drop 0 Dropped 0 Collision 0 Unsup_Proto 0
        Send queue: 0 of 50000 (0 drops) drv side 0 of 0
CARP-75:        flags=9<UP,LOOPBACK>
        (carp128)(MASTER vhid=75 advbase=1 advskew=206 sc2ifp(flags/drv_flags 0x9/0x40)
        vmac=00:00:5e:00:01:4b
        initial sha1 0xd5467984:0x99d1aa36:0xefa02b:0x9219ef2d:0xf65ff620 counter 0x1/0x66932b974af664ee
        cldname zscalerone.net sc_key )
        metric 0 mtu 1500 type 248=0xf8 [0x80be00e30/0xb91087ff790]
        HWassist 0x0    inet 10.66.2.75 netmask 0xffffffff
        Rx: Packets 0 Bytes 0 Multicast 0
        Tx: Packets 9409 Bytes 526904 Multicast 0
        Error: Rx 0 Tx 0 RxMC_drop 0 Dropped 0 Collision 0 Unsup_Proto 0
        Send queue: 0 of 50000 (0 drops) drv side 0 of 0
Profiler stats: tot calls=1, tot/min/max/avg cpu time=6863/6863/6863/6863 microseconds
```

```
[root@perf-vzen ]:-$/sc/sme/bin/smmgr -ys smnet="ifconfig :type any"                                                                                              //+SHARED MEMORY KEY 17 (/sc/sme/)
SMNET Interface Table
-----------------------
ztun0:  flags=8811<UP,POINTOPOINT,SIMPLEX,MULTICAST>
        (ztun0)metric 0 mtu 1400 type 23=0x17 [0x80be00020/0xb9100db4050]
        HWassist 0x0    inet 10.66.105.71 --> 10.66.105.71 netmask 0xffffffff
        Rx: Packets 0 Bytes 0 Multicast 0
        Tx: Packets 1 Bytes 28 Multicast 1
        Error: Rx 0 Tx 0 RxMC_drop 0 Dropped 0 Collision 0 Unsup_Proto 0
        Send queue: 0 of 50000 (0 drops) drv side 0 of 100
zs0:    flags=8803<UP,BROADCAST,SIMPLEX,MULTICAST>
        (zs0)=em1 metric 0 mtu 1500 type 6 [0x80be004d0/0xb91013fddd0]
        capabilities=db<RXCSUM,TXCSUM,VLAN_MTU,VLAN_HWTAGGING,POLLING,VLAN_HWCSUM>
        capenable=9b<RXCSUM,TXCSUM,VLAN_MTU,VLAN_HWTAGGING,VLAN_HWCSUM>
        HWassist 0x6    ether: 00:50:56:9b:b8:9d
        inet 10.66.105.67 netmask 0xffffff00 broadcast 10.66.105.255
        media: [no carrier] Ethernet autoselect
        Rx: Packets 518519 Bytes 33963109 Multicast 456548
        Tx: Packets 65429 Bytes 6533314 Multicast 1
        Error: Rx 0 Tx 0 RxMC_drop 0 Dropped 0 Collision 0 Unsup_Proto 0
        Send queue: 0 of 50000 (0 drops) drv side 0 of 50000
zs1:    flags=8803<UP,BROADCAST,SIMPLEX,MULTICAST>
        (zs1)=em3 metric 0 mtu 1500 type 6 [0x80be00980/0xb91013fdc50]
        capabilities=db<RXCSUM,TXCSUM,VLAN_MTU,VLAN_HWTAGGING,POLLING,VLAN_HWCSUM>
        capenable=9b<RXCSUM,TXCSUM,VLAN_MTU,VLAN_HWTAGGING,VLAN_HWCSUM>
        HWassist 0x6    ether: 00:50:56:9b:27:7a
        inet 10.66.2.70 netmask 0xffffff00 broadcast 10.66.2.255
        media: [no carrier] Ethernet autoselect
        Rx: Packets 290861 Bytes 29662943 Multicast 194589
        Tx: Packets 121089 Bytes 13655929 Multicast 1
        Error: Rx 0 Tx 0 RxMC_drop 0 Dropped 0 Collision 0 Unsup_Proto 0
        Send queue: 0 of 50000 (0 drops) drv side 0 of 50000
Profiler stats: tot calls=1, tot/min/max/avg cpu time=4051/4051/4051/4051 microseconds
```

1. Log in to the VM.
2. Enter the following command: `vi /sc/smlb/conf/vzen_custom.conf`
3. Edit the vzen_custom.conf file to add the following lines: `[SME] smlb_vserver="<Increment the vserv id present in /sc/smlb/conf/vzen.conf>" smlb_cluster="<New smlb_vserver id - configured in the preceding line>,<VIP for em4 SMLB> -h1 -T -ea -db -es -em -m5 -s<SMEID - vserv id present in /sc/sme/conf/vzen.conf>,<Dual SME IP em3>" smlb_monitor="5 -mi -i2 -r 5 -t 2 -w1 -W100" [-end-of-SME-]`Replace all text in red with the appropriate values. Ensure to add the SMEID and SME IP to the `smlb_cluster` line for each of your Virtual Service Edges. For example, to add cluster IP parameters to the LB interface: `[SME] smlb_vserver="32999" smlb_cluster="32999,10.66.2.75 -h1 -T -ea -db -es -em -m5 -m3 -s32665,10.66.2.72 -s32678,10.66.2.70 " smlb_monitor="5 -mi -i2 -r 5 -t 2 -w1 -W100" [-end-of-SME-]`

1. Log in to the VM.
2. Enter the following command: `vi /sc/sme/conf/vzen_custom.conf`
3. Edit the vzen_custom.conf file to add the following lines: `[SME] smlb_server="<New smlb_vserver id - configured in the preceding step> <SMEID - vserv id present in /sc/sme/conf/vzen.conf>" smlb_cluster="<New smlb_vserver id - configured in the preceding step>,<VIP for em4 SMLB> -h1 -T -ea -db -es -em -m5 -s<SMEID - vserv id present in /sc/sme/conf/vzen.conf>,<Dual SME IP em3>" [-end-of-SME-]`Replace all text in red with the appropriate values. Ensure to add the SMEID and SME IP to the `smlb_cluster` line for each of your Virtual Service Edges. For example, to add cluster IP parameters to the proxy interface: `[SME] smlb_server="32999 32678" smlb_cluster="32999,10.66.2.75 -h1 -T -ea -db -es -em -m5 -m3 -s32665,10.66.2.72 -s32678,10.66.2.70" [-end-of-SME-]`

1. Log in to the VM.
2. Enter the following command: `sudo vi /etc/rc.conf`
3. Add the following lines: `ifconfig_em4="down promisc" ifconfig_em2="down promisc" network_interfaces="lo0 em0 em1 em2 em3 em4 em5"`

1. Log in to the VM.
2. Enter the following command: `reboot`

This deployment is used when you expect the following in a standalone mode:

- Internal user traffic to access internal or external servers.
- Remote user traffic from the internet-facing side to access internal or external servers.

[Image: Virtual Service Edge for Internet & SaaS Dual Arm configuration in standalone mode]

To deploy the Virtual Service Edge using the dual arm configuration in standalone mode with external or no load balancer:

- [1. Add the Virtual Service Edge instances.](https://help.zscaler.com/zia/adding-virtual-service-edge-instances-internet-saas) You must add the internal-facing proxy IP address (i.e., em1) to the **Proxy IP Address** field and select **Standalone** for the **Deployment Mode** field.
- [2. Download the Virtual Service Edge VM.](https://help.zscaler.com/zia/downloading-virtual-service-edge-vm-internet-saas)
- [3. Download the Virtual Service Edge certificates.](https://help.zscaler.com/zia/downloading-virtual-service-edge-certificates-internet-saas)
- 4. Bind the standalone Virtual Service Edge to a location.
- 5. Create a firewall filtering rule to bypass Virtual Service Edge IP addresses.
- 6. Configure a new VM on the VMware ESXi using the downloaded Virtual Service Edge VM.
- 7. Start the VM and create an IP plan.
- 8. Prepare the vSphere.
- 9. Configure the DNS server, management interface em0, and default route out.
- 10. Configure an additional proxy interface.
- 11. (Optional) Configure an additional management interface.
- 12. Restart the Virtual Service Edge.

Ensure that the autostart for Virtual Service Edge services is enabled.

You can test this deployment by connecting to the em2 IP address and port 80. Alternatively, configure a browser with em2 (i.e., <em2 IP address>:80) and then send traffic and apply policies. The em2 serves the traffic to the internet. You can verify if the traffic is following the correct path using the PCAP files.

If `smnet_route` is configured, then the server is accessed through the em1 interface.

If SSL decryption is enabled, the Zscaler root certificate must be installed. You can also disable authentication for servers without federated user identities.

Add a location and bind the standalone Virtual Service Edge to it, so your organization can enable features such as authentication, firewall, SSL inspection, and location-level policies. The service associates the traffic that it receives on the Virtual Service Edge with its location and applies the features and policies configured for the location.

To bind a Virtual Service Edge to a location:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Infrastructure**>**Location Management**> **Legacy Locations**.
2. Click **Add Location** or click the **Edit** icon for an existing location. The **Add Location** or **Edit Location** window appears.
3. In the **Add Location** or **Edit Location** window, select the standalone Virtual Service Edge you want to bind to the location. See image. To learn more about the other fields, see [Configuring Locations](https://help.zscaler.com/zia/configuring-locations).
4. Click **Save**.

****[Image: Add Location window highlighting the Virtual Service Edge and Virtual Service Edge Clusters options.]****

Zscaler performs ICMP and HTTP monitoring from the switch/vswitch to the Virtual Service Edge to monitor the health of the Virtual Service Edge. For health probes to work, you must create a Firewall Filtering rule to allow all Virtual Service Edge proxies.

To create a Firewall Filtering rule:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Internet Access** > **Policy** > **Firewall Control** > **Firewall Filtering Policy**.
2. Click **Add Firewall Filtering Rule**. The **Add Firewall Filtering Rule**window appears.
3. In the**Add Firewall Filtering Rule**window, click the **Source IP** tab.
4. In **IP Addresses**, add the Proxy IP address for your Virtual Service Edges. To learn more about the other fields, see [Configuring Firewall Filtering Policy](https://help.zscaler.com/zia/configuring-firewall-filtering-policy).
5. Under **Network Traffic**, select **Allow**.
6. Click **Save** and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).

1. Log in to the vSphere client.
2. Go to **File**>**Deploy OVF Template**.
3. Use the Deploy OVF Template wizard to deploy the Virtual Service Edge VM.
4. Accept all defaults to import the Virtual Service Edge VM.
5. Select the Virtual Service Edge VM and click either the **Power On** button or **Power On the virtual machine**.
6. On the **Console** tab, log in to the FreeBSD command prompt with the following credentials: After you log in with the default credentials, you are prompted to change the default password.
  - Username: zsroot
  - Password: zsroot
7. Change the default password: See image. Direct root login is not permitted. Administrators must use the sudo utility to run a command with higher privileges.
  1. **New Password**: Enter a new password that meets your organization's password standards.
  2. **Retype New Password**: Re-enter the new password.
8. (Optional) If you want Zscaler to enforce password complexity for the password you set, run the following command: `vzen enforce-password-complexity`The current password expires after running this command. See image. A valid password contains a mix of upper- and lowercase letters, numbers, and other characters. You can use a 24-character password with characters from at least three of these categories, or a 16-character password containing characters from all the categories. Characters that form a common pattern are discarded by the check. If you use a passphrase, use at least 4 words to form a phrase that is 32 to 40 characters long and contains enough different characters.
9. Run the following command to configure the network: `sudo vzen configure-network`
10. Specify the following information:
  - Address of the DNS server (e.g., 10.84.0.100) used for name resolution of Zscaler cloud domains and also for domain names in the proxy traffic.
  - Management interface IP with CIDR netmask. You use the management IP address (e.g., 10.84.0.110/24) for SSH or FTP.
  - Default gateway IP address (e.g., 10.84.0.200).
  - Hostname of the Virtual Service Edge
11. Install the SSL certificates of the Virtual Service Edge instances. These are the certificates that you downloaded from the Zscaler Admin Console. A Virtual Service Edge uses this certificate to authenticate itself to the Zscaler service. When you configure a Virtual Service Edge, ensure that you upload the correct certificate for each Virtual Service Edge instance.
  1. Go to the SSL certificate that you saved.
  2. Use SCP or SFTP to upload it to the management IP address of the Virtual Service Edge.
  3. On the vSphere client, click the **Console**tab, and log in with the following credentials: Username: zsroot Password: zsroot
  4. Go to the **Console**tab or use SSH to connect to the management IP address.
  5. Run the following command: `sudo vzen install-cert <cert-bundle.zip>`Ensure to specify the absolute path to the SSL certificates (e.g., `sudo vzen install-cert /tmp/cert-bundle.zip`).
12. If you installed the Cavium NITROX card in your server:
  1. On the vSphere client, click the **Configuration**tab.
  2. Click **Edit...** In the **Mark devices for passthrough** window, select the Cavium NITROX card. See image.
  3. Select the Virtual Service Edge to which the Cavium NITROX card needs to be added. Ensure that the Virtual Service Edge is powered off. Then, click **Edit virtual machine settings**. In the **Virtual Machine Properties** window, click **Add...** See image.
  4. Select **PCI Device**, then click **Next**. See image.
  5. Select the Cavium NITROX card from the drop-down menu, then click **Next**. See image.
  6. Click **Finish** to add the Cavium NITROX card. See image.
  7. Click **OK** to finish the setup. See image.
  8. Run the following command to configure the card: `sudo vzen install-nitrox`
13. (Optional) if you want to use an SNMP management system to monitor the Virtual Service Edge, [enable SNMP for Virtual Service Edge](https://help.zscaler.com/zia/monitoring-virtual-service-edge-clusters#snmp-vse) and configure SNMP parameters. Virtual Service Edges support SNMPv3 only.
  1. Run the following command: `sudo vzen snmp-admin-configure`
  2. Enter a username for the SNMPv3 management system that sends queries to the Virtual Service Edge. The Virtual Service Edge accepts queries from this username only.
  3. Enter a password that the Virtual Service Edge uses to authenticate the SNMP management system.
  4. Specify which authentication protocol the Virtual Service Edge can use to authenticate the SNMP user. Enter either MD5 or SHA1.
  5. Specify the encryption method the Virtual Service Edge can use to authenticate the SNMP user. Enter either DES or AES.
  6. Run the following command: `sudo vzen snmp-trap-configure`
  7. When asked which traps you want to configure, enter v3 traps.
  8. Enter the IP address of the SNMP trap management system to which the Virtual Service Edge sends traps.
  9. Enter a username for the SNMP management system.
  10. Enter a password that the Virtual Service Edge uses to authenticate the SNMP management system.
  11. Specify which authentication protocol the Virtual Service Edge can use to authenticate the SNMP user. Enter either MD5 or SHA1.
  12. Specify the encryption method the Virtual Service Edge can use to authenticate the SNMP user. Enter either DES or AES.
  13. Download the Virtual Service Edge build and start the Virtual Service Edge. sudo vzen download-buildThe initial build is around 1 GB, so it might take a while depending on your internet connection. The downloaded build is automatically installed. The Virtual Service Edge automatically starts after the installation is complete.
    1. On the vSphere client, click the **Console**tab or use SSH to connect to the management IP address.
    2. Run the following command to download the Virtual Service Edge build:

Start the VM. After the VM is started, create 4 virtual interfaces.

By default, your Virtual Service Edge has the following interfaces:

- **em0**: Internet-facing Management interface. This management communication is used for downloading software updates, SSH, SNMP, NTP, etc. This is configured on the CLI using the following command: `sudo vzen configure-network`
- **em1**: Internal-facing Proxy interface. The interface that receives user traffic from the internal side. This is configured in the Zscaler Admin Console.

In the dual arm configuration, you must configure two extra interfaces for each of your Virtual Service Edges:

- **em2**: Internet-facing Proxy interface. The interface that receives user traffic from the internet-facing side. This is configured in the `/sc/sme/conf/vzen_custom.conf` file.
- **em3**: (Optional) Internal-facing Management interface. em3 is not required if em0 is configured to connect to Zscaler cloud nodes (i.e., CA, CDSS, etc.).

[Image: Mark devices for passthrough window on vSphere highlighting Cavium NITROX card].

[Image: vZEN Virtual Machine Properties window highlighting Add button]

[Image: Add Hardware window highlighting PCI Device option]

[Image: Add Hardware window highlighting Cavium NITROX card connection option from drop-down menu]

[Image: Add Hardware window showing finalized Hardware type and PCI/PCIe Device]

[Image: Virtual Machines Property window highlighting the new added hardware]

1. Shut down your Virtual Service Edge and power off the virtual machine (VM).
2. Using vSphere, add two additional interfaces and map them to the appropriate network or VLAN (em2 and em3).
3. Add the em0 and em2 interfaces to the internet-facing network.
4. Add the em1 and em3 interfaces to the internal-facing network.
5. Restart the Virtual Service Edge.

Depending on your deployment type (explicit or transparent), you might need to set VMware-specific parameters such as Promiscuous Mode.

To configure the DNS server, management interface em0, and default route out:

1. Log in to the VM from the VMware ESXi portal. Use zsroot as the username and password. Ensure to change the password after logging in.
2. Run the following command: `sudo vzen configure-network`

You can now log in to the internet-facing Management IP address (i.e., em0) using SSH.

You need to configure an additional management interface, em3. If configured, this interface provides inbound access from the management interface to the Zscaler Central Authority (CA) to receive updates for your Virtual Service Edge.

If em0 is configured to get updates from CA and CDSS, em3 is optional.

To configure an additional management interface:

1. Run ifconfig to ensure that the em3 interface is active.
2. Update the /etc/rc.conf system configuration file. To do this:
  1. Enter the following command: `sudo vi /etc/rc.conf`
  2. Modify the "network_interfaces=" line to include em3.
  3. Add the following line to the end of the file: `ifconfig_em3="<IP Address>"`Replace <IP Address> with the IP address in your subnet which is internal-facing (user network).
  4. (Optional) The default gateway is automatically added via the em0 interface. To add a static route to a different subnet or VLAN, add the following to the end of the file: `static_routes="em3_internal" route_em3_internal="-net <Destination Subnet> <Gateway IP Address>"`Replace <Destination Subnet> with the IP subnet of the user network/internal network and replace <Gateway IP Address> with your desired gateway IP address (ideally the inside router). For example, to add a static route to a different subnet or VLAN: `static_routes="em3_internal" route_em3_internal="-net 10.0.0.0/8 10.88.44.1"`
3. Restart the VM.
4. Verify the configuration:
  1. Ping the newly added subnet gateway.
  2. Print the route information by entering the following command: `sudo netstat -rn`

You need to configure an additional proxy interface, em2. The proxy interface processes user traffic from the switch/vswitch on the internet-facing side.

To configure an additional proxy interface:

1. Log in to the VM.
2. Update the /etc/rc.conf system configuration file. To do this:
  1. Enter the following command: `sudo vi /etc/rc.conf`
  2. Modify the "network_interfaces=" line to include em2.
3. Enter the following command: `cd /sc/sme/conf`
4. Create a new file called vzen_custom.conf.
5. Add the following lines: `[SME] smnet_dev=em2=zs1:<em2 Internet facing proxy IP/Mask> smnet_route="<subnet/subnetmask/internal facing gateway>" smnet_dflt_gw=<Default Gateway> system_ip=<em2 Internet facing proxy IP> [-end-of-SME-]`Replace all text in red with the appropriate values. For example, to add another proxy interface: `[root@perf-vzen ]:-$cat /sc/sme/conf/vzen_custom.conf [SME] smnet_dev=em2=zs1:10.66.2.70/24 smnet_route="10.65.1.220/32/10.66.105.254,10.72.5.2/32/10.66.105.254" smnet_dflt_gw=10.66.2.254 system_ip=10.66.2.70 [-end-of-SME-]`If you want to route the traffic through internal-facing interfaces (e.g., to access internally hosted servers), use `smnet_route` for em1, or else remove it.

To restart the Virtual Service Edge:

1. Log in to the VM.
2. Enter the following command: `sudo vzen restart`

This deployment is used when you expect the following in a cluster mode:

- Internal user traffic to access internal or external servers.
- Remote user traffic from the cluster IP on the internal-facing side to access internal servers.

To learn more, see [About Virtual Service Edge Clusters for Internet & SaaS](https://help.zscaler.com/zia/about-virtual-service-edge-clusters-internet-saas) and [Configuring Virtual Service Edge Clusters for Internet & SaaS](https://help.zscaler.com/zia/configuring-virtual-service-edge-clusters-internet-saas).

[Image: Traffic flow of a Virtual Service Edge in dual arm configuration in cluster mode with user traffic on one arm]

Each of your Virtual Service Edge needs two additional IPs for this dual arm configuration. The cluster IP is the proxy gateway that users point to. It’s also the VIP for the Virtual Service Edges. To learn more, see [Locating the Virtual IP Addresses: Public Service Edges for Internet & SaaS](https://help.zscaler.com/zia/locating-virtual-ip-addresses-your-zia-public-service-edges).

By default, your Virtual Service Edge has the following interfaces:

- **em0**: Internet-facing Management interface. This management communication is used for downloading software updates, SSH, SNMP, NTP, etc. This is configured on the CLI using the following command: `sudo vzen configure-network`
- **em1**: Internal-facing Proxy interface. The interface that receives internal user/remote user traffic from the internal side. This is configured in the Zscaler Admin Console.
- **em2**: Internal-facing The LB service interface. The interface in the user network that receives user traffic from the internal-facing cluster IP. This is configured in the Zscaler Admin Console.

In the dual arm configuration, you must configure two extra interfaces for each of your Virtual Service Edges:

- **em3**: Internet-facing Proxy interface. The interface that forwards user traffic to the internet. This is configured in the `/sc/sme/conf/vzen_custom.conf` file.
- **em4**: (Optional) Internal-facing Management IP address. em4 is not required if em0 is configured to connect to Zscaler cloud nodes (i.e., CA, CDSS, etc.).

To deploy the Virtual Service Edge using the dual arm configuration in cluster mode with user traffic on one arm:

Repeat these steps for all of your additional Virtual Service Edges.

- 1. Prepare the vSphere.
- 2. Configure an additional proxy interface.
- 3. (Optional) Configure an additional management interface.
- 4. Restart the Virtual Service Edge.

1. Shut down your Virtual Service Edge and power off the virtual machine (VM).
2. Using vSphere, add two additional interfaces and map them to the appropriate network or VLAN (em3 and em4).
3. Add the em0 and em3 interfaces to the internet-facing network.
4. Add the em1, em2, and em4 interfaces to the internal-facing network.
5. Restart the Virtual Service Edge.

You need to configure an additional management interface, em4. If configured, this interface provides inbound access from the management interface to the Zscaler Central Authority (CA) to receive updates for your Virtual Service Edge.

If em0 is configured to get updates from CA and CDSS, em4 is optional.

To configure an additional management interface:

1. Run ifconfig to ensure that the em4 interface is active.
2. Update the /etc/rc.conf system configuration file. To do this:
  1. Enter the following command: `sudo vi /etc/rc.conf`
  2. Modify the "network_interfaces=" line to include em4.
  3. Add the following line to the end of the file: `ifconfig_em4="<IP Address>"`Replace <IP Address> with the IP address in your subnet which is internal-facing (user network).
  4. (Optional) The default gateway is automatically added via the em0 interface. To add a static route to a different subnet or VLAN, add the following to the end of the file:
  5. static_routes="em4_internal" route_em4_internal="-net <Destination Subnet> <Gateway IP Address>"Replace <Destination Subnet> with the IP subnet of the user network/internal network and replace <Gateway IP Address> with your desired gateway IP address (ideally the inside router).
  6. Restart the VM.
  7. Verify the configuration:
    1. Ping the newly added subnet gateway.
    2. Print the route information by entering the following command: `sudo netstat -rn`

You need to configure the additional proxy interface, em3. The proxy interface processes internet traffic.

To configure an additional proxy interface:

1. Log in to the VM.
2. Update the /etc/rc.conf system configuration file. To do this:
  1. Enter the following command: `sudo vi /etc/rc.conf`
  2. Modify the "network_interfaces=" line to include em3.
3. Enter the following command: `cd /sc/sme/conf`
4. Create a new file called vzen_custom.conf.
5. Add the following lines: `[SME] smnet_dev=em3=zs1:<em3 Internet facing proxy IP/Mask> smnet_route="<subnet/subnetmask/internal facing gateway>" smnet_dflt_gw=<Default Gateway> system_ip=<em3 Internet facing proxy IP> [-end-of-SME-]`For example, to add another proxy interface: `[root@perf-vzen ]:-$cat /sc/sme/conf/vzen_custom.conf [SME] smnet_dev=em3=zs1:10.66.2.70/24 smnet_route="10.65.1.220/32/10.66.105.254,10.72.5.2/32/10.66.105.254" smnet_dflt_gw=10.66.2.254 system_ip=10.66.2.70 [-end-of-SME-]`If the internal users are not on the same VLAN as the Virtual Service Edge internal network, ensure to add reverse routes (i.e., `smnet_route="``<subnet/subnetmask/internal facing gateway>``"`) on the Virtual Service Edge for such internal networks. Replace all text in red with the appropriate values.

After you have configured the additional interfaces, restart your Virtual Service Edge.

To restart the Virtual Service Edge:

1. Log in to the VM.
2. Enter the following command: `vzen restart`

Ensure that the autostart for Virtual Service Edge services is enabled.

This deployment is used when you expect the following in a cluster mode:

- Internal user traffic to access internal or external servers.
- Remote user traffic from the cluster IP on the internet-facing side to access internal or external servers.

To learn more, see [About Virtual Service Edge Clusters for Internet & SaaS](https://help.zscaler.com/zia/about-virtual-service-edge-clusters-internet-saas) and [Configuring Virtual Service Edge Clusters for Internet & SaaS](https://help.zscaler.com/zia/configuring-virtual-service-edge-clusters-internet-saas).

[Image: Traffic flow of a Virtual Service Edge in dual arm configuration in cluster mode with user traffic on both arm]

Each of your Virtual Service Edge needs three additional IPs for a dual arm configuration. The cluster IP is the proxy gateway that users point to. It’s also the VIP for the Virtual Service Edges. To learn more, see [Locating the Virtual IP Addresses: Public Service Edges for Internet & SaaS](https://help.zscaler.com/zia/locating-virtual-ip-addresses-your-zia-public-service-edges).

By default, your Virtual Service Edge has the following interfaces:

- **em0**: Internet-facing Management interface. This management communication is used for downloading software updates, SSH, SNMP, NTP, etc. This is configured on the CLI using the following command: `sudo vzen configure-network`
- **em1**: Internal-facing Proxy interface. The interface that receives user traffic from the internal side. This is configured in the Zscaler Admin Console.
- **em2**: Internal-facing LB service interface. The interface in the user network that receives user traffic from the internal-facing cluster IP. This is configured in the Zscaler Admin Console.

In the dual arm configuration, you must configure three extra interfaces for each of your Virtual Service Edges:

- **em3**: Internet-facing Proxy interface. The interface that receives/forwards user traffic from/to the internet. This is configured in the `/sc/sme/conf/vzen_custom.conf` file.
- **em4**: Internet-facing LB service interface. The interface in the internet-facing network that receives user traffic from the internet-facing cluster IP. This LB communication is used for downloading policies and uploading logs from the Zscaler Central Authority (CA).
- **em5**: (Optional) Internal-facing Management interface. em5 is not required if em0 is configured to connect to Zscaler cloud nodes (i.e., CA, CDSS, etc.).

To deploy the Virtual Service Edge using the dual arm configuration in cluster mode with user traffic on both arms:

Repeat these steps for all of your additional Virtual Service Edges.

- 1. Prepare the vSphere.
- 2. Configure an additional proxy Interface.
- 3. (Optional) Configure an additional management interface.
- 4. Configure an additional LB interface.
- 5. Restart the Virtual Service Edge.

1. Shut down your Virtual Service Edge and power off the VM.
2. Using vSphere, add 3 additional interfaces and map them to the appropriate network or VLAN (em3, em4, and em5).
3. Add the em0, em3, and em4 interfaces to the internet-facing network.
4. Add the em1, em2, and em5 interfaces to the internal-facing network.
5. Restart the Virtual Service Edge.

You need to configure an additional management interface, em5. If configured, this interface provides inbound access from the management interface to the CA to receive updates for your Virtual Service Edge.

If em0 is configured to get updates from CA and CDSS, em5 is optional.

To configure an additional management interface:

1. Run ifconfig to ensure that the em5 interface is active.
2. Update the /etc/rc.conf system configuration file. To do this:
  1. Enter the following command: `sudo vi /etc/rc.conf`
  2. Modify the "network_interfaces=" line to include em5.
  3. Add the following line to the end of the file: `ifconfig_em5="<IP Address>"`Replace <IP Address> with the IP address in your subnet which is internal-facing (user network).
  4. (Optional) The default gateway is automatically added via the em0 interface. To add a static route to a different subnet or VLAN, add the following to the end of the file:
  5. static_routes="em5_internal" route_em5_internal="-net <Destination Subnet> <Gateway IP Address>"Replace <Destination Subnet> with the IP subnet of the user network/internal network and replace <Gateway IP Address> with your desired gateway IP address (ideally the inside router).
  6. Restart the VM.
  7. Verify the configuration:
    1. Ping the newly added subnet gateway.
    2. Print the route information by entering the following command: `sudo netstat -rn`

You need to configure an additional proxy interface, em3. The proxy interface processes internet traffic from the cluster IP. The cluster IP is where your users push their traffic to.

To configure an additional proxy interface:

1. Log in to the VM.
2. Update the /etc/rc.conf system configuration file. To do this:
  1. Enter the following command: `sudo vi /etc/rc.conf`
  2. Modify the "network_interfaces=" line to include em3.
3. Enter the following command: `cd /sc/sme/conf`
4. Create a new file called vzen_custom.conf.
5. Add the following lines: `[SME] smnet_dev=em3=zs1:<em3 Internet facing proxy IP/Mask> smnet_route="<subnet/subnetmask/internal facing gateway>" smnet_dflt_gw=<Default Gateway> system_ip=<em3 Internet facing proxy IP> [-end-of-SME-]`For example, to add another proxy interface: `[root@perf-vzen ]:-$cat /sc/sme/conf/vzen_custom.conf [SME] smnet_dev=em3=zs1:10.66.2.70/24 smnet_route="10.65.1.220/32/10.66.105.254,10.72.5.2/32/10.66.105.254" smnet_dflt_gw=10.66.2.254 system_ip=10.66.2.70 [-end-of-SME-]`If the internal users are not on the same VLAN as the Virtual Service Edge internal network, ensure to add reverse routes (i.e., `smnet_route="``<subnet/subnetmask/internal facing gateway>``"`) on the Virtual Service Edge for such internal networks. Replace all text in red with the appropriate values.

You need to configure an additional LB interface, em4. The load balancer process works in tandem with the proxy interface.

To add an additional LB interface:

1. Log in to the VM.
2. Update the /etc/rc.conf system configuration file. To do this:
  1. Enter the following command: `sudo vi /etc/rc.conf`
  2. Modify the "network_interfaces=" line to include em4.
3. Enter the following command: `cd /sc/smlb/conf`
4. Create a file called vzen_custom.conf.
5. Add the following lines: `[SME] smnet_dev=em4=zs1:<em4 Internet facing LB IP/Mask> smnet_route="<subnet/subnetmask/internal facing gateway>" smnet_dflt_gw=<Default Gateway> system_ip=<em4 Internet facing LB IP> [-end-of-SME-]`Replace all text in red with the appropriate values. For example, to add another LB interface: `[root@perf-vzen ]:-$cat /sc/smlb/conf/vzen_custom.conf [SME] smnet_dev=em4=zs1:10.66.2.71/24 smnet_route="10.65.1.220/32/10.66.105.254,10.70.6.2/32/10.66.105.254" smnet_dflt_gw=10.66.2.254 system_ip=10.66.2.71 [-end-of-SME-]`

To restart the Virtual Service Edge:

1. Log in to the VM.
2. Enter the following command: `vzen restart`

[Image: Serial Console window]

[Image: Serial Console window]
<!-- /ZS-ARTICLE -->
