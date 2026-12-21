# Zscaler Help — API / SDK (part 4)

Source: https://help.zscaler.com / help.zscaler.com
Generated: 2026-12-21 09:35 UTC
Articles in this file: 42

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/traffic-forwarding-0","lastmod":"2026-11-22T21:20Z","nid":"1402501"} -->
## Traffic Forwarding

- Source: https://help.zscaler.com/legacy-apis/traffic-forwarding-0
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZIA API > API Developer & Reference Guide > Reference Guide > Traffic Forwarding
- Last modified: 2026-11-22T21:20Z

API Reference Guide for the ZIA Cloud Service and Sandbox Submission APIs

### `GET /datacenters`

Retrieves the list of Zscaler data centers (DCs) that can be excluded from service to your organization

- Operation ID: `DataCenterResource_getDatacenters`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `page` | query | no | object | Specifies the page offset |
| `pageSize` | query | no | object | Specifies the page size. The default size is 250. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /dcExclusions`

Retrieves the list of Zscaler data centers (DCs) that are currently excluded from service to your organization based on configured exclusions in the ZIA Admin Portal

- Operation ID: `TenantDCExclusionResource_getDatacenterExclusions`

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `POST /dcExclusions`

Adds a data center (DC) exclusion to disable the tunnels terminating at a virtual IP address of a Zscaler DC, triggering a failover from primary to secondary tunnels in the event of service disruptions, [Zscaler Trust Portal](https://trust.zscaler.com) incidents, disasters, etc. You can configure to exclude a specific DC based on the traffic forwarding method for a designated time period.

**Note**: Currently, only the IPSec VPN tunnel forwarding method is supported for DC exclusion. To learn more, see [Excluding a Data Center Based on Traffic Forwarding Method](https://help.zscaler.com/zia/excluding-data-center-based-traffic-forwarding-method).

- Operation ID: `TenantDCExclusionResource_createDatacenterExclusions`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `body` | body | no | array<TenantDCExclusion> | Information about the DC exclusion configuration |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `PUT /dcExclusions`

Updates a Zscaler data center (DC) exclusion configuration based on the specified ID. To learn more about the DC exclusion configuration, see

[Excluding a Data Center Based on Traffic Forwarding Method](https://help.zscaler.com/zia/excluding-data-center-based-traffic-forwarding-method)

.

- Operation ID: `TenantDCExclusionResource_updateDataCenterExclusions`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `body` | body | no | array<TenantDCExclusion> | The unique identifier for the DC exclusion configuration |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `DELETE /dcExclusions/{dcId}`

Deletes a Zscaler data center (DC) exclusion configuration based on the specified ID. The DC exclusion configuration ID can be obtained by sending a GET request to

`/dcExclusions`

.

- Operation ID: `TenantDCExclusionResource_deleteDataCentreExclusion`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `dcId` | path | yes | object | The unique identifier for the DC exclusion configuration |

**Responses:**

| Code | Description |
| --- | --- |
| default | Successful Operation |

### `GET /subclouds`

Retrieves all the subclouds and the excluded data centers that are associated with the subcloud

- Operation ID: `TenantSubCloudResource_getAllSubClouds`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `page` | query | no | object | Page offset |
| `pageSize` | query | no | object | Page size |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /subclouds/isLastDcInCountry/{id}`

Retrieves the list of all the excluded data centers in a country

- Operation ID: `TenantSubCloudResource_getCountryDCExclusionInfo`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | object | Unique identifier for the country |
| `dcId` | query | no | object | Data center ID |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `PUT /subclouds/{id}`

Updates the subcloud and excluded data centers based on the specified ID

- Operation ID: `TenantSubCloudResource_updateTenantSubCloudExclusions`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | object | Unique identifier for the excluded data center |
| `body` | body | yes | TenantSubCloudExclusions | Information about the excluded data center |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operationabout-tenant-profiles |

### `GET /extranet`

Retrieves the list of extranets configured for the organization. Extranets are configured as part of Zscaler Extranet Application Support which allows an organization to connect its internal network with another organization’s network (e.g., partners, third-party vendors, etc.) that does not use the Zscaler service. Extranet Application Support enables Zscaler-managed organization users to securely access extranet resources through an IPSec VPN tunnel established between the Zscaler data center and the external organization’s data center, without requiring additional hardware or software installations.

