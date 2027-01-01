# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Windows Filtering Platform API リファレンス (fwpmu / IPsec など) (part 1)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 153

---

<!-- MSL-PAGE {"url":"windows/win32/api/_fwp"} -->
## Windows フィルタリング プラットフォーム - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/_fwp

Windows フィルタリング プラットフォーム テクノロジの概要。

Windows フィルタリング プラットフォームを開発するには、次のヘッダーが必要です。

- fwpmtypes.h を する
- fwpmu.h を する
- [fwptypes.h](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/)
- fwpsu.h を する
- [iketypes.h](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/)
- ipsectypes.h を する
- netiodef.h を する

このテクノロジのプログラミング ガイダンスについては、次を参照してください。

- [Windows フィルタリング プラットフォームの](https://learn.microsoft.com/ja-jp/windows/desktop/fwp)

### 列挙 体

| - |
| --- |
| [DL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/netiodef/ne-netiodef-dl_address_type)DL\_ADDRESS\_TYPE列挙 (netiodef.h) は、データリンク 層アドレスの種類を指定します。 |
| [DL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-dl_address_type)DL\_ADDRESS\_TYPE列挙 (fwpmtypes.h) は、データリンク 層アドレスの種類を指定します。 |
| [FWP_AF](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_af)FWP\_AF列挙型。 |
| [FWP_CLASSIFY_OPTION_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_classify_option_type)FWP\_CLASSIFY\_OPTION\_TYPE列挙型は、実行時の分類時に吹き出しと shim によって使用されます。FWP\_CLASSIFY\_OPTION\_TYPEは、ユニキャスト、マルチキャスト、およびルーズ ソース マッピング状態のタイムアウト オプションを指定し、送信マルチキャストおよびブロードキャスト トラフィックでの状態作成のブロックまたはアクセス許可を有効にします。 |
| [FWP_DATA_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_data_type)FWP\_VALUE0またはFWP\_CONDITION\_VALUE0structureに格納できるデータ型。 |
| [FWP_DIRECTION](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_direction)ネットワーク トラフィックの方向。 |
| [FWP_ETHER_ENCAP_METHOD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_ether_encap_method)イーサネット II および SNAP トラフィックをカプセル化する方法を指定します。 引っ込み思案。 |
| [FWP_FILTER_ENUM_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_filter_enum_type)フィルター列挙条件の解釈方法を指定します。 |
| [FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_ip_version)IP バージョンを指定します。 (FWP\_IP\_VERSION) |
| [FWP_MATCH_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_match_type)フィルター条件で許可されるさまざまな一致の種類。 |
| [FWP_NETWORK_CONNECTION_POLICY_SETTING_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_network_connection_policy_setting_type)未定 |
| [FWP_VSWITCH_NETWORK_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_vswitch_network_type)vSwitch のネットワークの種類を指定します。 |
| [FWPM_APPC_NETWORK_CAPABILITY_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_appc_network_capability_type)対象のオブジェクトまたはトラフィックに関連付けられているアプリ コンテナー ネットワーク機能の種類を指定します。 |
| [FWPM_CHANGE_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_change_type)変更通知をサブスクライバーにディスパッチするときに使用されます。 |
| [FWPM_CONNECTION_EVENT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_connection_event_type)接続オブジェクト変更イベントの種類を指定します。 |
| [FWPM_ENGINE_OPTION](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_engine_option)フィルター エンジンの構成可能なオプション。 |
| [FWPM_FIELD_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_field_type)フィールドのデータの解釈方法に関する追加情報を提供します。 |
| [FWPM_NET_EVENT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_net_event_type)net イベントの種類。 |
| [FWPM_PROVIDER_CONTEXT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_provider_context_type)基本フィルター エンジン (BFE) に格納できるプロバイダー コンテキストの種類。 |
| [FWPM_SERVICE_STATE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_service_state)フィルター エンジンの現在の状態を指定します。 |
| [FWPM_SYSTEM_PORT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_system_port_type)FWPM\_SYSTEM\_PORT\_TYPE列挙型。 |
| [FWPM_VSWITCH_EVENT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_vswitch_event_type)vSwitch イベントの種類を指定します。 |
| [FWPS_BUILTIN_LAYERS](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)組み込みのランタイム フィルターレイヤー識別子を指定する定数を定義します。 それぞれはローカル一意識別子 (LUID) で表されます。これは 64 ビットのサイズです。 |
| [FWPS_FIELDS_ALE_AUTH_CONNECT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_connect_v4)FWPS\_LAYER\_ALE\_AUTH\_CONNECT\_V4および FWPS\_LAYER\_ALE\_AUTH\_CONNECT\_V4\_DISCARD ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_AUTH_CONNECT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_connect_v6)FWPS\_LAYER\_ALE\_AUTH\_CONNECT\_V6および FWPS\_LAYER\_ALE\_AUTH\_CONNECT\_V6\_DISCARD ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_AUTH_LISTEN_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_listen_v4)FWPS\_LAYER\_ALE\_AUTH\_LISTEN\_V4およびFWPS\_LAYER\_ALE\_AUTH\_LISTEN\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_AUTH_LISTEN_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_listen_v6)FWPS\_LAYER\_ALE\_AUTH\_LISTEN\_V6およびFWPS\_LAYER\_ALE\_AUTH\_LISTEN\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_AUTH_RECV_ACCEPT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_recv_accept_v4)FWPS\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4およびFWPS\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_AUTH_RECV_ACCEPT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_recv_accept_v6)FWPS\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V6および FWPS\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V6\_DISCARD ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_BIND_REDIRECT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_bind_redirect_v4)FWPS\_LAYER\_ALE\_BIND\_REDIRECT\_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_BIND_REDIRECT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_bind_redirect_v6)FWPS\_LAYER\_ALE\_BIND\_REDIRECT\_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_CONNECT_REDIRECT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_connect_redirect_v4)FWPS\_LAYER\_ALE\_CONNECT\_REDIRECT\_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_CONNECT_REDIRECT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_connect_redirect_v6)FWPS\_LAYER\_ALE\_CONNECT\_REDIRECT\_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_ENDPOINT_CLOSURE_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_endpoint_closure_v4)FWPS\_LAYER\_ALE\_ENDPOINT\_CLOSURE\_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_ENDPOINT_CLOSURE_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_endpoint_closure_v6)FWPS\_LAYER\_ALE\_ENDPOINT\_CLOSURE\_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_FLOW_ESTABLISHED_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_flow_established_v4)FWPS\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V4および FWPS\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V4\_DISCARD ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_FLOW_ESTABLISHED_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_flow_established_v6)FWPS\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V6およびFWPS\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_RESOURCE_ASSIGNMENT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_resource_assignment_v4)FWPS\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V4およびFWPS\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_RESOURCE_ASSIGNMENT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_resource_assignment_v6)FWPS\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V6およびFWPS\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_RESOURCE_RELEASE_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_resource_release_v4)FWPS\_LAYER\_ALE\_RESOURCE\_RELEASE\_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_RESOURCE_RELEASE_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_resource_release_v6)FWPS\_LAYER\_ALE\_RESOURCE\_RELEASE\_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_DATAGRAM_DATA_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_datagram_data_v4)FWPS\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V4およびFWPS\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_DATAGRAM_DATA_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_datagram_data_v6)FWPS\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V6およびFWPS\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_EGRESS_VSWITCH_ETHERNET](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_egress_vswitch_ethernet)FWPS\_LAYER\_EGRESS\_VSWITCH\_ETHERNETランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_EGRESS_VSWITCH_TRANSPORT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_egress_vswitch_transport_v4)FWPS\_LAYER\_EGRESS\_VSWITCH\_TRANSPORT\_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_EGRESS_VSWITCH_TRANSPORT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_egress_vswitch_transport_v6)FWPS\_LAYER\_EGRESS\_VSWITCH\_TRANSPORT\_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_IKEEXT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ikeext_v4)FWPS\_LAYER\_IKEEXT\_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_IKEEXT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ikeext_v6)FWPS\_LAYER\_IKEEXT\_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INBOUND_ICMP_ERROR_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_icmp_error_v4)FWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V4レイヤーとFWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INBOUND_ICMP_ERROR_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_icmp_error_v6)FWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V6およびFWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INBOUND_IPPACKET_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_ippacket_v4)FWPS\_LAYER\_INBOUND\_IPPACKET\_V4およびFWPS\_LAYER\_INBOUND\_IPPACKET\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INBOUND_IPPACKET_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_ippacket_v6)FWPS\_LAYER\_INBOUND\_IPPACKET\_V6およびFWPS\_LAYER\_INBOUND\_IPPACKET\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INBOUND_MAC_FRAME_ETHERNET](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_mac_frame_ethernet)FWPS\_LAYER\_INBOUND\_MAC\_FRAME\_ETHERNETランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INBOUND_MAC_FRAME_NATIVE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_mac_frame_native)FWPS\_LAYER\_INBOUND\_MAC\_FRAME\_ETHERNETランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INBOUND_MAC_FRAME_NATIVE_FAST](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_mac_frame_native_fast)未定 |
| [FWPS_FIELDS_INBOUND_RESERVED2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_reserved2)内部使用のために予約されている値を持つ列挙型。 |
| [FWPS_FIELDS_INBOUND_TRANSPORT_FAST](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_transport_fast)未定 |
| [FWPS_FIELDS_INBOUND_TRANSPORT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_transport_v4)FWPS\_LAYER\_INBOUND\_TRANSPORT\_V4およびFWPS\_LAYER\_INBOUND\_TRANSPORT\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INBOUND_TRANSPORT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_transport_v6)FWPS\_LAYER\_INBOUND\_TRANSPORT\_V6およびFWPS\_LAYER\_INBOUND\_TRANSPORT\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INGRESS_VSWITCH_ETHERNET](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ingress_vswitch_ethernet)FWPS\_LAYER\_INGRESS\_VSWITCH\_ETHERNETランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INGRESS_VSWITCH_TRANSPORT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ingress_vswitch_transport_v4)FWPS\_LAYER\_INGRESS\_VSWITCH\_TRANSPORT\_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INGRESS_VSWITCH_TRANSPORT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ingress_vswitch_transport_v6)FWPS\_LAYER\_INGRESS\_VSWITCH\_TRANSPORT\_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_IPFORWARD_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipforward_v4)FWPS\_LAYER\_IPFORWARD\_V4およびFWPS\_LAYER\_IPFORWARD\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_IPFORWARD_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipforward_v6)FWPS\_LAYER\_IPFORWARD\_V6およびFWPS\_LAYER\_IPFORWARD\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_IPSEC_KM_DEMUX_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipsec_km_demux_v4)FWPS\_LAYER\_IPSEC\_KM\_DEMUX\_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_IPSEC_KM_DEMUX_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipsec_km_demux_v6)FWPS\_LAYER\_IPSEC\_KM\_DEMUX\_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_IPSEC_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipsec_v4)FWPS\_LAYER\_IPSEC\_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_IPSEC_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipsec_v6)FWPS\_LAYER\_IPSEC\_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_KM_AUTHORIZATION](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_km_authorization)FWPS\_LAYER\_KM\_AUTHORIZATIONランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_NAME_RESOLUTION_CACHE_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_name_resolution_cache_v4)FWPS\_LAYER\_NAME\_RESOLUTION\_CACHE\_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_NAME_RESOLUTION_CACHE_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_name_resolution_cache_v6)FWPS\_LAYER\_NAME\_RESOLUTION\_CACHE\_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_ICMP_ERROR_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_icmp_error_v4)FWPS\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V4および FWPS\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V4\_DISCARD ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_ICMP_ERROR_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_icmp_error_v6)FWPS\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V6およびFWPS\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_IPPACKET_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_ippacket_v4)FWPS\_LAYER\_OUTBOUND\_IPPACKET\_V4および FWPS\_LAYER\_OUTBOUND\_IPPACKET\_V4\_DISCARD ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_IPPACKET_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_ippacket_v6)FWPS\_LAYER\_OUTBOUND\_IPPACKET\_V6およびFWPS\_LAYER\_OUTBOUND\_IPPACKET\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_MAC_FRAME_ETHERNET](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_mac_frame_ethernet)FWPS\_LAYER\_OUTBOUND\_MAC\_FRAME\_ETHERNETランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_MAC_FRAME_NATIVE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_mac_frame_native)FWPS\_LAYER\_OUTBOUND\_MAC\_FRAME\_NATIVEランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_MAC_FRAME_NATIVE_FAST](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_mac_frame_native_fast)未定 |
| [FWPS_FIELDS_OUTBOUND_NETWORK_POLICY_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_network_policy_v4)FWPS\_LAYER\_OUTBOUND\_NETWORK\_CONNECTION\_POLICY\_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_NETWORK_POLICY_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_network_policy_v6)FWPS\_LAYER\_OUTBOUND\_NETWORK\_CONNECTION\_POLICY\_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_TRANSPORT_FAST](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_transport_fast)未定 |
| [FWPS_FIELDS_OUTBOUND_TRANSPORT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_transport_v4)FWPS\_LAYER\_OUTBOUND\_TRANSPORT\_V4および FWPS\_LAYER\_OUTBOUND\_TRANSPORT\_V4\_DISCARD ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_TRANSPORT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_transport_v6)FWPS\_LAYER\_OUTBOUND\_TRANSPORT\_V6およびFWPS\_LAYER\_OUTBOUND\_TRANSPORT\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_RPC_EP_ADD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_rpc_ep_add)FWPS\_LAYER\_RPC\_EP\_ADDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_RPC_EPMAP](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_rpc_epmap)FWPS\_LAYER\_RPC\_EPMAPランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_RPC_PROXY_CONN](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_rpc_proxy_conn)FWPS\_LAYER\_RPC\_PROXY\_CONNランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_RPC_PROXY_IF_IF](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_rpc_proxy_if_if)FWPS\_LAYER\_RPC\_PROXY\_IFランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_RPC_UM](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_rpc_um)FWPS\_LAYER\_RPC\_UMランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_STREAM_PACKET_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_stream_packet_v4)FWPS\_LAYER\_STREAM\_PACKET\_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_STREAM_PACKET_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_stream_packet_v6)FWPS\_LAYER\_STREAM\_PACKET\_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_STREAM_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_stream_v4)FWPS\_LAYER\_STREAM\_V4およびFWPS\_LAYER\_STREAM\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_STREAM_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_stream_v6)FWPS\_LAYER\_STREAM\_V6およびFWPS\_LAYER\_STREAM\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_impersonation_type)認証に認証インターネット プロトコル (AuthIP) を使用するときに実行する偽装の種類を指定します。 |
| [IKEEXT_AUTHENTICATION_METHOD_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_method_type)インターネット キー Exchange (IKE)、認証済みインターネット プロトコル (AuthIP)、または IKEv2 で使用される認証方法の種類を指定します。 |
| [IKEEXT_CERT_CONFIG_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_cert_config_type)証明書構成の種類を示します。 |
| [IKEEXT_CERT_CRITERIA_NAME_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_cert_criteria_name_type)証明書の選択 "サブジェクト" 条件に使用できる NAME フィールドの種類を指定します。 |
| [IKEEXT_CIPHER_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_cipher_type)インターネット キー Exchange (IKE) メッセージと認証済みインターネット プロトコル (AuthIP) メッセージの暗号化に使用される暗号化アルゴリズムの種類を指定します。 |
| [IKEEXT_DH_GROUP](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_dh_group)インターネット キー交換 (IKE) および認証済みインターネット プロトコル (AuthIP) キーの生成に使用される Diffie Hellman グループの種類を指定します。 |
| [IKEEXT_EM_SA_STATE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_em_sa_state)認証インターネット プロトコル (AuthIP) プロトコルの一部である拡張モード (EM) ネゴシエーション交換の状態。 |
| [IKEEXT_INTEGRITY_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_integrity_type)インターネット キー Exchange (IKE) メッセージと認証済みインターネット プロトコル (AuthIP) メッセージの整合性保護に使用されるハッシュ アルゴリズムの種類を指定します。 |
| [IKEEXT_KEY_MODULE_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_key_module_type)キー付けモジュールの種類を指定します。 |
| [IKEEXT_MM_SA_STATE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_mm_sa_state)認証インターネット プロトコル (AuthIP) プロトコルとインターネット キー 交換 (IKE) プロトコルの一部であるメイン モード (MM) ネゴシエーション交換の状態。 |
| [IKEEXT_QM_SA_STATE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_qm_sa_state)認証インターネット プロトコル (AuthIP) プロトコルとインターネット キー 交換 (IKE) プロトコルの一部であるクイック モード (QM) ネゴシエーション交換の状態。 |
| [IKEEXT_SA_ROLE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_sa_role)インターネット キー Exchange (IKE) と認証済みインターネット プロトコル (AuthIP) メイン モードまたはクイック モード ネゴシエーションのセキュリティ アソシエーション (SA) ロール。 |
| [INET_DISCARD_REASON](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-inet_discard_reason)トランスポート 層の 1 つによってデータが破棄される可能性のある理由を定義します。 |
| [IP_DISCARD_REASON](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-ip_discard_reason)ネットワーク レイヤーの 1 つによってデータが破棄される可能性のある理由を定義します。 |
| [IPSEC_AUTH_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_auth_type)データ配信元の認証と整合性保護のために IPsec SA で使用されるハッシュ アルゴリズムの種類を示します。 |
| [IPSEC_CIPHER_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_cipher_type)データプライバシーのために IPsec SA で使用される暗号化アルゴリズムの種類を示します。 |
| [IPSEC_FAILURE_POINT](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_failure_point)IPsec が失敗した時点。 |
| [IPSEC_PFS_GROUP](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_pfs_group)クイック モード PFS (Perfect Forward Secrecy) に使用する Diffie Hellman アルゴリズムを指定します。 |
| [IPSEC_SA_CONTEXT_EVENT_TYPE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_sa_context_event_type0)IPsec セキュリティ アソシエーション (SA) コンテキスト変更イベントの種類を指定します。 |
| [IPSEC_TOKEN_MODE](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_token_mode)トークンを取得できるさまざまな IPsec モード。 |
| [IPSEC_TOKEN_PRINCIPAL](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_token_principal)アクセス トークン プリンシパル。 |
| [IPSEC_TOKEN_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_token_type)IPsec トークンの種類。 |
| [IPSEC_TRAFFIC_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_traffic_type)記述する IPsec トラフィックの種類を指定します。 |
| [IPSEC_TRANSFORM_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_transform_type)IPsec セキュリティ アソシエーション (SA) 変換の種類を示します。 |

### Functions

| - |
| --- |
| [FWPM_CALLOUT_CHANGE_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_callout_change_callback0)吹き出し変更通知プロセスにカスタム動作を追加するために使用されます。 |
| [FWPM_CONNECTION_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_connection_callback0)接続オブジェクトのサブスクリプション プロセスにカスタム動作を追加するために使用されます。 |
| [FWPM_DYNAMIC_KEYWORD_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_dynamic_keyword_callback0)動的キーワード アドレス ([FW_DYNAMIC_KEYWORD_ADDRESS0](https://learn.microsoft.com/ja-jp/windows/win32/api/netfw/ns-netfw-fw_dynamic_keyword_address0)) オブジェクトへの変更に関する通知を使用して呼び出される、実装するコールバック関数。 |
| [FWPM_FILTER_CHANGE_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_filter_change_callback0)フィルター変更通知プロセスにカスタム動作を追加するために使用されます。 |
| [FWPM_NET_EVENT_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback0)Net イベント サブスクリプション プロセスにカスタム動作を追加するために使用されます。 (FWPM\_NET\_EVENT\_CALLBACK0) |
| [FWPM_NET_EVENT_CALLBACK1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback1)Net イベント サブスクリプション プロセスにカスタム動作を追加するために使用されます。 (FWPM\_NET\_EVENT\_CALLBACK1) |
| [FWPM_NET_EVENT_CALLBACK2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback2)Net イベント サブスクリプション プロセスにカスタム動作を追加するために使用されます。 (FWPM\_NET\_EVENT\_CALLBACK2) |
| [FWPM_NET_EVENT_CALLBACK3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback3)Net イベント サブスクリプション プロセスにカスタム動作を追加するためのコールバック関数。 |
| [FWPM_NET_EVENT_CALLBACK4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback4)Net イベント サブスクリプション プロセスにカスタム動作を追加するためのコールバック関数。 |
| [FWPM_PROVIDER_CHANGE_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_provider_change_callback0)プロバイダー変更通知プロセスにカスタム動作を追加します。 |
| [FWPM_PROVIDER_CONTEXT_CHANGE_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_provider_context_change_callback0)プロバイダー コンテキスト変更通知プロセスにカスタム動作を追加するために使用されます。 |
| [FWPM_SUBLAYER_CHANGE_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_sublayer_change_callback0)サブレイヤー変更通知プロセスにカスタム動作を追加するために使用されます。 |
| [FWPM_SYSTEM_PORTS_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_system_ports_callback0)カスタム動作をシステム ポート サブスクリプション プロセスに追加するために使用されます。 |
| [FWPM_VSWITCH_EVENT_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_vswitch_event_callback0)vSwitch イベント サブスクリプション プロセスにカスタム動作を追加するために使用されます。 |
| [FwpmCalloutAdd0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutadd0)新しい吹き出しオブジェクトをシステムに追加します。 |
| [FwpmCalloutCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutcreateenumhandle0)吹き出しオブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| FwpmCalloutDeleteById0 を する 吹き出しオブジェクトをシステムから削除します。 (FwpmCalloutDeleteById0) |
| FwpmCalloutDeleteByKey0 吹き出しオブジェクトをシステムから削除します。 (FwpmCalloutDeleteByKey0) |
| [FwpmCalloutDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutdestroyenumhandle0)FwpmCalloutCreateEnumHandle0 によって返されるハンドルを解放します。 |
| [FwpmCalloutEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutenum0)吹き出し列挙子から結果の次のページを返します。 |
| FwpmCalloutGetById0 を する 吹き出しオブジェクトを取得します。 (FwpmCalloutGetById0) |
| [FwpmCalloutGetByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutgetbykey0)吹き出しオブジェクトを取得します。 (FwpmCalloutGetByKey0) |
| FwpmCalloutGetSecurityInfoByKey0 を する 吹き出しオブジェクトのセキュリティ記述子のコピーを取得します。 |
| FwpmCalloutSetSecurityInfoByKey0 を する 吹き出しオブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmCalloutSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutsubscribechanges0)特定のコールアウトの変更に関する通知の配信を要求するために使用されます。 |
| [FwpmCalloutSubscriptionsGet0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutsubscriptionsget0)現在のすべての吹き出し変更通知サブスクリプションの配列を取得します。 |
| [FwpmCalloutUnsubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutunsubscribechanges0)吹き出しの変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。 |
| [FwpmConnectionCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectioncreateenumhandle0)接続オブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| [FwpmConnectionDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectiondestroyenumhandle0)FwpmConnectionCreateEnumHandle0 によって返されるハンドルを解放します。 |
| [FwpmConnectionEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionenum0)接続オブジェクト列挙子から結果の次のページを返します。 |
| [FwpmConnectionGetById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectiongetbyid0)接続オブジェクトを取得します。 |
| FwpmConnectionGetSecurityInfo0 を する 接続オブジェクト変更イベントのセキュリティ記述子のコピーを取得します。 |
| FwpmConnectionPolicyAdd0 を する 送信接続の表現型ルーティング ポリシーを構成できます。 |
| FwpmConnectionPolicyDeleteByKey0 を する FwpmConnectionPolicyAdd0 を呼び出したときに、FWPM\_PROVIDER\_CONTEXT::p roviderContextKey で指定された GUID で作成された接続ポリシーを削除します。 |
| FwpmConnectionSetSecurityInfo0 を する 接続オブジェクト変更イベントのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmConnectionSubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionsubscribe0)接続オブジェクトへの変更に関する通知の配信を要求するために使用されます。 |
| [FwpmConnectionSubscriptionsGet0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionsubscriptionsget0)現在のすべての接続オブジェクト変更通知サブスクリプションの配列を取得します。 |
| [FwpmConnectionUnsubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionunsubscribe0)接続オブジェクト変更イベント サブスクリプションを取り消し、通知の受信を停止するために使用されます。 |
| [FwpmDynamicKeywordSubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmdynamickeywordsubscribe0)特定の動的キーワード アドレス ([FW_DYNAMIC_KEYWORD_ADDRESS0](https://learn.microsoft.com/ja-jp/windows/win32/api/netfw/ns-netfw-fw_dynamic_keyword_address0)) オブジェクトへの変更に関する通知の配信を要求します。 |
| [FwpmDynamicKeywordUnsubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmdynamickeywordunsubscribe0)特定の動的キーワード アドレス ([FW_DYNAMIC_KEYWORD_ADDRESS0](https://learn.microsoft.com/ja-jp/windows/win32/api/netfw/ns-netfw-fw_dynamic_keyword_address0)) オブジェクトへの変更に関する通知の配信を取り消します。 |
| [FwpmEngineClose0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineclose0)フィルター エンジンへのセッションを閉じます。 |
| [FwpmEngineGetOption0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmenginegetoption0)フィルター エンジン オプションを取得します。 |
| [FwpmEngineGetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmenginegetsecurityinfo0)フィルター エンジンのセキュリティ記述子のコピーを取得します。 |
| [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineopen0)フィルター エンジンへのセッションを開きます。 |
| FwpmEngineSetOption0 を する フィルター エンジンの設定を変更します。 |
| [FwpmEngineSetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmenginesetsecurityinfo0)フィルター エンジンのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| FwpmFilterAdd0 を する 新しいフィルター オブジェクトをシステムに追加します。 |
| [FwpmFilterCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltercreateenumhandle0)フィルター オブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| [FwpmFilterDeleteById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterdeletebyid0)システムからフィルター オブジェクトを削除します。 (FwpmFilterDeleteById0) |
| FwpmFilterDeleteByKey0 を する システムからフィルター オブジェクトを削除します。 (FwpmFilterDeleteByKey0) |
| [FwpmFilterDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterdestroyenumhandle0)FwpmFilterCreateEnumHandle0 によって返されるハンドルを解放します。 (FwpmFilterDestroyEnumHandle0) |
| [FwpmFilterEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterenum0)フィルター列挙子から結果の次のページを返します。 |
| FwpmFilterGetById0 を する フィルター オブジェクトを取得します。 (FwpmFilterGetById0) |
| FwpmFilterGetByKey0 を する フィルター オブジェクトを取得します。 (FwpmFilterGetByKey0) |
| [FwpmFilterGetSecurityInfoByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltergetsecurityinfobykey0)フィルター オブジェクトのセキュリティ記述子のコピーを取得します。 |
| [FwpmFilterSetSecurityInfoByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltersetsecurityinfobykey0)フィルター オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmFilterSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltersubscribechanges0)特定のフィルターの変更に関する通知の配信を要求するために使用されます。 |
| [FwpmFilterSubscriptionsGet0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltersubscriptionsget0)現在のすべてのフィルター変更通知サブスクリプションの配列を取得します。 |
| [FwpmFilterUnsubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterunsubscribechanges0)フィルター変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。 |
| [FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfreememory0)Windows フィルタリング プラットフォーム (WFP) 関数によって割り当てられたメモリ リソースを解放するために使用されます。 |
| FwpmGetAppIdFromFileName0 を する ファイル名からアプリケーション識別子を取得します。 |
| [FwpmIPsecTunnelAdd0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd0)新しいインターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムに追加します。 (FwpmIpsecTunnelAdd0) |
| [FwpmIPsecTunnelAdd1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd1)新しいインターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムに追加します。 (FwpmIpsecTunnelAdd1) |
| [FwpmIPsecTunnelAdd2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd2)新しいインターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムに追加します。 (FwpmIPsecTunnelAdd2) |
| [FwpmIPsecTunnelAdd3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd3)新しいインターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムに追加します。 |
| [FwpmIPsecTunnelDeleteByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneldeletebykey0)インターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムから削除します。 |
| [FwpmLayerCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayercreateenumhandle0)レイヤー オブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| [FwpmLayerDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayerdestroyenumhandle0)FwpmFilterCreateEnumHandle0 によって返されるハンドルを解放します。 (FwpmLayerDestroyEnumHandle0) |
| [FwpmLayerEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayerenum0)レイヤー列挙子から結果の次のページを返します。 |
| [FwpmLayerGetById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayergetbyid0)レイヤー オブジェクトを取得します。 (FwpmLayerGetById0) |
| [FwpmLayerGetByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayergetbykey0)レイヤー オブジェクトを取得します。 (FwpmLayerGetByKey0) |
| [FwpmLayerGetSecurityInfoByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayergetsecurityinfobykey0)レイヤー オブジェクトのセキュリティ記述子のコピーを取得します。 |
| FwpmLayerSetSecurityInfoByKey0 を する レイヤー オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmNetEventCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventcreateenumhandle0)ネットワーク イベントのセットを列挙するために使用するハンドルを作成します。 |
| [FwpmNetEventDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventdestroyenumhandle0)FwpmNetEventCreateEnumHandle0 によって返されるハンドルを解放します。 |
| [FwpmNetEventEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum0)ネットワーク イベント列挙子から結果の次のページを返します。 (FwpmNetEventEnum0) |
| [FwpmNetEventEnum1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum1)ネットワーク イベント列挙子から結果の次のページを返します。 (FwpmNetEventEnum1) |
| [FwpmNetEventEnum2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum2)ネットワーク イベント列挙子から結果の次のページを返します。 (FwpmNetEventEnum2) |
| [FwpmNetEventEnum3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum3)ネットワーク イベント列挙子から結果の次のページを返します。 (FwpmNetEventEnum3) |
| [FwpmNetEventEnum4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum4)ネットワーク イベント列挙子から結果の次のページを取得します。 |
| [FwpmNetEventEnum5](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum5)ネットワーク イベント列挙子から結果の次のページを取得します。 |
| FwpmNetEventsGetSecurityInfo0 を する FwpmNetEventsGetSecurityInfo0 関数は、ネットワーク イベント オブジェクトのセキュリティ記述子のコピーを取得します。 |
| FwpmNetEventsSetSecurityInfo0 を する ネットワーク イベント オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmNetEventSubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe0)特定のネット イベントに関する通知の配信を要求するために使用されます。 (FwpmNetEventSubscribe0) |
| [FwpmNetEventSubscribe1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe1)特定のネット イベントに関する通知の配信を要求するために使用されます。 (FwpmNetEventSubscribe1) |
| FwpmNetEventSubscribe2 を する 特定のネット イベントに関する通知の配信を要求するために使用されます。 (FwpmNetEventSubscribe2) |
| [FwpmNetEventSubscribe3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe3)特定のネット イベントに関する通知の配信を要求するために使用されます。 |
| [FwpmNetEventSubscribe4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe4)特定のネット イベントに関する通知の配信を要求するために使用されます。 |
| FwpmNetEventSubscriptionsGet0 を する 現在のすべてのネット イベント通知サブスクリプションの配列を取得します。 |
| [FwpmNetEventUnsubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventunsubscribe0)ネット イベント サブスクリプションを取り消し、通知の受信を停止するために使用されます。 |
| FwpmProviderAdd0 を する 新しいプロバイダーをシステムに追加します。 |
| FwpmProviderContextAdd0 を する 新しいプロバイダー コンテキストをシステムに追加します。 (FwpmProviderContextAdd0) |
| [FwpmProviderContextAdd1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd1)新しいプロバイダー コンテキストをシステムに追加します。 (FwpmProviderContextAdd1) |
| [FwpmProviderContextAdd2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd2)新しいプロバイダー コンテキストをシステムに追加します。 (FwpmProviderContextAdd2) |
| [FwpmProviderContextAdd3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd3)新しいプロバイダー コンテキストをシステムに追加します。 |
| [FwpmProviderContextCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextcreateenumhandle0)プロバイダー コンテキストのセットを列挙するために使用するハンドルを作成します。 |
| [FwpmProviderContextDeleteById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextdeletebyid0)システムからプロバイダー コンテキストを削除します。 |
| [FwpmProviderContextDeleteByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextdeletebykey0)システムからプロバイダー コンテキストを削除します。 |
| [FwpmProviderContextDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextdestroyenumhandle0)FwpmProviderContextCreateEnumHandle0 によって返されるハンドルを解放します。 |
| [FwpmProviderContextEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum0)プロバイダー コンテキスト列挙子から結果の次のページを返します。 (FwpmProviderContextEnum0) |
| [FwpmProviderContextEnum1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum1)プロバイダー コンテキスト列挙子から結果の次のページを返します。 (FwpmProviderContextEnum1) |
| FwpmProviderContextEnum2 を する プロバイダー コンテキスト列挙子から結果の次のページを返します。 (FwpmProviderContextEnum2) |
| FwpmProviderContextEnum3 を する プロバイダー コンテキスト列挙子から結果の次のページを返します。 |
| [FwpmProviderContextGetById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid0)プロバイダー コンテキストを取得します。 (FwpmProviderContextGetById0) |
| [FwpmProviderContextGetById1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid1)プロバイダー コンテキストを取得します。 (FwpmProviderContextGetById1) |
| FwpmProviderContextGetById2 の プロバイダー コンテキストを取得します。 (FwpmProviderContextGetById2) |
| [FwpmProviderContextGetById3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid3)プロバイダー コンテキストを取得します。 |
| [FwpmProviderContextGetByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey0)プロバイダー コンテキストを取得します。 (FwpmProviderContextGetByKey0) |
| [FwpmProviderContextGetByKey1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey1)プロバイダー コンテキストを取得します。 (FwpmProviderContextGetByKey1) |
| [FwpmProviderContextGetByKey2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey2)プロバイダー コンテキストを取得します。 (FwpmProviderContextGetByKey2) |
| FwpmProviderContextGetByKey3 を する プロバイダー コンテキストを取得します。 |
| FwpmProviderContextGetSecurityInfoByKey0 を する プロバイダー コンテキスト オブジェクトのセキュリティ記述子のコピーを取得します。 |
| FwpmProviderContextSetSecurityInfoByKey0 の プロバイダー コンテキスト オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmProviderContextSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextsubscribechanges0)特定のプロバイダー コンテキストでの変更に関する通知の配信を要求するために使用されます。 |
| [FwpmProviderContextSubscriptionsGet0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextsubscriptionsget0)現在のすべてのプロバイダー コンテキスト変更通知サブスクリプションの配列を取得します。 |
| [FwpmProviderContextUnsubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextunsubscribechanges0)プロバイダー コンテキスト変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。 |
| [FwpmProviderCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercreateenumhandle0)プロバイダーのセットを列挙するために使用するハンドルを作成します。 |
| FwpmProviderDeleteByKey0 を する システムからプロバイダーを削除します。 |
| [FwpmProviderDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmproviderdestroyenumhandle0)FwpmProviderCreateEnumHandle0 によって返されるハンドルを解放します。 |
| FwpmProviderEnum0 を する プロバイダー列挙子から結果の次のページを返します。 |
| FwpmProviderGetByKey0 を する プロバイダーを取得します。 |
| FwpmProviderGetSecurityInfoByKey0 を する プロバイダー オブジェクトのセキュリティ記述子のコピーを取得します。 |
| [FwpmProviderSetSecurityInfoByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidersetsecurityinfobykey0)プロバイダー オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmProviderSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidersubscribechanges0)特定のプロバイダーの変更に関する通知の配信を要求するために使用されます。 |
| [FwpmProviderSubscriptionsGet0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidersubscriptionsget0)現在のすべてのプロバイダー変更通知サブスクリプションの配列を取得します。 |
| FwpmProviderUnsubscribeChanges0 を する プロバイダー変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。 |
| [FwpmSessionCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsessioncreateenumhandle0)セッション オブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| [FwpmSessionDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsessiondestroyenumhandle0)FwpmSessionCreateEnumHandle0 によって返されるハンドルを解放します。 |
| [FwpmSessionEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsessionenum0)セッション列挙子から結果の次のページを返します。 |
| FwpmSubLayerAdd0 を する 新しいサブレイヤーをシステムに追加します。 |
| [FwpmSubLayerCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayercreateenumhandle0)サブレイヤーのセットを列挙するために使用するハンドルを作成します。 |
| [FwpmSubLayerDeleteByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayerdeletebykey0)キーを使用してシステムからサブレイヤーを削除します。 |
| [FwpmSubLayerDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayerdestroyenumhandle0)FwpmSubLayerCreateEnumHandle0 によって返されるハンドルを解放します。 |
| [FwpmSubLayerEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayerenum0)サブレイヤー列挙子から結果の次のページを返します。 |
| [FwpmSubLayerGetByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayergetbykey0)サブレイヤーをキーで取得します。 |
| [FwpmSubLayerGetSecurityInfoByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayergetsecurityinfobykey0)サブレイヤーのセキュリティ記述子のコピーを取得します。 |
| FwpmSubLayerSetSecurityInfoByKey0 を する サブレイヤーのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmSubLayerSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayersubscribechanges0)特定のサブレイヤーの変更に関する通知の配信を要求するために使用されます。 |
| [FwpmSubLayerSubscriptionsGet0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayersubscriptionsget0)現在のすべてのサブレイヤー変更通知サブスクリプションの配列を取得します。 |
| FwpmSubLayerUnsubscribeChanges0 を する サブレイヤーの変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。 |
| FwpmSystemPortsGet0 を する すべてのシステム ポートの種類の配列を取得します。 |
| [FwpmSystemPortsSubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsystemportssubscribe0)特定のシステム ポートに関する通知の配信を要求するために使用されます。 |
| [FwpmSystemPortsUnsubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsystemportsunsubscribe0)システム ポート サブスクリプションを取り消し、通知の受信を停止するために使用されます。 |
| FwpmTransactionAbort0 を する 現在のセッション内の現在のトランザクションを中止およびロールバックします。 |
| [FwpmTransactionBegin0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmtransactionbegin0)現在のセッション内で明示的なトランザクションを開始します。 |
| [FwpmTransactionCommit0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmtransactioncommit0)現在のセッション内の現在のトランザクションをコミットします。 |
| [FwpmvSwitchEventsGetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmvswitcheventsgetsecurityinfo0)vSwitch イベントのセキュリティ記述子のコピーを取得します。 |
| FwpmvSwitchEventsSetSecurityInfo0 の vSwitch イベントのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmvSwitchEventSubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmvswitcheventsubscribe0)特定の vSwitch イベントに関する通知の配信を要求するために使用されます。 |
| FwpmvSwitchEventUnsubscribe0 を する vSwitch イベント サブスクリプションを取り消し、通知の受信を停止するために使用されます。 |
| [FWPS_CALLOUT_BOOTTIME_CALLOUT_DELETE_NOTIFY_FN0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_boottime_callout_delete_notify_fn0)未定 |
| [FWPS_CALLOUT_CLASSIFY_FN0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_classify_fn0)フィルター エンジンは、吹き出しによって処理されるデータがある場合は常に、吹き出しの classifyFn0 吹き出し関数を呼び出します。 |
| [FWPS_CALLOUT_CLASSIFY_FN1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_classify_fn1)フィルター エンジンは、吹き出しによって処理されるデータがある場合は常に、吹き出しの classifyFn1 吹き出し関数を呼び出します。 |
| [FWPS_CALLOUT_CLASSIFY_FN2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_classify_fn2)フィルター エンジンは、吹き出しによって処理されるデータがある場合は常に、吹き出しの classifyFn2 吹き出し関数を呼び出します。 |
| [FWPS_CALLOUT_CLASSIFY_FN3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_classify_fn3)未定 |
| [FWPS_CALLOUT_FLOW_DELETE_NOTIFY_FN0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_flow_delete_notify_fn0)フィルター エンジンは、吹き出しの flowDeleteFn 吹き出し関数を呼び出して、吹き出しによって処理されているデータ フローが終了していることを吹き出しに通知します。 |
| [FWPS_CALLOUT_NOTIFY_FN0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_notify_fn0)フィルター エンジンは、吹き出しに関連付けられているイベントについてコールアウト ドライバーに通知する吹き出しの notifyFn0 吹き出し関数を呼び出します。 |
| [FWPS_CALLOUT_NOTIFY_FN1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_notify_fn1)フィルター エンジンは、吹き出しの **notifyFn1** 吹き出し関数を呼び出し、吹き出しに関連付けられているイベントについて吹き出しドライバーに通知します。 |
| [FWPS_CALLOUT_NOTIFY_FN2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_notify_fn2)フィルター エンジンは、吹き出しに関連付けられているイベントについてコールアウト ドライバーに通知する吹き出しの notifyFn2 吹き出し関数を呼び出します。 |
| [FWPS_CALLOUT_NOTIFY_FN3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_notify_fn3)未定 |
| [FWPS_IS_L2_METADATA_FIELD_PRESENT](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwps_is_l2_metadata_field_present)未定 |
| [FWPS_IS_METADATA_FIELD_PRESENT](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwps_is_metadata_field_present)未定 |
| [FwpsAleEndpointCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointcreateenumhandle0)他のアプリケーション レイヤー強制 (ALE) エンドポイント関数と共に使用してエンドポイント データを列挙できるハンドルを作成します。 |
| [FwpsAleEndpointDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointdestroyenumhandle0)FwpsAleEndpointCreateEnumHandle0 を呼び出して作成されたエンドポイント列挙ハンドルを破棄します。 |
| [FwpsAleEndpointEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointenum0)アプリケーション レイヤー強制 (ALE) エンドポイントを列挙します。 |
| [FwpsAleEndpointGetById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointgetbyid0)アプリケーション レイヤー強制 (ALE) エンドポイントに関する情報を取得します。 |
| [FwpsAleEndpointGetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointgetsecurityinfo0)アプリケーション 層強制 (ALE) エンドポイント列挙セッションに関するセキュリティ情報を取得します。 |
| [FwpsAleEndpointSetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointsetsecurityinfo0)アプリケーション層強制 (ALE) エンドポイント列挙セッションに関するセキュリティ情報を設定します。 |
| [FwpsOpenToken0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsopentoken0)アクセス トークンを開きます。 |
| [IkeextGetStatistics0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextgetstatistics0)インターネット キー交換 (IKE) と認証済みインターネット プロトコル (AuthIP) の統計情報を取得します。 (IkeextGetStatistics0) |
| [IkeextGetStatistics1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextgetstatistics1)インターネット キー交換 (IKE) と認証済みインターネット プロトコル (AuthIP) の統計情報を取得します。 (IkeextGetStatistics1) |
| [IkeextSaCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsacreateenumhandle0)インターネット キー Exchange (IKE) オブジェクトと認証済みインターネット プロトコル (AuthIP) セキュリティ アソシエーション (SA) オブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| [IkeextSaDbGetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsadbgetsecurityinfo0)IkeextSaDbGetSecurityInfo0 関数は、セキュリティ アソシエーション (SA) データベースのセキュリティ記述子のコピーを取得します。 |
| [IkeextSaDbSetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsadbsetsecurityinfo0)IkeextSaDbSetSecurityInfo0 関数は、IKE/AuthIP セキュリティ アソシエーション データベースのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [IkeextSaDeleteById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsadeletebyid0)IkeextSaDeleteById0 関数は、データベースからセキュリティ アソシエーション (SA) を削除します。 |
| [IkeextSaDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsadestroyenumhandle0)IkeextSaCreateEnumHandle0 によって返されるハンドルを解放します。 |
| [IkeextSaEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsaenum0)IKE/AuthIP セキュリティ アソシエーション (SA) 列挙子からの結果の次のページを返します。 (IkeextSaEnum0) |
| [IkeextSaEnum1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsaenum1)IKE/AuthIP セキュリティ アソシエーション (SA) 列挙子からの結果の次のページを返します。 (IkeextSaEnum1) |
| [IkeextSaEnum2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsaenum2)IKE/AuthIP セキュリティ アソシエーション (SA) 列挙子からの結果の次のページを返します。 (IkeextSaEnum2) |
| [IkeextSaGetById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsagetbyid0)データベースから IKE/AuthIP セキュリティ アソシエーション (SA) を取得します。 (IkeextSaGetById0) |
| [IkeextSaGetById1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsagetbyid1)データベースから IKE/AuthIP セキュリティ アソシエーション (SA) を取得します。 (IkeextSaGetById1) |
| [IkeextSaGetById2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsagetbyid2)データベースから IKE/AuthIP セキュリティ アソシエーション (SA) を取得します。 (IkeextSaGetById2) |
| [IPSEC_KEY_MANAGER_DICTATE_KEY0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-ipsec_key_manager_dictate_key0)トラステッド 中継エージェント (TIA) によって使用され、ネゴシエートされる SA のキーを指定します。 |
| [IPSEC_KEY_MANAGER_KEY_DICTATION_CHECK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-ipsec_key_manager_key_dictation_check0)信頼された仲介エージェント (TIA) がネゴシエートされる SA のキーを指示するかどうかを示します。 |
| [IPSEC_KEY_MANAGER_NOTIFY_KEY0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-ipsec_key_manager_notify_key0)ネゴシエートされている SA のキーを信頼された仲介エージェント (TIA) に通知するために使用されます。 |
| [IPSEC_SA_CONTEXT_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-ipsec_sa_context_callback0)IPsec セキュリティ アソシエーション (SA) コンテキスト サブスクリプション プロセスにカスタム動作を追加するために使用されます。 |
| [IPsecDospGetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecdospgetsecurityinfo0)IPsec DoS Protection データベースのセキュリティ記述子のコピーを取得します。 |
| IPsecDospGetStatistics0 を する IPsecDospGetStatistics0 関数は、インターネット プロトコル セキュリティ (IPsec) DoS Protection の統計情報を取得します。 |
| [IPsecDospSetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecdospsetsecurityinfo0)IPsecDospSetSecurityInfo0 関数は、IPsec DoS Protection データベースのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [IPsecDospStateCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecdospstatecreateenumhandle0)IPsec DoS Protection オブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| [IPsecDospStateDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecdospstatedestroyenumhandle0)IPsecDospStateCreateEnumHandle0 によって返されるハンドルを解放します。 |
| [IPsecDospStateEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecdospstateenum0)IPsec DoS Protection 状態列挙子から結果の次のページを返します。 各 IPsec DoS Protection 状態エントリは、IPsec DoS Protection 認証チェックに正常に合格したフローに対応します。 |
| [IPsecGetStatistics0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecgetstatistics0)インターネット プロトコル セキュリティ (IPsec) の統計情報を取得します。 (IPsecGetStatistics0) |
| IPsecGetStatistics1 の インターネット プロトコル セキュリティ (IPsec) の統計情報を取得します。 (IPsecGetStatistics1) |
| [IPsecKeyManagerAddAndRegister0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanageraddandregister0)信頼された中継エージェント (TIA) を IPsec に登録します。 |
| [IPsecKeyManagerGetSecurityInfoByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanagergetsecurityinfobykey0)キー マネージャーへのアクセスを制御するセキュリティ記述子のコピーを取得します。 |
| [IPsecKeyManagerSetSecurityInfoByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanagersetsecurityinfobykey0)キー マネージャーへのアクセスを制御するセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| IPsecKeyManagersGet0 を する 現在の信頼された仲介エージェント (TIA) の一覧を返します。 |
| [IPsecKeyManagerUnregisterAndDelete0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanagerunregisteranddelete0)以前に IPsec に登録されていた信頼された仲介エージェント (TIA) の登録を解除します。 |
| IPsecSaContextAddInbound0 の IPsecSaContextAddInbound0 関数は、既存の SA コンテキストに受信 IPsec セキュリティ アソシエーション (SA) バンドルを追加します。注 IPsecSaContextAddInbound0 は、Windows Vista で使用される IPsecSaContextAddInbound の特定の実装です。 |
| [IPsecSaContextAddInbound1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextaddinbound1)IPsecSaContextAddInbound1 関数は、既存の SA コンテキストに受信 IPsec セキュリティ アソシエーション (SA) バンドルを追加します。IPsecSaContextAddInbound1 は、Windows 7 以降で使用される IPsecSaContextAddInbound の特定の実装です。 |
| [IPsecSaContextAddOutbound0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextaddoutbound0)IPsecSaContextAddOutbound0 関数は、既存の SA コンテキストに送信 IPsec セキュリティ アソシエーション (SA) バンドルを追加します。注 IPsecSaContextAddOutbound0 は、Windows Vista で使用される IPsecSaContextAddOutbound の特定の実装です。 |
| IPsecSaContextAddOutbound1 の IPsecSaContextAddOutbound1 関数は、既存の SA コンテキストに送信 IPsec セキュリティ アソシエーション (SA) バンドルを追加します。注 IPsecSaContextAddOutbound1 は、Windows 7 以降で使用される IPsecSaContextAddOutbound の特定の実装です。 |
| [IPsecSaContextCreate0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextcreate0)IPsec セキュリティ アソシエーション (SA) コンテキストを作成します。 (IPsecSaContextCreate0) |
| [IPsecSaContextCreate1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextcreate1)IPsec セキュリティ アソシエーション (SA) コンテキストを作成します。 (IPsecSaContextCreate1) |
| [IPsecSaContextCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextcreateenumhandle0)IPsec セキュリティ アソシエーション (SA) コンテキスト オブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| [IPsecSaContextDeleteById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextdeletebyid0)IPsec セキュリティ アソシエーション (SA) コンテキストを削除します。 |
| [IPsecSaContextDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextdestroyenumhandle0)IPsecSaContextCreateEnumHandle0 によって返されるハンドルを解放します。 |
| IPsecSaContextEnum0 の IPsec セキュリティ アソシエーション (SA) コンテキスト列挙子から結果の次のページを返します。 (IPsecSaContextEnum0) |
| [IPsecSaContextEnum1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextenum1)IPsec セキュリティ アソシエーション (SA) コンテキスト列挙子から結果の次のページを返します。 (IPsecSaContextEnum1) |
| IPsecSaContextExpire0 の IPsec セキュリティ アソシエーション (SA) コンテキストの有効期限が切れる必要があることを示します。 |
| [IPsecSaContextGetById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextgetbyid0)IPsec セキュリティ アソシエーション (SA) コンテキストを取得します。 (IPsecSaContextGetById0) |
| [IPsecSaContextGetById1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextgetbyid1)IPsec セキュリティ アソシエーション (SA) コンテキストを取得します。 (IPsecSaContextGetById1) |
| IPsecSaContextGetSpi0 の セキュリティ アソシエーション (SA) コンテキストのセキュリティ パラメーター インデックス (SPI) を取得します。 (IPsecSaContextGetSpi0) |
| [IPsecSaContextGetSpi1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextgetspi1)セキュリティ アソシエーション (SA) コンテキストのセキュリティ パラメーター インデックス (SPI) を取得します。 (IPsecSaContextGetSpi1) |
| IPsecSaContextSetSpi0 の セキュリティ アソシエーション (SA) コンテキストのセキュリティ パラメーター インデックス (SPI) を設定します。 |
| IPsecSaContextSubscribe0 の 特定の IPsec セキュリティ アソシエーション (SA) コンテキストに関する通知の配信を要求するために使用されます。 |
| [IPsecSaContextSubscriptionsGet0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextsubscriptionsget0)現在のすべての IPsec セキュリティ アソシエーション (SA) 変更通知サブスクリプションの配列を取得します。 |
| IPsecSaContextUnsubscribe0 の IPsec セキュリティ アソシエーション (SA) の変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。 |
| IPsecSaContextUpdate0 の IPsec セキュリティ アソシエーション (SA) コンテキストを更新します。 |
| [IPsecSaCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacreateenumhandle0)インターネット プロトコル セキュリティ (IPsec) セキュリティ アソシエーション (SA) オブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| IPsecSaDbGetSecurityInfo0 の IPsec セキュリティ アソシエーション (SA) データベースのセキュリティ記述子のコピーを取得します。 |
| IPsecSaDbSetSecurityInfo0 の IPsec セキュリティ アソシエーション データベースのセキュリティ記述子に、指定されたセキュリティ情報を設定します。 |
| [IPsecSaDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsadestroyenumhandle0)IPsecSaCreateEnumHandle0 によって返されるハンドルを解放します。 |
| IPsecSaEnum0 を する IPsec セキュリティ アソシエーション (SA) 列挙子から結果の次のページを返します。 (IPsecSaEnum0) |
| IPsecSaEnum1 を する IPsec セキュリティ アソシエーション (SA) 列挙子から結果の次のページを返します。 (IPsecSaEnum1) |

### 構造

| - |
| --- |
| [FWP_BYTE_ARRAY16](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array16)正確に 16 バイトの配列を格納します。 |
| [FWP_BYTE_ARRAY6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array6)正確に 6 バイトの配列を格納します。 引っ込み思案。 |
| [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob)可変バイト数を含む配列を格納します。 |
| [FWP_CONDITION_VALUE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_condition_value0)一致するフィルターのテスト時にフィルター条件で使用される値を格納します。 |
| [FWP_RANGE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_range0)値の範囲を指定します。 |
| [FWP_TOKEN_INFORMATION](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_token_information)FWP\_TOKEN\_INFORMATION構造体は、ユーザー モード分類に使用される一連のセキュリティ識別子を定義します。 |
| [FWP_V4_ADDR_AND_MASK](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_v4_addr_and_mask)ホストの順序で IPv4 アドレスとマスクを指定します。 |
| [FWP_V6_ADDR_AND_MASK](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_v6_addr_and_mask)IPv6 アドレスとマスクを指定します。 |
| [FWP_VALUE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_value0)複数の異なるデータ型のいずれかを指定できるデータ値を定義します。 |
| [FWPM_ACTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_action0)すべてのフィルター条件が true の場合に実行されるアクションを指定します。 |
| [FWPM_CALLOUT_CHANGE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_change0)サブスクライバーにディスパッチされる変更通知を指定します。 |
| [FWPM_CALLOUT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_enum_template0)吹き出しの列挙を制限するために使用されます。 |
| [FWPM_CALLOUT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_subscription0)変更通知のサブスクライブに使用されます。 (FWPM\_CALLOUT\_SUBSCRIPTION0) |
| [FWPM_CALLOUT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_callout0)吹き出しに関連付けられている状態を格納します。 |
| [FWPM_CLASSIFY_OPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_classify_option0)FWPM\_CLASSIFY\_OPTION0構造体。 |
| [FWPM_CLASSIFY_OPTIONS0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_classify_options0)FWPM\_CLASSIFY\_OPTIONS0構造体は、FWPM\_CLASSIFY\_OPTION0構造体を格納するために使用されます。 |
| [FWPM_CONNECTION_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_connection_enum_template0)接続オブジェクトの列挙を制限するために使用されます。 |
| [FWPM_CONNECTION_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_connection_subscription0)接続オブジェクトに関する通知のサブスクライブに使用される情報を格納します。 |
| [FWPM_CONNECTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_connection0)接続オブジェクトに関連付けられている状態を格納します。 |
| [FWPM_DISPLAY_DATA0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwpm_display_data0)オプションのフレンドリ名と、オブジェクトの説明 (省略可能) を格納します。 |
| [FWPM_FIELD0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_field0)フィールドのスキーマ情報を指定します。 |
| [FWPM_FILTER_CHANGE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_change0)サブスクライバーにディスパッチされた変更通知を格納します。 |
| [FWPM_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_condition0)アクションを実行するために true にする必要があるフィルター条件を表します。 |
| [FWPM_FILTER_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_enum_template0)フィルターの列挙に使用されます。 |
| [FWPM_FILTER_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_subscription0)変更通知をサブスクライブするために使用されます。 |
| [FWPM_FILTER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter0)フィルターに関連付けられている状態を格納します。 |
| [FWPM_LAYER_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_layer_enum_template0)レイヤーの列挙に使用されます。 |
| [FWPM_LAYER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_layer0)レイヤーのスキーマ情報。 |
| [FWPM_NET_EVENT_CAPABILITY_ALLOW0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_capability_allow0)アプリ コンテナーのネットワーク機能に関連して許可されるネットワーク トラフィックに関する情報が含まれています。 |
| [FWPM_NET_EVENT_CAPABILITY_DROP0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_capability_drop0)アプリ コンテナーのネットワーク機能に関連して破棄されたネットワーク トラフィックに関する情報が含まれています。 |
| [FWPM_NET_EVENT_CLASSIFY_ALLOW0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_allow0)WFP 分類エンジンによって適用される許可されたトラフィックを説明する情報が含まれます。 |
| [FWPM_NET_EVENT_CLASSIFY_DROP_MAC0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop_mac0)MAC レイヤーのドロップ エラーを説明する情報が含まれています。 |
| [FWPM_NET_EVENT_CLASSIFY_DROP0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop0)レイヤーのドロップ エラーを説明する情報が含まれています。 (FWPM\_NET\_EVENT\_CLASSIFY\_DROP0) |
| [FWPM_NET_EVENT_CLASSIFY_DROP1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop1)レイヤーのドロップ エラーを説明する情報が含まれています。 (FWPM\_NET\_EVENT\_CLASSIFY\_DROP1) |
| [FWPM_NET_EVENT_CLASSIFY_DROP2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop2)レイヤーのドロップ エラーを説明する情報が含まれています。 (FWPM\_NET\_EVENT\_CLASSIFY\_DROP2) |
| [FWPM_NET_EVENT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_enum_template0)ネット イベントの列挙に使用されます。 |
| [FWPM_NET_EVENT_HEADER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header0)すべてのイベントに共通する情報。 |
| [FWPM_NET_EVENT_HEADER1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header1)すべてのイベントに共通する情報。 引っ込み思案。 |
| [FWPM_NET_EVENT_HEADER2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header2)すべてのイベントに共通する情報が含まれます。 (FWPM\_NET\_EVENT\_HEADER2) |
| [FWPM_NET_EVENT_HEADER3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header3)すべてのイベントに共通する情報が含まれます。 (FWPM\_NET\_EVENT\_HEADER3) |
| [FWPM_NET_EVENT_IKEEXT_EM_FAILURE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_em_failure0)FWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE0構造体には、IKE 拡張モード (EM) エラーを説明する情報が含まれています。FWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE0は、Windows Vista で使用されるFWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILUREの特定の実装であることに注意してください。 |
| [FWPM_NET_EVENT_IKEEXT_EM_FAILURE1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_em_failure1)FWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE1構造体には、IKE 拡張モード (EM) エラーを説明する情報が含まれています。FWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE1は、Windows 7 以降で使用されるFWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILUREの具体的な実装です。 |
| [FWPM_NET_EVENT_IKEEXT_MM_FAILURE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_mm_failure0)IKE/AuthIP メイン モード (MM) エラーについて説明する情報が含まれています。 (FWPM\_NET\_EVENT\_IKEEXT\_MM\_FAILURE0) |
| [FWPM_NET_EVENT_IKEEXT_MM_FAILURE1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_mm_failure1)IKE/AuthIP メイン モード (MM) エラーについて説明する情報が含まれています。 (FWPM\_NET\_EVENT\_IKEEXT\_MM\_FAILURE1) |
| [FWPM_NET_EVENT_IKEEXT_QM_FAILURE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_qm_failure0)IKE/AuthIP クイック モード (QM) エラーを説明する情報が含まれています。 |
| [FWPM_NET_EVENT_IKEEXT_QM_FAILURE1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_qm_failure1)IKE/AuthIP クイック モード (QM) エラーを説明する情報が含まれています。 FWPM\_NET\_EVENT\_IKEEXT\_QM\_FAILURE0も利用できます。 |
| [FWPM_NET_EVENT_IPSEC_DOSP_DROP0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ipsec_dosp_drop0)IPsec DoS Protection ドロップ イベントについて説明する情報が含まれています。 |
| [FWPM_NET_EVENT_IPSEC_KERNEL_DROP0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ipsec_kernel_drop0)IPsec カーネル ドロップ イベントについて説明する情報が含まれています。 |
| [FWPM_NET_EVENT_LPM_PACKET_ARRIVAL0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_lpm_packet_arrival0)IPSec セキュリティ パラメーター インデックス (SPI) の値について説明する情報が含まれています。 |
| [FWPM_NET_EVENT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_subscription0)ネットワーク イベントに関する通知のサブスクライブに使用される情報を格納します。 |
| [FWPM_NET_EVENT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event0)すべてのイベントの種類に関する情報が含まれています。 (FWPM\_NET\_EVENT0) |
| [FWPM_NET_EVENT1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event1)すべてのイベントの種類に関する情報が含まれています。 (FWPM\_NET\_EVENT1) |
| [FWPM_NET_EVENT2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event2)すべてのイベントの種類に関する情報が含まれています。 (FWPM\_NET\_EVENT2) |
| [FWPM_NET_EVENT3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event3)すべてのイベントの種類に関する情報が含まれています。 (FWPM\_NET\_EVENT3) |
| [FWPM_NET_EVENT4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event4)すべてのイベントの種類に関する情報が含まれています。 FWPM\_NET\_EVENT3とFWPM\_NET\_EVENT2を利用できます。 Windows 7 では、FWPM\_NET\_EVENT1を使用できます。 Windows Vista では、FWPM\_NET\_EVENT0を使用できます。 |
| [FWPM_NET_EVENT5](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event5)すべてのイベントの種類に関する情報が含まれています。 FWPM\_NET\_EVENT4、FWPM\_NET\_EVENT3、およびFWPM\_NET\_EVENT2を使用できます。 Windows 7 では、FWPM\_NET\_EVENT1を使用できます。 Windows Vista では、FWPM\_NET\_EVENT0を使用できます。 |
| [FWPM_NETWORK_CONNECTION_POLICY_SETTING0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_network_connection_policy_setting0)接続ポリシー設定の型と値のペアを格納します。 |
| [FWPM_NETWORK_CONNECTION_POLICY_SETTINGS0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_network_connection_policy_settings0)FWPM\_NETWORK\_CONNECTION\_POLICY\_SETTING0値の配列と、その配列内の要素の数を格納します。 |
| [FWPM_PROVIDER_CHANGE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_change0)サブスクライバーにディスパッチされた変更通知。 (FWPM\_PROVIDER\_CHANGE0) |
| [FWPM_PROVIDER_CONTEXT_CHANGE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_change0)サブスクライバーにディスパッチされた変更通知。 (FWPM\_PROVIDER\_CONTEXT\_CHANGE0) |
| [FWPM_PROVIDER_CONTEXT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_enum_template0)プロバイダー コンテキストの列挙に使用されます。 |
| [FWPM_PROVIDER_CONTEXT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_subscription0)変更通知のサブスクライブに使用されます。 (FWPM\_PROVIDER\_CONTEXT\_SUBSCRIPTION0) |
| [FWPM_PROVIDER_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context0)プロバイダー コンテキストに関連付けられている状態を格納します。 (FWPM\_PROVIDER\_CONTEXT0) |
| [FWPM_PROVIDER_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context1)プロバイダー コンテキストに関連付けられている状態を格納します。 (FWPM\_PROVIDER\_CONTEXT1) |
| [FWPM_PROVIDER_CONTEXT2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2)プロバイダー コンテキストに関連付けられている状態を格納します。 (FWPM\_PROVIDER\_CONTEXT2) |
| [FWPM_PROVIDER_CONTEXT3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context3)プロバイダー コンテキストに関連付けられている状態を格納します。 FWPM\_PROVIDER\_CONTEXT0、FWPM\_PROVIDER\_CONTEXT1、およびFWPM\_PROVIDER\_CONTEXT2を使用できます。 |
| [FWPM_PROVIDER_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_enum_template0)プロバイダーの列挙に使用されます。 |
| [FWPM_PROVIDER_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_subscription0)変更通知のサブスクライブに使用されます。 (FWPM\_PROVIDER\_SUBSCRIPTION0) |
| [FWPM_PROVIDER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider0)ポリシー プロバイダーに関連付けられている状態を格納します。 |
| [FWPM_SESSION_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_session_enum_template0)セッションの列挙に使用されます。 |
| [FWPM_SESSION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_session0)クライアント セッションに関連付けられている状態を格納します。 |
| [FWPM_SUBLAYER_CHANGE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_change0)サブスクライバーにディスパッチされた変更通知。 (FWPM\_SUBLAYER\_CHANGE0) |
| [FWPM_SUBLAYER_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_enum_template0)サブレイヤーの列挙に使用されます。 |
| [FWPM_SUBLAYER_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_subscription0)変更通知のサブスクライブに使用されます。 (FWPM\_SUBLAYER\_SUBSCRIPTION0) |
| [FWPM_SUBLAYER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer0)サブレイヤーに関連付けられている状態を格納します。 |
| [FWPM_SYSTEM_PORTS_BY_TYPE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_system_ports_by_type0)FWPM\_SYSTEM\_PORTS\_BY\_TYPE0構造体。 |
| [FWPM_SYSTEM_PORTS0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_system_ports0)FWPM\_SYSTEM\_PORTS0構造体。 |
| [FWPM_VSWITCH_EVENT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_vswitch_event_subscription0)vSwitch イベントに関する通知のサブスクライブに使用される情報を格納します。 |
| [FWPM_VSWITCH_EVENT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_vswitch_event0)vSwitch イベントに関する情報が含まれています。 |
| [FWPS_INCOMING_METADATA_VALUES0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ns-fwpsu-fwps_incoming_metadata_values0)フィルター エンジンが吹き出しの classifyFn 吹き出し関数に渡すメタデータ値を定義します。 |
| [IKEEXT_AUTHENTICATION_METHOD0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_authentication_method0)IKE/AuthIP 認証のさまざまなパラメーターを指定します。 |
| [IKEEXT_AUTHENTICATION_METHOD1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_authentication_method1)IKE/Authip 認証のさまざまなパラメーターを指定します。 (IKEEXT\_AUTHENTICATION\_METHOD1) |
| [IKEEXT_AUTHENTICATION_METHOD2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_authentication_method2)IKE/Authip 認証のさまざまなパラメーターを指定します。 (IKEEXT\_AUTHENTICATION\_METHOD2) |
| [IKEEXT_CERT_EKUS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cert_ekus0)証明書の拡張キー使用法 (EKU) プロパティに関する情報が含まれています。 |
| [IKEEXT_CERT_NAME0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cert_name0)認証方法の証明書の選択 "サブジェクト" 条件を指定します。 |
| [IKEEXT_CERT_ROOT_CONFIG0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cert_root_config0)IKE、AuthIP、または IKEv2 証明書のルート構成を格納します。 |
| [IKEEXT_CERTIFICATE_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication0)証明書を使用した認証のさまざまなパラメーターを指定するために使用されます。 (IKEEXT\_CERTIFICATE\_AUTHENTICATION0) |
| [IKEEXT_CERTIFICATE_AUTHENTICATION1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication1)証明書を使用した認証のさまざまなパラメーターを指定するために使用されます。 (IKEEXT\_CERTIFICATE\_AUTHENTICATION1) |
| [IKEEXT_CERTIFICATE_AUTHENTICATION2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication2)証明書を使用した認証のさまざまなパラメーターを指定するために使用されます。 (IKEEXT\_CERTIFICATE\_AUTHENTICATION2) |
| [IKEEXT_CERTIFICATE_CREDENTIAL0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_credential0)証明書認証に固有の資格情報を格納するために使用されます。 (IKEEXT\_CERTIFICATE\_CREDENTIAL0) |
| [IKEEXT_CERTIFICATE_CREDENTIAL1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_credential1)証明書認証に固有の資格情報を格納するために使用されます。 (IKEEXT\_CERTIFICATE\_CREDENTIAL1) |
| [IKEEXT_CERTIFICATE_CRITERIA0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_criteria0)認証方法に適用する一連の条件が含まれています。 |
| [IKEEXT_CIPHER_ALGORITHM0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cipher_algorithm0)IKE/AuthIP 暗号化アルゴリズムに関する情報を格納します。 |
| [IKEEXT_COMMON_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_common_statistics0)IKE と Authip に共通するさまざまな統計情報。 (IKEEXT\_COMMON\_STATISTICS0) |
| [IKEEXT_COMMON_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_common_statistics1)IKE、Authip、IKEv2 に共通するさまざまな統計情報。 |
| [IKEEXT_COOKIE_PAIR0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cookie_pair0)IKE/Authip Cookie のペアを格納するために使用されます。 |
| [IKEEXT_CREDENTIAL_PAIR0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credential_pair0)認証に使用される資格情報を格納するために使用されます。 (IKEEXT\_CREDENTIAL\_PAIR0) |
| [IKEEXT_CREDENTIAL_PAIR1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credential_pair1)認証に使用される資格情報を格納するために使用されます。 (IKEEXT\_CREDENTIAL\_PAIR1) |
| [IKEEXT_CREDENTIAL_PAIR2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credential_pair2)認証に使用される資格情報を格納するために使用されます。 (IKEEXT\_CREDENTIAL\_PAIR2) |
| [IKEEXT_CREDENTIAL0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credential0)認証に使用される資格情報を格納するために使用されます。 (IKEEXT\_CREDENTIAL0) |
| [IKEEXT_CREDENTIAL1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credential1)認証に使用される資格情報を格納するために使用されます。 (IKEEXT\_CREDENTIAL1) |
| [IKEEXT_CREDENTIAL2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credential2)認証に使用される資格情報を格納するために使用されます。 (IKEEXT\_CREDENTIAL2) |
| [IKEEXT_CREDENTIALS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credentials0)複数の資格情報ペアを格納するために使用されます。 (IKEEXT\_CREDENTIALS0) |
| [IKEEXT_CREDENTIALS1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credentials1)複数の資格情報ペアを格納するために使用されます。 (IKEEXT\_CREDENTIALS1) |
| [IKEEXT_CREDENTIALS2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credentials2)複数の資格情報ペアを格納するために使用されます。 (IKEEXT\_CREDENTIALS2) |
| [IKEEXT_EAP_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_eap_authentication0)拡張認証プロトコル (EAP) 認証に必要な情報を格納します。 |
| [IKEEXT_EM_POLICY0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_em_policy0)AuthIP の拡張モード ネゴシエーション ポリシーを格納するために使用されます。 (IKEEXT\_EM\_POLICY0) |
| [IKEEXT_EM_POLICY1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_em_policy1)AuthIP の拡張モード ネゴシエーション ポリシーを格納するために使用されます。 (IKEEXT\_EM\_POLICY1) |
| [IKEEXT_EM_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_em_policy2)AuthIP の拡張モード ネゴシエーション ポリシーを格納するために使用されます。 (IKEEXT\_EM\_POLICY2) |
| [IKEEXT_INTEGRITY_ALGORITHM0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_integrity_algorithm0)IKE/AuthIP ハッシュ アルゴリズムを格納します。 |
| [IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_common_statistics0)IKE と Authip に共通するさまざまな統計情報。 (IKEEXT\_IP\_VERSION\_SPECIFIC\_COMMON\_STATISTICS0) |
| [IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_common_statistics1)キー モジュールに共通するさまざまな統計情報 (IKE、Authip、IKEv2)。 |
| [IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_keymodule_statistics0)キー モジュールと IP バージョンに固有のさまざまな統計情報。 |
| [IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_keymodule_statistics1)キー モジュール (IKE、Authip、IKEv2) および IP バージョンに固有のさまざまな統計情報。 |
| [IKEEXT_IPV6_CGA_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ipv6_cga_authentication0)IPV6 暗号化によって生成されたアドレス (CGA) 認証のさまざまなパラメーターを指定するために使用されます。 |
| [IKEEXT_KERBEROS_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_kerberos_authentication0)事前共有キー認証に必要な情報が含まれています。 (IKEEXT\_KERBEROS\_AUTHENTICATION0) |
| [IKEEXT_KERBEROS_AUTHENTICATION1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_kerberos_authentication1)事前共有キー認証に必要な情報が含まれています。 (IKEEXT\_KERBEROS\_AUTHENTICATION1) |
| [IKEEXT_KEYMODULE_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_keymodule_statistics0)キーモジュールに固有のさまざまな統計が含まれています。 (IKEEXT\_KEYMODULE\_STATISTICS0) |
| [IKEEXT_KEYMODULE_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_keymodule_statistics1)キーモジュールに固有のさまざまな統計が含まれています。 (IKEEXT\_KEYMODULE\_STATISTICS1) |
| [IKEEXT_NAME_CREDENTIAL0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_name_credential0)資格情報名の情報を格納するために使用されます。 |
| [IKEEXT_NTLM_V2_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ntlm_v2_authentication0)Microsoft Windows NT LAN Manager (NTLM) V2 認証に必要な情報が含まれています。 |
| [IKEEXT_POLICY0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy0)IKE/AuthIP メイン モード ネゴシエーション ポリシーを格納するために使用されます。 (IKEEXT\_POLICY0) |
| [IKEEXT_POLICY1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy1)IKE/AuthIP メイン モード ネゴシエーション ポリシーを格納するために使用されます。 (IKEEXT\_POLICY1) |
| [IKEEXT_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy2)IKE/AuthIP メイン モード ネゴシエーション ポリシーを格納するために使用されます。 (IKEEXT\_POLICY2) |
| [IKEEXT_PRESHARED_KEY_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_preshared_key_authentication0)事前共有キー認証に必要な情報を格納します。 (IKEEXT\_PRESHARED\_KEY\_AUTHENTICATION0) |
| [IKEEXT_PRESHARED_KEY_AUTHENTICATION1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_preshared_key_authentication1)事前共有キー認証に必要な情報を格納します。 (IKEEXT\_PRESHARED\_KEY\_AUTHENTICATION1) |
| [IKEEXT_PROPOSAL0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_proposal0)IKE/AuthIP メイン モードの提案を格納するために使用されます。 |
| [IKEEXT_RESERVED_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_reserved_authentication0)内部使用のために予約されています。 |
| [IKEEXT_SA_DETAILS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_sa_details0)IKE、AuthIP、または IKEv2 セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 |
| [IKEEXT_SA_DETAILS1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_sa_details1)IKE、AuthIP、および IKEv2 セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 (IKEEXT\_SA\_DETAILS1) |
| [IKEEXT_SA_DETAILS2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_sa_details2)IKE、AuthIP、および IKEv2 セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 (IKEEXT\_SA\_DETAILS2) |
| [IKEEXT_SA_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_sa_enum_template0)IKE/AuthIP セキュリティ アソシエーション (CA) の列挙に使用される列挙テンプレートです。 |
| [IKEEXT_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_statistics0)さまざまな IKE/AuthIP 統計情報を格納します。 |
| [IKEEXT_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_statistics1)さまざまな IKE、AuthIP、および IKEv2 統計情報を格納します。 |
| [IKEEXT_TRAFFIC0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_traffic0)IKE/Authip トラフィックを指定します。 |
| [IPSEC_ADDRESS_INFO0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_address_info0)モバイルの追加アドレス情報を格納するために使用されます。 |
| [IPSEC_AGGREGATE_DROP_PACKET_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_drop_packet_statistics0)集約 IPsec カーネル パケット ドロップ統計情報を格納します。IPSEC\_AGGREGATE\_DROP\_PACKET\_STATISTICS0は、Windows Vista で使用されるIPSEC\_AGGREGATE\_DROP\_PACKET\_STATISTICSの具体的な実装であることに注意してください。 |
| [IPSEC_AGGREGATE_DROP_PACKET_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_drop_packet_statistics1)集約 IPsec カーネル パケット ドロップ統計情報を格納します。 |
| [IPSEC_AGGREGATE_SA_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_sa_statistics0)集約された IPsec カーネル セキュリティ アソシエーション (SA) 統計情報を格納します。 |
| [IPSEC_AH_DROP_PACKET_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_ah_drop_packet_statistics0)IPsec AH ドロップ パケット統計情報を格納します。 |
| [IPSEC_AUTH_AND_CIPHER_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_auth_and_cipher_transform0)IPsec クイック モード ポリシーで SA 変換のハッシュと暗号化固有の情報を一緒に格納するために使用されます。 |
| [IPSEC_AUTH_TRANSFORM_ID0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_auth_transform_id0)IPsec セキュリティ アソシエーション (SA) で使用されるハッシュ アルゴリズムを一意に識別するために使用されます。 |
| [IPSEC_AUTH_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_auth_transform0)SA 変換のハッシュ固有の情報を指定します。 |
| [IPSEC_CIPHER_TRANSFORM_ID0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_cipher_transform_id0)IPsec SA で使用される暗号化アルゴリズムを一意に識別するために使用される情報を指定します。 |
| [IPSEC_CIPHER_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_cipher_transform0)SA 変換の暗号化固有の情報を IPsec クイック モード ポリシーに格納するために使用されます。 |
| [IPSEC_DOSP_OPTIONS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_options0)IPsec DoS Protection の構成パラメーターを格納するために使用されます。 |
| [IPSEC_DOSP_STATE_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_state_enum_template0)IPSEC\_DOSP\_STATE\_ENUM\_TEMPLATE0構造体。 |
| [IPSEC_DOSP_STATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_state0)IPsec DoS 保護の状態情報を格納するために使用されます。 |
| [IPSEC_DOSP_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_statistics0)IPSEC\_DOSP\_STATISTICS0構造体。 |
| [IPSEC_ESP_DROP_PACKET_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_esp_drop_packet_statistics0)ESP ドロップ パケット統計情報を格納します。 |
| [IPSEC_GETSPI0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_getspi0)IPSEC\_GETSPI0構造体には、IPsec ドライバーにセキュリティ パラメーター インデックス (SPI) を要求するときに指定する必要がある情報が含まれています。IPSEC\_GETSPI0は、Windows Vista で使用されるIPSEC\_GETSPIの特定の実装であることに注意してください。 |
| [IPSEC_GETSPI1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_getspi1)IPSEC\_GETSPI1構造体には、IPsec ドライバーにセキュリティ パラメーター インデックス (SPI) を要求するときに指定する必要がある情報が含まれています。IPSEC\_GETSPI1は、Windows 7 以降で使用されるIPSEC\_GETSPIの具体的な実装です。 |
| [IPSEC_ID0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_id0)IPsec によって認証される ID に対応する情報が含まれます。 |
| [IPSEC_KEY_MANAGER_CALLBACKS0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/ns-fwpmu-ipsec_key_manager_callbacks0)SA ネゴシエーションのさまざまな段階で IPsec によって呼び出されるコールバックのセットを指定します。 |
| [IPSEC_KEY_MANAGER0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_key_manager0)キー管理コールバックを IPsec に登録するために使用されます。 |
| [IPSEC_KEYING_POLICY0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keying_policy0)IPsec に対して試行されるキー モジュールの順序指定されていないセットを定義します。 (IPSEC\_KEYING\_POLICY0) |
| [IPSEC_KEYING_POLICY1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keying_policy1)IPsec に対して試行されるキー モジュールの順序指定されていないセットを定義します。 (IPSEC\_KEYING\_POLICY1) |
| [IPSEC_KEYMODULE_STATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keymodule_state0)インターネット プロトコル セキュリティ (IPsec) キーモジュール固有の情報を格納します。 |
| [IPSEC_PROPOSAL0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_proposal0)IPsec クイック モードの提案を格納するために使用されます。 |
| [IPSEC_SA_AUTH_AND_CIPHER_INFORMATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_auth_and_cipher_information0)IPsec セキュリティ アソシエーション (SA) の認証アルゴリズムと暗号化アルゴリズムに関する情報を格納します。 |
| [IPSEC_SA_AUTH_INFORMATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_auth_information0)IPsec セキュリティ アソシエーション (SA) の認証アルゴリズムに関する情報を格納します。 |
| [IPSEC_SA_BUNDLE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_bundle0)IPsec セキュリティ アソシエーション (SA) バンドルに関する情報を格納するために使用されます。 (IPSEC\_SA\_BUNDLE0) |
| [IPSEC_SA_BUNDLE1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_bundle1)IPsec セキュリティ アソシエーション (SA) バンドルに関する情報を格納するために使用されます。 (IPSEC\_SA\_BUNDLE1) |
| [IPSEC_SA_CIPHER_INFORMATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_cipher_information0)IPsec セキュリティ アソシエーション (SA) の暗号化アルゴリズムに関する情報を格納します。 |
| [IPSEC_SA_CONTEXT_CHANGE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_change0)IPsec セキュリティ アソシエーション (SA) コンテキストの変更に関する情報が含まれています。 |
| [IPSEC_SA_CONTEXT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_enum_template0)セキュリティ アソシエーション (SA) コンテキストを列挙するために使用される列挙テンプレート。 |
| [IPSEC_SA_CONTEXT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_subscription0)特定の IPsec セキュリティ アソシエーション (SA) コンテキストに関する通知のサブスクライブに使用される情報を格納します。 |
| [IPSEC_SA_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context0)受信と送信の SA ペアをカプセル化します。 |
| [IPSEC_SA_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context1)受信と送信のセキュリティ アソシエーション (SA) のペアをカプセル化します。 |
| [IPSEC_SA_DETAILS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_details0)IPsec セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 (IPSEC\_SA\_DETAILS0) |
| [IPSEC_SA_DETAILS1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_details1)IPsec セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 (IPSEC\_SA\_DETAILS1) |
| [IPSEC_SA_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_enum_template0)IPsec セキュリティ アソシエーション (CA) の列挙を制限するために使用するテンプレートを指定します。 |
| [IPSEC_SA_IDLE_TIMEOUT0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_idle_timeout0)IPsec ポリシーのセキュリティ アソシエーション (SA) アイドル タイムアウト。 |
| [IPSEC_SA_LIFETIME0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_lifetime0)IPsec セキュリティ アソシエーション (SA) の有効期間を秒単位/キロバイト/パケット単位で格納します。 |
| [IPSEC_SA_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_transform0)IPsec セキュリティ アソシエーション (SA) 変換を IPsec クイック モード ポリシーに格納するために使用されます。 |
| [IPSEC_SA0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa0)IPsec セキュリティ アソシエーション (SA) に関する情報を格納するために使用されます。 |
| [IPSEC_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_statistics0)IPsec 統計構造の最上位レベルです。 (IPSEC\_STATISTICS0) |
| [IPSEC_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_statistics1)IPsec 統計構造の最上位レベルです。 (IPSEC\_STATISTICS1) |
| [IPSEC_TOKEN0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_token0)IPsec 固有のアクセス トークンに関するさまざまな情報。 |
| [IPSEC_TRAFFIC_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_traffic_statistics0)IPsec トラフィックの統計情報を格納します。 (IPSEC\_TRAFFIC\_STATISTICS0) |
| [IPSEC_TRAFFIC_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_traffic_statistics1)IPsec トラフィックの統計情報を格納します。 (IPSEC\_TRAFFIC\_STATISTICS1) |
| [IPSEC_TRAFFIC0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_traffic0)IPsec トラフィックを記述するパラメーターを指定します。 (IPSEC\_TRAFFIC0) |
| [IPSEC_TRAFFIC1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_traffic1)IPsec トラフィックを記述するパラメーターを指定します。 (IPSEC\_TRAFFIC1) |
| [IPSEC_TRANSPORT_POLICY0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy0)トランスポート モード IPsec のクイック モード ネゴシエーション ポリシーを格納します。 (IPSEC\_TRANSPORT\_POLICY0) |
| [IPSEC_TRANSPORT_POLICY1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy1)トランスポート モード IPsec のクイック モード ネゴシエーション ポリシーを格納します。 (IPSEC\_TRANSPORT\_POLICY1) |
| [IPSEC_TRANSPORT_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy2)トランスポート モード IPsec のクイック モード ネゴシエーション ポリシーを格納します。 (IPSEC\_TRANSPORT\_POLICY2) |
| [IPSEC_TUNNEL_ENDPOINT0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoint0)トンネル モード SA のエンドポイントのアドレス情報を格納するために使用されます。 |
| [IPSEC_TUNNEL_ENDPOINTS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints0)トンネル モード SA のエンドポイントを格納するために使用されます。 (IPSEC\_TUNNEL\_ENDPOINTS0) |
| [IPSEC_TUNNEL_ENDPOINTS1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints1)トンネル モード SA のエンドポイントを格納するために使用されます。 (IPSEC\_TUNNEL\_ENDPOINTS1) |
| [IPSEC_TUNNEL_ENDPOINTS2](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints2)トンネル モード SA のエンドポイントを格納するために使用されます。 (IPSEC\_TUNNEL\_ENDPOINTS2) |
| [IPSEC_TUNNEL_POLICY0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy0)トンネル モード IPsec のクイック モード ネゴシエーション ポリシーを格納します。 (IPSEC\_TUNNEL\_POLICY0) |
| [IPSEC_TUNNEL_POLICY1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy1)トンネル モード IPsec のクイック モード ネゴシエーション ポリシーを格納します。 (IPSEC\_TUNNEL\_POLICY1) |
| [IPSEC_TUNNEL_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy2)トンネル モード IPsec のクイック モード ネゴシエーション ポリシーを格納します。 (IPSEC\_TUNNEL\_POLICY2) |
| [IPSEC_V4_UDP_ENCAPSULATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_v4_udp_encapsulation0)セキュリティ ペイロード (ESP) カプセル化をカプセル化するためのユーザー データグラム プロトコル (UDP) カプセル化ポートを格納します。 |
| [IPSEC_VIRTUAL_IF_TUNNEL_INFO0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-ipsec_virtual_if_tunnel_info0)仮想インターフェイス トンネリングに固有の情報を格納するために使用されます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes"} -->
## Fwpmtypes.h ヘッダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes

このヘッダーは、複数のテクノロジで使用されます。 詳細については、以下を参照してください。

- [ネットワーク ドライバー、Windows Vista 以降](https://learn.microsoft.com/ja-jp/windows/win32/api/_netvista/)
- [Windows フィルタリング プラットフォーム](https://learn.microsoft.com/ja-jp/windows/win32/api/_fwp/)

fwpmtypes.h には、次のプログラミング インターフェイスが含まれています。

### 構造体

| - |
| --- |
| [FWPM_ACTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_action0)すべてのフィルター条件が true の場合に実行されるアクションを指定します。 |
| [FWPM_CALLOUT_CHANGE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_change0)サブスクライバーにディスパッチされる変更通知を指定します。 |
| [FWPM_CALLOUT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_enum_template0)吹き出しの列挙を制限するために使用されます。 |
| [FWPM_CALLOUT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_subscription0)変更通知のサブスクライブに使用されます。 (FWPM\_CALLOUT\_SUBSCRIPTION0) |
| [FWPM_CALLOUT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_callout0)吹き出しに関連付けられている状態を格納します。 |
| [FWPM_CLASSIFY_OPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_classify_option0)FWPM\_CLASSIFY\_OPTION0構造体。 |
| [FWPM_CLASSIFY_OPTIONS0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_classify_options0)FWPM\_CLASSIFY\_OPTIONS0構造体は、FWPM\_CLASSIFY\_OPTION0構造体を格納するために使用されます。 |
| [FWPM_CONNECTION_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_connection_enum_template0)接続オブジェクトの列挙を制限するために使用されます。 |
| [FWPM_CONNECTION_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_connection_subscription0)接続オブジェクトに関する通知のサブスクライブに使用される情報を格納します。 |
| [FWPM_CONNECTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_connection0)接続オブジェクトに関連付けられている状態を格納します。 |
| [FWPM_FIELD0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_field0)フィールドのスキーマ情報を指定します。 |
| [FWPM_FILTER_CHANGE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_change0)サブスクライバーにディスパッチされた変更通知を格納します。 |
| [FWPM_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_condition0)アクションを実行するために true にする必要があるフィルター条件を表します。 |
| [FWPM_FILTER_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_enum_template0)フィルターの列挙に使用されます。 |
| [FWPM_FILTER_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_subscription0)変更通知をサブスクライブするために使用されます。 |
| [FWPM_FILTER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter0)フィルターに関連付けられている状態を格納します。 |
| [FWPM_LAYER_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_layer_enum_template0)レイヤーの列挙に使用されます。 |
| [FWPM_LAYER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_layer0)レイヤーのスキーマ情報。 |
| [FWPM_NET_EVENT_CAPABILITY_ALLOW0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_capability_allow0)アプリ コンテナーのネットワーク機能に関連して許可されるネットワーク トラフィックに関する情報が含まれています。 |
| [FWPM_NET_EVENT_CAPABILITY_DROP0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_capability_drop0)アプリ コンテナーのネットワーク機能に関連して破棄されたネットワーク トラフィックに関する情報が含まれています。 |
| [FWPM_NET_EVENT_CLASSIFY_ALLOW0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_allow0)WFP 分類エンジンによって適用される許可されたトラフィックを説明する情報が含まれます。 |
| [FWPM_NET_EVENT_CLASSIFY_DROP_MAC0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop_mac0)MAC レイヤーのドロップ エラーを説明する情報が含まれています。 |
| [FWPM_NET_EVENT_CLASSIFY_DROP0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop0)レイヤーのドロップ エラーを説明する情報が含まれています。 (FWPM\_NET\_EVENT\_CLASSIFY\_DROP0) |
| [FWPM_NET_EVENT_CLASSIFY_DROP1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop1)レイヤーのドロップ エラーを説明する情報が含まれています。 (FWPM\_NET\_EVENT\_CLASSIFY\_DROP1) |
| [FWPM_NET_EVENT_CLASSIFY_DROP2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop2)レイヤーのドロップ エラーを説明する情報が含まれています。 (FWPM\_NET\_EVENT\_CLASSIFY\_DROP2) |
| [FWPM_NET_EVENT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_enum_template0)ネット イベントの列挙に使用されます。 |
| [FWPM_NET_EVENT_HEADER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header0)すべてのイベントに共通する情報。 |
| [FWPM_NET_EVENT_HEADER1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header1)すべてのイベントに共通する情報。 予約済み。 |
| [FWPM_NET_EVENT_HEADER2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header2)すべてのイベントに共通する情報が含まれます。 (FWPM\_NET\_EVENT\_HEADER2) |
| [FWPM_NET_EVENT_HEADER3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header3)すべてのイベントに共通する情報が含まれます。 (FWPM\_NET\_EVENT\_HEADER3) |
| [FWPM_NET_EVENT_IKEEXT_EM_FAILURE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_em_failure0)FWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE0構造体には、IKE 拡張モード (EM) エラーを説明する情報が含まれています。FWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE0は、Windows Vista で使用されるFWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILUREの特定の実装であることに注意してください。 |
| [FWPM_NET_EVENT_IKEEXT_EM_FAILURE1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_em_failure1)FWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE1構造体には、IKE 拡張モード (EM) エラーを説明する情報が含まれています。FWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE1は、Windows 7 以降で使用されるFWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILUREの具体的な実装です。 |
| [FWPM_NET_EVENT_IKEEXT_MM_FAILURE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_mm_failure0)IKE/AuthIP メイン モード (MM) エラーについて説明する情報が含まれています。 (FWPM\_NET\_EVENT\_IKEEXT\_MM\_FAILURE0) |
| [FWPM_NET_EVENT_IKEEXT_MM_FAILURE1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_mm_failure1)IKE/AuthIP メイン モード (MM) エラーについて説明する情報が含まれています。 (FWPM\_NET\_EVENT\_IKEEXT\_MM\_FAILURE1) |
| [FWPM_NET_EVENT_IKEEXT_QM_FAILURE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_qm_failure0)IKE/AuthIP クイック モード (QM) エラーを説明する情報が含まれています。 |
| [FWPM_NET_EVENT_IKEEXT_QM_FAILURE1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_qm_failure1)IKE/AuthIP クイック モード (QM) エラーを説明する情報が含まれています。 FWPM\_NET\_EVENT\_IKEEXT\_QM\_FAILURE0も利用できます。 |
| [FWPM_NET_EVENT_IPSEC_DOSP_DROP0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ipsec_dosp_drop0)IPsec DoS Protection ドロップ イベントについて説明する情報が含まれています。 |
| [FWPM_NET_EVENT_IPSEC_KERNEL_DROP0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ipsec_kernel_drop0)IPsec カーネル ドロップ イベントについて説明する情報が含まれています。 |
| [FWPM_NET_EVENT_LPM_PACKET_ARRIVAL0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_lpm_packet_arrival0)IPSec セキュリティ パラメーター インデックス (SPI) の値について説明する情報が含まれています。 |
| [FWPM_NET_EVENT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_subscription0)ネットワーク イベントに関する通知のサブスクライブに使用される情報を格納します。 |
| [FWPM_NET_EVENT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event0)すべてのイベントの種類に関する情報が含まれています。 (FWPM\_NET\_EVENT0) |
| [FWPM_NET_EVENT1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event1)すべてのイベントの種類に関する情報が含まれています。 (FWPM\_NET\_EVENT1) |
| [FWPM_NET_EVENT2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event2)すべてのイベントの種類に関する情報が含まれています。 (FWPM\_NET\_EVENT2) |
| [FWPM_NET_EVENT3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event3)すべてのイベントの種類に関する情報が含まれています。 (FWPM\_NET\_EVENT3) |
| [FWPM_NET_EVENT4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event4)すべてのイベントの種類に関する情報が含まれています。 FWPM\_NET\_EVENT3とFWPM\_NET\_EVENT2を利用できます。 Windows 7 では、FWPM\_NET\_EVENT1を使用できます。 Windows Vista では、FWPM\_NET\_EVENT0を使用できます。 |
| [FWPM_NET_EVENT5](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event5)すべてのイベントの種類に関する情報が含まれています。 FWPM\_NET\_EVENT4、FWPM\_NET\_EVENT3、およびFWPM\_NET\_EVENT2を使用できます。 Windows 7 では、FWPM\_NET\_EVENT1を使用できます。 Windows Vista では、FWPM\_NET\_EVENT0を使用できます。 |
| [FWPM_NETWORK_CONNECTION_POLICY_SETTING0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_network_connection_policy_setting0)接続ポリシー設定の型と値のペアを格納します。 |
| [FWPM_NETWORK_CONNECTION_POLICY_SETTINGS0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_network_connection_policy_settings0)FWPM\_NETWORK\_CONNECTION\_POLICY\_SETTING0値の配列と、その配列内の要素の数を格納します。 |
| [FWPM_PROVIDER_CHANGE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_change0)サブスクライバーにディスパッチされた変更通知。 (FWPM\_PROVIDER\_CHANGE0) |
| [FWPM_PROVIDER_CONTEXT_CHANGE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_change0)サブスクライバーにディスパッチされた変更通知。 (FWPM\_PROVIDER\_CONTEXT\_CHANGE0) |
| [FWPM_PROVIDER_CONTEXT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_enum_template0)プロバイダー コンテキストの列挙に使用されます。 |
| [FWPM_PROVIDER_CONTEXT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_subscription0)変更通知のサブスクライブに使用されます。 (FWPM\_PROVIDER\_CONTEXT\_SUBSCRIPTION0) |
| [FWPM_PROVIDER_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context0)プロバイダー コンテキストに関連付けられている状態を格納します。 (FWPM\_PROVIDER\_CONTEXT0) |
| [FWPM_PROVIDER_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context1)プロバイダー コンテキストに関連付けられている状態を格納します。 (FWPM\_PROVIDER\_CONTEXT1) |
| [FWPM_PROVIDER_CONTEXT2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2)プロバイダー コンテキストに関連付けられている状態を格納します。 (FWPM\_PROVIDER\_CONTEXT2) |
| [FWPM_PROVIDER_CONTEXT3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context3)プロバイダー コンテキストに関連付けられている状態を格納します。 FWPM\_PROVIDER\_CONTEXT0、FWPM\_PROVIDER\_CONTEXT1、およびFWPM\_PROVIDER\_CONTEXT2を使用できます。 |
| [FWPM_PROVIDER_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_enum_template0)プロバイダーの列挙に使用されます。 |
| [FWPM_PROVIDER_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_subscription0)変更通知のサブスクライブに使用されます。 (FWPM\_PROVIDER\_SUBSCRIPTION0) |
| [FWPM_PROVIDER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider0)ポリシー プロバイダーに関連付けられている状態を格納します。 |
| [FWPM_SESSION_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_session_enum_template0)セッションの列挙に使用されます。 |
| [FWPM_SESSION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_session0)クライアント セッションに関連付けられている状態を格納します。 |
| [FWPM_SUBLAYER_CHANGE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_change0)サブスクライバーにディスパッチされた変更通知。 (FWPM\_SUBLAYER\_CHANGE0) |
| [FWPM_SUBLAYER_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_enum_template0)サブレイヤーの列挙に使用されます。 |
| [FWPM_SUBLAYER_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_subscription0)変更通知のサブスクライブに使用されます。 (FWPM\_SUBLAYER\_SUBSCRIPTION0) |
| [FWPM_SUBLAYER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer0)サブレイヤーに関連付けられている状態を格納します。 |
| [FWPM_SYSTEM_PORTS_BY_TYPE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_system_ports_by_type0)FWPM\_SYSTEM\_PORTS\_BY\_TYPE0構造体。 |
| [FWPM_SYSTEM_PORTS0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_system_ports0)FWPM\_SYSTEM\_PORTS0構造体。 |
| [FWPM_VSWITCH_EVENT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_vswitch_event_subscription0)vSwitch イベントに関する通知のサブスクライブに使用される情報を格納します。 |
| [FWPM_VSWITCH_EVENT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_vswitch_event0)vSwitch イベントに関する情報が含まれています。 |

### 列挙

| - |
| --- |
| [DL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-dl_address_type)DL\_ADDRESS\_TYPE列挙 (fwpmtypes.h) は、データリンク 層アドレスの種類を指定します。 |
| [FWPM_APPC_NETWORK_CAPABILITY_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_appc_network_capability_type)対象のオブジェクトまたはトラフィックに関連付けられているアプリ コンテナー ネットワーク機能の種類を指定します。 |
| [FWPM_CHANGE_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_change_type)変更通知をサブスクライバーにディスパッチするときに使用されます。 |
| [FWPM_CONNECTION_EVENT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_connection_event_type)接続オブジェクト変更イベントの種類を指定します。 |
| [FWPM_ENGINE_OPTION](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_engine_option)フィルター エンジンの構成可能なオプション。 |
| [FWPM_FIELD_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_field_type)フィールドのデータの解釈方法に関する追加情報を提供します。 |
| [FWPM_NET_EVENT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_net_event_type)net イベントの種類。 |
| [FWPM_PROVIDER_CONTEXT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_provider_context_type)基本フィルター エンジン (BFE) に格納できるプロバイダー コンテキストの種類。 |
| [FWPM_SERVICE_STATE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_service_state)フィルター エンジンの現在の状態を指定します。 |
| [FWPM_SYSTEM_PORT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_system_port_type)FWPM\_SYSTEM\_PORT\_TYPE列挙型。 |
| [FWPM_VSWITCH_EVENT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_vswitch_event_type)vSwitch イベントの種類を指定します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ne-fwpmtypes-dl_address_type"} -->
## DL_ADDRESS_TYPE (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-dl_address_type
- Summary: DL_ADDRESS_TYPE列挙 (fwpmtypes.h) は、データリンク 層アドレスの種類を指定します。

DL\_ADDRESS\_TYPE列挙型は、データリンク 層のアドレスの種類を指定します。

### 構文

```cpp
typedef enum __MIDL___MIDL_itf_fwpmtypes_0000_0000_0001 {
  DlUnicast = 0,
  DlMulticast,
  DlBroadcast
} DL_ADDRESS_TYPE, *PDL_ADDRESS_TYPE;
```

### 定数

| - |
| --- |
| `DlUnicast`値: *0*ユニキャスト データリンク レイヤー アドレスを指定します。 |
| `DlMulticast`マルチキャスト データリンクレイヤーアドレスを指定します。 |
| `DlBroadcast`ブロードキャスト データリンク レイヤーのアドレスを指定します。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h (Fwpmtypes.h を含む) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_appc_network_capability_type"} -->
## FWPM_APPC_NETWORK_CAPABILITY_TYPE (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_appc_network_capability_type
- Summary: 対象のオブジェクトまたはトラフィックに関連付けられているアプリ コンテナー ネットワーク機能の種類を指定します。

**FWPM\_APPC\_NETWORK\_CAPABILITY\_TYPE**列挙は、対象のオブジェクトまたはトラフィックに関連付けられているアプリ コンテナー ネットワーク機能の種類を指定します。

### 構文

```cpp
typedef enum FWPM_APPC_NETWORK_CAPABILITY_TYPE_ {
  FWPM_APPC_NETWORK_CAPABILITY_INTERNET_CLIENT = 0,
  FWPM_APPC_NETWORK_CAPABILITY_INTERNET_CLIENT_SERVER,
  FWPM_APPC_NETWORK_CAPABILITY_INTERNET_PRIVATE_NETWORK
} FWPM_APPC_NETWORK_CAPABILITY_TYPE;
```

### 定数

| - |
| --- |
| `FWPM_APPC_NETWORK_CAPABILITY_INTERNET_CLIENT`値: *0*アプリ コンテナーがインターネット上のサーバーにネットワーク要求を行えるようにします。 クライアントとして機能します。 |
| `FWPM_APPC_NETWORK_CAPABILITY_INTERNET_CLIENT_SERVER`アプリ コンテナーが要求を行い、インターネットとの間で要求を受信できるようにします。 クライアントとして機能し、サーバーとしても機能します。 |
| `FWPM_APPC_NETWORK_CAPABILITY_INTERNET_PRIVATE_NETWORK`アプリ コンテナーが要求を行い、プライベート ネットワーク (ホーム ネットワーク、職場ネットワーク、コンピューターの企業ドメイン ネットワークなど) との間で要求を受信できるようにします。 クライアントとして機能し、サーバーとしても機能します。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_change_type"} -->
## FWPM_CHANGE_TYPE (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_change_type
- Summary: 変更通知をサブスクライバーにディスパッチするときに使用されます。

**FWPM\_CHANGE\_TYPE**列挙型は、変更通知をサブスクライバーにディスパッチするときに使用されます。

### 構文

```cpp
typedef enum FWPM_CHANGE_TYPE_ {
  FWPM_CHANGE_ADD = 1,
  FWPM_CHANGE_DELETE,
  FWPM_CHANGE_TYPE_MAX
} FWPM_CHANGE_TYPE;
```

### 定数

| - |
| --- |
| `FWPM_CHANGE_ADD`値: *1*変更の追加通知を指定します。 |
| `FWPM_CHANGE_DELETE`削除変更通知を指定します。 |
| `FWPM_CHANGE_TYPE_MAX`テスト目的の最大値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_connection_event_type"} -->
## FWPM_CONNECTION_EVENT_TYPE (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_connection_event_type
- Summary: 接続オブジェクト変更イベントの種類を指定します。

**FWPM\_CONNECTION\_EVENT\_TYPE**列挙は、接続オブジェクト変更イベントの種類を指定します。

### 構文

```cpp
typedef enum FWPM_CONNECTION_EVENT_TYPE_ {
  FWPM_CONNECTION_EVENT_ADD = 0,
  FWPM_CONNECTION_EVENT_DELETE,
  FWPM_CONNECTION_EVENT_MAX
} FWPM_CONNECTION_EVENT_TYPE;
```

### 定数

| - |
| --- |
| `FWPM_CONNECTION_EVENT_ADD`値: *0*新しい接続オブジェクトが追加されました。 |
| `FWPM_CONNECTION_EVENT_DELETE`接続オブジェクトが削除されました。 |
| `FWPM_CONNECTION_EVENT_MAX`テスト目的の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_engine_option"} -->
## FWPM_ENGINE_OPTION (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_engine_option
- Summary: フィルター エンジンの構成可能なオプション。

**FWPM\_ENGINE\_OPTION**列挙型は、フィルター エンジンの構成可能なオプションを指定します。

### 構文

```cpp
typedef enum FWPM_ENGINE_OPTION_ {
  FWPM_ENGINE_COLLECT_NET_EVENTS = 0,
  FWPM_ENGINE_NET_EVENT_MATCH_ANY_KEYWORDS,
  FWPM_ENGINE_NAME_CACHE,
  FWPM_ENGINE_MONITOR_IPSEC_CONNECTIONS,
  FWPM_ENGINE_PACKET_QUEUING,
  FWPM_ENGINE_TXN_WATCHDOG_TIMEOUT_IN_MSEC,
  FWPM_ENGINE_OPTION_MAX
} FWPM_ENGINE_OPTION;
```

### 定数

| - |
| --- |
| `FWPM_ENGINE_COLLECT_NET_EVENTS`値: *0*フィルター エンジンは WFP ネットワーク イベントを収集します。 |
| `FWPM_ENGINE_NET_EVENT_MATCH_ANY_KEYWORDS`フィルター エンジンは、指定されたキーワードと一致する WFP ネットワーク イベントを収集します。 |
| `FWPM_ENGINE_NAME_CACHE`内部使用のために予約されています。**メモ** Windows Server 2008 R2、Windows 7 以降でのみ使用できます。 |
| `FWPM_ENGINE_MONITOR_IPSEC_CONNECTIONS`接続監視機能を有効にし、作成イベントと削除イベントのログ記録 (およびサブスクライバーへの通知) を開始します。ETW 操作ログが既に有効になっている場合、 [FwpmEngineGetOption0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmenginegetoption0) は オプションを有効として示す を返します。 [FwpmEngineSetOption0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmenginesetoption0) を使用して値を設定できます (ただし、無効にしようとするとFWP\_E\_STILL\_ON ERROR で失敗します)。**メモ**Windows 8とWindows Server 2012でのみ使用できます。 |
| `FWPM_ENGINE_PACKET_QUEUING`受信パケット キューまたは転送パケット キューを個別に有効にします。 有効にすると、システムはサイト間 IPsec トンネル シナリオで CPU 負荷を複数の CPU に均等に分散できます。**メモ**Windows 8とWindows Server 2012でのみ使用できます。 |
| `FWPM_ENGINE_TXN_WATCHDOG_TIMEOUT_IN_MSEC`この時間 (ミリ秒) より長く続くトランザクションでは、 ウォッチドッグ イベント。**メモ**Windows 8とWindows Server 2012でのみ使用できます。 |
| `FWPM_ENGINE_OPTION_MAX`テスト目的の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_field_type"} -->
## FWPM_FIELD_TYPE (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_field_type
- Summary: フィールドのデータの解釈方法に関する追加情報を提供します。

**FWPM\_FIELD\_TYPE**列挙型は、フィールドのデータの解釈方法に関する追加情報を提供します。

### 構文

```cpp
typedef enum FWPM_FIELD_TYPE_ {
  FWPM_FIELD_RAW_DATA = 0,
  FWPM_FIELD_IP_ADDRESS,
  FWPM_FIELD_FLAGS,
  FWPM_FIELD_TYPE_MAX
} FWPM_FIELD_TYPE;
```

### 定数

| - |
| --- |
| `FWPM_FIELD_RAW_DATA`値: *0*値には生データが含まれます。 |
| `FWPM_FIELD_IP_ADDRESS`値には IP アドレスが含まれています。 |
| `FWPM_FIELD_FLAGS`値にはフラグが含まれています。**メモ** Windows Server 2008、WINDOWS Vista SP1 以降でのみ使用できます。 |
| `FWPM_FIELD_TYPE_MAX`テスト目的の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_net_event_type"} -->
## FWPM_NET_EVENT_TYPE (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_net_event_type
- Summary: net イベントの種類。

**FWPM\_NET\_EVENT\_TYPE**列挙型は、net イベントの種類を指定します。

### 構文

```cpp
typedef enum FWPM_NET_EVENT_TYPE_ {
  FWPM_NET_EVENT_TYPE_IKEEXT_MM_FAILURE = 0,
  FWPM_NET_EVENT_TYPE_IKEEXT_QM_FAILURE,
  FWPM_NET_EVENT_TYPE_IKEEXT_EM_FAILURE,
  FWPM_NET_EVENT_TYPE_CLASSIFY_DROP,
  FWPM_NET_EVENT_TYPE_IPSEC_KERNEL_DROP,
  FWPM_NET_EVENT_TYPE_IPSEC_DOSP_DROP,
  FWPM_NET_EVENT_TYPE_CLASSIFY_ALLOW,
  FWPM_NET_EVENT_TYPE_CAPABILITY_DROP,
  FWPM_NET_EVENT_TYPE_CAPABILITY_ALLOW,
  FWPM_NET_EVENT_TYPE_CLASSIFY_DROP_MAC,
  FWPM_NET_EVENT_TYPE_LPM_PACKET_ARRIVAL,
  FWPM_NET_EVENT_TYPE_MAX
} FWPM_NET_EVENT_TYPE;
```

### 定数

| - |
| --- |
| `FWPM_NET_EVENT_TYPE_IKEEXT_MM_FAILURE`値: *0*IKE/AuthIP メイン モードエラーが発生しました。 |
| `FWPM_NET_EVENT_TYPE_IKEEXT_QM_FAILURE`IKE/AuthIP クイック モードエラーが発生しました。 |
| `FWPM_NET_EVENT_TYPE_IKEEXT_EM_FAILURE`AuthIP 拡張モードエラーが発生しました。 |
| `FWPM_NET_EVENT_TYPE_CLASSIFY_DROP`ドロップ イベントが発生しました。 |
| `FWPM_NET_EVENT_TYPE_IPSEC_KERNEL_DROP`IPsec カーネル ドロップ イベントが発生しました。 |
| `FWPM_NET_EVENT_TYPE_IPSEC_DOSP_DROP`IPsec DoS Protection ドロップ イベントが発生しました。**メモ** Windows 7、Windows Server 2008 R2 以降でのみ使用できます。 |
| `FWPM_NET_EVENT_TYPE_CLASSIFY_ALLOW`許可イベントが発生しました。**メモ**Windows 8とWindows Server 2012でのみ使用できます。 |
| `FWPM_NET_EVENT_TYPE_CAPABILITY_DROP`アプリ コンテナーのネットワーク機能のドロップ イベントが発生しました。**メモ**Windows 8とWindows Server 2012でのみ使用できます。 |
| `FWPM_NET_EVENT_TYPE_CAPABILITY_ALLOW`アプリ コンテナーのネットワーク機能許可イベントが発生しました。**メモ**Windows 8とWindows Server 2012でのみ使用できます。 |
| `FWPM_NET_EVENT_TYPE_CLASSIFY_DROP_MAC`MAC レイヤーのドロップ イベントが発生しました。**メモ**Windows 8とWindows Server 2012でのみ使用できます。 |
| `FWPM_NET_EVENT_TYPE_LPM_PACKET_ARRIVAL` |
| `FWPM_NET_EVENT_TYPE_MAX`テスト目的の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_provider_context_type"} -->
## FWPM_PROVIDER_CONTEXT_TYPE (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_provider_context_type
- Summary: 基本フィルター エンジン (BFE) に格納できるプロバイダー コンテキストの種類。

**FWPM\_PROVIDER\_CONTEXT\_TYPE**列挙型は、基本フィルター エンジン (BFE) に格納できるプロバイダー コンテキストの種類を指定します。

### 構文

```cpp
typedef enum FWPM_PROVIDER_CONTEXT_TYPE_ {
  FWPM_IPSEC_KEYING_CONTEXT = 0,
  FWPM_IPSEC_IKE_QM_TRANSPORT_CONTEXT,
  FWPM_IPSEC_IKE_QM_TUNNEL_CONTEXT,
  FWPM_IPSEC_AUTHIP_QM_TRANSPORT_CONTEXT,
  FWPM_IPSEC_AUTHIP_QM_TUNNEL_CONTEXT,
  FWPM_IPSEC_IKE_MM_CONTEXT,
  FWPM_IPSEC_AUTHIP_MM_CONTEXT,
  FWPM_CLASSIFY_OPTIONS_CONTEXT,
  FWPM_GENERAL_CONTEXT,
  FWPM_IPSEC_IKEV2_QM_TUNNEL_CONTEXT,
  FWPM_IPSEC_IKEV2_MM_CONTEXT,
  FWPM_IPSEC_DOSP_CONTEXT,
  FWPM_IPSEC_IKEV2_QM_TRANSPORT_CONTEXT,
  FWPM_NETWORK_CONNECTION_POLICY_CONTEXT,
  FWPM_PROVIDER_CONTEXT_TYPE_MAX
} FWPM_PROVIDER_CONTEXT_TYPE;
```

### 定数

| - |
| --- |
| `FWPM_IPSEC_KEYING_CONTEXT`値: *0*キー設定コンテキストの種類を指定します。 |
| `FWPM_IPSEC_IKE_QM_TRANSPORT_CONTEXT`IPsec IKE クイック モード トランスポート コンテキストの種類を指定します。 |
| `FWPM_IPSEC_IKE_QM_TUNNEL_CONTEXT`IPsec IKE クイック モード トンネル コンテキストの種類を指定します。 |
| `FWPM_IPSEC_AUTHIP_QM_TRANSPORT_CONTEXT`IPsec AuthIP クイック モード トランスポート コンテキストの種類を指定します。 |
| `FWPM_IPSEC_AUTHIP_QM_TUNNEL_CONTEXT`IPsec Authip クイック モード トンネル コンテキストの種類を指定します。 |
| `FWPM_IPSEC_IKE_MM_CONTEXT`IKE メイン モード コンテキストの種類を指定します。 |
| `FWPM_IPSEC_AUTHIP_MM_CONTEXT`AuthIP メイン モード コンテキストの種類を指定します。 |
| `FWPM_CLASSIFY_OPTIONS_CONTEXT`分類オプションのコンテキストの種類を指定します。 |
| `FWPM_GENERAL_CONTEXT`一般的なコンテキストの種類を指定します。 |
| `FWPM_IPSEC_IKEV2_QM_TUNNEL_CONTEXT`IKE v2 クイック モード トンネル コンテキストの種類を指定します。**メモ** Windows Server 2008 R2、Windows 7 以降でのみ使用できます。 |
| `FWPM_IPSEC_IKEV2_MM_CONTEXT`IKE v2 メイン モードトンネル コンテキスト の種類を指定します。**メモ** Windows Server 2008 R2、Windows 7 以降でのみ使用できます。 |
| `FWPM_IPSEC_DOSP_CONTEXT`IPsec DoS Protection コンテキストの種類を指定します。**メモ** Windows Server 2008 R2、Windows 7 以降でのみ使用できます。 |
| `FWPM_IPSEC_IKEV2_QM_TRANSPORT_CONTEXT`IKE v2 クイック モード トランスポート コンテキストの種類を指定します。**メモ** Windows 8 と Windows 8 でのみ使用できます。 |
| `FWPM_PROVIDER_CONTEXT_TYPE_MAX`テスト目的の最大値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_service_state"} -->
## FWPM_SERVICE_STATE (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_service_state
- Summary: フィルター エンジンの現在の状態を指定します。

**FWPM\_SERVICE\_STATE**列挙は、フィルター エンジンの現在の状態を指定します。

### 構文

```cpp
typedef enum FWPM_SERVICE_STATE_ {
  FWPM_SERVICE_STOPPED = 0,
  FWPM_SERVICE_START_PENDING,
  FWPM_SERVICE_STOP_PENDING,
  FWPM_SERVICE_RUNNING,
  FWPM_SERVICE_STATE_MAX
} FWPM_SERVICE_STATE;
```

### 定数

| - |
| --- |
| `FWPM_SERVICE_STOPPED`値: *0*フィルター エンジンが実行されていません。 |
| `FWPM_SERVICE_START_PENDING`フィルター エンジンが起動しています。 |
| `FWPM_SERVICE_STOP_PENDING`フィルター エンジンが停止しています。 |
| `FWPM_SERVICE_RUNNING`フィルター エンジンが実行されています。 |
| `FWPM_SERVICE_STATE_MAX`テスト目的の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_system_port_type"} -->
## FWPM_SYSTEM_PORT_TYPE (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_system_port_type
- Summary: 列挙型FWPM_SYSTEM_PORT_TYPE。

**FWPM\_SYSTEM\_PORT\_TYPE**列挙型は、システム ポートの種類を指定します。

### 構文

```cpp
typedef enum FWPM_SYSTEM_PORT_TYPE_ {
  FWPM_SYSTEM_PORT_RPC_EPMAP = 0,
  FWPM_SYSTEM_PORT_TEREDO,
  FWPM_SYSTEM_PORT_IPHTTPS_IN,
  FWPM_SYSTEM_PORT_IPHTTPS_OUT,
  FWPM_SYSTEM_PORT_TYPE_MAX
} FWPM_SYSTEM_PORT_TYPE;
```

### 定数

| - |
| --- |
| `FWPM_SYSTEM_PORT_RPC_EPMAP`値: *0*RPC エンドポイント マッパーによって使用されるシステム ポートを指定します。 |
| `FWPM_SYSTEM_PORT_TEREDO`Teredo サービスで使用されるシステム ポートを指定します。 |
| `FWPM_SYSTEM_PORT_IPHTTPS_IN`HTTPS 実装と組み合わせて IP によって使用される受信システム ポートを指定します。 |
| `FWPM_SYSTEM_PORT_IPHTTPS_OUT`IP で HTTPS 実装と組み合わせて使用される送信システム ポートを指定します。 |
| `FWPM_SYSTEM_PORT_TYPE_MAX`テスト目的の最大値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_vswitch_event_type"} -->
## FWPM_VSWITCH_EVENT_TYPE (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_vswitch_event_type
- Summary: vSwitch イベントの種類を指定します。

**FWPM\_VSWITCH\_EVENT\_TYPE**列挙は、vSwitch イベントの種類を指定します。

### 構文

```cpp
typedef enum FWPM_VSWITCH_EVENT_TYPE_ {
  FWPM_VSWITCH_EVENT_FILTER_ADD_TO_INCOMPLETE_LAYER = 0,
  FWPM_VSWITCH_EVENT_FILTER_ENGINE_NOT_IN_REQUIRED_POSITION,
  FWPM_VSWITCH_EVENT_ENABLED_FOR_INSPECTION,
  FWPM_VSWITCH_EVENT_DISABLED_FOR_INSPECTION,
  FWPM_VSWITCH_EVENT_FILTER_ENGINE_REORDER,
  FWPM_VSWITCH_EVENT_MAX
} FWPM_VSWITCH_EVENT_TYPE;
```

### 定数

| - |
| --- |
| `FWPM_VSWITCH_EVENT_FILTER_ADD_TO_INCOMPLETE_LAYER`値: *0*フィルター エンジンがすべての vSwitch インスタンスで有効になっているわけではありません。 その結果、追加されるフィルターが完全には適用されない可能性があります。 |
| `FWPM_VSWITCH_EVENT_FILTER_ENGINE_NOT_IN_REQUIRED_POSITION`フィルターを追加するフィルター エンジンが必要な位置にありません (通常、vSwitch インスタンスの最初のフィルター拡張機能)。 その結果、フィルターがバイパスされる可能性があります。 |
| `FWPM_VSWITCH_EVENT_ENABLED_FOR_INSPECTION`vSwitch インスタンスに対してフィルター エンジンが有効になっています。 |
| `FWPM_VSWITCH_EVENT_DISABLED_FOR_INSPECTION`vSwitch インスタンスに対してフィルター エンジンが無効になっています。 |
| `FWPM_VSWITCH_EVENT_FILTER_ENGINE_REORDER`フィルター エンジンが並べ替えられているので、 コミットされたフィルターを適用するために必要な位置。 |
| `FWPM_VSWITCH_EVENT_MAX`テスト目的の最大値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_action0"} -->
## FWPM_ACTION0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_action0
- Summary: すべてのフィルター条件が true の場合に実行されるアクションを指定します。

**FWPM\_ACTION0**構造体は、すべてのフィルター条件が true の場合に実行されるアクションを指定します。

### 構文

```cpp
typedef struct FWPM_ACTION0_ {
  FWP_ACTION_TYPE type;
  union {
    GUID filterType;
    GUID calloutKey;
  };
} FWPM_ACTION0;
```

### メンバー

`type`

**UINT32** にマップされる**FWP\_ACTION\_TYPE**で指定されたアクションの種類。

指定できる値

| 値 | 意味 |
| --- | --- |
| - **FWP\_ACTION\_BLOCK** | トラフィックをブロックします。 <br>0x00000001 |FWP\_ACTION\_FLAG\_TERMINATING |
| - **FWP\_ACTION\_PERMIT** | トラフィックを許可します。 <br>0x00000002 |FWP\_ACTION\_FLAG\_TERMINATING |
| - **FWP\_ACTION\_CALLOUT\_TERMINATING** | 常にブロックまたは許可を返す吹き出しを呼び出します。 <br>0x00000003 |FWP\_ACTION\_FLAG\_CALLOUT |FWP\_ACTION\_FLAG\_TERMINATING |
| - **FWP\_ACTION\_CALLOUT\_INSPECTION** | ブロックまたは許可を返さない吹き出しを呼び出します。 <br>0x00000004 |FWP\_ACTION\_FLAG\_CALLOUT |FWP\_ACTION\_FLAG\_NON\_TERMINATING |
| - **FWP\_ACTION\_CALLOUT\_UNKNOWN** | ブロックまたは許可を返す可能性がある吹き出しを呼び出します。 <br>0x00000005 |FWP\_ACTION\_FLAG\_CALLOUT |

`filterType`

ポリシー プロバイダーによって選択された任意の GUID。

アクションが吹き出しを呼び出さない場合、つまり **型** に **FWP\_ACTION\_FLAG\_CALLOUT**が含まれていない場合に使用できます。

`calloutKey`

レイヤー内の有効な吹き出しの GUID。

アクションが吹き出しを呼び出すときに使用できます。つまり、 **型** に **FWP\_ACTION\_FLAG\_CALLOUT**が含まれています。

### 解説

**FWPM\_ACTION0** は、FWPM\_ACTIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_callout0"} -->
## FWPM_CALLOUT0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_callout0
- Summary: 吹き出しに関連付けられている状態を格納します。

**FWPM\_CALLOUT0**構造体には、吹き出しに関連付けられている状態が格納されます。

### 構文

```cpp
typedef struct FWPM_CALLOUT0_ {
  GUID               calloutKey;
  FWPM_DISPLAY_DATA0 displayData;
  UINT32             flags;
  GUID               *providerKey;
  FWP_BYTE_BLOB      providerData;
  GUID               applicableLayer;
  UINT32             calloutId;
} FWPM_CALLOUT0;
```

### メンバー

`calloutKey`

セッションを一意に識別します。

[FwpmCalloutAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmcalloutadd0) の呼び出しで GUID が 0 に初期化されると、基本フィルター エンジン (BFE) によって生成されます。

`displayData`

吹き出しに関連付けられた人間が判読できる注釈を含む [FWPM_DISPLAY_DATA0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwpm_display_data0) 構造体。 **FWPM\_DISPLAY\_DATA0**構造体の **name** メンバーが必要です。

`flags`

| 値 | 意味 |
| --- | --- |
| - **FWPM\_CALLOUT\_FLAG\_PERSISTENT** | コールアウトは再起動後も永続的です。 その結果、ブート時やその他の永続的なフィルターによって参照できます。 |
| - **FWPM\_CALLOUT\_FLAG\_USES\_PROVIDER\_CONTEXT** | 吹き出しは、吹き出しを呼び出すフィルターに格納されているプロバイダー コンテキストにアクセスする必要があります。 このフラグが設定されている場合、プロバイダー コンテキストは [FWPM\_FILTER0](https://learn.microsoft.com/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm\_filter0) 構造体から **FWPS\_FILTER0** 構造体にコピーされます。 **FWPS\_FILTER0**構造は WDK に記載されています。 |
| - **FWPM\_CALLOUT\_FLAG\_REGISTERED** | コールアウトは現在カーネルに登録されています。 新しい吹き出しを追加するときは、このフラグを設定しないでください。 これは、既存の吹き出しの状態を照会する場合にのみ使用されます。 |

`providerKey`

吹き出しに関連付けられているプロバイダーを一意に識別します。 メンバーが NULL 以外の場合は、指定したプロバイダーに関連付けられているオブジェクトのみが返されます。

`providerData`

プロバイダーがオブジェクトと共に追加のコンテキスト情報を格納できるようにする、オプションのプロバイダー固有のデータを含む [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob) 構造体。

`applicableLayer`

吹き出しを使用できるレイヤーを指定します。 吹き出しを呼び出すことができるのは、このレイヤー内のフィルターのみです。 詳細については、「 [レイヤー識別子のフィルター処理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/management-filtering-layer-identifiers-)」を参照してください。

`calloutId`

吹き出しを識別する LUID。 これは、 **吹き出し** を呼び出すフィルターの **FWPS\_ACTION0** 構造体に格納されている calloutId です。 **FWPS\_ACTION0**構造は WDK に記載されています。

### 注釈

この構造体の最初の 6 つのメンバーには、オブジェクトを追加するときに指定されたデータが含まれています。

最後のメンバー **calloutId** は、オブジェクトの取得/列挙時に返される追加情報を提供します。

**FWPM\_CALLOUT0** は、FWPM\_CALLOUTの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_change0"} -->
## FWPM_CALLOUT_CHANGE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_change0
- Summary: サブスクライバーにディスパッチされる変更通知を指定します。

**FWPM\_CALLOUT\_CHANGE0**構造体は、サブスクライバーにディスパッチされる変更通知を指定します。

### 構文

```cpp
typedef struct FWPM_CALLOUT_CHANGE0_ {
  FWPM_CHANGE_TYPE changeType;
  GUID             calloutKey;
  UINT32           calloutId;
} FWPM_CALLOUT_CHANGE0;
```

### メンバー

`changeType`

変更の種類を指定する [FWPM_CHANGE_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ne-fwpmtypes-fwpm_change_type) 値。

`calloutKey`

変更された吹き出しの GUID。

`calloutId`

変更された吹き出しの LUID。

### 解説

**FWPM\_CALLOUT\_CHANGE0** は、FWPM\_CALLOUT\_CHANGEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_enum_template0"} -->
## FWPM_CALLOUT_ENUM_TEMPLATE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_enum_template0
- Summary: 吹き出しの列挙を制限するために使用されます。

**FWPM\_CALLOUT\_ENUM\_TEMPLATE0**構造体は、吹き出し列挙を制限するために使用されます。

### 構文

```cpp
typedef struct FWPM_CALLOUT_ENUM_TEMPLATE0_ {
  GUID *providerKey;
  GUID layerKey;
} FWPM_CALLOUT_ENUM_TEMPLATE0;
```

### メンバー

`providerKey`

吹き出しに関連付けられているプロバイダーを一意に識別します。 このメンバーが NULL 以外の場合は、指定されたプロバイダーに関連付けられているオブジェクトのみが返されます。

`layerKey`

レイヤーを一意に識別します。 このメンバーが NULL 以外の場合は、指定したレイヤーに関連付けられている吹き出しのみが返されます。

### 注釈

**FWPM\_CALLOUT\_ENUM\_TEMPLATE0** は、FWPM\_CALLOUT\_ENUM\_TEMPLATEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_subscription0"} -->
## FWPM_CALLOUT_SUBSCRIPTION0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_subscription0
- Summary: 変更通知をサブスクライブするために使用されます。 (FWPM_CALLOUT_SUBSCRIPTION0)

**FWPM\_CALLOUT\_SUBSCRIPTION0**構造体は、変更通知をサブスクライブするために使用されます。

### 構文

```cpp
typedef struct FWPM_CALLOUT_SUBSCRIPTION0_ {
  FWPM_CALLOUT_ENUM_TEMPLATE0 *enumTemplate;
  UINT32                      flags;
  GUID                        sessionKey;
} FWPM_CALLOUT_SUBSCRIPTION0;
```

### メンバー

`enumTemplate`

サブスクリプション [を](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_enum_template0) 制限するために使用されるFWPM\_CALLOUT\_ENUM\_TEMPLATE0構造体。

`flags`

サブスクリプションによって受信された通知の種類。

| 値 | 意味 |
| --- | --- |
| - **FWPM\_SUBSCRIPTION\_FLAG\_NOTIFY\_ON\_ADD** | コールアウトの追加通知をサブスクライブします。 |
| - **FWPM\_SUBSCRIPTION\_FLAG\_NOTIFY\_ON\_DELETE** | コールアウト削除通知をサブスクライブします。 |

`sessionKey`

このセッションを一意に識別します。

### 注釈

通知は、テンプレートに一致する吹き出しに対してのみディスパッチされます。

テンプレートが **NULL の**場合は、すべての吹き出しと一致します。

**FWPM\_CALLOUT\_SUBSCRIPTION0** は、FWPM\_CALLOUT\_SUBSCRIPTIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_classify_option0"} -->
## FWPM_CLASSIFY_OPTION0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_classify_option0
- Summary: FWPM_CLASSIFY_OPTION0構造体。

**FWPM\_CLASSIFY\_OPTION0**構造は、ユニキャストおよびマルチキャスト タイムアウトのオプションとデータを定義するために使用されます。

### 構文

```cpp
typedef struct FWPM_CLASSIFY_OPTION0_ {
  FWP_CLASSIFY_OPTION_TYPE type;
  FWP_VALUE0               value;
} FWPM_CLASSIFY_OPTION0;
```

### メンバー

`type`

[FWP_CLASSIFY_OPTION_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_classify_option_type)値。

`value`

[FWP_VALUE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_value0)構造体。

### 解説

次の表に、 **FWPM\_CLASSIFY\_OPTION0** 構造体のメンバーに使用できる値を示します。

| **type** | **value** |
| --- | --- |
| FWP\_CLASSIFY\_OPTION\_MULTICAST\_STATE | - FWP\_OPTION\_VALUE\_ALLOW\_MULTICAST\_STATE 送信トラフィックでのリンク ローカル マルチキャスト状態の作成を許可する<br>- FWP\_OPTION\_VALUE\_DENY\_MULTICAST\_STATE 送信トラフィックでのリンク ローカル マルチキャスト状態の作成を許可しない<br>- FWP\_OPTION\_VALUE\_ALLOW\_GLOBAL\_MULTICAST\_STATE 送信トラフィックでのグローバル マルチキャスト状態の作成を許可する |
| FWP\_CLASSIFY\_OPTION\_LOOSE\_SOURCE\_MAPPING | - FWP\_OPTION\_VALUE\_ENABLE\_LOOSE\_SOURCE 緩いソース マッピングを有効にする<br>- FWP\_OPTION\_VALUE\_DISABLE\_LOOSE\_SOURCE 緩いソース マッピングを無効にする |
| FWP\_CLASSIFY\_OPTION\_UNICAST\_LIFETIME | - 任意のFWP\_UINT32 |
| FWP\_CLASSIFY\_OPTION\_MCAST\_BCAST\_LIFETIME | - 任意のFWP\_UINT32 |

**FWPM\_CLASSIFY\_OPTION0** は、FWPM\_CLASSIFY\_OPTIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_classify_options0"} -->
## FWPM_CLASSIFY_OPTIONS0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_classify_options0
- Summary: FWPM_CLASSIFY_OPTIONS0構造体は、FWPM_CLASSIFY_OPTION0構造体を格納するために使用されます。

**FWPM\_CLASSIFY\_OPTIONS0** 構造体は、**FWPM\_CLASSIFY\_OPTION0** 構造体を格納するために使用されます。

### 構文

```cpp
typedef struct FWPM_CLASSIFY_OPTIONS0_ {
  UINT32                numOptions;
  FWPM_CLASSIFY_OPTION0 *options;
} FWPM_CLASSIFY_OPTIONS0;
```

### メンバーズ

`numOptions`

メンバーの **オプション内の FWPM\_CLASSIFY\_OPTION0 構造体** 数。

`options`

[size\_is(numCredentials)]

[FWPM_CLASSIFY_OPTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_classify_option0) 構造体の配列へのポインター。

### 備考

**FWPM\_CLASSIFY\_OPTIONS0** は、FWPM\_CLASSIFY\_OPTIONSの特定の実装です。 詳細については、「WFP Version-Independent 名の [と Windows](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) の特定のバージョンを対象とする」を参照してください。

### 必要条件

| 要件 | 価値 |
| --- | --- |
| **サポートされる最小クライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされる最小サーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **ヘッダー** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_connection0"} -->
## FWPM_CONNECTION0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_connection0
- Summary: 接続オブジェクトに関連付けられている状態を格納します。

**FWPM\_CONNECTION0**構造体には、接続オブジェクトに関連付けられている状態が格納されます。

### 構文

```cpp
typedef struct FWPM_CONNECTION0_ {
  UINT64                 connectionId;
  FWP_IP_VERSION         ipVersion;
  union {
    UINT32 localV4Address;
    UINT8  localV6Address[16];
  };
  union {
    UINT32 remoteV4Address;
    UINT8  remoteV6Address[16];
  };
  GUID                   *providerKey;
  IPSEC_TRAFFIC_TYPE     ipsecTrafficModeType;
  IKEEXT_KEY_MODULE_TYPE keyModuleType;
  IKEEXT_PROPOSAL0       mmCrypto;
  IKEEXT_CREDENTIAL2     mmPeer;
  IKEEXT_CREDENTIAL2     emPeer;
  UINT64                 bytesTransferredIn;
  UINT64                 bytesTransferredOut;
  UINT64                 bytesTransferredTotal;
  FILETIME               startSysTime;
} FWPM_CONNECTION0;
```

### メンバー

`connectionId`

種類: **UINT64**

接続のランタイム識別子。

`ipVersion`

種類: [FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version)

使用されている IP バージョン。

`localV4Address`

型: **UINT32**

IPv4 ローカル アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V4**されている場合に使用できます。

`localV6Address[16]`

種類: **UINT8[16]**

IPv6 ローカル アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されている場合に使用できます。

`remoteV4Address`

型: **UINT32**

IPv4 リモート アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V4**されている場合に使用できます。

`remoteV6Address[16]`

種類: **UINT8[16]**

IPv6 リモート アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されている場合に使用できます。

`providerKey`

型: **GUID\***

この接続に関連付けられているプロバイダーを一意に識別します。

`ipsecTrafficModeType`

種類: [IPSEC_TRAFFIC_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_traffic_type)

IPsec トラフィックの種類。

`keyModuleType`

種類: [IKEEXT_KEY_MODULE_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_key_module_type)

キーモジュールの種類。

`mmCrypto`

種類: [IKEEXT_PROPOSAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_proposal0)

IKE/AuthIP メイン モードの提案。

`mmPeer`

種類: [IKEEXT_CREDENTIAL2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential2)

メイン モードの資格情報。

`emPeer`

種類: [IKEEXT_CREDENTIAL2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential2)

拡張モードの資格情報。

`bytesTransferredIn`

種類: **UINT64**

接続によって転送された受信バイトの合計数。

`bytesTransferredOut`

種類: **UINT64**

接続によって転送された送信バイトの合計数。

`bytesTransferredTotal`

種類: **UINT64**

接続によって転送された合計バイト数 (受信と送信)。

`startSysTime`

種類: **FILETIME**

接続が作成された時刻。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_connection_enum_template0"} -->
## FWPM_CONNECTION_ENUM_TEMPLATE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_connection_enum_template0
- Summary: 接続オブジェクトの列挙を制限するために使用されます。

**FWPM\_CONNECTION\_ENUM\_TEMPLATE0**構造体は、接続オブジェクトの列挙を制限するために使用されます。

### 構文

```cpp
typedef struct FWPM_CONNECTION_ENUM_TEMPLATE0_ {
  UINT64 connectionId;
  UINT32 flags;
} FWPM_CONNECTION_ENUM_TEMPLATE0;
```

### メンバー

`connectionId`

接続オブジェクトを一意に識別します。

`flags`

| 値 | 意味 |
| --- | --- |
| - **FWPM\_CONNECTION\_ENUM\_FLAG\_QUERY\_BYTES\_TRANSFERRED**<br>- 0x00000001 | 設定されている場合、IPsec ドライバーは、この接続を介して転送された現在のバイトに対して照会されます (監視ツールは、クエリ機能が常にオンのままである必要なく、正確なデータを収集できます)。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_connection_subscription0"} -->
## FWPM_CONNECTION_SUBSCRIPTION0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_connection_subscription0
- Summary: 接続オブジェクトに関する通知をサブスクライブするために使用される情報を格納します。

**FWPM\_CONNECTION\_SUBSCRIPTION0**構造体には、接続オブジェクトに関する通知をサブスクライブするために使用される情報が格納されます。

### 構文

```cpp
typedef struct FWPM_CONNECTION_SUBSCRIPTION0_ {
  FWPM_CONNECTION_ENUM_TEMPLATE0 *enumTemplate;
  UINT32                         flags;
  GUID                           sessionKey;
} FWPM_CONNECTION_SUBSCRIPTION0;
```

### メンバー

`enumTemplate`

種類: **[FWPM_CONNECTION_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_connection_enum_template0)**

サブスクリプションを制限するための列挙テンプレート。

`flags`

システムで使用するために予約されています。

`sessionKey`

サブスクリプションを作成したセッションを識別します。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_field0"} -->
## FWPM_FIELD0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_field0
- Summary: フィールドのスキーマ情報を指定します。

**FWPM\_FIELD0**構造体は、フィールドのスキーマ情報を指定します。

### 構文

```cpp
typedef struct FWPM_FIELD0_ {
  GUID            *fieldKey;
  FWPM_FIELD_TYPE type;
  FWP_DATA_TYPE   dataType;
} FWPM_FIELD0;
```

### メンバー

`fieldKey`

フィールドを一意に識別します。 条件 [識別子のフィルター処理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/filtering-condition-identifiers-)に関するトピックの「FWPM\_CONDITION\_\* 識別子」を参照してください。

`type`

**dataType** の解釈方法を決定します。

詳細については、「 [FWPM_FIELD_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ne-fwpmtypes-fwpm_field_type) 」を参照してください。

`dataType`

分類に渡されるデータ型。

詳細については、「 [FWP_DATA_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_data_type) 」を参照してください。

### 解説

**FWPM\_FIELD0** は、FWPM\_FIELDの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter0"} -->
## FWPM_FILTER0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter0
- Summary: フィルターに関連付けられている状態を格納します。

**FWPM\_FILTER0**構造体には、フィルターに関連付けられている状態が格納されます。

### 構文

```cpp
typedef struct FWPM_FILTER0_ {
  GUID                   filterKey;
  FWPM_DISPLAY_DATA0     displayData;
  UINT32                 flags;
  GUID                   *providerKey;
  FWP_BYTE_BLOB          providerData;
  GUID                   layerKey;
  GUID                   subLayerKey;
  FWP_VALUE0             weight;
  UINT32                 numFilterConditions;
  FWPM_FILTER_CONDITION0 *filterCondition;
  FWPM_ACTION0           action;
  union {
    UINT64 rawContext;
    GUID   providerContextKey;
  };
  GUID                   *reserved;
  UINT64                 filterId;
  FWP_VALUE0             effectiveWeight;
} FWPM_FILTER0;
```

### メンバー

`filterKey`

セッションを一意に識別します。

[FwpmFilterAdd0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfilteradd0) の呼び出しで GUID が 0 に初期化されると、基本フィルター エンジン (BFE) によって生成されます。

`displayData`

フィルター [に](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwpm_display_data0) 関連付けられた人間が判読できる注釈を含むFWPM\_DISPLAY\_DATA0構造体。 **FWPM\_DISPLAY\_DATA0**構造体の **name** メンバーが必要です。

`flags`

次の値の組み合わせ。

| フィルター フラグ | 意味 |
| --- | --- |
| - \*\*FWPM\_FILTER\_FLAG\_NONE\*\* | 既定値。 |
| - \*\*FWPM\_FILTER\_FLAG\_PERSISTENT\*\* | フィルターは永続的です。つまり、BFE の停止/開始間で存続します。 \*\*注\*\* このフラグは\*\*FWPM\_FILTER\_FLAG\_BOOTTIME\*\* と一緒に設定することはできません。 |
| - \*\*FWPM\_FILTER\_FLAG\_BOOTTIME\*\* | BFE が開始される前でも、ブート時にフィルターが適用されます。 \*\*注\*\* このフラグは\*\*FWPM\_FILTER\_FLAG\_PERSISTENT\*\* と一緒に設定することはできません。 |
| - \*\*FWPM\_FILTER\_FLAG\_HAS\_PROVIDER\_CONTEXT\*\* | フィルターはプロバイダー コンテキストを参照します。 |
| - \*\*FWPM\_FILTER\_FLAG\_CLEAR\_ACTION\_RIGHT\*\* | フィルター アクションを右にクリアします。 |
| - \*\*FWPM\_FILTER\_FLAG\_PERMIT\_IF\_CALLOUT\_UNREGISTERED\*\* | 吹き出しが登録されていない場合、フィルターは許可フィルターとして扱われます。 \*\*注\*\* このフラグは、\*\*action\*\* 型が \*\*FWP\_ACTION\_CALLOUT\_TERMINATING\*\* または \*\*FWP\_ACTION\_CALLOUT\_UNKNOWN\*\* の場合にのみ設定できます。 |
| - \*\*FWPM\_FILTER\_FLAG\_DISABLED\*\* | フィルターが無効になっています。 プロバイダーのフィルターは、プロバイダーに Windows サービス名が関連付けられていない場合、または関連付けられているサービスが自動開始に設定されていない場合に、BFE が起動すると無効になります。 \*\*注\*\* このフラグは、新しいフィルターを追加するときに設定できません。 フィルターを取得または列挙する場合にのみ、BFE から返すことができます。 |
| - \*\*FWPM\_FILTER\_FLAG\_INDEXED\*\* | フィルターのインデックスは、分類中の検索の高速化に役立ちます。 \*\*注\*\* Windows 8とWindows Server 2012でのみ使用できます。 |

`providerKey`

このフィルターを管理するポリシー プロバイダーのオプションの GUID。 定義済みのポリシー プロバイダーの一覧については、「 [組み込みのプロバイダー識別子](https://learn.microsoft.com/ja-jp/windows/win32/fwp/built-in-provider-identifiers) 」を参照してください。

`providerData`

オブジェクトに追加のコンテキスト情報を格納するためにプロバイダーによって使用されるオプションのプロバイダー固有のデータを含む [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob) 構造体。

`layerKey`

フィルターが存在するレイヤーの GUID。 使用可能な値の一覧については、「 [レイヤー識別子のフィルター処理](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) 」を参照してください。

`subLayerKey`

フィルターが存在するサブレイヤーの GUID。 組み込みのサブレイヤーの一覧については、「 [Sub-Layer 識別子のフィルター処理](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-sublayer-identifiers) 」を参照してください。

これがIID\_NULLに設定されている場合、フィルターは既定のサブレイヤーに追加されます。

`weight`

フィルター [の](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_value0) 重みを指定するFWP\_VALUE0構造体。 重みはフィルターの優先度を示します。数値の大きい重みの方が優先順位が高くなります (重みが低いフィルターの前に評価されます)。

**weight** に使用できる型の値は次のとおりです。

| \*\*weight\*\* 型 | 意味 |
| --- | --- |
| - \*\*FWP\_UINT64\*\* | BFE は、指定された値をフィルターの重みとして使用します。 |
| - \*\*FWP\_UINT8\*\*<br>- 0–15 | BFE は、指定された値を重み範囲インデックスとして使用し、その範囲内のフィルターの重みを計算します。 詳細については、「 [重みの割り当てをフィルター処理](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-assignment) する」を参照してください。 |
| - \*\*FWP\_EMPTY\*\* | BFE は、フィルター条件に基づいて自動的に重みを割り当てます。 |

[フィルターの重みの](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-identifiers)計算に使用できる組み込み定数については、「フィルター重み識別子」を参照してください。

`numFilterConditions`

フィルター条件の数。

`filterCondition`

すべてのフィルター条件を含む [FWPM_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_condition0) 構造体の配列。 アクションを実行するには、すべて true である必要があります。 つまり、条件は AND 演算子を使用して評価されます。 条件が指定されていない場合、アクションは常に実行されます。
\*\*注\*\* Windows 7 および Windows Server 2008 R2 では、同じ fieldKey を持つ連続する条件が OR 演算子を使用して評価されます。
`action`

すべてのフィルター条件が true の場合に実行するアクションを指定する [FWPM_ACTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_action0) 構造体。

`rawContext`

フィルターにプロバイダー コンテキスト情報がない場合、つまり **フラグ** にFWPM\_FILTER\_FLAG\_HAS\_PROVIDER\_CONTEXTが含まれていない場合 **に**使用できます。 組み込み可能な値の一覧については、「 [フィルター コンテキスト識別子](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-context-identifiers) 」を参照してください。

**rawContext** は、WDK に記載されている対応する**FWPS\_FILTER0**構造体の**コンテキスト** メンバーに "そのまま" 配置されます。

`providerContextKey`

フィルターにプロバイダー コンテキスト情報がある場合、つまり **フラグ** に **FWPM\_FILTER\_FLAG\_HAS\_PROVIDER\_CONTEXT**が含まれている場合に使用できます。 定義済みのポリシー プロバイダー コンテキストの一覧については、「 [組み込みの](https://learn.microsoft.com/ja-jp/windows/win32/fwp/built-in-provider-context-identifiers) プロバイダー コンテキスト識別子」を参照してください。

**providerContextKey** によって指定されたプロバイダー コンテキストの LUID は、WDK に記載されている対応する**FWPS\_FILTER0**構造体の**コンテキスト** メンバーを入力するために使用されます。

`reserved`

システムで使用するために予約されています。

`filterId`

フィルターを識別する LUID。 これは、WDK に記載されている対応する **FWPS\_FILTER0** 構造体の LUID でもあります。

`effectiveWeight`

WDK に記載されている [FWPS_FILTER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_value0) に割り当てられた重みを含む **FWP\_VALUE0**構造体。

### 注釈

この構造体の最初の 10 個のメンバーには、オブジェクトを追加するときに提供される情報が含まれています。

最後のメンバー **filterId** と **effectiveWeight** は、オブジェクトの取得/列挙時に追加情報を提供します。

**FWPM\_FILTER0** は、FWPM\_FILTERの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_change0"} -->
## FWPM_FILTER_CHANGE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_change0
- Summary: サブスクライバーにディスパッチされた変更通知を格納します。

**FWPM\_FILTER\_CHANGE0**構造体には、サブスクライバーにディスパッチされた変更通知が格納されます。

### 構文

```cpp
typedef struct FWPM_FILTER_CHANGE0_ {
  FWPM_CHANGE_TYPE changeType;
  GUID             filterKey;
  UINT64           filterId;
} FWPM_FILTER_CHANGE0;
```

### メンバー

`changeType`

ディスパッチする変更通知の種類を指定する[FWPM_CHANGE_TYPE値。](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ne-fwpmtypes-fwpm_change_type)

`filterKey`

変更されたフィルターの GUID。

`filterId`

変更されたフィルターの LUID。

### 注釈

**FWPM\_FILTER\_CHANGE0** は、FWPM\_FILTER\_CHANGEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_condition0"} -->
## FWPM_FILTER_CONDITION0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_condition0
- Summary: アクションを実行するために true である必要があるフィルター条件を表します。

**FWPM\_FILTER\_CONDITION0**構造体は、アクションを実行するために true である必要があるフィルター条件を表します。

### 構文

```cpp
typedef struct FWPM_FILTER_CONDITION0_ {
  GUID                 fieldKey;
  FWP_MATCH_TYPE       matchType;
  FWP_CONDITION_VALUE0 conditionValue;
} FWPM_FILTER_CONDITION0;
```

### メンバー

`fieldKey`

テストするフィールドの GUID。 使用可能なキーは、[ [フィルター条件識別子\]](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-condition-identifiers-) の下に一覧表示されます。

`matchType`

[実行](https://docs.microsoft.com/windows/desktop/api/fwptypes/ne-fwptypes-fwp_match_type)する一致の種類を指定するFWP\_MATCH\_TYPE値。

`conditionValue`

フィールドに一致する値を含む [FWP_CONDITION_VALUE0](https://docs.microsoft.com/windows/desktop/api/fwptypes/ns-fwptypes-fwp_condition_value0) 構造体。

### 注釈

フィールド GUID はレイヤー内でのみ一意であるため、フィールドを一意に識別するには、フィールド GUID とレイヤー GUID の両方が必要です。

のデータ型

詳細な互換性規則については、[FWP_MATCH_TYPE](https://docs.microsoft.com/windows/desktop/api/fwptypes/ne-fwptypes-fwp_match_type)。

**FWPM\_FILTER\_CONDITION0** は、FWPM\_FILTER\_CONDITIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

##### 例

次の C++ の例は、条件を初期化してフィルターに追加する方法を示しています。

```cpp
#include <windows.h>
#include <fwpmu.h>
#include <stdio.h>

#pragma comment(lib, "Fwpuclnt.lib")

// Some application to use for filter testing.
#define FILE0_PATH L"C:\\Program Files\\AppDirectory\\SomeApplication.exe"

void main()
{
    FWP_BYTE_BLOB *fwpApplicationByteBlob;
    FWPM_FILTER0 fwpFilter;
    FWPM_FILTER_CONDITION0 fwpConditions[4];
    int conCount = 0;
    DWORD result = ERROR_SUCCESS; 

    fwpApplicationByteBlob = (FWP_BYTE_BLOB*) malloc(sizeof(FWP_BYTE_BLOB));
    
    printf("Retrieving application identifier for filter testing.\n"); 
    result = FwpmGetAppIdFromFileName0(FILE0_PATH, &fwpApplicationByteBlob);
    if (result != ERROR_SUCCESS)
    {
        printf("FwpmGetAppIdFromFileName failed (%d).\n", result);
        return;
    }

      // Application identifier filter condition.
      fwpConditions[conCount].fieldKey = FWPM_CONDITION_ALE_APP_ID;
      fwpConditions[conCount].matchType = FWP_MATCH_EQUAL;
      fwpConditions[conCount].conditionValue.type = FWP_BYTE_BLOB_TYPE;
      fwpConditions[conCount].conditionValue.byteBlob = fwpApplicationByteBlob;
            
      ++conCount;

      // TCP protocol filter condition
      fwpConditions[conCount].fieldKey = FWPM_CONDITION_IP_PROTOCOL;
      fwpConditions[conCount].matchType = FWP_MATCH_EQUAL;
      fwpConditions[conCount].conditionValue.type = FWP_UINT8;
      fwpConditions[conCount].conditionValue.uint8 = IPPROTO_TCP;

      ++conCount;

      // Add conditions and condition count to a filter.
      memset(&fwpFilter, 0, sizeof(FWPM_FILTER0));

      fwpFilter.numFilterConditions = conCount;
      if (conCount > 0)
        fwpFilter.filterCondition = fwpConditions;

      // Finish initializing filter...

    return;
}

```

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_enum_template0"} -->
## FWPM_FILTER_ENUM_TEMPLATE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_enum_template0
- Summary: フィルターの列挙に使用されます。

**FWPM\_FILTER\_ENUM\_TEMPLATE0**構造体は、フィルターの列挙に使用されます。

### 構文

```cpp
typedef struct FWPM_FILTER_ENUM_TEMPLATE0_ {
  GUID                                 *providerKey;
  GUID                                 layerKey;
  FWP_FILTER_ENUM_TYPE                 enumType;
  UINT32                               flags;
  FWPM_PROVIDER_CONTEXT_ENUM_TEMPLATE0 *providerContextTemplate;
  UINT32                               numFilterConditions;
  FWPM_FILTER_CONDITION0               *filterCondition;
  UINT32                               actionMask;
  GUID                                 *calloutKey;
} FWPM_FILTER_ENUM_TEMPLATE0;
```

### メンバー

`providerKey`

このフィルターに関連付けられているプロバイダーを一意に識別します。

`layerKey`

フィールドを列挙するレイヤー。

`enumType`

フィルター条件の解釈方法を決定する [FWP_FILTER_ENUM_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_filter_enum_type) 値。

`flags`

| 値 | 意味 |
| --- | --- |
| - **FWP\_FILTER\_ENUM\_FLAG\_BEST\_TERMINATING\_MATCH** | 最も高い重みを持つ終端フィルターのみを返します。 |
| - **FWP\_FILTER\_ENUM\_FLAG\_SORTED** | 重みで並べ替えられた一致するすべてのフィルターを返します (最高から最低)。 |
| - **FWP\_FILTER\_ENUM\_FLAG\_BOOTTIME\_ONLY** | ブート時フィルターのみを返します。 |
| - **FWP\_FILTER\_ENUM\_FLAG\_INCLUDE\_BOOTTIME** | ブート時フィルターを含める。 **FWP\_FILTER\_ENUM\_FLAG\_BOOTTIME\_ONLY** フラグが設定されている場合は無視されます。 |
| - **FWP\_FILTER\_ENUM\_FLAG\_INCLUDE\_DISABLED** | 無効なフィルターを含める。 **FWP\_FILTER\_ENUM\_FLAG\_BOOTTIME\_ONLY** フラグが設定されている場合は無視されます。 |
| - **FWP\_FILTER\_ENUM\_VALID\_FLAGS** | **FWP\_FILTER\_ENUM\_FLAG\_BEST\_TERMINATING\_MATCH**と**FWP\_FILTER\_ENUM\_FLAG\_SORTED**の組み合わせ。 |

`providerContextTemplate`

列挙されるフィルターの数を制限するために使用される[FWPM_PROVIDER_CONTEXT_ENUM_TEMPLATE0構造体。](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_enum_template0)**NULL** 以外の場合は、プロバイダー コンテキストがテンプレートと一致するフィルターのみを列挙します。

`numFilterConditions`

フィルター条件の数。 0 の場合、すべてのフィルターが一致します。

`filterCondition`

個別のフィルター条件を含む [FWPM_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_condition0) 構造体の配列 (重複したフィルター条件によってエラーが生成されます)。

`actionMask`

**actionMask** に少なくとも 1 つのビットが含まれるアクションの種類のフィルターのみが返されます。 **FWP\_ACTION\_**定数を直接使用すると、複数のビットが含まれるため、意図したとおりに動作しない場合があります。 一般的な例をいくつか次の表に示します (**^** は論理 XOR 演算子を表します)。

| 値 | 意味 |
| --- | --- |
| - FWP\_ACTION\_BLOCK ^ FWP\_ACTION\_FLAG\_TERMINATING | \*\*FWP\_ACTION\_BLOCK\*\* アクションを持つフィルターを列挙します。 |
| - FWP\_ACTION\_PERMIT ^ FWP\_ACTION\_FLAG\_TERMINATING | \*\*FWP\_ACTION\_PERMIT\*\* アクションを持つフィルターを列挙します。 |
| - \*\*FWP\_ACTION\_FLAG\_CALLOUT\*\* | 吹き出しドライバーを参照するフィルターを列挙します。 \*\*注\*\* \*\*calloutKey\*\* を \*\*NULL\*\* にすることはできません。 |
| - 0xFFFFFFFF | 列挙時にフィルターのアクションの種類を無視します。 |

`calloutKey`

吹き出しを一意に識別します。

### 注釈

**FWPM\_FILTER\_ENUM\_TEMPLATE0** は、FWPM\_FILTER\_ENUM\_TEMPLATEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_subscription0"} -->
## FWPM_FILTER_SUBSCRIPTION0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_subscription0
- Summary: 変更通知をサブスクライブするために使用されます。

**FWPM\_FILTER\_SUBSCRIPTION0**構造体は、変更通知をサブスクライブするために使用されます。

### 構文

```cpp
typedef struct FWPM_FILTER_SUBSCRIPTION0_ {
  FWPM_FILTER_ENUM_TEMPLATE0 *enumTemplate;
  UINT32                     flags;
  GUID                       sessionKey;
} FWPM_FILTER_SUBSCRIPTION0;
```

### メンバー

`enumTemplate`

サブスクリプション [を](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_enum_template0) 制限するために使用されるFWPM\_FILTER\_ENUM\_TEMPLATE0構造。

`flags`

サブスクリプションによって受信された通知の種類。

| 値 | 意味 |
| --- | --- |
| - **FWPM\_SUBSCRIPTION\_FLAG\_NOTIFY\_ON\_ADD** | フィルターの追加通知をサブスクライブします。 |
| - **FWPM\_SUBSCRIPTION\_FLAG\_NOTIFY\_ON\_DELETE** | フィルター削除通知をサブスクライブします。 |

`sessionKey`

このセッションを一意に識別します。

### 解説

通知は、テンプレートに一致するフィルターに対してのみディスパッチされます。

テンプレートが **NULL の**場合は、すべてのフィルターに一致します。

**FWPM\_FILTER\_SUBSCRIPTION0** は、FWPM\_FILTER\_SUBSCRIPTIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_layer0"} -->
## FWPM_LAYER0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_layer0
- Summary: レイヤーのスキーマ情報。

**FWPM\_LAYER0**構造体には、レイヤーのスキーマ情報が含まれています。

### 構文

```cpp
typedef struct FWPM_LAYER0_ {
  GUID               layerKey;
  FWPM_DISPLAY_DATA0 displayData;
  UINT32             flags;
  UINT32             numFields;
  FWPM_FIELD0        *field;
  GUID               defaultSubLayerKey;
  UINT16             layerId;
} FWPM_LAYER0;
```

### メンバー

`layerKey`

レイヤーを一意に識別します。

`displayData`

レイヤーに人間が判読できる形式で注釈を付けることができます。 [FWPM_DISPLAY_DATA0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwpm_display_data0)構造体は **NULL** ではありません。

`flags`

指定できる値

| 値 | 意味 |
| --- | --- |
| - **FWPM\_LAYER\_FLAG\_KERNEL** | カーネル モードで分類されたレイヤー。 |
| - **FWPM\_LAYER\_FLAG\_BUILTIN** | レイヤーの組み込み。 削除できません。 |
| - **FWPM\_LAYER\_FLAG\_CLASSIFY\_MOSTLY** | 列挙ではなく分類用に最適化されたレイヤー。 |
| - **FWPM\_LAYER\_FLAG\_BUFFERED** | レイヤーはバッファーに格納されます。 |

`numFields`

レイヤー内のフィールドの数。

`field`

レイヤーのフィールドのスキーマ情報。

詳細については、「 [FWPM_FIELD0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_field0) 」を参照してください。

`defaultSubLayerKey`

フィルターが null サブレイヤーと共に追加されるときに使用されるサブレイヤー。

`layerId`

このレイヤーを識別する LUID。

### 解説

**FWPM\_LAYER0** は、FWPM\_LAYERの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_layer_enum_template0"} -->
## FWPM_LAYER_ENUM_TEMPLATE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_layer_enum_template0
- Summary: レイヤーの列挙に使用されます。

**FWPM\_LAYER\_ENUM\_TEMPLATE0**構造体は、レイヤーの列挙に使用されます。

### 構文

```cpp
typedef struct FWPM_LAYER_ENUM_TEMPLATE0_ {
  UINT64 reserved;
} FWPM_LAYER_ENUM_TEMPLATE0;
```

### メンバー

`reserved`

システムで使用するために予約されています。

### 解説

現在、列挙を制限する方法はありません。すべてのレイヤーが返されます。

**FWPM\_LAYER\_ENUM\_TEMPLATE0** は、FWPM\_LAYER\_ENUM\_TEMPLATEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event0"} -->
## FWPM_NET_EVENT0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event0
- Summary: すべてのイベントの種類に関する情報が含まれます。 (FWPM_NET_EVENT0)

**FWPM\_NET\_EVENT0**構造体には、すべてのイベントの種類に関する情報が含まれています。 [FWPM_NET_EVENT1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event1) を使用できます。 Windows 8 の場合は、 [FWPM_NET_EVENT2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event2) を使用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT0_ {
  FWPM_NET_EVENT_HEADER0 header;
  FWPM_NET_EVENT_TYPE    type;
  union {
    FWPM_NET_EVENT_IKEEXT_MM_FAILURE0 *ikeMmFailure;
    FWPM_NET_EVENT_IKEEXT_QM_FAILURE0 *ikeQmFailure;
    FWPM_NET_EVENT_IKEEXT_EM_FAILURE0 *ikeEmFailure;
    FWPM_NET_EVENT_CLASSIFY_DROP0     *classifyDrop;
    FWPM_NET_EVENT_IPSEC_KERNEL_DROP0 *ipsecDrop;
    FWPM_NET_EVENT_IPSEC_DOSP_DROP0   *idpDrop;
  };
} FWPM_NET_EVENT0;
```

### メンバー

`header`

すべてのイベントに共通する情報を含む [FWPM_NET_EVENT_HEADER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header0) 構造体。

`type`

イベントの種類を指定する [FWPM_NET_EVENT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_net_event_type) 値。

`ikeMmFailure`

IKE [メイン](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_mm_failure0) モードエラーに関する情報を含むFWPM\_NET\_EVENT\_IKEEXT\_MM\_FAILURE0構造体のアドレス。

**型**がFWPM\_NET\_EVENT\_TYPE\_IKEEXT\_MM\_FAILUREされている場合**に**使用できます。

`ikeQmFailure`

IKE クイック モード [エラーに関](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_qm_failure0) する情報を含むFWPM\_NET\_EVENT\_IKEEXT\_QM\_FAILURE0構造体のアドレス。

**型**が**FWPM\_NET\_EVENT\_TYPE\_IKEEXT\_QM\_FAILURE**されている場合に使用できます。

`ikeEmFailure`

IKE ユーザー モードエラーに関する情報を含む [FWPM_NET_EVENT_IKEEXT_EM_FAILURE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_em_failure0) 構造体のアドレス。

**型**が**FWPM\_NET\_EVENT\_TYPE\_IKEEXT\_EM\_FAILURE**されている場合に使用できます。

`classifyDrop`

ドロップ イベントに関する情報を含む [FWPM_NET_EVENT_CLASSIFY_DROP0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop0) 構造体のアドレス。

**型**が**FWPM\_NET\_EVENT\_TYPE\_CLASSIFY\_DROP**されている場合に使用できます。

`ipsecDrop`

IPsec カーネル ドロップ [イベントに関](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ipsec_kernel_drop0) する情報を含むFWPM\_NET\_EVENT\_IPSEC\_KERNEL\_DROP0構造体のアドレス。

**型**がFWPM\_NET\_EVENT\_TYPE\_IPSEC\_KERNEL\_DROPされている場合**に**使用できます。

`idpDrop`

IPsec DoS Protection [イベントに関](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ipsec_dosp_drop0) する情報を含むFWPM\_NET\_EVENT\_IPSEC\_DOSP\_DROP0構造体のアドレス。

**type** が**FWPM\_NET\_EVENT\_IPSEC\_DOSP\_DROP**されている場合に使用できます。

注意

Windows Server 2008 R2、Windows 7 以降でのみ使用できます。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event1"} -->
## FWPM_NET_EVENT1 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event1
- Summary: すべてのイベントの種類に関する情報が含まれます。 (FWPM_NET_EVENT1)

**FWPM\_NET\_EVENT1**構造体には、すべてのイベントの種類に関する情報が含まれています。 [FWPM_NET_EVENT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event0) を使用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT1_ {
  FWPM_NET_EVENT_HEADER1 header;
  FWPM_NET_EVENT_TYPE    type;
  union {
    FWPM_NET_EVENT_IKEEXT_MM_FAILURE1 *ikeMmFailure;
    FWPM_NET_EVENT_IKEEXT_QM_FAILURE0 *ikeQmFailure;
    FWPM_NET_EVENT_IKEEXT_EM_FAILURE1 *ikeEmFailure;
    FWPM_NET_EVENT_CLASSIFY_DROP1     *classifyDrop;
    FWPM_NET_EVENT_IPSEC_KERNEL_DROP0 *ipsecDrop;
    FWPM_NET_EVENT_IPSEC_DOSP_DROP0   *idpDrop;
  };
} FWPM_NET_EVENT1;
```

### メンバー

`header`

すべてのイベントに共通する情報を含む [FWPM_NET_EVENT_HEADER1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header1) 構造体。

`type`

イベントの種類を指定する [FWPM_NET_EVENT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_net_event_type) 値。

`ikeMmFailure`

IKE [メイン](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_mm_failure1) モードエラーに関する情報を含むFWPM\_NET\_EVENT\_IKEEXT\_MM\_FAILURE1構造体のアドレス。

**型**がFWPM\_NET\_EVENT\_TYPE\_IKEEXT\_MM\_FAILUREされている場合**に**使用できます。

`ikeQmFailure`

IKE クイック モード [エラーに関](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_qm_failure0) する情報を含むFWPM\_NET\_EVENT\_IKEEXT\_QM\_FAILURE0構造体のアドレス。

**型**が**FWPM\_NET\_EVENT\_TYPE\_IKEEXT\_QM\_FAILURE**されている場合に使用できます。

`ikeEmFailure`

IKE ユーザー モード [エラーに関](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_em_failure1) する情報を含むFWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE1構造体のアドレス。

**型**が**FWPM\_NET\_EVENT\_TYPE\_IKEEXT\_EM\_FAILURE**されている場合に使用できます。

`classifyDrop`

ドロップ イベントに関する情報を含む [FWPM_NET_EVENT_CLASSIFY_DROP1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop1) 構造体のアドレス。

**型**が**FWPM\_NET\_EVENT\_TYPE\_CLASSIFY\_DROP**されている場合に使用できます。

`ipsecDrop`

IPsec カーネル ドロップ [イベントに関](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ipsec_kernel_drop0) する情報を含むFWPM\_NET\_EVENT\_IPSEC\_KERNEL\_DROP0構造体のアドレス。

**型**がFWPM\_NET\_EVENT\_TYPE\_IPSEC\_KERNEL\_DROPされている場合**に**使用できます。

`idpDrop`

IPsec DoS Protection [イベントに関](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ipsec_dosp_drop0) する情報を含むFWPM\_NET\_EVENT\_IPSEC\_DOSP\_DROP0構造体のアドレス。

**type** が**FWPM\_NET\_EVENT\_IPSEC\_DOSP\_DROP**されている場合に使用できます。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event2"} -->
## FWPM_NET_EVENT2 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event2
- Summary: すべてのイベントの種類に関する情報が含まれます。 (FWPM_NET_EVENT2)

**FWPM\_NET\_EVENT2**構造体には、すべてのイベントの種類に関する情報が含まれています。 [FWPM_NET_EVENT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event0) を使用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT2_ {
  FWPM_NET_EVENT_HEADER2 header;
  FWPM_NET_EVENT_TYPE    type;
  union {
    FWPM_NET_EVENT_IKEEXT_MM_FAILURE1 *ikeMmFailure;
    FWPM_NET_EVENT_IKEEXT_QM_FAILURE0 *ikeQmFailure;
    FWPM_NET_EVENT_IKEEXT_EM_FAILURE1 *ikeEmFailure;
    FWPM_NET_EVENT_CLASSIFY_DROP2     *classifyDrop;
    FWPM_NET_EVENT_IPSEC_KERNEL_DROP0 *ipsecDrop;
    FWPM_NET_EVENT_IPSEC_DOSP_DROP0   *idpDrop;
    FWPM_NET_EVENT_CLASSIFY_ALLOW0    *classifyAllow;
    FWPM_NET_EVENT_CAPABILITY_DROP0   *capabilityDrop;
    FWPM_NET_EVENT_CAPABILITY_ALLOW0  *capabilityAllow;
    FWPM_NET_EVENT_CLASSIFY_DROP_MAC0 *classifyDropMac;
  };
} FWPM_NET_EVENT2;
```

### メンバー

`header`

種類: **[FWPM_NET_EVENT_HEADER2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header2)**

すべてのイベントに共通の情報。

`type`

種類: **[FWPM_NET_EVENT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_net_event_type)**

イベントの種類。

`ikeMmFailure`

種類: **[FWPM_NET_EVENT_IKEEXT_MM_FAILURE1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_mm_failure1)**\*

IKE メイン モードエラーに関する情報。

**型**がFWPM\_NET\_EVENT\_TYPE\_IKEEXT\_MM\_FAILUREされている場合**に**使用できます。

`ikeQmFailure`

種類: **[FWPM_NET_EVENT_IKEEXT_QM_FAILURE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_qm_failure0)**\*

IKE クイック モードエラーに関する情報。

**型**が**FWPM\_NET\_EVENT\_TYPE\_IKEEXT\_QM\_FAILURE**されている場合に使用できます。

`ikeEmFailure`

種類: **[FWPM_NET_EVENT_IKEEXT_EM_FAILURE1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_em_failure1)**\*

IKE ユーザー モードエラーに関する情報。

**型**が**FWPM\_NET\_EVENT\_TYPE\_IKEEXT\_EM\_FAILURE**されている場合に使用できます。

`classifyDrop`

種類: **[FWPM_NET_EVENT_CLASSIFY_DROP2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop2)**\*

ドロップ イベントに関する情報。

**型**が**FWPM\_NET\_EVENT\_TYPE\_CLASSIFY\_DROP**されている場合に使用できます。

`ipsecDrop`

種類: **[FWPM_NET_EVENT_IPSEC_KERNEL_DROP0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ipsec_kernel_drop0)**\*

IPsec カーネル ドロップ イベントに関する情報。

**型**がFWPM\_NET\_EVENT\_TYPE\_IPSEC\_KERNEL\_DROPされている場合**に**使用できます。

`idpDrop`

種類: **[FWPM_NET_EVENT_IPSEC_DOSP_DROP0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ipsec_dosp_drop0)**\*

IPsec DoS Protection イベントに関する情報。

**type** が**FWPM\_NET\_EVENT\_IPSEC\_DOSP\_DROP**されている場合に使用できます。

`classifyAllow`

種類: **[FWPM_NET_EVENT_CLASSIFY_ALLOW0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_allow0)**\*

許可イベントに関する情報。

`capabilityDrop`

種類: **[FWPM_NET_EVENT_CAPABILITY_DROP0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_capability_drop0)**\*

機能関連のドロップ イベントに関する情報。

`capabilityAllow`

種類: **[FWPM_NET_EVENT_CAPABILITY_ALLOW0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_capability_allow0)**\*

機能関連の許可イベントに関する情報。

`classifyDropMac`

種類: **[FWPM_NET_EVENT_CLASSIFY_DROP_MAC0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop_mac0)**\*

MAC レイヤー ドロップ イベントに関する情報。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event3"} -->
## FWPM_NET_EVENT3 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event3
- Summary: すべてのイベントの種類に関する情報が含まれます。 (FWPM_NET_EVENT3)

**FWPM\_NET\_EVENT3**構造体には、すべてのイベントの種類に関する情報が含まれています。 [FWPM_NET_EVENT2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event2) を使用できます。 Windows 7 の場合は、 [FWPM_NET_EVENT1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event1) を使用できます。 Windows Vista の場合は、 [FWPM_NET_EVENT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event0) を使用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT3_ {
  FWPM_NET_EVENT_HEADER3 header;
  FWPM_NET_EVENT_TYPE    type;
  union {
    FWPM_NET_EVENT_IKEEXT_MM_FAILURE1 *ikeMmFailure;
    FWPM_NET_EVENT_IKEEXT_QM_FAILURE0 *ikeQmFailure;
    FWPM_NET_EVENT_IKEEXT_EM_FAILURE1 *ikeEmFailure;
    FWPM_NET_EVENT_CLASSIFY_DROP2     *classifyDrop;
    FWPM_NET_EVENT_IPSEC_KERNEL_DROP0 *ipsecDrop;
    FWPM_NET_EVENT_IPSEC_DOSP_DROP0   *idpDrop;
    FWPM_NET_EVENT_CLASSIFY_ALLOW0    *classifyAllow;
    FWPM_NET_EVENT_CAPABILITY_DROP0   *capabilityDrop;
    FWPM_NET_EVENT_CAPABILITY_ALLOW0  *capabilityAllow;
    FWPM_NET_EVENT_CLASSIFY_DROP_MAC0 *classifyDropMac;
  };
} FWPM_NET_EVENT3;
```

### メンバー

`header`

すべてのイベントに共通の情報。

`type`

イベントの種類。

`ikeMmFailure`

IKE メイン モードエラーに関する情報。

**型**がFWPM\_NET\_EVENT\_TYPE\_IKEEXT\_MM\_FAILUREされている場合**に**使用できます。

`ikeQmFailure`

IKE クイック モードエラーに関する情報。

**型**が**FWPM\_NET\_EVENT\_TYPE\_IKEEXT\_QM\_FAILURE**されている場合に使用できます。

`ikeEmFailure`

IKE ユーザー モードエラーに関する情報。

**型**が**FWPM\_NET\_EVENT\_TYPE\_IKEEXT\_EM\_FAILURE**されている場合に使用できます。

`classifyDrop`

ドロップ イベントに関する情報。

**型**が**FWPM\_NET\_EVENT\_TYPE\_CLASSIFY\_DROP**されている場合に使用できます。

`ipsecDrop`

IPsec カーネル ドロップ イベントに関する情報。

**型**がFWPM\_NET\_EVENT\_TYPE\_IPSEC\_KERNEL\_DROPされている場合**に**使用できます。

`idpDrop`

IPsec DoS Protection イベントに関する情報。

**type** が**FWPM\_NET\_EVENT\_IPSEC\_DOSP\_DROP**されている場合に使用できます。

`classifyAllow`

許可イベントに関する情報。

`capabilityDrop`

機能関連のドロップ イベントに関する情報。

`capabilityAllow`

機能関連の許可イベントに関する情報。

`classifyDropMac`

MAC レイヤー ドロップ イベントに関する情報。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 10、バージョン 1607 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2016 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event4"} -->
## FWPM_NET_EVENT4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event4
- Summary: すべてのイベントの種類に関する情報が含まれます。 FWPM_NET_EVENT3とFWPM_NET_EVENT2を利用できます。 Windows 7 の場合は、FWPM_NET_EVENT1を使用できます。 Windows Vista の場合は、FWPM_NET_EVENT0を使用できます。

**FWPM\_NET\_EVENT4**構造体には、すべてのイベントの種類に関する情報が含まれています。 [FWPM_NET_EVENT3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event3) と [FWPM_NET_EVENT2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event2) を利用できます。 Windows 7 の場合は、 [FWPM_NET_EVENT1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event1) を使用できます。 Windows Vista の場合は、 [FWPM_NET_EVENT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event0) を使用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT4_ {
  FWPM_NET_EVENT_HEADER3 header;
  FWPM_NET_EVENT_TYPE    type;
  union {
    FWPM_NET_EVENT_IKEEXT_MM_FAILURE2 *ikeMmFailure;
    FWPM_NET_EVENT_IKEEXT_QM_FAILURE1 *ikeQmFailure;
    FWPM_NET_EVENT_IKEEXT_EM_FAILURE1 *ikeEmFailure;
    FWPM_NET_EVENT_CLASSIFY_DROP2     *classifyDrop;
    FWPM_NET_EVENT_IPSEC_KERNEL_DROP0 *ipsecDrop;
    FWPM_NET_EVENT_IPSEC_DOSP_DROP0   *idpDrop;
    FWPM_NET_EVENT_CLASSIFY_ALLOW0    *classifyAllow;
    FWPM_NET_EVENT_CAPABILITY_DROP0   *capabilityDrop;
    FWPM_NET_EVENT_CAPABILITY_ALLOW0  *capabilityAllow;
    FWPM_NET_EVENT_CLASSIFY_DROP_MAC0 *classifyDropMac;
  };
} FWPM_NET_EVENT4;
```

### メンバー

`header`

すべてのイベントに共通の情報。

`type`

イベントの種類。

`ikeMmFailure`

IKE メイン モードエラーに関する情報。

**型**がFWPM\_NET\_EVENT\_TYPE\_IKEEXT\_MM\_FAILUREされている場合**に**使用できます。

`ikeQmFailure`

IKE クイック モードエラーに関する情報。

**型**が**FWPM\_NET\_EVENT\_TYPE\_IKEEXT\_QM\_FAILURE**されている場合に使用できます。

`ikeEmFailure`

IKE ユーザー モードエラーに関する情報。

**型**が**FWPM\_NET\_EVENT\_TYPE\_IKEEXT\_EM\_FAILURE**されている場合に使用できます。

`classifyDrop`

ドロップ イベントに関する情報。

**型**が**FWPM\_NET\_EVENT\_TYPE\_CLASSIFY\_DROP**されている場合に使用できます。

`ipsecDrop`

IPsec カーネル ドロップ イベントに関する情報。

**型**がFWPM\_NET\_EVENT\_TYPE\_IPSEC\_KERNEL\_DROPされている場合**に**使用できます。

`idpDrop`

IPsec DoS Protection イベントに関する情報。

**type** が**FWPM\_NET\_EVENT\_IPSEC\_DOSP\_DROP**されている場合に使用できます。

`classifyAllow`

許可イベントに関する情報。

`capabilityDrop`

機能関連のドロップ イベントに関する情報。

`capabilityAllow`

機能関連の許可イベントに関する情報。

`classifyDropMac`

MAC レイヤー ドロップ イベントに関する情報。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event5"} -->
## FWPM_NET_EVENT5 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event5
- Summary: すべてのイベントの種類に関する情報が含まれます。 FWPM_NET_EVENT4、FWPM_NET_EVENT3、FWPM_NET_EVENT2を使用できます。 Windows 7 の場合は、FWPM_NET_EVENT1を使用できます。 Windows Vista の場合は、FWPM_NET_EVENT0を使用できます。

**FWPM\_NET\_EVENT5**構造体には、すべてのイベントの種類に関する情報が含まれています。 [FWPM_NET_EVENT4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event4)、 [FWPM_NET_EVENT3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event3)、 [およびFWPM_NET_EVENT2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event2) を使用できます。 Windows 7 の場合は、 [FWPM_NET_EVENT1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event1) を使用できます。 Windows Vista の場合は、 [FWPM_NET_EVENT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event0) を使用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT5_ {
  FWPM_NET_EVENT_HEADER3 header;
  FWPM_NET_EVENT_TYPE    type;
  union {
    FWPM_NET_EVENT_IKEEXT_MM_FAILURE2  *ikeMmFailure;
    FWPM_NET_EVENT_IKEEXT_QM_FAILURE1  *ikeQmFailure;
    FWPM_NET_EVENT_IKEEXT_EM_FAILURE1  *ikeEmFailure;
    FWPM_NET_EVENT_CLASSIFY_DROP2      *classifyDrop;
    FWPM_NET_EVENT_IPSEC_KERNEL_DROP0  *ipsecDrop;
    FWPM_NET_EVENT_IPSEC_DOSP_DROP0    *idpDrop;
    FWPM_NET_EVENT_CLASSIFY_ALLOW0     *classifyAllow;
    FWPM_NET_EVENT_CAPABILITY_DROP0    *capabilityDrop;
    FWPM_NET_EVENT_CAPABILITY_ALLOW0   *capabilityAllow;
    FWPM_NET_EVENT_CLASSIFY_DROP_MAC0  *classifyDropMac;
    FWPM_NET_EVENT_LPM_PACKET_ARRIVAL0 *lpmPacketArrival;
  };
} FWPM_NET_EVENT5;
```

### メンバー

`header`

すべてのイベントに共通の情報。

`type`

イベントの種類。

`ikeMmFailure`

IKE メイン モードエラーに関する情報。

**型**がFWPM\_NET\_EVENT\_TYPE\_IKEEXT\_MM\_FAILUREされている場合**に**使用できます。

`ikeQmFailure`

IKE クイック モードエラーに関する情報。

**型**が**FWPM\_NET\_EVENT\_TYPE\_IKEEXT\_QM\_FAILURE**されている場合に使用できます。

`ikeEmFailure`

IKE ユーザー モードエラーに関する情報。

**型**が**FWPM\_NET\_EVENT\_TYPE\_IKEEXT\_EM\_FAILURE**されている場合に使用できます。

`classifyDrop`

ドロップ イベントに関する情報。

**型**が**FWPM\_NET\_EVENT\_TYPE\_CLASSIFY\_DROP**されている場合に使用できます。

`ipsecDrop`

IPsec カーネル ドロップ イベントに関する情報。

**型**がFWPM\_NET\_EVENT\_TYPE\_IPSEC\_KERNEL\_DROPされている場合**に**使用できます。

`idpDrop`

IPsec DoS Protection イベントに関する情報。

**type** が**FWPM\_NET\_EVENT\_IPSEC\_DOSP\_DROP**されている場合に使用できます。

`classifyAllow`

許可イベントに関する情報。

`capabilityDrop`

機能関連のドロップ イベントに関する情報。

`capabilityAllow`

機能関連の許可イベントに関する情報。

`classifyDropMac`

MAC レイヤー ドロップ イベントに関する情報。

`lpmPacketArrival`

TBD

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_capability_allow0"} -->
## FWPM_NET_EVENT_CAPABILITY_ALLOW0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_capability_allow0
- Summary: アプリ コンテナーのネットワーク機能に関連して許可されるネットワーク トラフィックに関する情報が含まれます。

**FWPM\_NET\_EVENT\_CAPABILITY\_ALLOW0**構造体には、アプリ コンテナーのネットワーク機能に関連して許可されるネットワーク トラフィックに関する情報が含まれています。 指定されたアプリ コンテナーネットワーク機能はネットワーク リソースへのアクセスを許可し、指定されたフィルター識別子はアクセスを許可するように強制します。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_CAPABILITY_ALLOW0_ {
  FWPM_APPC_NETWORK_CAPABILITY_TYPE networkCapabilityId;
  UINT64                            filterId;
  BOOL                              isLoopback;
} FWPM_NET_EVENT_CAPABILITY_ALLOW0;
```

### メンバー

`networkCapabilityId`

種類: **[FWPM_APPC_NETWORK_CAPABILITY_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_appc_network_capability_type)**

このトラフィックを許可する特定のアプリ コンテナー ネットワーク機能。

`filterId`

種類: **UINT64**

**networkCapabilityId** の機能によって意図された許可されたアクセスを適用する WFP フィルターを識別する LUID。

`isLoopback`

種類: **BOOL**

True の 場合は、パケットがループバック アダプターから発信 (またはに向かっていた) です。それ以外の場合は false。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_capability_drop0"} -->
## FWPM_NET_EVENT_CAPABILITY_DROP0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_capability_drop0
- Summary: アプリ コンテナーのネットワーク機能に関連してドロップされたネットワーク トラフィックに関する情報が含まれます。

**FWPM\_NET\_EVENT\_CAPABILITY\_DROP0**構造には、アプリ コンテナーのネットワーク機能に関連してドロップされたネットワーク トラフィックに関する情報が含まれています。 指定したアプリ コンテナー ネットワーク機能が原因でトラフィックが削除され、指定したフィルター識別子によって適用されます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_CAPABILITY_DROP0_ {
  FWPM_APPC_NETWORK_CAPABILITY_TYPE networkCapabilityId;
  UINT64                            filterId;
  BOOL                              isLoopback;
} FWPM_NET_EVENT_CAPABILITY_DROP0;
```

### メンバー

`networkCapabilityId`

種類: **[FWPM_APPC_NETWORK_CAPABILITY_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_appc_network_capability_type)**

不足していた特定のアプリ コンテナー ネットワーク機能により、このトラフィックが拒否されます。

`filterId`

型: **UINT64**

トラフィックのドロップが発生した WFP フィルターを識別する LUID。

`isLoopback`

種類: **BOOL**

True を指定すると、パケットはループバック アダプターから送信された (またはに向かっていた) 場合です。それ以外の場合は false。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_allow0"} -->
## FWPM_NET_EVENT_CLASSIFY_ALLOW0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_allow0
- Summary: WFP 分類エンジンによって適用される許可されたトラフィックを説明する情報が含まれます。

**FWPM\_NET\_EVENT\_CLASSIFY\_ALLOW0**構造体には、WFP 分類エンジンによって適用される許可されたトラフィックについて説明する情報が含まれています。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_CLASSIFY_ALLOW0 {
  UINT64 filterId;
  UINT16 layerId;
  UINT32 reauthReason;
  UINT32 originalProfile;
  UINT32 currentProfile;
  UINT32 msFwpDirection;
  BOOL   isLoopback;
} FWPM_NET_EVENT_CLASSIFY_ALLOW0;
```

### メンバー

`filterId`

種類: **UINT64**

このトラフィックを許可する WFP フィルターを識別する LUID。

`layerId`

種類: **UINT16**

**filterId** で指定されたフィルターが格納されている WFP フィルター レイヤーの識別子。 詳細については、「 [レイヤー識別子のフィルター処理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/management-filtering-layer-identifiers-)」を参照してください。

`reauthReason`

型: **UINT32**

以前に承認された接続を再認証する理由。

`originalProfile`

型: **UINT32**

パケットの受信先 (またはパケットの送信元) のプロファイルの識別子。

`currentProfile`

型: **UINT32**

障害が発生したときにパケットが発生したプロファイルの識別子。

`msFwpDirection`

型: **UINT32**

パケット送信の方向を示します。 使用可能な値は **、FWP\_DIRECTION\_INBOUND** または **FWP\_DIRECTION\_OUTBOUND**です。

`isLoopback`

種類: **BOOL**

true の場合、 は、パケットがループバック アダプターから送信された (または先頭に向かっていた) ことを示します。それ以外の場合は false。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop0"} -->
## FWPM_NET_EVENT_CLASSIFY_DROP0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop0
- Summary: レイヤーのドロップ エラーを説明する情報が含まれています。 (FWPM_NET_EVENT_CLASSIFY_DROP0)

**FWPM\_NET\_EVENT\_CLASSIFY\_DROP0**構造体には、レイヤーのドロップ エラーを説明する情報が含まれています。 [FWPM_NET_EVENT_CLASSIFY_DROP1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop1) を使用できます。 Windows 8の場合は、[FWPM_NET_EVENT_CLASSIFY_DROP2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop2)を使用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_CLASSIFY_DROP0_ {
  UINT64 filterId;
  UINT16 layerId;
} FWPM_NET_EVENT_CLASSIFY_DROP0;
```

### メンバー

`filterId`

エラーが発生したフィルターを識別する LUID。

`layerId`

エラーが発生したフィルターレイヤーの識別子を示します。 詳細については、「 [レイヤー識別子のフィルター処理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/management-filtering-layer-identifiers-)」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop1"} -->
## FWPM_NET_EVENT_CLASSIFY_DROP1 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop1
- Summary: レイヤーのドロップ エラーを説明する情報が含まれています。 (FWPM_NET_EVENT_CLASSIFY_DROP1)

**FWPM\_NET\_EVENT\_CLASSIFY\_DROP1**構造体には、レイヤーのドロップ エラーを説明する情報が含まれています。 [FWPM_NET_EVENT_CLASSIFY_DROP0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop0) を使用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_CLASSIFY_DROP1_ {
  UINT64 filterId;
  UINT16 layerId;
  UINT32 reauthReason;
  UINT32 originalProfile;
  UINT32 currentProfile;
  UINT32 msFwpDirection;
  BOOL   isLoopback;
} FWPM_NET_EVENT_CLASSIFY_DROP1;
```

### メンバー

`filterId`

エラーが発生したフィルターを識別する LUID。

`layerId`

エラーが発生したフィルターレイヤーの識別子を示します。 詳細については、「 [レイヤー識別子のフィルター処理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/management-filtering-layer-identifiers-)」を参照してください。

`reauthReason`

以前に承認された接続を再認証する理由を示します。

`originalProfile`

パケットの受信先 (またはパケットの送信元) のプロファイルの識別子を示します。

`currentProfile`

エラーが発生したときにパケットが発生したプロファイルの識別子を示します。

`msFwpDirection`

パケット送信の方向を示します。

指定できる値

| 値 | 意味 |
| --- | --- |
| FWP\_DIRECTION\_IN 0x00003900L | パケットは受信です。 |
| FWP\_DIRECTION\_OUT 0x00003901L | パケットは送信されます。 |
| FWP\_DIRECTION\_FORWARD 0x00003902L | パケットは、宛先に向けて通過する必要があるインターフェイスを走査しています。 |

`isLoopback`

パケットがループバック アダプターから送信された (または先頭に向かっていた) かどうかを示します。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop2"} -->
## FWPM_NET_EVENT_CLASSIFY_DROP2 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop2
- Summary: レイヤーのドロップ エラーを説明する情報が含まれています。 (FWPM_NET_EVENT_CLASSIFY_DROP2)

**FWPM\_NET\_EVENT\_CLASSIFY\_DROP2**構造体には、レイヤーのドロップ エラーを説明する情報が含まれています。 [FWPM_NET_EVENT_CLASSIFY_DROP1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop1) を使用できます。 Windows Vista の場合は、 [FWPM_NET_EVENT_CLASSIFY_DROP0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop0) を使用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_CLASSIFY_DROP2_ {
  UINT64        filterId;
  UINT16        layerId;
  UINT32        reauthReason;
  UINT32        originalProfile;
  UINT32        currentProfile;
  UINT32        msFwpDirection;
  BOOL          isLoopback;
  FWP_BYTE_BLOB vSwitchId;
  UINT32        vSwitchSourcePort;
  UINT32        vSwitchDestinationPort;
} FWPM_NET_EVENT_CLASSIFY_DROP2;
```

### メンバー

`filterId`

エラーが発生したフィルターを識別する LUID。

`layerId`

エラーが発生したフィルターレイヤーの識別子を示します。 詳細については、「 [レイヤー識別子のフィルター処理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/management-filtering-layer-identifiers-)」を参照してください。

`reauthReason`

以前に承認された接続を再認証する理由を示します。

`originalProfile`

パケットの受信先 (またはパケットの送信元) のプロファイルの識別子を示します。

`currentProfile`

エラーが発生したときにパケットが発生したプロファイルの識別子を示します。

`msFwpDirection`

パケット送信の方向を示します。

指定できる値

| 値 | 意味 |
| --- | --- |
| FWP\_DIRECTION\_IN 0x00003900L | パケットは受信です。 |
| FWP\_DIRECTION\_OUT 0x00003901L | パケットは送信されます。 |
| FWP\_DIRECTION\_FORWARD 0x00003902L | パケットは、宛先に向けて通過する必要があるインターフェイスを走査しています。 |

`isLoopback`

パケットがループバック アダプターから送信された (または先頭に向かっていた) かどうかを示します。

`vSwitchId`

vSwitch の GUID 識別子。

`vSwitchSourcePort`

vSwitch 内のパケットの一時的なソース ポート。

`vSwitchDestinationPort`

vSwitch 内のパケットの一時的な宛先ポート。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop_mac0"} -->
## FWPM_NET_EVENT_CLASSIFY_DROP_MAC0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop_mac0
- Summary: MAC レイヤーのドロップ エラーについて説明する情報が含まれています。

**FWPM\_NET\_EVENT\_CLASSIFY\_DROP\_MAC0**構造体には、MAC レイヤーのドロップ エラーを説明する情報が含まれています。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_CLASSIFY_DROP_MAC0_ {
  FWP_BYTE_ARRAY6 localMacAddr;
  FWP_BYTE_ARRAY6 remoteMacAddr;
  UINT32          mediaType;
  UINT32          ifType;
  UINT16          etherType;
  UINT32          ndisPortNumber;
  UINT32          reserved;
  UINT16          vlanTag;
  UINT64          ifLuid;
  UINT64          filterId;
  UINT16          layerId;
  UINT32          reauthReason;
  UINT32          originalProfile;
  UINT32          currentProfile;
  UINT32          msFwpDirection;
  BOOL            isLoopback;
  FWP_BYTE_BLOB   vSwitchId;
  UINT32          vSwitchSourcePort;
  UINT32          vSwitchDestinationPort;
} FWPM_NET_EVENT_CLASSIFY_DROP_MAC0;
```

### メンバー

`localMacAddr`

ローカル MAC アドレス。

`remoteMacAddr`

リモート MAC アドレス。

`mediaType`

NDIS ポートのメディアの種類。

`ifType`

インターネット割り当て名機関 (IANA) で定義されているインターフェイス型。 インターフェイスの種類に使用できる値は、Ipifcons.h インクルード ファイルに記載されています。

`etherType`

フレーム データにカプセル化されているプロトコルを示します。 このフィールドに使用される値は、イーサネット V2 仕様の番号付けスペースから取得されます。

`ndisPortNumber`

NDIS ポートに割り当てられた番号。

`reserved`

内部使用のために予約されています。

`vlanTag`

VLAN (802.1p/q) VID、CFI、および Priority フィールドは、16 ビット値にマーシャリングされます。 (netiodef.h のVLAN\_TAGを参照してください。

`ifLuid`

このパケットが関連付けられているネットワーク インターフェイスに対応するインターフェイス LUID。

`filterId`

エラーが発生したフィルターを識別する LUID。

`layerId`

エラーが発生したフィルターレイヤーの識別子。 詳細については、「[レイヤー識別子のフィルター処理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/management-filtering-layer-identifiers-)」を参照してください。

`reauthReason`

以前に承認された接続を再認証する理由を示します。

`originalProfile`

パケットの受信先 (またはパケットの送信元) のプロファイルの識別子を示します。

`currentProfile`

エラーが発生したときにパケットが発生したプロファイルの識別子を示します。

`msFwpDirection`

パケット送信の方向を示します。

指定できる値

| 値 | 意味 |
| --- | --- |
| - **FWP\_DIRECTION\_IN** | パケットは受信です。 <br>0x00003900L |
| - **FWP\_DIRECTION\_OUT** | パケットは送信されます。 <br>0x00003901L |
| - **FWP\_DIRECTION\_FORWARD** | パケットは、宛先に向けて通過する必要があるインターフェイスを走査しています。 <br>0x00003902L |

`isLoopback`

パケットがループバック アダプターから送信された (または先頭に向かっていた) かどうかを示します。

`vSwitchId`

vSwitch の GUID 識別子。

`vSwitchSourcePort`

vSwitch 内のパケットの一時的なソース ポート。

`vSwitchDestinationPort`

vSwitch 内のパケットの一時的な宛先ポート。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_enum_template0"} -->
## FWPM_NET_EVENT_ENUM_TEMPLATE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_enum_template0
- Summary: ネット イベントの列挙に使用されます。

**FWPM\_NET\_EVENT\_ENUM\_TEMPLATE0**構造体は、ネット イベントの列挙に使用されます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_ENUM_TEMPLATE0_ {
  FILETIME               startTime;
  FILETIME               endTime;
  UINT32                 numFilterConditions;
  FWPM_FILTER_CONDITION0 *filterCondition;
} FWPM_NET_EVENT_ENUM_TEMPLATE0;
```

### メンバー

`startTime`

ネット イベントに対してチェックする期間の開始時刻を指定する [FILETIME](https://learn.microsoft.com/ja-jp/windows/desktop/api/minwinbase/ns-minwinbase-filetime) 構造体。

`endTime`

ネット イベントに対してチェックする期間の終了時刻を指定する [FILETIME](https://learn.microsoft.com/ja-jp/windows/desktop/api/minwinbase/ns-minwinbase-filetime) 構造体。 **startTime** 以上である必要があります。

`numFilterConditions`

**filterCondition** メンバー内のフィルター条件の数を示します。 このフィールドが 0 の場合は、すべてのイベントが返されます。

`filterCondition`

個別のフィルター条件を含む [FWPM_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_condition0) 構造体の配列 (重複したフィルター条件によってエラーが生成されます)。 アクションを実行するには、すべての条件が true である必要があります。 つまり、条件は一緒に AND に結合されます。 条件が指定されていない場合、アクションは常に実行されます。

サポートされているフィルター条件。

| 値 | 意味 |
| --- | --- |
| - **FWPM\_CONDITION\_IP\_PROTOCOL** | RFC 1700 で指定されている IP プロトコル番号。 |
| - **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS** | ローカル IP アドレス。 |
| - **FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS** | リモート IP アドレス。 |
| - **FWPM\_CONDITION\_IP\_LOCAL\_PORT** | ローカル トランスポート プロトコルのポート番号。 ICMP の場合、メッセージの種類。 |
| - **FWPM\_CONDITION\_IP\_REMOTE\_PORT** | リモート トランスポート プロトコルのポート番号。 ICMP の場合は、メッセージ コード。 |
| - **FWPM\_CONDITION\_SCOPE\_ID** | インターフェイス IPv6 スコープ識別子。 内部使用のために予約されています。 |
| - **FWPM\_CONDITION\_ALE\_APP\_ID** | アプリケーションの完全なパス。 |
| - **FWPM\_CONDITION\_ALE\_USER\_ID** | ローカル ユーザーの識別。 |
| - **FWPM\_CONDITION\_NET\_EVENT\_TYPE** | [FWPM_NET_EVENT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_net_event_type) 列挙体で定義されているように、通知を受ける 32 ビットイベントの種類。 |

### 注釈

**FWPM\_NET\_EVENT\_ENUM\_TEMPLATE0** は、FWPM\_NET\_EVENT\_ENUM\_TEMPLATEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header0"} -->
## FWPM_NET_EVENT_HEADER0 (fwpmtypes.h)  - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header0
- Summary: すべてのイベントに共通の情報。

**FWPM\_NET\_EVENT\_HEADER0**構造体には、すべてのイベントに共通の情報が含まれています。 [FWPM_NET_EVENT_HEADER2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header2) を使用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_HEADER0_ {
  FILETIME       timeStamp;
  UINT32         flags;
  FWP_IP_VERSION ipVersion;
  UINT8          ipProtocol;
  union {
    UINT32           localAddrV4;
    FWP_BYTE_ARRAY16 localAddrV6;
  };
  union {
    UINT32           remoteAddrV4;
    FWP_BYTE_ARRAY16 remoteAddrV6;
  };
  UINT16         localPort;
  UINT16         remotePort;
  UINT32         scopeId;
  FWP_BYTE_BLOB  appId;
  SID            *userId;
} FWPM_NET_EVENT_HEADER0;
```

### メンバー

`timeStamp`

イベントが発生した時刻を指定する [FILETIME](https://learn.microsoft.com/ja-jp/windows/win32/api/minwinbase/ns-minwinbase-filetime) 構造体

`flags`

次のメンバーのうち、どのメンバーが設定されているかを示すフラグ。 未使用のフィールドは 0 で初期化する必要があります。

| Net イベント フラグ | 意味 |
| --- | --- |
| FWPM\_NET\_EVENT\_FLAG\_IP\_PROTOCOL\_SET | **ipProtocol** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_LOCAL\_ADDR\_SET | **localAddrV4** メンバーまたは **localAddrV6** メンバーが設定されています。 このフラグが存在する場合は、 **FWPM\_NET\_EVENT\_FLAG\_IP\_VERSION\_SET** も存在する必要があります。 |
| FWPM\_NET\_EVENT\_FLAG\_REMOTE\_ADDR\_SET | **remoteAddrV6** フィールドの **remoteAddrV4** メンバーが設定されています。 このフラグが存在する場合は、 **FWPM\_NET\_EVENT\_FLAG\_IP\_VERSION\_SET** も存在する必要があります。 |
| FWPM\_NET\_EVENT\_FLAG\_LOCAL\_PORT\_SET | **localPort** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_REMOTE\_PORT\_SET | **remotePort** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_APP\_ID\_SET | **appId** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_USER\_ID\_SET | **userId** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_SCOPE\_ID\_SET | **scopeId** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_IP\_VERSION\_SET | **ipVersion** メンバーが設定されています。 |

`ipVersion`

使用されている IP バージョンを指定する [FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_ip_version) 値。

`ipProtocol`

IPPROTO 値として指定された IP プロトコル。 使用可能なプロトコル値の詳細については、 [ソケット](https://learn.microsoft.com/ja-jp/windows/desktop/api/winsock2/nf-winsock2-socket) リファレンスのトピックを参照してください。

`localAddrV4`

IPv4 ローカル アドレスを指定します。

**ipVersion** がFWP\_IP\_VERSION\_V4されている場合**に**使用できます。

`localAddrV6`

IPv6 ローカル アドレスを含む [FWP_BYTE_ARRAY16](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array16) 。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されている場合に使用できます。

`remoteAddrV4`

IPv4 リモート アドレスを指定します。

**ipVersion** がFWP\_IP\_VERSION\_V4されている場合**に**使用できます。

`remoteAddrV6`

IPv6 リモート アドレスを含む [FWP_BYTE_ARRAY16](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array16) 。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されている場合に使用できます。

`localPort`

ローカル ポートを指定します。

`remotePort`

リモート ポートを指定します。

`scopeId`

IPv6 スコープ ID。

`appId`

イベントに関連付けられているローカル アプリケーションのアプリケーション ID を含む [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob) 。

`userId`

トラフィックに対応するユーザー ID を含みます。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header1"} -->
## FWPM_NET_EVENT_HEADER1 (fwpmtypes.h)  - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header1
- Summary: すべてのイベントに共通の情報。 予約済み。

**FWPM\_NET\_EVENT\_HEADER1**構造体には、すべてのイベントに共通の情報が含まれています。 予約済み。

[FWPM_NET_EVENT_HEADER2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header2) を使用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_HEADER1_ {
  FILETIME       timeStamp;
  UINT32         flags;
  FWP_IP_VERSION ipVersion;
  UINT8          ipProtocol;
  union {
    UINT32           localAddrV4;
    FWP_BYTE_ARRAY16 localAddrV6;
  };
  union {
    UINT32           remoteAddrV4;
    FWP_BYTE_ARRAY16 remoteAddrV6;
  };
  UINT16         localPort;
  UINT16         remotePort;
  UINT32         scopeId;
  FWP_BYTE_BLOB  appId;
  SID            *userId;
  union {
    struct {
      FWP_AF reserved1;
      union {
        struct {
          FWP_BYTE_ARRAY6 reserved2;
          FWP_BYTE_ARRAY6 reserved3;
          UINT32          reserved4;
          UINT32          reserved5;
          UINT16          reserved6;
          UINT32          reserved7;
          UINT32          reserved8;
          UINT16          reserved9;
          UINT64          reserved10;
        };
      };
    };
  };
} FWPM_NET_EVENT_HEADER1;
```

### メンバー

`timeStamp`

イベントが発生した時刻を指定する [FILETIME](https://learn.microsoft.com/ja-jp/windows/win32/api/minwinbase/ns-minwinbase-filetime) 構造体。

`flags`

次のメンバーのうち、どのメンバーが設定されているかを示すフラグ。 未使用のフィールドは 0 で初期化する必要があります。

| Net イベント フラグ | 意味 |
| --- | --- |
| FWPM\_NET\_EVENT\_FLAG\_IP\_PROTOCOL\_SET | **ipProtocol** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_LOCAL\_ADDR\_SET | **localAddrV4** メンバーまたは **localAddrV6** メンバーが設定されています。 このフラグが存在する場合は、 **FWPM\_NET\_EVENT\_FLAG\_IP\_VERSION\_SET** も存在する必要があります。 |
| FWPM\_NET\_EVENT\_FLAG\_REMOTE\_ADDR\_SET | **remoteAddrV6** フィールドの **remoteAddrV4** メンバーが設定されています。 このフラグが存在する場合は、 **FWPM\_NET\_EVENT\_FLAG\_IP\_VERSION\_SET** も存在する必要があります。 |
| FWPM\_NET\_EVENT\_FLAG\_LOCAL\_PORT\_SET | **localPort** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_REMOTE\_PORT\_SET | **remotePort** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_APP\_ID\_SET | **appId** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_USER\_ID\_SET | **userId** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_SCOPE\_ID\_SET | **scopeId** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_IP\_VERSION\_SET | **ipVersion** メンバーが設定されています。 |

`ipVersion`

使用されている IP バージョンを指定する [FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_ip_version) 値。

`ipProtocol`

IPPROTO 値として指定された IP プロトコル。 使用可能なプロトコル値の詳細については、 [ソケット](https://learn.microsoft.com/ja-jp/windows/win32/api/winsock2/nf-winsock2-socket) リファレンスのトピックを参照してください。

`localAddrV4`

IPv4 ローカル アドレスを指定します。

**ipVersion** がFWP\_IP\_VERSION\_V4されている場合**に**使用できます。

`localAddrV6`

IPv6 ローカル アドレスを指定する [FWP_BYTE_ARRAY16](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array16) 構造体。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されている場合に使用できます。

`remoteAddrV4`

IPv4 リモート アドレスを指定します。

**ipVersion** がFWP\_IP\_VERSION\_V4されている場合**に**使用できます。

`remoteAddrV6`

IPv6 リモート アドレスを指定する [FWP_BYTE_ARRAY16](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array16) 構造体。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されている場合に使用できます。

`localPort`

ローカル ポートを指定します。

`remotePort`

リモート ポートを指定します。

`scopeId`

IPv6 スコープ ID。

`appId`

イベント [に](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob) 関連付けられているローカル アプリケーションのアプリケーション ID を指定するFWP\_BYTE\_BLOB。

`userId`

トラフィックに対応するユーザー ID を含みます。

`reserved1`

インターネット以外のプロトコルのスーパーセットを指定します。

**ipVersion** が**FWP\_IP\_VERSION\_NONE**されている場合に使用できます。

`reserved2`

[FWP_BYTE_ARRAY6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array6)構造体。

`reserved3`

[FWP_BYTE_ARRAY6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array6)構造体。

`reserved4`

[DL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-dl_address_type)列挙。

`reserved5`

[FWP_ETHER_ENCAP_METHOD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_ether_encap_method)列挙。

`reserved6`

フレーム データにカプセル化されるプロトコルを示します。

`reserved7`

SNAP (IEEE 802.2) DSAP、SSAP、および Control フィールドは、32 ビット値にマーシャリングされます。

`reserved8`

SNAP (IEEE 802.2) 組織固有識別子 (OUI) は、32 ビット値にマーシャリングされます。

`reserved9`

VLAN (802.1p/q) VID、CFI、および Priority ビットは、16 ビット値にマーシャリングされます。

`reserved10`

このパケットが関連付けられているネットワーク インターフェイスに対応するインターフェイス LUID。

### 注釈

名前のない構造体は、イーサネット トラフィックに関連する詳細を指定します。 **addressFamily** が**FWP\_AF\_ETHER**されている場合に使用できます。

この構造体は、システムで使用するために予約されています。 [FWPM_NET_EVENT_HEADER2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header2) は、FWPM\_NET\_EVENT\_HEADER1の代わりに使用 **する**必要があります。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header2"} -->
## FWPM_NET_EVENT_HEADER2 (fwpmtypes.h)  - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header2
- Summary: すべてのイベントに共通する情報が含まれます。 (FWPM_NET_EVENT_HEADER2)

**FWPM\_NET\_EVENT\_HEADER2**構造体には、すべてのイベントに共通する情報が含まれています。 [FWPM_NET_EVENT_HEADER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header0) を利用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_HEADER2_ {
  FILETIME       timeStamp;
  UINT32         flags;
  FWP_IP_VERSION ipVersion;
  UINT8          ipProtocol;
  union {
    UINT32           localAddrV4;
    FWP_BYTE_ARRAY16 localAddrV6;
  };
  union {
    UINT32           remoteAddrV4;
    FWP_BYTE_ARRAY16 remoteAddrV6;
  };
  UINT16         localPort;
  UINT16         remotePort;
  UINT32         scopeId;
  FWP_BYTE_BLOB  appId;
  SID            *userId;
  FWP_AF         addressFamily;
  SID            *packageSid;
} FWPM_NET_EVENT_HEADER2;
```

### メンバー

`timeStamp`

種類: **[FILETIME](https://learn.microsoft.com/ja-jp/windows/win32/api/minwinbase/ns-minwinbase-filetime)**

イベントが発生した時刻。

`flags`

型: **UINT32**

次のメンバーのうち、どのメンバーが設定されているかを示すフラグ。 使用されていないフィールドは、0 で初期化する必要があります。

| Net イベント フラグ | 意味 |
| --- | --- |
| FWPM\_NET\_EVENT\_FLAG\_IP\_PROTOCOL\_SET | **ipProtocol** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_LOCAL\_ADDR\_SET | **localAddrV4** メンバーまたは **localAddrV6** メンバーが設定されています。 このフラグが存在する場合は、 **FWPM\_NET\_EVENT\_FLAG\_IP\_VERSION\_SET** も存在する必要があります。 |
| FWPM\_NET\_EVENT\_FLAG\_REMOTE\_ADDR\_SET | **remoteAddrV6** フィールドの **remoteAddrV4** メンバーが設定されています。 このフラグが存在する場合は、 **FWPM\_NET\_EVENT\_FLAG\_IP\_VERSION\_SET** も存在する必要があります。 |
| FWPM\_NET\_EVENT\_FLAG\_LOCAL\_PORT\_SET | **localPort** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_REMOTE\_PORT\_SET | **remotePort** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_APP\_ID\_SET | **appId** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_USER\_ID\_SET | **userId** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_SCOPE\_ID\_SET | **scopeId** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_IP\_VERSION\_SET | **ipVersion** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_REAUTH\_REASON\_SET | 既存の接続が再認証されたことを示します。 |
| FWPM\_NET\_EVENT\_FLAG\_PACKAGE\_ID\_SET | **packageSid** メンバーが設定されています。 |

`ipVersion`

種類: **[FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_ip_version)**

使用されている IP バージョン。

`ipProtocol`

種類: **UINT8**

IPPROTO 値として指定された IP プロトコル。 使用可能なプロトコル値の詳細については、 [ソケット](https://learn.microsoft.com/ja-jp/windows/win32/api/winsock2/nf-winsock2-socket) リファレンストピックを参照してください。

`localAddrV4`

型: **UINT32**

IPv4 ローカル アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V4**されている場合に使用できます。

`localAddrV6`

種類: **[FWP_BYTE_ARRAY16](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array16)**

IPv6 ローカル アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されている場合に使用できます。

`remoteAddrV4`

型: **UINT32**

IPv4 リモート アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V4**されている場合に使用できます。

`remoteAddrV6`

種類: **[FWP_BYTE_ARRAY16](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array16)**

IPv6 リモート アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されている場合に使用できます。

`localPort`

種類: **UINT16**

ローカル ポート。

`remotePort`

種類: **UINT16**

リモート ポート。

`scopeId`

型: **UINT32**

IPv6 スコープ ID。

`appId`

種類: **[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob)**

イベントに関連付けられているローカル アプリケーションのアプリケーション ID。

`userId`

種類: **SID**\*

トラフィックに対応するユーザー ID。

`addressFamily`

種類: **[FWP_AF](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_af)**

インターネット以外のプロトコルのスーパーセット。

**ipVersion** が**FWP\_IP\_VERSION\_NONE**されている場合に使用できます。

`packageSid`

種類: **SID**\*

ネットワーク トラフィックを送受信するパッケージ識別子 (アプリ コンテナー SID とも呼ばれます) を表すセキュリティ識別子 (SID)。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header3"} -->
## FWPM_NET_EVENT_HEADER3 (fwpmtypes.h)  - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header3
- Summary: すべてのイベントに共通の情報が含まれます。 (FWPM_NET_EVENT_HEADER3)

**FWPM\_NET\_EVENT\_HEADER3**構造体には、すべてのイベントに共通の情報が含まれています。 [FWPM_NET_EVENT_HEADER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header0) を使用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_HEADER3_ {
  FILETIME       timeStamp;
  UINT32         flags;
  FWP_IP_VERSION ipVersion;
  UINT8          ipProtocol;
  union {
    UINT32           localAddrV4;
    FWP_BYTE_ARRAY16 localAddrV6;
  };
  union {
    UINT32           remoteAddrV4;
    FWP_BYTE_ARRAY16 remoteAddrV6;
  };
  UINT16         localPort;
  UINT16         remotePort;
  UINT32         scopeId;
  FWP_BYTE_BLOB  appId;
  SID            *userId;
  FWP_AF         addressFamily;
  SID            *packageSid;
  wchar_t        *enterpriseId;
  UINT64         policyFlags;
  FWP_BYTE_BLOB  effectiveName;
} FWPM_NET_EVENT_HEADER3;
```

### メンバー

`timeStamp`

イベントが発生した時刻。

`flags`

次のメンバーのうち、どのメンバーが設定されているかを示すフラグ。 未使用のフィールドは 0 で初期化する必要があります。

| Net イベント フラグ | 意味 |
| --- | --- |
| FWPM\_NET\_EVENT\_FLAG\_IP\_PROTOCOL\_SET | **ipProtocol** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_LOCAL\_ADDR\_SET | **localAddrV4** メンバーまたは **localAddrV6** メンバーが設定されています。 このフラグが存在する場合は、 **FWPM\_NET\_EVENT\_FLAG\_IP\_VERSION\_SET** も存在する必要があります。 |
| FWPM\_NET\_EVENT\_FLAG\_REMOTE\_ADDR\_SET | **remoteAddrV6** フィールドの **remoteAddrV4** メンバーが設定されています。 このフラグが存在する場合は、 **FWPM\_NET\_EVENT\_FLAG\_IP\_VERSION\_SET** も存在する必要があります。 |
| FWPM\_NET\_EVENT\_FLAG\_LOCAL\_PORT\_SET | **localPort** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_REMOTE\_PORT\_SET | **remotePort** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_APP\_ID\_SET | **appId** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_USER\_ID\_SET | **userId** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_SCOPE\_ID\_SET | **scopeId** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_IP\_VERSION\_SET | **ipVersion** メンバーが設定されています。 |
| FWPM\_NET\_EVENT\_FLAG\_REAUTH\_REASON\_SET | 既存の接続が再認証されたことを示します。 |
| FWPM\_NET\_EVENT\_FLAG\_PACKAGE\_ID\_SET | **packageSid** メンバーが設定されています。 |

`ipVersion`

使用されている IP バージョン。

`ipProtocol`

IPPROTO 値として指定された IP プロトコル。 使用可能なプロトコル値の詳細については、 [ソケット](https://learn.microsoft.com/ja-jp/windows/win32/api/winsock2/nf-winsock2-socket) リファレンスのトピックを参照してください。

`localAddrV4`

IPv4 ローカル アドレス。

**ipVersion** がFWP\_IP\_VERSION\_V4されている場合**に**使用できます。

`localAddrV6`

IPv6 ローカル アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されている場合に使用できます。

`remoteAddrV4`

IPv4 リモート アドレス。

**ipVersion** がFWP\_IP\_VERSION\_V4されている場合**に**使用できます。

`remoteAddrV6`

IPv6 リモート アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されている場合に使用できます。

`localPort`

ローカル ポート。

`remotePort`

リモート ポート。

`scopeId`

IPv6 スコープ ID。

`appId`

イベントに関連付けられているローカル アプリケーションのアプリケーション ID。

`userId`

トラフィックに対応するユーザー ID。

`addressFamily`

インターネット以外のプロトコルのスーパーセット。

**ipVersion** が**FWP\_IP\_VERSION\_NONE**されている場合に使用できます。

`packageSid`

ネットワーク トラフィックを送受信するパッケージ識別子 (アプリ コンテナー SID とも呼ばれます) を表すセキュリティ識別子 (SID)。

`enterpriseId`

エンタープライズ データ保護 (EDP) で使用するエンタープライズ識別子。

`policyFlags`

EDP のポリシー フラグ。

`effectiveName`

名前ベースのポリシーに使用される EDP リモート サーバー。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 10、バージョン 1607 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2016 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_em_failure0"} -->
## FWPM_NET_EVENT_IKEEXT_EM_FAILURE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_em_failure0
- Summary: FWPM_NET_EVENT_IKEEXT_EM_FAILURE0構造体には、IKE 拡張モード (EM) エラーを説明する情報が含まれています。注 FWPM_NET_EVENT_IKEEXT_EM_FAILURE0は、Windows Vista で使用されるFWPM_NET_EVENT_IKEEXT_EM_FAILUREの特定の実装です。

**FWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE0**構造体には、IKE 拡張モード (EM) エラーを説明する情報が含まれています。 [FWPM_NET_EVENT_IKEEXT_EM_FAILURE1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_em_failure1) を使用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_IKEEXT_EM_FAILURE0_ {
  UINT32                            failureErrorCode;
  IPSEC_FAILURE_POINT               failurePoint;
  UINT32                            flags;
  IKEEXT_EM_SA_STATE                emState;
  IKEEXT_SA_ROLE                    saRole;
  IKEEXT_AUTHENTICATION_METHOD_TYPE emAuthMethod;
  UINT8                             endCertHash[20];
  UINT64                            mmId;
  UINT64                            qmFilterId;
} FWPM_NET_EVENT_IKEEXT_EM_FAILURE0;
```

### メンバー

`failureErrorCode`

エラーの Windows エラー コード。

`failurePoint`

障害が発生したときの IPsec 状態を示す [IPSEC_FAILURE_POINT](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_failure_point) 値。

`flags`

エラー イベントのフラグ。

| 値 | 意味 |
| --- | --- |
| FWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE\_FLAG\_MULTIPLE | 複数の IKE EM エラー イベントが報告されたことを示します。 |

`emState`

エラーが発生したときの EM 状態を示す [IKEEXT_EM_SA_STATE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_em_sa_state) 値。

`saRole`

エラーが発生したときに SA ロールを指定する [IKEEXT_SA_ROLE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_sa_role) 値。

`emAuthMethod`

認証方法を指定する [IKEEXT_AUTHENTICATION_METHOD_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_method_type) 値。

`endCertHash[20]`

証明書チェーンの構築または検証中に発生したエラーに対応する、終了証明書の SHA 拇印ハッシュ。

**IKEEXT\_CERT\_HASH\_LEN** は 20 にマップされます。

`mmId`

メイン モード (MM) SA の LUID。

`qmFilterId`

このエラーに関連付けられているクイック モード (QM) フィルター ID。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_em_failure1"} -->
## FWPM_NET_EVENT_IKEEXT_EM_FAILURE1 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_em_failure1
- Summary: FWPM_NET_EVENT_IKEEXT_EM_FAILURE1構造体には、IKE 拡張モード (EM) エラーを説明する情報が含まれています。注 FWPM_NET_EVENT_IKEEXT_EM_FAILURE1は、Windows 7 以降で使用FWPM_NET_EVENT_IKEEXT_EM_FAILUREの特定の実装です。

**FWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE1**構造体には、IKE 拡張モード (EM) エラーを説明する情報が含まれています。 [FWPM_NET_EVENT_IKEEXT_EM_FAILURE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_em_failure0) を使用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_IKEEXT_EM_FAILURE1_ {
  UINT32                            failureErrorCode;
  IPSEC_FAILURE_POINT               failurePoint;
  UINT32                            flags;
  IKEEXT_EM_SA_STATE                emState;
  IKEEXT_SA_ROLE                    saRole;
  IKEEXT_AUTHENTICATION_METHOD_TYPE emAuthMethod;
  UINT8                             endCertHash[20];
  UINT64                            mmId;
  UINT64                            qmFilterId;
  wchar_t                           *localPrincipalNameForAuth;
  wchar_t                           *remotePrincipalNameForAuth;
  UINT32                            numLocalPrincipalGroupSids;
  LPWSTR                            *localPrincipalGroupSids;
  UINT32                            numRemotePrincipalGroupSids;
  LPWSTR                            *remotePrincipalGroupSids;
  IPSEC_TRAFFIC_TYPE                saTrafficType;
} FWPM_NET_EVENT_IKEEXT_EM_FAILURE1;
```

### メンバー

`failureErrorCode`

エラーの Windows エラー コード。

`failurePoint`

障害が発生したときの IPsec 状態を示す [IPSEC_FAILURE_POINT](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_failure_point) 値。

`flags`

エラー イベントのフラグ。

| 値 | 意味 |
| --- | --- |
| FWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE\_FLAG\_MULTIPLE | 複数の IKE EM エラー イベントが報告されたことを示します。 |
| FWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE\_FLAG\_BENIGN | IKE EM エラー イベントが報告されたが、イベントが問題がないことを示します。 |

`emState`

エラーが発生したときの EM 状態を示す [IKEEXT_EM_SA_STATE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_em_sa_state) 値。

`saRole`

エラーが発生したときに SA ロールを指定する [IKEEXT_SA_ROLE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_sa_role) 値。

`emAuthMethod`

認証方法を指定する [IKEEXT_AUTHENTICATION_METHOD_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_method_type) 値。

`endCertHash[20]`

証明書チェーンの構築または検証中に発生したエラーに対応する、終了証明書の SHA 拇印ハッシュ。

**IKEEXT\_CERT\_HASH\_LEN** は 20 にマップされます。

`mmId`

メイン モード (MM) SA の LUID。

`qmFilterId`

このエラーに関連付けられているクイック モード (QM) フィルター ID。

`localPrincipalNameForAuth`

EM ローカル セキュリティ プリンシパルの名前。

`remotePrincipalNameForAuth`

EM リモート セキュリティ プリンシパルの名前。

`numLocalPrincipalGroupSids`

ローカル セキュリティ プリンシパルのトークン内のグループの数。

`localPrincipalGroupSids`

ローカル セキュリティ プリンシパルのトークン内のグループ。

`numRemotePrincipalGroupSids`

リモート セキュリティ プリンシパルのトークン内のグループの数。

`remotePrincipalGroupSids`

リモート セキュリティ プリンシパルのトークン内のグループ。

`saTrafficType`

埋め込みクイック モードがネゴシエートされたトラフィックの種類。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_mm_failure0"} -->
## FWPM_NET_EVENT_IKEEXT_MM_FAILURE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_mm_failure0
- Summary: IKE/AuthIP メイン モード (MM) エラーについて説明する情報が含まれています。 (FWPM_NET_EVENT_IKEEXT_MM_FAILURE0)

**FWPM\_NET\_EVENT\_IKEEXT\_MM\_FAILURE0**構造体には、IKE/AuthIP メイン モード (MM) エラーを説明する情報が含まれています。 [FWPM_NET_EVENT_IKEEXT_MM_FAILURE1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_mm_failure1) を使用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_IKEEXT_MM_FAILURE0_ {
  UINT32                            failureErrorCode;
  IPSEC_FAILURE_POINT               failurePoint;
  UINT32                            flags;
  IKEEXT_KEY_MODULE_TYPE            keyingModuleType;
  IKEEXT_MM_SA_STATE                mmState;
  IKEEXT_SA_ROLE                    saRole;
  IKEEXT_AUTHENTICATION_METHOD_TYPE mmAuthMethod;
  UINT8                             endCertHash[20];
  UINT64                            mmId;
  UINT64                            mmFilterId;
} FWPM_NET_EVENT_IKEEXT_MM_FAILURE0;
```

### メンバー

`failureErrorCode`

エラーの Windows エラー コード。

`failurePoint`

エラーが発生したときの IPsec 状態を示す [IPSEC_FAILURE_POINT](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_failure_point) 値。

`flags`

エラー イベントのフラグ。

| 値 | 意味 |
| --- | --- |
| FWPM\_NET\_EVENT\_IKEEXT\_MM\_FAILURE\_FLAG\_BENIGN | エラーが問題なかったか、予期されたことを示します。 |
| FWPM\_NET\_EVENT\_IKEEXT\_MM\_FAILURE\_FLAG\_MULTIPLE | 複数のエラー イベントが報告されたことを示します。 |

`keyingModuleType`

キーモジュールの種類を指定する [IKEEXT_KEY_MODULE_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_key_module_type) 値。

`mmState`

エラーが発生したときのメイン モードの状態を示す [IKEEXT_MM_SA_STATE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_mm_sa_state) 値。

`saRole`

エラーが発生したときにセキュリティ アソシエーション (SA) ロールを指定する [IKEEXT_SA_ROLE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_sa_role) 値。

`mmAuthMethod`

認証方法を指定する [IKEEXT_AUTHENTICATION_METHOD_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_method_type) 値。

`endCertHash[20]`

証明書チェーンの構築または検証中に発生したエラーに対応する、終了証明書の SHA 拇印ハッシュ。

**IKEEXT\_CERT\_HASH\_LEN** は 20 にマップされます。

`mmId`

MM SA の LUID。

`mmFilterId`

メイン モードのフィルター ID。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_mm_failure1"} -->
## FWPM_NET_EVENT_IKEEXT_MM_FAILURE1 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_mm_failure1
- Summary: IKE/AuthIP メイン モード (MM) エラーについて説明する情報が含まれます。 (FWPM_NET_EVENT_IKEEXT_MM_FAILURE1)

**FWPM\_NET\_EVENT\_IKEEXT\_MM\_FAILURE1**構造体には、IKE/AuthIP メイン モード (MM) エラーを説明する情報が含まれています。 [FWPM_NET_EVENT_IKEEXT_MM_FAILURE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_mm_failure0) を使用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_IKEEXT_MM_FAILURE1_ {
  UINT32                            failureErrorCode;
  IPSEC_FAILURE_POINT               failurePoint;
  UINT32                            flags;
  IKEEXT_KEY_MODULE_TYPE            keyingModuleType;
  IKEEXT_MM_SA_STATE                mmState;
  IKEEXT_SA_ROLE                    saRole;
  IKEEXT_AUTHENTICATION_METHOD_TYPE mmAuthMethod;
  UINT8                             endCertHash[20];
  UINT64                            mmId;
  UINT64                            mmFilterId;
  wchar_t                           *localPrincipalNameForAuth;
  wchar_t                           *remotePrincipalNameForAuth;
  UINT32                            numLocalPrincipalGroupSids;
  LPWSTR                            *localPrincipalGroupSids;
  UINT32                            numRemotePrincipalGroupSids;
  LPWSTR                            *remotePrincipalGroupSids;
} FWPM_NET_EVENT_IKEEXT_MM_FAILURE1;
```

### メンバー

`failureErrorCode`

エラーの Windows エラー コード。

`failurePoint`

障害が発生したときの IPsec 状態を示す [IPSEC_FAILURE_POINT](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_failure_point) 値。

`flags`

エラー イベントのフラグ。

| 値 | 意味 |
| --- | --- |
| FWPM\_NET\_EVENT\_IKEEXT\_MM\_FAILURE\_FLAG\_BENIGN | エラーが問題なかったか、予期されたことを示します。 |
| FWPM\_NET\_EVENT\_IKEEXT\_MM\_FAILURE\_FLAG\_MULTIPLE | 複数のエラー イベントが報告されたことを示します。 |

`keyingModuleType`

キー [モジュールの種類](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_key_module_type) を指定するIKEEXT\_KEY\_MODULE\_TYPE値。

`mmState`

エラーが発生したときのメイン モードの状態を示す [IKEEXT_MM_SA_STATE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_mm_sa_state) 値。

`saRole`

エラーが発生したときにセキュリティ関連付け (SA) ロールを指定する [IKEEXT_SA_ROLE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_sa_role) 値。

`mmAuthMethod`

認証方法を指定する [IKEEXT_AUTHENTICATION_METHOD_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_method_type) 値。

`endCertHash[20]`

証明書チェーンの構築または検証中に発生したエラーに対応する、終了証明書の SHA 拇印ハッシュ。

**IKEEXT\_CERT\_HASH\_LEN** は 20 にマップされます。

`mmId`

MM SA の LUID。

`mmFilterId`

メイン モードのフィルター ID。

`localPrincipalNameForAuth`

MM ローカル セキュリティ プリンシパルの名前。

`remotePrincipalNameForAuth`

MM リモート セキュリティ プリンシパルの名前。

`numLocalPrincipalGroupSids`

ローカル セキュリティ プリンシパルのトークン内のグループの数。

`localPrincipalGroupSids`

ローカル セキュリティ プリンシパルのトークン内のグループ。

`numRemotePrincipalGroupSids`

リモート セキュリティ プリンシパルのトークン内のグループの数。

`remotePrincipalGroupSids`

リモート セキュリティ プリンシパルのトークン内のグループ。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_qm_failure0"} -->
## FWPM_NET_EVENT_IKEEXT_QM_FAILURE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_qm_failure0
- Summary: IKE/AuthIP クイック モード (QM) エラーについて説明する情報が含まれます。

**FWPM\_NET\_EVENT\_IKEEXT\_QM\_FAILURE0**構造体には、IKE/AuthIP クイック モード (QM) エラーを説明する情報が含まれています。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_IKEEXT_QM_FAILURE0_ {
  UINT32                 failureErrorCode;
  IPSEC_FAILURE_POINT    failurePoint;
  IKEEXT_KEY_MODULE_TYPE keyingModuleType;
  IKEEXT_QM_SA_STATE     qmState;
  IKEEXT_SA_ROLE         saRole;
  IPSEC_TRAFFIC_TYPE     saTrafficType;
  union {
    FWP_CONDITION_VALUE0 localSubNet;
  };
  union {
    FWP_CONDITION_VALUE0 remoteSubNet;
  };
  UINT64                 qmFilterId;
} FWPM_NET_EVENT_IKEEXT_QM_FAILURE0;
```

### メンバー

`failureErrorCode`

エラーの Windows エラー コード。

`failurePoint`

障害が発生したときの IPsec 状態を示す [IPSEC_FAILURE_POINT](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_failure_point) 値。

`keyingModuleType`

キー [モジュールの種類](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_key_module_type) を指定するIKEEXT\_KEY\_MODULE\_TYPE値。

`qmState`

エラー発生時の QM 状態を指定する [IKEEXT_QM_SA_STATE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_qm_sa_state) 値。

`saRole`

エラーが発生したときに SA ロールを指定する [IKEEXT_SA_ROLE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_sa_role) 値。

`saTrafficType`

トラフィックの種類を指定する [IPSEC_TRAFFIC_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_traffic_type) 値。

`localSubNet`

条件が一致をテストするときに使用できる値を含む [FWP_CONDITION_VALUE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_condition_value0) 構造体。

**saTrafficType** が**IPSEC\_TRAFFIC\_TYPE\_TUNNEL**されている場合に使用できます。

`remoteSubNet`

条件が一致をテストするときに使用できる値を含む [FWP_CONDITION_VALUE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_condition_value0) 構造体。

**saTrafficType** が**IPSEC\_TRAFFIC\_TYPE\_TUNNEL**されている場合に使用できます。

`qmFilterId`

クイック モード フィルター ID。

### 注釈

**FWPM\_NET\_EVENT\_IKEEXT\_QM\_FAILURE0** は、 **FWPM\_NET\_EVENT\_IKEEXT\_QM\_FAILURE**の特定の実装です。 詳細については、「 [WFP Version-Independent 名」および「特定のバージョンの Windows を対象とする](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows)」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_qm_failure1"} -->
## FWPM_NET_EVENT_IKEEXT_QM_FAILURE1 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_qm_failure1
- Summary: IKE/AuthIP クイック モード (QM) エラーについて説明する情報が含まれます。 FWPM_NET_EVENT_IKEEXT_QM_FAILURE0も利用できます。

IKE/AuthIP クイック モード (QM) エラーについて説明する情報が含まれます。 [FWPM_NET_EVENT_IKEEXT_QM_FAILURE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_qm_failure0) も利用できます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_IKEEXT_QM_FAILURE1_ {
  UINT32                 failureErrorCode;
  IPSEC_FAILURE_POINT    failurePoint;
  IKEEXT_KEY_MODULE_TYPE keyingModuleType;
  IKEEXT_QM_SA_STATE     qmState;
  IKEEXT_SA_ROLE         saRole;
  IPSEC_TRAFFIC_TYPE     saTrafficType;
  union {
    FWP_CONDITION_VALUE0 localSubNet;
  };
  union {
    FWP_CONDITION_VALUE0 remoteSubNet;
  };
  UINT64                 qmFilterId;
  UINT64                 mmSaLuid;
  GUID                   mmProviderContextKey;
} FWPM_NET_EVENT_IKEEXT_QM_FAILURE1;
```

### メンバー

`failureErrorCode`

エラーの Windows エラー コード。

`failurePoint`

障害が発生したときの IPsec 状態を示す [IPSEC_FAILURE_POINT](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_failure_point) 値。

`keyingModuleType`

キー [モジュールの種類](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_key_module_type) を指定するIKEEXT\_KEY\_MODULE\_TYPE値。

`qmState`

エラー発生時の QM 状態を指定する [IKEEXT_QM_SA_STATE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_qm_sa_state) 値。

`saRole`

エラーが発生したときに SA ロールを指定する [IKEEXT_SA_ROLE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_sa_role) 値。

`saTrafficType`

トラフィックの種類を指定する [IPSEC_TRAFFIC_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_traffic_type) 値。

`localSubNet`

条件が一致をテストするときに使用できる値を含む [FWP_CONDITION_VALUE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_condition_value0) 構造体。

**saTrafficType** が**IPSEC\_TRAFFIC\_TYPE\_TUNNEL**されている場合に使用できます。

`remoteSubNet`

条件が一致をテストするときに使用できる値を含む [FWP_CONDITION_VALUE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_condition_value0) 構造体。

**saTrafficType** が**IPSEC\_TRAFFIC\_TYPE\_TUNNEL**されている場合に使用できます。

`qmFilterId`

クイック モード フィルター ID。

`mmSaLuid`

メイン モードのセキュリティ関連付けを表す LUID。

`mmProviderContextKey`

メイン モード プロバイダー コンテキストを表す GUID。

### 注釈

**FWPM\_NET\_EVENT\_IKEEXT\_QM\_FAILURE1** は、 **FWPM\_NET\_EVENT\_IKEEXT\_QM\_FAILURE**の特定の実装です。 詳細については、「 [WFP Version-Independent 名」および「特定のバージョンの Windows を対象とする](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows)」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ipsec_dosp_drop0"} -->
## FWPM_NET_EVENT_IPSEC_DOSP_DROP0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ipsec_dosp_drop0
- Summary: IPsec DoS Protection ドロップ イベントについて説明する情報が含まれています。

**FWPM\_NET\_EVENT\_IPSEC\_DOSP\_DROP0**構造体には、IPsec DoS Protection ドロップ イベントについて説明する情報が含まれています。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_IPSEC_DOSP_DROP0_ {
  FWP_IP_VERSION ipVersion;
  union {
    UINT32 publicHostV4Addr;
    UINT8  publicHostV6Addr[16];
  };
  union {
    UINT32 internalHostV4Addr;
    UINT8  internalHostV6Addr[16];
  };
  INT32          failureStatus;
  FWP_DIRECTION  direction;
} FWPM_NET_EVENT_IPSEC_DOSP_DROP0;
```

### メンバー

`ipVersion`

インターネット プロトコル (IP) のバージョン。

詳細については、「 [FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version) 」を参照してください。

`publicHostV4Addr`

インターネット ホストのパブリック IPv4 アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V4**されるときに指定されます。

`publicHostV6Addr[16]`

インターネット ホストのパブリック IPv6 アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されるときに指定されます。

`internalHostV4Addr`

インターネット ホストの内部 IPv4 アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V4**されるときに指定されます。

`internalHostV6Addr[16]`

インターネット ホストの内部 IPv6 アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されるときに指定されます。

`failureStatus`

エラーのエラー コードが含まれています。

`direction`

ドロップされたパケットが受信または送信のどちらであるかを指定する [FWP_DIRECTION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_direction) 値。

### 注釈

**FWPM\_NET\_EVENT\_IPSEC\_DOSP\_DROP0** は、FWPM\_NET\_EVENT\_IPSEC\_DOSP\_DROPの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ipsec_kernel_drop0"} -->
## FWPM_NET_EVENT_IPSEC_KERNEL_DROP0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_ipsec_kernel_drop0
- Summary: IPsec カーネル ドロップ イベントについて説明する情報が含まれています。

**FWPM\_NET\_EVENT\_IPSEC\_KERNEL\_DROP0**構造体には、IPsec カーネル ドロップ イベントについて説明する情報が含まれています。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_IPSEC_KERNEL_DROP0_ {
  INT32         failureStatus;
  FWP_DIRECTION direction;
  IPSEC_SA_SPI  spi;
  UINT64        filterId;
  UINT16        layerId;
} FWPM_NET_EVENT_IPSEC_KERNEL_DROP0;
```

### メンバー

`failureStatus`

エラーのエラー コードが含まれています。

`direction`

ドロップされたパケットが受信または送信のどちらであるかを指定する [FWP_DIRECTION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_direction) 値。

`spi`

パケットの IPsec ヘッダーのセキュリティ パラメーター インデックス (SPI) が含まれます。 クリア テキスト パケットの場合、これは 0 になります。 **IPSEC\_SA\_SPI**は **UINT32** と同じです。

`filterId`

IPsec 吹き出しフィルターに対応するフィルター ID。 これは、パケットが IPsec コールアウトによって破棄された場合にのみ使用できます。

`layerId`

IPsec 吹き出しフィルターに対応するレイヤー ID。 これは、パケットが IPsec コールアウトによって破棄された場合にのみ使用できます。

### 注釈

**FWPM\_NET\_EVENT\_IPSEC\_KERNEL\_DROP0** は、FWPM\_NET\_EVENT\_IPSEC\_KERNEL\_DROPの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_lpm_packet_arrival0"} -->
## FWPM_NET_EVENT_LPM_PACKET_ARRIVAL0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_lpm_packet_arrival0
- Summary: IPSec セキュリティ パラメーター インデックス (SPI) の値を説明する情報が含まれます。

IPSec セキュリティ パラメーター インデックス (SPI) の値を説明する情報が含まれます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_LPM_PACKET_ARRIVAL0_ {
  IPSEC_SA_SPI spi;
} FWPM_NET_EVENT_LPM_PACKET_ARRIVAL0;
```

### メンバー

`spi`

IPSec セキュリティ パラメーター インデックス (SPI) 値を表す **IPSEC\_SA\_SPI** 値。 **IPSEC\_SA\_SPI** は **UINT32**`ipsectypes.h` として定義されます。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_subscription0"} -->
## FWPM_NET_EVENT_SUBSCRIPTION0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_subscription0
- Summary: ネットワーク イベントに関する通知をサブスクライブするために使用される情報を格納します。

**FWPM\_NET\_EVENT\_SUBSCRIPTION0**構造体には、ネットワーク イベントに関する通知のサブスクライブに使用される情報が格納されます。

### 構文

```cpp
typedef struct FWPM_NET_EVENT_SUBSCRIPTION0_ {
  FWPM_NET_EVENT_ENUM_TEMPLATE0 *enumTemplate;
  UINT32                        flags;
  GUID                          sessionKey;
} FWPM_NET_EVENT_SUBSCRIPTION0;
```

### メンバー

`enumTemplate`

[FWPM_NET_EVENT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_enum_template0)構造体のアドレス。 通知は、テンプレートに一致するオブジェクトに対してのみディスパッチされます。 **enumTemplate** が **NULL の**場合は、すべてのオブジェクトと一致します。

`flags`

未使用。

`sessionKey`

サブスクリプションを作成したセッションを識別します。

### 解説

**FWPM\_NET\_EVENT\_SUBSCRIPTION0** は、FWPM\_NET\_EVENT\_SUBSCRIPTIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_network_connection_policy_setting0"} -->
## FWPM_NETWORK_CONNECTION_POLICY_SETTING0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_network_connection_policy_setting0
- Summary: 接続ポリシー設定の型と値のペアを格納します。

接続ポリシー設定の型と値のペアを格納します。 この構造体は [、FwpmConnectionPolicyAdd0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionpolicyadd0) と共に使用します。

### 構文

```cpp
typedef struct FWPM_NETWORK_CONNECTION_POLICY_SETTING0_ {
  FWP_NETWORK_CONNECTION_POLICY_SETTING_TYPE type;
  FWP_VALUE0                                 value;
} FWPM_NETWORK_CONNECTION_POLICY_SETTING0;
```

### メンバー

`type`

接続ポリシー設定の種類。 [「FWP_NETWORK_CONNECTION_POLICY_SETTING_TYPE」を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_network_connection_policy_setting_type)参照してください。

`value`

接続ポリシー設定の値。

**FWP\_NETWORK\_CONNECTION\_POLICY\_SOURCE\_ADDRESS**。 接続に使用するソース アドレス。 この値は、IPv4 アドレスの **FWP\_UINT32** と、IPv6 アドレスの **FWP\_BYTE\_ARRAY16\_TYPE** である必要があります。

**FWP\_NETWORK\_CONNECTION\_POLICY\_NEXT\_HOP\_INTERFACE**。 接続に使用する発信インターフェイスの LUID。 値は **FWP\_UINT64**である必要があります。

**FWP\_NETWORK\_CONNECTION\_POLICY\_NEXT\_HOP**。 接続に使用する nexthop アドレス (またはゲートウェイ)。 この値は、IPv4 アドレスの **FWP\_UINT32** と、IPv6 アドレスの **FWP\_BYTE\_ARRAY16\_TYPE** である必要があります。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_network_connection_policy_settings0"} -->
## FWPM_NETWORK_CONNECTION_POLICY_SETTINGS0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_network_connection_policy_settings0
- Summary: FWPM_NETWORK_CONNECTION_POLICY_SETTING0値の配列と、その配列内の要素の数を格納します。

[FWPM_NETWORK_CONNECTION_POLICY_SETTING0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_network_connection_policy_setting0)値の配列と、その配列内の要素の数を格納します。

### 構文

```cpp
typedef struct FWPM_NETWORK_CONNECTION_POLICY_SETTINGS0_ {
  UINT32                                  numSettings;
  FWPM_NETWORK_CONNECTION_POLICY_SETTING0 *settings;
} FWPM_NETWORK_CONNECTION_POLICY_SETTINGS0;
```

### メンバー

`numSettings`

*設定*に含まれる[FWPM_NETWORK_CONNECTION_POLICY_SETTING0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_network_connection_policy_setting0)構造体の数。

`settings`

[FWPM_NETWORK_CONNECTION_POLICY_SETTING0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_network_connection_policy_setting0)構造体の配列

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider0"} -->
## FWPM_PROVIDER0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider0
- Summary: ポリシー プロバイダーに関連付けられている状態を格納します。

**FWPM\_PROVIDER0**構造体には、ポリシー プロバイダーに関連付けられている状態が格納されます。

### 構文

```cpp
typedef struct FWPM_PROVIDER0_ {
  GUID               providerKey;
  FWPM_DISPLAY_DATA0 displayData;
  UINT32             flags;
  FWP_BYTE_BLOB      providerData;
  wchar_t            *serviceName;
} FWPM_PROVIDER0;
```

### メンバー

`providerKey`

プロバイダーを一意に識別します。

GUID が Add の呼び出しでゼロ初期化されている場合、基本フィルター エンジン (BFE) によって生成されます。

`displayData`

プロバイダーに人間が判読できる形式で注釈を付けることができます。 [FWPM_DISPLAY_DATA0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwpm_display_data0)構造が必要です。

`flags`

プロバイダーの永続化に関する情報を示すビット フラグ。

| プロバイダー フラグ | 意味 |
| --- | --- |
| - **FWPM\_PROVIDER\_FLAG\_PERSISTENT** | プロバイダーは永続的です。 |
| - **FWPM\_PROVIDER\_FLAG\_DISABLED** | プロバイダーのフィルターは、プロバイダーに Windows サービス名が関連付けられていないか、関連付けられたサービスが自動開始に設定されていないために、BFE の起動時に無効になりました。 **メモ** このフラグは、新しいプロバイダーを追加するときに設定できません。 プロバイダーを取得または列挙する場合にのみ、BFE から返すことができます。 |

`providerData`

プロバイダーがオブジェクトを使用して追加のコンテキスト情報を格納できるようにする、オプションのプロバイダー固有のデータを含む[FWP_BYTE_BLOB構造体。](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob)

`serviceName`

プロバイダーをホストしている Windows サービスの省略可能な名前。 これにより、BFE はプロバイダーが無効になっていることを検出できます。

### 解説

**FWPM\_PROVIDER0** は、FWPM\_PROVIDERの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_change0"} -->
## FWPM_PROVIDER_CHANGE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_change0
- Summary: サブスクライバーにディスパッチされた変更通知。 (FWPM_PROVIDER_CHANGE0)

**FWPM\_PROVIDER\_CHANGE0**構造体は、サブスクライバーにディスパッチされる変更通知を指定します。

### 構文

```cpp
typedef struct FWPM_PROVIDER_CHANGE0_ {
  FWPM_CHANGE_TYPE changeType;
  GUID             providerKey;
} FWPM_PROVIDER_CHANGE0;
```

### メンバー

`changeType`

変更の種類。

詳細については、「 [FWPM_CHANGE_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ne-fwpmtypes-fwpm_change_type) 」を参照してください。

`providerKey`

変更されたプロバイダーの GUID。

### 注釈

**FWPM\_PROVIDER\_CHANGE0** は、FWPM\_PROVIDER\_CHANGEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context0"} -->
## FWPM_PROVIDER_CONTEXT0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context0
- Summary: プロバイダー コンテキストに関連付けられている状態を格納します。 (FWPM_PROVIDER_CONTEXT0)

**FWPM\_PROVIDER\_CONTEXT0**構造体には、プロバイダー コンテキストに関連付けられている状態が格納されます。 [FWPM_PROVIDER_CONTEXT2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2) を使用できます。

### 構文

```cpp
typedef struct FWPM_PROVIDER_CONTEXT0_ {
  GUID                       providerContextKey;
  FWPM_DISPLAY_DATA0         displayData;
  UINT32                     flags;
  GUID                       *providerKey;
  FWP_BYTE_BLOB              providerData;
  FWPM_PROVIDER_CONTEXT_TYPE type;
  union {
    IPSEC_KEYING_POLICY0    *keyingPolicy;
    IPSEC_TRANSPORT_POLICY0 *ikeQmTransportPolicy;
    IPSEC_TUNNEL_POLICY0    *ikeQmTunnelPolicy;
    IPSEC_TRANSPORT_POLICY0 *authipQmTransportPolicy;
    IPSEC_TUNNEL_POLICY0    *authipQmTunnelPolicy;
    IKEEXT_POLICY0          *ikeMmPolicy;
    IKEEXT_POLICY0          *authIpMmPolicy;
    FWP_BYTE_BLOB           *dataBuffer;
    FWPM_CLASSIFY_OPTIONS0  *classifyOptions;
  };
  UINT64                     providerContextId;
} FWPM_PROVIDER_CONTEXT0;
```

### メンバー

`providerContextKey`

プロバイダー コンテキストを一意に識別します。 [FwpmProviderContextAdd0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd0) の呼び出しで GUID がゼロ初期化されている場合、基本フィルター エンジン (BFE) によって生成されます。

`displayData`

プロバイダー コンテキストに人間が判読できる形式で注釈を付けることができます。 [FWPM_DISPLAY_DATA0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwpm_display_data0)構造が必要です。

`flags`

指定できる値

| プロバイダー コンテキスト フラグ | 意味 |
| --- | --- |
| FWPM\_PROVIDER\_CONTEXT\_FLAG\_PERSISTENT | オブジェクトは永続的です。つまり、BFE の停止/開始間で存続します。 |

`providerKey`

このオブジェクトを管理するポリシー プロバイダーの GUID。

`providerData`

プロバイダーがオブジェクトと共に追加のコンテキスト情報を格納できるようにする、オプションのプロバイダー固有のデータを含む[FWP_BYTE_BLOB構造体。](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob)

`type`

プロバイダー コンテキストの種類を指定する [FWPM_PROVIDER_CONTEXT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_provider_context_type) 値。

`keyingPolicy`

**型**が**FWPM\_IPSEC\_KEYING\_CONTEXT**場合に使用できます。

詳細については、「 [IPSEC_KEYING_POLICY0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keying_policy0) 」を参照してください。

`ikeQmTransportPolicy`

**型**が**FWPM\_IPSEC\_IKE\_QM\_TRANSPORT\_CONTEXT**されている場合に使用できます。

詳細については、「 [IPSEC_TRANSPORT_POLICY0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy0) 」を参照してください。

`ikeQmTunnelPolicy`

**type** が**FWPM\_IPSEC\_IKE\_QM\_TUNNEL\_CONTEXT**されている場合に使用できます。

詳細については、「 [IPSEC_TUNNEL_POLICY0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy0) 」を参照してください。

`authipQmTransportPolicy`

**type** が**FWPM\_IPSEC\_AUTHIP\_QM\_TRANSPORT\_CONTEXT**されている場合に使用できます。

詳細については、「 [IPSEC_TRANSPORT_POLICY0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy0) 」を参照してください。

`authipQmTunnelPolicy`

**type** が**FWPM\_IPSEC\_AUTHIP\_QM\_TUNNEL\_CONTEXT**されている場合に使用できます。

詳細については、「 [IPSEC_TUNNEL_POLICY0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy0) 」を参照してください。

`ikeMmPolicy`

**type** が**FWPM\_IPSEC\_IKE\_MM\_CONTEXT**されている場合に使用できます。

詳細については、「 [IKEEXT_POLICY0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy0) 」を参照してください。

`authIpMmPolicy`

**型**が**FWPM\_IPSEC\_AUTHIP\_MM\_CONTEXT**されている場合に使用できます。

詳細については、「 [IKEEXT_POLICY0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy0) 」を参照してください。

`dataBuffer`

**type** が**FWPM\_GENERAL\_CONTEXT**されている場合に使用できます。

詳細については、「 [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob) 」を参照してください。

`classifyOptions`

**type** が**FWPM\_CLASSIFY\_OPTIONS\_CONTEXT**されている場合に使用できます。

詳細については、「 [FWPM_CLASSIFY_OPTIONS0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_classify_options0) 」を参照してください。

`providerContextId`

コンテキストを識別する LUID。 これは、プロバイダー コンテキストを参照するフィルターの **FWPS\_FILTER0** 構造体に格納されているコンテキスト値です。 **FWPS\_FILTER0**構造は WDK に記載されています。

### 解説

共用体の最初の 7 つの要素は、オブジェクトを追加するときに提供される情報です。

最後の要素は、オブジェクトの取得/列挙時に返される追加情報です。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context1"} -->
## FWPM_PROVIDER_CONTEXT1 (fwpmtypes.h)  - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context1
- Summary: プロバイダー コンテキストに関連付けられている状態を格納します。 (FWPM_PROVIDER_CONTEXT1)

**FWPM\_PROVIDER\_CONTEXT1**構造体には、プロバイダー コンテキストに関連付けられている状態が格納されます。 [FWPM_PROVIDER_CONTEXT2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2) を使用できます。 Windows Vista では、 [FWPM_PROVIDER_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context0) を使用できます。

### 構文

```cpp
typedef struct FWPM_PROVIDER_CONTEXT1_ {
  GUID                       providerContextKey;
  FWPM_DISPLAY_DATA0         displayData;
  UINT32                     flags;
  GUID                       *providerKey;
  FWP_BYTE_BLOB              providerData;
  FWPM_PROVIDER_CONTEXT_TYPE type;
  union {
    IPSEC_KEYING_POLICY0    *keyingPolicy;
    IPSEC_TRANSPORT_POLICY1 *ikeQmTransportPolicy;
    IPSEC_TUNNEL_POLICY1    *ikeQmTunnelPolicy;
    IPSEC_TRANSPORT_POLICY1 *authipQmTransportPolicy;
    IPSEC_TUNNEL_POLICY1    *authipQmTunnelPolicy;
    IKEEXT_POLICY1          *ikeMmPolicy;
    IKEEXT_POLICY1          *authIpMmPolicy;
    FWP_BYTE_BLOB           *dataBuffer;
    FWPM_CLASSIFY_OPTIONS0  *classifyOptions;
    IPSEC_TUNNEL_POLICY1    *ikeV2QmTunnelPolicy;
    IKEEXT_POLICY1          *ikeV2MmPolicy;
    IPSEC_DOSP_OPTIONS0     *idpOptions;
  };
  UINT64                     providerContextId;
} FWPM_PROVIDER_CONTEXT1;
```

### メンバー

`providerContextKey`

プロバイダー コンテキストを一意に識別します。 [FwpmProviderContextAdd1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd1) の呼び出しで GUID がゼロ初期化されている場合、基本フィルター エンジン (BFE) によって生成されます。

`displayData`

プロバイダー コンテキストに人間が判読できる形式で注釈を付けることができます。 [FWPM_DISPLAY_DATA0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwpm_display_data0)構造が必要です。

`flags`

指定できる値

| プロバイダー コンテキスト フラグ | 意味 |
| --- | --- |
| FWPM\_PROVIDER\_CONTEXT\_FLAG\_PERSISTENT | オブジェクトは永続的です。つまり、BFE の停止/開始間で存続します。 |

`providerKey`

このオブジェクトを管理するポリシー プロバイダーの GUID。

`providerData`

プロバイダーがオブジェクトと共に追加のコンテキスト情報を格納できるようにする、オプションのプロバイダー固有のデータを含む[FWP_BYTE_BLOB構造体。](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob)

`type`

プロバイダー コンテキストの種類を指定する [FWPM_PROVIDER_CONTEXT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_provider_context_type) 値。

`keyingPolicy`

**型**が**FWPM\_IPSEC\_KEYING\_CONTEXT**場合に使用できます。

詳細については、「 [IPSEC_KEYING_POLICY0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keying_policy0) 」を参照してください。

`ikeQmTransportPolicy`

**型**が**FWPM\_IPSEC\_IKE\_QM\_TRANSPORT\_CONTEXT**されている場合に使用できます。

詳細については、「 [IPSEC_TRANSPORT_POLICY1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy1) 」を参照してください。

`ikeQmTunnelPolicy`

**type** が**FWPM\_IPSEC\_IKE\_QM\_TUNNEL\_CONTEXT**されている場合に使用できます。

詳細については、「 [IPSEC_TUNNEL_POLICY1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy1) 」を参照してください。

`authipQmTransportPolicy`

**type** が**FWPM\_IPSEC\_AUTHIP\_QM\_TRANSPORT\_CONTEXT**されている場合に使用できます。

詳細については、「 [IPSEC_TRANSPORT_POLICY1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy1) 」を参照してください。

`authipQmTunnelPolicy`

**type** が**FWPM\_IPSEC\_AUTHIP\_QM\_TUNNEL\_CONTEXT**されている場合に使用できます。

詳細については、「 [IPSEC_TUNNEL_POLICY1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy1) 」を参照してください。

`ikeMmPolicy`

**type** が**FWPM\_IPSEC\_IKE\_MM\_CONTEXT**されている場合に使用できます。

詳細については、「 [IKEEXT_POLICY1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy1) 」を参照してください。

`authIpMmPolicy`

**型**が**FWPM\_IPSEC\_AUTHIP\_MM\_CONTEXT**されている場合に使用できます。

詳細については、「 [IKEEXT_POLICY1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy1) 」を参照してください。

`dataBuffer`

**type** が**FWPM\_GENERAL\_CONTEXT**されている場合に使用できます。

詳細については、「 [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob) 」を参照してください。

`classifyOptions`

**type** が**FWPM\_CLASSIFY\_OPTIONS\_CONTEXT**されている場合に使用できます。

詳細については、「 [FWPM_CLASSIFY_OPTIONS0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_classify_options0) 」を参照してください。

`ikeV2QmTunnelPolicy`

**type** が**FWPM\_IPSEC\_IKEV2\_QM\_TUNNEL\_CONTEXT**されている場合に使用できます。

詳細については、「 [IPSEC_TUNNEL_POLICY1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy1) 」を参照してください。

`ikeV2MmPolicy`

**type** が**FWPM\_IPSEC\_IKEV2\_MM\_CONTEXT**場合に使用できます。

詳細については、「 [IKEEXT_POLICY1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy1) 」を参照してください。

`idpOptions`

**型**が**FWPM\_IPSEC\_DOSP\_CONTEXT**場合に使用できます。

詳細については、「 [IPSEC_DOSP_OPTIONS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_options0) 」を参照してください。

`providerContextId`

コンテキストを識別する LUID。 これは、プロバイダー コンテキストを参照するフィルターの **FWPS\_FILTER1** 構造体に格納されているコンテキスト値です。 **FWPS\_FILTER1**構造は WDK に記載されています。

### 注釈

共用体の最初の 7 つの要素は、オブジェクトを追加するときに提供される情報です。

最後の要素は、オブジェクトの取得/列挙時に返される追加情報です。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2"} -->
## FWPM_PROVIDER_CONTEXT2 (fwpmtypes.h)  - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2
- Summary: プロバイダー コンテキストに関連付けられている状態を格納します。 (FWPM_PROVIDER_CONTEXT2)

**FWPM\_PROVIDER\_CONTEXT2**構造体には、プロバイダー コンテキストに関連付けられている状態が格納されます。 [FWPM_PROVIDER_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context0) を使用できます。

### 構文

```cpp
typedef struct FWPM_PROVIDER_CONTEXT2_ {
  GUID                       providerContextKey;
  FWPM_DISPLAY_DATA0         displayData;
  UINT32                     flags;
  GUID                       *providerKey;
  FWP_BYTE_BLOB              providerData;
  FWPM_PROVIDER_CONTEXT_TYPE type;
  union {
    IPSEC_KEYING_POLICY1    *keyingPolicy;
    IPSEC_TRANSPORT_POLICY2 *ikeQmTransportPolicy;
    IPSEC_TUNNEL_POLICY2    *ikeQmTunnelPolicy;
    IPSEC_TRANSPORT_POLICY2 *authipQmTransportPolicy;
    IPSEC_TUNNEL_POLICY2    *authipQmTunnelPolicy;
    IKEEXT_POLICY2          *ikeMmPolicy;
    IKEEXT_POLICY2          *authIpMmPolicy;
    FWP_BYTE_BLOB           *dataBuffer;
    FWPM_CLASSIFY_OPTIONS0  *classifyOptions;
    IPSEC_TUNNEL_POLICY2    *ikeV2QmTunnelPolicy;
    IPSEC_TRANSPORT_POLICY2 *ikeV2QmTransportPolicy;
    IKEEXT_POLICY2          *ikeV2MmPolicy;
    IPSEC_DOSP_OPTIONS0     *idpOptions;
  };
  UINT64                     providerContextId;
} FWPM_PROVIDER_CONTEXT2;
```

### メンバー

`providerContextKey`

種類: **GUID**

プロバイダー コンテキストを一意に識別します。 [FWpmProviderContextAdd2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd2) の呼び出しで GUID がゼロ初期化されている場合、基本フィルター エンジン (BFE) によって生成されます。

`displayData`

種類: **[FWPM_DISPLAY_DATA0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwpm_display_data0)**

プロバイダー コンテキストに人間が判読できる形式で注釈を付けることができます。 [FWPM_DISPLAY_DATA0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwpm_display_data0)構造が必要です。

`flags`

型: **UINT32**

指定できる値

| プロバイダー コンテキスト フラグ | 意味 |
| --- | --- |
| FWPM\_PROVIDER\_CONTEXT\_FLAG\_PERSISTENT | オブジェクトは永続的です。つまり、BFE の停止/開始間で存続します。 |
| FWPM\_PROVIDER\_CONTEXT\_FLAG\_DOWNLEVEL | 内部使用のために予約されています。 |

`providerKey`

型: **GUID\***

このオブジェクトを管理するポリシー プロバイダーの GUID。

`providerData`

種類: **[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob)**

プロバイダーが オブジェクトと共に追加のコンテキスト情報を格納できるようにする、オプションのプロバイダー固有のデータ。

`type`

種類: **[FWPM_PROVIDER_CONTEXT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_provider_context_type)**

プロバイダー コンテキストの種類。

`keyingPolicy`

種類: **[IPSEC_KEYING_POLICY1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keying_policy1)\***

**型**が**FWPM\_IPSEC\_KEYING\_CONTEXT**場合に使用できます。

`ikeQmTransportPolicy`

種類: **[IPSEC_TRANSPORT_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy2)\***

**型**が**FWPM\_IPSEC\_IKE\_QM\_TRANSPORT\_CONTEXT**されている場合に使用できます。

`ikeQmTunnelPolicy`

種類: **[IPSEC_TUNNEL_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy2)\***

**type** が**FWPM\_IPSEC\_IKE\_QM\_TUNNEL\_CONTEXT**されている場合に使用できます。

`authipQmTransportPolicy`

種類: **[IPSEC_TRANSPORT_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy2)\***

[case()][unique]

`authipQmTunnelPolicy`

種類: **[IPSEC_TUNNEL_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy2)\***

**type** が**FWPM\_IPSEC\_AUTHIP\_QM\_TRANSPORT\_CONTEXT**されている場合に使用できます。

`ikeMmPolicy`

種類: **[IKEEXT_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy2)\***

**type** が**FWPM\_IPSEC\_IKE\_MM\_CONTEXT**されている場合に使用できます。

`authIpMmPolicy`

種類: **[IKEEXT_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy2)\***

**型**が**FWPM\_IPSEC\_AUTHIP\_MM\_CONTEXT**されている場合に使用できます。

`dataBuffer`

種類: **[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob)\***

**type** が**FWPM\_GENERAL\_CONTEXT**されている場合に使用できます。

`classifyOptions`

種類: **[FWPM_CLASSIFY_OPTIONS0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_classify_options0)\***

**type** が**FWPM\_CLASSIFY\_OPTIONS\_CONTEXT**されている場合に使用できます。

`ikeV2QmTunnelPolicy`

種類: **[IPSEC_TUNNEL_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy2)\***

**type** が**FWPM\_IPSEC\_IKEV2\_QM\_TUNNEL\_CONTEXT**されている場合に使用できます。

`ikeV2QmTransportPolicy`

種類: **[IPSEC_TRANSPORT_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy2)\***

**型**が**FWPM\_IPSEC\_IKEV2\_QM\_TRANSPORT\_CONTEXT**されている場合に使用できます。

`ikeV2MmPolicy`

種類: **[IKEEXT_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy2)\***

**type** が**FWPM\_IPSEC\_IKEV2\_MM\_CONTEXT**場合に使用できます。

`idpOptions`

種類: **[IPSEC_DOSP_OPTIONS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_options0)\***

**型**が**FWPM\_IPSEC\_DOSP\_CONTEXT**場合に使用できます。

`providerContextId`

種類: **UINT64**

コンテキストを識別する LUID。 これは、プロバイダー コンテキストを参照するフィルターの **FWPS\_FILTER1** 構造体に格納されているコンテキスト値です。 **FWPS\_FILTER1**構造は WDK に記載されています。

### 注釈

共用体の最初の 7 つの要素は、オブジェクトを追加するときに提供される情報です。

最後の要素は、オブジェクトの取得/列挙時に返される追加情報です。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context3"} -->
## FWPM_PROVIDER_CONTEXT3 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context3
- Summary: プロバイダー コンテキストに関連付けられている状態を格納します。 FWPM_PROVIDER_CONTEXT0、FWPM_PROVIDER_CONTEXT1、FWPM_PROVIDER_CONTEXT2を使用できます。

プロバイダー コンテキストに関連付けられている状態を格納します。 [FWPM_PROVIDER_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context0)、 [FWPM_PROVIDER_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context1)、 [およびFWPM_PROVIDER_CONTEXT2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2) を使用できます。

### 構文

```cpp
typedef struct FWPM_PROVIDER_CONTEXT3_ {
  GUID                       providerContextKey;
  FWPM_DISPLAY_DATA0         displayData;
  UINT32                     flags;
  GUID                       *providerKey;
  FWP_BYTE_BLOB              providerData;
  FWPM_PROVIDER_CONTEXT_TYPE type;
  union {
    IPSEC_KEYING_POLICY1                     *keyingPolicy;
    IPSEC_TRANSPORT_POLICY2                  *ikeQmTransportPolicy;
    IPSEC_TUNNEL_POLICY3                     *ikeQmTunnelPolicy;
    IPSEC_TRANSPORT_POLICY2                  *authipQmTransportPolicy;
    IPSEC_TUNNEL_POLICY3                     *authipQmTunnelPolicy;
    IKEEXT_POLICY2                           *ikeMmPolicy;
    IKEEXT_POLICY2                           *authIpMmPolicy;
    FWP_BYTE_BLOB                            *dataBuffer;
    FWPM_CLASSIFY_OPTIONS0                   *classifyOptions;
    IPSEC_TUNNEL_POLICY3                     *ikeV2QmTunnelPolicy;
    IPSEC_TRANSPORT_POLICY2                  *ikeV2QmTransportPolicy;
    IKEEXT_POLICY2                           *ikeV2MmPolicy;
    IPSEC_DOSP_OPTIONS0                      *idpOptions;
    FWPM_NETWORK_CONNECTION_POLICY_SETTINGS0 *networkConnectionPolicy;
  };
  UINT64                     providerContextId;
} FWPM_PROVIDER_CONTEXT3;
```

### メンバー

`providerContextKey`

種類: **GUID**

プロバイダー コンテキストを一意に識別します。 [FWpmProviderContextAdd2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd2) の呼び出しで GUID がゼロ初期化されている場合、基本フィルター エンジン (BFE) によって生成されます。

`displayData`

種類: **[FWPM_DISPLAY_DATA0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwpm_display_data0)**

プロバイダー コンテキストに人間が判読できる形式で注釈を付けることができます。 [FWPM_DISPLAY_DATA0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwpm_display_data0)構造が必要です。

`flags`

型: **UINT32**

指定できる値

| プロバイダー コンテキスト フラグ | 意味 |
| --- | --- |
| FWPM\_PROVIDER\_CONTEXT\_FLAG\_PERSISTENT | オブジェクトは永続的です。つまり、BFE の停止/開始間で存続します。 |
| FWPM\_PROVIDER\_CONTEXT\_FLAG\_DOWNLEVEL | 内部使用のために予約されています。 |

`providerKey`

型: **GUID\***

このオブジェクトを管理するポリシー プロバイダーの GUID。

`providerData`

種類: **[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob)**

プロバイダーが オブジェクトと共に追加のコンテキスト情報を格納できるようにする、オプションのプロバイダー固有のデータ。

`type`

種類: **[FWPM_PROVIDER_CONTEXT_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_provider_context_type)**

プロバイダー コンテキストの種類。

`keyingPolicy`

種類: **[IPSEC_KEYING_POLICY1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keying_policy1)\***

**型**が**FWPM\_IPSEC\_KEYING\_CONTEXT**場合に使用できます。

`ikeQmTransportPolicy`

種類: **[IPSEC_TRANSPORT_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy2)\***

**型**が**FWPM\_IPSEC\_IKE\_QM\_TRANSPORT\_CONTEXT**されている場合に使用できます。

`ikeQmTunnelPolicy`

種類: **[IPSEC_TUNNEL_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy2)\***

**type** が**FWPM\_IPSEC\_IKE\_QM\_TUNNEL\_CONTEXT**されている場合に使用できます。

`authipQmTransportPolicy`

種類: **[IPSEC_TRANSPORT_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy2)\***

[case()][unique]

`authipQmTunnelPolicy`

種類: **[IPSEC_TUNNEL_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy2)\***

**type** が**FWPM\_IPSEC\_AUTHIP\_QM\_TRANSPORT\_CONTEXT**されている場合に使用できます。

`ikeMmPolicy`

種類: **[IKEEXT_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy2)\***

**type** が**FWPM\_IPSEC\_IKE\_MM\_CONTEXT**されている場合に使用できます。

`authIpMmPolicy`

種類: **[IKEEXT_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy2)\***

**型**が**FWPM\_IPSEC\_AUTHIP\_MM\_CONTEXT**されている場合に使用できます。

`dataBuffer`

種類: **[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob)\***

**type** が**FWPM\_GENERAL\_CONTEXT**されている場合に使用できます。

`classifyOptions`

種類: **[FWPM_CLASSIFY_OPTIONS0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_classify_options0)\***

**type** が**FWPM\_CLASSIFY\_OPTIONS\_CONTEXT**されている場合に使用できます。

`ikeV2QmTunnelPolicy`

種類: **[IPSEC_TUNNEL_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy2)\***

**type** が**FWPM\_IPSEC\_IKEV2\_QM\_TUNNEL\_CONTEXT**されている場合に使用できます。

`ikeV2QmTransportPolicy`

種類: **[IPSEC_TRANSPORT_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy2)\***

**型**が**FWPM\_IPSEC\_IKEV2\_QM\_TRANSPORT\_CONTEXT**されている場合に使用できます。

`ikeV2MmPolicy`

種類: **[IKEEXT_POLICY2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy2)\***

**type** が**FWPM\_IPSEC\_IKEV2\_MM\_CONTEXT**場合に使用できます。

`idpOptions`

種類: **[IPSEC_DOSP_OPTIONS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_options0)\***

**型**が**FWPM\_IPSEC\_DOSP\_CONTEXT**場合に使用できます。

`networkConnectionPolicy`

ネットワーク接続ポリシーの数と、書式設定されたポリシーの一覧を含む [FWPM_NETWORK_CONNECTION_POLICY_SETTINGS0構造体への](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_network_connection_policy_setting0) ポインター。

`providerContextId`

種類: **UINT64**

コンテキストを識別する LUID。 これは、プロバイダー コンテキストを参照するフィルターの **FWPS\_FILTER1** 構造体に格納されているコンテキスト値です。 **FWPS\_FILTER1**構造は WDK に記載されています。 これは、オブジェクトの取得/列挙時に返される追加情報です。

### 注釈

共用体の最初の 7 つの要素は、オブジェクトを追加するときに提供される情報です。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_change0"} -->
## FWPM_PROVIDER_CONTEXT_CHANGE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_change0
- Summary: サブスクライバーにディスパッチされた変更通知。 (FWPM_PROVIDER_CONTEXT_CHANGE0)

**FWPM\_PROVIDER\_CONTEXT\_CHANGE0**構造体には、サブスクライバーにディスパッチされた変更通知が含まれています。

### 構文

```cpp
typedef struct FWPM_PROVIDER_CONTEXT_CHANGE0_ {
  FWPM_CHANGE_TYPE changeType;
  GUID             providerContextKey;
  UINT64           providerContextId;
} FWPM_PROVIDER_CONTEXT_CHANGE0;
```

### メンバー

`changeType`

変更の種類。

詳細については、「 [FWPM_CHANGE_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ne-fwpmtypes-fwpm_change_type) 」を参照してください。

`providerContextKey`

変更されたプロバイダー コンテキストの GUID。

`providerContextId`

変更されたプロバイダー コンテキストの LUID。

### 注釈

**FWPM\_PROVIDER\_CONTEXT\_CHANGE0** は、FWPM\_PROVIDER\_CONTEXT\_CHANGEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_enum_template0"} -->
## FWPM_PROVIDER_CONTEXT_ENUM_TEMPLATE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_enum_template0
- Summary: プロバイダー コンテキストの列挙に使用されます。

**FWPM\_PROVIDER\_CONTEXT\_ENUM\_TEMPLATE0**構造体は、プロバイダー コンテキストを列挙するために使用されます。

### 構文

```cpp
typedef struct FWPM_PROVIDER_CONTEXT_ENUM_TEMPLATE0_ {
  GUID                       *providerKey;
  FWPM_PROVIDER_CONTEXT_TYPE providerContextType;
} FWPM_PROVIDER_CONTEXT_ENUM_TEMPLATE0;
```

### メンバー

`providerKey`

プロバイダーを一意に識別します。 この値が NULL 以外の場合は、 プロバイダーを指定するオプションのみが返されます。

`providerContextType`

指定した型のプロバイダー コンテキストのみを返します。

詳細については、「 [FWPM_PROVIDER_CONTEXT_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ne-fwpmtypes-fwpm_provider_context_type) 」を参照してください。

### 解説

**FWPM\_PROVIDER\_CONTEXT\_ENUM\_TEMPLATE0** は、FWPM\_PROVIDER\_CONTEXT\_ENUM\_TEMPLATEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_subscription0"} -->
## FWPM_PROVIDER_CONTEXT_SUBSCRIPTION0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_subscription0
- Summary: 変更通知をサブスクライブするために使用されます。 (FWPM_PROVIDER_CONTEXT_SUBSCRIPTION0)

**FWPM\_PROVIDER\_CONTEXT\_SUBSCRIPTION0**構造体は、変更通知をサブスクライブするために使用されます。

### 構文

```cpp
typedef struct FWPM_PROVIDER_CONTEXT_SUBSCRIPTION0_ {
  FWPM_PROVIDER_CONTEXT_ENUM_TEMPLATE0 *enumTemplate;
  UINT32                               flags;
  GUID                                 sessionKey;
} FWPM_PROVIDER_CONTEXT_SUBSCRIPTION0;
```

### メンバー

`enumTemplate`

通知は、テンプレートに一致するオブジェクトに対してのみディスパッチされます。 テンプレートが **NULL の**場合は、すべてのオブジェクトと一致します。

詳細については、「 [FWPM_PROVIDER_CONTEXT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_enum_template0) 」を参照してください。

`flags`

サブスクライブする通知を、次のいずれかの値として指定します。

| サブスクリプション フラグ | 意味 |
| --- | --- |
| - **FWPM\_SUBSCRIPTION\_FLAG\_NOTIFY\_ON\_ADD** | プロバイダーの追加通知をサブスクライブします。 |
| - **FWPM\_SUBSCRIPTION\_FLAG\_NOTIFY\_ON\_DELETE** | プロバイダーの削除通知をサブスクライブします。 |

`sessionKey`

このセッションを一意に識別します。

### 解説

**FWPM\_PROVIDER\_CONTEXT\_SUBSCRIPTION0** は、FWPM\_PROVIDER\_CONTEXT\_SUBSCRIPTIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_enum_template0"} -->
## FWPM_PROVIDER_ENUM_TEMPLATE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_enum_template0
- Summary: プロバイダーの列挙に使用されます。

**FWPM\_PROVIDER\_ENUM\_TEMPLATE0**構造体は、プロバイダーの列挙に使用されます。

### 構文

```cpp
typedef struct FWPM_PROVIDER_ENUM_TEMPLATE0_ {
  UINT64 reserved;
} FWPM_PROVIDER_ENUM_TEMPLATE0;
```

### メンバー

`reserved`

システムで使用するために予約されています。

### 注釈

現在、列挙を制限する方法はありません。すべてのプロバイダーが返されます。

**FWPM\_PROVIDER\_ENUM\_TEMPLATE0** は、FWPM\_PROVIDER\_ENUM\_TEMPLATEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_subscription0"} -->
## FWPM_PROVIDER_SUBSCRIPTION0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_subscription0
- Summary: 変更通知をサブスクライブするために使用されます。 (FWPM_PROVIDER_SUBSCRIPTION0)

**FWPM\_PROVIDER\_SUBSCRIPTION0**構造体は、変更通知をサブスクライブするために使用されます。

### 構文

```cpp
typedef struct FWPM_PROVIDER_SUBSCRIPTION0_ {
  FWPM_PROVIDER_ENUM_TEMPLATE0 *enumTemplate;
  UINT32                       flags;
  GUID                         sessionKey;
} FWPM_PROVIDER_SUBSCRIPTION0;
```

### メンバー

`enumTemplate`

[unique]

サブスクリプションを制限するための列挙テンプレート。

詳細については、「 [FWPM_PROVIDER_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_enum_template0) 」を参照してください。

`flags`

指定できる値

| 値 | 意味 |
| --- | --- |
| - **FWPM\_SUBSCRIPTION\_FLAG\_NOTIFY\_ON\_ADD** | プロバイダーの追加通知をサブスクライブします。 |
| - **FWPM\_SUBSCRIPTION\_FLAG\_NOTIFY\_ON\_DELETE** | プロバイダーの削除通知をサブスクライブします。 |

`sessionKey`

セッションを一意に識別します。

### 解説

通知は、テンプレートに一致するプロバイダーに対してのみディスパッチされます。

テンプレートが **NULL の**場合は、すべてのプロバイダーと一致します。

**FWPM\_PROVIDER\_SUBSCRIPTION0** は、FWPM\_PROVIDER\_SUBSCRIPTIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_session0"} -->
## FWPM_SESSION0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_session0
- Summary: クライアント セッションに関連付けられている状態を格納します。

**FWPM\_SESSION0**構造体には、クライアント セッションに関連付けられている状態が格納されます。

### 構文

```cpp
typedef struct FWPM_SESSION0_ {
  GUID               sessionKey;
  FWPM_DISPLAY_DATA0 displayData;
  UINT32             flags;
  UINT32             txnWaitTimeoutInMSec;
  DWORD              processId;
  SID                *sid;
  wchar_t            *username;
  BOOL               kernelMode;
} FWPM_SESSION0;
```

### メンバー

`sessionKey`

セッションを一意に識別します。

[FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) の呼び出しでこのメンバーが 0 の場合、基本フィルター エンジン (BFE) によって GUID が生成されます。

`displayData`

セッションに人間が判読できる形式で注釈を付けることができます。

詳細については、「 [FWPM_DISPLAY_DATA0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwpm_display_data0) 」を参照してください。

`flags`

セッションの動作を制御するための設定。

| セッション フラグ | 意味 |
| --- | --- |
| - **FWPM\_SESSION\_FLAG\_DYNAMIC** | このフラグを設定すると、セッションの終了時にセッション中に追加されたすべてのオブジェクトが自動的に削除されます。 |
| - **FWPM\_SESSION\_FLAG\_RESERVED** | 予約済み。 |

`txnWaitTimeoutInMSec`

クライアントがトランザクションの開始を待機する時間 (ミリ秒)。

このメンバーが 0 の場合、BFE は既定のタイムアウトを使用します。

`processId`

クライアントのプロセス ID。

`sid`

クライアントの SID。

`username`

クライアントのユーザー名。

`kernelMode`

これがカーネル モード クライアントの場合は TRUE。

### 注釈

この構造体には、 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出してセッションを作成するときにクライアントによって提供される情報、または [FwpmSessionEnum0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsessionenum0) を呼び出してセッションを列挙するときにシステムから取得された情報が含まれます。

メンバー **processId**、 **sid**、 **username**、 **kernelMode** は、クライアントによって提供されません。 これらは BFE によって提供され、セッションを列挙するときに取得できます。

**FWPM\_SESSION0** は、FWPM\_SESSIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_session_enum_template0"} -->
## FWPM_SESSION_ENUM_TEMPLATE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_session_enum_template0
- Summary: セッションの列挙に使用されます。

**FWPM\_SESSION\_ENUM\_TEMPLATE0**構造体は、セッションの列挙に使用されます。

### 構文

```cpp
typedef struct FWPM_SESSION_ENUM_TEMPLATE0_ {
  UINT64 reserved;
} FWPM_SESSION_ENUM_TEMPLATE0;
```

### メンバー

`reserved`

システムで使用するために予約されています。

### 注釈

現在、列挙を制限する方法はありません。すべてのセッションが返されます。

**FWPM\_SESSION\_ENUM\_TEMPLATE0** は、FWPM\_SESSION\_ENUM\_TEMPLATEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer0"} -->
## FWPM_SUBLAYER0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer0
- Summary: サブレイヤーに関連付けられている状態を格納します。

**FWPM\_SUBLAYER0**構造体には、サブレイヤーに関連付けられている状態が格納されます。

### 構文

```cpp
typedef struct FWPM_SUBLAYER0_ {
  GUID               subLayerKey;
  FWPM_DISPLAY_DATA0 displayData;
  UINT32             flags;
  GUID               *providerKey;
  FWP_BYTE_BLOB      providerData;
  UINT16             weight;
} FWPM_SUBLAYER0;
```

### メンバー

`subLayerKey`

サブレイヤーを一意に識別します。 組み込みのサブレイヤーの一覧については、「 [サブレイヤー識別子のフィルター処理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/management-filtering-sublayer-identifiers) 」を参照してください。

[FWpmSubLayerAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsublayeradd0) の呼び出しで GUID がゼロ初期化されている場合、基本フィルター エンジン (BFE) によって生成されます。

`displayData`

サブレイヤーに人間が判読できる形式で注釈を付けることができます。 [FWPM_DISPLAY_DATA0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwpm_display_data0)構造が必要です。

`flags`

指定できる値

| サブレイヤー フラグ | 意味 |
| --- | --- |
| - **FWPM\_SUBLAYER\_FLAG\_PERSISTENT** | サブレイヤーが永続的になり、BFE の停止/開始間で存続します。 |

`providerKey`

このサブレイヤーを管理するプロバイダーを一意に識別します。

`providerData`

プロバイダーがオブジェクトと共に追加のコンテキスト情報を格納できるようにする、オプションのプロバイダー固有のデータを含む[FWP_BYTE_BLOB構造体。](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob)

`weight`

サブレイヤーの重み。

上位の重み付けサブレイヤーが最初に呼び出されます。

### 注釈

**FWPM\_SUBLAYER0** は、FWPM\_SUBLAYERの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_change0"} -->
## FWPM_SUBLAYER_CHANGE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_change0
- Summary: サブスクライバーにディスパッチされた変更通知。 (FWPM_SUBLAYER_CHANGE0)

**FWPM\_SUBLAYER\_CHANGE0**構造体は、サブスクライバーにディスパッチされる変更通知を指定します。

### 構文

```cpp
typedef struct FWPM_SUBLAYER_CHANGE0_ {
  FWPM_CHANGE_TYPE changeType;
  GUID             subLayerKey;
} FWPM_SUBLAYER_CHANGE0;
```

### メンバー

`changeType`

[FWPM_CHANGE_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ne-fwpmtypes-fwpm_change_type)で指定された変更の種類。

`subLayerKey`

変更されたサブレイヤーの GUID。

### 解説

**FWPM\_SUBLAYER\_CHANGE0** は、FWPM\_SUBLAYER\_CHANGEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_enum_template0"} -->
## FWPM_SUBLAYER_ENUM_TEMPLATE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_enum_template0
- Summary: サブレイヤーの列挙に使用されます。

**FWPM\_SUBLAYER\_ENUM\_TEMPLATE0**構造体は、サブレイヤーの列挙に使用されます。

### 構文

```cpp
typedef struct FWPM_SUBLAYER_ENUM_TEMPLATE0_ {
  GUID *providerKey;
} FWPM_SUBLAYER_ENUM_TEMPLATE0;
```

### メンバー

`providerKey`

このサブレイヤーに関連付けられているプロバイダーを一意に識別します。 この値が NULL 以外の場合は、 プロバイダーを指定するオプションのみが返されます。

### 解説

**FWPM\_SUBLAYER\_ENUM\_TEMPLATE0** は、FWPM\_SUBLAYER\_ENUM\_TEMPLATEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_subscription0"} -->
## FWPM_SUBLAYER_SUBSCRIPTION0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_subscription0
- Summary: 変更通知をサブスクライブするために使用されます。 (FWPM_SUBLAYER_SUBSCRIPTION0)

**FWPM\_SUBLAYER\_SUBSCRIPTION0**構造体は、変更通知をサブスクライブするために使用されます。

### 構文

```cpp
typedef struct FWPM_SUBLAYER_SUBSCRIPTION0_ {
  FWPM_SUBLAYER_ENUM_TEMPLATE0 *enumTemplate;
  UINT32                       flags;
  GUID                         sessionKey;
} FWPM_SUBLAYER_SUBSCRIPTION0;
```

### メンバー

`enumTemplate`

サブスクリプションを制限するための列挙テンプレート。

詳細については、「 [FWPM_SUBLAYER_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_enum_template0) 」を参照してください。

`flags`

次の値の組み合わせ。

| サブスクリプション フラグ | 意味 |
| --- | --- |
| - **FWPM\_SUBSCRIPTION\_FLAG\_NOTIFY\_ON\_ADD** | サブレイヤーの追加通知をサブスクライブします。 |
| - **FWPM\_SUBSCRIPTION\_FLAG\_NOTIFY\_ON\_DELETE** | サブレイヤーの削除通知をサブスクライブします。 |

`sessionKey`

このセッションを一意に識別します。

### 解説

通知は、テンプレートに一致するサブレイヤーに対してのみディスパッチされます。

テンプレートが **NULL の**場合は、すべてのサブレイヤーと一致します。

**FWPM\_SUBLAYER\_SUBSCRIPTION0** は、FWPM\_SUBLAYER\_SUBSCRIPTIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_system_ports0"} -->
## FWPM_SYSTEM_PORTS0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_system_ports0
- Summary: FWPM_SYSTEM_PORTS0構造体。

**FWPM\_SYSTEM\_PORTS0**構造体には、すべての種類のすべてのシステム ポートに関する情報が含まれています。

### 構文

```cpp
typedef struct FWPM_SYSTEM_PORTS0_ {
  UINT32                     numTypes;
  FWPM_SYSTEM_PORTS_BY_TYPE0 *types;
} FWPM_SYSTEM_PORTS0;
```

### メンバー

`numTypes`

配列内の型の数。

`types`

システム ポートの種類の配列を指定する [FWPM_SYSTEM_PORTS_BY_TYPE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_system_ports_by_type0) 構造体。

### 解説

**FWPM\_SYSTEM\_PORTS0** は、FWPM\_SYSTEM\_PORTSの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_system_ports_by_type0"} -->
## FWPM_SYSTEM_PORTS_BY_TYPE0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_system_ports_by_type0
- Summary: FWPM_SYSTEM_PORTS_BY_TYPE0構造体。

**FWPM\_SYSTEM\_PORTS\_BY\_TYPE0**構造体には、指定した型のシステム ポートに関する情報が含まれています。

### 構文

```cpp
typedef struct FWPM_SYSTEM_PORTS_BY_TYPE0_ {
  FWPM_SYSTEM_PORT_TYPE type;
  UINT32                numPorts;
  UINT16                *ports;
} FWPM_SYSTEM_PORTS_BY_TYPE0;
```

### メンバー

`type`

ポート [の](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ne-fwpmtypes-fwpm_system_port_type) 種類を指定するFWPM\_SYSTEM\_PORT\_TYPE列挙。

`numPorts`

指定した種類のポートの数。

`ports`

指定した種類の IP ポート番号の配列。

### 解説

**FWPM\_SYSTEM\_PORTS\_BY\_TYPE0** は、FWPM\_SYSTEM\_PORTS\_BY\_TYPEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_vswitch_event0"} -->
## FWPM_VSWITCH_EVENT0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_vswitch_event0
- Summary: vSwitch イベントに関する情報が含まれています。

**FWPM\_VSWITCH\_EVENT0**構造体には、vSwitch イベントに関する情報が含まれています。

### 構文

```cpp
typedef struct FWPM_VSWITCH_EVENT0_ {
  FWPM_VSWITCH_EVENT_TYPE eventType;
  wchar_t                 *vSwitchId;
  union {
    struct {
      ULONG  numvSwitchFilterExtensions;
      LPWSTR *vSwitchFilterExtensions;
    } positionInfo;
    struct {
      BOOL   inRequiredPosition;
      ULONG  numvSwitchFilterExtensions;
      LPWSTR *vSwitchFilterExtensions;
    } reorderInfo;
  };
} FWPM_VSWITCH_EVENT0;
```

### Members

`eventType`

型: [FWPM_VSWITCH_EVENT_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ne-fwpmtypes-fwpm_vswitch_event_type)

vSwitch イベントの種類。

`vSwitchId`

型: **wchar\_t\***

vSwitch を識別する GUID。

`positionInfo`

**eventType** が**FWPM\_VSWITCH\_EVENT\_FILTER\_ADD\_TO\_FILTER\_ENGINE\_NOT\_IN\_REQUIRED\_POSITION**されている場合に使用できます。

`positionInfo.numvSwitchFilterExtensions`

型: **ULONG**

vSwitch フィルター拡張機能の数。

`positionInfo.vSwitchFilterExtensions`

型: **LPWSTR\***

size\_is(numvSwitchFilterExtensions)

他の vSwitch 拡張機能を識別する文字列の配列。

`reorderInfo`

**eventType** が**FWPM\_VSWITCH\_EVENT\_FILTER\_ENGINE\_REORDER**されている場合に使用できます。

`reorderInfo.inRequiredPosition`

型: **BOOL**

True の 場合、フィルター エンジンは、コミットされたフィルターを正しく適用するために必要な位置にあります。それ以外の場合は false。

`reorderInfo.numvSwitchFilterExtensions`

型: **ULONG**

vSwitch フィルター拡張機能の数。

`reorderInfo.vSwitchFilterExtensions`

型: **LPWSTR\***

size\_is(numvSwitchFilterExtensions)

他の vSwitch 拡張機能を識別する文字列の配列。

### 注釈

名前のない共用体の場合は、switch\_is(eventType)、switch\_type(FWPM\_VSWITCH\_EVENT\_TYPE)。

**FWPM\_VSWITCH\_EVENT0** は、FWPM\_VSWITCH\_EVENTの特定の実装です。 詳細については、「WFP Version-Independent 名の [と Windows](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) の特定のバージョンを対象とする」を参照してください。

### Requirements

| Requirement | 価値 |
| --- | --- |
| **サポートされる最小クライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_vswitch_event_subscription0"} -->
## FWPM_VSWITCH_EVENT_SUBSCRIPTION0 (fwpmtypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_vswitch_event_subscription0
- Summary: vSwitch イベントに関する通知をサブスクライブするために使用される情報を格納します。

**FWPM\_VSWITCH\_EVENT\_SUBSCRIPTION0**構造体には、vSwitch イベントに関する通知のサブスクライブに使用される情報が格納されます。

### 構文

```cpp
typedef struct FWPM_VSWITCH_EVENT_SUBSCRIPTION0_ {
  UINT32 flags;
  GUID   sessionKey;
} FWPM_VSWITCH_EVENT_SUBSCRIPTION0;
```

### メンバー

`flags`

種類: **UINT32**

このメンバーは将来使用するために予約されています。

`sessionKey`

種類: **GUID**

サブスクリプションを作成したセッションを識別します。

### 注釈

**FWPM\_VSWITCH\_EVENT\_SUBSCRIPTION0** は、FWPM\_VSWITCH\_EVENT\_SUBSCRIPTIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmtypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu"} -->
## Fwpmu.h ヘッダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu

このヘッダーは、Windows フィルタリング プラットフォームで使用されます。 詳細については、以下を参照してください。

- [Windows フィルタリング プラットフォームの](https://learn.microsoft.com/ja-jp/windows/win32/api/_fwp/)

fwpmu.h には、次のプログラミング インターフェイスが含まれています。

### 関数

| - |
| --- |
| [FwpmCalloutAdd0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutadd0)新しい吹き出しオブジェクトをシステムに追加します。 |
| [FwpmCalloutCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutcreateenumhandle0)吹き出しオブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| FwpmCalloutDeleteById0 を する 吹き出しオブジェクトをシステムから削除します。 (FwpmCalloutDeleteById0) |
| FwpmCalloutDeleteByKey0 吹き出しオブジェクトをシステムから削除します。 (FwpmCalloutDeleteByKey0) |
| [FwpmCalloutDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutdestroyenumhandle0)FwpmCalloutCreateEnumHandle0 によって返されるハンドルを解放します。 |
| [FwpmCalloutEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutenum0)吹き出し列挙子から結果の次のページを返します。 |
| FwpmCalloutGetById0 を する 吹き出しオブジェクトを取得します。 (FwpmCalloutGetById0) |
| [FwpmCalloutGetByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutgetbykey0)吹き出しオブジェクトを取得します。 (FwpmCalloutGetByKey0) |
| FwpmCalloutGetSecurityInfoByKey0 を する 吹き出しオブジェクトのセキュリティ記述子のコピーを取得します。 |
| FwpmCalloutSetSecurityInfoByKey0 を する 吹き出しオブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmCalloutSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutsubscribechanges0)特定のコールアウトの変更に関する通知の配信を要求するために使用されます。 |
| [FwpmCalloutSubscriptionsGet0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutsubscriptionsget0)現在のすべての吹き出し変更通知サブスクリプションの配列を取得します。 |
| [FwpmCalloutUnsubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutunsubscribechanges0)吹き出しの変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。 |
| [FwpmConnectionCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectioncreateenumhandle0)接続オブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| [FwpmConnectionDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectiondestroyenumhandle0)FwpmConnectionCreateEnumHandle0 によって返されるハンドルを解放します。 |
| [FwpmConnectionEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionenum0)接続オブジェクト列挙子から結果の次のページを返します。 |
| [FwpmConnectionGetById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectiongetbyid0)接続オブジェクトを取得します。 |
| FwpmConnectionGetSecurityInfo0 を する 接続オブジェクト変更イベントのセキュリティ記述子のコピーを取得します。 |
| FwpmConnectionPolicyAdd0 を する 送信接続の表現型ルーティング ポリシーを構成できます。 |
| FwpmConnectionPolicyDeleteByKey0 を する FwpmConnectionPolicyAdd0 を呼び出したときに、FWPM\_PROVIDER\_CONTEXT::p roviderContextKey で指定された GUID で作成された接続ポリシーを削除します。 |
| FwpmConnectionSetSecurityInfo0 を する 接続オブジェクト変更イベントのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmConnectionSubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionsubscribe0)接続オブジェクトへの変更に関する通知の配信を要求するために使用されます。 |
| [FwpmConnectionSubscriptionsGet0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionsubscriptionsget0)現在のすべての接続オブジェクト変更通知サブスクリプションの配列を取得します。 |
| [FwpmConnectionUnsubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionunsubscribe0)接続オブジェクト変更イベント サブスクリプションを取り消し、通知の受信を停止するために使用されます。 |
| [FwpmDynamicKeywordSubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmdynamickeywordsubscribe0)特定の動的キーワード アドレス ([FW_DYNAMIC_KEYWORD_ADDRESS0](https://learn.microsoft.com/ja-jp/windows/win32/api/netfw/ns-netfw-fw_dynamic_keyword_address0)) オブジェクトへの変更に関する通知の配信を要求します。 |
| [FwpmDynamicKeywordUnsubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmdynamickeywordunsubscribe0)特定の動的キーワード アドレス ([FW_DYNAMIC_KEYWORD_ADDRESS0](https://learn.microsoft.com/ja-jp/windows/win32/api/netfw/ns-netfw-fw_dynamic_keyword_address0)) オブジェクトへの変更に関する通知の配信を取り消します。 |
| [FwpmEngineClose0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineclose0)フィルター エンジンへのセッションを閉じます。 |
| [FwpmEngineGetOption0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmenginegetoption0)フィルター エンジン オプションを取得します。 |
| [FwpmEngineGetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmenginegetsecurityinfo0)フィルター エンジンのセキュリティ記述子のコピーを取得します。 |
| [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineopen0)フィルター エンジンへのセッションを開きます。 |
| FwpmEngineSetOption0 を する フィルター エンジンの設定を変更します。 |
| [FwpmEngineSetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmenginesetsecurityinfo0)フィルター エンジンのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| FwpmFilterAdd0 を する 新しいフィルター オブジェクトをシステムに追加します。 |
| [FwpmFilterCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltercreateenumhandle0)フィルター オブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| [FwpmFilterDeleteById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterdeletebyid0)システムからフィルター オブジェクトを削除します。 (FwpmFilterDeleteById0) |
| FwpmFilterDeleteByKey0 を する システムからフィルター オブジェクトを削除します。 (FwpmFilterDeleteByKey0) |
| [FwpmFilterDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterdestroyenumhandle0)FwpmFilterCreateEnumHandle0 によって返されるハンドルを解放します。 (FwpmFilterDestroyEnumHandle0) |
| [FwpmFilterEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterenum0)フィルター列挙子から結果の次のページを返します。 |
| FwpmFilterGetById0 を する フィルター オブジェクトを取得します。 (FwpmFilterGetById0) |
| FwpmFilterGetByKey0 を する フィルター オブジェクトを取得します。 (FwpmFilterGetByKey0) |
| [FwpmFilterGetSecurityInfoByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltergetsecurityinfobykey0)フィルター オブジェクトのセキュリティ記述子のコピーを取得します。 |
| [FwpmFilterSetSecurityInfoByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltersetsecurityinfobykey0)フィルター オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmFilterSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltersubscribechanges0)特定のフィルターの変更に関する通知の配信を要求するために使用されます。 |
| [FwpmFilterSubscriptionsGet0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltersubscriptionsget0)現在のすべてのフィルター変更通知サブスクリプションの配列を取得します。 |
| [FwpmFilterUnsubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterunsubscribechanges0)フィルター変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。 |
| [FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfreememory0)Windows フィルタリング プラットフォーム (WFP) 関数によって割り当てられたメモリ リソースを解放するために使用されます。 |
| FwpmGetAppIdFromFileName0 を する ファイル名からアプリケーション識別子を取得します。 |
| [FwpmIPsecTunnelAdd0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd0)新しいインターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムに追加します。 (FwpmIpsecTunnelAdd0) |
| [FwpmIPsecTunnelAdd1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd1)新しいインターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムに追加します。 (FwpmIpsecTunnelAdd1) |
| [FwpmIPsecTunnelAdd2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd2)新しいインターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムに追加します。 (FwpmIPsecTunnelAdd2) |
| [FwpmIPsecTunnelAdd3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd3)新しいインターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムに追加します。 |
| [FwpmIPsecTunnelDeleteByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneldeletebykey0)インターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムから削除します。 |
| [FwpmLayerCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayercreateenumhandle0)レイヤー オブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| [FwpmLayerDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayerdestroyenumhandle0)FwpmFilterCreateEnumHandle0 によって返されるハンドルを解放します。 (FwpmLayerDestroyEnumHandle0) |
| [FwpmLayerEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayerenum0)レイヤー列挙子から結果の次のページを返します。 |
| [FwpmLayerGetById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayergetbyid0)レイヤー オブジェクトを取得します。 (FwpmLayerGetById0) |
| [FwpmLayerGetByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayergetbykey0)レイヤー オブジェクトを取得します。 (FwpmLayerGetByKey0) |
| [FwpmLayerGetSecurityInfoByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayergetsecurityinfobykey0)レイヤー オブジェクトのセキュリティ記述子のコピーを取得します。 |
| FwpmLayerSetSecurityInfoByKey0 を する レイヤー オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmNetEventCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventcreateenumhandle0)ネットワーク イベントのセットを列挙するために使用するハンドルを作成します。 |
| [FwpmNetEventDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventdestroyenumhandle0)FwpmNetEventCreateEnumHandle0 によって返されるハンドルを解放します。 |
| [FwpmNetEventEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum0)ネットワーク イベント列挙子から結果の次のページを返します。 (FwpmNetEventEnum0) |
| [FwpmNetEventEnum1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum1)ネットワーク イベント列挙子から結果の次のページを返します。 (FwpmNetEventEnum1) |
| [FwpmNetEventEnum2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum2)ネットワーク イベント列挙子から結果の次のページを返します。 (FwpmNetEventEnum2) |
| [FwpmNetEventEnum3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum3)ネットワーク イベント列挙子から結果の次のページを返します。 (FwpmNetEventEnum3) |
| [FwpmNetEventEnum4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum4)ネットワーク イベント列挙子から結果の次のページを取得します。 |
| [FwpmNetEventEnum5](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum5)ネットワーク イベント列挙子から結果の次のページを取得します。 |
| FwpmNetEventsGetSecurityInfo0 を する FwpmNetEventsGetSecurityInfo0 関数は、ネットワーク イベント オブジェクトのセキュリティ記述子のコピーを取得します。 |
| FwpmNetEventsSetSecurityInfo0 を する ネットワーク イベント オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmNetEventSubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe0)特定のネット イベントに関する通知の配信を要求するために使用されます。 (FwpmNetEventSubscribe0) |
| [FwpmNetEventSubscribe1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe1)特定のネット イベントに関する通知の配信を要求するために使用されます。 (FwpmNetEventSubscribe1) |
| FwpmNetEventSubscribe2 を する 特定のネット イベントに関する通知の配信を要求するために使用されます。 (FwpmNetEventSubscribe2) |
| [FwpmNetEventSubscribe3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe3)特定のネット イベントに関する通知の配信を要求するために使用されます。 |
| [FwpmNetEventSubscribe4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe4)特定のネット イベントに関する通知の配信を要求するために使用されます。 |
| FwpmNetEventSubscriptionsGet0 を する 現在のすべてのネット イベント通知サブスクリプションの配列を取得します。 |
| [FwpmNetEventUnsubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventunsubscribe0)ネット イベント サブスクリプションを取り消し、通知の受信を停止するために使用されます。 |
| FwpmProviderAdd0 を する 新しいプロバイダーをシステムに追加します。 |
| FwpmProviderContextAdd0 を する 新しいプロバイダー コンテキストをシステムに追加します。 (FwpmProviderContextAdd0) |
| [FwpmProviderContextAdd1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd1)新しいプロバイダー コンテキストをシステムに追加します。 (FwpmProviderContextAdd1) |
| [FwpmProviderContextAdd2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd2)新しいプロバイダー コンテキストをシステムに追加します。 (FwpmProviderContextAdd2) |
| [FwpmProviderContextAdd3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd3)新しいプロバイダー コンテキストをシステムに追加します。 |
| [FwpmProviderContextCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextcreateenumhandle0)プロバイダー コンテキストのセットを列挙するために使用するハンドルを作成します。 |
| [FwpmProviderContextDeleteById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextdeletebyid0)システムからプロバイダー コンテキストを削除します。 |
| [FwpmProviderContextDeleteByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextdeletebykey0)システムからプロバイダー コンテキストを削除します。 |
| [FwpmProviderContextDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextdestroyenumhandle0)FwpmProviderContextCreateEnumHandle0 によって返されるハンドルを解放します。 |
| [FwpmProviderContextEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum0)プロバイダー コンテキスト列挙子から結果の次のページを返します。 (FwpmProviderContextEnum0) |
| [FwpmProviderContextEnum1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum1)プロバイダー コンテキスト列挙子から結果の次のページを返します。 (FwpmProviderContextEnum1) |
| FwpmProviderContextEnum2 を する プロバイダー コンテキスト列挙子から結果の次のページを返します。 (FwpmProviderContextEnum2) |
| FwpmProviderContextEnum3 を する プロバイダー コンテキスト列挙子から結果の次のページを返します。 |
| [FwpmProviderContextGetById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid0)プロバイダー コンテキストを取得します。 (FwpmProviderContextGetById0) |
| [FwpmProviderContextGetById1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid1)プロバイダー コンテキストを取得します。 (FwpmProviderContextGetById1) |
| FwpmProviderContextGetById2 の プロバイダー コンテキストを取得します。 (FwpmProviderContextGetById2) |
| [FwpmProviderContextGetById3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid3)プロバイダー コンテキストを取得します。 |
| [FwpmProviderContextGetByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey0)プロバイダー コンテキストを取得します。 (FwpmProviderContextGetByKey0) |
| [FwpmProviderContextGetByKey1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey1)プロバイダー コンテキストを取得します。 (FwpmProviderContextGetByKey1) |
| [FwpmProviderContextGetByKey2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey2)プロバイダー コンテキストを取得します。 (FwpmProviderContextGetByKey2) |
| FwpmProviderContextGetByKey3 を する プロバイダー コンテキストを取得します。 |
| FwpmProviderContextGetSecurityInfoByKey0 を する プロバイダー コンテキスト オブジェクトのセキュリティ記述子のコピーを取得します。 |
| FwpmProviderContextSetSecurityInfoByKey0 の プロバイダー コンテキスト オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmProviderContextSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextsubscribechanges0)特定のプロバイダー コンテキストでの変更に関する通知の配信を要求するために使用されます。 |
| [FwpmProviderContextSubscriptionsGet0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextsubscriptionsget0)現在のすべてのプロバイダー コンテキスト変更通知サブスクリプションの配列を取得します。 |
| [FwpmProviderContextUnsubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextunsubscribechanges0)プロバイダー コンテキスト変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。 |
| [FwpmProviderCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercreateenumhandle0)プロバイダーのセットを列挙するために使用するハンドルを作成します。 |
| FwpmProviderDeleteByKey0 を する システムからプロバイダーを削除します。 |
| [FwpmProviderDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmproviderdestroyenumhandle0)FwpmProviderCreateEnumHandle0 によって返されるハンドルを解放します。 |
| FwpmProviderEnum0 を する プロバイダー列挙子から結果の次のページを返します。 |
| FwpmProviderGetByKey0 を する プロバイダーを取得します。 |
| FwpmProviderGetSecurityInfoByKey0 を する プロバイダー オブジェクトのセキュリティ記述子のコピーを取得します。 |
| [FwpmProviderSetSecurityInfoByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidersetsecurityinfobykey0)プロバイダー オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmProviderSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidersubscribechanges0)特定のプロバイダーの変更に関する通知の配信を要求するために使用されます。 |
| [FwpmProviderSubscriptionsGet0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidersubscriptionsget0)現在のすべてのプロバイダー変更通知サブスクリプションの配列を取得します。 |
| FwpmProviderUnsubscribeChanges0 を する プロバイダー変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。 |
| [FwpmSessionCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsessioncreateenumhandle0)セッション オブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| [FwpmSessionDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsessiondestroyenumhandle0)FwpmSessionCreateEnumHandle0 によって返されるハンドルを解放します。 |
| [FwpmSessionEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsessionenum0)セッション列挙子から結果の次のページを返します。 |
| FwpmSubLayerAdd0 を する 新しいサブレイヤーをシステムに追加します。 |
| [FwpmSubLayerCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayercreateenumhandle0)サブレイヤーのセットを列挙するために使用するハンドルを作成します。 |
| [FwpmSubLayerDeleteByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayerdeletebykey0)キーを使用してシステムからサブレイヤーを削除します。 |
| [FwpmSubLayerDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayerdestroyenumhandle0)FwpmSubLayerCreateEnumHandle0 によって返されるハンドルを解放します。 |
| [FwpmSubLayerEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayerenum0)サブレイヤー列挙子から結果の次のページを返します。 |
| [FwpmSubLayerGetByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayergetbykey0)サブレイヤーをキーで取得します。 |
| [FwpmSubLayerGetSecurityInfoByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayergetsecurityinfobykey0)サブレイヤーのセキュリティ記述子のコピーを取得します。 |
| FwpmSubLayerSetSecurityInfoByKey0 を する サブレイヤーのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmSubLayerSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayersubscribechanges0)特定のサブレイヤーの変更に関する通知の配信を要求するために使用されます。 |
| [FwpmSubLayerSubscriptionsGet0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayersubscriptionsget0)現在のすべてのサブレイヤー変更通知サブスクリプションの配列を取得します。 |
| FwpmSubLayerUnsubscribeChanges0 を する サブレイヤーの変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。 |
| FwpmSystemPortsGet0 を する すべてのシステム ポートの種類の配列を取得します。 |
| [FwpmSystemPortsSubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsystemportssubscribe0)特定のシステム ポートに関する通知の配信を要求するために使用されます。 |
| [FwpmSystemPortsUnsubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsystemportsunsubscribe0)システム ポート サブスクリプションを取り消し、通知の受信を停止するために使用されます。 |
| FwpmTransactionAbort0 を する 現在のセッション内の現在のトランザクションを中止およびロールバックします。 |
| [FwpmTransactionBegin0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmtransactionbegin0)現在のセッション内で明示的なトランザクションを開始します。 |
| [FwpmTransactionCommit0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmtransactioncommit0)現在のセッション内の現在のトランザクションをコミットします。 |
| [FwpmvSwitchEventsGetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmvswitcheventsgetsecurityinfo0)vSwitch イベントのセキュリティ記述子のコピーを取得します。 |
| FwpmvSwitchEventsSetSecurityInfo0 の vSwitch イベントのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [FwpmvSwitchEventSubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmvswitcheventsubscribe0)特定の vSwitch イベントに関する通知の配信を要求するために使用されます。 |
| FwpmvSwitchEventUnsubscribe0 を する vSwitch イベント サブスクリプションを取り消し、通知の受信を停止するために使用されます。 |
| [IkeextGetStatistics0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextgetstatistics0)インターネット キー交換 (IKE) と認証済みインターネット プロトコル (AuthIP) の統計情報を取得します。 (IkeextGetStatistics0) |
| [IkeextGetStatistics1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextgetstatistics1)インターネット キー交換 (IKE) と認証済みインターネット プロトコル (AuthIP) の統計情報を取得します。 (IkeextGetStatistics1) |
| [IkeextSaCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsacreateenumhandle0)インターネット キー Exchange (IKE) オブジェクトと認証済みインターネット プロトコル (AuthIP) セキュリティ アソシエーション (SA) オブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| [IkeextSaDbGetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsadbgetsecurityinfo0)IkeextSaDbGetSecurityInfo0 関数は、セキュリティ アソシエーション (SA) データベースのセキュリティ記述子のコピーを取得します。 |
| [IkeextSaDbSetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsadbsetsecurityinfo0)IkeextSaDbSetSecurityInfo0 関数は、IKE/AuthIP セキュリティ アソシエーション データベースのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [IkeextSaDeleteById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsadeletebyid0)IkeextSaDeleteById0 関数は、データベースからセキュリティ アソシエーション (SA) を削除します。 |
| [IkeextSaDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsadestroyenumhandle0)IkeextSaCreateEnumHandle0 によって返されるハンドルを解放します。 |
| [IkeextSaEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsaenum0)IKE/AuthIP セキュリティ アソシエーション (SA) 列挙子からの結果の次のページを返します。 (IkeextSaEnum0) |
| [IkeextSaEnum1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsaenum1)IKE/AuthIP セキュリティ アソシエーション (SA) 列挙子からの結果の次のページを返します。 (IkeextSaEnum1) |
| [IkeextSaEnum2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsaenum2)IKE/AuthIP セキュリティ アソシエーション (SA) 列挙子からの結果の次のページを返します。 (IkeextSaEnum2) |
| [IkeextSaGetById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsagetbyid0)データベースから IKE/AuthIP セキュリティ アソシエーション (SA) を取得します。 (IkeextSaGetById0) |
| [IkeextSaGetById1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsagetbyid1)データベースから IKE/AuthIP セキュリティ アソシエーション (SA) を取得します。 (IkeextSaGetById1) |
| [IkeextSaGetById2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsagetbyid2)データベースから IKE/AuthIP セキュリティ アソシエーション (SA) を取得します。 (IkeextSaGetById2) |
| [IPsecDospGetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecdospgetsecurityinfo0)IPsec DoS Protection データベースのセキュリティ記述子のコピーを取得します。 |
| IPsecDospGetStatistics0 を する IPsecDospGetStatistics0 関数は、インターネット プロトコル セキュリティ (IPsec) DoS Protection の統計情報を取得します。 |
| [IPsecDospSetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecdospsetsecurityinfo0)IPsecDospSetSecurityInfo0 関数は、IPsec DoS Protection データベースのセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| [IPsecDospStateCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecdospstatecreateenumhandle0)IPsec DoS Protection オブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| [IPsecDospStateDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecdospstatedestroyenumhandle0)IPsecDospStateCreateEnumHandle0 によって返されるハンドルを解放します。 |
| [IPsecDospStateEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecdospstateenum0)IPsec DoS Protection 状態列挙子から結果の次のページを返します。 各 IPsec DoS Protection 状態エントリは、IPsec DoS Protection 認証チェックに正常に合格したフローに対応します。 |
| [IPsecGetStatistics0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecgetstatistics0)インターネット プロトコル セキュリティ (IPsec) の統計情報を取得します。 (IPsecGetStatistics0) |
| IPsecGetStatistics1 の インターネット プロトコル セキュリティ (IPsec) の統計情報を取得します。 (IPsecGetStatistics1) |
| [IPsecKeyManagerAddAndRegister0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanageraddandregister0)信頼された中継エージェント (TIA) を IPsec に登録します。 |
| [IPsecKeyManagerGetSecurityInfoByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanagergetsecurityinfobykey0)キー マネージャーへのアクセスを制御するセキュリティ記述子のコピーを取得します。 |
| [IPsecKeyManagerSetSecurityInfoByKey0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanagersetsecurityinfobykey0)キー マネージャーへのアクセスを制御するセキュリティ記述子に指定されたセキュリティ情報を設定します。 |
| IPsecKeyManagersGet0 を する 現在の信頼された仲介エージェント (TIA) の一覧を返します。 |
| [IPsecKeyManagerUnregisterAndDelete0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanagerunregisteranddelete0)以前に IPsec に登録されていた信頼された仲介エージェント (TIA) の登録を解除します。 |
| IPsecSaContextAddInbound0 の IPsecSaContextAddInbound0 関数は、既存の SA コンテキストに受信 IPsec セキュリティ アソシエーション (SA) バンドルを追加します。注 IPsecSaContextAddInbound0 は、Windows Vista で使用される IPsecSaContextAddInbound の特定の実装です。 |
| [IPsecSaContextAddInbound1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextaddinbound1)IPsecSaContextAddInbound1 関数は、既存の SA コンテキストに受信 IPsec セキュリティ アソシエーション (SA) バンドルを追加します。IPsecSaContextAddInbound1 は、Windows 7 以降で使用される IPsecSaContextAddInbound の特定の実装です。 |
| [IPsecSaContextAddOutbound0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextaddoutbound0)IPsecSaContextAddOutbound0 関数は、既存の SA コンテキストに送信 IPsec セキュリティ アソシエーション (SA) バンドルを追加します。注 IPsecSaContextAddOutbound0 は、Windows Vista で使用される IPsecSaContextAddOutbound の特定の実装です。 |
| IPsecSaContextAddOutbound1 の IPsecSaContextAddOutbound1 関数は、既存の SA コンテキストに送信 IPsec セキュリティ アソシエーション (SA) バンドルを追加します。注 IPsecSaContextAddOutbound1 は、Windows 7 以降で使用される IPsecSaContextAddOutbound の特定の実装です。 |
| [IPsecSaContextCreate0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextcreate0)IPsec セキュリティ アソシエーション (SA) コンテキストを作成します。 (IPsecSaContextCreate0) |
| [IPsecSaContextCreate1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextcreate1)IPsec セキュリティ アソシエーション (SA) コンテキストを作成します。 (IPsecSaContextCreate1) |
| [IPsecSaContextCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextcreateenumhandle0)IPsec セキュリティ アソシエーション (SA) コンテキスト オブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| [IPsecSaContextDeleteById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextdeletebyid0)IPsec セキュリティ アソシエーション (SA) コンテキストを削除します。 |
| [IPsecSaContextDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextdestroyenumhandle0)IPsecSaContextCreateEnumHandle0 によって返されるハンドルを解放します。 |
| IPsecSaContextEnum0 の IPsec セキュリティ アソシエーション (SA) コンテキスト列挙子から結果の次のページを返します。 (IPsecSaContextEnum0) |
| [IPsecSaContextEnum1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextenum1)IPsec セキュリティ アソシエーション (SA) コンテキスト列挙子から結果の次のページを返します。 (IPsecSaContextEnum1) |
| IPsecSaContextExpire0 の IPsec セキュリティ アソシエーション (SA) コンテキストの有効期限が切れる必要があることを示します。 |
| [IPsecSaContextGetById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextgetbyid0)IPsec セキュリティ アソシエーション (SA) コンテキストを取得します。 (IPsecSaContextGetById0) |
| [IPsecSaContextGetById1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextgetbyid1)IPsec セキュリティ アソシエーション (SA) コンテキストを取得します。 (IPsecSaContextGetById1) |
| IPsecSaContextGetSpi0 の セキュリティ アソシエーション (SA) コンテキストのセキュリティ パラメーター インデックス (SPI) を取得します。 (IPsecSaContextGetSpi0) |
| [IPsecSaContextGetSpi1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextgetspi1)セキュリティ アソシエーション (SA) コンテキストのセキュリティ パラメーター インデックス (SPI) を取得します。 (IPsecSaContextGetSpi1) |
| IPsecSaContextSetSpi0 の セキュリティ アソシエーション (SA) コンテキストのセキュリティ パラメーター インデックス (SPI) を設定します。 |
| IPsecSaContextSubscribe0 の 特定の IPsec セキュリティ アソシエーション (SA) コンテキストに関する通知の配信を要求するために使用されます。 |
| [IPsecSaContextSubscriptionsGet0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextsubscriptionsget0)現在のすべての IPsec セキュリティ アソシエーション (SA) 変更通知サブスクリプションの配列を取得します。 |
| IPsecSaContextUnsubscribe0 の IPsec セキュリティ アソシエーション (SA) の変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。 |
| IPsecSaContextUpdate0 の IPsec セキュリティ アソシエーション (SA) コンテキストを更新します。 |
| [IPsecSaCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacreateenumhandle0)インターネット プロトコル セキュリティ (IPsec) セキュリティ アソシエーション (SA) オブジェクトのセットを列挙するために使用するハンドルを作成します。 |
| IPsecSaDbGetSecurityInfo0 の IPsec セキュリティ アソシエーション (SA) データベースのセキュリティ記述子のコピーを取得します。 |
| IPsecSaDbSetSecurityInfo0 の IPsec セキュリティ アソシエーション データベースのセキュリティ記述子に、指定されたセキュリティ情報を設定します。 |
| [IPsecSaDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsadestroyenumhandle0)IPsecSaCreateEnumHandle0 によって返されるハンドルを解放します。 |
| IPsecSaEnum0 を する IPsec セキュリティ アソシエーション (SA) 列挙子から結果の次のページを返します。 (IPsecSaEnum0) |
| IPsecSaEnum1 を する IPsec セキュリティ アソシエーション (SA) 列挙子から結果の次のページを返します。 (IPsecSaEnum1) |

### コールバック関数

| - |
| --- |
| [FWPM_CALLOUT_CHANGE_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_callout_change_callback0)吹き出し変更通知プロセスにカスタム動作を追加するために使用されます。 |
| [FWPM_CONNECTION_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_connection_callback0)接続オブジェクトのサブスクリプション プロセスにカスタム動作を追加するために使用されます。 |
| [FWPM_DYNAMIC_KEYWORD_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_dynamic_keyword_callback0)動的キーワード アドレス ([FW_DYNAMIC_KEYWORD_ADDRESS0](https://learn.microsoft.com/ja-jp/windows/win32/api/netfw/ns-netfw-fw_dynamic_keyword_address0)) オブジェクトへの変更に関する通知を使用して呼び出される、実装するコールバック関数。 |
| [FWPM_FILTER_CHANGE_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_filter_change_callback0)フィルター変更通知プロセスにカスタム動作を追加するために使用されます。 |
| [FWPM_NET_EVENT_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback0)Net イベント サブスクリプション プロセスにカスタム動作を追加するために使用されます。 (FWPM\_NET\_EVENT\_CALLBACK0) |
| [FWPM_NET_EVENT_CALLBACK1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback1)Net イベント サブスクリプション プロセスにカスタム動作を追加するために使用されます。 (FWPM\_NET\_EVENT\_CALLBACK1) |
| [FWPM_NET_EVENT_CALLBACK2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback2)Net イベント サブスクリプション プロセスにカスタム動作を追加するために使用されます。 (FWPM\_NET\_EVENT\_CALLBACK2) |
| [FWPM_NET_EVENT_CALLBACK3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback3)Net イベント サブスクリプション プロセスにカスタム動作を追加するためのコールバック関数。 |
| [FWPM_NET_EVENT_CALLBACK4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback4)Net イベント サブスクリプション プロセスにカスタム動作を追加するためのコールバック関数。 |
| [FWPM_PROVIDER_CHANGE_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_provider_change_callback0)プロバイダー変更通知プロセスにカスタム動作を追加します。 |
| [FWPM_PROVIDER_CONTEXT_CHANGE_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_provider_context_change_callback0)プロバイダー コンテキスト変更通知プロセスにカスタム動作を追加するために使用されます。 |
| [FWPM_SUBLAYER_CHANGE_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_sublayer_change_callback0)サブレイヤー変更通知プロセスにカスタム動作を追加するために使用されます。 |
| [FWPM_SYSTEM_PORTS_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_system_ports_callback0)カスタム動作をシステム ポート サブスクリプション プロセスに追加するために使用されます。 |
| [FWPM_VSWITCH_EVENT_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_vswitch_event_callback0)vSwitch イベント サブスクリプション プロセスにカスタム動作を追加するために使用されます。 |
| [IPSEC_KEY_MANAGER_DICTATE_KEY0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-ipsec_key_manager_dictate_key0)トラステッド 中継エージェント (TIA) によって使用され、ネゴシエートされる SA のキーを指定します。 |
| [IPSEC_KEY_MANAGER_KEY_DICTATION_CHECK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-ipsec_key_manager_key_dictation_check0)信頼された仲介エージェント (TIA) がネゴシエートされる SA のキーを指示するかどうかを示します。 |
| [IPSEC_KEY_MANAGER_NOTIFY_KEY0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-ipsec_key_manager_notify_key0)ネゴシエートされている SA のキーを信頼された仲介エージェント (TIA) に通知するために使用されます。 |
| [IPSEC_SA_CONTEXT_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-ipsec_sa_context_callback0)IPsec セキュリティ アソシエーション (SA) コンテキスト サブスクリプション プロセスにカスタム動作を追加するために使用されます。 |

### 構造

| - |
| --- |
| [IPSEC_KEY_MANAGER_CALLBACKS0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/ns-fwpmu-ipsec_key_manager_callbacks0)SA ネゴシエーションのさまざまな段階で IPsec によって呼び出されるコールバックのセットを指定します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-fwpm_callout_change_callback0"} -->
## FWPM_CALLOUT_CHANGE_CALLBACK0 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_callout_change_callback0
- Summary: 吹き出し変更通知プロセスにカスタム動作を追加するために使用されます。

**FWPM\_CALLOUT\_CHANGE\_CALLBACK0**関数は、吹き出し変更通知プロセスにカスタム動作を追加するために使用されます。

### 構文

```cpp
FWPM_CALLOUT_CHANGE_CALLBACK0 FwpmCalloutChangeCallback0;

void FwpmCalloutChangeCallback0(
  [in] void *context,
  [in] const FWPM_CALLOUT_CHANGE0 *change
)
{...}
```

### パラメーター

`[in] context`

型: **void\***

省略可能なコンテキスト ポインター。 [これには、FwpmCalloutSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmcalloutsubscribechanges0) 関数の *context* パラメーターの値が含まれています。

`[in] change`

種類: [FWPM_CALLOUT_CHANGE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_change0)\*

変更通知情報。

### 戻り値

なし

### 解説

[FwpmCalloutSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmcalloutsubscribechanges0) を呼び出して、このコールバック関数を登録します。

**FWPM\_CALLOUT\_CHANGE\_CALLBACK0** は、FWPM\_CALLOUT\_CHANGE\_CALLBACKの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-fwpm_connection_callback0"} -->
## FWPM_CONNECTION_CALLBACK0 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_connection_callback0
- Summary: 接続オブジェクトのサブスクリプション プロセスにカスタム動作を追加するために使用されます。

**FWPM\_CONNECTION\_CALLBACK0**関数は、接続オブジェクト サブスクリプション プロセスにカスタム動作を追加するために使用されます。

### 構文

```cpp
FWPM_CONNECTION_CALLBACK0 FwpmConnectionCallback0;

void FwpmConnectionCallback0(
  [in, out] void *context,
  [in]      FWPM_CONNECTION_EVENT_TYPE eventType,
  [in]      const FWPM_CONNECTION0 *connection
)
{...}
```

### パラメーター

`[in, out] context`

型: **void\***

省略可能なコンテキスト ポインター。 [これには、FwpmConnectionSubscribe0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmconnectionsubscribe0) 関数の *context* パラメーターの値が含まれています。

`[in] eventType`

種類: [FWPM_CONNECTION_EVENT_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ne-fwpmtypes-fwpm_connection_event_type)

接続オブジェクト変更イベントの種類。

`[in] connection`

種類: [FWPM_CONNECTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_connection0)\*

接続オブジェクトの変更情報。

### 戻り値

なし

### 解説

[FwpmConnectionSubscribe0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmconnectionsubscribe0) を呼び出して、このコールバック関数を登録します。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-fwpm_dynamic_keyword_callback0"} -->
## FWPM_DYNAMIC_KEYWORD_CALLBACK0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_dynamic_keyword_callback0
- Summary: 動的なキーワード (keyword) アドレス ([FW_DYNAMIC_KEYWORD_ADDRESS0](/windows/win32/api/netfw/ns-netfw-fw_dynamic_keyword_address0)) オブジェクトへの変更に関する通知を使用して呼び出されるコールバック関数。

動的なキーワード (keyword) アドレス ([FW_DYNAMIC_KEYWORD_ADDRESS0](https://learn.microsoft.com/ja-jp/windows/win32/api/netfw/ns-netfw-fw_dynamic_keyword_address0)) オブジェクトへの変更に関する通知で呼び出される、実装するコールバック関数。 [「FwpmDynamicKeywordSubscribe0」を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmdynamickeywordsubscribe0)参照してください。

詳細とコード例については、「 [Firewall 動的キーワード](https://learn.microsoft.com/ja-jp/windows/win32/ics/firewall-dynamic-keywords)」を参照してください。

### 構文

```cpp
FWPM_DYNAMIC_KEYWORD_CALLBACK0 FwpmDynamicKeywordCallback0;

void FwpmDynamicKeywordCallback0(
  void *notification,
  void *context
)
{...}
```

### パラメーター

`notification`

型: **void\*** \_In\_opt\_

使用されていません。

`context`

型: **void\*** \_In\_opt\_

*コンテキスト*引数として [FwpmDynamicKeywordSubscribe0 に](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmdynamickeywordsubscribe0)渡す値。

### 戻り値

なし

### 必要条件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 10 ビルド 20348 |
| **サポートされている最小のサーバー** | Windows 10 ビルド 20348 |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-fwpm_filter_change_callback0"} -->
## FWPM_FILTER_CHANGE_CALLBACK0 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_filter_change_callback0
- Summary: フィルター変更通知プロセスにカスタム動作を追加するために使用されます。

**FWPM\_FILTER\_CHANGE\_CALLBACK0** 関数は、フィルター変更通知プロセスにカスタム動作を追加するために使用されます。

### 構文

```cpp
FWPM_FILTER_CHANGE_CALLBACK0 FwpmFilterChangeCallback0;

void FwpmFilterChangeCallback0(
  [in] void *context,
  [in] const FWPM_FILTER_CHANGE0 *change
)
{...}
```

### パラメーター

`[in] context`

型: **void\***

省略可能なコンテキスト ポインター。 これには、[FwpmFilterSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfiltersubscribechanges0) 関数に渡される *コンテキスト* パラメーターの値が含まれます。

`[in] change`

型: [FWPM_FILTER_CHANGE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_change0)\*

変更通知情報。

### 戻り値

何一つ

### 備考

FwpmFilterSubscribeChanges0  を呼び出して、このコールバック関数を登録します。

**FWPM\_FILTER\_CHANGE\_CALLBACK0** は、FWPM\_FILTER\_CHANGE\_CALLBACKの特定の実装です。 詳細については、「WFP Version-Independent 名の [と Windows](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) の特定のバージョンを対象とする」を参照してください。

### 必要条件

| 要件 | 価値 |
| --- | --- |
| **サポートされる最小クライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされる最小サーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| ターゲット プラットフォーム の | ウィンドウズ |
| **ヘッダー** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback0"} -->
## FWPM_NET_EVENT_CALLBACK0 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback0
- Summary: net イベント サブスクリプション プロセスにカスタム動作を追加するために使用されます。 (FWPM_NET_EVENT_CALLBACK0)

**FWPM\_NET\_EVENT\_CALLBACK0**関数は、net イベント サブスクリプション プロセスにカスタム動作を追加するために使用されます。
**注** **FWPM\_NET\_EVENT\_CALLBACK0** は、Windows 7 で使用されるFWPM\_NET\_EVENT\_CALLBACKの具体的な実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 8では、[FWPM_NET_EVENT_CALLBACK1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-fwpm_net_event_callback1)を使用できます。
### 構文

```cpp
FWPM_NET_EVENT_CALLBACK0 FwpmNetEventCallback0;

void FwpmNetEventCallback0(
  [in, out] void *context,
  [in]      const FWPM_NET_EVENT1 *event
)
{...}
```

### パラメーター

`[in, out] context`

型: **void\***

省略可能なコンテキスト ポインター。 [これには、FwpmNetEventSubscribe0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe0) 関数の *context* パラメーターの値が含まれています。

`[in] event`

種類: [FWPM_NET_EVENT1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event1)\*

net イベント情報。

### 戻り値

なし

### 解説

[FwpmNetEventSubscribe0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe0) を呼び出して、このコールバック関数を登録します。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback1"} -->
## FWPM_NET_EVENT_CALLBACK1 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback1
- Summary: Net イベント サブスクリプション プロセスにカスタム動作を追加するために使用されます。 (FWPM_NET_EVENT_CALLBACK1)

**FWPM\_NET\_EVENT\_CALLBACK1**関数は、net イベント サブスクリプション プロセスにカスタム動作を追加するために使用されます。
**FWPM\_NET\_EVENT\_CALLBACK1**は、Windows 8 以降で使用されるFWPM\_NET\_EVENT\_CALLBACKの特定の実装であることに**注意**してください。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合は、 [FWPM_NET_EVENT_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback0) を使用できます。
### 構文

```cpp
FWPM_NET_EVENT_CALLBACK1 FwpmNetEventCallback1;

void FwpmNetEventCallback1(
  [in, out] void *context,
  [in]      const FWPM_NET_EVENT2 *event
)
{...}
```

### パラメーター

`[in, out] context`

型: **void\***

省略可能なコンテキスト ポインター。 [これには、FwpmNetEventSubscribe1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe1) 関数の *context* パラメーターの値が含まれています。

`[in] event`

型: **const [FWPM_NET_EVENT2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event2)\***

net イベント情報。

### 戻り値

なし

### 解説

[FwpmNetEventSubscribe1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe1) を呼び出して、このコールバック関数を登録します。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback2"} -->
## FWPM_NET_EVENT_CALLBACK2 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback2
- Summary: net イベント サブスクリプション プロセスにカスタム動作を追加するために使用されます。 (FWPM_NET_EVENT_CALLBACK2)

**FWPM\_NET\_EVENT\_CALLBACK2**関数は、net イベント サブスクリプション プロセスにカスタム動作を追加するために使用されます。
**FWPM\_NET\_EVENT\_CALLBACK2**は、Windows 10 バージョン 1607 以降で使用されるFWPM\_NET\_EVENT\_CALLBACKの具体的な実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 8では、[FWPM_NET_EVENT_CALLBACK1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-fwpm_net_event_callback1)を使用できます。 Windows 7 では、 [FWPM_NET_EVENT_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-fwpm_net_event_callback0) を使用できます。
### 構文

```cpp
FWPM_NET_EVENT_CALLBACK2 FwpmNetEventCallback2;

void FwpmNetEventCallback2(
  [in, out] void *context,
  [in]      const FWPM_NET_EVENT3 *event
)
{...}
```

### パラメーター

`[in, out] context`

省略可能なコンテキスト ポインター。 [これには、FwpmNetEventSubscribe2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe2) 関数の *context* パラメーターの値が含まれています。

`[in] event`

イベント情報を含む [FWPM_NET_EVENT3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event3) 構造体。

### 戻り値

なし

### 解説

[FwpmNetEventSubscribe2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe2) を呼び出して、このコールバック関数を登録します。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 10バージョン 1607 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2016 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback3"} -->
## FWPM_NET_EVENT_CALLBACK3 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback3
- Summary: net イベント サブスクリプション プロセスにカスタム動作を追加するためのコールバック関数。

**FWPM\_NET\_EVENT\_CALLBACK3** は、実装するコールバック関数の関数シグネチャであり、システムが呼び出します。 目的は、net イベント サブスクリプション プロセスにカスタム動作を追加することです。

### 構文

```cpp
FWPM_NET_EVENT_CALLBACK3 FwpmNetEventCallback3;

void FwpmNetEventCallback3(
  void *context,
  const FWPM_NET_EVENT4 *event
)
{...}
```

### パラメーター

`context`

省略可能なコンテキスト ポインター。 [これには、FwpmNetEventSubscribe3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe3) 関数の *context* パラメーターの値が含まれています。

`event`

イベント情報を含む [FWPM_NET_EVENT4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event4) 構造体。

### 戻り値

なし

### 解説

コールバック関数を登録するには、 [FwpmNetEventSubscribe3 を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe3)呼び出します。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback4"} -->
## FWPM_NET_EVENT_CALLBACK4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback4
- Summary: net イベント サブスクリプション プロセスにカスタム動作を追加するためのコールバック関数。

**FWPM\_NET\_EVENT\_CALLBACK4** は、実装するコールバック関数の関数シグネチャであり、システムが呼び出します。 目的は、net イベント サブスクリプション プロセスにカスタム動作を追加することです。

### 構文

```cpp
FWPM_NET_EVENT_CALLBACK4 FwpmNetEventCallback4;

void FwpmNetEventCallback4(
  void *context,
  const FWPM_NET_EVENT5 *event
)
{...}
```

### パラメーター

`context`

省略可能なコンテキスト ポインター。 [これには、FwpmNetEventSubscribe4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe4) 関数の *context* パラメーターの値が含まれています。

`event`

イベント情報を含む [FWPM_NET_EVENT5](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event5) 構造体。

### 戻り値

なし

### 解説

コールバック関数を登録するには、 [FwpmNetEventSubscribe4 を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe4)呼び出します。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-fwpm_provider_change_callback0"} -->
## FWPM_PROVIDER_CHANGE_CALLBACK0 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_provider_change_callback0
- Summary: プロバイダー変更通知プロセスにカスタム動作を追加するには。

**FWPM\_PROVIDER\_CHANGE\_CALLBACK0**関数は、プロバイダー変更通知プロセスにカスタム動作を追加するために使用されます。

### 構文

```cpp
FWPM_PROVIDER_CHANGE_CALLBACK0 FwpmProviderChangeCallback0;

void FwpmProviderChangeCallback0(
  [in] void *context,
  [in] const FWPM_PROVIDER_CHANGE0 *change
)
{...}
```

### パラメーター

`[in] context`

型: **void\***

省略可能なコンテキスト ポインター。 [これには、FwpmProviderSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidersubscribechanges0) 関数に渡される*コンテキスト* パラメーターの値が含まれています。

`[in] change`

種類: [FWPM_PROVIDER_CHANGE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_change0)\*

変更通知情報。

### 戻り値

なし

### 解説

[FwpmProviderSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidersubscribechanges0) を呼び出して、このコールバック関数を登録します。

**FWPM\_PROVIDER\_CHANGE\_CALLBACK0** は、FWPM\_PROVIDER\_CHANGE\_CALLBACKの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-fwpm_provider_context_change_callback0"} -->
## FWPM_PROVIDER_CONTEXT_CHANGE_CALLBACK0 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_provider_context_change_callback0
- Summary: プロバイダー コンテキスト変更通知プロセスにカスタム動作を追加するために使用されます。

**FWPM\_PROVIDER\_CONTEXT\_CHANGE\_CALLBACK0**関数は、プロバイダー コンテキスト変更通知プロセスにカスタム動作を追加するために使用されます。

### 構文

```cpp
FWPM_PROVIDER_CONTEXT_CHANGE_CALLBACK0 FwpmProviderContextChangeCallback0;

void FwpmProviderContextChangeCallback0(
  [in] void *context,
  [in] const FWPM_PROVIDER_CONTEXT_CHANGE0 *change
)
{...}
```

### パラメーター

`[in] context`

型: **void\***

省略可能なコンテキスト ポインター。 [これには、FwpmProviderContextSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextsubscribechanges0) 関数に渡される*コンテキスト* パラメーターの値が含まれています。

`[in] change`

種類: [FWPM_PROVIDER_CONTEXT_CHANGE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_change0)\*

変更通知情報。

### 戻り値

なし

### 解説

[FwpmProviderContextSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextsubscribechanges0) を呼び出して、このコールバック関数を登録します。

**FWPM\_PROVIDER\_CONTEXT\_CHANGE\_CALLBACK0** は、FWPM\_PROVIDER\_CONTEXT\_CHANGE\_CALLBACKの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-fwpm_sublayer_change_callback0"} -->
## FWPM_SUBLAYER_CHANGE_CALLBACK0 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_sublayer_change_callback0
- Summary: サブレイヤー変更通知プロセスにカスタム動作を追加するために使用されます。

**FWPM\_SUBLAYER\_CHANGE\_CALLBACK0**関数は、サブレイヤー変更通知プロセスにカスタム動作を追加するために使用されます。

### 構文

```cpp
FWPM_SUBLAYER_CHANGE_CALLBACK0 FwpmSublayerChangeCallback0;

void FwpmSublayerChangeCallback0(
  [in] void *context,
  [in] const FWPM_SUBLAYER_CHANGE0 *change
)
{...}
```

### パラメーター

`[in] context`

型: **void\***

省略可能なコンテキスト ポインター。 [これには、FwpmSubLayerSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsublayersubscribechanges0) 関数の *context* パラメーターの値が含まれています。

`[in] change`

種類: [FWPM_SUBLAYER_CHANGE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_change0)\*

変更通知情報。

### 戻り値

なし

### 解説

[FwpmSubLayerSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsublayersubscribechanges0) を呼び出して、このコールバック関数を登録します。

**FWPM\_SUBLAYER\_CHANGE\_CALLBACK0** は、FWPM\_SUBLAYER\_CHANGE\_CALLBACKの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-fwpm_system_ports_callback0"} -->
## FWPM_SYSTEM_PORTS_CALLBACK0 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_system_ports_callback0
- Summary: カスタム動作をシステム ポート サブスクリプション プロセスに追加するために使用されます。

**FWPM\_SYSTEM\_PORTS\_CALLBACK0**関数は、カスタム動作をシステム ポート サブスクリプション プロセスに追加するために使用されます。

### 構文

```cpp
FWPM_SYSTEM_PORTS_CALLBACK0 FwpmSystemPortsCallback0;

void FwpmSystemPortsCallback0(
  [in, out] void *context,
  [in]      const FWPM_SYSTEM_PORTS0 *sysPorts
)
{...}
```

### パラメーター

`[in, out] context`

型: **void\***

省略可能なコンテキスト ポインター。 [これには、FwpmSystemPortsSubscribe0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsystemportssubscribe0) 関数の *context* パラメーターの値が含まれています。

`[in] sysPorts`

種類: [FWPM_SYSTEM_PORTS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_system_ports0)\*

システム ポート情報。

### 戻り値

なし

### 解説

[FwpmSystemPortsSubscribe0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsystemportssubscribe0) を呼び出して、このコールバック関数を登録します。

**FWPM\_SYSTEM\_PORTS\_CALLBACK0** は、FWPM\_SYSTEM\_PORTS\_CALLBACKの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-fwpm_vswitch_event_callback0"} -->
## FWPM_VSWITCH_EVENT_CALLBACK0 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_vswitch_event_callback0
- Summary: vSwitch イベント サブスクリプション プロセスにカスタム動作を追加するために使用されます。

**FWPM\_VSWITCH\_EVENT\_CALLBACK0**関数は、vSwitch イベント サブスクリプション プロセスにカスタム動作を追加するために使用されます。

### 構文

```cpp
FWPM_VSWITCH_EVENT_CALLBACK0 FwpmVswitchEventCallback0;

DWORD FwpmVswitchEventCallback0(
  [in, out] void *context,
  [in]      const FWPM_VSWITCH_EVENT0 *vSwitchEvent
)
{...}
```

### パラメーター

`[in, out] context`

型: **void\***

省略可能なコンテキスト ポインター。 [これには、FwpmvSwitchEventSubscribe0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmvswitcheventsubscribe0) 関数の *context* パラメーターの値が含まれています。

`[in] vSwitchEvent`

種類: [FWPM_VSWITCH_EVENT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_vswitch_event0)\*

vSwitch イベント情報。

### 戻り値

このコールバック関数は値を返しません。

### 注釈

[FwpmvSwitchEventSubscribe0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmvswitcheventsubscribe0) を呼び出して、このコールバック関数を登録します。

**FWPM\_VSWITCH\_EVENT\_CALLBACK0** は、FWPM\_VSWITCH\_EVENT\_CALLBACKの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-ipsec_key_manager_dictate_key0"} -->
## IPSEC_KEY_MANAGER_DICTATE_KEY0 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-ipsec_key_manager_dictate_key0
- Summary: トラステッド中間エージェント (TIA) によって使用され、ネゴシエートされる SA のキーを指定します。

**IPSEC\_KEY\_MANAGER\_DICTATE\_KEY0**関数は、トラステッド中間エージェント (TIA) によって使用され、ネゴシエートされる SA のキーを指示します。

### 構文

```cpp
IPSEC_KEY_MANAGER_DICTATE_KEY0 IpsecKeyManagerDictateKey0;

DWORD IpsecKeyManagerDictateKey0(
  IPSEC_SA_DETAILS1 *inboundSaDetails,
  IPSEC_SA_DETAILS1 *outboundSaDetails,
  BOOL *keyingModuleGenKey
)
{...}
```

### パラメーター

`inboundSaDetails`

種類: [IPSEC_SA_DETAILS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_details1)\*

受信 SA に関する情報。

`outboundSaDetails`

種類: [IPSEC_SA_DETAILS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_details1)\*

送信 SA に関する情報。

`keyingModuleGenKey`

種類: **BOOL\***

True を指定すると、TIA がキーを指定できない場合にキーがランダムに生成されます。それ以外の場合は false。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | キーが正常にディクテーションされました |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

この関数ポインターを呼び出すには、 [IPsecKeyManagerAddAndRegister0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipseckeymanageraddandregister0) を呼び出します。 TIA の [IPSEC_KEY_MANAGER_KEY_DICTATION_CHECK0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-ipsec_key_manager_key_dictation_check0) で指定された重みがピアの重みより高い場合は、 **IPSEC\_KEY\_MANAGER\_DICTATE\_KEY0** が呼び出されます。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-ipsec_key_manager_key_dictation_check0"} -->
## IPSEC_KEY_MANAGER_KEY_DICTATION_CHECK0 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-ipsec_key_manager_key_dictation_check0
- Summary: トラステッド中間エージェント (TIA) がネゴシエートされる SA のキーを指示するかどうかを示します。

**IPSEC\_KEY\_MANAGER\_KEY\_DICTATION\_CHECK0**関数は、トラステッド中間エージェント (TIA) がネゴシエートされる SA のキーを指示するかどうかを示します。

### 構文

```cpp
IPSEC_KEY_MANAGER_KEY_DICTATION_CHECK0 IpsecKeyManagerKeyDictationCheck0;

void IpsecKeyManagerKeyDictationCheck0(
  [in]  const IKEEXT_TRAFFIC0 *ikeTraffic,
  [out] BOOL *willDictateKey,
  [out] UINT32 *weight
)
{...}
```

### パラメーター

`[in] ikeTraffic`

種類: [IKEEXT_TRAFFIC0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_traffic0)\*

キーを設定または取得するトラフィックを指定します。

`[out] willDictateKey`

種類: **BOOL\***

True の場合、TIA がキーを指示します。それ以外の場合は false。

`[out] weight`

種類: **UINT32\***

この TIA を任意のピアと比較して指定する必要がある重みを指定します。

### 戻り値

なし

### 解説

この関数ポインターを登録するには、 [IPsecKeyManagerAddAndRegister](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipseckeymanageraddandregister0) を呼び出します。

TIA がキーをディクテーションする必要があり、その重みがどのピアよりも高い場合、IPsec はその後 [、IPSEC_KEY_MANAGER_DICTATE_KEY0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-ipsec_key_manager_dictate_key0)を呼び出します。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-ipsec_key_manager_notify_key0"} -->
## IPSEC_KEY_MANAGER_NOTIFY_KEY0 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-ipsec_key_manager_notify_key0
- Summary: は、ネゴシエートされている SA のキーを信頼された中間エージェント (TICA) に通知するために使用されます。

IPSEC\_KEY\_MANAGER\_NOTIFY\_KEY0関数は、ネゴシエートされる SA のキーを信頼された中間エージェント (TICA) に通知するために使用されます。

### 構文

```cpp
IPSEC_KEY_MANAGER_NOTIFY_KEY0 IpsecKeyManagerNotifyKey0;

void IpsecKeyManagerNotifyKey0(
  [in] const IPSEC_SA_DETAILS1 *inboundSa,
  [in] const IPSEC_SA_DETAILS1 *outboundSa
)
{...}
```

### パラメーター

`[in] inboundSa`

型: **const [IPSEC_SA_DETAILS1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_details1)\***

受信 SA に関する情報。

`[in] outboundSa`

型: **const [IPSEC_SA_DETAILS1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_details1)\***

送信 SA に関する情報。

### 戻り値

なし

### 解説

この関数ポインターを登録するには、 [IPsecKeyManagerAddAndRegister](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipseckeymanageraddandregister0) を呼び出します。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nc-fwpmu-ipsec_sa_context_callback0"} -->
## IPSEC_SA_CONTEXT_CALLBACK0 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-ipsec_sa_context_callback0
- Summary: IPsec セキュリティ関連付け (SA) コンテキスト サブスクリプション プロセスにカスタム動作を追加するために使用されます。

**IPSEC\_SA\_CONTEXT\_CALLBACK0**関数は、IPsec セキュリティ アソシエーション (SA) コンテキスト サブスクリプション プロセスにカスタム動作を追加するために使用されます。

### 構文

```cpp
IPSEC_SA_CONTEXT_CALLBACK0 IpsecSaContextCallback0;

void IpsecSaContextCallback0(
  [in, out] void *context,
  [in]      const IPSEC_SA_CONTEXT_CHANGE0 *change
)
{...}
```

### パラメーター

`[in, out] context`

型: **void\***

省略可能なコンテキスト ポインター。 [IPsecSaContextSubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextsubscribe0) 関数の *context* パラメーターの値が含まれています。

`[in] change`

型: **const [IPSEC_SA_CONTEXT_CHANGE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_change0)\***

IPsec SA コンテキスト情報。

### 戻り値

なし

### 解説

このコールバック関数を登録するには、 [IPsecSaContextSubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextsubscribe0) を呼び出します。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutadd0"} -->
## FwpmCalloutAdd0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutadd0
- Summary: 新しい吹き出しオブジェクトをシステムに追加します。

**FwpmCalloutAdd0** 関数は、新しい吹き出しオブジェクトをシステムに追加します。

### 構文

```cpp
DWORD FwpmCalloutAdd0(
  [in]            HANDLE               engineHandle,
  [in]            const FWPM_CALLOUT0  *callout,
  [in, optional]  PSECURITY_DESCRIPTOR sd,
  [out, optional] UINT32               *id
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] callout`

種類: [FWPM_CALLOUT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_callout0)\*

追加する吹き出しオブジェクト。

`[in, optional] sd`

種類: **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-security_descriptor)**

吹き出しに関連付けられているセキュリティ情報。

`[out, optional] id`

種類: **UINT32\***

この吹き出しのランタイム識別子。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 吹き出しが正常に追加されました。 |
| - **FWP\_E\_INVALID\_PARAMETER**<br>- 0x80320035 | FWPM\_TUNNEL\_FLAG\_POINT\_TO\_POINTが設定されておらず、ローカル/リモート アドレス以外の条件が指定されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

[FWPM_CALLOUT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_callout0)構造体の一部のフィールドは、呼び出し元ではなくシステムによって割り当てられ、**FwpmCalloutAdd0** の呼び出しでは無視されます。 呼び出し元が null セキュリティ記述子を提供する場合、システムは既定のセキュリティ記述子を割り当てます。

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元には、コールアウトのコンテナーへのアクセス、プロバイダーへのアクセス **(存在する**場合)、および適用可能なレイヤーへのアクセス**FWPM\_ACTRL\_ADD\_LINK**  FWPM\_ACTRL\_ADD\_LINKが [FWPM_ACTRL_ADD](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers)必要です。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

吹き出しを参照するフィルターを追加するには、次の順序で関数を呼び出します。

- [FwpsCalloutRegister](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/fwpsk/nf-fwpsk-fwpscalloutregister0) (Windows ドライバー キット (WDK) に記載されている) を呼び出して、吹き出しをフィルター エンジンに登録します。
- **FwpmCalloutAdd0** を呼び出して、吹き出しをシステムに追加します。
- [FwpmFilterAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfilteradd0) を呼び出して、吹き出しを参照するフィルターをシステムに追加します。

 既定では、追加されたが、フィルター エンジンにまだ登録されていない吹き出しを参照するフィルターは、ブロック フィルターとして扱われます。
**FwpmCalloutAdd0** は、FwpmCalloutAdd の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutcreateenumhandle0"} -->
## FwpmCalloutCreateEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutcreateenumhandle0
- Summary: 吹き出しオブジェクトのセットを列挙するために使用するハンドルを作成します。

**FwpmCalloutCreateEnumHandle0** 関数は、引き出しオブジェクトのセットを列挙するために使用されるハンドルを作成します。

### 構文

```cpp
DWORD FwpmCalloutCreateEnumHandle0(
  [in]           HANDLE                            engineHandle,
  [in, optional] const FWPM_CALLOUT_ENUM_TEMPLATE0 *enumTemplate,
  [out]          HANDLE                            *enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] enumTemplate`

種類: [FWPM_CALLOUT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_enum_template0)\*

列挙を選択的に制限するテンプレート。

`[out] enumHandle`

種類: **HANDLE\***

新しく作成された列挙体のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*enumTemplate* が **NULL の**場合は、すべての吹き出しオブジェクトが返されます。

列挙子は "ライブ" ではありません。 **つまり、FwpmCalloutCreateEnumHandle0** の呼び出しが返された後にシステムに加えられた変更は反映されません。 結果が最新であることを確認する必要がある場合は、同じ明示的なトランザクション内から **FwpmCalloutCreateEnumHandle0** と [FwpmCalloutEnum0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmcalloutenum0) を呼び出す必要があります。

呼び出し元は、返されるハンドルを解放するために [FwpmCalloutDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmcalloutdestroyenumhandle0) を呼び出す必要があります。

呼び出し元は、吹き出しのコンテナー [にFWPM_ACTRL_ENUMアクセス](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) し、吹き出しに **FWPM\_ACTRL\_READ** アクセスする必要があります。 呼び出し元が **FWPM\_ACTRL\_READ** アクセスできる吹き出しのみが返されます。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmCalloutCreateEnumHandle0** は、FwpmCalloutCreateEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutdeletebyid0"} -->
## FwpmCalloutDeleteById0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutdeletebyid0
- Summary: 吹き出しオブジェクトをシステムから削除します。 (FwpmCalloutDeleteById0)

**FwpmCalloutDeleteById0** 関数は、吹き出しオブジェクトをシステムから削除します。

### 構文

```cpp
DWORD FwpmCalloutDeleteById0(
  [in] HANDLE engineHandle,
  [in] UINT32 id
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

型: **UINT32**

システムから削除されるコールアウトのランタイム識別子。 この識別子は、アプリケーションがこのオブジェクトの [FwpmCalloutAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmcalloutadd0) を呼び出したときにシステムから受信されました。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 吹き出しが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

アクションの吹き出しを指定するフィルターがシステム内にある限り、アプリケーションの吹き出しをシステムから削除することはできません。

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、対応するオブジェクトが同じセッション中に追加された場合、動的セッション内で呼び出すことができます。 この関数が別の動的セッション中に追加されたオブジェクトに対して呼び出されると、 **FWP\_E\_WRONG\_SESSION**で失敗します。 動的セッション中に追加されなかったオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。

呼び出し元には、吹き出しへの [DELETE](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/standard-access-rights) アクセスが必要です。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmCalloutDeleteById0** は、FwpmCalloutDeleteById の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutdeletebykey0"} -->
## FwpmCalloutDeleteByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutdeletebykey0
- Summary: 吹き出しオブジェクトをシステムから削除します。 (FwpmCalloutDeleteByKey0)

**FwpmCalloutDeleteByKey0** 関数は、吹き出しオブジェクトをシステムから削除します。

### 構文

```cpp
DWORD FwpmCalloutDeleteByKey0(
  [in] HANDLE     engineHandle,
  [in] const GUID *key
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] key`

型: **const GUID\***

システムから削除される吹き出しの一意識別子。 この GUID は、アプリケーションがこのオブジェクトに[対して FwpmCalloutAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmcalloutadd0) を呼び*出したときに、callout パラメーターの calloutKey* メンバーで指定されました。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 吹き出しが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

アクションの吹き出しを指定するフィルターがシステム内にある限り、アプリケーションの吹き出しをシステムから削除することはできません。

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**では失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、対応するオブジェクトが同じセッション中に追加された場合、動的セッション内で呼び出すことができます。 別の動的セッション中に追加されたオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_WRONG\_SESSION**で失敗します。 動的セッション中に追加されなかったオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。

呼び出し元には、吹き出しへの [DELETE](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/standard-access-rights) アクセス権が必要です。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmCalloutDeleteByKey0** は、FwpmCalloutDeleteByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutdestroyenumhandle0"} -->
## FwpmCalloutDestroyEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutdestroyenumhandle0
- Summary: FwpmCalloutCreateEnumHandle0 によって返されるハンドルを解放します。

**FwpmCalloutDestroyEnumHandle0** 関数は[、FwpmCalloutCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmcalloutcreateenumhandle0) によって返されるハンドルを解放します。

### 構文

```cpp
DWORD FwpmCalloutDestroyEnumHandle0(
  [in] HANDLE engineHandle,
  [in] HANDLE enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[FwpmCalloutCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmcalloutcreateenumhandle0) の呼び出しによって作成された吹き出し列挙体のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

**FwpmCalloutDestroyEnumHandle0** は、FwpmCalloutDestroyEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutenum0"} -->
## FwpmCalloutEnum0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutenum0
- Summary: 吹き出し列挙子から結果の次のページを返します。

**FwpmCalloutEnum0** 関数は、吹き出し列挙子から結果の次のページを返します。

### 構文

```cpp
DWORD FwpmCalloutEnum0(
  [in]  HANDLE        engineHandle,
  [in]  HANDLE        enumHandle,
  [in]  UINT32        numEntriesRequested,
  [out] FWPM_CALLOUT0 ***entries,
  [out] UINT32        *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[FwpmCalloutCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmcalloutcreateenumhandle0) の呼び出しによって作成された吹き出し列挙体のハンドル。

`[in] numEntriesRequested`

型: **UINT32**

要求された吹き出しオブジェクトの数。

`[out] entries`

種類: [FWP_CALLOUT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_callout0)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

種類: **UINT32\***

返される吹き出しの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 吹き出しが正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙は使い果たされます。

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって、返されるエントリの配列 (個々のエントリ自体ではない) を解放する必要があります。

同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目に続く項目の次のセットが返されます。

**FwpmCalloutEnum0 は**、列挙ハンドルの作成時に取得した吹き出しのスナップショットで動作します。

**FwpmCalloutEnum0** は、FwpmCalloutEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutgetbyid0"} -->
## FwpmCalloutGetById0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutgetbyid0
- Summary: 吹き出しオブジェクトを取得します。 (FwpmCalloutGetById0)

**FwpmCalloutGetById0** 関数は、吹き出しオブジェクトを取得します。

### 構文

```cpp
DWORD FwpmCalloutGetById0(
  [in]  HANDLE        engineHandle,
  [in]  UINT32        id,
  [out] FWPM_CALLOUT0 **callout
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

型: **UINT32**

吹き出しのランタイム識別子。 この識別子は、アプリケーションがこのオブジェクトの [FwpmCalloutAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmcalloutadd0) を呼び出したときにシステムから受信されました。

`[out] callout`

種類: [FWPM_CALLOUT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_callout0)\*\*

吹き出しに関連付けられている状態に関する情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 吹き出しが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

呼び出し元は、コールアウト [FWPM_ACTRL_READ](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) アクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmCalloutGetById0** は、FwpmCalloutGetById の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutgetbykey0"} -->
## FwpmCalloutGetByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutgetbykey0
- Summary: 吹き出しオブジェクトを取得します。 (FwpmCalloutGetByKey0)

**FwpmCalloutGetByKey0** 関数は、吹き出しオブジェクトを取得します。

### 構文

```cpp
DWORD FwpmCalloutGetByKey0(
  [in]  HANDLE        engineHandle,
  [in]  const GUID    *key,
  [out] FWPM_CALLOUT0 **callout
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] key`

型: **const GUID\***

吹き出しの一意識別子。 この GUID は、アプリケーションがこのオブジェクトに[対して FwpmCalloutAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmcalloutadd0) を呼び出したときに*、callout* パラメーターの **calloutKey** メンバーで指定されました。

`[out] callout`

種類: [FWPM_CALLOUT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_callout0)\*\*

吹き出しに関連付けられている状態に関する情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 吹き出しが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

呼び出し元は、コールアウト [FWPM_ACTRL_READ](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) アクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmCalloutGetByKey0** は、FwpmCalloutGetByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutgetsecurityinfobykey0"} -->
## FwpmCalloutGetSecurityInfoByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutgetsecurityinfobykey0
- Summary: 吹き出しオブジェクトのセキュリティ記述子のコピーを取得します。

**FwpmCalloutGetSecurityInfoByKey0** 関数は、吹き出しオブジェクトのセキュリティ記述子のコピーを取得します。

### 構文

```cpp
DWORD FwpmCalloutGetSecurityInfoByKey0(
  [in]            HANDLE               engineHandle,
  [in, optional]  const GUID           *key,
  [in]            SECURITY_INFORMATION securityInfo,
  [out, optional] PSID                 *sidOwner,
  [out, optional] PSID                 *sidGroup,
  [out, optional] PACL                 *dacl,
  [out, optional] PACL                 *sacl,
  [out]           PSECURITY_DESCRIPTOR *securityDescriptor
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] key`

型: **const GUID\***

吹き出しを一意に識別する GUID へのポインター。 この GUID は、アプリケーションがこのオブジェクトに[対して FwpmCalloutAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmcalloutadd0) を呼び出したときに*、callout* パラメーターの **calloutKey** メンバーで指定されました。

`[in] securityInfo`

種類: **[SECURITY_INFORMATION](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/security-information)**

取得するセキュリティ情報の種類。

`[out, optional] sidOwner`

種類: **[PSID](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid)\***

返されたセキュリティ記述子の所有者セキュリティ識別子 (SID)。

`[out, optional] sidGroup`

種類: **[PSID](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid)\***

返されたセキュリティ記述子のプライマリ グループ セキュリティ識別子 (SID)。

`[out, optional] dacl`

種類: **[PACL](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-acl)\***

返されたセキュリティ記述子の随意アクセス制御リスト (DACL)。

`[out, optional] sacl`

種類: **[PACL](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-acl)\***

返されたセキュリティ記述子のシステム アクセス制御リスト (SACL)。

`[out] securityDescriptor`

種類: **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-security_descriptor)\***

返されたセキュリティ記述子。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | セキュリティ記述子が正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*キー* パラメーターが **NULL** の場合、または **NULL** GUID の場合、この関数は吹き出しコンテナーのセキュリティ情報を管理します。

返される *securityDescriptor* パラメーターは [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しを通じて解放する必要があります。 他の 4 つの (省略可能) 返されるパラメーターは、 *securityDescriptor* パラメーター内のアドレスを指しているため、解放することはできません。

この関数は、標準の Win32 [GetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-getsecurityinfo) 関数と同様に動作します。 呼び出し元には **、GetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmCalloutGetSecurityInfoByKey0** は、FwpmCalloutGetSecurityInfoByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutsetsecurityinfobykey0"} -->
## FwpmCalloutSetSecurityInfoByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutsetsecurityinfobykey0
- Summary: 吹き出しオブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。

**FwpmCalloutSetSecurityInfoByKey0** 関数は、吹き出しオブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。

### 構文

```cpp
DWORD FwpmCalloutSetSecurityInfoByKey0(
  [in]           HANDLE               engineHandle,
  [in, optional] const GUID           *key,
  [in]           SECURITY_INFORMATION securityInfo,
  [in, optional] const SID            *sidOwner,
  [in, optional] const SID            *sidGroup,
  [in, optional] const ACL            *dacl,
  [in, optional] const ACL            *sacl
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] key`

型: **const GUID\***

吹き出しを一意に識別する GUID へのポインター。 この GUID は、アプリケーションがこのオブジェクトに[対して FwpmCalloutAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmcalloutadd0) を呼び*出したときに、callout パラメーターの calloutKey* メンバーで指定されました。

`[in] securityInfo`

種類: **[SECURITY_INFORMATION](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/security-information)**

設定するセキュリティ情報の種類。

`[in, optional] sidOwner`

型: **const [SID](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid)\***

セキュリティ記述子に設定する所有者のセキュリティ識別子 (SID)。

`[in, optional] sidGroup`

型: **const [SID](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid)\***

セキュリティ記述子に設定するグループの SID。

`[in, optional] dacl`

型: **const [ACL](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-acl)\***

セキュリティ記述子に設定する随意アクセス制御リスト (DACL)。

`[in, optional] sacl`

型: **const [ACL](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-acl)\***

セキュリティ記述子に設定するシステム アクセス制御リスト (SACL)。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | セキュリティ記述子が正常に設定されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*キー* パラメーターが **NULL** の場合、または **NULL** GUID の場合、この関数は吹き出しコンテナーのセキュリティ情報を管理します。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、対応するオブジェクトが同じセッション中に追加された場合、動的セッション内で呼び出すことができます。 別の動的セッション中に追加されたオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_WRONG\_SESSION**で失敗します。 動的セッション中に追加されなかったオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。

この関数は、標準の Win32 [SetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-setsecurityinfo) 関数と同様に動作します。 呼び出し元には **、SetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmCalloutSetSecurityInfoByKey0** は、FwpmCalloutSetSecurityInfoByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutsubscribechanges0"} -->
## FwpmCalloutSubscribeChanges0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutsubscribechanges0
- Summary: 特定の吹き出しの変更に関する通知の配信を要求するために使用されます。

**FwpmCalloutSubscribeChanges0** 関数は、特定の吹き出しの変更に関する通知の配信を要求するために使用されます。

### 構文

```cpp
DWORD FwpmCalloutSubscribeChanges0(
  [in]           HANDLE                           engineHandle,
  [in]           const FWPM_CALLOUT_SUBSCRIPTION0 *subscription,
  [in]           FWPM_CALLOUT_CHANGE_CALLBACK0    callback,
  [in, optional] void                             *context,
  [out]          HANDLE                           *changeHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] subscription`

種類: [FWPM_CALLOUT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_subscription0)\*

配信される通知。

`[in] callback`

種類: **[FWPM_CALLOUT_CHANGE_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-fwpm_callout_change_callback0)**

通知を配信する準備ができたときに呼び出される関数ポインター。

`[in, optional] context`

型: **void\***

省略可能なコンテキスト ポインター。 このポインターは、変更の詳細と共に *コールバック* 関数に渡されます。

`[out] changeHandle`

種類: **HANDLE\***

新しく作成されたサブスクリプションを処理します。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

サブスクライバーは、サブスクライブに使用されたのと同じセッション ハンドルで行われた変更に関する通知を受け取りません。 これは、サブスクライバーは自分で行った変更を既に把握しているため、他のユーザーが行った変更のみを表示する必要があるためです。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は、吹き出しのコンテナー[にFWPM_ACTRL_SUBSCRIBEアクセス](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers)**し、**吹き出しFWPM\_ACTRL\_READアクセスする必要があります。 サブスクライバーは **、FWPM\_ACTRL\_READアクセス** 権を持つ吹き出しについてのみ通知を受け取ります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmCalloutSubscribeChanges0** は、FwpmCalloutSubscribeChanges の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutsubscriptionsget0"} -->
## FwpmCalloutSubscriptionsGet0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutsubscriptionsget0
- Summary: 現在のすべての吹き出し変更通知サブスクリプションの配列を取得します。

**FwpmCalloutSubscriptionsGet0** 関数は、現在のすべての吹き出し変更通知サブスクリプションの配列を取得します。

### 構文

```cpp
DWORD FwpmCalloutSubscriptionsGet0(
  [in]  HANDLE                     engineHandle,
  [out] FWPM_CALLOUT_SUBSCRIPTION0 ***entries,
  [out] UINT32                     *numEntries
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[out] entries`

種類: [FWPM_CALLOUT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_callout_subscription0)\*\*\*

現在のコールアウト変更通知サブスクリプションのアドレス。

`[out] numEntries`

型: **UINT32\***

返されるエントリの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

返される配列 (配列内の個々のエントリではない) は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しを通じて解放する必要があります。

呼び出し元は、吹き出し [の](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) コンテナーにFWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmCalloutSubscriptionsGet0** は、FwpmCalloutSubscriptionsGet の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutunsubscribechanges0"} -->
## FwpmCalloutUnsubscribeChanges0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutunsubscribechanges0
- Summary: 吹き出し変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。

**FwpmCalloutUnsubscribeChanges0** 関数は、コールアウト変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。

### 構文

```cpp
DWORD FwpmCalloutUnsubscribeChanges0(
  [in] HANDLE engineHandle,
  [in] HANDLE changeHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] changeHandle`

型: **HANDLE**

サブスクライブされた変更通知のハンドル。 これは、 [FwpmCalloutSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmcalloutsubscribechanges0) の呼び出しによって返されるハンドルです。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

コールバックが現在呼び出されている場合、この関数はコールバックが完了するまで戻りません。 したがって、この関数を呼び出すときは、コールバックがデッドロックを受け取ろうとする可能性のあるロックを保持しないでください。

セッションを閉じる前に登録を解除する必要はありません。サブスクライブ セッションが終了すると、すべてのサブスクリプションが自動的に取り消されます。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

**FwpmCalloutUnsubscribeChanges0** は、FwpmCalloutUnsubscribeChanges の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectioncreateenumhandle0"} -->
## FwpmConnectionCreateEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectioncreateenumhandle0
- Summary: 接続オブジェクトのセットを列挙するために使用するハンドルを作成します。

**FwpmConnectionCreateEnumHandle0** 関数は、接続オブジェクトのセットを列挙するために使用されるハンドルを作成します。

### 構文

```cpp
DWORD FwpmConnectionCreateEnumHandle0(
  [in]           HANDLE                               engineHandle,
  [in, optional] const FWPM_CONNECTION_ENUM_TEMPLATE0 *enumTemplate,
  [out]          HANDLE                               *enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] enumTemplate`

種類: [FWPM_CONNECTION_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_connection_enum_template0)\*

列挙を選択的に制限するためのテンプレート。

`[out] enumHandle`

種類: **HANDLE\***

**HANDLE** 変数のアドレス。 関数の戻り値には、 列挙のハンドルが含まれます。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*enumTemplate* が **NULL の**場合は、すべての接続オブジェクトが返されます。

呼び出し元は、 [FwpmConnectionDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmconnectiondestroyenumhandle0) の呼び出しによって返されたハンドルを解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) 接続オブジェクトのコンテナーにFWPM\_ACTRL\_ENUMアクセスし、接続オブジェクトに **FWPM\_ACTRL\_READ** アクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectiondestroyenumhandle0"} -->
## FwpmConnectionDestroyEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectiondestroyenumhandle0
- Summary: FwpmConnectionCreateEnumHandle0 によって返されるハンドルを解放します。

**FwpmConnectionDestroyEnumHandle0** 関数は[、FwpmConnectionCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmconnectioncreateenumhandle0) によって返されるハンドルを解放します。

### 構文

```cpp
DWORD FwpmConnectionDestroyEnumHandle0(
  [in] HANDLE engineHandle,
  [in] HANDLE enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[FwpmProviderContextCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextcreateenumhandle0) の呼び出しによって作成された接続オブジェクト列挙のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionenum0"} -->
## FwpmConnectionEnum0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionenum0
- Summary: 接続オブジェクト列挙子から結果の次のページを返します。

**FwpmConnectionEnum0** 関数は、接続オブジェクト列挙子から結果の次のページを返します。

### 構文

```cpp
DWORD FwpmConnectionEnum0(
  [in]  HANDLE           engineHandle,
  [in]  HANDLE           enumHandle,
  [in]  UINT32           numEntriesRequested,
  [out] FWPM_CONNECTION0 ***entries,
  [out] UINT32           *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[FwpmConnectionCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmconnectioncreateenumhandle0) の呼び出しによって作成されたプロバイダー コンテキスト列挙のハンドル。

`[in] numEntriesRequested`

種類: **UINT32**

要求された接続オブジェクトの数。

`[out] entries`

種類: [FWPM_CONNECTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_connection0)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

型: **UINT32\***

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 接続オブジェクトが正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙体は使い果たされます。

返されるエントリの配列 (個々のエントリ自体ではなく) は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって解放する必要があります。

同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目に続く項目の次のセットが返されます。

**FwpmConnectionEnum0 は**、列挙ハンドルの作成時に取得された接続オブジェクトのスナップショットで機能します。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectiongetbyid0"} -->
## FwpmConnectionGetById0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectiongetbyid0
- Summary: 接続オブジェクトを取得します。

**FwpmConnectionGetById0** 関数は、接続オブジェクトを取得します。

### 構文

```cpp
DWORD FwpmConnectionGetById0(
  [in]  HANDLE           engineHandle,
  [in]  UINT64           id,
  [out] FWPM_CONNECTION0 **connection
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

種類: **UINT64**

接続のランタイム識別子。

`[out] connection`

種類: [FWPM_CONNECTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_connection0)\*\*

接続情報です。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 接続オブジェクトが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) プロバイダー コンテキストFWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectiongetsecurityinfo0"} -->
## FwpmConnectionGetSecurityInfo0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectiongetsecurityinfo0
- Summary: 接続オブジェクト変更イベントのセキュリティ記述子のコピーを取得します。

**FwpmConnectionGetSecurityInfo0** 関数は、接続オブジェクト変更イベントのセキュリティ記述子のコピーを取得します。

### 構文

```cpp
DWORD FwpmConnectionGetSecurityInfo0(
  [in]  HANDLE               engineHandle,
  [in]  SECURITY_INFORMATION securityInfo,
  [out] PSID                 *sidOwner,
  [out] PSID                 *sidGroup,
  [out] PACL                 *dacl,
  [out] PACL                 *sacl,
  [out] PSECURITY_DESCRIPTOR *securityDescriptor
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] securityInfo`

種類: **[SECURITY_INFORMATION](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/security-information)**

取得するセキュリティ情報の種類。

`[out] sidOwner`

種類: **[PSID](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid)\***

返されたセキュリティ記述子の所有者セキュリティ識別子 (SID)。

`[out] sidGroup`

種類: **[PSID](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid)\***

返されたセキュリティ記述子のプライマリ グループ セキュリティ識別子 (SID)。

`[out] dacl`

種類: **[PACL](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-acl)\***

返されたセキュリティ記述子の随意アクセス制御リスト (DACL)。

`[out] sacl`

種類: **[PACL](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-acl)\***

返されたセキュリティ記述子のシステム アクセス制御リスト (SACL)。

`[out] securityDescriptor`

種類: **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-security_descriptor)\***

返されたセキュリティ記述子。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | セキュリティ記述子が正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

返される *securityDescriptor* パラメーターは [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しを通じて解放する必要があります。 他の 4 つの返されるパラメーターは、 *securityDescriptor* パラメーター内のアドレスを指しているため、解放しないでください。

この関数は、標準の Win32 [GetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-getsecurityinfo) 関数と同様に動作します。 呼び出し元には、 **GetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionpolicyadd0"} -->
## FwpmConnectionPolicyAdd0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionpolicyadd0
- Summary: 送信接続の表現型ルーティング ポリシーを構成できます。

TCP/IP スタックでは、送信接続の宛先アドレスベースのルーティングがサポートされています。 **FwpmConnectionPolicyAdd0API** を使用すると、送信接続に対してより表現力の高いルーティング ポリシーを構成できます。これにより、ソース アドレスベースのルーティング、プロセスベースのルーティング、ポートベースのルーティングなど、より複雑なシナリオが可能になります。 接続ポリシーは、一致条件の配列、ルート設定の配列、および関連付けられた重みで構成されます。 複数のポリシーを構成でき、送信接続の構成済みの重み (より高い重みが優先されます) に基づいて評価されます。 条件 (ANDed) が送信接続と一致する最初のポリシーのルート設定が適用されます。

### 構文

```cpp
DWORD FwpmConnectionPolicyAdd0(
  HANDLE                       engineHandle,
  const FWPM_PROVIDER_CONTEXT3 *connectionPolicy,
  FWP_IP_VERSION               ipVersion,
  UINT64                       weight,
  UINT32                       numFilterConditions,
  const FWPM_FILTER_CONDITION0 *filterConditions,
  PSECURITY_DESCRIPTOR         sd
);
```

### パラメーター

`engineHandle`

型: \_In\_ **[HANDLE](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

フィルター エンジンとのオープン セッションへのハンドル。 フィルター エンジンとのセッションを開くには、 [FwpmEngineOpen0 を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineopen0)呼び出します。

`connectionPolicy`

型: \_In\_ **const [FWPM_PROVIDER_CONTEXT3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context3)\***

プロバイダー コンテキストに関連付けられている状態。

`ipVersion`

型: \_In\_ **[FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_ip_version)**

トラフィックの IP バージョン。

`weight`

型: \_In\_ **[UINT64](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

任意のピアと比較して、この信頼された中間エージェント (TIA) に指定する必要がある重みを指定します。

`numFilterConditions`

型: \_In\_ **[UINT32](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

*filterConditions* 内の要素の数。

`filterConditions`

型: \_In\_reads\_(numFilterConditions) **const [FWPM_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_condition0)\***

アクションを実行するには true である必要があるフィルター条件。

一致する可能性のある条件 ( [条件識別子のフィルター処理に関するページを](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-condition-identifiers-)参照) のうち、次の一覧の条件は **FwpmConnectionPolicyAdd0** でサポートされています。 これらの値は **、FWPM\_FILTER\_CONDITION0::fieldKey** で設定します。

- **FWPM\_CONDITION\_ALE\_APP\_ID**
- **FWPM\_CONDITION\_ALE\_USER\_ID**
- **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS**
- **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE**
- **FWPM\_CONDITION\_IP\_LOCAL\_PORT**
- **FWPM\_CONDITION\_IP\_PROTOCOL**
- **FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS**
- **FWPM\_CONDITION\_IP\_DESTINATION\_ADDRESS\_TYPE**
- **FWPM\_CONDITION\_IP\_REMOTE\_PORT**
- **FWPM\_CONDITION\_FLAGS**
- **FWPM\_CONDITION\_ALE\_ORIGINAL\_APP\_ID**
- **FWPM\_CONDITION\_ALE\_PACKAGE\_ID**
- **FWPM\_CONDITION\_COMPARTMENT\_ID**

`sd`

種類: \_In\_opt\_ **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/win32/api/winnt/ns-winnt-security_descriptor)**

セキュリティ情報。

### 注釈

サポートされているルート設定は次のとおりです ( [FWP_NETWORK_CONNECTION_POLICY_SETTING_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_network_connection_policy_setting_type)を参照)。

**FWP\_NETWORK\_CONNECTION\_POLICY\_SOURCE\_ADDRESS**。 接続に使用するソース アドレス。 この値は、IPv4 アドレスの **FWP\_UINT32** と、IPv6 アドレスの **FWP\_BYTE\_ARRAY16\_TYPE** である必要があります。

**FWP\_NETWORK\_CONNECTION\_POLICY\_NEXT\_HOP\_INTERFACE**。 接続に使用する発信インターフェイスの LUID。 値は **FWP\_UINT64**である必要があります。

**FWP\_NETWORK\_CONNECTION\_POLICY\_NEXT\_HOP**。 接続に使用する nexthop アドレス (またはゲートウェイ)。 この値は、IPv4 アドレスの **FWP\_UINT32** と、IPv6 アドレスの **FWP\_BYTE\_ARRAY16\_TYPE** である必要があります。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionpolicydeletebykey0"} -->
## FwpmConnectionPolicyDeleteByKey0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionpolicydeletebykey0
- Summary: FwpmConnectionPolicyAdd0 を呼び出したときに、FWPM_PROVIDER_CONTEXT::p roviderContextKey で指定された GUID で作成された接続ポリシーを削除します。

[FwpmConnectionPolicyAdd0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionpolicyadd0) を呼び出したときに[、FWPM_PROVIDER_CONTEXT::p roviderContextKey](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context3) で指定された GUID で作成された接続ポリシーを削除します。

### 構文

```cpp
DWORD FwpmConnectionPolicyDeleteByKey0(
  HANDLE     engineHandle,
  const GUID *key
);
```

### パラメーター

`engineHandle`

型: \_In\_ **[HANDLE](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

フィルター エンジンを使用して開いているセッションへのハンドル。 フィルター エンジンとのセッションを開くには、 [FwpmEngineOpen0 を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineopen0)呼び出します。

`key`

型: \_In\_ **[GUID](https://learn.microsoft.com/ja-jp/windows/win32/api/guiddef/ns-guiddef-guid)**

[FwpmConnectionPolicyAdd0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionpolicyadd0) を呼び出したときに作成された接続ポリシーの GUID。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionsetsecurityinfo0"} -->
## FwpmConnectionSetSecurityInfo0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionsetsecurityinfo0
- Summary: 接続オブジェクト変更イベントのセキュリティ記述子に指定されたセキュリティ情報を設定します。

**FwpmConnectionSetSecurityInfo0** 関数は、接続オブジェクト変更イベントのセキュリティ記述子に指定されたセキュリティ情報を設定します。

### 構文

```cpp
DWORD FwpmConnectionSetSecurityInfo0(
  [in]           HANDLE               engineHandle,
  [in]           SECURITY_INFORMATION securityInfo,
  [in, optional] const SID            *sidOwner,
  [in, optional] const SID            *sidGroup,
  [in, optional] const ACL            *dacl,
  [in, optional] const ACL            *sacl
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションへのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] securityInfo`

種類: **[SECURITY_INFORMATION](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/security-information)**

設定するセキュリティ情報の種類。

`[in, optional] sidOwner`

型: **const [SID](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid)\***

セキュリティ記述子に設定する所有者のセキュリティ識別子 (SID)。

`[in, optional] sidGroup`

型: **const [SID](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid)\***

セキュリティ記述子に設定するグループの SID。

`[in, optional] dacl`

型: **const [ACL](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-acl)\***

セキュリティ記述子に設定する随意アクセス制御リスト (DACL)。

`[in, optional] sacl`

型: **const [ACL](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-acl)\***

セキュリティ記述子に設定するシステム アクセス制御リスト (SACL)。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | セキュリティ情報が正常に設定されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、動的セッション内から呼び出すことはできません。 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。 セッションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、標準の Win32 [SetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-setsecurityinfo) 関数と同様に動作します。 呼び出し元には **、SetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionsubscribe0"} -->
## FwpmConnectionSubscribe0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionsubscribe0
- Summary: 接続オブジェクトへの変更に関する通知の配信を要求するために使用されます。

**FwpmConnectionSubscribe0** 関数は、接続オブジェクトへの変更に関する通知の配信を要求するために使用されます。

### 構文

```cpp
DWORD FwpmConnectionSubscribe0(
  [in]           HANDLE                              engineHandle,
  [in]           const FWPM_CONNECTION_SUBSCRIPTION0 *subscription,
  [in]           FWPM_CONNECTION_CALLBACK0           callback,
  [in, optional] void                                *context,
  [out]          HANDLE                              *eventsHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] subscription`

種類: **[FWPM_CONNECTION_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_connection_subscription0)\***

配信される通知。

`[in] callback`

種類: **[FWPM_CONNECTION_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-fwpm_connection_callback0)**

通知を配信する準備ができたときに呼び出される関数ポインター。

`[in, optional] context`

型: **void\***

省略可能なコンテキスト ポインター。 このポインターは、イベントの詳細と共に *コールバック* 関数に渡されます。

`[out] eventsHandle`

種類: **HANDLE\***

新しく作成されたサブスクリプションを処理します。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は、接続オブジェクトのコンテナー [にFWPM_ACTRL_SUBSCRIBEアクセス](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) する必要があります。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionsubscriptionsget0"} -->
## FwpmConnectionSubscriptionsGet0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionsubscriptionsget0
- Summary: 現在のすべての接続オブジェクト変更通知サブスクリプションの配列を取得します。

**FwpmConnectionSubscriptionsGet0** 関数は、現在のすべての接続オブジェクト変更通知サブスクリプションの配列を取得します。

### 構文

```cpp
DWORD FwpmConnectionSubscriptionsGet0(
  [in]  HANDLE                        engineHandle,
  [out] FWPM_CONNECTION_SUBSCRIPTION0 ***entries,
  [out] UINT32                        *numEntries
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[out] entries`

種類: [FWPM_CONNECTION_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_connection_subscription0)\*\*\*

現在の接続オブジェクト通知サブスクリプション。

`[out] numEntries`

種類: **UINT32\***

返されるエントリの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

返される配列 (ただし、配列内の個々のエントリではない) は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しを通じて解放する必要があります。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionunsubscribe0"} -->
## FwpmConnectionUnsubscribe0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmconnectionunsubscribe0
- Summary: 接続オブジェクト変更イベント サブスクリプションを取り消し、通知の受信を停止するために使用されます。

**FwpmConnectionUnsubscribe0** 関数は、接続オブジェクト変更イベント サブスクリプションを取り消し、通知の受信を停止するために使用されます。

### 構文

```cpp
DWORD FwpmConnectionUnsubscribe0(
  [in]      HANDLE engineHandle,
  [in, out] HANDLE eventsHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, out] eventsHandle`

型: **HANDLE**

サブスクライブされたイベント通知のハンドル。 これは、 [FwpmConnectionSubscribe0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmconnectionsubscribe0) の呼び出しから返されるハンドルです。

これは **NULL** である可能性があります。この場合、関数は無効になります。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

コールバックが現在呼び出されている場合、この関数は完了するまで戻りません。 したがって、この関数を呼び出すときは、コールバックがデッドロックを受け取ろうとする可能性のあるロックを保持しないでください。

セッションを閉じる前にサブスクリプションを解除する必要はありません。サブスクライブ セッションが終了すると、すべてのサブスクリプションが自動的に取り消されます。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmdynamickeywordsubscribe0"} -->
## FwpmDynamicKeywordSubscribe0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmdynamickeywordsubscribe0
- Summary: 特定の動的キーワード (keyword) アドレス ([FW_DYNAMIC_KEYWORD_ADDRESS0](/windows/win32/api/netfw/ns-netfw-fw_dynamic_keyword_address0)) オブジェクトへの変更に関する通知の配信を要求します。

特定の動的キーワード (keyword) アドレス (FW\_DYNAMIC\_KEYWORD\_ADDRESS0) オブジェクトへの変更に関する通知の配信[を](https://learn.microsoft.com/ja-jp/windows/win32/api/netfw/ns-netfw-fw_dynamic_keyword_address0)要求します。 渡されたフラグに基づいて、アドレスのサブセットに対してのみ通知を発生させることができます。

詳細とコード例については、「 [ファイアウォールの動的キーワード](https://learn.microsoft.com/ja-jp/windows/win32/ics/firewall-dynamic-keywords)」を参照してください。

### 構文

```cpp
DWORD FwpmDynamicKeywordSubscribe0(
  DWORD                          flags,
  FWPM_DYNAMIC_KEYWORD_CALLBACK0 callback,
  void                           *context,
  HANDLE                         *subscriptionHandle
);
```

### パラメーター

`flags`

型: \_In\_ **[DWORD](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

では、次の `fwpmu.h`フラグが定義されています。

**FWPM\_NOTIFY\_ADDRESSES\_AUTO\_RESOLVE** は、 [FW_DYNAMIC_KEYWORD_ADDRESS_FLAGS_AUTO_RESOLVE](https://learn.microsoft.com/ja-jp/windows/win32/api/netfw/ne-netfw-fw_dynamic_keyword_address_flags) フラグが設定されているオブジェクトに対してのみ通知が配信されることを示します。

**FWPM\_NOTIFY\_ADDRESSES\_NON\_AUTO\_RESOLVE**は、[FW_DYNAMIC_KEYWORD_ADDRESS_FLAGS_AUTO_RESOLVE](https://learn.microsoft.com/ja-jp/windows/win32/api/netfw/ne-netfw-fw_dynamic_keyword_address_flags) フラグが設定*されていない*オブジェクトに対してのみ通知が配信されることを示します。

**FWPM\_NOTIFY\_ADDRESSES\_AUTO\_RESOLVE**は、*すべての*動的キーワード (keyword)アドレス オブジェクトに対して通知が配信されることを示します。

`callback`

型: \_In\_ **[FWPM_DYNAMIC_KEYWORD_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_dynamic_keyword_callback0)**

実装するコールバック関数へのポインター。通知を配信する準備ができたときに呼び出されます。

`context`

型: \_In\_opt\_ **void\***

 省略可能なコンテキスト ポインター。 このポインターはコールバック関数に渡されます。

`subscriptionHandle`

型: \_Out\_ **[HANDLE](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)\***

ハンドルのアドレス。新しく作成されたサブスクリプションへのハンドルが設定されます。

### 戻り値

型: **[DWORD](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

関数が成功した場合は、 **ERROR\_SUCCESS**を返します。 それ以外の場合は、次のいずれかの値を返します。

| 戻り値 | 説明 |
| --- | --- |
| ERROR\_INVALID\_PARAMETER | *flags* 値は 0 です。 |

### 注釈

*AutoResolve 動的*キーワード (keyword) アドレスの通知は、オブジェクトが追加または削除されたときに配信されます。

*AutoResolve 以外の*動的キーワード (keyword) アドレスの通知は、オブジェクトが追加、削除、または更新されたときに配信されます。

コールバック関数にデータは提供されません。 システムで何が変更されたかに関する情報が必要な場合は、 **列挙** API を使用できます。

サブスクリプションが不要になったらハンドルを閉じる必要があります。 これを行うには、 [FwpmDynamicKeywordUnsubscribe0 関数を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmdynamickeywordunsubscribe0) 呼び出す必要があります。

[FWPM_DYNAMIC_KEYWORD_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_dynamic_keyword_callback0)の実装は、ThreadPool スレッドでスケジュールされ、他の待機操作に影響を与える可能性があるため、動的なキーワード (keyword) アドレス オブジェクトの変更に迅速に対応する必要があります。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 10 ビルド 20348 |
| **サポートされている最小のサーバー** | Windows 10 ビルド 20348 |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmdynamickeywordunsubscribe0"} -->
## FwpmDynamicKeywordUnsubscribe0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmdynamickeywordunsubscribe0
- Summary: 特定の動的キーワード (keyword) アドレス ([FW_DYNAMIC_KEYWORD_ADDRESS0](/windows/win32/api/netfw/ns-netfw-fw_dynamic_keyword_address0)) オブジェクトへの変更に関する通知の配信を取り消します。

特定の動的キーワード (keyword) アドレス (FW\_DYNAMIC\_KEYWORD\_ADDRESS0) オブジェクトへの変更に関する通知の配信[を](https://learn.microsoft.com/ja-jp/windows/win32/api/netfw/ns-netfw-fw_dynamic_keyword_address0)取り消します。

詳細とコード例については、「 [Firewall 動的キーワード](https://learn.microsoft.com/ja-jp/windows/win32/ics/firewall-dynamic-keywords)」を参照してください。

### 構文

```cpp
DWORD FwpmDynamicKeywordUnsubscribe0(
  HANDLE subscriptionHandle
);
```

### パラメーター

`subscriptionHandle`

型: \_In\_ **[HANDLE](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

[FwpmDynamicKeywordSubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmdynamickeywordsubscribe0) から返されたサブスクリプション ハンドル。

### 戻り値

種類: **[DWORD](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

関数が成功すると、 **ERROR\_SUCCESS**が返されます。

### 注釈

**FwpmDynamicKeywordUnsubscribe0** は、すべてのコールバック関数が完了するまで待機してから、 を返します。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 10 ビルド 20348 |
| **サポートされている最小のサーバー** | Windows 10 ビルド 20348 |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmengineclose0"} -->
## FwpmEngineClose0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineclose0
- Summary: フィルター エンジンへのセッションを閉じます。

**FwpmEngineClose0** 関数は、フィルター エンジンへのセッションを閉じます。

### 構文

```cpp
DWORD FwpmEngineClose0(
  [in] HANDLE engineHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | セッションは正常に閉じられました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

アプリケーションがシステム オブジェクトの追加または削除を完了した後、 **FwpmEngineClose0** 関数を呼び出して、フィルター エンジンへの開いているセッションを閉じることがあります。

フィルター エンジン セッションは、クライアント プロセスが終了したときにも閉じられます。

トランザクションが進行中の状態でこの関数が呼び出されると、トランザクションは中止されます。

**FwpmEngineClose0** は、FwpmEngineClose の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmenginegetoption0"} -->
## FwpmEngineGetOption0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmenginegetoption0
- Summary: フィルター エンジン オプションを取得します。

**FwpmEngineGetOption0** 関数は、フィルター エンジン オプションを取得します。

### 構文

```cpp
DWORD FwpmEngineGetOption0(
  [in]  HANDLE             engineHandle,
  [in]  FWPM_ENGINE_OPTION option,
  [out] FWP_VALUE0         **value
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] option`

種類: [FWPM_ENGINE_OPTION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ne-fwpmtypes-fwpm_engine_option)

取得するオプション。

`[out] value`

種類: [FWP_VALUE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_value0)\*\*

オプション値。 *value* パラメーターに含まれるデータ型が**FWP\_UINT32**されます。

*option* が**FWPM\_ENGINE\_COLLECT\_NET\_EVENTS**の場合、*値*は次のいずれかになります。

| 値 | 意味 |
| --- | --- |
| - 0 | ネットワーク イベントが収集されていません。 |
| - 1 | ネットワーク イベントが収集されています。 |

*option* が**FWPM\_ENGINE\_NET\_EVENT\_MATCH\_ANY\_KEYWORDS**の場合、*値*は次の値のビットごとの組み合わせになります。

| 値 | 意味 |
| --- | --- |
| - **FWPM\_NET\_EVENT\_KEYWORD\_INBOUND\_MCAST**<br>- 1 | 受信マルチキャスト ネットワーク イベントが収集されています。 |
| - **FWPM\_NET\_EVENT\_KEYWORD\_INBOUND\_BCAST**<br>- 2 | 受信ブロードキャスト ネットワーク イベントは収集されていません。 |

*オプション*が**FWPM\_ENGINE\_PACKET\_QUEUING** (Windows 8 および Windows Server 2012 でのみ使用可能) の場合、*値*は次のいずれかになります。

| 値 | 意味 |
| --- | --- |
| - **FWPM\_ENGINE\_OPTION\_PACKET\_QUEUE\_NONE**<br>- 0 | パケット キューが有効になっていません。 |
| - **FWPM\_ENGINE\_OPTION\_PACKET\_QUEUE\_INBOUND**<br>- 1 | 受信パケット キューが有効になっています。 |
| - **FWPM\_ENGINE\_OPTION\_PACKET\_QUEUE\_OUTBOUND**<br>- 2 | 送信パケット キューが有効になっています。 |

*オプション*が**FWPM\_ENGINE\_MONITOR\_IPSEC\_CONNECTIONS** (Windows 8 および Windows Server 2012 でのみ使用可能) の場合、*値*は次のいずれかになります。

| 値 | 意味 |
| --- | --- |
| - 0 | IPsec 接続監視機能が無効になっています。 IPsec 接続イベントまたは通知がログに記録されていません。 |
| - 1 | IPsec 接続監視機能が有効になっています。 新しい IPsec 接続イベントと通知がログに記録されています。 |

*オプション*が **(Windows 8** および Windows Server 2012 でのみ使用可能) FWPM\_ENGINE\_TXN\_WATCHDOG\_TIMEOUT\_IN\_MSEC場合、*値*は 1 つの WFP トランザクションの最大期間を指定する時間 (ミリ秒単位) になります。 この期間より長い時間がかかるトランザクションでは、ウォッチドッグ イベントがトリガーされます。

**FWPM\_ENGINE\_NAME\_CACHE** オプションは、内部使用のために予約されています。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | オプションが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) フィルター エンジンFWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmEngineGetOption0** は、FwpmEngineGetOption の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

##### 例

次の C++ の例は、 **FwpmEngineGetOption0** を使用して、ネットワーク イベントが収集されているかどうかを判断する方法を示しています。

```cpp
#include <windows.h>
#include <fwpmu.h>
#include <stdio.h>

#pragma comment(lib, "Fwpuclnt.lib")

void main()
{
    HANDLE engineHandle = NULL; 
    DWORD  result = ERROR_SUCCESS; 

    FWPM_ENGINE_OPTION option = FWPM_ENGINE_COLLECT_NET_EVENTS;
    FWP_VALUE0* fwpValue = NULL;

    result = FwpmEngineOpen0( NULL, RPC_C_AUTHN_WINNT, NULL, NULL, &engineHandle );
    if (result != ERROR_SUCCESS)
    {
        printf("FwpmEngineOpen0 failed.\n");
        return;
    }

    result = FwpmEngineGetOption0( engineHandle, option, &fwpValue);

    if (result != ERROR_SUCCESS)
    {
        printf("FwpmEngineGetOption0 failed.\n");
        return;
    }
    else if(fwpValue->type == FWP_UINT32)
    {
        if(fwpValue->uint32 == 1 ) 
            printf("Network events are being collected.\n");
        else
            printf("Network events are NOT being collected.\n");
    }
    else
        printf("Unexpected data type received.\n");

    FwpmFreeMemory0((void**)&fwpValue); 

    return;
}

```

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmenginegetsecurityinfo0"} -->
## FwpmEngineGetSecurityInfo0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmenginegetsecurityinfo0
- Summary: フィルター エンジンのセキュリティ記述子のコピーを取得します。

**FwpmEngineGetSecurityInfo0** 関数は、フィルター エンジンのセキュリティ記述子のコピーを取得します。

### 構文

```cpp
DWORD FwpmEngineGetSecurityInfo0(
  [in]            HANDLE               engineHandle,
  [in]            SECURITY_INFORMATION securityInfo,
  [out, optional] PSID                 *sidOwner,
  [out, optional] PSID                 *sidGroup,
  [out, optional] PACL                 *dacl,
  [out, optional] PACL                 *sacl,
  [out]           PSECURITY_DESCRIPTOR *securityDescriptor
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] securityInfo`

種類: **[SECURITY_INFORMATION](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/security-information)**

取得するセキュリティ情報の種類。

`[out, optional] sidOwner`

種類: **[PSID](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid)\***

返されたセキュリティ記述子の所有者セキュリティ識別子 (SID)。

`[out, optional] sidGroup`

種類: **[PSID](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid)\***

返されたセキュリティ記述子のプライマリ グループ セキュリティ識別子 (SID)。

`[out, optional] dacl`

種類: **[PACL](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-acl)\***

返されたセキュリティ記述子の随意アクセス制御リスト (DACL)。

`[out, optional] sacl`

種類: **[PACL](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-acl)\***

返されたセキュリティ記述子のシステム アクセス制御リスト (SACL)。

`[out] securityDescriptor`

種類: **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-security_descriptor)\***

返されたセキュリティ記述子。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | セキュリティ記述子が正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

返される *securityDescriptor* パラメーターは [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しを通じて解放する必要があります。 他の 4 つの (省略可能) 返されるパラメーターは、 *securityDescriptor* パラメーター内のアドレスを指しているため、解放しないでください。

この関数は、標準の Win32 [GetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-getsecurityinfo) 関数と同様に動作します。 呼び出し元には、 **GetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmEngineGetSecurityInfo0** は、FwpmEngineGetSecurityInfo の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

##### 例

次の C++ の例は、 **FwpmEngineGetSecurityInfo0** を使用したセキュリティ記述子オブジェクトの初期化を示しています。

```cpp
#include <windows.h>
#include <fwpmu.h>
#include <stdio.h>

#pragma comment(lib, "Fwpuclnt.lib")

void main()
{
    HANDLE engineHandle = NULL;
    DWORD  result = ERROR_SUCCESS;

    PSECURITY_DESCRIPTOR securityDescriptor;
    SECURITY_INFORMATION securityInfo = OWNER_SECURITY_INFORMATION;

    // Several functions that use the SECURITY_DESCRIPTOR structure require that this 
    // structure be aligned on a valid pointer boundary in memory. These boundaries 
    // vary depending on the type of processor used. 

    securityDescriptor = (PSECURITY_DESCRIPTOR) malloc(sizeof(SECURITY_DESCRIPTOR));

    result = FwpmEngineOpen0( NULL, RPC_C_AUTHN_WINNT, NULL, NULL, &engineHandle );
    if (result != ERROR_SUCCESS)
    {
        printf("FwpmEngineOpen0 failed.\n");
        return;
    }
    
    result = FwpmEngineGetSecurityInfo0(
                 engineHandle, 
                 securityInfo,
                 NULL,
                 NULL,
                 NULL,
                 NULL,
                 &securityDescriptor);

    if (result != ERROR_SUCCESS)
    {
        printf("FwpmEngineGetSecurityInfo0 failed.\n");
        return;
    }

    return;
}

```

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmengineopen0"} -->
## FwpmEngineOpen0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineopen0
- Summary: フィルター エンジンへのセッションを開きます。

**FwpmEngineOpen0** 関数は、フィルター エンジンへのセッションを開きます。

### 構文

```cpp
DWORD FwpmEngineOpen0(
  [in, optional] const wchar_t             *serverName,
  [in]           UINT32                    authnService,
  [in, optional] SEC_WINNT_AUTH_IDENTITY_W *authIdentity,
  [in, optional] const FWPM_SESSION0       *session,
  [out]          HANDLE                    *engineHandle
);
```

### パラメーター

`[in, optional] serverName`

型: **const wchar\_t\***

この値は **NULL** である必要があります。

`[in] authnService`

種類: **UINT32**

使用する認証サービスを指定します。 許可されるサービスはRPC\_C\_AUTHN\_WINNTされ、RPC\_C\_AUTHN\_DEFAULTされます。

`[in, optional] authIdentity`

種類: **[SEC_WINNT_AUTH_IDENTITY_A](https://learn.microsoft.com/ja-jp/windows/win32/api/rpcdce/ns-rpcdce-sec_winnt_auth_identity_a)\***

フィルター エンジンにアクセスするための認証と承認の資格情報。 このポインターは省略可能であり、 **NULL** にすることができます。 このポインターが **NULL の**場合は、呼び出し元のスレッドの資格情報が使用されます。

`[in, optional] session`

種類: [FWPM_SESSION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_session0)\*

開いているセッションのセッション固有のパラメーター。 このポインターは省略可能であり、 **NULL** にすることができます。

`[out] engineHandle`

種類: **HANDLE\***

フィルター エンジンへの開いているセッションのハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | セッションが正常に開始されました。 |
| - **FWP\_E\_ALREADY\_EXISTS**<br>- 0x80320009 | 指定した **sessionKey** を持つセッションが既に開かれています。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

ユーザー アプリケーションは **FwpmEngineOpen0** を呼び出して、フィルター オブジェクトを追加または削除する前に、フィルター エンジンへのセッションを開くためのハンドルを取得する必要があります。 他のほとんどの Windows フィルター プラットフォーム管理機能では、フィルター エンジンへのオープン セッションのハンドルも必要です。

プログラムが終了すると、セッションは自動的に閉じられます。 セッションを明示的に閉じるには、 [FwpmEngineClose0 を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineclose0)呼び出します。

*セッション*の場合。**flags** が**FWPM\_SESSION\_FLAG\_DYNAMIC**に設定されている場合、セッション中に追加されたすべての WFP オブジェクトは、セッションの終了時に自動的に削除されます。 セッションが動的でない場合、呼び出し元はセッション中に追加されたすべての WFP オブジェクトを明示的に削除する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) フィルター エンジンFWPM\_ACTRL\_OPENアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmEngineOpen0** は、偽装されていないモードでのみ使用することを目的としています。

**FwpmEngineOpen0** は、FwpmEngineOpen の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

##### 例

次の C++ の例では **、FwpmEngineOpen0** を使用してフィルター セッションを開きます。

```cpp
// Open a session to the filter engine
        
HANDLE    engineHandle = NULL;
DWORD    result = ERROR_SUCCESS; 

printf("Opening the filter engine.\n");
        
result = FwpmEngineOpen0(
    NULL, 
    RPC_C_AUTHN_WINNT, 
    NULL,
    NULL, 
    &engineHandle );

if (result != ERROR_SUCCESS)
    printf("FwpmEngineOpen0 failed. Return value: %d.\n", result); 
else
    printf("Filter engine opened successfully.\n");

```

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmenginesetoption0"} -->
## FwpmEngineSetOption0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmenginesetoption0
- Summary: フィルター エンジンの設定を変更します。

**FwpmEngineSetOption0** 関数は、フィルター エンジンの設定を変更します。

### 構文

```cpp
DWORD FwpmEngineSetOption0(
  [in] HANDLE             engineHandle,
  [in] FWPM_ENGINE_OPTION option,
  [in] const FWP_VALUE0   *newValue
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] option`

種類: [FWPM_ENGINE_OPTION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ne-fwpmtypes-fwpm_engine_option)

設定するオプション。

`[in] newValue`

種類: [FWP_VALUE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_value0)\*

新しいオプション値。 *newValue* パラメーターに含まれるデータ型は**、FWP\_UINT32**する必要があります。

*オプション*が**FWPM\_ENGINE\_COLLECT\_NET\_EVENTS**場合、*newValue* は次のいずれかになります。

| 値 | 意味 |
| --- | --- |
| - 0 | ネットワーク イベントを収集しないでください。 |
| - 1 | ネットワーク イベントを収集します。 これが既定の設定です。 |

*option* が**FWPM\_ENGINE\_NET\_EVENT\_MATCH\_ANY\_KEYWORDS**場合、*newValue* は 0 (ゼロ) または次の値のビットごとの組み合わせである必要があります。
**メモ***newValue* が 0 の場合、受信マルチキャストイベントとブロードキャスト イベントのコレクションは無効になります。 これが既定の設定です。

| 値 | 意味 |
| --- | --- |
| - **FWPM\_NET\_EVENT\_KEYWORD\_INBOUND\_MCAST**<br>- 1 | 受信マルチキャスト ネットワーク イベントを収集します。 |
| - **FWPM\_NET\_EVENT\_KEYWORD\_INBOUND\_BCAST**<br>- 2 | 受信ブロードキャスト ネットワーク イベントを収集します。 |

*オプション*が**FWPM\_ENGINE\_PACKET\_QUEUING**されている場合 (Windows 8 および Windows Server 2012 でのみ使用できます)、*newValue* は次のいずれかである必要があります。

| 値 | 意味 |
| --- | --- |
| - **FWPM\_ENGINE\_OPTION\_PACKET\_QUEUE\_NONE**<br>- 0 | パケット キューを有効にしないでください。 |
| - **FWPM\_ENGINE\_OPTION\_PACKET\_QUEUE\_INBOUND**<br>- 1 | 受信パケット キューを有効にします。 |
| - **FWPM\_ENGINE\_OPTION\_PACKET\_QUEUE\_OUTBOUND**<br>- 2 | 送信パケット キューを有効にします。 |

*オプション*が**FWPM\_ENGINE\_MONITOR\_IPSEC\_CONNECTIONS**されている場合 (Windows 8 および Windows Server 2012 でのみ使用できます)、*newValue* は次のようになります。 (**FwpmEngineSetOption0** を使用して接続を有効にすることができますが、無効にしようとすると **FWP\_E\_STILL\_ON ERROR** で失敗します)。

| 値 | 意味 |
| --- | --- |
| - 1 | IPsec 接続監視機能が有効になります。 新しい IPsec 接続イベントは、送信された通知と共にログに記録されます。 |

*オプション*が**FWPM\_ENGINE\_TXN\_WATCHDOG\_TIMEOUT\_IN\_MSEC**されている場合 (Windows 8 および Windows Server 2012 でのみ使用できます)、*newValue* は、1 つの WFP トランザクションの最大期間を指定する時間 (ミリ秒単位) にする必要があります。 この期間より長くかかるトランザクションは、ウォッチドッグ イベントをトリガーします。

**FWPM\_ENGINE\_NAME\_CACHE** オプションは、内部使用のために予約されています。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | オプションが正常に設定されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、動的セッション内から呼び出すことはできません。 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。 セッションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) フィルター エンジンFWPM\_ACTRL\_WRITEアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

ネットワーク イベント収集の既定の設定は次のとおりです。

- 送信、すべての (ユニキャスト、マルチキャスト、ブロードキャスト) イベントが収集されます。
- 受信、ユニキャスト イベントのみが収集されます。

 ネットワーク イベント収集の設定は、再起動後も保持されます。
受信ブロードキャストまたはマルチキャスト ネットワーク イベントを収集するには、次の処理を行います。

1. *オプション*を FWPM\_ENGINE\_COLLECT\_NET\_EVENTS に設定し、*newValue* を 1 に設定して **FwpmEngineSetOption0** を呼び出します。
2. **FwpmEngineSetOption0** を呼び出し、*オプション*を FWPM\_ENGINE\_NET\_EVENT\_MATCH\_ANY\_KEYWORDS に設定し、*newValue* パラメーターを FWPM\_NET\_EVENT\_KEYWORD\_INBOUND\_MCAST または FWPM\_NET\_EVENT\_KEYWORD\_INBOUND\_BCAST に設定します。

 受信ブロードキャストまたはマルチキャスト ネットワーク イベントの収集を停止するには、次の処理を行います。
- *オプション*を FWPM\_ENGINE\_NET\_EVENT\_MATCH\_ANY\_KEYWORDS に設定し、*newValue* パラメーターを 0 (ゼロ) に設定して **FwpmEngineSetOption0** を呼び出します。

 ネットワーク イベント 収集 (FWPM\_ENGINE\_COLLECT\_NET\_EVENTS) を無効にして再度有効にしても、受信ブロードキャスト イベントとマルチキャスト イベントのコレクションはリセットされません。
**FwpmEngineSetOption0** は、FwpmEngineSetOption の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmenginesetsecurityinfo0"} -->
## FwpmEngineSetSecurityInfo0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmenginesetsecurityinfo0
- Summary: フィルター エンジンのセキュリティ記述子に指定されたセキュリティ情報を設定します。

**FwpmEngineSetSecurityInfo0** 関数は、フィルター エンジンのセキュリティ記述子に指定されたセキュリティ情報を設定します。

### 構文

```cpp
DWORD FwpmEngineSetSecurityInfo0(
  [in]           HANDLE               engineHandle,
  [in]           SECURITY_INFORMATION securityInfo,
  [in, optional] const SID            *sidOwner,
  [in, optional] const SID            *sidGroup,
  [in, optional] const ACL            *dacl,
  [in, optional] const ACL            *sacl
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] securityInfo`

種類: **[SECURITY_INFORMATION](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/security-information)**

設定するセキュリティ情報の種類。

`[in, optional] sidOwner`

型: **const [SID](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid)\***

セキュリティ記述子で設定する所有者のセキュリティ識別子 (SID)。

`[in, optional] sidGroup`

型: **const [SID](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid)\***

セキュリティ記述子で設定するグループの SID。

`[in, optional] dacl`

型: **const [ACL](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-acl)\***

セキュリティ記述子で設定する随意アクセス制御リスト (DACL)。

`[in, optional] sacl`

型: **const [ACL](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-acl)\***

セキュリティ記述子で設定するシステム アクセス制御リスト (SACL)。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | セキュリティ記述子が正常に設定されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

**FwpmEngineSetSecurityInfo0** は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

**FwpmEngineSetSecurityInfo0 は** 、標準の Win32 [SetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-setsecurityinfo) 関数と同様に動作します。 呼び出し元には **、SetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmEngineSetSecurityInfo0** は、FwpmEngineSetSecurityInfo の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmfilteradd0"} -->
## FwpmFilterAdd0 関数 (fwpmu.h)  - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfilteradd0
- Summary: 新しいフィルター オブジェクトをシステムに追加します。

**FwpmFilterAdd0** 関数は、新しいフィルター オブジェクトをシステムに追加します。

### 構文

```cpp
DWORD FwpmFilterAdd0(
  [in]            HANDLE               engineHandle,
  [in]            const FWPM_FILTER0   *filter,
  [in, optional]  PSECURITY_DESCRIPTOR sd,
  [out, optional] UINT64               *id
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] filter`

種類: **[FWPM_FILTER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter0)**\*

追加するフィルター オブジェクト。

`[in, optional] sd`

種類: **[SECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/win32/api/winnt/ns-winnt-security_descriptor)**

フィルター オブジェクトに関するセキュリティ情報。

`[out, optional] id`

型: **UINT64**\*

このフィルターのランタイム識別子。

### 戻り値

型: **DWORD**

| リターン コード/値 | 説明 |
| --- | --- |
| ERROR\_SUCCESS 0 | フィルターが正常に追加されました。 |
| ERROR\_INVALID\_SECURITY\_DESCR 0x8007053A | セキュリティ記述子構造が無効です。 または、フィルター条件に絶対形式のセキュリティ記述子が含まれています。 |
| FWP\_E\_CALLOUT\_NOTIFICATION\_FAILED 0x80320037 | 呼び出し元は吹き出しフィルターを追加し、吹き出しは通知ルーチンからエラーを返しました。 |
| FWP\_E\_\* エラー コード 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| RPC\_\* エラー コード 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

**FwpmFilterAdd0 は** 、システム内のすべてのフィルターレイヤーで、指定したサブレイヤーにフィルターを追加します。

[FWPM_FILTER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter0)構造体の一部のフィールドは、呼び出し元ではなくシステムによって割り当てられ、**FwpmFilterAdd0** の呼び出しでは無視されます。

呼び出し元が **NULL** セキュリティ記述子を提供する場合、システムは既定のセキュリティ記述子を割り当てます。

特定の場所への接続をブロックするには、[FWPM_LAYER_ALE_AUTH_CONNECT_V](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_action0)\* レイヤーでローカル アドレスを指定するFWP\_ACTION\_BLOCK フィルターを追加するか、[FWPM_LAYER_ALE_RESOURCE_ASSIGNMENT_V*](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/management-filtering-layer-identifiers-) レイヤーでローカル アドレスを指定せずに**FWP\_ACTION\_BLOCK** フィルターを追加します。

注意

リソース割り当てレイヤーでローカル アドレスが指定されている場合、アドレス、アドレスの種類、ポートが [FWP_EMPTY](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_data_type)として返される可能性があるため、暗黙的なバインドは成功します。

[FWPM_FILTER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter0)構造体では、ブート時または永続的なフィルターとしてフィルターにラベルを付けることができます。 ブート時フィルターは、TCP/IP ドライバーの起動時に基本フィルター エンジン (BFE) に追加され、BFE の初期化が完了すると削除されます。 永続オブジェクトは、BFE の開始時に追加されます。

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**では失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元には、次のアクセス権が必要です。

- フィルターのコンテナーへのアクセスを[FWPM_ACTRL_ADD](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers)する
- プロバイダーへのアクセスを[FWPM_ACTRL_ADD_LINK](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers)する (存在する場合)
- 該当するレイヤーへのアクセスを[FWPM_ACTRL_ADD_LINK](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers)する
- 適用可能なサブレイヤーへのアクセスを[FWPM_ACTRL_ADD_LINK](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers)する
- 吹き出[しへのFWPM_ACTRL_ADD_LINK](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers)アクセス (存在する場合)
- プロバイダー コンテキストへのアクセスを[FWPM_ACTRL_ADD_LINK](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers)します (存在する場合)。

詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

吹き出しを参照するフィルターを追加するには、次の順序で関数を呼び出します。

- [FwpsCalloutRegister0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/fwpsk/nf-fwpsk-fwpscalloutregister0) (Windows Driver Kit (WDK) に記載されている) を呼び出して、吹き出しをフィルター エンジンに登録します。
- [FwpmCalloutAdd0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmcalloutadd0) を呼び出して、吹き出しをシステムに追加します。
- **FwpmFilterAdd0** を呼び出して、吹き出しを参照するフィルターをシステムに追加します。

既定では、追加されたがフィルター エンジンにまだ登録されていない吹き出しを参照するフィルターは、ブロック フィルターとして扱われます。

**FwpmFilterAdd0** は、FwpmFilterAdd の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

##### 例

次の C++ の例は、 **FwpmFilterAdd0** を使用してフィルターを初期化して追加する方法を示しています。 具体的には、すべてのアプリケーションの IP V4 上のトラフィックをブロックします。

```cpp

// Add filter to block traffic on IP V4 for all applications. 
//
FWPM_FILTER0      fwpFilter;
FWPM_SUBLAYER0    fwpFilterSubLayer;  

RtlZeroMemory(&fwpFilter, sizeof(FWPM_FILTER0));

fwpFilter.layerKey = FWPM_LAYER_ALE_AUTH_RECV_ACCEPT_V4;
fwpFilter.action.type = FWP_ACTION_BLOCK;

if (&fwpFilterSubLayer.subLayerKey != NULL)
    fwpFilter.subLayerKey = fwpFilterSubLayer.subLayerKey;

fwpFilter.weight.type = FWP_EMPTY; // auto-weight.
fwpFilter.numFilterConditions = 0; // this applies to all application traffic
fwpFilter.displayData.name = L"Receive/Accept Layer Block";
fwpFilter.displayData.description = L"Filter to block all inbound connections.";

printf("Adding filter to block all inbound connections.\n");
result = FwpmFilterAdd0(engineHandle, &fwpFilter, NULL, NULL);

if (result != ERROR_SUCCESS)
    printf("FwpmFilterAdd0 failed. Return value: %d.\n", result);
else
    printf("Filter added successfully.\n");

```

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltercreateenumhandle0"} -->
## FwpmFilterCreateEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltercreateenumhandle0
- Summary: フィルター オブジェクトのセットを列挙するために使用するハンドルを作成します。

**FwpmFilterCreateEnumHandle0** 関数は、フィルター オブジェクトのセットを列挙するために使用されるハンドルを作成します。

### 構文

```cpp
DWORD FwpmFilterCreateEnumHandle0(
  [in]           HANDLE                           engineHandle,
  [in, optional] const FWPM_FILTER_ENUM_TEMPLATE0 *enumTemplate,
  [out]          HANDLE                           *enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] enumTemplate`

種類: [FWPM_FILTER_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_enum_template0)\*

列挙を選択的に制限するテンプレート。

`[out] enumHandle`

種類: **HANDLE\***

フィルター列挙のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*enumTemplate* が **NULL の**場合は、すべてのフィルターが返されます。

列挙子は "ライブ" ではありません。 **つまり、FwpmFilterCreateEnumHandle0** の呼び出しが返された後にシステムに加えられた変更は反映されません。 結果が最新であることを確認する必要がある場合は、同じ明示的なトランザクション内から **FwpmFilterCreateEnumHandle0** と [FwpmFilterEnum0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfilterenum0) を呼び出す必要があります。

呼び出し元は、 [FwpmFilterDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfilterdestroyenumhandle0) の呼び出しによって返されたハンドルを解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) フィルターのコンテナーにFWPM\_ACTRL\_ENUMアクセスし、フィルターへのアクセス **FWPM\_ACTRL\_READ** 必要があります。 呼び出し元が **FWPM\_ACTRL\_READ** アクセス権を持つフィルターのみが返されます。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmFilterCreateEnumHandle0** は、FwpmFilterCreateEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterdeletebyid0"} -->
## FwpmFilterDeleteById0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterdeletebyid0
- Summary: システムからフィルター オブジェクトを削除します。 (FwpmFilterDeleteById0)

**FwpmFilterDeleteById0** 関数は、システムからフィルター オブジェクトを削除します。

### 構文

```cpp
DWORD FwpmFilterDeleteById0(
  [in] HANDLE engineHandle,
  [in] UINT64 id
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

型: **UINT64**

システムから削除されるオブジェクトのランタイム識別子。 この値は [FwpmFilterAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfilteradd0) 関数によって返されます。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | フィルターが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**では失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、対応するオブジェクトが同じセッション中に追加された場合、動的セッション内で呼び出すことができます。 別の動的セッション中に追加されたオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_WRONG\_SESSION**で失敗します。 動的セッション中に追加されなかったオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。

呼び出し元には、フィルターへの [DELETE](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/standard-access-rights) アクセス権が必要です。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmFilterDeleteById0** は、FwpmFilterDeleteById の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterdeletebykey0"} -->
## FwpmFilterDeleteByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterdeletebykey0
- Summary: システムからフィルター オブジェクトを削除します。 (FwpmFilterDeleteByKey0)

**FwpmFilterDeleteByKey0** 関数は、システムからフィルター オブジェクトを削除します。

### 構文

```cpp
DWORD FwpmFilterDeleteByKey0(
  [in] HANDLE     engineHandle,
  [in] const GUID *key
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] key`

型: **const GUID\***

システムから削除されるオブジェクトの一意識別子。 これは、アプリケーションがこのオブジェクトに [対して FwpmFilterAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfilteradd0) を呼び出したときに指定されたのと同じ GUID です。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | フィルターが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**では失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、対応するオブジェクトが同じセッション中に追加された場合、動的セッション内で呼び出すことができます。 別の動的セッション中に追加されたオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_WRONG\_SESSION**で失敗します。 動的セッション中に追加されなかったオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。

呼び出し元には、フィルターへの [DELETE](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/standard-access-rights) アクセス権が必要です。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmFilterDeleteByKey0** は、FwpmFilterDeleteByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterdestroyenumhandle0"} -->
## FwpmFilterDestroyEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterdestroyenumhandle0
- Summary: FwpmFilterCreateEnumHandle0 によって返されるハンドルを解放します。 (FwpmFilterDestroyEnumHandle0)

**FwpmFilterDestroyEnumHandle0** 関数は[、FwpmFilterCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfiltercreateenumhandle0) によって返されるハンドルを解放します。

### 構文

```cpp
DWORD FwpmFilterDestroyEnumHandle0(
  [in] HANDLE engineHandle,
  [in] HANDLE enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[FwpmFilterCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfiltercreateenumhandle0) の呼び出しによって作成されたフィルター列挙のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

**FwpmFilterDestroyEnumHandle0** は、FwpmFilterDestroyEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterenum0"} -->
## FwpmFilterEnum0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterenum0
- Summary: フィルター列挙子から結果の次のページを返します。

**FwpmFilterEnum0** 関数は、フィルター列挙子から結果の次のページを返します。

### 構文

```cpp
DWORD FwpmFilterEnum0(
  [in]  HANDLE       engineHandle,
  [in]  HANDLE       enumHandle,
  [in]  UINT32       numEntriesRequested,
  [out] FWPM_FILTER0 ***entries,
  [out] UINT32       *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[FwpmFilterCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfiltercreateenumhandle0) の呼び出しによって作成されたフィルター列挙のハンドル。

`[in] numEntriesRequested`

種類: **UINT32**

要求されたフィルター オブジェクトの数。

`[out] entries`

種類: [FWPM_FILTER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_filter0)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

型: **UINT32\***

返されるフィルター オブジェクトの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | フィルターが正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙体は使い果たされます。

返されるエントリの配列 (個々のエントリ自体ではなく) は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって解放する必要があります。

同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目に続く項目の次のセットが返されます。

**FwpmFilterEnum0 は**、列挙ハンドルの作成時に取得されたフィルターのスナップショットで機能します。

**FwpmFilterEnum0** は、FwpmFilterEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltergetbyid0"} -->
## FwpmFilterGetById0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltergetbyid0
- Summary: フィルター オブジェクトを取得します。 (FwpmFilterGetById0)

**FwpmFilterGetById0** 関数は、フィルター オブジェクトを取得します。

### 構文

```cpp
DWORD FwpmFilterGetById0(
  [in]  HANDLE       engineHandle,
  [in]  UINT64       id,
  [out] FWPM_FILTER0 **filter
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

型: **UINT64**

目的のオブジェクトのランタイム識別子。 この識別子は、アプリケーションがこのオブジェクトの [FwpmFilterAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfilteradd0) を呼び出したときにシステムから受信されました。

`[out] filter`

種類: [FWPM_FILTER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_filter0)\*\*

フィルター情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | フィルターが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

呼び出し元は、フィルター [FWPM_ACTRL_READ](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) アクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmFilterGetById0** は、FwpmFilterGetById の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltergetbykey0"} -->
## FwpmFilterGetByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltergetbykey0
- Summary: フィルター オブジェクトを取得します。 (FwpmFilterGetByKey0)

**FwpmFilterGetByKey0** 関数は、フィルター オブジェクトを取得します。

### 構文

```cpp
DWORD FwpmFilterGetByKey0(
  [in]  HANDLE       engineHandle,
  [in]  const GUID   *key,
  [out] FWPM_FILTER0 **filter
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] key`

型: **const GUID\***

フィルターの一意識別子。 この GUID は、アプリケーションがこのオブジェクトに[対して FwpmFilterAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfilteradd0) を呼び出したときに*、filter* パラメーターの **filterKey** メンバーで指定されました。

`[out] filter`

種類: [FWPM_FILTER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_filter0)\*\*

フィルター情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | フィルターが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

呼び出し元には、フィルターへのアクセス [FWPM_ACTRL_READ](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) 必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmFilterGetByKey0** は、FwpmFilterGetByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltergetsecurityinfobykey0"} -->
## FwpmFilterGetSecurityInfoByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltergetsecurityinfobykey0
- Summary: フィルター オブジェクトのセキュリティ記述子のコピーを取得します。

**FwpmFilterGetSecurityInfoByKey0** 関数は、フィルター オブジェクトのセキュリティ記述子のコピーを取得します。

### 構文

```cpp
DWORD FwpmFilterGetSecurityInfoByKey0(
  [in]            HANDLE               engineHandle,
  [in, optional]  const GUID           *key,
  [in]            SECURITY_INFORMATION securityInfo,
  [out, optional] PSID                 *sidOwner,
  [out, optional] PSID                 *sidGroup,
  [out, optional] PACL                 *dacl,
  [out, optional] PACL                 *sacl,
  [out]           PSECURITY_DESCRIPTOR *securityDescriptor
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] key`

型: **const GUID\***

フィルターの一意識別子。 この GUID は、アプリケーションがこのオブジェクトに[対して FwpmFilterAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfilteradd0) を呼び出したときに*、filter* パラメーターの **filterKey** メンバーで指定されました。

`[in] securityInfo`

種類: **[SECURITY_INFORMATION](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/security-information)**

取得するセキュリティ情報の種類。

`[out, optional] sidOwner`

種類: **[PSID](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid)\***

返されたセキュリティ記述子の所有者セキュリティ識別子 (SID)。

`[out, optional] sidGroup`

種類: **[PSID](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid)\***

返されたセキュリティ記述子のプライマリ グループ セキュリティ識別子 (SID)。

`[out, optional] dacl`

種類: **[PACL](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-acl)\***

返されたセキュリティ記述子の随意アクセス制御リスト (DACL)。

`[out, optional] sacl`

種類: **[PACL](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-acl)\***

返されたセキュリティ記述子のシステム アクセス制御リスト (SACL)。

`[out] securityDescriptor`

種類: **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-security_descriptor)\***

返されたセキュリティ記述子。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | セキュリティ記述子が正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*キー* パラメーターが **NULL** の場合、または **NULL** GUID の場合、この関数はフィルター コンテナーのセキュリティ情報を管理します。

返される *securityDescriptor* パラメーターは [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しを通じて解放する必要があります。 他の 4 つの (省略可能) 返されるパラメーターは、 *securityDescriptor* パラメーター内のアドレスを指しているため、解放しないでください。

この関数は、標準の Win32 [GetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-getsecurityinfo) 関数と同様に動作します。 呼び出し元には、 **GetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmFilterGetSecurityInfoByKey0** は、FwpmFilterGetSecurityInfoByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltersetsecurityinfobykey0"} -->
## FwpmFilterSetSecurityInfoByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltersetsecurityinfobykey0
- Summary: フィルター オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。

**FwpmFilterSetSecurityInfoByKey0** 関数は、フィルター オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。

### 構文

```cpp
DWORD FwpmFilterSetSecurityInfoByKey0(
  [in]           HANDLE               engineHandle,
  [in, optional] const GUID           *key,
  [in]           SECURITY_INFORMATION securityInfo,
  [in, optional] const SID            *sidOwner,
  [in, optional] const SID            *sidGroup,
  [in, optional] const ACL            *dacl,
  [in, optional] const ACL            *sacl
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] key`

型: **const GUID\***

フィルターの一意識別子。 この GUID は、アプリケーションがこのオブジェクトに[対して FwpmFilterAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfilteradd0) を呼び出したときに*、filter* パラメーターの **filterKey** メンバーで指定されました。

`[in] securityInfo`

種類: **[SECURITY_INFORMATION](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/security-information)**

設定するセキュリティ情報の種類。

`[in, optional] sidOwner`

型: **const [SID](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid)\***

セキュリティ記述子に設定する所有者のセキュリティ識別子 (SID)。

`[in, optional] sidGroup`

型: **const [SID](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid)\***

セキュリティ記述子に設定するグループの SID。

`[in, optional] dacl`

型: **const [ACL](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-acl)\***

セキュリティ記述子に設定する随意アクセス制御リスト (DACL)。

`[in, optional] sacl`

型: **const [ACL](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-acl)\***

セキュリティ記述子に設定するシステム アクセス制御リスト (SACL)。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | セキュリティ記述子が正常に設定されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*キー* パラメーターが **NULL** の場合、または **NULL** GUID の場合、この関数はフィルター コンテナーのセキュリティ情報を管理します。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、対応するオブジェクトが同じセッション中に追加された場合、動的セッション内で呼び出すことができます。 別の動的セッション中に追加されたオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_WRONG\_SESSION**で失敗します。 動的セッション中に追加されなかったオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。

この関数は、標準の Win32 [SetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-setsecurityinfo) 関数と同様に動作します。 呼び出し元には **、SetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmFilterSetSecurityInfoByKey0** は、FwpmFilterSetSecurityInfoByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltersubscribechanges0"} -->
## FwpmFilterSubscribeChanges0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltersubscribechanges0
- Summary: 特定のフィルターの変更に関する通知の配信を要求するために使用されます。

**FwpmFilterSubscribeChanges0** 関数は、特定のフィルターの変更に関する通知の配信を要求するために使用されます。

### 構文

```cpp
DWORD FwpmFilterSubscribeChanges0(
  [in]           HANDLE                          engineHandle,
  [in]           const FWPM_FILTER_SUBSCRIPTION0 *subscription,
  [in]           FWPM_FILTER_CHANGE_CALLBACK0    callback,
  [in, optional] void                            *context,
  [out]          HANDLE                          *changeHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] subscription`

種類: [FWPM_FILTER_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_subscription0)\*

配信する通知。

`[in] callback`

種類: **[FWPM_FILTER_CHANGE_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-fwpm_filter_change_callback0)**

通知を配信する準備ができたときに呼び出される関数ポインター。

`[in, optional] context`

型: **void\***

省略可能なコンテキスト ポインター。 このポインターは、変更の詳細と共に *コールバック* 関数に渡されます。

`[out] changeHandle`

種類: **HANDLE\***

新しく作成されたサブスクリプションを処理します。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

サブスクライバーは、サブスクライブに使用されたのと同じセッション ハンドルで行われた変更に関する通知を受け取りません。 これは、サブスクライバーは自分で行った変更を既に把握しているため、他のユーザーが行った変更のみを表示する必要があるためです。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元には [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) フィルターのコンテナーへのアクセスとフィルターへのアクセス **FWPM\_ACTRL\_READ** FWPM\_ACTRL\_SUBSCRIBE必要があります。 サブスクライバーは、アクセスが **FWPM\_ACTRL\_READ** フィルターについてのみ通知を受け取ります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmFilterSubscribeChanges0** は、FwpmFilterSubscribeChanges の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltersubscriptionsget0"} -->
## FwpmFilterSubscriptionsGet0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfiltersubscriptionsget0
- Summary: 現在のすべてのフィルター変更通知サブスクリプションの配列を取得します。

**FwpmFilterSubscriptionsGet0** 関数は、現在のすべてのフィルター変更通知サブスクリプションの配列を取得します。

### 構文

```cpp
DWORD FwpmFilterSubscriptionsGet0(
  [in]  HANDLE                    engineHandle,
  [out] FWPM_FILTER_SUBSCRIPTION0 ***entries,
  [out] UINT32                    *numEntries
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[out] entries`

種類: [FWPM_FILTER_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_subscription0)\*\*\*

現在のフィルター変更通知サブスクリプション。

`[out] numEntries`

型: **UINT32\***

返されるエントリの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

返される配列 (配列内の個々のエントリではない) は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しを通じて解放する必要があります。

呼び出し元は [、フィルターの](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) コンテナーにFWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmFilterSubscriptionsGet0** は、FwpmFilterSubscriptionsGet の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterunsubscribechanges0"} -->
## FwpmFilterUnsubscribeChanges0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfilterunsubscribechanges0
- Summary: フィルター変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。

**FwpmFilterUnsubscribeChanges0** 関数は、フィルター変更サブスクリプションをキャンセルし、変更通知の受信を停止するために使用されます。

### 構文

```cpp
DWORD FwpmFilterUnsubscribeChanges0(
  [in] HANDLE engineHandle,
  [in] HANDLE changeHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] changeHandle`

型: **HANDLE**

サブスクライブされた変更通知のハンドル。 これは、 [FwpmFilterSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfiltersubscribechanges0) の呼び出しによって返されるハンドルです。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

コールバックが現在呼び出されている場合、この関数は完了するまで戻りません。 したがって、この関数を呼び出すときは、コールバックがデッドロックを受け取ろうとする可能性のあるロックを保持しないでください。

セッションを閉じる前にサブスクリプションを解除する必要はありません。サブスクライブ セッションが終了すると、すべてのサブスクリプションが自動的に取り消されます。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

**FwpmFilterUnsubscribeChanges0** は、FwpmFilterUnsubscribeChanges の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmfreememory0"} -->
## FwpmFreeMemory0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfreememory0
- Summary: Windows フィルタリング プラットフォーム (WFP) 関数によって割り当てられたメモリ リソースを解放するために使用されます。

**FwpmFreeMemory0** 関数は、Windows フィルタリング プラットフォーム (WFP) 関数によって割り当てられたメモリ リソースを解放するために使用されます。

### 構文

```cpp
void FwpmFreeMemory0(
  [in, out] void **p
);
```

### パラメーター

`[in, out] p`

型: **void\*\***

解放するポインターのアドレス。

### 戻り値

なし

### 解説

**FwpmFreeMemory0** は、**FwpmFilterGetByKey0** など、さまざまな **Fwpm\*** 関数によって返されるメモリを解放するために使用されます。

**Fwpm\*** 関数 ( **FwpmCalloutCreateEnumHandle0** など) を返す HANDLE には、メモリを解放するための特定の関数があります。

呼び出し元が無効なポインターを渡した場合、動作は未定義です。

**FwpmFreeMemory0** は、FwpmFreeMemory の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmgetappidfromfilename0"} -->
## FwpmGetAppIdFromFileName0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmgetappidfromfilename0
- Summary: ファイル名からアプリケーション識別子を取得します。

**FwpmGetAppIdFromFileName0**  関数は、ファイル名からアプリケーション識別子を取得します。

### 構文

```cpp
DWORD FwpmGetAppIdFromFileName0(
  [in]  PCWSTR        fileName,
  [out] FWP_BYTE_BLOB **appId
);
```

### パラメーター

`[in] fileName`

型: **const wchar\_t\***

アプリケーション識別子の取得元となるファイル名。

`[out] appId`

種類: [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob)\*\*

取得したアプリケーション識別子。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | アプリケーション識別子が正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

**FwpmGetAppIdFromFileName0**  は、FwpmGetAppIdFromFileName の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

##### 例

次の C++ の例は、 **FwpmGetAppIdFromFileName0** を使用してアプリケーション識別子を取得する方法を示しています。

```cpp
#include <windows.h>
#include <fwpmu.h>
#include <stdio.h>

#pragma comment(lib, "Fwpuclnt.lib")

// Hard-coded file name for demonstration purposes.
#define FILE_PATH1 L"C:\\Program Files\\SomeAppFolder\\SomeApplication.exe"

int main()
{
    DWORD  result = ERROR_SUCCESS; 
    
    FWP_BYTE_BLOB *fwpApplicationByteBlob = NULL;
     
    printf("Retrieving Id for application to allow through firewall.\n");
    result = FwpmGetAppIdFromFileName0(FILE_PATH1, &fwpApplicationByteBlob);

    if (result != ERROR_SUCCESS)
    {
        printf("FwpmGetAppIdFromFileName failed (%d).\n", result);
        return result;
    }
    else
    {
        printf("The Id is: %d\n", fwpApplicationByteBlob->data);
    }
    
    return 0;
}
// ----------------------------------------------------------------------

```

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd0"} -->
## FwpmIPsecTunnelAdd0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd0
- Summary: 新しいインターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムに追加します。 (FwpmIpsecTunnelAdd0)

**FwpmIPsecTunnelAdd0** 関数は、新しいインターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムに追加します。
**注** **FwpmIPsecTunnelAdd0** は、Windows Vista で使用される FwpmIPsecTunnelAdd の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合、 [FwpmIPsecTunnelAdd1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmipsectunneladd1) を使用できます。 Windows 8 の場合、 [FwpmIPsecTunnelAdd2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmipsectunneladd2) を使用できます。
### 構文

```cpp
DWORD FwpmIPsecTunnelAdd0(
  [in]           HANDLE                       engineHandle,
  [in]           UINT32                       flags,
  [in, optional] const FWPM_PROVIDER_CONTEXT0 *mainModePolicy,
  [in]           const FWPM_PROVIDER_CONTEXT0 *tunnelPolicy,
  [in]           UINT32                       numFilterConditions,
  [in]           const FWPM_FILTER_CONDITION0 *filterConditions,
  [in, optional] PSECURITY_DESCRIPTOR         sd
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] flags`

型: **UINT32**

指定できる値

| IPsec トンネル フラグ | 意味 |
| --- | --- |
| - **FWPM\_TUNNEL\_FLAG\_POINT\_TO\_POINT** | ポイントツーポイント トンネルをシステムに追加します。 |

`[in, optional] mainModePolicy`

種類: [FWPM_PROVIDER_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context0)\*

IPsec トンネルのメイン モード ポリシー。

`[in] tunnelPolicy`

種類: [FWPM_PROVIDER_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context0)\*

IPsec トンネルのクイック モード ポリシー。

`[in] numFilterConditions`

型: **UINT32**

*filterConditions* パラメーターに存在するフィルター条件の数。

`[in] filterConditions`

種類: [FWPM_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_condition0)\*

IPsec によってトンネリングする必要があるトラフィックを記述するフィルター条件の配列。

`[in, optional] sd`

種類: **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-security_descriptor)**

IPsec トンネルに関連付けられているセキュリティ情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec トンネル モード ポリシーが正常に追加されました。 |
| - **FWP\_E\_INVALID\_PARAMETER**<br>- 0x80320035 | FWPM\_TUNNEL\_FLAG\_POINT\_TO\_POINTが設定されておらず、ローカル/リモート アドレス以外の条件が指定されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd1"} -->
## FwpmIPsecTunnelAdd1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd1
- Summary: 新しいインターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムに追加します。 (FwpmIpsecTunnelAdd1)

**FwpmIPsecTunnelAdd1** 関数は、新しいインターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムに追加します。
**注** **FwpmIPsecTunnelAdd1** は、Windows 7 で使用される FwpmIPsecTunnelAdd の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows Vista の場合、 [FwpmIPsecTunnelAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmipsectunneladd0) を使用できます。 Windows 8では、[FwpmIPsecTunnelAdd2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmipsectunneladd2) を使用できます。
### 構文

```cpp
DWORD FwpmIPsecTunnelAdd1(
  [in]           HANDLE                       engineHandle,
  [in]           UINT32                       flags,
  [in, optional] const FWPM_PROVIDER_CONTEXT1 *mainModePolicy,
  [in]           const FWPM_PROVIDER_CONTEXT1 *tunnelPolicy,
  [in]           UINT32                       numFilterConditions,
  [in]           const FWPM_FILTER_CONDITION0 *filterConditions,
  [in, optional] const GUID                   *keyModKey,
  [in, optional] PSECURITY_DESCRIPTOR         sd
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] flags`

種類: **UINT32**

指定できる値

| IPsec トンネル フラグ | 意味 |
| --- | --- |
| - **FWPM\_TUNNEL\_FLAG\_POINT\_TO\_POINT** | ポイントツーポイント トンネルをシステムに追加します。 |
| - **FWPM\_TUNNEL\_FLAG\_ENABLE\_VIRTUAL\_IF\_TUNNELING** | 仮想インターフェイスベースの IPsec トンネル モードを有効にします。 |

`[in, optional] mainModePolicy`

種類: [FWPM_PROVIDER_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context1)\*

IPsec トンネルのメイン モード ポリシー。

`[in] tunnelPolicy`

種類: [FWPM_PROVIDER_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context1)\*

IPsec トンネルのクイック モード ポリシー。

`[in] numFilterConditions`

種類: **UINT32**

*filterConditions* パラメーターに存在するフィルター条件の数。

`[in] filterConditions`

型: **const FWPM\_FILTER\_CONDITION0\***

IPsec によってトンネリングする必要があるトラフィックを記述するフィルター条件の配列。

`[in, optional] keyModKey`

型: **const GUID\***

キーモジュール キーを一意に識別する GUID へのポインター。

呼び出し元がこのパラメーターを指定した場合、そのキーモジュールのみがトンネルに使用されます。 それ以外の場合は、既定のキー設定ポリシーが適用されます。

`[in, optional] sd`

種類: **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-security_descriptor)**

IPsec トンネルに関連付けられているセキュリティ情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec トンネル モード ポリシーが正常に追加されました。 |
| - **FWP\_E\_INVALID\_PARAMETER**<br>- 0x80320035 | FWPM\_TUNNEL\_FLAG\_POINT\_TO\_POINTが設定されておらず、ローカル/リモート アドレス以外の条件が指定されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**では失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd2"} -->
## FwpmIPsecTunnelAdd2 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd2
- Summary: 新しいインターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムに追加します。 (FwpmIPsecTunnelAdd2)

**FwpmIPsecTunnelAdd2** 関数は、新しいインターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムに追加します。
**注** **FwpmIPsecTunnelAdd2** は、Windows 8 で使用される FwpmIPsecTunnelAdd の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合、 [FwpmIPsecTunnelAdd1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmipsectunneladd1) を使用できます。 Windows Vista の場合、 [FwpmIPsecTunnelAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmipsectunneladd0) を使用できます。
### 構文

```cpp
DWORD FwpmIPsecTunnelAdd2(
  [in]           HANDLE                       engineHandle,
  [in]           UINT32                       flags,
  [in, optional] const FWPM_PROVIDER_CONTEXT2 *mainModePolicy,
  [in]           const FWPM_PROVIDER_CONTEXT2 *tunnelPolicy,
  [in]           UINT32                       numFilterConditions,
  [in]           const FWPM_FILTER_CONDITION0 *filterConditions,
  [in, optional] const GUID                   *keyModKey,
  [in, optional] PSECURITY_DESCRIPTOR         sd
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] flags`

種類: **UINT32**

指定できる値

| IPsec トンネル フラグ | 意味 |
| --- | --- |
| - **FWPM\_TUNNEL\_FLAG\_POINT\_TO\_POINT** | ポイントツーポイント トンネルをシステムに追加します。 |
| - **FWPM\_TUNNEL\_FLAG\_ENABLE\_VIRTUAL\_IF\_TUNNELING** | 仮想インターフェイスベースの IPsec トンネル モードを有効にします。 |

`[in, optional] mainModePolicy`

種類: [FWPM_PROVIDER_CONTEXT2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2)\*

IPsec トンネルのメイン モード ポリシー。

`[in] tunnelPolicy`

種類: [FWPM_PROVIDER_CONTEXT2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2)\*

IPsec トンネルのクイック モード ポリシー。

`[in] numFilterConditions`

種類: **UINT32**

*filterConditions* パラメーターに存在するフィルター条件の数。

`[in] filterConditions`

種類: [FWPM_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_condition0)\*

IPsec によってトンネリングする必要があるトラフィックを記述するフィルター条件の配列。

`[in, optional] keyModKey`

型: **const GUID\***

キーモジュール キーを一意に識別する GUID へのポインター。

呼び出し元がこのパラメーターを指定した場合、そのキーモジュールのみがトンネルに使用されます。 それ以外の場合は、既定のキー設定ポリシーが適用されます。

`[in, optional] sd`

種類: **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-security_descriptor)**

IPsec トンネルに関連付けられているセキュリティ情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec トンネル モード ポリシーが正常に追加されました。 |
| - **FWP\_E\_INVALID\_PARAMETER**<br>- 0x80320035 | FWPM\_TUNNEL\_FLAG\_POINT\_TO\_POINTが設定されておらず、ローカル/リモート アドレス以外の条件が指定されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**では失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd3"} -->
## FwpmIPsecTunnelAdd3 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd3
- Summary: 新しいインターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムに追加します。

新しいインターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムに追加します。

### 構文

```cpp
DWORD FwpmIPsecTunnelAdd3(
  HANDLE                       engineHandle,
  UINT32                       flags,
  const FWPM_PROVIDER_CONTEXT3 *mainModePolicy,
  const FWPM_PROVIDER_CONTEXT3 *tunnelPolicy,
  UINT32                       numFilterConditions,
  const FWPM_FILTER_CONDITION0 *filterConditions,
  const GUID                   *keyModKey,
  PSECURITY_DESCRIPTOR         sd
);
```

### パラメーター

`engineHandle`

型: \_In\_ **[HANDLE](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

フィルター エンジンを使用して開いているセッションへのハンドル。 フィルター エンジンとのセッションを開くには、 [FwpmEngineOpen0 を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineopen0)呼び出します。

`flags`

型: \_In\_ **[UINT32](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

指定できる値

| IPsec トンネル フラグ | 意味 |
| --- | --- |
| FWPM\_TUNNEL\_FLAG\_POINT\_TO\_POINT | ポイントツーポイント トンネルをシステムに追加します。 |
| FWPM\_TUNNEL\_FLAG\_ENABLE\_VIRTUAL\_IF\_TUNNELING | 仮想インターフェイスベースの IPsec トンネル モードを有効にします。 |

`mainModePolicy`

型: **const FWPM\_PROVIDER\_CONTEXT3 [_In_opt_](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context3)\***

IPsec トンネルのオプションのメイン モード ポリシー。

`tunnelPolicy`

型: \_In\_ **const [FWPM_PROVIDER_CONTEXT3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context3)\***

IPsec トンネルのクイック モード ポリシー。

`numFilterConditions`

型: \_In\_ **[UINT32](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

*filterConditions* に存在するフィルター条件の数。

`filterConditions`

型: \_In\_reads\_(numFilterConditions) **const [FWPM_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter_condition0)\***

IPsec によってトンネリングする必要があるトラフィックを記述するフィルター条件の配列。

`keyModKey`

型: **const [GUID](https://learn.microsoft.com/ja-jp/windows/win32/api/guiddef/ns-guiddef-guid)\*** \_In\_opt\_

キーモジュールキーを一意に識別する GUID へのオプションのポインター。 このパラメーターを指定すると、そのキーモジュールのみがトンネルに使用されます。 それ以外の場合は、既定のキー設定ポリシーが適用されます。

`sd`

種類: \_In\_opt\_ **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/win32/api/winnt/ns-winnt-security_descriptor)**

IPsec トンネルに関連付けられているセキュリティ情報。

### 戻り値

種類: **[DWORD](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

| リターン コード/値 | 説明 |
| --- | --- |
| ERROR\_SUCCESS0 | IPsec トンネル モード ポリシーが正常に追加されました。 |
| FWP\_E\_INVALID\_PARAMETER0x80320035 | FWPM\_TUNNEL\_FLAG\_POINT\_TO\_POINTが設定されておらず、ローカル/リモート アドレス以外の条件が指定されました。 |
| FWP\_E\_\* エラー コード0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-error-codes)」を参照してください。 |
| RPC\_\* エラー コード0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

読み取り専用トランザクション内でこの関数を呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**では失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/win32/fwp/object-management)」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneldeletebykey0"} -->
## FwpmIPsecTunnelDeleteByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneldeletebykey0
- Summary: インターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムから削除します。

**FwpmIPsecTunnelDeleteByKey0** 関数は、インターネット プロトコル セキュリティ (IPsec) トンネル モード ポリシーをシステムから削除します。

### 構文

```cpp
DWORD FwpmIPsecTunnelDeleteByKey0(
  [in] HANDLE     engineHandle,
  [in] const GUID *key
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] key`

型: **const GUID\***

IPsec トンネルの一意識別子。 この GUID は[、FwpmIPsecTunnelAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmipsectunneladd0) 関数の *tunnelPolicy* パラメーターの **providerContextKey** メンバーで指定されました。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec トンネル モード ポリシーが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

**FwpmIPsecTunnelDeleteByKey0** は、FwpmIPsecTunnelDeleteByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->
