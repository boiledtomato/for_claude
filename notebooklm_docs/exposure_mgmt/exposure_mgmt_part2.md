# Zscaler Help — Risk & Exposure Management (part 2)

Source: https://help.zscaler.com / help.zscaler.com
Generated: 2026-12-14 18:01 UTC
Articles in this file: 125

---

<!-- ZS-ARTICLE {"url":"/easm/creating-jira-tickets-findings","lastmod":"2026-02-17T06:06Z","nid":"1534125"} -->
## Creating Jira Tickets for Findings

- Source: https://help.zscaler.com/easm/creating-jira-tickets-findings
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Insights > Findings > Creating Jira Tickets for Findings
- Last modified: 2026-02-17T06:06Z
- Summary: Information on how to create and view Jira tickets for EASM findings.

You can integrate your Jira instance with one or more EASM organizations to create and track Jira tickets for the organization's [findings](https://help.zscaler.com/easm/about-findings) directly from the EASM Admin Portal. Admins with full permission to the organization can create Jira tickets for different projects and different issue types (e.g., Task, Story, and Bug) that exist in your Jira environment. To learn how to set up this integration, see [Configuring the Jira Integration](https://help.zscaler.com/easm/configuring-jira-integration). After an authenticated connection is established between an EASM organization and Jira through a valid personal access token (retrieved from Jira), admins can start creating Jira tickets for the corresponding findings.

When creating the tickets, you can fill out a set of predefined Jira fields, such as Project, Issue Type, Component, Priority, and Assignee. After you create the ticket, the record is added to Jira along with data fetched from EASM such as the finding details and any attachment files present for the finding. The ticket details automatically synchronize between Jira and EASM until token expiration.

To create Jira tickets for your findings:

1. Go to **Insights** > **Findings** from the left-side navigation.
2. Select the required organization using the drop-down menu in the top-right corner.
3. Locate the finding for which you want to create a Jira ticket and click the finding. The **Finding Details** drawer appears.
4. In the **Finding Details** drawer, click **Tickets**. Alternatively, you can click **View more details** on the drawer to go to the **Finding Details** page and then click the **Tickets** tab. The **Create Jira Ticket** window appears.
5. In the **Create Jira Ticket** window, provide information for the following fields that correspond to Jira: Fields that have predefined values are automatically populated from Jira. See image.
  1. **Ticket Name**: Enter a name that identifies your ticket.
  2. **Project**: Select the Jira project to which the ticket must be added.
  3. **Issue Type**: Select the issue type from the drop-down menu.
  4. **Component**: Select the component that you want to associate with the ticket.
  5. **Assignee**: Enter the name or email address of the Jira user who you want to assign to the ticket. As you type, EASM suggests matching user results, and you can select the required user from the populated list.
  6. **Priority**: Select a priority for the ticket from the drop-down menu.
  7. **Description**: Enter a description for the ticket.
6. Click **Create**.

The Jira ticket is created, and the record is added to Jira along with the finding details and any attachment files present for the finding in EASM. On the **Tickets** tab, the newly created ticket is listed. This tabulated list includes additional information about the ticket fetched from Jira, such as the ticket ID (labeled as **ID**), status (e.g., Open), and created and updated times. You can click the Jira ID to access the ticket details page in Jira.

See image.

Admins can create Jira tickets and the ticket records are synchronized between Jira and EASM until the Jira token expires. When the token expires, you need to [reconfigure the integration](https://help.zscaler.com/easm/configuring-jira-integration) using a new token generated in Jira.

[Image: Adding Jira ticket in the EASM Admin Portal]

[Image: Jira ticket listing in EASM for associated finding]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/creating-managing-discovery-profiles","lastmod":"2024-11-29T06:06Z","nid":"1503561"} -->
## Creating & Managing Discovery Profiles

- Source: https://help.zscaler.com/easm/creating-managing-discovery-profiles
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Asset Discovery > Creating & Managing Discovery Profiles
- Last modified: 2024-11-29T06:06Z
- Summary: Information on how to create and manage discovery profiles in Zscaler EASM Admin Portal.

While setting up asset discovery, EASM allows you to configure seeds by creating a discovery profile. A discovery profile adds a layer of granular control to build the attack surface by including specific seeds. For each custom organization that you add, you can configure discovery profiles by adding seeds. To learn more, see [About Discovery Profiles](https://help.zscaler.com/easm/about-discovery-profiles).

Only admins with full access permissions can create and manage discovery profiles. To learn more, see [Creating and Managing Roles](https://help.zscaler.com/easm/creating-and-managing-roles).

The following sections explain how you can create and manage discovery profiles in the EASM Admin Portal. To learn how to configure and initiate asset discovery in EASM, see [Setting Up Asset Discovery](https://help.zscaler.com/easm/setting-up-asset-discovery).

## Creating a Discovery Profile

1. Go to **Administration** > **Organizations**. The **Organization** window appears.
2. In the **Organization**window:
  1. Locate and click the organization for which you want to create a discovery profile on the left pane.
  2. Click the **Add Discovery Profile** button. See image. The **Profile Details** window appears.
3. In the **Profile Details** window:
  1. **Name**: Enter a name for the discovery profile.
  2. **Description**: Enter a brief description for the profile.
  3. The **Scan Frequency** is automatically set to **Weekly** and is non-editable.
  4. Under **Manage Seeds** section:
    - Select the type of the seed asset by clicking the respective tab. Currently, you can configure domains, IP addresses, and IP blocks as seed assets.
    - When you are in the respective tab for adding seeds of a specific asset type, you can add seeds for that particular asset type. To add the list of seeds that must be included in the discovery profile, enter the seed name in the text box provided under the **Include** section. To add multiple seeds manually, press `Enter` or click **Add** after specifying each item. Alternatively, you can import a list of seeds from a CSV file by using the **Upload File** option. When you add the seeds manually, the seeds are displayed in a list under the **Include** section. To remove any seeds from the list, use the **Delete** icon that appears next to the seed name.
4. Click **Save**. See image.

The discovery profile is saved and displayed under a new **Discovery Profile** tab created for the organization. Additionally, an **Included Seeds**tab, appears for the organization where you can view the list of seeds configured for the entire organization. You can view the list of seeds along with their name, domain type, and the discovery profile to which they are mapped.

See image.

When you submit the discovery profile, EASM starts scanning the internet for asset connections using the seeds to map your organization’s attack surface and build an inventory of the internet-exposed assets. This process typically takes 24–48 hours and then you can view the asset inventory and the associated risks identified for the assets within the EASM Admin Portal.

## Managing a Discovery Profile

You can perform actions such as editing, disabling or enabling, and deleting discovery profiles within an organization. You can disable a discovery profile if you no longer want to monitor the inventoried assets or continue mapping the attack surface for a specific set of seeds. When a discovery profile is disabled, periodic scans for the inventoried assets are discontinued and the asset data and the associated risk information are no longer updated. Also, the asset discovery process using the seeds and their connections is suspended and no new asset links in the attack surface are identified.

After disabling a discovery profile, you can still view the asset and findings data reported henceforth via the discovery profile in the EASM Admin Portal. However, you cannot perform any actions on the data (e.g., changing asset status) or modify the discovery profile configuration, including the seeds.

If you no longer require the assets and findings data reported via a disabled discovery profile, you can take a further step to delete the discovery profile if needed. However, this action of deleting a discovery profile requires careful consideration about data backup and restoration before implementation. EASM allows you to download the list of assets and findings for an organization on the respective [Assets](https://help.zscaler.com/easm/about-asset-inventory) and [Findings](https://help.zscaler.com/easm/about-findings) page.

Zscaler recommends exercising great caution when disabling or deleting a discovery profile for the following reasons:

- If you disable a discovery profile, all scans defined within the profile are disabled. Only an admin user can re-enable the discovery profile.
- If you delete a discovery profile, all associated assets and findings data are permanently removed. This action cannot be reversed and the deleted data cannot be restored.

### Editing a Discovery Profile

To edit a discovery profile:

1. Go to **Administration** > **Organizations**. The **Organization** window appears.
2. In the **Organization** window, under the **Discovery Profile** tab:
  1. Locate the discovery profile that you want to modify and click the **Edit** icon displayed under the **Actions** column.
  2. Under **Profile Details**, you can make changes to the **Name** and **Description** fields as needed.
  3. Under **Manage Seeds**, you can select the respective tab for the seeds that you want to modify to add or remove seeds. To learn more about how to perform these actions, see Creating a Discovery Profile.
3. Click **Save**.

### Deleting a Discovery Profile

Exercise caution when deleting a discovery profile because this permanently deletes all associated components, including the historical assets and findings discovered and inventoried via the discovery profile. This action cannot be reversed and the deleted data cannot be restored.

You can delete only discovery profiles that have been disabled.

To delete a discovery profile:

1. Go to **Administration** > **Organizations**. The **Organization** window appears.
2. In the **Organization** window under the **Discovery Profile** tab, locate the discovery profile that you want to delete and click the **Delete** icon displayed under the **Actions** column.

[Image: The Add Discovery Profile button is annotated in EASM Admin Portal]

[Image: The discovery profile configuration details in EASM Admin Portal]

[Image: The discovery profile list view with discovery profile configuration details in EASM]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/creating-managing-organizations","lastmod":"2024-11-29T06:06Z","nid":"1503551"} -->
## Creating & Managing Organizations

- Source: https://help.zscaler.com/easm/creating-managing-organizations
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Asset Discovery > Creating & Managing Organizations
- Last modified: 2024-11-29T06:06Z
- Summary: Information on how to create and manage organizations in Zscaler EASM Admin Portal.

EASM allows you to add custom organizations to help keep your attack surface discovery and inventory management separate for distinct entities, subsidiaries, or business verticals that are part of your company. For each custom organization, you can configure distinct discovery profiles by adding seeds, which are known legitimate assets belonging to that specific organization. A discovery profile adds a layer of granular control to build the attack surface by including specific seeds. To learn more, see [Understanding Asset Discovery](https://help.zscaler.com/easm/understanding-asset-discovery).

EASM provides a default organization out of the box, which you can configure to set up your discovery profile. Additionally, if your organization uses Zscaler's Risk Management platform, Risk360, and if you have a Risk360 tenant, an organization is created for you in the EASM Admin Portal through the seamless integration between Risk360 and EASM. To learn more, see [What is Risk360?](https://help.zscaler.com/risk360/what-risk360)

Only super admins can create and manage organization-specific configurations.

The following sections explain how you can add and manage organizations in the EASM Admin Portal. To learn more about how to configure asset discovery in EASM, see [Setting Up Asset Discovery](https://help.zscaler.com/easm/setting-up-asset-discovery).

## Adding an Organization

To add a new organization:

1. Go to **Administration** > **Organizations**. The **Organization** window appears.
2. In the **Organization** window: A new organization is added with options to configure the discovery profile and other details for the organization shown on the right side. By default, the organization is enabled and this is required to initiate the asset discovery scan. To learn about discovery profiles, see [About Discovery Profiles](https://help.zscaler.com/easm/about-discovery-profiles). See image.
  1. Click the **Add** icon on the left pane. If this is your first organization, you can alternatively use the **Add Organization** button. A text box to enter the name for the organization appears on the left pane.
  2. Enter a name for the organization in the text box and click the **Tick** icon. See image.

## Managing an Organization

You can perform actions such as editing, disabling or enabling, and deleting the organizations added to the EASM Admin Portal. You can disable an organization if you no longer want to monitor the inventoried assets or continue mapping the organization's attack surface. When an organization is disabled:

- all discovery profiles configured for the organization are disabled.
- periodic scans for the inventoried assets performed via the discovery profiles are also discontinued and the asset data and the associated risk information are no longer updated.
- the asset discovery process using the seeds within the discovery profiles and their connections is suspended, and no new asset links in the organization’s attack surface are identified.

After disabling an organization, you can still view the assets and findings data reported henceforth for the organization in the EASM Admin Portal. However, you cannot perform any actions on the data (e.g., changing asset status) or modify any organization details. If you want to disable scans performed through specific discovery profiles, you can disable that discovery profile instead. To learn more, see [Creating & Managing Discovery Profiles](https://help.zscaler.com/easm/creating-managing-discovery-profiles).

If you no longer require the historical assets and findings data reported for a disabled organization, you can take a further step to delete the organization if needed. However, this action of deleting an organization requires careful consideration about data backup and restoration before implementation. EASM allows you to download the list of assets and findings for an organization on the respective [Assets](https://help.zscaler.com/easm/about-asset-inventory) and [Findings](https://help.zscaler.com/easm/about-findings) pages.

Zscaler recommends exercising great caution when disabling or deleting an organization for the following reasons:

- If you disable an organization, all associated discovery profile scans are disabled and the admins are locked out of the organization.
- If you delete an organization, all associated components, including the historical assets and findings that were discovered and inventoried for that organization, are permanently removed. This action cannot be reversed and the deleted data cannot be restored.

### Editing an Organization

To modify the name or the status of an organization:

1. Go to **Administration** > **Organizations**. The **Organization** window appears.
2. In the Organization window, locate and click the organization for which you want to make changes.
3. You can make the following changes to the organization:
  - To modify the name of the organization, click the **Edit** icon, modify the name in the text box, and click the **Tick** icon to save the changes.
  - To disable or re-enable the organization, use the **Enabled** slider provided and confirm your action in the confirmation pop-up window.

### Deleting an Organization

Exercise caution when deleting an organization because this would permanently delete all associated components, including historical assets and findings discovered and inventoried for the organization. This action cannot be reversed and the data deleted cannot be restored.

You can only delete organizations that have been disabled. To delete an organization:

1. Go to **Administration** > **Organizations**. The **Organization** window appears.
2. In the Organization window, locate and click the organization for which you want to make changes.
3. Click the **More** icon on the top-right corner of the page and click **Delete**. A confirmation window appears.
4. In the confirmation window, click **Delete**.

[Image: Add EASM organization for attack surface discovery and management]

[Image: EASM organization added for attack surface discovery and management]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/downloading-assets","lastmod":"2024-12-02T06:06Z","nid":"1503581"} -->
## Downloading Assets

- Source: https://help.zscaler.com/easm/downloading-assets
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Asset Inventory > Downloading Assets
- Last modified: 2024-12-02T06:06Z
- Summary: How to download the list of assets from the Assets page in Zscaler EASM Admin Portal.

You can download the list of all assets that are part of your organization's external attack surface from the [Assets page](https://help.zscaler.com/easm/about-asset-inventory) as a CSV file. The data captured in the file directly replicates the table as it is displayed on the Assets page, reflecting any customization made through sorting, filtering, and selecting columns. This ensures that the downloaded file precisely mirrors the current view of the assets as seen on the page.

To download a list of assets in the CSV format:

1. Go to the **Assets** page.
2. To customize the asset list:
  - Apply filters to display the assets that must be downloaded.
  - Select the required columns from the **Column Chooser** to include the respective data of the assets in the downloaded file.
  - Sort the list of asset records by a specific column using the **Sorting** icon in the column header.
3. Click the **Download** icon on the top-right corner of the page. The assets are downloaded as a CSV file.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/downloading-findings","lastmod":"2024-12-02T06:06Z","nid":"1503606"} -->
## Downloading Findings

- Source: https://help.zscaler.com/easm/downloading-findings
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Insights > Findings > Downloading Findings
- Last modified: 2024-12-02T06:06Z
- Summary: Information on how to download the list of findings from the Findings page in Zscaler EASM Admin Portal.

You can download the list of all findings that are tracked in the discovered assets as part of your organization's external attack surface from the [Findings page](https://help.zscaler.com/easm/about-findings) as a CSV file. The data captured in the file directly replicates the table as it is displayed on the Findings page, reflecting any customization made through sorting, filtering, and selecting columns. This ensures that the downloaded file precisely mirrors the current view of the findings as seen on the page.

To download a list of findings in the CSV format:

1. Go to **Insights**> **Findings**.
2. Customize the list as required using the following options:
  - Apply filters to display the findings that must be downloaded.
  - Select the required columns from the **Column Chooser** to include the respective data of the findings in the downloaded file.
  - Sort the list of finding records by a specific column using the **Sorting** icon in the column header.
3. Click the **Download**icon on the top-right corner of the page. The findings are downloaded as a CSV file.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/downloading-lookalike-domains","lastmod":"2024-12-19T06:06Z","nid":"1508156"} -->
## Downloading Lookalike Domains

- Source: https://help.zscaler.com/easm/downloading-lookalike-domains
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Insights > Lookalike Domains > Downloading Lookalike Domains
- Last modified: 2024-12-19T06:06Z
- Summary: Information on how to download lookalike domains detected for an organization as a CSV file in the EASM Admin Portal.

You can download the list of all lookalike domains that are tracked for your seed domains as a CSV file from the [Lookalike Domains](https://help.zscaler.com/easm/about-lookalike-domains) page. The data captured in the file directly replicates the table as it is displayed on the Lookalike Domains page, reflecting any customization made through sorting, filtering, and selecting columns. This ensures that the downloaded file precisely mirrors the current view of the lookalike domains as seen on the page.

To download a list of lookalike domains in the CSV format:

1. Go to **Insights** > **Lookalike Domains**.
2. Customize the list as required using the following options:
  - Apply filters to display the lookalike domains that must be downloaded.
  - Select the required columns from the **Column Chooser** to include the respective data of the lookalike domains in the downloaded file.
  - Sort the list of lookalike domain records by a specific column using the **Sorting** icon in the column header.
3. Click the **Download** icon on the top-right corner of the page. The lookalike domains are downloaded as a CSV file.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/filtering-customizing-assets-page","lastmod":"2024-11-29T06:06Z","nid":"1503586"} -->
## Filtering & Customizing the Assets Page

- Source: https://help.zscaler.com/easm/filtering-customizing-assets-page
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Asset Inventory > Filtering & Customizing the Assets Page
- Last modified: 2024-11-29T06:06Z
- Summary: Information on how to download the list of inventoried assets from the Assets page in Zscaler EASM Admin Portal.

The [Assets page](https://help.zscaler.com/easm/about-asset-inventory) includes a set of filtering options that allows you to view a subset of data that matches specified criteria. You can set the criteria based on specific parameters of assets such as risk level, last seen, and type. These parameters can be applied individually or together to the Assets table to filter the data. After building a search query using the filters, you can optionally save the query as a custom filter to reuse it in the future for routine tasks. In addition, you can customize the table columns by choosing to show or hide specific columns from the table and by reordering and sorting the columns.

The following sections describe how to apply filters on assets and how to customize the Assets table columns.

The data on the Assets page corresponds to your organization selected on the top-right corner. Before you begin, ensure that the desired organization is selected.

## Applying Filters

On the Assets page, you can select the required filters and select appropriate values to apply the filters. The mode of selection varies across the filters with some filters using a single select drop-down, while other filters support multiple select drop-downs from a predefined set of options. Some filters also support the use of logical operators to build more specific queries by manually entering the required values for match criteria.

The following filters are available:

- **Status**: Filters the assets based on their status. This filter allows you to select multiple values simultaneously by using the respective checkboxes. The following statuses are available for assets: Approved, Candidate, and Archived.
- **Risk Level**: Filters the assets based on their criticality into Minimal, Low, Medium, High, and Critical risk levels, depending on the values chosen. This filter allows you to select multiple values simultaneously by using the respective checkboxes. The risk level assigned to an asset is based on the dynamic risk score generated for the asset. Mapping between Risk Level and Risk Score
- **Last Seen**: Filters the assets based on when they were last detected in the EASM asset scan. This filter allows you to obtain the list of exposed assets that were observed in the most recent scans (within the last 7 days or 30 days) to a much greater range of timeline of 1 year. This filter supports single value selection using a drop-down menu and comes with the following options: Within 7 Days, Within 30 Days, Within 90 Days, and Within 1 Year.
- **Type**: Filters the assets based on the type into which the asset is classified by EASM. The assets are classified into one or more of the following types: This filter allows you to select multiple values simultaneously by using the respective checkboxes.
  - Domains
  - Hosts
  - Web Pages
  - Certificates
  - ASNs
  - IP Addresses
  - IP Blocks

See image.

## Customizing Table Columns

You can customize the columns that appear within the Assets table by using the following options on the Assets page:

- Select the columns that must be shown within the table by clicking the **Settings** icon in the top-right corner. In the **Column Chooser** window that appears, you can select or deselect columns by clicking on them to add or remove them from the table respectively. The table refreshes and displays the new column set. The **Name** column is always shown and cannot be modified.
- Sort the list by a specific column in an alphabetical or numerical order by using the **Sort** icon shown in the column header. The sorting option is available only for specific columns, indicated by the **Sort** icon displayed next to the column name. To appropriately sort the columns, ensure that only one column is sorted at a time and deselect the Sort icon for other columns which use the functionality simultaneously.

| Risk Level | Risk Score Range |
| --- | --- |
| Minimal | 0 |
| Low | 1–39 |
| Medium | 40–69 |
| High | 70–89 |
| Critical | 90–100 |

[Image: Asset filters in EASM to view a subset of the asset data]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/filtering-customizing-findings-page","lastmod":"2024-11-29T06:06Z","nid":"1503611"} -->
## Filtering & Customizing the Findings Page

- Source: https://help.zscaler.com/easm/filtering-customizing-findings-page
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Insights > Findings > Filtering & Customizing the Findings Page
- Last modified: 2024-11-29T06:06Z
- Summary: Information on how to filter findings data and customize the Findings page in Zscaler EASM Admin Portal.

The [Findings page](https://help.zscaler.com/easm/about-findings) includes a set of filtering options that allows you to view a subset of data that match a specified criteria. You can set the criteria based on specific parameters of findings such as risk level, last seen, category, and type. These parameters can be applied individually or together to the Findings table to filter the data. After building a search query using the filters, you can optionally save the query as a custom filter to reuse it in the future for routine tasks. In addition, you can customize the table columns by choosing to show or hide specific columns in the table and by reordering and sorting the columns.

The following sections describe how to apply filters on findings and how to customize the Findings table columns.

The data on the Findings page corresponds to your organization selected on the top-right corner. Before you begin, ensure that the desired organization is selected.

## Applying Filters

On the Findings page (Insights > Findings), you can select the required filters and select appropriate values to apply the filters. The mode of selection varies across the filters with some filters using single select drop-down, while other filters support multiple select drop-down from a predefined set of options. Some filters also support the use of logical operators to build more specific queries by manually entering the required values for match criteria.

The following filters are available:

- **Status**: Filters the findings based on their status. This filter allows you to select multiple values simultaneously by using the respective checkboxes. The following statuses are available for findings: Not Verified, Verified, and Risk Accepted, Resolved, and Disputed.
- **Risk Level**: Filters the findings based on their criticality into Low, Medium, High, and Critical risk levels, depending on the values chosen. This filter allows you to select multiple values simultaneously by using the respective checkboxes. The risk level assigned to a finding is based on the dynamic risk score generated for the finding. Mapping between Risk Level and Risk Score
- **Last Seen**: Filters the findings based on when they were last detected in the EASM asset scan. This filter allows you to obtain the list of findings that were observed in the most recent scans (within the last 7 days or 30 days) to a much greater range of timeline of 1 year. This filter supports single value selection using a drop-down menu and comes with the following options: Within 7 Days, Within 30 Days, Within 90 Days, and Within 1 Year.
- **Category**: Filters the findings based on the category assigned to them by EASM, allowing you to view the findings based on context. For example, you can get a list of all findings classified as vulnerabilities or misconfigurations using this filter. The categories available are: This filter supports single value selection using a drop-down menu.
  - **Exposure**: Shows the percentage of business-critical services, such as SSH, FTP, Telnet, and VPN services, MySQL data stores, revealing hostnames, etc.
  - **Misconfiguration**: Shows the percentage of outdated SSL/TLS versions, SSL/TLS certificate expirations, domain registration expiration, usage of self-signed certificates, absence of common security headers in HTTP requests including but not limited to HTTP Strict Transport Security (HSTS), X-XSS-Protection, Set-Cookie, Cross-Origin-Opener-Policy (COOP), Permissions-Policy, etc.
  - **Vulnerability**: Shows the percentage of vulnerabilities that are part of the CVE database.
- **Type**: Filters the findings based on the type into which the finding is classified by EASM. While Categories are broader classifications of findings, Types are sub-classifications of findings within specific Categories which enables a more specific categorization of findings. For example, if you want to view misconfigurations of a specific kind, such as expired SSL/TLS certificate, you can simply choose the type filter as Expired SSL/TLS Certificate. Zscaler uses a number of types to classify the findings, and this list is constantly updated based on new vulnerability and exploit discoveries and threat intelligence information. You can view the current list of filtering options available within Type by clicking this filter on the Findings page of the EASM Admin Portal.

See image.

## Customizing Table Columns

You can customize the columns that appear within the Findings table by using the following options:

- Choose the columns that must be shown within the table by clicking the **Settings** icon in the top-right corner. In the **Column Chooser** window that appears, you can click on the columns to add or remove them from the table. The table refreshes and displays the new column set. The **Name** column is always shown and cannot be modified.
- Sort the list by a specific column in an alphabetical or numerical order by using the **Sort** icon shown in the column header. The sorting option is available only for specific columns, indicated by the **Sort** icon displayed next to the column name. To appropriately sort the columns, ensure that only one column is sorted at a time and deselect the **Sort** icon for other columns which use the functionality simultaneously.

| Risk Level | Risk Score |
| --- | --- |
| Low | 1–39 |
| Medium | 40–69 |
| High | 70–89 |
| Critical | 90–100 |

[Image: Finding filters to view a subset of findings data in the EASM Admin Portal]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/filtering-customizing-lookalike-domains-page","lastmod":"2024-11-29T06:06Z","nid":"1508161"} -->
## Filtering & Customizing the Lookalike Domains Page

- Source: https://help.zscaler.com/easm/filtering-customizing-lookalike-domains-page
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Insights > Lookalike Domains > Filtering & Customizing the Lookalike Domains Page
- Last modified: 2024-11-29T06:06Z
- Summary: Information on how to filter lookalike domain data and customize the Lookalike Domains page in Zscaler EASM Admin Portal.

The [Lookalike Domains](https://help.zscaler.com/easm/about-lookalike-domains) page includes a set of filtering options that allows you to view a subset of data that matches specified criteria. You can set the criteria based on specific parameters of lookalike domains such as status, exposure score, risk category, and deception method. These parameters can be applied individually or together to the Lookalike Domains table to filter the data. You can customize the table columns by choosing to show or hide specific columns in the table and by reordering and sorting the columns.

The following sections describe how to apply filters on lookalike domains and how to customize the Lookalike Domains table columns.

The data on the Lookalike Domains page corresponds to your organization selected on the top-right corner.

## Applying Filters

On the Lookalike Domains page (Insights > Lookalike Domains), you can select one or more filters along with appropriate values and apply the filters.

The following filters are available:

- **Status**: Filters the lookalike domains based on their [status](https://help.zscaler.com/easm/modifying-lookalike-domain-status). This filter allows you to select multiple values simultaneously by using the respective checkboxes. The following statuses are available for lookalike domains: Not Verified, Verified, and Risk Accepted, Resolved, and Disputed.
- **Exposure Score**: Filters the lookalike domains based on their exposure score and categorization into Low, Medium, High, and Critical, depending on the values chosen. This filter allows you to select multiple values simultaneously by using the respective checkboxes.
- **Risk Category**: Filters the lookalike domains based on the risk category assigned. This filter allows you to select multiple values simultaneously by using the respective checkboxes. Available Risk Categories
- **Deception Method**: Filters the lookalike domains based on the deception tactic used in the domain name. Examples of deception techniques include the use of homograph (i.e., by exploiting similar-looking characters or homoglyphs), substituting letters with numbers, hyphenation, intentional typos, adding, removing, or transposing letters, etc. This filter allows you to select multiple values simultaneously by using the respective checkboxes.

See image.

## Customizing Table Columns

You can customize the columns that appear within the Lookalike Domains table by using the following options:

- Choose the columns that must be shown within the table by clicking the **Settings** icon on the top-right corner. In the **Column Chooser** window that appears, you can select or deselect the columns by clicking on them to add or remove them from the table respectively. The table refreshes and displays the new column set. The **Lookalike Domain** column is always shown and cannot be modified.
- Sort the list by a specific column in an alphabetical or numerical order by using the **Sort** icon shown in the column header. The sorting option is available only for specific columns, indicated by the **Sort** icon displayed next to the column name. To appropriately sort the columns, ensure that only one column is sorted at a time and deselect the **Sort** icon for other columns which use the functionality simultaneously.

- **Verified Phishing**: Indicates that the domain is verified to be a phishing site by Zscaler's web risk analyzer service.
- **Registered Lookalike**: Indicates that the domain is registered through an internet company that provides domain registration services (i.e., registrar).
- **Preventative Lookalike**: Indicates that the domain is not registered with a registrar.

[Image: Applying filters on the lookalike domains list to view a subset of data in EASM Admin Portal]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/generating-reports","lastmod":"2026-02-17T06:06Z","nid":"1534364"} -->
## Generating Reports

- Source: https://help.zscaler.com/easm/generating-reports
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Dashboards & Analytics > Generating Reports
- Last modified: 2026-02-17T06:06Z
- Summary: Information on how to generate reports for EASM organizations, presenting key aggregated data and insights into the organization's external security posture.

EASM allows you to generate reports aggregating key analytic data and insights into an organization's exposure to cyber risk. You can generate reports for individual EASM organizations in the PPTX format, translating real-time technical security data from automated discovery findings into actionable strategic insights for diverse stakeholders. These reports consolidate critical asset findings along with their mitigation strategies, which helps organizations assess the resulting business and financial impact and focus on high-impact risk remediation. The report data varies across EASM organizations depending on the available discoveries, and some key metrics included are known vulnerabilities, exposed servers and public cloud instances, outdated SSL/TLS, domain expiration, and registered lookalike domains, emphasizing phishing domains for virtual takedown.

These presentations can be used in executive- and board-level communication to report on the organization's external posture across dimensions, such as vulnerabilities, exposures, and compliance, aiding in key business decision-making and strategic management and governance. They can also be used in mergers and acquisitions to summarize the inherited risks of a target company, providing visibility into vulnerabilities and misconfigurations without requiring invasive internal scans. These reports also serve auditing purposes to demonstrate continuous monitoring and adherence to regulatory frameworks.

Admins require full permission to an EASM organization to generate reports.

To generate a report:

1. Go to **Administration** > **Organization**.
2. Select the required organization from the left pane. The organization page appears.
3. On the organization page, click **Generate Report** displayed in the top-right corner. See image. The report is generated and downloaded to your system as a PPTX file.

[Image: Generating reports for EASM organizations]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/modifying-asset-status","lastmod":"2025-10-23T03:52Z","nid":"1503576"} -->
## Modifying Asset Status

- Source: https://help.zscaler.com/easm/modifying-asset-status
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Asset Inventory > Modifying Asset Status
- Last modified: 2025-10-23T03:52Z
- Summary: Information on how to change the asset status in Zscaler EASM Admin Portal.

When your organization's assets are discovered, EASM maps them to your external attack surface by assigning the Approved status to the assets. The asset status allows you to manage your external attack surface by reviewing whether the assets should be included as part of the particular organization's external attack surface. Additionally, EASM offers a distinct advantage by uniquely monitoring and processing assets across various statuses. This enables your organization to maintain clear visibility into the most critical assets that are directly under your responsibility. The following three statuses are supported for assets, and assets can be transitioned from one status to any other status depending on the requirements:

- Approved
- Candidate
- Archived

You can view and manage all assets across all statuses from the Assets page. By default, the assets page is filtered to show only the approved assets. You can use the Status filter to include Candidate and Archived assets. To learn more, see [Filtering & Customizing the Assets Page](https://help.zscaler.com/easm/filtering-customizing-assets-page). You can modify the status of individual assets from the Asset Details drawer or the Asset Details page.

To modify the status of an asset:

The data on the Assets page corresponds to your organization selected on the top-right corner. Before you begin, ensure that the desired organization is selected.

1. Go to the **Assets** page.
2. Click the asset record for which you want to modify the status. The Asset Details drawer opens on the right side.
3. In the Asset Details drawer, under the **Asset Details** tab, you can modify the asset's status by using the **Status** drop-down menu. Alternatively, you can click the **View More Details** button to go to the asset details page and modify the status from there. See image. A **Status Update Confirmation** window appears.
4. In the **Status Update Confirmation** window, enter the reason for modifying the asset's status which can be useful for auditing trails and general tracking purposes.
5. Click **Accept**.

**Approved**: Indicates that the asset comes under the responsibility or management of your organization. Assets in this state are periodically scanned to update their inventory details and their connections are also scanned. After assets are attributed to your organization through the discovery process, they are validated by EASM and the verified assets are marked with this status. Approved assets that are identified as forming your external attack surface are closely monitored and are given higher visibility in the EASM Admin Portal to help you easily identify, prioritize, and manage them. This is reflected in the [Assets Overview dashboard](https://help.zscaler.com/easm/accessing-interacting-assets-overview-dashboard), which provides insights into critical assets on the attack surface by highlighting key metrics on approved assets and the [Assets page](https://help.zscaler.com/easm/about-asset-inventory) that lists the approved assets by default.

All seed assets are marked as approved by default.

**Candidate**: Indicates that the asset needs further review and investigation into whether it comes under your organization's responsibility. This is the default status for all attributed assets before they are validated and marked as approved. Attributed assets are automatically validated by EASM after discovery. However, specific assets that are not validated by EASM need to be manually verified by admins. Additionally, you can review approved assets and manually change the status to Candidate if you want to investigate the asset's link to your organization or if the asset is not established to have a strong connection with your organization. Candidate assets are not included in periodic scans and are no longer part of the discovery chain that's established by its initial connection to the seed. Scanning of assets in this state is temporarily suspended, and the asset's successive connections are also not scanned.

**Archived**: Assets that are reviewed confirmed to have no relationship with your organization or that no longer require monitoring can be marked as Archived. Assets in this state and their successive connections are removed from the scanning process. Archived assets are also not included in scanning and are not part of the discovery chain established by their original connection to the seed. Archived assets and their successive connections are permanently removed from the scanning process.

[Image: Asset status change from Asset Details drawer and Asset Details page in EASM]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/modifying-finding-status","lastmod":"2024-11-29T06:06Z","nid":"1503601"} -->
## Modifying Finding Status

- Source: https://help.zscaler.com/easm/modifying-finding-status
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Insights > Findings > Modifying Finding Status
- Last modified: 2024-11-29T06:06Z
- Summary: Information on how to change the finding status in Zscaler EASM Admin Portal.

[Findings](https://help.zscaler.com/easm/about-findings) offer deeper insights into your external attack surface, enabling you to identify, prioritize, and remediate business-critical risks and vulnerabilities. EASM supports various statuses for findings to help you effectively manage findings from discovery to closure, with different types of processing and management options based on the findings' statuses. For example, only findings in specific statuses relevant to the management of risks are highlighted on the [Insights Overview dashboard](https://help.zscaler.com/accessing-interacting-insights-overview-dashboard).

When the risk parameters are initially detected in assets, they are populated in the EASM Admin Portal, automatically tagged with the label "Not Verified". You can validate the findings reported by EASM individually and mark them as "Verified" if they need to be managed as risks. The available finding statuses are:

- **Not Verified**: All the risk findings identified by EASM in your organization's attack surface are tagged with the label "Not Verified".
- **Verified**: Risk findings are investigated manually and it's verified that the risk is present (e.g., verifying an open port flagged on a host).
- **Risk Accepted**: Represents risk findings that are deemed acceptable. For example, a jump server with port 22 open and exposed to the internet might be for intended use.
- **Resolved**: Risk findings for which remediation steps are taken or are planned can be marked as resolved. With the previous example, if the server is decided to be moved behind Zscaler Private Access (ZPA) for example, then it could be marked as resolved. However, if the finding is discovered again in a subsequent scan, then it is marked as "Not Verified".
- **Disputed**: If the manual verification of the finding turns out differently from the risk finding, the finding can be moved to the Disputed status, indicating that it might be a false positive.

The Insights Overview dashboard focuses on findings that are in Not Verified and Verified statuses, highlighting risks that need immediate attention to prevent threats and penetration by bad actors into your network. Findings that are in Risk Accepted, Resolved, or Disputed statuses are excluded from the dashboard, as these risks are considered as not requiring any further actions from your security team. However, risks in these statuses can be moved to Not Verified or Verified if they require further examination.

To modify the status of a finding:

The data on the Findings page is specific to the organization selected on the top-right corner. Before you begin, ensure that the desired organization is selected.

1. Go to the **Findings** page.
2. Click the finding record for which you want to modify the status. The **Finding Details** drawer opens on the right side.
3. In the **Finding Details** drawer, under the **Finding Details** tab, you can modify the finding's status by using the **Status** drop-down menu. Alternatively, you can click the **View More Details** button to go to the finding details page and modify the status from there. See image. A **Status Update Confirmation** window appears.
4. In the **Status Update Confirmation** window, enter the reason for modifying the finding's status which can be useful for auditing trails and general tracking purposes.
5. Click **Accept**.

[Image: Changing finding status from Finding Details drawer and Finding Details page in EASM Admin Portal]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/modifying-lookalike-domain-status","lastmod":"2024-11-29T06:06Z","nid":"1508151"} -->
## Modifying Lookalike Domain Status

- Source: https://help.zscaler.com/easm/modifying-lookalike-domain-status
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Insights > Lookalike Domains > Modifying Lookalike Domain Status
- Last modified: 2024-11-29T06:06Z
- Summary: Information on how to change the status of lookalike domains in the EASM Admin Portal.

EASM supports various statuses for [lookalike domains](https://help.zscaler.com/easm/about-lookalike-domains) to help you effectively track and manage these domains and gain visibility into the threats posed by phishing domains detected for your legitimate domains. The following statuses are supported for lookalike domains:

- **Not Verified**: All lookalike domains initially detected by EASM for your legitimate seed domains are automatically tagged with the label "Not Verified".
- **Verified**: Lookalike domains are manually investigated and verified for risks. An example could be a high-risk domain that is verified to be a phishing site.
- **Risk Accepted**: Represents that the risk is deemed acceptable. An example could be a domain that is not registered yet and can be put on the watchlist.
- **Resolved**: Lookalike domains for which remediation steps are taken or are planned can be marked as resolved. For example, if a fake domain is taken offline or suspended by the registrar after reporting and the threat is eliminated, it can be marked as resolved. However, if the lookalike domain is discovered again in a subsequent scan, then it is marked as "Not Verified".
- **Disputed**: If the manual verification of a lookalike domain turns out differently from the original detection, the lookalike domain can be moved to the Disputed status, indicating that it might be a false positive.

To modify the status of a lookalike domain:

The data on the Lookalike Domains page is specific to the organization selected on the top-right corner. Before you begin, ensure that the desired organization is selected.

1. Go to the Lookalike Domains page.
2. Click the lookalike domain record for which you want to modify the status. The **Lookalike Domain Details** drawer opens on the right side.
3. In the **Lookalike Domain Details** drawer, you can modify the domain's status by using the **Status** drop-down menu. See image. A **Status Update Confirmation** window appears.
4. In the **Status Update Confirmation** window, enter the reason for modifying the lookalike domain's status which can be useful for auditing trails and general tracking purposes.
5. Click **Accept**.

[Image: Changing lookalike domain status in the EASM Admin Portal]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/release-upgrade-summary-2025","lastmod":"2026-01-04T00:33Z","nid":"1516016"} -->
## Release Upgrade Summary (2025)

- Source: https://help.zscaler.com/easm/release-upgrade-summary-2025
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Release Notes > Release Upgrade Summary (2025)
- Last modified: 2026-01-04T00:33Z
- Summary: EASM Release Upgrade Summary for service updates deployed in 2025.

This article provides a summary of all new features and enhancements for EASM.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/setting-up-asset-discovery","lastmod":"2024-11-29T06:06Z","nid":"1503546"} -->
## Setting Up Asset Discovery

- Source: https://help.zscaler.com/easm/setting-up-asset-discovery
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Asset Discovery > Setting Up Asset Discovery
- Last modified: 2024-11-29T06:06Z
- Summary: Information on how to configure and initiate the Asset Discovery process in Zscaler External Attack Surface Management (EASM).

Asset Discovery, a core function of EASM, enables an organization to identify and inventory all their internet-facing assets and gain insights into an organization's external attack surface. To initiate a scan and discover assets, EASM requires seeds. A seed is a known legitimate asset of your organization. Domains, IP addresses, and IP blocks are assets that can be configured as seeds. While setting up asset discovery, EASM allows you to configure seeds by creating a [discovery profile](https://help.zscaler.com/easm/about-discovery-profiles). A discovery profile adds a layer of granular control to build the attack surface by including specific seeds. In addition, EASM allows you to set up [organizations](https://help.zscaler.com/easm/creating-managing-organizations) to help keep your attack surface discovery and inventory management separate for distinct entities, such as parent companies, subsidiaries, or acquisitions that are part of your company. For each organization, you can configure distinct discovery profiles with seeds for known legitimate assets of that specific organization.

When a discovery profile is created and submitted, EASM initially scans the configured seeds to discover assets that are immediately connected to the seeds. Then the first level of connections are scanned further to discover a second level of connected assets, followed by each consecutive level of connections being recursively scanned, leading up to the formation of a discovery chain and ultimately mapping the organization's attack surface. The assets discovered in each level of connections are evaluated to determine if their relationship with the previous seed is strong enough before being recursively scanned to discover subsequent connections. This recursive scanning continues until the weak links exposed in your online infrastructure, including unknown and unmonitored assets, are discovered. The scanning stops when all the internet-facing assets which your organization is responsible for managing are identified and tracked.

After discovering and inventorying the assets, EASM investigates a number of asset parameters to identify the associated risks, such as known vulnerabilities, misconfigurations, exposed credentials, sensitive enterprise information, etc. that can be potentially exploited as attack vectors. EASM continuously monitors the discovered assets and the changing attack landscape using periodic scans to provide real-time visibility into the risk exposure of your internet-facing asset infrastructure and to help prioritize risks with contextual and actionable information for risk remediation.

You need to complete the following steps to enable EASM to start discovering your internet-facing assets and building visibility into the attack surface:

- 1. Set up an organization.
- 2. Create a discovery profile for the organization by including seeds.

EASM provides a default organization out of the box, which you can configure to set up your discovery profile. Additionally, if your organization uses Zscaler's Risk Management platform, [Risk360](https://help.zscaler.com/risk360/what-risk360), and if you have a Risk360 tenant, an organization is created for you in the EASM Admin Portal through the seamless integration between Risk360 and EASM. You can also add custom organizations per your requirements.

To add a custom organization:

Only super admins can create and manage organization-specific configurations.

1. Go to **Administration** > **Organizations**. The Organization window appears.
2. In the **Organization** window: A new organization is added with options to configure the discovery profile and other details for the organization shown on the right side. By default, the organization is enabled and this is required to initiate the asset discovery scan. See image.
  1. Click the **Add** icon on the left pane. If this is your first organization, you can alternatively use the **Add Organization** button. A text box to enter the name for the organization appears on the left pane.
  2. Enter a name for the organization in the text box and click the **Tick** icon. See image.

After creating an organization, you can set up a discovery profile for the organization. To learn more, see [Creating & Managing Organizations](https://help.zscaler.com/easm/creating-managing-organizations).

To create a discovery profile for an organization:

Only admins with full access permission to the target organization can perform this action.

1. Go to **Administration** > **Organizations**. The **Organization** window appears.
2. In the **Organization** window:
  1. Locate and click the organization for which you want to create a discovery profile on the left pane.
  2. Click the **Add Discovery Profile** button. See image. The **Profile Details** window appears.
3. In the **Profile Details** window:
  1. **Name**: Enter a name for the discovery profile.
  2. **Description**: Enter a brief description for the profile.
  3. The **Scan Frequency** is automatically set to **Weekly** and is non-editable.
  4. Under **Manage Seeds** section:
    1. Select the type of the seed asset by clicking the respective tab. Currently, you can configure domains, IP addresses, and IP blocks as seed assets.
    2. When you are in the respective tab for adding seeds of a specific asset type, you can add seeds for that particular asset type. To add the list of seeds that must be included in the discovery profile, enter the seed name in the text box provided under the **Include** section. To add multiple seeds manually, press `Enter` or click **Add** after specifying each item. Alternatively, you can import a list of seeds from a CSV file by using the **Upload File** option. When you add the seeds manually, the seeds are displayed in a list under the **Include**section. To remove any seeds from the list, use the **Delete** icon that appears next to the seed name.
4. Click **Save**. See image.

When you save the discovery profile, EASM starts scanning the internet for asset connections using the seeds to map your organization's attack surface and build an inventory of the internet-exposed assets. This process typically takes 24–48 hours and then you can view the asset inventory and the associated risks identified for the assets within the EASM Admin Portal.

The discovery profile is saved and displayed under a new **Discovery Profile** tab created for the organization. Additionally, an **Included Seeds** tab appears for the organization where you can view the list of seeds configured for the entire organization. To learn more, see [Configuring & Managing Discovery Profiles](https://help.zscaler.com/easm/creating-managing-discovery-profiles).

See image.

[Image: Adding a new organization for attack surface discovery and management]

[Image: New organization added for attack surface discovery and management]

[Image: The Add Discovery Profile button is annotated]

[Image: Creating discovery profile by configuring seeds in EASM]

[Image: Discovery profile details in EASM Admin Portal]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/step-step-configuration-guide-easm","lastmod":"2024-11-29T06:06Z","nid":"1503641"} -->
## Step-by-Step Configuration Guide for EASM

- Source: https://help.zscaler.com/easm/step-step-configuration-guide-easm
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Getting Started > Step-by-Step Configuration Guide for EASM
- Last modified: 2024-11-29T06:06Z
- Summary: A step-by-step guide to set up and configure Zscaler EASM for your organization.

This guide takes you through the configuration steps you need to complete to begin using EASM for your organization. Each step guides you through essential tasks, ensuring you are fully equipped to start securing and monitoring your external attack surface efficiently.

Zscaler recommends reviewing the following articles to learn more about the EASM configuration:

- [What is Zscaler EASM?](https://help.zscaler.com/easm/what-zscaler-easm)
- [Understanding Asset Discovery](https://help.zscaler.com/easm/understanding-asset-discovery)
- [Accessing and Navigating the EASM Admin Portal](https://help.zscaler.com/easm/accessing-navigating-easm-admin-portal)

## Configuring EASM

To configure EASM, complete the following steps:

- Step 1: Set Up Your Account
- Step 2: Create Your Organization
- Step 3: Configure a Discovery Profile
- Step 4: Get Your Asset Inventory Information
- Step 5: Monitor Your Attack Surface Using Dashboards

After Zscaler provisions an EASM tenant for your organization, an email with instructions to complete your account registration is sent to you. To gain access to the EASM Admin Portal, you need to complete the account registration process by following the instructions in the email. To learn more, see [Accessing and Navigating the EASM Admin Portal](https://help.zscaler.com/easm/accessing-and-navigating-easm-admin-portal).

Following your account setup, you can provision users on Authentication Service, Zscaler's centralized identity management platform, to provide them access to EASM. To do this, ensure that you have Authentication Service enabled for your organization. After provisioning is complete, you can assign roles to users to manage controlled access to specific organizations within the EASM Admin Portal. To learn more, see [Creating & Managing Roles](https://help.zscaler.com/easm/creating-managing-roles).

The first step in setting up your attack surface discovery is to create an organization and configure a discovery profile for the organization. EASM offers a default organization out of the box, which you can configure to set up your discovery profile. Additionally, if your organization uses Zscaler's Risk Management platform, [Risk360](https://help.zscaler.com/risk360/what-risk360), and if you have a Risk360 tenant, an organization is created for you in the EASM Admin Portal through the seamless integration between Risk360 and EASM.

In addition, you can create new organizations to discover and distinctly monitor the attack surface associated with different entities of your enterprise. To learn more, see [Creating & Managing Organizations](https://help.zscaler.com/easm/creating-managing-organizations).

To begin the discovery process for your internet-facing assets, EASM requires a known, legitimate asset from your organization, referred to as a "seed". This seed acts as the central node to discover connected assets in your digital asset infrastructure that are exposed to the internet, using various open-source intelligence (OSINT) methods employed by EASM. A discovery profile allows you to group multiple seeds and submit them for scanning. You can configure different types of assets as seeds, including domains, IP addresses, and IP blocks. To learn more, see [Creating & Managing Discovery Profiles](https://help.zscaler.com/easm/creating-managing-discovery-profiles).

After the initial scan, EASM compiles extensive data on the internet-facing assets that are discovered and inventoried as part of your organization's digital attack surface. This asset inventory consists of a vast amount of data that includes critical information such as asset details, key insights into vulnerabilities and risks, and the asset's relationship to your organization. The asset inventory is continuously updated through periodic scans, ensuring it reflects your evolving digital landscape with the latest data in the EASM Admin Portal.

To get a high-level view of your threat landscape and assess your organization's security posture, you can start with the key metrics presented in EASM's dashboards. These dashboards summarize key information about your digital attack surface in highly interactive, visual representations that are easy to understand. Using these dashboards, you can identify the most critical threats in your asset infrastructure and then drill down on the individual assets or risk findings for further analysis. The dashboards essentially serve as the starting points for understanding your asset infrastructure, identifying key areas of concerns, and efficiently planning risk-mitigation strategies. To learn more, see [Accessing & Interacting with Insights Overview Dashboard](https://help.zscaler.com/easm/accessing-interacting-insights-overview-dashboard) and [Accessing & Interacting with Assets Overview Dashboard](https://help.zscaler.com/easm/accessing-interacting-assets-overview-dashboard).

To analyze the individual assets in your inventory, EASM offers a customizable, tabulated list of the assets on the Assets page. You can customize the list by using filters to view specific asset data and further access detailed information to investigate each asset from this page. To learn more, see [About Asset Inventory](https://help.zscaler.com/easm/about-asset-inventory) and [Understanding Assets Details](https://help.zscaler.com/easm/understanding-asset-details).

EASM also catalogs the risk findings discovered for the assets in a separate, highly customizable Findings page (Insights > Findings). This page provides essential information to help you assess the severity of risks, prioritize them, and plan mitigation strategies. To learn more, see [About Findings](https://help.zscaler.com/easm/about-findings) and [Understanding Finding Details](https://help.zscaler.com/easm/understanding-finding-details).

EASM continuously monitors your asset infrastructure through periodic scans, ensuring your asset inventory is always up to date with the latest information. These scans can detect changes such as new assets detected in your attack surface through connections to existing assets or removal of previously discovered assets. You can track and monitor these changes in your digital attack surface and take remediation actions by using the key metrics presented on assets and risk findings in EASM's dashboards. To learn more, see [Accessing & Interacting with Insights Overview Dashboard](https://help.zscaler.com/easm/accessing-interacting-insights-overview-dashboard) and [Accessing & Interacting with Assets Overview Dashboard](https://help.zscaler.com/easm/accessing-interacting-assets-overview-dashboard).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/understanding-asset-details","lastmod":"2025-10-23T03:47Z","nid":"1503571"} -->
## Understanding Asset Details

- Source: https://help.zscaler.com/easm/understanding-asset-details
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Asset Inventory > Understanding Asset Details
- Last modified: 2025-10-23T03:47Z
- Summary: Information on understanding and analyzing asset inventory details in Zscaler External Attack Surface Management (EASM).

The assets discovered as part of your digital attack surface are automatically added to your inventory and appear on the Assets page. These assets are continuously monitored through periodic scans, and they are subsequently used as targets to identify other linked assets that can be attributed to your organization. This process involves scanning across the internet recursively to uncover connected assets. Your external attack surface is constantly monitored and any changes to the attack surface, including new assets discovered and changes in the inventoried assets and their risk associations, are promptly reflected on the Assets page.

The Assets page offers a highly customizable, tabulated list of assets, where you can click on each record to access detailed information and perform specific actions on a per-asset basis. The asset details consist of contextual information tailored to each asset type, helping you understand key aspects such as the technologies and services running on the asset, SSL/TLS certificates used, the asset's risk score and risk level, vulnerabilities and risks associated with the asset, and the asset's relationship to your organization through the discovery chain. The vulnerabilities and risks are evaluated based on a wide range of factors, including the technologies and services running on the asset, digital certificates used by the asset, domain registration, host names, HTTP headers used, other exposures, etc. The assets are mapped to their risk findings in a many-to-many relationship (i.e., one asset can have multiple risk findings and vice-versa). The discovered assets are categorized into one or more of the following types, with the details varying across asset types to ensure relevant and actionable insights for each category.

- Domain
- Host
- Web Page
- Certificate
- ASN
- IP Address
- IP Block

The asset details are presented in two different views, offering users the flexibility to drill down on the asset details as required. When you click on a row of the assets table, a right-side drawer referred to as the Asset Details drawer, opens, providing a quick overview of essential information. This drawer features a tabbed interface for the asset details and its associated findings. To further drill down on the asset information, from the Asset Details drawer, you can access a comprehensive, full-page view, referred to as the Asset Details page. This page offers more extensive details compared to the Asset Details drawer. To access the full-page view, click the View More Details button on the Asset Details tab of the Asset Details drawer.

See image.

The Asset Details page provides extensive information about the asset and also mirrors the tabbed interface for the asset details and findings, as seen in the Asset Details drawer. The Asset Details drawer serves as a streamlined, condensed version of the Asset Details page, allowing you to quickly switch between different assets to view their details from the list view with ease. On the other hand, the Asset Details page is designed for deeper analysis of a specific asset, offering full access to the complete data set available. This makes it particularly useful when a more thorough examination of the asset details is required. When you are in the Asset Details page, you can go back to the assets list view to access details of other assets.

See image.

The following sections provide a detailed overview of all the asset details that are available, following the presentation layout and the comprehensive information tracked in the Asset Details page. On the Asset Details page (Insights > [Asset record] > Asset Details > View More Details), the asset name is displayed at the top along with the asset's overview, details, and risks.

Some of the following documented fields under each section are exclusive to the Asset Details page and might not appear in the Asset Details drawer and vice-versa. Additionally, the content organization differs between the two views to optimize the user experience for each.

## Asset Overview

This section provides the following high-level information about the asset:

- **Type**: The type of the asset categorized into Domain, Host, Web Page, Certificate, ASN, IP Address, or IP Block. Depending on the type, the asset details presented in the inventory differ.
- **Risk Level**: The risk level quantifies the amount of risk posed by an asset, and it is derived from the risk score calculated for the associated findings. The risk level ranges from Minimum to Critical, giving users an immediate sense of asset's criticality and providing guidance in prioritizing business-critical or concerning assets. For example, a critical or high risk level indicates that an asset poses significant risk without mitigation controls, whereas a low risk level might indicate an acceptable risk or commonly found issues. A medium risk level might indicate that the asset should be safeguarded but might have a lower priority compared to higher-risk assets. Available risk levels: Minimum, Low, Medium, High, and Critical.
- **ID**: A Universally Unique Identifier (UUID) generated and assigned to the asset by EASM.
- **First Seen**: The timestamp when the asset was first discovered in a scan.
- **Last Seen**: The timestamp when the asset was last observed in a scan.
- **Status**: Indicates the status of the asset's relationship with your organization and allows you to review and determine whether an asset must be included in the inventory. You can modify the status of the asset using the drop-down menu. The following three statuses are supported for assets, and assets can be transitioned from one status to any other status depending on the requirements: Available Statuses

See image.

## Asset Details

On the Details tab, you can access extensive information including the asset metadata, comprehensive information about the asset registry obtained from the Whois database, technologies and services observed to be running on the asset, and the digital certificates associated with it. This tab includes the following sections:

- **General Information**: This section provides basic information about the asset, which varies across the different types of asset, as captured in the following table. Available Fields for Each Asset Type
- **Whois**: The Whois protocol is a query-and-response system used to retrieve registration and ownership data of internet resources. EASM uses this protocol to provide detailed information about the registry of an asset using Whois for different types of assets including domains, hosts, web pages, ASNs, IP addresses, and IP blocks. Available Fields
- **Discovery Chain**: This section presents the full path of asset discovery in a sequential link chain, originating from the seed asset and interconnected to a series of assets identified in the subsequent mapping, leading up to the discovery of the current asset. It enables asset source traceability and provides attestation of auto-attributed assets based on a seed, allowing you to self-validate your assets using the investigative trail provided. The discovery path is presented as a link chain, featuring the seed asset, intermediate nodes, and the current asset in a sequence, along with the services and attributes used to identify assets in each discovery hop as applicable. See Examples The following actions are supported: When an asset is discovered in more than one way, the discovery path with the highest confidence is shown.
  - Each asset node in the discovery chain is clickable and takes you to the corresponding asset page for further investigation.
  - To view the asset link with more contextual text, you can turn off the toggle button on the top right of this section. This displays the asset links in a series of steps with additional information about each asset node.
  - You can zoom in and out of the discovery chain when viewing it in the link chain view and move it around the canvas.
- **Technologies**: This section provides a tabulated list of technologies used on the asset and their associated details, such as the version number, CVE ID for any associated vulnerabilities or exploits, and more. This data highlights risky technologies used on the asset, such as those with known vulnerabilities or deprecated technologies (e.g., ISC BIND, Apache HTTP Server, etc.). This data helps you quickly identify potential weakness in your external attack surface.
- **Services**: This section provides a tabulated list of services that are observed to be running on the asset. It includes details such as open ports and their associated services, allowing you to identify any risky or unsecured ports that should not be accessible from the internet (e.g., insecure remote services commonly targeted by attackers). Information such as port number, protocol, and dates when the open port was first and last observed is available.
- **SSL/TLS Certificates**: This section provides a tabulated list of SSL/TLS certificates used by the asset, highlighting old or outdated certificate versions that are often targeted by nefarious actors or versions that can be reverted to a previous version. The information provided includes SSL/TLS version, the server name protected by the certificate, issued date and expiration date for the certificate, and dates when the certificate was first and last observed in a scan.

See image.

## Risk Insights

On the Risk tab, you can access information about the vulnerabilities and risks identified in the asset. This information helps you identify and remediate these issues by applying patches to mitigate the CVEs, retiring old technologies and services that are not in commission anymore, and adopting an access solution that can avoid exposure to unauthorized parties.

This tab includes an overview of the asset's risk metrics and a list of risk findings associated with the asset, as explained in the following sections:

- **Findings by Risk Level**: The findings associated with the asset plotted against risk levels in a bar graph, providing an overview of the distribution of findings across the risk levels. You can hover over each bar to view the number of findings marked with that specific risk level.
- **Findings**: A tabulated list of all risk findings identified in the asset along with the number of findings indicated in the table header. This information provides visibility into all vulnerabilities, misconfigurations, and exposures detected in the asset, helping you assess the asset's potential threat vectors and address the issues. Available Fields

You can use the **Settings** icon to select the columns that must be shown or hidden from the asset table. In addition, you can sort the list by specific table columns using the **Sort** icon that appears in the column header.

See image.

- **Approved**: Indicates that the asset comes under your organization's responsibility or management. Assets in this state are periodically scanned to update their inventory details and their connections are also scanned. After assets are attributed to your organization through the discovery process, they are validated by EASM and the verified assets are marked with this status. All seed assets are marked as Approved by default.
- **Candidate**: Indicates that the asset needs further investigation into whether it comes under the responsibility of your organization. This is the default status for all attributed assets before they are validated and marked as Approved. Attributed assets are automatically validated by EASM after discovery. However, specific assets that are not validated by EASM need to be manually verified by admins. Additionally, if an asset's connection with your organization needs to be reviewed, you can change the asset's status to Candidate. Scanning of assets in this state is temporarily suspended, and the asset's successive connections are also not scanned.
- **Archived**: Indicates that the assets are reviewed and are confirmed to have no link to your organization, or can be permanently removed from scanning for other reasons. Assets in this state and their successive connections are removed from the scanning process.

See image.

Approved assets are continuously monitored and are given higher visibility in the EASM Admin Portal to help you easily identify, prioritize, and manage them. This is reflected in the [Assets Overview Dashboard](https://help.zscaler.com/easm/accessing-interacting-assets-overview-dashboard) that highlights key metrics on approved assets and the Assets page that lists the approved assets by default.

- **Name**: An identifier for the finding sourced from the scan or assigned by EASM. Depending on the type of finding, this field can contain a wide variety of identifiers, such as CVE ID, VPN, Self-Signed Certificate, etc.
- **Risk Level**: The amount of risk quantified for the finding using one of the following values: Low, Medium, High, and Critical.
- **Category**: The classification of the finding as Exposure, Vulnerability, or Misconfiguration, which provides context about the finding instantly.
- **Scan Type**: The scanning service that was used to uncover the risk finding. The available scan types are Web, Network, Certificate, and DNS scans.
- **First Seen**: The timestamp when the finding was first detected in the asset.
- **Last Seen**: The timestamp when the finding was last observed in the asset.

You can access detailed information about each finding from the Findings page. To learn more, see [Understanding Finding Details](https://help.zscaler.com/easm/understanding-finding-details).

| Asset Type | Field Name | Description |
| --- | --- | --- |
| **Domain** | No of Subdomains | The number of subdomains associated with the asset. |
| Registration Expiration | The date when the asset's registration expires. |  |
| WHOIS Registrar | The registrar listed in the Whois record. |  |
| **Host** | Revealing Hostname | A Boolean value indicating whether the hostname exposes sensitive information about your asset infrastructure. |
| TLS Versions Supported | The TLS versions supported by the asset. |  |
| Country | The country of origin detected for the asset. |  |
| IP Address | The IP address detected for the asset. |  |
| **Web Page** | Revealing Hostname | A Boolean value indicating whether the hostname exposes sensitive information about your asset infrastructure. |
| TLS Versions Supported | The TLS versions supported by the asset. |  |
| **Certificate** | Certificate Issued | The date when the certificate was issued. |
| Certificate Expires | The date when the certificate expires. |  |
| Issuer Organization Name | The name of the entity (i.e., Certificate Authority) that was responsible for issuing the certificate. |  |
| Country | The country where the subject's organization is located. |  |
| Signature Algorithm | The signature key algorithm used to encrypt the certificate. |  |
| Subject Common Name | The server name protected by the SSL certificate. |  |
| Subject Organization Name | The name of the organization to which the certificate is issued. |  |
| **ASN** | Allocation Date | The date when the Internet Assigned Numbers Authority (IANA) allocated an Autonomous System Number (ASN). |
| Registry | The IANA registry which is responsible for overseeing the global coordination of the internet's unique identifiers, such as IP addresses, domain names, and protocol parameters. |  |
| IPv4 Addresses | The IPv4 address space controlled by the AS. |  |
| IPv6 Prefixes | The IPv6 prefix owned by the AS. |  |
| Registrant Organization | The organization that owns the registered entity. |  |
| AS Full Name | The full name of ASN. |  |
| **IP Address** | Country | The country of origin detected for the asset. |
| ASN | The ASN associated with the asset. |  |
| WHOIS Registrant Organization | The organization that owns the registered entity as listed in the Whois record. |  |
| WHOIS Registrar | The internet company whose service was used to register the entity as listed in the Whois record. |  |

- **Registrant Organization**: The organization that owns the registered entity.
- **Registrant Email**: Any contact email addresses provided by the registrant.
- **Registrar**: The internet company that was used to register the asset. Popular registrars include GoDaddy, Namecheap, Bluehost, Domain.com, etc.

These fields are available for all asset types except for certificates.

- **Web Page**: In this example, the source is a seed domain configured by the admin. A Whois query for the registrant organization reveals a domain, and subsequently, a web page is discovered via the HTTP header for URL redirection. See image.
- **IP Address**: The source is a seed domain. The domain host is identified, and the IP address is obtained using DNS records. See image.
- **TLS Certificate**: The source is a seed domain. The domain host is identified, and then the host certificate is obtained through TLS discovery. See image.

[Image: Accessing asset details page from the list view in EASM]

[Image: Going back to the list view from asset details page in EASM]

[Image: Asset overview section providing general information]

[Image: Asset details tab providing extensive information about the asset in EASM]

[Image: Risk findings associated with asset in EASM]

[Image: Asset status change from the asset details page in EASM]

[Image: Asset discovery chain for a web page]

[Image: Asset discovery chain for an IP address]

[Image: Asset discovery chain for a TLS certificate]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/understanding-asset-discovery","lastmod":"2024-11-29T06:06Z","nid":"1503541"} -->
## Understanding Asset Discovery

- Source: https://help.zscaler.com/easm/understanding-asset-discovery
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Asset Discovery > Understanding Asset Discovery
- Last modified: 2024-11-29T06:06Z
- Summary: Information on Zscaler EASM asset discovery, its features, benefits and use cases for securing internet-facing assets.

In the modern digital landscape, organizations deal with increasingly complex external attack surfaces, driven by their expanding online presence. As organizations expand digitally, their attack surfaces grow, introducing new potential vulnerabilities. Unknown or unmonitored assets are particularly dangerous because they might not be regularly updated or secured, leaving them exposed to attacks. This expansion includes assets resulting from mergers and acquisitions or third-party services that were once used but have since been forgotten.

Asset discovery, a core function of EASM, helps organizations identify, inventory, and continuously monitor their internet-facing assets. This capability provides critical visibility into risks and potential vulnerabilities. Asset discovery involves identifying and inventorying all internet-facing assets an organization owns or manages. These assets include domains, hosts, web pages, certificates, ASNs, IP addresses, and IP blocks exposed to the public internet. In EASM, asset discovery provides organizations with a clear view of their external attack surface by mapping out these assets and any risks associated with them. The discovery process ensures that even unknown, unmanaged, or forgotten assets—often referred to as "shadow IT"—are identified and brought under security management.

Effective asset discovery enables organizations to:

- **Gain Visibility**: Establish a complete inventory of all internet-facing assets, which is critical for managing external threats.
- **Identify Risks**: Proactively uncover and address risks from both known and unknown assets.
- **Prioritize Remediation**: Prioritize actions to mitigate vulnerabilities, based on the risks associated with each asset.
- **Monitor Changes**: Continuously track changes in the asset inventory, allowing security teams to respond quickly to new risks.

To learn more about the use cases of EASM, see [What is Zscaler EASM?](https://help.zscaler.com/easm/what-zscaler-easm)

## How Asset Discovery Works in EASM

EASM's asset discovery process starts with the use of seeds. A seed is a legitimate asset provided by the organization, such as a known domain, IP address, or IP block, which serves as the starting point for discovery. EASM then uses this seed to begin mapping the organization’s external attack surface through a recursive process.

Seeds are part of the discovery profile and EASM allows you to create distinct discovery profiles for different business entities (e.g., parent companies, subsidiaries), allowing organizations to have granular control over how they manage their attack surface.

The following sections outline the key steps in EASM's asset discovery and monitoring process:

1. **Seed-based Scanning**: EASM starts by scanning the seed, mapping its direct connections and discovering related assets.
2. **Discovery Chain**: When the first level of assets connected to the seed is found, EASM recursively scans subsequent levels of connections, ultimately building a comprehensive map of the organization's attack surface.
3. **Risk Evaluation**: After assets are discovered, EASM evaluates each asset against a set of risk parameters. This includes identifying known vulnerabilities, misconfigurations, and exposed sensitive services. Risks are continuously monitored as part of the asset inventory to provide real-time updates on the organization's external exposure.
4. **Automated Monitoring**: After the discovery process is complete, EASM continues to monitor the organization's external attack surface through periodic scans. This ensures that any new risks are detected promptly and that any changes to existing assets are tracked.

To learn how to set up asset discovery in EASM, see [Step-by-Step Configuration Guide for EASM](https://help.zscaler.com/easm/step-step-configuration-guide-easm).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/understanding-dashboards","lastmod":"2025-01-28T00:36Z","nid":"1503521"} -->
## Understanding Dashboards

- Source: https://help.zscaler.com/easm/understanding-dashboards
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Dashboards & Analytics > Understanding Dashboards
- Last modified: 2025-01-28T00:36Z
- Summary: Information on dashboards in Zscaler External Attack Surface Management (EASM), their features, and how they help in monitoring digital assets and assessing risk insights.

Dashboards are essential tools for presenting key information from related data sources in a format that is easy to interpret, using various data visualization elements, such as graphs, tables, and charts. Zscaler EASM provides two dynamic and interactive dashboards, namely Assets Overview and Insights Overview. The Assets Overview dashboard provides a summary of the approved asset inventory that constitutes your organization's external attack surface, while the Insights Overview dashboard provides information on the vulnerabilities and risks associated with those assets. These dashboards are designed to aggregate and display key metrics related to assets and risk insights, helping you quickly identify areas of concern. By offering a near real-time view of your organization's evolving attack surface, these dashboards enable you to prioritize and address business-critical vulnerabilities, ensuring the protection of your internet-exposed asset infrastructure from potential threats.

The Assets Overview and Insights Overview dashboards serve as valuable starting points for identifying and understanding the threat landscape of your digital assets. Each dashboard features a collection of widgets specifically designed to present key metrics relating to assets or risk findings. These dashboards are highly interactive, allowing you to perform various actions within each widget, such as adjusting time frames, hovering over data points to view detailed information, and clicking on specific data points to access a filtered view of relevant entities on a different page in EASM. After identifying the most critical threats in your infrastructure using the information presented on the dashboard, you can drill down on the assets or risk findings for further analysis.

The following sections provide a detailed breakdown of each dashboard.

## Insights Overview Dashboard

The Insights Overview dashboard provides a comprehensive summary of risk findings within your organization's digital attack surface, using clear graphical representations to highlight critical risk metrics. These findings include undetected vulnerabilities, misconfigurations, and compliance violations across your internet-exposed digital assets, which have been discovered and inventoried by EASM.

The dashboard presents key metrics across various parameters, such as risk trends, distribution of findings by risk levels and predefined categories, and the top locations with the highest concentration of risks. Additionally, it summarizes critical findings in specific areas, such as exposed sensitive services, VPN appliances, and risks associated with SSL/TLS certificate expiration and domain registration expiration. Specific examples of risk findings include Common Vulnerabilities and Exposures (CVEs), SSL/TLS misconfigurations or outdated versions, expired digital certificates, domain registration expiration, insecure HTTP headers, exposed VPN appliances, and sensitive services such as RDP, SSH, VNC, Telnet, and SNMP.

The dashboard also monitors lookalike domains—fraudulent domains created by bad actors to resemble legitimate domain names associated with your organization, which are often used to deceive users into downloading malware, divulging sensitive information, and perpetrating other forms of cyberattacks.

Each of these key metrics is displayed within an interactive widget on the dashboard, allowing you to drill down into specific data points for further analysis. You can easily switch between different EASM organizations by selecting the desired organization within the user interface, enabling you to effectively monitor and address the most critical threats to your infrastructure.

See image.

To learn more about this dashboard and how to interact with the dashboard widgets, see [Accessing & Interacting with the Insights Overview Dashboard](https://help.zscaler.com/easm/accessing-interacting-insights-overview-dashboard).

## Assets Overview Dashboard

The Assets Overview dashboard provides a comprehensive summary of your organization's internet-facing digital assets, which have been verified as part of your digital infrastructure. This dashboard offers visibility into your external attack surface, presenting key metrics related to the risks and vulnerabilities associated with these assets. EASM uses advanced scanning techniques and intelligence-gathering tools to identify and analyze exposed assets across the internet, including unknown or forgotten assets. When discovered, these assets are inventoried, classified, and monitored through periodic scans. The latest data is then presented on the Assets Overview dashboard using graphical representations.

This dashboard allows you to quickly assess the security posture of your asset infrastructure, providing real-time updates on vulnerabilities, misconfigurations, and compliance violations. By offering a high-level view of your organization's external attack surface, the dashboard enables timely identification of business-critical assets and the remediation of vulnerabilities, helping to prevent potential exploits.

See image.

To learn more about this dashboard and how to interact with the dashboard widgets, see [Accessing & Interacting with the Assets Overview Dashboard](https://help.zscaler.com/easm/accessing-interacting-assets-overview-dashboard).

[Image: Insights Overview dashboard that provides a summary of risks and vulnerabilities discovered in the digital attack surface]

[Image: Assets Overview dashboard that provides a summary of most concerning assets discovered in the digital attack surface]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/understanding-finding-details","lastmod":"2025-12-16T03:22Z","nid":"1503596"} -->
## Understanding Finding Details

- Source: https://help.zscaler.com/easm/understanding-finding-details
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Insights > Findings > Understanding Finding Details
- Last modified: 2025-12-16T03:22Z
- Summary: Information on understanding and analyzing finding details in Zscaler External Attack Surface Management (EASM), including risk assessment, impacted assets, and remediation insights.

EASM investigates the security risks (or findings) that are uncovered in your organization's digital attack surface and catalogs them on the [Findings page](https://help.zscaler.com/easm/about-findings) (Insights > Findings). This page features a highly customizable, tabulated list of findings, allowing you to click each record to access detailed information about the finding and perform specific actions on a per-finding basis. The details provided for each finding are crucial for assessing the severity of risks, prioritizing them, and planning mitigation strategies. Additionally, each finding is also mapped to the assets affected by the finding in a many-to-many relationship (i.e., one finding can impact multiple assets and vice-versa).

The finding details are presented in two distinct views, offering users the flexibility to drill down on the finding details as required. When you click a row in the findings table, a quick view of essential information about the finding opens in a right-side drawer (referred to as "Finding Details drawer" henceforth). This drawer features a tabbed interface for finding details, impacted assets, status change history, and Jira tickets. To view more detailed finding information, from the Finding Details drawer, you can access a full-page view of comprehensive details about the finding (referred to as "Finding Details page" henceforth). To do this, you need to click the View More Details button on the Finding Details tab of the Finding Details drawer.

See image.

The Finding Details page provides extensive information about the finding and also mirrors the tabbed interface for finding details, impacted assets, and tickets as seen in the Finding Details drawer. The Finding Details drawer is essentially a limited version of the Finding Details page and allows you to easily switch between different findings to view their details from the list view. On the other hand, the Finding Details page is more useful when analyzing a specific finding, and you need to access the complete data available for the finding. When you are on the Finding Details page, you can go back to the findings list view to access details of other findings.

See image.

The next sections cover all the finding details that are available, following the presentation layout and the comprehensive information tracked on the Finding Details page. On the Finding Details page (Insights > [Finding] > Finding Details > View More Details), the finding name is displayed at the top along with the finding's overview, details, and impacted assets.

Some of the following documented fields are only available on the Finding Details page and are not present in the Finding Details drawer. Additionally, the organization of the content differs between the two views.

## Finding Overview

This section contains high-level information about the finding to help users get a baseline of the finding at a glance. This section includes:

- **Category/Type**: The classification of the finding as **Exposure**, **Vulnerability**, or **Misconfiguration**, which provides context about the finding instantly. Each category of findings is uniquely processed and has slightly varying information presented for the findings within that category based on relevance. For example, the NVD CVSS Severity, CISA KEV Likelihood, and EPSS Likelihood are all most relevant to vulnerability findings rather than exposures or misconfigurations.
- **Risk Level**: The risk level quantifies the amount of risk associated with a finding, and it is derived from the risk score computed for the finding. The risk level ranges from **Low**, **Medium**, **High**, and **Critical**. Risk levels help you with instant information about prioritizing business-critical findings. For example, a critical or high risk level indicates that the finding poses significant risk without mitigation controls, whereas a low risk level might indicate an acceptable risk. A medium risk level might indicate that the issue needs to be resolved to improve your security defenses but might have a lower priority compared to serious risks.
- **Impacted Asset**: The asset impacted by the risk finding. Assets and findings can have many-to-many relationships (i.e., one finding can impact multiple assets and an asset can have multiple findings), and the complete list of assets impacted by the finding is listed under the **Other Impacted Assets** tab along with the count of assets displayed in the tab name.
- **First Seen**: The timestamp of when the finding was first detected during scanning, adding more context to understanding the interaction with the finding.
- **Last Seen**: The timestamp when the finding was last detected during scanning, adding more context to understanding the interaction with the finding.
- **Finding Age**: The number of days elapsed since the first encounter with the finding until it was last seen, indicating how long the finding has been present in your asset infrastructure.
- **Status**: Indicates the current stage in which the finding is present from discovery to closure. You can modify the status of the finding using the drop-down menu. List of Available Statuses

See image.

## Finding Details

On the Details tab, you can find crucial information about the finding that provides more context about the finding to help you understand and analyze the finding more in depth. This section includes:

- **Finding Risk Score**: A risk score computed for the finding based on multiple vectors such as threat severity, likelihood, and impact using a combination of open source intelligence (OSINT) on vulnerability risk computation and Zscaler's proprietary risk computation techniques. The risk score is a numerical value ranging from 1 to 100. The risk score is shown in a half donut chart with the risk score and risk level presented at the center and an indicator used to point towards the color-coded risk score meter in the donut chart.
- **Scan Type**: The scanning service that was used to uncover the risk. The available scan types are **Web**, **Network**, **Certificate**, and **DNS** scans. For example, domain expiration is likely to be detected in a DNS scan, SSL/TLS outdated version might be detected in a web scan, and a CVE vulnerability might be detected in a web, DNS, or network scan.
- **NVD CVSS Severity**: The Common Vulnerability Scoring System (CVSS) score that indicates the qualitative measure of severity of a vulnerability using a numerical value ranging from 1 to 10, if applicable.
- **CISA KEV Likelihood**: Indicates whether a vulnerability is listed in the [Known Exploited Vulnerabilities (KEV) catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) using a Boolean value, if applicable.
- **EPSS Likelihood**: The Exploit Prediction Scoring System (EPSS) likelihood indicates the probability that a vulnerability can be exploited in the wild, if applicable. The value is represented in a percentage.
- **Description**: A detailed description of the finding gathered from an open-source intelligence, such as [National Vulnerability Database (NVD)](https://nvd.nist.gov/), and Zscaler's research team.
- **[Scan Output]**: This section contains the complete output of the scan that was used to identify the finding. This section is labeled differently for assets depending on their type and the corresponding scan performed (e.g., HTTP Response, Nmap Response, and Certificate Response).
- **Matched Evidence**: This section contains specific portions of the scan results that attest to the finding. This information provides attestation of detected findings and enables organizations to self-validate their findings using the investigative trail provided.

See image.

Specific finding details, such as NVD CVSS Severity, CISA KEV Likelihood, and EPSS Likelihood are only applicable to vulnerability findings which group Common Vulnerabilities and Exposures (CVE). CVE is a list of publicly disclosed vulnerabilities maintained by MITRE.

## Impacted Assets

On the **Other Impacted Assets** tab, you can access the list of all assets that are impacted by the risk, excluding the asset that's already displayed in the Overview section. This section provides visibility into how widely the risk is spread within your asset infrastructure by aggregating the risk impact. The assets are tabulated, and the following information is available for each asset.

Available Fields

The number of assets that are impacted by the risk is included in the tab name. You can use the **Settings** icon to select the columns that must be shown or hidden from the asset table. In addition, you can sort the list by specific table columns using the **Sort** icon that appears in the column header.

See image.

## Tickets

This tab is available if [Jira integration is enabled](https://help.zscaler.com/easm/configuring-jira-integration) for the organization with the finding is associated. On this tab, you can create and view Jira tickets for this finding. When creating the tickets, you can fill out a set of predefined Jira fields, such as Project, Issue Type, Component, Priority, and Assignee.

Jira ticket creation in EASM and ticket synchronization between Jira and EASM requires an active connection established between your Jira instance and EASM organization through a valid personal access token retrieved from Jira.

To add a new ticket, click **Create**, provide the required information, and submit the details. To learn more, see [Creating Jira Tickets for Findings](https://help.zscaler.com/easm/creating-jira-tickets-findings). After the ticket is created, the record is added to Jira along with data fetched from EASM such as the finding details and any attachment files. The Jira ticket ID and status are reflected in EASM immediately along with other information submitted. The ticket record details automatically synchronize between Jira and EASM.

See image.

- **Not Verified**: All the risk findings identified by EASM in your organization's attack surface are tagged with the label, Not Verified.
- **Verified**: Risk findings are investigated manually and are verified to be present (e.g., verifying an open port flagged on a host).
- **Risk Accepted**: Represents risk findings that are deemed acceptable. For example, a jump server with port 22 open and exposed to the internet might be for intended use.
- **Resolved**: Risk findings for which remediation steps are taken or are planned can be marked as resolved. With the previous example, if the server is planned to be moved behind Zscaler Private Access (ZPA) as a resolution, then it could be marked as resolved. However, if the finding is discovered again in a subsequent scan, then it is marked as Not Verified.
- **Disputed**: If the manual verification of the finding turns out different from the risk finding, the finding can be moved to the Disputed status, indicating that it might be a false positive.

See image.

The Insights Overview dashboard presents data on findings that are in Not Verified and Verified statuses to highlight risks that need to be addressed to eliminate threats and penetration by bad actors into your network. Findings that are in Risk Accepted, Resolved, or Disputed statuses are not presented in the dashboard, as these risks are considered as not requiring any further actions from your security team. However, risks in these statuses can be moved to Not Verified or Verified if they require further examination. To learn more, see [Modifying Finding Status](https://help.zscaler.com/easm/modifying-finding-status).

- **Name**: The name of the asset.
- **Risk Level**: The risk level assigned to the asset.
- **Scan Type**: The type of scan through which the asset was discovered, such as Web, DNS, or Network type scans.
- **Status**: The [status](https://help.zscaler.com/easm/changing-asset-status) of the asset from Approved, Candidate, or Archived.
- **First Seen**: The timestamp when the finding was first detected in the asset.
- **Last Seen**: The timestamp when the finding was last observed in the asset.

You can access detailed information about each asset from the Assets page. To learn more, see [Understanding Asset Details](https://help.zscaler.com/easm/understanding-asset-details).

[Image: Accessing finding details page from list view in EASM]

[Image: Navigating to findings list view from details page in the EASM Admin Portal]

[Image: Finding overview section in EASM showing basic information about the finding]

[Image: Finding status drop-down menu in the finding details page in EASM Admin Portal]

[Image: Finding details tab in EASM Admin Portal showing key information about the finding]

[Image: List of assets impacted by a finding shown in the EASM Admin Portal]

[Image: Creating and linking Jira ticket with EASM finding from the EASM Admin Portal]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/understanding-lookalike-domain-details","lastmod":"2024-11-29T06:06Z","nid":"1508146"} -->
## Understanding Lookalike Domain Details

- Source: https://help.zscaler.com/easm/understanding-lookalike-domain-details
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Insights > Lookalike Domains > Understanding Lookalike Domain Details
- Last modified: 2024-11-29T06:06Z
- Summary: Information on lookalike or phishing domains along with their details populated in EASM which can be analyzed for enforcing threat mitigation controls.

The lookalike domains that are detected for your seed domains are investigated and cataloged on the [Lookalike Domains page](https://help.zscaler.com/easm/about-lookalike-domains) (Insights > Lookalike Domains). This page provides a customizable, tabulated list where you can click each domain entry to access more detailed information and take specific actions. The lookalike domain details consist of contextual information, helping you understand key aspects, such as the original domain forged by the lookalike domain, domain registration details, risk category and risk score, deception tactics used in the domain name, domain detection timeline, and status.

To view comprehensive information about a lookalike domain, click on an entry in the table. A right-side drawer referred to as the Lookalike Domain Details drawer opens. In this drawer, you can access the following information about the lookalike domain:

- **Original Domain**: The legitimate domain mimicked by the lookalike domain.
- **Lookalike Domain Annotation**: A label for the lookalike domain.
- **Risk Category**: The risk categorization of the lookalike domain. Available Risk Categories
- **Risk Score**: A risk score assigned for the lookalike domain.
- **Deception Method**: The deception tactic used in the lookalike domain name to impersonate a legitimate domain. Examples of deception techniques include the use of homograph (i.e., by exploiting similar-looking characters or homoglyphs), substituting letters with numbers, hyphenation, intentional typos, adding, removing, or transposing letters, etc.
- **Lookalike Domain Registrar**: The internet company that was used to register the domain, if available. Popular registrars include GoDaddy, Namecheap, Bluehost, Domain.com, etc.
- **Lookalike Domain Registered**: Indicates whether the domain is registered with a registrar or not.
- **Lookalike Registrant Organization**: An individual or entity that owns the registered domain, if available.
- **Lookalike Registration Expiration**: The domain registration expiration date, if available.
- **First Seen**: The timestamp when the lookalike domain was first identified in a scan.
- **Last Seen**: The timestamp when the lookalike domain was last observed in a scan.
- **Status**: The status assigned to the lookalike domain entry from Not Verified, Verified, Risk Accepted, Resolved, and Disputed. You can modify the status using the drop-down menu as needed. Available Statuses
- **Description**: A description of the lookalike domain, why it is suspicious, and the deception tactics used.

See image.

- **Verified Phishing**: Indicates that the domain is verified to be a phishing site by Zscaler's web risk analyzer service.
- **Registered Lookalike**: Indicates that the domain is registered through an internet company that provides domain registration services (i.e., registrar).
- **Preventative Lookalike**: Indicates that the domain is not registered with a registrar.

- **Not Verified**: All lookalike domains initially detected by EASM for your legitimate seed domains are automatically tagged with the label "Not Verified".
- **Verified**: Lookalike domains are manually investigated and verified for risks. An example could be a high-risk domain that is verified to be a phishing site.
- **Risk Accepted**: Represents that the risk is deemed acceptable. An example could be a domain that is not registered yet and can be put on the watch list.
- **Resolved**: Lookalike domains for which remediation steps are taken or are planned can be marked as resolved. For example, if a fake domain is taken offline or suspended by the registrar after reporting and the threat is eliminated, it can be marked as resolved. However, if the lookalike domain is discovered again in a subsequent scan, then it is marked as "Not Verified".
- **Disputed**: If the manual verification of a lookalike domain turns out differently from the original detection, the lookalike domain can be moved to the Disputed status, indicating that it might be a false positive.

See image.

[Image: Lookalike domain details page showing key information in the EASM Admin Portal]

[Image: Lookalike domain status change in the EASM Admin Portal]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/easm/what-zscaler-easm","lastmod":"2025-01-06T23:56Z","nid":"1503636"} -->
## What Is Zscaler EASM?

- Source: https://help.zscaler.com/easm/what-zscaler-easm
- Product: External Attack Surface Management
- Path: External Attack Surface Management Help > Getting Started > What Is Zscaler EASM?
- Last modified: 2025-01-06T23:56Z
- Summary: Information on Zscaler External Attack Surface Management (EASM), its features, benefits, and use cases for securing internet-facing assets.

In today's digital landscape, organizations face an ever-expanding attack surface due to rapid cloud adoption, the proliferation of shadow IT, and the continuous evolution of cyber threats. Zscaler External Attack Surface Management (EASM) addresses these challenges to help organizations gain visibility into and protect their internet-facing digital assets.

External Attack Surface Management refers to the continuous discovery, inventory, classification, and monitoring of an organization's digital assets that are exposed to the internet. These assets include domains, IP addresses, subdomains, SSL/TLS certificates, and more. EASM tools are crucial because they provide a real-time view of the external attack surface, helping organizations identify and mitigate vulnerabilities before they can be exploited by malicious actors.

Zscaler EASM distinguishes itself by integrating advanced scanning techniques and intelligence gathering with Zscaler's Zero Trust Exchange (ZTE) platform. This integration allows the tool to not only identify exposed assets but also prioritize vulnerabilities based on the likelihood of exploitation and the potential impact on the organization.

## Key Features and Benefits

The key features and benefits offered by EASM for managing and securing your external attack surface are as follows:

- **Comprehensive Asset Discovery**: EASM uses both passive and active scanning methods to continuously discover and inventory all internet-facing assets. This includes not only known assets but also forgotten or unknown assets in your digital infrastructure that might have been overlooked.
- **Risk-Based Prioritization**: Unlike traditional vulnerability management tools that focus solely on severity, EASM employs a risk-based approach. It considers factors such as exploit likelihood, derived from sources like the CISA KEV catalog, to prioritize remediation efforts.
- **Real-Time Monitoring**: EASM continuously monitors the discovered assets for changes or new vulnerabilities, providing real-time alerts to security teams. This proactive approach ensures that organizations can respond swiftly to emerging threats.
- **Actionable Insights**: EASM not only identifies vulnerabilities but also provides detailed remediation guidance. This includes suggestions for mitigating risks associated with misconfigurations, outdated software, and other security issues.

## EASM Use Cases

The following use cases highlight how EASM empowers organizations in different scenarios to enhance their security posture:

- **Security Posture Management**: By providing a complete view of the external attack surface, EASM helps organizations manage their security posture effectively, ensuring that all internet-facing assets are secure and compliant.
- **M&A Diligence**: During mergers and acquisitions, EASM can be used to assess the security posture of the target company's digital footprint, identifying any potential risks that need to be addressed.
- **Continuous Compliance Monitoring**: EASM supports compliance efforts by continuously monitoring and reporting on the organization's external assets, helping to meet regulatory requirements.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/identity-protection/about-alerts","lastmod":"2026-11-11T08:40Z","nid":"1538787"} -->
## About Alerts

- Source: https://help.zscaler.com/identity-protection/about-alerts
- Product: Identity Protection
- Path: Identity Protection Help > Alerts > About Alerts
- Last modified: 2026-11-11T08:40Z
- Summary: Information on how the Alerts page in Identity Protection helps you monitor alert activity.

Alerts are triggered to notify you about anomalous activities related to identities. Alerts provide details about the detected activity, associated user or entity, and the risk level. Alerts for similar kinds of anomalous activities are correlated and grouped into incidents to help security teams investigate potential threats and remediate issues. Alerts aggregate data from different sources such as [ITDR Change Detection AD](https://help.zscaler.com/itdr/about-active-directory-change-detection) and [ITDR Change Detection Entra](https://help.zscaler.com/itdr/about-entra-id-change-detection).

Alerts provide the following benefits and enable you to:

- Review alerts aggregated from different sources to get in-depth insights about identity-related threats across your organization.
- Review the alert details and remediate the issues.

## About the Alerts Page

On the Alerts page (Identities > Alerts), you can do the following:

1. Select from system-saved views or [views you previously saved](https://help.zscaler.com/identity-protection/managing-saved-views).
2. Search for an alert.
3. [Save the current view](https://help.zscaler.com/identity-protection/managing-saved-views).
4. [Filter](https://help.zscaler.com/identity-protection/using-filters) the alert information.
5. View the number of alerts triggered for each integrated product (e.g., Okta, Gmail).
6. View the distribution of alerts across different severity score ranges, and identify the overall risk level to prioritize high severity alerts and remediate the issues.
7. View the number of alerts detected, the number of incidents created by grouping similar types of alerts, and the number of active incidents. This overview depicts the alert volume versus the actual investigated incidents.
8. Select alerts from the list, and click **Update**to change the settings.
  - See instructions.
9. Select similar alerts from the list, and click **Create Incident**to create a new incident from the selected alerts.
  - See instructions.
10. Group the alerts by category (**Alert First Seen**, **Alert Last Seen**, **Alert Tags**,etc.).
11. Refresh the alerts table to reflect the most current information.
12. Export the list of alerts and their associated details as a CSV file.
13. [Modify the columns displayed in the table](https://help.zscaler.com/unified/managing-table-columns).
14. View the list of alerts. For each alert, you can see: Click the alert row to [view its details](https://help.zscaler.com/identity-protection/viewing-managing-alerts).
  - **ID**: The unique identifier of the alert.
  - **Severity**: The severity level of the alert (**Critical**, **High**, **Low**, **Medium**, or **None**).
  - **Severity Score**: The severity score of the alert.
  - **Title**: The title of the alert.
  - **Created**: The date the alert was created.
  - **Sources**: The source of the alert (alerts triggered by Zscaler have the Zscaler logo).
  - **Tactic**: The MITRE ATT&CK tactic for which the alert is triggered.
  - **Technique**: The MITRE ATT&CK technique for which the alert is triggered.

[Image: The Alerts page in Identity Protection]

1. **Severity**: Select the severity level for the alert (**Critical**, **High**, **Low**, **Medium**, or **None**).
2. **Status**: Select the status for the alert (**Discovered**, **Acknowledged**, **Remediated**or**Confirmed**).
3. **Title**: Enter a title for the alert.
4. **Verdict**: Select the inference for the alert (**Benign**, **False Positive**, **Inconclusive**, **Malicious, Suspicious**, or **True Positive**).
5. Click **Save**. See image.

In the **Create Incident from Alerts** window:

1. **Severity**: Select the severity level for an incident (**Critical**, **High**, **Low**, **Medium**, or **None**).
2. **Status**: Select the status for an incident (**New**, **Acknowledged**, **Remediated**, **Pending Remediation,** or **Closed**).
3. **Title**: Enter a title for the incident.
4. **Verdict**: Select the inference for the incident (**Benign**, **False Positive**, **Inconclusive**, **Malicious, Suspicious**, or **True Positive**).
5. Click **Create Incident**. See image.

[Image: Update Alerts]

[Image: Create Incident from Alerts window]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/identity-protection/about-identity-findings","lastmod":"2026-05-17T07:06Z","nid":"1538792"} -->
## About Identity Findings

- Source: https://help.zscaler.com/identity-protection/about-identity-findings
- Product: Identity Protection
- Path: Identity Protection Help > Identity Findings > About Identity Findings
- Last modified: 2026-05-17T07:06Z
- Summary: Information about identity findings in Identity Protection.

Identity Findings provide visibility into identity-related security issues detected across connected identity providers and directories. These findings highlight misconfigurations, insecure authentication methods, exposed credentials, and other identity risks that attackers could exploit. Security teams can review the security risks and prioritize remediation based on severity.

Identity Findings provides the following benefits and enables you to:

- Identify identity-related security risks such as exposed credentials, insecure authentication methods, and misconfigured settings.
- Prioritize remediation based on severity.
- Monitor identity security posture over time using severity trends and distribution insights.
- Investigate affected identity entities such as users, groups, or applications associated with each finding.
- Understand potential attack paths through mapped adversary tactics and techniques associated with identity risks.

## About the Identity Findings Page

On the Identity Findings page (Identities > Identity Findings), you can do the following:

1. [Filter identity findings based on different parameters](https://help.zscaler.com/identity-protection/using-filters) (e.g., **Title**, **Tenant Name**, and **MITRE ATT&CK ID**).
2. Search for an identity finding based on keywords.
3. View the summary of identity findings in the following widgets:
  - **Identity Findings Severity Over Time**: Displays the trend of identity findings across severity levels (**Critical**, **High**, **Medium**, or **Low**) over a period of time.
  - **Identity Findings Severity**: Displays the distribution of identity findings by severity level (**Critical**, **High**, **Medium**, or **Low**).
4. View the list of identity findings across tenants of identity providers and directories. For each finding, you can see:
  - **ID:**The unique identifier for the identity finding.
  - **Severity Score**: The risk level of the finding based on the severity score.
  - **Title**: The title of the finding.
  - **Tenant**: The tenant where the finding was detected.
  - **Affected Entities**: The count and type of the impacted entities.
  - **Vulnerability Exploit Ease**: How easily an attacker can exploit the vulnerability based on required skills, conditions, and available tools.
  - **Techniques**: The relevant MITRE techniques associated with the risk.
  - **Last Seen**: When the finding was first and most recently detected.
  - **Vulnerability Remediate Ease**: How easily the vulnerability can be fixed based on required effort, changes, and potential impact on systems and operations.
5. Group the list of identity findings based on specific parameters (e.g., **Identity Finding ID**, **Identity Finding First Seen**, **Identity Finding Last Seen**).
6. Refresh the data in the identity findings list.
7. Export the identity findings list as a CSV file.
8. Customize the identity findings list by including or excluding specific columns.
9. [View detailed information for each identity finding](https://help.zscaler.com/identity-protection/viewing-identity-finding-details).
10. Display a different page of the identity findings list.

[Image: About the Identity Findings page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/identity-protection/about-remediation-dashboard","lastmod":"2026-10-06T10:07Z","nid":"1545650"} -->
## About the Remediation Dashboard

- Source: https://help.zscaler.com/identity-protection/about-remediation-dashboard
- Product: Identity Protection
- Path: Identity Protection Help > Analytics > About the Remediation Dashboard
- Last modified: 2026-10-06T10:07Z
- Summary: Information on the Remediation dashboard in Identity Protection.

The Remediation dashboard in Identity Protection provides insights into critical identity risks such as insecure account management, credential exposure, etc. You can view metrics related to severity distribution, exploitability, remediation ease, and findings across tenant, type, and identities. This helps security teams to assess the risks, prioritize recurring issues, and remediate quickly.

The Remediation dashboard provides the following benefits and enables you to:

- Have consolidated visibility into identity risks across tenants, categories, and user types.
- Prioritize vulnerabilities based on exploit and remediation ease.
- Strengthen security posture with actionable insights, including configuration changes, privilege adjustments, and alternative control applications.

## About the Remediation Dashboard

On the Remediation dashboard (Identities > Remediation), you can do the following:

1. [Apply filters](https://help.zscaler.com/unified/using-filters) to view specific data and [save a view](https://help.zscaler.com/unified/creating-managing-saved-views).
2. Click the **Export** icon to download the data as a PDF.
3. View statistics of critical findings in the following widgets:
  - Statistics
  - Critical Findings By Tenant
  - Critical Findings By Type
  - Critical Findings By Remediation Ease
  - Critical Findings By Exploit Ease
  - Critical Findings By Admin
  - Findings By User Type
  - Admin Related Critical Findings By Exploit Ease

View the total critical findings that can be easily exploited and remediated, and newly detected critical findings.

See image.

[Image: Critical identity findings overview]

View the distribution of identity risks across tenants in a bar chart. Each bar represents tenants and the number of critical findings detected.

See image.

[Image: Critical findings distribution across tenants]

View the identity risks categorized by vulnerability type, such as insecure password and group management, weak authentication measures, insecure permissions, etc.

See image.

[Image: Critical findings based on type]

View the identity risks based on the effort required to fix them. The donut chart divides critical findings into easy, moderate, and difficult. This breakdown helps you understand both the scale of critical issues and the effort required to address them.

The chart shows the proportion of findings in each category, while the table lists vulnerabilities, such as exposed passwords, legacy authentication, or missing MFA, along with their remediation ease.

See image.

[Image: Critical findings based on remediation ease and vulnerability]

View identity vulnerabilities based on how easily an attacker can exploit them. The donut chart divides critical findings into exploitable levels, such as easy, moderate, and difficult. The chart shows the distribution across these categories, while the table lists specific vulnerabilities, such as excessive access groups, exposed passwords, or legacy authentication, along with their exploit ease rating. Easily exploitable represents the highest risk because these findings require minimal attacker effort, where difficulty demands more advanced attack techniques.

See image.

View the distribution of critical identity findings across different categories of users. The donut chart provides a quick visual breakdown of internal users, external users, and other identities, with the total number of findings displayed at the center.

See image.

[Image: Critical findings based on exploit ease and severity]

View the identity vulnerabilities associated with administrative accounts. The donut chart shows the proportion of admin accounts with active critical findings, indicating risk spread. The table breaks down the type of vulnerabilities detected, such as weak authentication measures, insecure permissions, privilege management issues, etc.

See image.

[Image: Critical findings based on admin account and vulnerability]

[Image: Remediation Dashboard with critical findings, filters, downloads, and widgets]

[Image: Critical findings based on user type]

View vulnerabilities associated with administrative accounts, indicating ease level of attack and number of active critical findings. The table helps security teams identify which admin-related risks are most susceptible to attack by categorizing issues into exploitability levels, such as Easy or Moderate, and pairing them with severity and counts.

See image.

[Image: Critical findings for admins based on exploit ease]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/identity-protection/about-tenants","lastmod":"2026-10-02T21:06Z","nid":"1538950"} -->
## About Tenants

- Source: https://help.zscaler.com/identity-protection/about-tenants
- Product: Identity Protection
- Path: Identity Protection Help > Tenants > About Tenants
- Last modified: 2026-10-02T21:06Z
- Summary: Information on how the Tenants page helps you monitor a tenant's activity in Identity Protection.

You can view a consolidated list of tenant accounts and their identities on the Tenants page. You can also review the [identity findings](https://help.zscaler.com/identity-protection/about-identity-findings) for each tenant and the total number of critical or high-severity findings so that you can take the necessary action. Only tenants in an active state are displayed on the Tenants page.

Managing tenants provides the following benefits and enables you to:

- Identify high-risk tenants and impacted identities.
- View tenant details and identity findings for each tenant.

## About the Tenants Page

On the Tenants page (Identities > Tenants), you can do the following:

1. Select from system-saved views or [views you previously saved](https://help.zscaler.com/identity-protection/managing-saved-views).
2. Search for a tenant.
3. [Save the current view](https://help.zscaler.com/identity-protection/managing-saved-views).
4. [Apply filters](https://help.zscaler.com/unified/using-filters) to view specific information.
5. View the number of tenants grouped by severity level (e.g., **Critical**, **High**, **Medium**, and **Low**).
6. View the total identity findings across all tenants.
7. View the total active identity providers with identity findings.
8. Group tenants by category (e.g., **Tenant First Seen**, **Tenant Last Seen**, **Tenant Tags**, etc).
9. Refresh the table to reflect the most current information.
10. Export the list of tenants and their associated details as a CSV file.
11. [Modify the columns displayed in the table](https://help.zscaler.com/unified/managing-table-columns).
12. View the list of tenants. Click a tenant to [view detailed information](https://help.zscaler.com/identity-protection/viewing-tenant-details). For each tenant in the list, you can see:
  - **ID**: The unique identifier of the tenant.
  - **Name**: The name of the tenant.
  - **Severity Score**: The severity score of the tenant.
  - **Total Identity Findings**: The total number of critical, high, medium, and low identity findings for the tenant.
  - **Sources**: The source of the identity finding (e.g., **ITDR Change Detection AD**, **ITDR Domains AD**, etc.).
  - **Last Seen**: The date of the most recent activity.
  - **State**: The state of the tenant's account (**Active**or **Inactive**).
  - **Identity Provider**: The identity provider configured for the tenant (e.g., **AD**, **Entra ID**, etc.).
  - **Next Scan**: The date and time of the next scan for a data sync.

[Image: Tenants page in the Identities app.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/identity-protection/managing-itdr-configurations","lastmod":"2026-09-07T03:55Z","nid":"1538791"} -->
## Managing ITDR Configurations

- Source: https://help.zscaler.com/identity-protection/managing-itdr-configurations
- Product: Identity Protection
- Path: Identity Protection Help > Managing ITDR Configurations
- Last modified: 2026-09-07T03:55Z
- Summary: How to manage ITDR Configurations from the Zscaler Security Operations (SecOps) platform.

You can access the ITDR settings for Identity Protection within the Zscaler Security Operations (SecOps) platform (Identities > ITDR Config). While the ITDR Config page is available on the SecOps platform, the detailed configuration is managed in the legacy Zscaler ITDR Admin Portal.

The ITDR Config page is organized into the following sections:

- ITDR Manage
- ITDR Settings
- Endpoint Settings
- Server Agent Settings

Configure identity scans and policies for posture, change detection, credential exposure, and identity threats across AD, Entra ID, and Okta.

- **Active Directory (AD) Posture Scan**: You can configure AD posture scans by choosing attributes, selecting domain controllers, defining scan timeouts, and running scans on demand. To learn more, see [About Active Directory Posture Scan](https://help.zscaler.com/itdr/about-active-directory-posture-scan).
- **Active Directory Privileged Account Tracking**: Track high-risk AD accounts by defining which privileged users to monitor for misuse and threats. This enables monitoring of sensitive accounts to detect suspicious activity or privilege abuse. To learn more, see [About Active Directory Privileged Account Tracking](https://help.zscaler.com/itdr/about-active-directory-privileged-account-tracking).
- **Endpoint Credential Exposure Scan**: Scan endpoints for exposed credentials and secrets to uncover theft and privilege-escalation risks. This feature strengthens detection of credential harvesting from user systems. To learn more, see [About Endpoint Credential Exposure Scan](https://help.zscaler.com/itdr/about-endpoint-credential-exposure-scan).
- **Entra ID Posture Scan**: Connect Entra ID tenants, deploy scanners, and run posture checks on identities and configurations. This provides visibility into misconfigurations and risky identity settings within Entra ID environments. To learn more, see [About Entra ID Posture Scan](https://help.zscaler.com/itdr/about-entra-id-posture-scan).
- **Threat Detection Policies**: Configure and tune threat detection policies to monitor identity attacks, define detection scope, evaluate findings, and protect Active Directory. These policies determine how identity threats are identified and evaluated across the environment. To learn more, see [About Threat Detection Policies](https://help.zscaler.com/itdr/about-threat-detection-policies).
- **Okta**: Integrate with Okta to enrich the identity metadata, identify real-time changes to an Okta identity, and perform actions on an Okta identity like activate user, suspend user, clear user sessions, etc. To learn more, see [Integrating with Okta](https://help.zscaler.com/itdr/integrating-itdr-okta).
- **Active Directory Change Detection**: Configure and manage AD change detection policies to monitor critical directory changes and trigger security alerts. This helps track risky modifications in AD objects and configurations. To learn more, see [About Active Directory Change Detection Policies](https://help.zscaler.com/itdr/about-active-directory-change-detection-policies).
- **Entra Change Detection**: Configure Entra ID change detection policies to track critical directory changes, apply custom rules, and trigger alerts on risky activities. This provides real-time visibility into high-impact changes within Entra ID. To learn more, see [About Entra ID Change Detection Policies](https://help.zscaler.com/itdr/about-entra-id-change-detection-policies).

You can use the ITDR Settings section to configure safelists for AD and Entra ID issues and objects. Safelists allow you to exclude known, trusted, or accepted issues and objects from being accounted for risk scores and reduce alert noise.

- **Active Directory Issue Safelist:** Exclude known, accepted AD issues from posture scans and alerts. To learn more, see [About the Active Directory Issue Safelist](https://help.zscaler.com/itdr/about-active-directory-issue-safelist).
- **Active Directory Object Safelist**: Exclude trusted AD objects from identity issues, alerts, and posture findings. To learn more, see [About the Active Directory Object Safelist](https://help.zscaler.com/itdr/about-active-directory-object-safelist).
- **Active Directory Change Detection Issue Safelist**: Add, view, and manage safelisted change-detection issues to suppress expected alerts and focus on real identity risks. To learn more, see [Adding a Change Detection Issue to the Safelist](https://help.zscaler.com/itdr/adding-change-detection-issue-safelist).
- **Active Directory Change Detection Object Safelist**: Exclude specific AD objects from change detection issues to reduce alert noise. To learn more, see [About the AD Change Detection Object Safelist](https://help.zscaler.com/itdr/about-ad-change-detection-object-safelist).
- **Entra ID Issue Safelist**: Suppress known Entra ID findings so change detection focuses on relevant identity risks. To learn more, see [About the Entra ID Issue Safelist](https://help.zscaler.com/itdr/about-entra-id-issue-safelist).
- **Entra ID Object Safelist**: Exclude known safe Entra ID objects from detection to reduce false positives. To learn more, see [About the Entra ID Object Safelist](https://help.zscaler.com/itdr/about-entra-id-object-safelist).
- **Entra ID Change Detection Issue Safelist:** Suppress alerts for known Entra ID change-detection issues while maintaining visibility into real threats. To learn more, see [About the Entra ID Change Detection Issue Safelist](https://help.zscaler.com/itdr/about-entra-id-change-detection-issue-safelist).
- **Entra ID Change Detection Object Safelist**: Exclude trusted objects from Entra ID change detection so expected changes do not trigger issues. To learn more, see [About the Entra ID Change Detection Object Safelist](https://help.zscaler.com/itdr/about-entra-id-change-detection-object-safelist).

You can use the Endpoint Settings section to configure and control endpoint agents, monitor user systems, run targeted scans, and detect identity threats.

- Agents: Monitor and manage all endpoint agents. You can view device details, check policy status, review logs, and take action directly when needed.
- Agent Configuration: Customize how agents behave by renaming services, adding descriptions, automatically cleaning up duplicates. This improves manageability of deployed agents.
- Agent Update Groups: Control agent updates by, grouping endpoints, rolling out updates in phases, tracking update progress, and exporting update details. This allows controlled and phased deployment of endpoint agent updates.

To learn more, see [About Endpoint Settings](https://help.zscaler.com/itdr/about-endpoint-settings).

You can use the Server Agent Settings section to configure and control server agents, manage domain settings, monitor authentication activity, and detect identity threats.

- **Domains**: Manage domains and controllers to track domain health, monitor logons, identify weak or compromised passwords. This provides centralized visibility into domain-level identity security.
- **Agents**: Monitor and manage server agents. You can view system's status, review policies and logs, take action directly when needed.
- **Agent Update Groups**: Control server agent updates by grouping servers, managing phased rollouts, monitoring update status, etc.
- **Configuration**: Configure server agents to detect weak passwords, set custom keywords, simulate attacks, strengthen password security locally. This enhances detection capabilities within domain infrastructure.

To learn more, see [About Server Agent Settings](https://help.zscaler.com/itdr/about-server-agent-settings).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/identity-protection/release-upgrade-summary-2026","lastmod":"2026-11-10T09:55Z","nid":"1539537"} -->
## Release Upgrade Summary (2026)

- Source: https://help.zscaler.com/identity-protection/release-upgrade-summary-2026
- Product: Identity Protection
- Path: Identity Protection Help > Release Notes > Release Upgrade Summary (2026)
- Last modified: 2026-11-10T09:55Z
- Summary: Identity Protection Release Upgrade Summary for service updates deployed in 2026.

This article provides a summary of all new features and enhancements for Identity Protection.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/identity-protection/step-step-configuration-guide-identity-protection","lastmod":"2026-12-10T06:06Z","nid":"1543189"} -->
## Step-by-Step Configuration Guide for Identity Protection

- Source: https://help.zscaler.com/identity-protection/step-step-configuration-guide-identity-protection
- Product: Identity Protection
- Path: Identity Protection Help > Step-by-Step Configuration Guide for Identity Protection
- Last modified: 2026-12-10T06:06Z
- Summary: How to configure Identity Protection, set up identity scans, and configure threat detection.

This guide explains the configuration steps that you need to complete to begin using Identity Protection for your organization.

Before you begin configuring Identity Protection, Zscaler recommends reading the following articles:

- [What Is Identity Protection?](https://help.zscaler.com/identity-protection/what-identity-protection)
- [Understanding Identity Protection Architecture](https://help.zscaler.com/identity-protection/understanding-identity-protection-architecture)
- [What Is the Agentic Security Operations Platform?](https://help.zscaler.com/unified/what-security-operations-platform)
- [MITRE ATT&CK Overview](https://attack.mitre.org/)

## Configuring Identity Protection

To configure Identity Protection, complete the following steps:

- Step 1: Set Up Your Account
- Step 2: Configure Users & Roles
- Step 3: Assess the Security Threats
- Step 4: Monitor Threats Using Dashboards and Reports
- Step 5: Remediate Identity Risks

After your organization is provisioned for the Agentic Security Operations Platform (SecOps Platform), you will receive an email at your registered email address with a username and password to sign in to the Agentic SecOps Platform Admin Portal. To learn more, see [Signing In to the Agentic Security Operations Platform Admin Portal](https://help.zscaler.com/unified/signing-security-operations-platform-admin-portal).

Add users and assign roles to control their level of access to the SecOps Platform. To learn more, see [User Management](https://help.zscaler.com/unified/getting-started-security-operations-platform/security-operations-platform-administration/account-management/user-management).

Identity Protection includes comprehensive charts, tables, and graphs that provide visibility into the identity threats in your organization. You can use the interconnected data points to easily switch from macro to micro views, and drill down to view granular details (e.g., click identity findings on the dashboard to show the identity details).

Use the following basic workflow to assess threat risks:

- a. Evaluate overall findings.
- b. View a list of users.
- c. View a list of tenants.
- d. Assess identity‑related security risks.
- e. Review the alerts associated with identity findings.

The[Findings Overview](https://help.zscaler.com/identity-protection/viewing-overview-dashboard) dashboard provides a high-level view of the identity findings and their overall security posture in your organization. Findings are categorized by severity, type, affected tenants, identity providers, remediation ease, exploitability, and impacted assets. This helps security teams prioritize the most critical and easily exploitable findings and remediate them immediately.

View a list of users, their identity types, and the total number of critical or high-severity findings to take the necessary action. To learn more, see [About Users in the Agentic Security Operations Platform](https://help.zscaler.com/unified/about-users-security-operations-platform).

View a list of tenant accounts and the total identity findings with their severity levels for all active tenants. To learn more, see [About Tenants](https://help.zscaler.com/identity-protection/about-tenants).

View a list of identity-related security issues detected across connected identity sources, such as Active Directory or Entra ID. These findings help you analyze misconfigurations, exposed credentials, and other risks. To learn more, see [About Identity Findings](https://help.zscaler.com/identity-protection/about-identity-findings).

View alerts from all source applications on the Alerts page. To learn more, see [About Alerts](https://help.zscaler.com/identity-protection/about-alerts).

After you've examined the identity data, you can set up custom [dashboards and reports](https://help.zscaler.com/unified/getting-started-security-operations-platform/security-operations-platform-analytics) to better analyze threat data in your organization.

View the identity findings categorized by tenant, admins, user types, ease of remediation, etc. To learn more, see [About the Remediation Dashboard](https://help.zscaler.com/identity-protection/viewing-remediation-dashboard).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/identity-protection/understanding-identity-protection-architecture","lastmod":"2026-08-30T23:24Z","nid":"1539481"} -->
## Understanding Identity Protection Architecture

- Source: https://help.zscaler.com/identity-protection/understanding-identity-protection-architecture
- Product: Identity Protection
- Path: Identity Protection Help > Understanding Identity Protection Architecture
- Last modified: 2026-08-30T23:24Z
- Summary: Information about the Identity Protection architecture.

Identity Protection is an effective identity threat detection and response solution (ITDR) integrated with the Zscaler Security Operations (SecOps) platform. Identity Protection protects users with continuous visibility into identity misconfigurations, risky permissions, and exposed credentials. It detects and stops identity-based attacks such as credential theft, multi-factor authentication bypass, privilege escalation, etc

The Identity Protection architecture includes the following key components:

[Image: Identity Protection Architecture]

- **Identities App**: Built into the SecOps platform and serves as the central point of management and analysis for the Identity Protection service. To learn more, see [What Is Identity Protection?](https://help.zscaler.com/identity-protection/what-identity-protection)
- **ITDR Connector**: The data connector that serves as the source stream from the ITDR solution to the data fabric.
- **Data Fabric Cluster**: The entire data fabric cluster responsible for processing raw data from various sources.
- **Zscaler Zero Trust Exchange (ZTE)**: Identity Protection leverages the ZTE platform to mitigate risk with access policy controls that block compromised users when an identity attack is detected. Integration with Internet & SaaS (ZIA) and Private Access (ZPA) provides better visibility, enrichment, and containment capabilities.
- **Identity Posture Scan**: Identity Protection provides the ability to assess identity infrastructures, such as Active Directory (AD), Entra ID, Okta, etc. to obtain a comprehensive view of your identity posture, risky identities, misconfigurations, and vulnerabilities. A MITRE ATT&CK mapping helps you locate blind spots, prioritize where to focus, and remediate risks.
  - **AD Posture Scan**: You can configure an AD scan by specifying the AD domain you want to assess. For assessing the AD domain, Zscaler Client Connector must be installed on a domain-joined Windows machine. Identity Protection audits an AD domain by running LDAP queries to build a map of schema, users, computers, OUs, and other objects in your identity store. It then runs checks against these objects to find misconfigurations and vulnerabilities that exist in your AD domains. After the assessment is complete, the results are available in the Identities app. To learn more, see [About Identity Findings](https://help.zscaler.com/identity-protection/about-identity-findings) and [About Active Directory Posture Scan](https://help.zscaler.com/itdr/about-active-directory-posture).
  - **Entra ID Posture Scan**: You can connect your organization's Entra ID tenants with Identity Protection to assess the posture of your Entra ID. The posture checks for Entra ID include identifying misconfigurations and potential risks across Entra ID users, service principals, and roles. Identity Protection uses a deployment script to set up all necessary resources such as resource group, app, storage account, service principal, etc. in the Entra ID tenant. Diagnostic settings are also enabled by the deployment script to enable change detection using logs. The audit logs are analyzed, and the results are available in the Identities app. To learn more, see [About Identity Findings](https://help.zscaler.com/identity-protection/about-identity-findings) and [About Entra ID Posture Scan](https://help.zscaler.com/itdr/about-entra-id-posture-scan).
  - **Okta Integration**: Identity Protection integrates with Okta to enrich the identity metadata, identify real-time changes on an Okta identity, and perform actions on an Okta identity like activate user, suspend user, clear user sessions, etc. To learn more, see [Integrating ITDR with Okta](https://help.zscaler.com/itdr/integrating-itdr-okta).
- **Identity Change Detection**: After you have visibility of your identity attack surface, you can build identity hygiene. Identity Protection provides real-time monitoring of critical changes in your AD domains and Entra ID tenants that introduce new risks and open pathways for attackers to escalate privileges and move laterally. In addition to real-time alerting, you also get remediation guidance in the form of video tutorials, commands, and scripts that can be used to resolve issues. To learn more, see [About Active Directory Change Detection](https://help.zscaler.com/itdr/about-active-directory-change-detection) and [About Entra ID Change Detection](https://help.zscaler.com/itdr/about-entra-id-change-detection).
- **Credential Exposure Scan**: Identity Protection scans endpoints to check for risky identity material, such as usernames, passwords, API keys, SSH keys, certificate files, and other credentials stored locally on endpoints. In post-compromise scenarios, the presence of such credentials on an endpoint is a critical source of risk and enables adversaries to escalate privileges and access sensitive data and applications. The exploitation of these local credentials has been observed in several publicly reported breaches. Visibility into these credentials presents an opportunity to clean them up and enforce policies for securely storing them, thereby reducing the post-compromise attack surface available to an adversary. To learn more, see [About Endpoint Credential Exposure Scan](https://help.zscaler.com/itdr/about-endpoint-credential-exposure-scan).
- **Identity Threat Detection**: Identity Protection has a threat detection capability that alerts security teams and threat hunters of malicious activities directed toward potentially malicious misuse and theft of identities. Identity threat detection is enabled as an endpoint policy on designated machines with Zscaler Client Connector installed. Security teams can enable detectors (DCSync, DCShadow, Kerberoasting, etc.) via policies on designated endpoints. If a pattern is noticed, Zscaler Client Connector sends signals to Identity Protection indicating that a threat has been detected. Identity Protection enriches the threat signal with information relevant to the security team to perform an investigation. The security team can configure orchestration capabilities to perform automated actions. To learn more, see [About Threat Detection Policies](https://help.zscaler.com/itdr/about-threat-detection-policies).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/identity-protection/viewing-identity-finding-details","lastmod":"2026-05-17T07:06Z","nid":"1538793"} -->
## Viewing Identity Finding Details

- Source: https://help.zscaler.com/identity-protection/viewing-identity-finding-details
- Product: Identity Protection
- Path: Identity Protection Help > Identity Findings > Viewing Identity Finding Details
- Last modified: 2026-05-17T07:06Z
- Summary: How to view details of identity findings.

You can view detailed information about identity security risks detected in your environment on the Identity Findings page. These findings help security teams identify misconfigurations, exposed credentials, and other identity-related risks across connected identity sources such as Active Directory or Entra ID. Each identity finding includes contextual information such as the risk description, severity, affected tenants, MITRE ATT&CK mapping, and recommended remediation steps. This information helps you quickly understand the potential impact and take appropriate action to mitigate the risk.

To access detailed identity finding information:

1. In the Zscaler Security Operations (SecOps) platform, go to **Identities**>**Identity Findings**. See image.
2. On the **Identity Findings**page, click an identity finding to view its details. The identity finding details drawer appears.
3. In the identity finding details drawer, you can access the following tabs:
  - Details
  - Affected Identities
  - Affected Tenants
  - Remediation

The Details tab provides an overview of the identity risk and its security context, helping you to review and decide which identity environments require investigation and remediation.

This section typically includes:

- **Identity Finding**: The name of the detected identity risk.
- **Last Seen**: When the finding was first and most recently detected.
- **Tactics**: The relevant MITRE tactic associated with the risk.
- **Type of Risk**: The classification of the detected issue.
- **Techniques**: The relevant MITRE techniques associated with the risk.
- **Vulnerability Exploit Ease**: Indicates how easily an attacker can exploit the vulnerability based on required skills, conditions, and available tools.
- **Sub Techniques**: The relevant MITRE sub-techniques associated with the risk.
- **Vulnerability Remediate** **Ease**: Indicates how easily the vulnerability can be fixed based on required effort, changes, and potential impact on systems and operations.
- **Sources**: The identity systems where the risk was detected (e.g., Active Directory or Entra ID).

In addition, you can view details about the type of finding, its impact, and related reference documentation.

See image.

The Affected Identities tab lists all identities impacted by the finding. You can review and decide which identity requires investigation and remediation.

You can also apply filters, download the list of tenants as a CSV file, or customize the columns displayed in the table.

See image.

The Affected Tenants tab lists all tenants or identity environments impacted by the finding. You can review and decide which identity environments require investigation and remediation.

You can also apply filters, download the list of tenants as a CSV file, or customize the columns displayed in the table.

See image.

The Remediation tab provides recommended steps to resolve the detected issue. Depending on the environment and configuration, the remediation guidance can include actions or a remediation workflow that helps you to understand the recommended steps to address the detected identity risk. The workflow guides you through possible actions, such as evaluating whether the configuration is required, implementing alternative security controls, removing insecure configurations, or applying appropriate mitigations.

See image.

For each action, you can view detailed information, including videos, script, etc. to accomplish the action.

See image.

If the configuration cannot be changed immediately, admins can choose to safelist the finding after evaluating the associated risk.

See image.

[Image: Identity Findings page with the navigation highlighted]

[Image: Viewing the Details tab]

[Image: Viewing Affected Identities tab]

[Image: Viewing the Affected Tenants tab]

[Image: Viewing the Remediation tab]

[Image: Viewing various remediation steps]

[Image: Adding an object to safelist]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/identity-protection/viewing-managing-alerts","lastmod":"2026-12-10T06:06Z","nid":"1540824"} -->
## Viewing & Managing Alerts

- Source: https://help.zscaler.com/identity-protection/viewing-managing-alerts
- Product: Identity Protection
- Path: Identity Protection Help > Alerts > Viewing & Managing Alerts
- Last modified: 2026-12-10T06:06Z
- Summary: How to view detailed alerts information in Identity Protection.

You can analyze [alerts in Identity Protection](https://help.zscaler.com/identity-protection/about-alerts) by viewing the detailed information about each alert. This helps security teams understand the associated tactics and techniques, related incidents, and impacted users or assets, and take the necessary remediation.

To view the alert details:

1. In the [Agentic SecOps Platform Admin Portal](https://help.zscaler.com/unified/signing-security-operations-platform-admin-portal#navigating-secops-platform), click **Identities**.
2. In the left-side navigation, click **Alerts**. The **Alerts**page appears.
3. Click the alert you want to view. See image. A drawer appears with the following details and tabs:
  - Top Panel
  - Details
  - Entities
  - Related Incidents
4. Click **Apply Changes**, or close the drawer.

In the top panel of the alert drawer, you can view:

- **Name**: The name of the alert.
- **First Seen**: The date and time when the alert was first seen.
- **Last Seen**: The date and time when the alert was last seen.
- **Alert ID**: The ID of the alert.
- **Risk Score**: The alert's severity level and severity score. By default, it reflects the highest severity score among the findings detected on the asset.

Additionally, you can perform the following actions:

- **Copy**icon: Copy a shareable link to the alert.
- **Expand**icon: Expand the alert's drawer to full screen.
- **Close**icon: Close the alert drawer.
- **Alert Status**: Select the alert status (**Discovered**, **Acknowledged**, **Confirmed**, or **Remediated**).

See image.

On the **Details**tab, you can view:

- **Source**: The source of the alert (e.g., Okta).
- **Frequency**: The count of alerts with the same name for the last month.
- **Tactic**: The [MITRE ATT&CK tactic](https://attack.mitre.org/tactics/enterprise/) associated with the alert.
- **Technique**: The[MITRE ATT&CK technique](https://attack.mitre.org/techniques/enterprise/) associated with the alert.
- **Incidents**: The number of incidents associated with the alert.
- **Created Time**: The date and time when the alert was triggered.
- **Verdict**: The verdict of the alert which is used to calculate the alert risk score. Select one of the following verdicts:
  - **No verdict**: No inference has been made for the alert yet.
  - **Benign**: The alert does not indicate a security threat.
  - **False Positive**: The alert is triggered, but the detected threat is not what the alert is intended to detect.
  - **Inconclusive**: The available evidence is not sufficient to determine whether the alert indicates a legitimate or malicious threat.
  - **Malicious**: The alert is triggered for a malicious threat.
  - **Suspicious**: The alert is triggered for a potential security threat, but the available evidence is not sufficient to confirm it as malicious.
  - **True Positive**: The alert is triggered for the intended threat.
- **Description**: The description of the alert.
- **Score Calculation**: The alert's cumulative score, which is calculated by summing the severity scores of the alert (i.e., **Critical**, **High**, **Medium**, **Low**) and the alert verdict, and rounding the result. This indicator can be used to prioritize alerts.

See image.

The **Entities**tab displays the list of [users](https://help.zscaler.com/unified/viewing-user-details) or [assets](https://help.zscaler.com/uvm/viewing-managing-assets-uvm) that received alerts. At the top, the three entities with the most alerts are listed. Click an entity to go to its respective page.

See image.

On the **Related Incidents** tab, you can do the following:

- Click the **Export as CSV**icon to export the incidents list to a CSV file.
- Click the **Manage Table Columns** icon to modify the columns displayed in the table. To learn more, see [Managing Table Columns](https://help.zscaler.com/unified/managing-table-columns).
- Apply filters to view specific data. To learn more, see [Using Filters](https://help.zscaler.com/unified/using-filters).
- View the incident's details:
  - **ID**: The ID of the incident.
  - **Alerts**: The number of alerts associated with incidents.
  - **Incident Risk Mass**: The risk mass calculated for the incident.
  - **Assignee**: The user assigned to the incident.
  - **Status**: The current status of the incident (**Discovered**, **Acknowledged**, **Confirmed**, or **Remediated**).

See image.

[Image: Alerts page]

[Image: Alert details tab]

[Image: Entities tab]

[Image: Related Incidents tab]

[Image: Top panel on alert detail's page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/identity-protection/viewing-overview-dashboard","lastmod":"2026-12-11T06:06Z","nid":"1546095"} -->
## Viewing the Findings Overview Dashboard

- Source: https://help.zscaler.com/identity-protection/viewing-overview-dashboard
- Product: Identity Protection
- Path: Identity Protection Help > Analytics > Viewing the Findings Overview Dashboard
- Last modified: 2026-12-11T06:06Z
- Summary: How to view and interpret the Findings Overview dashboard in Identity Protection.

The Findings Overview dashboard provides a comprehensive view of identity findings in your organization. You can analyze findings by severity, finding type, tenant, identity, asset, and user type, and view their exploitability and remediation ease.

The dashboard data is based on the selected view and filters. You can use the [filters](https://help.zscaler.com/unified/using-filters) to customize the view, and also [save the view](https://help.zscaler.com/unified/creating-managing-saved-views) for later. You can click the Export icon at the top of the dashboard to export the data as a PDF file.

See image.

To view the Findings Overview dashboard:

1. In the [Agentic SecOps Platform Admin Portal](https://help.zscaler.com/unified/signing-security-operations-platform-admin-portal#navigating-secops-platform), click **Identities**.
2. In the left-side navigation, click **Overview**. The **Findings Overview**page appears.
3. On the **Findings Overview**page, you can view the following widgets:
  - Top Panel Tiles
  - Identity Findings By Severity
  - Identity Findings By Tenant By Severity
  - Identity Findings By Provider
  - Finding By Remediation Ease
  - Exploitability
  - Findings By Assets
  - Identity Findings By Severity By Exploit Ease
  - Assets By Number Of Findings
  - Findings by Identities
  - Findings By User Type
  - Admin Related Identity Findings By Severity By Exploit Ease
  - Users By Number Of Findings

The tiles provide an overview of identity findings categorized by easy exploit and severity level.Each tile shows the current number of findings in your account. Click the number to go to the [Identity Findings](https://help.zscaler.com/identity-protection/about-identity-findings) page and analyze the issue.

[Image: Top panel tiles]

View identity findings by severity.

[Image: Identity Findings By Severity Widget]

View the distribution of identity findings across tenants by severity.

[Image: Identity Findings By Tenant By Severity Widget]

View the distribution of identity findings by identity provider, the total identity findings detected by each identity provider, and the overall findings count.

[Image: Identity Findings By Provider Widget]

View the distribution of identity findings based on their complexity level to remediate. For example, you can prioritize a finding that is high risk and can be easily remediated.

[Image: Finding By Remediation Ease Widget]

View identity findings based on their exploitability and severity.

[Image: Exploitability Tiles]

View the number of identity findings associated with assets. This allows you to quickly review findings for assets based on total findings, critical findings, and high findings. Click the number to go to the [Identity Findings](https://help.zscaler.com/identity-protection/about-identity-findings) page and analyze the issue.

[Image: Findings By Assets Tiles]

View identity findings by finding type, exploit ease, and severity, along with the total number of findings for each type.

[Image: Identity Findings By Severity By Exploit Case Table]

View the assets list and the number of identity findings associated with them grouped by severity.

[Image: Assets By Number Of Findings Table]

View the total users and the number of identity findings associated with them.

[Image: Findings By Identities Tiles]

View the distribution of identity findings across different user types and severities.

[Image: Finding By User Type Graph]

View identity findings for admins by finding type, exploit ease, and severity.

[Image: Admin Related Identity Findings By Severity By Exploit Case Table]

View the number of identity findings associated with each user, grouped by severity.

[Image: Users By Number of Findings Table]

[Image: Findings Overview page Top Panel]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/identity-protection/viewing-tenant-details","lastmod":"2026-05-17T07:06Z","nid":"1539030"} -->
## Viewing Tenant Details

- Source: https://help.zscaler.com/identity-protection/viewing-tenant-details
- Product: Identity Protection
- Path: Identity Protection Help > Tenants > Viewing Tenant Details
- Last modified: 2026-05-17T07:06Z
- Summary: How to view a tenant's detailed information in Identity Protection.

You can view detailed information about tenants and identity findings. This helps security teams to review the severity level of each tenant and details of these findings to understand the potential security risks and remediate the issues.

To view tenant details:

1. In the Zscaler Security Operations (SecOps) platform, go to **Identities**> **Tenants**. See image.
2. On the **Tenants**page, click a tenant. A tenant details drawer appears.
3. In the tenant details drawer, you can access the following tabs:
  - Details
  - Identity Findings
  - Identities
  - MITRE ATT&CK

On the **Details**tab, you can view:

- **Tenant ID**: The unique identifier of the tenant.
- **Last Scan**: The date and time of the last scan for a data sync.
- **Scan Frequency**: The frequency of the scan (e.g., **Daily**, **Weekly**, etc.).
- **Source**: The source of the identity finding (e.g., **ITDR Change Detection AD**, **ITDR Domains AD**, etc.). Hover over each icon to view the source.
- **Identity Findings**: The total number of **Critical**, **High**, **Medium**, and **Low**identity findings for the tenant. See image.

On the **Identity Findings** tab, you can do the following:

- Click the **Export as CSV**icon to export the identity findings list for a tenant to a CSV file.
- Click the **Settings**icon to modify the columns displayed in the table.
- Apply filters to the identity findings list (e.g., filtering the findings by a particular state, title, or severity score). To learn more, see [Using Filters](https://help.zscaler.com/identity-protection/using-filters).
- View the identity findings details: See image.
  - **Severity**: The severity level (**Critical**, **High**, **Medium**, or **Low**). The **Critical**and **High**severity findings are prioritized.
  - **Name**: The name of the identity finding.
  - **Type of Risk**: The type of risk (e.g., **Kerberos Abuse**, **Account Management**, **Credential Exposure**, etc.).
  - **MITRE Tactics**: The [MITRE ATT&CK tactic](https://attack.mitre.org/tactics/) ID.
  - **MITRE Techniques**: The [MITRE ATT&CK technique](https://attack.mitre.org/techniques/enterprise/) that the adversary used.

On the **Identities**tab, you can do the following:

- Click the **Export as CSV**icon to export the identity findings list for a user to a CSV file.
- Click the **Settings**icon to modify the columns displayed in the table.
- Apply filters to the identity findings list (e.g., filtering the findings by a particular state, title, or severity score). To learn more, see [Using Filters](https://help.zscaler.com/identity-protection/using-filters).
- View the identities details: See image.
  - **Name**: The name of the user.
  - **Identity Type**: The type of identity (**User**, **Service Principa**l, or **Special Identities**).
  - **Is Admin**: The user's admin role status. If the user is an admin, this field shows `true`.
  - **Type**: The type of user (**Internal**or **External**).

On the MITRE ATT&CK tab, you can view the identity findings categorized in [MITRE ATT&CK tactics](https://attack.mitre.org/tactics/). Hover over the tactic to see the **Read more** icon, and click the icon to go to the MITRE tactics web page.

See image.

[Image: Tenants page displaying configured tenants.]

[Image: The Details tab on Tenants page]

[Image: The Identity Findings tab on Tenants page]

[Image: The Identities tab on Tenants page.]

[Image: The MITRE ATT&CK tab on Tenants page.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/identity-protection/what-identity-protection","lastmod":"2026-08-30T23:23Z","nid":"1535399"} -->
## What Is Identity Protection?

- Source: https://help.zscaler.com/identity-protection/what-identity-protection
- Product: Identity Protection
- Path: Identity Protection Help > What Is Identity Protection?
- Last modified: 2026-08-30T23:23Z
- Summary: Information on what Identity Protection is and why it is used.

Identity has become the new target for attackers because human and non-human identities have permissions to access critical applications, assets, and sensitive data. Security teams are overwhelmed by fragmented findings and disconnected tools, and risks are increasing faster than the time it takes to resolve them. When an identity is compromised, security teams need more details, such as who the identity is, what it can access, whether it is over-privileged, whether its credentials are weak or exposed, and whether its behavior deviates from normal. This information can help security teams to prioritize, take immediate action, and reduce the risks.

Identity Protection helps organizations move from fragmented visibility to actionable identity security. It detects anomalous activities such as compromised credentials, suspicious logins, sensitive data theft, etc., and provides continuous and unified visibility into identity risks.

Identity Protection is part of the Zscaler Security Operations (SecOps) platform and works alongside Unified Vulnerability Management (UVM), Asset Exposure Management (AEM), and Security Operations Center (SOC) Workbench to deliver a cohesive security operations experience. This allows you to unify disparate identity data from multiple systems to get a complete view of users, understand their posture, dynamically measure identity risks, and mitigate identity attacks.

## Key Features and Benefits

Identity Protection includes the following features and benefits:

- **Detect Risks Associated with Identities**: Detect compromised accounts, suspicious sign‑ins, leaked credentials, and anomalies in authentication activities to stop threats before they escalate.
- **Mitigate Identity Attacks**: Detect and contain identity-based attacks before they can cause harm.
- **Strengthen Identity Posture**: Find and fix weak passwords, exposed credentials, and excessive privileges.
- **Single Identity View**: Unify identity data from disparate sources into one view. Correlates signals from sign‑ins, credentials, permissions, and behavior to display findings related to identities.
- **Drive Broader SecOps Outcomes**: Prioritize threats and exposures associated with risky identities to accelerate response and reduce future risk.
- **Reports and Dashboards**: Custom dashboards and reports to view specific results as required.

## How Does Identity Protection Work?

Identity Protection takes a proactive and integrated approach to secure user identities.

Identity Protection consists of the core capabilities:

- **Identity Risk Detection**: Detect anomalies in authentication activity, suspicious sign‑ins, and compromised credentials. The correlated signals are mapped into the SecOps platform, providing visibility into risks across assets, vulnerabilities, and exposures.
- **Data Ingestion via Connectors:**Identity Protection uses connectors to ingest data from sources such as posture scans, change detections, alerts, and identity records. These connectors also integrate with identity providers like Okta and Microsoft Entra, enabling the system to consume identity data directly from the customer's IdP and bring it into the protection framework.
- **Data Fabric as the Backbone:**Data Fabric is the backbone of the SecOps platform. It ensures that all incoming identity signals are normalized, correlated, and enriched. This allows the platform to unify disparate data streams and provide security teams with a coherent view of identity-related risks across the environment.
- **Custom Configuration:** Manage and fine-tune identity protection through the SecOps platform. Within the Settings page, you can adjust scan configurations and review clear explanations for each option. When deeper configuration is required, certain links redirect you to the legacy ITDR experience, ensuring continuity for advanced tasks while maintaining a modern interface for routine adjustments.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/about-alerts","lastmod":"2024-12-16T06:06Z","nid":"1483176"} -->
## About Alerts

- Source: https://help.zscaler.com/risk360/about-alerts
- Product: Risk360
- Path: About Alerts
- Last modified: 2024-12-16T06:06Z
- Summary: Information on Alerting in the Risk360 Admin Portal.

Alerting helps you meet your security compliance requirements and reduce potential financial losses by getting timely notifications when the configured criteria in the alert rule are met. This also helps take swift action towards events impacting your organization's risk exposure.

Alerts provide the following benefits and enable you to:

- Configure alert rules that help trigger alerts when an alert rule is activated.
- Configure rules for various criteria (i.e., change in risk score at the organization, factor group, and factor levels, and change in potential financial loss).
- Receive triggered notifications sent via emails and webhooks.
- Get actionable recommendations as part of alerts to tackle security events.

## How Alerting Works

1. When the alert rule's criteria is satisfied for the throttling period defined in the alert rule, the alert becomes an ongoing alert and starts to get displayed on the Ongoing Alerts tab.
2. The users receive an alert notification in the form of an email and webhook, depending on the configured delivery method.
3. The Started On field in the alert notification shows the date and time when the alert started and the Ended On field shows Ongoing because the alert is still persisting.
4. Users receive a daily alert notification as long as the alert criteria are true and until the alert rule is not modified, disabled, deleted, or muted.
  - Disabling an alert rule causes the alerting engine not to evaluate the alert criteria. However, the alert rule stays configured on the Alert Rules tab. You can enable the alert at a later time based on your alert requirement.
  - Deleting an alert removes the alert rule from the Alert Rules page.
  - Muting an ongoing alert stops sending alert notifications. However, it doesn't impact the evaluation of the alert, and you can still track the ongoing alert on the Ongoing Alerts tab.
5. When the criteria of the alert are no longer satisfied, the alert stops and is listed under the Alert History tab. Subsequently, the users receive an alert notification with the Ended On field in the notification showing the date and time when the alert ended.

## About the Alerts Page

The Alerts page contains the following 4 tabs to manage various alerting stages:

- Ongoing Alerts
- Alerts History
- Alert Rules
- Webhooks

The Ongoing Alerts tab (Alerts > Ongoing Alerts) shows alerts that are currently being triggered and persisting. On this page, you can do the following:

1. Filter the data on the page for the last 1 day, 2, 5, 7, or 14 days.
2. Filter the ongoing alerts by Severity or Rule Name.
3. View a list of ongoing alerts. For each alert, you can view:
  - **Severity**: The severity of the alert rule (Critical, High, Medium, or Low).
  - **Rule Name**: The name of the rule.
  - **Alert ID**: The unique ID assigned to the alert.
  - **Criteria**: The criteria added in the rule that triggers the rule.
  - **Cause**: The reason the criteria in the rule were satisfied and the alert was triggered. Alert rules can be defined at the following 4 levels: The cause of an alert is due to risk score or financial loss changes at one level below the defined alert criteria. For example, if the criteria is defined at the organization level, then the cause is due to changes in the 4 attack stages. When the alert criteria is a composite rule with the criteria at different levels, the alerting engine breaks the rule into each element and derives the cause for each element separately. For example, if the rule criteria has an Org level and factor group elements, the causes would be due to changes at the 4 attack stages of the attack and the changes in the factors under the factor group.
    - Organization
    - Category
    - Factor group
    - Factor
  - **Throttling**: The time frame during which the criteria in the rule persisted.
  - **Delivery Method**: The method by which the alert was delivered to the recipients (i.e., Webhook or Email).
  - **Muted?**: Whether the alert is currently on mute or not.
  - **Started On**: The date and time when the alert started. Click an alert to view the following information in the drawer view.
    - Drawer

The Alert History tab (Alerts > Alert History) shows all the historically configured alerts. On this page, you can do the following:

1. Filter the data on the page for the last 1 day, 2, 5, 7, or 14 days.
2. Filter completed alerts by Severity, Rule Name, or Status.
3. View a list of completed alerts. For each alert, you can view:
  - **Severity**: The severity of the alert rule (Critical, High, Medium, or Low).
  - **Rule Name**: The name of the rule.
  - **Criteria**: The criteria added in the rule that triggers the rule.
  - **Alert ID**: The unique ID assigned to the alert.
  - **Cause**: The reason the criteria in the rule were satisfied and the alert was triggered. Alert rules can be defined at the following 4 levels: The cause of an alert is due to risk score or financial loss changes at one level below the defined alert criteria. For example, if the criteria is defined at the organization level, then the cause is due to changes in the 4 attack stages. When the alert criteria is a composite rule with the criteria at different levels, the alerting engine breaks the rule into each element and derives the cause for each element separately. For example, if the rule criteria has an Org level and factor group elements, the causes would be due to changes at the 4 attack stages of the attack and the changes in the factors under the factor group.
    - Organization
    - Category
    - Factor group
    - Factor
  - **Throttling**: The time frame during which the criteria in the rule persisted.
  - **Delivery Method**: The method by which the alert was delivered to the recipients (i.e., Webhook or Email).
  - **Started On**: The date and time when the alert started.
  - **Ended On**: The date and time when the alert ended. Click an alert to view the following information in the drawer view.
    - Drawer

The Alert Rules tab (Alerts > Alert Rules) shows all the configured alerts. On this page, you can do the following:

1. Filter the alerts by Severity or Rule Name.
2. [Add an alert rule](https://help.zscaler.com/risk360/configuring-alert-rule).
3. View a list of alerts. For each alert, you can view:
  - **Rule Name**: The name of the rule.
  - **Severity**: The severity of the alert rule (Critical, High, Medium, or Low).
  - **Criteria**: The criteria added in the rule that triggers the rule alert.
  - **Throttling**: The time frame during which the criteria in the rule were satisfied.
  - **Delivery Method**: The method by which the alert was delivered to the recipients (i.e., Webhook or Email).
  - **Status**: The status of the alert, whether enabled or disabled.
4. Edit a rule.
5. Mute or unmute notifications from an alert rule. This ensures the rule is enabled, but no notification is initiated when the alert is triggered.
6. Delete an alert rule or clone the rule to configure a new alert rule.

The Webhook tab (Alerts > Webhook) shows all the configured webhook integrations. You can use integrations into an alert rule from the third-party provider to receive alerts. On this page, you can do the following:

1. Filter the ongoing alerts by Name, Authentication Type, or Status.
2. [Add webhook](https://help.zscaler.com/risk360/configuring-webhooks).
3. View a list of configured integrations. For each integration, you can view:
  - **Name**: The name of the integration.
  - **URL**: The URL of the integration.
  - **Authentication Type**: The authentication type configured for the integration (Basic or Token).
  - **Authentication Status**: This shows the integration authentication status (Active, Error, or In Progress). Fix the configuration if the field displays an error.
  - **Alert Status**: The status of the alert, whether enabled or disabled.
4. Edit an integration.
5. Delete an integration.

The drawer consists of the following two tabs:

### Details

The Details tab shows the following information about the alert:

- **Alert ID**: The unique ID assigned to the alert.
- **Criteria**: The criteria added in the rule that triggers the alert.
- **Throttling**: The time frame during which the criteria in the rule persisted.
- **Alert Delivery Method**: The method by which the alert was delivered to the recipients (i.e., Webhook or Email).
- **Cause**: The change in the risk score or potential loss at different levels (i.e., organization, category, factor group, and factor) in the last 24 hours. The red, green, and gray colors indicate an increase, decrease, and no change in the risk score or potential financial loss, respectively. See image.

### Alert Cause History

The Alert Cause History tab shows the history of whenever the alert is triggered for the change in the risk score or potential loss at different levels (i.e., organization, category, factor group, and factor). The red, green, and gray colors indicate an increase, decrease, and no change in the risk score or potential financial loss, respectively. Click the dropdowns to view the change cause for that date.

See image.

The drawer shows the following information about the alert:

- **Alert ID**: The unique ID assigned to the alert.
- **Criteria**: The criteria added in the rule that triggers the alert.
- **Throttling**: The time frame during which the criteria in the rule persisted.
- **Alert Delivery Method**: The method by which the alert was delivered to the recipients (i.e., Webhook or Email).
- **Cause**: The change in the risk score or potential loss at different levels (i.e., organization, category, factor group, and factor) in the last 24 hours. The red, green, and gray colors indicate an increase, decrease, and no change in the risk score or potential financial loss, respectively. See image.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/about-alerts-risk360","lastmod":"2026-10-14T00:08Z","nid":"1546777"} -->
## About Alerts in Risk360

- Source: https://help.zscaler.com/risk360/about-alerts-risk360
- Product: Risk360
- Path: Risk360 Help > Alerts > About Alerts in Risk360
- Last modified: 2026-10-14T00:08Z
- Summary: Information on Alerting for Risk360.

Alerting helps you meet your security compliance requirements and reduce potential financial losses by getting timely notifications when the configured criteria in the alert rule are met. This also helps take swift action towards events impacting your organization's risk exposure.

Alerts provide the following benefits and enable you to:

- Configure alert rules that help trigger alerts when an alert rule is activated.
- Configure rules for various criteria (i.e., change in risk score at the organization, factor group, and factor levels, and change in potential financial loss).
- Receive triggered notifications sent via emails and webhooks.
- Get actionable recommendations as part of alerts to tackle security events.

## How Alerting Works

1. When the alert rule's criteria is satisfied for the throttling period defined in the alert rule, the alert becomes an ongoing alert and starts to get displayed on the Ongoing Alerts tab.
2. The users receive an alert notification in the form of an email and webhook, depending on the configured delivery method.
3. The Started On field in the alert notification shows the date and time when the alert started and the Ended On field shows Ongoing because the alert is still persisting.
4. Users receive a daily alert notification as long as the alert criteria are true and until the alert rule is not modified, disabled, deleted, or muted.
  - Disabling an alert rule causes the alerting engine not to evaluate the alert criteria. However, the alert rule stays configured on the Alert Rules tab. You can enable the alert at a later time based on your alert requirement.
  - Deleting an alert removes the alert rule from the Alert Rules page.
  - Muting an ongoing alert stops sending alert notifications. However, it doesn't impact the evaluation of the alert, and you can still track the ongoing alert on the Ongoing Alerts tab.
5. When the criteria of the alert are no longer satisfied, the alert stops and is listed under the Alert History tab. Subsequently, the users receive an alert notification with the Ended On field in the notification showing the date and time when the alert ended.

## About the Alerts Page

The Alerts page contains the following 4 tabs to manage various alerting stages:

- Ongoing Alerts
- Alerts History
- Alert Rules
- Webhooks

The Ongoing Alerts tab (Analytics > Risk360 > Alerts > Ongoing Alerts) shows alerts that are currently being triggered and persisting. On this page, you can do the following:

1. Filter the data on the page for the last 1 day, 2, 5, 7, or 14 days.
2. Filter the ongoing alerts by Severity or Rule Name.
3. View a list of ongoing alerts. For each alert, you can view:
  - **Severity**: The severity of the alert rule (Critical, High, Medium, or Low).
  - **Rule Name**: The name of the rule.
  - **Alert ID**: The unique ID assigned to the alert.
  - **Criteria**: The criteria added in the rule that triggers the rule.
  - **Cause**: The reason the criteria in the rule were satisfied and the alert was triggered. Alert rules can be defined at the following 4 levels: The cause of an alert is due to risk score or financial loss changes at one level below the defined alert criteria. For example, if the criteria is defined at the organization level, then the cause is due to changes in the 4 attack stages. When the alert criteria is a composite rule with the criteria at different levels, the alerting engine breaks the rule into each element and derives the cause for each element separately. For example, if the rule criteria has an Org level and factor group elements, the causes would be due to changes at the 4 attack stages of the attack and the changes in the factors under the factor group.
    - Organization
    - Category
    - Factor group
    - Factor
  - **Throttling**: The time frame during which the criteria in the rule persisted.
  - **Delivery Method**: The method by which the alert was delivered to the recipients (i.e., Webhook or Email).
  - **Muted?**: Whether the alert is currently on mute or not.
  - **Started On**: The date and time when the alert started. Click an alert to view the following information in the drawer view.
    - Drawer

The Alert History tab (Analytics > Risk360 > Alerts > Alert History) shows all the historically configured alerts. On this page, you can do the following:

1. Filter the data on the page for the last 1 day, 2, 5, 7, or 14 days.
2. Filter completed alerts by Severity, Rule Name, or Status.
3. View a list of completed alerts. For each alert, you can view:
  - **Severity**: The severity of the alert rule (Critical, High, Medium, or Low).
  - **Rule Name**: The name of the rule.
  - **Criteria**: The criteria added in the rule that triggers the rule.
  - **Alert ID**: The unique ID assigned to the alert.
  - **Cause**: The reason the criteria in the rule were satisfied and the alert was triggered. Alert rules can be defined at the following 4 levels: The cause of an alert is due to risk score or financial loss changes at one level below the defined alert criteria. For example, if the criteria is defined at the organization level, then the cause is due to changes in the 4 attack stages. When the alert criteria is a composite rule with the criteria at different levels, the alerting engine breaks the rule into each element and derives the cause for each element separately. For example, if the rule criteria has an Org level and factor group elements, the causes would be due to changes at the 4 attack stages of the attack and the changes in the factors under the factor group.
    - Organization
    - Category
    - Factor group
    - Factor
  - **Throttling**: The time frame during which the criteria in the rule persisted.
  - **Delivery Method**: The method by which the alert was delivered to the recipients (i.e., Webhook or Email).
  - **Started On**: The date and time when the alert started.
  - **Ended On**: The date and time when the alert ended. Click an alert to view the following information in the drawer view.
    - Drawer

The Alert Rules tab (Analytics > Risk360 > Alerts > Alert Rules) shows all the configured alerts. On this page, you can do the following:

1. Filter the alerts by Severity or Rule Name.
2. [Add an alert rule](https://help.zscaler.com/unified/configuring-alert-rule-risk360).
3. View a list of alerts. For each alert, you can view:
  - **Rule Name**: The name of the rule.
  - **Severity**: The severity of the alert rule (Critical, High, Medium, or Low).
  - **Criteria**: The criteria added in the rule that triggers the rule alert.
  - **Throttling**: The time frame during which the criteria in the rule were satisfied.
  - **Delivery Method**: The method by which the alert was delivered to the recipients (i.e., Webhook or Email).
  - **Status**: The status of the alert, whether enabled or disabled.
4. Edit a rule.
5. Mute or unmute notifications from an alert rule. This ensures the rule is enabled, but no notification is initiated when the alert is triggered.
6. Delete an alert rule or clone the rule to configure a new alert rule.

The Webhook tab (Analytics > Risk360 > Alerts > Webhook) shows all the configured webhook integrations. You can use integrations into an alert rule from the third-party provider to receive alerts. On this page, you can do the following:

1. Filter the ongoing alerts by Name, Authentication Type, or Status.
2. [Add webhook](https://help.zscaler.com/unified/configuring-alert-webhooks-risk360).
3. View a list of configured integrations. For each integration, you can view:
  - **Name**: The name of the integration.
  - **URL**: The URL of the integration.
  - **Authentication Type**: The authentication type configured for the integration (Basic or Token).
  - **Authentication Status**: This shows the integration authentication status (Active, Error, or In Progress). Fix the configuration if the field displays an error.
  - **Alert Status**: The status of the alert, whether enabled or disabled.
4. Edit an integration.
5. Delete an integration.

The drawer consists of the following two tabs:

### Details

The Details tab shows the following information about the alert:

- **Alert ID**: The unique ID assigned to the alert.
- **Criteria**: The criteria added in the rule that triggers the alert.
- **Throttling**: The time frame during which the criteria in the rule persisted.
- **Alert Delivery Method**: The method by which the alert was delivered to the recipients (i.e., Webhook or Email).
- **Cause**: The change in the risk score or potential loss at different levels (i.e., organization, category, factor group, and factor) in the last 24 hours. The red, green, and gray colors indicate an increase, decrease, and no change in the risk score or potential financial loss, respectively. See image.

### Alert Cause History

The Alert Cause History tab shows the history of whenever the alert is triggered for the change in the risk score or potential loss at different levels (i.e., organization, category, factor group, and factor). The red, green, and gray colors indicate an increase, decrease, and no change in the risk score or potential financial loss, respectively. Click the dropdowns to view the change cause for that date.

See image.

The drawer shows the following information about the alert:

- **Alert ID**: The unique ID assigned to the alert.
- **Criteria**: The criteria added in the rule that triggers the alert.
- **Throttling**: The time frame during which the criteria in the rule persisted.
- **Alert Delivery Method**: The method by which the alert was delivered to the recipients (i.e., Webhook or Email).
- **Cause**: The change in the risk score or potential loss at different levels (i.e., organization, category, factor group, and factor) in the last 24 hours. The red, green, and gray colors indicate an increase, decrease, and no change in the risk score or potential financial loss, respectively. See image.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/about-asset-level-risk","lastmod":"2024-07-10T07:06Z","nid":"1486691"} -->
## About Asset-Level Risk

- Source: https://help.zscaler.com/risk360/about-asset-level-risk
- Product: Risk360
- Path: About Asset-Level Risk
- Last modified: 2024-07-10T07:06Z
- Summary: Information about assets and their risk score significance in your organization's overall risk.

html PUBLIC "-//W3C//DTD HTML 4.0 Transitional//EN" "http://www.w3.org/TR/REC-html40/loose.dtd"

?xml version='1.0' encoding='UTF-8'?

Asset-level risk aggregates and visualizes the total number of assets in your organization, highlights risky assets, and further provides drill-downs on these risky assets to understand what's driving the risk. In progression to the Risk360's organizational-level risk score representation, and over 100 factors that can drill down to show specific users and locations at risk, asset-level risk helps view the risk score assigned at the asset level. It facilitates the monitoring and remediation of risky assets.

Zscaler’s asset-level risk scoring model considers more than 65 indicators that influence the risk score. The model accounts for the fact that not all indicators are equal; each indicator variably contributes to the risk score based on the severity and frequency of the associated threat. Hence, these indicators are separated into three major categories:

- Pre-infection Behavior
- Post-infection Behavior
- Suspicious Behavior

Asset-level risk provides the following benefits and enables you to:

- View risk at the asset-level and perform necessary remediation to lower the risk.
- Analyze asset metadata, graphical analysis, risk score, risk trends, and a list of events impacting risk score, among many other insights of significance.
- Identify users, locations, etc. with risky assets to isolate security exposure.

## About the Assets Page

On the Assets page, you can view the following information:

1. **Overview**: View your assets in the following views:
  - Risk Score
  - Location
2. **Distribution of Assets by Authentication Status**: The pie chart shows the percentage split between the number of authenticated and unauthenticated assets. The total number of assets is displayed at the center of the pie chart.
3. **Authenticated Assets**: The chart shows the types of assets available in your organization's traffic with their count. This data is for authenticated assets only.
4. **Risky Asset Inventory**: The table shows the top 1,000 risky asset details. For each asset, you can view the following information:
  - **Asset ID**: The unique ID assigned to the asset by the Zscaler service.
  - **Private IP Address**: The IP address of the asset.
  - **Egress IP Address**: The client's gateway IP address that sends the local network traffic to other networks on the internet.
  - **Username**: The user responsible or owns the asset.
  - **Asset Type**: The type of asset (iOS, Android OS, etc.).
  - **Authentication Status**: Indicates whether the asset is authenticated or not.
  - **Risk Score**: The risk score computed for the asset.
  - **Last Seen**: The time and date when the last activity was observed on the asset.
  - **Location**: The city where the asset is located. Displays Road Warrior if the asset isn't tied to a location. Click an asset row to view additional details about the risky assets on the [Asset Details](https://help.zscaler.com/risk360/analyzing-asset-risk) page. You can use the following operators for the table:
    - Filter the data for specific Asset ID, Asset Type, or Location.
    - Download the table data into a CSV file.
    - Search for a specific asset using the asset ID.
    - [Modify the table columns.](https://help.zscaler.com/risk360/using-tables-risk360)
    - Use the arrows at the bottom of the table to go to the next page. You can also select the number of entries you want to view on a page.

[Image: The Assets Page]

The Location view shows all the assets in your organization spread across the globe. The map shows the country where the assets are located. Hover over the country to view the number of assets in them. The size of the bubble signifies the number of assets present, relative to other locations. The top-left of the section displays the number of assets with unknown locations.

The **Top Risky Locations** section at the bottom-left displays the locations with the highest percentage of risky assets in descending order.

See image.

The Risk Score view displays a three-dimensional graph with the Risk Score, Asset Count, and Days. This helps you analyze the number of assets under each severity for a select date:

- Each risk severity is highlighted with a unique color code:
  - No Risk (0–1)
  - Low (>1–25)
  - Medium (>25–50)
  - High (>50–75)
  - Critical (>75–100)
- Your organization's total number of assets is displayed at the top of the section.
- You can view the data for specific severities using the severity checkboxes.
- Hover over the severity dots in the graph to view the number of assets under specific severity for that day. This helps you view the number of assets under each severity for a particular date.
- You can left-click, hold the mouse, and then move the graph to the position in which you want to view the data. Click **Reset Chart Position**to set the graph to its original position.
- You can use your mouse scroll to increase or decrease the size of the graph.

See image.

[Image: Assets Page: Risk Score View]

[Image: Location View]

Pre-infection behavior indicators encompass a range of blocked actions that could lead to an asset infection, such as blocked malware, known and suspected malicious URLs, phishing sites, pages with browser exploits, and more. Some sample indicators for asset risk scoring include:

- Malware blocked by Zscaler’s Advanced Threat Protection or inline Sandbox
- Blocked known and suspected malicious URLs
- Blocked websites with known and suspected phishing content
- Blocked pages with known browser exploits
- Blocked known and suspected adware and spyware
- Blocked pages with a high PageRisk score
- Quarantined pages
- Blocked files with known vulnerabilities
- Blocked emails containing viruses
- Detected mobile app vulnerabilities

Post-infection behavior indicators include a range of blocked actions that are attempted after an asset is infected. Some sample indicators for asset risk scoring include:

- Botnet traffic
- Command-and-control traffic

Suspicious behavior indicators are similar to pre-infection indicators, with less severity and less guarantee of leading to infection. This includes policy violations, risky activities like browsing deny-listed URLs, DLP compliance violations, and anonymizing sites that could lead to an infected asset. Some sample indicators for asset risk scoring include:

- URLs that are denylisted
- DLP compliance violations
- Pages with known dangerous ActiveX controls
- Pages vulnerable to cross-site scripting attacks
- Possible browser cookie theft
- Internet Relay Chat (IRC) tunneling use
- Anonymizing sites
- Blocks or warnings from secure browsing about an outdated/disallowed component
- Peer-to-peer (P2P) site denials
- Webspam sites
- Attempts to browse blocked URL categories
- Mobile app issues that include denial of the mobile app, insecure user credentials, location information leaks, personally identifiable information (PII), information identifying the asset, or communication with unknown servers.
- Tunnel blocks
- Fake proxy authentication
- SMTP (email) issues including rejected password-encrypted attachments, unscannable attachments, detected or suspected spam, rejected recipients, DLP blocks or quarantines, and blocked attachments.
- IPS blocks of cryptomining & blockchain traffic
- Reputation-based blocks of suspected adware/spyware sites
- Disallowed use of a DNS-over-HTTPS site
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/about-audit-logs","lastmod":"2026-10-27T07:07Z","nid":"1463846"} -->
## About Audit Logs

- Source: https://help.zscaler.com/risk360/about-audit-logs
- Product: Risk360
- Path: Risk360 Help > Logs > About Audit Logs
- Last modified: 2026-10-27T07:07Z
- Summary: Information regarding audit logs within the Risk360 service.

Zscaler records the login name and IP address of every user who changes configuration settings. Audit logs display the user's login and logout record (timestamps, actions, client IP, etc.), and the configuration changes they perform.

Audit Logs provide the following benefits and enable you to:

- Monitor the changes made by the admins to configurations.
- Review configuration changes for comparison of the before-and-after administration sessions.

## About the Risk360 Audit Logs Page

On the Audit Logs page (Data Explorer > Audit Logs > Risk360), you can do the following:

1. Search for the logs by Resource, Admin ID, or Client IP.
2. Download a CSV file. The times mentioned in the CSV file are in PDT.
3. [Modify the columns](https://help.zscaler.com/unified/using-tables).
4. Show or hide filters.
5. Filter logs by Time Range, Action, Category, Sub-Category, Interface, or Result.
6. View a list of user logins. For each user login, you can see:
  - **Timestamp**: The date and time of the user's action.
  - **Action**:The action performed by the user in the Zscaler Admin Console.
  - **Category**: A location within the Zscaler Admin Console where the action is performed.
  - **Sub-Category**: The subject under the selected category.
  - **Resource**: The item within the selected sub-category.
  - **Admin ID**: The user's login ID.
  - **Client IP**: The IP address for the user.
  - **Interface**: How the user performed their actions. The interface is either UI or API based.
  - **Result**: The outcome of an action (Success, Failure, or Partially Failed).

[Image: Audit Logs Page in Risk360]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/about-dashboard-risk360","lastmod":"2026-02-26T21:24Z","nid":"1452686"} -->
## About the Dashboard in Risk360

- Source: https://help.zscaler.com/risk360/about-dashboard-risk360
- Product: Risk360
- Path: About the Dashboard in Risk360
- Last modified: 2026-02-26T21:24Z
- Summary: Information on the functionalities of the dashboard in the Risk360 Admin Portal.

The Dashboard page gives visibility and insight into your organization's risk score, contributed by various underlying factors such as exposed servers, recent malware outbreaks, segmentation posture, and data uploads to risky applications. Zscaler's architecture quantifies these events across 4 major categories, such as exposure of attack surfaces, asset compromise, lateral propagation, and sensitive data loss. You can study how your organization's risk score has changed over time and compare your score against industry peers. Different risk factors bear different weights on the score. For example, an active infection is more severe than a blocked access attempt to a blocked destination.

The dashboard provides the following benefits and enables you to:

- Analyze your organization's risk score change over time and against your industry peers to understand your risk exposure against potential cyber attacks.
- Configure stronger policies for your organization, location, and user-level risk exposures as per Zscaler's recommendations to attain a healthy risk score.

## About the Dashboard Page

On the Dashboard page, you can view the following sections:

1. **Organization Risk Score**: The section shows the Zscaler-computed risk score for your organization and the industry peer average risk score. Your organization's risk score is an average risk score across 4 categories, i.e., External Attack Surface, Compromise, Lateral Propagation, and Data Loss. You can study how the risk score has changed over time and compare your score against your industry peers. The following severities appear for the score ranges:
  - Low (0–25)
  - Medium (26–50)
  - High (51–75)
  - Critical (76–100)

Hover over the dollar symbol to view the financial risk estimates. You can click **View Details**to further analyze it; you are redirected to the [Financial Risk](https://help.zscaler.com/risk360/about-financial-risk) page.

1. **Risk Score Trend**: The graph shows the Zscaler-computed and industry peer average risk score trend for the last 90 days. Hover over a point in the graph to view the risk score for that date. You can select to view the risk trend for a specific risk score type by using the checkboxes at the bottom of the graph. Click:
  - The **Settings**icon ([Image: Peer Score Settings]) to view and manage the peer score settings.
    - Peer Score Settings
  - The **Download**icon ([Image: Download icon for risk score trend]) to download the risk score trend data as a CSV file.
  - The **Expand**icon ([Image: Expand Icon]) to view significant events that contributed to your risk score in an enlarged view.
    - Enlarged View
2. **Risk Event by Location**: The map shows a category-based number of risky events from geolocation coordinates derived by looking at the client or server IP. As geo-IP lookups are only possible for a subset of overall risky events, the location visualizations represent a small fraction of overall risky events, but the map view allows you to visualize the geospatial distribution of risky events wherever possible. Hover over a location to view the number of risky events across each category. Use the mouse to drag within the maps or zoom in (+) and out (-). The bottom left of the section shows the top risky locations with the percentage of risky events in descending order.
3. **Contributing Factors by Entity**: This section shows the total number of contributing factors from each entity. The circle chart shows the segregation across each category affected by these factors:
  - **Workforce**: The factors contributing to the risk score due to risky user activity.
  - **3rd Parties**: The factors contributing to the risk score due to activities by 3rd-party users (e.g., contract workers).
  - **Applications**: The factors contributing to the risk score due to the usage of unsanctioned or less secure SaaS applications.
  - **Assets**: The factors contributing to the risk score due to exposed organizational assets.

Hover over the circle chart to view the number of factors from each category and the percentage contribution to the total number of factors in that entity. You can click **View All**to further analyze it; you are redirected to the[Factors](https://help.zscaler.com/risk360/about-factors) page.

1. **Top 10 Factors**: View top 10 factors contributing to your organization's risk score. For each factor, you can view the following information:
  - **Category**: The category the factor falls under.
  - **Factor Name**: The name of the contributing factor affecting the risk score.
  - **Your Score**: The score for the contributing factor. The total score for a factor depends on its severity (0 being a healthy score).
  - **Last 30 Days**: The graph showing the last 30-day score trend for that factor.
  - **Entities**: The entities affected by the factor.
  - **Licensed?**: Whether you are subscribed to the required feature to implement the recommended action (**Y** for Yes and **N** for No).
  - **Recommended Actions**: The recommended action required to lower the risk score.

You can click **View All**to further analyze it; you are redirected to the[Factors](https://help.zscaler.com/risk360/about-factors) page.

1. **High Impact Recommendations**: The section shows top factors with high impact on your risk score and the recommendation to lower your organization's risk score. Each recommendation consists of the category name, the day it was discovered, the consequence of not implementing the recommendation, and the trend (if applicable). You can click **Explore**to further analyze a particular recommendation or click **View All** to view the list of all the recommended actions; you are redirected to the [Insights](https://help.zscaler.com/risk360/about-insights-risk360) page.

[Image: Dashboard Showing Risk Metrics]

The **Risk Score Trend** graph shows the Zscaler-computed and industry peer average risk score trend for the last 90 days in an enlarged view. You can:

1. Hover over a key event to view the change in the risk score because of the events for that date.
2. Hover over the strategy indicator to view the peer risk score change for that date because of the peer score strategy update. Click **Peer Score Strategy Updated** to go to the [Score Change Logs](https://help.zscaler.com/risk360/about-audit-logs#risk-logs) page, where you can view logs for this strategy update.

The **Top 10 Events** section lists the top 10 events observed within the last 90 days. These events are numbered in the order of their occurrence. Click **View All Events** to go to the [Score Change Logs](https://help.zscaler.com/risk360/about-audit-logs#risk-logs) page, where you can view *all* the events that contributed to the risk score change in detail.

[Image: Risk Trend Graph and Top 10 Events]

The Peer Score Settings drawer shows the strategy selected for calculating your industry peer score. The **Default**strategy is Zscaler-defined. You can create a custom strategy for peer score calculation. To learn more, see [Managing Peer Score Settings](https://help.zscaler.com/risk360/managing-peer-score-settings).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/about-factors","lastmod":"2026-01-13T20:00Z","nid":"1452786"} -->
## About Factors

- Source: https://help.zscaler.com/risk360/about-factors
- Product: Risk360
- Path: About Factors
- Last modified: 2026-01-13T20:00Z
- Summary: Information about the factors affecting your risk score on the Factors page in the Risk360 Admin Portal.

The Factors page shows the list of contributing factors that are affecting your organization's risk score. The Risk360 service quantifies each factor according to its risk weight, which then adds to your overall organization risk score and also maps these factors to various renowned risk and security frameworks such as MITRE and NIST. The service also supports integration with other vendors like CrowdStrike to gather data for risky events and activities and translate them into Risk360 factors to provide a holistic risk-management experience.

The Factors page provides the following benefits and allows you to:

- Analyze each contributing factor influencing your organization's risk score.
- View the factors from different perspectives to better understand the factors affecting your organization's risk score.

## About the Factors Page

On the Factors page, in the top right, you can select how you want to view the page. Based on your selection, the page updates to the following views:

- Attack-Based
- Entity-Based

The attack view shows the factors in a single list.

In this view, you can:

1. Export the factors contributing to your organization's risk score into a CSV file. The downloaded file shows all the factors contributing to your organization's risk score, irrespective of any filter selected at the time of the download.
2. Switch to the entity-based view (**Tree View**).
3. View the category-based risk score for your organization.
4. Search for a factor.
5. View a list of all the contributing factors to your organization's risk score. For each factor, you can see:
  - **Factor Name**: The name of the contributing factor affecting the risk score.
  - **Category**: The type of risk the factor represents, such as lateral propagation or data loss.
  - **Your Score**: The score for the contributing factor. The total score for a factor depends on its severity (0 being a healthy score).
  - **Last 30 Days**: A graph showing the last 30-day score trend for that factor.
  - **Entities**: The entities affected by the factor, such as third parties, applications, workforce, or assets.
  - **Licensed?**: Whether you are subscribed to the feature required to implement the recommended action (**Y** for Yes and **N** for No).
  - **Recommended Actions**: The recommended actions proposed to attain a healthy risk score. Click any of the columns (except **Licensed?**, **Include**, or **Entities**) to view more information about the factor in the drawer view:
    - Drawer
6. Choose whether to include or exclude the factor from risk score computation. By default, this option is enabled for all factors. You can exclude a factor if you have a compensating control over the factor or any other reason, but you must provide an explanation. Compensating controls are supplementary security measures that are implemented to protect against identified risks or threats (e.g., multi-factor authentication, firewalls, antivirus software). The changes you make are captured in the [audit logs](https://help.zscaler.com/risk360/about-audit-logs) with your username and the reason you provide for the change. See image.

[Image: The Factors page showing the Attack-based view]

The drawer consists of the following tabs:

### Details

On the Details tab, you can view the following information:

- The name of the factor.
- **Severity**: The severity of the factor, such as critical, high, or medium.
- **Recommended Actions**: The recommended actions proposed to attain a healthy risk score.
- **Description**: Detailed information about the factor, useful help article links, and a link that redirects you to the admin portal for the Zscaler service that is responsible for the factor, if available.
- **Notes**: Any notes that you added. Click the **Edit**or **Delete**icon to modify or delete the note, respectively.
- **Related Recommendation Cards**: The related discovered problems and their recommendations.

Each problem or factor affecting your organization's risk is visualized in the form of cards on the Insights Page.

[Image: The Drawer view for the factors in the Risk360 Portal]

### Compliance

On the Compliance tab, you can view a list of recognized cybersecurity frameworks and their control IDs mapped to the factor. If you click the control ID, you're redirected to the framework's website, where the control IDs are explained in detail. To learn more, see [Assessing Compliance](https://help.zscaler.com/risk360/assessing-compliance).

[Image: Compliance tab on the Factors tab]

The entity-based view shows the factors listed within their category.

In this view, you can:

1. Export the factors contributing to your organization's risk score into a CSV file. The downloaded file shows all the factors contributing to your organization's risk score, irrespective of any filter selected at the time of the download.
2. Switch to the attack-based view (**List View**).
3. Filter factors for specific entities by clicking the entity tiles. To deselect an entity, click it again.
4. View the contributing factors to your organization's risk score. For each factor, you can see:
  - **Factor Name**: The name of the contributing factor affecting the risk score.
  - **Recommended Actions**: The recommended actions proposed to attain a healthy risk score.
  - **Licensed?**: Whether you are subscribed to the required feature to implement the recommended action (**Y** for Yes and **N** for No).
  - **Your Score**: The score for the contributing factor. The total score for a factor depends on its severity (0 being a healthy score).
  - **Last 30 Days**: A graph showing the last 30-day score trend for the factor.
  - **Include**: Whether the factor is enabled for risk score computation. Click any of the columns (except **Licensed?** or **Include**) to view more information about the factor in the drawer view:
    - Drawer
5. Choose whether to include or exclude the factor from risk score computation. By default, this option is enabled for all factors. You can exclude a factor if you have a compensating control over the factor or any other reason, but you must provide an explanation. Compensating controls are supplementary security measures that are implemented to protect against identified risks or threats (e.g., multi-factor authentication, firewalls, antivirus software). The changes you make are captured in the [audit logs](https://help.zscaler.com/risk360/about-audit-logs) with your username and the reason you provide for the change. See image.
6. Show or hide the factors for a specific category.

[Image: The Factors Page showing Entity-based view]

The drawer consists of the following tabs:

### Details

On the Details tab, you can view the following information:

- The name of the factor.
- **Severity**: The severity of the factor, such as critical, high, or medium.
- **Recommended Actions**: The recommended actions proposed to attain a healthy risk score.
- **Description**: Detailed information about the factor, useful help article links, and a link that redirects you to the admin portal for the Zscaler service that is responsible for the factor, if available.
- **Notes**: Any notes that you added. Click the **Edit**or **Delete**icon to modify or delete the note, respectively.
- **Related Recommendation Cards**: The related discovered problems and their recommendations.

[Image: The Drawer view for the factors in the Risk360 Portal]

### Compliance

On the Compliance tab, you can view a list of recognized cybersecurity frameworks and their control IDs mapped to the factor. Click on the control ID; you're redirected to the framework's website where the control IDs are explained in detail. To learn more, see [Assessing Compliance](https://help.zscaler.com/risk360/assessing-compliance).

[Image: Compliance tab on the drawer]

[Image: Factor Override Note Window]

[Image: Factor Override Note Window]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/about-financial-risk","lastmod":"2025-09-11T21:26Z","nid":"1453096"} -->
## About Financial Risk

- Source: https://help.zscaler.com/risk360/about-financial-risk
- Product: Risk360
- Path: About Financial Risk
- Last modified: 2025-09-11T21:26Z
- Summary: Information on the financial factors affecting your organization financially in the Risk360 Admin Portal.

The Financial Risk page gives visibility into your organization's potential financial loss exposure for your current risk score. You can also analyze the factors affecting the financial loss exposure on this page.

Viewing your financial exposure provides the following benefits and allows you to:

- Analyze your organization's potential financial loss at hand with respect to your risk score.
- Keep track of the contributing factors aiding to the financial loss exposure.
- View the loss curve over time to take appropriate actions to mitigate your organization's financial risks.

## About the Financial Risk Page

On the Financial Risk page, you can do the following:

1. [Update the financial risk calculation parameters](https://help.zscaler.com/risk360/managing-financial-risk-settings).
2. Download the complete list of factors affecting the financial risk to a CSV file.
3. [View the Monte Carlo Simulation for financial loss](https://help.zscaler.com/risk360/quantifying-loss-monte-carlo-simulation).
4. **Financial Summary**: View our organization's risk score-based financial exposure and the exposure without Zscaler. The section also provides an estimate of how much of this financial risk exposure can be reduced by implementing the recommended actions from the Top 10 Financial Contributing Factors section.
5. **Loss Curve**: The graph shows the loss estimate change over the last 6 months.
6. **Top 10 Financial Contributing Factors**: View the top 10 factors contributing to your organization's financial risk exposure. For each factor, you can see:
  - **Financial Exposure**: The financial loss estimate is in US dollars.
  - **Factor Name**: The name of the contributing factor affecting the risk exposure.
  - **Category**: The category the factor falls under.
  - **Your Score**: The total score assigned to the factor and your score based on the configuration (0 being a healthy score). The total score for a factor depends on its severity.
  - **Licensed?**: Whether you are subscribed to the required feature to implement the recommended action (**Y** for Yes and **N** for No).
  - **Recommended Actions**: The recommended action that needs implementation to reduce your financial risk exposure.

Click on a financial contributing factor; you are redirected to the [Factor](https://help.zscaler.com/risk360/about-factors) page where you can see all the factors and analyze them.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/about-insights-risk360","lastmod":"2024-02-16T06:22Z","nid":"1453061"} -->
## About Insights in Risk360

- Source: https://help.zscaler.com/risk360/about-insights-risk360
- Product: Risk360
- Path: About Insights in Risk360
- Last modified: 2024-02-16T06:22Z
- Summary: Information on Risk360 Insights page, the different types of problems causing higher risk scores and further analyze them with interactive widgets.

The Insights page gives visibility into your organization's current risks and vulnerabilities. The page keeps updating in real time with the latest risks and recommendations discovered within your Zscaler environment.

Insights provides the following benefits and allows you to:

- Analyze your organization's risk exposure against potential cyber attacks or data loss.
- Remediate risks using the recommended actions or follow the documentation links provided to configure stronger policies to attain a healthy risk score.

## About the Insights Page

On the Insights page, you can do the following:

1. View the category-based risk score for your organization.
2. View a list of all problems discovered by the Risk360 service. For each problem, you can see the following information:
  - The problem title, its category, and the day it was generated.
  - **Problem**: The statement explaining the problem.
  - **Recommendation**: The recommendation to remediate the problem.
  - **Trend**: The section shows the problem trend (if applicable).
3. Analyze the problem further using the Explore link. To learn more, see [Exploring Problems](https://help.zscaler.com/risk360/exploring-problems).

[Image: The Insights page in the Risk360 Portal]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/about-role-management-risk360","lastmod":"2026-10-27T22:32Z","nid":"1456991"} -->
## About Role Management

- Source: https://help.zscaler.com/risk360/about-role-management-risk360
- Product: Risk360
- Path: Risk360 Help > Role Management > About Role Management
- Last modified: 2026-10-27T22:32Z
- Summary: Information on managing roles in the Zscaler Admin Console.

The roles that are assigned to admins dictate the level of access they have to the Risk360 features in the Experience Center. Zscaler provides a default super admin role that has full access to the Risk360. This role is assigned to the default admin, but you can assign this role to other admins as necessary.

Roles provide the following benefits and enable you to:

- Configure admins for Risk360 features based on their role.
- Assign roles to admins to maintain hierarchy among the admins so that the admin can't modify the settings of an admin with a broader scope.
- View all the configured admins, their access levels, and other information.

## About the Role Management Page

On the Role Management page (Administration > Role Management > Risk360), you can do the following:

1. [Add an admin role](https://help.zscaler.com/risk360/adding-admin-roles-risk360).
2. Search for a configured admin role.
3. [Modify the table and its columns](https://help.zscaler.com/unified/using-tables).
4. View a list of all admin roles configured for your organization. For each role, you can view the following information:
  - **Full Access**: The areas of Risk360 where admins with this role have full access.
  - **View-Only Access**: The areas of Risk360 where admins with this role have view-only access.
  - **Name**: The name of the role.
5. View a configured admin role.
6. Edit a configured admin role with lesser scope.

[Image: Role Management Page for Risk360]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/about-seeds-management","lastmod":"2026-10-27T22:36Z","nid":"1504376"} -->
## About Seeds Management

- Source: https://help.zscaler.com/risk360/about-seeds-management
- Product: Risk360
- Path: Risk360 Help > Seed Management > About Seeds Management
- Last modified: 2026-10-27T22:36Z
- Summary: Information on managing domains for external surface attack analysis in the Zscaler Admin Console].

Seeds Management helps you manage domains that you want to analyze for external surface attacks. After you add the domains (manually or by uploading a CSV file), the Risk360 service performs weekly scans to identify publicly exposed assets within the domains for potential cyberattacks and helps you secure those exposed assets. The Risk360 service also quantifies the risk determined on various parameters for the exposed assets and visualizes them as factors on the [Factors](https://help.zscaler.com/risk360/viewing-risk-factors) page. You can add up to 10 domains for scanning. After adding the domains, the Risk360 service takes up to 24–48 hours to scan and analyze the domains.

Seeds Management provides the following benefits and allows you to:

- Monitor multiple organization domains for external surface attacks.
- Identify and report exposed assets to mitigate potential cyberattacks.
- Ensure security compliance and view quantified risk based on your external surface vulnerabilities.

## About the Seeds Management Page

On the Seeds Management page (Administration > Legacy Admin Management > Risk360), you can do the following:

1. View scan frequency that detects external surface vulnerabilities of the domains.
2. [Add a domain](https://help.zscaler.com/risk360/adding-domain-external-attack-surface-analysis).
3. [Add domains by uploading a CSV file](https://help.zscaler.com/risk360/adding-domains-using-csv).
4. View a list of added domains.
5. Delete a domain from the list.

[Image: Seeds Management Page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/adding-admin-roles-risk360","lastmod":"2026-10-29T15:49Z","nid":"1456996"} -->
## Adding Admin Roles

- Source: https://help.zscaler.com/risk360/adding-admin-roles-risk360
- Product: Risk360
- Path: Risk360 Help > Role Management > Adding Admin Roles
- Last modified: 2026-10-29T15:49Z
- Summary: How to add administrator roles in the Zscaler Admin Console.

Configuring the Risk360 admin role is one of the tasks you must complete when configuring role-based administration.

## Prerequisites

When configuring roles:

- You must have the proper permissions to configure a role.
- You must have organizational scope.

## Adding Admin Roles

To configure admin roles:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Administration**> **Role Management**>**Risk360**.
2. Click **Add Risk360 Role**.

The **Add Risk360 Role** window appears.

1. In the **Add Risk360 Role** window:
  - **Name**: Enter a namefor the admin role.
  - **Permissions**: Permissions allow you to control an admin's access to the major Risk360 features. For each admin, you must select permissions in the following categories:
    - Dashboard
    - Administrator Management
    - User Management
    - Remote Assistance Management

See image.

1. Click **Save**.

You can edit or delete admin roles at any time.

In **Dashboard**, admins can view the Risk360 dashboard that enables real-time visibility into your organization's risk measurements and metrics in a range of areas.

Choose one of the following permissions:

- **View** **Only**: Allows admins to view the dashboard.
- **None**: Doesn’t allow access to the dashboard.

In **Administration Management**, admins can add other admins, create roles, and view user information.

Choose one of the following permissions:

- **Full**: Allows admins full access and editing privileges for the following pages.
  - **Administrator Management**
    - **Administrators**: Admins can add, edit, and delete admin accounts.
    - **Auditors**: Admins can view the auditors.
    - **Administrator Management**: Admins can configure password expiration and SAML single sign-on for admins.
  - **Role Management**: Admins can only add, edit, and delete roles that have equal or lesser scope.
- **View Only**: Allows admins to view, but not edit, the following pages.
  - Administrator Management
  - Role Management
- **None**: Doesn’t allow admins access to **Administration Management**.

In **User Management**, admins can view users, groups, and department information.

Choose one of the following permissions:

- **View** **Only**: Allows admins to view the User Management page.
- **None**: Doesn’t allow access to the User Management page.

In **Remote Assistance Management**, admins can allow Zscaler Support to securely and remotely log in to your Zscaler Admin Console.

Choose one of the following permissions:

- **Full**: Allows admins to access the Remote Assistance.
- **View** **Only**: Allows admins to view the Remote Assistance.
- **None**: Doesn’t allow access to the Remote Assistance.

[Image: Add Risk360 Role Window]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/adding-domain-external-attack-surface-analysis","lastmod":"2026-09-29T08:17Z","nid":"1504406"} -->
## Adding a Domain for External Attack Surface Analysis

- Source: https://help.zscaler.com/risk360/adding-domain-external-attack-surface-analysis
- Product: Risk360
- Path: Risk360 Help > Seed Management > Adding a Domain for External Attack Surface Analysis
- Last modified: 2026-09-29T08:17Z
- Summary: Information on how to add domains for external attack surface analysis in the Zscaler Admin Console.

You can add domains on the Seeds Management page to run frequent scans on them to detect vulnerabilities for external attack surfaces. The Risk360 service then quantifies the risk determined on various parameters for potential breach and visualizes the risk as factors on the [Factors](https://help.zscaler.com/unified/viewing-risk-factors) page.

To add a domain:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Administration**>**Legacy Admin Management**>**Risk360**.
2. In the **Domains** field, enter the domain that you want to scan for external attack surface analysis. You can add up to 10 domains.
3. Click **Add**. See image.

The domain is added successfully. The Risk360 service takes up to 24–48 hours to scan and analyze the domains.

[Image: Adding Domains on Seeds Management Page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/adding-domains-using-csv","lastmod":"2026-10-16T01:48Z","nid":"1504411"} -->
## Adding Domains Using a CSV

- Source: https://help.zscaler.com/risk360/adding-domains-using-csv
- Product: Risk360
- Path: Risk360 Help > Seed Management > Adding Domains Using a CSV
- Last modified: 2026-10-16T01:48Z
- Summary: Information on how to add domains for external attack surface analysis in the Zscaler Admin Console.

You can add domains on the Seeds Management page to run frequent scans on them to detect vulnerabilities for external attack surfaces. The Risk360 service then quantifies the risk determined on various parameters on exposed assets for potential breach and visualizes them as factors on the [Factors](https://help.zscaler.com/risk360/viewing-risk-factors) page.

To add domains:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Administration**>**Legacy Admin Management**>**Risk360**.
2. In the **Domains** field, click **Upload File**.
3. Click **Download CSV Template**. A CSV template for uploading the domains is downloaded to your device. See image.
4. Update the file with the list of domains that you want to scan for external attack surface analysis. You can add up to 10 domains. See image.
5. Click **Upload File**, go to the file on your device, and select the file.
6. After a successful upload message is displayed, click **Save**. If an error message is displayed, ensure that the domains are added in the correct format in the CSV file and reupload the file. The [Seeds Management](https://help.zscaler.com/risk360/about-seeds-management) page displays all the domains from the CSV file. The Risk360 service takes up to 24–48 hours to scan and analyze the domains.

[Image: Upload CSV window]

[Image: CSV Format]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/analyzing-asset-risk","lastmod":"2025-01-02T00:30Z","nid":"1486861"} -->
## Analyzing an Asset Risk

- Source: https://help.zscaler.com/risk360/analyzing-asset-risk
- Product: Risk360
- Path: Analyzing an Asset Risk
- Last modified: 2025-01-02T00:30Z
- Summary: Information on analyzing risk for an asset in the Risk360 Admin Portal.

When you click an asset on the [Assets](https://help.zscaler.com/risk360/about-asset-level-risk) page, you are redirected to the Asset Details page where you can view the asset's risk score, its risk score trend, location, events that contributed to the risk score change, metadata information, etc. Asset-level risk monitoring is vital in maintaining a healthy risk score and protecting your organization from various security incidents specific to the asset type, location, user, and other parameters that malicious actors can potentially target.

See image.

## Analyzing an Asset Risk

The Asset Details page (Assets > Click an asset from the Risky Asset Inventory table) consists of the following sections:

### Asset Risk Score

This section shows the Zscaler-computed risk score for the asset. The following severities appear for the score ranges:

- Low (1–25)
- Medium (26–50)
- High (51–75)
- Critical (76–100)

See image.

### Asset Risk Score Trend

The graph shows the Zscaler-computed risk score trend. Hover over a point in the graph to view the risk score for that date.

See image.

### Asset Details

This section shows the following metadata for the asset:

- **Asset ID**: The unique ID assigned to the asset by the Zscaler service.
- **Username**: The name of the user with whom the asset is associated.
- **Private IP**: The IP address of the asset.
- **Egress IP**: The gateway IP address that sends the local network traffic to other networks on the internet.
- **Location**: The location ID assigned to the asset's workplace. Displays Road Warrior if the asset isn't tied to a location.
- **Department**: The department to which the asset belongs.
- **Asset Type**: The type of asset (iOS, Android OS, etc.).
- **Last Seen**: The time and date when the last activity was observed on the asset.
- **Authentication Status**: Indicates whether the asset is authenticated or not.
- **Enrolled Device Type Version**: The [Zscaler Client Connector version](https://help.zscaler.com/zscaler-client-connector/viewing-information-about-zscaler-client-connector#app-version) installed on the asset.
- **Device Hostname**: The unique ID assigned to the asset to identify it on the internet.
- **OS Type**: The asset's operating system.
- **OS Version**: The operating system version information.

See image.

### Asset Location

This section shows where the asset is located on the map. Hover over the asset to view the city and country information.

See image.

### Events Contributing to Risk Score for Last 7 Days

This section lists the top events observed within the last 7 days that have contributed to the risk score change of the asset. These events are listed in ascending order with the timestamp. For each event, you can view the:

- Threat Category
- Threat Name
- URL Category
- URL Name

You can click the **Export**icon () to download the risky events to a CSV file and click **View All Events** to view all the risky events in a drawer.

See image.

[Image: Asset Details Page]

[Image: Asset Risk Score]

[Image: Asset Risk Score Trend]

[Image: Asset Details]

[Image: Asset Location]

[Image: Events Contributing to Risk for Last 7 Days Section]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/assessing-compliance","lastmod":"2026-10-30T21:06Z","nid":"1546771"} -->
## Assessing Compliance

- Source: https://help.zscaler.com/risk360/assessing-compliance
- Product: Risk360
- Path: Risk360 Help > Dashboard & Analytics > Assessing Compliance
- Last modified: 2026-10-30T21:06Z
- Summary: Information about risk frameworks and how Risk360 helps you identify and analyze your security stance in accordance with these frameworks.

The integration of various risk frameworks with Risk360 helps you identify, assess, mitigate, and monitor risk, ensuring informed decision-making and abiding by regulatory compliance mandated or recommended based on your organization's geography and industry.

The Risk360 service supports the following risk frameworks (Analytics > Risk360 > [select a framework]):

- ISO27001
- MITRE ATT&CK
- NIST CSF
- NIST SP 800-53
- DORA
- NIS2
- HIPAA
- PCI DSS
- CIS
- CAF
- HITRUST
- HECVAT
- SOC 2
- GDPR

## Analyzing the Framework

The framework page shows all the control IDs and maps these IDs to your current Zscaler protections and provides you with a holistic, as well as in-depth analysis for each technique. The page also shows any policy misconfigurations that are refraining you from securing techniques that can be reconfigured to strengthen your security stance.

Each tile shows the name of the technique and the ID. When you click a tile, it opens all the sub-techniques under it. The tiles highlighted in blue indicate that they are covered by Zscaler protection, and the green or red color at the right side of these tiles indicates whether the protection is configured correctly or not.

You can search for a technique by its name or the factor mapped to it.

### Overview

The Legend section provides the following overview:

- The donut chart shows the split between the number of techniques covered by Zscaler and those that are not. The center of the donut chart shows the total percentage of technique coverage.
- **Configurations**: This section shows the number of configurations or policies that are misconfigured and configured correctly for your organization.
- You can show or hide this section by using the arrow at the top right of this section.

See image.

### Drawer View

Click a technique or sub-technique to view the following information in a drawer view to the right side of the page:

- Techniques
- Sub-Techniques

The ISO 27001 is a set of standards for establishing, implementing, maintaining, and continually improving an information security management system (ISMS) for any organization. This helps your organization become more resilient to cyberattacks, maintain data integrity, confidentiality, and availability, while also achieving significant cost savings.

MITRE ATT&CK is a cybersecurity framework funded by the US government that is used to detect, identify, and classify various tactics, techniques, and procedures (TTPs) used for cyberattacks by attackers. It helps you assess your organization's security posture and calculate the risk of a cyberattack.
The MITRE ATT&CK framework assumes the attacker's point of view to navigate through your organization's network. This helps in highlighting the attacker's journey from the point of access to a potential data exfiltration, among other harmful acts.

To learn more, refer to the [MITRE ATT&CK website](https://attack.mitre.org/).

The National Institute of Standards and Technology (NIST) cybersecurity framework (CSF) is a set of recommendations and processes that you can implement and follow to strengthen your organization's security posture against malicious attackers that also provides guidance on how to respond and recover from a security breach event.
The NIST CSF is considered a very high-standard risk management tool across the industry as it provides great value at any stage of your cybersecurity journey. The Risk360 service supports both versions of NIST CSF (1.1 and 2.0) in the Zscaler Admin Console. You can use both versions of the framework to manage your organization's risk.

The National Institute of Standards and Technology (NIST) Special Publication (SP) 800-53 is a set of structured security and privacy controls applicable specifically to federal information systems and organizations. It provides guidance on how to implement, assess, and strengthen an organization's security posture against malicious attackers while also making them breach ready with respond and recovery catalogs. The NIST SP 800-53 helps federal agencies and organizations comply with the mandatory Federal Information Security Management Act (FISMA) and other applicable laws and regulations for security.
While NIST CSF provides a comprehensive set of best practices for organizations to follow, the NIST SP 800-53 provides specific security controls that must be implemented by federal agencies and organizations.

The Network and Information Security Directive 2 (NIS2) is a European Union (EU) law that aims to improve cybersecurity across member states. A set of firm requirements for organizations in essential sectors, including risk management, incident reporting, and supply chain security, to create a common, high level of network and information security throughout the EU.

To learn more, refer to the [NIS2 Directive Document](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32022L2555).

The Digital Operational Resilience Act (DORA), a European Union (EU) regulation for the financial sector that mandates strong cybersecurity resilience and risk management for financial entities and critical Information and Communication Technology (ICT) third-party providers.

To learn more, refer to the [DORA Directive Document](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32022R2554&from=EN).

The Health Insurance Portability and Accountability Act (HIPAA) is a mandatory compliance framework for the healthcare industry or entities that interact with the United States' patient health information (PHI).

To learn more, refer to the [Health and Human Services Website](https://www.hhs.gov/hipaa/index.html).

The Payment Card Industry Data Security Standard (PCI DSS) is a mandatory security framework for all entities that store, process, or transmit cardholder's payment data.

To learn more, refer to the [PCI Security Standards Website](https://www.pcisecuritystandards.org/).

The Center for Internet Security (CIS) Critical Security Controls are a prescriptive, tactical, prioritized, and simplified set of best practices designed to strengthen your cybersecurity posture.

To learn more, refer to the [CIS Website](https://www.cisecurity.org/controls).

The Cyber Assessment Framework (CAF) is a standardized, outcome-focused compliance developed by the UK's National Cyber Security Centre (NCSC) in 2018 to help organizations evaluate and improve their cyber resilience.

To learn more, refer to the [National Cyber Security Centre Website](https://www.ncsc.gov.uk/collection/cyber-assessment-framework).

The HITRUST compliance is a comprehensive and certifiable security framework that integrates with multiple standards to help organizations with risk compliance and cyber resilience.

To learn more, refer to the [HITRUST Website](https://hitrustalliance.net/).

The Higher Education Community Vendor Assessment Toolkit (HECVAT) is developed by EDUCAUSE as a questionnaire framework intended for colleges and universities to evaluate compliance of their vendors.

To learn more, refer to the [EDUCAUSE Website](https://www.educause.edu/higher-education-community-vendor-assessment-toolkit).

System and Organization Controls 2 is a compliance standard for organizations that handle customer data, such as cloud providers and Software as a Service vendors. Based on the American Institute of Certified Public Accountants (AICPA) Trust Services Criteria, it focuses on controls for security, availability, processing integrity, confidentiality, and privacy.

To learn more, refer to the [AICPA Website](https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services).

The General Data Protection Regulation (GDPR) is a European Union (EU) regulation that protects the personal data and privacy of individuals in the EU. It applies to any organization that processes the personal data of EU residents, regardless of where the organization is located. Non-compliance can result in significant penalties.

To learn more, refer to the [GDPR Website](https://gdpr.eu/what-is-gdpr/).

- The name of the technique, its ID, and the state of the sub-techniques (i.e., whether it is Zscaler-protected or not).
- **Details**: A link that opens the PDF file where the technique is explained in detail.
- **Description**: A description of the technique. This field name differs depending on the framework you're viewing (e.g., NIST Description and ISO 27001 Description).
- **Zscaler Comment**: A note on how Zscaler can help mitigate the risk from this attack technique by using one of Zscaler's progressive protection portfolios. This field shows no information if the mitigation strategy isn't available.
- **TTP to Zscaler Product Mapping**: Maps the attack technique to the Zscaler feature responsible for protecting against these attack techniques, whether the features that are responsible for protecting against these tactics, techniques, and procedures (TTPs) are licensed by your organization or not, and the Risk360 category that the TTP falls under.
- **TTP to Risk360 Factor Mapping**: Maps all the attack sub-techniques to the [Risk360 Factors](https://help.zscaler.com/risk360/viewing-risk-factors) and shows the status of each sub-technique.
- **Notes**: Any notes that you added for the technique.

See image.

- The name of the technique, its ID, and the state of the sub-technique, whether it is covered by Zscaler protection or not.
- **Details**: A link that opens the PDF file where the technique is explained in detail.
- **Description**: A description of the technique. This field name differs depending on the framework you're viewing (e.g., NIST Description and ISO 27001 Description).
- **Zscaler Comment**: A note on how Zscaler can help mitigate the risk from this attack technique by using one of Zscaler's progressive protection portfolios. This field shows no information if the mitigation strategy isn't available.
- **TTP to 3rd Party Tools Mapping**: Shows whether the sub-technique is securely configured, misconfigured, or not covered by the any third-party security control policies.

See image.

### Hover-Over View

Hover over a technique or sub-technique tile to view the following information:

- Whether the protections against these attack techniques are misconfigured or configured correctly and if Zscaler protects your organization against this attack technique.
- **Zscaler Control**: The Zscaler feature that is responsible for helping protect against these attack techniques.
- **Related Risk360 Factors**: The [Risk360 Factors](https://help.zscaler.com/risk360/viewing-risk-factors) that are related to the attack.
- **Licensed?**: Whether or not you are subscribed to the Zscaler feature that protects against these attacks.
- **Notes**: Any notes that you added for the technique.

See image.

[Image: Sub-technique Drawer in NIST SP 800-53 framework]

[Image: TTP Drawer in NIST SP 800-53 framework]

[Image: Hover dialog in NIST SP 800-53 framework]

[Image: Legend Section in NIST SP 800-53 framework]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/configuring-alert-rule","lastmod":"2025-02-25T08:00Z","nid":"1483201"} -->
## Configuring an Alert Rule

- Source: https://help.zscaler.com/risk360/configuring-alert-rule
- Product: Risk360
- Path: Configuring an Alert Rule
- Last modified: 2025-02-25T08:00Z
- Summary: How to configure alert rules in the Risk360 Admin Portal.

You can configure alert rules for various criteria (i.e., financial loss or risk score changes at organization, category, factor group, or factor levels) that trigger an email or webhook notification to the recipients.

To configure an alert rule:

1. Go to **Alerts** > **Rules**.
2. Click **Add Alert Rule**.
3. Choose an existing rule template or start configuring from the beginning by clicking **Create New**. See image. The **Add Alert Rule** wizard appears.
4. In the **Add Alert Rule** wizard, complete the following steps: The alert rule is successfully created.
  - a. Define Criteria & Throttling
  - b. Configure Delivery Method

If you've selected a rule template, the service skips to the Configure Delivery Method section. However, you can click **Back**to edit the predefined values in the **Define Criteria &** **Throttling** section. In this section:

- **Criteria**: Set the criteria for the alert rule to be triggered:
  1. Select **All** or **Any** from the drop-down menu.
  2. Select the item for which you want to trigger the alert from **Org**, **Category**, **Factor Group**, or**Factor**.
  3. Based on your selection, the next drop-down menus are auto-populated. Select the required options.
  4. Select the operator for the criteria, i.e., equal to (**=**), greater than (**>**), less than (**<**), greater than or equal to (**≥**), less than or equal to (**≤**), **increases by**, or **decreases by**.
  5. Enter the value for the operator.
  6. Click **Add** to add another criterion to the rule. For example, see the following GIF to understand how to set the criteria for an alert to be triggered when the risk score for the Data Loss category exceeds 55. See image.
- **Expression Preview**: You can view a logical preview for the criteria set in the preceding fields. This field is uneditable.
- **Minimum Alert Throttling Criteria**: Enter the number of days the criteria must persist before triggering the alert notification.
- Click **Next**.

See image.

In the **Configure Delivery Method**section:

- **Rule Name**: Enter a name to identify the rule.
- **Severity**: Select the severity of the rule from **Critical**, **High**, **Medium**, or **Low**.
- **Status**: Select **Enabled** or **Disabled** for the rule.
- **Delivery Method**: Select the alert delivery methods from **Email**and**Webhook.**
- **Webhooks**: Select from the existing configured webhooks or configure a new webhook by clicking **Configure Webhooks** to receive alerts via webhooks. To learn more, see [Configuring Webhooks](https://help.zscaler.com/risk360/configuring-webhooks).
- **Email Recipient**: Enter the email address to which you want the alerts to be sent. To learn more about the information sent, see [Understanding the Alert Email](https://help.zscaler.com/risk360/understanding-alert-email).
- **Custom Message**: Enter a custom message that is displayed within the alert notification when this alert is triggered. This message is applicable for both email and webhooks.
- Click **Add**.

See image.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/configuring-alert-rule-risk360","lastmod":"2026-10-27T22:22Z","nid":"1546778"} -->
## Configuring an Alert Rule for Risk360

- Source: https://help.zscaler.com/risk360/configuring-alert-rule-risk360
- Product: Risk360
- Path: Risk360 Help > Alerts > Configuring an Alert Rule for Risk360
- Last modified: 2026-10-27T22:22Z
- Summary: How to configure alert rules in Risk360.

You can configure alert rules for various criteria (i.e., financial loss or risk score changes at organization, category, factor group, or factor levels) that trigger an email or webhook notification to the recipients.

To configure an alert rule:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Analytics** > **Risk360** > **Alerts** > **Rules**.
2. Click **Add Alert Rule**.
3. Choose an existing rule template or start configuring from the beginning by clicking **Create New**. See image. The **Add Alert Rule** wizard appears.
4. In the **Add Alert Rule** wizard, complete the following steps: The alert rule is successfully created.
  - a. Define Criteria & Throttling
  - b. Configure Delivery Method

If you've selected a rule template, the service skips to the Configure Delivery Method section. However, you can click **Back**to edit the predefined values in the **Define Criteria &** **Throttling** section. In this section:

- **Criteria**: Set the criteria for the alert rule to be triggered:
  1. Select **All** or **Any** from the drop-down menu.
  2. Select the item for which you want to trigger the alert from **Org**, **Category**, **Factor Group**, or**Factor**.
  3. Based on your selection, the next drop-down menus are auto-populated. Select the required options.
  4. Select the operator for the criteria, i.e., equal to (**=**), greater than (**>**), less than (**<**), greater than or equal to (**≥**), less than or equal to (**≤**), **increases by**, or **decreases by**.
  5. Enter the value for the operator.
  6. Click **Add** to add another criterion to the rule. For example, see the following GIF to understand how to set the criteria for an alert to be triggered when the risk score for the Data Loss category exceeds 55. See image.
- **Expression Preview**: You can view a logical preview for the criteria set in the preceding fields. This field is uneditable.
- **Minimum Throttling Criteria**: Enter the number of days the criteria must persist before triggering the alert notification.
- Click **Next**.

See image.

In the **Configure Delivery Method**section:

- **Rule Name**: Enter a name to identify the rule.
- **Severity**: Select the severity of the rule from **Critical**, **High**, **Medium**, or **Low**.
- **Status**: Select **Enabled** or **Disabled** for the rule.
- **Delivery Method**: Select the alert delivery methods from **Email**and**Webhook.**
- **Webhooks**: Select from the existing configured webhooks or configure a new webhook by clicking **Configure Webhooks** to receive alerts via webhooks. To learn more, see [Configuring Alert Webhooks for Risk360](https://help.zscaler.com/risk360/configuring-alert-webhooks-risk360).
- **Email Recipient**: Enter the email address to which you want the alerts to be sent. To learn more about the information sent, see [Understanding Alert Email for Risk360](https://help.zscaler.com/risk360/understanding-alert-email-risk360).
- **Custom Message**: Enter a custom message that is displayed within the alert notification when this alert is triggered. This message is applicable for both email and webhooks.
- Click **Add**.

See image.

[Image: Define Criteria & Throttling on the Add Alert Rule page for Risk360]

[Image: Basic Information and alert delivery method configuration in Risk360]

[Image: Adding Criteria GIF]

[Image: Templates for Risk360 alert rules]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/configuring-alert-webhooks-risk360","lastmod":"2026-10-27T07:13Z","nid":"1546779"} -->
## Configuring Alert Webhooks for Risk360

- Source: https://help.zscaler.com/risk360/configuring-alert-webhooks-risk360
- Product: Risk360
- Path: Risk360 Help > Alerts > Configuring Alert Webhooks for Risk360
- Last modified: 2026-10-27T07:13Z
- Summary: Information on configuring webhooks to deliver alerts in Risk360.

You can configure and use webhooks in an alert rule and assign multiple alert rules to the same webhook from your third-party provider for alert delivery.

To configure a webhook:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Analytics** > **Risk360** > **Alerts**> **Webhooks** > **Add Webhook**. The **Add New Webhook** drawer appears.
2. In the **Add New Webhook** drawer:
  - **Name**: Enter the name of the webhook.
  - **Status**: Select **Enabled** or **Disabled**for the webhook.
  - **URL**: Enter the URL of the webhook provider. Ensure the URL does not include any spaces.
  - **Authentication Type**: Select the authentication type for the webhook from **Basic**or **Token**. The webhook provider determines the authentication type used. Refer to your provider for details. See image.
    - Basic
    - Token
3. Click **Save** to save the webhook configuration. If the webhook is configured successfully, the [Alert Status](https://help.zscaler.com/risk360/about-alerts-risk360) field on the Webhooks page displays **Active**. If not, the field displays **Error**. To resolve the error, check for issues in the **URL** or the **Authentication Type** fields.

Enter a **Username**and**Password**. Password information is hidden by default. You can view it by clicking the **View** icon.

Enter the bearer token. A bearer token is a unique alphanumeric string used for authentication. You can obtain the bearer token from your webhook provider.

[Image: Add New Webhook]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/configuring-saml-admins-risk360","lastmod":"2024-10-28T21:39Z","nid":"1461806"} -->
## Configuring SAML for Admins in Risk360

- Source: https://help.zscaler.com/risk360/configuring-saml-admins-risk360
- Product: Risk360
- Path: Configuring SAML for Admins in Risk360
- Last modified: 2024-10-28T21:39Z
- Summary: Information about how to configure SAML for admins in the Risk360 Admin Portal.

The Zscaler service supports identity provider (IdP)-initiated SAML to authenticate admins. The admin can log in to the Risk360 Admin Portal directly from a Single Sign-On (SSO) provider's portal by clicking the Zscaler application icon. This feature also enables you to integrate admin authentication with your existing two-factor authentication solution.

Admins are not added through auto-provisioning. Rather, an admin must be added in the Risk360 Admin Portal and can then use SAML authentication to log into it. The Zscaler service does provide a password authentication option for admins, but the Zscaler service recommends that admins use SAML authentication to log in to the Risk360 Admin Portal. However, the service also recommends that you have at least one super admin with password authentication enabled to ensure an admin can still access the Risk360 Admin Portal if SAML servers external to the Zscaler service become unreachable. The Zscaler service supports SAML 2.0 and later.

## Prerequisites

Ensure you do the following before configuring SAML SSO for admins:

- Create admin accounts for your organization's admins. To learn more, see [Adding Admins](https://help.zscaler.com/risk360/adding-admins-risk360).
- Configure an IdP, such as [Okta](https://help.zscaler.com/risk360/saml-configuration-guide-okta), [Microsoft Entra ID](https://help.zscaler.com/risk360/saml-configuration-guide-entra-id), etc.
- Obtain the SAML certificate of the IdP. You upload this certificate to the Risk360 Admin Portal when you configure the service to use SAML.

If you are subscribed to the Authentication Service service, the Administrator Management page shows a link to the Authentication Service Admin Portal. You can manage your admins from the [Authentication Service Admin Portal](https://help.zscaler.com/zidentity/accessing-and-navigating-zidentity-admin-portal). To learn more, see [What Is Authentication Service?](https://help.zscaler.com/zidentity/what-zidentity)
See image.

## Configuring SAML SSO for Admins

To configure SAML SSO for admins in the Risk360 Admin Portal:

1. Go to**Administration**>**Administrator Management**.
2. Click the **Administrator Management** tab.
3. In the **SAML Authentication for Administrators** section:
  - **Enable** **SAML Authentication**: Enable to allow admins to log in to the Risk360 Admin Portal directly from your SSO provider portal. You must have already configured an IdP (e.g., ADFS, Okta, etc.) for your organization and added the admin account in the Risk360 Admin Portal (instead of using auto-provisioning).
  - **IdP SAML Certificate**:Upload the SAML public certificate that is used to verify the digital signature of the IdP. This is the base-64 encoded PEM format that you downloaded from the IdP. The file extension must be .pem or .cer and have no other periods (.) in the file name.

See image.

- Change the Windows Folder Properties to View and Edit Extensions

1. Start Windows 10 Control Panel.
2. Go to **Appearance & Personalization** > **File Explorer Options**.
3. When the **File Explorer Options** window appears, click the **View**tab.
4. In **Advanced settings:**, deselect **Hide extensions for known file types** to view extensions and click **OK**.
5. Rename the certificate to change the extension.

- **Download XML Metadata**:Download the XML metadata of the Zscaler service. The metadata details Zscaler SAML capabilities and is used for auto-configuration. Some IdPs require the metadata to configure service providers.
- **Issuer**: (Optional) Enter the IdP issuer associated with the Zscaler service, and click **Add Items**. You can enter multiple entries. Press `Enter` after each entry. You can add up to custom 25,000 URLs (across all categories). For item lists, you can view up to 500 items on a page; filter the list by searching for a word, phrase, or number contained in an item; and remove all items from the list (**Remove All**) or only items from a specific page (**Remove Page**). If you select **Remove All** or **Remove Page**, a confirmation window appears.

See image.

1. Click **Save** and [activate the change](https://help.zscaler.com/risk360/saving-and-activating-changes-risk360-admin-portal).

[Image: Screenshot highlighting the Upload button in the IdP Public SSL Certificate window.]

[Image: Screenshot of the SAML Authentication for Administrators section on the Administrator Management page.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/configuring-webhooks","lastmod":"2025-11-18T23:19Z","nid":"1483191"} -->
## Configuring Webhooks

- Source: https://help.zscaler.com/risk360/configuring-webhooks
- Product: Risk360
- Path: Configuring Webhooks
- Last modified: 2025-11-18T23:19Z
- Summary: Information on configuring webhooks to deliver alerts.

You can configure and use webhooks in an alert rule and assign multiple alert rules to the same webhook from your third-party provider for alert delivery.

To configure a webhook:

1. Go to **Alerts**> **Webhooks** > **Add Webhook**. The **Add New Webhook** drawer appears.
2. In the **Add New Webhook** drawer:
  - **Name**: Enter the name of the webhook.
  - **Status**: Select **Enabled** or **Disabled**for the webhook.
  - **URL**: Enter the URL of the webhook provider. Ensure the URL does not include any spaces.
  - **Authentication Type**: Select the authentication type for the webhook from **Basic**or **Token**. The webhook provider determines the authentication type used. Refer to your provider for details. See image.
    - Basic
    - Token
3. Click **Save** to save the webhook configuration. If the webhook is configured successfully, the [Alert Status](https://help.zscaler.com/risk360/about-alerts) field on the Webhooks page displays **Active**. If not, the field displays **Error**. To resolve the error, check for issues in the **URL** or the **Authentication Type** fields.

Enter a **Username**and**Password**. Password information is hidden by default. You can view it by clicking the **View** icon.

Enter the bearer token. A bearer token is a unique alphanumeric string used for authentication. You can obtain the bearer token from your webhook provider.

[Image: Add Webhook Drawer]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/customizing-your-admin-account-settings","lastmod":"2023-11-07T05:26Z","nid":"1461906"} -->
## Customizing Your Admin Account Settings

- Source: https://help.zscaler.com/risk360/customizing-your-admin-account-settings
- Product: Risk360
- Path: Customizing Your Admin Account Settings
- Last modified: 2023-11-07T05:26Z
- Summary: How to customize your admin account settings in the Risk360 Admin Portal.

The Risk360 service automatically creates a profile for each admin account where you can change your password, admin portal color theme, etc.

- Applying a Color Theme to the Risk360 Admin Portal for Your Profile
- Viewing or Customizing Your Profile

To apply a color them to the Risk360 Admin Portal for your profile:

1. Go to any of the Administration pages. The left-side navigation is updated to show the **User**icon.
2. Hover over the **User** icon to view the **Account** pane.
3. Choose one of the following color themes for your Risk360 Admin Portal.
  - Default
  - Blue
  - Dark blue

The selected color theme is only applicable to your admin profile.

See image.

To view or customize your Risk360 Admin Portal profile:

1. Go to any of the Administration pages. The left-side navigation is updated to show the **User**icon.
2. Click the **User** icon.

The**My Profile** page appears:

1. On the **My Profile** page:
  - **User Name**: Your login ID assigned when your admin account was created.
  - **Password**: Change your password for the Risk360 Admin Portals. The Zscaler service applies the strongest restrictions and complexity. The password must contain at least 8 characters and include one number, one uppercase character, and one special character. Only ASCII characters are allowed.
  - **Language**: By default, the Risk360 Admin Portal is displayed in English. You can change the language to French, German, Japanese, Spanish, or Simplified Chinese.
  - **Auto Refresh Dashboard?**: Enable the dashboards to automatically refresh every 15 minutes.
  - **Policy Information**: Enable to display policy descriptions at the top of each policy window in the Risk360 Admin Portal.
  - **Timezone**: When the Zscaler service saves transactions, it uses UTC (Coordinated Universal Time). The time zone is used only for exporting logs to CSV files. It does not affect the generated logs in the Risk360 Admin Portal because the system time zone determines the time stamp of the generated logs.

See image.

1. Click **Save** and [activate the change](https://help.zscaler.com/risk360/saving-and-activating-changes-risk360-admin-portal.).

[Image: Screenshot of Zscaler admin portal user icon]

[Image: The My Profile page in the ZIA Admin Portal]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/downloading-risk-reports","lastmod":"2026-10-27T07:59Z","nid":"1546770"} -->
## Downloading Risk Reports

- Source: https://help.zscaler.com/risk360/downloading-risk-reports
- Product: Risk360
- Path: Risk360 Help > Dashboard & Analytics > Downloading Risk Reports
- Last modified: 2026-10-27T07:59Z
- Summary: Information about how to download various risk reports in the Zscaler Admin Console.

You can download various risk-related reports from the Reports page (Analytics > Reports > Risk360 Reports). The page contains the following reports and documents:

- **CISO Board Slides**: The slides provide customers with extensive insight into how Risk360 is helping quantify and measure risk in their network. A new slide is generated for a period of 7 days. The reports are securely stored as a PowerPoint file.
- **Attack Surface Report**: A report that provides you with the details of your organization's exposed applications and servers to a public network, such as the internet, and their possible exploitation.
- **Cybersecurity Maturity Assessment**: A report that provides a holistic view of your zero trust journey. It is generated by a custom large language model (LLM) developed by Zscaler.
- **SEC Disclosures**: A document with a sample format and content that can be a helpful starting point for security and legal teams in addressing the Securities and Exchange Commission's (SEC's) new cyber risk reporting regulations.
- **Miscellaneous**: Various materials on risk management, including books published on how board members can manage cyber risk and how translating cybersecurity into financial terms enables strategic decision-making.
- **Risk Management Mitigation Strategy Report**: A report that outlines the mitigation strategy for important risk factors impacting your organization's risk. This report is autogenerated once a week.
- **Operating Entity Risk**: A weekly and on-demand report for portfolio risk assessment by quantifying risk at the operating entity level.
- **Cyber Insurance Addendum**: A comprehensive quarterly and on-demand report of your zero trust security posture for cyber insurance underwriters.

Click **View All** to view all the reports for a specific category.

[Image: Download various risk reports for Risk360]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/editing-or-deleting-items-risk360","lastmod":"2024-09-30T06:34Z","nid":"1461851"} -->
## Editing or Deleting Items in Risk360

- Source: https://help.zscaler.com/risk360/editing-or-deleting-items-risk360
- Product: Risk360
- Path: Editing or Deleting Items in Risk360
- Last modified: 2024-09-30T06:34Z
- Summary: How to edit or delete items in the Risk360 Admin Portal.

In the Risk360 Admin Portal, you can edit, or delete items you've configured. For example, you can do so with administrative items such as admins and roles you configure in the Risk360 Admin Portal.

## Editing Items

To edit items:

1. Navigate to the item you want to edit. In this example, it's an admin.
2. Click the **Edit** icon for that item.
3. Make your edits and save the changes.

See image.

## Deleting Items

To delete items:

1. Navigate to the item you want to delete. In this example, it's an admin.
2. Click the ellipsis for that item.
3. Click **Delete**.

See image.

[Image: Delete Button]

1. A confirmation message appears. If you are sure you want to delete the item, click **Delete**.

See image.

[Image: Deleting Item Warning Screenshot]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/exploring-problems","lastmod":"2024-02-16T06:23Z","nid":"1458621"} -->
## Exploring Problems

- Source: https://help.zscaler.com/risk360/exploring-problems
- Product: Risk360
- Path: Exploring Problems
- Last modified: 2024-02-16T06:23Z
- Summary: Information on how to explore a risk problem on the Explore page in the Risk360 Portal.

The Explore page (Insights > click the Explore link on a problem card) shows in-depth analysis of a problem by presenting multiple sections highlighting the affected areas within your organization. The following screenshot illustrates an example problem analyzed on the Explore page. You can scroll down to view all the sections available for that problem.

[Image: The Explore page in the Risk360 Portal]

Click the Investigate link available for each section and you're redirected to the [Investigate](https://help.zscaler.com/risk360/investigating-sections-problem) page where you can view detailed data for the sections in a tabular form.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/exploring-risk-problems","lastmod":"2026-10-13T23:40Z","nid":"1546766"} -->
## Exploring Risk Problems

- Source: https://help.zscaler.com/risk360/exploring-risk-problems
- Product: Risk360
- Path: Risk360 Help > Dashboard & Analytics > Exploring Risk Problems
- Last modified: 2026-10-13T23:40Z
- Summary: Information on how to explore a risk problem on the Explore page in the Admin Portal.

The Explore page (Analytics > Risk360 > Insights > [click the Explore link on a problem card]) shows in-depth analysis of a problem by presenting multiple sections highlighting the affected areas within your organization. The following screenshot illustrates an example problem analyzed on the Explore page. You can scroll down to view all the sections available for that problem.

[Image: The Explore page in the Risk360 Portal]

Click the Investigate link available for each section and you're redirected to the [Investigate](https://help.zscaler.com/risk360/investigating-sections-risk-problem) page where you can view detailed data for the sections in a tabular form.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/integrating-3rd-party-connectors-risk-factors","lastmod":"2026-10-28T21:06Z","nid":"1546620"} -->
## Integrating 3rd-Party Connectors for Risk Factors

- Source: https://help.zscaler.com/risk360/integrating-3rd-party-connectors-risk-factors
- Product: Risk360
- Path: Risk360 Help > 3rd-Party Integration > Integrating 3rd-Party Connectors for Risk Factors
- Last modified: 2026-10-28T21:06Z
- Summary: Information about 3rd-party app integration for risk factors in the Risk360.

The Risk360 service's integration with Zscaler Data Fabric helps in providing better security and a risk assessment that creates a holistic risk quantification environment observed for Zscaler and other third-party technologies. Data Fabric ingests Zscaler and third-party data sources and then harmonizes, deduplicates, correlates, and enriches the ingested data that is used in the Risk360 service for risk quantification. You can configure connectors in the Data Fabric to ingest third-party data sources.

Reach out to your Zscaler Account team to define and implement third-party custom risk factors to serve your organization's specific requirements. Third-party integration is available with the Risk360 Advanced license.

The following out-of-the-box risk factors based on third-party data sources are available in the Risk360 Admin Portal with a connector configuration:

| Factor Name | Connector Name |
| --- | --- |
| CrowdStrike - Zero Trust Score | CrowdStrike Crowdscore |
| CrowdStrike - Endpoint Security CrowdScore | CrowdStrike Crowdscore |
| CrowdStrike - Unsupported Devices | CrowdStrike Environment Assets |
| CrowdStrike - Unmanaged Devices | CrowdStrike Environment Assets |
| CrowdStrike - End-of-Life Operating System | CrowdStrike Environment Assets |
| CrowdStrike - Critical Domain Users Having High Privileges | CrowdStrike Identity Protection - Domain Users |
| CrowdStrike - Identity Protection for Active Directory | CrowdStrike Identity Protection - Security Assessment |
| CrowdStrike - Critical and High Incidents | CrowdStrike Incidents |
| CrowdStrike - High Severity XDR Detections | CrowdStrike Alerts |
| Critical and High Severity Vulnerabilities | CrowdStrike Vulnerabilities Qualys Vulnerabilities Tenable Vulnerability Management Rapid7 InsightVM Wiz Vulnerability Findings Microsoft Defender for Endpoints - Vulnerabilities |
| Highly Exploitable Vulnerabilities | CrowdStrike Vulnerabilities Qualys Vulnerabilities Tenable Vulnerability Management Rapid7 InsightVM Wiz Vulnerability Findings Microsoft Defender for Endpoints - Vulnerabilities |
| Unaddressed Critical and High Severity Vulnerabilities | CrowdStrike Vulnerabilities Qualys Vulnerabilities Tenable Vulnerability Management Rapid7 InsightVM Wiz Vulnerability Findings Microsoft Defender for Endpoints - Vulnerabilities |
| Is WAF Enabled Is WAF Enforced Is DDoS Protection Enabled | F5 WAF Data |

Refer to the following deployment guides for configuring connectors in Zscaler Data Fabric to implement the preceding factors:

- Deployment Guides

| Connector | Deployment Guides |
| --- | --- |
| Microsoft Defender for Endpoints - Vulnerabilities | [Zscaler UVM and Microsoft Services Deployment Guide](https://help.zscaler.com/zscaler-technology-partners/zscaler-and-microsoft-services-deployment-guide) |
| CrowdStrike Incidents CrowdStrike Alerts CrowdStrike Environment Assets CrowdStrike Vulnerabilities | [Zscaler and CrowdStrike Deployment Guide](https://help.zscaler.com/zscaler-technology-partners/zscaler-and-crowdstrike-deployment-guide) |
| Qualys Vulnerabilities | [Zscaler UVM and Qualys Deployment Guide](https://help.zscaler.com/zscaler-technology-partners/zscaler-and-qualys-deployment-guide) |
| Tenable Vulnerability Management | [Zscaler UVM and Tenable Deployment Guide](https://help.zscaler.com/zscaler-technology-partners/zscaler-and-tenable-deployment-guide) |
| Wiz Vulnerability Findings | [Zscaler UVM and Wiz Deployment Guide](https://help.zscaler.com/zscaler-technology-partners/zscaler-and-wiz-deployment-guide) |
| Rapid7 InsightVM | [Zscaler and Rapid7 Deployment Guide](https://help.zscaler.com/zscaler-technology-partners/zscaler-and-rapid7-deployment-guide) |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/investigating-sections-problem","lastmod":"2025-06-18T07:19Z","nid":"1461846"} -->
## Investigating Sections of a Problem

- Source: https://help.zscaler.com/risk360/investigating-sections-problem
- Product: Risk360
- Path: Investigating Sections of a Problem
- Last modified: 2025-06-18T07:19Z
- Summary: Information about how to investigate the Explore page sections in the Risk360 Admin Portal.

When you click on the Investigate link for a section on the [Explore](https://help.zscaler.com/risk360/exploring-problems) page, you are redirected to the Investigate page where you can view the data shown in the section in detail for each asset involved in the section (e.g., server, ports, etc.). You can filter the table using the available filter options to narrow your search. The filter options vary based on the section that you investigate.

If available, you can include or exclude an entity in the table from risk score computation by providing an explanation:

1. Enable or disable the **Include** toggle of your choice. See image.
2. Click **Save**. The **Entity Override Note** window appears.
3. In the **Entity Override Note** window, provide an explanation as to why you chose to include or exclude the entity. See image.
4. Click **Save**. You can modify the **Include** toggle for multiple entities at once and provide an explanation in the same **Entity Override Note** window.

The changes made by the admin are captured in the [audit logs](https://help.zscaler.com/risk360/about-audit-logs) with the username and reason provided for the override.

The following screenshot illustrates an example section from a problem analyzed on its Investigate page:
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/investigating-sections-risk-problem","lastmod":"2026-10-13T23:43Z","nid":"1546767"} -->
## Investigating Sections of a Risk Problem

- Source: https://help.zscaler.com/risk360/investigating-sections-risk-problem
- Product: Risk360
- Path: Risk360 Help > Dashboard & Analytics > Investigating Sections of a Risk Problem
- Last modified: 2026-10-13T23:43Z
- Summary: Information about how to investigate the Explore page sections in the Admin Portal.

When you click on the Investigate link for a section on the [Explore](https://help.zscaler.com/risk360/exploring-risk-problems) page, you are redirected to the Investigate page where you can view the data shown in the section in detail for each asset involved in the section (e.g., server, ports, etc.). You can filter the table using the available filter options to narrow your search. The filter options vary based on the section that you investigate.

If available, you can include or exclude an entity in the table from risk score computation by providing an explanation:

1. Enable or disable the **Include** toggle of your choice. See image.
2. Click **Save**. The **Entity Override Note** window appears.
3. In the **Entity Override Note** window, provide an explanation as to why you chose to include or exclude the entity. See image.
4. Click **Save**. You can modify the **Include** toggle for multiple entities at once and provide an explanation in the same **Entity Override Note** window.

The changes made by the admin are captured in the [audit logs](https://help.zscaler.com/risk360/about-audit-logs) with the username and reason provided for the override.

The following screenshot illustrates an example section from a problem analyzed on its Investigate page:
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/managing-financial-risk-settings","lastmod":"2026-10-27T07:53Z","nid":"1546775"} -->
## Managing Financial Risk Settings

- Source: https://help.zscaler.com/risk360/managing-financial-risk-settings
- Product: Risk360
- Path: Risk360 Help > Financial Risk > Managing Financial Risk Settings
- Last modified: 2026-10-27T07:53Z
- Summary: Information on managing financial risk settings in the Zscaler Admin Console.

You can customize the parameters of the financial model that determines the financial exposure of your organization.

To customize the parameters:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Analytics > Risk360 > Financial Risk** > **Settings**. The **Financial Risk Settings** drawer appears.
2. Under the**Default Values**, you can view the default values set for your organization during onboarding. To customize these values, under **Customized Values**: See image.
  - **Industry Vertical**: Select the industry vertical that best represents your organization.
  - **Industry Annual Revenue Range**: Select the annual revenue range for the organization's industry vertical.
  - **Financial Loss Range**: Enter the lower and upper bounds of the financial loss, in case your organization faces a breach. These values are used for simulating financial loss estimations within the set range.
3. Click **Save**. You can click **Reset to Default** if you want the Risk360 service to use the default values for calculation.

The [Financial Risk](https://help.zscaler.com/unified/viewing-financial-risk) model inherits the latest values from the preceding settings to perform loss estimations.

[Image: The Financial Risk Settings showing the fields for the Default Values and Customized Values]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/managing-operating-entity-risk-report-settings","lastmod":"2025-10-25T07:06Z","nid":"1529930"} -->
## Managing Operating Entity Risk Report Settings

- Source: https://help.zscaler.com/risk360/managing-operating-entity-risk-report-settings
- Product: Risk360
- Path: Managing Operating Entity Risk Report Settings
- Last modified: 2025-10-25T07:06Z
- Summary: Information on managing the Operating Entity settings in the Risk360 Admin Portal.

You can customize the operating entity settings to set the entity source based on which Operating Entity Risk Report is generated for your organization.

To customize the parameters:

1. Go to the **Account** page.
2. In the **Operating Entity Settings** section: See image.
  1. **User-to-Operating Entity Mapping Source**: Select the operating entity source. Currently, only Zscaler Internet Access (ZIA) is supported as the source.
  2. **Operating Entity Type**: Select the entity type as **Departments** or **Groups**.
3. Click **Save**.

The settings are successfully saved, and the next [Operating Entity Risk Report](https://help.zscaler.com/risk360/downloading-risk-reports) is generated based on the newly saved settings.

[Image: Operating Entity Settings on the Account page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/managing-peer-score-settings","lastmod":"2026-10-14T00:49Z","nid":"1546772"} -->
## Managing Peer Score Settings

- Source: https://help.zscaler.com/risk360/managing-peer-score-settings
- Product: Risk360
- Path: Risk360 Help > Dashboard & Analytics > Managing Peer Score Settings
- Last modified: 2026-10-14T00:49Z
- Summary: Information on managing peer score settings in the Risk360 Dashboard.

The Peer Score Settings drawer (Analytics > Risk360 > click the Settings icon in the Risk Score Trend section) shows the strategy selected for calculating your industry's peer risk score. The defaultstrategy is Zscaler-defined. You can add, modify, or delete custom strategies for peer score calculation.

## Adding a Strategy

To add a new peer score calculation strategy:

1. Click **Add Custom Strategy**. The **Add Custom Strategy** drawer appears.
2. In the **Add Custom Strategy** drawer, enter a name for the strategy in the **Name** field.
3. Click **Add Attribute** to select from the following attributes in the strategy: See image.
  - **Industry Vertical**: Select your industry vertical from the drop-down menu.
  - **Geographical Region**: Select your organization's geographical region from the drop-down menu.
  - **Revenue ID**: Select your organization's revenue range from the drop-down menu.
4. Click **Save**. The strategy is successfully added to the list of strategies.
5. Select the strategy and click **Save**to use this strategy for peer score calculations.

## Modifying a Strategy

1. Click the **Edit**icon for the strategy you want to modify. The **Edit Custom Strategy** drawer appears. See image.
2. In the **Edit Custom Strategy** drawer, make changes to the strategy. See image.
3. Click **Save**. The strategy is successfully modified.

## Deleting a Strategy

1. Click the **Delete** icon for the strategy you want to remove. See image.
2. Click **Confirm**in the dialog box that appears. See image.
3. Click **Save**. The strategy is successfully deleted. If you delete a strategy that is enabled for peer score calculation, the Zscaler service enables the default strategy for calculation. You cannot delete the default strategy, you can only modify it.

[Image: Add Custom Strategy Drawer for Peer Score Calculation]

[Image: Editing a Strategy in the Peer Score Settings]

[Image: Edit Custom Strategy Drawer]

[Image: Deleting a Strategy in the Peer Score Settings]

[Image: Delete Strategy confirmation dialog box]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/managing-your-admin-account","lastmod":"2025-09-11T20:49Z","nid":"1461836"} -->
## Viewing and Managing Your Admin Account

- Source: https://help.zscaler.com/risk360/managing-your-admin-account
- Product: Risk360
- Path: Viewing and Managing Your Admin Account
- Last modified: 2025-09-11T20:49Z
- Summary: Information on how to view your admin account details and change your password in the Risk360 Admin Portal.

The Account page displays your basic account information (i.e., username, organization ID, cloud name, and current SKU) for your Risk360 Admin Portal account.

See image.

You can also update the following settings on this page.

## Changing Password

To change your password:

1. Go to **My Profile**.
2. Click **Change Password**.

The **Change Password** window appears.

1. In the **Change Password** window:
  - **Old Password**: Enter your current password used for logging in to the Risk360 Admin Portal.
  - **New Password**: Enter a new password.
2. Click **Save**. After you change your password, the current Risk360 Admin Portal session expires and you are prompted to log in using the new password..

## Operating Entity Settings

You can update the operating entity settings to set the entity source based on which Operating Entity Risk Report is generated for your organization. To learn more, see [Managing Operating Entity Risk Report Settings](https://help.zscaler.com/risk360/managing-operating-entity-risk-report-settings).

[Image: My Profile Page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/quantifying-loss-monte-carlo-simulation","lastmod":"2026-10-14T00:50Z","nid":"1546776"} -->
## Quantifying Loss With Monte Carlo Simulation

- Source: https://help.zscaler.com/risk360/quantifying-loss-monte-carlo-simulation
- Product: Risk360
- Path: Risk360 Help > Financial Risk > Quantifying Loss With Monte Carlo Simulation
- Last modified: 2026-10-14T00:50Z
- Summary: Information about Monte Carlo Simulation and how it helps you quantify the probability of exceeding loss in millions of dollars.

The Monte Carlo Simulation is a renowned method to determine the probability of an outcome from a range of outcomes with a random set of variables as the source of uncertainty. This simulation helps organizations quantify various risk-related parameters.

The Risk360 service runs the Monte Carlo simulations 1,000 times. In each simulation iteration, the service measures the financial loss based on a randomized cyber breach event and a randomized financial loss within a predefined confidence interval defined by the lower and upper bounds of a loss when a breach occurs. The result of the simulations is used to estimate the yearly average loss and the loss exceedance curve (i.e., the curve that shows the probability that a loss exceeds a certain amount). The process is repeated 4 times to calculate the yearly average loss and the loss exceedance curve under the following 4 distinct scenarios:

- **Inherent Risk**: The current risk score of the organization.
- **Residual Risk**: The risk score of an organization after mitigating the top 10 risk factors.
- **Last 30 Days Average Risk**: The average risk score of an organization in the last 30 days.
- **Industry Peer Risk**: The average risk score of peer organizations.

## Analyzing the Monte Carlo Simulation

The Monte Carlo Simulation page (Analytics > Risk360 > Financial Risk > Monte Carlo Simulation) consists of the following metrics to help you analyze the simulated results:

### Loss Exceedance

This graph shows the probability of exceeding loss values (in percentage) in millions of dollars. The graph shows the simulation across 4 risk parameters:

- **Inherent Risk (Current Risk Score)**: This simulation is based on your current organization's risk score. This shows the probability of loss based on your overall organization risk score.
- **Residual Risk (Risk score after addressing top 10 factors)**: The residual risk is the risk score obtained after rectifying the 10 [Risk360 Factors](https://help.zscaler.com/risk360/viewing-risk-factors). This simulation helps you see the financial impact of addressing the top 10 [Risk360 Factors](https://help.zscaler.com/risk360/viewing-risk-factors).
- **Last 30 Days Average Risk**: This simulation is based on the average risk of the last 30 days. This helps you see the impact of changes in risk score for the last 30 days.
- **Industry Peer Risk**: This simulation is based on the industry peer risk score. This helps you in comparing loss probability to your industry peers.

Hover over a risk parameter curve in the graph to view the probability of exceeding loss for a certain amount (in millions of dollars).

[Image: Monte Carlo Simulation Graph]

### Average Yearly Exposure

This bar graph shows the average yearly loss in millions of dollars for each of the risk parameters.

[Image: Yearly Average Loss Graph in Monte Carlo Simulation Page]

### Breach Probability (%)

This section shows the breach probability percentage calculated based on your organization's inherent risks, last 30 days average risk, residual risk, and industry peer risk. The breach probability is also an input parameter for your organization's financial exposure calculation. The value of Zscaler-computed breach probability is continuously updated and determined based on the industry vertical, annual revenue range, and the organization's risk score.

You can enable the **Simulate**toggle to edit the probability for the desired risk parameter. After you click **Apply**, your organization's financial exposure is reevaluated based on your input. Disable the toggle to restore the Zscaler-computed probabilities.

[Image: Breach Probability in Monte Carlo Simulation]

### Simulation Results

Click **View All Iterations** to open the Simulation Results drawer. The drawer consists of 4 tabs for each risk parameter. Each tab shows the results for all the 1,000 iterations run by the Monte Carlo Simulation.

[Image: Drawer view in Monte Carlo Simulation]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/release-upgrade-summary-2023","lastmod":"2026-01-28T01:32Z","nid":"1461421"} -->
## Release Upgrade Summary (2023)

- Source: https://help.zscaler.com/risk360/release-upgrade-summary-2023
- Product: Risk360
- Path: Risk360 Help > Release Notes > Release Upgrade Summary (2023)
- Last modified: 2026-01-28T01:32Z
- Summary: Risk360 Release Upgrade Summary for service updates deployed in 2023.

This article provides a summary of all new features and enhancements for Risk360. To see scheduled maintenance updates for your cloud, visit the [Trust Portal](https://trust.zscaler.com/).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/release-upgrade-summary-2024","lastmod":"2025-01-02T16:16Z","nid":"1473536"} -->
## Release Upgrade Summary (2024)

- Source: https://help.zscaler.com/risk360/release-upgrade-summary-2024
- Product: Risk360
- Path: Risk360 Help > Release Notes > Release Upgrade Summary (2024)
- Last modified: 2025-01-02T16:16Z
- Summary: Risk360 Release Upgrade Summary for service updates deployed in 2024.

This article provides a summary of all new features and enhancements for Risk360.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/release-upgrade-summary-2025","lastmod":"2025-08-25T15:09Z","nid":"1516021"} -->
## Release Upgrade Summary (2025)

- Source: https://help.zscaler.com/risk360/release-upgrade-summary-2025
- Product: Risk360
- Path: Risk360 Help > Release Notes > Release Upgrade Summary (2025)
- Last modified: 2025-08-25T15:09Z
- Summary: Risk360 Advanced Release Upgrade Summary for service updates deployed in 2025.

This article provides a summary of all new features and enhancements for Risk360 Advanced.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/release-upgrade-summary-2026","lastmod":"2026-11-23T18:00Z","nid":"1534327"} -->
## Release Upgrade Summary (2026)

- Source: https://help.zscaler.com/risk360/release-upgrade-summary-2026
- Product: Risk360
- Path: Risk360 Help > Release Notes > Release Upgrade Summary (2026)
- Last modified: 2026-11-23T18:00Z
- Summary: Risk360 Advanced Release Upgrade Summary for service updates deployed in 2026.

This article provides a summary of all new features and enhancements for Risk360 Advanced.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/saml-configuration-guide-entra-id","lastmod":"2024-07-02T20:04Z","nid":"1470391"} -->
## SAML Configuration Guide for Microsoft Entra ID

- Source: https://help.zscaler.com/risk360/saml-configuration-guide-entra-id
- Product: Risk360
- Path: SAML Configuration Guide for Microsoft Entra ID
- Last modified: 2024-07-02T20:04Z
- Summary: How to configure SAML SSO for Risk360 with Microsoft Entra ID.

html PUBLIC "-//W3C//DTD HTML 4.0 Transitional//EN" "http://www.w3.org/TR/REC-html40/loose.dtd"

The Risk360 service supports identity provider (IdP)-initiated SAML authentication for admins. The admin can log in to the [Risk360 Admin Portal](https://help.zscaler.com/risk360/accessing-and-navigating-risk-360-admin-portal) directly from a single sign-on (SSO) provider's portal by clicking the Risk360 application icon. This guide illustrates how to configure SAML SSO with Microsoft Entra ID for the Risk360 service.

## Prerequisites

Ensure that you have the following before you start configuring Microsoft Entra ID:

- An Microsoft Entra ID account with admin privileges.
- Admins created for Risk360 service in Microsoft Entra ID.

## Configuring SAML SSO with Microsoft Entra ID

To configure Microsoft Entra ID SAML SSO for Risk360:

- 1. Create Risk360 App integration in Microsoft Entra ID.
- 2. Assign admins to Risk360.
- 3. Download the SAML signing certificate from Microsoft Entra ID.
- [4. Configure SAML SSO in the Risk360 Admin Portal.](https://help.zscaler.com/risk360/configuring-saml-admins-risk360)

After you complete the preceding steps, admins can access the Risk360 Admin Portal using their Microsoft Entra ID credentials or the Risk360 tile on their apps dashboard in the [My Apps](https://myapps.microsoft.com/) portal..

See image.

To add the Risk360 application to Microsoft Entra ID:

1. Log in to the [Microsoft Entra portal](https://entra.microsoft.com/) portal.
2. Go to **Identity > Applications > Enterprise applications** from the left-side navigation. See image.
3. Click **New application**, then click **Create your own application**. The **Create your own application** window appears.
4. In the **Create your own application** window: See image. The Microsoft Entra ID service displays a notification that the application is added, and you are redirected to the application's **Overview** page.
  1. Enter an application name for the Risk360 service in the **What's the name of your app?** field. For example, enter `Risk360`.
  2. Select the **Integrate any other application you don't find in the gallery (Non-gallery)** option.
  3. Click **Create**.
5. From the left-side navigation, click **Single sign-on**, then click **SAML**. See image. The **Set up Single Sign-on with SAML** page appears.
6. In the **Basic SAML Configuration**section, click **Edit** and complete the following fields:
  1. **Identifier (Entity ID)**: Enter the entity ID. You can find this information by downloading the XML metadata file from the **Download XML Metadata**field on the Administrator Management page (**Administration**> **Administrator Management**) in the Risk360 Admin Portal. This ID is specific to your IdP. See image.
  2. **Reply URL (Assertion Customer Service URL)**: Enter the Reply URL. You can find this information by downloading the XML metadata file from the **Download XML Metadata**field on the Administrator Management page (**Administration**> **Administrator Management**) in the Risk360 Admin Portal. See image.
  3. **Relay State**: Enter your Risk360 cloud name. You can view the cloud from the My Profile page in the Risk360 Admin Portal. See image.
  4. Click **Save** and exit the window.

See image.

To assign admins to the Risk360 application:

1. From the left-side navigation, go to **Identity > Applications > Enterprise applications**.
2. Search for and open the Risk360 application.
3. From the left-side navigation, click **Users and groups**, then **Add user/group**. See image.

The **Users and groups** window appears.

1. Search for the user or group you want to assign to the Risk360 service.
2. Select the checkbox next to the user or group names you want to assign to the Risk360 service, then click **Select**. See image.
3. In the **Add Assignment** panel, click **Assign**.

See image.

You are redirected to the **Users and groups** page where you can see the users are successfully assigned to Risk360.

See image.

To download the SAML signing certificate:

1. From the left-side navigation, go to **Identity > Applications > Enterprise applications**.
2. Search for and open the Risk360 application.
3. From the left-side navigation, click **Single sign-on**, then **SAML**. See image. The **Set up Single Sign-on with SAML** page appears.
4. In the **SAML Certificates**section, click the download link next to the **Certificate (Base64)**fieldto obtain the Base64 certificate.

See image.

The certificate is downloaded to your system. Upload the certificate as part of Step 4 in the **IdP SAML Certificate**field.

[Image: Screenshot of Create App Integration option in Okta]

[Image: Screenshot of the SAML 2.0 option in OKta]

[Image: Screenshot of the Configure SAML section in Okta]

[Image: Screenshot of the Feedback section in Okta]

[Image: Users and group]

[Image: Screenshot of SAML Signing Certificate section in Okta]

[Image: Screenshot of the Assign to People option in Okta]

[Image: Screenshot of the Assign option in Okta]

[Image: Screenshot of the Assign option in Okta]

[Image: ACS URL]

[Image: Screenshot of the Assign option in Okta]

[Image: Screenshot of the Feedback section in Okta]

[Image: Screenshot of the Feedback section in Okta]

[Image: My Apps Portal]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/saml-configuration-guide-okta","lastmod":"2024-07-02T20:03Z","nid":"1463891"} -->
## SAML Configuration Guide for Okta

- Source: https://help.zscaler.com/risk360/saml-configuration-guide-okta
- Product: Risk360
- Path: SAML Configuration Guide for Okta
- Last modified: 2024-07-02T20:03Z
- Summary: How to configure SAML SSO for Risk360 with Okta.

html PUBLIC "-//W3C//DTD HTML 4.0 Transitional//EN" "http://www.w3.org/TR/REC-html40/loose.dtd"

The Risk360 service supports identity provider (IdP)-initiated SAML authentication for admins. The admin can log in to the [Risk360 Admin Portal](https://help.zscaler.com/risk360/accessing-and-navigating-risk-360-admin-portal) directly from a single sign-on (SSO) provider's portal by clicking the Risk360 application icon. This guide illustrates how to configure SAML SSO with Okta for the Risk360 service.

## Prerequisites

Ensure that you have the following before you start configuring Okta:

- An Okta account with admin privileges.
- Admins created for the Risk360 service in the Okta directory.

## Configuring SAML SSO with Okta

To configure Okta SAML SSO for Risk360:

- 1. Create Risk360 App integration in Okta.
- 2. Assign admins to Risk360.
- 3. Download the SAML signing certificate from Okta.
- [4. Configure SAML SSO in the Risk360 Admin Portal.](https://help.zscaler.com/risk360/configuring-saml-admins-risk360)

After you complete the preceding steps, admins can access the Risk360 Admin Portal using their Okta credentials or the Risk360 tile on their Okta homepage.

See image.

To add the Risk360 application to Okta:

1. Log in to your Okta account.
2. In the Admin Console, go to **Applications**> **Applications**.
3. Click **Create App Integration**.

See image.

1. Select **SAML 2.0**as the **Sign**-**in method**.

See image.

1. Click **Next**.
2. In the **General Settings** section, enter the display name for the service in the **App name** field (e.g., `Risk360`).
3. Click **Next**.
4. In the **Configure SAML** section:
  1. **Single sign-on URL**: Enter `https://admin.zscalerrisk.net/idp-auth`
  2. **Audience URI (SP Entity ID)**: Enter `https://admin.zscalerrisk.net/idp-auth`
  3. **Default RelayState**: Enter your Risk360 cloud name. You can view the cloud from the My Profile page in the Risk360 Admin Portal. See image.

See image.

1. Click **Next**.
2. In the **Feedback** section, select **I'm a software vendor. I'd like to integrate my app with Okta**andclick **Finish**.

See image.

The Risk360 integration is created in Okta. You can assign admins to the application.

To assign admins to the Risk360 application:

1. Log in to your Okta account.
2. In the Admin Console, go to **Applications**> **Applications**.
3. Select the Risk360 application from the list.
4. Click **Assign**> **Assign to People**.

See image.

1. Click **Assign**next to the users that you want to assign the application.

See image.

1. Click **Save and Go Back**, then click **Done**.

The admins are assigned to the Risk360 application.

To download the SAML signing certificate:

1. Log in to your Okta account.
2. In the Admin Console, go to **Applications**> **Applications**.
3. Select the Risk360 application from the list.
4. In the**SAML Signing Certificates**section, download the SHA-2 type certificate by clicking **Actions** > **Download certificate**.

See image.

The certificate is downloaded to your system. Upload the certificate as part of Step 4 in the **IdP SAML Certificate**field.

[Image: Screenshot of Create App Integration option in Okta]

[Image: Screenshot of the SAML 2.0 option in OKta]

[Image: My Profile page in the Risk360 Admin Portal]

[Image: Screenshot of the Configure SAML section in Okta]

[Image: Screenshot of the Feedback section in Okta]

[Image: Screenshot of SAML Signing Certificate section in Okta]

[Image: Screenshot of the Assign to People option in Okta]

[Image: Screenshot of the Assign option in Okta]

[Image: Screenshot of Okta Homepage with RIsk360 tile]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/saml-configuration-guide-pingfederate","lastmod":"2025-01-19T06:06Z","nid":"1508781"} -->
## SAML Configuration Guide for PingFederate

- Source: https://help.zscaler.com/risk360/saml-configuration-guide-pingfederate
- Product: Risk360
- Path: SAML Configuration Guide for PingFederate
- Last modified: 2025-01-19T06:06Z
- Summary: How to configure SAML SSO for Risk360 with PingFedrate.

This guide illustrates how to configure Ping Identity's PingFederate server as the identity provider (IdP) for Risk360.

Risk360 currently only supports IdP-initiated SSO.

## Prerequisites

Ensure that you have the following before you start configuring PingFederate as your IdP:

- [PingFederate Admin Account](http://docs.pingidentity.com/r/en-us/pingfederate-112/help_administrativeaccountstasklet_administrativeaccountsstate)
- PingFederate Server with the Zscaler Internet Access (ZIA) Connector Add-On
- Export PingFederate Signing Certificate for Zscaler Services
- Zscaler Cloud Name
- Risk360 XML Metadata

To download the Zscaler Internet Access Connector:

1. Go to the [PingFederate Server Add-Ons](https://www.pingidentity.com/en/resources/downloads/pingfederate.html) page.
2. Under **SaaS Connectors**, download **Zscaler Internet Access Connector 1.1**. See image.
3. Unzip the connector folder to extract the `pf-zscaler-zia-quickconnection-1.1.jar` file.
4. Add the `pf-zscaler-zia-quickconnection-1.1.jar` file to the **PingFederate** > **Server** > **default** > **deploy**folder.

When configuring IdPs, the following information might be required for Risk360:

- ACS URL for Risk360 cloud:

```
https://admin.zscalerrisk.net/idp-auth
```

- Download the SAML SSL certificate from the IdP. It must be in Base64-encoded PEM format.
- Entity ID for Risk360 cloud:

```
admin.zscalerrisk.net
```

If you have a domain defined on multiple Zscaler Internet Access (ZIA) clouds, enter the ZIA cloud name that is associated with Risk360 in the **Relay State** field (e.g., `zscalertwo.net`) for each application.

You must also create admin accounts for your organization's admins. To learn more, see [Adding Risk360 Admins](https://help.zscaler.com/risk360/adding-admins-risk360).

To download the XML Metadata from the Risk360 Admin Portal:

1. Sign in to the Risk360 Admin Portal.
2. Go to **Administration** > **Administrator Management** > **Administrator Management**.
3. Click **Download**.

See image.

Remember where you saved the metadata as you will upload it for creating a service provider (SP) connection.

To learn more, see [Configuring SAML for Risk360 Admins](https://help.zscaler.com/risk360/configuring-saml-admins-risk360).

To export your PingFederate signing certificate on the PingFederate admin console:

1. Log in to your PingFederate administrative console.
2. Go to **Security** > **Signing & Decryption Keys & Certificates**. See image.
3. Click **Select Action** on the certificate you want to use.
4. Click **Export**. See image.
5. On the **Export Certificate** tab, click **Next**. See image.
6. On the **Export & Summary** tab, click **Export**. See image.
7. Rename the downloaded certificate's extension to `.pem`.
8. Save this certificate for when you are ready to add PingFederate as an IdP in Risk360.

## Configuring SAML SSO on Zscaler Services

You need to register PingFederate as an IdP in Zscaler services for SAML Single Sign-On (SSO).

To add PingFederate as an IdP in Risk360:

1. If you haven't renamed your certificate from the prerequisites step, rename your certificate's extension to `.pem`.
2. Upload your IdP signing certificate as described in [Configuring SAML SSO for Risk360 Admin.](https://help.zscaler.com/risk360/configuring-saml-admins-risk360)
3. Click **Save**.

## Configuring a Service Provider Connection on PingFederate

To configure a service provider (SP) connection on the PingFederate administrative console:

1. Verify the SAML 2.0 entity ID:
  1. Go to **System** > **Server** > **Protocol Settings** > **Federation Info**.
  2. In the **SAML 2.0 Entity ID** field, enter a name for PingFederate to use when SAML applications need to identify it.
  3. Click **Save**.
2. Create an SP connection:
  1. Use the **SP Connections** shortcut or go to **Applications**>**Integration** > **SP Connections**.
  2. Click **Create Connection**. See image.
  3. In the Create Connection wizard, configure the following sections:
    - Connection Template
    - Connection Type
    - Connection Options
    - General Info
    - Browser SSO
    - Credentials

## Initiate SSO

Risk360 and PingFederate support IdP- and Service Provider-initiated single sign-on. PingFederate's documentation provides information for invoking IdP-initiated SSO. To learn more, refer to the [PingFederate documentation](https://docs.pingidentity.com/r/en-us/pingfederate-112/idp_endpoints).

When using IdP-initiated SSO, Risk360 requires the cloud name (e.g., `zscalerthree.net`) passed through the SAML Relay State if you have a domain defined on multiple ZIA clouds. Zscaler recommends using the SAML Relay State in a single ZIA cloud deployment to avoid any disruption if a second ZIA cloud is added in the future. PingFederate supports this by passing the necessary Relay State value by using the TargetResource query parameter in the `/idp/startSSO.ping` application endpoint.

For example (the green text shows where to insert the ZIA Cloud Name associated with Risk360):

```
https://{PingFederate hostname}/idp/startSSO.ping?PartnerSpId={Risk360 Connection ID}&TargetResource=
zscalerthree.net
```

[Image: Start the Create SP Connection Wizard]

1. Select **Use a template for this connection**.
2. For **Connection Template**, select **Zscaler ZIA Connector**.
3. For **Metadata File**, upload your metadata file.
4. Click **Next**.

[Image: SP Connection Connection Template]

Ensure the **Browser SSO Profiles** checkbox is selected, then click **Next**.

[Image: SP Connection Connection Type]

Ensure the **Browser SSO** checkbox is selected, then click **Next**.

[Image: Connection Options]

- **Partner's Entity ID (Connection ID)**: Verify the partner's entity ID.
- **Connection Name**: Enter a connection name. This might be pre-populated and can be revised to your preference.
- **Base URL**: Verify the base URL. You must append `:443` to the end of your base URL. For example, if your base URL is `https://login.zscaler.net`, then your new base URL is `https://login.zscaler.net``:443`
- Click **Next**.

[Image: Configure General Info]

1. On the **Browser SSO** page, click **Configure Browser SSO.**
2. On the **Assertion Creation**page, click **Configure Assertion Creation**.
3. On the **Authentication Source Mapping** page, click **Map New Authentication Policy**.
4. On the **Authentication Policy Contract** tab, select **subject** for the **Authentication Policy Contract** field. This allows the authentication to be connected to policies. If required, you can configure the contract attribute that is applicable to you.
5. Click **Next**. See image.
6. On the **Mapping Method**page, select **Retrieve Additional Attributes from a data store -- includes options to use alternate data stores and/or a failsafe mapping**.
7. Click **Next**. See image.
8. On the **Attribute Sources & User Lookup** tab, click **Add Attribute Source**.
9. On the **Data Store** page:
  - **Attribute Source Description**: Enter a description for the Attribute Source.
  - **Active Data Store**: Select **PingDirectory**.
10. Click **Next**. See image.
11. On the **LDAP Directory Search** page: See image.
  - **Base DN**: Enter `ou=Zscaler Users,dc=example,dc=com`.
  - **Search Scope**: Select **Subtree** from the drop-down menu.
  - **Attributes to return from the search**:
    - **Root Object Class**: Select **<Show All Attributes>**.
    - **Attribute**: Select **mail**.
    - After **mail** is added, click **Add Attribute** next to it.
12. Click **Next**.
13. On the **LDAP Filter** page, for the **Filter** field, enter `uid=${subject}`.
14. Click **Next**. See image.
15. On the **Attribute Contract Fulfillment** page:
  - **SAML_Subject**: Select **LDAP (pd)**.
  - **Value**: Select **mail**.
16. Click **Next**. See image.
17. On the **Summary** page, click **Done**after you verify your attribute source configuration.
18. On the **Attribute Sources & User Lookup** page, click **Next** after you verify your data store to supply user information in the SAML assertion to the SP. See image.
19. On the**Failsafe Attribute Source** page, select **Abort the SSO Transaction**.\
20. Click **Next**. See image.
21. Click **Done** after reviewing your **Authentication Source Mapping** configuration. See image.
22. Click **Done** after reviewing your **Summary**.
23. On the **Assertion Creation** page, click **Next**. See image.
24. On the **Protocol Settings** page, click **Next**. See image.
25. On the **Summary** page, click **Done** to save your configuration. See image.

1. On the **Credentials** page, click**Configure Credentials**. See image.
2. Select your Signing Certificate. Click **Done**. See image.

[Image: Select ZIA Connector]

[Image: Select Signing & Description Keys & Certificates]

[Image: Select a certificate to export.]

[Image: Click Next to confirm Certificate Options]

[Image: Export your Export Certificate]

[Image: Select Authentication Policy Contract]

[Image: Mapping Method]

[Image: Mapping Method - Data Store]

[Image: Search for mail attribute]

[Image: Added mail attribute]

[Image: Enter the LDAP Filter]

[Image: Attribute Contract Fulfillment - Select your SAML_Subject]

[Image: Attribute Sources & User Lookup]

[Image: Failsafe Attribute Source]

[Image: Authentication Source Mapping]

[Image: Assertion Creation]

[Image: Protocol Settings]

[Image: Summary of Browser SSO]

[Image: Select Configure Credentials]

[Image: Select your credentials]

[Image: Download XML Metadata.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/saving-and-activating-changes-risk360-admin-portal","lastmod":"2024-06-06T22:46Z","nid":"1457136"} -->
## Saving and Activating Changes in the Risk360 Admin Portal

- Source: https://help.zscaler.com/risk360/saving-and-activating-changes-risk360-admin-portal
- Product: Risk360
- Path: Saving and Activating Changes in the Risk360 Admin Portal
- Last modified: 2024-06-06T22:46Z
- Summary: How to save and activate changes in the Risk360 Admin Portal.

Propagating configuration changes throughout the Zscaler cloud is a two-step process:

1. Make your configuration changes (e.g., adding, editing, or deleting admins), and save the changes on the local database.

When multiple users edit a configuration setting concurrently, only the last saved configuration persists. This happens when multiple users start editing the same configuration setting before one of them has saved their changes.

1. Queue the changes for activation. Activating the changes effectively pushes the configuration changes to the [Central Authority](https://help.zscaler.com/zia/understanding-zscaler-cloud-architecture) (CA), which among other things, serves as the central repository for policies and configuration settings. The ZIA Public Service Edges retrieve the policies from the CA and apply them to your organization's internet traffic. Because all policies are centrally stored on the CA, the latest policies are always applied, no matter to which ZIA Public Service Edge your users connect.

## Activating Changes

Ensure you're making changes to the Risk360 Admin Portal in a single browser session. If you make changes across multiple browser sessions using the same admin account, activation errors can occur.

After you activate your configuration updates, you cannot undo the Activate action. However, you can delete or modify the undesired configuration and activate it again.

To activate changes in the Risk360 Admin Portal:

1. Hover over the **Activation** menu near the bottom left. See image.
2. Click **Activate**. See image.

If there are no other admins editing, the service sends the updates to the CA immediately. If there are multiple admins editing, the service pushes the changes to the CA after all admins activate their changes.

## About the Activation Menu

The Activation menu displays your activation status and the status of other admins who are editing.
See image.

- **My Activation Status**: Displays your activation status.
  - **No Activations Pending**: You haven't saved or activated your changes.
  - **Editing**: You saved your changes but haven't activated them.
  - **Activation Queued**: Your activated changes are pending and haven't been pushed to the CA. This status displays when you activate your changes, and there are other admins still editing. The service pushes the changes to the CA after all admins activate their changes.
- **Currently Editing**: Lists the usernames of admins who saved their changes but haven't activated them.
- **Queued Activations**: Lists the usernames of admins with pending activations. When an admin activates their changes and there are other admins still editing, the changes are queued for activation, and the admin's username is moved to this list. A queued activation cannot be canceled.
- **Force Activate**: Immediately pushes all saved changes to the CA. Only super admins can Force Activate changes.

The Activation menu displays the number of admins who are currently editing.
See image.

The service automatically activates an admin's saved changes if the admin is inactive for 30 minutes or logs out of the admin portal.

[Image: Screenshot of Risk360 Admin Portal Activation menu]

[Image: Screenshot of Risk360 Admin Portal Activate button]

[Image: Screenshot of the Activation menu fields]

[Image: Screenshot of the Activation menu notification number]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/searching-risk360-admin-portal","lastmod":"2023-11-07T05:12Z","nid":"1457141"} -->
## Searching in the Risk360 Admin Portal

- Source: https://help.zscaler.com/risk360/searching-risk360-admin-portal
- Product: Risk360
- Path: Searching in the Risk360 Admin Portal
- Last modified: 2023-11-07T05:12Z
- Summary: How to search in the Risk360 Admin Portal.

To help you navigate faster, you can search for menus in the Risk360 Admin Portal. Search results include menus in the left-hand navigation (except for items in the Help menu) and do not include:

- Tabs
- Field names
- Toggle names
- Tooltips or other text

To search the Admin Portal:

1. Hover over the **Search**icon in the navigation menu. The search panel appears. See image.
2. Enter your search text. The admin portal automatically activates the cursor in the search bar, so you don't need to click before typing.

The search provides auto-complete suggestions as you enter your search.

[Image: Searching in the Risk360 Admin Portal]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/servicenow-webhook-configuration-guide-risk360","lastmod":"2026-10-27T07:15Z","nid":"1546780"} -->
## ServiceNow Webhook Configuration Guide for Risk360

- Source: https://help.zscaler.com/risk360/servicenow-webhook-configuration-guide-risk360
- Product: Risk360
- Path: Risk360 Help > Alerts > ServiceNow Webhook Configuration Guide for Risk360
- Last modified: 2026-10-27T07:15Z
- Summary: How to configure webhooks using ServiceNow with a ServiceNow Developer account.

This guide provides information on configuring webhooks using ServiceNow for alerts in Risk360. This article provides a sample configuration that can be built on per user requirements. The following ServiceNow webhook sample configuration uses a ServiceNow developer configuration.

To configure webhook using ServiceNow:

1. Create a ServiceNow developer account at [https://developer.servicenow.com/](https://developer.servicenow.com/).
2. Create a developer instance. See image. This instance automatically hibernates, so you must wake it every 24 hours. Also, the instance is reclaimed if you don’t use it for 10 days.
3. In the **Filter Navigator**search window on the left sidebar, enter `rest`.
4. Under **Scripted Web Services**, click **Scripted REST APIs**.
5. Click **New** at the top of the page to create a new resource. See image.
6. Enter the API name and click **Submit**. The API appears on the page.
7. Click the API name to open it.
8. At the bottom of the page, under the **Resources**tab, select **New**. See image.
9. Based on the authentication type you want to configure the webhook, choose one of the following methods:
  - Basic Authentication
  - Token authentication
10. In the Zscaler Admin Console, from the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Analytics** > **Risk360** > **Alerts** > **Webhooks** > **Add Webhook**.
11. Complete the following fields:
  1. **Name**: Enter the name of the webhook.
  2. **Status**: Select **Enabled** or **Disabled** for the webhook.
  3. **URL**: Enter the ServiceNow developer instance hostname concatenated with the API name from the Scripted REST APIs page in the ServiceNow instance (e.g., `https://dev91028.service-now.com/api/516508/alertsincident`).
  4. **Authentication Type**: Select the authentication type for the webhook from Basic or Token.
    - Basic
    - Token
12. Click **Save**. The webhook is successfully configured. Whenever an alert is triggered, a webhook notification is sent, thereby creating an entry in the ServiceNow Incident table.

To view the webhook notification:

1. Go to the ServiceNow instance.
2. Enter `incidents` in the **Filter Navigator**search box on the left side of the page.
3. Click **Incidents**. The Incidents page appears, showing the list of incidents (alerts). Click an incident to view more details about the alert.

[Image: ServiceNow Developer Instance]

[Image: Create a new ServiceNow API]

[Image: Select to fill in the API name]

1. Enter your preferred name and select **POST** as the http method.
2. Check the authentication box.
3. Paste the following script in the Script field and click **Submit**. See image. To use basic authentication for your webhook, you must create a non-admin user on ServiceNow so that admin credentials need not be shared.
  - Script for Basic authentication
4. Enter `Users` in the **Filter Navigator** search box on the left side of the page.
5. Select **Users** under **Users and Groups**.
6. Click **New** on the top bar to open a new user page.
7. Enter the username and password for this user. See image.

1. Enter your preferred name and select **POST** as the http method.
2. Disable the authentication box.
3. Paste the script under **Token Authentication** in the Script field and click **Submit**.
  - Script for Token authentication
4. Edit the token in your script to the one used for the webhook configuration in the Experience Center. The resource is populated on the **Scripted REST Service** page.

```
(function process( /*RESTAPIRequest*/ request, /*RESTAPIResponse*/ response) {
// implement resource here
var reqData = request.body.dataString;
var jData = new global.JSON().decode(reqData);
var alertId = jData.alertId;
var ruleName = jData.ruleName;
if (ruleName.equalsIgnoreCase("test")) {
// test webhook
return;
}
var alertstatus = jData.status;
var url = '[code]<a href="' + jData.url + '" target="_blank">View alert in Risk360</a>[/code]';
var startTime = jData.startTime;
var endTime = jData.endTime;
var state;
if (alertstatus == "STARTED" || alertstatus == "ONGOING")
state = 2; // in progress
else if (alertstatus == "ENDED_ON_RULE_DEL" || alertstatus == "ENDED_ON_RULE_MODIFY")
state = 8; // cancelled
else
state = 6; // resolved
var impact = 1;
if (jData.severity == "High" || jData.severity == "Critical")
impact = 1;
else if (jData.severity == "Medium")
impact = 2;
else if (jData.severity == "Low")
impact = 3;
var gdt = new GlideDateTime();
var criteria = jData.criteriaString;
//based on type of alert cause
var orgAlertCauses = [];
var categoryAlertCauses = [];
var factorgroupAlertCauses = [];
var factorAlertCauses = [];
// Manually iterate through the alert causes and categorize them
for (var i = 0; i < jData.alert_causes.length; i++) {
var cause = jData.alert_causes[i];
if (cause.type === "Org") {
var status;
if (cause.prev < 0)
prev = 0;
if (cause.cur > cause.prev) {
status = "Increase";
} else if (cause.cur < cause.prev) {
status = "Decrease";
} else {
status = "No Change";
}
orgAlertCauses.push({
id: cause.id,
status: status
});
} else if (cause.type === "Category") {
var status;
if (cause.prev < 0)
prev = 0;
if (cause.cur > cause.prev) {
status = "Increase";
} else if (cause.cur < cause.prev) {
status = "Decrease";
} else {
status = "No Change";
}
categoryAlertCauses.push({
id: cause.id,
status: status
});
} else if (cause.type === "FactorGroup") {
var status;
if (cause.prev < 0)
prev = 0;
if (cause.cur > cause.prev) {
status = "Increase";
} else if (cause.cur < cause.prev) {
status = "Decrease";
} else {
status = "No Change";
}
factorgroupAlertCauses.push({
id: cause.id,
status: status
});
} else if (cause.type === "Factor") {
var status;
if (cause.prev < 0)
prev = 0;
if (cause.cur > cause.prev) {
status = "Increase";
} else if (cause.cur < cause.prev) {
status = "Decrease";
} else {
status = "No Change";
}
factorAlertCauses.push({
id: cause.id,
status: status
});
}
}
// Initialize a string to hold the output
var output = "";
var numbering = 1;
// Build the output string dynamically for "Org" type
if (orgAlertCauses.length > 0) {
output += numbering + ". Organization Level Change\n";
for (var j = 0; j < orgAlertCauses.length; j++) {
output += "\t. " + orgAlertCauses[j].id + " (" + orgAlertCauses[j].status + ")\n";
}
numbering++;
}
// Build the output string dynamically for "Category" type
if (categoryAlertCauses.length > 0) {
output += "\n" + numbering + ". Category Level Change\n";
for (var k = 0; k < categoryAlertCauses.length; k++) {
output += "\t. " + categoryAlertCauses[k].id + " (" + categoryAlertCauses[k].status + ")\n";
}
numbering++;
}
if (factorgroupAlertCauses.length > 0) {
output += "\n" + numbering + ". Factor Group Level Change\n";
for (var l = 0; l < factorgroupAlertCauses.length; l++) {
output += "\t. " + factorgroupAlertCauses[l].id + " (" + factorgroupAlertCauses[l].status + ")\n";
}
numbering++;
}
if (factorAlertCauses.length > 0) {
output += "\n" + numbering + ". Factor Level Change\n";
for (var m = 0; m < factorAlertCauses.length; m++) {
output += "\t. " + factorAlertCauses[m].id + " (" + factorAlertCauses[m].status + ")\n";
}
}
if (jData.custom_msg == undefined || jData.custom_msg === null) {
jData.custom_msg = "";
}
var desc = "";
desc = "Rule Name: " + ruleName + "\n\nCriteria: \n" + criteria + "\n\nAlert Cause:\n" + output + "\nCustom Message:\n" + jData.custom_msg;
var gr = new GlideRecord('incident');
gr.addQuery('short_description', 'CONTAINS', alertId);
gr.query();
if (gr.next()) {
gr.state = state;
gr.impact = impact;
if (state == 6) {
gr.close_code = "Alert resolved";
} else if (state == 8) {
gr.close_code = "Rule deleted or modified";
}
gr.close_notes = " ";
var sd = gr.short_description;
gr.short_description = "Risk360 Alert " + alertId;
gr.description = desc;
gr.work_notes = url;
gdt.setValue(startTime * 1000);
gr.work_start = gdt.getDisplayValue();
if (alertstatus == "STARTED" || alertstatus == "ONGOING") {
gr.work_end = "";
} else {
gdt.setValue(endTime * 1000);
gr.work_end = gdt.getDisplayValue();
}
//gr.caller_id = e9f176e2db54101087f7478239961941;
gr.update();
} else {
gr.newRecord();
if (state == 2) // in progress
state = 1; // new
gr.state = state;
gr.impact = impact;
if (state == 6) {
gr.close_code = "Alert resolved";
} else if (state == 8) {
gr.close_code = "Rule deleted or modified";
}
gr.close_notes = " ";
gr.short_description = "Risk360 Alert " + alertId;
gr.description = desc;
gr.work_notes = url;
gdt.setValue(startTime * 1000);
gr.work_start = gdt.getDisplayValue();
if (alertstatus == "STARTED" || alertstatus == "ONGOING") {
gr.work_end = "";
} else {
gdt.setValue(endTime * 1000);
gr.work_end = gdt.getDisplayValue();
}
//gr.caller_id = e9f176e2db54101087f7478239961941;
var result = gr.insert();
}
})(request, response);
```

```
(function process(/*RESTAPIRequest*/ request, /*RESTAPIResponse*/ response) {
// implement resource here
var headers = request.headers;
var authHeader = request.getHeader('authorization');
var token = authHeader.split(" ");
if (token[1] != gs.getProperty("risk.360.token"))
response.setError(new sn_ws_err.BadRequestError('Bad token'));
var reqData = request.body.dataString;
var jData = new global.JSON().decode(reqData);
var alertId = jData.alertId;
var ruleName = jData.ruleName;
if (ruleName.equalsIgnoreCase("test")) {
// test webhook
return;
}
var alertstatus = jData.status;
var url = '[code]<a href="' + jData.url + '" target="_blank">View alert in Risk360</a>[/code]';
var startTime = jData.startTime;
var endTime = jData.endTime;
var state;
if (alertstatus == "STARTED" || alertstatus == "ONGOING")
state = 2; // in progress
else if (alertstatus == "ENDED_ON_RULE_DEL" || alertstatus == "ENDED_ON_RULE_MODIFY")
state = 8; // cancelled
else
state = 6; // resolved
var impact = 1;
if (jData.severity == "High" || jData.severity == "Critical")
impact = 1;
else if (jData.severity == "Medium")
impact = 2;
else if (jData.severity == "Low")
impact = 3;
var gdt = new GlideDateTime();
var criteria = jData.criteriaString;
//based on type of alert cause
var orgAlertCauses = [];
var categoryAlertCauses = [];
var factorgroupAlertCauses = [];
var factorAlertCauses = [];
// Manually iterate through the alert causes and categorize them
for (var i = 0; i < jData.alert_causes.length; i++) {
var cause = jData.alert_causes[i];
if (cause.type === "Org") {
var status;
if (cause.prev < 0)
prev = 0;
if (cause.cur > cause.prev) {
status = "Increase";
} else if (cause.cur < cause.prev) {
status = "Decrease";
} else {
status = "No Change";
}
orgAlertCauses.push({
id: cause.id,
status: status
});
} else if (cause.type === "Category") {
var status;
if (cause.prev < 0)
prev = 0;
if (cause.cur > cause.prev) {
status = "Increase";
} else if (cause.cur < cause.prev) {
status = "Decrease";
} else {
status = "No Change";
}
categoryAlertCauses.push({
id: cause.id,
status: status
});
} else if (cause.type === "FactorGroup") {
var status;
if (cause.prev < 0)
prev = 0;
if (cause.cur > cause.prev) {
status = "Increase";
} else if (cause.cur < cause.prev) {
status = "Decrease";
} else {
status = "No Change";
}
factorgroupAlertCauses.push({
id: cause.id,
status: status
});
} else if (cause.type === "Factor") {
var status;
if (cause.prev < 0)
prev = 0;
if (cause.cur > cause.prev) {
status = "Increase";
} else if (cause.cur < cause.prev) {
status = "Decrease";
} else {
status = "No Change";
}
factorAlertCauses.push({
id: cause.id,
status: status
});
}
}
// Initialize a string to hold the output
var output = "";
var numbering = 1;
// Build the output string dynamically for "Org" type
if (orgAlertCauses.length > 0) {
output += numbering + ". Organization Level Change\n";
for (var j = 0; j < orgAlertCauses.length; j++) {
output += "\t. " + orgAlertCauses[j].id + " (" + orgAlertCauses[j].status + ")\n";
}
numbering++;
}
// Build the output string dynamically for "Category" type
if (categoryAlertCauses.length > 0) {
output += "\n" + numbering + ". Category Level Change\n";
for (var k = 0; k < categoryAlertCauses.length; k++) {
output += "\t. " + categoryAlertCauses[k].id + " (" + categoryAlertCauses[k].status + ")\n";
}
numbering++;
}
if (factorgroupAlertCauses.length > 0) {
output += "\n" + numbering + ". Factor Group Level Change\n";
for (var l = 0; l < factorgroupAlertCauses.length; l++) {
output += "\t. " + factorgroupAlertCauses[l].id + " (" + factorgroupAlertCauses[l].status + ")\n";
}
numbering++;
}
if (factorAlertCauses.length > 0) {
output += "\n" + numbering + ". Factor Level Change\n";
for (var m = 0; m < factorAlertCauses.length; m++) {
output += "\t. " + factorAlertCauses[m].id + " (" + factorAlertCauses[m].status + ")\n";
}
}
if (jData.custom_msg == undefined || jData.custom_msg === null) {
jData.custom_msg = "";
}
var desc = "";
desc = "Rule Name: " + ruleName + "\n\nCriteria: \n" + criteria + "\n\nAlert Cause:\n" + output + "\nCustom Message:\n" + jData.custom_msg;
var gr = new GlideRecord('incident');
gr.addQuery('short_description', 'CONTAINS', alertId);
gr.query();
if (gr.next()) {
gr.state = state;
gr.impact = impact;
if (state == 6) {
gr.close_code = "Alert resolved";
} else if (state == 8) {
gr.close_code = "Rule deleted or modified";
}
gr.close_notes = " ";
var sd = gr.short_description;
gr.short_description = "Risk360 Alert " + alertId;
gr.description = desc;
gr.work_notes = url;
gdt.setValue(startTime * 1000);
gr.work_start = gdt.getDisplayValue();
if (alertstatus == "STARTED" || alertstatus == "ONGOING") {
gr.work_end = "";
} else {
gdt.setValue(endTime * 1000);
gr.work_end = gdt.getDisplayValue();
}
//gr.caller_id = e9f176e2db54101087f7478239961941;
gr.update();
} else {
gr.newRecord();
if (state == 2) // in progress
state = 1; // new
gr.state = state;
gr.impact = impact;
if (state == 6) {
gr.close_code = "Alert resolved";
} else if (state == 8) {
gr.close_code = "Rule deleted or modified";
}
gr.close_notes = " ";
gr.short_description = "Risk360 Alert " + alertId;
gr.description = desc;
gr.work_notes = url;
gdt.setValue(startTime * 1000);
gr.work_start = gdt.getDisplayValue();
if (alertstatus == "STARTED" || alertstatus == "ONGOING") {
gr.work_end = "";
} else {
gdt.setValue(endTime * 1000);
gr.work_end = gdt.getDisplayValue();
}
//gr.caller_id = e9f176e2db54101087f7478239961941;
var result = gr.insert();
}
})(request, response);
```

[Image: Basic Authentication in ServiceNow]

[Image: Create a Non-Admin User]

Enter the **Username**and**Password** for the user in ServiceNow.

Enter the same bearer token used in the script. A bearer token is a unique alphanumeric string used for authentication.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/step-step-configuration-guide-risk360","lastmod":"2026-06-03T22:18Z","nid":"1532608"} -->
## Step-by-Step Configuration Guide for Risk360

- Source: https://help.zscaler.com/risk360/step-step-configuration-guide-risk360
- Product: Risk360
- Path: Risk360 Help > Step-by-Step Configuration Guide for Risk360
- Last modified: 2026-06-03T22:18Z
- Summary: This is a recommended chronological process that organizations should follow to be able to use the Risk360 service.

This guide provides the configuration steps needed to begin using Risk360 service in Experience Center for your organization.

To configure Risk360, complete the following steps:

- Step 1: Configure Role-Based Administration
- Step 2: Configure Domains for External Attack Surface Analysis
- Step 3: Manage Peer Score and Financial Risk Settings
- Step 4: Configure Alerting

After configuring the preceding settings, you can start viewing your organization's risk-related [dashboards and insights](https://help.zscaler.com/unified/analytics/unified-dashboards/risk360).

Your organization is enabled with [Authentication Service](https://help.zscaler.com/zidentity/what-zidentity) and you must assign Authentication Service users as Risk360 service admins:

1. Add Risk360 admin role in Experience Center. To learn more, see [Adding Risk360 Admin Roles](https://help.zscaler.com/risk360/adding-admin-roles-risk360).
2. Add users in the Authentication Service Admin Portal. To learn more, see [Adding Users](https://help.zscaler.com/zidentity/adding-users).
3. Assign users a Risk360 admin role. To learn more, see [Assigning Entitlements to Users and User Groups](https://help.zscaler.com/zidentity/assigning-entitlements-users-and-user-groups).

You can add domains to run frequent scans on them to detect vulnerabilities for external attack surfaces. To learn more, see [Adding a Domain for External Attack Surface Analysis](https://help.zscaler.com/risk360/adding-domain-external-attack-surface-analysis).

You can customize the parameters used to calculate your industry's peer risk score and your organization's financial exposure. To learn more, see [Managing Peer Score Settings](https://help.zscaler.com/unified/managing-peer-score-settings) and [Managing Financial Risk Settings](https://help.zscaler.com/unified/managing-financial-risk-settings).

Configure rules to trigger alerts when a preset threshold is reached. To learn more, see [Configuring an Alert Rule](https://help.zscaler.com/unified/configuring-alert-rule-risk360).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/understanding-alert-email","lastmod":"2025-02-20T22:04Z","nid":"1486151"} -->
## Understanding Alert Email

- Source: https://help.zscaler.com/risk360/understanding-alert-email
- Product: Risk360
- Path: Understanding Alert Email
- Last modified: 2025-02-20T22:04Z
- Summary: Information about the alert email sent in Risk360.

Alert notifications are sent via email if this option is chosen when configuring the alert rule. To learn more, see [Configuring an Alert Rule](https://help.zscaler.com/risk360/configuring-alert-rule).

The alert email shows the following details:

- **Alert Rule Name**: The name of the alert rule. Click the name of the alert rule to view further details in the Risk360 Admin Portal.
- **Alert Severity**: The level of severity for this alert rule. The severity is set when the rule is configured.
- **Alert Criteria**: These are the criteria selected when the alert rule was configured. If one or more alert criteria are met, then it is highlighted.
- **Started On**: This indicates the alert start time.
- **Ended On**: The alert end time. If the alert end time has not ended, then it indicates Ongoing.
- **Alert Cause**: The activity that triggered the criteria in the rule.
- **Customer Message**: The custom message specified when the rule was configured.

Click **View Alerts in Risk360** to view further details in the Risk360 Admin Portal.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/understanding-alert-email-risk360","lastmod":"2026-10-14T00:13Z","nid":"1546781"} -->
## Understanding Alert Email for Risk360

- Source: https://help.zscaler.com/risk360/understanding-alert-email-risk360
- Product: Risk360
- Path: Risk360 Help > Alerts > Understanding Alert Email for Risk360
- Last modified: 2026-10-14T00:13Z
- Summary: Information about the alert email sent for Risk360 alerts.

Alert notifications are sent via email if this option is chosen when configuring the alert rule. To learn more, see [Configuring an Alert Rule](https://help.zscaler.com/risk360/configuring-alert-rule).

The alert email shows the following details:

- **Alert Rule Name**: The name of the alert rule. Click the name of the alert rule to view further details in the Admin Portal.
- **Alert Severity**: The level of severity for this alert rule. The severity is set when the rule is configured.
- **Alert Criteria**: These are the criteria selected when the alert rule was configured. If one or more alert criteria are met, then it is highlighted.
- **Started On**: This indicates the alert start time.
- **Ended On**: The alert end time. If the alert end time has not ended, then it indicates Ongoing.
- **Alert Cause**: The activity that triggered the criteria in the rule.
- **Customer Message**: The custom message specified when the rule was configured.

Click **View Alerts in Risk360** to view further details in the Admin Portal.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/using-tables-risk360","lastmod":"2023-11-07T05:37Z","nid":"1461856"} -->
## Using Tables in Risk360

- Source: https://help.zscaler.com/risk360/using-tables-risk360
- Product: Risk360
- Path: Using Tables in Risk360
- Last modified: 2023-11-07T05:37Z
- Summary: How to use tables in the Risk360 Admin Portal.

In the Risk360 Admin Portal, under the **Administration**pages, the data is organized and displayed in tables. You can modify the default settings for each table. Every time you make a change, the settings are stored in your browser's local storage so that your changes are preserved the next time you log in.

If you clear your cache or use a different browser, your settings are lost.

You can do the following:

- Reorder columns
- Resize columns
- Hide columns
- Sort the column data
- Reset table to default settings

You can reorder columns in one of 2 ways:

- From the Table
- From the Column Menu settings

When you hover over a column header in the table, a **Move** cursor appears. To reorder, drag and drop the column to the desired location. An arrow indicates where the column ends up after the drop.

After you have dragged the column to the desired location, the table refreshes and displays data in the new column order.

The column menu settings also change to reflect the new order.

[Image: Screenshot of reordering columns from a Zscaler table]

When you hover over a listed column name in the settings, a **Move** cursor appears. Drag and drop the column to the desired position. After you drop the column name, the table refreshes and displays the data in the new column order.

[Image: Screenshot of reordering columns from Zscaler table column menu settings]

When the data in a column takes up more space than the viewing area allows, it is truncated. You can view the truncated data in the tooltip. You can also increase the column width.

To increase the column width, hover over the right border of the column. A **Resize** icon appears. Drag and drop to the desired column width.

[Image: Screenshot of resizing columns for Zscaler tables]

When you do not need to view all the columns at the same time, you can hide them so only the columns you want to view are visible.

To hide a column, hover over the **Column Menu** icon on the top right of the table and uncheck the column names you wish to hide. After you click on the checkbox, the table refreshes and displays only the checked columns.

For tables under **Administration**pages, you must have at least one column visible at all times.

[Image: Screenshot of hiding columns for Zscaler tables]

When you hover over different column headers, you can see that some columns have an arrow icon next to them. These arrows indicate that you can sort the data in those columns. You can sort data in ascending or descending order.

To sort a column, click on the arrow in the table column header.

[Image: Sort the coulmn in RIsk360 Admin Portal]

When you make changes to the columns, you can revert back to the default settings by hovering over the **Column Menu** and clicking the **Reset** icon.

This doesn't reset your sort order.

[Image: Screenshot of Reset icon for Zscaler tables]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/using-zscaler-help-browser","lastmod":"2023-11-07T05:16Z","nid":"1461756"} -->
## Using the Zscaler Help Browser

- Source: https://help.zscaler.com/risk360/using-zscaler-help-browser
- Product: Risk360
- Path: Using the Zscaler Help Browser
- Last modified: 2023-11-07T05:16Z
- Summary: Accessing and using the Zscaler Help Browser within the Risk360 Admin Portal.

The Zscaler Help Browser is available for all pages within the Risk360 Admin Portal. Through the Help Browser you can view Zscaler Help Portal articles in context with the page you're on, without leaving the Risk360 Admin Portal.

To open the Help Browser:

1. Go to the page where you want to view an article.
2. Click the **Open Help Browser** icon in the lower-right corner. See image.

The Help Browser displays the article relevant to the page you are viewing. You can then watch videos and read about the page.
 See image.

## About the Help Browser

The Help Browser is also adjustable. There are different features to help you customize the browser and navigate within it.

### Customizing the Help Browser

You can do the following to customize the Help Browser:

- Move the Help Browser
- Resize the Help Browser
- Change the font size

Zscaler saves your customization until you log out or the session expires.

### Navigating within the Help Browser

You can do the following to navigate within the Help Browser:

1. View the article relevant to the page you're viewing in the Risk360 Admin Portal.
2. Navigate back and forth across articles you've viewed.
3. Search for an article.
4. Copy the URL of an article.
5. Close the Help Browser.
6. Open the article in new browser tab.

[Image: Screenshot of the Help Browser and its features]

Closing the Help Browser clears your navigation history. When you reopen the browser, it displays the article relevant to the page you are viewing, and you are unable to navigate back and forth to articles you've viewed in the previous Help Browser session.

**[Image: Screenshot highlighting the Help Browser icon.]**

**[Image: Screenshot showing the Help Browser window with the relevant article and help]**

You can move the Help Browser anywhere within the menu bar and footer. When you hover over the browser header, a **Move** cursor appears. Click and drag the Help Browser to the desired location.

**[Image: Screenshot showing how to move the Help Browser]**

You can resize the Help Browser to expand videos, pictures, and content. When you hover to the top-left corner of the browser, an **Expand** cursor appears. Click and drag the corner to resize the window.

**[Image: Screenshot showing how to resize the Help Browser]**

There are a variety of font sizes for the Help Browser. You can click the **Font** icons to increase or decrease the text size.

**[Image: Screenshot showing the Font icons in the Help Browser]**
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/viewing-asset-level-risk","lastmod":"2026-11-16T09:00Z","nid":"1546768"} -->
## Viewing Asset-Level Risk

- Source: https://help.zscaler.com/risk360/viewing-asset-level-risk
- Product: Risk360
- Path: Risk360 Help > Dashboard & Analytics > Viewing Asset-Level Risk
- Last modified: 2026-11-16T09:00Z
- Summary: Information about assets and their risk score significance in your organization's overall risk.

Asset-level risk (Analytics > Risk360 > Assets) aggregates and visualizes the total number of assets in your organization, highlights risky assets, and further provides drill-downs on these risky assets to understand what's driving the risk. In progression to Risk360's organizational-level risk score representation, and over 100 factors that can drill down to show specific users and locations at risk, asset-level risk helps view the risk score assigned at the asset level. It facilitates the monitoring and remediation of risky assets.

Zscaler’s asset-level risk scoring model considers more than 65 indicators that influence the risk score. The model accounts for the fact that not all indicators are equal; each indicator variably contributes to the risk score based on the severity and frequency of the associated threat. Hence, these indicators are separated into three major categories:

- Pre-infection Behavior
- Post-infection Behavior
- Suspicious Behavior

## Assets Page Widgets

- Overview
- Distribution of Assets by Authentication Status
- Authenticated Assets
- Risky Asset Inventory

View your assets in the following ways:

- Risk Score
- Location

The pie chart shows the percentage split between the number of authenticated and unauthenticated assets. The total number of assets is displayed at the center of the pie chart.

See image.

The chart shows the types of assets available in your organization's traffic with their count. This data is for authenticated assets only.

See image.

The table shows the top 1,000 risky asset details. For each asset, you can view the following information:

- **Asset ID**: The unique ID assigned to the asset by the Zscaler service.
- **Private IP Address**: The IP address of the asset.
- **Egress IP Address**: The client's gateway IP address that sends the local network traffic to other networks on the internet.
- **Username**: The user responsible or owns the asset.
- **Asset Type**: The type of asset (iOS, Android OS, etc.).
- **Authentication Status**: Indicates whether the asset is authenticated or not.
- **Risk Score**: The risk score computed for the asset.
- **Last Seen**: The time and date when the last activity was observed on the asset.
- **Location**: The city where the asset is located. Displays Road Warrior if the asset isn't tied to a location. Click an asset row to view additional details about the risky assets on the [Asset Details](https://help.zscaler.com/risk360/viewing-assets-risk) page. You can use the following operators for the table:
  - Filter the data for specific Asset ID, Asset Type, or Location.
  - Download the table data into a CSV file.
  - Search for a specific asset using the asset ID.
  - Use the arrows at the bottom of the table to go to the next page. You can also select the number of entries you want to view on a page.

See image.

The Location view shows all the assets in your organization spread across the globe. The map shows the country where the assets are located. Hover over the country to view the number of assets in them. The size of the bubble signifies the number of assets present, relative to other locations. The top-left of the section displays the number of assets with unknown locations.

The **Top Risky Locations** section at the bottom-left displays the locations with the highest percentage of risky assets in descending order.

See image.

The Risk Score view displays a three-dimensional graph with the Risk Score, Asset Count, and Days. This helps you analyze the number of assets under each severity for a select date:

- Each risk severity is highlighted with a unique color code:
  - No Risk (0–1)
  - Low (>1–25)
  - Medium (>25–50)
  - High (>50–75)
  - Critical (>75–100)
- Your organization's total number of assets is displayed at the top of the section.
- You can view the data for specific severities using the severity checkboxes.
- Hover over the severity dots in the graph to view the number of assets under specific severity for that day. This helps you view the number of assets under each severity for a particular date.
- You can left-click, hold the mouse, and then move the graph to the position in which you want to view the data. Click **Reset Chart Position**to set the graph to its original position.
- You can use your mouse scroll to increase or decrease the size of the graph.

See image.

[Image: Assets Page: Risk Score View]

[Image: Location View]

Pre-infection behavior indicators encompass a range of blocked actions that could lead to an asset infection, such as blocked malware, known and suspected malicious URLs, phishing sites, pages with browser exploits, and more. Some sample indicators for asset risk scoring include:

- Malware blocked by Zscaler’s Advanced Threat Protection or inline Sandbox
- Blocked known and suspected malicious URLs
- Blocked websites with known and suspected phishing content
- Blocked pages with known browser exploits
- Blocked known and suspected adware and spyware
- Blocked pages with a high PageRisk score
- Quarantined pages
- Blocked files with known vulnerabilities
- Blocked emails containing viruses
- Detected mobile app vulnerabilities

Post-infection behavior indicators include a range of blocked actions that are attempted after an asset is infected. Some sample indicators for asset risk scoring include:

- Botnet traffic
- Command-and-control traffic

Suspicious behavior indicators are similar to pre-infection indicators, with less severity and less guarantee of leading to infection. This includes policy violations, risky activities like browsing deny-listed URLs, DLP compliance violations, and anonymizing sites that could lead to an infected asset. Some sample indicators for asset risk scoring include:

- URLs that are denylisted
- DLP compliance violations
- Pages with known dangerous ActiveX controls
- Pages vulnerable to cross-site scripting attacks
- Possible browser cookie theft
- Internet Relay Chat (IRC) tunneling use
- Anonymizing sites
- Blocks or warnings from secure browsing about an outdated/disallowed component
- Peer-to-peer (P2P) site denials
- Webspam sites
- Attempts to browse blocked URL categories
- Mobile app issues that include denial of the mobile app, insecure user credentials, location information leaks, personally identifiable information (PII), information identifying the asset, or communication with unknown servers.
- Tunnel blocks
- Fake proxy authentication
- SMTP (email) issues including rejected password-encrypted attachments, unscannable attachments, detected or suspected spam, rejected recipients, DLP blocks or quarantines, and blocked attachments.
- IPS blocks of cryptomining & blockchain traffic
- Reputation-based blocks of suspected adware/spyware sites
- Disallowed use of a DNS-over-HTTPS site

[Image: Authenticated Assets Section]

[Image: Distribution of Assets by Authentication Status Section]

[Image: Risky Asset Inventory Section]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/viewing-assets-risk","lastmod":"2026-10-13T23:46Z","nid":"1546769"} -->
## Viewing an Asset's Risk

- Source: https://help.zscaler.com/risk360/viewing-assets-risk
- Product: Risk360
- Path: Risk360 Help > Dashboard & Analytics > Viewing an Asset's Risk
- Last modified: 2026-10-13T23:46Z
- Summary: Information on analyzing risk for an asset in the Admin Portal.

When you click an asset on the [Assets](https://help.zscaler.com/risk360/viewing-asset-level-risk) page (Analytics > Risk360 > Assets), you are redirected to the Asset Details page where you can view the asset's risk score, its risk score trend, location, events that contributed to the risk score change, metadata information, etc. Asset-level risk monitoring is vital in maintaining a healthy risk score and protecting your organization from various security incidents specific to the asset type, location, user, and other parameters that malicious actors can potentially target.

## Asset Risk Widgets

- Asset Risk Score
- Asset Risk Score Trend
- Asset Details
- Asset Location
- Events Contributing to Risk Score for Last 7 Days

This section shows the Zscaler-computed risk score for the asset. The following severities appear for the score ranges:

- Low (1–25)
- Medium (26–50)
- High (51–75)
- Critical (76–100)

See image.

The graph shows the Zscaler-computed risk score trend. Hover over a point in the graph to view the risk score for that date.

See image.

This section shows the following metadata for the asset:

- **Asset ID**: The unique ID assigned to the asset by the Zscaler service.
- **Username**: The name of the user with whom the asset is associated.
- **Private IP**: The IP address of the asset.
- **Egress IP**: The gateway IP address that sends the local network traffic to other networks on the internet.
- **Location**: The location ID assigned to the asset's workplace. Displays Road Warrior if the asset isn't tied to a location.
- **Department**: The department to which the asset belongs.
- **Asset Type**: The type of asset (iOS, Android OS, etc.).
- **Last Seen**: The time and date when the last activity was observed on the asset.
- **Authentication Status**: Indicates whether the asset is authenticated or not.
- **Enrolled Device Type Version**: The Zscaler Client Connector version installed on the asset.
- **Device Hostname**: The unique ID assigned to the asset to identify it on the internet.
- **OS Type**: The asset's operating system.
- **OS Version**: The operating system version information.

See image.

This section shows where the asset is located on the map. Hover over the asset to view the city and country information.

See image.

This section lists the top events observed within the last 7 days that have contributed to the risk score change of the asset. These events are listed in ascending order with the timestamp. For each event, you can view the:

- Threat Category
- Threat Name
- URL Category
- URL Name

You can click the **Export**icon () to download the risky events to a CSV file and click **View All Events** to view all the risky events in a drawer.

See image.

[Image: Asset Risk Score]

[Image: Asset Risk Score Trend]

[Image: Asset Details]

[Image: Asset Location]

[Image: Events Contributing to Risk for Last 7 Days Section]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/viewing-financial-risk","lastmod":"2026-10-13T23:58Z","nid":"1546774"} -->
## Viewing Financial Risk

- Source: https://help.zscaler.com/risk360/viewing-financial-risk
- Product: Risk360
- Path: Risk360 Help > Financial Risk > Viewing Financial Risk
- Last modified: 2026-10-13T23:58Z
- Summary: Information on the financial factors affecting your organization financially in the Admin Portal.

The Financial Risk page (Analytics > Risk360 > Financial Risk) gives visibility into your organization's potential financial loss exposure for your current risk score. You can also analyze the factors affecting financial loss exposure and view the loss curve over time to take appropriate actions to mitigate your organization's financial risks.

## Filtering

1. **Settings**: You can manage the financial risk calculation parameters. To learn more, see [Managing Financial Risk Settings](https://help.zscaler.com/risk360/managing-financial-risk-settings).
2. Download the complete list of factors affecting the financial risk to a CSV file.

## Financial Risk Page Widgets

- Financial Summary
- Loss Curve
- Top 10 Financial Contributing Factors

View our organization's risk score-based financial exposure and the exposure without Zscaler. The section also provides an estimate of how much of this financial risk exposure can be reduced by implementing the recommended actions from the Top 10 Financial Contributing Factors section.

See image.

The graph shows the loss estimate change over the last 6 months.

See image.

View the top 10 factors contributing to your organization's financial risk exposure. For each factor, you can see:

- **Financial Exposure**: The financial loss estimate is in US dollars.
- **Factor Name**: The name of the contributing factor affecting the risk exposure.
- **Category**: The category the factor falls under.
- **Your Score**: The total score assigned to the factor and your score based on the configuration (0 being a healthy score). The total score for a factor depends on its severity.
- **Licensed?**: Whether you are subscribed to the required feature to implement the recommended action (**Y** for Yes and **N** for No).
- **Recommended Actions**: The recommended action that needs implementation to reduce your financial risk exposure.

Click on a financial contributing factor; you are redirected to the [Factors](https://help.zscaler.com/risk360/viewing-risk360-dashboard) page where you can see all the factors and analyze them.

See image.

[Image: Financial Summary Section]

[Image: Loss Curve Section]

[Image: Top 10 Financial Contributing Factors Section]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/viewing-risk-factors","lastmod":"2026-10-13T23:36Z","nid":"1546764"} -->
## Viewing Risk Factors

- Source: https://help.zscaler.com/risk360/viewing-risk-factors
- Product: Risk360
- Path: Risk360 Help > Dashboard & Analytics > Viewing Risk Factors
- Last modified: 2026-10-13T23:36Z
- Summary: Information about the factors affecting your risk score in the Admin Portal.

The Factors page (Analytics > Risk360 > Factors) shows the list of contributing factors that are affecting your organization's risk score. The Risk360 service quantifies each factor according to its risk weight, which then adds to your overall organization risk score and also maps these factors to various renowned risk and security frameworks like MITRE, NIST, etc.

## Contributing Factors to Organizational Risk Score

From the top right of the page, you can select how you want to view the page. Based on your selection, the page updates to the following views:

- Attack-Based
- Entity-Based

The attack view shows the factors in a single list.

In this view, you can:

1. Export the factors contributing to your organization's risk score into a CSV file. The downloaded file shows all the factors contributing to your organization's risk score, irrespective of any filter selected at the time of the download.
2. Switch to the entity-based view (**Tree View**).
3. View the category-based risk score for your organization.
4. Search for a factor.
5. View a list of all the contributing factors to your organization's risk score. For each factor, you can see:
  - **Factor Name**: The name of the contributing factor affecting the risk score.
  - **Category**: The category the factor falls under.
  - **Your Score**: The score for the contributing factor. The total score for a factor depends on its severity (0 being a healthy score).
  - **Last 30 Days**: The graph showing the last 30-day score trend for that factor.
  - **Entities**: The entities affected by the factor.
  - **Licensed?**: Whether you are subscribed to the required feature to implement the recommended action (**Y** for Yes and **N** for No).
  - **Recommended Actions**: The recommended action proposed to attain a healthy risk score. Click on any of the columns (except Licensed?, Include, and Entities) to view more information about the factor in the drawer view:
    - Drawer
6. Disable this option to remove the factor from risk score computation by providing an explanation. By default, this option is enabled for all factors. You can exclude a factor if you have a compensating control over the factor or any other reason. Compensating controls are supplementary security measures that are implemented to protect against identified risks or threats (e.g., multi-factor authentication, firewalls, antivirus software). The changes made by the admin are captured in the [audit logs](https://help.zscaler.com/risk360/about-risk360-audit-logs) with the username and reason provided for the change. See image.

[Image: Contributing Factors to Organizational Risk Score]

The drawer consists of the following tabs:

### Details

On the Details tab, you can view the following information:

- The name of the factor.
- **Severity**: The severity of the factor.
- **Recommended Actions**: The recommended action proposed to attain a healthy risk score.
- **Description**: Detailed information about the factor, useful help article links, and a link that redirects you to the Zscaler service's admin portal that is responsible for the factor, if available.
- **Related Recommendation Cards**: The related discovered problems and their recommendations.

Each problem or factor affecting your organization's risk is visualized in the form of Cards on the Insights Page.

[Image: The Drawer view for the factors in the Risk360 Portal]

### Compliance

On the Compliance tab, you can view a list of recognized cybersecurity frameworks and their control IDs mapped to the factor. Click on the control ID; you're redirected to the framework's website where the control IDs are explained in detail.

[Image: Compliance tab in the Factors tab]

The entity-based view shows the factors listed within their category.

In this view, you can:

1. Export the factors contributing to your organization's risk score into a CSV file. The downloaded file shows all the factors contributing to your organization's risk score, irrespective of any filter selected at the time of the download.
2. Switch to the attack-based view (**List View**).
3. Filter factors for specific entities by clicking the entity tiles. To deselect an entity, click on it again.
4. View the contributing factors to your organization's risk score. For each factor, you can see:
  - **Factor Name**: The name of the contributing factor affecting the risk score.
  - **Recommended Actions**: The recommended action proposed to attain a healthy risk score.
  - **Licensed?**: Whether you are subscribed to the required feature to implement the recommended action (**Y** for Yes and **N** for No).
  - **Your Score**: The score for the contributing factor. The total score for a factor depends on its severity (0 being a healthy score).
  - **Last 30 Days**: The graph shows the last 30-day score trend for the factor.
  - **Include**: Whether the factor is enabled for risk score computation. Click on any of the columns (except Licensed? and Include) to view more information about the factor in the drawer view:
    - Drawer
5. Disable this option to remove the factor from risk score computation by providing an explanation. By default, this option is enabled for all factors. You can exclude a factor if you have a compensating control over the factor or any other reason. Compensating controls are supplementary security measures that are implemented to protect against identified risks or threats (e.g., multi-factor authentication, firewalls, antivirus software). The changes made by the admin are captured in the [audit logs](https://help.zscaler.com/risk360/about-risk360-audit-logs) with the username and reason provided for the change. See image.
6. Show or hide the factors for a specific category.

The drawer consists of the following tabs:

### Details

On the Details tab, you can view the following information:

- The name of the factor.
- **Severity**: The severity of the factor.
- **Recommended Actions**: The recommended action proposed to attain a healthy risk score.
- **Description**: Detailed information about the factor, useful help article links, and a link that redirects you to the Zscaler service's admin portal that is responsible for the factor, if available.
- **Related Recommendation Cards**: The related discovered problems and their recommendations.

[Image: The Drawer view for the factors in the Risk360 Portal]

### Compliance

On the Compliance tab, you can view a list of recognized cybersecurity frameworks and their control IDs mapped to the factor. Click on the control ID; you're redirected to the framework's website where the control IDs are explained in detail.

[Image: Compliance tab in the drawer]

[Image: Factor Override Note WIndow]

[Image: Factor Override Note WIndow]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/viewing-risk-insights","lastmod":"2026-10-13T23:38Z","nid":"1546765"} -->
## Viewing Risk Insights

- Source: https://help.zscaler.com/risk360/viewing-risk-insights
- Product: Risk360
- Path: Risk360 Help > Dashboard & Analytics > Viewing Risk Insights
- Last modified: 2026-10-13T23:38Z
- Summary: Information on Risk360 Insights, the different types of problems causing higher risk scores and further analyze them with interactive widgets.

The Insights page (Analytics > Risk360 > Insights) gives visibility into your organization's current risks and vulnerabilities. The page keeps updating in real time with the latest risks and recommendations discovered within your Zscaler environment.

## Viewing Insights

- View the category-based risk score for your organization at the top of the page.
- View a list of all problems discovered by the Risk360 service. For each problem, you can see the following information:
  - The problem title, its category, and the day it was generated.
  - **Problem**: The statement explaining the problem.
  - **Recommendation**: The recommendation to remediate the problem.
  - **Trend**: The section shows the problem trend (if applicable).
- Analyze the problem further using the Explore link. To learn more, see [Exploring Risk Problems](https://help.zscaler.com/risk360/exploring-risk-problems).

See image.

[Image: Inisghts page showing problem cards]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/viewing-risk360-dashboard","lastmod":"2026-10-13T23:32Z","nid":"1546763"} -->
## Viewing the Risk360 Dashboard

- Source: https://help.zscaler.com/risk360/viewing-risk360-dashboard
- Product: Risk360
- Path: Risk360 Help > Dashboard & Analytics > Viewing the Risk360 Dashboard
- Last modified: 2026-10-13T23:32Z
- Summary: Information on the Risk360 dashboard and widgets accessible within the Admin Portal.

The Risk360 Dashboard (Analytics > Risk360) gives visibility and insight into your organization's risk score, contributed by various underlying factors such as exposed servers, recent malware outbreaks, segmentation posture, and data uploads to risky applications. Zscaler's architecture quantifies these events across 4 major categories, such as exposure of attack surfaces, asset compromise, lateral propagation, and sensitive data loss. You can study how your organization's risk score has changed over time and compare your score against industry peers. Different risk factors bear different weights on the score. For example, an active infection is more severe than a blocked access attempt to a blocked destination.

## Dashboard Widgets

- Organization Risk Score
- Risk Score Trend
- Risk Event by Location
- Contributing Factors by Entity
- Top 10 Factors
- High Impact Recommendations

The section shows the Zscaler-computed risk score for your organization and the industry peer average risk score. Your organization's risk score is an average risk score across 4 categories, i.e., External Attack Surface, Compromise, Lateral Propagation, and Data Loss. You can study how the risk score has changed over time and compare your score against your industry peers. The following severities appear for the score ranges:

- Low (0–25)
- Medium (26–50)
- High (51–75)
- Critical (76–100)

Hover over the dollar symbol to view the financial risk estimates. You can click **View Details**to further analyze it; you are redirected to the [Financial Risk](https://help.zscaler.com/risk360/viewing-financial-risk) page.

See image.

The graph shows the Zscaler-computed and industry peer average risk score trend for the last 90 days. Hover over a point in the graph to view the risk score for that date. You can select to view the risk trend for a specific risk score type by using the checkboxes at the bottom of the graph.

See image.

Click **Key Events** to view significant events that contributed to your risk score in an enlarged view.

- Enlarged View

The map shows a category-based number of risky events from geolocation coordinates derived by looking at the client or server IP. As geo-IP lookups are only possible for a subset of overall risky events, the location visualizations represent a small fraction of overall risky events, but the map view allows you to visualize the geospatial distribution of risky events wherever possible. Hover over a location to view the number of risky events across each category. Use the mouse to drag within the maps or zoom in (+) and out (-). The bottom left of the section shows the top risky locations with the percentage of risky events in descending order.

See image.

This section shows the total number of contributing factors from each entity. The circle chart shows the segregation across each category affected by these factors:

- **Workforce**: The factors contributing to the risk score due to risky user activity.
- **3rd Parties**: The factors contributing to the risk score due to activities by 3rd-party users (e.g., contract workers).
- **Applications**: The factors contributing to the risk score due to the usage of unsanctioned or less secure SaaS applications.
- **Assets**: The factors contributing to the risk score due to exposed organizational assets.

Hover over the circle chart to view the number of factors from each category and the percentage contribution to the total number of factors in that entity. You can click **View All**to further analyze it; you are redirected to the[Factors](https://help.zscaler.com/risk360//viewing-risk-factors) page.

See image.

View top 10 factors contributing to your organization's risk score. For each factor, you can view the following information:

- **Category**: The category the factor falls under.
- **Factor Name**: The name of the contributing factor affecting the risk score.
- **Your Score**: The score for the contributing factor. The total score for a factor depends on its severity (0 being a healthy score).
- **Last 30 Days**: The graph showing the last 30-day score trend for that factor.
- **Entities**: The entities affected by the factor.
- **Licensed?**: Whether you are subscribed to the required feature to implement the recommended action (**Y** for Yes and **N** for No).
- **Recommended Actions**: The recommended action required to lower the risk score.

You can click **View All**to further analyze it; you are redirected to the[Factors](https://help.zscaler.com/risk360//viewing-risk-factors) page.

See image.

The section shows top factors with high impact on your risk score and the recommendation to lower your organization's risk score. Each recommendation consists of the category name, the day it was discovered, the consequence of not implementing the recommendation, and the trend (if applicable). You can click **Explore**to further analyze a particular recommendation or click **View All** to view the list of all the recommended actions; you are redirected to the [Insights](https://help.zscaler.com/risk360/viewing-risk-insights) page.

See image.

The **Risk Score Trend** graph shows the top 10 events impacting the risk score. Hover over an event to view the change in the risk score because of the event and the list of contributing [factors](https://help.zscaler.com/risk360//viewing-risk-factors) within the event.

The **Top 10 Events** section lists the top 10 events observed within the last 90 days. These events are numbered in the order of their occurrence. Click **View All Events** to go to the [Score Change Log](https://help.zscaler.com/risk360/viewing-risk360-score-change-logs) page, where you can view *all* the events that contributed to the risk score change in detail.

See image.

[Image: Enlarged-View]

[Image: Organization Risk Score Section]

[Image: Risk Score Trend Section]

[Image: Risk Events by Location Section]

[Image: Contributing Factors by Entity Section]

[Image: Top 10 Factors Section]

[Image: High Impact Recommendations Section]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/viewing-risk360-score-change-logs","lastmod":"2026-10-20T12:58Z","nid":"1538852"} -->
## Viewing the Risk360 Score Change Logs

- Source: https://help.zscaler.com/risk360/viewing-risk360-score-change-logs
- Product: Risk360
- Path: Risk360 Help > Logs > Viewing the Risk360 Score Change Logs
- Last modified: 2026-10-20T12:58Z
- Summary: Information regarding risk score change logs within the Risk360 service.

The Score Change Log page (Data Explorer > Risk360 > Score Change Log) records the risk score change logs across categories and factors. You can monitor risk score changes and review the action or event that resulted in a risk score change.

## Filtering

- **Filter Data**: Filter logs by Change Event, Category, Factor Group, or Factor.
- **Search**: Search for specific logs.
- **Download**: Download a CSV file. The times mentioned in the CSV file are in PDT.

## Risk Score Change Logs Table

The table shows a list of risk score changes. For each score change, you can see:

- **Timestamp**: The date and time of the user's action.
- **Change Event**: The event that affected the risk score (override, weight, or score).
- **Risk Category**: The Risk360 category where the change occurred (External Attack Surface, Compromise, Lateral Propagation, or Data Loss).
- **Factor Group**: The factor group that is affected.
- **Factor**: The factor that is affected.
- **Notes**: Any additional information about the event.
- **Previous Value**: The score before the event.
- **Current Value**: The current score after the event.

See image.

[Image: Risk Score Change Logs]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/risk360/what-risk360","lastmod":"2026-10-29T15:47Z","nid":"1452526"} -->
## What Is Risk360?

- Source: https://help.zscaler.com/risk360/what-risk360
- Product: Risk360
- Path: Risk360 Help > What Is Risk360?
- Last modified: 2026-10-29T15:47Z
- Summary: Introductory information on Risk360.

Zscaler requests you read through the Risk360 service disclaimer before using the service. To learn more, see [Product Output Disclaimer](https://help.zscaler.com/legal/product-output-disclaimer).

Threat actors are constantly exploring new ways to exploit organizations' attack surfaces, move within the environment, and steal data. This makes it critical for security leaders to holistically assess and investigate potential risks to mitigate them. Traditional standalone risk tools and manual processes often make a holistic approach impossible, leading to increased business disruption and brand vulnerability. The risk of long-term financial impact has never been higher. These and other factors have made cyber risk management a board-level priority.

Risk360 analyzes your organization's security data and provides real-time risk metrics to quantify the risk at the organization level and 4 major attack stages:

- **External Attack Surface**: Analyzes external attack surfaces across a range of publicly discoverable variables, such as exposed servers and autonomous system numbers (ASNs) to determine vulnerable internet-facing assets.
- **Compromise**: Analyzes events, security configurations, and traffic flow attributes to compute the likelihood of a compromise.
- **Lateral Propagation**: Analyzes various private access settings and metrics to compute lateral propagation risks.
- **Data Loss**: Analyzes sensitive data attributes to determine potential data leakage risks.

## Key Features and Benefits

The following are the key features and benefits of Risk360:

- Provides a holistic risk analysis and displays factors driving your organization's cyber risk with actionable insights to mitigate the risk.
- Allows you to understand your organization's potential financial exposure using [Monte Carlo simulation](https://help.zscaler.com/unified/quantifying-loss-monte-carlo-simulation).
- Facilitates [risk reporting](https://help.zscaler.com/unified/downloading-risk-reports) for various stakeholders.
- Enables [peer benchmarking](https://help.zscaler.com/unified/managing-peer-score-settings)to understand how your organization is addressing risk compared to industry peers.
- Streamlines compliance efforts against major compliance frameworks.
- Integrates with the Zscaler Zero Trust Exchange (ZTE) for seamless deployment and does not require additional hardware upgrades.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/about-assets-uvm","lastmod":"2026-07-13T21:06Z","nid":"1527976"} -->
## About Assets in UVM

- Source: https://help.zscaler.com/uvm/about-assets-uvm
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Remediate for UVM > About Assets in UVM
- Last modified: 2026-07-13T21:06Z
- Summary: Information on the Assets page in the Unified Vulnerability Management (UVM) application of the SecOps Platform.

The Assets page provides a centralized view of the assets in your organization's Unified Vulnerability Management (UVM) app.Each asset represents a single asset in your environment, unified (i.e., merged) and enriched with information from multiple sources. On this page, you can explore asset details and statuses, view the sources and records from which it was merged, view the findings it contains, and view the tickets it's related to.

The Assets page provides the following benefits and enables you to:

- Access and organize assets using system-saved views, filters, grouping options, and customizable table columns to focus on specific scenarios.
- Explore detailed information about each asset, including associated tickets and findings, risk scores, ownership, and the sources that the assets were detected on.
- Understand how the asset was merged from multiple sources into a unified entity.

## About the Assets Page

On the Assets page (Vulnerabilities > Assets), you can do the following:

1. Select from system-saved views, or views [you previously saved](https://help.zscaler.com/uvm/creating-managing-saved-views).
  - List of System-Saved Views
2. Search for specific assets by entering keywords in the search bar.
3. [Save your view](https://help.zscaler.com/uvm/creating-managing-saved-views) for quick access after making adjustments to it (e.g., applying filters, adjusting columns, or grouping).
4. [Filter](https://help.zscaler.com/uvm/using-filters) assets by **Asset Is Crown Jewel, State**, **Owner ID**, or **Source**.
5. Explore the **Overview**charts to gain high-level insights into the assets and their risk level in your environment. The charts are adjusted by the selected view and filters.
  - **Number of Assets by Risk Score**: Displays the number of assets in the different risk score ranges (in increments of 0.5). The X-axis represents the max severity score of active findings related to the asset, and the colors represent the risk category. You can hover over the bars to view the number of assets and the exact score range.
  - **Asset Count by Type**: Presents asset count categorized by asset type, displaying the 5 most frequently occurring types.
  - **Asset Count by Operating System**: Displays the number of assets categorized by operating system, displaying the 5 most frequently occurring types.
6. [Group assets](https://help.zscaler.com/uvm/grouping-operational-views-group) by fields such as **Asset State**, **Asset ID**, or **Asset Owner ID**.
7. Refresh the page to reflect the most current information.
8. Export the list of assets and their associated details as a CSV file.
9. [Modify the columns displayed in the table.](https://help.zscaler.com/uvm/managing-table-columns)
10. Select all assets on the page.
11. Click an asset to open individual [asset drawers](https://help.zscaler.com/uvm/managing-assets-uvm). When the default **Active**saved view is selected, you can see the following details for each asset:
  - **ID**: The asset's ID in the Agentic Security Operations Platform.
  - **Type**: The asset type (e.g., **Windows Workstation**, **Web Application**, **Container Image**).
  - **Name**: The asset's name.
  - **Risk Score**: The risk level of findings associated with the asset. The risk score is initially set by the default [reconciliation function](https://help.zscaler.com/uvm/attribute-reconciliation-default-functions), and reflects the highest severity score among the findings. The default can be customized through [Data Unification](https://help.zscaler.com/uvm/what-data-unification).
  - **Risk Mass**: The sum of all severity scores of the active findings associated with the asset.
  - **Owner ID**: The unit in the organization assigned to handling the asset.
  - **Sources**: The sources that the information on the asset is retrieved from.
  - **Is Crown** **Jewel**: A boolean field with values of **TRUE**or **FALSE**indicating whether the asset is defined as a crown jewel asset (i.e., one of your organization's most valuable assets).
  - **Site**: The site that the asset is located on.
  - **First Seen**: The earliest date on which a finding on the asset was first detected.
  - **Last Seen**: The latest date on which a finding on the asset was detected.
  - **Total Findings**: The sum of the active findings per severity.
  - **Tags**: Tags pulled from your sources that include information about the asset that can be [extracted](https://help.zscaler.com/uvm/configuring-field-unification) and used to enrich the asset data.

[Image: The Assets page in UVM]

The Assets page includes system views with predefined filter selections, providing quick access to common data scopes:

- **Active**: All active assets (i.e., all assets ingested into the account from your sources that have not been aged yet). This is the default view.
- **Vulnerable**: All active assets that have at least one active finding.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/about-findings","lastmod":"2026-07-13T21:06Z","nid":"1527991"} -->
## About Findings

- Source: https://help.zscaler.com/uvm/about-findings
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Remediate for UVM > About Findings
- Last modified: 2026-07-13T21:06Z
- Summary: Information on the Findings page in the Unified Vulnerability Management (UVM) application of the SecOps Platform.

The Findings page provides a centralized view of all findings within your organization's Unified Vulnerability Management (UVM) app. Each finding represents a vulnerability or misconfiguration detected on an asset and contextualized with additional information from multiple sources, such as CVE details, exposed secrets, or misconfigurations. Findings are grouped into tickets based on factors like remediation teams or the affected product. On this page, you can explore finding details, analyze their impact and status, and prioritize remediation using risk-driven insights.

The Findings page provides the following benefits and enables you to:

- Access and filter findings using system-saved views, grouping options, customizable table columns, and advanced filters to focus on specific scenarios.
- Dive into detailed information about each finding, including associated assets, severity scores, and related tickets to prioritize actions effectively.
- Dispatch remediation campaigns by manually grouping findings into a single ticket.

## About the Findings Page

On the Findings page (Vulnerabilities > Findings), you can do the following:

1. Select from system-saved views, or views [you previously saved](https://help.zscaler.com/uvm/creating-managing-saved-views).
  - List of System-Saved Views
2. [Save your view](https://help.zscaler.com/uvm/creating-managing-saved-views) for quick access after making adjustments to it (e.g., applying filters, adjusting columns or grouping).
3. [Filter](https://help.zscaler.com/uvm/using-filters) findings by **Severity**, **Source**, **Asset Type**, **First Seen**,or **Last Seen**.
4. Search for specific findings by entering keywords in the search bar.
5. Explore the **Overview**charts to gain high-level insights into the findings and their risk level in your environment. The charts are adjusted by the selected view and filters.
  - **Findings by Severity**: Categorizes findings by severity, comparing their original severity scores (left bar) to recalculated contextualized scores (right bar) for each severity category. This highlights how contextualized scores provide more accurate severity assessments. To learn more, see [Understanding Severity Score](https://help.zscaler.com/uvm/understanding-severity-score).
  - **Findings Count by Source Name**: Displays the number of findings grouped by source, showing the top 5 most frequently occurring sources.
  - **Finding Duplication**: Details the number of findings retrieved from different sources, showcasing how duplicates are reduced and findings are consolidated into actionable tickets for efficient remediation.
6. Apply actions to multiple findings:
  - **Update**: Update finding details (e.g., finding SLA, state).
  - **Create Ticket**: Create a ticket to split the selected findings from their current ticket, and adds them to a new ticket. The new ticket is locked, and the tickets that the findings originate from are listed on the new ticket's [Related Tickets](https://help.zscaler.com/uvm/managing-tickets-uvm) tab.
7. [Group findings](https://help.zscaler.com/uvm/grouping-operational-views-group) by fields such as **Severity Score**, **Finding Type**, or **Source**.
8. Refresh the page to reflect the most current information.
9. Export the list of findings and their details as a CSV file.
10. [Modify the columns displayed in the table.](https://help.zscaler.com/uvm/managing-table-columns)
11. Select all findings on the page.
12. Click a finding to open individual [finding drawers](https://help.zscaler.com/uvm/managing-findings-uvm). When the default **Active Critical and High Findings**saved view is selected, you can see the following details for each finding:
  - **ID**: The unique UVM finding ID.
  - **Severity Score**: The severity score assigned to the finding, calculated based on [severity score settings](https://help.zscaler.com/uvm/configuring-severity-scores).
  - **Title**: The name or description of the finding.
  - **Sources**: The sources from which the finding was ingested.
  - **Asset ID**: The ID of the asset that the finding was detected on.
  - **Asset Type**: The category or classification of the asset related to the finding (e.g., server, application, device).
  - **CVE**: The CVE of the finding, if applicable (i.e., relevant to CVE type findings only).
  - **First Seen**: The date the finding was first detected on your sources.
  - **Last Seen**: The most recent date the finding was detected.

[Image: The Findings page in UVM]

The Findings page includes system views with predefined filter selections, providing quick access to common data scopes:

- **Active Critical and High Findings**: Active findings with critical or high severity. This is the default view.
- **New Findings**: Findings detected within the last 7 days.
- **Active CVE Vulnerabilities**: Active findings classified as CVE-type vulnerabilities.
- **Active Misconfigurations**: Active findings classified as misconfigurations.
- **Known Exploited Active Findings**: Active findings with a high likelihood of being exploited as indicated by the Known Exploited [filter](https://help.zscaler.com/uvm/using-filters) value set to TRUE.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/about-tickets","lastmod":"2026-07-13T21:06Z","nid":"1527801"} -->
## About Tickets

- Source: https://help.zscaler.com/uvm/about-tickets
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Remediate for UVM > About Tickets
- Last modified: 2026-07-13T21:06Z
- Summary: Information on the Tickets page in the Unified Vulnerability Management (UVM) application of the SecOps Platform.

The Tickets page provides a centralized view of your organization's Unified Vulnerability Management (UVM) tickets. Each ticket in the table aggregates related findings into a single work item that can be fixed as one task. On this page, you can explore ticket details and statuses, assign tickets to remediation owners, and initiate ticket remediation by dispatching tasks to external work management platforms (e.g., Jira, ServiceNow).

The Tickets page provides the following benefits and enables you to:

- Access and organize tickets using system-saved views, filters, grouping options, and customizable table columns to focus on specific scenarios or issues.
- Dive into detailed ticket information to prioritize actions, assign owners, and understand associated findings and assets.
- Dispatch tickets to external platforms (e.g., Jira, ServiceNow) to streamline workflows and remediation processes.

## About the Tickets Page

On the Tickets page (Vulnerabilities > Tickets), you can do the following:

1. Select from system-saved views or views [you previously saved](https://help.zscaler.com/uvm/creating-managing-saved-views).
  - List of System-Saved Views
2. Search for specific tickets by entering keywords in the search bar.
3. [Save your view](https://help.zscaler.com/uvm/creating-managing-saved-views) for quick access after making adjustments to it (e.g., applying filters, adjusting columns, or grouping).
4. [Filter](https://help.zscaler.com/uvm/using-filters) tickets by **Severity**, **Status**, **Assignee**, or **Source**.
5. Apply actions to multiple tickets:
  - **Update**: Update the details of a group of selected tickets.
  - **Merge**: Merge multiple selected tickets into one ticket.
  - **Comment**: Add comments to a group of selected tickets.
  - **Create 3rd party Issue**: Dispatch a group of selected tickets to external work management systems.
6. [Group tickets](https://help.zscaler.com/uvm/grouping-operational-views-group) by fields such as **Severity**, **Ticket Type**, or **Assignee**.
7. Refresh the page to reflect the most current information.
8. Export the list of tickets and their associated details as a CSV file.
9. [Modify the columns displayed in the table.](https://help.zscaler.com/uvm/managing-table-columns)
10. Select all policy violations on the page.
11. Click a ticket to open individual [ticket drawers](https://help.zscaler.com/uvm/viewing-uvm-tickets). When the default **Active**saved view is selected, you can see the following details for each ticket:
  - **ID**: The unique UVM ticket ID.
  - **Severity Score**: The [severity score](https://help.zscaler.com/uvm/understanding-severity-scores) assigned to the ticket, calculated based on the severity scores of the findings within the ticket (e.g., using the highest score or the average score).
  - **Risk Mass**: The sum of severity scores of findings in the ticket.
  - **Title**: The ticket title, as configured in ticket [grouping rules](https://help.zscaler.com/uvm/configuring-grouping-rules).
  - **First Seen**: The ticket's first seen date, which reflects the earliest detected finding included in the ticket.
  - **SLA**: The SLA deadline for the ticket.
  - **Assignee**: The remediation owner assigned to remediate the ticket.
  - **Sources**: The sources that the findings in the ticket were ingested by.
  - **Status**: The current status of the ticket.
  - **Remediation**: The percentage of findings resolved within the ticket, based on those that are no longer detected by your sources.

[Image: The Tickets page in UVM]

The Tickets page includes system views with predefined filter selections, providing quick access to common data scopes:

- **Active**: All active tickets (i.e., all tickets with at least one active finding). This is the default view.
- **Closed**: All tickets with a status tagged as closed in status settings (by default, this is the Confirmed status).
- **Missing Assignee**: All tickets with an unpopulated assignee field.
- **No External Ticket Created**: All tickets that are not linked to an external case management issue.
- **Over SLA**: All open tickets with expired service level agreements (SLA).
- **Pending Confirmation**: All tickets are automatically set as inactive when they no longer contain active findings, but have not yet been manually set as closed by the assignee.
- **Tickets With New Findings**: All tickets to which findings were added in the last week.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/configuring-discovery-settings","lastmod":"2026-05-22T07:06Z","nid":"1538686"} -->
## Configuring Discovery Settings

- Source: https://help.zscaler.com/uvm/configuring-discovery-settings
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > External Attack Surface Management for UVM > Configuring Discovery Settings
- Last modified: 2026-05-22T07:06Z
- Summary: How to configure asset discovery settings in Zscaler's AEM and UVM apps to identify and manage your internet-exposed assets using Zscaler's External Attack Surface Management (EASM) capabilities.

Zscaler's External Attack Surface Management (EASM) capabilities require you to create discovery profiles and configure seeds to initiate the discovery process for internet-exposed assets. A seed is a known, legitimate asset belonging to your organization—such as a domain, IP address, or IP address block—that can be used to discover other assets linked with your organization. You can also use an organization's name as a seed to find related domains by performing a reverse domain lookup.

You can create a discovery profile by including or excluding specific seeds across different asset types. This discovery profile is used to scan for asset connections that are associated with the seeds. Discovery profiles add a layer of granularity to tracking and managing your attack surface by grouping relevant seeds. For example, you can create distinct discovery profiles for different business entities (e.g., parent company, subsidiaries) to individually manage the corresponding attack surfaces.

When you configure and activate your discovery profile, the discovery engine starts scanning the internet for asset connections using seeds to map your organization's attack surface and build an inventory of the internet-exposed assets. After the scan is completed, you can view the unified asset inventory in Asset Exposure Management (AEM), and the risks identified for the assets and enriched security insights in Unified Vulnerability Management (UVM). The asset scan is performed weekly, and the asset and findings data in AEM and UVM is updated to reflect the latest information. In addition, when seeds within a discovery profile are modified, a new scan is triggered to update the asset inventory based on the new set of seeds. Outdated or irrelevant assets are identified and marked inactive depending on your [asset aging](https://help.zscaler.com/uvm/aging-assets) configuration.

- To access Zscaler's EASM capabilities, your organization must have either AEM or UVM, or both. EASM functionalities vary between these apps, with AEM focusing on asset inventory and policy coverage to reduce overall risk, and UVM simplifying the management of associated vulnerabilities and remediating risks from a centralized platform.
- To configure and manage EASM Discovery Settings, your assigned role must include Read, Create, Edit, and Delete permissions for the EASM Configuration resource. To learn more, see [Creating Custom Roles](https://help.zscaler.com/uvm/creating-managing-role-permissions) and [Assigning Roles to Users](https://help.zscaler.com/uvm/assigning-roles-users).

The following section explains how you can configure and manage EASM discovery settings. To learn more about EASM capabilities, see [Understanding Zscaler EASM Capabilities](https://help.zscaler.com/uvm/understanding-zscaler-easm-capabilities) and [Understanding Asset Discovery with Zscaler EASM](https://help.zscaler.com/uvm/understanding-asset-discovery-zscaler-easm).

## Creating a Discovery Profile

To create a discovery profile:

1. In the Zscaler Security Operations (SecOps) platform, go to **Configure**> **EASM Settings**. See image. You can also access this page from **Assets** > **Settings** in AEM, or **Vulnerabilities** > **Settings** in UVM.
2. If you are configuring your first discovery profile, click **Create a profile**. If one or more profiles already exist, click **New Profile**. The **Create Profile** window appears.
3. In the **Create Profile** window:
  1. **Name**: Enter a name for the discovery profile.
  2. **Scan Frequency**: Scanning frequency is automatically set to **Weekly** and cannot be changed.
  3. Select the type of seed asset you want to configure: A discovery profile can have a maximum of 100 seeds across the seed types.
    - Domains
    - IP Addresses
    - IP Blocks
    - Organizations
4. Click **Save**. The discovery profile is saved and displayed on the **EASM Settings** page. On this page, you can view your configured discovery profiles along with their name, individual counts of included and excluded seeds, last scan timestamp, and scan status. The scanning process typically takes a few hours, and you can track the scan status, including progress, successful completion, and failure, under the **Status** column. See image.

After scanning is completed, you can view the ingested assets on the [Assets](https://help.zscaler.com/uvm/about-assets-uvm) page and the associated risk detections on the [Findings](https://help.zscaler.com/uvm/about-findings-operational-view-uvm) page.

1. Select **Included Domains** or **Excluded Domains**to include or exclude specific domains from scanning, respectively. To exclude specific domains, you must first include at least one seed (of any type) to define the target for initiating scanning.
2. You can either upload a CSV file containing the domain names or manually enter them: Domains, subdomains, top-level domains, and punycode extensions are supported. You can use the search option to locate specific domains within include or exclude lists. To remove an entry, click the **Delete** icon displayed for the field. See image.
  - To use a CSV file, click **Upload .CSV File** and select the required file. Ensure that the file contains valid domains, with each entry listed in a separate row. A header row is not required.
  - To manually enter the domain names:
    1. Click **Add Domains**. The **Add Domains** drawer appears.
    2. In the **Add Domains** drawer, enter the domain name or subdomain (e.g., `acme.com` or `support.acme.com`) in the text field. To add multiple entries, click **Add More**.
    3. Click **Done**. See image.
3. Click **Save**.

1. Select **Included IP Addresses** or **Excluded IP Addresses** to include or exclude specific IP addresses from scanning, respectively. To exclude specific IP addresses, you must first include at least one seed (of any type) to define the target for initiating scanning.
2. You can either upload a CSV file containing the IP addresses or manually enter them: The IP address must be a strictly formatted IPv4 address (e.g., `192.0.2.2`). Subnet mask, port number, and CIDR notation (e.g., appending `/24` is invalid) are not supported. IPv6 addresses are also not supported. You can use the search option to locate specific IP addresses within include or exclude lists. To remove an entry, click the **Delete** icon displayed for the field. See image.
  - To use a CSV file, click **Upload .CSV File** and select the required file. Ensure that the file contains valid IP addresses, with each entry listed in a separate row. A header row is not required.
  - To manually enter the IP addresses:
    1. Click **Add IP Addresses**. The **Add IP Addresses** drawer appears.
    2. In the **Add IP Addresses**drawer, enter the IP address (e.g., `192.0.2.24`) in the text field. To add multiple entries, click **Add More**.
    3. Click **Done**. See image.
3. Click **Save**.

1. Select **Included IP Blocks**or **Excluded IP Blocks**to include or exclude specific IP address blocks from scanning, respectively. To exclude specific IP address blocks, you must first include at least one seed (of any type) to define the target for initiating scanning.
2. You can either upload a CSV file containing the IP address blocks or manually enter them: Ensure that the IP address blocks are valid and meet specific, predefined conditions. See validation criteria. You can use the search option to locate specific IP address blocks within include or exclude lists. To remove an entry, click the **Delete** icon displayed for the field. See image.
  - To use a CSV file, click **Upload .CSV File** and select the required file. Ensure that the file contains valid IP address blocks, with each entry listed in a separate row. A header row is not required.
  - To manually enter the IP address blocks:
    1. Click **Add IP Blocks**. The **Add IP Blocks**drawer appears.
    2. In the **Add IP Blocks**drawer, enter the IP address block (e.g., `192.0.2.0/32`) in the text field. To add multiple entries, click **Add More**.
    3. Click **Done**. See image.
3. Click **Save**.

1. Select **Included Organizations**or **Excluded Organizations**to include or exclude specific organizations from scanning, respectively. To exclude specific organizations from scanning, you must first include at least one seed (of any type) to define the target for initiating scanning.
2. Click **Add Organizations**. The **Add Organizations**drawer appears. You can use the search option to locate specific organizations within include or exclude lists. To remove an entry, click the **Delete** icon displayed for the field. See image.
  1. In the **Add Organizations**drawer:
    1. Enter the organization name (e.g., `Acme Inc.`) in the text field. The organization name must have a minimum length of 4 characters. To add multiple entries, click **Add More**.
    2. Click **Done**. See image.
3. Click **Save**.

- The IP address block must be formatted as a valid IP address followed immediately by a forward slash (`/`) and then a routing prefix (i.e., subnet mask).
- The IP address portion must strictly adhere to the formatting rules for IPv4 addresses.
- The subnet mask portion must be a valid, unsigned integer. Explicit positive or negative signs (e.g., `+24` or `-24`) are not allowed.
- The subnet mask must be between `20` and `32`, inclusive of these numbers (e.g., `192.0.2.0/32`). Subnet masks between `0` and `19`, including these numbers, are not allowed.

[Image: Discovery profiles configured in the EASM Settings page]

[Image: Add seed domains to discovery profile]

[Image: Add seed domains to discovery profile]

[Image: Add seed IP addresses to discovery profile]

[Image: Add seed IP addresses to discovery profile]

[Image: Add seed IP address blocks to discovery profile]

[Image: Add seed IP address blocks to discovery profile]

[Image: Add organization names to discovery profile]

[Image: Add organization names to discovery profile]

[Image: Adding new discovery profile]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/configuring-exception-settings","lastmod":"2026-11-25T06:51Z","nid":"1527626"} -->
## Configuring Exception Settings

- Source: https://help.zscaler.com/uvm/configuring-exception-settings
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Settings for UVM > Configuring Exception Settings
- Last modified: 2026-11-25T06:51Z
- Summary: How to manage exception settings in Unified Vulnerability Management (UVM).

You can set up and manage exception requests in Unified Vulnerability Management (UVM). Users with access to exception settings can enable and customize the exception request process in the account. To learn more about exceptions, see [Understanding Exceptions Requests](https://help.zscaler.com/uvm/understanding-exception-requests).

For access to exceptions settings, your assigned role must include the Read and Edit permissions under the Vulnerabilities App > Exception Settings resource. To learn more, see [Creating Custom Roles](https://help.zscaler.com/unified/creating-custom-roles) and [Managing User Roles](https://help.zscaler.com/unified/managing-user-roles). To learn more about assigning exception reviewers, see [Reviewing Exception Requests](https://help.zscaler.com/uvm/reviewing-exception-requests).

To set up exception requests, complete the following steps:

- Configuring the Exception Request
- Assigning Reviewers
- Configuring Email Notifications

After customizing the settings, select **Enable to allow exception request submissions for UVM tickets**at the top of the page to activate the **Request Exception**button in the UVM ticket drawers.

See image.

You can configure the fields in the Request Exception window to capture the necessary information when a requester submits an exception request for an extended service level agreement (SLA). This window appears when you click Request Exception in a relevant ticket drawer.

To configure the Request Exception window:

1. In the [Agentic SecOps Platform Admin Portal](https://help.zscaler.com/unified/signing-security-operations-platform-admin-portal#navigating-secops-platform), click **Vulnerabilities**.
2. In the left-side navigation, go to **Settings** > **Exceptions**.
3. Click **Exceptions Settings**. The **Exceptions**page appears.
4. In the **Request Form Fields** section, the **Exception Reason** and **Exception Requested SLA** fields are mandatory and cannot be removed.
  - Customize the Exception Reason field.
  - Add a new field to the Request Exception window.
5. (Optional) Hover over the field and select the **Required Field**checkbox. This ensures the field must be complete to submit the request exception.
6. (Optional) Drag and drop fields using the **Drag**icon to reorder how the fields will appear in the window.
7. Save the settings in one of the following ways:
  - Click **Save**. The exception settings will apply the next time data is ingested into your account.
  - In the **Save**drop-down menu, click **Save & Run**to save the settings and immediately apply them in your account.

1. Go to **Configure**> **Data Model**.
2. Under the **Entity/Field** column, click **Exception**.
3. Under **Exception**, click **Reason**. The **Reason** drawer opens.
4. In the **Reason**drawer, click the **Manual Updates**tab.
5. In the **Content Validation**section, adjust the values as needed. See image.
6. Click **Save**.

1. Click **Add Field**. A drop-down menu appears.
2. Select a field from the drop-down menu. If the field you need is not listed in the drop-down menu, you can create a custom field on the [Data Model](https://help.zscaler.com/unified/about-data-model-management) page. If you don't have access to the Data Model page, contact your admin.

If you integrate with a third-party exception management system, Zscaler recommends mirroring the required exception fields to maintain consistency and avoid potential errors or misalignments.

[Image: Content Validation on the Data Model Management page]

You can configure assignment rules to automatically assign new exception request submissions to designated reviewers based on shared attributes.

An assignment rule consists of two parts:

- **IF condition**: Defines a filter that determines which requests the rule applies to. The IF condition can be configured as structured conditions or as an expression.
- **Set Reviewer as**: Specifies the value to populate the Reviewer field with when the request meets the IF conditions.

The reviewer assignment ruleset includes a default fallback rule with no conditional logic that applies when no other rule conditions are met. This ensures that there is always a default method for populating the Reviewer field. By default, no value is set in the default rule, which leaves the Reviewer field empty. You can edit this rule to adjust the default value, but it cannot be removed or deleted.

To create an assignment rule:

1. In the [Agentic SecOps Platform Admin Portal](https://help.zscaler.com/unified/signing-security-operations-platform-admin-portal#navigating-secops-platform), click **Vulnerabilities**.
2. In the left-side navigation, go to **Settings** > **Exceptions**.
3. Click **Exceptions Settings**. The **Exceptions**page appears.
4. In the **Reviewer Assignment Rules**section, click **Add Rule**. The **Create Unification Rule** drawer opens.
5. In the **Create Unification Rule**drawer:
  1. **Name**: Enter a name for the rule.
  2. **IF**: Define the rule condition that determines which request the rule should apply to. For advanced filtering, click **Expression**. Supported functions, operators, and references, along with examples, are displayed when clicking the Expression text box.
    1. Select a field that the condition should be based on. Available fields include Exception fields and all fields with a relation to Exceptions.
    2. Select an operator (e.g., **Equals**, **Contains**). Available operators vary depending on the field type, indicated by the [icon](https://help.zscaler.com/unified/attribute-reconciliation-default-functions) next to field name.
    3. Enter the value that the rule should apply to. Exception Reviewer conditions are not case sensitive.
    4. (Optional) Use **AND**/**OR** logic to define compound rules:
      - **AND**populates the field only if the field meets all conditions in the rule.
      - **OR**populates the field if the field meets any of the conditions in the rule.
  3. **Set Reviewer as**: Select a method to set the value to populate the Reviewer field if the request meets the rule's conditions.
    - **By User**: Select a user from the drop-down menu. The available users in the drop-down menu that you can set as exception reviewers are users assigned the **Audit**permission under the **Vulnerabilities**> **Exceptions Operational View** resource. To learn more, see [Creating Custom Roles](https://help.zscaler.com/unified/creating-custom-roles). Additionally, the current account must be set as the user's **Main Account**for them to appear in the drop-down menu. To verify or update this setting, click the **Profile** menu in the top navigation bar, go to **Account Settings** > **User Management**, click a user, and verify the **Main Account**field. To learn more, see [Creating & Managing Users](https://help.zscaler.com/unified/creating-managing-users).
    - **Empty**: Select this method to prevent automatic reviewer assignment for requests that meet the rule's conditions, effectively leaving the Reviewer field unassigned.
6. Click **Add**to save the rule.
7. Save the settings in one of the following ways:
  - Click **Save**. The exception settings will apply the next time data is ingested into your account.
  - In the **Save**drop-down menu, click **Save & Run**to save the settings and immediately apply them in your account.

You can configure email notifications to alert reviewers when new exception requests are submitted. This helps reviewers stay informed, enabling them to review and process exception requests efficiently and in a timely manner. Configuring email notifications ensures that exception requests are properly routed and processed through your organization's workflow.

To configure email notifications for new exception requests:

1. In the [Agentic SecOps Platform Admin Portal](https://help.zscaler.com/unified/signing-security-operations-platform-admin-portal#navigating-secops-platform), click **Vulnerabilities**.
2. In the left-side navigation, go to **Settings** > **Exceptions**.
3. Click **Exceptions Settings**. The **Exceptions**page appears.
4. Enable **Email Notifications**, and select an option:
  - **Notify all reviewers of new exception requests**: Select if all reviewers are equally responsible for reviewing requests. An email is sent to all reviewers in the account.
  - **Notify assigned reviewer of new exception requests**: Select when you have assignment rules configured and you want to ensure that the designated reviewer is notified directly. An email is only sent to the reviewer assigned to review the request. If no reviewer is assigned to the exception, no email is sent.
5. Save the settings in one of the following ways:
  - Click **Save**. The exception settings will apply the next time data is ingested into your account.
  - In the **Save**drop-down menu, click **Save & Run**to save the settings and immediately apply them in your account.

When the email notification is sent for a single request submission, the email includes:

- **Ticket ID**: The unique identifier for the ticket associated with the exception request.
- **Ticket Title**: The title of the ticket associated with the exception request.
- **Requester**: The user who submitted the exception request.
- **Reason**: The reason for the exception request, as specified by the requester.
- **Current SLA**: The current SLA for the ticket.
- **Requested SLA**: The requested SLA extension for the ticket.

When the email notification is sent for multiple request submissions, the email includes a link to the Exceptions drawer filtered by the new exception requests.

[Image: Enable exceptions from the Exceptions page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/configuring-grouping-rules","lastmod":"2025-09-07T02:39Z","nid":"1527901"} -->
## Configuring Grouping Rules

- Source: https://help.zscaler.com/uvm/configuring-grouping-rules
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Settings for UVM > Configuring Grouping Rules
- Last modified: 2025-09-07T02:39Z
- Summary: How to configure grouping rules and rulesets in UVM.

Ticket grouping rules are customizable rules that aggregate findings with similar attributes into tickets to facilitate a more focused and productive work process. On initial account setup, grouping rules include a default active ruleset that implements grouping best practices. You can adjust the default grouping and align it to your organization's business logic.

You can create rulesets in the following ways:

- Create a new ruleset. After adding rules to your ruleset, activate and run the ruleset to reaggregate findings into tickets using your new ruleset. Activating your new ruleset deactivates the currently active ruleset. To learn more, see [Managing Grouping Rules](https://help.zscaler.com/uvm/managing-grouping-rules).
- Clone and edit the default ruleset to refine it according to your organization's needs. When complete, run the edited ruleset to reaggregate findings into tickets based on the newly configured grouping logic. To learn more, see [Managing Grouping Rules](https://help.zscaler.com/uvm/managing-grouping-rules).

## Configuring a Grouping Ruleset

A grouping ruleset is a collection of individual rules designed to group findings into tickets based on specific conditions.

You can have multiple rulesets in the account, but only one ruleset can be active.

To create a grouping ruleset:

1. In the **Vulnerabilities** app, go to **Settings** > **Grouping Rules**.
2. Click **New Rule Set**. The **Create Rule Set** page appears.
3. Enter a name for the ruleset.
4. Add at least one grouping rule in addition to the default fallback rule. Every ruleset includes a default fallback rule, which provides a default aggregation method for findings that don't match any conditions. The fallback rule can be edited, but can't be removed or deleted.

To aggregate findings into tickets based on your new logic, activate and run the new ruleset. If you only activate but don't run your new ruleset, it will run on the next data ingestion in your account. To learn more, see [Managing Grouping Rules](https://help.zscaler.com/uvm/managing-grouping-rules).

## Configuring Grouping Rules

Within a grouping ruleset, you can create individual rules that define how findings should be aggregated into tickets. For example, you can create a rule to group findings reported on the same vulnerable component (e.g., Adobe Acrobat) to facilitate fixing all findings in a single ticket. Every new ruleset must include at least one rule in addition to the default fallback rule.

A grouping rule consists of three key components:

- If condition: Defines a filter that determines which findings the rule applies to.
- Then action: Specifies that findings should be aggregated into a single ticket if they have matching values in all selected fields.
- Define Ticket Title By: Defines the title format for tickets that are created based on the rule.

To create a grouping rule:

1. In the relevant ruleset, click **New Rule**. The **Create Rule** drawer appears. See image.
2. In the **Create Rule**drawer:
  1. **Name**: Enter a name for the rule.
  2. **If**: Define the rule condition that determines which findings the rule should aggregate into a single ticket.
    1. Select a field on which the condition should be based.
    2. Select an operator (e.g., **Is Not Empty**, **Is Empty**, **Equals**). The available operators vary depending on the field type, indicated to the left of the field name.
    3. Enter the value to which the rule should apply.
    4. (Optional) Use **AND**/**OR**logic to define compound rules.
      - **AND**aggregates findings only if they meet all conditions in the rule.
      - **OR**aggregates findings if they meet any of the conditions in the rule.
  3. **Then**: Select at least one field from the **Group By**drop-down menu according to which the findings that meet your conditions should be aggregated. All findings with the same value are merged into a single ticket. For example, if you group findings by the Asset Type field and there are two findings on Server assets and three findings on Workstation assets, then two tickets are created, one for each asset type. Adding the Asset OS field can lead to the creation of additional tickets, as a ticket is created for each unique combination of Asset Type and Asset OS values.
  4. **Define Ticket Title By**: Select a method to set the ticket title.
    - **Smart Text**: Use a combination of free text and field names as tokens to set the ticket title. For example, you can enter the name of the team based on the business application associated with the ticket. To add fields as tokens, enter the field name within double curly brackets. The field's display name automatically translates to the field's system name (e.g., Application Name → `application.name`).
    - **Expression**: Set a ticket title using an expression to apply custom value transformations and standardize formats. Supported functions, operators, and references, along with examples, are displayed when clicking the Expression text box.
3. Click **Preview**to validate your rule's logic. The preview displays findings that match the rule and their relevant fields according to the fields specified in the rule. This can indicate whether the rule's filters apply to the findings you intend to group into tickets. See image. If **No findings match filter condition** is displayed in the preview, you might need to adjust the rule's configured filters. Alternatively, a previous rule might be applicable to the relevant findings, as grouping is dependent on rule order.
4. Click **Save** to add the rule to the ruleset.

Repeat the process to add as many grouping rules as necessary to the ruleset.

After adding all the necessary rules to the ruleset, save the ruleset to complete the process:

- Click **Save**to save the ruleset. This saves the rules to the ruleset but doesn't reaggregate into tickets based on the ruleset's rules.
  - If the ruleset is active, the new ruleset will take effect either when you click Run or the next time data is processed in the account (e.g., when a data source runs).
  - If the ruleset is inactive, no changes will apply to the grouping of findings in the account until the ruleset is activated and runs.
- In the **Save**drop-down menu, click **Save & Activate**to save the ruleset and immediately apply the rules to the data in your account.

### Order of Rules in a Grouping Ruleset

The rules within a grouping ruleset are executed sequentially by their order of appearance. A finding is aggregated into a ticket according to the first rule that applies to it. If no rule applies to the finding, it's aggregated by the default fallback rule. You can adjust the order of rules by dragging the rules to your desired order. After rearranging the rule order, click Save to apply your changes.

See image.

[Image: create grouping rule drawer]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/configuring-service-level-agreement-settings","lastmod":"2026-08-31T02:42Z","nid":"1534129"} -->
## Configuring Service Level Agreement Settings

- Source: https://help.zscaler.com/uvm/configuring-service-level-agreement-settings
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Settings for UVM > Configuring Service Level Agreement Settings
- Last modified: 2026-08-31T02:42Z
- Summary: How to configure service level agreement (SLA) settings in UVM.

Service level agreement (SLA) settings in Unified Vulnerability Management (UVM) allow you to define and enforce resolution timelines for findings or tickets, helping your organization meet internal policies and compliance requirements. With customizable SLA rules, you can set timelines based on factors such as severity, asset criticality, vulnerability type, and other criteria. Additionally, you can enable dynamic SLA adjustments when key attributes change (e.g., severity or asset ownership), ensuring timelines stay accurate as conditions evolve.

SLA settings rely on severity categories, which are mapped to severity scores on the Severity Settings page. These severity categories feed into your SLA rules, allowing you to set resolution timelines that align with the risk levels of findings or tickets in your environment. To learn more, see [Configuring Severity Scores](https://help.zscaler.com/uvm/configuring-severity-scores) and [Configuring Severity Categories](https://help.zscaler.com/uvm/configuring-severity-categories).

For access to severity settings, your assigned role must include the Read, Create, and Edit permissions under the Vulnerabilities App - Ticket Settings resource. To learn more, see [Creating Custom Roles](https://help.zscaler.com/unified/creating-custom-roles) and [Managing User Roles](https://help.zscaler.com/unified/managing-user-roles). 
See image.

To configure SLA settings:

1. In the Agentic SecOps Platform Admin Portal, click **Vulnerabilities** in the top navigation bar.
2. In the left-side navigation, go to **Settings** > **Severity & SLA**. See image.
3. Click **SLA Settings**. The **SLA Settings** page appears. If SLA is configured in the Data Model, you'll be prompted to unlink and override to configure the settings on the SLA Settings page.
4. On the **SLA Settings** page, configure the setup in the following sections:
  - Configuration
  - Default SLA Rules
  - Custom SLA Rules
5. Save the SLA settings in one of the following ways:
  - Click **Save**. The SLA settings apply the next time the finding or the ticket entity is processed.
  - In the **Save**drop-down menu, click **Save & Run**to save the settings and immediately apply them in your account.

You can reset the SLA settings to the system defaults, if needed. Click **Reset**at the bottom of the **SLA Settings**page to restore all SLA configurations to their original system-defined values.

[Image: Vulnerabilities App Ticket Settings Resource Permissions]

[Image: Vulnerabilities Settings Severity & SLA Page]

To configure the SLA granularity and start date:

1. Select the entity to apply the SLA rules: The subsequent SLA settings adjust based on your selection, including the available configurations and fields (e.g., those used as the SLA countdown trigger).
  - **Findings**: SLAs are applied to individual findings. Tickets SLA is calculated based on the SLA of the findings it contains (e.g., the earliest finding SLA date).
  - **Tickets**: SLAs are applied at the ticket level, and individual findings are not assigned SLAs.
2. **Default SLA start date**: Depending on your selection in the previous step, set a date to define when the SLA countdown begins. Triggers set in individual SLA rules override this global start date for findings or tickets that meet those rule conditions.
  - For **Findings**, select a finding-related date field from the drop-down menu (e.g., **Finding First Seen**).
  - For **Tickets**, choose one of the following:
    - Select a ticket-related date field from the drop-down menu (e.g., **Ticket Last Seen**).
    - Select **Third-Party Issue Created** (i.e., when the ticket is dispatched to an external system). This option triggers the SLA countdown when the ticket is dispatched to an external system.
3. (Optional) Select **Enable Dynamic SLA Updates**to allow SLA deadlines to automatically recalculate when key attributes change (e.g., severity or asset owner). Dynamic SLA updates are not available when **Third-Party Issue Created**is selected as the start date.
4. (Optional) Select **Calculate ticket SLA based on active findings only** to calculate SLA based only on the active findings in the ticket. This helps teams focus remediation timelines on findings that still require action, and avoid SLA dates being driven by findings that are no longer active. If all findings are inactive, the SLA remains populated with its most recent value.

See image.

This section contains a list of fallback rules for each severity category configured in [Severity Settings](https://help.zscaler.com/uvm/configuring-severity-categories). These rules ensure that a default SLA duration is always applied, preventing potential data conflicts or loss.

See image.

While the conditions of the default rules are fixed, you can adjust the SLA start dates and durations to align with your organization's remediation requirements.

To adjust a default SLA rule:

1. In the**Default SLA Rules**section, select the rule you want to adjust. The rule configuration drawer appears.
2. In the rule configuration drawer: See image.
  1. **SLA Start Date**: From the drop-down menu, select the field to define when the SLA countdown begins.
  2. **Set SLA to**<**#**>**day(s)**: Enter the number of days for the SLA duration. The SLA countdown starts when the rule conditions are met and the SLA start date is triggered. For example, if you select **Ticket First Seen**and the ticket is first seen on October 1 with an SLA duration of 10 days, the SLA will be due on October 11. If the SLA duration is set to 0 days, SLA is not applied, and the SLA field for the affected findings or tickets is populated with the value "No SLA". This option is useful for severity categories where an SLA is not required.
  3. Click **Save**to apply changes to the rule.

Default SLA rules act as fallback timelines based on severity, but are overridden by custom rules when their conditions are met.

In the **Custom SLA Rules**section, you can define SLAs for customized use cases. For example, you can create a rule to enforce a strict SLA for critical tickets associated with findings on Crown Jewel assets, or set extended SLA timelines for specific asset types like development servers.

To create custom SLA rules:

1. In the **Custom SLA Rules**section, click **New Rule**. The **New SLA Rule** drawer appears.
2. In the **New SLA Rule**drawer: See image.
  1. **Name**: Enter a name for the rule.
  2. **IF**: Define the rule conditions that determine which findings or tickets the rule should apply to.
    - (Optional) Select the severity checkbox and choose the severity category that the rule should apply to (e.g., **Critical**, **High**). The severity checkbox corresponds to the selection in the **Configuration**section (i.e., **Finding Severity**for **Findings**,or **Ticket Severity**for **Tickets**).
    - Create custom rules:
      1. Select a field that the condition should be based on. Available fields depend on the selection in the **Configuration**section.
      2. Select an operator (e.g., **Equals**, **Contains**). Available operators vary depending on the field type, indicated to the left of the field name.
      3. Enter the value that the rule should apply to. SLA rule conditions are not case sensitive.
      4. (Optional) Use **AND**/**OR**logic to define compound rules.
        - **AND**:The SLA applies only if all specified conditions are met.
        - **OR**: The SLAapplies if any of the specified conditions are met.
  3. **THEN**: Define the SLA actions that apply when conditions are met.
    1. **SLA Start Date**: From the drop-down menu, select the event that triggers the SLA countdown (e.g., **Ticket Created Date**).
    2. **Set SLA to <#> day(s):** Enter the number of days you want to allow for resolution. The SLA countdown starts when the rule conditions are met and the SLA start date is triggered. For example, if you select **Ticket First Seen**and the ticket is first seen on October 1 with an SLA duration of 7 days, the SLA will be due on October 8. If the SLA duration is set to 0 days, no SLA applies, and the SLA field is populated with the value "No SLA" for affected findings or tickets.
  4. Click **Save**to create the rule.
3. (Optional) Adjust the order of SLA rules by dragging and dropping them to the order you want them to apply.

The new rule appears in the Custom SLA Rules list and takes precedence over Default SLA Rules when its conditions are met.

[Image: SLA Settings Configuration Section]

[Image: SLA Settings Default SLA Rules Section]

[Image: SLA Settings Critical Default Rule Drawer]

[Image: SLA Settings Custom Rule Crown Jewel Assets Example]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/configuring-severity-categories","lastmod":"2026-08-09T05:59Z","nid":"1534128"} -->
## Configuring Severity Categories

- Source: https://help.zscaler.com/uvm/configuring-severity-categories
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Settings for UVM > Configuring Severity Categories
- Last modified: 2026-08-09T05:59Z
- Summary: How to assign severity score to severity categories for findings in the Zscaler SecOps UVM application.

Severity levels are categorical values assigned to findings based on their severity score. In Zscaler Unified Vulnerability Management (UVM), you can customize severity categories by mapping severity score ranges to the categories. The configured severity categories can then be used in dashboards (e.g., [Remediation History dashboard](https://help.zscaler.com/uvm/viewing-remediation-history-dashboard), [Risk dashboard](https://help.zscaler.com/uvm/viewing-risk-dashboard), and [custom dashboards](https://help.zscaler.com/uvm/configuring-custom-dashboards)), [prioritization workflows](https://help.zscaler.com/uvm/updating-ticket-workflows), and [setting up service level agreement (SLA) settings](https://help.zscaler.com/uvm/configuring-service-level-agreement-settings). Proper severity settings ensure that remediation teams can efficiently focus on high-risk vulnerabilities while aligning their processes with organizational or compliance requirements.

The scores mapped to severity categories are configured on the Score Settings page. These numerical values are derived from external sources and organizational risk factors. Each finding is assigned a score, which determines its corresponding severity category based on the configuration in Severity Settings. To learn more, see [Understanding Severity Score](https://help.zscaler.com/uvm/understanding-severity-scores) and [Configuring Severity Scores](https://help.zscaler.com/uvm/configuring-severity-scores).

For access to severity settings, your assigned role must include the Read, Create, and Edit permissions under the Vulnerabilities App - Ticket Settings resource. To learn more, see [Creating Custom Roles](https://help.zscaler.com/uvm/creating-custom-roles) and [Managing User Roles](https://help.zscaler.com/uvm/managing-user-roles).
See image.

To configure severity categories:

1. In the **Vulnerabilities**app, go to **Settings**> **Severity & SLA**. See image.
2. Click **Severity Settings**. The **Severity Settings**page appears. If severity is configured in the Data Model, you'll be prompted to unlink and override to configure severity settings on the Severity Settings page.
3. For each severity category (i.e., **Critical**, **High**, **Medium**, **Low**, **Info**): See image.
  1. **Score starts at**: Input the minimum score where the severity category starts. The minimum score is included in the category.
  2. **Score is less than**: Define the maximum score as an optional cutoff. The maximum score is excluded from the category. Every score must be included in a severity category to ensure complete coverage. The settings cannot be saved if there are gaps between ranges that are not assigned to a category. Additionally, severity ranges must be unique (non-overlapping) and ordered in ascending numerical value.
4. Use the **Severity Range Preview**slider to review your score mapping visually and ensure the entire score range (e.g., 0 to 10) is fully accounted for.
5. Save the settings in one of the following ways: See image.
  - Click **Save**. The severity settings apply the next time the finding or the ticket entity is processed.
  - In the **Save**drop-down menu, click **Save & Run** to save the settings and immediately apply them in your account.

While severity categories are assigned to findings, they also impact related entities. For example, a ticket's severity is derived from the severity categories of the findings it contains (e.g., if a ticket includes a Critical finding, it's also categorized as Critical).

You can use these severity categories in setting up SLA rules to correlate remediation expectations with the defined severity levels. To learn more, see [Configuring Service Level Agreement Settings](https://help.zscaler.com/uvm/configuring-service-level-agreement-settings).

[Image: Vulnerabilities App Ticket Settings Resource Permissions]

[Image: Vulnerabilities Settings Severity & SLA Page]

[Image: Mapping Score Ranges to Severity Categories]

[Image: Severity Settings Save Drop-down Menu]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/configuring-severity-scores","lastmod":"2026-08-09T05:59Z","nid":"1527921"} -->
## Configuring Severity Scores

- Source: https://help.zscaler.com/uvm/configuring-severity-scores
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Settings for UVM > Configuring Severity Scores
- Last modified: 2026-08-09T05:59Z
- Summary: How to configure severity score settings for UVM findings.

Severity scores are numerical values assigned to security findings that are used to evaluate their associated risk. These scores help security teams effectively allocate resources and make informed decisions, ensuring accurate risk prioritization, streamlined remediation, and immediate attention to critical vulnerabilities.

Within Zscaler's Unified Vulnerability Management (UVM) app, you can customize how severity scores are calculated for findings. This customization uses external scores and configurable risk and mitigating factors, which provide additional context (e.g., information about the asset associated with the finding). To learn more about severity scores, see [Understanding Severity Scores](https://help.zscaler.com/uvm/understanding-severity-score).

Severity scores can also be mapped to severity categories, which can in turn be used in SLA Settings to classify and prioritize findings and tickets based on risk. To learn more, see [Configuring Severity Categories](https://help.zscaler.com/uvm/configuring-severity-categories)and[Configuring Service Level Agreement Settings](https://help.zscaler.com/uvm/configuring-service-level-agreement-settings).

Admins can configure UVM score settings. If you do not have admin access but require access to score settings, contact your Zscaler Account team or Zscaler Support.

## Configuring the Severity Score

Setting up severity scores involves defining and customizing the base score and risk and mitigating factors to accurately assess the risk level of findings.

Zscaler recommends keeping a balance of 60% for the base score and 40% for the mitigating score.

### Setting the Base Score

The base score is an initial value typically calculated from the external scores of a finding. It serves as the primary reference point for the overall severity calculation and carries the most weight in determining the final score. You can select the metrics to include in the base score and configure their weights.

The base score is most commonly configured to include a combination of the finding's CVSS and EPSS scores, which are typically a decimal value between zero and one. To standardize these scores, they are converted to a value on a scale from 1 to 10 by multiplying the decimal value by 10.

To set the base score:

1. In the **Vulnerabilities**app, go to **Settings**> **Score**. If score settings is configured in the Data Model, you'll be prompted to Unlink & Override to configure score settings on the Score page.
2. In the **Base Score** section:
  1. Select the relevant fields to be used for the base score. The default factors are **CVSS**, **EPSS**, and **Original Severity Score** received from a scanner.
  2. Assign a percentage to each base score factor to define its contribution to the total score.

To add a factor to the base score:

1. Click **Add Factor**. The**Add New Factor**drawer appears.
2. In the **Add New Factor**drawer:
  1. **Factor Name**: Enter a name for the factor.
  2. **Field**: Select a field from the drop-down menu. Available fields are related to assets, vulnerabilities, or findings. Zscaler recommends using fields with numerical values.
  3. **Share of total score**: Set the percentage of this new factor's weight from the total score.
3. Click **Apply**.

If all base score factors are null, the severity score is also null. The weighted base score is calculated as the sum of each base factor multiplied by its dynamically adjusted weight, producing a standardized score on a 0 to 10 scale. This weighted base score serves as the anchor score, to which risk and mitigating factors add or subtract points subject to capping constraints.

### Setting the Risk and Mitigating Factors

Risk and mitigating factors provide additional organizational context that can adjust a finding's score based on their assigned weights. Configuring risk and mitigating factors involves:

1. Identifying the key risk and mitigating factors relevant to your organization. You can add as many risk or mitigating factors as needed.
  - Risk Factors: These increase the severity score by accounting for additional vulnerability context. For example, if an asset contains Personally Identifiable Information (PII), the likelihood of it being targeted is higher, raising its severity.
  - Mitigating Factors: These decrease the severity score by accounting for protective measures in place. For example, an asset with a firewall is less exposed to threats, reducing its severity score.
2. Assigning a weight to each factor based on its significance to your organization. Factor weights can be adjusted to reflect the specific context and priorities of your environment. For example, if PII exposure is critical to your risk model, you can assign a higher weight to that risk factor.

To add risk and mitigating factors to the score:

1. In the **Risk & Mitigating Factors** section, click **Add Factor**. The**Add New Factor**drawer appears.
2. In the **Add New Factor**drawer:
  1. **Factor Type**: Select **Risk Factors** or **Mitigating Factors**.
  2. **Factor Name**: Enter a name for the factor.
  3. **Field**: Select a field from the drop-down menu. Available fields are related to assets, vulnerabilities, or findings. Zscaler recommends using fields with numerical values.
  4. **When**<Field Name>**Equals**: Configure the numerical value of each factor depending on the factor field type.
    - For Boolean fields, enter the percentage weights for **True**, **False**, and **Else**.
    - For string fields, enter the expected field values and enter a percentage weight for each.
  5. Click **Apply**.

The weight assigned to risk and mitigating factors is capped based on the percentage remaining after the base score's weight is set. For example, if the base score is assigned 60% of the total score, the combined weight of all risk and mitigating factors is capped at the remaining 40%. In the following image, the 170% represents the total contribution of risk and mitigating factors before capping, while the 40% reflects their adjusted share within the total score. This ensures the combined weight of the base score and the factors always adds up to 100%.

See image.

#### Using the Original Severity Score as Fallback

The Original Severity Score is a base score factor derived from external vendors, with each vendor employing its own unique method of calculation. These vendor-specific methods are not detailed or incorporated into the UVM score calculation.

- If the Original Severity Score is included in the base score as a factor and assigned a weight of 0%, it receives the full weight as a fallback when all other base score factors are null.
- If the Original Severity Score is not included in the base score and all other factors are null, no weights are reassigned to it.

#### Factor Field Type

Factors can be configured with either Boolean fields or string fields. The factor's field type dictates how a factor is configured and how it contributes to the overall risk calculation.

- Boolean Factors
- String Factors

Boolean factors represent entity attributes that are either true or false (e.g., Asset Has PII, Is Crown Jewel).

- Boolean risk factors increase the finding's score if true and reduce or leave the score unchanged otherwise (if false or null).
- Boolean mitigating factors reduce the finding's score if true and increase or leave the score unchanged otherwise (if false or null).

String factors represent entity attributes that can have a gradual effect (e.g., the User Prone to Phishing field with the values Low, Medium, High, Severe). For string factors, you can set the effect that each value has on the score (e.g., Low - don't change, Medium - increase by 5%, High - increase by 10%, Severe - increase by 20%).

When a string factor's returned value meets the Else condition, the weight of the factor is proportionally redistributed among the remaining factors. If no other factors are present, the weight of the factor is proportionally distributed to the base factors.

## Using the Score Simulator

You can use the score simulator to validate severity scores by modeling the impact of different factors on the scoring system.

See image.

To use the score simulator:

1. In the **Vulnerabilities**app, go to **Settings**> **Score**.
2. In the **Score Simulator** section on the left:
  1. **Base Score Factors**: Enter a numerical value for all factors.
  2. **Risk Factors**: Select a value for each drop-down menu (e.g., **True**, **False**, **Else**). If no value is selected, the factor is counted according to the Else condition.
3. Click **Calculate Score**.

[Image: risk and mitigating factors 170 to 40]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/configuring-ticket-workflows","lastmod":"2026-08-31T02:49Z","nid":"1534318"} -->
## Configuring Ticket Workflows

- Source: https://help.zscaler.com/uvm/configuring-ticket-workflows
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Settings for UVM > Configuring Ticket Workflows
- Last modified: 2026-08-31T02:49Z
- Summary: How to configure ticket workflows to automate ticket status transitions, lock ticket scopes, and dispatch tickets to external work management systems.

Ticket workflows in Unified Vulnerability Management (UVM) allow you to automate and standardize the ticket lifecycle according to your organization's operational requirements. By defining rule sets for status transitions, locking ticket scopes, and dispatching tickets to external systems, you can ensure that ticket states remain synchronized with the real-time status of underlying findings and third-party work management tools. These workflows reduce manual administrative effort and maintain data integrity throughout the remediation process.

You can create and manage the list of available ticket statuses on the Ticket Statuses page. To learn more, see [Managing Ticket Statuses in UVM](https://help.zscaler.com/uvm/managing-ticket-status).

On initial setup of your Agentic Security Operations Platform (SecOps Platform) account, the Ticket Workflows page displays default system logic. You can customize these rules to align with your organization's remediation policies across three primary categories:

- **Ticket Status Management**: Automate transitions based on finding activity, such as auto-closing tickets when findings are no longer detected or reopening them if they resurface.
- **Lock Ticket Scope Triggers**: Define conditions to automatically lock a ticket's scope, preventing automated system logic from adding or removing findings after a ticket has been manually modified.
- **Auto-Dispatch to External Systems**: Synchronize workflows by automatically creating work items or alerts in third-party systems (e.g., Jira or ServiceNow) when specific criteria are met.

To learn more, see [About Tickets](https://help.zscaler.com/uvm/about-tickets) and [Viewing & Managing Tickets in UVM](https://help.zscaler.com/uvm/viewing-managing-tickets-uvm).

## Configuring Ticket Workflow Rule Sets

For access to ticket workflows, your assigned role must include the **Read**, **Create**, **Edit**, and **Delete**permissions under the **Vulnerabilities App**- **Ticket Settings**resource. To learn more, see [Creating Custom Roles](https://help.zscaler.com/unified/creating-custom-roles) and [Managing User Roles](https://help.zscaler.com/unified/managing-user-roles).

To configure ticket workflow rule sets:

1. In the Agentic SecOps Platform Admin Portal, go to **Vulnerabilities** > **Settings**> **Ticket Lifecycle**. The **Ticket Lifecycle** page appears. See image.
2. Click **Ticket Workflows**. The **Ticket Workflows**page appears, displaying one of the following states: See image.
  - If no custom rules have been defined, the page displays the default system workflow logic.
  - If workflows are currently managed through [data unification](https://help.zscaler.com/unified/what-data-unification), click **Unlink & Override**to enable local rule configuration.
  - If rules have already been configured and saved, your existing workflow settings and rules are displayed.
3. On the **Ticket Workflows**page, you can configure rules for the following workflow categories: For each of the**Ticket Status Management**and **Lock Ticket Scope Triggers**categories, rules are processed sequentially. When a ticket meets the criteria for multiple rules within the same category, the system applies only the first matching rule based on the list order. For the **Auto-Dispatch to External Systems**category, the system evaluates all rules. Every rule that matches the ticket's criteria is triggered, allowing a single ticket to trigger dispatches to multiple destinations if it meets the conditions for more than one rule.
  - Ticket Status Management
  - Lock Ticket Scope Triggers
  - Auto-Dispatch to External Systems
4. Click **Done.**

You can view the activity log for all these actions on the Activity tab of a ticket. To learn more, see [Viewing & Managing Tickets in UVM](https://help.zscaler.com/uvm/viewing-managing-tickets-uvm#ticket-drawer-activity-tab).

[Image: Ticket Lifecycle page]

[Image: Ticket Workflows with Workflow Category, Condition, and Action]

Automate ticket status transitions based on the lifecycle of the underlying findings or external workflow triggers. You can configure rules to auto-close tickets when findings are no longer detected, open a new ticket or reopen an existing ticket if findings resurface, update the ticket's status during a third-party handoff, or define custom logic for status updates based on your specific organizational needs.

Automated ticket status workflows take precedence over manual status updates to ensure tickets remain aligned with your organization's remediation policies. If a ticket meets the criteria for an automated transition (e.g., an auto-closure triggered by an inactive finding), the system updates the status to reflect the workflow-defined value, even if the status was previously modified by a user.

To configure automated rules for tickets:

1. Click **Ticket Status Management**. The **Ticket Status Management**drawer opens. See image. If the **Ticket Status Management**setting is configured through [data unification](https://help.zscaler.com/unified/what-data-unification), you'll be prompted to unlink and override to configure ticket workflows on the Ticket Workflows page. If no rules have been configured yet, click **Create New Rule**.
2. In the **Ticket Status Management** drawer, enter the following details: See image. You can't use the same ticket status as the input condition for both a **Resurface Finding - Create New Ticket**rule and any rule that performs a status transition (i.e., **Automatic Ticket Closure**, **Resurface Finding - Reopen Ticket**, or **Custom Status Transition**). This restriction ensures deterministic behavior, guaranteeing that a single trigger event results in one unambiguous outcome (e.g., when a finding resurfaces, the system either creates a new ticket or changes the status of the original one, but not both).
  - **NAME**: Enter a name for the rule.
  - **ACTIVE**: Enable to activate the rule. Keeping a rule inactive is useful when you want to save the rule without applying its logic during initial setup or while testing your workflow configuration.
  - **CATEGORY**: Select one of the following options:
    - Automatic Ticket Closure
    - Resurface Finding - Create New Ticket
    - Resurface Finding - Reopen Ticket
    - Custom Status Transition
3. (Optional) Click **New Rule** to add a new rule.
4. (Optional) Click**Ticket Default Status** and select a status from the drop-down menu. New tickets that don't meet any of the configured rules default to this status. Only statuses from non-closed and non-remediated buckets are available for selection.
5. Save the rule set in one of the following ways: See image. If the save options are disabled, ensure you have completed the required configuration, including entering a name for every rule.
  - Click **Save** for rules take effect when new data is ingested into your account.
  - Click **Save & Run** to save the rule set and immediately apply the rules on the tickets.

Configure rules to define the conditions that automatically close a ticket to help reduce manual effort and ensure your remediation statuses remain accurate. For example, you can create a rule to close a ticket when its associated findings are no longer detected by your scanners for a specified number of days.

Set the criteria:

- **IF**:
  - **Ticket status is not**: Select the ticket statuses for which this rule should be applied. Available statuses are those configured in the Remediated or Closed buckets under [Ticket Statuses settings](https://help.zscaler.com/uvm/managing-ticket-status). This ensures the rule applies only to active tickets, so the automation does not attempt to process or close tickets that have already reached the specified closed statuses.
  - **All findings are undetected for**: (Optional) Select the checkbox and enter the number of days that findings must remain undetected (not seen in a recent scan) before the ticket closes. If set to 0, the ticket is closed immediately when all findings are undetected. Findings are marked as Undetected based on the finding aging logic configured in the [Remediation Detection settings](https://help.zscaler.com/unified/creating-data-sources#remediation-detection-settings) of a source and, if enabled, in the [Asset Aging](https://help.zscaler.com/unified/aging-assets) settings. Make sure the specified number of days aligns with the expected aging cycles.
  - (Optional) You can use the AND/OR operators to include additional criteria and create custom rules (e.g., specific ticket severities or assignment groups).
- **THEN**: From the **Update ticket status to** drop-down menu, select the status that tickets that meet the IF conditions should move to (e.g., **Auto Closed**).

See image.

Configure rules to define when a resurfaced finding in a closed ticket should trigger creation of a new ticket. If your scanners detect the finding again (i.e., it transitions from Undetected to Active) and it remains active for the specified number of days, the system creates a new ticket that includes the resurfaced finding(s) so the recurrence can be tracked separately. This starts a new remediation cycle ensuring historical and MTTX measurements are tracked separately. If an [aged asset](https://help.zscaler.com/unified/aging-assets) resurfaces, its associated findings also resurface.

This rule is automated and can create a new ticket even if the original ticket has an exception request. Exception requests only restrict manual split and merge actions. To learn more, see [Requesting Exceptions](https://help.zscaler.com/uvm/requesting-exceptions).

Set the criteria:

- **IF**:
  - **Ticket status is**: Select the ticket statuses for which this rule should be applied. Available statuses are those configured in the **Closed**bucket under [Ticket Statuses](https://help.zscaler.com/uvm/managing-ticket-status) settings. This ensures the rule applies only to closed tickets, so resurfaced findings trigger new ticket creation only if the original ticket has been closed.
  - **At least one finding is active for**: Enter the minimum number of days that a resurfaced finding must remain active before the rule is triggered. The rule is triggered even if one finding is active for the specified period.
  - **A third-party work management item is attached**: (Optional) Select the checkbox to apply the rule only to tickets linked to a third-party tool (e.g., a [Jira](https://help.zscaler.com/uvm/configuring-jira-outegration) issue or a [ServiceNow](https://help.zscaler.com/uvm/configuring-servicenow-outegration) ticket).
  - (Optional) You can use the AND/OR operators to include additional criteria and create custom rules.
- **THEN**: The SecOps Platform is set to open a new ticket with the resurfaced finding by default. This ensures the resurfaced findings are isolated for tracking and assignment.

See image.

Configure rules to define when a resurfaced finding in a closed ticket should trigger reopening the existing ticket. If your scanners detect the finding again (i.e., it transitions from Undetected to Active) and it remains active for the specified number of days, the system reopens the ticket (i.e., moves it to the selected status) so remediation can be tracked in the same ticket. If an [aged asset](https://help.zscaler.com/unified/aging-assets) resurfaces, its associated findings also resurface.

Set the criteria:

- **IF**:
  - **Ticket status is**: Select the ticket statuses for which this rule should be applied. Available statuses are those configured in the **Closed**bucket under [Ticket Statuses](https://help.zscaler.com/uvm/managing-ticket-status) settings. This ensures the rule applies only to closed tickets, so resurfaced findings trigger reopening the ticket only if it's currently closed.
  - **At least one finding is active for**: Enter the minimum number of days that a resurfaced finding must remain active before the rule is triggered. The rule is triggered even if one finding is active for the specified period.
  - **A third-party work management item is attached**: (Optional) Select the checkbox to apply the rule only to tickets linked to a third-party tool (e.g., a [Jira](https://help.zscaler.com/uvm/configuring-jira-outegration) issue or a [ServiceNow](https://help.zscaler.com/uvm/configuring-servicenow-outegration) ticket).
  - (Optional) You can use the AND/OR operators to include additional criteria and create custom rules.
- **THEN**: From the **Move ticket to status** drop-down menu, select the status that the ticket should move to when reopened. The SecOps Platform reopens the ticket with the resurfaced finding, ensuring the resurfaced findings are tracked on their original ticket with the original assignment.

See image.

Configure rules to define when a ticket automatically transitions from one status to a different status based on custom conditions. For example, you can create a rule to move a ticket to the In Progress status when the ticket is assigned or when a third-party item is dispatched.

Set the criteria:

- **IF**:
  - **Ticket status is**: Select the ticket status for which this rule should be applied. Available statuses to select from are those configured in [Ticket Statuses](https://help.zscaler.com/uvm/managing-ticket-status) settings.
  - **A third-party work management item is attached**: (Optional) Select the checkbox to apply the rule only to tickets linked to a third-party tool (e.g., a [Jira](https://help.zscaler.com/uvm/configuring-jira-outegration) issue or a [ServiceNow](https://help.zscaler.com/uvm/configuring-servicenow-outegration) ticket).
  - (Optional) You can use the AND/OR operators to include additional criteria and create custom rules.
- **THEN**: From the **Move ticket to status** drop-down menu, select the status that tickets that meet the IF conditions should move to.

See image.

Configure rules to define when to automatically lock a ticket's scope, which prevents the system from adding or removing findings when specific conditions are met. For example, after a user merges two tickets into a single ticket, the ticket's scope is locked by default to preserve the combined set of findings. This ensures that the findings in the merged ticket are not modified by subsequent automated system scans or grouping logic.

To configure automated rules to lock a ticket:

1. Click **Lock Ticket Scope Triggers**. The **Lock Ticket Scope Triggers**drawer opens. If the **Lock Ticket Scope Triggers**setting is configured through [data unification](https://help.zscaler.com/unified/what-data-unification), you'll be prompted to unlink and override to configure ticket workflows on the Ticket Workflows page. If no rules have been configured yet, click **Create New Rule**.
2. In the**Lock Ticket Scope Triggers** drawer, enter the following details: See image.
  - **NAME**: Enter a name for the rule.
  - **ACTIVE**: Enable to activate the rule. Keeping a rule inactive is useful when you want to save the rule without applying its logic during initial setup or while testing your workflow configuration.
  - Set the criteria:
    - **IF**:
      - **Ticket is manually split or merged**: This checkbox is selected by default and cannot be changed. This ensures that when a user [splits or merges tickets](https://help.zscaler.com/uvm/managing-manual-ticket-grouping), the SecOps Platform locks the scope of the resulting tickets so subsequent automated [grouping](https://help.zscaler.com/uvm/configuring-grouping-rules) or [data unification](https://help.zscaler.com/unified/what-data-unification) logic doesn't adjust the findings in the ticket.
      - **Ticket status is**: Select the ticket statuses for which this rule should be applied. Available statuses to select from are those configured in [Ticket Statuses](https://help.zscaler.com/uvm/managing-ticket-status) settings.
      - **A third-party work management item is attached**: (Optional) Select the checkbox to apply the rule only to tickets linked to a third-party tool (e.g., a [Jira](https://help.zscaler.com/uvm/configuring-jira-outegration) issue or a [ServiceNow](https://help.zscaler.com/uvm/configuring-servicenow-outegration) ticket).
      - (Optional) You can use the AND/OR operators to include additional criteria and create custom rules.
    - **THEN**: The ticket is locked. This setting is displayed by default and cannot be changed.
3. (Optional) Click **New Rule** to add a new rule.
4. Save the rule set in one of the following ways: See image. If the save options are disabled, ensure you have completed the required configuration, including entering a name for every rule.
  - Click **Save** for rules to take effect when new data is ingested into your account.
  - Click **Save & Run** to save the rule set and immediately apply the rules on the tickets.

Configure rules to automatically dispatch tickets to external work management systems or trigger alerts when specific conditions are met. This allows you to synchronize remediation workflows with third-party tools and ensure that relevant teams are notified immediately when a ticket matches the configured criteria.

To configure automated rules for creating third-party work management items and alerts:

1. Click **Auto-Dispatch to External Systems**. The **Auto-Dispatch to External Systems**drawer opens.
2. In the **Auto-Dispatch to External Systems** drawer, enter the following details: See image.
  - **NAME**: Enter a name for the rule.
  - **ACTIVE**: Enable to activate the rule. Keeping a rule inactive is useful when you want to save the rule without applying its logic during initial setup or while testing your workflow configuration.
  - Set the criteria:
    - **IF**:
      - **Ticket status is**: Select the ticket statuses for which this rule should be applied. Available statuses to select from are those configured in [Ticket Statuses](https://help.zscaler.com/uvm/managing-ticket-status) settings.
      - **Ticket severity is**: (Optional) Select this checkbox to add the severity levels that trigger this rule. Only tickets with the selected severities are dispatched.
      - **Ticket assignee is**: (Optional) Select this checkbox and enter the assignees that the ticket must be assigned to for this rule to apply, so only tickets owned by specific users or teams are dispatched to external systems.
      - (Optional) You can use the AND/OR operators to include additional criteria and create custom rules.
    - **THEN**:
      - **Create a third-party item on**: Select the outegration for the system you want to trigger. The drop-down menu lists the outegrations already configured in your account.
      - **Create New Outegration**: If no outegration is configured for the destination you want to dispatch to, click to open the **Connect a New Outegration**page and [create one](https://help.zscaler.com/unified/creating-outegrations). After you create an outegration, it appears in the **Create a third-party item on**drop-down menu.
3. (Optional) Click **New Rule** to add a new rule.
4. Save the rule set in one of the following ways: See image. If the save options are disabled, ensure you have completed the required configuration, including entering a name for every rule and configuring the THEN conditions.
  - Click **Save** for rules take effect when new data is ingested into your account.
  - Click **Save & Run** to save the rule set and immediately apply the rules on the tickets.

[Image: Ticket Status Management drawer]

[Image: Ticket Status Management Automatic Ticket Closure]

[Image: Ticket Status Management Category drop-down menu]

[Image: Save options]

[Image: Ticket Status Management Resurface Findings - Create New Ticket category]

[Image: Ticket Status Management Resurface Findings - Reopen Ticket category]

[Image: Ticket Status Management Custom Status Transition]

[Image: Lock Ticket Scope Triggers drawer]

[Image: Save options]

[Image: Auto-Dispatch to External Systems drawer]

[Image: Save options]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/exporting-reports-discovery-profiles","lastmod":"2026-05-17T07:06Z","nid":"1538692"} -->
## Exporting Reports for Discovery Profiles

- Source: https://help.zscaler.com/uvm/exporting-reports-discovery-profiles
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > External Attack Surface Management for UVM > Exporting Reports for Discovery Profiles
- Last modified: 2026-05-17T07:06Z
- Summary: How to generate and export reports for EASM asset discovery profiles, which present key aggregated data and insights into the organization's external security posture.

You can generate and export reports for the [discovery profiles](https://help.zscaler.com/uvm/configuring-discovery-settings) configured for Zscaler's External Attack Surface Management (EASM) that aggregate key analytic data and security insights into an organization's exposure to cyber risk. The reports are generated in PPTX format, translating real-time technical security data from automated discovery findings into actionable strategic insights for diverse stakeholders.

These reports consolidate critical asset findings along with their mitigation strategies, which help organizations assess the resulting business and financial impact and focus on high-impact risk remediation. The report data varies across discovery profiles depending on the asset and risk information identified. Some key metrics included are known vulnerabilities, exposed servers and public cloud instances, outdated SSL/TLS, domain expiration, and registered lookalike domains highlighting phishing domains for virtual takedown.

These reports can be used in executive- and board-level communication to report on the organization's external posture across dimensions—such as vulnerabilities, exposures, and compliance—aiding in key business decision-making and strategic management and governance. They can also be used in mergers and acquisitions to summarize the inherited risks of a target company, providing visibility into vulnerabilities and misconfigurations without requiring invasive internal scans. These reports also serve auditing purposes to demonstrate continuous monitoring and adherence to regulatory frameworks.

To export reports, your assigned role must include Read permission under the EASM Configuration resource. To learn more, see [Creating Custom Roles](https://help.zscaler.com/uvm/creating-managing-role-permissions) and [Assigning Roles to Users](https://help.zscaler.com/uvm/assigning-roles-users).

To export a report:

1. In the Zscaler Security Operations (SecOps) platform, go to **Configure**> **EASM Settings**.
2. Locate the required discovery profile, and click the **Export Report**icon. See image. You can also click the **Edit** icon for the discovery profile, then click **Export Report** in the top-right corner of the Edit [Discovery Profile] window. See image. The report is generated and downloaded to your system as a PPTX file.

[Image: Exporting report for discovery profile from the EASM Settings page]

[Image: Exporting report for EASM discovery profile]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/managing-discovery-profiles","lastmod":"2026-05-22T07:06Z","nid":"1538688"} -->
## Managing Discovery Profiles

- Source: https://help.zscaler.com/uvm/managing-discovery-profiles
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > External Attack Surface Management for UVM > Managing Discovery Profiles
- Last modified: 2026-05-22T07:06Z
- Summary: How to edit and delete discovery profiles created for Zscaler's External Attack Surface Management (EASM) capabilities.

You can manage the [discovery profiles](https://help.zscaler.com/uvm/configuring-discovery-settings) configured for Zscaler's External Attack Surface Management (EASM) capabilities, including editing and deleting them. When you add or remove seeds in a discovery profile, a new discovery scan is triggered to update the asset inventory based on the modified profile.

To manage EASM Discovery Settings, your assigned role must include Read, Edit, and Delete permissions for the EASM Configuration resource. To learn more, see [Creating Custom Roles](https://help.zscaler.com/uvm/creating-managing-role-permissions) and [Assigning Roles to Users](https://help.zscaler.com/uvm/assigning-roles-users).

## Editing a Discovery Profile

To edit a discovery profile:

1. In the Zscaler Security Operations (SecOps) platform, go to **Configure**> **EASM Settings**. You can also access this page from **Assets** > **Settings** in AEM, or **Vulnerabilities** > **Settings** in UVM.
2. Locate the required discovery profile, and click the **Edit**icon. You can also click the discovery profile entry in the table to edit details. The **Edit [Discovery Profile]** window appears.
3. In the **Edit [Discovery Profile]** window, you can edit the discovery profile name and make changes to the seed configuration by adding or removing seeds. You cannot edit seeds that are already present in the discovery profile. You can remove them and add new seeds to make changes. To learn more, see [Configuring Discovery Settings](https://help.zscaler.com/uvm/configuring-discovery-settings). See image.
4. Click **Save**.

## Deleting a Discovery Profile

Deleting a discovery profile removes all references to the scan data, including discovered assets and associated risk findings, and can no longer be accessed on the platform.

To delete a discovery profile:

1. Go to **Configure**> **EASM Settings**. You can also access this page from **Assets** > **Settings** in AEM, or **Vulnerabilities** > **Settings** in UVM.
2. Locate the required discovery profile, and click the **Delete**icon.
3. In the confirmation window that appears, click **Continue**.

To delete multiple discovery profiles:

1. Go to **Configure**> **EASM Settings**.
2. Select the discovery profiles you want to delete, and click the **Delete** icon displayed in the top-left of the page.
3. In the confirmation window that appears, click **Continue**.

[Image: Editing EASM discovery profile]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/managing-grouping-rules","lastmod":"2025-09-07T03:05Z","nid":"1530814"} -->
## Managing Grouping Rules

- Source: https://help.zscaler.com/uvm/managing-grouping-rules
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Settings for UVM > Managing Grouping Rules
- Last modified: 2025-09-07T03:05Z
- Summary: How to manage UVM grouping rulesets and rules.

After [creating grouping rules](https://help.zscaler.com/uvm/configuring-grouping-rules), you can manage the rulesets and the rules they contain to refine how findings are grouped into tickets. To apply changes to the grouping in your account, activate the updated ruleset.

Only one grouping ruleset can be active at any given time.

## Managing Grouping Rulesets

When managing grouping rulesets, you can perform the following actions:

- Activate a Grouping Ruleset
- Clone a Grouping Ruleset
- Edit a Grouping Ruleset
- Delete a Grouping Ruleset

To manage and organize your rules effectively, you can create multiple grouping rulesets. This flexibility allows you to develop new rulesets without altering your existing ones, ensuring your current setup remains intact. However, keep in mind that only one ruleset can be active at a time. The active ruleset is clearly identified to help you track which configuration is currently in use.

See image.

To activate an inactive ruleset:

1. Go to **Vulnerabilities** > **Settings** > **Grouping Rules**.
2. Click the **Column Menu**icon on the ruleset tile.
3. Click **Set as active**. See image. The **Activate Rule Set**window appears.
4. In the **Activate Rule Set** window, enter the text displayed above the text box into the text box, then click **Continue**. After manually activating a ruleset, the previously active ruleset becomes inactive.

To immediately apply changes to the grouping in your account, run the newly activated ruleset to reaggregate findings into tickets. To run the ruleset, click **Run**on the ruleset tile. This reprocesses all data in the account, and applies the new grouping logic to your findings.

See image.

You can clone an existing ruleset to create a new ruleset based on the structure of an existing one. This saves time and allows you to modify the cloned ruleset to fit your specific needs.

To clone a rule set:

1. Go to **Vulnerabilities** > **Settings** > **Grouping Rules**.
2. Click the **Column Menu**icon on the ruleset tile.
3. Click **Clone**. See image. A copy of the ruleset is created with the same name as the original, preceded by the word clone.
4. Click the cloned ruleset to edit it.
5. Enter a name for the ruleset and update the rules as needed.
6. Save the ruleset in one of the following ways:
  1. Click **Save**to save the ruleset. This saves the rules to the ruleset but doesn't reaggregate into tickets based on the ruleset's rules. If the ruleset is left inactive, no changes will apply to the grouping of findings in the account until the ruleset is activated and runs.
  2. In the **Save**drop-down menu, click **Save & Activate**to save and set the ruleset as active. To apply changes immediately, run the activated ruleset to reaggregate findings into tickets; otherwise, changes will take effect during the next data ingestion.

You can edit a ruleset to update its name or adjust its logic as needed.

To edit a ruleset:

1. Go to **Vulnerabilities** > **Settings** > **Grouping Rules**.
2. Click the **Edit** icon on the ruleset. See image.
3. Make the necessary changes.
4. Save your changes.
  - For the active ruleset: Click **Save**to apply the changes during the next data ingestion, or select **Save & Run**from the drop-down menu to immediately apply the changes to the grouping in your account.
  - For inactive rulesets: Click **Save**to update the ruleset, or select **Save & Activate**from the drop-down menu to enable the ruleset and apply its grouping logic in your account. To apply changes immediately, make sure the ruleset is active and then run it.

If a ruleset is no longer needed, you can delete it to remove unnecessary configurations from your account. Deleting the active ruleset can impact data processing, so ensure another ruleset is activated before proceeding.

To delete a rule set:

1. Go to **Vulnerabilities** > **Settings** > **Grouping Rules**.
2. Click the **Column Menu**icon on the ruleset tile.
3. Click **Delete rule set**. See image. The **Confirm Deletion**dialog window appears.
4. In the **Confirm Deletion**dialog window:
  - For the active ruleset, enter the text displayed above the text box into the text box, then click **Delete**.
  - For inactive rulesets, click **Delete**.

## Managing Grouping Rules

Manage grouping rules to control how findings are grouped into tickets within a ruleset. You can clone or edit rules to adjust their logic, or delete rules you no longer need. Each ruleset must include at least one rule in addition to the default fallback rule, which provides a standard grouping method for unmatched findings and cannot be removed.

When managing grouping rules, you can perform the following actions:

- Clone Grouping Rules
- Edit Grouping Rules
- Delete Grouping Rules

Cloning a rule is useful when you need to create multiple rules with similar logic or structure. Instead of building each rule from scratch, you can copy an existing rule and modify only the parts that differ, such as field values, conditions, or grouping criteria.

To clone a grouping rule:

1. Go to **Vulnerabilities** > **Settings** > **Grouping Rules**.
2. Select the ruleset that you want to modify.
3. Hover over the rule you want to clone, and click the **Clone**icon ([Image: clone icon]). A copy of the rule is created with the same name as the original, followed by the word clone.
4. Click the cloned rule to edit it.
5. Enter a name for the rule and update the rule's logic as needed.
6. (Optional) Click **Preview**to verify your rule's logic.
7. Click **Save.**

To update an existing rule's grouping logic, you can edit the rule directly rather than deleting and recreating it.

To edit a rule:

1. Go to **Vulnerabilities** > **Settings** > **Grouping Rules**.
2. Select the ruleset that you want to modify.
3. Hover over the rule you want to edit, and click the **Edit**icon ([Image: edit icon]). The **Edit Rule**drawer appears.
4. Make the necessary changes.
5. Click**Save**.

If your rule is part of the active ruleset, it will apply either when the ruleset is manually run or during the next data ingestion.

You can remove rules that are outdated or no longer relevant due to changes in data structure or grouping logic.

Deleting a rule doesn't trigger a warning message and deletes the rule immediately.

To delete a rule:

1. Go to **Vulnerabilities** > **Settings** > **Grouping Rules**.
2. Select the ruleset that you want to modify.
3. Hover over the rule you want to delete, and click the **Delete**icon ([Image: delete icon]).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/managing-manual-ticket-grouping","lastmod":"2026-08-31T02:46Z","nid":"1533826"} -->
## Managing Manual Ticket Grouping

- Source: https://help.zscaler.com/uvm/managing-manual-ticket-grouping
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Remediate for UVM > Managing Manual Ticket Grouping
- Last modified: 2026-08-31T02:46Z
- Summary: How to manage ticket grouping in UVM.

An account's grouping rules automatically aggregate findings with similar attributes into tickets, facilitating a productive work process. In addition to automatic grouping rules, the system also offers manual grouping management, allowing isolated grouping adjustments when necessary.

For access to manual ticket grouping, your assigned role must include the Read, Create, and Edit permissions under the Vulnerabilities App - Ticket Operational View resource. To learn more, see [Creating Custom Roles](https://help.zscaler.com/unified/creating-custom-roles) and [Managing User Roles](https://help.zscaler.com/unified/managing-user-roles).
See image.

[Image: List of roles and their permissions]

There are two general use cases where manual grouping can be used:

- Tickets that need minor restructuring, which can be grouped by:
  - Splitting findings from a single ticket into a new ticket
  - Merging tickets into a single ticket
- To launch a one-time remediation campaign, where manually grouping findings based on meaningful shared attributes into a single work unit can be assigned and tracked. For example, searching for instances of a particular CVE vulnerability located on multiple assets can be grouped into a single ticket for convenient remediation.

Manual split and merge actions are unavailable for tickets that have [exception requests](https://help.zscaler.com/uvm/understanding-exception-requests). Users cannot split findings from these tickets, merge findings from these tickets with findings from other tickets, or merge these tickets with other tickets. If all exceptions requests for a ticket are closed or in a Closed status bucket, these actions become available again. Users with Exceptions - Audit permission can still split and merge findings and tickets.

Ensure that automatic grouping rules in your account accurately group findings into tickets reflecting your business logic and vulnerability management efforts. Frequent use of manual ticket grouping might require you to revise your account's automatic grouping rules.

## Splitting Findings

You can split findings from a ticket into one or more new tickets. For example, when a specific asset in the ticket cannot be remediated and is blocking full ticket remediation, you can split out the findings on that asset into a separate ticket to allow the ticket to progress toward resolution.

To split findings from an existing ticket into a new ticket:

1. In the Agentic SecOps Platform Admin Portal, go to **Vulnerabilities**> **Tickets**. The **Tickets**page appears. See image.
2. Click the ticket you want to split. The ticket details drawer appears.
3. Click the **Findings**tab.
4. Select the findings you want to split, using filters if needed. To select all filtered findings, select the checkbox at the top of the list. To select more than 20 findings, click **Select all**<#>**rows**. See image. The **Split Into a New Ticket** drop-down menu appears.
5. From the drop-down menu, select **Split Into a New Ticket** to split all findings into one ticket, or select **Split Into**<#>**New Tickets** to create separate tickets for each finding. See image.
6. In the dialog window, under **New Ticket Title**, enter a name for the tickets. Titles for multiple tickets are numbered sequentially (e.g., Apache vulnerabilities 1, Apache vulnerabilities 2, etc.). See image.
7. Click **Split**. A dialog window appears in the bottom-right corner, where you can click the split ticket when processing is complete.

Splitting a ticket triggers a notification at the bottom right of the page, indicating the split progress. Once the process is complete, click **View Ticket** to review your newly split ticket. You can view the original ticket from which your findings were split in the **Related Tickets**tab of your newly created ticket.

[Image: The Tickets page in the Vulnerabilities app]

[Image: List of findings]

[Image: Split all findings into one ticket]

[Image: Split the selected findings into multiple tickets]

## Merging Tickets

Ticket merging is useful when you want to merge tickets with related findings into one single ticket. A common use case for merging tickets is when multiple tickets contain similar findings and can be resolved using the same fix. You can merge these tickets to create a single work item to assign, track, and remediate.

To merge multiple tickets into one single ticket:

1. Go to **Vulnerabilities**> **Tickets**. The **Tickets**page appears.
2. Select the ticket(s) you want to merge, using filters if needed. You can't merge tickets if more than one of them is linked to an external case management system (e.g., Jira issue) to ensure the dispatched task scope remains unchanged. To proceed with the action despite this restriction, unlink the ticket from the external issue.
3. Click **Merge**. See image.
4. Enter a name for the new ticket. See image.
5. Click **Merge**.

Merging tickets triggers a notification at the bottom right of the page, indicating the merge progress. When the process is complete, click **View Ticket** to review your newly merged ticket.

[Image: Select tickets to merge]

**[Image: Merge the selected tickets into a single ticket]**

## Manual Grouping

Manual grouping allows you to manually curate findings into a single ticket. A common use case for manual grouping is when you want to launch a remediation campaign for a particular CVE vulnerability across different assets, and you want to create a single ticket for findings related to this CVE that is dispersed across several tickets.

To manually group a set of related findings into one single ticket:

1. Go to **Vulnerabilities**> **Findings**. The **Findings**page appears. See image.
2. Select the finding(s) you want to group, search for the CVE or keyword, or use filters if needed.
3. Click **Create Ticket**. See image.
4. Review the selected findings before proceeding, as this action can potentially affect multiple tickets and deselect irrelevant findings. See image. Removing all findings from a ticket is generally not recommended, and isn't permitted when a ticket is linked to an external case management system. To proceed with the action despite this restriction, unlink the ticket from the external issue.
5. Enter a name for the ticket.
6. Click **Create.**

Manually grouping tickets triggers a notification at the bottom right of the page, indicating the progress. When the process is complete, click **View Ticket** to review your newly created ticket.

[Image: The Findings page in the Vulnerabilities app]

[Image: Select findings to create a new ticket]

[Image: Create a new ticket from the selected findings]

## Analyzing the Impact of Manual Adjustments

You can analyze how manual adjustments can impact critical ticket attributes.

### Activity Log

All manual adjustments made to tickets are saved in the ticket's activity log on the **Activity**tab. This allows you to keep track of all changes made to tickets in the account.

### Locked Scope

Your newly created ticket is locked and won't be affected by automatic grouping rules. This means that the new ticket won't be updated with new findings, and the findings it contains won't be automatically grouped with other tickets.

Manual ticket grouping actions can be performed on locked tickets.

Locked tickets display the Lock icon at the top of the ticket pane.

[Image: Locked ticket displays a lock icon]

### New Ticket Assignment, Scoring, SLA, and Other Attributes

The new ticket's assignment, scoring, service level agreement (SLA), and all other attributes are determined according to the same logic that applies to automatically grouped tickets in your account. For example, if the severity score of your automatically grouped tickets is set according to the finding of the highest severity score in the ticket, then the severity score of your manually adjusted tickets follows the same setting.

### External Case Management Issues

Manual ticket grouping updates can be configured to trigger external issue refresh and update. Contact Zscaler Support to configure this in your account.

#### When Merging Tickets

Ticket merging is only available if no more than one of the merged tickets is linked to an external case management issue. When this is the case, all other selected tickets are merged to the linked ticket. If configured in your account, the external issue is updated with the merged tickets' details, including all new findings.

#### When Splitting Tickets

When splitting findings from a ticket linked to an external case management issue, the original ticket's link is not affected, but the new ticket isn't linked to the external issue. If configured in your account, the external issue is updated with your changes.

#### Manually Grouping Findings

Manually grouping findings into a new ticket can involve splitting findings from tickets that are linked to external case management issues. Splitting findings from such tickets is only possible if at least one finding remains in the linked ticket, or if the ticket link is detached from the external issue. If configured in your account, the external issue is updated to remove the split findings.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/managing-ticket-status","lastmod":"2026-03-16T02:55Z","nid":"1527826"} -->
## Managing Ticket Statuses in UVM

- Source: https://help.zscaler.com/uvm/managing-ticket-status
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Settings for UVM > Managing Ticket Statuses in UVM
- Last modified: 2026-03-16T02:55Z
- Summary: How to manage ticket status.

You can manage the status of UVM tickets by creating status buckets. A status bucket is a high-level container that logically groups tickets with similar states, allowing you to track the progress and manage workflows efficiently.

[Image: View the statuses of a ticket]

## Creating a Status Bucket

To create a status bucket:

1. Go to the UVM app (**Vulnerabilities**).
2. In the left-side navigation, go to **Settings > Ticket Lifecycle.** The **Ticket Lifecycle** page appears. See image.
3. Click **Ticket Statuses**. The **Ticket Statuses** page appears, displaying the default configuration for statuses and buckets. See image.
4. Click **Add Bucket**. See image.
5. Enter a name for the bucket.
6. (Optional) Select the following checkboxes to add a label to the status bucket: These labels provide insights for metrics and calculations and allow you to view all closed tickets.
  - **Closed**: Indicates that the ticket is closed.
  - **Remediated**: Indicates that the ticket is resolved.
7. Click **Save**. The new status bucket appears on the **Ticket Statuses** page.

## Adding a Status to a Status Bucket

To add a status to a status bucket:

1. Click**Add Status** under the relevant status bucket. See image.
2. Enter a status name.
3. Click **Save**.

[Image: Ticket Lifecycle page]

[Image: The default configuration for buckets and statuses]

[Image: Create a new bucket]

## Editing, Rearranging, and Deleting Status Buckets

To edit a status bucket:

1. Hover over the bucket, and click the **Edit**icon. See image.
2. Edit the bucket name.
3. Add or remove the labels (e.g., **Closed**).
4. Click **Save**.

[Image: Edit a bucket]

Torearrange the order of buckets, hover over the bucket and use the grid icon to drag it to the desired position.

See image.

[Image: Rearrange the order of a bucket]

To delete a bucket, hover over the bucket and click the **Delete Bucket**icon.

See image.

[Image: Delete a bucket]

You can delete only the most recently added bucket.

[Image: Add a status name for the bucket]

## Editing, Rearranging, and Deleting Ticket Statuses

You can only edit a ticket status that is not currently being used for a ticket.

To edit a ticket status:

1. Hover over the ticket status in the status bucket, and click the **Edit**icon. See image.
2. Edit the status name.
3. Click **Save**.

[Image: Edit a ticket status]

Torearrange the order of ticket statuses in a status bucket, hover over the status and use the grid icon to drag it to the desired position.

See image.

[Image: Rearrange the order of a ticket status in a bucket]

To delete a ticket status, hover over the status and click the **Delete Status** icon.

See image.

[Image: Delete a status]

You can delete only the most recently added ticket status.

## Updating Ticket Status

A status timeline is displayed on the top of each ticket, providing a visual cue of the ticket's current status. You can manually change the status of the ticket by selecting a new one from the drop-down menu. To learn more, see [Updating Tickets in UVM](https://help.zscaler.com/uvm/updating-tickets).

See image.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/managing-tickets","lastmod":"2026-02-17T06:06Z","nid":"1528066"} -->
## Managing Tickets in UVM

- Source: https://help.zscaler.com/uvm/managing-tickets
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Remediate for UVM > Managing Tickets in UVM
- Last modified: 2026-02-17T06:06Z
- Summary: How to manage a ticket in the Vulnerabilities app.

You can update details of tickets in the Zscaler Security Operations (SecOps) platform to ensure a clear and efficient remediation workflow.

## Updating the Ticket Owner

To update the owner of a ticket:

1. In the SecOps platform, go to **Vulnerabilities**> **Tickets**. The **Tickets**page appears. See image.
2. Click a ticket. The ticket details drawer appears. See image.
3. On the **Details**tab, click the **Owner**drop-down menu and select an option.
4. Click **Apply Changes**.

[Image: Tickets in the Vulnerabilities app]

[Image: Details of the selected ticket]

## Adding a Comment

You can use comments to update your team on changes made to a ticket, details on splitting findings from tickets, change of assignee, change of severity score, etc.

To add a comment to a ticket:

1. In the SecOps platform, go to **Vulnerabilities**> **Tickets**. The **Tickets**page appears.
2. Click a ticket. The ticket details drawer appears.
3. Click the **Comments**tab and add a comment. See image.
4. Click **Apply Changes**.

[Image: Add ticket comments]

## Updating Ticket Status

A ticket's status reflects the current progress or state of the issue. This is essential for tracking workflows, communicating progress, and ensuring issues are addressed efficiently. To learn more, see [Managing Ticket Statuses in UVM](https://help.zscaler.com/uvm/managing-ticket-status).

To update the status of a ticket:

1. In the SecOps platform, go to **Vulnerabilities**> **Tickets**. The **Tickets**page appears.
2. Click a ticket. The ticket details drawer appears.
3. Click the arrow next to the status progress bar at the top of the drawer.
4. Select the desired status. See image.
5. Click **Apply Changes**.

[Image: Status progress bar shows status of the selected ticket]

## Updating Tickets in Bulk

To apply changes to multiple tickets at the same time:

1. In the SecOps platform, go to **Vulnerabilities**> **Tickets**. The **Tickets**page appears.
2. Select the checkboxes of the tickets you want to update.
3. Click **Update**. See image.
4. Select the options to update (e.g., **Assignee**, **Severity**, etc.).
5. Click **Save**.

[Image: Apply changes to multiple tickets]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/release-upgrade-summary-2025","lastmod":"2026-11-25T06:26Z","nid":"1532348"} -->
## Release Upgrade Summary (2025)

- Source: https://help.zscaler.com/uvm/release-upgrade-summary-2025
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Release Notes > Release Upgrade Summary (2025)
- Last modified: 2026-11-25T06:26Z
- Summary: Unified Vulnerability Management (UVM) Release Upgrade Summary for service updates deployed in 2025.

This article provides a summary of all new features and enhancements for Unified Vulnerability Management (UVM).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/release-upgrade-summary-2026","lastmod":"2026-12-03T09:10Z","nid":"1534299"} -->
## Release Upgrade Summary (2026)

- Source: https://help.zscaler.com/uvm/release-upgrade-summary-2026
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Release Notes > Release Upgrade Summary (2026)
- Last modified: 2026-12-03T09:10Z
- Summary: Unified Vulnerability Management (UVM) Release Upgrade Summary for commercial service updates deployed in 2026.

This article provides a summary of all new features and enhancements for Unified Vulnerability Management (UVM).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/requesting-exceptions","lastmod":"2026-08-31T02:50Z","nid":"1527636"} -->
## Requesting Exceptions

- Source: https://help.zscaler.com/uvm/requesting-exceptions
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Remediate for UVM > Requesting Exceptions
- Last modified: 2026-08-31T02:50Z
- Summary: How to submit exception requests to extend the SLA date of UVM tickets.

When a ticket cannot be remediated within its designated service level agreement (SLA) due to technical limitations, an unavailable fix, or unacceptable business impact, you can submit an exception request to temporarily exempt the ticket from published security policies. When initiating the exception request, you'll need to provide justification and submit necessary supporting evidence for review. The request is then assessed by a reviewer, who either approves or denies it. To learn more, see [Understanding Exception Requests](https://help.zscaler.com/uvm/understanding-exception-requests).

If Exceptions is enabled in your account, you can submit exception requests.

## Submitting Exception Requests

Before submitting an exception request, make sure the ticket contains only the findings you want the exception to cover. An exception applies to the entire ticket, not individual findings within it.

- To request an exception for a subset of a ticket's findings, split the relevant findings into a new, separate ticket. To learn more, see [Managing Manual Ticket Grouping](https://help.zscaler.com/uvm/managing-manual-ticket-grouping).
- To request an exception for findings across multiple tickets, merge the relevant tickets or findings into a single, consolidated ticket. To learn more, see [About Tickets](https://help.zscaler.com/uvm/about-tickets).

When your findings are grouped into a single ticket, you can request an exception.

After you request an exception for a ticket, manual split and merge actions are disabled for that ticket. Users cannot split findings from the ticket, merge findings from the ticket with findings from other tickets, or merge the ticket with another ticket. If all exceptions for the ticket are closed or in a Closed status bucket, these actions become available again. Users with Exceptions - Audit permission can still split and merge findings and tickets. To learn more, see [Managing Manual Ticket Grouping](https://help.zscaler.com/uvm/managing-manual-ticket-grouping).

To create an exception request:

1. In the Agentic SecOps Platform Admin Portal, go to **Vulnerabilities** > **Tickets**.
2. In the table, click the ticket for which you want to request an exception. The **Ticket**drawer appears.
3. On the **Details** tab, click **Request Exception**. See image. The **Request Exception**dialog window appears.
4. In the **Request Exception**dialog window:
  1. **Reason**: Select a reason for the exception from the drop-down menu.
  2. **Requested SLA**: Select the date for the ticket's SLA extension. Additional fields might appear depending on your organization's settings.
5. (Optional) Click **Add Attachment**to upload documents that can support justification for the request.
6. Click **Submit**.

After submitting, your request is routed for review. You can track your submission directly within the ticket it was created for, or from the Exceptions page. On the Exceptions page, filter by Requester Name to see all your requests and click Save As View to [create a saved view](https://help.zscaler.com/uvm/creating-managing-saved-views) for quick access to your requests. To manage a specific request, select the exception and add comments, upload attachments, or review the request's activity.

If no designated reviewers are assigned in your account, the Reviewer field remains empty by default. This typically means all users with reviewer permissions are responsible for reviewing exceptions.

By default, when submitting an exception request, the approved SLA field in the exception is auto-populated with the requested SLA. The ticket's SLA field updates with the Requested SLA if the request is approved.

### Understanding Exception Statuses

The status of your request reflects the reviewer's decision and is shown in the top-right corner of the exception drawer.

- Approved: The request was accepted. The ticket's SLA date automatically updates to the approved date, and the ticket is locked to prevent new findings from being added.
- Denied: The request was rejected, and the ticket's original SLA date remains unchanged.
- Cancelled: The request was automatically cancelled because the ticket's SLA was updated to a later date than the one you requested. This can happen if: You cannot manually cancel a request. If it's no longer needed, add a comment notifying the reviewer.
  - The ticket's SLA date was manually changed to a later date.
  - A new finding with lower severity was added to the ticket, consequently pushing the ticket's SLA date.
  - Findings with critical or high severity were split from the ticket to a new ticket.

## Syncing Exceptions with External Systems

If your organization uses an outegration (e.g., ServiceNow IRM) to track exceptions, you can sync your request. To learn more, see [Creating Outegrations](https://help.zscaler.com/unified/creating-outegrations).

To sync an exception request with an external system:

1. Go to **Vulnerabilities**> **Exceptions**.
2. In the table, click the exception request you want to sync.
3. Click **Create**<Outegration> **Ticket**.

[Image: Request Exception on the Details tab in a ticket drawer]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/reviewing-exception-requests","lastmod":"2025-09-09T00:19Z","nid":"1527631"} -->
## Reviewing Exception Requests

- Source: https://help.zscaler.com/uvm/reviewing-exception-requests
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Remediate for UVM > Reviewing Exception Requests
- Last modified: 2025-09-09T00:19Z
- Summary: How to review exception requests submitted for UVM tickets.

If a ticket cannot be remediated by its service level agreement (SLA) date, remediation owners can submit an exception request for an extension. Following submission, a reviewer assesses the request and either approves or denies it based on organizational policies. To learn more, see [Understanding Exception Requests](https://help.zscaler.com/uvm/understanding-exception-requests).

For access to review exceptions, your assigned role must include the Read, Create, Edit, Delete, and Audit permissions under the Vulnerabilities App > Exception Operational View resource. To learn more, see [Creating Custom Roles](https://help.zscaler.com/uvm/creating-custom-roles) and [Assigning Roles to Users](https://help.zscaler.com/uvm/assigning-roles-users). 
See image.

To review requests, go to Vulnerabilities > Exceptions. The Exceptions page is your central hub for managing all submitted requests, featuring charts for high-level insights and a detailed exceptions table for managing individual submissions. To view the requests assigned to you, filter by Reviewer Name. You can also add or remove columns, sort data, and apply additional filters to adjust the view to your needs. To learn more, see [Filtering Operational Views](https://help.zscaler.com/uvm/filtering-operational-views) and [Creating & Managing Saved Views](https://help.zscaler.com/uvm/creating-managing-saved-views).

The Exceptions page features charts that represent key exception insights, helping you to identify trends and patterns and optimize the exception review process.

- Exceptions by Ticket Severity
- Active Tickets by Exception Status Buckets
- Exceptions by Requester

The exceptions table, located below the charts, lists all exception requests for your account. Use this table to track and manage submissions throughout the review process. By default, the table displays key information about each request, including its ID, Status, Reason, and Requested SLA. It also shows details from the original ticket, such as Ticket SLA (the ticket's original SLA), Ticket Severity, Ticket Title, and Ticket ID.

If reviewer assignment rules are configured in your account, the assigned reviewers are displayed in the Reviewer column. You can filter this column to display the requests assigned to you.

## Auditing Exception Requests

To view the request submission's details, click an exception request. The exception drawer appears, displaying a comprehensive view of the request details.

See image.

In the top right of the exception drawer, you can view and modify the status of the request so the requester can keep track of where the request is in the review process.

To audit an exception request:

1. Go to **Vulnerabilities**> **Exceptions**.
2. Click the exception request you want to audit. You can also drill down to the exception request from the **Exception Requests**section on the **Details**tab of the ticket the request was created for.
3. Review the request details:
  - **Requested SLA**: The SLA date that the requester is asking for.
  - **Approved SLA**: This field defaults to the requested SLA but you can modify it to grant a different SLA extension date.
  - **Reason and Attachments**: The justification provided by the requester.
  - **Original SLA**: The first SLA date assigned to the ticket for which the request was submitted.
  - **Current SLA**: The SLA date currently assigned to the ticket, which can be different from the original due to new findings that were added to the ticket or to previously approved exception requests for the ticket.
4. Choose an audit decision:
  - **Approve**: If the request is valid, click **Approve**. The request status updates to **Approved**, the ticket's SLA is automatically extended, and the ticket is locked to prevent new findings from being added to it.
  - **Approve with a Modified Date**: If you agree with the request but want to grant a different extension date, first change the **Approved SLA**field value, click **Apply Changes**, and then click **Approve**. The exception request is automatically cancelled if the ticket's SLA is extended to a date later than the requested SLA. See image.
  - **Deny**: If the request is unjustified, click **Deny**. The status updates to **Denied**, and the ticket's original SLA remains in effect.

## Syncing Exceptions with External Systems

If your organization uses an integration (e.g., ServiceNow IRM) to track exceptions, you can sync your request.

To sync an exception request with an external system:

1. Go to **Vulnerabilities**> **Exceptions**.
2. In the table, click the exception request you want to sync.
3. Click **Create**<Outegration> **Ticket**.

This chart displays the distribution of exceptions by ticket severity, enabling you to visualize the severity landscape and focus on high-priority exceptions that require immediate attention.

See image.

This chart categorizes active tickets by their exception status. The exception statuses reflect the progression of the review process, giving you a high-level understanding of the overall status of exceptions within your organization.

See image.

The displayed statuses vary depending on the configured exception statuses in your account. The default exception statuses include:

- Requested: Exceptions that have been submitted for approval but are pending acknowledgment, indicating that the review process has not yet begun.
- Under Review: Exceptions that have been acknowledged and are actively being evaluated for exception approval.
- Denied: Exceptions that have been rejected, resulting in no change to the original SLA of the associated ticket.
- Cancelled: Exceptions that were automatically cancelled as a result of the ticket's SLA date updating to a later date than the requested extension, effectively ending the exception request process.
- Approved: Exceptions that have been approved, granting an extended SLA for the associated ticket.

This chart displays the distribution of exception requests by individual requester, providing insight into the frequency and volume of requests submitted by each user.

See image.

[Image: exceptions by requester overview chart]

[Image: exception request drawer details tab]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/triggering-asset-scans-uvm","lastmod":"2026-08-13T05:20Z","nid":"1535394"} -->
## Triggering Asset Scans in UVM

- Source: https://help.zscaler.com/uvm/triggering-asset-scans-uvm
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Remediate for UVM > Triggering Asset Scans in UVM
- Last modified: 2026-08-13T05:20Z
- Summary: How to trigger asset scans on a UVM asset.

This feature is in limited availability. To learn more, contact Zscaler Support.

Zscaler Unified Vulnerability Management (UVM) enables you to trigger on-demand asset scans directly from the Zscaler Security Operations (SecOps) platform. By initiating scans immediately rather than waiting for scheduled cycles, you can accelerate validation workflows and instantly verify that patches have been successfully applied to your assets and findings are no longer being detected.

## Prerequisites

Before you can trigger a scan, ensure the following requirements are met:

- The assets you intend to scan must be ingested and managed by a configured data source connector. To learn more, see [Creating Data Sources](https://help.zscaler.com/unified/creating-data-sources).
- You must have a configured and active scanner outegration to perform the scan. To learn more, see [Creating Outegrations](https://help.zscaler.com/unified/creating-outegrations).
- Your assigned role must include the Read and Edit permissions under the Vulnerabilities App - Asset Operational View resource. To learn more, see [Creating Custom Roles](https://help.zscaler.com/unified/creating-custom-roles) and [Managing User Roles](https://help.zscaler.com/unified/managing-user-roles).

The SecOps platform currently supports the Tenable Vulnerability Management and the Tenable Security Center scanner outegrations. To learn more, see [Configuring the Tenable Outegration](https://help.zscaler.com/uvm/configuring-tenable-outegration).

## Triggering a Scan

You can trigger scans on assets directly from UVM. When initiated, the SecOps platform sends the scan request to your scanner (e.g., Tenable). The scanner queues and executes the job according to its own scheduling and capacity. When the scan is completed, updated asset data is made available in the SecOps platform. Results might be subject to a short delay while queued Extract, Transform, Load (ETL) operations are processed.

Scans can be triggered only on assets ingested from a source that has a corresponding outegration configured. 
Scans cannot be stopped in UVM after they are triggered. To cancel an ongoing scan, you must stop it directly through the scanner interface.

You can trigger asset scans from the following locations:

- Assets page
- Asset drawer
- Ticket drawer

The maximum number of scans that can run concurrently is determined by the Max Number of Parallel Scans setting in your scanner outegration configuration (e.g., the [Tenable scanner outegration](https://help.zscaler.com/uvm/configuring-tenable-outegration)). This value defines how many scans the SecOps platform can initiate and process at the same time for a given scanner outegration.

### Tracking Scan Status

After you trigger a scan, you can monitor its progress and completion status through the activity log for your scanner outegration. The activity log provides real-time updates so you can track each scan from initiation through completion. To learn more, see [Managing Outegrations](https://help.zscaler.com/unified/managing-outegrations#outegration-activity-log).

The time required to complete a scan depends on several factors, including the number of selected assets, scanner capacity limits, and current workload. You might also see multiple scans in progress if your outegration is configured to allow parallel execution. When the scan is complete, the outegration automatically polls for final results and updates the corresponding asset data in the SecOps platform. Results can be subject to a brief delay while queued ETL operations are processed within the platform.

You can trigger scans for one or more assets directly from the Assets page.

To trigger a scan from the Assets page:

1. Click **Vulnerabilities**(the UVM app) in the top navigation bar.
2. In the left-side navigation, click **Assets**.
3. Select the asset(s) you want to scan. A maximum of 10 assets can be selected per scan.
4. Click **Trigger Scan**.
5. Select the scanner you want to trigger from the list (e.g., **Trigger Tenable Vulnerability Management**). See image. The **Trigger <external scanner> Scan**dialog window appears.
6. Click **Continue**.

You can trigger a scan while investigating the details of a specific asset.

To trigger a scan from an asset drawer:

1. Click **Vulnerabilities**(the UVM app) in the top navigation bar.
2. In the left-side navigation, click **Assets**.
3. Click the asset you want to scan. The asset drawer appears.
4. In the asset drawer, click **Act**in the bottom-right corner.
5. Select the scanner you want to trigger from the list (e.g., **Tenable Vulnerability Management**). See image. The **Trigger <external scanner> Scan**dialog window appears.
6. Click **Continue**.

You can trigger scans for assets associated with a specific remediation ticket to verify they have been patched.

To trigger a scan from a ticket drawer:

1. Click **Vulnerabilities**(the UVM app) in the top navigation bar.
2. In the left-side navigation, click **Tickets**.
3. Click the ticket whose related assets you want to scan. The ticket drawer appears.
4. Select the **Assets**tab.
5. Select the asset(s) you want to scan. A maximum of 10 assets can be selected per scan.
6. Click **Trigger Scan**.
7. Select the scanner you want to trigger from the list (e.g., **Trigger Tenable Vulnerability Management**). See image. The **Trigger <external scanner> Scan**dialog window appears.
8. Click **Continue**.

[Image: Trigger Scan drop-down menu on the Assets page]

[Image: Act drop-down menu in asset drawer]

[Image: Trigger Scan drop-down menu on the Assets tab in the ticket drawer]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/understanding-asset-discovery-zscaler-easm","lastmod":"2026-05-22T07:06Z","nid":"1538683"} -->
## Understanding Asset Discovery with Zscaler EASM

- Source: https://help.zscaler.com/uvm/understanding-asset-discovery-zscaler-easm
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > External Attack Surface Management for UVM > Understanding Asset Discovery with Zscaler EASM
- Last modified: 2026-05-22T07:06Z
- Summary: Information on EASM asset discovery capabilities and benefits offered within AEM and UVM apps.

Asset discovery, a core function of External Attack Surface Management (EASM), allows organizations to identify, inventory, and continuously monitor their internet-facing assets. It involves discovering all internet-facing assets an organization owns or manages—such as domains, hosts, web pages, certificates, and IP addresses—that are exposed to the public internet. The discovery process ensures that even unknown, unmanaged, or forgotten assets (often referred to as "shadow IT") are identified and brought under security management. As part of the discovery process, assets are investigated for risk exposures, such as vulnerabilities and misconfigurations, to provide deeper insights into an organization's external attack surface and help identify and remediate security risks.

Effective asset discovery enables organizations to:

- **Gain Visibility**: Establish a complete, unified inventory of all internet-facing assets, which is critical for managing external threats.
- **Identify Risks**: Proactively uncover risk exposures from both known and unknown assets.
- **Prioritize Remediation**: Prioritize mitigation of critical vulnerabilities and risks associated with discovered assets.
- **Monitor Changes**: Continuously track changes in the asset inventory and risk exposures, allowing security teams to respond quickly to evolving threats.

To learn more, see [Understanding Zscaler EASM Capabilities](https://help.zscaler.com/uvm/understanding-zscaler-easm-capabilities).

## How Asset Discovery Works

Zscaler's EASM capabilities employ a multi-faceted discovery approach to continuously map internet-exposed assets. The discovery process is initiated using one or more seed assets, which are known, legitimate assets (e.g., domain, IP address, or IP block) belonging to the organization that you can configure. The discovery engine starts scanning the seed asset and discovers assets that are directly linked to the seed. Then, it scans the first layer of connected assets identified from the seed to map their related assets, and further expands the discovery net to subsequent layers of connections, ultimately mapping all assets connected to the organization as a web of nodes.

EASM capabilities use both passive and active scanning methods to continuously discover and inventory all internet-facing assets, including domains, subdomains, IP addresses, cloud provider instances, web applications, certificates, and more. This includes not only known assets but also forgotten or unknown assets in your digital infrastructure that might have been overlooked. It provides comprehensive asset coverage by utilizing a diverse array of discovery methods and data sources, including WHOIS reverse lookup, ICANN regex analysis, DNS record lookup, web content analysis, certificate transparency logs (CTLogs), GitHub repository scanning, Nuclei patterns, SSL/TLS certificate analysis, LLM subnet and IP inferencing, and more. It automatically validates ownership of the discovered assets by using a proprietary LLM. It analyzes WHOIS data of seed domains and associated assets, comparing fields, such as "Registrant Organization" and "Registrant Email" against seed domains to verify asset attribution to the organization.

In addition to discovery, EASM capabilities provide deeper visibility into asset risk by identifying critical exposures such as CVEs, misconfigurations, open ports, expired certificates or domains, phishing and lookalike domains, exposed database services, outdated TLS versions, and more. It provides out-of-the-box risk scoring to help security teams prioritize high-impact risks and vulnerabilities for remediation. This risk score is further integrated with other risk contexts uncovered by the Zscaler Security Operations (SecOps) platform to provide a more accurate, sophisticated risk score, which is customized to align with specific organizational needs and priorities. By combining EASM insights with Zscaler's extensive connector ecosystem, organizations can establish a unified, risk-prioritized inventory to strengthen their security posture.

The following key steps outline the asset discovery and risk identification processes with EASM capabilities:

1. **Seed-Based Scanning**: The discovery process starts by scanning a seed asset and mapping its direct connections and discovering related assets.
2. **Multi-Layered Discovery**: When the first level of assets connected to the seed is found, the subsequent levels of connections are recursively scanned, ultimately building a comprehensive map of the organization's attack surface.
3. **Asset Attribution**: Asset ownership is automatically validated by analyzing relevant scan data (e.g., WHOIS data) of seed assets and associated assets, and a discovery chain is presented for source traceability and attestation of the asset's connection to the organization.
4. **Risk Assessment**: Each discovered asset is evaluated against a set of risk parameters to identify known vulnerabilities, misconfigurations, exposed sensitive services, etc.
5. **Asset Exposure and Vulnerability Management**: Built natively into the Zscaler Exposure Management platform, EASM integration with Zscaler Asset Exposure Management (AEM) and Unified Vulnerability Management (UVM), allows you to manage asset and risk exposure end-to-end by leveraging AEM's policy framework, UVM's automated ticket workflows, and other integrated capabilities. To learn more, see [What Is Zscaler Security Operations?](https://help.zscaler.com/uvm/what-zscaler-security-operations)
6. **Automated Monitoring**: The organization's external attack surface is continuously monitored through weekly scans to provide accurate visibility into the organization's current risk exposure.

Seed assets are configured using [discovery profiles](https://help.zscaler.com/uvm/configuring-discovery-settings). You can create distinct discovery profiles for different business entities (e.g., parent companies, subsidiaries), allowing organizations to have granular control over how they manage their external attack surface.

To learn how to set up asset discovery for EASM, see [Configuring Discovery Settings](https://help.zscaler.com/uvm/configuring-discovery-settings).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/understanding-exception-requests","lastmod":"2026-07-14T21:06Z","nid":"1527696"} -->
## Understanding Exception Requests

- Source: https://help.zscaler.com/uvm/understanding-exception-requests
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Remediate for UVM > Understanding Exception Requests
- Last modified: 2026-07-14T21:06Z
- Summary: Information about exceptions in the Unified Vulnerability Management (UVM) app, including exception usage and the different roles involved in the exception lifecycle.

Exception requests are a critical component of vulnerability management. They provide a structured process for organizations to temporarily exempt vulnerabilities or remediation tasks from published security policies, standards, or guidelines when remediation cannot be completed within designated timeframes.

## Common Use Cases for Requesting Exceptions

Common use cases for extending vulnerability remediation timelines include:

- Technical or operational limitations: The vulnerability resides in legacy systems, custom applications, or critical infrastructure where applying a fix would introduce significant instability, is technically unfeasible without substantial re-engineering, or requires extensive testing cycles that exceed standard remediation windows.
- Unavailable fix: A patch, fix, or viable workaround is currently unavailable from the vendor or internal development teams.
- Unacceptable business impact: Remediation efforts (e.g., system downtime, major reconfigurations, extensive testing) would severely disrupt critical business operations, impact revenue, or compromise essential services beyond an acceptable level.

## Key Roles in the Exception Request Process

The following primary personas are involved in the exception request process in vulnerability management:

- Exceptions Manager: Configures exceptions settings, defines user permissions for requesting exceptions, and sets rules to assign exception reviewers. To learn more, see [Managing Exception Settings](https://help.zscaler.com/uvm/managing-exception-settings).
- Requester: Typically a remediation owner who is assigned remediation tasks that might require a timeline extension. They are responsible for initiating the exception request, providing justification, and submitting necessary supporting evidence for review. To learn more, see [Requesting Exceptions](https://help.zscaler.com/uvm/requesting-exceptions).
- Reviewer: Designated reviewers who assess exception requests. They evaluate the associated risks, verify the justification and evidence, and make a decision to approve or deny the request based on organizational policies and risk acceptance criteria. To learn more, see [Reviewing Exception Requests](https://help.zscaler.com/uvm/reviewing-exception-requests).

## Exception Request Lifecycle

The Unified Vulnerability Management (UVM) exception lifecycle starts with the submission of an exception request, which is routed for review using the configured review process in the account's exception settings. The review process results in either approval or denial. Approved exceptions are managed and monitored on the Exceptions page.

### Requesting an Exception

The exception lifecycle begins when a remediation owner determines they cannot meet the deadline for an assigned remediation ticket. They submit an exception request through the Exception Request form in the ticket that requires an extension, providing a detailed justification, supporting evidence, and a proposed new remediation date.

A new exception is created in the Exceptions View with the Requested status. This exception is automatically linked to the source remediation ticket that is awaiting assessment.

### Reviewing an Exception Request

The system routes the requested exception to the appropriate reviewer based on configured assignment rules. The reviewer assesses the request against organizational policies and risk acceptance criteria, evaluating the business justification, technical feasibility, and potential risk exposure before making a final decision to approve or deny the request. The decision immediately updates the exception's status and dictates the next steps:

- If Approved: The exception's status changes to Approved, and the due date on the associated remediation ticket is automatically deferred to the new date.
- If Denied: The exception's status changes to Denied. The request is rejected, and the original remediation timeline for the ticket remains in effect.

### Tracking an Exception Request

The status of the exception request can be tracked in two locations to ensure ongoing visibility for all parties:

- Exceptions view: A centralized dashboard to view and manage all exception requests across the organization.
- Ticket's details tab: All exception requests linked to the ticket appear on the ticket's Details tab, displaying the exception status and the relevant exception updates.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/understanding-severity-scores","lastmod":"2026-08-09T05:59Z","nid":"1527926"} -->
## Understanding Severity Scores

- Source: https://help.zscaler.com/uvm/understanding-severity-scores
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Settings for UVM > Understanding Severity Scores
- Last modified: 2026-08-09T05:59Z
- Summary: Information on how Unified Vulnerability Management (UVM) severity scores are calculated.

In vulnerability management, vulnerabilities are given severity scores that are used to prioritize remediation efforts. Severity scores typically range from 0 to 10, where a higher score indicates greater criticality requiring immediate attention and resolution, and thus takes precedence over vulnerabilities with lower scores.

Standard severity scoring frameworks like CVSS and EPSS, as well as scanner-provided scores, often fall short in addressing an organization's unique context.

Unified Vulnerability Management (UVM) calculates severity scores based on context and incorporates data from various industry tools and sources, providing more effective and accurate risk assessment. To learn more, see [Configuring Severity Score Formulas](https://help.zscaler.com/uvm/configuring-severity-score-formulas).

The score context is divided into two categories:

- Base score: The initial numerical value derived from processing all score inputs gathered from a particular finding that serves as a foundational reference point. The base score is the main component that carries most of the weight in determining the overall score. It grounds the evaluation in the numerical values obtained from the input data.
- Risk and mitigating factors: Additional factors tailored to the unique context of the organization that can shift the score depending on their weight. Assigning more weight to risk and mitigating factors implies that they have a substantial impact on the final score, while less weight indicates that the base score remains the dominant one. For example, risks such as public access raise the severity score, while mitigating factors such as firewalls lower the severity score.

By taking into account specific risks and mitigating factors within an organization, UVM adjusts the initial score and provides an updated severity score. This allows for a more accurate assessment of the actual level of criticality associated with each finding.

When reviewing your tickets on the [Tickets](https://help.zscaler.com/uvm/tickets-view) page, each ticket displays both the original and updated severity scores for comparison purposes.

See image.

You can drill down into the details of the severity score by clicking a finding. Here you can see the initial score, score calculations, and adjustments made based on the configured risk and mitigating factors.

See image.

[Image: Severity scores for a ticket]

[Image: Severity score details]

## How the Severity Score Is Calculated

The total severity score is composed of the base score and the risk and mitigating factors, and is calculated per finding. The total score must be 100% or higher to save the score setting. The score is calculated for each component (i.e., base score factors and risk and mitigating factors) separately. The two separate calculations are then summed to make up the final finding severity score.

The following example assumes a balance of 60% for the base score and 40% for the risk and mitigating factors score.

- Calculating Each Component Separately
- Summing the Total Score

First, the base score is calculated and the risk and mitigating score is calculated.

### Calculating the Base Score

Suppose you assign the base score a total weight of 60%. You then distribute this percentage between the CVSS score (40%) and the EPSS score (20%).

Base Score = Finding's CVSS score * 0.4 + Finding's EPSS score * 0.2

You can also add the Original Severity Score as part of the base factor. If you do, the original severity score serves as the fallback score when the CVSS and EPSS scores are missing. To learn more, see [Configuring Severity Score Formulas](https://help.zscaler.com/uvm/configuring-severity-score-formulas).

### Calculating Risk and Mitigating Factors

Since the base score's contribution is 60% of the total score, the risk and mitigating factors receive a weight of 40% of the total score.

- Risk factors increase a finding's severity score, so the result is added to the finding's score.
- Mitigating factors decrease a finding's score, so the result is subtracted from the finding's score.

The formula for calculating a factor's contribution is Risk and Mitigating Factor = 10 (highest possible score) * weight given to the factor.

For example, you can configure risk factors that increase a finding's severity score if the asset it's found on is a crown jewel, if the asset it's found on has PII, or if the finding is a CISA known exploit.

| Risk Factor | Weight | Contribution |
| --- | --- | --- |
| Asset Is Crown Jewel | 20% | + 10 * 0.2 |
| Asset Has PII | 12% | + 10 * 0.12 |
| CISA Known Exploited | 10% | + 10 * 0.1 |
| Total | 42% | + 4.2 |

Additionally, you can add mitigating factors that decrease the finding's severity score if the asset it's found on is behind a firewall or if it has EDR installed on it.

| Mitigating Factor | Weight | Contribution |
| --- | --- | --- |
| Asset Is Behind Firewall | 8% | - 10 * 0.08 |
| Asset Has EDR | 10% | - 10 * 0.1 |
| Total | 18% | - 1.8 |

The total contribution of the risk and mitigating factors is 4.2 - 1.8 = 2.4. The 2.4 score is then given a weighted contribution depending on the weight given to the base factor (in our example, 40% or 0.4).

For this calculation, the base score and the risk and mitigating factors are summed with their assigned relative weights. In our example, 0.6 * Base Score + 0.4 (completing the score to 100%) * 2.4 (factor contribution).

### When the Total Score Exceeds 100%

If the total score exceeds 100%, the calculation caps the risk and mitigating share of the total score to bring it back to 100%. This process is always according to the base score percentage. For example, if the base score and risk and mitigating factors are set equally at 50% and 50%, and we change the base score to 70%, the percentage of the factors is reduced to 30%. To allow the risk and mitigating factors to have more influence, reduce the weight of the base score.

### When the Total Score Is Below 100%

To ensure every finding's score always sums to a complete 100%, the score uses a dynamic weight allocation mechanism. If the risk and mitigating factors don't use their full allocated weight (e.g., if a factor is null or not applicable to a specific finding), the unused portion of their allocated weight is proportionally reallocated to the individual factors of the base score.

For example, consider the following score allocation:

Base score (60% of total score):

- CVSS 40%
- EPSS 20%

Risk and Mitigating Factors (60% > capped at 40%):

- Asset Is Crown Jewel - 20%
- Asset Has PII - 12%
- CISA Known Exploited - 10%
- Asset Is Behind Firewall - 8%
- Asset Has EDR - 10%

If the risk and mitigating factors contribute only 30% to a finding's score, leaving 10% unused from their 40% allocation, the unused 10% is added to the base score. This 10% increases the base score's total contribution from 60% to 70%, and is proportionally distributed to CVSS and EPSS based on their original shares within the base score (CVSS gains 6.67%, EPSS gains 3.33%).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/understanding-uvm-measurement-terminology","lastmod":"2026-08-16T01:06Z","nid":"1533637"} -->
## Understanding UVM Measurement Terminology

- Source: https://help.zscaler.com/uvm/understanding-uvm-measurement-terminology
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Analyze for UVM > Understanding UVM Measurement Terminology
- Last modified: 2026-08-16T01:06Z
- Summary: Describes built-in measurements used in UVM's dashboards and reports.

This article describes built-in measurements used in Unified Vulnerability Management (UVM)'s dashboards and reports. These measurements depend on the states and statuses of tickets. To learn more, see [About Tickets](https://help.zscaler.com/uvm/about-tickets).

Additional measurements can be added upon request, and default measurements' calculations can be overridden according to specific needs. Contact your Zscaler Account team for more details.

## Status Buckets

A ticket's status indicates its current stage in the workflow at any given time. Ticket statuses are arranged in buckets, which ensures that the ticket workflow remains logical and coherent. You can add a new status under a bucket, allowing you to add a descriptive label to a ticket. You can change the name of a status and status bucket.

To access the Ticket Statuses page:

1. In the SecOps platform, go to **Vulnerabilities**> **Settings**> **Ticket Lifecycle**. The **Ticket Lifecycle** page appears.
2. Click **Ticket Statuses**. [Image: Descriptive labels for ticket statuses]
3. To add a new bucket, click **Add Bucket.**
4. To add a new status, click **Add Status**under a bucket.
5. Click **Done**to exit the page.

## Ticket States

Tickets can have the following states:

- **Active**: The ticket has at least one active finding.
- **Inactive**: All findings under the ticket are undetected. The ticket is waiting to be confirmed as closed.
- **Archived**: A ticket no longer contains any findings (e.g., due to a change in grouping settings or the merging of tickets).

## Ticket Measurements

The following table shows information about ticket measurements:

| **Name** | **Description** |
| --- | --- |
| New Tickets | The number of tickets created in the set date range. |
| Total Open Tickets | The number of tickets set as Active or Inactive that are not in the Closed bucket. |
| Opened Tickets | The number of tickets that were set for the Open bucket during the set date range. This includes new tickets that were set to a status from the Open bucket and tickets that were reopened in the set date range. |
| Active Tickets (Open) | The number of tickets set as Active that are not in the Closed bucket. This measurement does not include inactive tickets. |
| Total Active Tickets | The number of tickets set as active, no matter their status. |
| Total Tickets Over SLA | The number of tickets that went over their service level agreement (SLA) date. For tickets not in the Closed bucket, over SLA is considered when the set date range is after the set SLA for the ticket. For tickets in the Closed bucket, over SLA is considered when the date the ticket was moved to the Closed bucket was after the set SLA date. |
| Total Tickets In SLA | The number of tickets that are within their SLA date or don't have an SLA date. For tickets not in the Closed bucket, in SLA is considered when the set SLA for the ticket is after the end of the set date range. For tickets in the Closed bucket, in SLA is considered when the date the ticket was moved to the Closed bucket was before the set SLA date. |
| Open Tickets Over SLA | The number of tickets not in the Closed bucket that went over their SLA date. Over SLA is considered when the set date range is over the set SLA for the ticket. |
| Open Ticket In SLA | The number of tickets not in the Closed bucket that are either within their SLA date or without an SLA date. In SLA is considered when the set SLA for the ticket is after the end of the set date range. |
| Total Closed Tickets | The number of tickets in the Closed bucket in the set date range. This includes tickets closed before the set date range. |
| Closed Tickets | The number of tickets that were set to the Closed bucket during the set date range. This measurement only counts tickets that were set to the Closed bucket within the set date range; tickets closed prior to the set date range are not counted. |
| Total Tickets | The number of tickets created up to the end of the set date range. |
| Critical Open Tickets | The number of tickets set as Active or Inactive with critical severity that are not in the Closed bucket. |
| High Open Tickets | The number of tickets set as Active or Inactive with high severity that are not in the Closed bucket. |
| Medium Open Tickets | The number of tickets set as Active or Inactive with medium severity that are not in the Closed bucket. |
| Low Open Tickets | The number of tickets set as Active or Inactive that are not in the Closed bucket with low severity. |
| Info Open Tickets | The number of tickets set as Active or Inactive with info severity that are not in the Closed bucket. |
| New Tickets Last 7 Days | The number of tickets created in the last 7 days. |
| Closed Tickets Last 7 Days | The number of tickets that were set to the Closed bucket in the last 7 days. |
| Undetected Tickets Last 7 Days | The number of tickets that were set as Inactive in the last 7 days. |
| Total Remediated Tickets | The number of tickets with a status from the Remediated bucket. |
| Remediated Tickets | The number of tickets that were set to a status from the Remediated bucket during the set date range. This measurement only counts tickets that were set to the Remediated bucket within the set date range; tickets set as Remediated prior to the set date range are not counted. |
| Undetected Tickets | The number of tickets that were set to an Inactive state (meaning all their findings were set as undetected) during the set date range. This measurement only counts tickets that turned inactive in the set date range. |
| Total Undetected Tickets | The number of tickets with an Inactive state in the set date range. |

### Percentage Measurements

The following table shows information about percentage measurements in tickets:

| **Name** | **Expression** |
| --- | --- |
| % Total Tickets Over SLA | Tickets Over SLA / Total Tickets |
| % Total Tickets In SLA | Tickets In SLA / Total Tickets |
| % Remediation | Inactive findings / Total findings |
| % Open Tickets Over SLA | Open Tickets Over SLA / Total Open Tickets |
| % Open Tickets In SLA | Open Tickets In SLA / Total Open Tickets |

### Time to Measurements

The following table shows information about ticket time measurements:

| **Name** | **Description** | **Start Condition** | **End Condition** | **Date Granularity** |
| --- | --- | --- | --- | --- |
| Ticket Mean Time to Remediate | The average number of days it takes for a ticket to turn inactive. This measurement counts the days passed from the ticket's creation date up to the date the ticket's state turned Inactive. | Ticket Create Date | Ticket State last turned to Inactive | Day |
| Ticket Mean Time to Assign | The average number of days it takes for a ticket to be assigned. This measurement counts the days passed from the ticket's creation date up to the date the ticket's assignee is changed from Null for the first time. | Ticket Create Date | Ticket Assignee first turned to Not null | Day |
| Ticket Mean Time to Close | The average number of days it takes for a ticket to be closed. This measurement counts the days passed from the ticket's creation date up to the date the ticket's state turned Closed. | Ticket Create Date | Ticket's status bucket is Closed | Day |

## Finding Measurements

The following table shows information about finding measurements:

| **Name** | **Description** |
| --- | --- |
| Active Findings | The number of active findings on the last day of the set date range. This is a unique count by finding key. |
| Active Findings (Open Tickets) | The number of active findings on tickets that are not in the Closed bucket on the last day of the set date range. This measurement only considers tickets not in the Closed bucket on the last day of the set date range, and then only counts active findings on those tickets. |
| New Findings | The number of findings first seen in the set date range. This measurement does not include reopened findings. |
| Detected Findings | The number of findings that turned Active during the set date range. This measurement only counts findings that were set as Active within the set date range; findings set as Active prior to the set date range are not counted. |
| Undetected Findings | The number of findings that turned inactive during the set date range. This measurement only counts findings that were set as Undetected within the set date range; findings set as Undetected prior to the set date range are not counted. |
| Total Undetected Findings | The number of findings with an Undetected state in the set date range. |
| Total Findings | The number of Active findings up to the set date range. This measurement counts findings that were set as Active at some point up to the end of the set date range. |
| Unique CVEs | This measurement looks at the Active findings on the last day of the set date range, and then counts the unique CVE IDs. |
| AVG Finding Severity Score | The average severity score of Active findings on the last day of the set date range. The averaging of severity scores is only made on findings set as Active on the last day of the set date range. |
| MAX Finding Severity Score | The highest severity score of Active findings on the last day of the set date range. The calculation of severity scores is made only on findings set as Active on the last day of the set date range. |
| Critical Active Findings | The number of Active findings with critical severity on the last day of the set date range. |
| High Active Findings | The number of Active findings with high severity on the last day of the set date range. |
| Medium Active Findings | The number of Active findings with medium severity on the last day of the set date range. |
| Low Active Findings | The number of Active findings with low severity on the last day of the set date range. |
| Info Active Findings | The number of Active findings with info severity on the last day of the set date range. |
| Risk Mass | The sum of all severity scores of the Active findings associated with an entity (ticket or asset). |

## Asset Measurements

The following table shows information about asset measurements:

| **Name** | **Description** |
| --- | --- |
| Total Assets | The total number of assets in the set date range. |
| Total Active Assets | The number of Active assets in the set date range. This measurement only counts assets that were active at some point in the set date range, not prior. |
| Vulnerable Assets | The number of assets linked to Active findings on the last day of the set date range. This measurement looks at the Active findings on the last day of the set date range, and then counts the assets linked to them. |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/understanding-zscaler-easm-capabilities","lastmod":"2026-05-22T07:06Z","nid":"1538682"} -->
## Understanding Zscaler EASM Capabilities

- Source: https://help.zscaler.com/uvm/understanding-zscaler-easm-capabilities
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > External Attack Surface Management for UVM > Understanding Zscaler EASM Capabilities
- Last modified: 2026-05-22T07:06Z
- Summary: Information on Zscaler's External Attack Surface Management (EASM) capabilities—features, benefits, and use cases for securing internet-facing assets—built into the Zscaler SecOps platform within AEM and UVM apps.

In the modern digital landscape, organizations deal with increasingly complex external attack surfaces due to rapid cloud adoption, the proliferation of shadow IT, and the continuous evolution of cyber threats. In addition, as organizations grow through cloud migration and acquisitions, they often inherit invisible risk in the form of shadow IT and forgotten legacy systems. These unknown or unmonitored assets often lack critical security updates, leaving organizations with security gaps that are frequently exploited.

Without a unified perspective of their attack surface, security teams are forced to deal with fragmented visibility and critical blind spots across internet-facing applications, legacy services, remote access systems, shadow IT, and more. Zscaler eliminates this fragmentation by natively integrating External Attack Surface Management (EASM) into the Asset Exposure Management (AEM) and Unified Vulnerability Management (UVM) solutions offered on the Zscaler Security Operations (SecOps) platform. This unification provides security teams with a single "golden record" of all internet-facing assets, ensuring that every vulnerability is identified, prioritized, and remediated within a unified inventory.

External Attack Surface Management refers to the continuous discovery, inventory, classification, and monitoring of an organization's internet-exposed assets to identify, evaluate, and remediate risk exposures. Zscaler's EASM capabilities offer automated discovery and scanning to map previously unknown assets, analyze their internet exposure, and detect associated vulnerabilities and misconfigurations. It employs a multi-layered discovery approach to comprehensively map an organization's internet-exposed assets using various discovery methods and data sources, including WHOIS reverse lookup, ICANN regex analysis, DNS record lookup, web content analysis, certificate transparency logs (CTLogs), GitHub repository scanning, Nuclei patterns, certificate analysis, LLM subnet and IP inferencing, and more.

When assets are identified, the SecOps platform scans for a wide range of security risks associated with the assets, including unpatched vulnerabilities, misconfigurations, critical exposures, lookalike and phishing domains, outdated certificates, etc. By integrating EASM capabilities with AEM and UVM, the SecOps platform offers a comprehensive visibility of scanned assets and findings, management of discovered assets using AEM's policy engine to cover security and business policies, and end-to-end capabilities to minimize risk exposure using UVM, helping organizations identify and mitigate vulnerabilities before they can be exploited by malicious actors.

Built into the SecOps platform, EASM capabilities leverage and benefit from Zscaler's data fabric for security that centralizes and transforms disparate security data. EASM asset data undergoes the data fabric's processing, such as harmonizing, deduplication, and unification, to lead to more accurate, contextualized, and enriched security insights. To learn more, see [What Is Zscaler Security Operations?](https://help.zscaler.com/uvm/what-zscaler-security-operations)

## Key Features and Benefits

The key features and benefits offered by EASM capabilities for managing and securing your external attack surface include:

- **Unified Asset Intelligence**: Unlike standalone tools, EASM capabilities are natively integrated into the Zscaler Exposure Management platform. This allows organizations to build a unified, centralized inventory with maximum coverage by correlating data from subsidiaries, M&A activities, and shadow IT with their existing security stack for continuous, silo-free visibility.
- **Enhanced CMDB**: Leverage the AEM policy framework to identify and close security gaps with discovered assets, including the ability to add missing assets to your Configuration Management Database (CMDB).
- **Enhanced Discovery and Accuracy**: While traditional scanners rely on point-in-time internet snapshots and noisy banner-grabbing, Zscaler employs a multi-layered discovery engine. By feeding continuously updated exposure data into a customizable prioritization engine, security teams can filter through extensive CVE lists and focus on remediating the most critical, high-context risks.
- **Contextualized Risk Prioritization**: Leverage the platform's context-rich data to prioritize risks based on your business context and unique environment, enhancing the accuracy of risk assessment and helping plan remediation efforts.
- **Integrated Risk Remediation**: Manage vulnerabilities and misconfigurations from a centralized platform and remediate security risks by leveraging customizable severity scoring systems, automated ticket workflows, and more offered by UVM.
- **Continuous Monitoring**: The discovered assets are monitored for changes and new exposures, providing security teams visibility into their current external attack surface. This proactive approach ensures that organizations can respond swiftly to emerging threats.

## Use Cases

The following use cases highlight how EASM capabilities empower organizations in different scenarios to enhance their security posture:

- **Security Posture Management**: Zscaler Exposure Management with integrated EASM capabilities provides a unified, comprehensive view of an organization's overall attack surface with enriched data, helping security teams effectively manage their security posture and ensure that all internet-facing assets are secure and compliant.
- **M&A Diligence**: During mergers and acquisitions, organizations can assess the security posture of the target company's digital footprint, identifying any potential risks that need to be addressed.
- **Proactive Brand Protection**: Minimize financial and reputational damage by proactively identifying lookalike domains and phishing sites. With integrated registration data, the platform accelerates your ability to flag and take down phishing and impersonation websites before they impact customers.
- **Continuous Compliance Monitoring**: EASM capabilities support compliance efforts by continuously monitoring and reporting on the organization's external assets, helping meet regulatory requirements.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/using-remediation-copilot-uvm","lastmod":"2026-04-12T07:06Z","nid":"1533873"} -->
## Using Remediation Copilot in UVM

- Source: https://help.zscaler.com/uvm/using-remediation-copilot-uvm
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Remediate for UVM > Using Remediation Copilot in UVM
- Last modified: 2026-04-12T07:06Z
- Summary: How to use Remediation Copilot in UVM to assist in finding fix paths for the vulnerabilities in the ticket.

Remediation Copilot is an AI-powered assistant integrated directly into your Zscaler Unified Vulnerability Management (UVM) tickets, designed to support remediation teams with intelligent, context-aware remediation recommendations and mitigation instructions. It closes the gap between identifying a finding and successfully fixing it, providing remediation guidance based on the specific findings in the ticket, the affected assets, and your environment within your platform, even when external sources don't provide clear remediation guidance.

Remediation Copilot assists by analyzing the ticket's context to identify possible remediation paths for various types of issues, including:

- CVEs: Remediation Copilot can help you identify patch or upgrade options to address vulnerabilities, or suggest mitigation measures if fixes are unavailable. It can also highlight operational considerations (e.g., reboots for OS-level fixes) and distinguish direct vs. transitive dependencies.
- Misconfigurations: Remediation Copilot can provide recommendations on secure settings, guidance for applying configuration changes, and compensating measures if a secure setup isn't feasible immediately. Additionally, it can relate findings to relevant compliance standards (e.g., SOC 2, PCI DSS).
- Code-level Issues: Remediation Copilot can share best practices for secure coding or runtime mitigations, and suggest compensating controls for flaws like SQL injection or XSS when immediate remediation isn't viable.

To learn more, see [What Is Remediation Copilot?](https://help.zscaler.com/uvm/what-remediation-copilot), [Viewing & Managing Tickets in UVM](https://help.zscaler.com/uvm/viewing-managing-tickets-uvm), and [About Tickets](https://help.zscaler.com/uvm/about-tickets).

Account admins can remove access to Remediation Copilot by turning off AI capabilities in Account Settings. To learn more, see [Managing AI Features in the SecOps Platform](https://help.zscaler.com/uvm/managing-ai-features-secops-platform).

To use Remediation Copilot:

1. In the Zscaler Security Operations (SecOps) platform, go to **Vulnerabilities**> **Tickets**. The **Tickets**page appears.
2. Click the ticket you want to remediate.
3. Click the **Remediation Copilot**icon in the top panel of the ticket drawer. See image. The **Remediation Copilot**chat appears.
4. Select a system prompt or enter text describing what you want to remediate and any constraints (e.g., "prefer closest patch," "avoid reboot," or "maintenance window is weekends"). See image. To subsequently access the system prompts, click the **Default Prompts**icon ([Image: Default Prompts icon]) at the bottom left of the chat panel.
5. Ask follow-up questions, compare alternatives (patch vs. configuration change, upgrade vs. pin), and refine the plan until it fits your environment. If the session times out during long-running responses, click **Retry**to proceed.

After finalizing a satisfactory remediation plan, you can use the output in the following ways:

- Click the **Copy**icon in the Remediation Copilot panel to copy the remediation steps.
- Click **Summarize Insights**to generate a summary of the remediation steps discussed in the chat. See image.
- Click **Save to Fixes** to save a summarized version of the remediation plan to the ticket's **Fixes**tab. The summary is saved to the ticket's **Fixes**tab under the **AI** tab for **Fix Type**. See image. Multiple summaries can be saved to a single ticket, allowing you to capture any updates or alternative approaches. After saving your remediation summary to the ticket's **Fixes**tab, you can reference it during the remediation process, or provide a clear remediation path for others if the ticket is reassigned.

## Limited Context Mode

When a ticket includes many findings, Remediation Copilot might run in limited-context mode and not take all findings in the ticket into account. If you need full-context recommendations for a specific subset of findings, split those findings into a new ticket and run Remediation Copilot there to generate detailed fix paths. To learn more, see [Managing Manual Ticket Grouping](https://help.zscaler.com/uvm/managing-manual-ticket-grouping).

[Image: Remediation Copilot Icon in Ticket Drawer]

[Image: Remediation Copilot Chat]

[Image: Remediation Copilot Summarize Chat Insights]

[Image: Remediation Copilot Saved AI-Type Fixes on Ticket's Fixes Tab]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/viewing-findings-uvm","lastmod":"2026-09-16T10:17Z","nid":"1531067"} -->
## Viewing Findings in UVM

- Source: https://help.zscaler.com/uvm/viewing-findings-uvm
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Remediate for UVM > Viewing Findings in UVM
- Last modified: 2026-09-16T10:17Z
- Summary: How to view findings details in the Unified Vulnerability Management (UVM) app in the SecOps Platform.

Unified Vulnerability Management (UVM) findings represent vulnerabilities or misconfigurations detected on assets and linked to specific sources. Selecting a finding on the Findings page opens its drawer, where you can view detailed information. To learn more, see [About Findings](https://help.zscaler.com/uvm/about-findings-operational-view-uvm). The actions you can perform in the finding drawer depend on your user role in the UVM app. To learn more, see [Understanding System Roles](https://help.zscaler.com/uvm/understanding-system-roles) and [Creating Custom Roles](https://help.zscaler.com/uvm/creating-custom-roles).

The finding drawer can be configured by admins and might look different in your account. The information in this article refers to the default finding drawer settings. To learn more, see [Configuring Entity Drawers in UVM](https://help.zscaler.com/uvm/configuring-uvm-entity-drawers-ui-config).

To view the finding drawer:

1. Go to **Vulnerabilities**> **Findings**. See image.
2. Optionally, you can [apply filters](https://help.zscaler.com/uvm/using-filters) to refine the data and display the findings you want to view. To view the findings discovered by Zscaler's [External Attack Surface Management (EASM) capabilities](https://help.zscaler.com/uvm/understanding-zscaler-easm-capabilities), click the **Sources** filter and select **EASM Findings**. Available Finding Types
3. Click the finding you want to view. See image. A drawer appears with the following details and tabs:
  - Top Panel
  - Details
  - Vulnerability
  - Finding Evidence
4. Click **Apply Changes** after updating the finding's details, or close the drawer.

[Image: The Findings page in UVM]

[Image: The Finding drawer with details]

In the top panel of the finding drawer, you can view:

- **Title**: The finding's title as assigned by the source.
- **First Seen**: The date the finding was first detected.
- **Severity Score**: Both the original severity score and the contextualized severity score for the finding. You can manually override the score.

Additionally, you can perform the following actions:

- Copy a shareable link to the finding.
- View the finding's ID.
- Expand the finding drawer to full screen.
- Close the finding drawer.

On the **Details**tab, you can view:

- **Asset**: The related asset affected by the finding.
- **Ticket**: The related ticket that aggregated the findings.
- **Sources**: The source that reported the finding.
- **CVE ID**: If applicable, the CVE ID linked to the issue, with a direct link to the National Vulnerability Database (NVD) for further information.
- **First Seen**: The date the finding was first detected.
- **Last Seen**: The most recent date the finding was detected.
- **Is False Positive**: Indicates if the finding is a false positive. You can set this field to `True` if the finding was incorrectly identified by [EASM](https://help.zscaler.com/uvm/understanding-zscaler-easm-capabilities). This field is only available for EASM findings.
- **Description**: The description of the finding as provided by the source.
- **Score Explanation**: A detailed breakdown of the factors that contributed to the finding's severity score and how the score was calculated, including risk and mitigation criteria. To learn more, see [Understanding Severity Score](https://help.zscaler.com/uvm/understanding-severity-score).

On the **Vulnerability**tab, you can explore additional information about CVE findings, including vulnerability insights provided by related sources.

This information is only available for findings ingested using [Zscaler's EASM capabilities](https://help.zscaler.com/uvm/understanding-zscaler-easm-capabilities).

On the **Finding Evidence** tab, you can view:

- **Scan Output**: The complete output of the scan that was used to identify the finding. This section is labeled differently for assets depending on the type of scan performed (e.g., **HTTP Response**, **Nmap Response**, and **Certificate Response**).
- **Match Evidence**: The specific portions of the scan results that attest to the finding. This information provides attestation of detected findings and enables organizations to self-validate their findings.

- **CVE**: Includes vulnerabilities detected on assets, such as CVEs, commonly exploited CVEs, and vulnerabilities supported by [Threat Intelligence (TI) decoys in Zscaler Deception](https://help.zscaler.com/deception/about-threat-intelligence-decoys).
- **Misconfig**: Includes various misconfigurations and exposures detected on assets, including:
  - Exposed VPN appliances
  - Exposed sensitive services
  - Revealing hostnames
  - Non-default or unknown open ports
  - Expired domain registrations
  - Domains with registration expiring within 30 days
  - Expired SSL/TLS certificates
  - Outdated SSL/TLS versions
  - Self-signed certificates
  - SSL/TLS certificates expiring within 30 days
  - HTTP using insecure header
  - HTTP missing common security header
  - Dangling DNS records
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/viewing-managing-assets-uvm","lastmod":"2026-11-18T01:47Z","nid":"1531065"} -->
## Viewing & Managing Assets in UVM

- Source: https://help.zscaler.com/uvm/viewing-managing-assets-uvm
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Remediate for UVM > Viewing & Managing Assets in UVM
- Last modified: 2026-11-18T01:47Z
- Summary: How to view and manage asset details in the Unified Vulnerability Management (UVM) application in the SecOps Platform.

A Unified Vulnerability Management (UVM) asset represents a single asset in your environment, unified (i.e., merged) and enriched with information from multiple sources. Selecting an asset on the Assets page opens its drawer, where you can view detailed information and perform multiple actions for the asset. To learn more, see [About Assets in UVM](https://help.zscaler.com/uvm/about-assets-uvm).

The actions you can perform in the asset drawer depend on your user role in UVM. To learn more, see [Understanding System Roles](https://help.zscaler.com/unified/understanding-system-roles) and [Creating Custom Roles](https://help.zscaler.com/unified/creating-custom-roles).

The asset drawer can be configured by admins and might look different in your account. The information provided in this article refers to the default asset drawer settings. To learn more, see [Configuring Entity Drawers](https://help.zscaler.com/unified/configuring-entity-drawers).

To view the asset drawer:

1. In the [Agentic SecOps Platform Admin Portal](https://help.zscaler.com/unified/signing-security-operations-platform-admin-portal#navigating-secops-platform), click **Vulnerabilities**.
2. In the left-side navigation, click **Assets**. See image. You can [apply filters](https://help.zscaler.com/unified/using-filters) to refine the data and display the assets you want to view. To view the assets discovered by Zscaler's [External Attack Surface Management (EASM) capabilities](https://help.zscaler.com/uvm/understanding-zscaler-easm-capabilities), click the **Sources** filter and select **EASM Assets**. Available Asset Types
3. Click the asset you want to view. See image. A drawer appears with the following details and tabs:
  - Top Panel
  - Details
  - Asset Merging
  - Findings
  - Child Resources
  - Tickets
4. Click **Apply Changes** after making changes to the asset, or close the drawer.

In the top panel of the asset drawer, you can view:

- **Name**: The name of the asset.
- **First Seen**: The asset's first seen date.

Additionally, you can perform the following actions:

- Copy a shareable link to the asset you're viewing.
- View the asset ID.
- Expand the asset's drawer to full screen.
- Close the asset drawer.
- View the asset's severity level and severity score. By default, it reflects the highest severity score among the findings detected on the asset.

On the **Details**tab, you can view:

- **Asset Type**: The classification or category that the asset belongs to, such as server, workstation, or application.
- **Sources**: The sources that the findings on the asset were detected on.
- **Assignee**: The agent or team responsible for handling the asset.
- **Is False Positive**: Indicates if the asset is a false positive. You can set this field to `True` if the asset was incorrectly identified by [EASM](https://help.zscaler.com/uvm/understanding-zscaler-easm-capabilities). This field is only available for EASM assets.
- **Risk Mass**: The asset's cumulative risk exposure, calculated by summing the severity scores of active findings for each severity level (i.e., Critical, High, Medium, Low), and rounding the result. This indicator can be used to prioritize assets with similar risk profiles.
- **Has PII Data**: Indicates whether the asset contains Personally Identifiable Information (PII), highlighting its sensitivity and compliance requirements.
- **Discovery Chain**: The asset's full discovery path, featuring the seed asset, intermediate nodes, and the current asset in a sequence, along with the services and attributes used to identify assets in each discovery hop as applicable. It enables source traceability and provides attestation of auto-attributed assets based on a seed, allowing you to self-validate your assets using the investigative trail provided. The discovery chain is only available for assets ingested using [Zscaler's EASM capabilities](https://help.zscaler.com/uvm/understanding-zscaler-easm-capabilities). When an asset is discovered in more than one way by EASM, the discovery path with the highest confidence is shown.

On the **Asset Merging**tab, you can view the original source records that the asset was merged from.

Additionally, you can perform the following actions:

- Apply filters to adjust the displayed assets by relevant attributes (e.g., filtering the original source records owner ID or first seen date).
- Adjust the displayed columns and their sorting settings. To learn more, see [Managing Table Columns](https://help.zscaler.com/unified/managing-table-columns).
- Click the **Export as CSV**icon to export the list of assets that the current asset was merged from as a CSV file.

On the **Findings**tab, you can explore the findings that were detected on the asset. To view the finding's details (e.g., descriptions and [score calculation logic](https://help.zscaler.com/uvm/configuring-severity-score-formulas)), you can either expand the finding or drill down to the finding drawer.

Additionally, you can perform the following actions:

- Apply filters to adjust the displayed findings by relevant attributes and to explore the asset's risk portfolio (e.g., filtering the findings by a particular state, title, or severity score).
- To update key finding details, select the findings and click **Update**. The fields available to update include fields that were enabled for manual override on the [Data Model](https://help.zscaler.com/unified/about-data-model-management) page.
- Click the**Export as CSV**icon to export findings on the asset to a CSV file.
- Adjust the displayed columns and their sorting settings. To learn more, see [Managing Table Columns](https://help.zscaler.com/unified/managing-table-columns).

On the **Tickets**tab, you can view all tickets related to the asset and a summary of their details, sources, status, and remediation percentage.

Additionally, you can perform the following actions:

- Apply filters to adjust the displayed tickets by relevant attributes (e.g., filtering the tickets by type, title, or severity score).
- Adjust the displayed columns and their sorting settings. To learn more, see [Managing Table Columns](https://help.zscaler.com/unified/managing-table-columns).

Clicking a ticket opens its drawer. To return to the asset drawer, click the asset name in the top-left corner of the ticket drawer.

- **Certificate**: Includes SSL/TLS certificates.
- **Domain**: Includes domains, subdomains, and hosts.
- **Edge Server**: Includes IP addresses.
- **Git Repository**: Includes GitHub repositories.

On the **Child Resources** tab, you can view the resources associated with the selected asset. This helps you understand the relationships between cloud resources and investigate related assets. For example, a virtual machine can have associated network interfaces and disks. You can view these child resources and use available filters to find specific resources.

Additionally, you can perform the following actions:

- Apply filters to adjust the displayed assets by relevant attributes (e.g., filtering the asset by child asset name).
- Adjust the displayed columns and their sorting settings. To learn more, see [Managing Table Columns](https://help.zscaler.com/unified/managing-table-columns).
- Click the **Export as CSV**icon to export the list of child assets as a CSV file.
- Select and update the child asset.
- Click the **Drilldown**icon for a child asset to view the parent asset information.

[Image: The Assets page in UVM]

[Image: The Assets drawer showing details]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/viewing-managing-tickets-uvm","lastmod":"2026-12-03T09:11Z","nid":"1531052"} -->
## Viewing & Managing Tickets in UVM

- Source: https://help.zscaler.com/uvm/viewing-managing-tickets-uvm
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Remediate for UVM > Viewing & Managing Tickets in UVM
- Last modified: 2026-12-03T09:11Z
- Summary: How to view and manage ticket details in the Unified Vulnerability Management (UVM) application in the SecOps Platform.

Unified Vulnerability Management (UVM) tickets aggregate related findings into a single work item that can be fixed as one task. Selecting a ticket on the Tickets page opens its drawer, where you can view detailed information and perform multiple actions for the ticket. To learn more, see [About Tickets](https://help.zscaler.com/uvm/about-tickets-operational-view).

The actions you can perform in the ticket drawer depend on your user role in the UVM app. To learn more, see [Understanding System Roles](https://help.zscaler.com/uvm/understanding-system-roles) and [Creating Custom Roles](https://help.zscaler.com/uvm/creating-custom-roles).

The ticket drawer can be configured by admins and might look different in your account. The information provided in this article refers to the default ticket drawer settings. To learn more, see [Configuring Entity Drawers](https://help.zscaler.com/unified/configuring-entity-drawers).

To view the ticket drawer:

1. In the [Agentic SecOps Platform Admin Portal](https://help.zscaler.com/unified/signing-security-operations-platform-admin-portal#navigating-secops-platform), go to **Vulnerabilities**.
2. In the left-side navigation, click **Tickets**. See image.
3. Click the ticket you want to view. See image. A drawer appears with the following details and tabs:
  - Top Panel
  - Details
  - Findings
  - Assets
  - Fixes
  - Related Tickets
  - Comments
  - Activity
4. Dispatch the ticket to the external work management systems (e.g., Jira) configured in your account's outegrations. To learn more, see [Creating Outegrations](https://help.zscaler.com/uvm/creating-outegrations) and [Creating & Managing Third Party Tickets](https://help.zscaler.com/uvm/creating-managing-third-party-tickets).
5. Click **Apply Changes** after making changes to the ticket.

In the top panel of the ticket drawer, you can view:

- **Title**: The ticket title is set by your account's grouping rules.
- **First Seen**: The ticket's first seen date reflects the earliest detected finding included in the ticket. The ticket creation date can differ from its first seen date due to ticket merges or changes to grouping rules.

Additionally, you can perform the following actions:

- Copy a shareable link to the ticket you're viewing.
- View the ticket ID.
- Expand the ticket's drawer to full screen.
- Close the ticket drawer.
- Check if the ticket is in Locked Scope, which means new findings cannot be added to it. Tickets are automatically locked when created through the findings split or ticket merge actions. A ticket might also be locked if it's linked to an external system or if an exception request was submitted for it. You can customize the conditions for locking tickets in the Ticket Workflows settings.
- Access Remediation Copilot to open an AI-powered chat for generating contextual remediation guidance and fix recommendations. To learn more, see [What Is Remediation Copilot?](https://help.zscaler.com/uvm/what-remediation-copilot) and [Using Remediation Copilot](https://help.zscaler.com/uvm/using-remediation-copilot-uvm).
- View and manually update the ticket's severity level and severity score. The score on the right is the ticket's original severity score, while the score on the left is the UVM score, which is calculated based on the configurable score settings. To learn more, see [Configuring Severity Score Formulas](https://help.zscaler.com/uvm/configuring-severity-score-formulas).
- View and manually update the ticket's status to track and manage its progress in the workflow. To learn more, see [Managing Ticket Statuses in UVM](https://help.zscaler.com/uvm/managing-ticket-status). When remediating tickets, consider the distinction between the ticket's status and state. Ticket status is either set manually by the ticket assignee or synced from an external work management system, indicating the ticket's current step in your workflow. Ticket state reflects whether the ticket contains active findings that were detected in a recent scan. The ticket state can remain active as long as it contains active findings, regardless of the ticket status.

On the **Details**tab, you can view:

- **Regenerate AI Summary icon**: Click the **Regenerate AI Summary**icon to generate an AI summary of the ticket, affected assets, and identity finding details. To enable this icon in your tenant, you must enable [AI Capabilities](https://help.zscaler.com/unified/managing-ai-capabilities-agentic-secops-platform) from the Account Settings page.
- **Request Exception**: Click **Request Exception** to submit an exception for the ticket. To learn more, see [Requesting Exceptions](https://help.zscaler.com/uvm/requesting-exceptions). See image.
- **Attachment icon**: Click the **Attachment**icon to add an attachment. Supported formats include CSV and XSLX.
- **Sources**: The sources that the findings in the ticket were detected on.
- **Assignee**: The agent or team responsible for handling the ticket. Click the field to enter a new assignee.
- **SLA**: The service level agreement (SLA) date that the ticket needs to be remediated by.
- **Risk Mass**: The ticket's cumulative risk exposure, calculated by summing the severity scores of active findings for each severity level (i.e., Critical, High, Medium, Low), and rounding the result. This indicator can be used to prioritize tickets with similar risk profiles.
- **Grouping Details**: Specifies the grouping rule and the ruleset that grouped the findings into the ticket. This can be used when investigating whether your account's grouping logic needs to be adjusted. To learn more, see [Configuring Grouping Rules](https://help.zscaler.com/uvm/configuring-grouping-rules).
- **Exception Requests**: The details of all exception requests to extend the ticket's SLA date that were submitted for the ticket. To learn more, see [Understanding Exception Requests](https://help.zscaler.com/uvm/understanding-exception-requests).

On the **Findings**tab, you can explore the findings that the ticket contains, aggregated based on the grouping rules configured in the account. For example, you can view and filter findings by the asset that they were discovered on. To learn more, see [Configuring Grouping Rules](https://help.zscaler.com/uvm/configuring-grouping-rules).

To view the finding's details (e.g., descriptions and [score calculation logic](https://help.zscaler.com/uvm/configuring-severity-score-formulas)), you can either expand the finding or drill down to the finding drawer.

Additionally, you can perform the following actions:

- Apply filters to adjust the displayed findings by relevant attributes (e.g., filtering the findings in the ticket by a particular asset).
- Select the findings that you want to split into a new ticket, and click **Split Into a New Ticket**. Splitting findings from a ticket into a new ticket can be used when you need to focus on a specific subset of findings, such as launching a targeted remediation campaign, requesting an SLA extension, assigning findings to different teams, or resolving cases where automatic grouping has incorrectly combined unrelated findings. To learn more, see [Manually Splitting Findings into New Tickets](https://help.zscaler.com/uvm/manually-splitting-findings-new-ticket).
- To update key finding details, select the findings and click **Update**. The fields available to update include fields that were enabled for manual override on the [Data Model Management](https://help.zscaler.com/unified/about-data-model-management) page.
- To export the findings in the ticket as a CSV file, click the **Export as CSV**icon.
- To adjust the displayed columns and their sorting settings, click the**Manage Table Columns** icon. To learn more, see [Managing Table Columns](https://help.zscaler.com/uvm/managing-table-columns).

On the **Assets**tab, you can explore the list of assets on which the findings in the ticket were detected. For example, you can analyze the number of findings on each of the assets in the ticket and the percentage that are remediated.

To view the asset's details in the asset drawer, hover over the asset and click the **Drill to Asset Page**icon.

Additionally, you can perform the following actions:

- Apply filters to adjust the displayed assets to focus on those relevant to your current task.
- To update asset details, select the assets and click **Update**. The fields available to update include fields that were enabled for manual override on the [Data Model Management](https://help.zscaler.com/unified/about-data-model-management) page.
- To export the assets in the ticket as a CSV file, click the **Export as CSV**icon.
- To adjust the displayed columns and their sorting settings, click the**Manage Table Columns** icon. To learn more, see [Managing Table Columns](https://help.zscaler.com/uvm/managing-table-columns).

On the **Fixes**tab, you can view the recommended fixes for the findings in the ticket. This tab is displayed depending on factors such as ticket type or available remediation insights in data sources.

The system extracts the following fix types from source data:

- KB: Microsoft KB fixes
- Version: Version updates
- Text: Fixes descriptions

You can group the fixes to optimize potential remediation strategies, to help you determine what fixes can be applied to resolve as many findings as possible.

To group fixes:

1. Click the **Settings**icon. The **Select your preferred table view** window appears.
2. Select a **Group By**option (e.g., **Component**, **Fix**, **Asset**).
3. Click **Apply**.

On the **Related Tickets**tab, you can view a list of tickets that are related to the ticket you're currently viewing.

Related tickets include:

- Tickets that were aggregated based on the same grouping rule as the locked ticket.
- Tickets that were split from the current ticket.
- Tickets that the current ticket were split from.

On the **Comments**tab, you can add, delete, or edit comments to collaborate, inquire, or share information with other users.

On the **Activity**tab, you can view the ticket's activity feed, which is the chronological record of actions performed on the ticket.

You can filter the feed by:

- **Manual**: Manual changes that were made to the ticket (e.g., manually assigning the ticket, or [splitting findings from the ticket](https://help.zscaler.com/uvm/manually-splitting-findings-new-ticket)).
- **Outegrations Actions**: Changes performed on the ticket as a result of a two-way sync with a third-party ticket (e.g., creating a Jira issue, updating the ticket's status based on a linked ServiceNow ticket).
- **System Actions**: Automatic actions performed by the system (e.g., newly discovered findings added to the ticket).

[Image: The Tickets page in UVM]

[Image: Ticket drawer with details]

[Image: Request Exception window]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/viewing-overview-dashboard","lastmod":"2026-08-31T02:36Z","nid":"1540139"} -->
## Viewing the Overview Dashboard

- Source: https://help.zscaler.com/uvm/viewing-overview-dashboard
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Analyze for UVM > Viewing the Overview Dashboard
- Last modified: 2026-08-31T02:36Z
- Summary: How to view and interpret the Overview dashboard in UVM.

The Overview dashboard provides a comprehensive view of your Unified Vulnerability Management (UVM) findings from ingestion to remediation. The dashboard demonstrates the data deduplication, normalization, and prioritization capabilities in the Agentic Security Operations Platform (SecOps Platform), allowing you to view how fragmented data points are transformed into a streamlined set of prioritized work items.

To access the dashboard in the Agentic SecOps Platform Admin Portal, go to **Vulnerabilities** > **Overview**.

The dashboard initially displays a recent snapshot of your data while it loads the most current data.

See image.

You can adjust the data displayed in the dashboard by using the filters at the top of the page. To learn more, see [Using Filters](https://help.zscaler.com/unified/using-filters). You can save the adjusted view to return to without reapplying the filters each time. To learn more, see [Creating & Managing Saved Views](https://help.zscaler.com/unified/creating-managing-saved-views).

## Tracking Discovery to Prioritization

The primary view of the dashboard demonstrates the transition of high-volume findings from their raw source state to their final, prioritized, grouped state in tickets. Tracking from left to right, this visualization illustrates how the platform refines fragmented data into an actionable workload based on your defined business context.

See image.

### Source Findings and Assets

On the left, the dashboard displays source findings and source assets for each of the [data sources configured in your account](https://help.zscaler.com/unified/creating-data-sources) (e.g., Qualys, CrowdStrike, ServiceNow), after mapping but before unification.

- Findings: The total number of findings reported by a specific source.
- Assets: The number of assets that the source is reporting on.

See image.

### Unified Findings

As you trace the flow toward the right, the source data is aggregated into the Findings node. The number of findings displayed in this node reflects the findings after they have been processed by the platform's [unification](https://help.zscaler.com/unified/what-data-unification). UVM identifies when multiple different sources report the same vulnerability on the same machine and merges them into a single, unified record. Thus, you might see a lower number in the central Findings node than the sum of all raw source findings on the left. This provides you with an accurate count of unique findings in your environment without the duplication of overlapping scanner reports.

The trend arrow indicates the percentage of increased or decreased deduplicated findings in the past 30 days.

See image.

### Findings Grouping to Tickets

The flow continues from the Findings node to the Tickets node, including the findings to tickets ratio. The ratio represents the [grouping](https://help.zscaler.com/uvm/configuring-grouping-rules) of findings into actionable work items, illustrating the platform's ability to group related findings into a single ticket. The ratio between findings and tickets reflects the efficiency of your grouping logic. For example, a single ticket might group 50 different findings found on a single software component into one ticket, allowing a developer to address all 50 findings in a single work item.

See image.

### Tickets by Severity

On the right, the tickets are broken down by severity (Critical, High, Medium, Low). This distribution reflects the ticket [severity](https://help.zscaler.com/uvm/configuring-severity-categories) distribution in your account. UVM takes the base severity provided by the scanner and adjusts it based on your specific business context, such as whether the asset is a Crown Jewel or if mitigating controls are present, to ensure that your team focuses on the highest true risk first.

The Mean Time to Remediate (MTTR) measurement shows the average number of days it takes for a ticket to move from opened to resolved.

See image.

## Tracking Operational Health

The tiles at the bottom of the dashboard provide key performance indicators (KPIs) that allow you to monitor the effectiveness of your remediation program and identify process bottlenecks.

See image.

### Vulnerable Assets

The Vulnerable Assets tile displays the total number of unique, unified assets in your environment that have at least one active finding. This represents the actual footprint of your exposure and helps you understand how many physical or virtual machines require attention in your security landscape.

### Total Unique CVE

The Total Unique CVE tile counts the number of distinct Common Vulnerabilities and Exposures (CVE) identifiers currently active across your environment. This helps understand the diversity of your risk. A high number of unique CVEs suggests a wide range of different software issues, whereas a low number of CVEs paired with a high number of findings suggests a few specific vulnerabilities are widespread across your entire organization.

### % Assigned Tickets

The % Assigned Tickets tile tracks how many currently active tickets have been assigned to a specific owner or remediation team. A low assignment percentage indicates that tickets are being created but are sitting in an unassigned queue. You can automate assignment with [data unification](https://help.zscaler.com/unified/what-data-unification) rules.

### % Third-Party Tickets

The % Third-Party Tickets tile represents the percentage of tickets that have been dispatched to an external work management system using [outegrations](https://help.zscaler.com/unified/creating-outegrations) (e.g., Jira or ServiceNow). A high percentage indicates a healthy, automated integration where security insights are being pushed directly into the existing workflows of your IT and development teams.

[Image: Vulnerabilities Overview dashboard]

[Image: Overview dashboard central view]

[Image: Raw source Findings and Assets]

[Image: Overview dashboard Findings node]

[Image: Finding to Tickets ratio and Total Tickets]

[Image: Tickets broken down by severity]

[Image: Overview dashboard tiles]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/viewing-remediation-history-dashboard","lastmod":"2025-11-20T21:04Z","nid":"1527771"} -->
## Viewing the Remediation History Dashboard

- Source: https://help.zscaler.com/uvm/viewing-remediation-history-dashboard
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Analyze for UVM > Viewing the Remediation History Dashboard
- Last modified: 2025-11-20T21:04Z
- Summary: Viewing data on the Remediation History dashboard in the Vulnerabilities app.

The Vulnerabilities application in the Zscaler Security Operations (SecOps) platform features a Remediation History dashboard that provides insights into remediation efficiency, service level agreement (SLA) compliance, and the overall count and trend of tickets across statuses, teams, and severity levels. The historical data provided by the dashboard helps identify patterns in your remediation efforts, such as trends in fixing vulnerabilities, defects, or other issues.

To view the Remediation History dashboard, go to Vulnerabilities > Remediation History.

The data displayed on the dashboard is based on the selected view and the set filters.

- Dashboard filter: Refine and customize the dashboard data to focus on the remediation details that are most relevant for analysis.
- Date filter: Filter the chart by date and time to view data within the specified time frame and at the chosen level of detail, enabling you to identify trends, anomalies, and changes over time.
- Saved views: Save the dashboard with frequently used filters as a saved view to switch between different data scopes. Saved views help to track and compare changes over time, allowing you to revisit specific remediation inquiries and share insights with team members.

You can also Export the dashboard as a PDF by clicking the Export icon at the top of the dashboard.

[Image: Export the dashboard data as a PDF]

## Understanding Ticket Status and Ticket State

To understand the impact of historical data, it is important to know the critical difference between ticket status and ticket state.

- Ticket status: The status of a ticket is configured during account setup to reflect your organization's ticket remediation workflow. A ticket's status is set either manually by the ticket assignee or synced from an external case management system, indicating the ticket's current status in your workflow.
- Ticket state: The state of a ticket is an attribute that reflects whether the ticket contains active findings detected in a recent scan. The ticket state can remain active as long as it has active findings that need to be addressed, regardless of its actively set status.

This nuance enables you to monitor and differentiate a ticket's remediation progress based on its stage in your designed workflow, while still maintaining visibility into whether the findings it contains continue to be detected by your scanners (useful for identifying tickets that are Closed yet remain Active).

In the dashboard charts explained in the following sections, ticket measurement titles that include Open refer to ticket status, while those that include Active refer to ticket state.

## Top Panel Tiles

The tiles in the top panel provide an overview of open tickets categorized by severity score. This data does not reflect any historical data, and is not affected by the time filter. Each tile shows the current number of open tickets in your account based on severity level (e.g., Critical, High, Medium, Low, etc.) along with the sum of active findings associated with these tickets (active or inactive).

[Image: Open tickets categorized by severity score]

## Key Metrics Over Time

This chart offers insights into performance trends, allowing you to monitor improvements in metrics like MTTR and open tickets exceeding SLA over time. The chart data helps identify specific issues within the remediation process, enabling you to pinpoint areas for improvement and ensure a more efficient workflow that meets SLA targets.

[Image: Insights on performance trends]

The following metric measurements are displayed on the Key Metrics Over Time chart. Open tickets here refer to tickets that were in a status bucket but not tagged as Closed.

- Total Open Tickets: The number of tickets that were open at some point during the specified time period (regardless of their state).
- Active Tickets (Open): The number of open tickets that were set as Active at some point during the specified time period.
- Total Tickets Over SLA: The number of open tickets that are past their SLA date at some point during the specified time period (can be Active or Inactive).
  - For open tickets (i.e., not in the Closed status bucket), over SLA is considered when the set date range is after the set SLA for the ticket.
  - For Closed tickets (i.e., in the Closed status bucket), over SLA is considered when the date on which the ticket was closed was after the set SLA date.
- % Open Tickets Over SLA: The percentage of open tickets that were past their SLA date at some point during the specified time period, relative to the total number of tickets.

To add more metrics, click the **+**icon at the top of the chart.

The selection of measurements is limited to 8 metrics.

## Active Tickets Progress Over Time

This chart can reveal trends of discovered versus remediated findings across various severity levels. This is helpful for evaluating the effectiveness of your remediation efforts, highlighting how well your organization addresses emerging vulnerabilities over time.

The measurement displayed in this chart is Total Active Tickets, and represents the sum of Active tickets of any status (including Closed) based on severity level (e.g., Critical) over the time set in the time filter.

[Image: Active tickets of any status based on severity level]

## Open Tickets by Current Status

This chart shows the sum of open tickets (Active and Inactive) based on status buckets. You can hover over each status bar to view additional details based on sub-statuses in each bucket.

As this chart displays only open tickets, status buckets tagged as Closed in your ticket status settings aren't displayed. Status buckets without any associated tickets aren't displayed in this chart.

[Image: Open tickets based on status buckets]

## Analyze Remediation Work

This chart offers a comprehensive comparison of teams based on their efficiency and SLA compliance in vulnerability management efforts. It helps analyze each team's performance, and identify strengths and specific areas for improvement in their workflow processes.

The chart displays the following details:

- % Total Tickets Over SLA: The percentage of tickets that were over SLA at some point during the specified time period, relative to the total number of tickets, regardless of their status (Open or Closed).
- Total Tickets Over SLA: The number of active or inactive tickets that are over their SLA date at some point during the specified time period.
- Total Open Tickets: The sum of active and inactive tickets that were not in the Closed status bucket at some point during the specified time period.

[Image: Compare teams on efficiency and SLA compliance]

You can click the **By**drop-down menu and select an option based on how you want the data to be displayed. By default, the chart displays data based on the assignee.

[Image: Select an option from the drop-down menu to filter the data]

To add measurements to this chart, click the **+**icon. In addition to the option to export the entire dashboard as a PDF, you can also export this chart as a CSV by clicking the Export icon.

[Image: Additional measures to analyze]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/viewing-risk-dashboard","lastmod":"2025-11-20T21:02Z","nid":"1527776"} -->
## Viewing the Risk Dashboard

- Source: https://help.zscaler.com/uvm/viewing-risk-dashboard
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Analyze for UVM > Viewing the Risk Dashboard
- Last modified: 2025-11-20T21:02Z
- Summary: Understanding components of the Risk dashboard in the Vulnerabilities app.

The Vulnerabilities application in the Zscaler Security Operations (SecOps) platform features a Risk dashboard that displays charts providing high-level insights into your organization's vulnerability-related risk. Risk is measured by analyzing the severity scores of your organization's vulnerabilities. The Risk dashboard leverages the historical data of your account and helps identify trends, assess the effectiveness of remediation efforts, and prioritize risk management strategies.

To view the Risk dashboard, go to Vulnerabilities > Risk.

The data displayed on the dashboard is based on the selected view and the set filters.

- Dashboard filter: Refine and customize the dashboard data to view the most relevant vulnerability-related risk details.
- Saved views: Save the dashboard with frequently used filters as a saved view to switch between different data scopes. This enables you to revisit specific historical data and share insights with team members.

You can export the dashboard as a PDF by clicking the Export icon at the top right of the dashboard.

[Image: Export the dashboard as a PDF]

## Risk Scoring Method

Risk score is determined by the severity scores of active findings typically associated with an entity (e.g., [Assets](https://help.zscaler.com/uvm/about-assets-operational-view-uvm)) in your account.

There are three methods for risk score calculation:

- AVG Risk: Calculates the average severity score of findings associated with the entity. This is useful for analytical comparisons and trend measurement to reveal risk fluctuations and assess the effectiveness of remediation efforts.
- Max Risk: Returns the highest severity score related to the entity. This helps in viewing a stable measure of maximum risk exposure, ensuring that significant vulnerabilities are prioritized and addressed efficiently.
- Risk Mass: Calculates the sum of all severity scores of the active findings associated with the entity. This helps in gaining further insights into cumulative risk exposure. This facilitates effective prioritization of entities with similar risk profiles and enhances overall risk management strategies.

The risk scoring methods complement one another, and toggling between them provides a comprehensive view of risk from multiple perspectives. You canselect your preferred method from the Risk Scoring Method drop-down menu at the top right of the dashboard.

[Image: Methods used for risk score calculation]

The following example charts in this article show the AVG Risk method.

## Overall Risk

This tile shows the average severity score of active findings in your account. This is useful for evaluating the trend in your organization's overall security posture. For example, if the average severity score is currently 5.58, up from 5.57 last month, your risk is indicated as trending up by 0.1%.

[Image: Average severity score of active findings]

## Key Metrics Over Time

This chart shows the historical data over the last 6 months. The default measurement shown in the following chart is Active Findings, which displays the total number of all active findings at the end of each month over the past 6 months. This chart can be used to pinpoint specific months with a significant increase or decrease in the number of active findings, indicating the effectiveness of remediation efforts or the impact of new findings introduced during specific periods.

[Image: Historical data over the last 6 months]

You can add up to two measurements to the chart at a time by clicking the **+** icon.

## Findings by Source Names

This chart shows the number of active findings and their risk score based on sources with the highest count of active findings, and all other sources grouped as others.

[Image: Active findings and Risk Score based on source names]

You can click any of the slices on the chart (except Others) to filter all other charts in the dashboard by this value. This action adds a Slicer filter in the top-right corner of the selected chart and all other charts on the dashboard. Deselecting the selected slice returns the dashboard to the default view.

[Image: Slicer filter to filter all other charts in the dashboard by this value]

## Findings by Asset Type

This chart shows the number of active findings and their risk score based on assets with the highest count of active findings, and all other sources grouped as others.

[Image: Active Findings and Risk Score based on assets]

You can click any of the slices on the chart (except Others) to filter all other charts in the dashboard by this value. This action adds a Slicer filter in the top-right corner of the selected chart and all other charts on the dashboard. Deselecting the selected slice returns the dashboard to the default view.

[Image: Filter the pie chart based on a value]

[Image: Filter tag displayed on all the charts in the dashboard]

## Tile Widgets

The Risk dashboard includes the following widgets.

### Active Findings

This widget displays the number of active findings in your account.

[Image: Number of active findings in your account]

### Vulnerable Assets

The number in this widget represents the count of active assets that contain active findings. An increasing number of vulnerable assets can signal a growing vulnerability exposure.

[Image: Number of vulnerable assets with active findings]

### Findings - Last Week

This widget helps track the number of discovered and undetected findings.

#### Discovered

The number of findings thatbecame active in the last 7 days and are active currently. These findings were either redetected by the scanners or discovered for the first time.

#### Undetected

The number of findings that were active and undetected in the last 7 days.

[Image: Number of active findings that were discovered and those that were undetected]

### Unique CVEs

The number in this widget represents the count of unique CVEs linked to your active findings. It helps indicate the expected complexity of remediation efforts. Fewer unique CVEs suggest simpler and more efficient remediation.

[Image: Number of unique CVEs linked to active findings]

## Number of Assets by Risk Score

This chart displays the number of assets across your account based on risk score ranges.

[Image: Number of assets in your account based on their associated risk score]

## Risk Severity By

The charts in this section represent risk scattered across your organization's assets over time.

### Overview Chart

This chart displays the number of assets and the associated risk score based on the value you select from the Risk Severity drop-down menu. For example, selecting Application Source ID displays the number of assets linked to each application source and the associated risk score. If you click a specific application source ID in the left pane, it filters the chart accordingly.

[Image: Number of assets and the associated Risk Score based on the selected value]

### Risk Severity Over Time

This chart provides insights into the findings' severity category, which make up each of the data points displayed as a scatter plot in the Overview chart over the last 6 months. For example, by selecting a specific application source ID in the scatter plot, you can examine the number of assets and findings linked to it over time. This helps visualize any significant changes and trends in risk exposure.

[Image: Severity category of the findings over the last 6 months]

Hovering over a specific bar shows a breakdown of the risk score by findings' severity categories.

[Image: Breakdown of the risk severity for the selected data point]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/uvm/what-remediation-copilot","lastmod":"2026-04-12T07:06Z","nid":"1533882"} -->
## What Is Remediation Copilot?

- Source: https://help.zscaler.com/uvm/what-remediation-copilot
- Product: Unified Vulnerability Management (UVM)
- Path: Unified Vulnerability Management (UVM) Help > Remediate for UVM > What Is Remediation Copilot?
- Last modified: 2026-04-12T07:06Z
- Summary: Information about Remediation Copilot in the UVM app.

Remediation Copilot is an AI-powered assistant integrated into Zscaler Unified Vulnerability Management (UVM) tickets. It provides intelligent, context-aware mitigation recommendations and ready-to-use instructions based on the specific finding, affected assets, and your environment. Remediation Copilot helps close the gap between detection and resolution, including cases where external sources do not provide clear remediation paths.

Remediation Copilot is accessed from the ticket drawer. Previously saved chats appear in the ticket's Fixes tab.

See image.

To learn more, see [Using Remediation Copilot in UVM](https://help.zscaler.com/uvm/using-remediation-copilot-uvm) and[Viewing & Managing Tickets in UVM](https://help.zscaler.com/uvm/viewing-managing-tickets-uvm).

## Key Features and Benefits

Remediation Copilot provides the following features and benefits:

- Contextual Remediation: Guidance is tailored to asset type and deployment (e.g., container images, Kubernetes workloads, virtual machines, or serverless functions). Instructions include commands, configuration changes, and validation checks where applicable.
- Interactive Recommendations: Users can ask questions and iteratively refine fix paths directly in the ticket via an AI chat.
- Gap Coverage When Fix Data Is Missing: When vendor advisories or connected sources do not provide a fix, Remediation Copilot suggests mitigations or workarounds and notes assumptions or risks.
- Fix Preservation: Users can save a summary of the agreed remediation steps to the ticket's Fixes tab for traceability, handoffs, and audits.

## How Remediation Copilot Works

Remediation Copilot uses the ticket's context (grouped findings, asset details, environment data) to generate remediation paths and instructions. Recommendations adapt to constraints users share in the chat (e.g., minimal disruption, closest patch version, vendor-recommended targets).

Example use cases that Remediation Copilot can assist with include:

- Remediating CVEs: Remediation Copilot can produce patch or upgrade targets tailored to the asset and runtime. When fixes are unavailable, Remediation Copilot can provide mitigation recommendations.
- Addressing Misconfigurations: Remediation Copilot can identify current vs. recommended secure settings, provide exact configuration changes, and offer compensating controls if secure configuration cannot be applied.
- Addressing Code-Level Issues: Remediation Copilot can share secure coding practices and compensating measures when source code is not available, or suggest runtime or dependency-level actions where relevant.

Remediation Copilot only provides guidance; it does not apply changes. You must review and test instructions in your environment before implementing them. Recommendations depend on the data available in the ticket and your environment, so more context yields more precise instructions.

## Privacy and Consent

Remediation Copilot operates within Zscaler services, and data shared with it is not transmitted to external third parties. Some ticket fields might contain sensitive information, so users should review content before submitting it. By using the assistant, users consent to sharing the information they enter for generating remediation guidance and remain responsible for the data they choose to provide. Where possible, the system strips personally identifiable information (PII) before processing. To learn more about Zscaler's privacy practices and AI data handling, see [Acceptable Use Policy](https://help.zscaler.com/legal/acceptable-use-policy).

Use of AI-powered features in the Zscaler Security Operations (SecOps) platform is optional. Availability is controlled via admin opt-in in your account. To learn more, see [Managing AI Capabilities in the SecOps Platform](https://help.zscaler.com/uvm/managing-ai-capabilities-secops-platform).

[Image: Remediation Copilot Chat and Fixes Tab]
<!-- /ZS-ARTICLE -->