To learn more, see [Understanding Extranet Application Support](https://help.zscaler.com/zia/understanding-extranet-application-support) and [About Extranet](https://help.zscaler.com/zia/about-extranet).

- Operation ID: `ExtranetResource_getAllExtranet`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `pageSize` | query | no | object | Specifies the page size. The default size is 200. |
| `page` | query | no | object | Specifies the page offset |
| `orderBy` | query | no | object | The field used to sort the list in a specific order |
| `order` | query | no | object | The arrangement of the list in ascending or descending order |
| `search` | query | no | object | The search string used to match against specific extranets |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `POST /extranet`

Adds a new extranet for the organization. Extranets are configured as part of Zscaler Extranet Application Support which allows an organization to connect its internal network with another organization’s network (e.g., partners, third-party vendors, etc.) that does not use the Zscaler service. Extranet Application Support enables Zscaler-managed organization users to securely access extranet resources through an IPSec VPN tunnel established between the Zscaler data center and the external organization’s data center, without requiring additional hardware or software installations.

To learn more, see [Understanding Extranet Application Support](https://help.zscaler.com/zia/understanding-extranet-application-support) and [Configuring an Extranet](https://help.zscaler.com/zia/configuring-extranet).

- Operation ID: `ExtranetResource_addExtranet`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `body` | body | no | Extranet | Information about the extranet |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `PUT /extranet`

Updates an extranet based on the specified ID

- Operation ID: `ExtranetResource_updateExtranet`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `body` | body | no | Extranet | Information about the extranet |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /extranet/lite`

Retrieves the name-ID pairs of all extranets configured for an organization

- Operation ID: `ExtranetResource_getAllExtranetsLite`

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /extranet/{id}`

Retrieves information about an extranet based on the specified ID

- Operation ID: `ExtranetResource_getExtranetWithID`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | object | The ID of the extranet that can be obtained by sending a GET request to `/extranet/lite` or `/extranet` |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `DELETE /extranet/{id}`

Deletes an extranet based on the specified ID

- Operation ID: `ExtranetResource_deleteExtranet`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | object | The ID of the extranet that can be obtained by sending a GET request to `/extranet/lite` or `/extranet` |

**Responses:**

| Code | Description |
| --- | --- |
| default | Successful Operation |

### `GET /greTunnels`

Gets all provisioned GRE tunnel information.

- Operation ID: `GreTunnelResource_getAllGreTunnels`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `page` | query | no | object | Specifies the page offset. |
| `pageSize` | query | no | object | Specifies the page size. The default size is 100, but the maximum size is 1000. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `POST /greTunnels`

Adds a GRE tunnel configuration.

**Note:** Specifying `withinCountryOnly` or `subcloud` parameter is mandatory if this endpoint uses a virtual IP address (VIP) retrieved by passing either of these parameters in `GET /vips/recommendedList`.

- Operation ID: `GreTunnelResource_addGreTunnel`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `body` | body | yes | GreTunnel |  |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /greTunnels/availableInternalIpRanges`

Gets the next available GRE tunnel internal IP address ranges.

- Operation ID: `GreTunnelResource_validateAndGetAvailableInternalIpRanges`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `internalIpRange` | query | no | object | Internal IP range information. |
| `staticIp` | query | no | object | Static IP information. |
| `limit` | query | no | object | The maximum number of GRE tunnel IP ranges that can be added. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /greTunnels/{Id}`

Gets the GRE tunnel information for the specified ID.

- Operation ID: `GreTunnelResource_getGreTunelById`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `Id` | path | yes | object | The unique identifier for the GRE tunnel. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `PUT /greTunnels/{Id}`

Updates the GRE tunnel information for the specified ID.

- Operation ID: `GreTunnelResource_updateGreTunnel`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `Id` | path | yes | object | The unique identifier for the GRE tunnel. |
| `body` | body | yes | GreTunnel | GRE tunnel information. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `DELETE /greTunnels/{Id}`

Deletes the GRE tunnel information for the specified ID.

- Operation ID: `GreTunnelResource_deleteGreTunnel`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `Id` | path | yes | object | The unique identifier for the GRE tunnel. |

**Responses:**

| Code | Description |
| --- | --- |
| 204 | Successful Operation |

### `GET /ipv6config`

Gets the [IPv6 configuration](https://help.zscaler.com/zia/configuring-ipv6-settings) details for the organization. For information about IPv6 support, see [Understanding IPv6 Support](https://help.zscaler.com/zia/understanding-ipv6-support).

- Operation ID: `IPv6ConfigResource_getIPv6Configuration`

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /ipv6config/dns64prefix`

Gets the list of NAT64 prefixes configured as the DNS64 prefix for the organization. To learn more, see [About the DNS64 Prefix](https://help.zscaler.com/zia/about-dns64-prefix).

- Operation ID: `IPv6ConfigResource_getDns64Prefixes`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `search` | query | no | object | The search string used to match against a DNS64 prefix’s `name`, `description`, or `prefixMask` attributes. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /ipv6config/nat64prefix`

Gets the list of NAT64 prefixes configured for the organization. The prefix which has the `dnsPrefix` field set to `true` is identified as the DNS64 prefix. To learn more, see [About NAT64 Prefixes](https://help.zscaler.com/zia/about-nat64-prefixes).

- Operation ID: `IPv6ConfigResource_getNat64Prefixes`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `search` | query | no | object | The search string used to match against a NAT64 prefix’s `name`, `description`, or `prefixMask` attributes. |
| `page` | query | no | object | Specifies the page offset. |
| `pageSize` | query | no | object | Specifies the page size. The default size is 100 and the maximum size is 1000. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /orgProvisioning/ipGreTunnelInfo`

Gets a list of IP addresses with GRE tunnel details.

- Operation ID: `getIPGWDetails`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `ipAddresses` | query | no | object | Filter based on an IP address range. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /region/byGeoCoordinates`

Retrieves the geographical data of the region or city that is located in the specified latitude and longitude coordinates. The geographical data includes the city name, state, country, geographical ID of the city and state, etc.

- Operation ID: `RegionInfoResource_getRegionByGeoCoordinates`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `latitude` | query | yes | object | The latitude coordinate of the city or region |
| `longitude` | query | yes | object | The longitude coordinate of the city or region |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /region/byIPAddress/{ip}`

Retrieves information about the geo-location of the specified IP address, including the city, state, and country of location, geographical ID of the city and state, postal code, etc.

- Operation ID: `RegionInfoResource_getRegionBySrcIPAddress`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `ip` | path | yes | object | The IP address for which you want to retrieve the geo-location and other geographical data. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /region/search`

Retrieves the list of cities (along with their geographical data) that match the prefix search. The geographical data includes the latitude and longitude coordinates of the city, geographical ID of the city and state, country, postal code, etc.

- Operation ID: `RegionInfoResource_getRegionsByPrefix`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `prefix` | query | no | object | The string used in the prefix search of the city or region. The prefix can contain names of city, state, country in the following format: `city name, state name, country name`. A phrase for city name is mandatory, whereas the state and country names can be optionally provided to narrow down the search results. |
| `page` | query | no | object | Specifies the page offset |
| `pageSize` | query | no | object | Specifies the page size. The default size is 100 and the maximum size is 1,000. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /staticIP`

Gets all provisioned static IP addresses.

- Operation ID: `StaticIPResource_getAllStaticIPs`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `availableForGreTunnel` | query | no | object | Set to true to get only the static IP addresses that are not yet associated to a GRE tunnel. |
| `ipAddress` | query | no | object | Filter based on IP address |
| `page` | query | no | object | Specifies the page offset. |
| `pageSize` | query | no | object | Specifies the page size. The default size is 100, but the maximum size is 1000. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `POST /staticIP`

Adds a static IP address.

- Operation ID: `StaticIPResource_addStaticIP`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `body` | body | yes | StaticIP | Static IP address information. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `POST /staticIP/validate`

Validates the static IP address.

- Operation ID: `StaticIPResource_validateIPAddress`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `body` | body | yes | StaticIP | The static IP address information. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /staticIP/{Id}`

Gets static IP address for the specified ID

- Operation ID: `StaticIPResource_getStaticIPById`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `Id` | path | yes | object | The unique identifier for the provisioned static IP address. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `PUT /staticIP/{Id}`

Updates the static IP address for the specified ID.

- Operation ID: `StaticIPResource_updateStaticIP`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `Id` | path | yes | object | The unique identifier for the provisioned static IP address. |
| `body` | body | yes | StaticIP | The static IP address information. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `DELETE /staticIP/{Id}`

Deletes the static IP address for the specified ID.

- Operation ID: `StaticIPResource_deleteStaticIP`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `Id` | path | yes | object | The unique identifier for the provisioned static IP address. |

**Responses:**

| Code | Description |
| --- | --- |
| 204 | Successful Operation |

### `GET /vips`

Gets a paginated list of the virtual IP addresses (VIPs) available in the Zscaler cloud, including region and data center information. By default, the request gets all public VIPs in the cloud, but you can also include private or all VIPs in the request, if necessary.

- Operation ID: `getZscalerNodesDetails`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `dc` | query | no | object | Filter based on data center. |
| `region` | query | no | object | Filter based on region. |
| `page` | query | no | object | Specifies the page offset. |
| `pageSize` | query | no | object | Specifies the page size. The default size is 100, but the maximum size is 1000. |
| `include` | query | no | object | Include all, private, or public VIPs in the list. |
| `subcloud` | query | no | object | Filter based on the subcloud for the VIP. To learn more see, [About Subcloud](https://help.zscaler.com/zia/what-subcloud). |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /vips/groupByDatacenter`

Gets a list of recommended GRE tunnel virtual IP addresses (VIPs), grouped by data center, based on source IP address or latitude/longitude coordinates.

- Operation ID: `CloudVipsResource_getRecommendedVipsGroupedByDC`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `routableIP` | query | no | object | The routable IP address. |
| `withinCountryOnly` | query | no | object | Search within country only. |
| `includePrivateServiceEdge` | query | no | object | Include ZIA Private Service Edge VIPs. |
| `includeCurrentVips` | query | no | object | Include currently assigned VIPs. |
| `sourceIp` | query | no | object | The source IP address. |
| `latitude` | query | no | object | The latitude coordinate of the GRE tunnel source. |
| `longitude` | query | no | object | The longitude coordinate of the GRE tunnel source. |
| `subcloud` | query | no | object | The subcloud for the VIP. To learn more see, [About Subcloud](https://help.zscaler.com/zia/what-subcloud). |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /vips/recommendedList`

Gets a list of recommended GRE tunnel virtual IP addresses (VIPs), based on source IP address or latitude/longitude coordinates.

- Operation ID: `CloudVipsResource_getRecommendedGreVips`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `routableIP` | query | no | object | The routable IP address. |
| `withinCountryOnly` | query | no | object | Search within country only. |
| `includePrivateServiceEdge` | query | no | object | Include ZIA Private Service Edge VIPs. |
| `includeCurrentVips` | query | no | object | Include currently assigned VIPs. |
| `sourceIp` | query | no | object | The source IP address. |
| `latitude` | query | no | object | The latitude coordinate of the GRE tunnel source. |
| `longitude` | query | no | object | The longitude coordinate of the GRE tunnel source. |
| `subcloud` | query | no | object | The subcloud for the VIP. To learn more see, [About Subcloud](https://help.zscaler.com/zia/what-subcloud). |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /vpnCredentials`

Gets VPN credentials that can be associated to locations. To learn more, see [About VPN Credentials](https://help.zscaler.com/zia/about-vpn-credentials).

- Operation ID: `getVpnCredentials`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `search` | query | no | object | The search string used to match against a VPN credential's commonName, fqdn, ipAddress, comments, or locationName attributes. |
| `type` | query | no | object | Only gets VPN credentials for the specified type. This parameter is not supported for partner API keys. |
| `includeOnlyWithoutLocation` | query | no | object | Include VPN credential only if not associated to any location. |
| `locationId` | query | no | object | Gets the VPN credentials for the specified location ID. |
| `managedBy` | query | no | object | Gets the VPN credentials that are managed by the given partner. This filter is automatically applied when called with a partner API key, and it cannot be overridden. |
| `page` | query | no | object | Specifies the page offset. |
| `pageSize` | query | no | object | Specifies the page size. The default size is 100, but the maximum size is 1000. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `POST /vpnCredentials`

Adds VPN credentials that can be associated to locations. When invoked with a partner API key, it automatically sets the managedBy attribute to the partner associated with the key. To learn more, see [Adding VPN Credentials](https://help.zscaler.com/zia/adding-vpn-credentials).

- Operation ID: `addVpnCredential`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `vpnCred` | body | no | VPNCredential | VPN credential information. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `POST /vpnCredentials/bulkDelete`

Bulk delete VPN credentials up to a maximum of 100 credentials per request. The response returns the VPN IDs that were successfully deleted.

- Operation ID: `bulkDeleteVpnCredentials`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `ids` | body | no | IdListInteger | The VPN IDs to bulk delete |

**Responses:**

| Code | Description |
| --- | --- |
| 204 | Successful Operation |
| 404 | If the payload includes VPN IDs that are invalid a ['Resource does not exist' error](https://help.zscaler.com/zia/about-error-handling) is returned, but information about the invalid IDs is not included. |

### `GET /vpnCredentials/{vpnId}`

Gets the VPN credentials for the specified ID.

- Operation ID: `getVpnCredential`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `vpnId` | path | yes | object | The unique identifier for the VPN credential. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `PUT /vpnCredentials/{vpnId}`

Updates the VPN credentials for the specified ID.

- Operation ID: `updateVpnCredential`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `vpnId` | path | yes | object | The unique identifier for the VPN credential. |
| `vpnCred` | body | no | VPNCredential | VPN credential information. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `DELETE /vpnCredentials/{vpnId}`

Deletes the VPN credentials for the specified ID.

- Operation ID: `deleteVpnCredential`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `vpnId` | path | yes | object | The unique identifier for the VPN credential. |

**Responses:**

| Code | Description |
| --- | --- |
| 204 | Successful Operation. No Content Returned. |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/troubleshooting","lastmod":"2026-01-06T23:49Z","nid":"1436291"} -->
## Troubleshooting

- Source: https://help.zscaler.com/legacy-apis/troubleshooting
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZDX API > API Developer & Reference Guide > Reference Guide > Troubleshooting
- Last modified: 2026-01-06T23:49Z

APIs for Zscaler Digital Experience (ZDX).

**Servers:** `https://api.zdxcloud.net/v1`, `https://dev.zdxapi.zscaler.net/v1`, `http://localhost:8080/v1`

### `GET /devices/{deviceid}/deeptraces`

Get a list of deep traces. The response contains an ID to identify the operation and can be used in subsequent endpoints that require access to data.

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `` |  | no | object |  |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Lists the deep traces with their status. |

### `POST /devices/{deviceid}/deeptraces`

Start a deep trace on a device. Limited to 1 active session on a device at any time. There is a maximum of 15 active sessions at any point of time across all devices (includes sessions initiated from UI).

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `` |  | no | object |  |

**Request body:** `application/json` → object

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Deep trace request accepted. |
| 401 |  |
| 403 |  |

### `GET /devices/{deviceid}/deeptraces/{trace_id}`

Get the deep trace's status.

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `` |  | no | object |  |
| `trace_id` | path | yes | string | trace id |

**Responses:**

| Code | Description |
| --- | --- |
| 200 |  |
| 401 |  |
| 403 |  |

### `DELETE /devices/{deviceid}/deeptraces/{trace_id}`

Stop the deep trace session that is currently running.

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `` |  | no | object |  |
| `trace_id` | path | yes | string | trace id |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successfully deleted the deep trace request. |
| 401 |  |
| 403 |  |

### `GET /devices/{deviceid}/deeptraces/{trace_id}/webprobe-metrics`

Get the Web probe metrics from the deep trace session.

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `` |  | no | object |  |
| `trace_id` | path | yes | string | trace id |

**Responses:**

| Code | Description |
| --- | --- |
| 200 |  |
| 401 |  |
| 403 |  |

### `GET /devices/{deviceid}/deeptraces/{trace_id}/cloudpath-metrics`

Get the Cloud Path metrics (e.g., latency, packet drops, etc.) from the deep trace session.

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `` |  | no | object |  |
| `trace_id` | path | yes | string | The deep trace ID. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 |  |
| 401 |  |
| 403 |  |

### `GET /devices/{deviceid}/deeptraces/{trace_id}/cloudpath`

Get a list of Cloud Paths from the deep trace session.

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `` |  | no | object |  |
| `trace_id` | path | yes | string | The deep trace ID. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 |  |
| 401 |  |
| 403 |  |

### `GET /devices/{deviceid}/deeptraces/{trace_id}/health-metrics`

Get the device health metrics from a deep trace session.

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `` |  | no | object |  |
| `trace_id` | path | yes | string | trace id |

**Responses:**

| Code | Description |
| --- | --- |
| 200 |  |
| 401 |  |
| 403 |  |

### `GET /devices/{deviceid}/deeptraces/{trace_id}/events`

Get the events metrics trend for a device. The event metrics include Zscaler, Hardware, Software and Network event changes.

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `` |  | no | object |  |
| `trace_id` | path | yes | string | trace id |

**Responses:**

| Code | Description |
| --- | --- |
| 200 |  |
| 401 |  |
| 403 |  |

### `GET /devices/{deviceid}/deeptraces/{trace_id}/top-processes`

Get the top processes from the deep tracing session.

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `` |  | no | object |  |
| `trace_id` | path | yes | string | trace id |

**Responses:**

| Code | Description |
| --- | --- |
| 200 |  |
| 401 |  |
| 403 |  |

### `POST /analysis`

Start a ZDX Score analysis on a device for a specific application. The response contains an ID to identify the operation and can be used in subsequent endpoints that require it.

**Request body:** `application/json` → AnalysisRequest

**Responses:**

| Code | Description |
| --- | --- |
| 200 |  |
| 401 |  |
| 403 |  |

### `GET /analysis/{analysis_id}`

Get the status of the score analysis (e.g., progress or results).

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `analysis_id` | path | yes | string | The analysis ID. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 |  |
| 401 |  |
| 403 |  |

### `DELETE /analysis/{analysis_id}`

Stop the score analysis that is currently running.

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `analysis_id` | path | yes | string | The analysis ID. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 |  |
| 401 |  |
| 403 |  |

### Schemas

**`DeepTraceSession`**

| Property | Type | Required |
| --- | --- | --- |
| `trace_id` | integer | no |
| `trace_details` | object | no |
| `status` | string (enum: not_started, in_progress, error, done) | no |
| `created_at` | integer | no |
| `started_at` | integer | no |
| `ended_at` | integer | no |

**`Series`**

| Property | Type | Required |
| --- | --- | --- |
| `metric` | string | no |
| `unit` | string | no |
| `datapoints` | array<object> | no |

- `NetworkStats`: array<object>

- `Cloudpath`: array<CloudPathLeg>

- `DeviceEvents`: array<object>

- `ImpactedProcessSeries`: array<object>

**`AnalysisRequest`**

| Property | Type | Required |
| --- | --- | --- |
| `device_id` | integer | no |
| `app_id` | integer | no |
| `t0` | integer | no |
| `t1` | integer | no |

- `AnalysisResult`: array<object>

**`CloudPathLeg`**

| Property | Type | Required |
| --- | --- | --- |
| `src` | string | no |
| `dst` | string | no |
| `num_hops` | integer | no |
| `latency` | integer | no |
| `loss` | integer | no |
| `num_unresp_hops` | integer | no |
| `tunnel_type` | integer | no |
| `hops` | array<object> | no |

**`Event`**

| Property | Type | Required |
| --- | --- | --- |
| `category` | string | no |
| `name` | string | no |
| `display_name` | string | no |
| `prev` | string | no |
| `curr` | string | no |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/trusted-network-controller","lastmod":"2026-11-15T06:06Z","nid":"1546782"} -->
## Trusted Network Controller

- Source: https://help.zscaler.com/legacy-apis/trusted-network-controller
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > Zscaler Client Connector API > API Developer & Reference Guide > Reference Guide > Trusted Network Controller
- Last modified: 2026-11-15T06:06Z

Api Documentation

**Servers:** `http://localhost:8080/papi`

### `GET /public/v2/trusted-networks/{id}`

**Get trusted network**

Retrieves a specific trusted network by its ID.

- Operation ID: `getTrustedNetwork`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | string | The unique identifier of the trusted network. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |

### `PUT /public/v2/trusted-networks/{id}`

**Update trusted network**

Updates an existing trusted network with the provided configuration. This operation replaces the entire trusted network resource.

- Operation ID: `putTrustedNetwork`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | string | The unique identifier of the trusted network to update. |

**Request body:** `application/json` → TrustedNetworkContractV2

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |

### `DELETE /public/v2/trusted-networks/{id}`

**Delete trusted network**

Deletes a specific trusted network by its ID.

- Operation ID: `deleteTrustedNetwork`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | string | The unique identifier of the trusted network to delete. |

**Responses:**

| Code | Description |
| --- | --- |
| 204 | DELETED |

### `PATCH /public/v2/trusted-networks/{id}`

**Partially update trusted network**

Partially updates a trusted network with the provided configuration. Only specified fields are updated.

- Operation ID: `patchTrustedNetwork`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | string | The unique identifier of the trusted network to update. |

**Request body:** `application/json` → TrustedNetworkContractV2

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |

### `GET /public/v2/trusted-networks`

**List trusted networks**

Retrieves a list of trusted networks with optional filtering by keyword, type, and pagination.

- Operation ID: `listTrustedNetwork`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `keyword` | query | no | string | Search keyword to filter trusted networks by name or other attributes. |
| `type` | query | no | string (enum: NAME, DNS_SERVERS, DNS_SEARCH_DOMAINS, HOST_NAME_IP, TRUSTED_SUBNETS, TRUSTED_GATEWAYS, TRUSTED_DHCP_SERVERS, TRUSTED_EGRESS_IPS) | Type of trusted network to filter by. |
| `offset` | query | no | integer(int32) | Number of results to skip for pagination. |
| `limit` | query | no | integer(int32) | Maximum number of results to return per page. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |

### `POST /public/v2/trusted-networks`

**Create trusted network**

Creates a new trusted network with specified configuration.

- Operation ID: `createTrustedNetwork`

**Request body:** `application/json` → TrustedNetworkContractV2

**Responses:**

| Code | Description |
| --- | --- |
| 201 | CREATED |

### Schemas

**`TrustedNetworkContractV2`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `companyId` | integer(int32) | no |
| `zpaId` | string | no |
| `createdBy` | string | no |
| `editedBy` | string | no |
| `name` | string | no |
| `conditionType` | string (enum: ALL, ANY) | no |
| `dnsServerIps` | array<string> | no |
| `dnsSearchDomains` | array<string> | no |
| `hostname` | string | no |
| `resolvedIpsForHostname` | array<string> | no |
| `trustedSubnetIps` | array<string> | no |
| `trustedGatewayIps` | array<string> | no |
| `trustedDhcpServersIps` | array<string> | no |
| `trustedEgressIps` | array<string> | no |
| `active` | boolean | no |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/trusted-networks","lastmod":"2026-01-06T23:49Z","nid":"1485341"} -->
## Trusted Networks

- Source: https://help.zscaler.com/legacy-apis/trusted-networks
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZPA API > API Developer & Reference Guide > Reference Guide > Trusted Networks
- Last modified: 2026-01-06T23:49Z

To access detailed ZPA API documentation, including references and use cases, refer to the [Zscaler Help Portal](/zpa/about-zpa-api).

### `GET /mgmtconfig/v1/admin/customers/{customerId}/network/{id}`

**Gets the trusted networks for the specified ID.**

- Operation ID: `getTrustedNetwork_1`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |
| `id` | path | yes | integer(int64) | The unique identifier of the trusted network. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `GET /mgmtconfig/v2/admin/customers/{customerId}/network`

**Gets all trusted networks for the specified customer.**

- Operation ID: `getAllTrustedNetworks`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |
| `search` | query | no | string | The search string used to support search by features and fields for the API. |
| `page` | query | no | integer(int32) | Specifies the page number. |
| `pagesize` | query | no | integer(int32) | Specifies the page size. If not provided, the default page size is 20. The max page size is 500. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### Schemas

**`TrustedNetwork`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `name` | string | yes |
| `networkId` | string | no |
| `zscalerCloud` | string | no |
| `domain` | string | no |
| `masterCustomerId` | string | no |

**`ZPathAPIError`**

| Property | Type | Required |
| --- | --- | --- |
| `reason` | string | no |
| `id` | string | no |
| `params` | array<object> | no |
| `hostname` | string | no |

**`PageListTrustedNetwork`**

| Property | Type | Required |
| --- | --- | --- |
| `totalPages` | integer(int32) | no |
| `currentCount` | integer(int64) | no |
| `totalCount` | integer(int64) | no |
| `list` | array<TrustedNetwork> | no |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/understanding-api-rate-limiting-workflow-automation-api","lastmod":"2026-01-06T23:49Z","nid":"1452116"} -->
## Understanding API Rate Limiting

- Source: https://help.zscaler.com/legacy-apis/understanding-api-rate-limiting-workflow-automation-api
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > Workflow Automation API > API Developer & Reference Guide > Understanding API Rate Limiting
- Last modified: 2026-01-06T23:49Z
- Summary: Information on rate limiting within Workflow Automation API.

Rate limits throttle the number of API calls you can make. Every endpoint has a weight, and every weight has a default rate limit, but some endpoints have rate limits that differ from the default. To learn more, see the [API Rate Limit Summary](https://help.zscaler.com/zia/api-rate-limit-summary-workflow-automation-api).

The following table provides the typical assignment and values for each weight. However, specific operations can have a different weight from these typical values.

| Weight | Typical Assignment | Req/min | Req/hr |
| --- | --- | --- | --- |
| Medium | POST | 20 | 400 |
| Light | GET, POST, DELETE | 30 | 1000 |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/understanding-authentication-service-apis","lastmod":"2026-08-23T07:06Z","nid":"1529189"} -->
## Understanding Authentication Service APIs

- Source: https://help.zscaler.com/legacy-apis/understanding-authentication-service-apis
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > Authentication Service API > Understanding Authentication Service APIs
- Last modified: 2026-08-23T07:06Z
- Summary: Introductory information about the Authentication Service API, which gives programmatic access to various Authentication Service features.

Authentication Service APIs give you programmatic access for managing identity and authentication-related features. The APIs allow you to integrate with Authentication Service for seamless identity lifecycle management and API client management.

The Authentication Service API gives you programmatic access to manage the following Authentication Service features:

- API Clients
- Users
- Groups
- Resource Servers

Zscaler can make periodic updates to the query and response parameters used by the Authentication Service API. Ensure you reference the latest API documentation to stay aligned with current configurations.

For detailed information on all available API calls, endpoints, and parameters, see [Working With APIs](https://help.zscaler.com/zidentity/zidentity-api/working-apis). To learn more about HTTP status codes, see [API Response Codes and Error Messages](https://help.zscaler.com/zidentity/api-response-codes-and-error-messages).

If you encounter any issues with the Authentication Service API, contact [Zscaler Support](https://help.zscaler.com/contact-support).

An API client refers to any application or service that wants to access the Zscaler API resources and retrieve data. To learn more, see:

- [Working With APIs > API Clients](https://help.zscaler.com/zidentity/api-clients)
- [About API Clients](https://help.zscaler.com/zidentity/about-api-clients)

You can add users to Authentication Service. To learn more, see:

- [Working With APIs > Users](https://help.zscaler.com/zidentity/users)
- [About Users](https://help.zscaler.com/zidentity/about-users)

A group is a logical entity that includes several users. Creating user groups helps in assigning multiple users to the Zscaler services quickly. To learn more, see:

- [Working With APIs > Groups](https://help.zscaler.com/zidentity/groups)
- [About Groups](https://help.zscaler.com/zidentity/about-user-groups)

Resource servers or API resources refer to the Zscaler APIs available via the OneAPI gateway. To learn more, see:

- [Working With APIs > API Resources](https://help.zscaler.com/zidentity/resource-servers)
- [Viewing API Resources](https://help.zscaler.com/zidentity/viewing-api-resources)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/understanding-easm-api","lastmod":"2026-03-05T22:39Z","nid":"1532904"} -->
## Understanding the EASM API

- Source: https://help.zscaler.com/legacy-apis/understanding-easm-api
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > EASM API > Understanding the EASM API
- Last modified: 2026-03-05T22:39Z
- Summary: Introductory information about the EASM API which gives programmatic access to various EASM features.

To enable the EASM API for your organization, contact the Zscaler Account team.

The EASM API gives you programmatic access to manage the following EASM features:

- Organizations
- Assets
- Findings
- Lookalike Domains

Zscaler provides secured access to the EASM API via [Zscaler OneAPI](https://automate.zscaler.com/docs/getting-started/getting-started), a unified programming interface for all Zscaler services specialized for platform automation. OneAPI uses a common endpoint that encompasses all Zscaler resources and secures API authorization with OAuth 2.0. API client identity registration and management are combined in Zscaler's unified identity service, [Authentication Service](https://help.zscaler.com/zidentity/what-zidentity).

Prior to using the API, Zscaler recommends reviewing [Getting Started](https://automate.zscaler.com/docs/getting-started/getting-started) with OneAPI for information regarding prerequisites, authentication, and making API calls. For detailed information on all available API calls, endpoints, and parameters, see the [Reference Guide](https://help.zscaler.com/easm/easm-api/api-developer-reference-guide/reference-guide). Zscaler can make periodic updates to the query and response parameters that the EASM API uses.

All endpoints within the EASM API are subject to a rate limit of 1,000 calls per second, per tenant. To learn more about HTTP error and status codes, see [API Response Codes and Error Messages](https://help.zscaler.com/easm/api-response-codes-and-error-messages). If you encounter any issues with the EASM API, contact Zscaler Support.

Organizations API resources allow you to retrieve all organizations configured for a tenant in the EASM Admin Portal. To learn more, see:

- [Reference Guide > Organizations](https://help.zscaler.com/easm/organizations)
- [Creating and Managing Organizations](https://help.zscaler.com/easm/creating-managing-organizations)

Assets API resources allow you to retrieve the assets that EASM discovers for an organization. In addition to the asset details, you can use separate endpoint resources to retrieve the SSL/TLS certificates that the assets use, services running on them, and technologies used on them. To learn more, see:

- [Reference Guide > Assets](https://help.zscaler.com/easm/assets)
- [About Asset Inventory](https://help.zscaler.com/easm/about-asset-inventory)
- [Understanding Asset Details](https://help.zscaler.com/easm/understanding-asset-details)

Findings API resources allow you to retrieve the findings identified for an organization's internet-facing assets after the initial scanning and discovery processes. The assets are investigated for various risk parameters, such as undetected vulnerabilities, misconfigurations, and compliance violations, and these detections are populated as findings in the EASM Admin Portal. Using these API resources, you can retrieve the list of findings, detailed information about individual findings, and evidence details and scan output for each finding. To learn more, see:

- [Reference Guide > Findings](https://help.zscaler.com/easm/findings)
- [About Findings](https://help.zscaler.com/easm/about-findings)
- [Understanding Finding Details](https://help.zscaler.com/easm/understanding-finding-details)

Lookalike Domains API resources allow you to retrieve fraudulent or fake domains that threat actors intentionally create to mimic the legitimate domains associated with your organization and deceive users for malicious activities. To learn more, see:

- [Reference Guide > Lookalike Domains](https://help.zscaler.com/easm/lookalike-domains)
- [About Lookalike Domains](https://help.zscaler.com/easm/about-lookalike-domains)
- [Understanding Lookalike Domain Details](https://help.zscaler.com/easm/understanding-lookalike-domain-details)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/understanding-error-codes","lastmod":"2026-01-06T23:49Z","nid":"1402756"} -->
## Understanding Error Codes

- Source: https://help.zscaler.com/legacy-apis/understanding-error-codes
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZDX API > API Developer & Reference Guide > Understanding Error Codes
- Last modified: 2026-01-06T23:49Z
- Summary: To provide information on HTTP status codes for ZDX API.

The table lists the HTTP status codes returned by the API.

| Code | Status | Description |
| --- | --- | --- |
| 200 | OK | The request was successful. |
| 201 | Created | The request was successful and a new resource has been created. |
| 202 | Accepted | The request has been received, but is not completed yet. |
| 203 | Non-authoritative Information | The returned information in the entity-header is not authorized, but is from a local or a third-party copy. The authorization set may be a subset or superset of the original version. |
| 204 | No Content | Content is not available. |
| 400 | Bad Request | The request could not be completed due to incorrect syntax. Repeat the request with modifications to the syntax. |
| 401 | Unauthorized | The session is not authenticated or the token duration has expired. |
| 402 | Payment Required (Experimental) | Reserved for future use. It is aimed for use in digital payment systems. |
| 403 | Forbidden | One of the following permission errors occurred:  The API key was disabled by your service provider.; User's role has no access permissions or functional scope.; A required SKU subscription is missing. Contact Zscaler Support or your Zscaler Account team for assistance. |
| 404 | Not Found | The server cannot find the requested resource. |
| 405 | Method Not Allowed | The request HTTP method is known by the server, but has been disabled and cannot be used for that resource. |
| 406 | Not Acceptable | The content does not meet the given criteria in the Accept header of the sent request. |
| 407 | Proxy Authentication Required | The client must first authenticate with the proxy. |
| 408 | Request Timeout | The server did not receive a complete request from the user within the server’s allotted timeout period. |
| 409 | Conflict | The request could not be completed due to a conflict with the current state of the resource. |
| 410 | Gone | The requested resource is no longer available on the server. |
| 411 | Length Required | The server refuses to accept the request without a defined Content- Length. Repeat the request by adding a valid Content-Length header field. |
| 412 | Precondition Failed | The user has indicated preconditions in its headers that the server does not accept. |
| 413 | Request Entity Too Large | The request entity is larger than the limits defined by the server. |
| 414 | Request-URI Too Long | The URI requested by the client is longer than the server can interpret. |
| 415 | Unsupported Media Type | The media type in Content-type of the request is not supported by the server. |
| 416 | Requested Range Not Satisfiable | The range specified by the Range header field in the request cannot be fulfilled. |
| 417 | Expectation Failed | The expectation indicated by the Expect request header field cannot be met by the server. |
| 429 | Too Many Requests | The user has sent too many requests in a given amount of time and exceeded the rate limit or device threshold. To learn more, see [Understanding Rate Limiting](https://help.zscaler.com/zdx/understanding-rate-limiting). |
| 431 | Request Header Fields Too Large | The server is unable to process the request because the header fields are too large. |
| 500 | Internal Server Error | The server encountered an unexpected condition which prevented the fulfillment of the request. |
| 501 | Not Implemented | The HTTP method is not supported by the server and cannot be handled. |
| 502 | Bad Gateway | The server received an invalid response while working as a gateway to handle the request. |
| 503 | Service Unavailable | The server is not ready to handle the request. |
| 504 | Gateway Timeout | The server is acting as a gateway and cannot get a response in time for a request. |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/understanding-rate-limiting","lastmod":"2026-01-06T23:49Z","nid":"1400406"} -->
## Understanding Rate Limiting

- Source: https://help.zscaler.com/legacy-apis/understanding-rate-limiting
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZIA API > API Developer & Reference Guide > Understanding Rate Limiting
- Last modified: 2026-01-06T23:49Z
- Summary: Information on rate limiting within Zscaler's cloud service API.

Every endpoint and action has two of rate limit types:

- A lower bound limit that protects against high bursts of requests over a short period of time
- An upper bound limit that protects against a high volume of requests over a long period of time

These limits throttle the number of API calls you can make. Every endpoint has a weight, and every weight has a default rate limit, but some endpoints have exceptions. To learn more, see the [API Rate Limit Summary](https://help.zscaler.com/zia/api-rate-limit-summary).

The following table provides the typical assignment for each weight. However, specific operations can have a different weight from these typical values.

| Weight | Typical Assignment | Req/sec | Req/min | Req/hr |
| --- | --- | --- | --- | --- |
| Heavy | DELETE | - | 1 | 4 |
| Medium | POST, PUT | 1 | - | 400 |
| Light | GET | 2 | - | 1000 |

As a best practice, after each call to an endpoint, your script should include a wait (or sleep) period. For example in Python, you would use the `time.sleep()` function. When the rate limit is exceeded, a [429 HTTP error message](https://help.zscaler.com/zia/api-response-codes-and-error-messages) is returned with a `Retry-After` response in the Body. For example:

```
{
   "message": "Rate Limit (1/SECOND) exceeded",
   "Retry-After": "0 seconds"
}
```
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/understanding-rate-limiting-1","lastmod":"2026-01-06T23:49Z","nid":"1484866"} -->
## Understanding Rate Limiting

- Source: https://help.zscaler.com/legacy-apis/understanding-rate-limiting-1
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZPA API > API Developer & Reference Guide > Understanding Rate Limiting
- Last modified: 2026-01-06T23:49Z
- Summary: Information about rate limiting applicable to the Zscaler Private Access (ZPA)cloud service API.

Rate limits throttle the number of API calls you can make for any basic CRUD operation.

The system will rate limit if an endpoint is called from a given IP more than:

- 20 times in a 10-second interval for a `GET` call.
- 10 times in a 10-second interval for any `POST/PUT/DELETE` call.

All rate limits start as soon as the first call is executed. Calls can occur more than once per second, but no more than the limits for each operation type.

When an API request is rate limited, error code 429 is returned along with a response header. The response header includes the `retry-after` field, which is a retry mechanism that indicates the time required to wait before another call can be made. The following example is a response header that includes the `retry-after` field. The value `13s` indicates 13 seconds:

```
{
  "content-type": "application/json",
  "date": "Wed, 6 Mar 2024 11:38 GMT",
  "retry-after": "13s"
}
```

To learn more, see [API Response Codes and Error Messages](https://help.zscaler.com/zpa/api-response-codes-and-error-messages).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/understanding-rate-limiting-2","lastmod":"2026-01-06T23:49Z","nid":"1397331"} -->
## Understanding Rate Limiting

- Source: https://help.zscaler.com/legacy-apis/understanding-rate-limiting-2
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZDX API > API Developer & Reference Guide > Understanding Rate Limiting
- Last modified: 2026-01-06T23:49Z
- Summary: To provide information on rate limitations based on tier levels within ZDX's API.

Rate limits throttle the number of API calls you can make for any basic CRUD operation for scalability purposes.

Based on your tier level, your system rate limits if an endpoint is called from a given IP when one of the following occurs:

| **Tier Level** | **Number of Licenses** | **API Calls/Second** | **API Calls/Minute** | **API Calls/Hour** | **API Calls/Day** |
| --- | --- | --- | --- | --- | --- |
| 1 | 5,000 | 5 | 30 | 1,000 | 10,000 |
| 2 | 20,000 | 5 | 60 | 3,000 | 15,000 |
| 3 | 100,000 | 5 | 120 | 6,000 | 30,000 |
| 4 | More than 100,000 | 5 | 180 | 9,000 | 60,000 |

All rate limits start as soon as the first call is executed. Calls may occur more than once per second, but no more than the limits for each operation type.

Clients who are subject to rate limiting need to back off exponentially in order to proceed further.

## Rate Limit Headers

The Rate Limit headers provide information about the current status of rate limits. This allows users to plan ahead for their API integration to prevent hitting the rate limit and receiving the 429 error code.

The Rate Limit headers are:

- RateLimit-Limit: The rate limit ceiling that is applicable for the current API request.
- RateLimit-Remaining: The number of API requests remaining for the current rate-limit window.
- RateLimit-Reset: The time at which the rate limit resets, specified in UTC epoch time (in seconds).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/understanding-rate-limiting-3","lastmod":"2026-01-15T20:05Z","nid":"1417131"} -->
## Understanding Rate Limiting

- Source: https://help.zscaler.com/legacy-apis/understanding-rate-limiting-3
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > Zscaler Client Connector API > API Developer & Reference Guide > Understanding Rate Limiting
- Last modified: 2026-01-15T20:05Z
- Summary: Information on rate limitations within Zscaler Client Connector's API.

Rate limits throttle the number of API calls you can make for any essential CRUD operation.

For an organization, the system rate limits all endpoints called from a given IP address to *100 API calls per hour*except for the `/downloadDevices`, `/downloadServiceStatus`, and `/downloadDisableReasons` endpoints, for which the rate limit is *3 API calls per day.*

All rate limits start as soon as the first call is executed. Calls can occur more than once per second, but no more than the limits for each operation type.

Clients subject to rate limits must back off exponentially to proceed further.

## Rate Limit Headers

Rate Limit headers in the response provide information about the current status of API rate limits. This helps users plan ahead for their API integrations to avoid reaching the rate limit and receiving the `429` (Too Many Requests) error code. The system sets the following headers when rate limits are enforced:

- `X-Rate-Limit-Remaining`: Indicates the number of API requests remaining within the current rate limit window.
- `X-Rate-Limit-Retry-After-Seconds`: Specifies the number of seconds the client must wait before making another API call if the rate limit has exceeded.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/understanding-rate-limits","lastmod":"2026-08-21T07:06Z","nid":"1447231"} -->
## Understanding Rate Limits

- Source: https://help.zscaler.com/legacy-apis/understanding-rate-limits
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > Zscaler Cloud & Branch Connector API > API Developer & Reference Guide > Understanding Rate Limits
- Last modified: 2026-08-21T07:06Z
- Summary: Information on rate limits for Zscaler Cloud & Branch Connector API

Rate limits throttle the number of API calls you can make for POST, GET, PUT, and DELETE operations. Every endpoint and operation has two rate limit types:

- A lower bound limit that protects against a high volume of requests over a short period of time
- An upper bound limit that protects against a high volume of requests over a long period of time

These limits throttle the number of API calls you can make. Every endpoint has a weight, and every weight has a default rate limit.

The following table provides the typical assignment for each weight. However, specific operations can have a different weight from these typical values.

| Weight | Typical Assignment | Requests/sec | Requests/min | Requests/hr |
| --- | --- | --- | --- | --- |
| Heavy | DELETE | - | 1 | 40 |
| Medium | POST, PUT | 1 | - | 400 |
| Light | GET | 2 | - | 1000 |

As a best practice, after each call to an endpoint, your script should include a wait (or sleep) period. For example in Python, you would use the `time.sleep()` function. When the rate limit is exceeded, a [429 HTTP error message](https://help.zscaler.com/cloud-branch-connector/api-response-codes-and-error-messages) is returned with a `Retry-After` response in the Body. For example:

```
{
   "message": "Rate Limit (1/SECOND) exceeded",
   "Retry-After": "0 seconds"
}
```
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/understanding-workflow-automation-api","lastmod":"2026-08-14T08:52Z","nid":"1452066"} -->
## Understanding Workflow Automation API

- Source: https://help.zscaler.com/legacy-apis/understanding-workflow-automation-api
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > Workflow Automation API > Understanding Workflow Automation API
- Last modified: 2026-08-14T08:52Z
- Summary: Information about the Workflow Automation API management.

The Workflow Automation API gives you programmatic access to manage DLP incidents created in your organization. DLP incidents are transactions that have violated the Data Protection (DLP and SaaS API) policies configured by your organization in Zscaler Internet Access (ZIA). The admin to whom a DLP incident is assigned can take various actions to resolve the incident using Workflow Automation API. To learn more, see:

- API Authentication
- Audit Logs
- CSV User Attributes
- DLP Incidents
- Email Quarantine

Email Quarantine API resources allow you to release the quarantined email to one or more of its recipients. It also provides the quarantined email release status for the recipients. To learn more, see:

- [Reference Guide > Email Quarantine](https://help.zscaler.com/legacy-apis/email-quarantine#/dlp/v1/incidents/%7BdlpIncidentId%7D/quarantine/release-post)
- [Viewing & Managing Incident Details](https://help.zscaler.com/workflow-automation/viewing-managing-incident-details)

Audit logs API resources allow you to filter records of the actions that every admin performs in Workflow Automation. To learn more, see:

- [Reference Guide > Audit Logs](https://help.zscaler.com/legacy-apis/audit-logs)
- [About Audit Logs](https://help.zscaler.com/workflow-automation/about-audit-logs)

CSV user attributes API resources allow you to import user attributes, such as the employee ID, email address, and manager's name, as a .csv file into Workflow Automation. To learn more, see:

- [Reference Guide > CSV User Attributes](https://help.zscaler.com/legacy-apis/csv-user-attributes)
- [Managing User Attributes](https://help.zscaler.com/workflow-automation/managing-user-attributes)

Authentication API resources allow you to authenticate and create an API session, check for an existing API session, etc. To learn more, see:

- [Reference Guide > API Authentication](https://help.zscaler.com/legacy-apis/api-authentication-workflow-automation-api)
- [Getting Started](https://help.zscaler.com/zia/getting-started-workflow-automation-api)

Workflow Automation API allows you to retrieve information about transactions that have violated the Data Protection policies of your organization. You can also find a DLP incident using the incident ID or transaction ID, get the actual data that triggered the incident, close the incident, etc. To learn more, see:

- [Reference Guide > DLP Incidents](https://help.zscaler.com/legacy-apis/dlp-incidents-workflow-automation-api)
- [About Incidents](https://help.zscaler.com/zia/about-incidents)
- [Viewing & Managing Incident Details](https://help.zscaler.com/zia/viewing-managing-incident-details)

To learn more about rate limits and HTTP status codes, see [Understanding API Rate Limiting](https://help.zscaler.com/zia/understanding-api-rate-limiting-workflow-automation-api) and [API Response Codes and Error Messages](https://help.zscaler.com/zia/api-response-codes-error-messages-workflow-automation-api). If you encounter any issues with the Workflow Automation API, contact Zscaler Support.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/understanding-zdx-api","lastmod":"2026-01-06T23:49Z","nid":"1397191"} -->
## Understanding the ZDX API

- Source: https://help.zscaler.com/legacy-apis/understanding-zdx-api
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZDX API > Understanding the ZDX API
- Last modified: 2026-01-06T23:49Z
- Summary: Introductory information about Digital Experience (ZDX) API, which gives programmatic access to various ZDX features.

The ZDX API gives you programmatic access to ZDX features:

- Authentication
- Administration
- Alerts
- Inventory
- Reports
- Troubleshooting

If you are using ZDX API, be aware of the caveats:

- Inconsistency in data
- Delay in data
- ZDX Score value of -1

Prior to the use of API, Zscaler recommends reviewing [Getting Started](https://help.zscaler.com/zdx/getting-started-zdx-api) for information regarding prerequisites, authentication, and making API calls.

For information on rate limits, see [Understanding Rate Limiting](https://help.zscaler.com/zdx/understanding-rate-limiting). To learn more about HTTP status codes, see [Understanding Error Codes](https://help.zscaler.com/zdx/understanding-error-codes). If you encounter any issues with the ZDX API, contact Zscaler Support.

Returns the authentication token for access to ZDX API.

Retrieves ZDX Scores for applications and specific device health metrics and events.

Most Report API endpoints require a 2-hour time range to provide 2 hours of data. If more data is required for a longer duration, another request with a different 2-hour time frame must be sent. For example, you cannot send an API request from 12:00 PM to 4:00 PM as this exceeds 2 hours. You must send an API request with a time range from 12:00 PM to 2:00 PM and another one from 2:00 PM to 4:00 PM.

The endpoint, `/devices/{deviceid}/events`, does not require a time range.

Lists the active locations and departments for a tenant.

Retrieves alert details such as device, application, network performance, and ZDX Score.

Some Alert API endpoints require a 2-hour time range to provide 2 hours of data. If more data is required for a longer duration, another request with a different 2-hour time frame must be sent. For example, you cannot send an API request from 12:00 PM to 4:00 PM as this exceeds 2 hours. You must send an API request with a time range from 12:00 PM to 2:00 PM and another one from 2:00 PM to 4:00 PM.

The following endpoints do not require a time range:

- `/alerts/{alert_id}`
- `/alerts/{alert_id}/affected_devices`

Start deep tracing on a specific user and their respective device.

Retrieve the distribution of software information across your organization.

The data returned by the ZDX API might not exactly match the data on the ZDX UI. The difference between the data is a marginal 2% because the aggregated metrics compute using approximate functions. The ZDX API does this in order to maximize performance.

For example, the Page Fetch Time (PFT) for a Web probe on the ZDX UI is 89ms while the API shows PFT as 90ms.

Zscaler Client Connector does the hard work of collecting all the telemetry and reporting. This can cause a delay from collection to reporting, which is estimated to be 20 minutes. To get the full data for an hour, ensure that you use the correct timestamp and adjust for this delay.

If you receive a ZDX Score of -1 on the ZDX API, then there is no data available.
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/understanding-zia-api","lastmod":"2026-12-10T03:21Z","nid":"1400486"} -->
## Understanding ZIA APIs

- Source: https://help.zscaler.com/legacy-apis/understanding-zia-api
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZIA API > Understanding ZIA APIs
- Last modified: 2026-12-10T03:21Z
- Summary: Introductory information about Zscaler's APIs, which give programmatic access to various Zscaler Internet Access (ZIA) features.

Zscaler Internet Access (ZIA) provides three APIs: the cloud service API, Sandbox Submission API, and 3rd-Party App Governance API. To learn more about authentication, making API calls, and activating configuration changes, see [Getting Started](https://help.zscaler.com/zia/api-getting-started). For detailed information on all available API calls, endpoints, and parameters, see the [Reference Guide](https://help.zscaler.com/zia/about-api). For a table summarizing all available API calls, endpoints, and rate limits, see the [API Rate Limit Summary](https://help.zscaler.com/zia/api-rate-limit-summary). To try out requests and responses for API calls using the Postman app, see [Configuring the Postman REST API Client](https://help.zscaler.com/zia/configuring-postman-rest-api-client).

## Cloud Service API

Availability of the cloud service API is limited. To enable this API for your organization, contact Zscaler Support.

The cloud service API gives you programmatic access to the following ZIA features:

- Activation
- Adaptive Access Profiles
- Admin Audit Logs
- Admin & Role Management
- Advanced Settings
- Advanced Threat Protection Policy
- Alerts
- API Authentication
- Authentication Settings
- Azure Integrations
- Bandwidth Control & Classes
- Browser Isolation
- Cloud Applications
- Cloud App Control Policy
- Cloud Nanolog Streaming Service (NSS)
- Devices
- Device Groups
- Data Loss Prevention (DLP)
- DNS Control Policy
- End User Notifications
- Endpoint Data Loss Prevention (DLP)
- Event Logs
- File Type Control Policy
- Firewall Policies
- Forwarding Control Policy
- FTP Control Policy
- HTTP Header Control
- Intermediate CA Certificates
- IoT Report
- IPS Control Policy
- Location Management and Traffic Forwarding
- Malware Protection Policy
- Mobile Malware Protection Policy
- NAT Control Policy
- Organization Details
- Outbound Email DLP Policy
- PAC Files
- Partner Integrations
- Policy Export
- Remote Assistance Support
- Root Certificates
- Rule Labels
- SaaS Security API
- Sandbox Policy & Settings
- Sandbox Report
- Secure Browsing
- Security Policy Settings
- Security & UEBA Alerts
- Service Edges
- Shadow IT Report
- SMPC Instance
- SSL Inspection Policy
- System Audit Report
- Time Intervals
- Traffic Capture Policy
- Traffic Capture Settings
- URL Categories
- URL Filtering Policy
- URL & Cloud App Control Policy Settings
- User Authentication Settings
- User Management
- Votiro CDR
- Workload Groups

## Sandbox Submission API

To obtain access to the Sandbox Submission API, contact your Zscaler Account team.

The Sandbox Submission API gives you programmatic access to Zscaler Sandbox, which allows you to submit files to perform behavioral analysis. By default, files are directly submitted to the Sandbox to obtain a verdict. If a verdict already exists for the file, you can optionally force the Sandbox to reanalyze the file. You can submit up to 100 raw and archive files (e.g., ZIP) per day for Sandbox analysis. To learn more about the file types supported, see [About Sandbox](https://help.zscaler.com/zia/about-sandbox).

The Sandbox Submission API also allows you to perform out-of-band file inspection to generate real-time verdicts. Zscaler leverages capabilities such as Malware Prevention, Advanced Threat Prevention, Sandbox cloud effect, AI/ML-driven file analysis, and integrated third-party threat intelligence feeds to inspect files and classify them as benign or malicious instantaneously. You can submit raw and archive files (e.g., ZIP), and each file is limited to a maximum size of 400 MB. All file types that are supported by the [Malware Protection policy](https://help.zscaler.com/zia/configuring-malware-protection-policy) and [Advanced Threat Protection](https://help.zscaler.com/zia/configuring-advanced-threat-protection-policy) policy are supported.

Dynamic file analysis is not included in out-of-band file inspection.

- [Reference Guide > Sandbox Submission](https://help.zscaler.com/zia/cloud-sandbox-submission)
- [Configuring the Sandbox Policy](https://help.zscaler.com/zia/configuring-sandbox-policy)
- [Configuring the Default Sandbox Rule](https://help.zscaler.com/zia/configuring-default-sandbox-rule)

## 3rd-Party App Governance API

To access the 3rd-Party App Governance API, you must have an 3rd-Party App Governance trial or license. To obtain a trial or license, contact your Zscaler Account team.

The 3rd-Party App Governance API gives you programmatic access to [Zscaler 3rd-Party App Governance](https://help.zscaler.com/zia/what-3rd-party-app-governance), which allows you to search the 3rd-Party App Governance Catalog for an application by name, app ID, or a valid URL (i.e., consent or marketplace link). If the application is not found in the catalog, it is automatically submitted to the 3rd-Party App Governance Sandbox for analysis. After analysis is complete, you can perform a subsequent search for the application and retrieve its information.

The 3rd-Party App Governance API also allows you to retrieve the list of [custom views](https://help.zscaler.com/zia/custom-views/) that you have configured in the 3rd-Party App Governance Admin Portal and includes all configurations that define the custom view. You can then retrieve all applications that are related to a specified custom view.

To learn more, see [Reference Guide > 3rd-Party App Governance](https://help.zscaler.com/zia/apptotal-api).

You can retrieve information about Isolation profiles.

To learn more, see:

- [Reference Guide > Browser Isolation](https://help.zscaler.com/zia/browser-isolation) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with Browser Isolation permission under Policy & Components > Shared Policy Components.
- [What Is Isolation?](https://help.zscaler.com/isolation/what-isolation)
- [Creating Isolation Profiles for ZIA](https://help.zscaler.com/isolation/creating-zia-isolation-profile-isolation)

You can retrieve information about Cloud App Control policy rules.

To learn more, see:

- [Reference Guide > Cloud App Control Policy](https://help.zscaler.com/zia/cloud-app-control-policy) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full access to URL & Cloud App Control permission under Policy & Components > Access Control. The tenant profiles API resources require full access under Administration > Tenant Profiles.
- [About Cloud App Control](https://help.zscaler.com/zia/about-cloud-app-control)
- [About Tenant Profiles](https://help.zscaler.com/zia/about-tenant-profiles)

You can download and export CSV-formatted admin audit log reports that include all policy changes and API calls. Audit log reports are stored for the last 6 months, and you can download reports for up to 31 days or a maximum of 1,000 records at a time.

To learn more, see:

- [Reference Guide > Admin Audit Logs](https://help.zscaler.com/zia/admin-audit-logs) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Audit Logs permission under Administration Controls.
- [Admin Audit Logs Use Cases](https://help.zscaler.com/zia/audit-log-use-cases)
- [About Audit Logs](https://help.zscaler.com/zia/about-audit-logs)

A denylist is a list of malicious URLs to and from which Zscaler blocks all internet traffic. Zscaler provides a continuously updated global denylist, and each organization can manage a custom denylist. To retrieve or replace a denylist, use the `/security/advanced` endpoint. To add or remove individual URLs in a denylist, use the `security/advanced/blacklistUrls` endpoint.

An allowlist is a list of URLs that Zscaler exempts from security scanning. Zscaler does not provide a global allowlist, but each organization can manage a custom allowlist. A local allowlist can contain up to 255 URLs. To retrieve or replace an allowlist, use the `/security` endpoint. However, you cannot add or remove individual URLs to an allowlist using the API.

For your organization's custom denylist and allowlist, you can add up to 25K custom URLs and IPs across all categories (custom and predefined).

To learn more, see:

- [Reference Guide > Security Policy Settings](https://help.zscaler.com/zia/security-policy-settings) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Advanced Threat Protection permission under Policy & Components > Security.
- [Security Policy Settings Use Cases](https://help.zscaler.com/zia/security-policy-settings-use-cases)
- [About Policy Enforcement](https://help.zscaler.com/zia/about-policy-enforcement)
- [Adding URLs to the Denylist](https://help.zscaler.com/zia/adding-urls-denylist)
- [Adding URLs to the Allowlist](https://help.zscaler.com/zia/adding-urls-allowlist)

The Zscaler service performs SSL inspection by acting as a full SSL proxy or a trusted man-in-the-middle (MITM) proxy. To perform SSL inspection, Zscaler needs to generate domain certificates (end-entity certificates) dynamically using a Certificate Authority (CA) issued by either Zscaler or your organization. Using Intermediate CA Certificates API resources, you can:

- Create a custom intermediate CA certificate.
- Generate a key pair.
- Generate and download a Certificate Signing Request (CSR).
- Upload a signed intermediate CA certificate and certificate chain.
- Finalize a certificate.
- Mark a certificate as default.
- Download an intermediate CA certificate.
- Delete an intermediate CA certificate.
- Retrieve a list of intermediate CA certificates for SSL inspection

To learn more, see:

- [Reference Guide > Intermediate CA Certificates](https://help.zscaler.com/zia/intermediate-ca-certificates) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Intermediate CA Certificates permission under Policy & Components > Decryption.
- [Intermediate CA Certificates Use Cases](https://help.zscaler.com/zia/intermediate-ca-certificates-use-cases)
- [SSL Inspection](https://help.zscaler.com/zia/about-ssl-inspection)

Predefined and custom URL categories provide a way to classify URLs for your organization. Using URL Categories API resources, you can:

- Add or remove a URL for a predefined URL category.
- Get information about predefined and custom categories.
- Look up the categorization of specified URLs.
- Add, update, and delete custom categories.
- Update custom categories with IP addresses and URLs.
- Find matching entries for URLs in existing custom URL categories and add related entries to a single category.

To learn more, see:

- [Reference Guide > URL Categories](https://help.zscaler.com/zia/url-categories) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission for the respective URL Categories components under Policy & Components.
- [URL Categories Use Cases](https://help.zscaler.com/zia/url-categories-use-cases)
- [About URL Categories](https://help.zscaler.com/zia/about-url-categories)

Using User Management API resources, you can retrieve user, group, and department information as well as add, update, and delete users.

To learn more, see:

- [Reference Guide > User Management](https://help.zscaler.com/zia/user-management) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full User Management permission under Administration Controls.
- [User Management Use Cases](https://help.zscaler.com/zia/user-management-use-cases)
- [About Authentication Profile](https://help.zscaler.com/zia/about-authentication-profile)
- [Authenticating and Managing Users](https://help.zscaler.com/zia/about-provisioning-authenticating-users)

Location Management API resources allow you to retrieve all attributes of a Zscaler service-defined location or sublocation as a request, add or update locations with VPN credentials or static IP addresses, add or update sublocations, and delete locations and sublocations. You can also retrieve an up-to-date list of countries that are used in location configuration.

To learn more, see:

- [Reference Guide > Location Management](https://help.zscaler.com/zia/location-management) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Locations and VPN Credentials Management permissions under Traffic Forwarding.
- [Location Management Use Cases](https://help.zscaler.com/zia/location-management-use-cases)
- [About Locations](https://help.zscaler.com/zia/about-locations)
- [Understanding Sublocations](https://help.zscaler.com/zia/understanding-sublocations)
- [About VPN Credentials](https://help.zscaler.com/zia/about-vpn-credentials)

### Getting and Updating VPN Credentials for Specific Locations

The Zscaler service also inspects internal traffic within an organization's corporate network using ZIA Public Service Edges or secure web gateways. Traffic forwarding is enabled through IPSec VPN tunneling, and requires that the proper user credentials are configured. Using Location Management endpoints, you can get and update VPN credentials for specific locations.

To retrieve VPN credential information for locations, use the `/vpnCredentials` endpoint. To retrieve and update individual VPN credentials for a VPN ID, use the `/vpnCredentials/{vpnId}` endpoint.

User passwords can be randomly regenerated at regular intervals (e.g., every 30 days).

To learn more, see:

- [Reference Guide > Traffic Forwarding](https://help.zscaler.com/zia/traffic-forwarding-0) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full VPN Credentials Management permissions under Traffic Forwarding.
- [VPN Credentials Use Cases](https://help.zscaler.com/zia/vpn-credentials-use-cases)
- [About VPN Credentials](https://help.zscaler.com/zia/about-vpn-credentials)
- [Configuring an IPSec VPN Tunnel](https://help.zscaler.com/zia/configuring-ipsec-vpn-tunnel)

### Managing IPSec VPN Tunnels for SD-WAN Partner Integrations

The API resources used to support this functionality are for SD-WAN partner use only.

A Software-Defined Wide Area Networking (SD-WAN) partner API key enables technology partner access to the [Location Management](https://help.zscaler.com/zia/about-api) resources and a [VPN Credentials](https://help.zscaler.com/zia/about-api) resource within the cloud service API. For details and SD-WAN deployment configuration guides for each partner, refer to the [SD-WAN partner site](https://www.zscaler.com/partners/technology/sd-wan) or contact Zscaler Business Development.

To learn more, see:

- [Reference Guide > Location Management](https://help.zscaler.com/zia/location-management)
- [Reference Guide > Traffic Forwarding for information on the `POST /vpnCredentials` resource](https://help.zscaler.com/zia/traffic-forwarding-0#/vpnCredentials-post) To make calls to Locations and VPN Credentials resources, the authenticated [SD-WAN partner API client](https://help.zscaler.com/zia/adding-sd-wan-partner-api-clients) must have **SD-WAN Partner Access** for their [SD-WAN partner API role](https://help.zscaler.com/zia/adding-sd-wan-partner-api-roles) as well as a [partner API key](https://help.zscaler.com/zia/configuring-sdwan-integration#AddNewKey). To learn more, see [SD-WAN API Integration for IPSec VPN Tunnel Provisioning](https://help.zscaler.com/zia/sd-wan-api-integration) and [Getting Started](https://help.zscaler.com/zia/api-getting-started).
- [SD-WAN API Integration for IPSec VPN Tunnel Provisioning](https://help.zscaler.com/zia/sd-wan-api-integration)
- [About Locations](https://help.zscaler.com/zia/about-locations)
- [About VPN Credentials](https://help.zscaler.com/zia/about-vpn-credentials)
- [Configuring an IPSec VPN Tunnel](https://help.zscaler.com/zia/configuring-ipsec-vpn-tunnel)

### Getting GRE Tunnel, Static IP Address, Virtual IP Address, and Region Information

ZIA enables you to self-provision your static IP addresses or GRE tunnels to connect to the Zscaler service. Virtual IP addresses (VIPs) are used to establish IPSec VPN tunnels. The Traffic Forwarding API resources allow you to retrieve self-service GRE tunnel, static IP provisioning, service location VIP, and region-specific information.

To learn more, see:

- [Reference Guide > Traffic Forwarding](https://help.zscaler.com/zia/traffic-forwarding-0) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full GRE Tunnels and Static IPs permissions and the necessary permissions for other individual components under Traffic Forwarding.
- [About Generic Routing Encapsulation](https://help.zscaler.com/zia/about-generic-routing-encapsulation-gre)
- [About Static IP](https://help.zscaler.com/zia/about-static-ip)
- [SD-WAN API Integration for IPSec VPN Tunnel Provisioning](https://help.zscaler.com/zia/sd-wan-api-integration)

### Configuring and Managing Extranet Resources

You can configure and manage extranets that enable an organization to connect its internal network with another organization's network (e.g., partners, third-party vendors, etc.) that does not use a Zscaler service through Extranet Application Support. Extranet Application Support enables Zscaler-managed organization users to securely access extranet resources through an IPSec VPN tunnel established between a Zscaler service location and the external organization's service location, without requiring additional hardware or software installations. Using these resources, you can add, modify, and delete extranets and retrieve the list of extranets configured for your organization.

To learn more, see:

- [Reference Guide > Traffic Forwarding](https://help.zscaler.com/zia/traffic-forwarding-0) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Locations and VPN Credentials Management permissions under Traffic Forwarding.
- [Understanding Extranet Application Support](https://help.zscaler.com/zia/understanding-extranet-application-support)
- [About Extranet](https://help.zscaler.com/zia/about-extranet)
- [Configuring an Extranet](https://help.zscaler.com/zia/configuring-extranet)

### Managing Service Location Exclusion

Service Location Exclusion API resources allow you to disable the tunnels terminating at a virtual IP (VIP) address of a Zscaler service location, triggering a failover from primary to secondary tunnels in the event of service disruptions, Zscaler Trust Portal incidents, disasters, etc. This capability is supported by excluding service locations from service based on the traffic forwarding method. You can retrieve the list of Zscaler service locations that can be excluded from service to your organization and the list of service locations that are currently excluded from service based on your configured exclusions. Additionally, you can add, edit, and delete exclusions.

Currently, only the IPSec VPN tunnel forwarding method is supported for exclusion.

To learn more, see:

- [Reference Guide > Traffic Forwarding](https://help.zscaler.com/zia/traffic-forwarding-0) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Subclouds & Service Location Exclusion permissions under Traffic Forwarding.
- [About Service Location Exclusion Based on Traffic Forwarding Method](https://help.zscaler.com/zia/about-data-center-exclusion-based-traffic-forwarding-method)
- [Excluding a Service Location Based on Traffic Forwarding Method](https://help.zscaler.com/zia/excluding-data-center-based-traffic-forwarding-method)

Sandbox Policy & Settings API resources allow you to create, read, update, and delete Sandbox policy rules via the `/sandboxRules` endpoints. In addition, these resources allow each organization to create and manage a custom blocklist of MD5 file hashes for files that go through behavioral analysis by Sandbox. To retrieve or replace the custom blocklist, use the `/behavioralAnalysisAdvancedSettings` endpoint. To retrieve quota availability information for the MD5 file hashes, use the `/behavioralAnalysisAdvancedSettings/fileHashCount` endpoint.

You can add up to 10K MD5 file hashes to your custom blocklist.

To learn more, see:

- [Reference Guide > Sandbox Policy & Settings](https://help.zscaler.com/zia/sandbox-policy-settings) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Sandbox permission under Policy & Components > Security.
- [About Sandbox](https://help.zscaler.com/zia/about-sandbox)
- [Configuring the Sandbox Policy](https://help.zscaler.com/zia/configuring-sandbox-policy)
- [Add Custom File Hashes](https://help.zscaler.com/zia/add-custom-file-hashes)

Sandbox Report API resources allow you to get a full or summary [Sandbox Detail Report](https://help.zscaler.com/zia/viewing-sandbox-reports-data) for any file that was sent for analysis from any organization on the Zscaler cloud.

To learn more, see:

- [Reference Guide > Sandbox Report](https://help.zscaler.com/zia/cloud-sandbox-report) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Sandbox permission under Policy & Components > Security.
- [Sandbox Report Use Cases](https://help.zscaler.com/zia/sandbox-report-use-cases)
- [About Sandbox](https://help.zscaler.com/zia/about-sandbox)
- [Viewing Sandbox Reports and Data](https://help.zscaler.com/zia/viewing-sandbox-reports-data)

Admin & Role Management API resources allow you to retrieve admin role information, which dictates the level of access that admins have in the ZIA Admin Portal. These resources also allow you to add, update, or delete admins within your organization. You can also retrieve information about the current administrator or auditor user accessing the API, and update and retrieve the password expiration information.

To learn more, see:

- [Reference Guide > Admin & Role Management](https://help.zscaler.com/zia/admin-role-management) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Administrator Management and Role Management permissions under Administration Controls.
- [About Role Management](https://help.zscaler.com/zia/about-role-management)
- [About Administrators](https://help.zscaler.com/zia/about-administrators)

Data Loss Prevention (DLP) API resources allow you to retrieve information for DLP dictionaries, engines, incident receivers, Internet Content Adaptation Protocol (ICAP) servers, Cloud-to-Cloud Incident Receivers, etc. In addition, you can create and update DLP predefined dictionaries, Exact Data Match (EDM) and Indexed Document Match (IDM) dictionaries, notifications, and policy rules. You can also create and delete custom DLP engines, update predefined and custom DLP engines, and validate DLP engine expressions formed by combining DLP dictionaries using logical operators.

To learn more, see:

- [Reference Guide > Data Loss Prevention (DLP)](https://help.zscaler.com/zia/data-loss-prevention) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Data Loss Prevention permission and the necessary individual policy components under Policy & Components > Data Protection.
- [About Data Loss Prevention (DLP)](https://help.zscaler.com/zia/about-data-loss-prevention)
- [About DLP Dictionaries](https://help.zscaler.com/zia/about-dlp-dictionaries)
- [About DLP Notification Templates](https://help.zscaler.com/zia/about-dlp-notification-templates)
- [About Exact Data Match](https://help.zscaler.com/zia/about-exact-data-match)
- [About Indexed Document Match](https://help.zscaler.com/zia/about-indexed-document-match)
- [About DLP Engines](https://help.zscaler.com/zia/about-dlp-engines)
- [Understanding DLP Engines](https://help.zscaler.com/zia/understanding-dlp-engines)
- [About Cloud-to-Cloud Incident Forwarding](https://help.zscaler.com/zia/about-cloud-cloud-incident-forwarding)

Device Groups API resources allow you to retrieve device group information. ZIA maintains a list of all the devices in your organization that have Zscaler Client Connector deployed on them. These devices are categorized under predefined groups based on their OS type.

To learn more, see:

- [Reference Guide > Device Groups](https://help.zscaler.com/zia/device-groups) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with Device Management permission under Policy & Components > Shared Policy Components.
- [About Device Groups](https://help.zscaler.com/zia/about-device-groups)

Firewall Policies API resources allow you to create, read, update, and delete Firewall Filtering policy rules and their criteria.

To learn more, see:

- [Reference Guide > Firewall Policies](https://help.zscaler.com/zia/firewall-policies) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Firewall Control permission under Policy & Components > Access Control. Policy resources, such as network services and network applications, can be managed with any Firewall policy permission. However, some policy objects, such as IP & FQDN groups and time intervals have separate permissions alongside the respective policy permissions.
- [Configuring Firewall Policies](https://help.zscaler.com/zia/configuring-firewall-policies)

Rule Labels API resources allow you to create labels and associate them with URL Filtering policy rules. You can also retrieve a list of rule labels based on the specified rule type using the Rule Labels API resources.

To learn more, see:

- [Reference Guide > Rule Labels](https://help.zscaler.com/zia/rule-labels) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with the associated policy permissions.
- [About Rule Labels](https://help.zscaler.com/zia/about-rule-labels)
- [About URL Filtering](https://help.zscaler.com/zia/about-url-filtering)

URL Filtering Policy API resources allow you to retrieve information about and manage rules that limit your exposure to liability by managing access to web content based on a site's URL categorization. You can also retrieve the count of URL filtering rules based on specified search criteria using the URL Filtering Policy API resources.

To learn more, see:

- [Reference Guide > URL Filtering Policy](https://help.zscaler.com/zia/url-filtering-policy) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full URL & Cloud App Control policy permission under Policy & Components > Access Control.
- [About URL Filtering](https://help.zscaler.com/zia/about-url-filtering)
- [Fetching URL Filtering Rules Using Pagination and Search Filters](https://help.zscaler.com/zia/fetching-url-filtering-rules-using-pagination-and-search-filters)

User Authentication Settings API resources allow you to exempt URLs from cookie authentication.

To learn more, see:

- [Reference Guide > User Authentication Settings](https://help.zscaler.com/zia/user-authentication-settings) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Advanced Settings permission under Administration Controls.
- [About Zscaler Cookies](https://help.zscaler.com/zia/about-zscaler-cookies)

You can generate and download CSV-formatted event log reports that include provisioning and user and group management activities performed by System for Cross-domain Identity Management (SCIM) clients. The SCIM client's activities are recorded only if the SCIM-based provisioning is enabled for users on the Zscaler service.

To learn more, see:

- [Reference Guide > Event Logs](https://help.zscaler.com/zia/event-logs) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Audit Logs permission under Administration Controls.
- [About Event Logs](https://help.zscaler.com/zia/about-event-logs)
- [About SCIM](https://help.zscaler.com/zia/about-scim)

To make the configuration changes take effect, you must activate the changes. Activation API resources allow you to activate your configuration changes by pushing them to the Zscaler Central Authority (CA). You can also update the End User Subscription Agreement (EUSA) status and retrieve the EUSA acceptance status using these API resources.

To learn more, see:

- [Reference Guide > Activation](https://help.zscaler.com/zia/activation)
- [Getting Started](https://help.zscaler.com/zia/getting-started-zia-api)
- [Saving and Activating Changes in the ZIA Admin Portal](https://help.zscaler.com/zia/saving-and-activating-changes-admin-portal)
- [End User Subscription Agreement](https://www.zscaler.com/legal/end-user-subscription-agreement)

Authentication API resources allow you to authenticate and create an API session, check for an existing API session, and delete an API session.

To learn more, see:

- [Reference Guide > API Authentication](https://help.zscaler.com/zia/api-authentication)
- [Getting Started](https://help.zscaler.com/zia/getting-started-zia-api)

You can export the Shadow IT Report for the [cloud applications](https://help.zscaler.com/zia/about-cloud-applications) that Zscaler recognizes based on their usage in your organization. These reports include various security parameters of the cloud applications, information about users who have interacted with the applications, the list of locations from where the applications are accessed, and application usage details, as applicable.

To learn more, see:

- [Reference Guide > Shadow IT Report](https://help.zscaler.com/zia/shadow-it-report-api) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with the Web Data permission under Reporting Data.
- [About Shadow IT Report](https://help.zscaler.com/zia/about-shadow-it-report)
- [About Application Information](https://help.zscaler.com/zia/about-application-information)

SSL Inspection Policy API resources allow you to create, update, retrieve, and delete SSL Inspection policy rules and their criteria.

To learn more, see:

- [Reference Guide > SSL Inspection Policy](https://help.zscaler.com/zia/ssl-inspection-policy) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full SSL/TLS Inspection policy permission under Policy & Components > Decryption.
- [Configuring SSL Inspection Policy](https://help.zscaler.com/zia/configuring-ssl-inspection-policy)
- [About SSL Inspection Policy](https://help.zscaler.com/zia/about-ssl-inspection-policy)

Forwarding Control Policy API resources allow you to create, modify, retrieve, and delete forwarding rules. Additionally, these resources allow you to create, modify, retrieve, and delete Zscaler Private Access (ZPA) gateways that are used in forwarding rules for ZPA. You can also retrieve information about all proxy gateways using the Forwarding Control Policy API resources.

To learn more, see:

- [Reference Guide > Forwarding Control Policy](https://help.zscaler.com/zia/forwarding-control-policy) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Forwarding Control permission and the necessary permissions for traffic forwarding components under Traffic Forwarding.
- [About Forwarding Control](https://help.zscaler.com/zia/about-forwarding-policies)
- [Configuring Forwarding Policy](https://help.zscaler.com/zia/configuring-forwarding-policy)
- [About Zscaler Private Access (ZPA) Gateway](https://help.zscaler.com/zia/about-zpa-gateway)
- [Configuring ZPA Gateway](https://help.zscaler.com/zia/configuring-zpa-gateway)
- [About Gateways for Proxies](https://help.zscaler.com/zia/about-gateways-proxies)
- [Configuring Gateways for Proxies](https://help.zscaler.com/zia/configuring-gateways-proxies)

Workload Groups API resources allow you to add, update, delete, and retrieve workload groups configured in the ZIA Admin Portal. The workload groups can be configured as criteria in security policies such as Data Loss Prevention, URL Filtering, SSL Inspection, and Firewall Filtering rules.

To learn more, see:

- [Reference Guide > Workload Groups](https://help.zscaler.com/zia/workload-groups) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with the associated policy permissions.
- [About Workload Groups](https://help.zscaler.com/zia/about-workload-groups)
- [Configuring Workload Groups](https://help.zscaler.com/zia/configuring-workload-groups)

The IoT report API allows you to retrieve a list of devices (unmanaged user devices, servers, and IoT devices) that are identified by the Zscaler AI/ML engine from unauthenticated web traffic. You can also obtain the key contexts about the discovered devices, such as locations, ML auto-labels, classifications, etc. To learn more, see [Reference Guide > IoT Report](https://help.zscaler.com/zia/iot-report).

Access to these resources requires an [admin role](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) with the IoT Discovery permission under Reporting Data.

PAC Files API resources allow you to add and manage proxy auto-configuration (PAC) files in the ZIA Admin Portal. PAC files are one of the [traffic forwarding methods](https://help.zscaler.com/zia/choosing-traffic-forwarding-methods) supported by Zscaler and they allow you to forward your users' web traffic to the Zscaler service. All major browsers support PAC files and browsers simply require the address of the PAC file (i.e., PAC file URL) so they can fetch the file from the specified address, execute the file contents, and forward the web traffic to Zscaler's proxy server specified in the file. PAC files can be hosted on a workstation, an internal web server, or a server outside the corporate network. The Zscaler service hosts a default PAC file that uses geolocation technology to forward traffic to the nearest ZIA Public Service Edge. You can also upload custom PAC files to the Zscaler service.

Using these API resources, you can retrieve the list of hosted PAC files, add custom PAC files, validate the PAC file content and check for errors, branch an existing PAC file to create a new version, retrieve all or specific versions of a PAC file, and delete a PAC file.

To learn more, see:

- [Reference Guide > PAC Files](https://help.zscaler.com/zia/pac-files) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Hosted PAC Files permission under Traffic Forwarding.
- [About Hosted PAC Files](https://help.zscaler.com/zia/about-hosted-pac-files)
- [Using Custom PAC Files to Forward Traffic to ZIA](https://help.zscaler.com/zia/using-custom-pac-file-forward-traffic-zia)
- [Writing a PAC File](https://help.zscaler.com/zia/writing-pac-file)

Authentication Settings API resources allow you to retrieve or update your organization's default authentication settings information.

To learn more, see:

- [Reference Guide > Authentication Settings](https://help.zscaler.com/zia/authentication-settings) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Authentication Settings permission under Administration Controls.
- [About Authentication Default Settings](https://help.zscaler.com/zia/about-authentication-default-settings)

Cloud Applications API resources allow you to retrieve a list of cloud applications associated with Advanced Settings, Bandwidth Classes, DLP rules, Cloud App Control rules, File Type Control rules, and SSL Inspection rules. You can also create, update, delete, and retrieve cloud application risk profiles using the Cloud Applications API resources.

To learn more, see:

- [Reference Guide > Cloud Applications](https://help.zscaler.com/zia/cloud-applications) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with the associated policy permissions.
- [About Cloud Applications](https://help.zscaler.com/zia/about-cloud-applications)
- [About Cloud Application Risk Profile](https://help.zscaler.com/zia/about-cloud-application-risk-profile)

File Type Control Policy API resources allow you to create, update, retrieve, and delete File Type Control policy rules and their criteria. In addition, you can create, update, and delete custom file types, retrieve information about custom file types and the count of custom file types, and retrieve information about all file types that can be used as rule conditions in File Type Control and DLP policies.

To learn more, see:

- [Reference Guide > File Type Control Policy](https://help.zscaler.com/zia/file-type-control-policy) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full File Type Control permission under Policy & Components > Access Control.
- [Configuring the File Type Control Policy](https://help.zscaler.com/zia/configuring-file-type-control-policy)
- [About File Type Control](https://help.zscaler.com/zia/about-file-type-control)
- [Configuring Custom File Types](https://help.zscaler.com/zia/configuring-custom-file-types)

Organization Details API resources allow you to retrieve your organization's information, including headquarter location, geolocation, address, and contact details. It also allows you to retrieve your subscriptions to the Zscaler service.

To learn more, see:

- [Reference Guide > Organization Details](https://help.zscaler.com/zia/organization-details)
- [About the Company Profile](https://help.zscaler.com/unified/configuring-company-profile)
- [Viewing Subscriptions](https://help.zscaler.com/unified/viewing-subscriptions)

DNS Control Policy API resources allow you to create, read, update, and delete DNS filtering rules and their criteria.

To learn more, see:

- [Reference Guide > DNS Control Policy](https://help.zscaler.com/zia/dns-control-policy) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full DNS Control permission under Policy & Components > Access Control.
- [Configuring the DNS Control Policy](https://help.zscaler.com/zia/configuring-dns-control-policy)

IPS Control Policy API resources allow you to create, update, and delete custom IPS signature rules, and retrieve a list of custom IPS signature rules configured for an organization. These API resources also allow you to read, update, and delete DNS filtering rules and their criteria.

To learn more, see:

- [Reference Guide > IPS Control Policy](https://help.zscaler.com/zia/ips-control-policy) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full IPS Control permission under Policy & Components > Security.
- [Configuring the IPS Control Policy](https://help.zscaler.com/zia/configuring-ips-control-policy)

These API resources allow you to update the Malware Protection policy and retrieve information about the policy configurations.

To learn more, see:

- [Reference Guide > Malware Protection Policy](https://help.zscaler.com/zia/malware-protection-policy) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Malware Protection permission under Policy & Components > Security.
- [Configuring the Malware Protection Policy](https://help.zscaler.com/zia/configuring-malware-protection-policy)

These API resources allow you to update the Advanced Threat Protection policy and retrieve information about the policy configurations.

To learn more, see:

- [Reference Guide > Advanced Threat Protection Policy](https://help.zscaler.com/zia/advanced-threat-protection-policy) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Advanced Threat Protection permission under Policy & Components > Security.
- [Configuring the Advanced Threat Protection Policy](https://help.zscaler.com/zia/configuring-advanced-threat-protection-policy)

These API resources allow you to update the advanced settings available for URL Filtering and Cloud App Control policies and retrieve information about the advanced settings.

To learn more, see:

- [Reference Guide > URL & Cloud App Control Policy Settings](https://help.zscaler.com/zia/url-cloud-app-control-policy-settings) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with either full URL & Cloud App Control permission under Policy & Components > Access Control or full Advanced Settings permission under Administration Controls.
- [Configuring Advanced Policy Settings](https://help.zscaler.com/zia/configuring-advanced-policy-settings)

These API resources allow you to update the advanced cloud configuration settings in the ZIA Admin Portal and retrieve information about the settings.

To learn more, see:

- [Reference Guide > Advanced Settings](https://help.zscaler.com/zia/advanced-settings) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Advanced Settings permission under Administration Controls.
- [Configuring Advanced Settings](https://help.zscaler.com/zia/configuring-advanced-settings)

Cloud Nanolog Streaming Service (NSS) API resources allow you to add, update, validate, and delete cloud NSS feeds, NSS Collector servers, retrieve information about the feeds, collector servers, test connectivity, and get feed output format. Additionally, you can create, update, and delete NSS servers, retrieve a list of registered NSS servers, and download the NSS virtual appliance information based on the specified NSS server ID using these API resources.

To learn more, see:

- [Reference Guide > Cloud Nanolog Streaming Service (NSS)](https://help.zscaler.com/zia/cloud-nanolog-streaming-service-nss) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Nanolog Streaming Service permission under Cloud Configuration & Integration > Cloud Configuration.
- [Adding Cloud NSS Feeds](https://help.zscaler.com/zia/adding-cloud-nss-feeds)
- [About NSS Servers](https://help.zscaler.com/zia/about-nss-servers)
- [About NSS Collector Servers](https://help.zscaler.com/zia/about-nss-collector-servers)

These API resources allow you to update Remote Assistance preferences and retrieve information about the preferences.

To learn more, see:

- [Reference Guide > Remote Assistance Support](https://help.zscaler.com/zia/remote-assistance-support) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Remote Assistance Management permission under Administration Controls.
- [Enabling Remote Assistance](https://help.zscaler.com/zia/enabling-remote-assistance)

End User Notification (EUN) API resources allow you to retrieve information about browser-based notifications, Zscaler Client Connector-based EUNs, and user confirmation notifications, including configuration details and EUN enablement statuses for different policy types. In addition, you can update browser-based EUNs using the API.

To learn more, see:

- [Reference Guide > End User Notifications](https://help.zscaler.com/zia/end-user-notifications) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with the respective policy permission for which the EUN is configured.
- [Understanding Browser-Based End User Notifications](https://help.zscaler.com/zia/understanding-browser-based-end-user-notifications)
- [About Zscaler Client Connector-Based End User Notifications](https://help.zscaler.com/zia/about-zscaler-client-connector-based-end-user-notifications)

Policy Export API resources allow you to export the rules configured for various policy types to JSON files. To learn more, see [Reference Guide > Policy Export](https://help.zscaler.com/zia/policy-export).

Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with permission for the policies that need to be exported. Only policies to which the user or the API client has access are exported and other policies are excluded from the response.

These API resources allow you to create, update, and retrieve alert subscriptions.

To learn more, see:

- [Reference Guide > Alerts](https://help.zscaler.com/zia/alerts) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission under Administration > Alerts.
- [About Alert Subscriptions](https://help.zscaler.com/zia/about-alert-subscriptions)

Bandwidth Control & Classes API resources allow you to create, update, delete, and retrieve Bandwidth Control policy rules and their criteria. These API resources also allow you to create, update, delete, and retrieve bandwidth classes. Bandwidth classes identify the URL categories and cloud applications to which the service allocates bandwidth. You must configure the bandwidth classes before you can reference them in the Bandwidth Control policy rules.

To learn more, see:

- [Reference Guide > Bandwidth Control & Classes](https://help.zscaler.com/zia/bandwidth-control-classes) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission under Policy > Bandwidth Control.
- [About Bandwidth Classes](https://help.zscaler.com/zia/about-bandwidth-classes)
- [About Bandwidth Control](https://help.zscaler.com/zia/about-bandwidth-control)

Mobile Malware Control Policy API resources allow you to update and retrieve Mobile Malware Protection policy rules and their criteria.

To learn more, see:

- [Reference Guide > Mobile Malware Protection Policy](https://help.zscaler.com/zia/mobile-malware-protection-policy) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Mobile Malware Protection permission under Policy > Mobile.
- [Understanding Mobile Malware Protection](https://help.zscaler.com/zia/understanding-mobile-malware-protection)

NAT Control Policy API resources allow you to create, update, delete, and retrieve DNAT Control policy rules and their criteria.

To learn more, see:

- [Reference Guide > NAT Control Policy](https://help.zscaler.com/zia/nat-control-policy) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full NAT Control permission under Policy > Firewall Control.
- [About NAT Control](https://help.zscaler.com/zia/about-nat-control)

Time Intervals API resources allow you to create, update, and delete time intervals and retrieve a list of all configured time intervals.

To learn more, see:

- [Reference Guide > Time Intervals](https://help.zscaler.com/zia/time-intervals) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with the respective policy permission for which the Time Interval is configured.
- [About Time Intervals](https://help.zscaler.com/zia/about-time-intervals)

FTP Control Policy API resources allow you to update the FTP Control settings and retrieve the FTP Control status and the list of URL categories for which FTP is allowed.

To learn more, see:

- [Reference Guide > FTP Control Policy](https://help.zscaler.com/zia/ftp-control-policy) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full FTP Control permission under Policy > Access Control.
- [Understanding FTP Control](https://help.zscaler.com/zia/understanding-ftp-control)

System Audit Report API resources allow you to retrieve various configuration audit reports, such as System Audit Report, PAC File Audit Report, and IP Visibility Audit Report.

To learn more, see:

- [Reference Guide > System Audit Report](https://help.zscaler.com/zia/system-audit-report) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission under Analytics > System Audit Report.
- [About the System Audit Report](https://help.zscaler.com/zia/about-system-audit-report)

ZIA Virtual Service Edge API resources allow you to create, update, and delete Virtual Service Edge clusters and retrieve a list of Virtual Service Edge clusters.

To learn more, see:

- [Reference Guide > Service Edges](https://help.zscaler.com/zia/service-edges) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with respective permission under Administration > Cloud Configuration.
- [About Virtual Service Edge Clusters](https://help.zscaler.com/zia/about-virtual-service-edge-clusters)

These API resources allow you to update the Browser Control settings and retrieve the Browser Control status and list of configured browsers. Additionally, you can update the Smart Browser Isolation policy settings and retrieve a list of supported browsers and their versions using these API resources.

To learn more, see:

- [Reference Guide > Secure Browsing](https://help.zscaler.com/zia/browser-control-policy) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission under Policy > Secure Browsing.
- [Configuring the Browser Control Policy](https://help.zscaler.com/zia/configuring-browser-control-policy)
- [Configuring Smart Browser Isolation Policy](https://help.zscaler.com/zia/configuring-smart-browser-isolation-policy)

SaaS Security API resources allow you to create, update, and delete the SaaS Security Data at Rest Scanning Data Loss Prevention (DLP) and Malware Detection rules. You can also retrieve all the SaaS Security Data at Rest Scanning DLP and Malware Detection rules using the SaaS Security API resources.

To learn more, see:

- [Reference Guide > SaaS Security API](https://help.zscaler.com/zia/saas-security-api) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission under Policy > SaaS Security.
- [About Data at Rest Scanning DLP](https://help.zscaler.com/zia/about-data-rest-scanning-dlp)
- [About Data at Rest Scanning Malware Detection](https://help.zscaler.com/zia/about-data-rest-scanning-malware-detection)

Traffic Capture Policy API resources allow you to create, update, and delete Traffic Capture policy rules as well as retrieve information for all or specific rules. In addition, they allow you to retrieve the rule count, rule order information, and rule label associations.

To learn more, see:

- [Reference Guide > Traffic Capture Policy](https://help.zscaler.com/zia/traffic-capture-policy) Access to this resource requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full Traffic Capture permission under Traffic Forwarding > Traffic Forwarding Components > Traffic Capture.
- [About Traffic Capture Policy](https://help.zscaler.com/zia/about-traffic-capture-policy)
- [Configuring the Traffic Capture Policy](https://help.zscaler.com/zia/configuring-traffic-capture-policy)

Votiro CDR API resources allow you to update, retrieve, and delete Votiro CDR authentication credentials. You can also retrieve Votiro CDR policies configured for a tenant using these API resources.

To learn more, see:

- [Reference Guide > Votiro CDR](https://help.zscaler.com/legacy-apis/votiro-cdr) Access to this resource requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission.
- [Zscaler and Votiro Deployment Guide](https://help.zscaler.com/zscaler-technology-partners/zscaler-and-votiro-deployment-guide)
- [Understanding Votiro Integration for Zero Trust Browser](https://help.zscaler.com/zero-trust-browser/understanding-votiro-integration-zero-trust-browser)
- [Creating Isolation Profiles for ZIA](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-zia)

SMPC Instance API resources allow you to update the service location and the Secure Message Processing Center (SMPC) instance details based on a specific service location ID and retrieve the status of all SMPC instances grouped by a service location.

To learn more, see:

- [Reference Guide > SMPC Instance](https://help.zscaler.com/legacy-apis/smpc-instance) Access to this resource requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission.

Header Control API resources allow you to create, update, delete, and retrieve HTTP header profiles and HTTP header insertion profiles.

To learn more, see:

- [Reference Guide > HTTP Header Control](https://help.zscaler.com/legacy-apis/http-header-control) Access to this resource requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission.
- [About HTTP Header Profile](https://help.zscaler.com/zia/about-http-header-profile)
- [About HTTP Header Insertion Profile](https://help.zscaler.com/zia/about-http-header-insertion-profile)

Security & UEBA Alerts API resources allow you to create, update, delete, and retrieve alert definitions, security alert rules, and User and Entity Behavior Analytics (UEBA) alert rules available for an organization. You can also retrieve a list of all configured webhooks for an organization using the Security & UEBA Alerts API resources.

To learn more, see:

- [Reference Guide > Security & UEBA Alerts](https://help.zscaler.com/legacy-apis/security-ueba-alerts) Access to this resource requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission.
- [Configuring an Alert Rule](https://help.zscaler.com/zia/configuring-alert-rule)
- [About Security & UEBA Alerts](https://help.zscaler.com/zia/about-security-ueba-alerts)
- [About Webhooks](https://help.zscaler.com/zia/about-webhooks)

These API resources allow you to retrieve information about all the devices in your organization that is registered with Zscaler.

To learn more, see:

- [Reference Guide > Devices](https://help.zscaler.com/legacy-apis/devices) Access to this resource requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission.
- [About Devices](https://help.zscaler.com/zia/about-devices)

Adaptive Access profile API resources allow you to retrieve a list of all Adaptive Access profiles applied in the access policy criteria and retrieve detailed information about these profiles.

To learn more, see:

- [Reference Guide > Adaptive Access Profiles](https://help.zscaler.com/legacy-apis/adaptive-access-profiles) Access to this resource requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission.
- [About Adaptive Access Profiles](https://help.zscaler.com/unified/about-adaptive-access-profiles)
- [Understanding Adaptive Access Engine](https://help.zscaler.com/unified/understanding-adaptive-access-engine)

Partner Integrations API resources allow you to retrieve a list of partners and services integrated with the Zscaler service, a list of configured CrowdStrike endpoints or device IDs, and detailed endpoint or device data based on the specified IDs. You can also configure the integration of Microsoft Defender for Endpoint APIs with Zscaler and retrieve the MD5 hash of the file required to view the Sandbox Detail Report using these API resources.

To learn more, see:

- [Reference Guide > Partner Integrations](https://help.zscaler.com/legacy-apis/partner-integrations-0) Access to this resource requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission.
- [Understanding Partner Integrations](https://help.zscaler.com/zia/understanding-partner-integrations)
- [Viewing the CrowdStrike Endpoint Hits Report](https://help.zscaler.com/zia/viewing-crowdstrike-endpoint-hits-report)
- [Integrating with CrowdStrike](https://help.zscaler.com/zia/integrating-crowdstrike)
- [Integrating with Microsoft Defender for Endpoint](https://help.zscaler.com/zia/integrating-microsoft-defender-endpoint)
- [Viewing Sandbox Reports and Data](https://help.zscaler.com/zia/viewing-sandbox-reports-data)

These API resources allow you to create, update, delete, and retrieve information about root certificates for third-party proxy-chaining services or isolation profiles.

To learn more, see:

- [Reference Guide > Root Certificates](https://help.zscaler.com/legacy-apis/root-certificates) Access to this resource requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission.
- [About Root Certificates](https://help.zscaler.com/zia/about-root-certificates)

These API resources allow you to retrieve the progress summary of the VPN connection refresh process and start a new asynchronous process to refresh the VPN connection status, retrieve the tunnel configuration status, start the tunnel configuration process, remove the tunnel configuration, and retrieve the status of the tunnel configuration removal process for a specified Azure hub. You can also retrieve the Azure hub sync process details and start a process to sync the hubs using these API resources.

To learn more, see:

- [Reference Guide > Azure Integration](https://help.zscaler.com/legacy-apis/azure-integration) Access to this resource requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission.
- [Integrating with Microsoft Azure Virtual WAN](https://help.zscaler.com/zia/integrating-microsoft-azure-virtual-wan)

These API resources allow you to create, update, and delete Outbound Email DLP policy rule configurations and retrieve information about the policy rules.

To learn more, see:

- [Reference Guide > Outbound Email Policy](https://help.zscaler.com/legacy-apis/outbound-email-dlp-policy) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission for Data Loss Prevention under Policy & Components > Data Protection > Policy Control.
- [What is Zscaler Outbound Email DLP?](https://help.zscaler.com/zia/what-zscaler-outbound-email-dlp)
- [Configuring Outbound Email Policy Rules](https://help.zscaler.com/zia/configuring-outbound-email-policy-rules)

These resources allow you to create, update, and delete Endpoint DLP policy rules and exception rules and retrieve information about these policy rules. In addition, you can create and manage Endpoint DLP resources and resource tag groups for Endpoint DLP channels, such as Printing, Network Share, and Removable Storage channels. You can also create endpoint applications and application tag groups to use for the Application File Access and Clipboard channels of Endpoint DLP and other supported policies (e.g., Firewall Filtering, DNS Control, and SSL/TLS Inspection).

To learn more, see:

- [Reference Guide > Endpoint Data Loss Prevention (DLP)](https://help.zscaler.com/legacy-apis/outbound-email-dlp-policy) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission for Endpoint DLP under Policy & Components > Data Protection > Policy Control.
- [About Endpoint Data Loss Prevention](https://help.zscaler.com/zia/about-endpoint-dlp)
- [Configuring Endpoint DLP Policy Rules](https://help.zscaler.com/zia/configuring-endpoint-dlp-policy-rules)
- [About DLP & Endpoint Resources](https://help.zscaler.com/zia/about-dlp-endpoint-resources)
- [Adding DLP and Endpoint Resources](https://help.zscaler.com/zia/about-dlp-endpoint-resources)

These resources allow you to create, update, and retrieve the Traffic Capture settings for an organization, and validate connectivity to a cloud storage provider before creating or updating your organization's Traffic Capture settings.

To learn more, see:

- [Reference Guide > Traffic Capture Settings](https://help.zscaler.com/legacy-apis/traffic-capture-settings) Access to these resources requires an [admin](https://help.zscaler.com/zia/adding-admin-roles#administrators-access) or [API role](https://help.zscaler.com/zia/adding-api-roles#administrators-access) with full permission for Traffic Capture under Internet Access > Traffic Capture > Settings.
- [About Traffic Capture Essentials](https://help.zscaler.com/zia/about-traffic-capture-essentials)
- [Configuring Traffic Capture Essentials](https://help.zscaler.com/zia/configuring-traffic-capture-essentials)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/understanding-zpa-api","lastmod":"2026-12-07T11:44Z","nid":"1484766"} -->
## Understanding the ZPA API

- Source: https://help.zscaler.com/legacy-apis/understanding-zpa-api
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZPA API > Understanding the ZPA API
- Last modified: 2026-12-07T11:44Z
- Summary: Introductory information about the Zscaler Private Access (ZPA) API, which gives programmatic access to various ZPA features.

The Zscaler Private Access (ZPA) API gives you programmatic access to manage the following ZPA features:

- Admin Single Sign-On (SSO)
- AI-Powered Recommendations
- Alternative Cloud Domains
- API Keys
- Application Segments
- Segment Groups
- AppProtection Controls
- AppProtection Profiles
- App Connectors
- App Connector Groups
- Business-to-Business (B2B) Federation
- Certificates
- Cloud Connector Groups
- Customers
- Customer Domains
- Emergency Access
- Enrollment Certificates
- External IAM Identity Provider (IdP) Mapping
- Feature Configurations
- IdP Configurations
- Isolation Profiles
- Access Policies
- Client Forwarding Policies
- Timeout Policies
- AppProtection Policies
- Isolation Policies
- Privileged Policies
- Redirection Policies
- Policy Groups
- Policy Group Rules
- Policy Group Sets
- Log Streaming Service (LSS) Configurations
- Machine Groups
- Microtenants
- Posture Profiles
- Private Service Edges
- Private Service Edge Groups
- Private Cloud Controllers
- Private Cloud Controller Groups
- Privileged Approvals
- Privileged Consoles
- Privileged Credentials
- Privileged Portals
- Privileged Session Recordings
- Provisioning Keys
- Remote Assistance
- SAML Attributes
- SCIM Attributes
- SCIM Groups
- Servers
- Server Groups
- Tag Management
- Trusted Networks
- User Portals
- User Portal Links
- Version Profiles
- VPN (for Legacy Apps)
- VPN Diagnostic Sessions
- Network Connectors
- VPN Service Edges
- Border Gateway Protocol (BGP) Configurations
- VPN Access Policy Rules
- IP Address Objects
- Network Segments
- Zscaler Virtual IP Address Ranges

Zscaler can make periodic updates to the query and response parameters used by the ZPA API.

Prior to using the API, Zscaler recommends reviewing [Getting Started](https://help.zscaler.com/zpa/getting-started-zpa-api) for information regarding prerequisites, authentication, and making API calls.

For detailed information on all available API calls, endpoints, and parameters, see the [ZPA API Reference](https://help.zscaler.com/zpa/application-controller). For information on rate limits, see [Understanding Rate Limiting](https://help.zscaler.com/zpa/understanding-rate-limiting). To learn more about HTTP status codes, see [API Response Codes and Error Messages](https://help.zscaler.com/zpa/api-response-codes-and-error-messages). If you encounter any issues with the ZPA API, contact Zscaler Support.

Admin SSO API resources allow you to read and update admin SSO login configurations. To learn more, see:

- [Reference Guide > Admin Single Sign-On Management](https://help.zscaler.com/zpa/admin-single-sign-management)
- [Managing Admin Single Sign-On Login Configurations Using API](https://help.zscaler.com/zpa/managing-admin-single-sign-login-configurations-using-api)

AI-powered recommendation API resources allow you to create, read, update, and delete AI-powered recommendations. To learn more, see:

- [Reference Guide > AI-Powered Recommendation Management](https://help.zscaler.com/legacy-apis/ai-powered-recommendation-management)
- [Managing AI-Powered Recommendations Using API](https://help.zscaler.com/legacy-apis/managing-ai-powered-recommendations-using-api)
- [About AI-Powered Recommendations for Application Segments](https://help.zscaler.com/zpa/about-ai-powered-recommendations-application-segments)

Customer domain API resources allow you to read alternative cloud domains. To learn more, see:

- [Reference Guide > Zscaler Clouds](https://help.zscaler.com/zpa/zscaler-clouds)
- [Obtaining Alternative Cloud Domain Details Using API](https://help.zscaler.com/zpa/obtaining-alternative-cloud-domain-details-using-api)

API key resources allow you to create, read, update, and delete API keys. To learn more, see:

- [Reference Guide > API Key Management](https://help.zscaler.com/zpa/api-key-management-zpa-api-reference)
- [Configuring API Keys Using API](https://help.zscaler.com/zpa/configuring-api-keys-using-api)
- [About API Key Management](https://help.zscaler.com/zpa/about-api-key-management)

Application segment API resources allow you to create, read, update, and delete application segments. To learn more, see:

- [Reference Guide > Application Segment Management](https://help.zscaler.com/zpa/application-segment-management)
- [Configuring Application Segments Using API](https://help.zscaler.com/zpa/configuring-application-segments-using-api)
- [Configuring Browser Access Application Segments Using API](https://help.zscaler.com/zpa/configuring-browser-access-application-segments-using-api)
- [Managing Application Load Balancing and High Availability Using API](https://help.zscaler.com/zpa/managing-application-load-balancing-and-high-availability-using-api)
- [AppProtection Support](https://help.zscaler.com/zpa/configuring-application-segments-using-api#appprotectionSupport)
- [Microtenant Support](https://help.zscaler.com/zpa/configuring-application-segments-using-api#MicrotenantMoving)
- [About Applications](https://help.zscaler.com/zpa/about-applications)

Segment group API resources allow you to create, read, update, and delete segment groups. To learn more, see:

- [Reference Guide > Segment Group Management](https://help.zscaler.com/zpa/segment-group-management)
- [Configuring Segment Groups Using API](https://help.zscaler.com/zpa/configuring-segment-groups-using-api)
- [About Segment Groups](https://help.zscaler.com/zpa/about-segment-groups)

Server API resources allow you to create, read, update, and delete servers. To learn more, see:

- [Reference Guide > Server Management](https://help.zscaler.com/zpa/server-management)
- [Configuring Servers Using API](https://help.zscaler.com/zpa/configuring-servers-using-api)
- [About Servers](https://help.zscaler.com/zpa/about-servers)

Server group API resources allow you to create, read, update, and delete server groups. To learn more, see:

- [Reference Guide > Server Group Management](https://help.zscaler.com/zpa/server-group-management)
- [Configuring Server Groups Using API](https://help.zscaler.com/zpa/configuring-server-groups-using-api)
- [About Server Groups](https://help.zscaler.com/zpa/about-server-groups)

AppProtection control API resources allow you to create, read, update, and delete AppProtection controls. To learn more, see:

- [Reference Guide > AppProtection Control Management](https://help.zscaler.com/zpa/appprotection-control-management)
- [Configuring AppProtection Controls Using API](https://help.zscaler.com/zpa/configuring-appprotection-controls-using-api)
- [About AppProtection Controls](https://help.zscaler.com/zpa/about-appprotection-controls)

AppProtection profile API resources allow you to create, read, update, and delete AppProtection profiles. To learn more, see:

- [Reference Guide > AppProtection Profile Management](https://help.zscaler.com/zpa/appprotection-profile-management)
- [Configuring AppProtection Profiles Using API](https://help.zscaler.com/zpa/configuring-appprotection-profiles-using-api)
- [About AppProtection Profiles](https://help.zscaler.com/zpa/about-appprotection-profiles)

App Connector API resources allow you to read, update, and delete App Connectors. To learn more, see:

- [Reference Guide > App Connector Management](https://help.zscaler.com/zpa/app-connector-management-api)
- [Managing App Connectors Using API](https://help.zscaler.com/zpa/managing-app-connectors-using-api)
- [Configuring Auto Delete for Disconnected App Connectors](https://help.zscaler.com/zpa/configuring-auto-delete-disconnected-app-connectors-using-api)
- [About App Connectors](https://help.zscaler.com/zpa/about-connectors)

App Connector group API resources allow you to create, read, update, and delete App Connector groups. To learn more, see:

- [Reference Guide > App Connector Group Management](https://help.zscaler.com/zpa/app-connector-group-management)
- [Configuring App Connector Groups Using API](https://help.zscaler.com/zpa/configuring-app-connector-groups-using-api)
- [About App Connector Groups](https://help.zscaler.com/zpa/about-connector-groups)

B2B Federation API resources allow you to create, read, update, and delete partner federations. To learn more, see:

- [Reference Guide > Federate Applications](https://help.zscaler.com/legacy-apis/federate-applications)
- [Reference Guide > Partner Federation Provisioning](https://help.zscaler.com/legacy-apis/partner-federation-provisioning)
- [Reference Guide > Policies for B2B Federation](https://help.zscaler.com/legacy-apis/policies-b2b-federation)
- [Federating Partners Using API](https://help.zscaler.com/legacy-apis/federating-partners-using-api)
- [Federating Applications Using API](https://help.zscaler.com/legacy-apis/federating-applications-using-api)
- [Obtaining Access Policy Details for Federated Applications Using API](https://help.zscaler.com/legacy-apis/obtaining-access-policy-details-federated-applications-using-api)
- [Understanding Business-to-Business (B2B) Federation](https://help.zscaler.com/zpa/understanding-business-business-b2b-federation)
- [Configuring Business-to-Business Federation](https://help.zscaler.com/zpa/configuring-business-business-federation)

Certificate API resources allow you to create, read, update, and delete certificates. To learn more, see:

- [Reference Guide > Certificate Management](https://help.zscaler.com/zpa/certificate-management-api)
- [Configuring Certificates Using API](https://help.zscaler.com/zpa/configuring-certificates-using-api)
- [About Certificates](https://help.zscaler.com/zpa/about-certificates)

Cloud Connector group API resources allow you to read Cloud Connector groups. To learn more, see:

- [Reference Guide > Cloud Connector Groups](https://help.zscaler.com/zpa/cloud-connector-groups)
- [Obtaining Cloud Connector Group Details Using API](https://help.zscaler.com/zpa/obtaining-cloud-connector-group-details-using-api)
- [About Cloud Connector Groups](https://help.zscaler.com/zpa/about-cloud-connector-groups)

Customer API resources allow you to read authentication domains for a customer. To learn more, see:

- [Reference Guide > Customers](https://help.zscaler.com/zpa/customers)
- [Obtaining Customer Details Using API](https://help.zscaler.com/zpa/obtaining-customer-details-using-api)

Customer domain API resources allow you to create, update, and read customer domains. To learn more, see:

- [Reference Guide > Customer Domain Management](https://help.zscaler.com/zpa/customer-domain-management)
- [Managing Customer Domains Using API](https://help.zscaler.com/zpa/managing-customer-domains-using-api)

Emergency access API resources allow you to create, read, update, and delete emergency access users. To learn more, see:

- [Reference Guide > Emergency Access User Management](https://help.zscaler.com/zpa/emergency-access-user-management)
- [Configuring Emergency Access Users Using API](https://help.zscaler.com/zpa/configuring-emergency-access-users-using-api)
- [About Emergency Access Users](https://help.zscaler.com/zpa/about-emergency-access-users)

Enrollment certificate API resources allow you to read enrollment certificates. To learn more, see:

- [Reference Guide > Enrollment Certificates](https://help.zscaler.com/zpa/enrollment-certificates)
- [Configuring Enrollment Certificate Details Using API](https://help.zscaler.com/zpa/obtaining-enrollment-certificate-details-using-api)
- [About Enrollment (CA) Certificates](https://help.zscaler.com/zpa/about-enrollment-ca-certificates)

External IAM IdP mapping API resources allow you to read external IAM IdP mapping details. To learn more, see:

- [Reference Guide > External IAM IdP Mapping](https://help.zscaler.com/legacy-apis/external-iam-idp-mapping)
- [Obtaining External IAM IdP Mapping Details Using API](https://help.zscaler.com/legacy-apis/external-iam-idp-mapping)

Feature configuration API resources allow you to create, read, and update feature configurations. To learn more, see:

- [Reference Guide > Feature Configuration Management](https://help.zscaler.com/zpa/feature-configuration-management)
- [Managing Feature Configurations Using API](https://help.zscaler.com/zpa/managing-feature-configurations-using-api)

IdP configuration API resources allow you to read IdP configurations. To learn more, see:

- [Reference Guide > IdP Configurations](https://help.zscaler.com/zpa/idp-configurations)
- [Configuring IdP Configuration Details Using API](https://help.zscaler.com/zpa/obtaining-idp-configuration-details-using-api)
- [About IdP Configuration](https://help.zscaler.com/zpa/about-idp-configuration)

Isolation profile API resources allow you to read isolation profiles. To learn more, see:

- [Reference Guide > Isolation Profiles](https://help.zscaler.com/zpa/isolation-profiles)
- [Obtaining Isolation Profile Details Using API](https://help.zscaler.com/zpa/obtaining-isolation-profile-details-using-api)

Policy management API resources allow you to create, read, update, and delete access policies. To learn more, see:

- [Reference Guide > Policy Management](https://help.zscaler.com/zpa/policy-management)
- [Configuring Access Policies Using API](https://help.zscaler.com/zpa/configuring-access-policies-using-api)
- [About Access Policy](https://help.zscaler.com/zpa/about-access-policy)

Policy management API resources allow you to create, read, update, and delete client forwarding policies. To learn more, see:

- [Reference Guide > Policy Management](https://help.zscaler.com/zpa/policy-management)
- [Configuring Client Forwarding Policies Using API](https://help.zscaler.com/zpa/configuring-client-forwarding-policies-using-api)
- [About Client Forwarding Policy](https://help.zscaler.com/zpa/about-client-forwarding-policy)

Policy management API resources allow you to create, read, update, and delete timeout policies. To learn more, see:

- [Reference Guide > Policy Management](https://help.zscaler.com/zpa/policy-management)
- [Configuring Timeout Policies Using API](https://help.zscaler.com/zpa/configuring-timeout-policies-using-api)
- [About Timeout Policy](https://help.zscaler.com/zpa/about-timeout-policy)

Policy management API resources allow you to create, read, update, and delete AppProtection policies. To learn more, see:

- [Reference Guide > Policy Management](https://help.zscaler.com/zpa/policy-management)
- [Configuring AppProtection Policies Using API](https://help.zscaler.com/zpa/configuring-appprotection-policies-using-api)
- [About AppProtection Policy](https://help.zscaler.com/zpa/about-appprotection-policy)

Policy management API resources allow you to create, read, update, and delete isolation policies. To learn more, see:

- [Reference Guide > Policy Management](https://help.zscaler.com/zpa/policy-management)
- [Configuring Isolation Policies Using API](https://help.zscaler.com/zpa/configuring-isolation-policies-using-api)
- [About Isolation Policy](https://help.zscaler.com/zpa/about-isolation-policy)

Policy management API resources allow you to create, read, update, and delete privileged credential policies. To learn more, see:

- [Reference Guide > Policy Management](https://help.zscaler.com/zpa/policy-management)
- [Configuring Privileged Policies Using API](https://help.zscaler.com/zpa/configuring-privileged-policies-using-api)
- [About Privileged Credentials Policy](https://help.zscaler.com/zpa/about-privileged-credentials-policy)

Policy management API resources allow you to create, read, update, and delete redirection policies. To learn more, see:

- [Reference Guide > Policy Management](https://help.zscaler.com/zpa/policy-management)
- [Configuring Redirection Policies Using API](https://help.zscaler.com/zpa/configuring-redirection-policies-using-api)
- [About Redirection Policy](https://help.zscaler.com/zpa/about-redirection-policy)

Policy group API resources allow you to create, read, update, and delete policy groups. To learn more, see:

- [Reference Guide > Policy Group Management](https://help.zscaler.com/legacy-apis/policy-group-management)
- [Configuring Policy Groups Using API](https://help.zscaler.com/legacy-apis/configuring-policy-groups-using-api)
- [About Access Policies for Policy Groups](https://help.zscaler.com/zpa/about-access-policies-policy-groups)

Policy group rule API resources allow you to create, read, update, and delete policy group rules. To learn more, see:

- [Reference Guide > Policy Group Rule Management](https://help.zscaler.com/legacy-apis/policy-group-rule-management)
- [Configuring Policy Group Rules Using API](https://help.zscaler.com/legacy-apis/configuring-policy-group-rules-using-api)
- [About Access Policies for Policy Groups](https://help.zscaler.com/zpa/about-access-policies-policy-groups)

Policy group set API resources allow you to read policy group set details. To learn more, see:

- [Reference Guide > Policy Group Sets](https://help.zscaler.com/legacy-apis/policy-group-sets)
- [Obtaining Policy Group Set Details Using API](https://help.zscaler.com/legacy-apis/obtaining-policy-group-set-details-using-api)
- [About Access Policies for Policy Groups](https://help.zscaler.com/zpa/about-access-policies-policy-groups)

LSS configuration API resources allow you to create, read, update, and delete LSS configurations. To learn more, see:

- [Reference Guide > Log Streaming Service (LSS) Configuration](https://help.zscaler.com/zpa/log-streaming-service-lss-configuration)
- [Managing Log Streaming Service Configurations Using API](https://help.zscaler.com/zpa/managing-log-streaming-service-configurations-using-api)
- [About the Log Streaming Service](https://help.zscaler.com/zpa/about-log-streaming-service)

Machine group API resources allow you to read machine groups. To learn more, see:

- [Reference Guide > Machine Groups](https://help.zscaler.com/zpa/machine-groups)
- [Obtaining Machine Group Details Using API](https://help.zscaler.com/zpa/obtaining-machine-group-details-using-api)
- [About Machine Groups](https://help.zscaler.com/zpa/about-machine-groups)

Delegated tenant administration API resources allow you to create, read, update, and delete Microtenants. To learn more, see:

- [Reference Guide > Delegated Tenant Administration](https://help.zscaler.com/zpa/delegated-tenant-administration)
- [Configuring Microtenants Using API](https://help.zscaler.com/zpa/configuring-microtenants-using-api)
- [About Microtenants](https://help.zscaler.com/zpa/about-microtenants)

Posture profile API resources allow you to read posture profiles. To learn more, see:

- [Reference Guide > Posture Profiles](https://help.zscaler.com/zpa/posture-profiles)
- [Obtaining Posture Profile Details Using API](https://help.zscaler.com/zpa/obtaining-posture-profile-details-using-api)
- [Configuring Device Posture Profiles](https://help.zscaler.com/zscaler-client-connector/configuring-device-posture-profiles)

Privileged approval API resources allow you to create, read, update, and delete privileged approvals. To learn more, see:

- [Reference Guide > Privileged Approval Management](https://help.zscaler.com/zpa/privileged-approval-management)
- [Configuring Privileged Approvals Using API](https://help.zscaler.com/zpa/configuring-privileged-approvals-using-api)
- [About Privileged Approvals](https://help.zscaler.com/zpa/about-privileged-approvals)

Privileged console API resources allow you to create, read, update, and delete privileged consoles. To learn more, see:

- [Reference Guide > Privileged Console Management](https://help.zscaler.com/zpa/privileged-console-management)
- [Configuring Privileged Consoles Using API](https://help.zscaler.com/zpa/configuring-privileged-consoles-using-api)
- [About Privileged Consoles](https://help.zscaler.com/zpa/about-privileged-consoles)

Privileged credential API resources allow you to create, read, update, and delete privileged credentials. To learn more, see:

- [Reference Guide > Privileged Credential Management](https://help.zscaler.com/zpa/privileged-credential-management)
- [Configuring Privileged Credentials Using API](https://help.zscaler.com/zpa/configuring-privileged-credentials-using-api)
- [About Privileged Credentials](https://help.zscaler.com/zpa/about-privileged-credentials)

Privileged portal API resources allow you to create, read, update, and delete privileged portals. To learn more, see:

- [Reference Guide > Privileged Portal Management](https://help.zscaler.com/zpa/privileged-portal-management)
- [Configuring Privileged Portals Using API](https://help.zscaler.com/zpa/configuring-privileged-portals-using-api)
- [About Privileged Portals](https://help.zscaler.com/zpa/about-privileged-portals)

Privileged session recording API resources allow you to get privileged session recording resources. To learn more, see:

- [Reference Guide > Privileged Session Recordings](https://help.zscaler.com/legacy-apis/privileged-session-recordings)
- [Obtaining Privileged Session Recording Details Using API](https://help.zscaler.com/legacy-apis/obtaining-privileged-session-recording-details-using-api)
- [Accessing Privileged Sessions](https://help.zscaler.com/zpa/accessing-privileged-sessions)

Provisioning key API resources allow you to create, read, update, and delete provisioning keys. To learn more, see:

- [Reference Guide > Provisioning Key Management](https://help.zscaler.com/zpa/provisioning-key-management)
- [Configuring Provisioning Keys Using API](https://help.zscaler.com/zpa/configuring-provisioning-keys-using-api)
- [About App Connector Provisioning Keys](https://help.zscaler.com/zpa/about-connector-provisioning-keys)
- [About ZPA Private Service Edge Provisioning](https://help.zscaler.com/zpa/about-zpa-service-edge-provisioning-keys)

Remote assistance API resources allow you to read and update remote assistance configurations. To learn more, see:

- [Reference Guide > Remote Assistance Configurations](https://help.zscaler.com/legacy-apis/remote-assistance-configurations)
- [Managing Remote Assistance Configurations Using API](https://help.zscaler.com/legacy-apis/managing-remote-assistance-configurations-using-api)

SAML attribute API resources allow you to read SAML attributes. To learn more, see:

- [Reference Guide > SAML Attributes](https://help.zscaler.com/zpa/saml-attributes)
- [Configuring SAML Attribute Details Using API](https://help.zscaler.com/zpa/obtaining-saml-attribute-details-using-api)
- [About SAML Attributes](https://help.zscaler.com/zpa/about-saml-attributes)

SCIM attribute API resources allow you to read SCIM attributes. To learn more, see:

- [Reference Guide > SCIM Attributes](https://help.zscaler.com/zpa/scim-attributes)
- [Obtaining SCIM Attribute Details Using API](https://help.zscaler.com/zpa/obtaining-scim-attribute-details-using-api)
- [About SCIM](https://help.zscaler.com/zpa/about-scim)

SCIM group API resources allow you to read SCIM groups.

- [Reference Guide > SCIM Groups](https://help.zscaler.com/zpa/scim-groups)
- [Obtaining SCIM Group Details Using API](https://help.zscaler.com/zpa/obtaining-scim-group-details-using-api)
- [About SCIM Groups](https://help.zscaler.com/zpa/about-scim-groups)

ZPA Private Service Edge API resources allow you to read, update, and delete ZPA Private Service Edges. To learn more, see:

- [Reference Guide > Private Service Edge Management](https://help.zscaler.com/zpa/private-service-edge-management-api)
- [Managing Private Service Edges Using API](https://help.zscaler.com/zpa/managing-service-edges-using-api)
- [About ZPA Private Service Edges](https://help.zscaler.com/zpa/about-zpa-private-service-edges)

ZPA Private Service Edge group API resources allow you to create, read, update, and delete ZPA Private Service Edge groups. To learn more, see:

- [Reference Guide > Private Service Edge Group Management](https://help.zscaler.com/zpa/private-service-edge-group-management)
- [Configuring ZPA Private Service Edge Groups Using API](https://help.zscaler.com/zpa/configuring-service-edge-groups-using-api)
- [About ZPA Private Service Edge Groups](https://help.zscaler.com/zpa/about-zpa-private-service-edge-groups)

Private Cloud Controller API resources allow you to update, read, and delete Private Cloud Controllers. To learn more, see:

- [Reference Guide > Private Cloud Controller Management](https://help.zscaler.com/zpa/private-cloud-controller-management-zpa-api-reference)
- [Managing Private Cloud Controllers Using API](https://help.zscaler.com/zpa/managing-private-cloud-controllers-using-api)
- [About Private Cloud Controllers](https://help.zscaler.com/zpa/about-private-cloud-controllers)

Private Cloud Controller group API resources allow you to create, read, update, and delete Private Cloud Controller groups. To learn more, see:

- [Reference Guide > Private Cloud Controller Group Management](https://help.zscaler.com/zpa/private-cloud-controller-group-management)
- [Managing Private Cloud Controller Groups Using API](https://help.zscaler.com/zpa/managing-private-cloud-controller-groups-using-api)
- [About Private Cloud Controller Groups](https://help.zscaler.com/zpa/about-private-cloud-controller-groups)

Tag management API resources allow you to create, read, update, and delete tags and tag groups. To learn more, see:

- [Reference Guide > Tag Namespace Management](https://help.zscaler.com/legacy-apis/tag-namespace-management)
- [Reference Guide > Tag Key Management](https://help.zscaler.com/legacy-apis/tag-key-management)
- [Reference Guide > Tag Group Management](https://help.zscaler.com/legacy-apis/tag-group-management)
- [Reference Guide > Application Segment Management](https://help.zscaler.com/legacy-apis/application-segment-management)
- [Reference Guide > Policy Management](https://help.zscaler.com/legacy-apis/policy-management)
- [Configuring Tag Namespaces Using API](https://help.zscaler.com/legacy-apis/configuring-tag-namespaces-using-api)
- [Configuring Tag Key-Value Pairs Using API](https://help.zscaler.com/legacy-apis/configuring-tag-key-value-pairs-using-api)
- [Configuring Tag Groups Using API](https://help.zscaler.com/legacy-apis/configuring-tag-groups-using-api)
- [Configuring Tags for Application Segments Using API](https://help.zscaler.com/legacy-apis/configuring-tags-application-segments-using-api)
- [Configuring Tags and Tag Groups with Policy Rules Using API](https://help.zscaler.com/legacy-apis/configuring-tags-and-tag-groups-policy-rules-using-api)
- [About Tag Management for Application Segments](https://help.zscaler.com/zpa/about-tag-management-application-segments)

Trusted network API resources allow you to read trusted networks. To learn more, see:

- [Reference Guide > Trusted Networks](https://help.zscaler.com/zpa/trusted-networks)
- [Obtaining Trusted Network Details Using API](https://help.zscaler.com/zpa/obtaining-trusted-network-details-using-api)
- [Configuring Trusted Networks for Zscaler Client Connector](https://help.zscaler.com/zscaler-client-connector/configuring-trusted-networks-zscaler-client-connector)

User portal API resources allow you to create, read, update, and delete user portals. To learn more, see:

- [Reference Guide > User Portal Management](https://help.zscaler.com/zpa/user-portal-management)
- [Configuring User Portals Using API](https://help.zscaler.com/zpa/configuring-user-portals-using-api)
- [About User Portals](https://help.zscaler.com/zpa/about-user-portals)

User portal link API resources allow you to create, read, update, and delete user portals. To learn more, see:

- [Reference Guide > User Portal Link Management](https://help.zscaler.com/zpa/user-portal-link-management)
- [Configuring User Portal Links Using API](https://help.zscaler.com/zpa/configuring-user-portal-links-using-api)
- [About User Portal Links](https://help.zscaler.com/zpa/about-user-portal-links)

Version profile API resources allow you to read version profiles. To learn more, see:

- [Reference Guide > Version Profiles](https://help.zscaler.com/zpa/version-profiles)
- [Obtaining Version Profile Details Using API](https://help.zscaler.com/zpa/obtaining-trusted-network-details-using-api)
- [Configuring a Version Profile](https://help.zscaler.com/zpa/configuring-version-profile)

VPN (for Legacy Apps) API resources allow you to read VPN (for Legacy Apps) resources. To learn more, see:

- [Reference Guide > VPN (for Legacy Apps) API](https://help.zscaler.com/zpa/vpn-legacy-apps-api)
- [Obtaining VPN (for Legacy Apps) Resources Using API](https://help.zscaler.com/zpa/obtaining-vpn-legacy-apps-resources-using-api)
- [VPN (for legacy Apps)](https://help.zscaler.com/zpa/vpn-legacy-apps)

VPN diagnostic session API resources allow you to create, read, update, and delete VPN diagnostic sessions. To learn more, see:

- [Reference Guide > VPN Support Information Management](https://help.zscaler.com/legacy-apis/vpn-support-information-management)
- [Configuring VPN Diagnostic Sessions Using API](https://help.zscaler.com/legacy-apis/configuring-vpn-diagnostic-sessions-using-api)
- [Configuring VPN Diagnostic Sessions](https://help.zscaler.com/zpa/configuring-vpn-diagnostic-sessions)

BGP configuration API resources allow you to create, read, update, and delete BGP configurations. To learn more, see:

- [Reference Guide > Border Gateway Protocol (BGP) Configurations](https://help.zscaler.com/legacy-apis/border-gateway-protocol-bgp-configurations)
- [Configuring Border Gateway Protocol (BGP) Configurations Using API](https://help.zscaler.com/legacy-apis/configuring-border-gateway-protocol-configurations-using-api)
- [Configuring Border Gateway Protocols for VPN Service Edges](https://help.zscaler.com/zpa/configuring-border-gateway-protocol-vpn-service-edges)
- [Configuring Border Gateway Protocols for Network Connectors](https://help.zscaler.com/zpa/configuring-border-gateway-protocol-network-connectors)

Network Connector API resources allow you to read and update Network Connectors. To learn more, see:

- [Reference Guide > Network Connector Management](https://help.zscaler.com/legacy-apis/network-connector-management)
- [Managing Network Connectors Using API](https://help.zscaler.com/legacy-apis/managing-network-connectors-using-api)
- [About Network Connectors](https://help.zscaler.com/zpa/about-network-connectors)

VPN Service Edge API resources allow you to create, read, update, and delete VPN Service Edges. To learn more, see:

- [Reference Guide > VPN Service Edge Management](https://help.zscaler.com/legacy-apis/vpn-service-edge-management)
- [Configuring VPN Service Edges Using API](https://help.zscaler.com/legacy-apis/configuring-vpn-service-edges-using-api)
- [About VPN Service Edges](https://help.zscaler.com/zpa/about-vpn-service-edges)

VPN access policy rule API resources allow you to create, read, update, and delete VPN access policy rules. To learn more, see:

- [Reference Guide > VPN Access Policy Rule Management](https://help.zscaler.com/legacy-apis/vpn-access-policy-rule-management)
- [Configuring VPN Access Policy Rules Using API](https://help.zscaler.com/legacy-apis/configuring-vpn-access-policy-rules-using-api)
- [About VPN Access Policy](https://help.zscaler.com/zpa/about-vpn-access-policy)

IP address object API resources allow you to create, read, update, and delete IP address objects. To learn more, see:

- [Reference Guide > IP Address Object Management](https://help.zscaler.com/legacy-apis/ip-address-object-management)
- [Configuring IP Address Objects Using API](https://help.zscaler.com/legacy-apis/configuring-ip-address-objects-using-api)
- [About IP Address Objects](https://help.zscaler.com/zpa/about-ip-address-object)

Network segment API resources allow you to create, read, update, and delete Network segments:

- [Reference Guide > Network Segment Management](https://help.zscaler.com/legacy-apis/network-segment-management)
- [Configuring Network Segments Using API](https://help.zscaler.com/legacy-apis/configuring-network-segments-using-api)
- [About Network Segments](https://help.zscaler.com/zpa/about-network-segments)

Zscaler virtual IP address range API resources allow you to create, read, update, and delete Zscaler virtual IP address ranges. To learn more, see:

- [Reference Guide > Zscaler Virtual IP Address Range Management](https://help.zscaler.com/zpa/zscaler-virtual-ip-address-range-management)
- [Configuring Zscaler Virtual IP address Ranges Using API](https://help.zscaler.com/zpa/configuring-zscaler-virtual-ip-address-ranges-using-api)
- [About Client Connector IP Assignment](https://help.zscaler.com/zpa/about-client-connector-ip-assignment)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/understanding-zscaler-client-connector-api","lastmod":"2026-01-08T22:06Z","nid":"1395531"} -->
## Understanding the Zscaler Client Connector API

- Source: https://help.zscaler.com/legacy-apis/understanding-zscaler-client-connector-api
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > Zscaler Client Connector API > Understanding the Zscaler Client Connector API
- Last modified: 2026-01-08T22:06Z
- Summary: Introductory information about the Zscaler Client Connector API, which gives programmatic access to various Zscaler Client Connector features.

Availability of the Zscaler Client Connector API is limited. To enable the API for your organization, contact the Zscaler Account team.

The Zscaler Client Connector API gives you programmatic access to manage the following Zscaler Client Connector features:

- Login
- Devices
- Application Profiles

Prior to using the API, Zscaler recommends reviewing [Getting Started](https://help.zscaler.com/zscaler-client-connector/getting-started-client-connector-api) for information regarding prerequisites, authentication, and making API calls. For detailed information on all available API calls, endpoints, and parameters, see [Reference Guide](https://help.zscaler.com/zscaler-client-connector/zscaler-client-connector-api/api-developer-reference-guide/reference-guide).

To learn more about rate limits and HTTP status codes, see [Understanding Rate Limiting](https://help.zscaler.com/zscaler-client-connector/understanding-rate-limiting) and [About Error Codes](https://help.zscaler.com/zscaler-client-connector/about-error-codes). If you encounter any issues with the Zscaler Client Connector API, contact Zscaler Support.

Login API resources allow you to authenticate with the API using the API Key and the Secret Key. To learn more, see [About API Key Management](https://help.zscaler.com/zscaler-client-connector/about-api-key-management).

Devices API resources allow you to retrieve a list of devices, their basic details, OTP single-use passwords and app profile passwords for a device, etc. To learn more, see [About Enrolled Devices](https://help.zscaler.com/zscaler-client-connector/about-enrolled-devices).

Application profile API resources allow you to configure application and forwarding profiles. To learn more, see [About Zscaler Client Connector App Profiles](https://help.zscaler.com/zscaler-client-connector/about-zscaler-client-connector-app-profiles).
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/understanding-zscaler-cloud-branch-connector-api","lastmod":"2026-11-08T06:06Z","nid":"1447251"} -->
## Understanding the Zscaler Cloud & Branch Connector API

- Source: https://help.zscaler.com/legacy-apis/understanding-zscaler-cloud-branch-connector-api
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > Zscaler Cloud & Branch Connector API > Understanding the Zscaler Cloud & Branch Connector API
- Last modified: 2026-11-08T06:06Z
- Summary: Information about the Zscaler Cloud & Branch Connector API

The Zscaler Cloud & Branch Connector API gives you programmatic access to the following Zscaler Cloud & Branch Connector features:

- Authentication
- Activation
- Admin & Role Management
- Cloud & Branch Connector Groups
- DNS Control Forwarding Rule
- DNS Gateway
- Forwarding Gateways
- Location Management
- Log and Control Forwarding
- Partner Integrations
- Policy Management
- Policy Resources
- Provisioning
- Workload Groups
- Zero Trust Gateway

Prior to using the API, Zscaler recommends that you review [Getting Started](https://help.zscaler.com/cloud-branch-connector/getting-started-api) for information regarding prerequisites, authentication, and making API calls.

For information on rate limits, see [Understanding Rate Limits](https://help.zscaler.com/cloud-branch-connector/understanding-rate-limits). To learn more about HTTP status codes, see [API Response Codes and Error Messages](https://help.zscaler.com/cloud-branch-connector/api-response-codes-and-error-messages). If you encounter any issues with the Zscaler Cloud & Branch Connector API, contact Zscaler Support.

Authentication API resources allow you to authenticate and create an API session, check for an existing API session, and delete an API session. To learn more, see:

- [Reference Guide > Authentication](https://help.zscaler.com/cloud-branch-connector/authentication)
- [Getting Started](https://help.zscaler.com/cloud-branch-connector/getting-started-api)

Activation API resources allow you to activate your configuration changes by pushing them to the Central Authority (CA). In order for any configuration changes to take effect, the Zscaler service requires you to activate the changes. To learn more, see:

- [Reference Guide > Activation](https://help.zscaler.com/cloud-branch-connector/activation)
- [Getting Started](https://help.zscaler.com/cloud-branch-connector/getting-started-api)

Admin & Role Management API resources allow you to retrieve admin user and role information to configure the level of access admins have in the Zscaler Cloud & Branch Connector Portal and API. These resources also allow you to add, update, or delete admins within your organization. To learn more, see:

- [Reference Guide > Admin and Role Management](https://help.zscaler.com/cloud-branch-connector/admin-and-role-management)
- [Admin and Role Management](https://help.zscaler.com/cloud-branch-connector/administration/administrator-role-management)
- [Getting Started](https://help.zscaler.com/cloud-branch-connector/getting-started-api)

Cloud & Branch Connector group API resources allow you to apply policies to a group of deployed Cloud & Branch Connectors. They also make it easy to upgrade Cloud & Branch Connectors belonging to the same group to maintain redundancy while upgrades are being executed. To learn more, see:

- [Reference Guide > Cloud & Branch Connector Groups](https://help.zscaler.com/cloud-branch-connector/cloud-branch-connector-groups)
- [Cloud & Branch Connector Group Management](https://help.zscaler.com/cloud-branch-connector/administration/cloud-branch-connector-group-management)
- [Getting Started](https://help.zscaler.com/cloud-branch-connector/getting-started-api)

Location Management API resources allow you to retrieve location and location template information. These resources also allow you to create, update, and delete location templates. To learn more, see:

- [Reference Guide > Location Management](https://help.zscaler.com/cloud-branch-connector/location-management)
- [Location Management](https://help.zscaler.com/cloud-branch-connector/administration/location-management)

Partner Integrations API resources allow you to retrieve Amazon Web Services (AWS) accounts, AWS account group information, Microsoft Azure accounts, and supported regions. These resources also allow you to create, update, and delete AWS accounts, AWS account groups, and Azure accounts. To learn more, see:

- [Reference Guide > Partner Integrations](https://help.zscaler.com/cloud-branch-connector/partner-integrations)
- [Cloud Connector Partner Integrations](https://help.zscaler.com/cloud-branch-connector/administration/cloud-connector-partner-integrations)

Provisioning API resources allow you to retrieve available API keys and regenerate new API keys. To learn more, see:

- [Reference Guide > Provisioning](https://help.zscaler.com/cloud-branch-connector/provisioning)
- [Managing Credentials Using API](https://help.zscaler.com/cloud-branch-connector/managing-credentials-using-api)

Policy Management API resources allow you to create and update traffic forwarding rules and retrieve the list of available rules and the count of rules using the following endpoints. To learn more, see:

- [Reference Guide > Policy Management](https://help.zscaler.com/cloud-branch-connector/policy-management)
- [Traffic Forwarding](https://help.zscaler.com/cloud-branch-connector/forwarding/traffic-forwarding)

Policy Resources API endpoints allow you to create and manage specific objects used in policy configuration, such as IP & FQDN groups, network services, and ZPA application segments. To learn more, see:

- [Reference Guide > Policy Resources](https://help.zscaler.com/cloud-branch-connector/policy-resources)
- [Firewall Filtering](https://help.zscaler.com/cloud-branch-connector/administration/firewall-filtering)

Forwarding Gateways API resources allow you to retrieve the list of available ZPA application segments. To learn more, see:

- [Reference Guide > Forwarding Gateways](https://help.zscaler.com/cloud-branch-connector/forwarding-gateways)
- [Forwarding Methods](https://help.zscaler.com/cloud-branch-connector/administration/forwarding-methods)

DNS Control Forwarding Rule API resources allow you to retrieve DNS forwarding rules. These resources allow you to create, update, or delete DNS forwarding rule configuration. To learn more, see:

- [Reference Guide > DNS Control Forwarding Rule](https://help.zscaler.com/legacy-apis/dns-control-forwarding-rule)
- [Traffic Forwarding](https://help.zscaler.com/cloud-branch-connector/forwarding/traffic-forwarding)

DNS Gateway API resources allow you to retrieve the list of DNS gateways. To learn more, see:

- [Reference Guide > DNS Gateway](https://help.zscaler.com/legacy-apis/dns-gateway)
- [About DNS Gateways](https://help.zscaler.com/cloud-branch-connector/about-dns-gateways)

Log and Control Forwarding API resources allow you to retrieve the list of forwarding rules. These resources allow you to create, update, or delete forwarding rule configurations. To learn more, see:

- [Reference Guide > Log and Control Forwarding Rule](https://help.zscaler.com/legacy-apis/log-and-control-forwarding)
- [About Log and Control Forwarding](https://help.zscaler.com/cloud-branch-connector/about-log-and-control-forwarding)

Workload groups API resources allow you to retrieve the list of workload groups. To learn more, see:

- [Reference Guide > Workload Groups](https://help.zscaler.com/legacy-apis/workload-groups-0)

Zero Trust Gateway (ZTGW) APIs allow you to create or update ZTGWs, retrieve ZTGWs, configuration status, number of ZTGWs per organization, etc. To learn more, see:

- [Reference Guide > Zero Trust Gateway](https://help.zscaler.com/legacy-apis/zero-trust-gateway)
- [What Are Zero Trust Gateways?](https://help.zscaler.com/cloud-branch-connector/what-zero-trust-gateways)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/url-categories","lastmod":"2026-02-17T06:06Z","nid":"1402511"} -->
## URL Categories

- Source: https://help.zscaler.com/legacy-apis/url-categories
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZIA API > API Developer & Reference Guide > Reference Guide > URL Categories
- Last modified: 2026-02-17T06:06Z

API Reference Guide for the ZIA Cloud Service and Sandbox Submission APIs

### `GET /urlCategories`

Gets information about all or custom URL categories. By default, the response includes keywords.

- Operation ID: `getUrlCategory`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customOnly` | query | no | object | If set to true, gets information on custom URL categories only. |
| `includeOnlyUrlKeywordCounts` | query | no | object | By default this parameter is set to false, so the response includes URLs and keywords for custom URL categories only. If set to true, the response only includes URL and keyword counts. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `POST /urlCategories`

Adds a new custom URL category. If keywords are included within the request, they are added to the new category.

- Operation ID: `addCustomCategory`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customCategory` | body | no | UrlCategoryInformation | Custom URL category information. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /urlCategories/lite`

Gets a lightweight key-value list of all or custom URL categories.

- Operation ID: `getLiteUrlCategories`

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `POST /urlCategories/review/domains`

For the specified list of URLs, finds matching entries present in existing custom URL categories. This endpoint allows you to review URLs for potential matches in existing categories to group-related entries in a single category.

The URLs specified are matched against the entries present in `urls` (referred as Custom URLs in the UI) and `dbCategorizedUrls` (referred as URLs Retaining Parent Category in the UI) fields of custom URL categories. The matches are returned only for URLs of Subdomain type that match with existing wildcard entries and not vice versa. The only exception is when a wildcard URL is matched against another wildcard entry, but the former is identified as a subdomain in relation to the wildcard match. For example, if a URL such as `.teams.microsoft.com` matches with `.microsoft.com`, the `.teams.microsoft.com` entry in this case is regarded as a subdomain in relation to the match found and is returned as part of the API response. However, if `.teams.microsoft.com` matches with `teams.microsoft.com`, this becomes a wildcard match against a subdomain and is discarded in the response.

**Note**: A maximum of 100 URLs can be sent in a request.

The matches found through this request can be added to the required custom URL categories using the `PUT /urlCategories/review/domains` request.

- Operation ID: `UrlCategoryResource_getCategoriesWithMatchingDomains`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `body` | body | yes | array<string> | The list of URLs that must be matched against the entries present in existing custom URL categories |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `PUT /urlCategories/review/domains`

Adds the list of matching URLs fetched by `POST /urlCategories/review/domains` to the specified custom URL categories. The URL specified is added to either `urls` (referred to as Custom URLs in the UI) or `dbCategorizedUrls` (referred to as URLs Retaining Parent Category in the UI) fields of the custom category based on the following condition: If the matching URL is present in the `dbCategorizedUrls` field, the new entry is added to this field. Otherwise, it is added to the `urls` field.

**Note**:

- A maximum of 100 URL categories can be updated at once using this request.
- Only URLs that are of Subdomain type can be added to custom categories via this request. Wildcard matches cannot be added. To learn more, see the description for `POST /urlCategories/review/domains`.

- Operation ID: `UrlCategoryResource_updateCategoriesWithMatchingDomains`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `body` | body | yes | array<UrlDomainReview> | Information about the URLs (of Subdomain type) and the respective custom categories to which they must be added. This information can be obtained from the response of POST `/urlCategories/review/domains` . |

**Responses:**

| Code | Description |
| --- | --- |
| default | Successful Operation |

### `GET /urlCategories/urlQuota`

Gets information on the number of unique URLs that are currently provisioned for your organization as well as how many URLs you can add before reaching that number.

- Operation ID: `getUrlQuota`

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /urlCategories/{categoryId}`

Gets the URL category information for the specified ID.

- Operation ID: `getUrlCategories`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `categoryId` | path | yes | object | The unique identifier for the URL category. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `PUT /urlCategories/{categoryId}`

Updates the URL category for the specified ID. If keywords are included within the request, then they replace existing ones for the specified URL category . If the keywords attribute is not included the request, the existing keywords are retained.

You can perform a full update for the specified URL category. However, if attributes are omitted within the update request, the values for those attributes are cleared.

You can also perform an incremental update, to add or remove URLs, for the specified URL category using the action parameter. To learn more, see [URL Categories Use Cases](https://help.zscaler.com/zia/url-categories-use-cases).

- Operation ID: `updateCategory`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `categoryId` | path | yes | object | The unique identifer for the URL category. |
| `action` | query | no | object | The action applied to the URL category (i.e., add or remove from category list). When no action is specified, all the URLs sent in the request will replace the existing ones. It is recommended that you specify the add or remove action to update the URL categories. This ensures that update is performed only on the added or removed URLs, and is useful when the URL category list is large. To learn more, see [URL Categories Use Cases](https://help.zscaler.com/zia/url-categories-use-cases). |
| `customCategory` | body | no | UrlCategoryInformation | Updates the URL category. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `DELETE /urlCategories/{categoryId}`

Deletes the custom URL category for the specified ID. You cannot delete a custom category while it is being used by a URL policy or NSS feed. Also, predefined categories cannot be deleted.

- Operation ID: `deleteCustomCategory`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `categoryId` | path | yes | object | The unique identifer for the custom URL category. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `POST /urlLookup`

Retrieve Zscaler's default classification for a given set of URLs (e.g., ['abc.com', 'xyz.com']).

**Note**:

- Custom URL classification is not returned by this request. Any URLs that are not categorized under a predefined URL category return a value of `MISCELLANEOUS_OR_UNKNOWN`.
- Up to 100 URLs can be looked up per request, and a URL cannot exceed 1,024 characters.

- Operation ID: `searchURLsClassification`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `urls` | body | no | array<string> | The given set of URLs to be looked up. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/url-cloud-app-control-policy-settings","lastmod":"2026-05-18T07:06Z","nid":"1510471"} -->
## URL & Cloud App Control Policy Settings

- Source: https://help.zscaler.com/legacy-apis/url-cloud-app-control-policy-settings
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZIA API > API Developer & Reference Guide > Reference Guide > URL & Cloud App Control Policy Settings
- Last modified: 2026-05-18T07:06Z

API Reference Guide for the ZIA Cloud Service and Sandbox Submission APIs

### `GET /advancedUrlFilterAndCloudAppSettings`

Retrieves information about URL and Cloud App Control advanced policy settings

- Operation ID: `AdvancedUrlFilteringCloudAppResource_getAdvancedUrlFiltOptions`

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `PUT /advancedUrlFilterAndCloudAppSettings`

Updates the URL and Cloud App Control advanced policy settings

- Operation ID: `AdvancedUrlFilteringCloudAppResource_updateAdvancedUrlFiltOptions`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `body` | body | no | AdvancedUrlFilteringCloudAppOptions | URL and Cloud Control advanced policy settings |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/url-filtering-policy","lastmod":"2026-07-06T07:06Z","nid":"1402516"} -->
## URL Filtering Policy

- Source: https://help.zscaler.com/legacy-apis/url-filtering-policy
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZIA API > API Developer & Reference Guide > Reference Guide > URL Filtering Policy
- Last modified: 2026-07-06T07:06Z

API Reference Guide for the ZIA Cloud Service and Sandbox Submission APIs

### `GET /urlFilteringRules`

Retrieves all the rules in the URL Filtering Policy. To learn more, see

[About URL Filtering](https://help.zscaler.com/zia/about-url-filtering)

.

- Operation ID: `getRules`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `page` | query | no | object | Specifies the page offset |
| `pageSize` | query | no | object | Specifies the page size |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `POST /urlFilteringRules`

Adds a URL Filtering Policy rule.

If you are using the Admin Rank feature, refer to [About Admin Rank](https://help.zscaler.com/zia/about-admin-rank) to determine which value to provide for `rank` when adding a policy rule. If you are not using Admin Rank, the `rank` value must be 7.

- Operation ID: `addRule`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `body` | body | no | UrlFilteringRule | The URL filtering rule information |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /urlFilteringRules/count`

Retrieves the count of URL Filtering rules based on the specified search criteria

- Operation ID: `UrlFilteringRuleResource_getRulesCount`

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /urlFilteringRules/{ruleId}`

Gets the URL Filtering Policy rule for the specified ID.

- Operation ID: `getRuleById`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `ruleId` | path | yes | object | The unique identifier for the URL Filtering Policy rule. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `PUT /urlFilteringRules/{ruleId}`

Updates the URL Filtering Policy rule for the specified ID.

If you are using the Admin Rank feature, refer to [About Admin Rank](https://help.zscaler.com/zia/about-admin-rank) to determine which value to provide for `rank` when adding a policy rule. If you are not using Admin Rank, the `rank` value must be 7.

- Operation ID: `updateRule`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `ruleId` | path | yes | object | The unique identifier for the URL Filtering Policy rule. |
| `body` | body | no | UrlFilteringRule | The URL filering rule information. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `DELETE /urlFilteringRules/{ruleId}`

Deletes the URL Filtering Policy rule for the specified ID.

- Operation ID: `deleteRule`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `ruleId` | path | yes | object | The unique identifier for the URL Filtering Policy rule. |

**Responses:**

| Code | Description |
| --- | --- |
| default | Successful Operation |

### `GET /timeWindows`

Gets a list of [time intervals](https://help.zscaler.com/zia/defining-time-intervals) used for by the Firewall policy or the URL Filtering policy.

- Operation ID: `TimeWindowResource_getTimeWindows`

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /timeWindows/lite`

Gets a name and ID dictionary of [time intervals](https://help.zscaler.com/zia/defining-time-intervals) used by the Firewall policy or the URL Filtering policy.

- Operation ID: `TimeWindowResource_getTimeWindowSummary`

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/user-authentication-settings","lastmod":"2026-01-06T23:49Z","nid":"1402521"} -->
## User Authentication Settings

- Source: https://help.zscaler.com/legacy-apis/user-authentication-settings
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZIA API > API Developer & Reference Guide > Reference Guide > User Authentication Settings
- Last modified: 2026-01-06T23:49Z

API Reference Guide for the ZIA Cloud Service and Sandbox Submission APIs

### `GET /authSettings/exemptedUrls`

Gets a list of URLs that were exempted from [cookie authentication](https://help.zscaler.com/zia/about-zscaler-cookies). To learn more, see [URL Format Guidelines](https://help.zscaler.com/zia/url-format-guidelines).

- Operation ID: `getAuthExemptedUrls`

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `POST /authSettings/exemptedUrls`

Adds a URL to or removes a URL from the [cookie authentication](https://help.zscaler.com/zia/about-zscaler-cookies) exempt list. To add a URL to the list, set the action parameter to `ADD_TO_LIST`. To remove a URL, set action to `REMOVE_FROM_LIST`.

- Operation ID: `updateAuthExemptedUrls`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `action` | query | yes | object | The action applied to the exempted URLs list (i.e., adding a URL or removing a URL). |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/user-management","lastmod":"2026-08-21T03:26Z","nid":"1402506"} -->
## User Management

- Source: https://help.zscaler.com/legacy-apis/user-management
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZIA API > API Developer & Reference Guide > Reference Guide > User Management
- Last modified: 2026-08-21T03:26Z

API Reference Guide for the ZIA Cloud Service and Sandbox Submission APIs

### `GET /departments`

Retrieves a list of departments. The search parameters find matching values within the `name` or `comments` fields.

- Operation ID: `getDepartments`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `search` | query | no | object | The search string used to match against a department's name or comments attributes |
| `page` | query | no | object | Specifies the page offset |
| `limitSearch` | query | no | object | Limits the search to match only against the department name |
| `pageSize` | query | no | object | Specifies the page size |
| `sortBy` | query | no | object | Sorts the departments based on available values |
| `sortOrder` | query | no | object | Sorts the order of departments based on available values |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `POST /departments`

Adds a department for an organization. To learn more, see [Adding Departments](https://help.zscaler.com/zia/adding-departments).

**Note**: This endpoint is accessible via [Zscaler OneAPI](https://help.zscaler.com/oneapi/understanding-oneapi) only.

- Operation ID: `DepartmentResource_addDepartment`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `body` | body | no | Department | Department information |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /departments/lite`

Retrieves a list of departments. The search parameters find matching values within the `name` or `comments` fields.

- Operation ID: `DepartmentResource_getDepartmentsLite`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `search` | query | no | object | The search string used to match against a department's name or comments attributes |
| `id` | query | no | object | Department ID |
| `includeDefaultDept` | query | no | object | Specifies whether to include the default department for a user |
| `page` | query | no | object | Specifies the page offset |
| `pageSize` | query | no | object | Specifies the page size |
| `sortBy` | query | no | object | Sorts the departments based on available values |
| `sortOrder` | query | no | object | Sorts the order of departments based on available values |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /departments/{id}`

Retrieves the department based on the specified ID

- Operation ID: `getDepartment`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | object | Unique identifier for the department |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /departments/lite/{id}`

Retrieves the department based on the specified ID

- Operation ID: `DepartmentResource_getDepartmentLite`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | object | Unique identifier for the department |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `PUT /departments/{departmentId}`

Updates the department for an organization based on the specified ID.

**Note**: This endpoint is accessible via [Zscaler OneAPI](https://help.zscaler.com/oneapi/understanding-oneapi) only.

- Operation ID: `DepartmentResource_updateDepartment`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `departmentId` | path | yes | object | Department ID |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `DELETE /departments/{departmentId}`

Deletes a department for an organization based on the specified ID.

**Note**: This endpoint is accessible via [Zscaler OneAPI](https://help.zscaler.com/oneapi/understanding-oneapi) only.

- Operation ID: `DepartmentResource_deleteDepartment`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `departmentId` | path | yes | object | Department ID |

**Responses:**

| Code | Description |
| --- | --- |
| default | Successful Operation |

### `GET /groups`

Retrieves a list of groups. The search parameters find matching values in the `name` or `comments` attributes.

- Operation ID: `getGroups`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `search` | query | no | object | The search string used to match against a group's name or comments attributes |
| `adminScopeSupport` | query | no | object | A Boolean value that indicates whether the group is part of the admin scope. When you set the value to **true**, the group is included in the admin scope. |
| `definedBy` | query | no | object | The string value defined by the group name or other applicable attributes |
| `page` | query | no | object | Specifies the page offset |
| `pageSize` | query | no | object | Specifies the page size |
| `sortBy` | query | no | object | Sorts the groups based on available values |
| `sortOrder` | query | no | object | Sorts the order of groups based on available values |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `POST /groups`

Adds a new group. To learn more, see [Adding Groups](https://help.zscaler.com/zia/adding-groups).

**Note**: This endpoint is accessible via [Zscaler OneAPI](https://help.zscaler.com/oneapi/understanding-oneapi) only.

- Operation ID: `GroupResource_addGroup`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `body` | body | no | Group | Group information |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |
| 201 | Group created successfully |
| 401 | Unauthorized access |
| 403 | Forbidden access |

### `GET /groups/lite`

Retrieves a list of group names. The search parameters find matching values in the `name` or `comments` attributes.

- Operation ID: `GroupResource_getGroupsLite`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `search` | query | no | object | The search string used to match against a group's name or comments attributes |
| `adminScopeSupport` | query | no | object | A Boolean value that indicates whether the group is part of the admin scope. When you set the value to **true**, the group is included in the admin scope. |
| `definedBy` | query | no | object | The string value defined by the group name |
| `page` | query | no | object | Specifies the page offset |
| `pageSize` | query | no | object | Specifies the page size |
| `sortBy` | query | no | object | Sorts the group names based on available values |
| `sortOrder` | query | no | object | Sorts the order of group names based on available values |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /groups/{groupId}`

Retrieves the group based on the specified ID

- Operation ID: `GroupResource_getGroup`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `groupId` | path | yes | object | Group ID |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `PUT /groups/{groupId}`

Updates an existing group based on the specified ID.

**Note**: This endpoint is accessible via [Zscaler OneAPI](https://help.zscaler.com/oneapi/understanding-oneapi) only.

- Operation ID: `GroupResource_updateGroup`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `groupId` | path | yes | object | Group ID |
| `body` | body | no | Group | Group information |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Group updated successfully |
| 400 | Invalid request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 500 | Internal server error |

### `DELETE /groups/{groupId}`

Deletes the group based on the specified ID.

**Note**: This endpoint is accessible via [Zscaler OneAPI](https://help.zscaler.com/oneapi/understanding-oneapi) only.

- Operation ID: `GroupResource_deleteGroup`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `groupId` | path | yes | object | Group ID |

**Responses:**

| Code | Description |
| --- | --- |
| 204 | Group deleted successfully |
| 403 | User does not have the required permissions |
| 404 | Group not found |

### `GET /groups/lite/{groupId}`

Retrieves the group based on the specified ID

- Operation ID: `GroupResource_getGroupLite`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `groupId` | path | yes | object | Group ID |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /users`

Gets a list of all users and allows user filtering by name, department, or group. The `name` search parameter performs a partial match. The `dept` and `group` parameters perform a 'starts with' match.

- Operation ID: `getUsers`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `name` | query | no | object | Filters by user name. |
| `dept` | query | no | object | Filters by department name. |
| `group` | query | no | object | Filters by group name. |
| `page` | query | no | object | Specifies the page offset. |
| `pageSize` | query | no | object | Specifies the page size. The default size is 100 and the maximum size is 10,000. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `POST /users`

Adds a new user. A user can belong to multiple groups, but can only belong to one department.

- Operation ID: `addUser`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `user` | body | no | User | User information. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `POST /users/bulkDelete`

Bulk delete users up to a maximum of 500 users per request. The response returns the user IDs that were successfully deleted.

- Operation ID: `bulkDeleteUsers`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `userIds` | body | no | IdListInteger | The user IDs to bulk delete. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /users/references`

Gets the list of Name-ID pairs for all users in the ZIA Admin Portal that can be referenced in user criteria within policies. Users can be filtered by name and the

`name`

search parameter performs a partial match. Administrators can be optionally included in the list by using the

`includeAdminUsers`

parameter.

- Operation ID: `UserZResource_getUserReferences`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `name` | query | no | object | Filters by user name |
| `includeAdminUsers` | query | no | object | Specifies whether to include the administrator users when retrieving the list |
| `page` | query | no | object | Specifies the page offset |
| `pageSize` | query | no | object | Specifies the page size. The default size is 1 and the maximum size is 100. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /users/{userId}`

Gets the user information for the specified ID.

- Operation ID: `getUser`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `userId` | path | yes | object | The unique identifer for the user. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `PUT /users/{userId}`

Updates the user information for the specified ID. However, the `email` attribute is read-only.

- Operation ID: `updateUser`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `userId` | path | yes | object | The unique identifer for the user. |
| `user` | body | no | User | User information. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `DELETE /users/{userId}`

Deletes the user for the specified ID.

- Operation ID: `deleteUser`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `userId` | path | yes | object | The unique identifer for the user. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /users/auditors`

Gets a list of auditors. To learn more, see

[About Auditors](https://help.zscaler.com/zia/about-auditors)

.

- Operation ID: `UserResource_getAuditors`

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/user-portal-link-management","lastmod":"2026-01-06T23:49Z","nid":"1532095"} -->
## User Portal Link Management

- Source: https://help.zscaler.com/legacy-apis/user-portal-link-management
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZPA API > API Developer & Reference Guide > Reference Guide > User Portal Link Management
- Last modified: 2026-01-06T23:49Z

To access detailed ZPA API documentation, including references and use cases, refer to the [Zscaler Help Portal](/zpa/about-zpa-api).

### `GET /mgmtconfig/v1/admin/customers/{customerId}/userPortalLink`

**Gets all configured user portal links for the specified customer.**

- Operation ID: `getAll_17`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `search` | query | no | string | The search string used to support search by features and fields for the API. |
| `page` | query | no | integer(int32) | Specifies the page number. |
| `pagesize` | query | no | integer(int32) | Specifies the page size. If not provided, the default page size is 20. The maximum page size is 500. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 400 | Bad Request |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 405 | Method Not Allowed |
| 401 | Unauthorized |
| 404 | Not Found |
| 403 | Forbidden |
| 503 | Service Unavailable |
| 500 | Internal Server Error |
| 200 | OK |

### `POST /mgmtconfig/v1/admin/customers/{customerId}/userPortalLink`

**Adds a new user portal link for the specified ID.**

- Operation ID: `addUserPortalLink_1`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Request body:** `application/json` → UserPortalLink

**Responses:**

| Code | Description |
| --- | --- |
| 400 | Bad Request |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 405 | Method Not Allowed |
| 401 | Unauthorized |
| 404 | Not Found |
| 403 | Forbidden |
| 503 | Service Unavailable |
| 500 | Internal Server Error |
| 201 | Created |

### `POST /mgmtconfig/v2/admin/customers/{customerId}/userPortalLink/bulk`

**Adds a list of user portal links for the specified ID.**

- Operation ID: `addListOfPortalLinks`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Request body:** `application/json` → UserPortalLinkBulkDTO

**Responses:**

| Code | Description |
| --- | --- |
| 400 | Bad Request |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 405 | Method Not Allowed |
| 401 | Unauthorized |
| 404 | Not Found |
| 403 | Forbidden |
| 503 | Service Unavailable |
| 500 | Internal Server Error |
| 201 | Created |

### `GET /mgmtconfig/v1/admin/customers/{customerId}/userPortalLink/userPortal/{portalId}`

**Gets user portal link details for the specified user portal ID.**

- Operation ID: `getUserPortalLinksByPortalId_1`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `portalId` | path | yes | integer(int64) | The unique identifier of the user portal. |
| `search` | query | no | string | The search string used to support search by features and fields for the API. |
| `page` | query | no | integer(int32) | Specifies the page number. |
| `pagesize` | query | no | integer(int32) | Specifies the page size. If not provided, the default page size is 20. The maximum page size is 500. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 400 | Bad Request |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 405 | Method Not Allowed |
| 401 | Unauthorized |
| 404 | Not Found |
| 403 | Forbidden |
| 503 | Service Unavailable |
| 500 | Internal Server Error |
| 200 | OK |

### `GET /mgmtconfig/v1/admin/customers/{customerId}/userPortalLink/{id}`

**Gets details for a particular user portal link for the specfied ID.**

- Operation ID: `getUserPortalLink_1`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `id` | path | yes | integer(int64) | The unique identifier of the user portal link. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 400 | Bad Request |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 405 | Method Not Allowed |
| 401 | Unauthorized |
| 404 | Not Found |
| 403 | Forbidden |
| 503 | Service Unavailable |
| 500 | Internal Server Error |
| 200 | OK |

### `PUT /mgmtconfig/v1/admin/customers/{customerId}/userPortalLink/{id}`

**Updates the user portal link for the specified ID.**

- Operation ID: `updateUserPortalLink_1`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `id` | path | yes | integer(int64) | The unique identifier of the user portal link. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Request body:** `application/json` → UserPortalLink

**Responses:**

| Code | Description |
| --- | --- |
| 400 | Bad Request |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 405 | Method Not Allowed |
| 401 | Unauthorized |
| 404 | Not Found |
| 403 | Forbidden |
| 503 | Service Unavailable |
| 500 | Internal Server Error |
| 204 | No Content |

### `DELETE /mgmtconfig/v1/admin/customers/{customerId}/userPortalLink/{id}`

**Deletes the user portal link for the specified ID.**

- Operation ID: `deleteUserPortalLink_1`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `id` | path | yes | integer(int64) | The unique identifier of the user portal link. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 400 | Bad Request |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 405 | Method Not Allowed |
| 401 | Unauthorized |
| 404 | Not Found |
| 403 | Forbidden |
| 503 | Service Unavailable |
| 500 | Internal Server Error |
| 204 | No Content |

### Schemas

**`ZPathAPIError`**

| Property | Type | Required |
| --- | --- | --- |
| `reason` | string | no |
| `id` | string | no |
| `params` | array<object> | no |
| `hostname` | string | no |

**`PageListUserPortalLink`**

| Property | Type | Required |
| --- | --- | --- |
| `totalPages` | integer(int32) | no |
| `currentCount` | integer(int64) | no |
| `totalCount` | integer(int64) | no |
| `list` | array<UserPortalLink> | no |

**`UserPortalLink`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `name` | string | yes |
| `microtenantId` | integer(int64) | no |
| `microtenantName` | string | no |
| `enabled` | boolean | no |
| `description` | string | no |
| `userPortalId` | integer(int64) | no |
| `link` | string | no |
| `iconText` | string | no |
| `protocol` | string | no |
| `linkPath` | string | no |
| `applicationId` | integer(int64) | no |
| `userPortals` | array<UserPortal> | no |

**`UserPortalLinkBulkDTO`**

| Property | Type | Required |
| --- | --- | --- |
| `userPortalLinks` | array<UserPortalLinkBase> | yes |
| `userPortals` | array<UserPortal> | no |

**`UserPortal`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `name` | string | yes |
| `microtenantId` | integer(int64) | no |
| `microtenantName` | string | no |
| `enabled` | boolean | no |
| `description` | string | no |
| `certificateId` | integer(int64) | no |
| `certificateName` | string | no |
| `getcName` | string | no |
| `domain` | string | no |
| `imageData` | string | no |
| `userNotification` | string | no |
| `userNotificationEnabled` | boolean | no |
| `inconsistentConfigDetails` | InconsistentConfigDetails | no |
| `extDomainTranslation` | string | no |
| `extLabel` | string | no |
| `extDomain` | string | no |
| `extDomainName` | string | no |

**`InconsistentConfigDetails`**

| Property | Type | Required |
| --- | --- | --- |
| `application` | array<InconsistentConfigNameReasonDto> | no |
| `sraApplication` | array<InconsistentConfigNameReasonDto> | no |
| `segmentGroup` | array<InconsistentConfigNameReasonDto> | no |
| `serverGroup` | array<InconsistentConfigNameReasonDto> | no |
| `appConnectorGroup` | array<InconsistentConfigNameReasonDto> | no |
| `baCertificate` | array<InconsistentConfigNameReasonDto> | no |
| `postureProfile` | array<InconsistentConfigNameReasonDto> | no |
| `trustedNetwork` | array<InconsistentConfigNameReasonDto> | no |
| `branchConnectorGroup` | array<InconsistentConfigNameReasonDto> | no |
| `cloudConnectorGroup` | array<InconsistentConfigNameReasonDto> | no |
| `samlAttributes` | array<InconsistentConfigNameReasonDto> | no |
| `scimAttributes` | array<InconsistentConfigNameReasonDto> | no |
| `machineGroup` | array<InconsistentConfigNameReasonDto> | no |
| `idp` | array<InconsistentConfigNameReasonDto> | no |
| `location` | array<InconsistentConfigNameReasonDto> | no |
| `workloadTagGroup` | array<InconsistentConfigNameReasonDto> | no |
| `userPortal` | array<InconsistentConfigNameReasonDto> | no |

**`InconsistentConfigNameReasonDto`**

| Property | Type | Required |
| --- | --- | --- |
| `name` | string | no |
| `reason` | string | no |

**`UserPortalLinkBase`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `name` | string | yes |
| `microtenantId` | integer(int64) | no |
| `microtenantName` | string | no |
| `enabled` | boolean | no |
| `description` | string | no |
| `userPortalId` | integer(int64) | no |
| `link` | string | no |
| `iconText` | string | no |
| `protocol` | string | no |
| `linkPath` | string | no |
| `applicationId` | integer(int64) | no |
| `userPortals` | array<UserPortal> | no |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/user-portal-management","lastmod":"2026-08-03T10:08Z","nid":"1532093"} -->
## User Portal Management

- Source: https://help.zscaler.com/legacy-apis/user-portal-management
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZPA API > API Developer & Reference Guide > Reference Guide > User Portal Management
- Last modified: 2026-08-03T10:08Z

To access detailed ZPA API documentation, including references and use cases, refer to the [Zscaler Help Portal](/zpa/about-zpa-api).

### `GET /mgmtconfig/v1/admin/customers/{customerId}/userportal/aup/{id}`

Gets an acceptable use policy (AUP) for a specified customer.

- Operation ID: `getAUP_1`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |
| `id` | path | yes | integer(int64) | The ID of the acceptable use policy (AUP). |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `PUT /mgmtconfig/v1/admin/customers/{customerId}/userportal/aup/{id}`

Update the acceptable use policy (AUP) for a specified customer.

- Operation ID: `updateAUP_1`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |
| `id` | path | yes | integer(int64) | The ID of the acceptable use policy (AUP). |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Request body:** `application/json` → UserPortalAUP

**Responses:**

| Code | Description |
| --- | --- |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `DELETE /mgmtconfig/v1/admin/customers/{customerId}/userportal/aup/{id}`

Delete the acceptable use policy (AUP) for a specified customer.

- Operation ID: `deleteAUP_1`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |
| `id` | path | yes | integer(int64) | The ID of the acceptable use policy (AUP). |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `GET /mgmtconfig/v1/admin/customers/{customerId}/userportal/aup`

Gets all the acceptable use policies for a specified customer.

- Operation ID: `getAllAUPs_1`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |
| `search` | query | no | string | The search string used to support search by features and fields for the API. |
| `page` | query | no | integer(int32) | Specifies the page number. |
| `pagesize` | query | no | integer(int32) | Specifies the page size. If not provided, the default page size is 20. The max page size is 500. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `POST /mgmtconfig/v1/admin/customers/{customerId}/userportal/aup`

Add an acceptable use policy (AUP) for a specified customer.

- Operation ID: `addAUP_1`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Request body:** `application/json` → UserPortalAUP

**Responses:**

| Code | Description |
| --- | --- |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `GET /mgmtconfig/v1/admin/customers/{customerId}/userPortal/{id}`

Gets the user portal details for the specified ID.

- Operation ID: `getUserPortal_1`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `id` | path | yes | integer(int64) | The unique identifier of the user portal. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `PUT /mgmtconfig/v1/admin/customers/{customerId}/userPortal/{id}`

Updates the user portal for the specified ID.

- Operation ID: `updateUserPortal_1`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `id` | path | yes | integer(int64) | The unique identifier of the user portal. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Request body:** `application/json` → UserPortal

**Responses:**

| Code | Description |
| --- | --- |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `DELETE /mgmtconfig/v1/admin/customers/{customerId}/userPortal/{id}`

Deletes the user portal for the specified ID.

- Operation ID: `deleteUserPortal_1`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `id` | path | yes | integer(int64) | The unique identifier of the user portal. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `GET /mgmtconfig/v1/admin/customers/{customerId}/userPortal`

Gets details of all configured user portals for the specified customer.

- Operation ID: `getAll_19`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `search` | query | no | string | The search string used to support search by features and fields for the API. |
| `page` | query | no | integer(int32) | Specifies the page number. |
| `pagesize` | query | no | integer(int32) | Specifies the page size. If not provided, the default page size is 20. The maximum page size is 500. |
| `uiConfig` | query | no | string |  |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `POST /mgmtconfig/v1/admin/customers/{customerId}/userPortal`

Adds a new user portal for the specified customer.

- Operation ID: `add_3`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA cloud service API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Request body:** `application/json` → UserPortal

**Responses:**

| Code | Description |
| --- | --- |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### Schemas

**`UserPortalAUP`**

| Property | Type | Required |
| --- | --- | --- |
| `aup` | string | no |
| `creationTime` | integer(int32) | no |
| `description` | string | no |
| `email` | string | no |
| `enabled` | boolean | no |
| `id` | integer(int64) | no |
| `modifiedBy` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `name` | string | yes |
| `nameWithoutTrim` | string | no |
| `phoneNum` | string | no |
| `microtenantId` | integer(int64) | no |
| `microtenantName` | string | no |

**`ZPathAPIError`**

| Property | Type | Required |
| --- | --- | --- |
| `reason` | string | no |
| `id` | string | no |
| `params` | array<object> | no |
| `hostname` | string | no |

**`PageListUserPortalAUP`**

| Property | Type | Required |
| --- | --- | --- |
| `currentCount` | integer(int64) | no |
| `list` | array<UserPortalAUP> | no |
| `message` | string | no |
| `totalCount` | integer(int64) | no |
| `totalPages` | integer(int32) | no |

**`UserPortal`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `name` | string | yes |
| `microtenantId` | integer(int64) | no |
| `microtenantName` | string | no |
| `enabled` | boolean | no |
| `description` | string | no |
| `certificateId` | integer(int64) | no |
| `certificateName` | string | no |
| `getcName` | string | no |
| `domain` | string | no |
| `imageData` | string | no |
| `userNotification` | string | no |
| `userNotificationEnabled` | boolean | no |
| `inconsistentConfigDetails` | InconsistentConfigDetails | no |
| `extDomainTranslation` | string | no |
| `extLabel` | string | no |
| `extDomain` | string | no |
| `extDomainName` | string | no |

**`PageListUserPortal`**

| Property | Type | Required |
| --- | --- | --- |
| `totalPages` | integer(int32) | no |
| `currentCount` | integer(int64) | no |
| `totalCount` | integer(int64) | no |
| `list` | array<UserPortal> | no |

**`InconsistentConfigDetails`**

| Property | Type | Required |
| --- | --- | --- |
| `application` | array<InconsistentConfigNameReasonDto> | no |
| `sraApplication` | array<InconsistentConfigNameReasonDto> | no |
| `segmentGroup` | array<InconsistentConfigNameReasonDto> | no |
| `serverGroup` | array<InconsistentConfigNameReasonDto> | no |
| `appConnectorGroup` | array<InconsistentConfigNameReasonDto> | no |
| `baCertificate` | array<InconsistentConfigNameReasonDto> | no |
| `postureProfile` | array<InconsistentConfigNameReasonDto> | no |
| `trustedNetwork` | array<InconsistentConfigNameReasonDto> | no |
| `branchConnectorGroup` | array<InconsistentConfigNameReasonDto> | no |
| `cloudConnectorGroup` | array<InconsistentConfigNameReasonDto> | no |
| `samlAttributes` | array<InconsistentConfigNameReasonDto> | no |
| `scimAttributes` | array<InconsistentConfigNameReasonDto> | no |
| `machineGroup` | array<InconsistentConfigNameReasonDto> | no |
| `idp` | array<InconsistentConfigNameReasonDto> | no |
| `location` | array<InconsistentConfigNameReasonDto> | no |
| `workloadTagGroup` | array<InconsistentConfigNameReasonDto> | no |
| `userPortal` | array<InconsistentConfigNameReasonDto> | no |

**`InconsistentConfigNameReasonDto`**

| Property | Type | Required |
| --- | --- | --- |
| `name` | string | no |
| `reason` | string | no |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/users","lastmod":"2026-07-27T07:06Z","nid":"1529240"} -->
## Users

- Source: https://help.zscaler.com/legacy-apis/users
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > Authentication Service API > API Developer & Reference Guide > Reference Guide > Users
- Last modified: 2026-07-27T07:06Z

**Servers:** `https://api.zsapi.net/ziam/admin/api/v1`

### `GET /users`

Retrieves a list of users with optional query parameters for pagination and filtering. To learn more, see

[About Users](https://help.zscaler.com/zidentity/about-users)

.

- Operation ID: `UsersOps_list`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `offset` | query | no | integer(int32) | The starting point for pagination, with the number of records that can be skipped before fetching results. |
| `limit` | query | no | integer(int32) | The maximum number of records to return per request. Minimum: `0`, Maximum: `1000` |
| `` |  | no | object |  |
| `` |  | no | object |  |
| `` |  | no | object |  |
| `` |  | no | object |  |
| `` |  | no | object |  |
| `` |  | no | object |  |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | The request was successful, and a paginated list of users are returned. |
| 401 | Authentication failed or missing authorization credentials. The request requires a valid Bearer Token. However, either no token was provided, or the provided token is invalid or expired. |

### `POST /users`

Creates a new user using the provided details.

- Operation ID: `UsersOps_add`

**Request body:** `application/json` → object

**Responses:**

| Code | Description |
| --- | --- |
| 202 | The request has been accepted for processing, but processing has not yet completed. |
| 401 | Authentication failed or missing authorization credentials. The request requires a valid Bearer Token. However, either no token was provided, or the provided token is invalid or expired. |

### `POST /users:bulkdelete`

Deletes multiple users in a single request.

**Note:** A maximum of 1,000 users can be deleted in a single API request. After deletion, the users cannot be recovered.

- Operation ID: `UsersOps_bulkDelete`

**Request body:** `application/json` → array<RefPubReqDto>

**Responses:**

| Code | Description |
| --- | --- |
| 200 | The request was successful, and the users have been deleted. |
| 400 | The request contains invalid syntax or missing required fields. |
| 401 | Authentication failed or missing authorization credentials. The request requires a valid Bearer Token. However, either no token was provided, or the provided token is invalid or expired. |

### `PUT /users/{id}`

Updates the details of an existing user based on the provided user

`ID`

.

- Operation ID: `UsersOps_update`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | string | Unique identifier of the user that needs to be updated. |

**Request body:** `application/json` → object

**Responses:**

| Code | Description |
| --- | --- |
| 200 | The request was successful, and the user details are updated. |
| 500 | Unexpected server issue occurred while processing the request. |

### `DELETE /users/{id}`

Deletes an existing user from the system by the provided user

`ID`

.

- Operation ID: `UsersOps_remove`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | string | Unique identifier of the user to be deleted. |

**Responses:**

| Code | Description |
| --- | --- |
| 204 | The user was successfully deleted. No content is returned in the response, but headers may be useful for validation purposes. |
| 401 | Authentication failed or missing authorization credentials. The request requires a valid Bearer Token. However, either no token was provided, or the provided token is invalid or expired. |

### `GET /users/{id}`

Retrieves detailed information about a specific user using the provided user

`ID`

.

- Operation ID: `UsersOps_get`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | string | Unique identifier of the user to retrieve. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | The request was successful, and the user details are returned. |
| 401 | Authentication failed or missing authorization credentials. The request requires a valid Bearer Token. However, either no token was provided, or the provided token is invalid or expired. |

### `GET /users/{id}/admin-entitlements`

Retrieves the administrative entitlements for a specific user by their user

`ID`

.

- Operation ID: `UsersOps_getUserAdminEntitlements`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | string | The user `ID` of the individual whose admin entitlements are being retrieved. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | The request was successful, and returns a list of administrative entitlement objects. |
| 401 | Authentication failed or missing authorization credentials. The request requires a valid Bearer Token. However, either no token was provided, or the provided token is invalid or expired. |

### `GET /users/{id}/groups`

Retrieves a paginated list of groups associated with a specific user

`ID`

.

- Operation ID: `UsersOps_getUserGroups`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `offset` | query | no | integer(int32) | The starting point for pagination, with the number of records that can be skipped before fetching results. |
| `limit` | query | no | integer(int32) | The maximum number of records to return per request. Minimum: `0`, Maximum: `1000` |
| `id` | path | yes | string | The user `ID` of the individual whose groups details are to be retrieved. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | The request was successful, and returns a paginated list of groups for the specified user. |
| 401 | Authentication failed or missing authorization credentials. The request requires a valid Bearer Token. However, either no token was provided, or the provided token is invalid or expired. |

### `GET /users/{id}/service-entitlements`

Retrieves service entitlements for a specified user

`ID`

.

- Operation ID: `UsersOps_getUserServiceEntitlements`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | string | The user `ID` of the individual for whom the service entitlements are to be retrieved. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | The request was successful, and returns the service entitlements for the user. |
| 401 | Authentication failed or missing authorization credentials. The request requires a valid Bearer Token. However, either no token was provided, or the provided token is invalid or expired. |

### `POST /users/{id}:resetpassword`

Initiates a password reset for a specific user

`ID`

- Operation ID: `UsersOps_resetPassword`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | string | The user `ID` of the user for whom the password is to be reset. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | The password reset request has been initiated successfully. |
| 400 | The request could not be processed due to invalid syntax or missing required fields. |

### `POST /users/{id}:setskipmfa`

Sets a flag to skip Multi-Factor Authentication (MFA) for a specified user

`ID`

.

- Operation ID: `UsersOps_mfa`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | string | The user `ID` of the individual for whom the MFA needs to be skipped. |

**Request body:** `application/json` → SkipMfaDto

**Responses:**

| Code | Description |
| --- | --- |
| 200 | The request was successful, and MFA skip has been set. |
| 401 | Authentication failed or missing authorization credentials. The request requires a valid Bearer Token. However, either no token was provided, or the provided token is invalid or expired. |

### `PUT /users/{id}:updatepassword`

Updates the password for a specific user

`ID`

. Optionally, a boolean flag can be set to require the user to reset their password during next login.

- Operation ID: `UsersOps_updatePassword`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | string | The user `ID` of the individual for whom the password needs to be updated. |

**Request body:** `application/json` → UpdatePasswordRequestDto

**Responses:**

| Code | Description |
| --- | --- |
| 200 | The request was successful, and the password has been reset. |
| 400 | The request could not be processed due to invalid syntax or missing required fields. |

### Schemas

**`UserProfilePubRespDto`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | string | yes |
| `source` | object | yes |
| `idp` | object | yes |

**`Zscaler.Core.UnauthorizedError`**

| Property | Type | Required |
| --- | --- | --- |
| `type` | string(uri) | yes |
| `title` | string | yes |
| `status` | integer(int32) | yes |
| `detail` | string | yes |

**`RefPubReqDto`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | string | yes |

**`Zscaler.Core.ValidationError`**

| Property | Type | Required |
| --- | --- | --- |
| `type` | string(uri) | yes |
| `title` | string | yes |
| `status` | integer(int32) | yes |
| `detail` | string | yes |

**`Zscaler.Core.InternalServerError`**

| Property | Type | Required |
| --- | --- | --- |
| `type` | string(uri) | yes |
| `title` | string | yes |
| `status` | integer(int32) | yes |
| `detail` | string | yes |

**`AdminEntitlementsPubRespDto`**

| Property | Type | Required |
| --- | --- | --- |
| `roles` | array<RefPubRespDto> | yes |
| `scope` | RefPubRespDto | yes |
| `service` | TserviceProfileRespDto | yes |

**`GroupProfilePubRespDto`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | string | yes |
| `source` | object | yes |
| `idp` | object | yes |
| `isDynamicGroup` | boolean | yes |
| `adminEntitlementEnabled` | boolean | yes |
| `serviceEntitlementEnabled` | boolean | yes |

**`ServiceEntitlementsPubRespDto`**

| Property | Type | Required |
| --- | --- | --- |
| `service` | TserviceProfileRespDto | yes |

**`SkipMfaDto`**

| Property | Type | Required |
| --- | --- | --- |
| `timestamp` | integer(int32) | yes |

**`UpdatePasswordRequestDto`**

| Property | Type | Required |
| --- | --- | --- |
| `resetPwdOnLogin` | boolean | no |
| `password` | string | yes |

- `SourceType`: string (enum: UI, API, SCIM, JIT)

**`RefPubRespDto`**

| Property | Type | Required |
| --- | --- | --- |
| `name` | string | yes |
| `displayName` | string | yes |

**`TserviceProfileRespDto`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | string | yes |
| `serviceName` | string | yes |
| `cloudName` | string | yes |
| `cloudDomainName` | string | yes |
| `orgName` | string | yes |
| `orgId` | string | yes |

**`GroupProfilePubReqDto`**

| Property | Type | Required |
| --- | --- | --- |
| `name` | string | yes |
| `description` | string | no |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/using-zscaler-microsegmentation-api","lastmod":"2026-12-13T20:02Z","nid":"1532646"} -->
## Using Zscaler Microsegmentation API

- Source: https://help.zscaler.com/legacy-apis/using-zscaler-microsegmentation-api
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > Microsegmentation API > Using Zscaler Microsegmentation API
- Last modified: 2026-12-13T20:02Z
- Summary: How to access the Microsegmentation API via the OneAPI GraphQL gateway.

The Microsegmentation API is available via the GraphQL API endpoint accessible via the OneAPI Gateway. A single endpoint allows clients to query multiple data domains relevant to Microsegmentation (e.g., agents, agent groups, versions, connection status, metadata). For supported policy operations, the API also provides a concurrency control token (`policyVersion`) to prevent concurrent administrators from overwriting one another’s changes. To learn more, see [Microsegmentation API GraphQL Schema Reference](https://help.zscaler.com/legacy-apis/microsegmentation-api-graphql-schema-reference).

### Prerequisites

To use the Microsegmentation API, ensure the following:

- [Create an API client](https://help.zscaler.com/zidentity/adding-api-client) with the appropriate role that can access the Microsegmentation APIs.
- Enable and provision [Microsegmentation](https://help.zscaler.com/zpa/what-is-microsegmentation) in your Private Access (ZPA) tenant.

### Endpoints

Use the following endpoint URL based on your cloud environment:

- **Production**: `https://api.zsapi.net/zms/graphql`
- **Beta**: `https://api.beta.zsapi.net/zms/graphql`

### Setting Up Authentication in Postman

Zscaler recommends referring to the [Postman GraphQL Request Guide](https://learning.postman.com/docs/sending-requests/graphql/graphql-client-interface/) before making GraphQL requests.

To configure authentication for the Microsegmentation API:

1. In Postman, select **New** > **GraphQL** to open a request in a new tab. In the Postman desktop app, you can also select ⌘+N or Ctrl+N, then select **GraphQL.**
2. Paste the appropriate **OneAPI API Endpoint** (see Endpoints) in the **URL** field.
3. Select the **Authorization** tab.
  1. **Auth Type**: Select **OAuth 2.0**.
  2. **Add authorization data to**: Select **Request Headers**.
  3. Under **Configure New Token**, enter token details:
    1. **Token Name**: Enter any name for the token.
    2. **Grant Type**: Select **Client Credentials** from the drop-down menu.
    3. **Access Token URL**: Enter the Authentication Service access token URL, `<Authentication Service tenant domain>``/oauth2/v1/token`. For example, `https://acme.zsloginbeta.net/oauth2/v1/token`
    4. **Client ID**: Enter the Client ID from API client creation.
    5. **Client Secret**: Enter the Client Secret from API client creation.
    6. **Scope**: Enter the multiple scopes of access separated by a space.
    7. **Client Authentication**: Send as Basic Auth in header or Send client credentials in body.
  4. From the **Advanced** drop-down menu, add an audience key for the token request:
    1. **Key**: Select **audience**.
    2. **Value**: Enter `https://api.zscaler.com`.
    3. **Send in**: Select **Request Body**.
  5. Click **Get New Access Token** to verify that the setup was successful.

If you successfully retrieve an access token, authentication with Authentication Service has been set up correctly.

### Obtaining the API Schema

The GraphQL API schema is generally self-documenting and can be loaded into your GraphQL client to enable query validation.

#### Using Postman Introspection (Recommended)

The preferred method is to use the built-in introspection feature within the Postman client to retrieve the schema, as it automatically uses the preconfigured authentication credentials.

After you have configured the endpoint URL and authentication as described in the Setting Up Authentication in Postman section, Postman can use these credentials to automatically fetch the schema.

To obtain the schema using introspection:

1. In your Postman GraphQL request, select the **Schema** tab.
2. Select the option to **Use GraphQL Introspection**.

Postman loads the schema in the schema explorer and enables query auto-completion.

#### Alternative Method

Alternatively, you can fetch or download the schema directly.

These methods require a valid authorization header in the request. Otherwise, the request fails with a `403 Forbidden` error.

To get the schema manually, use any of the following methods:

- Fetch the schema with a GET request: [`https://api.zsapi.net/zms/graphql/supergraph-schema`](https://api.zsapi.net/zms/graphql/supergraph-schema)
- Download the schema to your local system: `https://api.zsapi.net/zms/graphql/supergraph-schema?download=true`

After obtaining the schema, import it into a GraphQL client such as [Postman](https://learning.postman.com/docs/sending-requests/graphql/graphql-client-interface/) or [Insomnia](https://konghq.com/blog/engineering/insomnia-graphql#:~:text=Working%20With%20Insomnia%20GraphQL) to explore the API. This populates the schema explorer of the GraphQL client, allowing you to easily build and validate queries.

### Setting Up the User-Agent Header

You are required to set the User-Agent header in this format:

`PartnerName/AppName/Version (Device; OS Version) Region=COUNTRY`

For example, `ACME/acme-insights-app/1.0.1 (iPhone; iOS 15.4) Region=US`

### Creating GraphQL Queries Examples

After importing the schema, you can build queries. Postman allows you to create a GraphQL query visually by selecting the checkboxes and providing appropriate values in the text inputs, as well as selecting fields to be present in the response.

#### Example: Creating a Simple Query

To create a query for fetching page 2 of agent group results with up to 10 records per page, for customer ID `97531` that matches the search term `doc`, ordered by `createdDate` in ascending order with the group description, admin region, and admin status:

1. Select **agentGroups**.
2. Set the following argument values in the query:
  - customerId: `97531`
  - page: `2`
  - pageSize: `10`
  - search: `doc`
  - sort: `createdDate`
  - sortDir: `ASC`
3. GraphQL allows selecting the exact fields that should be part of the response. Select an entry and the fields that must be part of the entry. For example, select **description**, **adminRegion**, and **adminStatus**.
4. Limit the number of returned nodes using **pageSize** and **page**.
5. Click **Query** next to the URL field to make the request and fetch the response, which appears in the **Response** tab.

See image.

#### Example: Creating a Multi-Domain Query

Paste the following snippet into the panel on the right on the **Query** tab. The request contains multiple queries from `agentGroups`, `agentVersionStatistics`, `agents`, and `policyRules` in a single request.

- Sample multi-domain query format

Click **Query** at the top-right of the query panel to make a request. The response appears in the **Response** panel. Click **Response** to view it.

See image.

### Managing Policy Mutations with Optimistic Concurrency Control

When multiple administrators edit the same customer's Microsegmentation policy configuration concurrently, saves based on stale data can overwrite another administrator's changes. To prevent lost updates, the Microsegmentation API supports optimistic concurrency control using a shared customer-level `policyVersion` token across policy rules, perimeter policy rules, resource groups with perimeters, and recommended policies.

#### Key Principles

To prevent lost updates when modifying policies via the API, the following four-step workflow is implemented:

- 1. Read the Current Policy Version
- 2. Store the `policyVersion`
- 3. Perform the Mutation with `policyVersion`
- 4. Handle Conflicts

#### Best Practices

1. **Always include**`**policyVersion**`**in mutations:** When optimistic concurrency control is enabled for your tenant, mutations without `policyVersion` are rejected with a `400 Bad Request` error.
2. **Use the latest**`**policyVersion**`**:** Always pass the `policyVersion` from the most recent read or mutation operation rather than a cached value.
3. **Update**`**policyVersion**`**after successful mutations:** Use the updated `policyVersion` returned by a successful mutation for subsequent operations, or re-fetch the list and store the new `policyVersion`.
4. **Share a single version for bulk operations:** When calling `managePolicies`, the entire bulk operation uses a single `policyVersion`token.
5. **Handle conflicts:** Implement refresh-and-retry logic when a client receives a `409 Conflict` error.

Query the relevant policy, perimeter policy, recommended policy, or resource group endpoint and include `policyVersion` in the selection set.

**Example Query** (`GetPolicyRules`):

```
query GetPolicyRules($customerId: ID!) {
  policyRules(customerId: $customerId) {
    nodes {
      id
      name
      action
      priority
    }
    pageInfo {
      hasNextPage
      hasPreviousPage
    }
    policyVersion
  }
}
```

**Variables**:

```
{
  "customerId": "12345"
}
```

**Response**:

```
{
  "data": {
    "policyRules": {
      "nodes": [
        {
          "id": "rule-1",
          "name": "Allow HTTPS",
          "action": "ALLOW",
          "priority": 100
        }
      ],
      "pageInfo": {
        "hasNextPage": false,
        "hasPreviousPage": false
      },
      "policyVersion": "42"
    }
  }
}
```

Extract and store the `policyVersion` value (e.g., `"42"`) from the read response.

Include the stored `policyVersion` token in the mutation request, and capture the incremented `policyVersion` returned in the response.

**Example Mutation** (`PolicyRuleUpdate`):

```
mutation PolicyRuleUpdate(
  $customerId: ID!,
  $id: String!,
  $policyRuleUpdateInput: PolicyRuleUpdateInput!,
  $policyVersion: String
) {
  policyRuleUpdate(
    customerId: $customerId
    id: $id
    policyRuleUpdateInput: $policyRuleUpdateInput
    policyVersion: $policyVersion
  ) {
    policyRule {
      id
      name
      action
      priority
    }
    policyVersion
  }
}
```

**Example Request**:

```
mutation UpdatePolicyRule {
  policyRuleUpdate(
    customerId: "12345"
    id: "rule-1"
    policyRuleUpdateInput: {
      name: "Allow HTTPS (Updated)"
      priority: 150
    }
    policyVersion: "42"
  ) {
    policyRule {
      id
      name
      priority
    }
    policyVersion
  }
}
```

**Response (Success)**:

```
{
  "data": {
    "policyRuleUpdate": {
      "policyRule": {
        "id": "rule-1",
        "name": "Allow HTTPS (Updated)",
        "priority": 150
      },
      "policyVersion": "43"
    }
  }
}
```

If the client receives a `409 Conflict` error, another administrator or session has modified the customer's policy configuration since the last read. To learn more, see [Microsegmentation API GraphQL Schema Reference](https://help.zscaler.com/legacy-apis/microsegmentation-api-graphql-schema-reference#error).

To recover from the conflict, perform the following steps:

1. Re-fetch the current data (see 1. Read the Current Policy Version).
2. Update the local state with the latest `policyVersion`.
3. Re-apply the changes to the refreshed data.
4. Retry the mutation (see 3. Perform the Mutation with `policyVersion`) using the refreshed `policyVersion`.

```
query AgentGroups {
  agentGroups(customerId: "97531", page: 1, pageSize: 10) {
    nodes {
      id

      adminStatus
      adminVPC
      agentCount
    }
  }
  agentVersionStatistics(customerId: "97531") {
    agentVersions {
      version
    }
  }
  agents(customerId: "97531", page: 1, pageSize: 10) {
    nodes {
      id

      agentGroupName
      agentGroupAdminStatus
    }
  }
  policyRules(customerId: "97531") {
    nodes {
      id

      action
      creationTime
      appZoneScopes {
        appZoneName
      }
    }
    policyVersion

  }
}
```

[Image: Postman showing the GraphQL Query for AgentGroups with nodes and pageInfo.]

[Image: Postman showing the GraphQL Query for AgentGroups with nodes and pageInfo.]
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/version-profiles","lastmod":"2026-07-30T17:28Z","nid":"1485271"} -->
## Version Profiles

- Source: https://help.zscaler.com/legacy-apis/version-profiles
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZPA API > API Developer & Reference Guide > Reference Guide > Version Profiles
- Last modified: 2026-07-30T17:28Z

To access detailed ZPA API documentation, including references and use cases, refer to the [Zscaler Help Portal](/zpa/about-zpa-api).

### `GET /mgmtconfig/v1/admin/customers/{customerId}/versionProfile`

Gets the version profile for the specified customer.

- Operation ID: `getAssociatedVersionProfileByCustomerId`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `PUT /mgmtconfig/v1/admin/customers/{customerId}/versionProfiles/{versionProfileId}`

Updates the version profile for the specified customer.

- Operation ID: `updateVersionProfileForCustomer`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |
| `versionProfileId` | path | yes | integer(int64) | The ID of the version profile. |

**Request body:** `application/json` → UpdateCustomerVersionProfileDto

**Responses:**

| Code | Description |
| --- | --- |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `GET /mgmtconfig/v1/admin/customers/{customerId}/visible/versionProfiles`

Gets all visible version profiles for the specified customer.

- Operation ID: `getAllVersionProfilesVisibileByCustomerId`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |
| `search` | query | no | string | The search string used to support search by features and fields for the API. |
| `page` | query | no | integer(int32) | Specifies the page number. |
| `pagesize` | query | no | integer(int32) | Specifies the page size. If not provided, the default page size is 20. The maximum page size is 500. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### Schemas

**`VersionProfileDto`**

| Property | Type | Required |
| --- | --- | --- |
| `enabled` | boolean | no |
| `id` | integer(int64) | no |
| `name` | string | no |
| `selectedUpgradePriority` | string (enum: WEEK, DAY, FORCE_NOW, NOW) | no |
| `upgradePriorities` | array<string (enum: WEEK, DAY, FORCE_NOW, NOW)> | no |
| `upgradePriority` | string (enum: WEEK, DAY, FORCE_NOW, NOW) | no |
| `versionDetails` | array<VersionDTO> | no |
| `visibilityScope` | string (enum: ALL, NONE, CUSTOM) | no |

**`ZPathAPIError`**

| Property | Type | Required |
| --- | --- | --- |
| `reason` | string | no |
| `id` | string | no |
| `params` | array<object> | no |
| `hostname` | string | no |

**`UpdateCustomerVersionProfileDto`**

| Property | Type | Required |
| --- | --- | --- |
| `removeOverrideFlag` | boolean | no |
| `selectedUpgradePriority` | string (enum: WEEK, DAY, FORCE_NOW, NOW) | no |

**`PageListVersionProfile`**

| Property | Type | Required |
| --- | --- | --- |
| `totalPages` | integer(int32) | no |
| `currentCount` | integer(int64) | no |
| `totalCount` | integer(int64) | no |
| `list` | array<VersionProfile> | no |

**`VersionDTO`**

| Property | Type | Required |
| --- | --- | --- |
| `latestPlatform` | string | no |
| `role` | string | no |
| `version` | The version. | no |

**`VersionProfile`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `name` | string | yes |
| `description` | string | no |
| `upgradePriority` | string (enum: WEEK, DAY, FORCE_NOW, NOW) | yes |
| `visibilityScope` | string (enum: ALL, NONE, CUSTOM) | no |
| `versions` | array<Version> | no |
| `customScopeCustomerIds` | array<CustomerIdNameDTO> | no |
| `customScopeRequestCustomerIds` | CustomScopeRequestCustomerIds | no |
| `numberOfAssistants` | integer(int64) | no |
| `numberOfPrivateBrokers` | integer(int64) | no |
| `numberOfUpdatedAssistants` | integer(int64) | no |
| `numberOfUpdatedPrivateBrokers` | integer(int64) | no |
| `numberOfSiteControllers` | integer(int64) | no |
| `numberOfUpdatedSiteControllers` | integer(int64) | no |
| `numberOfCustomers` | integer(int64) | no |
| `customerId` | integer(int64) | no |

**`Version`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `version_profile_gid` | integer(int64) | yes |
| `role` | string | yes |
| `platform` | string | yes |
| `version` | string | yes |
| `restartAfterUptimeInDays` | integer(int32) | no |
| `upgradeOrder` | integer(int32) | no |
| `upgradeWithoutRestart` | boolean | no |
| `customerId` | integer(int64) | no |

**`CustomerIdNameDTO`**

| Property | Type | Required |
| --- | --- | --- |
| `customerId` | integer(int64) | no |
| `name` | string | no |
| `excludeConstellation` | boolean | no |
| `isPartner` | boolean | no |

**`CustomScopeRequestCustomerIds`**

| Property | Type | Required |
| --- | --- | --- |
| `addCustomerIds` | array<integer(int64)> | no |
| `deleteCustomerIds` | array<integer(int64)> | no |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/votiro-cdr","lastmod":"2026-07-09T07:06Z","nid":"1540761"} -->
## Votiro CDR

- Source: https://help.zscaler.com/legacy-apis/votiro-cdr
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZIA API > API Developer & Reference Guide > Reference Guide > Votiro CDR
- Last modified: 2026-07-09T07:06Z

API Reference Guide for the ZIA Cloud Service and Sandbox Submission APIs

### `GET /isolationVotiroCdr/policies`

**Retrieves Votiro CDR policies configured for a tenant. To learn more, see <a href="/zscaler-technology-partners/zscaler-and-votiro-deployment-guide" target="_blank">Zscaler and Votiro Deployment Guide</a>.**

- Operation ID: `IsolationVotiroCdrResource_getVotiroCdrPolicyList`

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `GET /isolationVotiroCdr/tokenConfig`

Retrieves the Votiro CDR authentication credentials. To learn more, see

[Understanding Votiro Integration for Zero Trust Browser](https://help.zscaler.com/zscaler-technology-partners/understanding-votiro-integration-zero-trust-browser)

.

- Operation ID: `IsolationVotiroCdrResource_getVotiroTokenConfig`

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `PUT /isolationVotiroCdr/tokenConfig`

Configures or updates the Votiro CDR authentication credentials. To learn more, see

**Votiro CDR Integration**

on

[Creating Isolation Profiles for ZIA](https://help.zscaler.com/zero-trust-browser/creating-isolation-profiles-zia)

.

- Operation ID: `IsolationVotiroCdrResource_updateVotiroTokenConfig`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `action` | query | no | object | Updates either the **token** or **hostname**. When you set the **token** or **hostname**, only the respective field in the **VotiroCdrTokenConfig** is updated. |
| `body` | body | no | VotiroCdrTokenConfig | Votiro CDR token configuration details |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |

### `DELETE /isolationVotiroCdr/tokenConfig`

Deletes the Votiro CDR authentication credentials

- Operation ID: `IsolationVotiroCdrResource_deleteVotiroTokenConfig`

**Responses:**

| Code | Description |
| --- | --- |
| default | successful operation |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/vpn-access-policy-rule-management","lastmod":"2026-12-02T15:41Z","nid":"1547406"} -->
## VPN Access Policy Rule Management

- Source: https://help.zscaler.com/legacy-apis/vpn-access-policy-rule-management
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZPA API > API Developer & Reference Guide > Reference Guide > VPN Access Policy Rule Management
- Last modified: 2026-12-02T15:41Z

To access detailed ZPA API documentation, including references and use cases, refer to the [Zscaler Help Portal](/zpa/about-zpa-api).

### `GET /mgmtconfig/v1/admin/customers/{customerId}/np/policySet/rules/policyType/{policyType}`

Gets a paginated list of VPN access rules for the specified policy type.

- Operation ID: `getPolicyRulesByPage`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `policyType` | path | yes | string | Specifies the policy type. The supported value is `ZPE_VPN_ACCESS_POLICY`. |
| `search` | query | no | string | The search string used to support search by features and fields for the API. |
| `page` | query | no | integer(int32) | Specifies the page number. |
| `pagesize` | query | no | integer(int32) | Specifies the page size. If not provided, the default page size is 20. The max page size is 500. |
| `includeInlineRules` | query | no | boolean | When set to true, inline-created client state policy rules (i.e., rules that are auto-generated by the VPN access policy rule API with names matching '{customerId}_inline_policy_*') are included. When set to false, these rules are excluded. This field is set to false by default. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `PUT /mgmtconfig/v1/admin/customers/{customerId}/firewallSettings/apply`

Applies an existing VPN access policy rule and the IP address object for the specified customer.

- Operation ID: `applyVpnAccessPolicy`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 204 | Rule Version updated successfully. |
| 400 | Bad Request - This error can occur if no VPN access policy rules exists for the customer to apply. |
| 401 | Unauthorized - The user is not authenticated. |
| 403 | Forbidden - The user does not have permission to apply changes. |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `GET /mgmtconfig/v1/admin/customers/{customerId}/np/policySet/{policySetId}/rule/{ruleId}`

Gets details of the VPN access policy rule for the specified ID.

- Operation ID: `getRuleInPolicySet`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `policySetId` | path | yes | integer(int64) | The unique identifier of the policy set. |
| `ruleId` | path | yes | integer(int64) | The unique identifier of a rule in a policy. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `PUT /mgmtconfig/v1/admin/customers/{customerId}/np/policySet/{policySetId}/rule/{ruleId}`

Updates the VPN access policy rule for the specified ID.

- Operation ID: `updateRuleToPolicySet`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `policySetId` | path | yes | integer(int64) | The unique identifier of the policy set. |
| `ruleId` | path | yes | integer(int64) | The unique identifier of a rule in a policy. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Request body:** `application/json` → PolicyRuleResource

**Responses:**

| Code | Description |
| --- | --- |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `DELETE /mgmtconfig/v1/admin/customers/{customerId}/np/policySet/{policySetId}/rule/{ruleId}`

Deletes the VPN access policy rule for the specified ID.

- Operation ID: `deleteRuleInPolicySet`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `policySetId` | path | yes | integer(int64) | The unique identifier of the policy set. |
| `ruleId` | path | yes | integer(int64) | The unique identifier of a rule in a policy. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `POST /mgmtconfig/v1/admin/customers/{customerId}/np/policySet/{policySetId}/rule`

Adds a new VPN access policy rule for the specified policy set.

- Operation ID: `addRuleToPolicySet`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `policySetId` | path | yes | integer(int64) | The unique identifier of the policy set. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Request body:** `application/json` → PolicyRuleResource

**Responses:**

| Code | Description |
| --- | --- |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `GET /mgmtconfig/v1/admin/customers/{customerId}/np/policySet/policyType/{policyType}`

Gets details of the policy set for the specified policy type.

- Operation ID: `getPolicySetByPolicyType`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `policyType` | path | yes | string | Specifies the policy type. The supported value is `ZPE_VPN_ACCESS_POLICY`. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `POST /mgmtconfig/v1/admin/customers/{customerId}/np/firewall/policy/rules`

**Create Firewall Policy**

Creates a new VPN access policy rule for the specified customer.

- Operation ID: `createVpnAccessPolicy`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Request body:** `application/json` → NpFirewallPolicyRuleDto

**Responses:**

| Code | Description |
| --- | --- |
| 201 | Policy rule created successfully. |
| 400 | Invalid request body provided. |
| 401 | Unauthorized - The user is not authenticated. |
| 403 | Forbidden - The user does not have permission to create this resource. |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict - A policy rule with the same name already exists. |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `GET /mgmtconfig/v1/admin/customers/{customerId}/np/firewall/policy/rules/{ruleId}`

Gets details of a VPN access policy rule for the specified ID.

- Operation ID: `getVpnAccessPolicyById`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `ruleId` | path | yes | integer(int64) | The unique identifier of the policy rule. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successfully retrieved the policy rule. |
| 400 | Bad Request |
| 401 | Unauthorized - The user is not authenticated. |
| 403 | Forbidden - The user does not have permission to access this resource. |
| 404 | Not Found - A policy rule with the specified ID does not exist. |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `PUT /mgmtconfig/v1/admin/customers/{customerId}/np/firewall/policy/rules/{ruleId}`

Updates an existing VPN access policy rule for the specified ID.

- Operation ID: `updateVpnAccessPolicy`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `ruleId` | path | yes | integer(int64) | The unique identifier of the policy rule. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Request body:** `application/json` → NpFirewallPolicyRuleDto

**Responses:**

| Code | Description |
| --- | --- |
| 204 | Policy rule updated successfully. |
| 400 | Invalid request body provided. |
| 401 | Unauthorized - The user is not authenticated. |
| 403 | Forbidden - The user does not have permission to update this resource. |
| 404 | Not Found - A policy rule with the specified ID does not exist. |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `DELETE /mgmtconfig/v1/admin/customers/{customerId}/np/firewall/policy/rules/{ruleId}`

Deletes a VPN access policy rule for the specified ID.

- Operation ID: `deleteVpnAccessPolicy`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `ruleId` | path | yes | integer(int64) | The unique identifier of the policy rule. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 204 | Policy rule deleted successfully. |
| 400 | Bad Request |
| 401 | Unauthorized - The user is not authenticated. |
| 403 | Forbidden - The user does not have permission to delete this resource. |
| 404 | Not Found - A policy rule with the specified ID does not exist. |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `PUT /mgmtconfig/v1/admin/customers/{customerId}/np/firewall/policy/rules/{ruleId}/reorder/{newOrder}`

Reorders a VPN access policy rule for the specified ID.

- Operation ID: `reorderSingleVpnAccessPolicy`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `ruleId` | path | yes | integer(int64) | The unique identifier of the rule. |
| `newOrder` | path | yes | integer(int32) | The new order of the rule. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Policy rule reordered successfully. |
| 400 | Invalid rule ID or new order provided. |
| 401 | Unauthorized - The user is not authenticated. |
| 403 | Forbidden - The user does not have permission to reorder policies. |
| 404 | Not Found - A policy rule with the specified ID does not exist. |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### Schemas

**`PageListPolicyRule`**

| Property | Type | Required |
| --- | --- | --- |
| `totalPages` | integer(int32) | no |
| `currentCount` | integer(int64) | no |
| `totalCount` | integer(int64) | no |
| `list` | array<PolicyRule> | no |

**`ZPathAPIError`**

| Property | Type | Required |
| --- | --- | --- |
| `reason` | string | no |
| `id` | string | no |
| `params` | array<object> | no |
| `hostname` | string | no |

**`PolicyRule`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `name` | string | yes |
| `microtenantId` | integer(int64) | no |
| `microtenantName` | string | no |
| `description` | string | no |
| `ruleOrder` | integer(int32) | no |
| `priority` | integer(int32) | no |
| `policyType` | integer(int32) | yes |
| `operator` | string (enum: AND, OR) | yes |
| `actionId` | integer(int64) | no |
| `action` | string (enum: ALLOW, DENY, LOG, RE_AUTH, NEVER, BYPASS, INTERCEPT, NO_DOWNLOAD) | yes |
| `reauthTimeout` | integer(int32) | no |
| `reauthIdleTimeout` | integer(int32) | no |
| `customMsg` | string | no |
| `disabled` | integer(int32) | no |
| `serviceEdgeGroups` | array<ServiceEdgeGroup> | no |
| `appConnectorGroups` | array<AppConnectorGroup> | no |
| `credential` | NameIdDto | no |
| `credentialPool` | NameIdDto | no |
| `zpnIsolationProfileId` | integer(int64) | no |
| `zpnInspectionProfileId` | integer(int64) | no |
| `postActionTypes` | array<string> | no |
| `postActions` | object | no |
| `zpnInspectionProfileName` | string | no |
| `extranetDTO` | ExtranetDTO | no |
| `extranetEnabled` | boolean | no |
| `inconsistentConfigDetails` | InconsistentConfigDetails | no |
| `policySetId` | integer(int64) | no |
| `privilegedCapabilities` | PrivilegedCapabilities | no |
| `privilegedPortalCapabilities` | PrivilegedPortalCapabilities | no |
| `conditions` | array<ConditionSet> | no |
| `appServerGroups` | array<AppServerGroup> | no |
| `defaultRule` | boolean | no |
| `defaultRuleName` | string | no |

**`PolicyRuleResource`**

| Property | Type | Required |
| --- | --- | --- |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | string | no |
| `id` | string | no |
| `microtenantId` | integer(int64) | no |
| `microtenantName` | string | no |
| `action` | string (enum: ALLOW, DENY, LOG, RE_AUTH, NEVER, BYPASS, INTERCEPT, NO_DOWNLOAD) | yes |
| `appServerGroups` | array<AppServerGroupResource> | no |
| `serviceEdgeGroups` | array<ServiceEdgeGroupResource> | no |
| `appConnectorGroups` | array<AppConnectorGroupResource> | no |
| `conditions` | array<ConditionSetResource> | no |
| `extranetEnabled` | boolean | no |
| `extranetDTO` | ExtranetDTO | no |
| `customMsg` | string | no |
| `description` | string | no |
| `reauthTimeout` | integer(int32) | no |
| `reauthIdleTimeout` | integer(int32) | no |
| `version` | integer(int64) | no |
| `disabled` | integer(int32) | no |
| `name` | string | yes |
| `policySetId` | integer(int64) | no |
| `ruleOrder` | integer(int32) | no |
| `zpnIsolationProfileId` | integer(int64) | no |
| `priority` | integer(int32) | no |
| `operator` | string (enum: AND, OR) | no |
| `policyType` | integer(int32) | no |
| `actionId` | integer(int64) | no |
| `zpnInspectionProfileId` | integer(int64) | no |
| `zpnInspectionProfileName` | string | no |
| `credential` | NameIdDto | no |
| `credentialPool` | NameIdDto | no |
| `privilegedCapabilities` | PrivilegedCapabilitiesResource | no |
| `privilegedPortalCapabilities` | PrivilegedPortalCapabilitiesResource | no |
| `postActions` | object | no |

**`NpPolicySet`**

| Property | Type | Required |
| --- | --- | --- |
| `creationTime` | integer(int32) | no |
| `description` | string | no |
| `enabled` | integer(int32) | no |
| `globalSet` | integer(int32) | no |
| `id` | integer(int64) | no |
| `modifiedBy` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `name` | string | yes |
| `nameWithoutTrim` | string | no |
| `ruleIds` | array<integer(int64)> | no |
| `microtenantId` | integer(int64) | no |
| `microtenantName` | string | no |
| `sorted` | boolean | no |
| `version` | integer(int64) | no |

**`NpFirewallPolicyRuleDto`**

| Property | Type | Required |
| --- | --- | --- |
| `action` | string | yes |
| `destinationCidrs` | array<string(ip-address or cidr)> | no |
| `destinationClientStateRules` | array<NpClientStateRuleRefDto> | no |
| `destinationDccpPorts` | array<integer(int32)> | no |
| `destinationIpRanges` | array<string(ip-address)> | no |
| `destinationNetworkGroupIds` | array<integer(int64)> | no |
| `destinationSctpPorts` | array<integer(int32)> | no |
| `destinationTcpPorts` | array<integer(int32)> | no |
| `destinationUdpPorts` | array<integer(int32)> | no |
| `destinationUdplitePorts` | array<integer(int32)> | no |
| `enabled` | boolean | no |
| `name` | string | yes |
| `protocols` | array<integer(int32)> | no |
| `sourceCidrs` | array<string(ip-address or cidr)> | no |
| `sourceClientStateRules` | array<NpClientStateRuleRefDto> | no |
| `sourceDccpPorts` | array<integer(int32)> | no |
| `sourceIpRanges` | array<string(ip-address)> | no |
| `sourceNetworkGroupIds` | array<integer(int64)> | no |
| `sourceSctpPorts` | array<integer(int32)> | no |
| `sourceTcpPorts` | array<integer(int32)> | no |
| `sourceUdpPorts` | array<integer(int32)> | no |
| `sourceUdplitePorts` | array<integer(int32)> | no |

**`NpFirewallPolicyRuleView`**

| Property | Type | Required |
| --- | --- | --- |
| `action` | string | no |
| `creationTime` | integer(int32) | no |
| `customerId` | integer(int64) | yes |
| `destinationCidrs` | array<string(ip-address or cidr)> | no |
| `destinationClientStateRules` | array<NpClientStateRuleView> | no |
| `destinationDccpPorts` | array<integer(int32)> | no |
| `destinationIpRanges` | array<string(ip-address)> | no |
| `destinationNetworkGroups` | array<NpNetworkGroupView> | no |
| `destinationSctpPorts` | array<integer(int32)> | no |
| `destinationTcpPorts` | array<integer(int32)> | no |
| `destinationUdpPorts` | array<integer(int32)> | no |
| `destinationUdplitePorts` | array<integer(int32)> | no |
| `enabled` | boolean | no |
| `id` | integer(int64) | no |
| `isDeleted` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `name` | string | no |
| `protocols` | array<integer(int32)> | no |
| `ruleOrder` | integer(int32) | no |
| `microtenantId` | integer(int64) | no |
| `sourceCidrs` | array<string(ip-address or cidr)> | no |
| `sourceClientStateRules` | array<NpClientStateRuleView> | no |
| `sourceDccpPorts` | array<integer(int32)> | no |
| `sourceIpRanges` | array<string(ip-address)> | no |
| `sourceNetworkGroups` | array<NpNetworkGroupView> | no |
| `sourceSctpPorts` | array<integer(int32)> | no |
| `sourceTcpPorts` | array<integer(int32)> | no |
| `sourceUdpPorts` | array<integer(int32)> | no |
| `sourceUdplitePorts` | array<integer(int32)> | no |

**`ServiceEdgeGroup`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `name` | string | yes |
| `microtenantId` | integer(int64) | no |
| `microtenantName` | string | no |
| `enabled` | boolean | no |
| `description` | string | no |
| `geoLocationId` | integer(int64) | no |
| `versionProfileId` | integer(int64) | no |
| `overrideVersionProfile` | boolean | no |
| `siteId` | string | no |
| `versionProfileName` | string | no |
| `upgradePriority` | string (enum: WEEK, DAY, FORCE_NOW, NOW) | no |
| `versionProfileVisibilityScope` | string (enum: ALL, NONE, CUSTOM) | no |
| `upgradeTimeInSecs` | string | no |
| `upgradeDay` | string | no |
| `siteName` | string | no |
| `isPublic` | string | no |
| `location` | string | no |
| `serviceEdges` | array<ServiceEdge> | no |
| `latitude` | string | no |
| `city` | string | no |
| `longitude` | string | no |
| `cityCountry` | string | no |
| `countryCode` | string | no |
| `useInDrMode` | boolean | no |
| `graceDistanceEnabled` | boolean | no |
| `graceDistanceValue` | number(double) | no |
| `graceDistanceValueUnit` | string (enum: MILES, KMS) | no |
| `trustedNetworks` | array<TrustedNetwork> | no |
| `altCloud` | string | no |

**`ServiceEdge`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `name` | string | yes |
| `microtenantId` | integer(int64) | no |
| `microtenantName` | string | no |
| `description` | string | no |
| `fingerprint` | string | no |
| `issuedCertId` | integer(int64) | no |
| `enabled` | boolean | no |
| `ipAcl` | array<string> | no |
| `listenIps` | array<string> | no |
| `publishIps` | array<string> | no |
| `publishIpv6` | boolean | no |
| `privateBrokerVersion` | PrivateBrokerVersion | no |
| `provisioningKeyId` | integer(int64) | no |
| `provisioningKeyName` | string | no |
| `serviceEdgeGroupId` | string | no |
| `serviceEdgeGroupName` | string | no |
| `enrollmentCert` | object | no |
| `latitude` | string | no |
| `longitude` | string | no |
| `location` | string | no |
| `expectedVersion` | string | no |
| `currentVersion` | string | no |
| `previousVersion` | string | no |
| `lastUpgradeTime` | integer(int64) | no |
| `expectedUpgradeTime` | integer(int64) | no |
| `upgradeStatus` | string (enum: COMPLETE, IN_PROGRESS, FAILED, UNKNOWN, RESTARTING, PARTIAL_FAILURE, REMOVAL_IN_PROGRESS) | no |
| `controlChannelStatus` | string (enum: UNKNOWN, ZPN_STATUS_AUTHENTICATED, ZPN_STATUS_DISCONNECTED) | no |
| `upgradeAttempt` | integer(int32) | no |
| `ctrlBrokerName` | string | no |
| `lastBrokerConnectTime` | integer(int64) | no |
| `lastBrokerConnectTimeDuration` | string | no |
| `lastBrokerDisconnectTime` | integer(int64) | no |
| `lastBrokerDisconnectTimeDuration` | string | no |
| `privateIp` | string | no |
| `publicIp` | string | no |
| `platform` | string | no |
| `runtimeOS` | string | no |
| `applicationStartTime` | integer(int64) | no |
| `sargeVersion` | string | no |
| `platformDetail` | string | no |
| `zpnSubModuleUpgradeList` | array<ZpnSubModuleUpgrade> | no |

**`PrivateBrokerVersion`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `expectedVersion` | string | no |
| `currentVersion` | string | no |
| `systemStartTime` | integer(int64) | no |
| `applicationStartTime` | integer(int64) | no |
| `lastConnectTime` | integer(int64) | no |
| `lastDisconnectTime` | integer(int64) | no |
| `platform` | string | no |
| `runtimeOS` | string | no |
| `brokerId` | integer(int64) | no |
| `serviceEdgeGroupId` | integer(int64) | no |
| `restartTimeInSec` | integer(int64) | no |
| `upgradeStatus` | string (enum: COMPLETE, IN_PROGRESS, FAILED, UNKNOWN, RESTARTING, PARTIAL_FAILURE, REMOVAL_IN_PROGRESS) | no |
| `ctrlChannelStatus` | string (enum: UNKNOWN, ZPN_STATUS_AUTHENTICATED, ZPN_STATUS_DISCONNECTED) | no |
| `privateIp` | string | no |
| `publicIp` | string | no |
| `loneWarrior` | boolean | no |
| `tunnelId` | string | no |
| `previousVersion` | string | no |
| `lastUpgradedTime` | integer(int64) | no |
| `restartInstructions` | string (enum: DELETE, FLUSHDB) | no |
| `upgradeAttempt` | integer(int32) | no |
| `disableAutoUpdate` | boolean | no |
| `sargeVersion` | string | no |
| `zpnSubModuleUpgrade` | array<ZpnSubModuleUpgrade> | no |
| `platformDetail` | string | no |
| `upgradeNowOnce` | boolean | no |

**`ZpnSubModuleUpgrade`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `entityGid` | integer(int64) | yes |
| `entityType` | string (enum: ASSISTANT, PRIVATE_BROKER, MMDB_GEOIP, MMDB_ISP, GUACD, SITE_CONTROLLER) | no |
| `role` | string (enum: ASSISTANT, PRIVATE_BROKER, MMDB_GEOIP, MMDB_ISP, GUACD, SITE_CONTROLLER) | yes |
| `expectedVersion` | string | no |
| `currentVersion` | string | no |
| `previousVersion` | string | no |
| `upgradeStatus` | string (enum: COMPLETE, IN_PROGRESS, FAILED, UNKNOWN, RESTARTING, PARTIAL_FAILURE, REMOVAL_IN_PROGRESS) | no |
| `upgradeTime` | integer(int64) | no |

**`TrustedNetwork`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `name` | string | yes |
| `networkId` | string | no |
| `zscalerCloud` | string | no |
| `domain` | string | no |
| `masterCustomerId` | string | no |

**`AppConnectorGroup`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `name` | string | yes |
| `microtenantId` | integer(int64) | no |
| `microtenantName` | string | no |
| `enabled` | boolean | no |
| `description` | string | no |
| `geoLocationId` | integer(int64) | no |
| `versionProfileId` | integer(int64) | no |
| `overrideVersionProfile` | boolean | no |
| `siteId` | string | no |
| `versionProfileName` | string | no |
| `upgradePriority` | string (enum: WEEK, DAY, FORCE_NOW, NOW) | no |
| `versionProfileVisibilityScope` | string (enum: ALL, NONE, CUSTOM) | no |
| `upgradeTimeInSecs` | string | no |
| `upgradeDay` | string | no |
| `siteName` | string | no |
| `connectors` | array<Connector> | no |
| `location` | string | no |
| `latitude` | string | no |
| `city` | string | no |
| `longitude` | string | no |
| `serverGroups` | array<AppServerGroup> | no |
| `dnsQueryType` | string (enum: IPV4_IPV6, IPV4, IPV6) | no |
| `cityCountry` | string | no |
| `countryCode` | string | no |
| `tcpQuickAckApp` | boolean | no |
| `tcpQuickAckAssistant` | boolean | no |
| `tcpQuickAckReadAssistant` | boolean | no |
| `ipAcl` | array<string> | no |
| `praEnabled` | boolean | no |
| `useInDrMode` | boolean | no |
| `connectorGroupType` | string (enum: APP, NP) | no |
| `dcHostingInfo` | string | no |
| `wafDisabled` | boolean | no |
| `npAssistantGroup` | NPAssistantGroup | no |
| `lssAppConnectorGroup` | boolean | no |

**`Connector`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `name` | string | yes |
| `microtenantId` | integer(int64) | no |
| `microtenantName` | string | no |
| `description` | string | no |
| `fingerprint` | string | no |
| `issuedCertId` | integer(int64) | no |
| `enabled` | boolean | no |
| `ipAcl` | array<string> | no |
| `provisioningKeyId` | integer(int64) | no |
| `connectorType` | string (enum: APP, NP) | no |
| `provisioningKeyName` | string | no |
| `enrollmentCert` | object | no |
| `appConnectorGroupId` | string | no |
| `appConnectorGroupName` | string | no |
| `assistantVersion` | AssistantVersion | no |
| `expectedVersion` | string | no |
| `currentVersion` | string | no |
| `previousVersion` | string | no |
| `lastUpgradeTime` | integer(int64) | no |
| `expectedUpgradeTime` | integer(int64) | no |
| `upgradeStatus` | string (enum: COMPLETE, IN_PROGRESS, FAILED, UNKNOWN, RESTARTING, PARTIAL_FAILURE, REMOVAL_IN_PROGRESS) | no |
| `controlChannelStatus` | string (enum: UNKNOWN, ZPN_STATUS_AUTHENTICATED, ZPN_STATUS_DISCONNECTED) | no |
| `upgradeAttempt` | integer(int32) | no |
| `ctrlBrokerName` | string | no |
| `lastBrokerConnectTime` | integer(int64) | no |
| `lastBrokerConnectTimeDuration` | string | no |
| `sargeVersion` | string | no |
| `lastBrokerDisconnectTime` | integer(int64) | no |
| `lastBrokerDisconnectTimeDuration` | string | no |
| `privateIp` | string | no |
| `publicIp` | string | no |
| `platform` | string | no |
| `runtimeOS` | string | no |
| `applicationStartTime` | integer(int64) | no |
| `latitude` | number(double) | no |
| `longitude` | number(double) | no |
| `location` | string | no |
| `platformDetail` | string | no |
| `zpnSubModuleUpgradeList` | array<ZpnSubModuleUpgrade> | no |
| `npAssistant` | NPAssistant | no |

**`AssistantVersion`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `expectedVersion` | string | no |
| `currentVersion` | string | no |
| `systemStartTime` | integer(int64) | no |
| `applicationStartTime` | integer(int64) | no |
| `lastBrokerConnectTime` | integer(int64) | no |
| `lastBrokerDisconnectTime` | integer(int64) | no |
| `brokerId` | integer(int64) | no |
| `restartTimeInSec` | integer(int64) | no |
| `disableAutoUpdate` | boolean | no |
| `appConnectorGroupId` | integer(int64) | no |
| `platform` | string | no |
| `runtimeOS` | string | no |
| `upgradeStatus` | string (enum: COMPLETE, IN_PROGRESS, FAILED, UNKNOWN, RESTARTING, PARTIAL_FAILURE, REMOVAL_IN_PROGRESS) | no |
| `ctrlChannelStatus` | string (enum: UNKNOWN, ZPN_STATUS_AUTHENTICATED, ZPN_STATUS_DISCONNECTED) | no |
| `latitude` | number(double) | no |
| `longitude` | number(double) | no |
| `privateIp` | string | no |
| `publicIp` | string | no |
| `loneWarrior` | boolean | no |
| `mtunnelId` | string | no |
| `previousVersion` | string | no |
| `lastUpgradedTime` | integer(int64) | no |
| `upgradeNowOnce` | boolean | no |
| `upgradeAttempt` | integer(int32) | no |
| `sargeVersion` | string | no |
| `platformDetail` | string | no |

**`NPAssistant`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `publicKey` | string | no |
| `publicKeyExpiry` | integer(int64) | no |
| `connectorState` | integer(int32) | no |
| `connectorId` | integer(int64) | yes |

**`AppServerGroup`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `name` | string | yes |
| `microtenantId` | integer(int64) | no |
| `microtenantName` | string | no |
| `enabled` | boolean | yes |
| `dynamicDiscovery` | boolean | no |
| `description` | string | no |
| `configSpace` | string (enum: DEFAULT, SIEM) | yes |
| `weight` | integer(int32) | no |
| `passive` | boolean | no |
| `extranetEnabled` | boolean | no |
| `zpnErId` | ZpnExtranetResource | no |

**`ZpnExtranetResource`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `ziaErId` | integer(int64) | yes |
| `ziaErName` | string | yes |
| `ziaCloud` | string | yes |
| `ziaOrgId` | integer(int64) | yes |
| `ziaModifiedTime` | integer(int64) | no |

**`NPAssistantGroup`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `appConnectorGroupId` | integer(int64) | yes |
| `lanSubnets` | array<NpLanSubnet> | no |

**`NpLanSubnet`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `name` | string | yes |
| `description` | string | no |
| `subnet` | string | yes |
| `appConnectorGroupId` | integer(int64) | yes |
| `npDnsNsRecord` | NpDnsNsRecord | no |
| `fqdns` | array<string> | no |
| `npserverips` | array<string> | no |
| `oldAuditString` | string | no |

**`NpDnsNsRecord`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `name` | string | yes |
| `nameserverIps` | array<string> | yes |
| `fqdn` | array<string> | yes |

**`NameIdDto`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `name` | string | no |

**`ExtranetDTO`**

| Property | Type | Required |
| --- | --- | --- |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | string | no |
| `id` | string | no |
| `ziaErName` | string | no |
| `zpnErId` | integer(int64) | yes |
| `locationGroupDTO` | array<LocationGroupDTO> | yes |
| `locationDTO` | array<NameIdDto> | yes |

**`LocationGroupDTO`**

| Property | Type | Required |
| --- | --- | --- |
| `name` | string | no |
| `id` | integer(int64) | yes |
| `ziaLocations` | array<NameIdDto> | no |

**`InconsistentConfigDetails`**

| Property | Type | Required |
| --- | --- | --- |
| `application` | array<InconsistentConfigNameReasonDto> | no |
| `sraApplication` | array<InconsistentConfigNameReasonDto> | no |
| `segmentGroup` | array<InconsistentConfigNameReasonDto> | no |
| `serverGroup` | array<InconsistentConfigNameReasonDto> | no |
| `appConnectorGroup` | array<InconsistentConfigNameReasonDto> | no |
| `baCertificate` | array<InconsistentConfigNameReasonDto> | no |
| `postureProfile` | array<InconsistentConfigNameReasonDto> | no |
| `trustedNetwork` | array<InconsistentConfigNameReasonDto> | no |
| `branchConnectorGroup` | array<InconsistentConfigNameReasonDto> | no |
| `cloudConnectorGroup` | array<InconsistentConfigNameReasonDto> | no |
| `samlAttributes` | array<InconsistentConfigNameReasonDto> | no |
| `scimAttributes` | array<InconsistentConfigNameReasonDto> | no |
| `machineGroup` | array<InconsistentConfigNameReasonDto> | no |
| `idp` | array<InconsistentConfigNameReasonDto> | no |
| `location` | array<InconsistentConfigNameReasonDto> | no |
| `workloadTagGroup` | array<InconsistentConfigNameReasonDto> | no |
| `userPortal` | array<InconsistentConfigNameReasonDto> | no |

**`InconsistentConfigNameReasonDto`**

| Property | Type | Required |
| --- | --- | --- |
| `name` | string | no |
| `reason` | string | no |

**`PrivilegedCapabilities`**

| Property | Type | Required |
| --- | --- | --- |
| `microtenantId` | integer(int64) | no |
| `capabilities` | array<string> | no |

**`PrivilegedPortalCapabilities`**

| Property | Type | Required |
| --- | --- | --- |
| `microtenantId` | integer(int64) | no |
| `capabilities` | array<string> | no |

**`ConditionSet`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `microtenantId` | integer(int64) | no |
| `operator` | string (enum: AND, OR) | no |
| `negated` | boolean | yes |
| `operands` | array<Operand> | no |

**`Operand`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `microtenantId` | integer(int64) | no |
| `objectType` | string (enum: USER, USER_GROUP, APP, APP_GROUP, LOCATION, WORKLOAD_TAG_GROUP, SAML, POSTURE) | no |
| `lhs` | string | yes |
| `rhs` | string | yes |
| `name` | string | no |
| `idpId` | integer(int64) | no |
| `idpName` | string | no |

**`AppServerGroupResource`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `name` | string | no |

**`ServiceEdgeGroupResource`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `name` | string | no |

**`AppConnectorGroupResource`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `name` | string | no |

**`ConditionSetResource`**

| Property | Type | Required |
| --- | --- | --- |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | string | no |
| `id` | string | no |
| `negated` | boolean | no |
| `operands` | array<OperandResource> | no |
| `operator` | string (enum: AND, OR) | no |
| `setIds` | array<integer(int64)> | no |

**`OperandResource`**

| Property | Type | Required |
| --- | --- | --- |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | string | no |
| `id` | string | no |
| `entryValues` | array<LhsRhsValueResource> | no |
| `idpId` | integer(int64) | no |
| `idpName` | string | no |
| `objectType` | string (enum: USER, USER_GROUP, APP, APP_GROUP, LOCATION, WORKLOAD_TAG_GROUP, SAML, POSTURE) | yes |
| `values` | array<string> | no |
| `commonProperties` | Operand | no |

**`LhsRhsValueResource`**

| Property | Type | Required |
| --- | --- | --- |
| `lhs` | string | no |
| `rhs` | string | no |

**`PrivilegedCapabilitiesResource`**

| Property | Type | Required |
| --- | --- | --- |
| `capabilities` | array<string> | no |

**`PrivilegedPortalCapabilitiesResource`**

| Property | Type | Required |
| --- | --- | --- |
| `capabilities` | array<string> | no |

**`NpClientStateRuleRefDto`**

| Property | Type | Required |
| --- | --- | --- |
| `action` | string | no |
| `conditions` | array<ConditionSetResource> | no |
| `description` | string | no |
| `enabled` | boolean | no |
| `id` | integer(int64) | no |

**`NpClientStateRuleView`**

| Property | Type | Required |
| --- | --- | --- |
| `conditions` | array<ConditionSet> | no |
| `description` | string | no |
| `enabled` | boolean | no |
| `id` | integer(int64) | no |
| `inline` | boolean | no |
| `name` | string | no |

**`NpNetworkGroupView`**

| Property | Type | Required |
| --- | --- | --- |
| `cidrs` | array<string(ip-address or cidr)> | no |
| `creationTime` | integer(int32) | no |
| `customerId` | integer(int64) | yes |
| `id` | integer(int64) | no |
| `ipRanges` | array<string(ip-address)> | no |
| `isDeleted` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `name` | string | no |
| `microtenantId` | integer(int64) | no |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/vpn-legacy-apps-api","lastmod":"2026-01-06T23:49Z","nid":"1532102"} -->
## VPN (for Legacy Apps) API

- Source: https://help.zscaler.com/legacy-apis/vpn-legacy-apps-api
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZPA API > API Developer & Reference Guide > Reference Guide > VPN (for Legacy Apps) API
- Last modified: 2026-01-06T23:49Z

To access detailed ZPA API documentation, including references and use cases, refer to the [Zscaler Help Portal](/zpa/about-zpa-api).

### `GET /mgmtconfig/v1/admin/customers/{customerId}/vpnConnectedUsers`

**Gets all users connected to the VPN Service Edges for the specified customer.**

- Operation ID: `getAllNpClients`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `search` | query | no | string | The search string used to support search by features and fields for the API. |
| `page` | query | no | integer(int32) | Specifies the page number. |
| `pagesize` | query | no | integer(int32) | Specifies the page size. If not provided, the default page size is 20. The maximum page size is 500. |

**Responses:**

| Code | Description |
| --- | --- |
| 400 | Bad Request |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 405 | Method Not Allowed |
| 401 | Unauthorized |
| 404 | Not Found |
| 403 | Forbidden |
| 503 | Service Unavailable |
| 500 | Internal Server Error |
| 200 | OK |

### Schemas

**`ZPathAPIError`**

| Property | Type | Required |
| --- | --- | --- |
| `reason` | string | no |
| `id` | string | no |
| `params` | array<object> | no |
| `hostname` | string | no |

**`PageListNpClient`**

| Property | Type | Required |
| --- | --- | --- |
| `totalPages` | integer(int32) | no |
| `currentCount` | integer(int64) | no |
| `totalCount` | integer(int64) | no |
| `list` | array<NpClient> | no |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/vpn-service-edge-management","lastmod":"2026-12-02T15:44Z","nid":"1547407"} -->
## VPN Service Edge Management

- Source: https://help.zscaler.com/legacy-apis/vpn-service-edge-management
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZPA API > API Developer & Reference Guide > Reference Guide > VPN Service Edge Management
- Last modified: 2026-12-02T15:44Z

To access detailed ZPA API documentation, including references and use cases, refer to the [Zscaler Help Portal](/zpa/about-zpa-api).

### `GET /mgmtconfig/v1/admin/customers/{customerId}/npRegions/summary`

Gets all region names and IDs for the specified customer.

- Operation ID: `getCustomersNpRegionsNameIds`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `PUT /mgmtconfig/v1/admin/customers/{customerId}/nptenantgateway/{npTenantGatewayId}`

Updates the VPN Service Edge for the specified ID.

- Operation ID: `updateNPTenantGateway`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `npTenantGatewayId` | path | yes | integer(int64) | The unique identifier of the VPN Service Edge. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |
| `checkOverlap` | query | no | boolean | When set to true, the non-exact overlap between an existing client and LAN subnets is rejected using HTTP 409. The UI will show the prompt "continue anyway?", and then resubmits with `checkOverlap=false`. When set to false, the non-exact overlap of the gateway's client subnets with the existing LAN or client subnets in the Microtenant is allowed (i.e., legacy behavior preserved for callers that don't send this param). The default value is set to false. |

**Request body:** `application/json` → NPTenantGatewayDTO

**Responses:**

| Code | Description |
| --- | --- |
| 204 | NP Gateway updated successfully. |
| 400 | Invalid request body provided. |
| 401 | Unauthorized |
| 403 | Forbidden - The user does not have permission to update this resource. |
| 404 | NP Gateway not found for the given ID. |
| 405 | Method Not Allowed |
| 409 | Conflict - The updated name conflicts with an existing NP Gateway. |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `DELETE /mgmtconfig/v1/admin/customers/{customerId}/nptenantgateway/{npTenantGatewayId}`

Deletes the VPN Service Edge for the specified ID.

- Operation ID: `deleteNPTenantGateway`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `npTenantGatewayId` | path | yes | integer(int64) | The unique identifier of the VPN Service Edge. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 204 | VPN Service Edge deleted successfully. |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden - The user does not have permission to delete this resource. |
| 404 | NP Gateway not found for the given ID. |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `GET /mgmtconfig/v1/admin/customers/{customerId}/nptenantgateway`

Gets a paginated list of VPN Service Edges for the specified customer with optional search and sorting.

- Operation ID: `getNPTenantGateways`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `search` | query | no | string | The search string used to support search by features and fields for the API. |
| `page` | query | no | integer(int32) | Specifies the page number. |
| `pagesize` | query | no | integer(int32) | Specifies the page size. If not provided, the default page size is 20. The max page size is 500. |
| `sortBy` | query | no | string | Indicates the parameter to sort by. |
| `sortDir` | query | no | string | Specifies the sort direction (i.e., ascending or descending order). |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successfully retrieved the list of VPN Service Edges. |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden - The user does not have permission to access this resource. |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `POST /mgmtconfig/v1/admin/customers/{customerId}/nptenantgateway`

Adds a new VPN Service Edge for the specified customer.

- Operation ID: `addNPTenantGateway`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |
| `checkOverlap` | query | no | boolean | When set to true, the non-exact overlap between an existing client and LAN subnets is rejected using HTTP 409. The UI will show the prompt "continue anyway?", and then resubmits with `checkOverlap=false`. When set to false, the non-exact overlap of the gateway's client subnets with the existing LAN or client subnets in the Microtenant is allowed (i.e., legacy behavior preserved for callers that don't send this param). The default value is set to false. |

**Request body:** `application/json` → NPTenantGatewayDTO

**Responses:**

| Code | Description |
| --- | --- |
| 201 | VPN Service Edge created successfully. |
| 400 | Invalid request body provided. |
| 401 | Unauthorized |
| 403 | Forbidden - The user does not have permission to create this resource. |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict - A VPN Service Edge with the same name already exists. |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### Schemas

**`NameIdDto`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `name` | string | no |

**`ZPathAPIError`**

| Property | Type | Required |
| --- | --- | --- |
| `reason` | string | no |
| `id` | string | no |
| `params` | array<object> | no |
| `hostname` | string | no |

**`NPTenantGatewayDTO`**

| Property | Type | Required |
| --- | --- | --- |
| `amiId` | string | no |
| `asgName` | string | no |
| `clientSubnets` | array<string> | no |
| `configOverride` | string | no |
| `creationTime` | integer(int32) | no |
| `customerId` | integer(int64) | yes |
| `description` | string | no |
| `forceReloadConfig` | boolean | no |
| `id` | integer(int64) | no |
| `isDeleted` | integer(int32) | no |
| `listenerPort` | integer(int32) | yes |
| `localRouterId` | string(ipv4) | no |
| `modifiedBy` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `mtu` | integer(int32) | no |
| `name` | string | yes |
| `overrideMode` | boolean | no |
| `redundantModeEnabled` | boolean | no |
| `regionId` | integer(int64) | yes |
| `microtenantId` | integer(int64) | no |
| `upgradeDay` | integer(int32) | no |
| `upgradeTime` | integer(int64) | no |

**`PageListNPTenantGatewayView`**

| Property | Type | Required |
| --- | --- | --- |
| `currentCount` | integer(int64) | no |
| `list` | array<NPTenantGatewayView> | no |
| `message` | string | no |
| `totalCount` | integer(int64) | no |
| `totalPages` | integer(int32) | no |

**`NPTenantGatewayView`**

| Property | Type | Required |
| --- | --- | --- |
| `amiId` | string | no |
| `asgName` | string | no |
| `clientSubnets` | array<string> | no |
| `configOverride` | string | no |
| `creationTime` | integer(int32) | no |
| `customerId` | integer(int64) | yes |
| `customerName` | string | no |
| `description` | string | no |
| `forceReloadConfig` | boolean | no |
| `gatewayState` | string (enum: DISABLED, ENROLLED, ONLINE, UNHEALTHY, ENROLLING, UNENROLLING, UPGRADING) | no |
| `id` | integer(int64) | no |
| `isDeleted` | integer(int32) | no |
| `listenerIPAddress` | string | no |
| `listenerPort` | integer(int32) | yes |
| `localRouterId` | string(ipv4) | no |
| `modifiedBy` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `mtu` | integer(int32) | no |
| `name` | string | yes |
| `npClientSubnets` | array<NpClientSubnet> | no |
| `overrideMode` | boolean | no |
| `redundantModeEnabled` | boolean | no |
| `regionId` | integer(int64) | yes |
| `regionName` | string | no |
| `microtenantId` | integer(int64) | no |
| `upgradeDay` | integer(int32) | no |
| `upgradeTime` | integer(int64) | no |

**`NpClientSubnet`**

| Property | Type | Required |
| --- | --- | --- |
| `creationTime` | integer(int32) | no |
| `id` | integer(int64) | no |
| `modifiedBy` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `microtenantId` | integer(int64) | no |
| `subnet` | string | yes |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/vpn-support-information-management","lastmod":"2026-12-02T15:45Z","nid":"1547408"} -->
## VPN Support Information Management

- Source: https://help.zscaler.com/legacy-apis/vpn-support-information-management
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZPA API > API Developer & Reference Guide > Reference Guide > VPN Support Information Management
- Last modified: 2026-12-02T15:45Z

To access detailed ZPA API documentation, including references and use cases, refer to the [Zscaler Help Portal](/zpa/about-zpa-api).

### `GET /mgmtconfig/v1/admin/customers/{customerId}/npCommandProbeSession/{sessionUuid}/entity/{entityId}`

Gets the VPN diagnostic session entity details and session records.

- Operation ID: `getCommandProbeSessionEntity`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `sessionUuid` | path | yes | string | The unique identifier of the session. |
| `entityId` | path | yes | integer(int64) | The unique identifier of the Network Connector, Network Connector group, or VPN Service Edge. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `PUT /mgmtconfig/v1/admin/customers/{customerId}/npCommandProbeSession/{sessionUuid}/notes`

Updates the notes associated with a VPN diagnostic session.

- Operation ID: `updateNotesForNpCommandProbeSession`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `sessionUuid` | path | yes | string | The unique identifier of the session. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Request body:** `application/json` → NotesDto

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `GET /mgmtconfig/v1/admin/customers/{customerId}/npCommandProbeSession/output/{objectString}/download`

Downloads the text output file for the VPN diagnostic command, session, system, or entity object.

- Operation ID: `getNpCommandOutput`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `objectString` | path | yes | string | The encoded object identifier for the command, session, system, or entity output. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `POST /mgmtconfig/v1/admin/customers/{customerId}/npCommandProbeSession`

Runs a new VPN diagnostic session for the specified customer.

- Operation ID: `addNpCommandProbeSession`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Request body:** `application/json` → NpProbeSessionQueryDto

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `PUT /mgmtconfig/v1/admin/customers/{customerId}/npCommandProbeSession/{sessionUuid}/cancel`

Requests the cancelation of a VPN diagnostic session for the specified ID.

- Operation ID: `cancelNpCommandProbeSession`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `sessionUuid` | path | yes | string | The unique identifier of the session. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `POST /mgmtconfig/v1/admin/customers/{customerId}/npCommandProbeSession/search/startTime/{startTime}/endTime/{endTime}/pageNum/{pageNum}/pageSize/{pageSize}`

Gets paginated VPN diagnostic session details for the provided search criteria.

- Operation ID: `searchNpCommandProbeSession`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |
| `startTime` | path | yes | integer(int32) | The start time in Unix epoch seconds that the session is created. |
| `endTime` | path | yes | integer(int32) | The end time in Unix epoch seconds that the session is created. |
| `pageNum` | path | yes | integer(int32) | The page number. |
| `pageSize` | path | yes | integer(int32) | Specifies the page size. If not provided, the default page size is 20. The maximum page size is 500. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Request body:** `application/json` → NpProbeSessionQueryDto

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `GET /mgmtconfig/v1/admin/customers/{customerId}/npCommandProbeSession/{sessionUuid}`

Gets the VPN diagnostic session details for the specified ID.

- Operation ID: `getCommandProbeSessionBySessionUuid`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `sessionUuid` | path | yes | string | The unique identifier of the session. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### `DELETE /mgmtconfig/v1/admin/customers/{customerId}/npCommandProbeSession/{sessionUuid}`

Deletes a VPN diagnostic session for the specified ID.

- Operation ID: `deleteNpCommandProbeSession`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `sessionUuid` | path | yes | string | The unique identifier of the session. |
| `microtenantId` | query | no | integer(int64) | The unique identifier of the Microtenant for the ZPA tenant. If you are within a Microtenant, you must pass the microtenantId field when making an API call to retrieve data from that Microtenant. The microtenantId can be obtained from the API Keys page, or can be obtained programmatically using the ZPA API. Access to certain operations is limited when you are within a Microtenant. If you are within the Default Microtenant, pass microtenantId as 0 when making requests to retrieve data from the Default Microtenant. If the microtenantId is not passed in the request when creating or updating a resource, then the resource is created or updated in the Default Microtenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### Schemas

**`NpCommandProbeEntityView`**

| Property | Type | Required |
| --- | --- | --- |
| `additionalArguments` | string | no |
| `commandProbeViewList` | array<NpCommandProbeView> | no |
| `downloadUrl` | string | no |
| `endTime` | integer(int32) | no |
| `entityId` | integer(int64) | yes |
| `entityName` | string | yes |
| `entityType` | string (enum: NP_ASSISTANT, NP_ASSISTANT_GROUP, NP_GATEWAY) | yes |
| `errorMessage` | string | no |
| `groupName` | string | no |
| `modifiedBy` | string | no |
| `modifiedTime` | integer(int32) | no |
| `startTime` | integer(int32) | yes |
| `status` | string (enum: PENDING, PROCESSING, COMPLETED, PARTIALLY_COMPLETED, CANCEL_REQUEST, CANCELLED, TIMED_OUT, FAILED) | yes |

**`ZPathAPIError`**

| Property | Type | Required |
| --- | --- | --- |
| `reason` | string | no |
| `id` | string | no |
| `params` | array<object> | no |
| `hostname` | string | no |

**`NotesDto`**

| Property | Type | Required |
| --- | --- | --- |
| `notes` | string | no |

**`NpProbeSessionQueryDto`**

| Property | Type | Required |
| --- | --- | --- |
| `filterBy` | array<NpFilterDto> | no |

**`NpCommandProbeSessionView`**

| Property | Type | Required |
| --- | --- | --- |
| `creationTime` | integer(int32) | no |
| `downloadUrl` | string | no |
| `endTime` | integer(int32) | no |
| `errorMessage` | string | no |
| `modifiedBy` | string | no |
| `modifiedTime` | integer(int32) | no |
| `name` | string | yes |
| `notes` | string | no |
| `sessionUuid` | string | yes |
| `startTime` | integer(int32) | no |
| `status` | string (enum: PENDING, PROCESSING, COMPLETED, PARTIALLY_COMPLETED, CANCEL_REQUEST, CANCELLED, TIMED_OUT, FAILED) | yes |

**`PageListNpCommandProbeSessionView`**

| Property | Type | Required |
| --- | --- | --- |
| `currentCount` | integer(int64) | no |
| `list` | array<NpCommandProbeSessionView> | no |
| `message` | string | no |
| `totalCount` | integer(int64) | no |
| `totalPages` | integer(int32) | no |

**`NpCommandProbeSessionEntityView`**

| Property | Type | Required |
| --- | --- | --- |
| `actions` | array<string> | yes |
| `commandProbeEntityViews` | array<NpCommandProbeEntityView> | no |
| `duration` | integer(int32) | no |
| `errorMessage` | string | no |
| `notes` | string | no |
| `npConnectorTargets` | array<string> | no |
| `sessionUuid` | string | yes |
| `targets` | array<string> | no |

**`NpCommandProbeView`**

| Property | Type | Required |
| --- | --- | --- |
| `action` | string | yes |
| `commandUuid` | string | yes |
| `content` | string | no |
| `downloadLinks` | array<DownloadLink> | no |
| `downloadUrl` | string | no |
| `endTime` | integer(int32) | no |
| `errorMessage` | string | no |
| `modifiedTime` | integer(int32) | no |
| `npConnectorTarget` | string | yes |
| `startTime` | integer(int32) | yes |
| `status` | string (enum: PENDING, PROCESSING, COMPLETED, PARTIALLY_COMPLETED, CANCEL_REQUEST, CANCELLED, TIMED_OUT, FAILED) | yes |
| `target` | string | yes |

**`DownloadLink`**

| Property | Type | Required |
| --- | --- | --- |
| `filename` | string | no |
| `size` | string | no |
| `url` | string | no |

**`NpFilterDto`**

| Property | Type | Required |
| --- | --- | --- |
| `commaSepValues` | string | no |
| `filterName` | string | no |
| `operator` | string | no |
| `value` | string | no |
| `values` | array<string> | no |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/workload-groups","lastmod":"2026-04-28T07:06Z","nid":"1467836"} -->
## Workload Groups

- Source: https://help.zscaler.com/legacy-apis/workload-groups
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZIA API > API Developer & Reference Guide > Reference Guide > Workload Groups
- Last modified: 2026-04-28T07:06Z

API Reference Guide for the ZIA Cloud Service and Sandbox Submission APIs

### `GET /workloadGroups`

Retrieves the list of workload groups configured in the ZIA Admin Portal. To learn more, see

[About Workload Groups](https://help.zscaler.com/zia/about-workload-groups)

.

- Operation ID: `WorkloadGroupResource_getWorkloadGroups`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `page` | query | no | object | Specifies the page offset |
| `pageSize` | query | no | object | Specifies the page size. The default size is 250 and the maximum size is 1,000. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |
| 401 | Unauthorized |
| 403 | Forbidden |
| 500 | Internal server error |

### `POST /workloadGroups`

Adds a workload group for an organization. To learn more, see

[Configuring Workload Groups](https://help.zscaler.com/zia/configuring-workload-groups)

.

- Operation ID: `WorkloadGroupResource_addWorkloadGroup`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `body` | body | no | WorkloadGroup | Workload group information |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |
| 400 | Invalid |
| 401 | Unauthorized |
| 403 | Forbidden |
| 500 | Internal Server Error |

### `DELETE /workloadGroups`

Deletes a list of workload groups for an organization

- Operation ID: `WorkloadGroupResource_deleteWorkloadGroups`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `ids` | query | no | object | Filters the workload groups to be deleted based on the IDs |

**Responses:**

| Code | Description |
| --- | --- |
| 204 | Successful Operation |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |

### `GET /workloadGroups/{workloadGroupId}`

Retrieves the workload group based on the specified ID

- Operation ID: `WorkloadGroupResource_getWorkloadGroupById`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `workloadGroupId` | path | yes | object | The workload group ID |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |

### `PUT /workloadGroups/{workloadGroupId}`

Updates the workload group for an organization based on the specified ID

- Operation ID: `WorkloadGroupResource_updateWorkloadGroup`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `workloadGroupId` | path | yes | object | The workload group ID |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation |
| 400 | Invalid |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |

### `DELETE /workloadGroups/{workloadGroupId}`

Deletes the workload group based on the specified ID

- Operation ID: `WorkloadGroupResource_deleteWorkloadGroup`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `workloadGroupId` | path | yes | object | The workload group ID |

**Responses:**

| Code | Description |
| --- | --- |
| 204 | Workload Group deleted successfully |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/workload-groups-0","lastmod":"2026-01-27T22:34Z","nid":"1535257"} -->
## Workload Groups

- Source: https://help.zscaler.com/legacy-apis/workload-groups-0
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > Zscaler Cloud & Branch Connector API > API Developer & Reference Guide > Reference Guide > Workload Groups
- Last modified: 2026-01-27T22:34Z

**Servers:** `https://{host}:{port}/wapi/v1`, `https://{host}:{port}/api/v1`

### `GET /workloadGroups`

Retrieves the list of workload groups.

**⚠ This API endpoint is accessible only via [OneAPI](https://help.zscaler.com/oneapi).**

- Operation ID: `WorkloadGroupZResource_getWorkloadGroups`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `page` | query | no | integer(int32) | Specifies the page offset. |
| `pageSize` | query | no | integer(int32) | Specifies the page size. The default size is 250. |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `GET /workloadGroups/lite`

Retrieves the list of workload groups.

**⚠ This API endpoint is accessible only via [OneAPI](https://help.zscaler.com/oneapi).**

- Operation ID: `WorkloadGroupZResource_getWorkloadGroupsLite`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `page` | query | no | integer(int32) | Specifies the page offset. |
| `pageSize` | query | no | integer(int32) | Specifies the page size. The default size is 20. |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### Schemas

**`WorkloadGroup`**

| Property | Type | Required |
| --- | --- | --- |
| `description` | string | no |
| `expression` | string | no |
| `expressionJson` | WorkloadTagExpression | no |
| `id` | integer(int32) | no |
| `lastModifiedBy` | EntityReference | no |
| `lastModifiedTime` | integer(int32) | no |
| `name` | string | no |

**`EntityResponse`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int32) | no |
| `name` | string | no |

**`WorkloadTagExpression`**

| Property | Type | Required |
| --- | --- | --- |
| `expressionContainers` | array<ExpressionContainer> | no |

**`ExpressionContainer`**

| Property | Type | Required |
| --- | --- | --- |
| `operator` | string (enum: AND, OR, OPEN_PARENTHESES, CLOSE_PARENTHESES) | no |
| `tagContainer` | TagContainer | no |
| `tagType` | string (enum: ANY, VPC, SUBNET, VM, ENI, ATTR) | no |

**`TagContainer`**

| Property | Type | Required |
| --- | --- | --- |
| `operator` | string (enum: AND, OR, OPEN_PARENTHESES, CLOSE_PARENTHESES) | no |
| `tags` | array<Tag> | no |

**`Tag`**

| Property | Type | Required |
| --- | --- | --- |
| `key` | string | no |
| `value` | string | no |

**`EntityReference`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `name` | string | no |
| `isNameL10nTag` | boolean | no |
| `extensions` | object | no |
| `deleted` | boolean | no |
| `externalId` | string | no |
| `associationTime` | integer(int32) | no |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/workload-tags","lastmod":"2026-09-20T07:06Z","nid":"1542222"} -->
## Workload Tags

- Source: https://help.zscaler.com/legacy-apis/workload-tags
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZPA API > API Developer & Reference Guide > Reference Guide > Workload Tags
- Last modified: 2026-09-20T07:06Z

To access detailed ZPA API documentation, including references and use cases, refer to the [Zscaler Help Portal](/zpa/about-zpa-api).

### `GET /mgmtconfig/v1/admin/customers/{customerId}/workloadTagGroup/summary`

Gets a summary of workload tag groups for the specified customer.

- Operation ID: `getAllNameIds`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |
| `search` | query | no | string | The search string used to support search by features and fields for the API. |
| `page` | query | no | integer(int32) | Specifies the page number. |
| `pagesize` | query | no | integer(int32) | Specifies the page size. If not provided, the default page size is 20. The max page size is 500. |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### Schemas

**`PageListNameIdDto`**

| Property | Type | Required |
| --- | --- | --- |
| `currentCount` | integer(int64) | no |
| `list` | array<NameIdDto> | no |
| `message` | string | no |
| `totalCount` | integer(int64) | no |
| `totalPages` | integer(int32) | no |

**`ZPathAPIError`**

| Property | Type | Required |
| --- | --- | --- |
| `reason` | string | no |
| `id` | string | no |
| `params` | array<object> | no |
| `hostname` | string | no |

**`NameIdDto`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `name` | string | no |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/zdx-snapshots","lastmod":"2026-03-31T07:06Z","nid":"1529965"} -->
## ZDX Snapshots

- Source: https://help.zscaler.com/legacy-apis/zdx-snapshots
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZDX API > API Developer & Reference Guide > Reference Guide > ZDX Snapshots
- Last modified: 2026-03-31T07:06Z

APIs for Zscaler Digital Experience (ZDX).

**Servers:** `https://api.zdxcloud.net/v1`, `https://dev.zdxapi.zscaler.net/v1`, `http://localhost:8080/v1`

### `POST /snapshot/alert`

Share a ZDX Snapshot of alert details for a given alert ID.

**Request body:** `application/json` → object

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation. The response contains ID, name, URL, expiration, and status of the ZDX Snapshot created. |
| 400 |  |
| 401 |  |
| 403 |  |

### `POST /snapshot/user`

Share a ZDX Snapshot for a given user ID to monitor user details (i.e., device and application). The "from" timestamp must not exceed 14 days from the current time. The time duration between the "from" and "to" must be within 15 minutes to 48 hours.

**Request body:** `application/json` → object

**Responses:**

| Code | Description |
| --- | --- |
| 200 | Successful Operation. The response contains ID, name, URL, expiration, and status of the ZDX Snapshot created. |
| 400 |  |
| 401 |  |
| 403 |  |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/zero-trust-gateway","lastmod":"2026-10-09T07:06Z","nid":"1545353"} -->
## Zero Trust Gateway

- Source: https://help.zscaler.com/legacy-apis/zero-trust-gateway
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > Zscaler Cloud & Branch Connector API > API Developer & Reference Guide > Reference Guide > Zero Trust Gateway
- Last modified: 2026-10-09T07:06Z

**Servers:** `https://{host}:{port}/wapi/v1`, `https://{host}:{port}/api/v1`

### `GET /ztGateway`

Retrieve list of Zero Trust Gateways

- Operation ID: `ZTGatewayZResource_getZTGateways`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `platform` | query | no | string (enum: AWS, AZURE, GCP, CENTOS, REDHAT_LINUX, VMWARE_ESXI, MICROSOFT_HYPER_V) | Platform of Cloud or Branch Connector group |
| `search` | query | no | string | The search string used to match against the policies |
| `region` | query | no | string | The region where the ZT gateway is deployed |
| `page` | query | no | integer(int32) | Specifies the page offset |
| `pageSize` | query | no | integer(int32) | Specifies the page size |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `POST /ztGateway`

Creates a Zero Trust Gateway based on the specified parameters

- Operation ID: `ZTGatewayZResource_createZTGateway`

**Request body:** `application/json` → ZTGatewayRequest

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `PUT /ztGateway/analytic/metrics/{id}`

Updates the Zero Trust Gateway based on the specified ID

- Operation ID: `ZTGatewayZResource_getZTGatewayMetrics`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | integer(int32) | Unique identifier of the Zero Trust Gateway |

**Request body:** `application/json` → ZTGatewayMetrics

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `GET /ztGateway/config/compare/{id}`

Retrieves the list of Zero Trust Gateways with Internet & SaaS configuration versions that have been activated

- Operation ID: `ZTGatewayZResource_getZTGatewayConfigComparison`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | integer(int32) | Unique identifier of the gateway |
| `action` | query | no | string |  |
| `version1` | query | no | string | The first version of the configuration selected for comparison |
| `version2` | query | no | string | The second version of the configuration selected for comparison |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `GET /ztGateway/config/status/{id}`

Retrieves the Zero Trust gateway configuration status based on the gateway ID

- Operation ID: `ZTGatewayZResource_getZTGatewayConfigStatus`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | integer(int32) | Unique identifier of the Zero Trust gateway |
| `action` | query | no | string | The actions available for ZT gateway (Status and compare) |
| `size` | query | no | string | The number of configurations returned per page |
| `token` | query | no | string | Pagination cursor passed in the subsequent request when additional configs are available |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `GET /ztGateway/count`

Retrieves the total number of existing Zero Trust Gateways per organization

- Operation ID: `ZTGatewayZResource_getZTGatewaysCount`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `platform` | query | no | string (enum: AWS, AZURE, GCP, CENTOS, REDHAT_LINUX, VMWARE_ESXI, MICROSOFT_HYPER_V) | The cloud service provider used to deploy the gateway |
| `search` | query | no | string | The search string used to match against the policies |
| `region` | query | no | string | The region where the ZT gateway is deployed |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `GET /ztGateway/events/{id}`

Retrieves the list of events that occurred based on the ZT gateway resource ID

- Operation ID: `ZTGatewayZResource_getZTGatewayEvents`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | integer(int32) | The ZT gateway resource ID |
| `size` | query | no | string | The number of events returned per page. The default is 25 |
| `ntoken` | query | no | string | The default is 25 |
| `begin` | query | no | string | Timestamp when the event started |
| `end` | query | no | string | Timestamp when the event ended |
| `category` | query | no | string | The category of the event |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `GET /ztGateway/licenseInfo`

Retrieves license details of ZT Gateway

- Operation ID: `ZTGatewayZResource_getZTGatewaysLicenseInfo`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `platform` | query | no | string (enum: AWS, AZURE, GCP, CENTOS, REDHAT_LINUX, VMWARE_ESXI, MICROSOFT_HYPER_V) | The cloud service provider used to deploy the gateway |

**Responses:**

| Code | Description |
| --- | --- |
| 200 | default response |

### `GET /ztGateway/lite`

Retrieves the list of ID and name of existing Zero Trust Gateways

- Operation ID: `ZTGatewayZResource_getZTGatewaysLite`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `platform` | query | no | string (enum: AWS, AZURE, GCP, CENTOS, REDHAT_LINUX, VMWARE_ESXI, MICROSOFT_HYPER_V) | The cloud service provider used to deploy the gateway |
| `search` | query | no | string | The search string used to match against the policies |
| `region` | query | no | string | The region where the ZT gateway is deployed |
| `page` | query | no | integer(int32) | Specifies the page offset |
| `pageSize` | query | no | integer(int32) | Specifies the page size |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `GET /ztGateway/status/{id}`

Retrieves the status of the ZT gateway based on the ID

- Operation ID: `ZTGatewayZResource_getZTGatewayStatus`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | integer(int32) | The ZT gateway resource ID |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `GET /ztGateway/supportedRegions`

Retrieves the list of ZT gateway supported regions

- Operation ID: `ZTGatewayZResource_getZTGatewaySupportedRegions`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `platform` | query | no | string (enum: AWS, AZURE, GCP, CENTOS, REDHAT_LINUX, VMWARE_ESXI, MICROSOFT_HYPER_V) | The platform of Cloud or Branch Connector group |
| `search` | query | no | string | The search string used to match against the policies |
| `page` | query | no | integer(int32) | Specifies the page offset |
| `pageSize` | query | no | integer(int32) | Specifies the page size |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `GET /ztGateway/trafficTest`

Retrieves the list of traffic tests created

- Operation ID: `ZTGatewayZResource_getTrafficTests`

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `POST /ztGateway/trafficTest`

Create a traffic test environment

- Operation ID: `ZTGatewayZResource_createTrafficTest`

**Request body:** `application/json` → TrafficTest

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `DELETE /ztGateway/trafficTest/env/{id}`

Delete the traffic test based on the ID

- Operation ID: `ZTGatewayZResource_deleteTrafficTestEnvironment`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | integer(int32) | The ID of the traffic test |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `GET /ztGateway/trafficTest/env/{id}`

Retrieve traffic test environment details based on the ZT gateway resource ID

- Operation ID: `ZTGatewayZResource_getTrafficTestEnvironment`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | integer(int32) | The ZT gateway resource ID |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `POST /ztGateway/trafficTest/env/{id}`

Create a traffic test environment

- Operation ID: `ZTGatewayZResource_createTrafficTestEnvironment`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | integer(int32) | The ZT gateway resource ID |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `DELETE /ztGateway/trafficTest/{testId}`

Delete the traffic test based on the traffic test ID

- Operation ID: `ZTGatewayZResource_deleteTrafficTest`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `testId` | path | yes | string | The traffic test ID |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `GET /ztGateway/trafficTest/{testId}`

Retrieve the traffic test details based on test ID

- Operation ID: `ZTGatewayZResource_getTrafficTestById`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `testId` | path | yes | string | The traffic test ID |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `PUT /ztGateway/trafficTest/{testId}`

Update the traffic test based on the test ID

- Operation ID: `ZTGatewayZResource_updateTrafficTest`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `testId` | path | yes | string | The traffic test ID |

**Request body:** `application/json` → TrafficTest

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `POST /ztGateway/{gwId}/trafficTest/run`

Run a traffic test based on the gateway ID

- Operation ID: `ZTGatewayZResource_runTrafficTest`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `gwId` | path | yes | integer(int32) | The ZT gateway resource ID |

**Request body:** `application/json` → TrafficRunTest

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `DELETE /ztGateway/{id}`

Delete a ZT gateway based on the ZT gateway ID

- Operation ID: `ZTGatewayZResource_deleteZTGateway`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | integer(int32) | The ZT gateway ID |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `GET /ztGateway/{id}`

Retrieves the ZT gateway details based on the gateway ID

- Operation ID: `ZTGatewayZResource_getZTGatewayById`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | integer(int32) | The ZT gateway ID |

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### `PUT /ztGateway/{id}`

Update ZT gateway based on the ZT gateway ID

- Operation ID: `ZTGatewayZResource_updateZTGateway`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `id` | path | yes | integer(int32) | The ZT gateway ID |

**Request body:** `application/json` → ZTGatewayRequest

**Responses:**

| Code | Description |
| --- | --- |
| default | default response |

### Schemas

**`ZTGatewayResponse`**

| Property | Type | Required |
| --- | --- | --- |
| `availabilityZoneIds` | array<string> | no |
| `createTime` | integer(int32) | no |
| `egressIPs` | object | no |
| `healthStatus` | string | no |
| `id` | integer(int32) | no |
| `lastModTime` | integer(int32) | no |
| `lastModUid` | RequestResponseEntity | no |
| `name` | string | no |
| `platform` | string (enum: AWS, AZURE, GCP, CENTOS, REDHAT_LINUX, VMWARE_ESXI, MICROSOFT_HYPER_V) | no |
| `provData` | object | no |
| `region` | string | no |

**`ZTGatewayRequest`**

| Property | Type | Required |
| --- | --- | --- |
| `availabilityZoneIds` | array<string> | yes |
| `name` | string | yes |
| `platform` | string (enum: AWS, AZURE, GCP, CENTOS, REDHAT_LINUX, VMWARE_ESXI, MICROSOFT_HYPER_V) | yes |
| `provData` | object | yes |
| `region` | string | yes |

**`ZTGatewayMetrics`**

| Property | Type | Required |
| --- | --- | --- |
| `endTime` | string | no |
| `period` | string | no |
| `startTime` | string | no |
| `stat` | string | no |
| `type` | string | no |

**`ZeroTrustGatewayMetrics`**

| Property | Type | Required |
| --- | --- | --- |
| `statusCode` | string | no |
| `timestamps` | array<integer(int64)> | no |
| `values` | array<number(double)> | no |

**`ZeroTrustGatewayConfigCompare`**

| Property | Type | Required |
| --- | --- | --- |
| `dataAfter` | object | no |
| `dataBefore` | object | no |

**`ZeroTrustGatewayConfigStatus`**

| Property | Type | Required |
| --- | --- | --- |
| `configs` | array<Config> | no |
| `nextToken` | string | no |
| `syncStatus` | string | no |

**`ZTGatewayEventsMessage`**

| Property | Type | Required |
| --- | --- | --- |
| `events` | array<Event> | no |
| `nextToken` | string | no |
| `resourceId` | string | no |

**`ZTGatewayDetails`**

| Property | Type | Required |
| --- | --- | --- |
| `filteredDeployedAZs` | integer(int32) | no |
| `healthyAZs` | integer(int32) | no |
| `licenseCount` | integer(int32) | no |
| `totalDeployedAZs` | integer(int32) | no |
| `unhealthyAZs` | integer(int32) | no |
| `ztGateways` | array<UnifiedZTGatewayResponse> | no |

**`EntityResponse`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int32) | no |
| `name` | string | no |

**`ZeroTrustGatewayStatus`**

| Property | Type | Required |
| --- | --- | --- |
| `serviceStatus` | array<ServiceStatus> | no |

**`SupportedRegion`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int32) | no |
| `name` | string | no |
| `regionName` | string | no |
| `cloudType` | string (enum: AWS, AZURE, GCP) | no |

**`TestInfo`**

| Property | Type | Required |
| --- | --- | --- |
| `description` | string | no |
| `headers` | string | no |
| `id` | string | no |
| `name` | string | no |
| `options` | array<string> | no |
| `type` | string | no |
| `url` | string | no |

**`TrafficTest`**

| Property | Type | Required |
| --- | --- | --- |
| `description` | string | no |
| `headers` | string | no |
| `name` | string | no |
| `options` | array<string> | no |
| `type` | string | no |
| `url` | string | no |

**`TrafficTestEnvironmentMessage`**

| Property | Type | Required |
| --- | --- | --- |
| `environment` | Environment | no |
| `resourceId` | string | no |

**`TrafficRunTest`**

| Property | Type | Required |
| --- | --- | --- |
| `testId` | string | no |

**`TrafficRunResponseMessage`**

| Property | Type | Required |
| --- | --- | --- |
| `testDetail` | TestDetail | no |

**`AwsZTGatewayResponse`**

| Property | Type | Required |
| --- | --- | --- |
| `endpointServiceName` | string | no |
| `endpoints` | array<object> | no |
| `endpointsCount` | string | no |

**`GcpZTGatewayResponse`**

| Property | Type | Required |
| --- | --- | --- |
| `interceptDeploymentGroup` | string | no |
| `interceptEndpointGroups` | array<object> | no |
| `interceptEndpointGroupsCount` | string | no |

**`RequestResponseEntity`**

| Property | Type | Required |
| --- | --- | --- |
| `deleted` | boolean | no |
| `id` | integer(int32) | no |
| `name` | string | no |

**`AwsZTGatewayContentResponse`**

| Property | Type | Required |
| --- | --- | --- |
| `accountGroups` | array<RequestResponseEntity> | no |
| `additionalAwsAccounts` | array<string> | no |
| `allowedAccounts` | array<RequestResponseEntity> | no |
| `drTestingMode` | boolean | no |
| `globalProfile` | RequestResponseEntity | no |
| `locationName` | string | no |
| `locationTemplate` | LocationTemplate | no |

**`LocationTemplate`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int32) | no |
| `name` | string | no |
| `desc` | string | no |
| `template` | LocationTemplateDetails | no |
| `editable` | boolean | no |
| `lastModUid` | object | no |
| `lastModTime` | integer(int32) | no |

**`LocationTemplateDetails`**

| Property | Type | Required |
| --- | --- | --- |
| `templatePrefix` | string | no |
| `xffForwardEnabled` | boolean | no |
| `authRequired` | boolean | no |
| `cautionEnabled` | boolean | no |
| `aupEnabled` | boolean | no |
| `aupTimeoutInDays` | integer(int32) | no |
| `ofwEnabled` | boolean | no |
| `ipsControl` | boolean | no |
| `enforceBandwidthControl` | boolean | no |
| `upBandwidth` | integer(int32) | no |
| `dnBandwidth` | integer(int32) | no |
| `displayTimeUnit` | string (enum: MINUTE, HOUR, DAY) | no |
| `idleTimeInMinutes` | integer(int32) | no |
| `surrogateIPEnforcedForKnownBrowsers` | boolean | no |
| `surrogateRefreshTimeUnit` | string (enum: MINUTE, HOUR, DAY) | no |
| `surrogateRefreshTimeInMinutes` | integer(int32) | no |
| `surrogateIP` | boolean | no |

**`EntityReference`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `name` | string | no |
| `isNameL10nTag` | boolean | no |
| `extensions` | object | no |
| `deleted` | boolean | no |
| `externalId` | string | no |
| `associationTime` | integer(int32) | no |

**`GcpZTGatewayContentResponse`**

| Property | Type | Required |
| --- | --- | --- |
| `drTestingMode` | boolean | no |
| `globalProfile` | RequestResponseEntity | no |
| `iamPrincipals` | array<IAMPrincipal> | no |
| `locationName` | string | no |
| `locationTemplate` | LocationTemplate | no |

**`IAMPrincipal`**

| Property | Type | Required |
| --- | --- | --- |
| `addedOn` | integer(int64) | no |
| `type` | string (enum: USER, GROUP, SERVICE_ACCOUNT) | no |
| `value` | string | no |

**`AwsZTGatewayContentRequest`**

| Property | Type | Required |
| --- | --- | --- |
| `accountGroups` | array<RequestResponseEntity> | no |
| `additionalAwsAccounts` | array<string> | no |
| `allowedAccounts` | array<RequestResponseEntity> | no |
| `drTestingMode` | boolean | no |
| `globalProfile` | RequestResponseEntity | no |
| `locationName` | string | no |
| `locationTemplate` | RequestResponseEntity | yes |

**`GcpZTGatewayContentRequest`**

| Property | Type | Required |
| --- | --- | --- |
| `drTestingMode` | boolean | no |
| `globalProfile` | RequestResponseEntity | no |
| `iamPrincipals` | array<IAMPrincipal> | no |
| `locationName` | string | no |
| `locationTemplate` | RequestResponseEntity | yes |

**`Config`**

| Property | Type | Required |
| --- | --- | --- |
| `appliedOn` | string | no |
| `configState` | string | no |
| `reason` | string | no |
| `status` | string | no |
| `version` | string | no |

**`Event`**

| Property | Type | Required |
| --- | --- | --- |
| `category` | string | no |
| `info` | string | no |
| `status` | string | no |
| `timestamp` | string | no |
| `type` | string | no |

**`UnifiedZTGatewayResponse`**

| Property | Type | Required |
| --- | --- | --- |
| `availabilityZoneIds` | array<string> | no |
| `createTime` | integer(int32) | no |
| `egressIPs` | object | no |
| `endpointServiceName` | string | no |
| `endpoints` | array<object> | no |
| `endpointsCount` | string | no |
| `geoLocation` | GeoLocation | no |
| `healthStatus` | string | no |
| `id` | integer(int32) | no |
| `interceptDeploymentGroup` | string | no |
| `interceptEndpointGroups` | array<object> | no |
| `interceptEndpointGroupsCount` | string | no |
| `lastModTime` | integer(int32) | no |
| `lastModUid` | RequestResponseEntity | no |
| `name` | string | no |
| `platform` | string (enum: AWS, AZURE, GCP, CENTOS, REDHAT_LINUX, VMWARE_ESXI, MICROSOFT_HYPER_V) | no |
| `provData` | UnifiedZTGatewayContentResponse | no |
| `region` | string | no |

**`GeoLocation`**

| Property | Type | Required |
| --- | --- | --- |
| `cityGeoId` | integer(int32) | no |
| `cityName` | string | no |
| `countryCode` | string | no |
| `countryName` | string | no |
| `longitude` | integer(int32) | no |
| `latitude` | integer(int32) | no |
| `stateGeoId` | integer(int32) | no |
| `stateName` | string | no |
| `continentCode` | string | no |

**`UnifiedZTGatewayContentResponse`**

| Property | Type | Required |
| --- | --- | --- |
| `accountGroups` | array<RequestResponseEntity> | no |
| `additionalAwsAccounts` | array<string> | no |
| `allowedAccounts` | array<RequestResponseEntity> | no |
| `drTestingMode` | boolean | no |
| `globalProfile` | RequestResponseEntity | no |
| `iamPrincipals` | array<IAMPrincipal> | no |
| `locationName` | string | no |
| `locationTemplate` | LocationTemplate | no |

**`ServiceStatus`**

| Property | Type | Required |
| --- | --- | --- |
| `availabilityZoneId` | string | no |
| `internet` | string | no |
| `localEgress` | string | no |
| `privateApplications` | string | no |

**`Environment`**

| Property | Type | Required |
| --- | --- | --- |
| `endTime` | string | no |
| `id` | string | no |
| `status` | string | no |

**`TestDetail`**

| Property | Type | Required |
| --- | --- | --- |
| `result` | string | no |
| `status` | string | no |
| `testId` | string | no |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/zscaler-clouds","lastmod":"2026-01-06T23:49Z","nid":"1485841"} -->
## Zscaler Clouds 

- Source: https://help.zscaler.com/legacy-apis/zscaler-clouds
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZPA API > API Developer & Reference Guide > Reference Guide > Zscaler Clouds 
- Last modified: 2026-01-06T23:49Z

To access detailed ZPA API documentation, including references and use cases, refer to the [Zscaler Help Portal](/zpa/about-zpa-api).

### `GET /mgmtconfig/v1/admin/zpathCloud/getAltClouds`

**Gets all alternative cloud domains for the Zscaler cloud that your organization is assigned to.**

- Operation ID: `getAllAltClouds_1`

**Responses:**

| Code | Description |
| --- | --- |
| 200 | OK |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### Schemas

**`ZPathAPIError`**

| Property | Type | Required |
| --- | --- | --- |
| `reason` | string | no |
| `id` | string | no |
| `params` | array<object> | no |
| `hostname` | string | no |
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/zscaler-service-endpoints","lastmod":"2026-12-10T06:03Z","nid":"1421001"} -->
## Zscaler Service Endpoints

- Source: https://help.zscaler.com/legacy-apis/zscaler-service-endpoints
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZIA API > Zscaler Service Location VIPs JSON > Zscaler Service Endpoints
- Last modified: 2026-12-10T06:03Z
- Summary: Information about the various API endpoints offered by Zscaler to deploy the required infrastructure and integrate the Zscaler service with your environment.

This article provides an overview of the various API endpoints offered by Zscaler to enable customers and partners to deploy the required infrastructure and integrate the Zscaler service with their environment. These API endpoints help you automate firewall configuration changes and their propagation in your environments to establish connectivity with the Zscaler cloud infrastructure.

For a list of all available Zscaler API endpoints, visit [config.zscaler.com](http://config.zscaler.com).

- To view insights into cloud operation status, upcoming maintenance, and security updates, visit the [Zscaler Trust Portal](https://trust.zscaler.com).
- The Zscaler service also provides the RSS Feed URLs for [blogs](https://trust.zscaler.com/blog-feed) and [notifications related to URL categories](https://trust.zscaler.com/blog-feed/url-category-notification).

## ZIA Public Service Edges

This section provides information specific to Zscaler’s service locations, such as the list of IP addresses along with the prefixes advertised by each service location, VPN hostname, GRE virtual IP address, SVPN virtual IP address, and more. This information is necessary for adding the Zscaler service location’s address prefix to the allowlist in your firewall or tunneling your organization’s traffic to the Zscaler service.

The following links provide information specific to Zscaler’s service locations for each cloud in JSON format: ZIA Public Service Edge

- [zscaler.net](https://config.zscaler.com/api/zscaler.net/cenr/json)
- [zscalerone.net](https://config.zscaler.com/api/zscalerone.net/cenr/json)
- [zscalertwo.net](https://config.zscaler.com/api/zscalertwo.net/cenr/json)
- [zscalerthree.net](https://config.zscaler.com/api/zscalerthree.net/cenr/json)
- [zscloud.net](https://config.zscaler.com/api/zscloud.net/cenr/json)

## Zscaler Central Authority (CA)

This section provides the list of IP addresses along with the prefixes used by the [Zscaler Central Authority](https://help.zscaler.com/zia/about-zscaler-cloud-architecture). You need to add these IP address prefixes to the allowlist in your firewall if you are using any of the following services:

- Third-party authentication service with Active Directory (AD)/OpenLDAP or Kerberos client authentication service is hosted in your organization’s service location. The AD and Kerberos servers must pass authentication requests directly to the CA hosted in the Zscaler cloud.
- ZIA Private Service Edges are installed in your organization’s service location. The Private Service Edges must communicate with other nodes in the Zscaler cloud, including the CA for user authentication and policy updates.

The IP addresses for the CA are split between required and recommended lists and the following links provide this information on a per-cloud basis in JSON format:

| Required | Recommended |
| --- | --- |
| [zscaler.net](https://config.zscaler.com/api/zscaler.net/hubs/cidr/json/required); [zscalerone.net](https://config.zscaler.com/api/zscalerone.net/hubs/cidr/json/required); [zscalertwo.net](https://config.zscaler.com/api/zscalertwo.net/hubs/cidr/json/required); [zscalerthree.net](https://config.zscaler.com/api/zscalerthree.net/hubs/cidr/json/required); [zscloud.net](https://config.zscaler.com/api/zscloud.net/hubs/cidr/json/required) | [zscaler.net](https://config.zscaler.com/api/zscaler.net/hubs/cidr/json/recommended); [zscalerone.net](https://config.zscaler.com/api/zscalerone.net/hubs/cidr/json/recommended); [zscalertwo.net](https://config.zscaler.com/api/zscalertwo.net/hubs/cidr/json/recommended); [zscalerthree.net](https://config.zscaler.com/api/zscalerthree.net/hubs/cidr/json/recommended); [zscloud.net](https://config.zscaler.com/api/zscloud.net/hubs/cidr/json/recommended) |

## Zscaler Client Connector

This section provides a list of the ZIA Public Service Edge IP addresses to which the Zscaler Client Connector forwards traffic. If you need to forward traffic from a site that is behind a firewall to the ZIA Public Service Edge (destination server) using Zscaler Client Connector, you need to add the destination server's IP address to the allowlist in your firewall.

The following links provide the list of destination servers’ IP addresses (referred to as SVPN IP addresses) for each Zscaler cloud in JSON format:

- [zscaler.net](https://config.zscaler.com/api/zscaler.net/svpn/json)
- [zscalertwo.net](https://config.zscaler.com/api/zscalertwo.net/svpn/json)
- [zscalerthree.net](https://config.zscaler.com/api/zscalerthree.net/svpn/json)
- [zscloud.net](https://config.zscaler.com/api/zscloud.net/svpn/json)

For zscalerone.net, the endpoints are yet to be published.

## Future Service Locations

This section provides the list of IP addresses along with the prefixes that are allocated for Zscaler’s future service locations. These service locations will become operative as Zscaler expands its operations to new geographical regions and adds new cloud infrastructure. If you are setting up new organization sites, you can add these address prefixes to the allowlist in your firewall ahead of time to simplify the firewall configuration later. You can also add these address prefixes to your access control lists and application allowlists, as applicable.

The following links provide a list of IP addresses for each cloud that are advertised by Zscaler’s future service locations in JSON format:

- [zscaler.net](https://config.zscaler.com/api/zscaler.net/future/json)
- [zscalerone.net](https://config.zscaler.com/api/zscalerone.net/future/json)
- [zscalertwo.net](https://config.zscaler.com/api/zscalertwo.net/future/json)
- [zscalerthree.net](https://config.zscaler.com/api/zscalerthree.net/future/json)
- [zscloud.net](https://config.zscaler.com/api/zscloud.net/future/json)
<!-- /ZS-ARTICLE -->

---

<!-- ZS-ARTICLE {"url":"/legacy-apis/zscaler-virtual-ip-address-range-management","lastmod":"2026-01-06T23:49Z","nid":"1532097"} -->
## Zscaler Virtual IP Address Range Management

- Source: https://help.zscaler.com/legacy-apis/zscaler-virtual-ip-address-range-management
- Product: Legacy Zscaler APIs
- Path: Legacy Zscaler APIs Help > ZPA API > API Developer & Reference Guide > Reference Guide > Zscaler Virtual IP Address Range Management
- Last modified: 2026-01-06T23:49Z

To access detailed ZPA API documentation, including references and use cases, refer to the [Zscaler Help Portal](/zpa/about-zpa-api).

### `POST /mgmtconfig/v1/admin/customers/{customerId}/v2/ipRanges/search`

**Gets the virtual IP address range by page and page size for the specified customer.**

- Operation ID: `getIpRangesByPage_2`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |

**Request body:** `application/json` → FilterAndSortDto

**Responses:**

| Code | Description |
| --- | --- |
| 400 | Bad Request |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 405 | Method Not Allowed |
| 401 | Unauthorized |
| 404 | Not Found |
| 403 | Forbidden |
| 503 | Service Unavailable |
| 500 | Internal Server Error |
| 200 | OK |

### `GET /mgmtconfig/v1/admin/customers/{customerId}/v2/ipRanges`

**Gets all virtual IP address ranges for the specified customer.**

- Operation ID: `getAllIpRanges_2`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |

**Responses:**

| Code | Description |
| --- | --- |
| 400 | Bad Request |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 405 | Method Not Allowed |
| 401 | Unauthorized |
| 404 | Not Found |
| 403 | Forbidden |
| 503 | Service Unavailable |
| 500 | Internal Server Error |
| 200 | OK |

### `POST /mgmtconfig/v1/admin/customers/{customerId}/v2/ipRanges`

**Adds a new virtual IP address range for the specified customer.**

- Operation ID: `addIpRanges_2`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |

**Request body:** `application/json` → C2cIpRangesDTO

**Responses:**

| Code | Description |
| --- | --- |
| 400 | Bad Request |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 405 | Method Not Allowed |
| 401 | Unauthorized |
| 404 | Not Found |
| 403 | Forbidden |
| 503 | Service Unavailable |
| 500 | Internal Server Error |
| 200 | OK |

### `GET /mgmtconfig/v1/admin/customers/{customerId}/v2/ipRanges/{ipRangeId}`

**Gets the virtual IP address range details for the specified ID.**

- Operation ID: `getIpRange_2`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |
| `ipRangeId` | path | yes | integer(int64) | The unique identifier of the virtual IP address range. |

**Responses:**

| Code | Description |
| --- | --- |
| 400 | Bad Request |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 405 | Method Not Allowed |
| 401 | Unauthorized |
| 404 | Not Found |
| 403 | Forbidden |
| 503 | Service Unavailable |
| 500 | Internal Server Error |
| 200 | OK |

### `PUT /mgmtconfig/v1/admin/customers/{customerId}/v2/ipRanges/{ipRangeId}`

**Updates the virtual IP address range for the specified ID.**

- Operation ID: `updateIpRanges_2`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The ZPA tenant ID of the customer. |
| `ipRangeId` | path | yes | integer(int64) | The unique identifier of the virtual IP address range. |

**Request body:** `application/json` → C2cIpRangesDTO

**Responses:**

| Code | Description |
| --- | --- |
| 400 | Bad Request |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 405 | Method Not Allowed |
| 401 | Unauthorized |
| 404 | Not Found |
| 403 | Forbidden |
| 503 | Service Unavailable |
| 500 | Internal Server Error |
| 204 | No Content |

### `DELETE /mgmtconfig/v1/admin/customers/{customerId}/v2/ipRanges/{ipRangeId}`

**Deletes the virtual IP address range for the specified ID.**

- Operation ID: `deleteIpRange_2`

**Parameters:**

| Name | In | Required | Type | Description |
| --- | --- | --- | --- | --- |
| `customerId` | path | yes | integer(int64) | The unique identifier of the ZPA tenant. |
| `ipRangeId` | path | yes | integer(int64) | The unique identifier of the virtual IP address range. |

**Responses:**

| Code | Description |
| --- | --- |
| 400 | Bad Request |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 405 | Method Not Allowed |
| 401 | Unauthorized |
| 404 | Not Found |
| 403 | Forbidden |
| 503 | Service Unavailable |
| 500 | Internal Server Error |
| 200 | OK |

### Schemas

**`FilterAndSortDto`**

| Property | Type | Required |
| --- | --- | --- |
| `sortBy` | SortDto | no |
| `filterBy` | array<UIFilterDto> | no |
| `pageBy` | PaginationDto | no |

**`ZPathAPIError`**

| Property | Type | Required |
| --- | --- | --- |
| `reason` | string | no |
| `id` | string | no |
| `params` | array<object> | no |
| `hostname` | string | no |

**`PageListC2cIpRangesDTO`**

| Property | Type | Required |
| --- | --- | --- |
| `totalPages` | integer(int32) | no |
| `currentCount` | integer(int64) | no |
| `totalCount` | integer(int64) | no |
| `list` | array<C2cIpRangesDTO> | no |

**`C2cIpRangesDTO`**

| Property | Type | Required |
| --- | --- | --- |
| `id` | integer(int64) | no |
| `modifiedTime` | integer(int32) | no |
| `creationTime` | integer(int32) | no |
| `modifiedBy` | integer(int64) | no |
| `isDeleted` | integer(int32) | no |
| `customerId` | integer(int64) | yes |
| `name` | string | no |
| `description` | string | no |
| `ipRangeBegin` | string | no |
| `ipRangeEnd` | string | no |
| `subnetCidr` | string | no |
| `latitudeInDb` | string | no |
| `longitudeInDb` | string | no |
| `location` | string | no |
| `countryCode` | string | no |
| `enabled` | boolean | no |
| `totalIps` | integer(int32) | no |
| `usedIps` | integer(int32) | no |
| `availableIps` | integer(int32) | no |
| `sccmFlag` | boolean | no |
| `locationHint` | string | no |

**`SortDto`**

| Property | Type | Required |
| --- | --- | --- |
| `sortName` | string | no |
| `sortOrder` | string | no |

**`UIFilterDto`**

| Property | Type | Required |
| --- | --- | --- |
| `filterName` | string | no |
| `operator` | string | no |
| `values` | array<string> | no |
| `commaSepValues` | string | no |

**`PaginationDto`**

| Property | Type | Required |
| --- | --- | --- |
| `page` | string | no |
| `pageSize` | string | no |
| `validPageSize` | integer(int32) | no |
| `validPage` | integer(int32) | no |
<!-- /ZS-ARTICLE -->
