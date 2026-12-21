# Zscaler Help — Zero Trust Browser (part 1)

Source: https://help.zscaler.com / help.zscaler.com
Generated: 2026-12-21 09:35 UTC
Articles in this file: 67

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/about-isolation-banner-notifications-internet-and-saas","lastmod":"2026-12-07T20:06Z","nid":"1539922"} -->
## About Isolation Banner Notifications for Internet & SaaS

- Source: https://help.zscaler.com/zero-trust-browser/about-isolation-banner-notifications-internet-and-saas
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Banner Notifications > Internet & SaaS Banner Notifications > About Isolation Banner Notifications for Internet & SaaS
- Last modified: 2026-12-07T20:06Z
- Summary: Information about end-user banner notifications for Zero Trust Browser in Internet & SaaS.

When a user in your organization enters an isolated session, a notification appears to them in the web browser. This end-user notification can be customized to align with an organization's look and feel.

The notification banners are assigned per isolation profile. To learn more, see [About Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/about-isolation-profiles-for-internet-and-saas) and [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas).

Admins can manage custom banner themes for the end-user notification that appears when a user in their organization enters isolation. They can [create](https://help.zscaler.com/zero-trust-browser/adding-banner-theme-isolation-end-user-notification-internet-and-saas) and [edit](https://help.zscaler.com/zero-trust-browser/editing-banner-theme-isolation-end-user-notification-internet-and-saas) as many custom themes as they want, and [delete](https://help.zscaler.com/zero-trust-browser/deleting-banner-theme-isolation-end-user-notification-internet-and-saas) any that are not the default theme.

## About the Isolation Banners Page

On the Isolation Banners page (Zero Trust Browser > Browser Isolation Internet Access > Isolation Profile & Banner > Isolation Banner), you can do the following:

1. Search for an isolation banner.
2. [Add an isolation banner](https://help.zscaler.com/zero-trust-browser/adding-banner-theme-isolation-end-user-notification-internet-and-saas).
3. Show or hide available columns in the table.
4. View existing isolation banners.
5. [Edit an isolation banner](https://help.zscaler.com/zero-trust-browser/editing-banner-theme-isolation-end-user-notification-internet-and-saas).
6. [Delete an isolation banner.](https://help.zscaler.com/zero-trust-browser/deleting-banner-theme-isolation-end-user-notification-internet-and-saas)
7. Go to the [Isolation Profiles](https://help.zscaler.com/zero-trust-browser/about-isolation-profiles-for-internet-and-saas)page.

[Image: The Isolation Banner page and list of banners]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/about-isolation-banner-notifications-private-access","lastmod":"2026-12-07T20:06Z","nid":"1539923"} -->
## About Isolation Banner Notifications for Private Access

- Source: https://help.zscaler.com/zero-trust-browser/about-isolation-banner-notifications-private-access
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Banner Notifications > Private Access Banner Notifications > About Isolation Banner Notifications for Private Access
- Last modified: 2026-12-07T20:06Z
- Summary: Information about end-user banner notifications for Zero Trust Browser in Private Access.

When a user in your organization enters an isolated session, a notification appears to them in the web browser. This end-user notification can be customized to align with an organization's look and feel.

The notification banners are assigned per isolation profile. To learn more, see [About Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/about-isolation-profiles-private-access) and [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access).

Admins can manage custom banner themes for the end-user notification that appears when a user in their organization enters isolation. They can [create](https://help.zscaler.com/zero-trust-browser/adding-banner-theme-isolation-end-user-notification-private-access) and [edit](https://help.zscaler.com/zero-trust-browser/editing-banner-theme-isolation-end-user-notification-private-access) as many custom themes as they want, and [delete](https://help.zscaler.com/zero-trust-browser/deleting-banner-theme-isolation-end-user-notification-private-access) any that are not the default theme.

## About the Isolation Banners Page

On the Isolation Banners page (Zero Trust Browser > Browser Isolation Private Apps > Isolation Banner), you can do the following:

1. [Add an isolation banner](https://help.zscaler.com/zero-trust-browser/adding-banner-theme-isolation-end-user-notification-private-access).
2. Search for a banner.
3. Show or hide available columns in the table.
4. View existing isolation banners.
5. Click an individual isolation banner to open a drawer with its details. See image.
6. [Edit an isolation banner](https://help.zscaler.com/zero-trust-browser/editing-banner-theme-isolation-end-user-notification-private-access).
7. [Delete an isolation banner](https://help.zscaler.com/zero-trust-browser/deleting-banner-theme-isolation-end-user-notification-zpa).

[Image: The ZIA Root Certificates page.]

[Image: Click an isolation banner to open a drawer with its details]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/about-isolation-policy","lastmod":"2026-11-19T10:52Z","nid":"1547233"} -->
## About Isolation Policy

- Source: https://help.zscaler.com/zero-trust-browser/about-isolation-policy
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Policy Management > Private Access Policies > About Isolation Policy
- Last modified: 2026-11-19T10:52Z
- Summary: Information about isolation policy rules and the Isolation Policy page for Zero Trust Browser within Private Access.

Using the isolation policy for [Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/what-is-zero-trust-browser) within Private Access (ZPA), you can create rules that define when application requests are redirected to isolation. This requires having isolation enabled for your organization and creating [an isolation profile](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access) prior to setting up the isolation policy rule.

Isolation policy rules allow you to:

- Define policies to provide secure clientless access to critical applications via a containerized isolated browser on the Zscaler cloud, ensuring that the posture of a user's machine doesn't affect the related applications.
- Reduce the surface area of attacks by providing true application-level Zero Trust access to critical applications (e.g., hiding all application-level transactions between the browser and the related applications).
- Enforce data exfiltration controls by ensuring that users are unable to copy, paste, upload, or download files between their computers and the applications they are accessing.

When the user is authenticated, the session timeout value is the minimum timeout across all configured [timeout policies](https://help.zscaler.com/zpa/about-timeout-policy). After the timeout happens, the user needs to reauthenticate with Private Access to access applications via isolation.

Along with [defining an isolation policy](https://help.zscaler.com/zero-trust-browser/configuring-isolation-policies), you also must [define an access policy](https://help.zscaler.com/zpa/configuring-access-policies) for the application to be accessible from within the browser isolation environment. Application requests not directed to isolation are reviewed based on [access policies](https://help.zscaler.com/zpa/about-access-policy).

If Private Access is undergoing a maintenance period, isolation might not be available.

Isolation policy rules are comprised of two main building blocks:

- **Criteria**: These are the conditions of a policy rule. A user's application request must match all the conditions within a policy rule.
- **Boolean Operators**: These are the operands used between criteria. Isolation policy rules use AND and OR operators only.

## About the Isolation Policy Page

On the Isolation Policy page (Zero Trust Browser > Browser Isolation Private Apps > Isolation Policy), you can do the following:

1. Review the default rule. You cannot edit this rule. See image.
2. [Add a new isolation policy rule](https://help.zscaler.com/zero-trust-browser/configuring-isolation-policies).
3. Filter the information that appears in the table. By default, no filters are applied. To learn more, see [Using Tables](https://help.zscaler.com/unified/using-tables).
4. Search for an isolation policy rule.
5. [Expand the rows in the table](https://help.zscaler.com/unified/using-tables).
6. [Modify the columns displayed in the table](https://help.zscaler.com/unified/using-tables).
7. View a list of all configured isolation policy rules. For each rule, you can see:
  - **Rule Order**: The [policy evaluation order](https://help.zscaler.com/zpa/about-access-and-application-group-policies#PolicyEvalOrder) number for the rule. Private Access applies policy rules based on the order they are listed here. Change the rule order by clicking the number and manually entering in a new value.
  - **Name**: The name of the rule. The description is also displayed here, if available.
  - **Rule Action**: Indicates whether the rule is to allow or bypass isolation. When the row is expanded, it provides a visual representation of the criteria (e.g., [SAML attributes](https://help.zscaler.com/zpa/about-saml-attributes), application segments, posture profiles, etc.) and Boolean logic used within the rule.
  - **Users**: The users to which the rule applies.
  - **Applications**: The application segments to which the rule applies.
8. Edit the rule order.
9. Copy an existing isolation policy rule's criteria and use it to create a new rule.
10. [Edit an existing isolation policy rule](https://help.zscaler.com/zero-trust-browser/editing-isolation-policies).
11. Delete an isolation policy rule.
12. Display more rows or a different page of the table.

[Image: The Isolation Policy page in the Zscaler Admin Console]

[Image: The default rule for Isolation Policy]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/about-isolation-profiles-for-internet-and-saas","lastmod":"2026-11-30T12:18Z","nid":"1539920"} -->
## About Isolation Profiles for Internet & SaaS

- Source: https://help.zscaler.com/zero-trust-browser/about-isolation-profiles-for-internet-and-saas
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Internet & SaaS Profiles > About Isolation Profiles for Internet & SaaS
- Last modified: 2026-11-30T12:18Z
- Summary: Information about isolation profiles used for Zero Trust Browser in Internet & SaaS.

When creating an Internet & SaaS (ZIA) policy with the action as Isolate, you must reference an isolation profile in the policy you're creating. These profiles determine certain attributes and specifications about how the user interacts with the isolated web page, where the isolation containers are spun up, and what the isolation experience looks like to the user.

You can use [Private Access (ZPA) isolation profiles](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access) to create policies in Private Access to isolate specific web applications. To learn more, see [About Isolation Policy](https://help.zscaler.com/zpa/about-isolation-policy).

For any organization that is using Zero Trust Browser, Internet & SaaS and Private Access automatically create default isolation profiles. You can use the default isolation profiles or manually create isolation profiles to use in Internet & SaaS and Private Access policies. To learn more, see [Default Isolation Profiles for Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/default-isolation-profiles-zero-trust-browser).

For certain levels of Internet & SaaS and Zero Trust Browser integration access, admins are provided with preconfigured profiles that can only be partially edited. To learn more, see [Understanding Isolation of Miscellaneous and Unknown Category in Internet & SaaS](https://help.zscaler.com/zero-trust-browser/understanding-isolation-miscellaneous-and-unknown-category-internet-and-saas) and [Editing an Isolation Profile for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/editing-isolation-profile-internet-and-saas).

## About Isolation Profiles

On the Isolation Profiles tab (Zero Trust Browser > Browser Isolation Internet Access > Isolation Profile & Banner > Isolation Profiles), you can do the following:

1. Search for an isolation profile.
2. [Add an isolation profile](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas).
3. Customize the columns shown in the table. To learn more, see [Using Tables](https://help.zscaler.com/unified/using-tables).
4. View a list of existing isolation profiles and their details.
5. [Edit an isolation profile](https://help.zscaler.com/zero-trust-browser/editing-your-isolation-profile-internet-and-saas).
6. [Delete an isolation profile](https://help.zscaler.com/zero-trust-browser/deleting-your-isolation-profile-internet-and-saas). You cannot delete [default isolation profiles](https://help.zscaler.com/zero-trust-browser/deleting-your-isolation-profile-internet-and-saas).
7. Display more rows or a different page of the table.
8. Go to the [Isolation Banner](https://help.zscaler.com/zero-trust-browser/about-isolation-banner-notifications-internet-and-saas) tab.

[Image: Isolation Profiles for Internet & SaaS]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/about-isolation-profiles-private-access","lastmod":"2026-11-30T12:14Z","nid":"1539921"} -->
## About Isolation Profiles for Private Access

- Source: https://help.zscaler.com/zero-trust-browser/about-isolation-profiles-private-access
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Private Access Profiles > About Isolation Profiles for Private Access
- Last modified: 2026-11-30T12:14Z
- Summary: Information about isolation profiles used for Zero Trust Browser in Private Access.

To configure Zscaler Zero Trust Browser for your application, you must use a Private Access (ZPA) isolation profile. These profiles determine certain attributes and specifications of the isolation browser. They also define how the isolation browser handles web requests, as well as the level of interaction with the user's native browser. You can use isolation profiles to create policies in Private Access to isolate specific web applications. To learn more, see [About Isolation Policy](https://help.zscaler.com/zpa/about-isolation-policy) and [Configuring Isolation Policies](https://help.zscaler.com/zpa/configuring-isolation-policies).

## About the Profiles Page

On the Profiles page (Zero Trust Browser > Browser Isolation Private Apps > Isolation Profile), you can do the following:

1. [Add an isolation profile](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access).
2. Search for an isolation profile.
3. Show or hide available columns. To learn more, see [Using Tables](https://help.zscaler.com/unified/using-tables).
4. View a list of configured isolation profiles.
5. View the details for a specific isolation profile.
6. [Edit an isolation profile](https://help.zscaler.com/zero-trust-browser/editing-your-isolation-profile-private-access).
7. [Delete an isolation profile](https://help.zscaler.com/zero-trust-browser/deleting-isolation-profile-private-access).

[Image: The Private Access Profiles page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/about-root-certificates-zero-trust-browser-internet-and-saas","lastmod":"2026-11-30T12:05Z","nid":"1447286"} -->
## About Root Certificates for Zero Trust Browser in Internet & SaaS

- Source: https://help.zscaler.com/zero-trust-browser/about-root-certificates-zero-trust-browser-internet-and-saas
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Profile Certificates > Internet & SaaS Root Certificates > About Root Certificates for Zero Trust Browser in Internet & SaaS
- Last modified: 2026-11-30T12:05Z
- Summary: Information about the custom root certificates used for Zero Trust Browser with Internet & SaaS.

The isolation browser trusts all the well-known certificate authorities trusted by Chromium. In addition, Zscaler also provides administrators with the capability to upload root certificates of their choice that they want the isolated browser to trust for successful SSL communication. You can associate these uploaded certificates with the isolation profiles that are created for Internet & SaaS (ZIA). To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas).

## About the Root Certificates Page

On the Root Certificates page (Internet Access > Resources > Root Certificates), you can do the following:

1. [Add](https://help.zscaler.com/zero-trust-browser/adding-root-certificates-isolation-zia) a new root certificate.
2. Search for a root certificate.
3. Show or hide available columns. To learn more, see [Using Tables](https://help.zscaler.com/unified/using-tables).
4. View a list of existing root certificates and their details. For each root certificate, you can see:
  - **Certificate Name**: The name of the root certificate
  - **Uploaded on**: The date and time the root certificate was uploaded
  - **Expiration Date**: The expiration date of the root certificate
  - **Type**: The type of root certificate
  - **Certificate**: The option to download the root certificate
5. Download any root certificates that are not the default root certificate.
6. [Edit](https://help.zscaler.com/zero-trust-browser/editing-root-certificates-zero-trust-browser-internet-and-saas) any root certificates that are not the default root certificate.
7. [Delete](https://help.zscaler.com/zero-trust-browser/deleting-root-certificate-zero-trust-browser-internet-saas) any root certificates that are not the default root certificate.
8. View the full details for the default root certificate.

[Image: The [[variable:internet-saas] Root Certificates page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/about-root-certificates-zero-trust-browser-private-access","lastmod":"2026-11-30T11:56Z","nid":"1450586"} -->
## About Root Certificates for Zero Trust Browser in Private Access

- Source: https://help.zscaler.com/zero-trust-browser/about-root-certificates-zero-trust-browser-private-access
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Profile Certificates > Private Access Root Certificates > About Root Certificates for Zero Trust Browser in Private Access
- Last modified: 2026-11-30T11:56Z
- Summary: Information about root certificates for Zero Trust Browser in Private Access.

Root certificates allow admins to have more control over isolation profile authentication. Admins can manage root certificates for their organization and associate them with specific isolation profiles. To learn more, see [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access).

## About the Root Certificates Page

On the Root Certificates page (Zero Trust Browser > Browser Isolation Private Apps > Root Certificates), you can do the following:

1. [Add](https://help.zscaler.com/zero-trust-browser/adding-root-certificates-zero-trust-browser-private-access) a new root certificate.
2. Show or hide available columns. To learn more, see [Using Tables](https://help.zscaler.com/unified/using-tables).
3. View the list of root certificates.
4. [Edit](https://help.zscaler.com/zero-trust-browser/editing-root-certificate-zero-trust-browser-private-access) any custom root certificates that are not the default.
5. [Delete](https://help.zscaler.com/zero-trust-browser/deleting-root-certificate-zero-trust-browser-private-access) any custom root certificates that are not the default and are not associated with any isolation profile.

[Image: The Root Certificates page for Private Access]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/about-sandbox-integration-zero-trust-browser","lastmod":"2026-11-13T08:13Z","nid":"1463131"} -->
## About Sandbox Integration with Zero Trust Browser

- Source: https://help.zscaler.com/zero-trust-browser/about-sandbox-integration-zero-trust-browser
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Policy Management > Internet & SaaS Policies > About Sandbox Integration with Zero Trust Browser
- Last modified: 2026-11-13T08:13Z
- Summary: Information about Zscaler's Sandbox integration with Zscaler Zero Trust Browser (formerly Zscaler Isolation)

Sandboxing is a method of protecting your organization from file-based zero-day threats. Internet & SaaS (ZIA) provides admins with the ability to define advanced [sandbox policies](https://help.zscaler.com/zia/configuring-sandbox-policy). For example, a file with active content can be downloaded to the sandbox for analysis and only viewed or downloaded by the user if the defined policy approves it. While analyzing the file in the sandbox, based on the policy defined, Internet & SaaS can quarantine the file, so the user sees a temporary quarantine page. The analysis of the file can take anywhere between 5 and 10 minutes. If the sandbox environment determines that the file is malicious, it blocks the file download. To learn more, see [About Sandbox](https://help.zscaler.com/zia/about-sandbox) and [Configuring the Sandbox Policy](https://help.zscaler.com/zia/configuring-sandbox-policy).

With quarantine and isolate actions in the sandbox policies, files can be scanned with the additional protection of [Zero Trust Browser (formerly Isolation)](https://help.zscaler.com/zero-trust-browser/what-is-zero-trust-browser). When a user downloads a document file that meets the criteria to be sandboxed, they are redirected to an isolated browser session and can view the file in the isolated container while the sandbox analysis is in progress. After the sandbox analysis is complete, if the verdict from the sandbox is Malicious, the user can continue viewing the file in isolation, or download a flattened PDF version of the file with no active content onto the local computer. If the sandbox verdict is Benign, the user can download the original file onto their device. To learn more, see [Using Sandbox Integration with Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/using-sandbox-integration-with-zero-trust-browser).

To allow sandboxing files for isolation users, enable this feature through the isolation profile. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas).

## Sandbox & Isolation Flow

The following animated diagram illustrates the Sandbox integration with Zero Trust Browser:

1. The user makes a request to download a document via Internet & SaaS.
2. Internet & SaaS evaluates the file as a zero-day file and forwards the file to the sandbox for analysis.
3. Internet & SaaS redirects the user to an isolation browser.
4. The isolation browser downloads the document and renders it in isolation. The user can view the file in isolation.
5. The isolation browser makes an API call to the sandbox with the MD5 of the file to get a verdict.
  1. If the verdict is benign, the user is allowed to download the original file.
  2. If the verdict is malicious, the user is allowed to download a flattened version of the file in PDF format with no active content.

[Image: Sandbox integration with isolation flow diagram]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/about-zero-trust-browser-posture-profiles","lastmod":"2026-11-10T07:50Z","nid":"1547124"} -->
## About Zero Trust Browser Posture Profiles

- Source: https://help.zscaler.com/zero-trust-browser/about-zero-trust-browser-posture-profiles
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Posture Profiles > About Zero Trust Browser Posture Profiles
- Last modified: 2026-11-10T07:50Z
- Summary: Information about the Zero Trust Browser Posture Profiles page in the Zscaler Admin Console.

On the Zero Trust Browser Posture Profiles page in the Zscaler Admin Console, you can create a Zero Trust Browser Posture Profile to verify whether incoming traffic originates from Zero Trust Browser—either the Enterprise Browser or Browser Extension. You can then select and apply the posture profile when configuring isolation policy rules in Private Access (ZPA) to control application access based on whether the user is connecting via Zero Trust Browser. To learn more, see [Configuring a Zero Trust Browser Posture Profile](https://help.zscaler.com/zero-trust-browser/configuring-zero-trust-browser-posture-profile).

The Zero Trust Browser Posture Profiles page provides the following benefits and enables you to:

- Create a Zero Trust Browser Posture Profile to verify incoming traffic from the Enterprise Browser or Browser Extension.
- Edit and delete your Zero Trust Browser Posture Profile per your organization's requirements.

## About the Zero Trust Browser Posture Profiles Page

On the Zero Trust Browser Posture Profiles page (Zero Trust Browser > Browser Isolation Private Apps > Browser Posture Profiles), you can do the following:

1. [Add a posture profile](https://help.zscaler.com/zero-trust-browser/configuring-zero-trust-browser-posture-profile).
2. Customize the columns shown in the table. To learn more, see [Using Tables](https://help.zscaler.com/unified/using-tables).
3. View a list of existing posture profiles.
4. Edit a posture profile.
5. Delete a posture profile.
6. Display more rows or a different page of the table.

[Image: Zero Trust Browser Posture Profiles page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/accessing-multiple-sessions-isolation","lastmod":"2026-11-10T13:35Z","nid":"1417561"} -->
## Accessing Multiple Sessions in Isolation

- Source: https://help.zscaler.com/zero-trust-browser/accessing-multiple-sessions-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Accessing Multiple Sessions in Isolation
- Last modified: 2026-11-10T13:35Z
- Summary: Information about the capability for Zero Trust Browser users to enter multiple isolation sessions at once.

Users can access multiple active isolation sessions at a time, using multiple internet browsers or incognito windows. For example, if a user begins an isolation session in a Chrome browser window, they can start an additional isolation session for a different web page in a Firefox browser window.

To access another isolation session using the same type of browser, an incognito mode window is required. For example, if a user has a Chrome browser window open with an isolation session, opening a second Chrome browser window continues that same isolation session.

If the [Internet & SaaS (ZIA)](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) or [Private Access (ZPA)](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access) isolation profile has the Cookie Persistence setting enabled in Security Controls, then the cookies migrate from existing or previous sessions to new sessions. However, this only applies to the same browser window type. So, existing isolation sessions in Chrome browsers share cookie data with additional isolation sessions in Chrome browsers, but they cannot migrate the data to additional isolated sessions in Firefox browser windows.

There is a limit of 10 active sessions per user at a time. To learn more, see [Ranges & Limitations](https://help.zscaler.com/unified/ranges-limitations).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/accessing-network-latency-isolation","lastmod":"2026-11-06T06:28Z","nid":"1373976"} -->
## Accessing Network Latency in Isolation

- Source: https://help.zscaler.com/zero-trust-browser/accessing-network-latency-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Accessing Network Latency in Isolation
- Last modified: 2026-11-06T06:28Z
- Summary: Information about how users can access Network Latency for isolation.

If you experience latency issues during your isolation session, you can check the latency information for the isolated browser in the Network Latency window.

To view the Network Latency window for your active isolated session:

1. Click the checkmark**Zero Trust Mode** icon. To learn more, see [Using the Zero Trust Mode Menu in Native Browser Experience](https://help.zscaler.com/zero-trust-browser/using-zero-trust-mode-menu-native-browser-experience). See image.
2. Click the **Troubleshoot** icon. See image.
3. Click **View Network Latency**. See image. The **Network Latency** window appears. This window has live, real-time statistics of network latency for WebSocket and HTTP connectivity. The percentile statistics indicate the distribution of latency across pings. You can view the logs of each type of connectivity and review the following statistics: See image.
  - **Last value**: The latency of the last ping
  - **Number of pings**: The total number of pings sent
  - **Max**: The highest latency logged
  - **99%**: 99% of pings have latency that is less than or equal to the indicated value (e.g., 133 ms).
  - **75%**: 75% of pings have latency that is less than or equal to the indicated value (e.g., 96 ms).
  - **50Mean**: 50% of pings have latency that is less than or equal to the indicated value (e.g., 94 ms).
  - **Std. deviation**: The variance in latency across pings

If you notice latency statistics that are unusually high or inconsistent, you can save the information captured in the **Network Latency** window to share as a report with Zscaler Support to further diagnose the issue.

To save the Network Latency information as a report:

1. Open the **Network Latency** window.
2. Click **Export Logs**. By default, the report is saved to your device as a text file.

You can email Zscaler Support with the Network Latency report attached and note the latency issues you've experienced.

[Image: The Zero Trust Mode menu icon]

[Image: The Troubleshoot icon in the Zero Trust Mode menu]

[Image: View Network Latency in the Troubleshoot option of the Zero Trust Mode menu]

[Image: The Network Latency window]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/adding-banner-theme-isolation-end-user-notification-internet-and-saas","lastmod":"2026-12-07T20:06Z","nid":"1447376"} -->
## Adding a Banner Theme for the Isolation End-User Notification in Internet & SaaS

- Source: https://help.zscaler.com/zero-trust-browser/adding-banner-theme-isolation-end-user-notification-internet-and-saas
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Banner Notifications > Internet & SaaS Banner Notifications > Adding a Banner Theme for the Isolation End-User Notification in Internet & SaaS
- Last modified: 2026-12-07T20:06Z
- Summary: How to add a banner theme for isolation end-user notifications in Internet & SaaS.

End-user notification banner themes are assigned to individual isolation profiles for users to see a message display upon entering and isolated session. They are selected for profiles during profile configuration. To learn more, see [About Isolation Banner Notifications for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/about-isolation-banner-notifications-internet-and-saas) and [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas).

To add a banner theme:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser** > **Browser Isolation Internet Access** > **Isolation Profile & Banner**.
2. Click **Isolation Banner**.
3. On the **Isolation Banner**page, click **Add Banner**. See image. The **Add Isolation Banner**drawer opens.
4. In the **Add Isolation Banner** drawer: See image.
  1. View the **Live Preview** as you make your edits.
  2. Enter the **Theme Name**.
  3. Click **Choose File** to select the **Logo Image** in a .jpeg or .png format. The maximum file size is 100 KB.
  4. Select the **Primary Color** that displays on the banner background.
  5. Select the **Text Color.**
  6. Enable or disable **Show isolation banner**. Disabling this means the end-user notification does not appear in the isolated session for any profiles using this banner theme.
  7. Enable or disable **Persist Browser Isolation Banner**. Enabling this means the banner persists throughout the duration of the isolation session without disappearing after 15 seconds.
  8. Enter the **Notification Title**.
  9. Enter the **Notification Text**. When in mobile isolation, links added to the Notification Text are disabled by default.
5. Click **Save**.

[Image: Click Add Banner]

[Image: The Add Isolation Banner drawer]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/adding-banner-theme-isolation-end-user-notification-private-access","lastmod":"2026-12-07T20:06Z","nid":"1450606"} -->
## Adding a Banner Theme for the Isolation End-User Notification in Private Access

- Source: https://help.zscaler.com/zero-trust-browser/adding-banner-theme-isolation-end-user-notification-private-access
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Banner Notifications > Private Access Banner Notifications > Adding a Banner Theme for the Isolation End-User Notification in Private Access
- Last modified: 2026-12-07T20:06Z
- Summary: How to add a banner theme for the Isolation end-user notification in Private Access.

When a user in your organization enters an isolated session, a notification appears to them in the web browser. This end-user notification can be customized to align with an organization's look and feel.

Admins can manage custom banner themes for the end-user notification that appears when a user in their organization enters isolation. They can create and [edit](https://help.zscaler.com/zero-trust-browser/editing-banner-theme-isolation-end-user-notification-private-access) as many custom themes as they want, and [delete](https://help.zscaler.com/zero-trust-browser/deleting-banner-theme-isolation-end-user-notification-private-access) any that are not the default theme.

To add a banner theme:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser** > **Browser Isolation Private Apps** > **Isolation Banner**.
2. Click **Add Banner**. See image. The **Add Isolation Banner** drawer opens.
3. In the **Add Isolation Banner** drawer: See image.
  1. View the **Live Preview** as you make your edits.
  2. Enter the **Theme Name**.
  3. Upload a **Logo Image** in a .jpeg or .png format. The maximum file size is 100 KB.
  4. Select the **Primary Color** that displays on the banner background.
  5. Select the **Text Color.**
  6. Enable or disable **Show Welcome Notification**. Disabling this means the end-user notification does not appear in the isolated session for any profiles using this banner theme.
  7. Enable or disable **Persist Browser Isolation Banner**. Enabling this means the banner persists throughout the duration of the isolation session without disappearing after 15 seconds.
  8. Enter the **Notification Title**.
  9. Enter the **Notification Text**. When in mobile isolation, links added to the Notification Text are disabled by default.
4. Click **Save**.

[Image: The Add Banner button]

[Image: The Add Isolation Banner drawer]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/adding-root-certificates-zero-trust-browser-internet-and-saas","lastmod":"2026-11-30T12:02Z","nid":"1447291"} -->
## Adding Root Certificates for Zero Trust Browser in Internet & SaaS

- Source: https://help.zscaler.com/zero-trust-browser/adding-root-certificates-zero-trust-browser-internet-and-saas
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Profile Certificates > Internet & SaaS Root Certificates > Adding Root Certificates for Zero Trust Browser in Internet & SaaS
- Last modified: 2026-11-30T12:02Z
- Summary: How to add an Internet & SaaS root certificate for Zero Trust Browser.

The default Zscaler Root Certificate is deployed automatically as a placeholder root certificate for any new [isolation profile](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas). However, you can add your own root certificates to use for isolation profiles instead.

To add an Internet & SaaS (ZIA) root certificate:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Internet Access** > **Resources** > **Root Certificates**.
2. Click **Add Root Certificate**. See image. The **Add Root Certificate**drawer opens.
3. In the **Add Root Certificate** drawer: See image.
  - **Name**: Enter a name for the certificate.
  - **Type**: Select **Browser Isolation** from the drop-down menu.
  - **File (.pem)**: Click the **Upload** icon to select a PEM file, or drag and drop the file.
4. Click **Save**. The new root certificate appears in the page list.

You can add up to 10 root certificates for your organization. After adding them, you can [edit a root certificate](https://help.zscaler.com/zero-trust-browser/editing-root-certificates-zero-trust-browser-internet-and-saas) that is not the default and not associated with an isolation profile.

To deploy root certificates to isolation profiles, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Editing an Isolation Profile for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/editing-isolation-profile-internet-and-saas).

[Image: The Root Certificates page]

[Image: The dialog window for adding a new root certificate]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/adding-root-certificates-zero-trust-browser-private-access","lastmod":"2026-11-30T12:02Z","nid":"1450591"} -->
## Adding Root Certificates for Zero Trust Browser in Private Access

- Source: https://help.zscaler.com/zero-trust-browser/adding-root-certificates-zero-trust-browser-private-access
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Profile Certificates > Private Access Root Certificates > Adding Root Certificates for Zero Trust Browser in Private Access
- Last modified: 2026-11-30T12:02Z
- Summary: How to add root certificates for Zero Trust Browser in Private Access.

The default Zscaler Root Certificate is deployed automatically as a placeholder root certificate for any new isolation profile. However, you can create your own root certificates to use for profiles instead.

To add a root certificate:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser** > **Browser Isolation Private Apps** > **Root Certificates**.
2. Click **Add**. See image. The **Add Root Certificate**drawer opens.
3. In the **Add Root Certificate** drawer: See image.
  - **Name**: Enter a name for the certificate.
  - **Certificate**: Click the **Upload** icon to select a PEM file, or drag and drop the file.
4. Click **Save**.

The page refreshes, and the new root certificate displays in the page list.

[Image: Click Add Root Certificate]

[Image: Add Root Certificate drawer]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/bookmarking-web-pages-isolation","lastmod":"2026-09-22T21:06Z","nid":"1412801"} -->
## Bookmarking Web Pages in Isolation

- Source: https://help.zscaler.com/zero-trust-browser/bookmarking-web-pages-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Bookmarking Web Pages in Isolation
- Last modified: 2026-09-22T21:06Z
- Summary: How to bookmark web pages in isolation.

Users can access bookmarks from their original browser while in an isolated session. The URL of the bookmarked web page appears as an isolation URL in the isolated browser during the session.

The user can share these isolation URLs with other users in their organization as well as third parties.

If a user shares the bookmarked isolation URL with another user, the other user sees a redirect notice. Upon confirmation, they are redirected to the original URL that shows the non-isolated web page.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/configuring-browser-control-policy","lastmod":"2026-11-18T06:56Z","nid":"1547238"} -->
## Configuring the Browser Control Policy

- Source: https://help.zscaler.com/zero-trust-browser/configuring-browser-control-policy
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Policy Management > Internet & SaaS Policies > Configuring the Browser Control Policy
- Last modified: 2026-11-18T06:56Z
- Summary: Information on the Browser Control policy and how to enable warnings for browsers, plugins, and applications as well as block browsers and their versions.

You can define a Browser Control policy to warn users about going to the internet when they are using outdated or vulnerable browsers, plugins, and applications. To learn more and view the recommended Browser Control policy, see [Understanding the Browser Control Policy](https://help.zscaler.com/zero-trust-browser/understanding-browser-control-policy).

The Zscaler service has Secure Browsing reports that you can run to track the use of vulnerable browsers, plugins, and applications, and then modify your Browser Control policy if needed. To learn more, see [Viewing Secure Browsing Reports](https://help.zscaler.com/zero-trust-browser/viewing-secure-browsing-reports).

To configure the Browser Control policy:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to**Zero Trust Browser**> **Browser Isolation Internet Access** >**Browser Control**. The **Browser Control** page appears.
2. On the **Browser Control** page:
  1. Click **Edit**.
  2. You can configure the following sections: See image.
    - Browser Vulnerability Protection
    - Browser Blocking
3. Click **Save**and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).

**Enable Checks & User Notification**: Enable to warn users when they are using outdated or vulnerable browsers, plugins, and applications. When this feature is enabled, the following options appear:

- **How Often to Check**: Choose how frequently the service checks browsers and relevant applications. It can check **Daily**, **Monthly**, or **Weekly**.
- **Disable Notification for Browsers**:Enable to disable warnings for all browsers.
- **Disable Notification for Plugins**: Choose the plugins to exempt from warnings. You can search for plugins and choose any number of them.
- **Disable Notification for Applications**: Choose the applications to exempt from warnings. You can search for applications and choose any number of them. This feature is only applicable when you are using browser-based authentication (non-Zscaler Client Connector).

**Allow All Browsers**: Enable to allow all browsers and their respective versions access to the internet. If disabled, the following browser options appear, and you can block specific browsers and their versions:

- Chrome
- Firefox
- Microsoft Browsers
- Opera
- Safari
- Brave

[Image: Browser Control policy]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/configuring-internet-and-saas-for-zero-trust-browser","lastmod":"2026-11-06T09:47Z","nid":"1447181"} -->
## Configuring Internet & SaaS for Zero Trust Browser

- Source: https://help.zscaler.com/zero-trust-browser/configuring-internet-and-saas-for-zero-trust-browser
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Policy Management > Internet & SaaS Policies > Configuring Internet & SaaS for Zero Trust Browser
- Last modified: 2026-11-06T09:47Z
- Summary: How to configure Zero Trust Browser (formerly Zscaler Isolation) for Internet & SaaS.

Zscaler Zero Trust Browser (formerly Zscaler Isolation) provides organizations with the capability to isolate web pages and categories of web pages, as well as isolate files downloaded from these web pages in a contained, temporary browser on the Zscaler cloud. Zero Trust Browser offers complete integration with Internet & SaaS, allowing admins to granularly define what web traffic from a user should be isolated and which policies need to be applied on the isolated traffic. To learn more, see [What Is Zero Trust Browser?](https://help.zscaler.com/zero-trust-browser/what-is-zero-trust-browser)

To learn about configuring Zero Trust Browser for Private Access (ZPA), see [About Isolation Policy](https://help.zscaler.com/zpa/about-isolation-policy).

Users must first be authenticated for any traffic and web requests to be redirected to Zero Trust Browser.

This article explains how to create a new [URL filtering policy rule for Internet & SaaS](https://help.zscaler.com/zia/configuring-url-filtering-policy) to forward traffic to Zero Trust Browser.

## Prerequisites

Before you begin configuration, ensure:

- Zero Trust Browser is licensed for your organization.
- Admins use the isolation profiles to configure policies in Internet & SaaS. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Default Isolation Profiles in Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/default-isolation-profiles-zero-trust-browser).

## Creating a URL Filtering Policy Rule to Isolate Web Traffic

Users can only enable the Isolate action in a URL policy if:

- The protocol is HTTP, HTTPS, or both.
- The HTTP method is limited to CONNECT, GET, TRACE, or HEAD.
- The user agent is comprised of a minimum of one or more known browsers.

These parameters are automatically set after your organization enables Zero Trust Browser.

To create a policy:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Internet Access** > **Policy** > **URL Filtering**.
2. Click **Add Rule**. See image. The **Add Rule**page appears.
3. On the **Add Rule**page: See image.
  1. Choose URL categories and any other rule **Criteria**.
  2. For **Web Traffic**, select **Isolate**.
  3. Select a profile from the **Isolation Profile** drop-down menu.
4. Click **Save** to activate your changes.

Bandwidth Control is disabled for all traffic from the isolated browser destined to the Public Service Edges for Internet & SaaS. To learn more, see [About Bandwidth Control](https://help.zscaler.com/zia/about-bandwidth-control).

[Image: The URL Filtering Page shows the various functions and a list of existing policies]

[Image: Choose the Isolate action and Isolation Profile]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/configuring-isolation-policies","lastmod":"2026-11-19T10:53Z","nid":"1547234"} -->
## Configuring Isolation Policies

- Source: https://help.zscaler.com/zero-trust-browser/configuring-isolation-policies
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Policy Management > Private Access Policies > Configuring Isolation Policies
- Last modified: 2026-11-19T10:53Z
- Summary: How to configure an isolation policy rule for Zero Trust Browser within Private Access.

fIsolation policy rules allow you to implement controls based on [isolation profiles](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access). For a complete list of ranges and limitations for isolation policy rules, see [Ranges & Limitations](https://help.zscaler.com/unified/ranges-limitations).

To configure an access policy rule:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser**>**Browser Isolation Private Apps**>**Isolation Policy**.
2. Click **Add Rule**. The **Add Rule** page appears.
3. On the **Add Rule** page: See image.
  - For **Action**: Select **Allow Isolation** or **Bypass Isolation**.
    - **Isolation Profile**: Select an isolation profile for the rule to use for allowing isolation. This field is required for creating an isolation policy that has the **Action** set to **Allow Isolation**.
    - **Zero Trust Browser Posture Profile**: (Optional) Select a Zero Trust Browser Posture Profile to control application access based on whether the user is connecting via Zero Trust Browser. To learn more, see [Configuring a Zero Trust Browser Posture Profile](https://help.zscaler.com/zero-trust-browser/configuring-zero-trust-browser-posture-profile).
  - For **Details**:
    - **Rule Name**: Enter an isolation policy name. The name cannot contain special characters, with the exception of periods (.), hyphens (-), and underscores ( _ ).
    - **Add Description**: (Optional) Enter a description.
  - For **Criteria**:
    - **Client Types**: The **Web Browser** client type is required for isolation policy rules, and it is the only client type available. It is preselected for the rule. To learn more, [About Browser Access](https://help.zscaler.com/zpa/about-browser-access). Rules using the **Web Browser** client type cannot also use the **Client Connector Posture Profiles**, **Client Connector Trusted Networks**, or **Machine Groups** criteria.
    - **Add Criteria**: Add any of the available criteria types.
      - View the criteria.
4. Click **Add Rule**.

[Image: Add Rule window]

The **Client Connector Posture Profiles**, **Client Connector Trusted Networks**, and **Machine Groups** criteria might appear in the drop-down menu, but they are not supported with **Web Browser** client type, which is required for isolation policies.

- **Who**:
  - SAML and SCIM Attributes
  - External IAM IdPs
- **What**:
  - Applications
  - Chrome Enterprise Browser
  - Client Connector Posture Profiles
  - Client Connector Trusted Networks
  - Cloud Connector Groups
  - Machine Groups
  - Platforms

- If you are subscribed to Authentication Service for users, the **SAML and SCIM Attributes** criteria are replaced with **Session and User Attributes**. To learn more, see [What Is Authentication Service?](https://help.zscaler.com/authentication-service/what-authentication-service)
- The SAML and SCIM Attributes criteria type cannot be configured with the Cloud Connector Groups criteria type.

To use SAML or SCIM criteria:

1. Click the **Select IdP** drop-down menu and choose the identity provider (IdP) configuration you want to include in the policy rule. The IdP must be configured for **User** SSO. To learn more, see [Configuring an IdP for Single Sign-On](https://help.zscaler.com/zpa/about-idp/new#IdP_BothSSO). If you need to include multiple IdPs in the policy rule, click the **Select IdP** drop-down menu again.
2. Click an option to add the criteria to which this rule applies:

- Add SAML Attributes or Session Attributes
- Add SCIM Attributes or User Attributes
- Add SCIM Group Attributes

These criteria appear under **SAML and SCIM Attributes** > **<IdP Name>**, where **<IdP Name>** is the name of the IdP configuration you selected in step a.

See image.

In order for Private Access (ZPA) to process SAML and SCIM criteria in a rule, you must enable the **SAML Attributes for Policy** setting for SAML and the **SCIM Attributes and Groups for Policy** setting for SCIM when configuring an IdP. To learn more, see [Configuring an IdP for Single Sign-On](https://help.zscaler.com/zpa/configuring-idp-single-sign).

If you added multiple attributes or groups to the policy rule, Private Access uses an OR Boolean operator between them by default. However, you can toggle this to an AND operator by clicking it.

See image.

If the corresponding [IdP setting](https://help.zscaler.com/zpa/configuring-idp-single-sign) (**SAML Attributes for Policy**) is disabled for SAML, but the policy rule has criteria for SAML attributes, Private Access evaluates the rule differently depending on the Boolean operator between the criteria:

- **OR**: Private Access skips evaluating the criteria for SAML attributes, but continues to evaluate the criteria for SCIM attributes and SCIM groups.
- **AND**: Private Access does not evaluate this policy rule. You must remove the criteria under SAML Attributes in order for Private Access to process the policy rule.

If the corresponding [IdP setting](https://help.zscaler.com/zpa/configuring-idp-single-sign) (**SCIM Attributes and Groups for Policy**) is disabled for SCIM, but the policy rule has criteria for SCIM attributes or SCIM groups, Private Access evaluates the rule differently depending on the Boolean operator between the criteria:

- **OR**: Private Access skips evaluating the criteria for SCIM attributes and SCIM groups, but continues to evaluate the criteria for SAML attributes.
- **AND**: Private Access does not evaluate this policy rule. You must remove the criteria for SCIM attributes and SCIM groups in order for Private Access to process the policy rule.

If you selected multiple IdPs for the policy rule, Private Access uses an OR Boolean operator between them by default. However, you can toggle this to an AND operator by clicking it.

See image.

If your [IdP configuration for SSO](https://help.zscaler.com/zpa/about-idp/new#IdP_BothSSO) includes SAML attributes or SCIM attributes from multiple IdPs, Zscaler recommends that you do not use the AND Boolean operator between policy rules.

By default, the policy rule for **SAML Attributes** is set to **Any SAML Attribute**. Keep this if you want to apply the rule action to any user (i.e., the rule applies to all users, groups, departments, etc.).

Alternatively, choose a specific [SAML attribute](https://help.zscaler.com/zpa/about-saml-attributes) from the drop-down menu if you want to apply the rule action to specific users, groups, departments, etc.:

1. You can search for a specific attribute, select a listed attribute, or click the**Delete** icon to remove a selected attribute.
2. After you make a selection, enter the SAML attribute value (i.e., the users to whom the rule applies) in the text field that appears.
3. Click **More SAML Attributes** to add multiple attributes, if necessary.

If you are subscribed to Authentication Service for users, the **SAML Attributes** option is replaced with **Session Attributes**. The user attributes are populated from Authentication Service and are used for defining various sign-on policies. To learn more, see [About Attributes](https://help.zscaler.com/authentication-service/about-attributes) and [What Is Authentication Service?](https://help.zscaler.com/authentication-service/what-authentication-service)

Choose a specific SCIM attribute from the drop-down menu to apply the rule action to specific users, groups, departments, etc:

1. You can search for a specific attribute, select a listed attribute, or click the**Delete** icon to remove a selected attribute.
2. After you make a selection, select the SCIM attribute value (i.e., the users to whom the rule applies) from the drop-down menu that appears.
3. Click **More SCIM Attributes** to add multiple attributes, if necessary.

If you are subscribed to Authentication Service for users, the **SCIM Attributes** option is replaced with **User Attributes**. The group attributes are populated from Authentication Service and are used for defining various sign-on policies. To learn more, see [About Attributes](https://help.zscaler.com/authentication-service/about-attributes) and [What Is Authentication Service?](https://help.zscaler.com/authentication-service/what-authentication-service)

Choose a specific SCIM group from the drop-down menu to apply the rule action to a specific group:

1. You can search for a specific group, select a listed group, or click the**Delete** icon to remove a selected group.
2. Click **More SCIM Group Attributes** to add multiple groups, if necessary.

To use External IAM IdP, select the IdP from the drop-down menu. You can search for a specific IAM IdP, click **Select All** to apply the IdPs listed, click **Remove All** to remove all selections, or click the **Delete**icon to the right of a selected IdP to remove it from your list. There is no limit to the number you can select. Click **Cancel**to exit the drop-down menu.

This criterion is the external IdP attribute configured in Authentication Service and is only supported for IdPs created in Authentication Service.

Choose the [application segments](https://help.zscaler.com/zpa/about-applications) and [segment groups](https://help.zscaler.com/zpa/about-segment-groups) to which this rule applies:

- **Application Segments**: Click **Add Application Segments** and select [application segments that you've configured](https://help.zscaler.com/zpa/about-applications) from the drop-down menu. You can search for a specific application segment, click **Select All** to apply all applications segments, or click **Remove All** to remove all selections. There is no limit to the number you can select.

If you added multiple application segments to the policy rule, Private Access uses an OR Boolean operator between them.

Ensure that the application segments are configured for Browser Access. To learn more, see [About Browser Access](https://help.zscaler.com/zpa/about-browser-access) and [Configuring Defined Application Segments](https://help.zscaler.com/zpa/configuring-defined-application-segments).

- **Segment Groups**: Click **Add Segment Groups** and select [segment groups that you've configured](https://help.zscaler.com/zpa/about-segment-groups) from the drop-down menu. You can search for a specific segment group, click **Select All** to apply all segment groups, or click **Remove All** to remove all selections. There is no limit to the number you can select.

If you added multiple segment groups to the policy rule, Private Access uses an OR Boolean operator between them.

Enable **Chrome Enterprise Browser** to verify that users are accessing private applications via the Chrome Enterprise browser. Make sure you have configured [Chrome Enterprise Browser Connector settings](https://help.zscaler.com/zpa/configuring-chrome-enterprise-browser-connector-settings) to allow the Chrome Enterprise browser to integrate with Private Access. When enabled, you can also select a [configured Chrome posture profile](https://help.zscaler.com/zpa/about-chrome-posture-profiles) to evaluate criteria for access to private applications.

Choose the condition sets to which the rule applies. You can add up to 10 Client Connector posture profile condition sets to the rule. Click **More Posture Profiles** to include additional sets.

Each condition set can contain multiple posture profiles to enforce on a user's device. For each profile, select one of the following:

- **Verified**: Zscaler Client Connector verified the user's device against the criteria specified in the posture profile.
- **Verification Failed**: Zscaler Client Connector was unable to verify the user's device against the criteria specified in the posture profile.

Make sure you have [configured the posture profiles](https://help.zscaler.com/zscaler-client-connector/configuring-device-posture-profiles) within Zscaler Client Connector. The posture profiles you configure in Zscaler Client Connector appear in the drop-down menu, where you can search for a specific profile.

If you added multiple posture profile condition sets to the policy rule, Private Access uses an AND Boolean operator between them. Private Access evaluates each posture profile condition set individually.

See image.

If you added multiple posture profiles within a posture profile condition set, Private Access uses an OR Boolean operator between them by default. However, you can toggle this to an AND operator by clicking it.

See image.

When selecting client types from **Client Connector Posture Profiles**, you can select one client type at a time. Private Access uses an OR Boolean operator to join them together.

You must select a **Client Connector Posture Profile** prior to selecting a client type.

Choose the trusted networks to which the rule applies. You can search for a specific trusted network, click **Select All**to have the rule apply to all trusted networks, or click **Remove All** to remove all selections. The trusted networks you've configured appear in the menu. There is no limit to the number you can select.

A [forwarding profile](https://help.zscaler.com/zscaler-client-connector/about-forwarding-profiles) tells Zscaler Client Connector how to treat traffic from your users' systems in different network environments for Private Access. When a user connects to a network, Zscaler Client Connector checks to determine what type of network the user is connected to.

If you added multiple trusted networks to the policy rule, Private Access uses an OR Boolean operator between them.

Make sure you have [configured your Trusted Network Criteria](https://help.zscaler.com/zscaler-client-connector/configuring-forwarding-profiles-zscaler-client-connector) within Zscaler Client Connector. The trusted networks you configure in Zscaler Client Connector appear in the drop-down menu.

The **Cloud Connector Groups** criteria type cannot be configured with the SAML and SCIM Attributes criteria type.

Choose the Cloud Connector groups to which the policy applies. You can search for a specific Cloud Connector group, click **Select All** to apply all Cloud Connector groups, or click **Remove All**to remove all selections. The [Cloud Connector groups you've configured](https://help.zscaler.com/zpa/about-cloud-connector-groups) appear in the menu. There is no limit to the number you can select.

If you've added multiple Cloud Connector groups to the policy rule, Private Access uses an AND Boolean operator between them.

Choose the machine groups to which this rule applies. You can search for a specific machine group, click **Select All** to apply all groups, or click **Remove All** to remove all selections. The [machine groups you've configured](https://help.zscaler.com/zpa/about-machine-groups) appear in the menu. There is no limit to the number you can select.

If you select a machine group, **Machine Tunnel** as a client type is also required.

Choose the platforms to which the rule applies. This allows you to control which applications are designated to which devices. The valid platform types are:

- Windows
- macOS
- Linux
- iOS
- Android

If you added multiple platforms to the policy rule, Private Access uses an OR Boolean operator between them.

[Image: View identity provider, criteria, attribute]

[Image: Add Isolation Policy window with SAML Attributes setting]

[Image: Add Isolation Policy window with SAML Attributes setting]

[Image: Add Access Policy window with Posture Profile Condition Set Boolean]

[Image: Add Access Policy window with Posture Profile Condition Set Boolean]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/configuring-smart-browser-isolation-policy","lastmod":"2026-11-18T07:02Z","nid":"1547236"} -->
## Configuring Smart Browser Isolation Policy

- Source: https://help.zscaler.com/zero-trust-browser/configuring-smart-browser-isolation-policy
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Policy Management > Internet & SaaS Policies > Configuring Smart Browser Isolation Policy
- Last modified: 2026-11-18T07:02Z
- Summary: Information on how to configure the Smart Browser Isolation policy in the Zscaler Admin Console.

You can configure a Smart Browser Isolation policy that automatically isolates potentially malicious web content using AI/ML models. This policy identifies suspicious websites and decrypts them using SSL/TLS Inspection and presents the users with a rendition of the actual websites in a remote browser using [Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/what-is-zero-trust-browser) (formerly Isolation).

For the Smart Browser Isolation policy to work, enable the **Inspect Inbound Traffic** and **Inspect Outbound Traffic** toggles on the **Malware Protection** page (**Cyberthreat Protection** > **Policy** > **Malware Protection** > **Malware Policy**).

To configure the Smart Browser Isolation policy:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to**Zero Trust Browser**> **Browser Isolation Internet Access** >**Smart Isolation**. The **Smart Isolation** page appears.
2. On the **Smart Isolation** page:
  1. Click **Edit**.
  2. You can configure the following sections: See image.
    - Smart Browser Isolate
    - Cloud Browser Isolate
3. Click **Save** and [activate the change](https://help.zscaler.com/unified/saving-and-activating-changes-admin-console).

**Enable AI/ML based Smart Browser Isolation**: Enable this option to protect users from suspicious websites hosting malicious active content using AI/ML models, which continually identify suspicious domains. Enabling this option automatically creates an editable SSL/TLS Inspection rule to decrypt suspicious websites. When this feature is enabled, the following options appear:

- **Users**: Select the users to which the policy applies. You can select up to 32 users. If you select no values, policy evaluation ignores this criterion.
- **Groups**: Select the groups to which the policy applies. You can select up to 32 groups. If you select no values, policy evaluation ignores this criterion. Contact Zscaler Support to increase the limit of **Users** or **Groups**.

**Browser Isolation Profile**: You can choose the isolation profile to which the policy applies.

Ensure that you [create isolation profiles](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) for your organization in the Zscaler Admin Console for them to be available in this field.

[Image: Smart Isolation page showing the Smart Browser Isolate and Cloud Browser Isolate sections]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/configuring-zero-trust-browser-posture-profile","lastmod":"2026-11-10T07:51Z","nid":"1547064"} -->
## Configuring a Zero Trust Browser Posture Profile

- Source: https://help.zscaler.com/zero-trust-browser/configuring-zero-trust-browser-posture-profile
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Posture Profiles > Configuring a Zero Trust Browser Posture Profile
- Last modified: 2026-11-10T07:51Z
- Summary: How to configure a Zero Trust Browser Posture Profile in the Zscaler Admin Console.

You can create a Zero Trust Browser Profile in the Zscaler Admin Console to verify whether incoming traffic originates from Zero Trust Browser—either the Enterprise Browser or Browser Extension. To learn more, see [Understanding Enterprise Browser](https://help.zscaler.com/zero-trust-browser/understanding-enterprise-browser) and [Understanding Browser Extension](https://help.zscaler.com/zero-trust-browser/understanding-browser-extension).

You can then select and apply the posture profile when configuring isolation policy rules in Private Access (ZPA) to control application access based on whether the user is connecting via Zero Trust Browser. To learn more, see [Configuring Isolation Policies](https://help.zscaler.com/zpa/configuring-isolation-policies).

## Prerequisites

Before configuring a Zero Trust Browser Posture Profile, you must configure a Device Posture Profile in Zscaler Client Connector with the following specifications:

- **Posture Type**: Select **Domain Joined**.
- **Domain**: Enter `ZeroTrustBrowser`.

See image.

To learn more, see [Configuring Device Posture Profiles](https://help.zscaler.com/zscaler-client-connector/configuring-device-posture-profiles).

## Configuring a Zero Trust Browser Posture Profile

To configure a Zero Trust Browser posture profile:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser** > **Browser Isolation Private Apps** > **Browser Posture Profiles**.
2. Click **+ Add Posture Profile**. See image. The **Add Posture Profile** drawer opens.
3. In the **Add Posture Profile** drawer: See image.
  - **Profile Name**: Enter a name for the posture profile.
  - **Device Posture**: Select the device posture that you created previously. Additional postures are not required.
4. Click **Save**.

The posture profile is added to the Zero Trust Browser Posture Profiles page.

[Image: Device Posture Profile configured for Zero Trust Browser]

[Image: Add Posture Profile button on Zero Trust Browser Profiles page]

[Image: Add Posture Profile drawer]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas","lastmod":"2026-12-17T06:55Z","nid":"1447211"} -->
## Creating Isolation Profiles for Internet & SaaS

- Source: https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Internet & SaaS Profiles > Creating Isolation Profiles for Internet & SaaS
- Last modified: 2026-12-17T06:55Z
- Summary: How to create an isolation profile for Internet & SaaS.

Isolation profiles are an important part of using Zero Trust Browser with Internet & SaaS (ZIA). When configuring a Smart Isolation Policy, you must create isolation profiles. To learn more, see [About Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/about-isolation-profiles-for-internet-and-saas) and [Configuring Smart Browser Isolation Policy](https://help.zscaler.com/zia/configuring-smart-browser-isolation-policy).

## Prerequisites

Before creating an isolation profile for Internet & SaaS, ensure the following:

- For isolation policies to be applied, ensure that the Zscaler service is set up to authenticate web traffic. Unauthenticated traffic or traffic from locations with authentication disabled is not subjected to isolation policies.
- For HTTPS web pages to be isolated, configure the Zscaler service to inspect SSL traffic. The isolation container cannot run properly without SSL inspection of traffic.

## Creating an Isolation Profile for Internet & SaaS

To create an isolation profile for Internet & SaaS:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser**>**Browser Isolation Internet Access**>**Isolation Profile & Banner**>**Isolation Profiles**.
2. Click **Add Isolation Profile**. See image. The **Add Isolation Profile** wizard appears.
3. In the **Add Isolation Profile** wizard:
  1. On the **General Information** tab: Click **Next**. See image.
    - **Name**: Enter a name for the Internet & SaaS isolation profile.
    - **Turbo Mode**: Enable or disable Turbo Mode. To learn more, see [Using Turbo Mode for Isolation](https://help.zscaler.com/zero-trust-browser/understanding-turbo-mode-isolation).
    - **Description**: (Optional) Enter a description of the profile.
  2. On the **Company Settings** tab: Click **Next**. See image.
    - **PAC File URL**: Choose to use either therecommended PAC file URL or your own manually configured PAC file URL. If you select **Use recommended PAC file URL**, the**Automatic proxy configuration URL**field is populated by default with the recommended PAC file from your [Hosted PAC Files](https://help.zscaler.com/zia/about-hosted-pac-files) list in Internet & SaaS. The isolation browser configures the PAC file within the endpoint experience containers, and any traffic to the internet from the isolated browser is also forwarded through the Internet & SaaS cloud.
    - **Override PAC file and return traffic to ZIA Public Service Edge**: Enable or disable this setting. The Public Service Edges for Internet & SaaS use auto-geoproximity, meaning that the traffic is returned to the Service Edge closest to the location of the user, not the location of the isolation browser. To see the full list of Public Service Edges for Internet & SaaS, refer to the [Zscaler Configuration Portal](https://config.zscaler.com/zscaler.net/cenr).
    - **Enable Debug Mode**: Enable or disable Debug Mode. If you enable it, you can set a password for the ZIP file that is created at the end of a debug troubleshoot. Make sure to share the password with the user associated with the isolation profile. To learn more, see [Using Debug Mode for Isolation](https://help.zscaler.com/zero-trust-browser/using-debug-mode-isolation).
    - **File (.pem)**: Select at least one root certificate. The **Zscaler Root Certificate** that Internet & SaaS uses for SSL inspection appears in the drop-down menu by default. If your organization uses custom root certificates for SSL inspection, you can add them before creating isolation profiles. You can [add](https://help.zscaler.com/zero-trust-browser/adding-root-certificates-zero-trust-browser-internet-and-saas) up to 10 root certificates for your organization. To learn more, see [About Root Certificates for Zero Trust Browser in Internet & SaaS](https://help.zscaler.com/zero-trust-browser/about-root-certificates-zero-trust-browser-internet-and-saas).
  3. On the **Security** tab: Click **Next**. See image.
    - **Allow Copy & Paste From**: Enable or disable the following settings:
      - **Local computer to isolation**: Allows the user to copy and paste from their local computer to the isolation browser.
      - **Isolation to local computer**: Allows the user to copy and paste from the isolation browser to their local computer.
    - **Allow File Transfers From**: Enable or disable the following settings:
      - **Local computer to isolation**: Allows the user to transfer files from their local computer to the isolation browser.
      - **Isolation to local computer**: Allows the user to transfer files from the isolation browser to their local computer. If you enable this setting, select whether the file transfer will be a **Flattened PDF (CDR)**, **Sandbox Scanned**file, or the **Original File**. To learn more, see [Sandbox Integration with Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/about-sandbox-integration-zero-trust-browser).
    - **Allow printing from isolation**: Enable or disable this setting for the user to print web pages and inline content from isolation.
    - **Read-Only Isolation**: Enable or disable this setting for restricting keyboard/text input from the user to isolated web pages.
    - **View Office files in isolation**: Enable or disable this setting for the user to view Microsoft Office files in isolation.
    - **Enable Original URL**: Enable or disable this setting. If enabled, it shows the original URL in the browser bar.
    - **Allow microphone and camera**: (Optional) Enable this setting for users to access their device's microphone and camera while in an isolated session. You must also enable Turbo Mode to enable this setting. This setting is not supported on mobile devices.
    - **Allow Application Deep Linking**:Enabling this setting allows the user to open applications from their local machine via the rendered deep link data on an isolated web page. From there, the user can click the rendered link in the isolated browser and open the application for use on their machine. If you enable this setting, add the specific links for the allowed applications to the list. If you disable this feature for the isolation profile, or an application is not on the list in the isolation profile, the user sees an error message explaining that the application isn't allowed by policy. See image.
    - **Enable Votiro CDR**: (Optional) Enable the Votiro Content Disarm and Reconstruction (CDR) integration, then configure the following settings:
      - **Download**: Enable or disable Votiro sanitizing files that you download.
      - **Upload**: Enable or disable Votiro sanitizing files that you upload.
      - **Votiro Policy Name**: Select the Votiro policy to enforce the sanitization. If you do not select a policy, a default Votiro policy is applied. To learn more, see [Understanding Votiro Integration for Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/understanding-votiro-integration-zero-trust-browser) and [Understanding Partner Integrations](https://help.zscaler.com/zia/understanding-partner-integrations).
    - **Enable Extensions**: (Optional) Enabling this setting allows the user to use select browser extensions while in isolation. If you enable this setting, you are prompted to select browser extensions (e.g., Okta Browser Plugin) from the predefined list. A single isolation profile can support up to five extensions. To learn more, see [Using Browser Extensions in Isolation](https://help.zscaler.com/zero-trust-browser/using-browser-extensions-isolation).
  4. On the **Data Redaction** tab, optionally enable **Redactive Sensitive Text Based on DLP Engines**. To learn more, see [Using Redactive Sensitive Text for Isolation](https://help.zscaler.com/zero-trust-browser/using-redactive-sensitive-text-isolation). If you enable redaction, configure the following settings: Click **Next**. See image.
    - **DLP Engine**: Select the DLP engines containing sensitive text that you want redacted during an isolation session.
    - **Dictionaries to Redact**: For each DLP engine, select the DLP dictionaries that you want redacted.
    - **Web Pages**: Enable or disable redaction of web pages.
    - **Redact Editable Fields**: (Optional) If you enable redaction of web pages, enable redaction of editable fields rendered within isolated web pages.
    - **Clipboard Data**: Enable or disable redaction of clipboard data. You can configure this setting only if you enable **Allow Copy & Paste From** settingson the **Security** tab.
    - **Redaction Message**: Enter a redaction message to display to users during an isolation session.
    - **Display last 4 characters**: Enable this setting to display the last four characters of the sensitive text (i.e., partial redaction).
  5. On the **Regions** tab, select at least two regions. The isolation containers are leased to the user only from the selected regions based on the least network latency. Click **Next**. See image.
  6. On the**Experience** tab: Click **Next**. See image.
    - **Isolation Banner**:Select an Isolation banner. The banner you choose shows a preview in the window. Choose from existing banners, or create custom isolation banners to use for your isolation profiles. To learn more, see [Adding a Banner Theme for the Isolation End User Notification in Internet & SaaS](https://help.zscaler.com/zero-trust-browser/adding-banner-theme-isolation-end-user-notification-internet-and-saas).
    - **Isolation Experience**: Select one of the following modes:
      - **Native browser experience**: This mode provides the user with a browsing experience similar to accessing the native web page with a typical browser. The user can customize this view.
      - **Browser-in-browser experience**: This mode provides the user with the complete look and feel of an isolated session experience. To learn more, see [User Experience Modes in Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/user-experience-modes-isolation).
    - **Persist Browser Isolation URL bar**: Enable or disable this setting to have a persisting isolation URL bar.
    - **Enable Watermarking**: Enable or disable this setting to use a watermark while in isolation. Admins can enable watermarking per isolation profile and choose to display the **User ID**, **Date & Timestamp** (in UTC), and a custom **Watermark Message**.
    - **Enable Persistent State**: (Optional) Enabling this setting causes the data from a user's active session to carry over to their new session each time they enter an isolated session. If you enable it, the **Enable Persistent State**window displays a consent message for you to read before confirming enablement. Click **OK**. If you do not enable it, the data does not persist, meaning it is destroyed with the container when the user logs out or exceeds the session timeout. To learn more, see [Using Persistent State for Isolation](https://help.zscaler.com/zero-trust-browser/using-persistent-state-isolation). See image.
    - **Enable Language Translation**: (Optional) Enabling this setting allows the user to translate any text from isolated web pages to the language of the user's choice. To learn more, see [Using the Zero Trust Mode Menu in Native Browser Experience](https://help.zscaler.com/zero-trust-browser/using-zero-trust-mode-menu-native-browser-experience).
  7. On the **Review** tab, review your isolation profile and click **Save**. See image.

After you save your isolation profile, it appears in the list of Internet & SaaS isolation profiles. You can edit or delete isolation profiles at any time. To learn more, see [Editing Your Internet & SaaS Isolation Profile](https://help.zscaler.com/zero-trust-browser/editing-your-isolation-profile-internet-and-saas) and [Deleting Your Internet & SaaS Isolation Profile](https://help.zscaler.com/zero-trust-browser/deleting-your-isolation-profile-internet-and-saas).

You can use this isolation profile to create a policy in Internet & SaaS to allow traffic forwarding through browser isolation. To learn more, see [Configuring Internet & SaaS for Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/configuring-internet-and-saas-for-zero-trust-browser).

[Image: The Isolation Profiles tab on the Browser Isolation page shows a list of configured isolation profiles for Internet & SaaS users]

[Image: he Add Isolation Profile wizard]

[Image: Make your selections in the PAC File URL fields of the Company Settings tab]

[Image: Enable or disable the options on the Security tab]

[Image: Enable and configure Data Redaction settings for the isolation profile]

[Image: Select at least two regions for the isolation profile]

[Image: Make your selections for the Isolation Experience]

[Image: Review Internet & SaaS isolation profile configuration]

[Image: A view of the Application Deep Linking section on the Security tab]

[Image: If you choose to enable Persistent State, the disclaimer message displays]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/creating-isolation-profiles-for-private-access","lastmod":"2026-12-17T08:38Z","nid":"1447731"} -->
## Creating Isolation Profiles for Private Access

- Source: https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Private Access Profiles > Creating Isolation Profiles for Private Access
- Last modified: 2026-12-17T08:38Z
- Summary: How to create an isolation profile for Private Access.

Isolation profiles are an important part of using Zero Trust Browser with Private Access (ZPA). They are part of the steps needed when configuring an Isolation policy. To learn more, see [About Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/about-isolation-profiles-private-access) and [About Isolation Policy](https://help.zscaler.com/zpa/about-isolation-policy).

## Prerequisites

Before creating an isolation profile for Private Access, make sure Zero Trust Browser is enabled for your organization in Private Access.

## Creating a Private Access Isolation Profile

To create a Private Access isolation profile:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to**Zero Trust Browser** > **Browser Isolation Private Apps** > **Isolation Profile**.
2. Click**Add**. See image. The **Create** wizard appears.
3. In the **Create**wizard:
  1. On the **General Information**tab: Click **Next**. See image.
    - **Name**: Enter a name for the Private Access isolation profile.
    - **Turbo Mode**: Enable or disable **Turbo Mode**. To learn more, see [Using Turbo Mode for Isolation](https://help.zscaler.com/zero-trust-browser/understanding-turbo-mode-isolation).
    - **Description**: (Optional) Enter a description of the profile.
  2. On the **Company Settings** tab: Click **Next**. See image.
    - **Deploy Custom Root Certificates**: Enable at least one certificate to deploy. The **Zscaler Root Certificate** is applied by default, and you cannot disable it. To learn more, see [About Root Certificates for Zero Trust Browser in Private Access](https://help.zscaler.com/zero-trust-browser/about-root-certificates-zero-trust-browser-private-access).
    - **Enable** **Debug Mode**: Enable or disable Debug Mode. If you enable it, you can set a password for the ZIP file that is created at the end of a debug troubleshoot. Make sure to share the password with the user associated with the isolation profile. To learn more, see [Using Debug Mode for Isolation](https://help.zscaler.com/zero-trust-browser/using-debug-mode-isolation).
    - **Forward Internet Traffic via Internet & SaaS**: Enable or disable this setting. To learn more, see [Forwarding Traffic from Private Access Profiles to Internet & SaaS in Isolation](https://help.zscaler.com/zero-trust-browser/forwarding-traffic-from-private-access-to-internet-and-saas-profiles-in-isolation). If you enable it, configure the following settings: For remote users using Z-Tunnel 1.0, select the **Enable Firewall for Z-Tunnel 1.0 and PAC Road Warriors** option in [Advanced Settings](https://help.zscaler.com/zia/about-advanced-settings#firewall-remote-users) to apply firewall rules to the traffic forwarded using dedicated IP addresses.
      - **Cloud Name (Cloud Name | Organization ID)**: Select the Zscaler cloud name and organization ID.
      - **PAC File URL**: Select to use either a recommended or custom PAC file. If you choose to use a custom PAC file, enter the **Automatic Proxy Configuration URL**.
  3. On the **Security** tab: Click **Next**. See image.
    - **Allow Copy & Paste From**: Enable or disable the following settings:
      - **Local Computer to Isolation**: Allow copying and pasting from the local computer to the isolation browser.
      - **Isolation to Local Computer**: Allow copying and pasting from the isolation browser to the local computer.
    - **Allow file transfers from**: Enable or disable the following settings:
      - **Local Computer to** **Isolation**: Allow file transfers from the local computer to the isolation browser. If you enable this setting, enable or disable **Isolation to Local Computer (Flattened Files Only)** for the files transferred to be flattened files only.
      - **Isolation to Local Computer**:Allow file transfers from the isolation browser to the local computer.If you enable this setting,**Isolation to Local Computer (Flattened Files Only)** is automatically disabled.
    - **Printing from isolation**: Enable or disable this setting for printing of web pages and inline content from isolation.
    - **Read-Only isolation**: Enable or disable this setting for restricting keyboard or text input from the user to the isolated web pages.
    - **View Office Files in Isolation**: Enable or disable this setting for the user to view Microsoft Office files in isolation.
    - **Allow Local Browser Rendering**: Enable or disable this setting for the browser to render local files while in isolation.
    - **Enable Mic and Camera**: (Optional) Enable this setting for users to access their device's microphone and camera while in an isolated session. You must also enable Turbo Mode to enable this setting. This setting is not supported on mobile devices.
    - **Enable Application Deep Linking**: Enable or disable this setting to allow the user to open applications from their local machine via the rendered deep link data on an isolated web page. From there, the user can click the rendered link in the isolated browser, and open the application for use on their machine. If you enable this feature, add the specific links for the allowed applications to the list. If you disable this feature for the isolation profile, or an application is not on the list in the isolation profile, the user sees an error message explaining that the application isn't allowed by policy.
    - **Enable Extensions**: (Optional) Enabling this setting allows the user to use select browser extensions while in isolation. If you enable this setting, you are prompted to select browser extensions (e.g., Okta Browser Plugin) from the predefined list. A single isolation profile can support up to five extensions. To learn more, see [Using Browser Extensions in Isolation](https://help.zscaler.com/zero-trust-browser/using-browser-extensions-isolation).
    - **Enable Smart Card MFA**: (Optional) Enable this setting for users to use their smart card (YubiKey) for multi-factor authentication in isolation. To enable this setting, you must also enable **Turbo Mode**. If you enable **Smart Card MFA**, enter the hostnames of the applicable identity providers (IdPs) (e.g., `zscaler.okta.com`), then click **Add**. You can add multiple hostnames. IdPs that are compatible with SAML 2.0 (Okta, Microsoft Entra, Ping Identity, etc.) are supported. To learn more, see [Understanding Authentication Bridge for Smart Card Authentication in Isolation](https://help.zscaler.com/zero-trust-browser/understanding-authentication-bridge-smart-card-authentication-isolation).
  4. On the **Data Redaction** tab, optionally enable **Redact Sensitive Text Based on DLP Engines**. To learn more, see [Using Redactive Sensitive Text for Isolation](https://help.zscaler.com/zero-trust-browser/using-redactive-sensitive-text-isolation). If you enable redaction, configure the following settings: Click **Next**. See image.
    - **DLP Engines to Match**: Select the DLP engines containing sensitive text that you want redacted during an isolation session.
    - **Dictionaries to Redact**: For each DLP engine, select the DLP dictionaries that you want redacted.
    - **Web Pages**: Enable or disable redaction of web pages.
    - **Redact Data Entry Fields**: (Optional) If you enable redaction of web pages, enable redaction of editable fields rendered within isolated web pages.
    - **Clipboard Data**: Enable or disable redaction of clipboard data. You can configure this setting only if you enable **Allow Copy & Paste From** settings on the **Security** tab.
    - **Redaction Message**: Enter a redaction message to display to users during an isolation session.
    - **Display last 4 characters**: Enable this setting to display the last four characters of the sensitive text (i.e., partial redaction).
  5. On the **Regions** tab, select at least two regions where the isolation profile should be available and click **Next**. See image.
  6. On the **Isolation Experience** tab: Click **Next**. See image.
    - **Isolation Experience**: Select one of the following modes:
      - **Native browser experience**: Provides the user with a browsing experience similar to accessing the native web page with a typical browser. Admins can also customize this view. To learn more, see [User Experience Modes in Isolation](https://help.zscaler.com/zero-trust-browser/user-experience-modes-isolation).
      - **Browser-in-browser experience**: Provides the user with the complete look and feel of an isolated session experience. To learn more, see [User Experience Modes in Isolation](https://help.zscaler.com/zero-trust-browser/user-experience-modes-isolation).
    - **Enable Persistent State**:(Optional)Enabling this option causes the data from a user's active session to carry over to their new session each time they begin an isolated session. If you enable this feature, the **Enable Persistent State** window displays a consent message for you to read before confirming. Click **Ok**. If you do not enable it, the data does not persist, meaning it is destroyed with the container when the user logs out or exceeds the session timeout. To learn more, see [Using Persistent State for Isolation](https://help.zscaler.com/zero-trust-browser/using-persistent-state-isolation) and [Ranges & Limitations](https://help.zscaler.com/unified/ranges-limitations). See image.
    - **Persist Isolation URL Bar**: Enable or disable this settingto allow the last accessed URL to reappear in a new session.
    - **Isolation Banner**: Select a banner to view in the **Preview**. You can choose from existing banners or create custom banners to use for your isolation profiles. The **Default** isolation banner is automatically selected when adding a new profile or to preconfigured [default isolation profiles](https://help.zscaler.com/zero-trust-browser/default-isolation-profiles-zero-trust-browser). To learn more, see [Adding a Banner Theme for the Isolation End User Notification in Private Access](https://help.zscaler.com/zero-trust-browser/adding-banner-theme-isolation-end-user-notification-zpa).
    - **Enable Watermark**: (Optional) Enable this setting to display a watermark over the rendered web content while the user is in isolation. Select the checkboxes for **User ID**, **Date & Timestamp** (UTC), and **Message**to include those options.
    - **Enable Language Translation**: (Optional) Enable this setting to allow the user to translate any text from isolated web pages to the language of the user's choice. To learn more, see [Using the Zero Trust Mode Menu in Native Browser Experience](https://help.zscaler.com/zero-trust-browser/using-zero-trust-mode-menu-native-browser-experience).
  7. On the **Review** tab, review the information configured for the isolation profile and click **Save**. See image.

When saved, your new profile appears in the list of Private Access isolation profiles. You can edit or delete a profile directly from the list. However, you cannot delete Private Access isolation profiles used in Private Access isolation policies. To learn more, see [Editing Your Isolation Profile for Private Access](https://help.zscaler.com/zero-trust-browser/editing-your-isolation-profile-private-access) and [Deleting an Isolation Profile for Private Access](https://help.zscaler.com/zero-trust-browser/deleting-isolation-profile-private-access).

You can use this isolation profile to create policies in Private Access to isolate specific web applications. To learn more, see [Configuring Isolation Policies](https://help.zscaler.com/zpa/configuring-isolation-policies).

[Image: Click Add]

[Image: Enter details on the General Information tab]

[Image: Enter details on the Company Settings tab]

[Image: Enable or disable the options on the Security tab]

[Image: Configure Data Redaction settings for Private Access]

[Image: Enable at least two regions for the profile.]

[Image: Enable or disable Persistent State to make data persist from isolation sessions for a user.]

[Image: Select your options for the Isolation Experience tab]

[Image: Review the entered profile information]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/default-isolation-profiles-zero-trust-browser","lastmod":"2026-11-30T11:44Z","nid":"1447301"} -->
## Default Isolation Profiles for Zero Trust Browser

- Source: https://help.zscaler.com/zero-trust-browser/default-isolation-profiles-zero-trust-browser
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Default Isolation Profiles for Zero Trust Browser
- Last modified: 2026-11-30T11:44Z
- Summary: Information about the default isolation profiles automatically created for organizations using Internet & SaaS and Private Access.

Default isolation profiles are automatically created for any organization that uses [Zscaler Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/what-is-zero-trust-browser) (formerly Zscaler Isolation). This allows a quick setup for your organization without manually creating the first isolation profile needed for configuring Zero Trust Browser. It is not required to use the default isolation profiles for any configuration. They are only used if your organization does not manually create any isolation profiles.

## Editing Default Isolation Profiles

Admins can edit these default isolation profiles but not delete them. To learn more, see [Editing an Isolation Profile for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/editing-isolation-profile-internet-and-saas) and [Editing an Isolation Profile for Private Access](https://help.zscaler.com/zero-trust-browser/editing-isolation-profile-private-access).

Each default isolation profile is automatically named Default Isolation Profile <Tenant ID> <Cloud Name>.

The only security control automatically enabled for the default isolation profiles is the ability to [view Office files in isolation](https://help.zscaler.com/zero-trust-browser/transferring-and-viewing-files-isolation). All other security controls are disabled by default.

To learn more about enabling security controls and configuring isolation profile details, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/deleting-banner-theme-isolation-end-user-notification-internet-and-saas","lastmod":"2026-12-07T20:06Z","nid":"1447381"} -->
## Deleting a Banner Theme for the Isolation End-User Notification in Internet & SaaS

- Source: https://help.zscaler.com/zero-trust-browser/deleting-banner-theme-isolation-end-user-notification-internet-and-saas
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Banner Notifications > Internet & SaaS Banner Notifications > Deleting a Banner Theme for the Isolation End-User Notification in Internet & SaaS
- Last modified: 2026-12-07T20:06Z
- Summary: How to delete a banner theme for the Isolation end-user notification in Internet & SaaS.

Admins manage the [banner themes](https://help.zscaler.com/zero-trust-browser/adding-banner-theme-isolation-end-user-notification-internet-and-saas) for the isolation session's end-user notification. You can delete any banner theme except the Default.

To delete a banner theme:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser** > **Browser Isolation Internet Access** > **Isolation Profile & Banner**.
2. Click **Isolation Banner**.
3. On the **Isolation Banner** page, click the **Delete** icon for the banner. See image. The **Delete Isolation Banner** window appears
4. In the **Delete Isolation Banner** window: See image.
  1. Enter `CONFIRM`.
  2. Click **Delete**.

[Image: The Isolation Banner page]

[Image: The Delete Isolation Banner confirmation window]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/deleting-banner-theme-isolation-end-user-notification-private-access","lastmod":"2026-12-07T20:06Z","nid":"1450616"} -->
## Deleting a Banner Theme for the Isolation End-User Notification in Private Access

- Source: https://help.zscaler.com/zero-trust-browser/deleting-banner-theme-isolation-end-user-notification-private-access
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Banner Notifications > Private Access Banner Notifications > Deleting a Banner Theme for the Isolation End-User Notification in Private Access
- Last modified: 2026-12-07T20:06Z
- Summary: How to delete a banner theme for the isolation end-user notification in Private Access.

Admins manage the [banner themes](https://help.zscaler.com/zero-trust-browser/about-isolation-banner-notifications-private-access) for the isolation session's end-user notification. You can delete any banner theme except the Default.

To delete a banner theme:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser** > **Browser Isolation Private Apps** > **Isolation Banner**.
2. Click the **Delete** icon for the banner you want to delete. See image. The **Confirm: Delete Banner** window appears.
3. In the **Confirm: Delete Banner** window: See image.
  1. Enter `CONFIRM`.
  2. Click **Delete**.

[Image: The Delete banner theme icon]

[Image: The Confirm: Delete Banner window]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/deleting-isolation-profile-internet-and-saas","lastmod":"2026-12-07T20:06Z","nid":"1447281"} -->
## Deleting an Isolation Profile for Internet & SaaS

- Source: https://help.zscaler.com/zero-trust-browser/deleting-isolation-profile-internet-and-saas
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Internet & SaaS Profiles > Deleting an Isolation Profile for Internet & SaaS
- Last modified: 2026-12-07T20:06Z
- Summary: How to delete an isolation profile for Internet & SaaS.

After [creating an isolation profile for Internet & SaaS (ZIA)](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas), you can [edit](https://help.zscaler.com/zero-trust-browser/editing-your-isolation-profile-internet-and-saas) or delete the profile at any time.

You cannot delete [default isolation profiles](https://help.zscaler.com/zero-trust-browser/default-isolation-profiles-zero-trust-browser).

To delete an Internet & SaaS isolation profile:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser**>**Browser Isolation Internet Access**>**Isolation Profile & Banner**>**Isolation Profiles**.
2. Click the **Delete** icon next to the isolation profile you want to delete. See image. The **Delete Isolation Profile** window appears.
3. In the **Delete Isolation Profile**window, click **Delete**. See image.

The page refreshes, and a temporary message appears to confirm that the isolation profile has been deleted.

[Image: In the Internet & SaaS Isolation Profile list, click the Delete icon for the profile.]

[Image: Click Delete to confirm deleting the isolation profile.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/deleting-isolation-profile-private-access","lastmod":"2026-11-30T12:13Z","nid":"1450581"} -->
## Deleting an Isolation Profile for Private Access

- Source: https://help.zscaler.com/zero-trust-browser/deleting-isolation-profile-private-access
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Private Access Profiles > Deleting an Isolation Profile for Private Access
- Last modified: 2026-11-30T12:13Z
- Summary: This article provides the step-by-step process of how to delete an isolation profile for Private Access.

After [creating a Private Access (ZPA) isolation profile](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access), you can delete the profile at any time.

To delete your Private Access isolation profile:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser** > **Browser Isolation Private Apps** > **Isolation Profile**.
2. Click the **Delete** icon for the isolation profile that you want to delete. See image. The **Confirm: Delete Profile** window appears.
3. In the **Confirm: Delete Profile** window:
  1. Enter `CONFIRM`. See image.
  2. Click **Delete**.

The page refreshes and removes the deleted profile from the list.

[Image: The Delete icon for the isolation profile]

[Image: Confirm the deletion of the isolation profile]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/deleting-root-certificate-zero-trust-browser-internet-saas","lastmod":"2026-11-30T11:57Z","nid":"1447366"} -->
## Deleting a Root Certificate for Zero Trust Browser in Internet & SaaS

- Source: https://help.zscaler.com/zero-trust-browser/deleting-root-certificate-zero-trust-browser-internet-saas
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Profile Certificates > Internet & SaaS Root Certificates > Deleting a Root Certificate for Zero Trust Browser in Internet & SaaS
- Last modified: 2026-11-30T11:57Z
- Summary: How to delete a root certificate for Zero Trust Browser in Internet & SaaS.

You can delete almost all root certificates, excluding the default Zscaler Root Certificate. You can't delete the default because at least one root certificate is required per isolation profile. To learn more, see [About Root Certificates for Zero Trust Browser in Internet & SaaS](https://help.zscaler.com/zero-trust-browser/about-root-certificates-zero-trust-browser-internet-and-saas).

Additionally, if any other root certificates are associated with an isolation profile, you cannot delete them. You must first disable a certificate from the isolation profile before deleting it. To learn more, see [Editing an Isolation Profile for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/editing-isolation-profile-internet-and-saas).

To delete a root certificate:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Internet Access** > **Resources** > **Root Certificates**.
2. Click the **Delete** icon for the certificate. See image. The **Delete Root Certificates** window appears.
3. In the **Delete Root Certificates** window: See image.
  1. Enter `CONFIRM`.
  2. Click **Delete**.

[Image: The Root Certificates page]

[Image: Delete Root Certificates confirmation window]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/deleting-root-certificate-zero-trust-browser-private-access","lastmod":"2026-11-30T11:47Z","nid":"1450601"} -->
## Deleting a Root Certificate for Zero Trust Browser in Private Access

- Source: https://help.zscaler.com/zero-trust-browser/deleting-root-certificate-zero-trust-browser-private-access
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Profile Certificates > Private Access Root Certificates > Deleting a Root Certificate for Zero Trust Browser in Private Access
- Last modified: 2026-11-30T11:47Z
- Summary: How to delete root certificates for Zero Trust Browser in Private Access.

Almost all root certificates can be deleted, excluding the default Zscaler Root Certificate. This is because at least one root certificate is required per isolation profile. To learn more, see [About Root Certificates for Zero Trust Browser in Private Access](https://help.zscaler.com/zero-trust-browser/about-root-certificates-zero-trust-browser-private-access).

Additionally, if any other custom root certificates are associated with an isolation profile, you cannot delete them. You must first disable a certificate from the isolation profile before deleting it. To learn more, see [Editing an Isolation Profile for Private Access](https://help.zscaler.com/zero-trust-browser/editing-isolation-profile-private-access).

To delete a root certificate:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser** > **Browser Isolation Private Apps** > **Root Certificates**.
2. Click the **Delete** icon for the certificate. If the certificate is the default or is associated with an isolation profile, the delete icon is not available. See image. The **Confirm: Delete Certificate** window appears.
3. In the **Confirm: Delete Certificate** window: See image.
  1. Enter `CONFIRM`.
  2. Click **Delete**.

[Image: Click the Delete icon for the root certificate]

[Image: Delete confirmation window]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/editing-banner-theme-isolation-end-user-notification-internet-and-saas","lastmod":"2026-12-07T20:06Z","nid":"1447371"} -->
## Editing a Banner Theme for the Isolation End-User Notification in Internet & SaaS

- Source: https://help.zscaler.com/zero-trust-browser/editing-banner-theme-isolation-end-user-notification-internet-and-saas
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Banner Notifications > Internet & SaaS Banner Notifications > Editing a Banner Theme for the Isolation End-User Notification in Internet & SaaS
- Last modified: 2026-12-07T20:06Z
- Summary: How to edit a banner theme for the isolation end-user notification in Internet & SaaS.

Admins can choose an end-user notification from the available banner themes when [creating](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) or [editing an isolation profile](https://help.zscaler.com/zero-trust-browser/editing-isolation-profile-internet-and-saas). They can also [add](https://help.zscaler.com/zero-trust-browser/adding-banner-theme-isolation-end-user-notification-internet-and-saas) and edit banner themes. The Default banner theme is automatically applied to all the isolation profiles in your organization, unless you edit a specific profile to have a different banner theme. You cannot delete the Default banner theme, but you can edit it.

To edit a banner theme:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser** > **Browser Isolation Internet Access** > **Isolation Profile & Banner**.
2. Click **Isolation Banner**.
3. On the **Isolation Banner**page,click the **Edit** icon for the banner. See image. The **Edit Isolation Banner**drawer opens.
4. In the **Edit Isolation Banner**drawer, make any necessary changes and click **Save**. To learn more about each setting, see [Adding a Banner Theme for the Isolation End-User Notification in Internet & SaaS](https://help.zscaler.com/zero-trust-browser/adding-banner-theme-isolation-end-user-notification-internet-and-saas).

[Image: The Isolation Banner page shows a list of available banners]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/editing-banner-theme-isolation-end-user-notification-private-access","lastmod":"2026-12-07T20:06Z","nid":"1450611"} -->
## Editing a Banner Theme for the Isolation End-User Notification in Private Access

- Source: https://help.zscaler.com/zero-trust-browser/editing-banner-theme-isolation-end-user-notification-private-access
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Banner Notifications > Private Access Banner Notifications > Editing a Banner Theme for the Isolation End-User Notification in Private Access
- Last modified: 2026-12-07T20:06Z
- Summary: How to edit a banner theme for the Isolation end-user notification in Private Access.

The Default banner theme is automatically applied to all the isolation profiles in your organization, unless you edit a specific profile to have a different banner theme. You cannot delete the Default banner theme, but you can edit it or edit an existing theme.

To edit a banner theme:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser** > **Browser Isolation Private Apps** > **Isolation Banner**.
2. Click the **Edit** icon for the banner. See image. The **Edit Isolation Banner** drawer opens.
3. In the **Edit Isolation Banner** drawer, modify the fields as necessary and click **Save**. To learn more about each field, see [Adding a Banner Theme for the Isolation End User Notification in Private Access](https://help.zscaler.com/zero-trust-browser/adding-banner-theme-isolation-end-user-notification-private-access).

[Image: The Edit icon]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/editing-isolation-policies","lastmod":"2026-11-19T10:54Z","nid":"1547235"} -->
## Editing Isolation Policies

- Source: https://help.zscaler.com/zero-trust-browser/editing-isolation-policies
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Policy Management > Private Access Policies > Editing Isolation Policies
- Last modified: 2026-11-19T10:54Z
- Summary: How to edit an existing isolation policy rule for Zero Trust Browser within Private Access.

To edit an isolation policy rule:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser**>**Browser Isolation Private Apps**>**Isolation Policy**.
2. Locate the isolation policy rule you want to modify and click the **Edit** icon. If you only want to change an isolation policy rule's place in the **Rule Order**, you can manually enter in a new value on the [Isolation Policy](https://help.zscaler.com/zero-trust-browser/about-isolation-policy) page.
3. In the **Edit Rule**window, modify fields as necessary. For more information about each field, see [Configuring Isolation Policies](https://help.zscaler.com/zero-trust-browser/configuring-isolation-policies). See image.
4. Click **Save**.

[Image: Edit Isolation Policy window in the Zscaler Admin Console]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/editing-isolation-profile-internet-and-saas","lastmod":"2026-11-30T11:46Z","nid":"1447276"} -->
## Editing an Isolation Profile for Internet & SaaS

- Source: https://help.zscaler.com/zero-trust-browser/editing-isolation-profile-internet-and-saas
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Internet & SaaS Profiles > Editing an Isolation Profile for Internet & SaaS
- Last modified: 2026-11-30T11:46Z
- Summary: How to edit an isolation profile for Internet & SaaS.

After [creating an isolation profile for Internet & SaaS (ZIA)](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas), you can edit the profile at any time.

To edit your Internet & SaaS isolation profile:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser**>**Browser Isolation Internet Access**>**Isolation Profile & Banner**>**Isolation Profiles**.
2. Click the **Edit** icon next to the isolation profile you want to edit. See image. The **Edit Isolation Profile** wizard appears.
3. In the **Edit Isolation Profile**wizard, modify the information as necessary. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas). See image.

You can use this isolation profile to create policies in Internet & SaaS integrated with Zscaler Zero Trust Browser. To learn more, see [Configuring Internet & SaaS for Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/configuring-internet-and-saas-for-zero-trust-browser).

[Image: In the Internet & SaaS Isolation Profile list, click the Edit icon for the profile.]

[Image: Edit an Internet & SaaS isolation profile]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/editing-isolation-profile-private-access","lastmod":"2026-12-07T20:06Z","nid":"1450576"} -->
## Editing an Isolation Profile for Private Access

- Source: https://help.zscaler.com/zero-trust-browser/editing-isolation-profile-private-access
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Private Access Profiles > Editing an Isolation Profile for Private Access
- Last modified: 2026-12-07T20:06Z
- Summary: How to edit an isolation profile for Private Access.

After [creating a Private Access (ZPA) isolation profile](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access), you can edit the profile at any time.

To edit your Private Access isolation profile:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser** > **Browser Isolation Private Apps** > **Isolation Profile**.
2. Click the **Edit** icon for the isolation profile that you want to edit. See image. The **Edit**wizard appears.
3. In the **Edit**wizard, modify the information as necessary. To learn more, see [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access). See image.

You can use this isolation profile to create policies in Private Access to isolate specific web applications. To learn more, see [Configuring Isolation Policies](https://help.zscaler.com/zpa/configuring-isolation-policies).

[Image: The Edit icon for the Private Access isolation profile]

[Image: The Edit wizard for the Private Access isolation profile]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/editing-root-certificate-zero-trust-browser-private-access","lastmod":"2026-11-30T11:49Z","nid":"1450596"} -->
## Editing a Root Certificate for Zero Trust Browser in Private Access

- Source: https://help.zscaler.com/zero-trust-browser/editing-root-certificate-zero-trust-browser-private-access
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Profile Certificates > Private Access Root Certificates > Editing a Root Certificate for Zero Trust Browser in Private Access
- Last modified: 2026-11-30T11:49Z
- Summary: How to edit root certificates for Zero Trust Browser in Private Access.

After a root certificate is [added](https://help.zscaler.com/zero-trust-browser/adding-root-certificates-zero-trust-browser-private-access) to your organization, you can edit it at any time, even while it's associated with an isolation profile. The only root certificate you cannot edit is the default Zscaler Root Certificate. To learn more, see [About Root Certificates for Zero Trust Browser in Private Access](https://help.zscaler.com/zero-trust-browser/about-root-certificates-zero-trust-browser-private-access).

You cannot change the PEM file when editing a root certificate. To use a different PEM file, [create a new root certificate](https://help.zscaler.com/zero-trust-browser/adding-root-certificates-zero-trust-browser-private-access).

To edit a root certificate:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Zero Trust Browser** > **Browser Isolation Private Apps** > **Root Certificates**.
2. Click the **Edit** icon for the certificate. See image. The **Edit Root Certificate** drawer opens.
3. In the **Edit Root Certificate** drawer, edit the **Name** for the root certificate. See image.
4. Click **Save**.

[Image: Click Edit for the desired root certificate.]

[Image: Edit drawer for root certificate]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/editing-root-certificates-zero-trust-browser-internet-and-saas","lastmod":"2026-11-30T11:58Z","nid":"1447361"} -->
## Editing Root Certificates for Zero Trust Browser in Internet & SaaS

- Source: https://help.zscaler.com/zero-trust-browser/editing-root-certificates-zero-trust-browser-internet-and-saas
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Profile Certificates > Internet & SaaS Root Certificates > Editing Root Certificates for Zero Trust Browser in Internet & SaaS
- Last modified: 2026-11-30T11:58Z
- Summary: How to edit root certificates for Zero Trust Browser in Internet & SaaS.

After a root certificate is added to your organization for Zero Trust Browser, you can edit it at any time, even while it's associated with an [isolation profile](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas). The only certificate you cannot fully edit is the default Zscaler Root Certificate. To learn more, see [About Root Certificates for Zero Trust Browser in Internet & SaaS](https://help.zscaler.com/zero-trust-browser/about-root-certificates-zero-trust-browser-internet-and-saas).

You cannot change the PEM file in a root certificate. To use a different PEM file, you must [add a new root certificate](https://help.zscaler.com/zero-trust-browser/adding-root-certificates-zero-trust-browser-internet-and-saas).

To edit a root certificate:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Internet Access** > **Resources** > **Root Certificates**.
2. Click the **Edit** icon for the certificate. See image. The **Edit Root Certificate** drawer opens.
3. In the **Edit Root Certificate** drawer: See image.
  1. Edit the **Name** for the root certificate.
  2. Edit the **Type** of the root certificate. Use the drop-down menu to add or remove the selected type(s).
  3. Click **Save**.

[Image: Root Certificates page]

[Image: The Edit Root Certificate drawer]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/forwarding-traffic-from-private-access-to-internet-and-saas-profiles-in-isolation","lastmod":"2026-11-30T12:09Z","nid":"1462296"} -->
## Forwarding Traffic from Private Access Profiles to Internet & SaaS in Isolation

- Source: https://help.zscaler.com/zero-trust-browser/forwarding-traffic-from-private-access-to-internet-and-saas-profiles-in-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Private Access Profiles > Forwarding Traffic from Private Access Profiles to Internet & SaaS in Isolation
- Last modified: 2026-11-30T12:09Z
- Summary: Information about forwarding internet traffic for Private Access isolation profiles to Internet & SaaS.

An isolation session can be initiated from Internet & SaaS (ZIA) policies or Private Access (ZPA) policies. However, an isolation browser initiated from Private Access policies can send traffic only via Private Access.

Any applications defined in Private Access are forwarded via the Private Access client on the isolation container, and any traffic that is not defined as a Private Access application is sent directly to the internet. This traffic flow creates a gap in the security policies defined by the organization. To avoid this gap, Zero Trust Browser supports sending any non-private application traffic via Internet & SaaS, even though the isolation session is initiated via a Private Access policy. To learn more about Private Access policies for Zero Trust Browser, see [About Isolation Policy](https://help.zscaler.com/zpa/about-isolation-policy) and [Configuring Isolation Policies](https://help.zscaler.com/zpa/configuring-isolation-policies).

A user might want the Private Access-derived isolation container to isolate SaaS applications. In this case, the user accesses a dummy URL which is configured as a browser access application. However, the URL is rewritten to its full extent when pushed into isolation. To learn more, see [Secure SaaS Access from Unmanaged Devices via User Portal](https://help.zscaler.com/zero-trust-browser/secure-saas-access-unmanaged-devices-user-portal).

Users who isolate private web applications might also want to enforce DLP policies or security policies on the traffic. This is typical to ensure that any file of a malicious nature is not uploaded onto the isolated web application, nor is there any sensitive information matching a downloaded DLP policy. Zero Trust Browser can forward the private application traffic via Internet & SaaS, ensuring that all these policies are applied. It can also ensure that Internet & SaaS provides connectivity to the private applications via the Source IP Anchoring route. To learn more, see [Understanding Source IP Anchoring](https://help.zscaler.com/zia/understanding-source-ip-anchoring).

You can enable this feature per Private Access isolation profile. To learn more, see [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access) and [Editing an Isolation Profile for Private Access](https://help.zscaler.com/zero-trust-browser/editing-isolation-profile-private-access).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/forwarding-traffic-internet-saas-and-private-access-zero-trust-browser","lastmod":"2026-12-02T08:22Z","nid":"1546915"} -->
## Forwarding Traffic to Internet & SaaS and Private Access from Zero Trust Browser

- Source: https://help.zscaler.com/zero-trust-browser/forwarding-traffic-internet-saas-and-private-access-zero-trust-browser
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Forwarding Traffic to Internet & SaaS and Private Access from Zero Trust Browser
- Last modified: 2026-12-02T08:22Z
- Summary: Information about forwarding traffic to Internet & SaaS and Private Access from Zero Trust Browser.

Zero Trust Browser supports direct traffic forwarding to Internet & SaaS (ZIA) and Private Access (ZPA) from the Enterprise Browser and Browser Extension.

Direct traffic forwarding secures endpoints and closes security gaps in cases where traditional kernel agents or even Zscaler Client Connector cannot be deployed, such as unmanaged bring-your-own devices, contractors, and third-party vendors.

For Internet & SaaS, Zero Trust Browser leverages native browser proxy auto-configuration (PAC) capabilities to steer traffic to Service Edges via secure HTTP/2 and HTTPS proxy paths. To enable this, your organization's admins configure a PAC file for the Enterprise Browser and Browser Extension in the management console for Zero Trust Browser. To learn more, see [Zero Trust Browser Documentation](https://deployztbrowser.com/docs/).

For Private Access, Zero Trust Browser establishes direct, secure TLS tunnels to Service Edges. Zero Trust Browser is notified directly by the Service Edge when all application segments are connected to locally determine which private web requests to intercept and tunnel. To enable this, your organization's admins must select the Enterprise Browser and/or Browser Extension client types in Access policies in the Zscaler Admin Console. These client types are also available in Timeout policies. To learn more, see [Configuring Access Policies](https://help.zscaler.com/zpa/configuring-access-policies#client) and [Configuring Timeout Policies](https://help.zscaler.com/zpa/configuring-timeout-policies#client).

See image.

These client types are logged in User Activity and User Status Diagnostics in Private Access. To learn more, see [Accessing User Activity Diagnostics](https://help.zscaler.com/zpa/accessing-user-activity-diagnostics) and [Accessing User Status Diagnostics](https://help.zscaler.com/zpa/accessing-user-status-diagnostics).

Zscaler recommends enabling Browser Extension-to-Private Access connectivity only on enterprise-managed endpoints, where existing endpoint security and administrative controls provide additional protection against unauthorized local processes.

To learn more about Enterprise Browser and Browser Extension, see [Understanding Enterprise Browser](https://help.zscaler.com/zero-trust-browser/understanding-enterprise-browser) and [Understanding Browser Extension](https://help.zscaler.com/zero-trust-browser/understanding-browser-extension).

[Image: Zero Trust Enterprise Browser and Browser Extension client types]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/mobile-user-experience-isolation","lastmod":"2026-11-18T07:13Z","nid":"1471036"} -->
## Mobile User Experience in Isolation

- Source: https://help.zscaler.com/zero-trust-browser/mobile-user-experience-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Mobile User Experience in Isolation
- Last modified: 2026-11-18T07:13Z
- Summary: Information about Mobile User Experience in isolation.

Zero Trust Browser is supported on iOS and Android mobile platforms. When traffic is generated from a mobile browser and triggers a policy on Private Access (ZPA) that has the action as Isolate, that traffic is isolated. Isolation is only intended to work on mobile browser-based applications, not native mobile applications.

The mobile experience in isolation is only available for Android version 13 and later, as well as iOS version 17 and later.

The isolation browser connects to the web application using a mobile user agent and retrieves the mobile version of the web page. The content is rendered in the isolation container and streamed to the mobile device, applying the format automatically depending on the device. You can also use the same touch capabilities of the mobile onscreen keyboard to interact with the isolated web page. The mobile isolation experience nearly mirrors the desktop experience, with the only differences depending on the capabilities of the mobile device used. The mobile experience has varying support for handling HTML canvas, adjusting screen sizes, touch capabilities, and mobile OS de-fragmentation depending on the device used in isolation. To learn more, see [Transferring and Viewing Files in Isolation](https://help.zscaler.com/zero-trust-browser/transferring-and-viewing-files-isolation).

When in the mobile experience, some functions are in different places, but are still accessible. For example, the ability to type is found by tapping the keyboard icon. This icon appears when you tap a field on the web page that allows text input.

See image.

All user functions available in the desktop experience of isolation are also available in the mobile experience. You can use the [Zero Trust Mode menu](https://help.zscaler.com/zero-trust-browser/using-zero-trust-mode-menu-native-browser-experience), enable [different user experience modes](https://help.zscaler.com/zero-trust-browser/user-experience-modes-isolation), access [network latency information](https://help.zscaler.com/zero-trust-browser/accessing-network-latency-isolation), and use the [Original URL feature](https://help.zscaler.com/zero-trust-browser/original-url-isolation).

The same isolation profile configurations apply to both mobile and desktop isolation experiences. If you experience different capabilities for your profile when in mobile isolation, contact Zscaler Support. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Creating Isolation Profiles for Private Access.](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access)

[Image: A view of the mobile isolation user experience.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/original-url-isolation","lastmod":"2026-10-20T09:48Z","nid":"1377401"} -->
## Original URL for Isolation

- Source: https://help.zscaler.com/zero-trust-browser/original-url-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Original URL for Isolation
- Last modified: 2026-10-20T09:48Z
- Summary: Information about Original URL for Zero Trust Browser.

Zero Trust Browser lets admins decide whether users can access different domains while in isolation. If the Original URL feature is enabled, Internet & SaaS (ZIA) evaluates link redirects for users. If the link leads to a domain different than the one accessed at the beginning of isolation, the new page renders on the user's local browser, outside the isolation session.

For example, if a user in isolation clicks a link that redirects to a new page in the same tab, the tab loads the new page, and the tab is no longer part of an isolated session. As a result, the web page appears without the look and feel of the isolated session. However, by clicking the Back button on the browser, the user can return to the prior page and, in doing so, return to the ongoing isolated session. Similarly, if a user in isolation clicks a link that redirects to a different domain in a new window or tab, that new window or tab opens outside the isolated session.

Admins can enable the Original URL option per Internet & SaaS isolation profile. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/read-only-mode-isolation","lastmod":"2026-10-21T09:57Z","nid":"1412836"} -->
## Read-Only Mode in Isolation

- Source: https://help.zscaler.com/zero-trust-browser/read-only-mode-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Read-Only Mode in Isolation
- Last modified: 2026-10-21T09:57Z
- Summary: Information on using Read-Only Mode in isolation.

Read-only mode in isolation is a setting admins can enable per isolation profile in their organization. This setting restricts the function of a user's keystrokes while in isolation. Isolation profiles with this setting enabled cannot enter text anywhere on the page, paste copied text into text fields, or use virtual keyboards to insert text. The user can still navigate within an isolated web page using other command keys (`Enter`, `Escape`, and `the arrow keys`).

Users attempting to enter text information with this setting enabled are shown an error message.

See image.

To enable read-only mode in isolation, see the following articles:

- [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas)
- [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access)
- [Editing an Isolation Profile for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/editing-isolation-profile-internet-and-saas)
- [Editing an Isolation Profile for Private Access](https://help.zscaler.com/zero-trust-browser/editing-isolation-profile-private-access)

If you have read-only mode enabled for your isolation profile and think it is a mistake, contact your Zscaler admin.

[Image: Input-disabled message]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/secure-saas-access-unmanaged-devices-user-portal","lastmod":"2026-11-30T12:09Z","nid":"1463476"} -->
## Secure SaaS Access from Unmanaged Devices via User Portal

- Source: https://help.zscaler.com/zero-trust-browser/secure-saas-access-unmanaged-devices-user-portal
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Profiles > Private Access Profiles > Secure SaaS Access from Unmanaged Devices via User Portal
- Last modified: 2026-11-30T12:09Z
- Summary: Information about secure SaaS access from unmanaged devices via the User Portal for Private Access and Zero Trust Browser.

Organizations can allow unmanaged devices access to sanctioned SaaS applications while still enforcing the [isolation policies](https://help.zscaler.com/zpa/about-isolation-policy) you define on Private Access (ZPA). The isolation containers that are created as a result of a Private Access isolation policy for Zero Trust Browser can forward to Internet & SaaS (ZIA) any internet traffic or application traffic not defined on Private Access for further processing and enforcement of necessary policies. Any traffic generated by applications defined on Private Access will continue to be forwarded via [Private Access's ZTNA service](https://help.zscaler.com/zpa/universal-ztna-zscaler-private-access-private-service-edge).

See image.

## Define a SaaS Application as a Private Access Browser Access Application

SaaS applications are typically accessed using a URL that has a domain your organization does not own, such as zscaler70-dev-ed.lightning.force.com. Because the admin does not own this domain, they must define an application segment with an application using a placeholder domain, as shown in the following image.

See image.

In the example, the admin created an application segment named “Isolated SaaS Application” and an application using an FQDN in a DNS namespace that they own, which is salesforce.safemarch.com. They are transforming the domain to zscaler70-dev-ed.lightning.force.com, which is the true FQDN used by the SaaS application that they intend to provide isolated access to. The admin has ensured that the application defined is configured for browser access. To learn more, see [About Browser Access](https://help.zscaler.com/zpa/about-browser-access) and [Configuring Defined Application Segments](https://help.zscaler.com/zpa/configuring-defined-application-segments).

## Create an Isolation Policy

After defining the application with the necessary configurations, an admin can define an isolation policy that isolates the application segment they just created. To learn more, see [About Isolation Policy](https://help.zscaler.com/zpa/about-isolation-policy).

See image.

Ensure that the isolation profile you select while defining the isolation policy has the **Forward Internet Traffic via Internet & SaaS** option enabled under the **Company Settings** tab. If the option is not enabled, the SaaS application traffic generated from the isolated browser is not forwarded via Internet & SaaS and the traffic is not inspected, logged, or enforced with the policies defined on Internet & SaaS. To learn more, see [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access).

See image.

## Test SaaS Application in Isolation

From an unmanaged device using a browser, such as a device that does not have Zscaler Client Connector running, try accessing the placeholder domain that you used to create the application segment. If the application is correctly configured for browser access, you are prompted to authenticate with your identity provider (IdP), which is configured with Private Access. Upon successful authentication, you are redirected to an isolation session and prompted to authenticate to Internet & SaaS. Upon successful authentication to Internet & SaaS, the isolated browser accesses the original SaaS application URL configured in the application segment that you created, and you can access the SaaS application from the isolated browser.

See image.

## Publish the SaaS Application on the User Portal

You can create a portal called the [User Portal](https://help.zscaler.com/zpa/about-user-portals) for users to access as a catalog of applications published via Private Access Browser Access. Users can access the user portal URL and see the list of all published private and SaaS applications. To learn more, see [About User Portals](https://help.zscaler.com/zpa/about-user-portals).

See image.

[Image: Private Access over Internet & SaaS flow]

[Image: The application segment configuration window shows the fields to add information about the isolated browser]

[Image: The fields for the isolation policy configuration window]

[Image: Enable to forward traffic via ZIA instead ZPA]

[Image: Test the SaaS applications in Isolation]

[Image: Access the user portal]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/step-step-configuration-guide-cloud-browser","lastmod":"2026-09-09T06:38Z","nid":"1529970"} -->
## Step-by-Step Configuration Guide for Cloud Browser

- Source: https://help.zscaler.com/zero-trust-browser/step-step-configuration-guide-cloud-browser
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Step-by-Step Configuration Guide for Cloud Browser
- Last modified: 2026-09-09T06:38Z
- Summary: Information on the configuration tasks an organization must complete to begin using Cloud Browser for Zero Trust Browser (formerly Zscaler Isolation).

This guide takes you step by step through the configuration tasks you must complete to use the Cloud Browser for Zero Trust Browser (formerly Zscaler Isolation) for your organization. The steps reflect the process for configuring Cloud Browser for either Internet & SaaS (ZIA) or Private Access (ZPA). To learn more, see [Understanding the Zscaler Cloud Architecture for Internet & SaaS](https://help.zscaler.com/zia/understanding-zscaler-cloud-architecture) and [What Is Zscaler Private Access?](https://help.zscaler.com/zpa/what-zscaler-private-access)

Before you use Cloud Browser, Zscaler recommends reading the following articles:

- [Understanding Cloud Browser](https://help.zscaler.com/zero-trust-browser/understanding-cloud-browser)
- [Ranges & Limitations](https://help.zscaler.com/unified/ranges-limitations)

## Prerequisites

Before you configure Cloud Browser, make sure you have:

- Access to an Internet & SaaS or a Private Access tenant.
- A subscription to Zero Trust Browser.
- Supporting Private Access infrastructure (e.g., App Connector or Application Access).
- An identity provider (IdP) with conditional access capabilities (e.g., IP restrictions or context-aware policy).

## Configuring Cloud Browser

To configure Cloud Browser, complete the following steps:

- Step 1: Enable Cloud Browser for Your Organization
- Step 2: Create Isolation Profiles
- Step 3: Configure Policies for Cloud Browser

To enable Cloud Browser for your organization:

1. [Enable Internet & SaaS for your organization.](https://help.zscaler.com/zia/step-step-configuration-guide-zia)
2. [Enable Private Access for your organization.](https://help.zscaler.com/zpa/step-step-configuration-guide-zpa)
3. Contact Zscaler Support to get Cloud Browser enabled for your organization.

Create isolation profiles for different users of your tenant:

- For Internet & SaaS isolation profiles:
  1. [Create an Internet & SaaS isolation profile](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas). You can [edit your isolation profiles](https://help.zscaler.com/zero-trust-browser/editing-your-isolation-profile-internet-and-saas) at any time.
  2. Choose [banner themes for the isolation end user notification](https://help.zscaler.com/zero-trust-browser/adding-banner-theme-isolation-end-user-notification-internet-and-saas) that appears for each isolation profile.
  3. Choose the [root certificates](https://help.zscaler.com/zero-trust-browser/about-root-certificates-zero-trust-browser-internet-and-saas) for each isolation profile.
- For Private Access isolation profiles:
  1. [Create a Private Access isolation profile](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access). You can [edit your isolation profiles](https://help.zscaler.com/zero-trust-browser/editing-your-isolation-profile-private-access) at any time.
  2. Choose [banner themes for the isolation end user notification](https://help.zscaler.com/zero-trust-browser/adding-banner-theme-isolation-end-user-notification-private-access) that appears for each isolation profile.
  3. Choose the [root certificates](https://help.zscaler.com/zero-trust-browser/about-root-certificates-zero-trust-browser-private-access) for each isolation profile.

Configure policies to map to the isolation profiles:

- For Internet & SaaS policies:
  1. [Configure Internet & SaaS for Cloud Browser](https://help.zscaler.com/zero-trust-browser/configuring-internet-and-saas-for-zero-trust-browser).
  2. [Configure the cloud app control policy](https://help.zscaler.com/zia/adding-rules-cloud-app-control-policy).
  3. [Configure the Smart Browser Isolation policy](https://help.zscaler.com/zia/configuring-smart-browser-isolation-policy).
  4. [Configure the Sandbox integration with Cloud Browser](https://help.zscaler.com/zero-trust-browser/using-sandbox-integration-with-zero-trust-browser).
- For Private Access policies:
  1. [Learn about the isolation policy](https://help.zscaler.com/zpa/about-isolation-policy).
  2. [Configure isolation policies](https://help.zscaler.com/zpa/configuring-isolation-policies).
  3. [Configure the access policy for Cloud Browser](https://help.zscaler.com/zpa/configuring-access-policies).
  4. [Configure secure SaaS access from unmanaged devices via the User Portal](https://help.zscaler.com/zero-trust-browser/secure-saas-access-unmanaged-devices-user-portal).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/transferring-and-viewing-files-isolation","lastmod":"2026-12-04T11:34Z","nid":"1373986"} -->
## Transferring and Viewing Files in Isolation

- Source: https://help.zscaler.com/zero-trust-browser/transferring-and-viewing-files-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Transferring and Viewing Files in Isolation
- Last modified: 2026-12-04T11:34Z
- Summary: How to transfer, download, and view files as well as print web pages in isolation.

Zero Trust Browser gives you the ability to render, transfer, download, view, and print web pages, inline content, and files. These controls are available in the [Zero Trust Mode menu](https://help.zscaler.com/zero-trust-browser/using-zero-trust-mode-menu-native-browser-experience).

Different rendering methods of web pages might provide different results for files viewed in isolation, especially if you have Turbo Mode enabled for your isolation profile. To learn more, see [Using Turbo Mode for Isolation](https://help.zscaler.com/zero-trust-browser/understanding-turbo-mode-isolation).

Files that you render within isolation are not rendered in their original format, but are converted into a PDF in the isolation browser and then rendered for viewing. The isolation browser provides a secure area called Protected Storage, where certain files are rendered and held temporarily for the duration of the isolation session. To add a file to Protected Storage, select **Download** > **Protected Storage** while viewing the file. You can view available file types in isolation in both Google Chrome and Mozilla Firefox browsers.

PDF technology is powered by Apryse WebViewer SDK copyright © Apryse™ Inc., 2001–2026, and distributed by Zscaler, Inc. under license.

## Enable File Controls for Your Isolation Profile

Before you can begin downloading, uploading, or viewing files within isolation, make sure the Security controls for your Internet & SaaS (ZIA) or Private Access (ZPA) isolation profile are set to allow you to do so. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access).

To ensure that you can access files from isolation via an Internet & SaaS isolation profile, you must configure an exception rule for URL filtering. To learn more, see [About URL Filtering](https://help.zscaler.com/zia/about-url-filtering).

## File Type Capabilities in Isolation

The following lists show the different file types and what you can do with them while they are in isolation.

You can upload and download the following file types to your Protected Storage and your device, and you can open them directly to render and view while in isolation:

- Video formats: .mp4, .ogg, . webm, .wav
- Audio formats: .mp3, .wav, .ogg
- Document formats: .pdf, .txt, .doc, .docx, .xls, .xlsx, .xlsm, .pptx, .ppt
- Image formats: .jpg, .png, .gif, .bmp, .svg, .ico, .webp, .apng
- Compressed formats: .zip, .tar, .7z, .rar
- Other formats: .json, .xml, .html, .csv, .rtf

You can upload and download .odt, .ods, .odp, and .vsdx file types, but you cannot open them to render and view in isolation.

If a user accesses an Office file or password-protected file, they are prompted to enter the file-specific password. Then the file is rendered on the isolation browser for the duration of the isolated session.

See image.

Depending on the mobile device used, some file types such as PDFs require the user to allow pop-ups on their device. To learn more, see [Mobile User Experience in Isolation](https://help.zscaler.com/zero-trust-browser/mobile-user-experience-isolation) and [Ranges & Limitations](https://help.zscaler.com/unified/ranges-limitations).

You cannot render or view the following file types in isolation. However, you can still download or upload them directly to and from your device:

- Video formats: .avi, .mov, .wmv, .avif, .m4v, .m4a, .mkv, .ogv, .oga
- Image formats: .tiff, .mng, .cur

## Uploading, Downloading, and Viewing Files in Isolation

The file size limit for uploading and downloading files in an isolated session is 1 GB per file. To learn more, see [Ranges & Limitations](https://help.zscaler.com/unified/ranges-limitations).

You can upload multiple files simultaneously, and download files individually. Isolation does not set a minimum or maximum limit on how many files you can transfer at once because it depends on each user's personal environment configurations.

There are multiple ways to upload a file during an isolated session, including:

- Using the Upload File button in Protected Storage
- Uploading files from your local machine to an isolated website
- Uploading files from Protected Storage to an isolated website

To download and view a file during an isolated session:

1. Download a file while in isolation as you would in a normal browser window.
2. Depending on your isolation profile settings, the file downloads either directly to your isolation browser's temporary Protected Storage or to your device's local storage. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access).
3. Go to the **Zero Trust Mode** menu and select the **Protected Storage** icon. Optionally, you can click **View** in the notification that appears when the file is downloaded to Protected Storage successfully. See image.
4. From the list of downloads, double-click the file. A new tab within the isolation browser opens to display the rendered file for viewing.

Depending on the policies related to your isolation profile settings, some files might not be viewable or downloadable in isolation. To learn more, see [Sandbox Integration with Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/about-sandbox-integration-zero-trust-browser).

## Printing Content in Isolation

You can print web pages, inline content, and files from an isolated browser.

Disabling the printing feature for an isolation profile disables all possibility of being able to print the web page or document that is rendered in isolation. When printing is disabled on an isolation profile, the user cannot see the print option from the right-click menu or the Print icon in the Zero Trust Mode menu. If the user tries to select File > Print from the browser menu, or enter the key command `CTRL/CMD+P` shortcut, a message appears noting that this ability is disabled by policy.

To print from your isolated browser:

1. Select the **Print** icon on the [Zero Trust Mode menu](https://help.zscaler.com/zero-trust-browser/using-zero-trust-mode-menu-native-browser-experience)or use [the right-click menu](https://help.zscaler.com/zero-trust-browser/using-right-click-menu-isolation). You can also use the commands Ctrl+P on Windows devices or CMD+P on Mac devices.
2. Depending on what you are trying to print, different settings windows appear before the Print preview.
  - If you are printing a web page or hyperlink that requires choosing sections of the page to print, the **Print**checklist appears. In the **Print**checklist:
    1. Selectthe sections of the web page to print. The isolated browser automatically creates sections of the page to choose from.
    2. Click **Print**. When in mobile isolation, the appearance of the print button depends on the mobile device. To learn more, see [Mobile User Experience in Isolation](https://help.zscaler.com/zero-trust-browser/mobile-user-experience-isolation). See image.
  - If you are printing Office files, the **Office file settings**window appears. In the **Office file settings**window: See image.
    1. Select the number of **Pages to print**: all, current page, current view, or specific pages.
    2. (Optional) Select the checkboxes to include comments or annotations.
    3. Select the **Print Quality**: **High** or **Normal**.
    4. (Optional) Select the option to **Add Watermark**.
    5. Click **Print**.
3. The **Print details** window appears in a new tab in the isolation browser. In the **Print details** window: See image.
  1. If printing inline content, select the number of pages to print: **All**, or a quantity from the drop-down menu.
  2. Select the **Layout**: **Portrait** or **Landscape**.
  3. Select the **Page size** for the print job.
  4. Select the number of **Pages per sheet**.
  5. Select the **Margins**of the printed pages: Choose the **Default** or enter your own dimensions.
  6. Select the **Scale**of the printed pages: Choose the **Default** or enter your own dimensions.
  7. Select the checkbox for **Header and footers** and **Background graphics**.
  8. Click **Print**.

1. Go to the **Zero Trust Mode** menu and click the **Protected Storage** icon.
2. Click **Upload File**. See image.

1. Click to upload a file to the isolated website (e.g., File Upload dialog box). The **Where do you want to upload from?** window appears.
2. In the **Where do you want to upload?** window, select **My Computer**. See image.
3. Select your preferred files, then click the button to open them and complete the upload.

1. Click to upload a file to the isolated website (e.g., File Upload dialog box). The **Where do you want to upload from?** window appears.
2. In the **Where do you want to upload?** window, select **Protected Storage.** See image.
3. Select your preferred files, then click the button to open them and complete the upload. See image.

[Image: The password-protected file window in Zero Trust Cloud Browser]

[Image: The Upload File button in Protected Storage within Zero Trust Cloud Browser]

[Image: Upload from your local machine to an isolated website in Zero Trust Cloud Browser]

[Image: Upload from Protected Storage to an isolated website in Zero Trust Cloud Browser]

[Image: Select files to upload from Protected Storage]

[Image: View a downloaded file in Protected Storage]

[Image: Select sections of inline content to print]

[Image: Office file settings print window]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/understanding-authentication-bridge-smart-card-authentication-isolation","lastmod":"2026-12-17T08:24Z","nid":"1546626"} -->
## Understanding Authentication Bridge for Smart Card Authentication in Isolation

- Source: https://help.zscaler.com/zero-trust-browser/understanding-authentication-bridge-smart-card-authentication-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Understanding Authentication Bridge for Smart Card Authentication in Isolation
- Last modified: 2026-12-17T08:24Z
- Summary: Information on the Authentication Bridge for smart card authentication in isolation.

Zero Trust Browser provides the Authentication Bridge capability so that users can authenticate via smart card (YubiKey) to securely access web applications from managed or unmanaged devices during an isolation session.

When a user logs in to an application via an allowed identity provider (IdP) during an isolation session, Authentication Bridge proxies the authentication directly between the local browser and the IdP.

## Enabling Authentication Bridge for Smart Card Authentication

Enabling the Authentication Bridge capability for smart card authentication in isolation requires deploying the [Zero Trust Browser Extension](https://help.zscaler.com/zero-trust-browser/understanding-browser-extension) and specifying allowed IdP hostnames in the Zscaler Admin Console. To deploy the browser extension, see [Zero Trust Browser Documentation](https://deployztbrowser.com/docs/). Additionally, refer to the following configuration requirements needed to prevent conflicts with the extension so it functions properly.

### IdP Configuration

Admins must enable the Smart Card MFA (multi-factor authentication) setting for users in their individual isolation profiles in Zscaler Admin Console. When you enable this setting for the isolation profile, you are prompted to provide the hostnames of the allowed IdPs (e.g., zscaler.okta.com). To learn more, see [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access).

Specifying an allowed list of IdP hostnames might require iterative testing because IdPs often use multiple hostnames throughout authentication flows.

IdPs compatible with SAML 2.0 (Okta, Microsoft Entra, Ping Identity, etc.) are supported by Authentication Bridge for smart card authentication. The IdPs must be publicly accessible, so they are reachable directly from the browser extension.

### Network and Firewall Configuration

To ensure proper tunneling and connectivity, you must implement specific network exceptions.

Your organization's firewalls must permit HTTPS CONNECT requests to isolation endpoints. Layer 7 firewall rules must not block the CONNECT method or restrict tunneling to these destinations, even if standard TCP 443 egress is allowed.

Inline transparent proxies must be configured to pass through CONNECT traffic to isolation endpoints without interception. Performing SSL inspection or terminating CONNECT requests at the proxy level breaks the tunnel.

### Proxy and Browser Configuration

The browser extension relies on modifying proxy behaviors during the authentication flow and therefore must be able to securely control the browser's proxy configuration.

For this reason, you must ensure that your organization's MDM policies do not continuously enforce a fixed proxy configuration (e.g., via Group Policy Objects or Chrome cloud policy). Concurrent enterprise policy pushes can revert the extension's modifications in the middle of a request, breaking the authentication flow.

Furthermore, do not allow other extensions to block or compete for these proxy settings. If any other extension or the user device blocks the extension from changing the proxy configuration, users see an error.

## Error Handling

In case of authentication issues, the extension supports the following error messages with recommended actions for your organization's end users:

| Error Code | Error | Error Message | End User Action |
| --- | --- | --- | --- |
| ZTB-SC-001 | Extension not installed | "Authentication Bridge requires the Zscaler browser extension. Please contact your IT administrator and reference error code ZTB-SC-001." | Contact your IT administrator and provide error code ZTB-SC-001. |
| ZTB-SC-002 | Extension communication failure | "Unable to communicate with the Zscaler browser extension. Please close and reopen your browser. If the problem persists, contact your IT administrator and reference error code ZTB-SC-002." | Close and reopen the browser. If the issue persists after restart, contact your IT administrator with error code ZTB-SC-002. |
| ZTB-SC-003 | IdP URL configuration missing or invalid | "Authentication Bridge is not configured for this application. Please contact your IT administrator and reference error code ZTB-SC-003." | Contact your IT administrator and provide error code ZTB-SC-003 and the name and URL of the application being accessed. |
| ZTB-SC-004 | Proxy auto-configuration (PAC) configuration conflict (The extension cannot set the proxy because it's blocked by policy or another extension, and the routing probe fails.) | "Authentication Bridge could not be started because browser network settings could not be updated. Please contact your IT administrator and reference error code ZTB-SC-004." | Contact your IT administrator and provide error code ZTB-SC-004. |
| ZTB-SC-005 | SAML assertion interception failure (e.g., timeout) | "The sign-in process timed out. Please try again. If the problem persists, contact your IT administrator and reference error code ZTB-SC-005." | Click **Retry** if offered by the client. If the issue persists across multiple attempts, contact your IT administrator with error code ZTB-SC-005 and the application name. |
| ZTB-SC-009 | Proxy controlled by another extension | "A browser extension conflict is preventing Authentication Bridge. Please contact your IT administrator and reference error code ZTB-SC-009." | Contact your IT administrator and provide error code ZTB-SC-009. |
| ZTB-SC-010 | PAC merge failure | "Authentication Bridge could not be started because your existing browser network configuration could not be applied. Please try again. If the problem persists, contact your IT administrator and reference error code ZTB-SC-010." | Try signing in again. If the problem persists, contact your IT administrator with error code ZTB-SC-010. |
| ZTB-SC-011 | Restoration failure after flow completion | "Browser network settings may not have been fully restored after the Authentication Bridge flow. If you experience connectivity issues, please restart your browser. If the problem persists, contact your IT administrator and reference error code ZTB-SC-011." | Restart the browser. If connectivity issues persist after restart, contact your IT administrator with error code ZTB-SC-011. |
| ZTB-SC-012 | Dirty state detected on startup (i.e., crash recovery) | No error displayed—the extension silently restores the proxy configuration. A brief informational notification might be shown. | No action required. If connectivity issues are observed, restart the browser. |
| ZTB-SC-013 | Concurrent authentication flow already active | "Another sign-in attempt is already in progress. Please finish or cancel it before starting a new one. (Error code: ZTB-SC-013)" | Finish or cancel the active sign-in attempt, then start the new one again. |
| ZTB-SC-014 | Authentication tab closed | "Your sign-in attempt was cancelled because the authentication tab was closed. Please start the sign-in process again and keep the authentication tab open until it completes. (Error code: ZTB-SC-014)" | Start the sign-in process again and keep the authentication tab open until it completes. |
| ZTB-SC-015 | IdP proxy session token expired | "Your sign-in attempt has expired. Please start the sign-in process again. (Error code: ZTB-SC-015)" | Start the sign-in process again to obtain a new IdP proxy session token. |
| ZTB-SC-016 | Invalid or unstartable IdP redirect | "We couldn't start your sign-in process. Please try signing in again. If the problem persists, contact your IT administrator. (Error code: ZTB-SC-016)" | Try signing in again. If the problem persists, contact your IT administrator with error code ZTB-SC-016. |
| ZTB-SC-017 | Authentication tab creation failure | "We couldn't open the authentication tab. Please try signing in again. If the problem persists, contact your IT administrator. (Error code: ZTB-SC-017)" | Try signing in again. If the problem persists, contact your IT administrator with error code ZTB-SC-017. |
| ZTB-SC-018 | Authentication page navigation failure | "We couldn't load the sign-in page in the authentication tab. Please try signing in again. If the problem persists, contact your IT administrator. (Error code: ZTB-SC-018)" | Try signing in again. If the problem persists, contact your IT administrator with error code ZTB-SC-018. |
| ZTB-SC-019 | SAML containment rule installation failure | "We couldn't start your sign-in process safely. Please contact your IT administrator. (Error code: ZTB-SC-019)" | Contact your IT administrator and provide error code ZTB-SC-019. |
| ZTB-SC-020 | IdP navigation or connectivity failure | "We couldn't connect to the sign-in page. Please try signing in again. If the problem persists, contact your IT administrator. (Error code: ZTB-SC-020)" | Try signing in again. If the problem persists, contact your IT administrator with error code ZTB-SC-020. |
| ZTB-SC-021 | SAML assertion delivery failure | "We couldn't complete your sign-in process. Please start the sign-in process again. If the problem persists, contact your IT administrator. (Error code: ZTB-SC-021)" | Start the sign-in process again. If the problem persists, contact your IT administrator with error code ZTB-SC-021. |
| ZTB-SC-022 | Authentication flow state persistence failure | "We couldn't continue your sign-in process. Please start the sign-in process again. If the problem persists, contact your IT administrator. (Error code: ZTB-SC-022)" | Start the sign-in process again. If the problem persists, contact your IT administrator with error code ZTB-SC-022. |
| ZTB-SC-023 | Authentication flow cleanup failure | "A problem occurred after your sign-in attempt. Please contact your IT administrator. (Error code: ZTB-SC-023)" | Contact your IT administrator and provide error code ZTB-SC-023. |
| ZTB-SC-024 | Browser proxy control unavailable | "The required browser extension cannot prepare your browser for sign-in. Please contact your IT administrator. (Error code: ZTB-SC-024)" | Contact your IT administrator and provide error code ZTB-SC-024. |
| ZTB-SC-025 | IdP proxy token acquisition failure | "We couldn't start your sign-in process. Please try signing in again. If the problem persists, contact your IT administrator. (Error code: ZTB-SC-025)" | Try signing in again. If the problem persists, contact your IT administrator with error code ZTB-SC-025. |
| ZTB-SC-026 | SAML assertion replay failure | "We couldn't complete your sign-in process. Please start the sign-in process again. If the problem persists, contact your IT administrator. (Error code: ZTB-SC-026)" | Start the sign-in process again. If the problem persists, contact your IT administrator with error code ZTB-SC-026. |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/understanding-browser-control-policy","lastmod":"2026-11-18T06:57Z","nid":"1547239"} -->
## Understanding the Browser Control Policy

- Source: https://help.zscaler.com/zero-trust-browser/understanding-browser-control-policy
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Policy Management > Internet & SaaS Policies > Understanding the Browser Control Policy
- Last modified: 2026-11-18T06:57Z
- Summary: Information on the Browser Control policy and how to enable warnings for browsers, plugins, and applications as well as block browsers and their versions.

You can define a Browser Control policy to warn users about going to the internet when they are using outdated or vulnerable browsers, plugins, and applications. The Zscaler service examines browser versions and patches (including beta browsers), internet applications (e.g., Adobe Flash, Sun Java, Apple QuickTime), and media-download applications (e.g., Windows Media Player).

You can also reduce the security risk of your organization by blocking the use of browsers or specific browser versions that are older or that have known vulnerabilities. The Zscaler Admin Console displays the latest 12 versions for most browsers.

The Zscaler service has Secure Browsing reports that you can run to track the use of vulnerable browsers, plugins, and applications, and then modify your Browser Control policy if needed. To learn more, see [Viewing Secure Browsing Reports](https://help.zscaler.com/zero-trust-browser/viewing-secure-browsing-reports).

To see how this policy fits into the overall order of policy enforcement, see [Understanding Policy Enforcement](https://help.zscaler.com/zia/understanding-policy-enforcement).

## Recommended Browser Control Policy

Zscaler recommends that you configure the following Browser Control policy when using vulnerable browsers:

- Enable **Enable Checks & User Notification**.
- Disable **Allow All Browsers**.

See image.

Browser Control policy settings only work for non-Zscaler Client Connector traffic. If Zscaler Client Connector is enabled, the Browser Vulnerability Protection settings do not take effect. Browser Blocking settings still take effect if Zscaler Client Connector is enabled.

To learn more, see [Configuring a Browser Control Policy](https://help.zscaler.com/zero-trust-browser/configuring-browser-control-policy).

[Image: Enable Checks & User Notification and disable Allow All Browsers on the Browser Control page]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/understanding-browser-extension","lastmod":"2026-11-06T14:19Z","nid":"1535457"} -->
## Understanding Browser Extension

- Source: https://help.zscaler.com/zero-trust-browser/understanding-browser-extension
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Browser Extension > Understanding Browser Extension
- Last modified: 2026-11-06T14:19Z
- Summary: Information about Browser Extension for Zero Trust Browser.

Browser Extension for Zero Trust Browser is a lightweight solution providing seamless and secure enterprise access from any browser.

The extension transforms existing browsers into a secure enterprise access point by adding browser detection and response (BDR), data loss prevention (DLP), and device trust capabilities. This enables organizations to monitor and control browser-based threats and sensitive data interactions in real time—without depending solely on traditional endpoint or network-centric security controls.

The solution is built on three core components:

- **Browser Extension**: Delivers secure web access and advanced data protection directly within the browser session, including support for certificate-pinned applications and websites.
- **Optional Agent**: Enforces device posture and trust-based access controls to ensure that only compliant devices can access protected resources.
- **Cloud Browser**: Provides isolated access to private applications, keeping user activity and sensitive data protected within a secure browsing environment.

[Image: Zero Trust Browser Extension architecture]

## Key Features

Browser Extension supports the following features:

- **Adaptive App Access**: Enforcement of device posture controls to ensure that only compliant devices can access sensitive business applications.
- **Browser-Based Threat Protection**: Robust defense against malicious extensions, identity-based attacks, and emerging web threats.
- **Data Exfiltration Prevention**: Advanced security controls, including screenshot protection and keystroke logger prevention.

Device posture controls, screenshot protection, and keystroke logger prevention require the lightweight agent to be installed along with the extension.

To get Browser Extension, contact Zscaler Support. For deployment information, see [Zero Trust Browser Documentation](https://deployztbrowser.com/docs/).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/understanding-cloud-browser","lastmod":"2026-09-09T06:39Z","nid":"1542917"} -->
## Understanding Cloud Browser

- Source: https://help.zscaler.com/zero-trust-browser/understanding-cloud-browser
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Understanding Cloud Browser
- Last modified: 2026-09-09T06:39Z
- Summary: Information about Cloud Browser for Zero Trust Browser (formerly Zscaler Isolation), including traffic flow, architecture, as well as integrations with Internet & SaaS and Private Access.

Zero Trust Browser (formerly Zscaler Isolation) provides the Cloud Browser to isolate users from potentially harmful content on the internet. This is done by loading the accessed web page on a remote browser in any one of the many Zscaler data centers across the globe, and streaming the rendered content as a stream of pixels of Web Graphic Library (WebGL) instructions to the user's native browser.

Isolating web pages on an ephemeral, remote browser ensures that the HTML files, CSS files, JavaScript files, and any other active content served by the accessed web page never reach the user's machine or the corporate network, thus ensuring an air gap between the user and the web page they access.

Cloud Browser not only provides the capability to isolate web pages, but also allows the user to view file types in isolation without requiring a download of the files to their local machine.

This feature is fully integrated with [Internet & SaaS (ZIA)](https://help.zscaler.com/zero-trust-browser/configuring-internet-and-saas-for-zero-trust-browser) and [Private Access (ZPA)](https://help.zscaler.com/zpa/about-isolation-policy), allowing the admin of an organization to granularly define what web traffic should be isolated and which policies need to be applied to the isolated traffic. The traffic egressing the isolation browser is also passed through the Public Service Edges for Internet & SaaS before reaching the internet web page being accessed.

In addition to the security policies enforced by Internet & SaaS, Cloud Browser provides additional data exfiltration security controls, which enable an organization to control the level of interaction the user can have with the isolated web page.

## Traffic Flow

The internet-bound web traffic is forwarded to the Public Service Edge using a GRE tunnel, Zscaler Client Connector, or any of the other Zscaler-recommended traffic-forwarding methods. If the accessed URL meets the qualifications for a URL filtering policy in Internet & SaaS created by the admin to isolate the traffic, the Zscaler service redirects the HTTP/HTTPS request to the isolation profile.

The user's browser follows the redirect and forwards the request to Cloud Browser based on the isolation profile configured in the policy. Cloud Browser accepts the request and assigns a temporary, remote browser for the user. The remote browser then makes a connection to the original URL that the user intended to access, and the web page is loaded on the remote browser. This request to the original web page is also routed through the nearest Public Service Edges, and the traffic is evaluated against all [the policies defined for the user in Internet & SaaS](https://help.zscaler.com/zero-trust-browser/configuring-internet-and-saas-for-zero-trust-browser) by the admin.

[Default isolation profiles](https://help.zscaler.com/zero-trust-browser/default-isolation-profiles-zero-trust-browser) are automatically created for all organizations when they have Cloud Browser. You can also manually create multiple isolation profiles for both [Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access) in the [Zscaler Admin Console](https://help.zscaler.com/unified/signing-zscaler-admin-console).

## Architecture

The structure consists of multiple engines that work together to forward and convert traffic. When the user's traffic reaches the Cloud Browser, it creates an endpoint container for the user on the cloud. The Chromium rendering engine makes a connection to the web page that the user has requested, and renders the content of that web page. The rendered web page is processed by the proprietary experience engine, which then converts it into a stream of images and WebGL instructions that are delivered to the user's native browser over a secure HTTPS connection.

Each user redirected to Cloud Browser is allocated an endpoint container, and all subsequent requests that utilize the isolation profile use the same container. The containers are destroyed if a user manually logs out of the isolation session, or if the default idle timeout of 10 minutes is reached.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/understanding-enterprise-browser","lastmod":"2026-11-19T08:20Z","nid":"1541211"} -->
## Understanding Enterprise Browser

- Source: https://help.zscaler.com/zero-trust-browser/understanding-enterprise-browser
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Enterprise Browser > Understanding Enterprise Browser
- Last modified: 2026-11-19T08:20Z
- Summary: Information about Enterprise Browser for Zero Trust Browser.

Enterprise Browser for [Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/what-is-zero-trust-browser) is a dedicated, hardened Chromium browser that protects users from everyday browser-based threats and allows them to securely access SaaS applications and private web, Remote Desktop Protocol (RDP), SSH, and Virtual Network Computing (VNC) applications.

Traditional security technologies are not designed to focus on securing daily browser execution, and they often lack the needed layers of protection for all the complex operations that browsers perform. Enterprise Browser enables organizations to detect, investigate, and control browser-native threats and sensitive data interactions in real time.

Zscaler Enterprise Browser protects organizations without relying solely on traditional endpoint or network-centric controls. Instead, it combines several proactive methods: threat prevention, data encryption, and policy enforcement. Additionally, it continuously monitors malicious actions occurring inside browser sessions and fully analyzes user behavior as soon as the user starts interacting with web content.

Enterprise Browser prevents common attacks on users that occur in daily operations within browsers, such as:

- Accessing SaaS applications
- Uploading or downloading files
- Using browser extensions
- Interacting with generative AI (Gen AI) platforms
- Authenticating to cloud services
- Browsing internal and external websites
- Sharing sensitive information through collaboration tools

To get Enterprise Browser, contact Zscaler Support. For deployment information, see [Zero Trust Browser Documentation](https://deployztbrowser.com/docs/).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/understanding-enterprise-browser-mobile","lastmod":"2026-12-11T06:06Z","nid":"1546247"} -->
## Understanding Enterprise Browser for Mobile

- Source: https://help.zscaler.com/zero-trust-browser/understanding-enterprise-browser-mobile
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Enterprise Browser > Understanding Enterprise Browser for Mobile
- Last modified: 2026-12-11T06:06Z
- Summary: Information about Enterprise Browser for Mobile.

Enterprise Browser for Zero Trust Browser is available as a native mobile application for iOS, iPadOS, and Android.

On a personal or corporate phone or tablet, the Enterprise Browser mobile app provides a governed workspace that enforces policy, prevents data loss, and protects users from everyday browser-based threats.

See image.

## Key Features and Capabilities

The following table describes the key features and capabilities of the app:

| Feature | Capabilities |
| --- | --- |
| Site Visit and Content | Applies URL, category, and content policy to every page a user opens, and inspects the page as it renders for browser-borne threats such as phishing and fake login pages or malicious QR codes. Unauthorized or unsafe pages are blocked or accompanied by a warning, the policy rule that was triggered is recorded, and users can raise a time-boxed exception request for administrator review. |
| Clipboard (Copy and Paste) | Governs copy and paste at the browser boundary. Copying from a managed application, pasting into an unsanctioned site, and moving content into a personal application on the same device are each subject to policy, and clipboard activity is recorded for investigation. |
| File Access (Uploads and Downloads) | Controls files moving in both directions. Uploads to unsanctioned storage services and uploads from the camera roll or device storage can be blocked or restricted to approved destinations, downloads can be restricted where the mobile platform allows it, and browser-based file transfers are recorded. |
| User Input and Masking | Inspects what users type or submit into web forms and applies the policy outcome, which can allow, warn, block, or mask the content, so that sensitive values are not exposed to an untrusted page. |
| Generative AI | Places guardrails around AI use inside the browser. Prompt content, file uploads to AI services, and clipboard transfers into AI tools are all subject to policy, so that users can keep using these tools without exposing sensitive data to them. |
| Output Control (Print and Watermarking) | Restricts printing from sensitive applications and watermarks browser sessions for improved accountability and traceability. The watermark identifies the signed-in user, which deters photography and resharing. |
| Device Trust and Screenshot Protection | Evaluates device posture before a protected application is opened, and restricts screen capture and screen recording inside the app so that on-screen content cannot be exfiltrated from the device. |

To learn more about Enterprise Browser for Mobile, contact your Zscaler Account team.

[Image: Enterprise Browser mobile app]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/understanding-isolation-miscellaneous-and-unknown-category-internet-and-saas","lastmod":"2026-11-06T09:49Z","nid":"1518406"} -->
## Understanding Isolation of Miscellaneous & Unknown Category in Internet & SaaS

- Source: https://help.zscaler.com/zero-trust-browser/understanding-isolation-miscellaneous-and-unknown-category-internet-and-saas
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Policy Management > Internet & SaaS Policies > Understanding Isolation of Miscellaneous & Unknown Category in Internet & SaaS
- Last modified: 2026-11-06T09:49Z
- Summary: Information about using Zscaler Zero Trust Browser (formerly Zscaler Isolation) for the Miscellaneous and Unknown category in Internet & SaaS.

Admins who have [Zscaler Zero Trust Browser (formerly Zscaler Isolation) integrated with Internet & SaaS (ZIA)](https://help.zscaler.com/zero-trust-browser/configuring-internet-and-saas-for-zero-trust-browser) have the ability to isolate [URL categories](https://help.zscaler.com/zia/about-url-categories) using [Internet & SaaS policies](https://help.zscaler.com/zia/configuring-smart-browser-isolation-policy). Depending on your organization's level of [Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/what-is-zero-trust-browser)access, you might only have the ability to isolate the category *Miscellaneous & Unknown*.

If you have the Miscellaneous & Unknown Category subscription, Zero Trust Browser makes a preconfigured [isolation profile](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) for you when you first log in. This profile is different from the [default isolation profiles](https://help.zscaler.com/zero-trust-browser/default-isolation-profiles-zero-trust-browser) that are made for different levels of Zero Trust Browser access upon first login. Additionally, an Internet & SaaS URL filtering rule with the category of Miscellaneous & Unknown is automatically created. The rule is disabled by default for existing tenants, but it is enabled by default for new tenants.

The fields for this profile have certain functionalities permanently enabled, others permanently disabled, and some that the admin can change. The following are the settings automatically defined for this isolation profile:

- **Name**: Misc & Unknown
- **Enable Turbo Mode**: Enabled
- **PAC File URL**: Use Recommended PAC file URL
- **Override PAC File**: Disabled
- **Enable Debug Mode**: Disabled
- **Root Certificate**: Default Zscaler Root Certificate
- **Allow Copy & Paste From**: Disabled
- **Allow File Transfer**: Disabled
- **Allow Print**: Disabled
- **Read-Only Isolation**: Enabled
- **View office files in Isolation**: Disabled
- **Allow local browser rendering**: Disabled
- **Application Deep Linking**: Disabled
- **Votiro CDR**: Disabled
- **Region Selection**: All
- **Isolation Banner**: Default
- **Persist Browser Isolation URL bar**: Disabled
- **Isolation Experience**: Native Browser Experience
- **Enable Watermarking**: Disabled
- **Persistent State**: Disabled

Admins can [edit](https://help.zscaler.com/zero-trust-browser/editing-isolation-profile-internet-and-saas) the following fields after the preconfigured profile is created:

- Turbo Mode
- Debug Mode
- Root Certificate
- Read-Only Isolation
- Region Selection

To learn more, see [Editing an Isolation Profile for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/editing-isolation-profile-internet-and-saas).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/understanding-language-translate-isolation","lastmod":"2026-11-18T07:12Z","nid":"1519151"} -->
## Understanding Language Translate for Isolation

- Source: https://help.zscaler.com/zero-trust-browser/understanding-language-translate-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Understanding Language Translate for Isolation
- Last modified: 2026-11-18T07:12Z
- Summary: Information about translation services provided by Google Translate for Zero Trust Browser.

Zero Trust Browser is beneficial to admins who want to provide their users with a secure web page browsing experience. Isolation provides a near-native browsing experience for users by utilizing various browser capabilities, including translation services.

For organizations that have global users, the majority of internet web pages can be served to them in multiple different languages. Common commercial browsers provide the ability to translate a web page from the language that appears by default into the language of the user's browser. Isolation provides the same capability, automatically translating a web page to the user's language when they begin a new isolated session. Depending on their local browser settings, the isolation container knows which language to render on the web page.

If a user would like to change the language settings, Zero Trust Browser also provides the option to manually select the desired language. After the isolation container fully renders, the user can access the translation settings by going to the Zero Trust Mode menu or the default options in the right-click menu. To learn more, see [Using the Zero Trust Mode Menu in Native Browser Experience](https://help.zscaler.com/zero-trust-browser/using-zero-trust-mode-menu-native-browser-experience) and [Using the Right-Click Menu in Isolation](https://help.zscaler.com/zero-trust-browser/using-right-click-menu-isolation).

Users have the option to translate the entire web page or to copy and paste selected text from the web page into the translation text box. They can use the drop-down menu to translate text to any language. To learn more about the language translation service, refer to the [Google Translate website documentation](http://translate.google.com/).

See image.

Admins can enable translation services for their users per isolation profile. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access).

In addition to translation, Zero Trust Browser supports language localization in isolation. With localization, the Zscaler-generated, isolation browser-specific elements, such as notifications, warnings, and menu items are rendered based on the user's browser language settings. Language localization in isolation is supported even if the translation services are disabled for the isolation profile.

[Image: Translate an entire web page or selected text]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/understanding-turbo-mode-isolation","lastmod":"2026-10-27T08:36Z","nid":"1506406"} -->
## Understanding Turbo Mode for Isolation

- Source: https://help.zscaler.com/zero-trust-browser/understanding-turbo-mode-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Understanding Turbo Mode for Isolation
- Last modified: 2026-10-27T08:36Z
- Summary: Information about the Turbo Mode feature for isolation.

Turbo Mode is an alternative to pixel streaming. It allows the transfer of rendered information from an isolated browser to a local browser as an instruction set. This method of rendering is much faster and much less bandwidth intensive than pixel streaming. It also promises a higher frame rate, ensuring a smooth isolated browsing experience. The capability provides a near-native experience.

Turbo Mode functions by taking browser instructions from the Zero Trust Browser platform and rendering the output natively to an end user's browser. This arrangement eliminates the requirement to stream the isolated content to a browser and is far more efficient with limited internet bandwidth. Turbo Mode is fully functional on most modern desktops and mobile devices. There is no compromise to security if you enable Turbo Mode on an isolation profile. Web content is processed on isolation containers, and only the rendered content appears in the end user's browser. As a result, no code is executed locally on the device.

The user's device must have hardware acceleration enabled, with support for WebGL and WebGL2, in order to utilize Turbo Mode.

When Turbo Mode is enabled, the user experiences the following benefits:

- Rendering of web content at up to 50 frames per second.
- Caching of rendering instructions, which facilitates faster scrolling of a web page with the transfer of minimal to no additional data.
- Seamless transitions between animations and screen movements without screen scraping or lag.

Admins must enable this feature in the user's isolation profile. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access). Turbo Mode is not supported for Internet Explorer 11. For Safari, Turbo Mode requires version 18 or later.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/understanding-votiro-integration-zero-trust-browser","lastmod":"2026-11-06T09:48Z","nid":"1486761"} -->
## Understanding Votiro Integration for Zero Trust Browser

- Source: https://help.zscaler.com/zero-trust-browser/understanding-votiro-integration-zero-trust-browser
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Policy Management > Internet & SaaS Policies > Understanding Votiro Integration for Zero Trust Browser
- Last modified: 2026-11-06T09:48Z
- Summary: Information about using Votiro CDR with Zscaler Zero Trust Browser (formerly Zscaler Isolation).

When your organization is using Zscaler Zero Trust Browser (formerly Zscaler Isolation), any file downloaded or uploaded to the isolation container is inline scanned to ensure that the file does not contain malware. The integration of [Votiro](https://votiro.com/) and Internet & SaaS (ZIA) adds additional coverage for files accessed while in isolation by providing further inline scanning for malicious content. To learn more, see [Understanding Partner Integrations](https://help.zscaler.com/zia/understanding-partner-integrations).

Votiro allows supported files downloaded from, or uploaded to, internet destinations to be sanitized by their Content Disarm and Reconstruction (CDR) services. These CDR services consume the original file being transacted, and return to the user a file in the same format as the original file, but sanitized. This ensures that the active content is either stripped out or replaced with a sanitized model, ensuring that the file itself cannot be used for malicious purposes.

If you are a Zero Trust Browser admin with access to the [Votiro Secure File Gateway for Web Downloads and Uploads](https://votiro.com/guides/what-is-content-disarm-and-reconstruction-cdr/), you can use Votiro as part of your Internet & SaaS isolation profile configuration. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas).

For the complete procedure on how to configure Votiro and Zero Trust Browser for Internet & SaaS, see the [Zscaler and Votiro Deployment Guide](https://help.zscaler.com/zscaler-technology-partners/zscaler-and-votiro-deployment-guide).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/user-experience-modes-isolation","lastmod":"2026-11-10T13:37Z","nid":"1386596"} -->
## User Experience Modes in Isolation

- Source: https://help.zscaler.com/zero-trust-browser/user-experience-modes-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > User Experience Modes in Isolation
- Last modified: 2026-11-10T13:37Z
- Summary: Information about the types of user experience modes in isolation.

Zero Trust Browser allows admins to select an isolation browser experience for their [Internet & SaaS (ZIA)](https://help.zscaler.com/zero-trust-browser/about-isolation-profiles-for-internet-and-saas) and [Private Access (ZPA)](https://help.zscaler.com/zero-trust-browser/about-isolation-profiles-private-access) users. The two options are Native Browser Experience and Browser-in-Browser Experience.

## Native Browser Experience

Native Browser Experience is a way for users to benefit from the security of isolation while keeping the look and feel of their original browser window. For example, the [Zero Trust Mode menu](https://help.zscaler.com/zero-trust-browser/using-zero-trust-mode-menu-native-browser-experience) and other session controls are hidden from view when a user enters the isolated session, which gives them a more typical web browsing experience. Though the menu is hidden from view by default, it is still accessible by navigating to the checkmark [Zero Trust Mode](https://help.zscaler.com/zero-trust-browser/using-zero-trust-mode-menu-native-browser-experience) icon. Other isolation features such as tab affinity are also disabled by default, but can still be accessed in this mode. To learn more, see [Using the Zero Trust Mode Menu in Native Browser Experience](https://help.zscaler.com/zero-trust-browser/using-zero-trust-mode-menu-native-browser-experience).

See image.

Native Browser Experience is different from enabling Original URL. In Native Browser Experience, the entire isolation container is hidden, not just the isolation URL. Original URL essentially means that you completely leave isolation, whereas you don't in Native Browser Experience. To learn more, see [Original URL for Isolation](https://help.zscaler.com/zero-trust-browser/original-url-isolation).

## Browser-in-Browser Experience

Browser-in-Browser Experience presents the isolation window in addition to the user's original browser window that contains it. In this mode, the user can see all elements of the native browser window, as well as the isolation browser window controls. The isolation URL can be copied, reloaded, and manually edited in this mode. When the isolation session is initiated, the user sees the address bar of the isolation browser and the additional menus and controls provided by Zero Trust Browser. In this mode, the URL bar is editable, allowing the user to input the URL of their choice and browse to the desired web page if allowed by the defined policy.

Another feature of this mode is tab affinity. This means that the tabs opened for one isolation session cannot be carried over to a separate browser window, even if it is another isolated session. Each tab only corresponds with the native browser from which it came.

In Browser-in-Browser Experience mode, each tab on the native browser is mapped to a tab on the isolation browser. When a user is in an isolation session that is initiated with Browser-in-Browser mode enabled, the user cannot see multiple tabs of the isolation browser displayed in the single native browser window. If a user opens a new tab in the isolation browser, a new tab on the native browser is launched, providing access to the new tab on the isolation container.

See image.

Browser-in-Browser Experience is not available if the admin selects Original URL in the Security settings during profile configuration. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access).

## Selecting an Isolation Experience for Users

Admins can choose the isolation experience for users within individual isolation profiles. This option is available when [creating](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [editing](https://help.zscaler.com/zero-trust-browser/editing-isolation-profile-internet-and-saas) Internet & SaaS isolation profiles, as well as when [creating](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access) and [editing](https://help.zscaler.com/zero-trust-browser/editing-isolation-profile-private-access) Private Access isolation profiles.

See image.

[Image: Native Browser Experience mode view]

[Image: The Browser-in-Browser Experience mode view shows a banner notification and a second URL bar]

[Image: Edit Isolation User Experience for a user's isolation profile]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/using-browser-extensions-isolation","lastmod":"2026-12-17T06:45Z","nid":"1542899"} -->
## Using Browser Extensions in Isolation

- Source: https://help.zscaler.com/zero-trust-browser/using-browser-extensions-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Using Browser Extensions in Isolation
- Last modified: 2026-12-17T06:45Z
- Summary: Information about using browser extensions in an isolation session for Zero Trust Browser.

Zero Trust Browser supports the use of select browser extensions during an isolation session. Browser extensions such as password managers (e.g., 1Password), Grammarly, and the Okta Browser Plugin play a critical role in key use cases like login assistance, customer support, and credential management. For example, browser extensions can securely prepopulate usernames and passwords for contractors accessing sensitive applications, ensuring secure access without exposing credentials. Similarly, tools like Grammarly support effective communication in scenarios such as call center operations.

Enabling the use of browser extensions in isolation ensures seamless integration of productivity and security tools, supporting critical business workflows and enhancing authentication processes. Administrators can enable browser extensions for users when configuring isolation profiles for Internet & SaaS (ZIA) and Private Access (ZPA) in the Zscaler Admin Console. Admins can configure up to five browser extensions for a single isolation profile. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access).

See image.

When browser extensions are enabled for isolation profiles, the following functionalities are available for users:

- Users can access their configured browser extensions from the Zero Trust Mode menu while in an isolation session. To learn more, see [Using the Zero Trust Mode Menu in Native Browser Experience](https://help.zscaler.com/zero-trust-browser/using-zero-trust-mode-menu-native-browser-experience).
- If the user authenticates to a browser extension, then the authenticated state of the extension is preserved if Persistent State is enabled. To learn more, see [Using Persistent State for Isolation](https://help.zscaler.com/zero-trust-browser/using-persistent-state-isolation).
- The isolated browser expires and closes after 10 minutes of user inactivity. When the user is assigned a new isolated container after idle timeout, the configured browser extensions are restored.

[Image: Enable browser extensions for users in their isolation profiles]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/using-clipboard-isolation","lastmod":"2026-12-18T06:06Z","nid":"1545419"} -->
## Using Clipboard in Isolation

- Source: https://help.zscaler.com/zero-trust-browser/using-clipboard-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Using Clipboard in Isolation
- Last modified: 2026-12-18T06:06Z
- Summary: Information on using Clipboard in isolation.

Zero Trust Browser allows for clipboard use during an isolation session. Depending on your isolation profile settings set by your administrator, you can do one of the following:

- Copy content from your local computer and paste to isolation.
- Copy content from isolation and paste to your local computer.
- Copy and paste content to and from your local computer and isolation.
- Neither copy nor paste content to or from your local computer and isolation.

To learn more about isolation profile settings, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access).

During an isolation session, you can access the clipboard from the Zero Trust Mode menu. Click the Clipboard icon to use clipboard functions (e.g., copy and paste) and view notifications about restrictions configured for your isolation profile. You can also view, search, and delete content stored in the clipboard. Content stored in the clipboard is limited to the last 25 items copied.

See image.

To learn more about the Zero Trust Mode menu and its options, see [Using the Zero Trust Mode Menu in Native Browser Experience](https://help.zscaler.com/zero-trust-browser/using-zero-trust-mode-menu-native-browser-experience).

To learn more about limitations related to clipboard data, see [Ranges & Limitations](https://help.zscaler.com/unified/ranges-limitations#Zero-Trust-Browser-ranges-and-limitations).

[Image: Clipboard functions in the Zero Trust Mode menu]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/using-debug-mode-isolation","lastmod":"2026-11-23T15:20Z","nid":"1479256"} -->
## Using Debug Mode for Isolation

- Source: https://help.zscaler.com/zero-trust-browser/using-debug-mode-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Using Debug Mode for Isolation
- Last modified: 2026-11-23T15:20Z
- Summary: Information about using Debug Mode for isolation.

When an issue occurs during an isolated session, users can start Debug Mode to troubleshoot the issue. This allows users to decipher whether the issue occurring is related to the isolated session itself or something else related to their web browsing. Native browsers allow users to troubleshoot in a few ways, usually with developer tools. An end user of Zero Trust Browser, however, cannot see these details that are typically available in the native browser. Debug Mode allows users to troubleshoot the issue without revealing confidential information.

Admins can enable Debug Mode for users in their isolation profiles. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access).

## Starting Debug Mode

To begin a debug mode session:

1. Click the checkmark**Zero Trust Mode** icon. To learn more, see [Using the Zero Trust Mode Menu in Native Browser Experience](https://help.zscaler.com/zero-trust-browser/using-isolation-menu-native-browser-experience).
2. Click the **Troubleshoot** icon.
3. Click **Start Debug Mode**. See image. A message appears asking you to confirm starting debug mode, and notes that the current isolation session will be terminated to begin a new one.
4. Click **Start**. See image. The web page reloads with the same URL and restarts the isolation session with debug mode activated. The blue **Debug Mode** icon appears in place of the **Troubleshoot**icon. See image. If you have multiple tabs open for one isolation session, only the selected tab enters debug mode. The other tabs in the existing session close automatically, and any information on those tabs is lost when the session restarts. If you open new tabs while in the restarted isolated session, the new tabs are automatically in debug mode.

## Stopping Debug Mode

To end a debug mode session:

1. Hover over the blue **Debug Mode** icon to show the red **Stop Debug Mode** icon, then click the **Stop Debug Mode** icon. See image. A message appears asking you to confirm ending debug mode.
2. Click **Stop**. See image. If you do not manually stop debug mode, it deactivates after a [timeout period of 10 minutes](https://help.zscaler.com/unified/ranges-limitations). If you end your isolation session while using debug mode, all data from the debugging is still captured. If you stop debug mode when there are multiple tabs open, the data from all tabs is captured. After debug mode stops, a message appears confirming it has concluded.
3. When debug mode ends, a ZIP file is automatically generated and downloaded to your device. The ZIP file is named in the format `debug_DDMMYY: TimeinUTC` and is encrypted by a password set by the admin. It includes data for the following:
  - **Console Logs**: Information from the website(s) accessed while in isolation.
  - **HTTP Archive format (HAR) Data**: Information about the isolated session.
  - **Netlog Data**: Information from the web browser used.
  - **Network Latency**: Information from the isolation network diagnostics tab. To learn more, see [Accessing Network Diagnostics in Isolation](https://help.zscaler.com/zero-trust-browser/accessing-network-diagnostics-isolation).
  - **General Information**: Information that pertains to the Zscaler service, such as:
    - User ID
    - Isolation profile name and ID
    - Internet & SaaS (ZIA) or Private Access (ZPA) tenant ID (including the cloud name)
    - Isolation tenant ID
    - Name space ID
    - Isolation region and cluster information
    - Expected cooperative transmission count (ECTX) received from Internet & SaaS
    - Isolation browser egress IP address
    - Internet & SaaS PAC file
    - Modified PAC file (if applicable)
    - Flow details (Internet & SaaS Flow/IdP Proxy Flow/Private Access Flow)
    - Correlation IDs (endpoint session ID, pod ID, etc.)

[Image: Start Debug Mode in Zero Trust Mode menu]

[Image: Start Debug Mode confirmation window]

[Image: Activated Debug Mode in the Zero Trust Mode menu]

[Image: Stop Debug Mode in Zero Trust Mode menu]

[Image: Stop Debug Mode confirmation window]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/using-persistent-state-isolation","lastmod":"2026-10-21T09:52Z","nid":"1516786"} -->
## Using Persistent State for Isolation

- Source: https://help.zscaler.com/zero-trust-browser/using-persistent-state-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Using Persistent State for Isolation
- Last modified: 2026-10-21T09:52Z
- Summary: Information about using the Persistent State feature for Zero Trust Browser.

The key benefit of Zero Trust Browser is that it provides users with the ability to access the internet within Chromium-based browsers that are in a sandboxed environment. The temporary format of this container is made possible by the idle timeout restriction, which causes the isolated browser to expire and close after 10 minutes of user inactivity. By default, all the data in that expired isolated browser is purged, along with all the isolated web content and the associated state. However, admins can enable a persistent state of the isolated browser. To ensure an intuitive browsing experience, isolation profiles with this feature enabled have sessions restored automatically upon user access.

To allow users to access this feature, admins must enable the Persistent State setting on the user's isolation profile. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access).

To initiate the persistent state feature for the isolation session, the user clicks the refresh button for the URL from within the isolated container. The browser then refreshes the URL and restarts the isolated session. If the user begins a brand-new isolation session, this action restores the user's authentication state for apps and browsing history from their last session. The only time it does not refresh the existing information is if this feature has been disabled for the user's isolation profile between the old and new session.

The persisting session information is backed up in an encrypted state to the Zscaler cloud. If the session with the persisting data is not restored for 15 days, the data is purged permanently. As soon as you disable persistent state for a user, their persisting session data is also purged. Persistent session data cannot exceed 100 MB. To learn more, see [Ranges & Limitations](https://help.zscaler.com/unified/ranges-limitations).

If a user attempts to restore a session three or more times without success, or the restored browser does not load, have them contact their Zero Trust Browser admin.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/using-redactive-sensitive-text-isolation","lastmod":"2026-11-10T13:34Z","nid":"1530774"} -->
## Using Redactive Sensitive Text for Isolation

- Source: https://help.zscaler.com/zero-trust-browser/using-redactive-sensitive-text-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Using Redactive Sensitive Text for Isolation
- Last modified: 2026-11-10T13:34Z
- Summary: Information about using the Redactive Sensitive Text feature for Zero Trust Browser.

[Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/what-is-zero-trust-browser) is a capability that organizations use to provide access to critical applications for users. It gives admins the ability to enforce security controls on multiple levels, such as:

- The restriction of clipboard use
- The restriction of uploading and downloading content
- The ability to enforce Data Loss Prevention (DLP) policies configured on Internet & SaaS (ZIA)

In this way, Zero Trust Browser helps an organization ensure that critical data does not get exposed. To learn more, see [About Data Loss Prevention](https://help.zscaler.com/zia/about-data-loss-prevention).

Enabling redactive sensitive text in your [Internet & SaaS isolation profiles](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) or [Private Access isolation profiles](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access) allows you to manage which sensitive information from which Internet & SaaS DLP engines is redacted for users during isolation. This information can include Social Security numbers, financial information, and other personal, private data that you want extra protection for.

When you enable redaction, you configure an isolation profile to hide certain text data. During an isolated session, the sensitive data on a web page is replaced with password-blocking symbols (e.g., ●●●●●) in real time. Printing is also subject to redaction. If a user tries to print sensitive data, Zero Trust Browser replaces the text with the password-blocking symbols.

Enabling redaction does not impact files, meaning that images, PDFs, or uploaded or downloaded file types still show sensitive data. To learn more, see [Transferring and Viewing Files in Isolation](https://help.zscaler.com/zero-trust-browser/transferring-and-viewing-files-isolation).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/using-right-click-menu-isolation","lastmod":"2026-11-30T11:40Z","nid":"1392986"} -->
## Using the Right-Click Menu in Isolation

- Source: https://help.zscaler.com/zero-trust-browser/using-right-click-menu-isolation
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Using the Right-Click Menu in Isolation
- Last modified: 2026-11-30T11:40Z
- Summary: How to use the right-click menu in isolation.

The right-click menu in isolation replicates the typical menu of functions that users normally see in a standard browser window. Depending on where a user is on a web page and which capabilities have been enabled for their isolation profile, different options display in the right-click menu.

The right-click menu is available in both Native Browser Experience Mode and Browser-in-Browser Experience Mode. The right-click menu is different from the [Zero Trust Mode menu](https://help.zscaler.com/zero-trust-browser/using-zero-trust-mode-menu-native-browser-experience), which is available in both modes but displays automatically only in Browser-in-Browser Experience Mode. To learn more, see [User Experience Modes in Isolation](https://help.zscaler.com/zero-trust-browser/user-experience-modes-isolation).

## Right-Click Menu Options by Web Page Location

If the web application you are accessing offers a custom right-click menu, then the application-specific right-click menu displays instead of the default isolation right-click menu.

### Default Isolation Right-Click Menu

When right-clicking anywhere on an isolated web page, you can:

- Reload
- Print
- Translate

If printing is disabled for your isolation profile, you cannot print the web page or document that is rendered in isolation. You cannot see the print option from the right-click menu, or the print button in the isolation bar. If you try to select the option of File > Print from the browser menu, or enter the key command `CTRL/CMD+P` shortcut, a message appears noting it is disabled by policy.

See image.

### Anchor Menu

When right-clicking a hyperlink, or any web element wrapped by a hyperlink, you can:

- Open Link in New Tab
- Copy Link Address

See image.

### Image Menu

When right-clicking an image, you can:

- Open Image in New Tab
- Save Image As...
- Copy Image Address

See image.

### Combined Anchor and Image Menu

When right-clicking an image wrapped by a hyperlink, you can:

- Open Link in New Tab
- Copy Link Address
- Open Image in New Tab
- Save Image As...
- Copy Image Address

See image.

### Selection Menu

When right-clicking a selection you have highlighted from the page, you can:

- Copy
- Copy link to highlight
- Print
- Translate selection to

See image.

### Text Field Menu

When right-clicking a text field element, you can:

- Undo
- Redo
- Cut
- Copy
- Paste
- Paste as plain text
- Select all

See image.

[Image: The right-click Default menu options]

[Image: Anchor menu]

[Image: Image menu]

[Image: Anchor and image menu]

[Image: The Selection menu options]

[Image: Text field menu]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/using-sandbox-integration-with-zero-trust-browser","lastmod":"2026-11-06T09:48Z","nid":"1517336"} -->
## Using Sandbox Integration with Zero Trust Browser

- Source: https://help.zscaler.com/zero-trust-browser/using-sandbox-integration-with-zero-trust-browser
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Policy Management > Internet & SaaS Policies > Using Sandbox Integration with Zero Trust Browser
- Last modified: 2026-11-06T09:48Z
- Summary: How to use the Sandbox integration with Zscaler Zero Trust Browser (formerly Zscaler Isolation).

For organizations using both Internet & SaaS (ZIA) Sandbox and Zero Trust Browser (formerly Isolation), an integration between these modules exists which provides additional benefits, maximizing both security and end-user productivity. To learn more, see [About Sandbox](https://help.zscaler.com/zia/about-sandbox) and [About Sandbox Integration with Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/about-sandbox-integration-zero-trust-browser).

When a user opens an unknown file, such as a PDF or Microsoft Office document, the file initially opens in the isolated browser. This isolated environment prevents any malicious content from reaching the user's endpoint, but still allows them to access the original file to maximize user productivity, while Sandbox is analyzing the file. You can identify the file's status by the Zero Trust Browser URL and the Sandbox banner.

## Prerequisites

Before you begin configuration:

- Configure the Sandbox policy in Internet & SaaS. To learn more, see [Configuring the Sandbox Policy](https://help.zscaler.com/zia/configuring-sandbox-policy).
- In your isolation profile, enable the Sandbox option for file transfer. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas).

To use Sandbox with Zero Trust Browser:

1. Download a file that triggers a Sandbox policy. An isolated browser window opens to render the file. See image.
2. When rendering is complete, Sandbox scans the rendered file and determines whether it contains malicious content. If it does, a red Sandbox banner appears. If it does not, a blue Sandbox banner appears.
  1. If the file is malicious, click the red Sandbox banner and select your download option: the **Original File** or a **Flattened PDF.**Downloading a flattened PDF gives you the option to view the file with the malicious content removed. See image.
  2. If the content is benign, click the blue Sandbox banner to download the original file. See image.
  3. Depending on your choice, the downloaded file is saved to your local device.

[Image: A sample file appears in an isolated browser]

[Image: This image shows that the Sandbox banner alerts the user that the file is malicious, and offers the option once clicked to download a flattened PDF or the original file]

[Image: The Sandbox banner alerts the user that the file is safe to download]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/using-zero-trust-mode-menu-native-browser-experience","lastmod":"2026-12-17T06:59Z","nid":"1386451"} -->
## Using the Zero Trust Mode Menu in Native Browser Experience

- Source: https://help.zscaler.com/zero-trust-browser/using-zero-trust-mode-menu-native-browser-experience
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > End User Isolation Experience > Using the Zero Trust Mode Menu in Native Browser Experience
- Last modified: 2026-12-17T06:59Z
- Summary: Instructions for using the Zero Trust Mode menu in the native browser experience mode for Zero Trust Browser.

In [Native Browser Experience Mode](https://help.zscaler.com/zero-trust-browser/user-experience-modes-isolation) for Zero Trust Browser, users can opt for a typical browser view while still benefiting from the protection of an isolated session.

All capabilities of an isolated session are included when using Native Browser Experience Mode, and are accessible via the Zero Trust Mode menu. The default setting for Native Browser Experience Mode hides the menu from view.

When in the mobile isolation user experience, some of these capabilities are different or limited. To learn more, see [Mobile User Experience in Isolation](https://help.zscaler.com/zero-trust-browser/mobile-user-experience-isolation) and [Ranges & Limitations](https://help.zscaler.com/unified/ranges-limitations).

## Accessing the Zero Trust Mode Menu

To access the Zero Trust Mode menu:

1. Begin an isolated session in Native Browser Experience Mode.
2. Click the checkmark **Zero Trust** **Mode** icon. See image. The Zero Trust Mode menu appears. From the menu, you can:
  1. Click the icons of your pinned browser extensions to use them during the isolation session. To use supported browser extensions (e.g., Okta Browser Plugin, 1Password) in isolation, you must have this setting enabled in your isolation profile. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access).
  2. Click the **Extensions** icon to view and use supported browser extensions enabled for your isolation profile. To learn more, see [Using Browser Extensions in Isolation](https://help.zscaler.com/zero-trust-browser/using-browser-extensions-isolation).
  3. Click the **Protected Storage** icon to view all file transfers for the isolation session. To learn more, see [Transferring and Viewing Files in Isolation](https://help.zscaler.com/zero-trust-browser/transferring-and-viewing-files-isolation).
  4. Click the **Clipboard** icon to use clipboard functions (i.e., copy and paste) and view notifications about restrictions configured for your isolation profile. To learn more, see [Using Clipboard in Isolation](https://help.zscaler.com/zero-trust-browser/using-clipboard-isolation).
  5. Click the **Translate** icon to translate the entire web page or selected text from the web page into your preferred language. To learn more, see [Understanding Language Translate for Isolation](https://help.zscaler.com/zero-trust-browser/understanding-language-translate-isolation). To translate text into your preferred language, you must have this setting enabled in your isolation profile. To learn more, see [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access).
  6. Click the **Print** icon to view options and information for printing settings. To learn more, see [Transferring and Viewing Files in Isolation](https://help.zscaler.com/zero-trust-browser/transferring-and-viewing-files-isolation).
  7. Click the **More** icon to view additional menu options, if available for your isolation profile.
  8. Click the **Find** icon to search and find information within the web page.
  9. Click the **Troubleshoot**icon to do the following:
    - Log out.
    - Start a debug session. To learn more, see [Using Debug Mode for Isolation](https://help.zscaler.com/zero-trust-browser/using-debug-mode-isolation).
    - View network latency and export isolation session logs. To learn more, see [Accessing Network Latency in Isolation](https://help.zscaler.com/zero-trust-browser/accessing-network-latency-isolation).
    - Access `ip.zscaler.com`.
  10. Click the **Information** icon to view the settings configured by your admin for your isolation profile. This includes restrictions and disabled tools. To view a list of your specific restrictions and disabled tools, click **Restricted Actions**. To learn more about possible restrictions and disabled tools, see the Security controls in [Creating Isolation Profiles for Internet & SaaS](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-internet-and-saas) and [Creating Isolation Profiles for Private Access](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-for-private-access). See image.
  11. Click the checkmark **Zero Trust Mode** icon to collapse the menu options.

[Image: The Zero Trust Mode menu options]

[Image: A view of the Zero Trust Mode icon]

[Image: List of Restricted Actions in Zero Trust Cloud Browser]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/viewing-secure-browsing-reports","lastmod":"2026-11-18T06:57Z","nid":"1547240"} -->
## Viewing Secure Browsing Reports

- Source: https://help.zscaler.com/zero-trust-browser/viewing-secure-browsing-reports
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Analytics > Viewing Secure Browsing Reports
- Last modified: 2026-11-18T06:57Z
- Summary: How to view Secure Browsing reports that track the use of vulnerable browsers, plugins, and applications.

The Zscaler service has Secure Browsing reports, which you can run to track the use of vulnerable browsers, plugins, and applications, and then modify your [Browser Control policy](https://help.zscaler.com/zero-trust-browser/configuring-browser-control-policy) if needed.

## Viewing Secure Browsing Reports

To view Secure Browsing reports:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Analytics**> **Reports**>**Interactive Reports**.
2. On the **Standard Reports** tab, go to the **Secure Browsing** section to see the available browsing reports. See image.

To learn more about Interactive Reports, see [About Interactive Reports](https://help.zscaler.com/zia/about-interactive-reports).

## Viewing Top Users with Vulnerable Browsers, Plugins, and Applications

Additionally, on the Web Insights page, you can view a list of the top users with web traffic from vulnerable browsers, plugins, and applications. To learn more, see [About Insights](https://help.zscaler.com/zia/about-insights).

To view top users with web traffic from vulnerable browsers, plugins, and applications:

1. Go to **Data Explorer** > **Internet & SaaS** >**Web Insights**.
2. Click the **Insights**tab.
3. At the top, choose**User**as the **Data Type**.
4. In the left pane, choose a time frame and chart type.
5. Select the **Secure Browsing Status** filter, and then select **Vulnerable**.
6. Click **Apply Filters**.

The service lists users who are using vulnerable browsers, plugins, and applications for which you set warnings.

[Image: Secure Browsing section under Standard Reports tab]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/what-is-zero-trust-browser","lastmod":"2026-11-19T08:20Z","nid":"1447296"} -->
## What Is Zero Trust Browser?

- Source: https://help.zscaler.com/zero-trust-browser/what-is-zero-trust-browser
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > What Is Zero Trust Browser?
- Last modified: 2026-11-19T08:20Z
- Summary: Information about Zscaler Zero Trust Browser (formerly Zscaler Isolation) and its three components: Cloud Browser, Browser Extension, and Enterprise Browser.

Zero Trust Browser (formerly Zscaler Isolation) is a secure platform that protects organizations against web-based threats while enabling high-performance access to the internet, SaaS applications, and private web, Remote Desktop Protocol (RDP), SSH, and Virtual Network Computing (VNC) applications.

The platform provides browser-native security, including real-time threat detection and data loss prevention (DLP), while seamlessly integrating with your identity and access management (IAM) systems. Zero Trust Browser provides the visibility and control that organizations require for use cases such as:

- Protecting against sophisticated phishing attacks
- Controlling sensitive data exposure to generative AI platforms
- Securing access from unmanaged devices

## Key Components

The platform consists of the following components:

| **Component** | **Function** |
| --- | --- |
| Cloud Browser | Delivers secure internet and application access in isolation, preventing data from reaching managed and unmanaged devices. To learn more, see [Understanding Cloud Browser](https://help.zscaler.com/zero-trust-browser/understanding-cloud-browser). |
| Browser Extension | Enhances existing browsers with browser detection and response (BDR), DLP, and posture-based application access. To learn more, see [Understanding Browser Extension](https://help.zscaler.com/zero-trust-browser/understanding-browser-extension). |
| Enterprise Browser | Standardizes security, access, and data protection through a dedicated, hardened Chromium browser. To learn more, see [Understanding Enterprise Browser](https://help.zscaler.com/zero-trust-browser/understanding-enterprise-browser). |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/zero-trust-browser/zero-trust-browser-reports-in-internet-and-saas","lastmod":"2026-09-10T09:53Z","nid":"1477996"} -->
## Interactive Reports for Zero Trust Browser in Internet & SaaS

- Source: https://help.zscaler.com/zero-trust-browser/zero-trust-browser-reports-in-internet-and-saas
- Product: Zero Trust Browser
- Path: Zero Trust Browser Help > Cloud Browser > Analytics > Interactive Reports for Zero Trust Browser in Internet & SaaS
- Last modified: 2026-09-10T09:53Z
- Summary: Information about Zero Trust Browser reports for Internet & SaaS.

Internet & SaaS (ZIA) provides data reports for admins who use Zero Trust Browser (formerly Zscaler Isolation) within their organization. Any organization that uses Zero Trust Browser automatically sees these default reports for Internet & SaaS.

All functions of the Zero Trust Browser reports are the same as the functions of the Interactive Reports for Internet & SaaS. To learn more, see [About Interactive Reports](https://help.zscaler.com/zia/about-interactive-reports).

## Zero Trust Browser Report Types

The Interactive Reports for Zero Trust Browser consist of data for Consumption, Isolation Traffic Summary Overview, Security Overview, and File and Document in Isolation. To learn about the different sections and widgets within these reports, see [About Dashboards](https://help.zscaler.com/zia/about-dashboards) and [About Widgets](https://help.zscaler.com/zia/about-widgets).

To find these interactive reports:

1. From the [navigation menu](https://help.zscaler.com/unified/signing-zscaler-admin-console#navigating-admin-portal), go to **Analytics** > **Reports** > **Interactive Reports**.
2. Scroll down to the **Browser Isolation** section.

See image.

The reports provide data for the following metrics:

- **Consumption**: This report shows an overview of how your organization is consuming Zero Trust Browser as a service and includes the following widgets: See image.
  - **Overall Traffic Trend in Isolation**: This widget shows the overall trendfor web traffic.
  - **Overall Data Volume**: This widget shows the volume of data accessed by users.
  - **Isolated Data Volume**: This widget shows the volume of data accessed via the isolation container.
  - **Unique Isolated Users**: This widget shows the number of unique users in isolation.
  - **Policy Reason**: This widget shows which policies enforced isolation.
- **Isolation Traffic Summary Overview**: This report shows an overview of the web traffic being isolated for your organization and includes the following widgets: See image.
  - **Top URL Supercategories in Isolation**: This widget shows the most commonly accessed web pages based on popular content.
  - **Top URL Categories in Isolation**: This widget shows the most commonly accessed web pages based on general content.
  - **Cloud Applications in Isolation**: This widget shows which cloud-based applications are accessed via isolation.
  - **Top Cloud Application Classes in Isolation**: This widget shows which cloud-based application classes are accessed the most via isolation.
  - **Top Users Using Isolation**: This widget shows the top users of isolation based on the bandwidth utilized.
  - **Top Departments in Isolation**: This widget shows the top departments of isolation based on the bandwidth utilized.
  - **Top Locations in Isolation**: This widget shows the locations from which traffic is redirected to isolation.
- **Security Overview**: This report shows an overview of the security events and trends that were detected in the isolated web traffic for your organization and includes the following widgets: See image.
  - **Weekly Top Threats in Isolation This Week**: This widget shows the most common threats detected within isolation on a weekly basis.
  - **Monthly Top Advanced Threats in Isolation This Month**: This widget shows the most common advanced threats detected within isolation on a monthly basis.
  - The **Sandbox in Isolation This Month**: This widget shows how many users' isolation environments were sandboxed on a monthly basis.
  - The **Sandbox Action in Isolation This Month**: This widget shows what actions were taken when users' isolation environments were sandboxed on a monthly basis.
- **File and Document in Isolation**: This report shows an overview of the files that users in the organization uploaded, downloaded, or viewed while using Zero Trust Browser and includes the following widgets: See image.
  - **Files Uploaded from Isolation**: This widget shows the types and quantities of files that users uploaded within isolation.
  - **Files Downloaded to Isolation**: This widget shows the types and quantities of files that users downloaded within isolation.

[Image: The Interactive Reports show data for Consumption, Isolation Traffic Summary Overview, Security Overview, and File and Document in Isolation]

[Image: A view of the Browser Isolation Consumption report]

[Image: A view of the Isolation Traffic Summary Overview]

[Image: A view of the Browser Isolation Security Overview]

[Image: A view of the File and Document in Isolation report]
<!-- /ZS-ARTICLE -->
