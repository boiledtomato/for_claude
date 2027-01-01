# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Windows Filtering Platform API リファレンス (fwpmu / IPsec など) (part 3)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 192

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_connect_v4"} -->
## FWPS_FIELDS_ALE_AUTH_CONNECT_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_connect_v4
- Summary: FWPS_LAYER_ALE_AUTH_CONNECT_V4およびFWPS_LAYER_ALE_AUTH_CONNECT_V4_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

FWPS\_LAYER\_ALE\_AUTH\_CONNECT\_V4**レイヤーと**[FWPS_LAYER_ALE_AUTH_CONNECT_V4_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_AUTH_CONNECT_V4_ {
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_ALE_APP_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_ALE_USER_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_PROTOCOL,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_REMOTE_PORT,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_ALE_REMOTE_USER_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_ALE_REMOTE_MACHINE_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_DESTINATION_ADDRESS_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_FLAGS,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_INTERFACE_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_TUNNEL_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_SUB_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_ARRIVAL_INTERFACE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_ARRIVAL_INTERFACE_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_ARRIVAL_TUNNEL_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_ARRIVAL_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_NEXTHOP_SUB_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_NEXTHOP_INTERFACE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_NEXTHOP_INTERFACE_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_NEXTHOP_TUNNEL_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_NEXTHOP_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_ORIGINAL_PROFILE_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_CURRENT_PROFILE_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_REAUTHORIZE_REASON,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_PEER_NAME,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_ORIGINAL_ICMP_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_INTERFACE_QUARANTINE_EPOCH,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_ALE_ORIGINAL_APP_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_ALE_EFFECTIVE_NAME,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_COMPARTMENT_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_RESERVED_0,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_RESERVED_1,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_RESERVED_2,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_RESERVED_3,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_AUTH_CONNECT_V4_MAX
} FWPS_FIELDS_ALE_AUTH_CONNECT_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_ALE_APP_ID`アプリケーションの完全パス。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_ALE_REMOTE_USER_ID`リモート ユーザーの識別。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_ALE_REMOTE_MACHINE_ID`リモート コンピューターの識別。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_DESTINATION_ADDRESS_TYPE`宛先 IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_INTERFACE_TYPE`インターネット割り当て番号機関で定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク インターフェイスのインデックス。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク サブインターフェイスのインデックス。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_ARRIVAL_INTERFACE`到着 IP アドレスに関連付けられているネットワーク インターフェイスの LUID。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_ARRIVAL_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されている到着ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_ARRIVAL_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_ARRIVAL_INTERFACE_INDEX`ネットワーク スタックによって列挙される到着ネットワーク インターフェイスのインデックス。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_NEXTHOP_SUB_INTERFACE_INDEX`の転送を続行するために使用される論理ネットワーク インターフェイスのインデックス。ネットワーク スタックによって列挙されたアウトバウンド パケット。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_NEXTHOP_INTERFACE`送信の転送の次のインターフェイスであるネットワーク インターフェイスの LUIDパケット。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_NEXTHOP_INTERFACE_TYPE`送信パケットの転送を続行するために使用されるネットワーク インターフェイスの種類。インターネット割り当て番号機関 (IANA) によって定義されている。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_NEXTHOP_TUNNEL_TYPE`送信パケットの転送インターフェイスのトンネルで使用されるカプセル化方法 (送信パケットの場合)theIP\_ADAPTER\_ADDRESSES構造体の IfType メンバーがIF\_TYPE\_TUNNEL。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_NEXTHOP_INTERFACE_INDEX`送信の転送を続行するために使用されるネットワーク インターフェイスのインデックスネットワーク スタックによって列挙されるパケット。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_ORIGINAL_PROFILE_ID`ネットワーク インターフェイスの元のプロファイル識別子 (ネットワーク カテゴリ)。 可能なネットワークカテゴリの値は、public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_CURRENT_PROFILE_ID`ネットワーク インターフェイスの現在のプロファイル識別子 (ネットワーク カテゴリ)。 可能なネットワークカテゴリの値は、public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_REAUTHORIZE_REASON`以前に承認された接続を再認証する理由。 詳細情報再認証の理由については、次のセクションの **「フィルター条件の再認証フラグ** 」セクションを参照してください。[条件フラグのフィルター処理に関する](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags) トピック。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_PEER_NAME`宛先 IP アドレスに関連付けられているマシン名。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_ORIGINAL_ICMP_TYPE`交換の元の ICMP タイプ。 RFC 792 で指定されている ICMP 型フィールド。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_INTERFACE_QUARANTINE_EPOCH`ネットワーク インターフェイスに対して最後のメディア状態の変更が発生してから経過した時間。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_ALE_ORIGINAL_APP_ID`プロキシ接続用の元のアプリケーションの完全パス。 アプリケーションがプロキシされていない場合、このパスは **xxx\_ALE\_APP\_ID**と同じです。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`アプリケーションの完全修飾バイナリ名 (FQBN) 値。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_ALE_EFFECTIVE_NAME`このフィールドは予約されているため、使用しないでください。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_RESERVED_0`予約済み。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_RESERVED_1`予約済み。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_RESERVED_2`予約済み。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_RESERVED_3`予約済み。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名文字列であることを示します。Windows Server 2022 23H2 以降でサポートされます。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 注釈

の次の `fwpsu.h` マクロは、 **FWPS\_FIELDS\_ALE\_AUTH\_CONNECT\_V4** 列挙値で定義されています。

```cpp
#define FWPS_FIELD_ALE_AUTH_CONNECT_V4_ICMP_TYPE \
        FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_LOCAL_PORT

#define FWPS_FIELD_ALE_AUTH_CONNECT_V4_ICMP_CODE \
        FWPS_FIELD_ALE_AUTH_CONNECT_V4_IP_REMOTE_PORT
```

これらのマクロは、次の IPV4 データ フィールドにアクセスするために使用されます。

FWPS\_FIELD\_ALE\_AUTH\_CONNECT\_V4\_ICMP\_TYPE

RFC 792 で指定されている ICMP 型フィールド。

FWPS\_FIELD\_ALE\_AUTH\_CONNECT\_V4\_ICMP\_CODE

RFC 792 で指定されている ICMP コード フィールド。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_connect_v6"} -->
## FWPS_FIELDS_ALE_AUTH_CONNECT_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_connect_v6
- Summary: FWPS_LAYER_ALE_AUTH_CONNECT_V6およびFWPS_LAYER_ALE_AUTH_CONNECT_V6_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

FWPS\_LAYER\_ALE\_AUTH\_CONNECT\_V6**レイヤーと**[FWPS_LAYER_ALE_AUTH_CONNECT_V6_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_AUTH_CONNECT_V6_ {
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_ALE_APP_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_ALE_USER_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_PROTOCOL,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_REMOTE_PORT,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_ALE_REMOTE_USER_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_ALE_REMOTE_MACHINE_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_DESTINATION_ADDRESS_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_FLAGS,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_INTERFACE_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_TUNNEL_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_SUB_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_ARRIVAL_INTERFACE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_ARRIVAL_INTERFACE_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_ARRIVAL_TUNNEL_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_ARRIVAL_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_NEXTHOP_SUB_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_NEXTHOP_INTERFACE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_NEXTHOP_INTERFACE_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_NEXTHOP_TUNNEL_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_NEXTHOP_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_ORIGINAL_PROFILE_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_CURRENT_PROFILE_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_REAUTHORIZE_REASON,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_PEER_NAME,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_ORIGINAL_ICMP_TYPE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_INTERFACE_QUARANTINE_EPOCH,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_ALE_ORIGINAL_APP_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_ALE_EFFECTIVE_NAME,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_COMPARTMENT_ID,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_RESERVED_0,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_RESERVED_1,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_RESERVED_2,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_RESERVED_3,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_AUTH_CONNECT_V6_MAX
} FWPS_FIELDS_ALE_AUTH_CONNECT_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_ALE_APP_ID`アプリケーションの完全パス。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_ALE_REMOTE_USER_ID`リモート ユーザーの識別。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_ALE_REMOTE_MACHINE_ID`リモート コンピューターの識別。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_DESTINATION_ADDRESS_TYPE`宛先 IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_INTERFACE_TYPE`インターネット割り当て番号機関で定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク インターフェイスのインデックス。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク サブインターフェイスのインデックス。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_ARRIVAL_INTERFACE`到着 IP アドレスに関連付けられているネットワーク インターフェイスの LUID。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_ARRIVAL_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されている到着ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_ARRIVAL_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_ARRIVAL_INTERFACE_INDEX`ネットワーク スタックによって列挙される到着ネットワーク インターフェイスのインデックス。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_NEXTHOP_SUB_INTERFACE_INDEX`の転送を続行するために使用される論理ネットワーク インターフェイスのインデックス。ネットワーク スタックによって列挙されたアウトバウンド パケット。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_NEXTHOP_INTERFACE`送信の転送の次のインターフェイスであるネットワーク インターフェイスの LUIDパケット。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_NEXTHOP_INTERFACE_TYPE`送信パケットの転送を続行するために使用されるネットワーク インターフェイスの種類。インターネット割り当て番号機関 (IANA) によって定義されている。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_NEXTHOP_TUNNEL_TYPE`送信パケットの転送インターフェイスのトンネルで使用されるカプセル化方法 (送信パケットの場合)theIP\_ADAPTER\_ADDRESSES構造体の IfType メンバーがIF\_TYPE\_TUNNEL。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_NEXTHOP_INTERFACE_INDEX`送信の転送を続行するために使用されるネットワーク インターフェイスのインデックスネットワーク スタックによって列挙されるパケット。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_ORIGINAL_PROFILE_ID`ネットワーク インターフェイスの元のプロファイル識別子 (ネットワーク カテゴリ)。 可能なネットワークカテゴリの値は、public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_CURRENT_PROFILE_ID`ネットワーク インターフェイスの現在のプロファイル識別子 (ネットワーク カテゴリ)。 可能なネットワークカテゴリの値は、public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_REAUTHORIZE_REASON`以前に承認された接続を再認証する理由。 詳細情報再認証の理由については、次のセクションの **「フィルター条件の再認証フラグ** 」セクションを参照してください。[条件フラグのフィルター処理に関する](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags) トピック。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_PEER_NAME`宛先 IP アドレスに関連付けられているマシン名。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_ORIGINAL_ICMP_TYPE`交換の元の ICMP タイプ。 RFC 792 で指定されている ICMP 型フィールド。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_INTERFACE_QUARANTINE_EPOCH`ネットワーク インターフェイスに対して最後のメディア状態の変更が発生してから経過した時間。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_ALE_ORIGINAL_APP_ID`プロキシ接続用の元のアプリケーションの完全パス。 アプリケーションがプロキシされていない場合、このパスは **xxx\_ALE\_APP\_ID**と同じです。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`アプリケーションの完全修飾バイナリ名 (FQBN) 値。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_ALE_EFFECTIVE_NAME`このフィールドは予約されているため、使用しないでください。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_RESERVED_0`予約済み。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_RESERVED_1`予約済み。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_RESERVED_2`予約済み。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_RESERVED_3`予約済み。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名の文字列であることを示します。Windows Server 2022 23H2 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_CONNECT_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 注釈

の次の `fwpsu.h` マクロは、 **FWPS\_FIELDS\_ALE\_AUTH\_CONNECT\_V6** 列挙値で定義されています。

```cpp
#define FWPS_FIELD_ALE_AUTH_CONNECT_V6_ICMP_TYPE \
        FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_LOCAL_PORT

#define FWPS_FIELD_ALE_AUTH_CONNECT_V6_ICMP_CODE \
        FWPS_FIELD_ALE_AUTH_CONNECT_V6_IP_REMOTE_PORT
```

これらのマクロは、次の IPV6 データ フィールドにアクセスするために使用されます。

FWPS\_FIELD\_ALE\_AUTH\_CONNECT\_V6\_ICMP\_TYPE

RFC 792 で指定されている ICMP 型フィールド。

FWPS\_FIELD\_ALE\_AUTH\_CONNECT\_V6\_ICMP\_CODE

RFC 792 で指定されている ICMP コード フィールド。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_listen_v4"} -->
## FWPS_FIELDS_ALE_AUTH_LISTEN_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_listen_v4
- Summary: FWPS_LAYER_ALE_AUTH_LISTEN_V4およびFWPS_LAYER_ALE_AUTH_LISTEN_V4_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_AUTH_LISTEN_V4およびFWPS_LAYER_ALE_AUTH_LISTEN_V4_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_AUTH_LISTEN_V4_ {
  FWPS_FIELD_ALE_AUTH_LISTEN_V4_ALE_APP_ID,
  FWPS_FIELD_ALE_AUTH_LISTEN_V4_ALE_USER_ID,
  FWPS_FIELD_ALE_AUTH_LISTEN_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_AUTH_LISTEN_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_AUTH_LISTEN_V4_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_AUTH_LISTEN_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_ALE_AUTH_LISTEN_V4_FLAGS,
  FWPS_FIELD_ALE_AUTH_LISTEN_V4_INTERFACE_TYPE,
  FWPS_FIELD_ALE_AUTH_LISTEN_V4_TUNNEL_TYPE,
  FWPS_FIELD_ALE_AUTH_LISTEN_V4_LOCAL_INTERFACE_PROFILE_ID,
  FWPS_FIELD_ALE_AUTH_LISTEN_V4_SIO_FIREWALL_SOCKET_PROPERTY,
  FWPS_FIELD_ALE_AUTH_LISTEN_V4_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_AUTH_LISTEN_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_AUTH_LISTEN_V4_COMPARTMENT_ID,
  FWPS_FIELD_ALE_AUTH_LISTEN_V4_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_AUTH_LISTEN_V4_MAX
} FWPS_FIELDS_ALE_AUTH_LISTEN_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V4_ALE_APP_ID`アプリケーションの完全パス。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V4_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V4_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V4_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V4_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V4_INTERFACE_TYPE`インターネット割り当て番号機関で定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V4_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V4_LOCAL_INTERFACE_PROFILE_ID`ローカル IP に関連付けられているネットワーク インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)アドレス。 使用可能なネットワーク カテゴリの値は、パブリック (1)、プライベート (2)、またはドメイン (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V4_SIO_FIREWALL_SOCKET_PROPERTY`ソケット **に** 関連付けられている IP\_PROTECTION\_LEVEL プロパティ。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V4_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`TBDWindows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V4_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名の文字列であることを示します。Windows Server 2022 23H2 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V4_MAX`この列挙体の最大値。 この値は、ネットワーク ドライバー インターフェイス仕様 (NDIS) ヘッダー ファイルとバイナリの将来のバージョンで変更される可能性があります。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_listen_v6"} -->
## FWPS_FIELDS_ALE_AUTH_LISTEN_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_listen_v6
- Summary: FWPS_LAYER_ALE_AUTH_LISTEN_V6およびFWPS_LAYER_ALE_AUTH_LISTEN_V6_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_AUTH_LISTEN_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)**およびFWPS\_LAYER\_ALE\_AUTH\_LISTEN\_V6\_DISCARD**ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_AUTH_LISTEN_V6_ {
  FWPS_FIELD_ALE_AUTH_LISTEN_V6_ALE_APP_ID,
  FWPS_FIELD_ALE_AUTH_LISTEN_V6_ALE_USER_ID,
  FWPS_FIELD_ALE_AUTH_LISTEN_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_AUTH_LISTEN_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_AUTH_LISTEN_V6_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_AUTH_LISTEN_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_ALE_AUTH_LISTEN_V6_FLAGS,
  FWPS_FIELD_ALE_AUTH_LISTEN_V6_INTERFACE_TYPE,
  FWPS_FIELD_ALE_AUTH_LISTEN_V6_TUNNEL_TYPE,
  FWPS_FIELD_ALE_AUTH_LISTEN_V6_LOCAL_INTERFACE_PROFILE_ID,
  FWPS_FIELD_ALE_AUTH_LISTEN_V6_SIO_FIREWALL_SOCKET_PROPERTY,
  FWPS_FIELD_ALE_AUTH_LISTEN_V6_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_AUTH_LISTEN_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_AUTH_LISTEN_V6_COMPARTMENT_ID,
  FWPS_FIELD_ALE_AUTH_LISTEN_V6_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_AUTH_LISTEN_V6_MAX
} FWPS_FIELDS_ALE_AUTH_LISTEN_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V6_ALE_APP_ID`アプリケーションの完全なパス。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V6_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V6_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙体によって定義されます。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V6_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V6_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags: [条件フラグのフィルター処理に関するページを](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V6_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V6_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V6_LOCAL_INTERFACE_PROFILE_ID`ローカル IP に関連付けられているネットワーク インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)アドレス。 使用可能なネットワーク カテゴリの値は、public (1)、private (2)、またはドメイン (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V6_SIO_FIREWALL_SOCKET_PROPERTY`ソケット **に** 関連付けられている IP\_PROTECTION\_LEVEL プロパティ。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V6_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`TBDWindows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V6_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名文字列であることを示します。Windows Server 2022 23H2 以降でサポートされます。 |
| `FWPS_FIELD_ALE_AUTH_LISTEN_V6_MAX`この列挙体の最大値。 この値は、ネットワーク ドライバー インターフェイス仕様 (NDIS) ヘッダー ファイルとバイナリの将来のバージョンで変更される可能性があります。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_recv_accept_v4"} -->
## FWPS_FIELDS_ALE_AUTH_RECV_ACCEPT_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_recv_accept_v4
- Summary: FWPS_LAYER_ALE_AUTH_RECV_ACCEPT_V4およびFWPS_LAYER_ALE_AUTH_RECV_ACCEPT_V4_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_AUTH_RECV_ACCEPT_V4およびFWPS_LAYER_ALE_AUTH_RECV_ACCEPT_V4_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_AUTH_RECV_ACCEPT_V4_ {
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ALE_APP_ID,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ALE_USER_ID,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_PROTOCOL,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_REMOTE_PORT,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ALE_REMOTE_USER_ID,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ALE_REMOTE_MACHINE_ID,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_FLAGS,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_SIO_FIREWALL_SYSTEM_PORT,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_NAP_CONTEXT,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_INTERFACE_TYPE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_TUNNEL_TYPE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_SUB_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_ARRIVAL_INTERFACE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ARRIVAL_INTERFACE_TYPE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ARRIVAL_TUNNEL_TYPE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ARRIVAL_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_NEXTHOP_SUB_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_NEXTHOP_INTERFACE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_NEXTHOP_INTERFACE_TYPE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_NEXTHOP_TUNNEL_TYPE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_NEXTHOP_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ORIGINAL_PROFILE_ID,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_CURRENT_PROFILE_ID,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_REAUTHORIZE_REASON,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ORIGINAL_ICMP_TYPE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_INTERFACE_QUARANTINE_EPOCH,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_COMPARTMENT_ID,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_RESERVED_0,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_RESERVED_1,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_RESERVED_2,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_RESERVED_3,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_MAX
} FWPS_FIELDS_ALE_AUTH_RECV_ACCEPT_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ALE_APP_ID`アプリケーションの完全パス。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ALE_REMOTE_USER_ID`リモート ユーザーの識別。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ALE_REMOTE_MACHINE_ID`リモート コンピューターの識別。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_SIO_FIREWALL_SYSTEM_PORT`内部使用のために予約されています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_NAP_CONTEXT`内部使用のために予約されています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_INTERFACE_TYPE`インターネット割り当て番号機関で定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク インターフェイスのインデックス。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク サブインターフェイスのインデックス。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_ARRIVAL_INTERFACE`到着 IP アドレスに関連付けられているネットワーク インターフェイスの LUID。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ARRIVAL_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されている到着ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ARRIVAL_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ARRIVAL_INTERFACE_INDEX`ネットワーク スタックによって列挙される到着ネットワーク インターフェイスのインデックス。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_NEXTHOP_SUB_INTERFACE_INDEX`の転送を続行するために使用される論理ネットワーク インターフェイスのインデックス。ネットワーク スタックによって列挙されたアウトバウンド パケット。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_NEXTHOP_INTERFACE`送信の転送の次のインターフェイスであるネットワーク インターフェイスの LUIDパケット。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_NEXTHOP_INTERFACE_TYPE`送信パケットの転送を続行するために使用されるネットワーク インターフェイスの種類。インターネット割り当て番号機関 (IANA) によって定義されている。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_NEXTHOP_TUNNEL_TYPE`送信パケットの転送インターフェイスのトンネルで使用されるカプセル化方法 (送信パケットの場合)theIP\_ADAPTER\_ADDRESSES構造体の IfType メンバーがIF\_TYPE\_TUNNEL。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_NEXTHOP_INTERFACE_INDEX`送信の転送を続行するために使用されるネットワーク インターフェイスのインデックスネットワーク スタックによって列挙されるパケット。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ORIGINAL_PROFILE_ID`ネットワーク インターフェイスの元のプロファイル識別子 (ネットワーク カテゴリ)。 可能なネットワークカテゴリの値は、public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_CURRENT_PROFILE_ID`ネットワーク インターフェイスの現在のプロファイル識別子 (ネットワーク カテゴリ)。 可能なネットワークカテゴリの値は、public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_REAUTHORIZE_REASON`以前に承認された接続を再認証する理由。 詳細情報再認証の理由については、次のセクションの **「フィルター条件の再認証フラグ** 」セクションを参照してください。[条件フラグのフィルター処理に関する](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags) トピック。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ORIGINAL_ICMP_TYPE`交換の元の ICMP タイプ。 RFC 792 で指定されている ICMP 型フィールド。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_INTERFACE_QUARANTINE_EPOCH`ネットワーク インターフェイスに対して最後のメディア状態の変更が発生してから経過した時間。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`アプリケーションの完全修飾バイナリ名 (FQBN) 値。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_RESERVED_0`予約済み。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_RESERVED_1`予約済み。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_RESERVED_2`予約済み。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_RESERVED_3`予約済み。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名の文字列であることを示します。Windows Server 2022 23H2 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 注釈

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows では、コールアウト フィルターの **classifyFn** 関数 ( [「ネットワーク](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/_netvista/)」を参照) の再認証呼び出し中に送信パケットがこのレイヤーに示されると、到着ネットワーク インターフェイス関連のすべてのフィールドが **FWP\_EMPTY**に設定されます。

の次の `fwpsu.h` マクロは、 **FWPS\_FIELDS\_ALE\_AUTH\_RECV\_ACCEPT\_V4** 列挙値で定義されています。

```cpp
#define FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ICMP_TYPE \
        FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_LOCAL_PORT

#define FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ICMP_CODE \
        FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_IP_REMOTE_PORT
        
#if (NTDDI_VERSION >= NTDDI_WIN6SP1)

#define FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_LOCAL_INTERFACE_TYPE \
        FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_INTERFACE_TYPE
        
#define FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_LOCAL_TUNNEL_TYPE \
        FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_TUNNEL_TYPE
        
#define FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_LOCAL_INTERFACE_INDEX \
        FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_INTERFACE_INDEX

#define FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_ARRIVAL_SUB_INTERFACE_INDEX \
        FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_SUB_INTERFACE_INDEX

#if (NTDDI_VERSION >= NTDDI_WIN7)
#define FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_SIO_FIREWALL_SOCKET_PROPERTY \
        FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V4_SIO_FIREWALL_SYSTEM_PORT
#endif // (NTDDI_VERSION >= NTDDI_WIN7)
#endif // (NTDDI_VERSION >= NTDDI_WIN6SP1)
```

これらのマクロは、次の IPV4 データ フィールドにアクセスするために使用されます。

FWPS\_FIELD\_ALE\_AUTH\_RECV\_ACCEPT\_V4\_ICMP\_TYPE

RFC 792 で指定されている ICMP 型フィールド。

FWPS\_FIELD\_ALE\_AUTH\_RECV\_ACCEPT\_V4\_ICMP\_CODE

RFC 792 で指定されている ICMP コード フィールド。

FWPS\_FIELD\_ALE\_AUTH\_RECV\_ACCEPT\_V4\_LOCAL\_INTERFACE\_TYPE

インターネット割り当て番号機関 (IANA) で定義されているローカル ネットワーク インターフェイスの種類。 詳細については、「IANAifType-MIB 定義」を参照してください。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でサポートされています。

FWPS\_FIELD\_ALE\_AUTH\_RECV\_ACCEPT\_V4\_LOCAL\_TUNNEL\_TYPE

IP\_ADAPTER\_ADDRESSES構造体の IfType メンバーがIF\_TYPE\_TUNNEL場合にトンネルによって使用されるカプセル化メソッド。 トンネルの種類は IANA によって定義されます。 詳細については、「IANAifType-MIB 定義と Windows SDK」を参照してください。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でサポートされています。

FWPS\_FIELD\_ALE\_AUTH\_RECV\_ACCEPT\_V4\_LOCAL\_INTERFACE\_INDEX

ネットワーク スタックによって列挙されるローカル ネットワーク インターフェイスのインデックス。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でサポートされています。

FWPS\_FIELD\_ALE\_AUTH\_RECV\_ACCEPT\_V4\_ARRIVAL\_SUB\_INTERFACE\_INDEX

ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でサポートされています。

FWPS\_FIELD\_ALE\_AUTH\_RECV\_ACCEPT\_V4\_SIO\_FIREWALL\_SOCKET\_PROPERTY ソケットに関連付けられている IP\_PROTECTION\_LEVEL プロパティです。

Windows 7 以降でサポートされています。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_recv_accept_v6"} -->
## FWPS_FIELDS_ALE_AUTH_RECV_ACCEPT_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_recv_accept_v6
- Summary: FWPS_LAYER_ALE_AUTH_RECV_ACCEPT_V6およびFWPS_LAYER_ALE_AUTH_RECV_ACCEPT_V6_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_AUTH_RECV_ACCEPT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)**およびFWPS\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V6\_DISCARD**ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_AUTH_RECV_ACCEPT_V6_ {
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ALE_APP_ID,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ALE_USER_ID,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_PROTOCOL,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_REMOTE_PORT,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ALE_REMOTE_USER_ID,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ALE_REMOTE_MACHINE_ID,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_FLAGS,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_SIO_FIREWALL_SYSTEM_PORT,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_NAP_CONTEXT,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_INTERFACE_TYPE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_TUNNEL_TYPE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_SUB_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_ARRIVAL_INTERFACE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ARRIVAL_INTERFACE_TYPE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ARRIVAL_TUNNEL_TYPE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ARRIVAL_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_NEXTHOP_SUB_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_NEXTHOP_INTERFACE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_NEXTHOP_INTERFACE_TYPE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_NEXTHOP_TUNNEL_TYPE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_NEXTHOP_INTERFACE_INDEX,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ORIGINAL_PROFILE_ID,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_CURRENT_PROFILE_ID,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_REAUTHORIZE_REASON,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ORIGINAL_ICMP_TYPE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_INTERFACE_QUARANTINE_EPOCH,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_COMPARTMENT_ID,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_RESERVED_0,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_RESERVED_1,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_RESERVED_2,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_RESERVED_3,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_MAX
} FWPS_FIELDS_ALE_AUTH_RECV_ACCEPT_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ALE_APP_ID`アプリケーションの完全なパス。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙体によって定義されます。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ALE_REMOTE_USER_ID`リモート ユーザーの識別。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ALE_REMOTE_MACHINE_ID`リモート コンピューターの識別。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags: [条件フラグのフィルター処理に関するページを](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_SIO_FIREWALL_SYSTEM_PORT`内部使用のために予約されています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_NAP_CONTEXT`内部使用のために予約されています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク インターフェイスのインデックス。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク サブインターフェイスのインデックス。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_ARRIVAL_INTERFACE`到着 IP アドレスに関連付けられているネットワーク インターフェイスの LUID。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ARRIVAL_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されている到着ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ARRIVAL_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ARRIVAL_INTERFACE_INDEX`ネットワーク スタックによって列挙される到着ネットワーク インターフェイスのインデックス。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_NEXTHOP_SUB_INTERFACE_INDEX`の転送を続行するために使用される論理ネットワーク インターフェイスのインデックス。ネットワーク スタックによって列挙される送信パケット。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_NEXTHOP_INTERFACE`送信の転送の次のインターフェイスであるネットワーク インターフェイスの LUIDパケット。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_NEXTHOP_INTERFACE_TYPE`送信パケットの転送を続行するために使用されるネットワーク インターフェイスの種類。インターネット割り当て番号機関 (IANA) によって定義されている。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_NEXTHOP_TUNNEL_TYPE`送信パケットの転送インターフェイスのトンネルで使用されるカプセル化方法theIP\_ADAPTER\_ADDRESSES構造体の IfType メンバーがIF\_TYPE\_TUNNEL。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_NEXTHOP_INTERFACE_INDEX`送信の転送を続行するために使用されるネットワーク インターフェイスのインデックスネットワーク スタックによって列挙されるパケット。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ORIGINAL_PROFILE_ID`ネットワーク インターフェイスの元のプロファイル識別子 (ネットワーク カテゴリ)。 考えられるネットワークカテゴリの値は、public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_CURRENT_PROFILE_ID`ネットワーク インターフェイスの現在のプロファイル識別子 (ネットワーク カテゴリ)。 考えられるネットワークカテゴリの値は、public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_REAUTHORIZE_REASON`以前に承認された接続を再認証する理由。 詳細情報再認証の理由については、次の「 **フィルター条件の再認証フラグ** 」セクションを参照してください。[条件フラグのフィルター処理に関する](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags) トピック。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ORIGINAL_ICMP_TYPE`交換の元の ICMP の種類。 RFC 792 で指定されている ICMP 型フィールド。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_INTERFACE_QUARANTINE_EPOCH`ネットワーク インターフェイスに対して最後のメディア状態の変更が発生してから経過した時間。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`アプリケーションの完全修飾バイナリ名 (FQBN) 値。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_RESERVED_0`予約済み。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_RESERVED_1`予約済み。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_RESERVED_2`予約済み。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_RESERVED_3`予約済み。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名文字列であることを示します。Windows Server 2022 23H2 以降でサポートされます。 |
| `FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 注釈

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows では、吹き出しフィルターの **classifyFn** 関数の再認証呼び出し中に送信パケットがこのレイヤーに示された場合 ( [「ネットワーク](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/_netvista/)」を参照)、到着ネットワーク インターフェイス関連フィールドはすべて **FWP\_EMPTY**に設定されます。

の次の `fwpsu.h` マクロは、 **FWPS\_FIELDS\_ALE\_AUTH\_RECV\_ACCEPT\_V6** 列挙値で定義されています。

```cpp
#define FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ICMP_TYPE \
        FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_LOCAL_PORT

#define FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ICMP_CODE \
        FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_IP_REMOTE_PORT
        
#if (NTDDI_VERSION >= NTDDI_WIN6SP1)

#define FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_LOCAL_INTERFACE_TYPE \
        FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_INTERFACE_TYPE
        
#define FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_LOCAL_TUNNEL_TYPE \
        FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_TUNNEL_TYPE
        
#define FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_LOCAL_INTERFACE_INDEX \
        FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_INTERFACE_INDEX

#define FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_ARRIVAL_SUB_INTERFACE_INDEX \
        FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_SUB_INTERFACE_INDEX

#if (NTDDI_VERSION >= NTDDI_WIN7)
#define FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_SIO_FIREWALL_SOCKET_PROPERTY \
        FWPS_FIELD_ALE_AUTH_RECV_ACCEPT_V6_SIO_FIREWALL_SYSTEM_PORT
#endif // (NTDDI_VERSION >= NTDDI_WIN7)
#endif // (NTDDI_VERSION >= NTDDI_WIN6SP1)
```

これらのマクロは、次の IPV6 データ フィールドにアクセスするために使用されます。

FWPS\_FIELD\_ALE\_AUTH\_RECV\_ACCEPT\_V6\_ICMP\_TYPE

RFC 792 で指定されている ICMP 型フィールド。

FWPS\_FIELD\_ALE\_AUTH\_RECV\_ACCEPT\_V6\_ICMP\_CODE

RFC 792 で指定されている ICMP コード フィールド。

FWPS\_FIELD\_ALE\_AUTH\_RECV\_ACCEPT\_V6\_LOCAL\_INTERFACE\_TYPE

インターネット割り当て番号機関 (IANA) によって定義されるローカル ネットワーク インターフェイスの種類。 詳細については、「IANAifType-MIB 定義」を参照してください。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でサポートされています。

FWPS\_FIELD\_ALE\_AUTH\_RECV\_ACCEPT\_V6\_LOCAL\_TUNNEL\_TYPE

IP\_ADAPTER\_ADDRESSES構造体の IfType メンバーがIF\_TYPE\_TUNNEL場合にトンネルによって使用されるカプセル化メソッド。 トンネルの種類は IANA によって定義されます。 詳細については、「IANAifType-MIB 定義と Windows SDK」を参照してください。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でサポートされています。

FWPS\_FIELD\_ALE\_AUTH\_RECV\_ACCEPT\_V6\_LOCAL\_INTERFACE\_INDEX

ネットワーク スタックによって列挙されるローカル ネットワーク インターフェイスのインデックス。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でサポートされています。

FWPS\_FIELD\_ALE\_AUTH\_RECV\_ACCEPT\_V6\_ARRIVAL\_SUB\_INTERFACE\_INDEX

ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でサポートされています。

FWPS\_FIELD\_ALE\_AUTH\_RECV\_ACCEPT\_V6\_SIO\_FIREWALL\_SOCKET\_PROPERTY ソケットに関連付けられている IP\_PROTECTION\_LEVEL プロパティ。

Windows 7 以降でサポートされています。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_bind_redirect_v4"} -->
## FWPS_FIELDS_ALE_BIND_REDIRECT_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_bind_redirect_v4
- Summary: FWPS_LAYER_ALE_BIND_REDIRECT_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_BIND_REDIRECT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_BIND_REDIRECT_V4_ {
  FWPS_FIELD_ALE_BIND_REDIRECT_V4_ALE_APP_ID,
  FWPS_FIELD_ALE_BIND_REDIRECT_V4_ALE_USER_ID,
  FWPS_FIELD_ALE_BIND_REDIRECT_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_BIND_REDIRECT_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_BIND_REDIRECT_V4_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_BIND_REDIRECT_V4_IP_PROTOCOL,
  FWPS_FIELD_ALE_BIND_REDIRECT_V4_FLAGS,
  FWPS_FIELD_ALE_BIND_REDIRECT_V4_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_BIND_REDIRECT_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_BIND_REDIRECT_V4_COMPARTMENT_ID,
  FWPS_FIELD_ALE_BIND_REDIRECT_V4_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_BIND_REDIRECT_V4_MAX
} FWPS_FIELDS_ALE_BIND_REDIRECT_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V4_ALE_APP_ID`アプリケーションの完全パス。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V4_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V4_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V4_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V4_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V4_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`アプリケーションの完全修飾バイナリ名 (FQBN) 値。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V4_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名の文字列であることを示します。Windows Server 2022 23H2 以降でサポートされています。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_bind_redirect_v6"} -->
## FWPS_FIELDS_ALE_BIND_REDIRECT_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_bind_redirect_v6
- Summary: FWPS_LAYER_ALE_BIND_REDIRECT_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_BIND_REDIRECT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_BIND_REDIRECT_V6_ {
  FWPS_FIELD_ALE_BIND_REDIRECT_V6_ALE_APP_ID,
  FWPS_FIELD_ALE_BIND_REDIRECT_V6_ALE_USER_ID,
  FWPS_FIELD_ALE_BIND_REDIRECT_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_BIND_REDIRECT_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_BIND_REDIRECT_V6_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_BIND_REDIRECT_V6_IP_PROTOCOL,
  FWPS_FIELD_ALE_BIND_REDIRECT_V6_FLAGS,
  FWPS_FIELD_ALE_BIND_REDIRECT_V6_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_BIND_REDIRECT_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_BIND_REDIRECT_V6_COMPARTMENT_ID,
  FWPS_FIELD_ALE_BIND_REDIRECT_V6_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_BIND_REDIRECT_V6_MAX
} FWPS_FIELDS_ALE_BIND_REDIRECT_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V6_ALE_APP_ID`アプリケーションの完全パス。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V6_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V6_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V6_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V6_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V6_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`アプリケーションの完全修飾バイナリ名 (FQBN) 値。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V6_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名の文字列であることを示します。Windows Server 2022 23H2 以降でサポートされています。 |
| `FWPS_FIELD_ALE_BIND_REDIRECT_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_connect_redirect_v4"} -->
## FWPS_FIELDS_ALE_CONNECT_REDIRECT_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_connect_redirect_v4
- Summary: FWPS_LAYER_ALE_CONNECT_REDIRECT_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_CONNECT_REDIRECT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_CONNECT_REDIRECT_V4_ {
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_ALE_APP_ID,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_ALE_USER_ID,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_IP_PROTOCOL,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_IP_DESTINATION_ADDRESS_TYPE,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_IP_REMOTE_PORT,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_FLAGS,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_ALE_ORIGINAL_APP_ID,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_COMPARTMENT_ID,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_MAX
} FWPS_FIELDS_ALE_CONNECT_REDIRECT_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_ALE_APP_ID`アプリケーションの完全なパス。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙体によって定義されます。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_IP_DESTINATION_ADDRESS_TYPE`宛先 IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙体によって定義されます。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags: [条件フラグのフィルター処理に関するページを](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_ALE_ORIGINAL_APP_ID`プロキシ接続用の元のアプリケーションの完全パス。 アプリケーションがプロキシされていない場合、このパスは **xxx\_ALE\_APP\_ID**と同じです。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`アプリケーションの完全修飾バイナリ名 (FQBN) 値。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名文字列であることを示します。Windows Server 2022 23H2 以降でサポートされます。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 注釈

の次の `fwpsu.h` マクロは、 **FWPS\_FIELDS\_ALE\_CONNECT\_REDIRECT\_V4** 列挙値で定義されています。

```cpp
#define FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_ICMP_TYPE \
        FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_IP_LOCAL_PORT

#define FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_ICMP_CODE \
        FWPS_FIELD_ALE_CONNECT_REDIRECT_V4_IP_REMOTE_PORT
```

これらのマクロは、次の IPV4 データ フィールドにアクセスするために使用されます。

FWPS\_FIELD\_ALE\_CONNECT\_REDIRECT\_V4\_ICMP\_TYPE

RFC 792 で指定されている ICMP 型フィールド。

FWPS\_FIELD\_ALE\_CONNECT\_REDIRECT\_V4\_ICMP\_CODE

RFC 792 で指定されている ICMP コード フィールド。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_connect_redirect_v6"} -->
## FWPS_FIELDS_ALE_CONNECT_REDIRECT_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_connect_redirect_v6
- Summary: FWPS_LAYER_ALE_CONNECT_REDIRECT_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_CONNECT_REDIRECT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_CONNECT_REDIRECT_V6_ {
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_ALE_APP_ID,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_ALE_USER_ID,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_IP_PROTOCOL,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_IP_DESTINATION_ADDRESS_TYPE,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_IP_REMOTE_PORT,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_FLAGS,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_ALE_ORIGINAL_APP_ID,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_COMPARTMENT_ID,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_MAX
} FWPS_FIELDS_ALE_CONNECT_REDIRECT_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_ALE_APP_ID`アプリケーションの完全パス。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_IP_DESTINATION_ADDRESS_TYPE`宛先 IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_ALE_ORIGINAL_APP_ID`プロキシ接続用の元のアプリケーションの完全パス。 アプリケーションがプロキシされていない場合、このパスは **xxx\_ALE\_APP\_ID**と同じです。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`アプリケーションの完全修飾バイナリ名 (FQBN) 値。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名の文字列であることを示します。Windows Server 2022 23H2 以降でサポートされています。 |
| `FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 注釈

の次の `fwpsu.h` マクロは、 **FWPS\_FIELDS\_ALE\_CONNECT\_REDIRECT\_V6** 列挙値で定義されています。

```cpp
#define FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_ICMP_TYPE \
        FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_IP_LOCAL_PORT

#define FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_ICMP_CODE \
        FWPS_FIELD_ALE_CONNECT_REDIRECT_V6_IP_REMOTE_PORT
```

これらのマクロは、次の IPV6 データ フィールドにアクセスするために使用されます。

FWPS\_FIELD\_ALE\_CONNECT\_REDIRECT\_V6\_ICMP\_TYPE

RFC 792 で指定されている ICMP 型フィールド。

FWPS\_FIELD\_ALE\_CONNECT\_REDIRECT\_V6\_ICMP\_CODE

RFC 792 で指定されている ICMP コード フィールド。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_endpoint_closure_v4"} -->
## FWPS_FIELDS_ALE_ENDPOINT_CLOSURE_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_endpoint_closure_v4
- Summary: FWPS_LAYER_ALE_ENDPOINT_CLOSURE_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_ENDPOINT_CLOSURE_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_ENDPOINT_CLOSURE_V4_ {
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_ALE_APP_ID,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_ALE_USER_ID,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_IP_PROTOCOL,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_IP_REMOTE_PORT,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_FLAGS,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_COMPARTMENT_ID,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_MAX
} FWPS_FIELDS_ALE_ENDPOINT_CLOSURE_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_ALE_APP_ID`アプリケーションの完全なパス。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙体によって定義されます。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags: [条件フラグのフィルター処理に関するページを](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`アプリケーションの完全修飾バイナリ名 (FQBN) 値。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名文字列であることを示します。Windows Server 2022 23H2 以降でサポートされます。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_endpoint_closure_v6"} -->
## FWPS_FIELDS_ALE_ENDPOINT_CLOSURE_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_endpoint_closure_v6
- Summary: FWPS_LAYER_ALE_ENDPOINT_CLOSURE_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_ENDPOINT_CLOSURE_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_ENDPOINT_CLOSURE_V6_ {
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_ALE_APP_ID,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_ALE_USER_ID,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_IP_PROTOCOL,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_IP_REMOTE_PORT,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_FLAGS,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_COMPARTMENT_ID,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_MAX
} FWPS_FIELDS_ALE_ENDPOINT_CLOSURE_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_ALE_APP_ID`アプリケーションの完全なパス。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙体によって定義されます。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags: [条件フラグのフィルター処理に関するページを](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`アプリケーションの完全修飾バイナリ名 (FQBN) 値。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名文字列であることを示します。Windows Server 2022 23H2 以降でサポートされます。 |
| `FWPS_FIELD_ALE_ENDPOINT_CLOSURE_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_flow_established_v4"} -->
## FWPS_FIELDS_ALE_FLOW_ESTABLISHED_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_flow_established_v4
- Summary: FWPS_LAYER_ALE_FLOW_ESTABLISHED_V4およびFWPS_LAYER_ALE_FLOW_ESTABLISHED_V4_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

FWPS\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V4**レイヤーと**[FWPS_LAYER_ALE_FLOW_ESTABLISHED_V4_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_FLOW_ESTABLISHED_V4_ {
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_ALE_APP_ID,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_ALE_USER_ID,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_PROTOCOL,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_REMOTE_PORT,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_ALE_REMOTE_USER_ID,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_ALE_REMOTE_MACHINE_ID,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_DESTINATION_ADDRESS_TYPE,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_DIRECTION,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_INTERFACE_TYPE,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_TUNNEL_TYPE,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_FLAGS,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_ALE_ORIGINAL_APP_ID,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_COMPARTMENT_ID,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_RESERVED_0,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_RESERVED_1,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_RESERVED_2,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_RESERVED_3,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_MAX
} FWPS_FIELDS_ALE_FLOW_ESTABLISHED_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_ALE_APP_ID`アプリケーションの完全パス。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_ALE_REMOTE_USER_ID`リモート ユーザーの識別。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_ALE_REMOTE_MACHINE_ID`リモート コンピューターの識別。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_DESTINATION_ADDRESS_TYPE`宛先 IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_DIRECTION`使用可能な値は **、FWP\_DIRECTION\_INBOUND** と **FWP\_DIRECTION\_OUTBOUND**です。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_INTERFACE_TYPE`インターネット割り当て番号機関で定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_ALE_ORIGINAL_APP_ID`プロキシ接続用の元のアプリケーションの完全パス。 アプリケーションがプロキシされていない場合、このパスは **xxx\_ALE\_APP\_ID**と同じです。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`アプリケーションの完全修飾バイナリ名 (FQBN) 値。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_RESERVED_0`予約済み。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_RESERVED_1`予約済み。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_RESERVED_2`予約済み。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_RESERVED_3`予約済み。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名の文字列であることを示します。Windows Server 2022 23H2 以降でサポートされています。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 注釈

の次の `fwpsu.h` マクロは、 **FWPS\_FIELDS\_ALE\_FLOW\_ESTABLISHED\_V4** 列挙値で定義されています。

```cpp
#define FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_ICMP_TYPE \
        FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_LOCAL_PORT

#define FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_ICMP_CODE \
        FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_REMOTE_PORT
```

これらのマクロは、次の IPV4 データ フィールドにアクセスするために使用されます。

FWPS\_FIELD\_ALE\_FLOW\_ESTABLISHED\_V4\_ICMP\_TYPE

RFC 792 で指定されている ICMP 型フィールド。

FWPS\_FIELD\_ALE\_FLOW\_ESTABLISHED\_V4\_ICMP\_CODE

RFC 792 で指定されている ICMP コード フィールド。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_flow_established_v6"} -->
## FWPS_FIELDS_ALE_FLOW_ESTABLISHED_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_flow_established_v6
- Summary: FWPS_LAYER_ALE_FLOW_ESTABLISHED_V6およびFWPS_LAYER_ALE_FLOW_ESTABLISHED_V6_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_FLOW_ESTABLISHED_V6およびFWPS_LAYER_ALE_FLOW_ESTABLISHED_V6_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_FLOW_ESTABLISHED_V6_ {
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_ALE_APP_ID,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_ALE_USER_ID,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_PROTOCOL,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_REMOTE_PORT,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_ALE_REMOTE_USER_ID,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_ALE_REMOTE_MACHINE_ID,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_DESTINATION_ADDRESS_TYPE,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_DIRECTION,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_INTERFACE_TYPE,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_TUNNEL_TYPE,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_FLAGS,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_ALE_ORIGINAL_APP_ID,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_COMPARTMENT_ID,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_RESERVED_0,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_RESERVED_1,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_RESERVED_2,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_RESERVED_3,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_MAX
} FWPS_FIELDS_ALE_FLOW_ESTABLISHED_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_ALE_APP_ID`アプリケーションの完全パス。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_ALE_REMOTE_USER_ID`リモート ユーザーの識別。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_ALE_REMOTE_MACHINE_ID`リモート コンピューターの識別。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_DESTINATION_ADDRESS_TYPE`宛先 IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_DIRECTION`使用可能な値は **、FWP\_DIRECTION\_INBOUND** と **FWP\_DIRECTION\_OUTBOUND**です。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_INTERFACE_TYPE`インターネット割り当て番号機関で定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_ALE_ORIGINAL_APP_ID`プロキシ接続用の元のアプリケーションの完全パス。 アプリケーションがプロキシされていない場合、このパスは **xxx\_ALE\_APP\_ID**と同じです。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`アプリケーションの完全修飾バイナリ名 (FQBN) 値。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_RESERVED_0`予約済み。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_RESERVED_1`予約済み。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_RESERVED_2`予約済み。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_RESERVED_3`予約済み。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名の文字列であることを示します。Windows Server 2022 23H2 以降でサポートされています。 |
| `FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 注釈

の次の `fwpsu.h` マクロは、 **FWPS\_FIELDS\_ALE\_FLOW\_ESTABLISHED\_V6** 列挙値で定義されています。

```cpp
#define FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_ICMP_TYPE \
        FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_LOCAL_PORT

#define FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_ICMP_CODE \
        FWPS_FIELD_ALE_FLOW_ESTABLISHED_V6_IP_REMOTE_PORT
```

これらのマクロは、次の IPV6 データ フィールドにアクセスするために使用されます。

FWPS\_FIELD\_ALE\_FLOW\_ESTABLISHED\_V6\_ICMP\_TYPE

RFC 792 で指定されている ICMP 型フィールド。

FWPS\_FIELD\_ALE\_FLOW\_ESTABLISHED\_V6\_ICMP\_CODE

RFC 792 で指定されている ICMP コード フィールド。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_resource_assignment_v4"} -->
## FWPS_FIELDS_ALE_RESOURCE_ASSIGNMENT_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_resource_assignment_v4
- Summary: FWPS_LAYER_ALE_RESOURCE_ASSIGNMENT_V4およびFWPS_LAYER_ALE_RESOURCE_ASSIGNMENT_V4_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_RESOURCE_ASSIGNMENT_V4およびFWPS_LAYER_ALE_RESOURCE_ASSIGNMENT_V4_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_RESOURCE_ASSIGNMENT_V4_ {
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_ALE_APP_ID,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_ALE_USER_ID,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_IP_PROTOCOL,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_ALE_PROMISCUOUS_MODE,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_FLAGS,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_INTERFACE_TYPE,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_TUNNEL_TYPE,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_LOCAL_INTERFACE_PROFILE_ID,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_SIO_FIREWALL_SOCKET_PROPERTY,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_COMPARTMENT_ID,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_RESERVED_0,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_RESERVED_1,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_MAX
} FWPS_FIELDS_ALE_RESOURCE_ASSIGNMENT_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_ALE_APP_ID`アプリケーションの完全パス。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_ALE_PROMISCUOUS_MODE`使用可能な値は、 **SIO\_RCVALL**、 **SIO\_RCVALL\_IGMPMCAST**、 **およびSIO\_RCVALL\_MCAST**です。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_INTERFACE_TYPE`インターネット割り当て番号機関で定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_LOCAL_INTERFACE_PROFILE_ID`ローカル IP に関連付けられているネットワーク インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)アドレス。 使用可能なネットワーク カテゴリの値は、パブリック (1)、プライベート (2)、またはドメイン (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_SIO_FIREWALL_SOCKET_PROPERTY`ソケット **に** 関連付けられている IP\_PROTECTION\_LEVEL プロパティ。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`TBDWindows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_RESERVED_0`予約済み。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_RESERVED_1`予約済み。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名の文字列であることを示します。Windows Server 2022 23H2 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V4_MAX`この列挙体の最大値。 この値は、ネットワーク ドライバー インターフェイス仕様 (NDIS) ヘッダー ファイルとバイナリの将来のバージョンで変更される可能性があります。 |

### 注釈

暗黙的バインドの場合、ローカル アドレスとポート情報が使用できない可能性があります。 このような状況では、 **FWPS\_FIELD\_ALE\_RESOURCE\_ASSIGNMENT\_V4\_IP\_LOCAL\_ADDRESS**、 **FWPS\_FIELD\_ALE\_RESOURCE\_ASSIGNMENT\_V4\_IP\_LOCAL\_ADDRESS\_TYPE**、 **FWPS\_FIELD\_ALE\_RESOURCE\_ASSIGNMENT\_V4\_IP\_LOCAL\_PORTデータ フィールド** の種類が **FWP\_EMPTY** である可能性があります。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_resource_assignment_v6"} -->
## FWPS_FIELDS_ALE_RESOURCE_ASSIGNMENT_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_resource_assignment_v6
- Summary: FWPS_LAYER_ALE_RESOURCE_ASSIGNMENT_V6およびFWPS_LAYER_ALE_RESOURCE_ASSIGNMENT_V6_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_RESOURCE_ASSIGNMENT_V6およびFWPS_LAYER_ALE_RESOURCE_ASSIGNMENT_V6_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_RESOURCE_ASSIGNMENT_V6_ {
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_ALE_APP_ID,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_ALE_USER_ID,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_IP_PROTOCOL,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_ALE_PROMISCUOUS_MODE,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_FLAGS,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_INTERFACE_TYPE,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_TUNNEL_TYPE,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_LOCAL_INTERFACE_PROFILE_ID,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_SIO_FIREWALL_SOCKET_PROPERTY,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_COMPARTMENT_ID,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_RESERVED_0,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_RESERVED_1,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_MAX
} FWPS_FIELDS_ALE_RESOURCE_ASSIGNMENT_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_ALE_APP_ID`アプリケーションの完全パス。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_ALE_PROMISCUOUS_MODE`使用可能な値は、 **SIO\_RCVALL**、 **SIO\_RCVALL\_IGMPMCAST**、 **およびSIO\_RCVALL\_MCAST**です。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_INTERFACE_TYPE`インターネット割り当て番号機関で定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_LOCAL_INTERFACE_PROFILE_ID`ローカル IP に関連付けられているネットワーク インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)アドレス。 使用可能なネットワーク カテゴリの値は、パブリック (1)、プライベート (2)、またはドメイン (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_SIO_FIREWALL_SOCKET_PROPERTY`ソケット **に** 関連付けられている IP\_PROTECTION\_LEVEL プロパティ。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`TBDWindows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_RESERVED_0`予約済み。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_RESERVED_1`予約済み。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名の文字列であることを示します。Windows Server 2022 23H2 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_ASSIGNMENT_V6_MAX`この列挙体の最大値。 この値は、ネットワーク ドライバー インターフェイス仕様 (NDIS) ヘッダー ファイルとバイナリの将来のバージョンで変更される可能性があります。 |

### 注釈

暗黙的バインドの場合、ローカル アドレスとポート情報が使用できない可能性があります。 その場合、 **FWPS\_FIELD\_ALE\_RESOURCE\_ASSIGNMENT\_V6\_IP\_LOCAL\_ADDRESS**、 **FWPS\_FIELD\_ALE\_RESOURCE\_ASSIGNMENT\_V6\_IP\_LOCAL\_ADDRESS\_TYPE**、 **FWPS\_FIELD\_ALE\_RESOURCE\_ASSIGNMENT\_V6\_IP\_LOCAL\_PORTのデータ** フィールドの種類は **FWP\_EMPTY** である可能性があります。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_resource_release_v4"} -->
## FWPS_FIELDS_ALE_RESOURCE_RELEASE_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_resource_release_v4
- Summary: FWPS_LAYER_ALE_RESOURCE_RELEASE_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_RESOURCE_RELEASE_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_RESOURCE_RELEASE_V4_ {
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_ALE_APP_ID,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_ALE_USER_ID,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_IP_PROTOCOL,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_FLAGS,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_COMPARTMENT_ID,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_MAX
} FWPS_FIELDS_ALE_RESOURCE_RELEASE_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_ALE_APP_ID`アプリケーションの完全なパス。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙体によって定義されます。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags: [条件フラグのフィルター処理に関するページを](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`TBDWindows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名文字列であることを示します。Windows Server 2022 23H2 以降でサポートされます。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V4_MAX`この列挙体の最大値。 この値は、ネットワーク ドライバー インターフェイス仕様 (NDIS) ヘッダー ファイルとバイナリの将来のバージョンで変更される可能性があります。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_resource_release_v6"} -->
## FWPS_FIELDS_ALE_RESOURCE_RELEASE_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_resource_release_v6
- Summary: FWPS_LAYER_ALE_RESOURCE_RELEASE_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_RESOURCE_RELEASE_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_ALE_RESOURCE_RELEASE_V6_ {
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_ALE_APP_ID,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_ALE_USER_ID,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_IP_LOCAL_PORT,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_IP_PROTOCOL,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_FLAGS,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_ALE_PACKAGE_ID,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_COMPARTMENT_ID,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_PACKAGE_FAMILY_NAME,
  FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_MAX
} FWPS_FIELDS_ALE_RESOURCE_RELEASE_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_ALE_APP_ID`アプリケーションの完全パス。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`TBDWindows 10 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_PACKAGE_FAMILY_NAME`リソースがパッケージ ファミリ名の文字列であることを示します。Windows Server 2022 23H2 以降でサポートされています。 |
| `FWPS_FIELD_ALE_RESOURCE_RELEASE_V6_MAX`この列挙体の最大値。 この値は、ネットワーク ドライバー インターフェイス仕様 (NDIS) ヘッダー ファイルとバイナリの将来のバージョンで変更される可能性があります。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_datagram_data_v4"} -->
## FWPS_FIELDS_DATAGRAM_DATA_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_datagram_data_v4
- Summary: FWPS_LAYER_ALE_RESOURCE_ASSIGNMENT_V4およびFWPS_LAYER_ALE_RESOURCE_ASSIGNMENT_V4_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_RESOURCE_ASSIGNMENT_V4およびFWPS_LAYER_ALE_RESOURCE_ASSIGNMENT_V4_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_DATAGRAM_DATA_V4_ {
  FWPS_FIELD_DATAGRAM_DATA_V4_IP_PROTOCOL,
  FWPS_FIELD_DATAGRAM_DATA_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_DATAGRAM_DATA_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_DATAGRAM_DATA_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_DATAGRAM_DATA_V4_IP_LOCAL_PORT,
  FWPS_FIELD_DATAGRAM_DATA_V4_IP_REMOTE_PORT,
  FWPS_FIELD_DATAGRAM_DATA_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_DATAGRAM_DATA_V4_INTERFACE_INDEX,
  FWPS_FIELD_DATAGRAM_DATA_V4_SUB_INTERFACE_INDEX,
  FWPS_FIELD_DATAGRAM_DATA_V4_DIRECTION,
  FWPS_FIELD_DATAGRAM_DATA_V4_FLAGS,
  FWPS_FIELD_DATAGRAM_DATA_V4_INTERFACE_TYPE,
  FWPS_FIELD_DATAGRAM_DATA_V4_TUNNEL_TYPE,
  FWPS_FIELD_DATAGRAM_DATA_V4_COMPARTMENT_ID,
  FWPS_FIELD_DATAGRAM_DATA_V4_MAX
} FWPS_FIELDS_DATAGRAM_DATA_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_DATAGRAM_DATA_V4_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_DATAGRAM_DATA_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_DATAGRAM_DATA_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_DATAGRAM_DATA_V4_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_DATAGRAM_DATA_V4_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_DATAGRAM_DATA_V4_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_DATAGRAM_DATA_V4_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_DATAGRAM_DATA_V4_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク サブインターフェイスのインデックス。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_DATAGRAM_DATA_V4_DIRECTION`使用可能な値は **、FWP\_DIRECTION\_INBOUND** と **FWP\_DIRECTION\_OUTBOUND**です。 |
| `FWPS_FIELD_DATAGRAM_DATA_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_DATAGRAM_DATA_V4_INTERFACE_TYPE`インターネット割り当て番号機関で定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_DATAGRAM_DATA_V4_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_DATAGRAM_DATA_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_DATAGRAM_DATA_V4_MAX`この列挙体の最大値。 この値は、ネットワーク ドライバー インターフェイス仕様 (NDIS) ヘッダー ファイルとバイナリの将来のバージョンで変更される可能性があります。 |

### 注釈

の次の `fwpsu.h` マクロは、 **FWPS\_FIELDS\_DATAGRAM\_DATA\_V4** 列挙値で定義されています。

```cpp
#define FWPS_FIELD_DATAGRAM_DATA_V4_ICMP_TYPE \
        FWPS_FIELD_DATAGRAM_DATA_V4_IP_LOCAL_PORT

#define FWPS_FIELD_DATAGRAM_DATA_V4_ICMP_CODE \
        FWPS_FIELD_DATAGRAM_DATA_V4_IP_REMOTE_PORT
```

これらのマクロは、次の IPV4 データ フィールドにアクセスするために使用されます。

FWPS\_FIELD\_DATAGRAM\_DATA\_V4\_ICMP\_TYPE

RFC 792 で指定されている ICMP 型フィールド。

FWPS\_FIELD\_DATAGRAM\_DATA\_V4\_ICMP\_CODE

RFC 792 で指定されている ICMP コード フィールド。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_datagram_data_v6"} -->
## FWPS_FIELDS_DATAGRAM_DATA_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_datagram_data_v6
- Summary: FWPS_LAYER_ALE_RESOURCE_ASSIGNMENT_V6およびFWPS_LAYER_ALE_RESOURCE_ASSIGNMENT_V6_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_ALE_RESOURCE_ASSIGNMENT_V6およびFWPS_LAYER_ALE_RESOURCE_ASSIGNMENT_V6_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_DATAGRAM_DATA_V6_ {
  FWPS_FIELD_DATAGRAM_DATA_V6_IP_PROTOCOL,
  FWPS_FIELD_DATAGRAM_DATA_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_DATAGRAM_DATA_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_DATAGRAM_DATA_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_DATAGRAM_DATA_V6_IP_LOCAL_PORT,
  FWPS_FIELD_DATAGRAM_DATA_V6_IP_REMOTE_PORT,
  FWPS_FIELD_DATAGRAM_DATA_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_DATAGRAM_DATA_V6_INTERFACE_INDEX,
  FWPS_FIELD_DATAGRAM_DATA_V6_SUB_INTERFACE_INDEX,
  FWPS_FIELD_DATAGRAM_DATA_V6_DIRECTION,
  FWPS_FIELD_DATAGRAM_DATA_V6_FLAGS,
  FWPS_FIELD_DATAGRAM_DATA_V6_INTERFACE_TYPE,
  FWPS_FIELD_DATAGRAM_DATA_V6_TUNNEL_TYPE,
  FWPS_FIELD_DATAGRAM_DATA_V6_COMPARTMENT_ID,
  FWPS_FIELD_DATAGRAM_DATA_V6_MAX
} FWPS_FIELDS_DATAGRAM_DATA_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_DATAGRAM_DATA_V6_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_DATAGRAM_DATA_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_DATAGRAM_DATA_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_DATAGRAM_DATA_V6_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙体によって定義されます。 |
| `FWPS_FIELD_DATAGRAM_DATA_V6_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_DATAGRAM_DATA_V6_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_DATAGRAM_DATA_V6_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_DATAGRAM_DATA_V6_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク サブインターフェイスのインデックス。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_DATAGRAM_DATA_V6_DIRECTION`使用可能な値は **、FWP\_DIRECTION\_INBOUND** と **FWP\_DIRECTION\_OUTBOUND**です。 |
| `FWPS_FIELD_DATAGRAM_DATA_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags: [条件フラグのフィルター処理に関するページを](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_DATAGRAM_DATA_V6_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_DATAGRAM_DATA_V6_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_DATAGRAM_DATA_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_DATAGRAM_DATA_V6_MAX`この列挙体の最大値。 この値は、ネットワーク ドライバー インターフェイス仕様 (NDIS) ヘッダー ファイルとバイナリの将来のバージョンで変更される可能性があります。 |

### 注釈

の次の `fwpsu.h` マクロは、 **FWPS\_FIELDS\_DATAGRAM\_DATA\_V6** 列挙値で定義されています。

```cpp
#define FWPS_FIELD_DATAGRAM_DATA_V6_ICMP_TYPE \
        FWPS_FIELD_DATAGRAM_DATA_V6_IP_LOCAL_PORT

#define FWPS_FIELD_DATAGRAM_DATA_V6_ICMP_CODE \
        FWPS_FIELD_DATAGRAM_DATA_V6_IP_REMOTE_PORT
```

これらのマクロは、次の IPV6 データ フィールドにアクセスするために使用されます。

FWPS\_FIELD\_DATAGRAM\_DATA\_V6\_ICMP\_TYPE

RFC 792 で指定されている ICMP 型フィールド。

FWPS\_FIELD\_DATAGRAM\_DATA\_V6\_ICMP\_CODE

RFC 792 で指定されている ICMP コード フィールド。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_egress_vswitch_ethernet"} -->
## FWPS_FIELDS_EGRESS_VSWITCH_ETHERNET - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_egress_vswitch_ethernet
- Summary: FWPS_LAYER_EGRESS_VSWITCH_ETHERNETランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

**FWPS\_FIELDS\_EGRESS\_VSWITCH\_ETHERNET** (以前**のFWPS\_FIELDS\_EGRESS\_VSWITCH\_802\_3**) 列挙型は、[FWPS_LAYER_EGRESS_VSWITCH_ETHERNET](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_EGRESS_VSWITCH_ETHERNET_ {
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_MAC_SOURCE_ADDRESS,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_MAC_SOURCE_ADDRESS_TYPE,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_MAC_DESTINATION_ADDRESS,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_MAC_DESTINATION_ADDRESS_TYPE,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_ETHER_TYPE,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VLAN_ID,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_TENANT_NETWORK_ID,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_ID,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_NETWORK_TYPE,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_SOURCE_INTERFACE_ID,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_SOURCE_INTERFACE_TYPE,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_SOURCE_VM_ID,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_DESTINATION_INTERFACE_ID,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_DESTINATION_INTERFACE_TYPE,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_DESTINATION_VM_ID,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_L2_FLAGS,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_COMPARTMENT_ID,
  FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_MAX
} FWPS_FIELDS_EGRESS_VSWITCH_ETHERNET;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_MAC_SOURCE_ADDRESS`仮想スイッチエグレス MAC ソース アドレス フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_MAC_SOURCE_ADDRESS_TYPE`仮想スイッチエグレス MAC 送信元アドレスの種類フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_MAC_DESTINATION_ADDRESS`仮想スイッチエグレス MAC 宛先アドレス フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_MAC_DESTINATION_ADDRESS_TYPE`仮想スイッチエグレス MAC 宛先アドレスの種類フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_ETHER_TYPE`仮想スイッチエグレス イーサネット EtherType フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VLAN_ID`仮想スイッチ エグレス仮想 LAN (VLAN) 識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_TENANT_NETWORK_ID`仮想スイッチエグレス テナントネットワーク識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_ID`仮想スイッチ エグレス イーサネット仮想スイッチ識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_NETWORK_TYPE`仮想スイッチ エグレス イーサネット仮想スイッチのネットワークの種類フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_SOURCE_INTERFACE_ID`仮想スイッチ エグレス イーサネット仮想スイッチソース識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_SOURCE_INTERFACE_TYPE`仮想スイッチ エグレス イーサネット仮想スイッチソース インターフェイスの種類フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_SOURCE_VM_ID`TBD |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_DESTINATION_INTERFACE_ID`仮想スイッチ エグレス イーサネット仮想スイッチ宛先インターフェイス識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_DESTINATION_INTERFACE_TYPE`仮想スイッチ エグレス イーサネット仮想スイッチ宛先インターフェイスの種類フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_VSWITCH_DESTINATION_VM_ID`仮想スイッチ エグレス イーサネット仮想スイッチの宛先仮想マシン (VM) 識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_L2_FLAGS`レイヤー 2 (L2) フラグのビットごとの OR。 フィルター条件フラグの一覧については、「条件フラグの [フィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。 |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_EGRESS_VSWITCH_ETHERNET_MAX`この列挙体の最大値。 この値は、NDIS ヘッダー ファイルとバイナリの将来のバージョンで変更される可能性があります。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_egress_vswitch_transport_v4"} -->
## FWPS_FIELDS_EGRESS_VSWITCH_TRANSPORT_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_egress_vswitch_transport_v4
- Summary: FWPS_LAYER_EGRESS_VSWITCH_TRANSPORT_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_EGRESS_VSWITCH_TRANSPORT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_EGRESS_VSWITCH_TRANSPORT_V4_ {
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_IP_SOURCE_ADDRESS,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_IP_DESTINATION_ADDRESS,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_IP_PROTOCOL,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_IP_SOURCE_PORT,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_IP_DESTINATION_PORT,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VLAN_ID,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_TENANT_NETWORK_ID,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_ID,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_NETWORK_TYPE,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_SOURCE_INTERFACE_ID,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_SOURCE_INTERFACE_TYPE,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_SOURCE_VM_ID,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_DESTINATION_INTERFACE_ID,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_DESTINATION_INTERFACE_TYPE,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_DESTINATION_VM_ID,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_L2_FLAGS,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_COMPARTMENT_ID,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_MAX
} FWPS_FIELDS_EGRESS_VSWITCH_TRANSPORT_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_IP_SOURCE_ADDRESS`仮想スイッチエグレス IP ソース アドレス フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_IP_DESTINATION_ADDRESS`仮想スイッチエグレス IP 宛先アドレス フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_IP_PROTOCOL`仮想スイッチエグレス IP プロトコル フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_IP_SOURCE_PORT`仮想スイッチエグレス IP ソース ポート フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_IP_DESTINATION_PORT`仮想スイッチエグレス IP 宛先ポート フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VLAN_ID`仮想スイッチ エグレス仮想 LAN (VLAN) 識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_TENANT_NETWORK_ID`仮想スイッチ エグレス仮想スイッチのテナント ネットワーク識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_ID`仮想スイッチエグレス識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_NETWORK_TYPE`仮想スイッチエグレス ネットワークの種類フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_SOURCE_INTERFACE_ID`仮想スイッチ エグレス ソース インターフェイス識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_SOURCE_INTERFACE_TYPE`仮想スイッチ エグレス ソース インターフェイスの種類フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_SOURCE_VM_ID`仮想スイッチ エグレス ソース仮想マシン (VM) 識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_DESTINATION_INTERFACE_ID`仮想スイッチエグレス宛先インターフェイス識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_DESTINATION_INTERFACE_TYPE`仮想スイッチエグレス宛先インターフェイスの種類フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_DESTINATION_VM_ID`仮想スイッチ エグレス宛先仮想マシン (VM) 識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_L2_FLAGS`レイヤー 2 (L2) フラグのビットごとの OR。 フィルター条件フラグの一覧については、「条件フラグの [フィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V4_MAX`この列挙体の最大値。 この値は、NDIS ヘッダー ファイルとバイナリの将来のバージョンで変更される可能性があります。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_egress_vswitch_transport_v6"} -->
## FWPS_FIELDS_EGRESS_VSWITCH_TRANSPORT_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_egress_vswitch_transport_v6
- Summary: FWPS_LAYER_EGRESS_VSWITCH_TRANSPORT_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_EGRESS_VSWITCH_TRANSPORT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_EGRESS_VSWITCH_TRANSPORT_V6_ {
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_IP_SOURCE_ADDRESS,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_IP_DESTINATION_ADDRESS,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_IP_PROTOCOL,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_IP_SOURCE_PORT,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_IP_DESTINATION_PORT,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VLAN_ID,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_TENANT_NETWORK_ID,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_ID,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_NETWORK_TYPE,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_SOURCE_INTERFACE_ID,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_SOURCE_INTERFACE_TYPE,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_SOURCE_VM_ID,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_DESTINATION_INTERFACE_ID,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_DESTINATION_INTERFACE_TYPE,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_DESTINATION_VM_ID,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_L2_FLAGS,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_COMPARTMENT_ID,
  FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_MAX
} FWPS_FIELDS_EGRESS_VSWITCH_TRANSPORT_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_IP_SOURCE_ADDRESS`仮想スイッチエグレス IP ソース アドレス フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_IP_DESTINATION_ADDRESS`仮想スイッチエグレス IP 宛先アドレス フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_IP_PROTOCOL`仮想スイッチエグレス IP プロトコル フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_IP_SOURCE_PORT`仮想スイッチエグレス IP ソース ポート フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_IP_DESTINATION_PORT`仮想スイッチエグレス IP 宛先ポート フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VLAN_ID`仮想スイッチ エグレス仮想 LAN (VLAN) 識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_TENANT_NETWORK_ID`仮想スイッチ エグレス仮想スイッチのテナント ネットワーク識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_ID`仮想スイッチエグレス識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_NETWORK_TYPE`仮想スイッチエグレス ネットワークの種類フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_SOURCE_INTERFACE_ID`仮想スイッチ エグレス ソース インターフェイス識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_SOURCE_INTERFACE_TYPE`仮想スイッチ エグレス ソース インターフェイスの種類フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_SOURCE_VM_ID`仮想スイッチ エグレス ソース仮想マシン (VM) 識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_DESTINATION_INTERFACE_ID`仮想スイッチエグレス宛先インターフェイス識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_DESTINATION_INTERFACE_TYPE`仮想スイッチエグレス宛先インターフェイスの種類フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_DESTINATION_VM_ID`仮想スイッチ エグレス宛先仮想マシン (VM) 識別子フィールド。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_L2_FLAGS`レイヤー 2 (L2) フラグのビットごとの OR。 フィルター条件フラグの一覧については、「条件フラグの [フィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_EGRESS_VSWITCH_TRANSPORT_V6_MAX`この列挙体の最大値。 この値は、NDIS ヘッダー ファイルとバイナリの将来のバージョンで変更される可能性があります。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ikeext_v4"} -->
## FWPS_FIELDS_IKEEXT_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ikeext_v4
- Summary: FWPS_LAYER_IKEEXT_V4ランタイム フィルターレイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_IKEEXT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_IKEEXT_V4_ {
  FWPS_FIELD_IKEEXT_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_IKEEXT_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_IKEEXT_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_IKEEXT_V4_PROFILE_ID,
  FWPS_FIELD_IKEEXT_V4_IPSEC_SECURITY_REALM_ID,
  FWPS_FIELD_IKEEXT_V4_MAX
} FWPS_FIELDS_IKEEXT_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_IKEEXT_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_IKEEXT_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_IKEEXT_V4_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_IKEEXT_V4_PROFILE_ID`ネットワーク インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリ値は public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_IKEEXT_V4_IPSEC_SECURITY_REALM_ID`IPsec セキュリティ領域識別子。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_IKEEXT_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ikeext_v6"} -->
## FWPS_FIELDS_IKEEXT_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ikeext_v6
- Summary: FWPS_LAYER_IKEEXT_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_IKEEXT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_IKEEXT_V6_ {
  FWPS_FIELD_IKEEXT_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_IKEEXT_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_IKEEXT_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_IKEEXT_V6_PROFILE_ID,
  FWPS_FIELD_IKEEXT_V6_IPSEC_SECURITY_REALM_ID,
  FWPS_FIELD_IKEEXT_V6_MAX
} FWPS_FIELDS_IKEEXT_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_IKEEXT_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_IKEEXT_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_IKEEXT_V6_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_IKEEXT_V6_PROFILE_ID`ネットワーク インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリ値は public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_IKEEXT_V6_IPSEC_SECURITY_REALM_ID`IPsec セキュリティ領域識別子。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_IKEEXT_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_icmp_error_v4"} -->
## FWPS_FIELDS_INBOUND_ICMP_ERROR_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_icmp_error_v4
- Summary: FWPS_LAYER_INBOUND_ICMP_ERROR_V4およびFWPS_LAYER_INBOUND_ICMP_ERROR_V4_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_INBOUND_ICMP_ERROR_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)**およびFWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V4\_DISCARD**ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_INBOUND_ICMP_ERROR_V4_ {
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_EMBEDDED_PROTOCOL,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_EMBEDDED_REMOTE_ADDRESS,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_EMBEDDED_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_EMBEDDED_LOCAL_PORT,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_EMBEDDED_REMOTE_PORT,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_ICMP_TYPE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_ICMP_CODE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_INTERFACE_INDEX,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_SUB_INTERFACE_INDEX,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_INTERFACE_TYPE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_TUNNEL_TYPE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_IP_ARRIVAL_INTERFACE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_ARRIVAL_INTERFACE_INDEX,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_ARRIVAL_INTERFACE_TYPE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_ARRIVAL_TUNNEL_TYPE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_FLAGS,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_ARRIVAL_INTERFACE_PROFILE_ID,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_INTERFACE_QUARANTINE_EPOCH,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_COMPARTMENT_ID,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V4_MAX
} FWPS_FIELDS_INBOUND_ICMP_ERROR_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_EMBEDDED_PROTOCOL`RFC 1700 で指定されている ICMP パケットに埋め込まれている IP プロトコル番号。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_EMBEDDED_REMOTE_ADDRESS`ICMP パケットに埋め込まれているリモート IP アドレス。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_EMBEDDED_LOCAL_ADDRESS_TYPE`ICMP パケットに埋め込まれているローカル IP アドレスの種類。 指定できる条件値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙体によって定義されます。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_EMBEDDED_LOCAL_PORT`ICMP パケットに埋め込まれているローカル トランスポート プロトコルポート番号。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_EMBEDDED_REMOTE_PORT`ICMP パケットに埋め込まれているリモート トランスポート プロトコル ポート番号。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 ([LUID](https://learn.microsoft.com/ja-jp/windows/win32/api/winnt/ns-winnt-luid))。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_ICMP_TYPE`RFC 792 で指定されている ICMP 型フィールド。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_ICMP_CODE`RFC 792 で指定されている ICMP コード フィールド。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_INTERFACE_INDEX`ネットワーク スタックによって列挙されるローカル ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_SUB_INTERFACE_INDEX`ネットワークによって列挙されるローカル論理ネットワーク インターフェイスのサブインターフェイス インデックススタック。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_IP_ARRIVAL_INTERFACE`到着 IP アドレスに関連付けられているネットワーク インターフェイスの LUID。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_ARRIVAL_INTERFACE_INDEX`ネットワーク スタックによって列挙される到着ネットワーク インターフェイスのインデックス。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_ARRIVAL_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されている到着ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_ARRIVAL_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 使用可能なフラグの詳細については、「 [条件フラグのフィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_ARRIVAL_INTERFACE_PROFILE_ID`到着インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリ値は public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_INTERFACE_QUARANTINE_EPOCH`ネットワーク インターフェイスに対して最後のメディア状態の変更が発生してから経過した時間。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 注釈

の次の `fwpsu.h` マクロは、 **FWPS\_FIELDS\_INBOUND\_ICMP\_ERROR\_V4** 列挙値で定義されています。

```cpp
#if (NTDDI_VERSION >= NTDDI_WIN6SP1)

#define FWPS_FIELD_INBOUND_ICMP_ERROR_V4_LOCAL_INTERFACE_INDEX \
        FWPS_FIELD_INBOUND_ICMP_ERROR_V4_INTERFACE_INDEX

#define FWPS_FIELD_INBOUND_ICMP_ERROR_V4_ARRIVAL_SUB_INTERFACE_INDEX \
        FWPS_FIELD_INBOUND_ICMP_ERROR_V4_SUB_INTERFACE_INDEX

#define FWPS_FIELD_INBOUND_ICMP_ERROR_V4_LOCAL_INTERFACE_TYPE \
        FWPS_FIELD_INBOUND_ICMP_ERROR_V4_INTERFACE_TYPE

#define FWPS_FIELD_INBOUND_ICMP_ERROR_V4_LOCAL_TUNNEL_TYPE \
        FWPS_FIELD_INBOUND_ICMP_ERROR_V4_TUNNEL_TYPE

#endif // (NTDDI_VERSION >= NTDDI_WIN6SP1)
```

これらのマクロは、次の IPV4 データ フィールドにアクセスするために使用されます。

FWPS\_FIELD\_INBOUND\_ICMP\_ERROR\_V4\_LOCAL\_INTERFACE\_INDEX

ネットワーク スタックによって列挙されるローカル ネットワーク インターフェイスのインデックス。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でサポートされています。

FWPS\_FIELD\_INBOUND\_ICMP\_ERROR\_V4\_ARRIVAL\_SUB\_INTERFACE\_INDEX

ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でサポートされています。

FWPS\_FIELD\_INBOUND\_ICMP\_ERROR\_V4\_LOCAL\_INTERFACE\_TYPE

インターネット割り当て番号機関 (IANA) によって定義されるローカル ネットワーク インターフェイスの種類。 詳細については、「IANAifType-MIB 定義と Windows SDK」を参照してください。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でサポートされています。

FWPS\_FIELD\_INBOUND\_ICMP\_ERROR\_V4\_LOCAL\_TUNNEL\_TYPE

IP\_ADAPTER\_ADDRESSES構造体の IfType メンバーがIF\_TYPE\_TUNNEL場合にトンネルによって使用されるカプセル化メソッド。 トンネルの種類は IANA によって定義されます。 詳細については、「IANAifType-MIB 定義と Windows SDK」を参照してください。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でサポートされています。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_icmp_error_v6"} -->
## FWPS_FIELDS_INBOUND_ICMP_ERROR_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_icmp_error_v6
- Summary: FWPS_LAYER_INBOUND_ICMP_ERROR_V6およびFWPS_LAYER_INBOUND_ICMP_ERROR_V6_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_INBOUND_ICMP_ERROR_V6およびFWPS_LAYER_INBOUND_ICMP_ERROR_V6_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_INBOUND_ICMP_ERROR_V6_ {
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_EMBEDDED_PROTOCOL,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_EMBEDDED_REMOTE_ADDRESS,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_EMBEDDED_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_EMBEDDED_LOCAL_PORT,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_EMBEDDED_REMOTE_PORT,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_ICMP_TYPE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_ICMP_CODE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_INTERFACE_INDEX,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_SUB_INTERFACE_INDEX,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_INTERFACE_TYPE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_TUNNEL_TYPE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_IP_ARRIVAL_INTERFACE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_ARRIVAL_INTERFACE_INDEX,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_ARRIVAL_INTERFACE_TYPE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_ARRIVAL_TUNNEL_TYPE,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_FLAGS,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_ARRIVAL_INTERFACE_PROFILE_ID,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_INTERFACE_QUARANTINE_EPOCH,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_COMPARTMENT_ID,
  FWPS_FIELD_INBOUND_ICMP_ERROR_V6_MAX
} FWPS_FIELDS_INBOUND_ICMP_ERROR_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_EMBEDDED_PROTOCOL`RFC 1700 で指定されている ICMP パケットに埋め込まれている IP プロトコル番号。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_EMBEDDED_REMOTE_ADDRESS`ICMP パケットに埋め込まれているリモート IP アドレス。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_EMBEDDED_LOCAL_ADDRESS_TYPE`ICMP パケットに埋め込まれているローカル IP アドレスの種類。 指定できる条件値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙体によって定義されます。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_EMBEDDED_LOCAL_PORT`ICMP パケットに埋め込まれているローカル トランスポート プロトコルポート番号。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_EMBEDDED_REMOTE_PORT`ICMP パケットに埋め込まれているリモート トランスポート プロトコル ポート番号。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 ([LUID](https://learn.microsoft.com/ja-jp/windows/win32/api/winnt/ns-winnt-luid))。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_ICMP_TYPE`RFC 792 で指定されている ICMP 型フィールド。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_ICMP_CODE`RFC 792 で指定されている ICMP コード フィールド。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_INTERFACE_INDEX`ネットワーク スタックによって列挙されるローカル ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_SUB_INTERFACE_INDEX`ネットワークによって列挙されるローカル論理ネットワーク インターフェイスのサブインターフェイス インデックススタック。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_IP_ARRIVAL_INTERFACE`到着 IP アドレスに関連付けられているネットワーク インターフェイスの LUID。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_ARRIVAL_INTERFACE_INDEX`ネットワーク スタックによって列挙される到着ネットワーク インターフェイスのインデックス。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_ARRIVAL_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されている到着ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_ARRIVAL_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 使用可能なフラグの詳細については、「 [条件フラグのフィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_ARRIVAL_INTERFACE_PROFILE_ID`到着インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリ値は public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_INTERFACE_QUARANTINE_EPOCH`ネットワーク インターフェイスに対して最後のメディア状態の変更が発生してから経過した時間。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_INBOUND_ICMP_ERROR_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 注釈

の次の `fwpsu.h` マクロは、 **FWPS\_FIELDS\_INBOUND\_ICMP\_ERROR\_V6** 列挙値で定義されています。

```cpp
#if (NTDDI_VERSION >= NTDDI_WIN6SP1)

#define FWPS_FIELD_INBOUND_ICMP_ERROR_V6_LOCAL_INTERFACE_INDEX \
        FWPS_FIELD_INBOUND_ICMP_ERROR_V6_INTERFACE_INDEX

#define FWPS_FIELD_INBOUND_ICMP_ERROR_V6_ARRIVAL_SUB_INTERFACE_INDEX \
        FWPS_FIELD_INBOUND_ICMP_ERROR_V6_SUB_INTERFACE_INDEX

#define FWPS_FIELD_INBOUND_ICMP_ERROR_V6_LOCAL_INTERFACE_TYPE \
        FWPS_FIELD_INBOUND_ICMP_ERROR_V6_INTERFACE_TYPE

#define FWPS_FIELD_INBOUND_ICMP_ERROR_V6_LOCAL_TUNNEL_TYPE \
        FWPS_FIELD_INBOUND_ICMP_ERROR_V6_TUNNEL_TYPE

#endif // (NTDDI_VERSION >= NTDDI_WIN6SP1)
```

これらのマクロは、次の IPV6 データ フィールドにアクセスするために使用されます。

FWPS\_FIELD\_INBOUND\_ICMP\_ERROR\_V6\_LOCAL\_INTERFACE\_INDEX

ネットワーク スタックによって列挙されるローカル ネットワーク インターフェイスのインデックス。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でサポートされています。

FWPS\_FIELD\_INBOUND\_ICMP\_ERROR\_V6\_ARRIVAL\_SUB\_INTERFACE\_INDEX

ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でサポートされています。

FWPS\_FIELD\_INBOUND\_ICMP\_ERROR\_V6\_LOCAL\_INTERFACE\_TYPE

インターネット割り当て番号機関 (IANA) によって定義されるローカル ネットワーク インターフェイスの種類。 詳細については、「IANAifType-MIB 定義と Windows SDK」を参照してください。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でサポートされています。

FWPS\_FIELD\_INBOUND\_ICMP\_ERROR\_V6\_LOCAL\_TUNNEL\_TYPE

IP\_ADAPTER\_ADDRESSES構造体の IfType メンバーがIF\_TYPE\_TUNNEL場合にトンネルによって使用されるカプセル化メソッド。 トンネルの種類は IANA によって定義されます。 詳細については、「IANAifType-MIB 定義と Windows SDK」を参照してください。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でサポートされています。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_ippacket_v4"} -->
## FWPS_FIELDS_INBOUND_IPPACKET_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_ippacket_v4
- Summary: FWPS_LAYER_INBOUND_IPPACKET_V4およびFWPS_LAYER_INBOUND_IPPACKET_V4_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_INBOUND_IPPACKET_V4およびFWPS_LAYER_INBOUND_IPPACKET_V4_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_INBOUND_IPPACKET_V4_ {
  FWPS_FIELD_INBOUND_IPPACKET_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_INBOUND_IPPACKET_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_INBOUND_IPPACKET_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_INBOUND_IPPACKET_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_INBOUND_IPPACKET_V4_INTERFACE_INDEX,
  FWPS_FIELD_INBOUND_IPPACKET_V4_SUB_INTERFACE_INDEX,
  FWPS_FIELD_INBOUND_IPPACKET_V4_FLAGS,
  FWPS_FIELD_INBOUND_IPPACKET_V4_INTERFACE_TYPE,
  FWPS_FIELD_INBOUND_IPPACKET_V4_TUNNEL_TYPE,
  FWPS_FIELD_INBOUND_IPPACKET_V4_COMPARTMENT_ID,
  FWPS_FIELD_INBOUND_IPPACKET_V4_MAX
} FWPS_FIELDS_INBOUND_IPPACKET_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_INBOUND_IPPACKET_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V4_IP_LOCAL_ADDRESS_TYPE`ICMP パケットに埋め込まれているローカル IP アドレスの種類。 指定できる条件値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙体によって定義されます。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V4_IP_LOCAL_INTERFACE`に関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)ローカル IP アドレス。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V4_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V4_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 使用可能なフラグの詳細については、「 [条件フラグのフィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V4_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V4_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_ippacket_v6"} -->
## FWPS_FIELDS_INBOUND_IPPACKET_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_ippacket_v6
- Summary: FWPS_LAYER_INBOUND_IPPACKET_V6レイヤーとFWPS_LAYER_INBOUND_IPPACKET_V6_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_INBOUND_IPPACKET_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)レイヤーと**FWPS\_LAYER\_INBOUND\_IPPACKET\_V6\_DISCARD**ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_INBOUND_IPPACKET_V6_ {
  FWPS_FIELD_INBOUND_IPPACKET_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_INBOUND_IPPACKET_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_INBOUND_IPPACKET_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_INBOUND_IPPACKET_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_INBOUND_IPPACKET_V6_INTERFACE_INDEX,
  FWPS_FIELD_INBOUND_IPPACKET_V6_SUB_INTERFACE_INDEX,
  FWPS_FIELD_INBOUND_IPPACKET_V6_FLAGS,
  FWPS_FIELD_INBOUND_IPPACKET_V6_INTERFACE_TYPE,
  FWPS_FIELD_INBOUND_IPPACKET_V6_TUNNEL_TYPE,
  FWPS_FIELD_INBOUND_IPPACKET_V6_COMPARTMENT_ID,
  FWPS_FIELD_INBOUND_IPPACKET_V6_MAX
} FWPS_FIELDS_INBOUND_IPPACKET_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_INBOUND_IPPACKET_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V6_IP_LOCAL_ADDRESS_TYPE`ICMP パケットに埋め込まれているローカル IP アドレスの種類。 指定できる条件値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V6_IP_LOCAL_INTERFACE`に関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)ローカル IP アドレス。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V6_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V6_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 使用可能なフラグの詳細については、「 [条件フラグのフィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V6_INTERFACE_TYPE`インターネット割り当て番号機関で定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V6_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_INBOUND_IPPACKET_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_mac_frame_ethernet"} -->
## FWPS_FIELDS_INBOUND_MAC_FRAME_ETHERNET - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_mac_frame_ethernet
- Summary: FWPS_LAYER_INBOUND_MAC_FRAME_ETHERNETランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_INBOUND_MAC_FRAME_ETHERNET](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルターレイヤーのデータ フィールド識別子を指定します。

注意

Windows 7 および Windows Server 2008 R2 では、この列挙体の名前は **FWPS\_FIELDS\_INBOUND\_MAC\_FRAME\_802\_3**。

### 構文

```cpp
typedef enum FWPS_FIELDS_INBOUND_MAC_FRAME_ETHERNET_ {
  FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_INTERFACE_MAC_ADDRESS,
  FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_MAC_LOCAL_ADDRESS,
  FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_MAC_REMOTE_ADDRESS,
  FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_MAC_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_MAC_REMOTE_ADDRESS_TYPE,
  FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_ETHER_TYPE,
  FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_VLAN_ID,
  FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_INTERFACE,
  FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_INTERFACE_INDEX,
  FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_NDIS_PORT,
  FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_L2_FLAGS,
  FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_COMPARTMENT_ID,
  FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_MAX
} FWPS_FIELDS_INBOUND_MAC_FRAME_ETHERNET;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_INTERFACE_MAC_ADDRESS`受信 MAC フレーム IEEE 802.3 インターフェイスの MAC アドレス フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_MAC_LOCAL_ADDRESS`受信 MAC フレーム IEEE 802.3 ローカル MAC アドレス フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_MAC_REMOTE_ADDRESS`受信 MAC フレーム IEEE 802.3 リモート MAC アドレス フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_MAC_LOCAL_ADDRESS_TYPE`受信 MAC フレーム IEEE 802.3 ローカル MAC アドレスの種類フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_MAC_REMOTE_ADDRESS_TYPE`受信 MAC フレーム IEEE 802.3 リモート MAC アドレスの種類フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_ETHER_TYPE`受信 MAC フレーム IEEE 802.3 EtherType フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_VLAN_ID`受信 MAC フレーム IEEE 802.3 VLAN 識別子フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_INTERFACE`受信 MAC フレーム IEEE 802.3 インターフェイス フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_INTERFACE_INDEX`受信 MAC フレーム インターフェイス IEEE 802.3 インターフェイス インデックス フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_NDIS_PORT`受信 MAC フレーム IEEE 802.3 NDIS ポート フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_L2_FLAGS`受信 MAC フレーム IEEE 802.3 フラグ フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_ETHERNET_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_mac_frame_native"} -->
## FWPS_FIELDS_INBOUND_MAC_FRAME_NATIVE - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_mac_frame_native
- Summary: FWPS_LAYER_INBOUND_MAC_FRAME_ETHERNETランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_INBOUND_MAC_FRAME_NATIVE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_INBOUND_MAC_FRAME_NATIVE_ {
  FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_NDIS_MEDIA_TYPE,
  FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_NDIS_PHYSICAL_MEDIA_TYPE,
  FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_INTERFACE,
  FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_INTERFACE_TYPE,
  FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_INTERFACE_INDEX,
  FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_NDIS_PORT,
  FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_L2_FLAGS,
  FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_COMPARTMENT_ID,
  FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_MAX
} FWPS_FIELDS_INBOUND_MAC_FRAME_NATIVE;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_NDIS_MEDIA_TYPE`受信 MAC フレームネイティブ NDIS メディアの種類フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_NDIS_PHYSICAL_MEDIA_TYPE`受信 MAC フレームネイティブ NDIS 物理メディアの種類フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_INTERFACE`受信 MAC フレームのネイティブ インターフェイス フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_INTERFACE_TYPE`受信 MAC フレームのネイティブ インターフェイス型フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_INTERFACE_INDEX`受信 MAC フレームのネイティブ インターフェイス インデックス フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_NDIS_PORT`受信 MAC フレームネイティブ NDIS ポート フィールド。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_L2_FLAGS`レイヤー 2 (L2) フラグのビットごとの OR。 フィルター条件フラグの一覧については、「条件フラグの [フィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_mac_frame_native_fast"} -->
## FWPS_FIELDS_INBOUND_MAC_FRAME_NATIVE_FAST - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_mac_frame_native_fast
- Summary: TBD

TBD

### 構文

```cpp
typedef enum FWPS_FIELDS_INBOUND_MAC_FRAME_NATIVE_FAST_ {
  FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_FAST_MAX
} FWPS_FIELDS_INBOUND_MAC_FRAME_NATIVE_FAST;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_INBOUND_MAC_FRAME_NATIVE_FAST_MAX`TBD |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_reserved2"} -->
## FWPS_FIELDS_INBOUND_RESERVED2 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_reserved2
- Summary: 内部使用のために値が予約されている列挙型。

内部使用のために値が予約されている列挙型。

### 構文

```cpp
typedef enum FWPS_FIELDS_INBOUND_RESERVED2_ {
  FWPS_FIELD_INBOUND_RESERVED2_RESERVED0,
  FWPS_FIELD_INBOUND_RESERVED2_RESERVED1,
  FWPS_FIELD_INBOUND_RESERVED2_RESERVED2,
  FWPS_FIELD_INBOUND_RESERVED2_RESERVED3,
  FWPS_FIELD_INBOUND_RESERVED2_RESERVED4,
  FWPS_FIELD_INBOUND_RESERVED2_RESERVED5,
  FWPS_FIELD_INBOUND_RESERVED2_RESERVED6,
  FWPS_FIELD_INBOUND_RESERVED2_RESERVED7,
  FWPS_FIELD_INBOUND_RESERVED2_RESERVED8,
  FWPS_FIELD_INBOUND_RESERVED2_RESERVED9,
  FWPS_FIELD_INBOUND_RESERVED2_RESERVED10,
  FWPS_FIELD_INBOUND_RESERVED2_RESERVED11,
  FWPS_FIELD_INBOUND_RESERVED2_RESERVED12,
  FWPS_FIELD_INBOUND_RESERVED2_RESERVED13,
  FWPS_FIELD_INBOUND_RESERVED2_RESERVED14,
  FWPS_FIELD_INBOUND_RESERVED2_RESERVED15,
  FWPS_FIELD_INBOUND_RESERVED2_MAX
} FWPS_FIELDS_INBOUND_RESERVED2;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_INBOUND_RESERVED2_RESERVED0`TBD |
| `FWPS_FIELD_INBOUND_RESERVED2_RESERVED1`TBD |
| `FWPS_FIELD_INBOUND_RESERVED2_RESERVED2`TBD |
| `FWPS_FIELD_INBOUND_RESERVED2_RESERVED3`TBD |
| `FWPS_FIELD_INBOUND_RESERVED2_RESERVED4`TBD |
| `FWPS_FIELD_INBOUND_RESERVED2_RESERVED5`TBD |
| `FWPS_FIELD_INBOUND_RESERVED2_RESERVED6`TBD |
| `FWPS_FIELD_INBOUND_RESERVED2_RESERVED7`TBD |
| `FWPS_FIELD_INBOUND_RESERVED2_RESERVED8`TBD |
| `FWPS_FIELD_INBOUND_RESERVED2_RESERVED9`TBD |
| `FWPS_FIELD_INBOUND_RESERVED2_RESERVED10`TBD |
| `FWPS_FIELD_INBOUND_RESERVED2_RESERVED11`TBD |
| `FWPS_FIELD_INBOUND_RESERVED2_RESERVED12`TBD |
| `FWPS_FIELD_INBOUND_RESERVED2_RESERVED13`TBD |
| `FWPS_FIELD_INBOUND_RESERVED2_RESERVED14`TBD |
| `FWPS_FIELD_INBOUND_RESERVED2_RESERVED15`TBD |
| `FWPS_FIELD_INBOUND_RESERVED2_MAX`TBD |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_transport_fast"} -->
## FWPS_FIELDS_INBOUND_TRANSPORT_FAST - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_transport_fast
- Summary: TBD

TBD

### 構文

```cpp
typedef enum FWPS_FIELDS_INBOUND_TRANSPORT_FAST {
  FWPS_FIELD_INBOUND_TRANSPORT_FAST_MAX
} ;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_INBOUND_TRANSPORT_FAST_MAX`TBD |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_transport_v4"} -->
## FWPS_FIELDS_INBOUND_TRANSPORT_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_transport_v4
- Summary: FWPS_LAYER_INBOUND_TRANSPORT_V4およびFWPS_LAYER_INBOUND_TRANSPORT_V4_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

FWPS\_LAYER\_INBOUND\_TRANSPORT\_V4**レイヤーと**[FWPS_LAYER_INBOUND_TRANSPORT_V4_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_INBOUND_TRANSPORT_V4_ {
  FWPS_FIELD_INBOUND_TRANSPORT_V4_IP_PROTOCOL,
  FWPS_FIELD_INBOUND_TRANSPORT_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_INBOUND_TRANSPORT_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_INBOUND_TRANSPORT_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_INBOUND_TRANSPORT_V4_IP_LOCAL_PORT,
  FWPS_FIELD_INBOUND_TRANSPORT_V4_IP_REMOTE_PORT,
  FWPS_FIELD_INBOUND_TRANSPORT_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_INBOUND_TRANSPORT_V4_INTERFACE_INDEX,
  FWPS_FIELD_INBOUND_TRANSPORT_V4_SUB_INTERFACE_INDEX,
  FWPS_FIELD_INBOUND_TRANSPORT_V4_FLAGS,
  FWPS_FIELD_INBOUND_TRANSPORT_V4_INTERFACE_TYPE,
  FWPS_FIELD_INBOUND_TRANSPORT_V4_TUNNEL_TYPE,
  FWPS_FIELD_INBOUND_TRANSPORT_V4_PROFILE_ID,
  FWPS_FIELD_INBOUND_TRANSPORT_V4_IPSEC_SECURITY_REALM_ID,
  FWPS_FIELD_INBOUND_TRANSPORT_V4_COMPARTMENT_ID,
  FWPS_FIELD_INBOUND_TRANSPORT_V4_MAX
} FWPS_FIELDS_INBOUND_TRANSPORT_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_INBOUND_TRANSPORT_V4_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V4_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V4_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V4_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V4_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V4_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V4_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V4_INTERFACE_TYPE`インターネット割り当て番号機関で定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V4_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V4_PROFILE_ID`ネットワーク インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリ値は、public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V4_IPSEC_SECURITY_REALM_ID`IPsec セキュリティ領域識別子。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_transport_v6"} -->
## FWPS_FIELDS_INBOUND_TRANSPORT_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_transport_v6
- Summary: FWPS_LAYER_INBOUND_TRANSPORT_V6およびFWPS_LAYER_INBOUND_TRANSPORT_V6_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_INBOUND_TRANSPORT_V6およびFWPS_LAYER_INBOUND_TRANSPORT_V6_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_INBOUND_TRANSPORT_V6_ {
  FWPS_FIELD_INBOUND_TRANSPORT_V6_IP_PROTOCOL,
  FWPS_FIELD_INBOUND_TRANSPORT_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_INBOUND_TRANSPORT_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_INBOUND_TRANSPORT_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_INBOUND_TRANSPORT_V6_IP_LOCAL_PORT,
  FWPS_FIELD_INBOUND_TRANSPORT_V6_IP_REMOTE_PORT,
  FWPS_FIELD_INBOUND_TRANSPORT_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_INBOUND_TRANSPORT_V6_INTERFACE_INDEX,
  FWPS_FIELD_INBOUND_TRANSPORT_V6_SUB_INTERFACE_INDEX,
  FWPS_FIELD_INBOUND_TRANSPORT_V6_FLAGS,
  FWPS_FIELD_INBOUND_TRANSPORT_V6_INTERFACE_TYPE,
  FWPS_FIELD_INBOUND_TRANSPORT_V6_TUNNEL_TYPE,
  FWPS_FIELD_INBOUND_TRANSPORT_V6_PROFILE_ID,
  FWPS_FIELD_INBOUND_TRANSPORT_V6_IPSEC_SECURITY_REALM_ID,
  FWPS_FIELD_INBOUND_TRANSPORT_V6_COMPARTMENT_ID,
  FWPS_FIELD_INBOUND_TRANSPORT_V6_MAX
} FWPS_FIELDS_INBOUND_TRANSPORT_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_INBOUND_TRANSPORT_V6_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V6_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙体によって定義されます。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V6_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V6_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V6_IP_LOCAL_INTERFACE`ローカル IP アドレスに関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V6_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V6_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags: [条件フラグのフィルター処理に関するページを](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V6_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されているローカル ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V6_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V6_PROFILE_ID`ネットワーク インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリ値は public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_INBOUND_TRANSPORT_V6_IPSEC_SECURITY_REALM_ID`IPsec セキュリティ領域識別子。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ingress_vswitch_ethernet"} -->
## FWPS_FIELDS_INGRESS_VSWITCH_ETHERNET - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ingress_vswitch_ethernet
- Summary: FWPS_LAYER_INGRESS_VSWITCH_ETHERNETランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

**FWPS\_FIELDS\_INGRESS\_VSWITCH\_ETHERNET** (以前**のWPS\_FIELDS\_INGRESS\_VSWITCH\_802\_3**) 列挙型は、[FWPS_LAYER_INGRESS_VSWITCH_ETHERNET](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_INGRESS_VSWITCH_ETHERNET_ {
  FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_MAC_SOURCE_ADDRESS,
  FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_MAC_SOURCE_ADDRESS_TYPE,
  FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_MAC_DESTINATION_ADDRESS,
  FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_MAC_DESTINATION_ADDRESS_TYPE,
  FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_ETHER_TYPE,
  FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_VLAN_ID,
  FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_VSWITCH_TENANT_NETWORK_ID,
  FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_VSWITCH_ID,
  FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_VSWITCH_NETWORK_TYPE,
  FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_VSWITCH_SOURCE_INTERFACE_ID,
  FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_VSWITCH_SOURCE_INTERFACE_TYPE,
  FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_VSWITCH_SOURCE_VM_ID,
  FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_L2_FLAGS,
  FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_COMPARTMENT_ID,
  FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_MAX
} FWPS_FIELDS_INGRESS_VSWITCH_ETHERNET;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_MAC_SOURCE_ADDRESS`仮想スイッチイングレス MAC ソース アドレス フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_MAC_SOURCE_ADDRESS_TYPE`仮想スイッチイングレス MAC ソース アドレスの種類フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_MAC_DESTINATION_ADDRESS`仮想スイッチイングレス MAC 宛先アドレス フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_MAC_DESTINATION_ADDRESS_TYPE`仮想スイッチイングレス MAC 宛先アドレスの種類フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_ETHER_TYPE`仮想スイッチのイングレス イーサネット EtherType フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_VLAN_ID`仮想スイッチイングレス仮想 LAN (VLAN) 識別子フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_VSWITCH_TENANT_NETWORK_ID`仮想スイッチイングレス テナント ネットワーク識別子フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_VSWITCH_ID`仮想スイッチのイングレス識別子フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_VSWITCH_NETWORK_TYPE`仮想スイッチのイングレス ネットワークの種類フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_VSWITCH_SOURCE_INTERFACE_ID`仮想スイッチのイングレス ソース インターフェイス識別子フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_VSWITCH_SOURCE_INTERFACE_TYPE`仮想スイッチのイングレス ソース インターフェイスの種類フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_VSWITCH_SOURCE_VM_ID`仮想スイッチイングレス ソース仮想マシン (VM) 識別子フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_L2_FLAGS`レイヤー 2 (L2) フラグのビットごとの OR。 フィルター条件フラグの一覧については、「条件フラグ [のフィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。 |
| `FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_INGRESS_VSWITCH_ETHERNET_MAX`この列挙体の最大値。 この値は、将来のバージョンの NDIS ヘッダー ファイルとバイナリで変更される可能性があります。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ingress_vswitch_transport_v4"} -->
## FWPS_FIELDS_INGRESS_VSWITCH_TRANSPORT_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ingress_vswitch_transport_v4
- Summary: FWPS_LAYER_INGRESS_VSWITCH_TRANSPORT_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_INGRESS_VSWITCH_TRANSPORT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_INGRESS_VSWITCH_TRANSPORT_V4_ {
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_IP_SOURCE_ADDRESS,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_IP_DESTINATION_ADDRESS,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_IP_PROTOCOL,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_IP_SOURCE_PORT,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_IP_DESTINATION_PORT,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_VLAN_ID,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_TENANT_NETWORK_ID,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_ID,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_NETWORK_TYPE,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_SOURCE_INTERFACE_ID,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_SOURCE_INTERFACE_TYPE,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_SOURCE_VM_ID,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_L2_FLAGS,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_COMPARTMENT_ID,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_MAX
} FWPS_FIELDS_INGRESS_VSWITCH_TRANSPORT_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_IP_SOURCE_ADDRESS`仮想スイッチのイングレス IP ソース アドレス フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_IP_DESTINATION_ADDRESS`仮想スイッチのイングレス IP 宛先アドレス フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_IP_PROTOCOL`仮想スイッチのイングレス IP プロトコル フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_IP_SOURCE_PORT`仮想スイッチのイングレス IP ソース ポート フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_IP_DESTINATION_PORT`仮想スイッチのイングレス IP 宛先ポート フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_VLAN_ID`仮想スイッチイングレス仮想 LAN (VLAN) 識別子フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_TENANT_NETWORK_ID`仮想スイッチイングレス仮想スイッチ テナント ネットワーク識別子フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_ID`仮想スイッチイングレス仮想スイッチ識別子フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_NETWORK_TYPE`仮想スイッチイングレス仮想スイッチのネットワークの種類フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_SOURCE_INTERFACE_ID`仮想スイッチイングレス仮想スイッチソース インターフェイス識別子フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_SOURCE_INTERFACE_TYPE`仮想スイッチイングレス仮想スイッチソース インターフェイスの種類フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_VSWITCH_SOURCE_VM_ID`仮想スイッチイングレス仮想スイッチ ソース仮想マシン (VM) 識別子フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_L2_FLAGS`レイヤー 2 (L2) フラグのビットごとの OR。 フィルター条件フラグの一覧については、「条件フラグ [のフィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V4_MAX`この列挙体の最大値。 この値は、将来のバージョンの NDIS ヘッダー ファイルとバイナリで変更される可能性があります。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ingress_vswitch_transport_v6"} -->
## FWPS_FIELDS_INGRESS_VSWITCH_TRANSPORT_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ingress_vswitch_transport_v6
- Summary: FWPS_LAYER_INGRESS_VSWITCH_TRANSPORT_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_INGRESS_VSWITCH_TRANSPORT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_INGRESS_VSWITCH_TRANSPORT_V6_ {
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_IP_SOURCE_ADDRESS,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_IP_DESTINATION_ADDRESS,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_IP_PROTOCOL,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_IP_SOURCE_PORT,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_IP_DESTINATION_PORT,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_VLAN_ID,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_TENANT_NETWORK_ID,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_ID,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_NETWORK_TYPE,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_SOURCE_INTERFACE_ID,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_SOURCE_INTERFACE_TYPE,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_SOURCE_VM_ID,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_L2_FLAGS,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_COMPARTMENT_ID,
  FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_MAX
} FWPS_FIELDS_INGRESS_VSWITCH_TRANSPORT_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_IP_SOURCE_ADDRESS`仮想スイッチのイングレス IP ソース アドレス フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_IP_DESTINATION_ADDRESS`仮想スイッチのイングレス IP 宛先アドレス フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_IP_PROTOCOL`仮想スイッチのイングレス IP プロトコル フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_IP_SOURCE_PORT`仮想スイッチのイングレス IP ソース ポート フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_IP_DESTINATION_PORT`仮想スイッチのイングレス IP 宛先ポート フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_VLAN_ID`仮想スイッチイングレス仮想 LAN (VLAN) 識別子フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_TENANT_NETWORK_ID`仮想スイッチイングレス仮想スイッチ テナント ネットワーク識別子フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_ID`仮想スイッチイングレス仮想スイッチ識別子フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_NETWORK_TYPE`仮想スイッチのイングレス仮想スイッチのネットワークの種類フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_SOURCE_INTERFACE_ID`仮想スイッチイングレス仮想スイッチのソース インターフェイス識別子フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_SOURCE_INTERFACE_TYPE`仮想スイッチイングレス仮想スイッチのソース インターフェイスの種類フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_VSWITCH_SOURCE_VM_ID`仮想スイッチイングレス仮想スイッチソース仮想マシン (VM) 識別子フィールド。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_L2_FLAGS`レイヤー 2 (L2) フラグのビットごとの OR。 フィルター条件フラグの一覧については、「条件フラグの [フィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_INGRESS_VSWITCH_TRANSPORT_V6_MAX`この列挙体の最大値。 この値は、NDIS ヘッダー ファイルとバイナリの将来のバージョンで変更される可能性があります。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipforward_v4"} -->
## FWPS_FIELDS_IPFORWARD_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipforward_v4
- Summary: FWPS_LAYER_IPFORWARD_V4およびFWPS_LAYER_IPFORWARD_V4_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_IPFORWARD_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)レイヤーと**FWPS\_LAYER\_IPFORWARD\_V4\_DISCARD**ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_IPFORWARD_V4_ {
  FWPS_FIELD_IPFORWARD_V4_IP_SOURCE_ADDRESS,
  FWPS_FIELD_IPFORWARD_V4_IP_DESTINATION_ADDRESS,
  FWPS_FIELD_IPFORWARD_V4_IP_DESTINATION_ADDRESS_TYPE,
  FWPS_FIELD_IPFORWARD_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_IPFORWARD_V4_IP_FORWARD_INTERFACE,
  FWPS_FIELD_IPFORWARD_V4_SOURCE_INTERFACE_INDEX,
  FWPS_FIELD_IPFORWARD_V4_SOURCE_SUB_INTERFACE_INDEX,
  FWPS_FIELD_IPFORWARD_V4_DESTINATION_INTERFACE_INDEX,
  FWPS_FIELD_IPFORWARD_V4_DESTINATION_SUB_INTERFACE_INDEX,
  FWPS_FIELD_IPFORWARD_V4_FLAGS,
  FWPS_FIELD_IPFORWARD_V4_IP_PHYSICAL_ARRIVAL_INTERFACE,
  FWPS_FIELD_IPFORWARD_V4_ARRIVAL_INTERFACE_PROFILE_ID,
  FWPS_FIELD_IPFORWARD_V4_IP_PHYSICAL_NEXTHOP_INTERFACE,
  FWPS_FIELD_IPFORWARD_V4_NEXTHOP_INTERFACE_PROFILE_ID,
  FWPS_FIELD_IPFORWARD_V4_COMPARTMENT_ID,
  FWPS_FIELD_IPFORWARD_V4_MAX
} FWPS_FIELDS_IPFORWARD_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_IPFORWARD_V4_IP_SOURCE_ADDRESS`送信元 IP アドレス |
| `FWPS_FIELD_IPFORWARD_V4_IP_DESTINATION_ADDRESS`宛先 IP アドレス |
| `FWPS_FIELD_IPFORWARD_V4_IP_DESTINATION_ADDRESS_TYPE`宛先 IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_IPFORWARD_V4_IP_LOCAL_INTERFACE`に関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)ローカル IP アドレス。 |
| `FWPS_FIELD_IPFORWARD_V4_IP_FORWARD_INTERFACE`転送されるパケットが送信されるネットワーク インターフェイスの LUID。 |
| `FWPS_FIELD_IPFORWARD_V4_SOURCE_INTERFACE_INDEX`ネットワーク スタックによって列挙されるソース ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_IPFORWARD_V4_SOURCE_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙されるソース論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_IPFORWARD_V4_DESTINATION_INTERFACE_INDEX`ネットワーク スタックによって列挙される宛先ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_IPFORWARD_V4_DESTINATION_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙される宛先論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_IPFORWARD_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 使用可能なフラグの詳細については、「 [条件フラグのフィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。 |
| `FWPS_FIELD_IPFORWARD_V4_IP_PHYSICAL_ARRIVAL_INTERFACE`パケットが最初に到着した物理ネットワーク インターフェイスの LUID。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_IPFORWARD_V4_ARRIVAL_INTERFACE_PROFILE_ID`到着インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリ値は、public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_IPFORWARD_V4_IP_PHYSICAL_NEXTHOP_INTERFACE`送信パケットの転送を続行するために使用される物理ネットワーク インターフェイスの LUID。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_IPFORWARD_V4_NEXTHOP_INTERFACE_PROFILE_ID`次ホップ インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリ値は、public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_IPFORWARD_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_IPFORWARD_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipforward_v6"} -->
## FWPS_FIELDS_IPFORWARD_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipforward_v6
- Summary: FWPS_LAYER_IPFORWARD_V6およびFWPS_LAYER_IPFORWARD_V6_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_IPFORWARD_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)**およびFWPS\_LAYER\_IPFORWARD\_V6\_DISCARD**ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_IPFORWARD_V6_ {
  FWPS_FIELD_IPFORWARD_V6_IP_SOURCE_ADDRESS,
  FWPS_FIELD_IPFORWARD_V6_IP_DESTINATION_ADDRESS,
  FWPS_FIELD_IPFORWARD_V6_IP_DESTINATION_ADDRESS_TYPE,
  FWPS_FIELD_IPFORWARD_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_IPFORWARD_V6_IP_FORWARD_INTERFACE,
  FWPS_FIELD_IPFORWARD_V6_SOURCE_INTERFACE_INDEX,
  FWPS_FIELD_IPFORWARD_V6_SOURCE_SUB_INTERFACE_INDEX,
  FWPS_FIELD_IPFORWARD_V6_DESTINATION_INTERFACE_INDEX,
  FWPS_FIELD_IPFORWARD_V6_DESTINATION_SUB_INTERFACE_INDEX,
  FWPS_FIELD_IPFORWARD_V6_FLAGS,
  FWPS_FIELD_IPFORWARD_V6_IP_PHYSICAL_ARRIVAL_INTERFACE,
  FWPS_FIELD_IPFORWARD_V6_ARRIVAL_INTERFACE_PROFILE_ID,
  FWPS_FIELD_IPFORWARD_V6_IP_PHYSICAL_NEXTHOP_INTERFACE,
  FWPS_FIELD_IPFORWARD_V6_NEXTHOP_INTERFACE_PROFILE_ID,
  FWPS_FIELD_IPFORWARD_V6_COMPARTMENT_ID,
  FWPS_FIELD_IPFORWARD_V6_MAX
} FWPS_FIELDS_IPFORWARD_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_IPFORWARD_V6_IP_SOURCE_ADDRESS`送信元 IP アドレス |
| `FWPS_FIELD_IPFORWARD_V6_IP_DESTINATION_ADDRESS`宛先 IP アドレス |
| `FWPS_FIELD_IPFORWARD_V6_IP_DESTINATION_ADDRESS_TYPE`宛先 IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙体によって定義されます。 |
| `FWPS_FIELD_IPFORWARD_V6_IP_LOCAL_INTERFACE`に関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)ローカル IP アドレス。 |
| `FWPS_FIELD_IPFORWARD_V6_IP_FORWARD_INTERFACE`転送されるパケットが送信されるネットワーク インターフェイスの LUID。 |
| `FWPS_FIELD_IPFORWARD_V6_SOURCE_INTERFACE_INDEX`ネットワーク スタックによって列挙されるソース ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_IPFORWARD_V6_SOURCE_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙されるソース論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_IPFORWARD_V6_DESTINATION_INTERFACE_INDEX`ネットワーク スタックによって列挙される宛先ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_IPFORWARD_V6_DESTINATION_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙される宛先論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_IPFORWARD_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 使用可能なフラグの詳細については、「 [条件フラグのフィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。 |
| `FWPS_FIELD_IPFORWARD_V6_IP_PHYSICAL_ARRIVAL_INTERFACE`パケットが最初に到着した物理ネットワーク インターフェイスの LUID。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_IPFORWARD_V6_ARRIVAL_INTERFACE_PROFILE_ID`到着インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリ値は public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_IPFORWARD_V6_IP_PHYSICAL_NEXTHOP_INTERFACE`送信パケットの転送を続行するために使用される物理ネットワーク インターフェイスの LUID。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_IPFORWARD_V6_NEXTHOP_INTERFACE_PROFILE_ID`ネクストホップ インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリ値は public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_IPFORWARD_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_IPFORWARD_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipsec_km_demux_v4"} -->
## FWPS_FIELDS_IPSEC_KM_DEMUX_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipsec_km_demux_v4
- Summary: FWPS_LAYER_IPSEC_KM_DEMUX_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_IPSEC_KM_DEMUX_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_IPSEC_KM_DEMUX_V4_ {
  FWPS_FIELD_IPSEC_KM_DEMUX_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_IPSEC_KM_DEMUX_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_IPSEC_KM_DEMUX_V4_QM_MODE,
  FWPS_FIELD_IPSEC_KM_DEMUX_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_IPSEC_KM_DEMUX_V4_CURRENT_PROFILE_ID,
  FWPS_FIELD_KM_DEMUX_V4_IPSEC_SECURITY_REALM_ID,
  FWPS_FIELD_IPSEC_KM_DEMUX_V4_MAX
} FWPS_FIELDS_IPSEC_KM_DEMUX_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_IPSEC_KM_DEMUX_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_IPSEC_KM_DEMUX_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_IPSEC_KM_DEMUX_V4_QM_MODE`クイック モード (QM) モード。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_IPSEC_KM_DEMUX_V4_IP_LOCAL_INTERFACE`IP ローカル インターフェイス。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_IPSEC_KM_DEMUX_V4_CURRENT_PROFILE_ID`ネットワーク インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリの値は、public (1)、private (2)、またはドメイン (3) です。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_KM_DEMUX_V4_IPSEC_SECURITY_REALM_ID`IPsec セキュリティ領域識別子。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_IPSEC_KM_DEMUX_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipsec_km_demux_v6"} -->
## FWPS_FIELDS_IPSEC_KM_DEMUX_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipsec_km_demux_v6
- Summary: FWPS_LAYER_IPSEC_KM_DEMUX_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_IPSEC_KM_DEMUX_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_IPSEC_KM_DEMUX_V6_ {
  FWPS_FIELD_IPSEC_KM_DEMUX_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_IPSEC_KM_DEMUX_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_IPSEC_KM_DEMUX_V6_QM_MODE,
  FWPS_FIELD_IPSEC_KM_DEMUX_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_IPSEC_KM_DEMUX_V6_CURRENT_PROFILE_ID,
  FWPS_FIELD_KM_DEMUX_V6_IPSEC_SECURITY_REALM_ID,
  FWPS_FIELD_IPSEC_KM_DEMUX_V6_MAX
} FWPS_FIELDS_IPSEC_KM_DEMUX_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_IPSEC_KM_DEMUX_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_IPSEC_KM_DEMUX_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_IPSEC_KM_DEMUX_V6_QM_MODE`クイック モード (QM) モード。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_IPSEC_KM_DEMUX_V6_IP_LOCAL_INTERFACE`IP ローカル インターフェイス。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_IPSEC_KM_DEMUX_V6_CURRENT_PROFILE_ID`ネットワーク インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリの値は、public (1)、private (2)、またはドメイン (3) です。Windows 8 以降でサポートされています。 |
| `FWPS_FIELD_KM_DEMUX_V6_IPSEC_SECURITY_REALM_ID`IPsec セキュリティ領域識別子。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_IPSEC_KM_DEMUX_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipsec_v4"} -->
## FWPS_FIELDS_IPSEC_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipsec_v4
- Summary: FWPS_LAYER_IPSEC_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_IPSEC_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_IPSEC_V4_ {
  FWPS_FIELD_IPSEC_V4_IP_PROTOCOL,
  FWPS_FIELD_IPSEC_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_IPSEC_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_IPSEC_V4_IP_LOCAL_PORT,
  FWPS_FIELD_IPSEC_V4_IP_REMOTE_PORT,
  FWPS_FIELD_IPSEC_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_IPSEC_V4_PROFILE_ID,
  FWPS_FIELD_IPSEC_V4_IPSEC_SECURITY_REALM_ID,
  FWPS_FIELD_IPSEC_V4_MAX
} FWPS_FIELDS_IPSEC_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_IPSEC_V4_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_IPSEC_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_IPSEC_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_IPSEC_V4_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_IPSEC_V4_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_IPSEC_V4_IP_LOCAL_INTERFACE`に関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)ローカル IP アドレス。 |
| `FWPS_FIELD_IPSEC_V4_PROFILE_ID`ネットワーク インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリ値は、public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_IPSEC_V4_IPSEC_SECURITY_REALM_ID`IPsec セキュリティ領域識別子。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_IPSEC_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipsec_v6"} -->
## FWPS_FIELDS_IPSEC_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ipsec_v6
- Summary: FWPS_LAYER_IPSEC_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_IPSEC_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_IPSEC_V6_ {
  FWPS_FIELD_IPSEC_V6_IP_PROTOCOL,
  FWPS_FIELD_IPSEC_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_IPSEC_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_IPSEC_V6_IP_LOCAL_PORT,
  FWPS_FIELD_IPSEC_V6_IP_REMOTE_PORT,
  FWPS_FIELD_IPSEC_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_IPSEC_V6_PROFILE_ID,
  FWPS_FIELD_IPSEC_V6_IPSEC_SECURITY_REALM_ID,
  FWPS_FIELD_IPSEC_V6_MAX
} FWPS_FIELDS_IPSEC_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_IPSEC_V6_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_IPSEC_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_IPSEC_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_IPSEC_V6_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_IPSEC_V6_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_IPSEC_V6_IP_LOCAL_INTERFACE`に関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)ローカル IP アドレス。 |
| `FWPS_FIELD_IPSEC_V6_PROFILE_ID`ネットワーク インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリ値は public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_IPSEC_V6_IPSEC_SECURITY_REALM_ID`IPsec セキュリティ領域識別子。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_IPSEC_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_km_authorization"} -->
## FWPS_FIELDS_KM_AUTHORIZATION - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_km_authorization
- Summary: FWPS_LAYER_KM_AUTHORIZATIONランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_KM_AUTHORIZATION](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_KM_AUTHORIZATION_ {
  FWPS_FIELD_KM_AUTHORIZATION_REMOTE_ID,
  FWPS_FIELD_KM_AUTHORIZATION_AUTHENTICATION_TYPE,
  FWPS_FIELD_KM_AUTHORIZATION_KM_TYPE,
  FWPS_FIELD_KM_AUTHORIZATION_DIRECTION,
  FWPS_FIELD_KM_AUTHORIZATION_KM_MODE,
  FWPS_FIELD_KM_AUTHORIZATION_IPSEC_POLICY_KEY,
  FWPS_FIELD_KM_AUTHORIZATION_NAP_CONTEXT,
  FWPS_FIELD_KM_AUTHORIZATION_MAX
} FWPS_FIELDS_KM_AUTHORIZATION;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_KM_AUTHORIZATION_REMOTE_ID`ピアの識別子。 これは、種類、認証の種類、およびモードの間、すべてのクォーラム構成が無視されます。 |
| `FWPS_FIELD_KM_AUTHORIZATION_AUTHENTICATION_TYPE`使用されている認証の種類。 |
| `FWPS_FIELD_KM_AUTHORIZATION_KM_TYPE`使用されるキー モジュール (KM) の種類。 |
| `FWPS_FIELD_KM_AUTHORIZATION_DIRECTION`使用可能な値は **、FWP\_DIRECTION\_INBOUND** と **FWP\_DIRECTION\_OUTBOUND**です。 |
| `FWPS_FIELD_KM_AUTHORIZATION_KM_MODE`承認モード。 |
| `FWPS_FIELD_KM_AUTHORIZATION_IPSEC_POLICY_KEY`関連付けられている IPsec ポリシー キー。 |
| `FWPS_FIELD_KM_AUTHORIZATION_NAP_CONTEXT`ネットワーク アクセス保護 (NAP) 証明書コンテキスト。 |
| `FWPS_FIELD_KM_AUTHORIZATION_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_name_resolution_cache_v4"} -->
## FWPS_FIELDS_NAME_RESOLUTION_CACHE_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_name_resolution_cache_v4
- Summary: FWPS_LAYER_NAME_RESOLUTION_CACHE_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_NAME_RESOLUTION_CACHE_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_NAME_RESOLUTION_CACHE_V4_ {
  FWPS_FIELD_NAME_RESOLUTION_CACHE_V4_ALE_USER_ID,
  FWPS_FIELD_NAME_RESOLUTION_CACHE_V4_ALE_APP_ID,
  FWPS_FIELD_NAME_RESOLUTION_CACHE_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_NAME_RESOLUTION_CACHE_V4_PEER_NAME,
  FWPS_FIELD_NAME_RESOLUTION_CACHE_V4_COMPARTMENT_ID,
  FWPS_FIELD_NAME_RESOLUTION_CACHE_V4_MAX
} FWPS_FIELDS_NAME_RESOLUTION_CACHE_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_NAME_RESOLUTION_CACHE_V4_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_NAME_RESOLUTION_CACHE_V4_ALE_APP_ID`アプリケーションの完全パス。 |
| `FWPS_FIELD_NAME_RESOLUTION_CACHE_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_NAME_RESOLUTION_CACHE_V4_PEER_NAME`宛先 IP アドレスに関連付けられているマシン名。 |
| `FWPS_FIELD_NAME_RESOLUTION_CACHE_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_NAME_RESOLUTION_CACHE_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_name_resolution_cache_v6"} -->
## FWPS_FIELDS_NAME_RESOLUTION_CACHE_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_name_resolution_cache_v6
- Summary: FWPS_LAYER_NAME_RESOLUTION_CACHE_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_NAME_RESOLUTION_CACHE_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_NAME_RESOLUTION_CACHE_V6_ {
  FWPS_FIELD_NAME_RESOLUTION_CACHE_V6_ALE_USER_ID,
  FWPS_FIELD_NAME_RESOLUTION_CACHE_V6_ALE_APP_ID,
  FWPS_FIELD_NAME_RESOLUTION_CACHE_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_NAME_RESOLUTION_CACHE_V6_PEER_NAME,
  FWPS_FIELD_NAME_RESOLUTION_CACHE_V6_COMPARTMENT_ID,
  FWPS_FIELD_NAME_RESOLUTION_CACHE_V6_MAX
} FWPS_FIELDS_NAME_RESOLUTION_CACHE_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_NAME_RESOLUTION_CACHE_V6_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_NAME_RESOLUTION_CACHE_V6_ALE_APP_ID`アプリケーションの完全パス。 |
| `FWPS_FIELD_NAME_RESOLUTION_CACHE_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_NAME_RESOLUTION_CACHE_V6_PEER_NAME`宛先 IP アドレスに関連付けられているマシン名。 |
| `FWPS_FIELD_NAME_RESOLUTION_CACHE_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_NAME_RESOLUTION_CACHE_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_icmp_error_v4"} -->
## FWPS_FIELDS_OUTBOUND_ICMP_ERROR_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_icmp_error_v4
- Summary: FWPS_LAYER_OUTBOUND_ICMP_ERROR_V4およびFWPS_LAYER_OUTBOUND_ICMP_ERROR_V4_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_OUTBOUND_ICMP_ERROR_V4およびFWPS_LAYER_OUTBOUND_ICMP_ERROR_V4_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_OUTBOUND_ICMP_ERROR_V4_ {
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_ICMP_TYPE,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_ICMP_CODE,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_INTERFACE_INDEX,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_SUB_INTERFACE_INDEX,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_INTERFACE_TYPE,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_TUNNEL_TYPE,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_FLAGS,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_NEXTHOP_INTERFACE_PROFILE_ID,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_INTERFACE_QUARANTINE_EPOCH,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_COMPARTMENT_ID,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_MAX
} FWPS_FIELDS_OUTBOUND_ICMP_ERROR_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、列挙NL\_ADDRESS\_TYPE。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_IP_LOCAL_INTERFACE`に関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)ローカル IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_ICMP_TYPE`RFC 792 で指定されている ICMP 型フィールド。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_ICMP_CODE`RFC 792 で指定されている ICMP コード フィールド。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されている到着ネットワーク インターフェイスの種類(IANA)。 詳細については、「IANAifType-MIB 定義。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags: [条件フラグのフィルター処理に関するページを](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_NEXTHOP_INTERFACE_PROFILE_ID`ネクストホップ インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリ値は public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_INTERFACE_QUARANTINE_EPOCH`ネットワーク インターフェイスに対して最後のメディア状態の変更が発生してから経過した時間。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_icmp_error_v6"} -->
## FWPS_FIELDS_OUTBOUND_ICMP_ERROR_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_icmp_error_v6
- Summary: FWPS_LAYER_OUTBOUND_ICMP_ERROR_V6およびFWPS_LAYER_OUTBOUND_ICMP_ERROR_V6_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_OUTBOUND_ICMP_ERROR_V6およびFWPS_LAYER_OUTBOUND_ICMP_ERROR_V6_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_OUTBOUND_ICMP_ERROR_V6_ {
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_IP_LOCAL_PORT,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_IP_REMOTE_PORT,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_INTERFACE_INDEX,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_SUB_INTERFACE_INDEX,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_INTERFACE_TYPE,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_TUNNEL_TYPE,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_FLAGS,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_NEXTHOP_INTERFACE_PROFILE_ID,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_INTERFACE_QUARANTINE_EPOCH,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_COMPARTMENT_ID,
  FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_MAX
} FWPS_FIELDS_OUTBOUND_ICMP_ERROR_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、列挙NL\_ADDRESS\_TYPE。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_IP_LOCAL_INTERFACE`に関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)ローカル IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されている到着ネットワーク インターフェイスの種類(IANA)。 詳細については、「IANAifType-MIB 定義。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_NEXTHOP_INTERFACE_PROFILE_ID`次ホップ インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリ値は、public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_INTERFACE_QUARANTINE_EPOCH`ネットワーク インターフェイスに対して最後のメディア状態の変更が発生してから経過した時間。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_OUTBOUND_ICMP_ERROR_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_ippacket_v4"} -->
## FWPS_FIELDS_OUTBOUND_IPPACKET_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_ippacket_v4
- Summary: FWPS_LAYER_OUTBOUND_IPPACKET_V4およびFWPS_LAYER_OUTBOUND_IPPACKET_V4_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_OUTBOUND_IPPACKET_V4およびFWPS_LAYER_OUTBOUND_IPPACKET_V4_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_OUTBOUND_IPPACKET_V4_ {
  FWPS_FIELD_OUTBOUND_IPPACKET_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_OUTBOUND_IPPACKET_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_OUTBOUND_IPPACKET_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_OUTBOUND_IPPACKET_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_OUTBOUND_IPPACKET_V4_INTERFACE_INDEX,
  FWPS_FIELD_OUTBOUND_IPPACKET_V4_SUB_INTERFACE_INDEX,
  FWPS_FIELD_OUTBOUND_IPPACKET_V4_FLAGS,
  FWPS_FIELD_OUTBOUND_IPPACKET_V4_INTERFACE_TYPE,
  FWPS_FIELD_OUTBOUND_IPPACKET_V4_TUNNEL_TYPE,
  FWPS_FIELD_OUTBOUND_IPPACKET_V4_COMPARTMENT_ID,
  FWPS_FIELD_OUTBOUND_IPPACKET_V4_MAX
} FWPS_FIELDS_OUTBOUND_IPPACKET_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V4_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、NL\_ADDRESS\_TYPE列挙 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V4_IP_LOCAL_INTERFACE`に関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)ローカル IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V4_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V4_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V4_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されている到着ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V4_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_ippacket_v6"} -->
## FWPS_FIELDS_OUTBOUND_IPPACKET_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_ippacket_v6
- Summary: FWPS_LAYER_OUTBOUND_IPPACKET_V6およびFWPS_LAYER_OUTBOUND_IPPACKET_V6_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_OUTBOUND_IPPACKET_V6およびFWPS_LAYER_OUTBOUND_IPPACKET_V6_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_OUTBOUND_IPPACKET_V6_ {
  FWPS_FIELD_OUTBOUND_IPPACKET_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_OUTBOUND_IPPACKET_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_OUTBOUND_IPPACKET_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_OUTBOUND_IPPACKET_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_OUTBOUND_IPPACKET_V6_INTERFACE_INDEX,
  FWPS_FIELD_OUTBOUND_IPPACKET_V6_SUB_INTERFACE_INDEX,
  FWPS_FIELD_OUTBOUND_IPPACKET_V6_FLAGS,
  FWPS_FIELD_OUTBOUND_IPPACKET_V6_INTERFACE_TYPE,
  FWPS_FIELD_OUTBOUND_IPPACKET_V6_TUNNEL_TYPE,
  FWPS_FIELD_OUTBOUND_IPPACKET_V6_COMPARTMENT_ID,
  FWPS_FIELD_OUTBOUND_IPPACKET_V6_MAX
} FWPS_FIELDS_OUTBOUND_IPPACKET_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V6_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、NL\_ADDRESS\_TYPE列挙 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V6_IP_LOCAL_INTERFACE`に関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)ローカル IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V6_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V6_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags: [条件フラグのフィルター処理に関するページを](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V6_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されている到着ネットワーク インターフェイスの種類(IANA)。 詳細については、「IANAifType-MIB 定義。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V6_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_OUTBOUND_IPPACKET_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_mac_frame_ethernet"} -->
## FWPS_FIELDS_OUTBOUND_MAC_FRAME_ETHERNET - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_mac_frame_ethernet
- Summary: FWPS_LAYER_OUTBOUND_MAC_FRAME_ETHERNETランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_OUTBOUND_MAC_FRAME_ETHERNET](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

注意

Windows 7 および Windows Server 2008 R2 では、この列挙体の名前は **FWPS\_FIELDS\_OUTBOUND\_MAC\_FRAME\_802\_3**。

### 構文

```cpp
typedef enum FWPS_FIELDS_OUTBOUND_MAC_FRAME_ETHERNET_ {
  FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_INTERFACE_MAC_ADDRESS,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_MAC_LOCAL_ADDRESS,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_MAC_REMOTE_ADDRESS,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_MAC_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_MAC_REMOTE_ADDRESS_TYPE,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_ETHER_TYPE,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_VLAN_ID,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_INTERFACE,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_INTERFACE_INDEX,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_NDIS_PORT,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_L2_FLAGS,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_COMPARTMENT_ID,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_MAX
} FWPS_FIELDS_OUTBOUND_MAC_FRAME_ETHERNET;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_INTERFACE_MAC_ADDRESS`送信 MAC フレーム IEEE 802.3 インターフェイス MAC アドレス フィールド。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_MAC_LOCAL_ADDRESS`送信 MAC フレーム IEEE 802.3 ローカル MAC アドレス フィールド。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_MAC_REMOTE_ADDRESS`送信 MAC フレーム IEEE 802.3 リモート MAC アドレス フィールド。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_MAC_LOCAL_ADDRESS_TYPE`送信 MAC フレーム IEEE 802.3 ローカル MAC アドレスの種類フィールド。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_MAC_REMOTE_ADDRESS_TYPE`送信 MAC フレーム IEEE 802.3 リモート MAC アドレスの種類フィールド。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_ETHER_TYPE`送信 MAC フレーム IEEE 802.3 EtherType フィールド。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_VLAN_ID`送信 MAC フレーム IEEE 802.3 VLAN 識別子フィールド。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_INTERFACE`送信 MAC フレーム IEEE 802.3 インターフェイス フィールド。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_INTERFACE_INDEX`送信 MAC フレーム IEEE 802.3 インターフェイス インデックス フィールド。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_NDIS_PORT`送信 MAC フレーム IEEE 802.3 NDIS ポート フィールド。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_L2_FLAGS`レイヤー 2 (L2) フラグのビットごとの OR。 フィルター条件フラグの一覧については、「条件フラグの [フィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。 Windows では、ネットワーク スタック分離のためのコンパートメントの使用がサポートされています。 これを使用して、異なるコンパートメント内のネットワーク名前空間を持つマルチテナント ネットワーク スタックを有効にすることができます。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_ETHERNET_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_mac_frame_native"} -->
## FWPS_FIELDS_OUTBOUND_MAC_FRAME_NATIVE - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_mac_frame_native
- Summary: FWPS_LAYER_OUTBOUND_MAC_FRAME_NATIVEランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_OUTBOUND_MAC_FRAME_NATIVE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_OUTBOUND_MAC_FRAME_NATIVE_ {
  FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_NDIS_MEDIA_TYPE,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_NDIS_PHYSICAL_MEDIA_TYPE,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_INTERFACE,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_INTERFACE_TYPE,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_INTERFACE_INDEX,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_NDIS_PORT,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_L2_FLAGS,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_COMPARTMENT_ID,
  FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_MAX
} FWPS_FIELDS_OUTBOUND_MAC_FRAME_NATIVE;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_NDIS_MEDIA_TYPE`送信 MAC フレームネイティブ NDIS メディアの種類フィールド。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_NDIS_PHYSICAL_MEDIA_TYPE`送信 MAC フレームネイティブ NDIS 物理メディアの種類フィールド。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_INTERFACE`送信 MAC フレームのネイティブ インターフェイス フィールド。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_INTERFACE_TYPE`送信 MAC フレームネイティブ インターフェイスの種類フィールド。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_INTERFACE_INDEX`送信 MAC フレームのネイティブ インターフェイス インデックス フィールド。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_NDIS_PORT`送信 MAC フレームネイティブ NDIS ポート フィールド。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_L2_FLAGS`レイヤー 2 (L2) フラグのビットごとの OR。 フィルター条件フラグの一覧については、「条件フラグの [フィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_mac_frame_native_fast"} -->
## FWPS_FIELDS_OUTBOUND_MAC_FRAME_NATIVE_FAST - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_mac_frame_native_fast
- Summary: TBD

TBD

### 構文

```cpp
typedef enum FWPS_FIELDS_OUTBOUND_MAC_FRAME_NATIVE_FAST {
  FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_FAST_MAX
} ;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_OUTBOUND_MAC_FRAME_NATIVE_FAST_MAX`TBD |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_network_policy_v4"} -->
## FWPS_FIELDS_OUTBOUND_NETWORK_POLICY_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_network_policy_v4
- Summary: FWPS_LAYER_OUTBOUND_NETWORK_CONNECTION_POLICY_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_OUTBOUND_NETWORK_CONNECTION_POLICY_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_ {
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_ALE_APP_ID,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_ALE_USER_ID,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_IP_LOCAL_PORT,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_IP_PROTOCOL,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_IP_DESTINATION_ADDRESS_TYPE,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_IP_REMOTE_PORT,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_FLAGS,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_ALE_ORIGINAL_APP_ID,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_ALE_PACKAGE_ID,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_COMPARTMENT_ID,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_MAX
} FWPS_FIELDS_OUTBOUND_NETWORK_POLICY_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_ALE_APP_ID`アプリケーションの完全パス。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、NL\_ADDRESS\_TYPE列挙体によって定義されます。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_IP_DESTINATION_ADDRESS_TYPE`宛先 IP アドレスの種類。 指定できる値は、NL\_ADDRESS\_TYPE列挙体によって定義されます。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 使用可能なフラグの詳細については、「 [条件フラグのフィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_ALE_ORIGINAL_APP_ID`プロキシ接続用の元のアプリケーションの完全パス。 アプリケーションがプロキシされていない場合、このパスはxxx\_ALE\_APP\_IDと同じです。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`アプリケーションの完全修飾バイナリ名 (FQBN) 値。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V4_MAX`この列挙体の最大値。 この値は、NDIS ヘッダー ファイルとバイナリの将来のバージョンで変更される可能性があります。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_network_policy_v6"} -->
## FWPS_FIELDS_OUTBOUND_NETWORK_POLICY_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_network_policy_v6
- Summary: FWPS_LAYER_OUTBOUND_NETWORK_CONNECTION_POLICY_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_OUTBOUND_NETWORK_CONNECTION_POLICY_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_ {
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_ALE_APP_ID,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_ALE_USER_ID,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_IP_LOCAL_PORT,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_IP_PROTOCOL,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_IP_DESTINATION_ADDRESS_TYPE,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_IP_REMOTE_PORT,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_FLAGS,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_ALE_ORIGINAL_APP_ID,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_ALE_PACKAGE_ID,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_COMPARTMENT_ID,
  FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_MAX
} FWPS_FIELDS_OUTBOUND_NETWORK_POLICY_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_ALE_APP_ID`アプリケーションの完全なパス。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_ALE_USER_ID`ローカル ユーザーの識別子。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 使用可能な値は、NL\_ADDRESS\_TYPE列挙体によって定義されます。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_IP_DESTINATION_ADDRESS_TYPE`宛先 IP アドレスの種類。 使用可能な値は、NL\_ADDRESS\_TYPE列挙体によって定義されます。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 使用可能なフラグの詳細については、「 [条件フラグのフィルター処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)」を参照してください。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_ALE_ORIGINAL_APP_ID`プロキシ接続用の元のアプリケーションの完全パス。 アプリケーションがプロキシされていない場合、このパスはxxx\_ALE\_APP\_IDと同じです。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_ALE_PACKAGE_ID`パッケージ識別子は、関連付けられている AppContainer プロセスを識別するセキュリティ識別子 (SID) です。 SID 構造の詳細については、Microsoft Windows SDK ドキュメントの SID 構造の説明を参照してください。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_ALE_SECURITY_ATTRIBUTE_FQBN_VALUE`アプリケーションの完全修飾バイナリ名 (FQBN) 値。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。 |
| `FWPS_FIELD_OUTBOUND_NETWORK_CONNECTION_POLICY_V6_MAX`この列挙体の最大値。 この値は、将来のバージョンの NDIS ヘッダー ファイルとバイナリで変更される可能性があります。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_transport_fast"} -->
## FWPS_FIELDS_OUTBOUND_TRANSPORT_FAST - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_transport_fast
- Summary: TBD

TBD

### 構文

```cpp
typedef enum FWPS_FIELDS_OUTBOUND_TRANSPORT_FAST {
  FWPS_FIELD_OUTBOUND_TRANSPORT_FAST_MAX
} ;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_FAST_MAX`TBD |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_transport_v4"} -->
## FWPS_FIELDS_OUTBOUND_TRANSPORT_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_transport_v4
- Summary: FWPS_LAYER_OUTBOUND_TRANSPORT_V4およびFWPS_LAYER_OUTBOUND_TRANSPORT_V4_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_OUTBOUND_TRANSPORT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)**およびFWPS\_LAYER\_OUTBOUND\_TRANSPORT\_V4\_DISCARD**ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_OUTBOUND_TRANSPORT_V4_ {
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IP_PROTOCOL,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IP_LOCAL_PORT,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IP_REMOTE_PORT,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_INTERFACE_INDEX,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_SUB_INTERFACE_INDEX,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IP_DESTINATION_ADDRESS_TYPE,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_FLAGS,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_INTERFACE_TYPE,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_TUNNEL_TYPE,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_PROFILE_ID,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IPSEC_SECURITY_REALM_ID,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_COMPARTMENT_ID,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V4_MAX
} FWPS_FIELDS_OUTBOUND_TRANSPORT_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、[NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IP_LOCAL_INTERFACE`に関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)ローカル IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_INTERFACE_INDEX`ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IP_DESTINATION_ADDRESS_TYPE`宛先 IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙体によって定義されます。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags: [条件フラグのフィルター処理に関するページを](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されている到着ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_PROFILE_ID`ネットワーク インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリ値は public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_IPSEC_SECURITY_REALM_ID`IPsec セキュリティ領域識別子。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_transport_v6"} -->
## FWPS_FIELDS_OUTBOUND_TRANSPORT_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_transport_v6
- Summary: FWPS_LAYER_OUTBOUND_TRANSPORT_V6およびFWPS_LAYER_OUTBOUND_TRANSPORT_V6_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_OUTBOUND_TRANSPORT_V6およびFWPS_LAYER_OUTBOUND_TRANSPORT_V6_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_OUTBOUND_TRANSPORT_V6_ {
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IP_PROTOCOL,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IP_LOCAL_PORT,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IP_REMOTE_PORT,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_INTERFACE_INDEX,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_SUB_INTERFACE_INDEX,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IP_DESTINATION_ADDRESS_TYPE,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_FLAGS,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_INTERFACE_TYPE,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_TUNNEL_TYPE,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_PROFILE_ID,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IPSEC_SECURITY_REALM_ID,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_COMPARTMENT_ID,
  FWPS_FIELD_OUTBOUND_TRANSPORT_V6_MAX
} FWPS_FIELDS_OUTBOUND_TRANSPORT_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IP_PROTOCOL`RFC 1700 で指定されている IP プロトコル番号。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、[列挙NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IP_LOCAL_INTERFACE`に関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)ローカル IP アドレス。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_INTERFACE_INDEX`ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IP_DESTINATION_ADDRESS_TYPE`宛先 IP アドレスの種類。 指定できる値は、 [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙によって定義されます。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されている到着ネットワーク インターフェイスの種類(IANA)。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib)。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_PROFILE_ID`ネットワーク インターフェイスのプロファイル識別子 (ネットワーク カテゴリ)。 使用可能なネットワーク カテゴリ値は、public (1)、private (2)、または domain (3) です。Windows 7 以降でサポートされています。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_IPSEC_SECURITY_REALM_ID`IPsec セキュリティ領域識別子。Windows 10 以降でサポートされています。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_OUTBOUND_TRANSPORT_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_rpc_ep_add"} -->
## FWPS_FIELDS_RPC_EP_ADD - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_rpc_ep_add
- Summary: FWPS_LAYER_RPC_EP_ADDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_RPC_EP_ADD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_RPC_EP_ADD_ {
  FWPS_FIELD_RPC_EP_ADD_PROCESS_WITH_RPC_IF_UUID,
  FWPS_FIELD_RPC_EP_ADD_PROTOCOL,
  FWPS_FIELD_RPC_EP_ADD_EP_VALUE,
  FWPS_FIELD_RPC_EP_ADD_EP_FLAGS,
  FWPS_FIELD_RPC_EP_ADD_MAX
} FWPS_FIELDS_RPC_EP_ADD;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_RPC_EP_ADD_PROCESS_WITH_RPC_IF_UUID`RPC インターフェイスを使用したプロセスの UUID。 |
| `FWPS_FIELD_RPC_EP_ADD_PROTOCOL`使用可能な条件値は、 **RPC\_PROTSEQ\_TCP**、 **RPC\_PROTSEQ\_HTTP**、 **およびRPC\_PROTSEQ\_NMP**です。 |
| `FWPS_FIELD_RPC_EP_ADD_EP_VALUE`内部使用のために予約されています。 |
| `FWPS_FIELD_RPC_EP_ADD_EP_FLAGS`内部使用のために予約されています。 |
| `FWPS_FIELD_RPC_EP_ADD_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_rpc_epmap"} -->
## FWPS_FIELDS_RPC_EPMAP - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_rpc_epmap
- Summary: FWPS_LAYER_RPC_EPMAPランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_RPC_EPMAP](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_RPC_EPMAP_ {
  FWPS_FIELD_RPC_EPMAP_REMOTE_USER_TOKEN,
  FWPS_FIELD_RPC_EPMAP_IF_UUID,
  FWPS_FIELD_RPC_EPMAP_IF_VERSION,
  FWPS_FIELD_RPC_EPMAP_PROTOCOL,
  FWPS_FIELD_RPC_EPMAP_AUTH_TYPE,
  FWPS_FIELD_RPC_EPMAP_AUTH_LEVEL,
  FWPS_FIELD_RPC_EPMAP_SEC_ENCRYPT_ALGORITHM,
  FWPS_FIELD_RPC_EPMAP_SEC_KEY_SIZE,
  FWPS_FIELD_RPC_EPMAP_LOCAL_ADDR_V4,
  FWPS_FIELD_RPC_EPMAP_LOCAL_ADDR_V6,
  FWPS_FIELD_RPC_EPMAP_LOCAL_PORT,
  FWPS_FIELD_RPC_EPMAP_PIPE,
  FWPS_FIELD_RPC_EPMAP_REMOTE_ADDR_V4,
  FWPS_FIELD_RPC_EPMAP_REMOTE_ADDR_V6,
  FWPS_FIELD_RPC_EPMAP_MAX
} FWPS_FIELDS_RPC_EPMAP;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_RPC_EPMAP_REMOTE_USER_TOKEN`リモート ユーザーの識別。 |
| `FWPS_FIELD_RPC_EPMAP_IF_UUID`RPC インターフェイスの UUID。 |
| `FWPS_FIELD_RPC_EPMAP_IF_VERSION`RPC インターフェイスのバージョン。 |
| `FWPS_FIELD_RPC_EPMAP_PROTOCOL`使用可能な条件値は、 **RPC\_PROTSEQ\_TCP**、 **RPC\_PROTSEQ\_HTTP**、 **およびRPC\_PROTSEQ\_NMP**です。 |
| `FWPS_FIELD_RPC_EPMAP_AUTH_TYPE`認証サービスの種類。 認証サービスの種類の詳細については、次を参照してください。Authentication-Service 定数については、Microsoft Windows SDK ドキュメントの RPC セクションを参照してください。 |
| `FWPS_FIELD_RPC_EPMAP_AUTH_LEVEL`認証サービス レベル。 認証サービス レベルの詳細については、次を参照してください。Windows SDK ドキュメントの RPC セクションで定数を Authentication-Service します。 |
| `FWPS_FIELD_RPC_EPMAP_SEC_ENCRYPT_ALGORITHM`証明書ベースのセキュリティ サービス プロバイダー インターフェイス (SSPI) 暗号化アルゴリズム。 |
| `FWPS_FIELD_RPC_EPMAP_SEC_KEY_SIZE`証明書ベースの SSPI 暗号化キーのサイズ。 |
| `FWPS_FIELD_RPC_EPMAP_LOCAL_ADDR_V4`ローカル IPv4 アドレス。 |
| `FWPS_FIELD_RPC_EPMAP_LOCAL_ADDR_V6`ローカル IPv6 アドレス。 |
| `FWPS_FIELD_RPC_EPMAP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_RPC_EPMAP_PIPE`リモートの名前付きパイプの名前。 |
| `FWPS_FIELD_RPC_EPMAP_REMOTE_ADDR_V4`リモート IPv4 アドレス。 |
| `FWPS_FIELD_RPC_EPMAP_REMOTE_ADDR_V6`リモート IPv6 アドレス。 |
| `FWPS_FIELD_RPC_EPMAP_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_rpc_proxy_conn"} -->
## FWPS_FIELDS_RPC_PROXY_CONN - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_rpc_proxy_conn
- Summary: FWPS_LAYER_RPC_PROXY_CONNランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_RPC_PROXY_CONN](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_RPC_PROXY_CONN_ {
  FWPS_FIELD_RPC_PROXY_CONN_CLIENT_TOKEN,
  FWPS_FIELD_RPC_PROXY_CONN_SERVER_NAME,
  FWPS_FIELD_RPC_PROXY_CONN_SERVER_PORT,
  FWPS_FIELD_RPC_PROXY_CONN_PROXY_AUTH_TYPE,
  FWPS_FIELD_RPC_PROXY_CONN_CLIENT_CERT_KEY_LENGTH,
  FWPS_FIELD_RPC_PROXY_CONN_CLIENT_CERT_OID,
  FWPS_FIELD_RPC_PROXY_CONN_MAX
} FWPS_FIELDS_RPC_PROXY_CONN;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_RPC_PROXY_CONN_CLIENT_TOKEN`RpcProxy を使用する場合のクライアントの識別。 |
| `FWPS_FIELD_RPC_PROXY_CONN_SERVER_NAME`RpcProxy を使用する場合の RPC サーバーの名前。 |
| `FWPS_FIELD_RPC_PROXY_CONN_SERVER_PORT`RpcProxy を使用する場合の RPC サーバー上のポート。 |
| `FWPS_FIELD_RPC_PROXY_CONN_PROXY_AUTH_TYPE`RPC プロキシ認証サービスの種類。 認証サービスの詳細については、型については、Windows SDK の RPC セクションの「Authentication-Service 定数」を参照してください。 |
| `FWPS_FIELD_RPC_PROXY_CONN_CLIENT_CERT_KEY_LENGTH`クライアント証明書の Secure Socket Layer (SSL) キーの長さ。 |
| `FWPS_FIELD_RPC_PROXY_CONN_CLIENT_CERT_OID`クライアント証明書のオブジェクト識別子 (OID)。 |
| `FWPS_FIELD_RPC_PROXY_CONN_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_rpc_proxy_if_if"} -->
## FWPS_FIELDS_RPC_PROXY_IF_IF - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_rpc_proxy_if_if
- Summary: FWPS_LAYER_RPC_PROXY_IFランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_RPC_PROXY_IF](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_RPC_PROXY_IF_ {
  FWPS_FIELD_RPC_PROXY_IF_CLIENT_TOKEN,
  FWPS_FIELD_RPC_PROXY_IF_IF_UUID,
  FWPS_FIELD_RPC_PROXY_IF_IF_VERSION,
  FWPS_FIELD_RPC_PROXY_IF_SERVER_NAME,
  FWPS_FIELD_RPC_PROXY_IF_SERVER_PORT,
  FWPS_FIELD_RPC_PROXY_IF_PROXY_AUTH_TYPE,
  FWPS_FIELD_RPC_PROXY_IF_CLIENT_CERT_KEY_LENGTH,
  FWPS_FIELD_RPC_PROXY_IF_CLIENT_CERT_OID,
  FWPS_FIELD_RPC_PROXY_IF_MAX
} FWPS_FIELDS_RPC_PROXY_IF_IF;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_RPC_PROXY_IF_CLIENT_TOKEN`RpcProxy を使用する場合のクライアントの識別。 |
| `FWPS_FIELD_RPC_PROXY_IF_IF_UUID`RPC インターフェイスの UUID。 |
| `FWPS_FIELD_RPC_PROXY_IF_IF_VERSION`RPC インターフェイスのバージョン。 |
| `FWPS_FIELD_RPC_PROXY_IF_SERVER_NAME`RpcProxy を使用する場合の RPC サーバーの名前。 |
| `FWPS_FIELD_RPC_PROXY_IF_SERVER_PORT`RpcProxy を使用する場合の RPC サーバー上のポート。 |
| `FWPS_FIELD_RPC_PROXY_IF_PROXY_AUTH_TYPE`RPC プロキシ認証サービスの種類。 認証サービスの詳細については、型については、Windows SDK ドキュメントの RPC セクションの「Authentication-Service 定数」を参照してください。 |
| `FWPS_FIELD_RPC_PROXY_IF_CLIENT_CERT_KEY_LENGTH`クライアント証明書の Secure Socket Layer (SSL) キーの長さ。 |
| `FWPS_FIELD_RPC_PROXY_IF_CLIENT_CERT_OID`クライアント証明書のオブジェクト識別子 (OID)。 |
| `FWPS_FIELD_RPC_PROXY_IF_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_rpc_um"} -->
## FWPS_FIELDS_RPC_UM - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_rpc_um
- Summary: FWPS_LAYER_RPC_UMランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_RPC_UM](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_RPC_UM_ {
  FWPS_FIELD_RPC_UM_REMOTE_USER_TOKEN,
  FWPS_FIELD_RPC_UM_IF_UUID,
  FWPS_FIELD_RPC_UM_IF_VERSION,
  FWPS_FIELD_RPC_UM_IF_FLAG,
  FWPS_FIELD_RPC_UM_DCOM_APP_ID,
  FWPS_FIELD_RPC_UM_IMAGE_NAME,
  FWPS_FIELD_RPC_UM_PROTOCOL,
  FWPS_FIELD_RPC_UM_AUTH_TYPE,
  FWPS_FIELD_RPC_UM_AUTH_LEVEL,
  FWPS_FIELD_RPC_UM_SEC_ENCRYPT_ALGORITHM,
  FWPS_FIELD_RPC_UM_SEC_KEY_SIZE,
  FWPS_FIELD_RPC_UM_LOCAL_ADDR_V4,
  FWPS_FIELD_RPC_UM_LOCAL_ADDR_V6,
  FWPS_FIELD_RPC_UM_LOCAL_PORT,
  FWPS_FIELD_RPC_UM_PIPE,
  FWPS_FIELD_RPC_UM_REMOTE_ADDR_V4,
  FWPS_FIELD_RPC_UM_REMOTE_ADDR_V6,
  FWPS_FIELD_RPC_UM_RPC_OPNUM,
  FWPS_FIELD_RPC_UM_MAX
} FWPS_FIELDS_RPC_UM;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_RPC_UM_REMOTE_USER_TOKEN`リモート ユーザーの識別。 |
| `FWPS_FIELD_RPC_UM_IF_UUID`RPC インターフェイスの UUID。 |
| `FWPS_FIELD_RPC_UM_IF_VERSION`RPC インターフェイスのバージョン。 |
| `FWPS_FIELD_RPC_UM_IF_FLAG`内部使用のために予約されています。 |
| `FWPS_FIELD_RPC_UM_DCOM_APP_ID`COM アプリケーションの識別。 |
| `FWPS_FIELD_RPC_UM_IMAGE_NAME`アプリケーションの名前です。 |
| `FWPS_FIELD_RPC_UM_PROTOCOL`使用可能な条件値は、 **RPC\_PROTSEQ\_TCP**、 **RPC\_PROTSEQ\_HTTP**、 **およびRPC\_PROTSEQ\_NMP**です。 |
| `FWPS_FIELD_RPC_UM_AUTH_TYPE`認証サービスの種類。 認証サービスの種類の詳細については、次を参照してください。Authentication-Service 定数については、Microsoft Windows SDK ドキュメントの RPC セクションを参照してください。 |
| `FWPS_FIELD_RPC_UM_AUTH_LEVEL`認証サービス レベル。 認証サービス レベルの詳細については、次を参照してください。Windows SDK ドキュメントの RPC セクションで定数を Authentication-Service します。 |
| `FWPS_FIELD_RPC_UM_SEC_ENCRYPT_ALGORITHM`証明書ベースのセキュリティ サービス プロバイダー インターフェイス (SSPI) 暗号化アルゴリズム。 |
| `FWPS_FIELD_RPC_UM_SEC_KEY_SIZE`証明書ベースの SSPI 暗号化キーのサイズ。 |
| `FWPS_FIELD_RPC_UM_LOCAL_ADDR_V4`ローカル IPv4 アドレス。 |
| `FWPS_FIELD_RPC_UM_LOCAL_ADDR_V6`ローカル IPv6 アドレス。 |
| `FWPS_FIELD_RPC_UM_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_RPC_UM_PIPE`リモートの名前付きパイプの名前。 |
| `FWPS_FIELD_RPC_UM_REMOTE_ADDR_V4`リモート IPv4 アドレス。 |
| `FWPS_FIELD_RPC_UM_REMOTE_ADDR_V6`リモート IPv6 アドレス。 RPC クライアントの IPv6 アドレス。 |
| `FWPS_FIELD_RPC_UM_RPC_OPNUM`RPC 呼び出しの操作番号。 |
| `FWPS_FIELD_RPC_UM_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_stream_packet_v4"} -->
## FWPS_FIELDS_STREAM_PACKET_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_stream_packet_v4
- Summary: FWPS_LAYER_STREAM_PACKET_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_STREAM_PACKET_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_STREAM_PACKET_V4_ {
  FWPS_FIELD_STREAM_PACKET_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_STREAM_PACKET_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_STREAM_PACKET_V4_IP_LOCAL_PORT,
  FWPS_FIELD_STREAM_PACKET_V4_IP_REMOTE_PORT,
  FWPS_FIELD_STREAM_PACKET_V4_IP_LOCAL_INTERFACE,
  FWPS_FIELD_STREAM_PACKET_V4_INTERFACE_INDEX,
  FWPS_FIELD_STREAM_PACKET_V4_SUB_INTERFACE_INDEX,
  FWPS_FIELD_STREAM_PACKET_V4_DIRECTION,
  FWPS_FIELD_STREAM_PACKET_V4_FLAGS,
  FWPS_FIELD_STREAM_PACKET_V4_INTERFACE_TYPE,
  FWPS_FIELD_STREAM_PACKET_V4_TUNNEL_TYPE,
  FWPS_FIELD_STREAM_PACKET_V4_COMPARTMENT_ID,
  FWPS_FIELD_STREAM_PACKET_V4_MAX
} FWPS_FIELDS_STREAM_PACKET_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_STREAM_PACKET_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_STREAM_PACKET_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_STREAM_PACKET_V4_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_STREAM_PACKET_V4_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_STREAM_PACKET_V4_IP_LOCAL_INTERFACE`に関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)ローカル IP アドレス。 |
| `FWPS_FIELD_STREAM_PACKET_V4_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_STREAM_PACKET_V4_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_STREAM_PACKET_V4_DIRECTION`使用可能な値は **、FWP\_DIRECTION\_INBOUND** と **FWP\_DIRECTION\_OUTBOUND**です。 |
| `FWPS_FIELD_STREAM_PACKET_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags: [条件フラグのフィルター処理に関するページを](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_STREAM_PACKET_V4_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されている到着ネットワーク インターフェイスの種類(IANA)。 詳細については、「IANAifType-MIB 定義。 |
| `FWPS_FIELD_STREAM_PACKET_V4_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_STREAM_PACKET_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属しているコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_STREAM_PACKET_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_stream_packet_v6"} -->
## FWPS_FIELDS_STREAM_PACKET_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_stream_packet_v6
- Summary: FWPS_LAYER_STREAM_PACKET_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_STREAM_PACKET_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_STREAM_PACKET_V6_ {
  FWPS_FIELD_STREAM_PACKET_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_STREAM_PACKET_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_STREAM_PACKET_V6_IP_LOCAL_PORT,
  FWPS_FIELD_STREAM_PACKET_V6_IP_REMOTE_PORT,
  FWPS_FIELD_STREAM_PACKET_V6_IP_LOCAL_INTERFACE,
  FWPS_FIELD_STREAM_PACKET_V6_INTERFACE_INDEX,
  FWPS_FIELD_STREAM_PACKET_V6_SUB_INTERFACE_INDEX,
  FWPS_FIELD_STREAM_PACKET_V6_DIRECTION,
  FWPS_FIELD_STREAM_PACKET_V6_FLAGS,
  FWPS_FIELD_STREAM_PACKET_V6_INTERFACE_TYPE,
  FWPS_FIELD_STREAM_PACKET_V6_TUNNEL_TYPE,
  FWPS_FIELD_STREAM_PACKET_V6_COMPARTMENT_ID,
  FWPS_FIELD_STREAM_PACKET_V6_MAX
} FWPS_FIELDS_STREAM_PACKET_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_STREAM_PACKET_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_STREAM_PACKET_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_STREAM_PACKET_V6_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_STREAM_PACKET_V6_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_STREAM_PACKET_V6_IP_LOCAL_INTERFACE`に関連付けられているネットワーク インターフェイスのローカル一意識別子 (LUID)ローカル IP アドレス。 |
| `FWPS_FIELD_STREAM_PACKET_V6_INTERFACE_INDEX`ネットワーク スタックによって列挙されるネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_STREAM_PACKET_V6_SUB_INTERFACE_INDEX`ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。 |
| `FWPS_FIELD_STREAM_PACKET_V6_DIRECTION`使用可能な値は **、FWP\_DIRECTION\_INBOUND** と **FWP\_DIRECTION\_OUTBOUND**です。 |
| `FWPS_FIELD_STREAM_PACKET_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。 |
| `FWPS_FIELD_STREAM_PACKET_V6_INTERFACE_TYPE`インターネット割り当て番号機関によって定義されている到着ネットワーク インターフェイスの種類(IANA)。 詳細については、「IANAifType-MIB 定義。 |
| `FWPS_FIELD_STREAM_PACKET_V6_TUNNEL_TYPE`トンネルで使用されるカプセル化方法は、**IP\_ADAPTER\_ADDRESSES**構造体の *IfType* メンバーが**IF\_TYPE\_TUNNEL**。 トンネルの種類が定義されているIANA による。 詳細については、「[IANAifType-MIB 定義](https://www.iana.org/assignments/ianaiftype-mib/ianaiftype-mib) とWindows SDK。 |
| `FWPS_FIELD_STREAM_PACKET_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_STREAM_PACKET_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_stream_v4"} -->
## FWPS_FIELDS_STREAM_V4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_stream_v4
- Summary: FWPS_LAYER_STREAM_V4およびFWPS_LAYER_STREAM_V4_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

FWPS\_LAYER\_STREAM\_V4**レイヤーと**[FWPS_LAYER_STREAM_V4_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_STREAM_V4_ {
  FWPS_FIELD_STREAM_V4_IP_LOCAL_ADDRESS,
  FWPS_FIELD_STREAM_V4_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_STREAM_V4_IP_REMOTE_ADDRESS,
  FWPS_FIELD_STREAM_V4_IP_LOCAL_PORT,
  FWPS_FIELD_STREAM_V4_IP_REMOTE_PORT,
  FWPS_FIELD_STREAM_V4_DIRECTION,
  FWPS_FIELD_STREAM_V4_FLAGS,
  FWPS_FIELD_STREAM_V4_COMPARTMENT_ID,
  FWPS_FIELD_STREAM_V4_MAX
} FWPS_FIELDS_STREAM_V4;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_STREAM_V4_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_STREAM_V4_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、[列挙NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 。 |
| `FWPS_FIELD_STREAM_V4_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_STREAM_V4_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_STREAM_V4_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_STREAM_V4_DIRECTION`使用可能な値は **、FWP\_DIRECTION\_INBOUND** と **FWP\_DIRECTION\_OUTBOUND**です。 |
| `FWPS_FIELD_STREAM_V4_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_STREAM_V4_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_STREAM_V4_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_stream_v6"} -->
## FWPS_FIELDS_STREAM_V6 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_stream_v6
- Summary: FWPS_LAYER_STREAM_V6およびFWPS_LAYER_STREAM_V6_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

[FWPS_LAYER_STREAM_V6およびFWPS_LAYER_STREAM_V6_DISCARD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。

### 構文

```cpp
typedef enum FWPS_FIELDS_STREAM_V6_ {
  FWPS_FIELD_STREAM_V6_IP_LOCAL_ADDRESS,
  FWPS_FIELD_STREAM_V6_IP_LOCAL_ADDRESS_TYPE,
  FWPS_FIELD_STREAM_V6_IP_REMOTE_ADDRESS,
  FWPS_FIELD_STREAM_V6_IP_LOCAL_PORT,
  FWPS_FIELD_STREAM_V6_IP_REMOTE_PORT,
  FWPS_FIELD_STREAM_V6_DIRECTION,
  FWPS_FIELD_STREAM_V6_FLAGS,
  FWPS_FIELD_STREAM_V6_COMPARTMENT_ID,
  FWPS_FIELD_STREAM_V6_MAX
} FWPS_FIELDS_STREAM_V6;
```

### 定数

| - |
| --- |
| `FWPS_FIELD_STREAM_V6_IP_LOCAL_ADDRESS`ローカル IP アドレス。 |
| `FWPS_FIELD_STREAM_V6_IP_LOCAL_ADDRESS_TYPE`ローカル IP アドレスの種類。 指定できる値は、[列挙NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 。 |
| `FWPS_FIELD_STREAM_V6_IP_REMOTE_ADDRESS`リモート IP アドレス。 |
| `FWPS_FIELD_STREAM_V6_IP_LOCAL_PORT`ローカル トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_STREAM_V6_IP_REMOTE_PORT`リモート トランスポート プロトコルのポート番号。 |
| `FWPS_FIELD_STREAM_V6_DIRECTION`使用可能な値は **、FWP\_DIRECTION\_INBOUND** と **FWP\_DIRECTION\_OUTBOUND**です。 |
| `FWPS_FIELD_STREAM_V6_FLAGS`フィルター条件フラグの組み合わせのビットごとの OR。 可能な情報については、以下を参照してください。flags については、「 [条件フラグのフィルター処理」を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/filtering-condition-flags)参照してください。Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの でサポートされています。Windows。 |
| `FWPS_FIELD_STREAM_V6_COMPARTMENT_ID`ネットワーク インターフェイスが属するコンパートメント。Windows 10 バージョン 1703 以降でサポートされています。 |
| `FWPS_FIELD_STREAM_V6_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性がありますヘッダー ファイルとバイナリ。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-inet_discard_reason"} -->
## INET_DISCARD_REASON - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-inet_discard_reason
- Summary: データがトランスポート 層の 1 つによって破棄される可能性のある理由を定義します。

データがトランスポート 層の 1 つによって破棄される可能性のある理由を定義します。

### 構文

```cpp
typedef enum {
  InetDiscardSourceUnspecified = 0,
  InetDiscardDestinationMulticast = 1,
  InetDiscardHeaderInvalid = 2,
  InetDiscardChecksumInvalid = 3,
  InetDiscardEndpointNotFound = 4,
  InetDiscardConnectedPath = 5,
  InetDiscardSessionState = 6,
  InetDiscardReceiveInspection = 7,
  InetDiscardAckInvalid = 8,
  InetDiscardExpectedSyn = 9,
  InetDiscardRst = 10,
  InetDiscardSynRcvdSyn = 11,
  InetDiscardSimultaneousConnect = 12,
  InetDiscardPawsFailed = 13,
  InetDiscardLandAttack = 14,
  InetDiscardMissedReset = 15,
  InetDiscardOutsideWindow = 16,
  InetDiscardDuplicateSegment = 17,
  InetDiscardClosedWindow = 18,
  InetDiscardTcbRemoved = 19,
  InetDiscardFinWait2 = 20,
  InetDiscardReassemblyConflict = 21,
  InetDiscardFinReceived = 22,
  InetDiscardListenerInvalidFlags = 23,
  InetDiscardUrgentDeliveryAllocationFailure = 24,
  InetDiscardTcbNotInTcbTable = 25,
  InetDiscardTimeWaitTcbReceivedRstOutsideWindow = 26,
  InetDiscardTimeWaitTcbSynAndOtherFlags = 27,
  InetDiscardTimeWaitTcb = 28,
  InetDiscardSynAckWithFastopenCookieRequest = 29,
  InetDiscardPauseAccept = 30,
  InetDiscardSynAttack = 31,
  InetDiscardAcceptInspection = 32,
  InetDiscardAcceptRedirection = 33,
  InetDiscardReasonMaxEnumValue
} INET_DISCARD_REASON, *PINET_DISCARD_REASON;
```

### 定数

| - |
| --- |
| `InetDiscardSourceUnspecified`値: *0*送信パケットの送信元アドレスが指定されていません。 |
| `InetDiscardDestinationMulticast`値: *1*送信パケットの宛先アドレスは指定されていないアドレスであり、トランスポートはマルチキャスト アドレスをサポートしていません。 |
| `InetDiscardHeaderInvalid`値: *2*パケットに無効なヘッダーがあります。 |
| `InetDiscardChecksumInvalid`値: *3*パケットのチェックサムが一致しませんでした。 |
| `InetDiscardEndpointNotFound`値: *4*パケットの目的のエンドポイントが見つかりませんでした。 |
| `InetDiscardConnectedPath`値: *5*パケット リモート アドレスが、接続されているエンドポイントのリモート アドレスと一致しません。 |
| `InetDiscardSessionState`値: *6*ネットワーク 層情報に基づいてパケットを配信することはできません。 |
| `InetDiscardReceiveInspection`値: *7*受信検査エラーが原因で接続が閉じられました。 |
| `InetDiscardAckInvalid`値: *8*パケットが無効な ACK セグメントです。 |
| `InetDiscardExpectedSyn`値: *9*SYN パケットは想定されていましたが、受信されませんでした。 |
| `InetDiscardRst`値: *10*パケットが無効な RST セグメントです。 |
| `InetDiscardSynRcvdSyn`値: *11*SYN\_RCVD状態の TCP 接続は、別の SYN セグメントを受信しました。 |
| `InetDiscardSimultaneousConnect`値: *12*TCP 接続で同時接続条件が発生しました。 |
| `InetDiscardPawsFailed`値: *13*TCP PAWS チェックに失敗しました。 |
| `InetDiscardLandAttack`値: *14*パケットは LAND (ローカル エリア ネットワーク拒否) 攻撃の一部として検出されました。 |
| `InetDiscardMissedReset`値: *15*受信ウィンドウの外部にある SYN セグメントが、SYN\_RCVD接続で受信されました。 RST が見逃されている可能性があります。 |
| `InetDiscardOutsideWindow`値: *16*TCP セグメントが受信ウィンドウの外側にありました。 |
| `InetDiscardDuplicateSegment`値: *17*重複する TCP セグメントを受信しました。 |
| `InetDiscardClosedWindow`値: *18*TCP 受信ウィンドウが閉じられました。 |
| `InetDiscardTcbRemoved`値: *19*TCP 接続が閉じられました。 |
| `InetDiscardFinWait2`値: *20*TCP 接続が閉じています。 |
| `InetDiscardReassemblyConflict`値: *21*FIN セグメントの受信時に TCP データの再構成競合が発生しました。 |
| `InetDiscardFinReceived`値: *22*FIN は TCP 接続で既に受信されています。これ以上データを受信することはできません。 |
| `InetDiscardListenerInvalidFlags`値: *23*無効なフラグを持つセグメントが、リッスンしている TCP ソケットによって受信されました。 |
| `InetDiscardUrgentDeliveryAllocationFailure`値: *24*TCP 接続での URG 配信に十分なメモリがありません。 |
| `InetDiscardTcbNotInTcbTable`値: *25*緊急配信のために TCP 接続が閉じられました。 |
| `InetDiscardTimeWaitTcbReceivedRstOutsideWindow`値: *26***TIME\_WAIT**状態の TCP 接続が、ウィンドウの外部で RST セグメントを受信しました。 |
| `InetDiscardTimeWaitTcbSynAndOtherFlags`値: *27***TIME\_WAIT**状態 TCP 接続は、SYN と 1 つ以上の互換性のないフラグを持つセグメントを受信しました。 |
| `InetDiscardTimeWaitTcb`値: *28***TIME\_WAIT**状態の TCP 接続が無効なセグメントを受信しました。 |
| `InetDiscardSynAckWithFastopenCookieRequest`値: *29*高速オープン Cookie の要求を含む SYN-ACK であるパケットが破棄されました。 |
| `InetDiscardPauseAccept`値: *30*これは、受け入れが一時停止したためにパケットが破棄されたことを示します。 |
| `InetDiscardSynAttack`値: *31*パケットは、SYN フラッディング攻撃の軽減の一環として破棄されました。 |
| `InetDiscardAcceptInspection`値: *32*パケットは受け入れ検査プロセス中に破棄されました。 |
| `InetDiscardAcceptRedirection`値: *33*パケットは受け入れリダイレクトの対象となるため、破棄されました。 |
| `InetDiscardReasonMaxEnumValue`列挙の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ne-fwpsu-ip_discard_reason"} -->
## IP_DISCARD_REASON - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-ip_discard_reason
- Summary: ネットワーク レイヤーの 1 つによってデータが破棄される可能性のある理由を定義します。

ネットワーク レイヤーの 1 つによってデータが破棄される可能性のある理由を定義します。

### 構文

```cpp
typedef enum {
  IpDiscardBadSourceAddress,
  IpDiscardNotLocallyDestined,
  IpDiscardProtocolUnreachable,
  IpDiscardPortUnreachable,
  IpDiscardBadLength,
  IpDiscardMalformedHeader,
  IpDiscardNoRoute,
  IpDiscardBeyondScope,
  IpDiscardInspectionDrop,
  IpDiscardTooManyDecapsulations,
  IpDiscardAdministrativelyProhibited,
  IpDiscardBadChecksum,
  IpDiscardFirstFragmentIncomplete,
  IpDiscardHeaderNotContiguous,
  IpDiscardHeaderNotAligned,
  IpDiscardReceivePathMax,
  IpDiscardHopLimitExceeded,
  IpDiscardAddressUnreachable,
  IpDiscardRscPacket,
  IpDiscardSourceViolation,
  IpDiscardForwardPathMax,
  IpDiscardArbitrationUnhandled,
  IpDiscardInspectionAbsorb,
  IpDiscardDontFragmentMtuExceeded,
  IpDiscardBufferLengthExceeded,
  IpDiscardAddressResolutionTimeout,
  IpDiscardAddressResolutionFailure,
  IpDiscardIpsecFailure,
  IpDiscardExtensionHeadersFailure,
  IpDiscardAllocationFailure,
  IpDiscardIpsnpiClientDrop,
  IpDiscardUnsupportedOffload,
  IpDiscardRoutingFailure,
  IpDiscardAncillaryDataFailure,
  IpDiscardRawDataFailure,
  IpDiscardSessionStateFailure,
  IpDiscardIpsnpiAllocationFailure,
  IpDiscardIpsnpiModifiedButNotForwarded,
  IpDiscardIpsnpiNoNextHop,
  IpDiscardIpsnpiNoCompartment,
  IpDiscardIpsnpiNoInterface,
  IpDiscardIpsnpiNoSubInterface,
  IpDiscardIpsnpiInterfaceDisabled,
  IpDiscardIpsnpiSegmentationFailed,
  IpDiscardIpsnpiNoEthernetHeader,
  IpDiscardIpsnpiUnexpectedFragment,
  IpDiscardIpsnpiUnsupportedInterfaceType,
  IpDiscardIpsnpiInvalidLsoInfo,
  IpDiscardIpsnpiInvalidUsoInfo,
  IpDiscardInternalError,
  IpDiscardAdministrativelyConfigured,
  IpDiscardBadOption,
  IpDiscardLoopbackDisallowed,
  IpDiscardSmallerScope,
  IpDiscardQueueFull,
  IpDiscardInterfaceDisabled,
  IpDiscardNlClientDiscard,
  IpDiscardIpsnpiUroSegmentSizeExceedsMtu,
  IpDiscardSwUsoFailure,
  IpDiscardMax
} IP_DISCARD_REASON, *PIP_DISCARD_REASON;
```

### 定数

| - |
| --- |
| `IpDiscardBadSourceAddress`送信パケットの送信元アドレスは、マルチキャスト アドレス、ブロードキャスト アドレス、または埋め込み IPv4 ループバックまたは指定されていないアドレスを含む IPv6 アドレスです。 |
| `IpDiscardNotLocallyDestined`受信したパケットの宛先アドレスがシステムに存在せず、適切な転送インターフェイスが存在しません。 |
| `IpDiscardProtocolUnreachable`受信したパケットのトランスポート プロトコル ハンドラーがないか、トランスポート プロトコル ハンドラーがパケットの処理を拒否しました。 |
| `IpDiscardPortUnreachable`受信したパケットの宛先ポートでパケットを受信しているアプリケーションはありません。 |
| `IpDiscardBadLength`受信パケット内で指定された長さフィールドは、パケットの長さと矛盾しています。 |
| `IpDiscardMalformedHeader`受信したパケットには、認識された拡張ヘッダーまたはコンテンツが無効なオプションが含まれています。 |
| `IpDiscardNoRoute`受信したパケットは、システムのルーティング テーブルにその宛先へのルートが含まれていないため、宛先アドレスに転送できません。 |
| `IpDiscardBeyondScope`パケットの受信および送信ネットワーク インターフェイスには、パケットのゾーン レベルに対して異なるゾーン インデックスがあるため、受信したパケットを転送できません。 |
| `IpDiscardInspectionDrop`セキュリティ チェックまたはプロトコルコンプライアンスの問題が失敗したため、検査中にパケットが破棄されました。 |
| `IpDiscardTooManyDecapsulations`受信したパケットは、カプセル化解除が多すぎるため、宛先アドレスに転送できません。 |
| `IpDiscardAdministrativelyProhibited`パケットの送信または受信を禁止する管理ポリシーにより、パケットが破棄されました。 |
| `IpDiscardBadChecksum`チェックサムが正しくなかったため、パケットが破棄され、データ破損の可能性が示されました。 |
| `IpDiscardFirstFragmentIncomplete`パケットの最初のフラグメントが不完全で、パケット全体が破棄されました。 |
| `IpDiscardHeaderNotContiguous`パケットのヘッダーがメモリ内で連続していなかったため、破棄されました。 |
| `IpDiscardHeaderNotAligned`パケット ヘッダーが正しく配置されていないため、書式設定の問題が原因で破棄されました。 |
| `IpDiscardReceivePathMax`受信パスで許容される最大長を超えたため、パケットは破棄されました。 |
| `IpDiscardHopLimitExceeded`受信したパケットのホップ制限または有効期間の制限を超えました。 |
| `IpDiscardAddressUnreachable`送信先が存在しないか、パケットがその宛先に送信できないので、送信パケットをパケットの宛先アドレスに送信することはできません。 |
| `IpDiscardRscPacket`送信パケットは受信側合体 (RSC) パケットであるため送信できません。 |
| `IpDiscardSourceViolation`送信元アドレスの検証チェックに違反したため、パケットは破棄されました。 |
| `IpDiscardForwardPathMax`パケットが転送の最大パス長を超え、破棄されました。 |
| `IpDiscardArbitrationUnhandled`パケットは、処理されなかった仲裁を必要とするため、破棄されました。 |
| `IpDiscardInspectionAbsorb`WFP がパケットの所有権を取得したため、送信パケットを送信できません。 |
| `IpDiscardDontFragmentMtuExceeded`パケットは MTU サイズを超え、フラグメント化しないビットが設定されているため、破棄されました。 |
| `IpDiscardBufferLengthExceeded`パケットはバッファー長の制限を超えたため破棄されました。 |
| `IpDiscardAddressResolutionTimeout`アドレス解決のタイムアウトが原因でパケットが破棄されました。 |
| `IpDiscardAddressResolutionFailure`アドレス解決に失敗したため、パケットが破棄されました。 |
| `IpDiscardIpsecFailure`IPsec 処理エラーが原因でパケットが破棄されました。 |
| `IpDiscardExtensionHeadersFailure`IPv6 拡張ヘッダーの処理に関連するエラーが原因でパケットが破棄されました。 |
| `IpDiscardAllocationFailure`必要なリソースの割り当てに失敗したため、パケットが破棄されました。 |
| `IpDiscardIpsnpiClientDrop`不特定の理由により、パケットが IPSNPI クライアントによって破棄されました。 |
| `IpDiscardUnsupportedOffload`サポートされていないオフロード操作が必要なため、パケットは破棄されました。 |
| `IpDiscardRoutingFailure`ルーティングで障害が発生したため、パケットが破棄されました。 |
| `IpDiscardAncillaryDataFailure`補助的なデータ処理に関連する障害が原因でパケットが破棄されました。 |
| `IpDiscardRawDataFailure`生データの処理に失敗したため、パケットが破棄されました。 |
| `IpDiscardSessionStateFailure`セッション状態管理に関連するエラーが原因でパケットが破棄されました。 |
| `IpDiscardIpsnpiAllocationFailure`IPSNPI サブシステム内の割り当てエラーが原因でパケットが破棄されました。 |
| `IpDiscardIpsnpiModifiedButNotForwarded`パケットは IPSNPI によって変更されましたが転送されず、破棄されます。 |
| `IpDiscardIpsnpiNoNextHop`IPSNPI サブシステムで次ホップを決定できなかったため、パケットは破棄されました。 |
| `IpDiscardIpsnpiNoCompartment`IPSNPI サブシステムにコンパートメントがないため、パケットが破棄されました。 |
| `IpDiscardIpsnpiNoInterface`IPSNPI サブシステムにインターフェイスが見つからなかったため、パケットは破棄されました。 |
| `IpDiscardIpsnpiNoSubInterface`IPSNPI サブシステムにサブインターフェイスがないため、パケットが破棄されました。 |
| `IpDiscardIpsnpiInterfaceDisabled`IPSNPI サブシステム内のインターフェイスが無効になっているため、パケットが破棄されました。 |
| `IpDiscardIpsnpiSegmentationFailed`IPSNPI サブシステム内のセグメント化に失敗したため、パケットが破棄されました。 |
| `IpDiscardIpsnpiNoEthernetHeader`IPSNPI サブシステムにイーサネット ヘッダーがないため、パケットは破棄されました。 |
| `IpDiscardIpsnpiUnexpectedFragment`パケットは、IPSNPI サブシステム内の予期しないフラグメントであったため、破棄されました。 |
| `IpDiscardIpsnpiUnsupportedInterfaceType`IPSNPI サブシステムでサポートされていないインターフェイスの種類が原因でパケットが破棄されました。 |
| `IpDiscardIpsnpiInvalidLsoInfo`IPSNPI サブシステム内の LSO (Large Send Offload) 情報が無効なため、パケットが破棄されました。 |
| `IpDiscardIpsnpiInvalidUsoInfo`IPSNPI サブシステム内の無効な UDP セグメント化オフロード (USO) 情報が原因でパケットが破棄されました。 |
| `IpDiscardInternalError`システム内で内部エラーが発生したため、パケットが破棄されました。 |
| `IpDiscardAdministrativelyConfigured`処理を妨げる管理構成が原因でパケットが破棄されました。 |
| `IpDiscardBadOption`パケットは、不適切なオプションまたは処理できないオプションが含まれているため、破棄されました。 |
| `IpDiscardLoopbackDisallowed`パケットは、その種類または宛先に対してループバックが許可されていないため、破棄されました。 |
| `IpDiscardSmallerScope`パケットは、正常な配信に必要なスコープよりも小さかったため、破棄されました。 |
| `IpDiscardQueueFull`処理キューがいっぱいになったため、パケットは破棄されました。 |
| `IpDiscardInterfaceDisabled`到着したインターフェイスが無効になっているため、パケットは破棄されました。 |
| `IpDiscardNlClientDiscard`不特定の理由により、Netlink クライアントによってパケットが破棄されました。 |
| `IpDiscardIpsnpiUroSegmentSizeExceedsMtu`UDP RSC オフロード (URO) のセグメント サイズが IPSNPI サブシステムの MTU を超えたため、パケットが破棄されました。 |
| `IpDiscardSwUsoFailure`UDP セグメント化オフロード (USO) エラーが原因でパケットが破棄されました。 |
| `IpDiscardMax`列挙の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nf-fwpsu-fwps_is_l2_metadata_field_present"} -->
## FWPS_IS_L2_METADATA_FIELD_PRESENT - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwps_is_l2_metadata_field_present
- Summary: TBD

TBD

### 構文

```cpp
void FWPS_IS_L2_METADATA_FIELD_PRESENT(
  metadataValues,
  l2MetadataField
);
```

### パラメーター

`metadataValues`

TBD

`l2MetadataField`

TBD

### 戻り値

なし

### 必要条件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nf-fwpsu-fwps_is_metadata_field_present"} -->
## FWPS_IS_METADATA_FIELD_PRESENT - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwps_is_metadata_field_present
- Summary: TBD

TBD

### 構文

```cpp
void FWPS_IS_METADATA_FIELD_PRESENT(
  metadataValues,
  metadataField
);
```

### パラメーター

`metadataValues`

TBD

`metadataField`

TBD

### 戻り値

なし

### 必要条件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointcreateenumhandle0"} -->
## FwpsAleEndpointCreateEnumHandle0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointcreateenumhandle0
- Summary: 他のアプリケーション レイヤー強制 (ALE) エンドポイント関数と共に使用してエンドポイント データを列挙できるハンドルを作成します。

他のアプリケーション レイヤー強制 (ALE) エンドポイント関数と共に使用してエンドポイント データを列挙できるハンドルを作成します。

注

**FwpsAleEndpointCreateEnumHandle0** は、 **FwpsAleEndpointCreateEnumHandle** の特定のバージョンです。 詳しくは、 [WFP のバージョンに依存しない名前と、特定のバージョンの Windows を対象とする方法に関するページ](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows)をご覧ください。

### 構文

```cpp
DWORD FwpsAleEndpointCreateEnumHandle0(
  HANDLE                                 engineHandle,
  const FWPS_ALE_ENDPOINT_ENUM_TEMPLATE0 *enumTemplate,
  HANDLE                                 *enumHandle
);
```

### パラメーター

`engineHandle`

フィルター エンジンとの開いているセッションのハンドル。 このハンドルは、 **FwpmEngineOpen0** を呼び出してセッションを開いたときに取得されます。

`enumTemplate`

エンドポイント列挙結果を絞り込むためのパラメーターを含む [FWPS_ALE_ENDPOINT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_ale_endpoint_enum_template0) 構造体へのポインター。

`enumHandle`

新しく作成された列挙ハンドル。

### 戻り値

**FwpsAleEndpointCreateEnumHandle0** 関数は、次の NTSTATUS コードのいずれかを返します。

| リターン コード | Description |
| --- | --- |
| STATUS\_SUCCESS | 関数は成功しました。 |
| その他の状態コード | エラーが発生しました。 |

### 注釈

**FwpsAleEndpointCreateEnumHandle0** を呼び出して取得したハンドルを使用した後、引き出し線ドライバーは [FwpsAleEndpointDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointdestroyenumhandle0) を呼び出すことによって、ハンドルに関連付けられているシステム リソースを解放する必要があります。

### Requirements

| Requirement | 価値 |
| --- | --- |
| **Header** | fwpsu.h |
| **Library** | fwpuclnt.lib |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointdestroyenumhandle0"} -->
## FwpsAleEndpointDestroyEnumHandle0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointdestroyenumhandle0
- Summary: FwpsAleEndpointCreateEnumHandle0 を呼び出して作成されたエンドポイント列挙ハンドルを破棄します。

[FwpsAleEndpointCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointcreateenumhandle0) を呼び出して作成されたエンドポイント列挙ハンドルを破棄します。

注

**FwpsAleEndpointDestroyEnumHandle0** は **、FwpsAleEndpointDestroyEnumHandle** の特定のバージョンです。 詳しくは、 [WFP のバージョンに依存しない名前と、特定のバージョンの Windows を対象とする方法に関するページ](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows)をご覧ください。

### 構文

```cpp
DWORD FwpsAleEndpointDestroyEnumHandle0(
  HANDLE engineHandle,
  HANDLE enumHandle
);
```

### パラメーター

`engineHandle`

フィルター エンジンとの開いているセッションのハンドル。 このハンドルは、 **FwpmEngineOpen0** を呼び出してセッションを開いたときに取得されます。

`enumHandle`

[FwpsAleEndpointCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointcreateenumhandle0) の以前の呼び出しによって作成された列挙ハンドル。

### Requirements

| Requirement | 価値 |
| --- | --- |
| **Header** | fwpsu.h |
| **Library** | fwpuclnt.lib |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointenum0"} -->
## FwpsAleEndpointEnum0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointenum0
- Summary: アプリケーション レイヤー強制 (ALE) エンドポイントを列挙します。

アプリケーション レイヤー強制 (ALE) エンドポイントを列挙します。

注

**FwpsAleEndpointEnum0** は、 **FwpsAleEndpointEnum** の特定のバージョンです。 詳しくは、 [WFP のバージョンに依存しない名前と、特定のバージョンの Windows を対象とする方法に関するページ](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows)をご覧ください。

### 構文

```cpp
DWORD FwpsAleEndpointEnum0(
  HANDLE                        engineHandle,
  HANDLE                        enumHandle,
  UINT32                        numEntriesRequested,
  FWPS_ALE_ENDPOINT_PROPERTIES0 ***entries,
  UINT32                        *numEntriesReturned
);
```

### パラメーター

`engineHandle`

フィルター エンジンとの開いているセッションのハンドル。 このハンドルは、 **FwpmEngineOpen0** を呼び出してセッションを開いたときに取得されます。

`enumHandle`

[FwpsAleEndpointCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointcreateenumhandle0) の以前の呼び出しによって作成された列挙ハンドル。

`numEntriesRequested`

返されるエンドポイント プロパティ エントリの最大数。 列挙されたエントリの実際の数は *numEntriesReturned* で返されます。 実際の数は、要求された数よりも少ないエンドポイントが存在する場合にのみ、要求された数より小さくなります。

`entries`

構造体ポインターの配列へのポインター [FWPS_ALE_ENDPOINT_PROPERTIES0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_ale_endpoint_properties0) 。 各構造体には、単一のエンドポイントのプロパティが含まれています。 配列には、 *numEntriesReturned* で返される値と同じ数の要素が含まれています。

`numEntriesReturned`

返された場合、 *エントリ*によって指されるエンドポイント プロパティ構造体の配列内の要素の数。

### Requirements

| Requirement | 価値 |
| --- | --- |
| **Header** | fwpsu.h |
| **Library** | fwpuclnt.lib |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointgetbyid0"} -->
## FwpsAleEndpointGetById0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointgetbyid0
- Summary: アプリケーション レイヤー強制 (ALE) エンドポイントに関する情報を取得します。

アプリケーション レイヤー強制 (ALE) エンドポイントに関する情報を取得します。

注

**FwpsAleEndpointGetById0** は、 **FwpsAleEndpointGetById** の特定のバージョンです。 詳しくは、 [WFP のバージョンに依存しない名前と、特定のバージョンの Windows を対象とする方法に関するページ](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows)をご覧ください。

### 構文

```cpp
DWORD FwpsAleEndpointGetById0(
  HANDLE                        engineHandle,
  UINT64                        endpointId,
  FWPS_ALE_ENDPOINT_PROPERTIES0 **properties
);
```

### パラメーター

`engineHandle`

フィルター エンジンとの開いているセッションのハンドル。 このハンドルは、 **FwpmEngineOpen0** を呼び出してセッションを開いたときに取得されます。

`endpointId`

一意のエンドポイント識別子。

`properties`

エンドポイントのプロパティを含む [FWPS_ALE_ENDPOINT_PROPERTIES0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_ale_endpoint_properties0) 構造体へのポインター。

### Requirements

| Requirement | 価値 |
| --- | --- |
| **Header** | fwpsu.h |
| **Library** | fwpuclnt.lib |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointgetsecurityinfo0"} -->
## FwpsAleEndpointGetSecurityInfo0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointgetsecurityinfo0
- Summary: アプリケーション 層強制 (ALE) エンドポイント列挙セッションに関するセキュリティ情報を取得します。

アプリケーション 層強制 (ALE) エンドポイント列挙セッションに関するセキュリティ情報を取得します。

注

**FwpsAleEndpointGetSecurityInfo0** は、 **FwpsAleEndpointGetSecurityInfo** の特定のバージョンです。 詳しくは、 [WFP のバージョンに依存しない名前と、特定のバージョンの Windows を対象とする方法に関するページ](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows)をご覧ください。

### 構文

```cpp
DWORD FwpsAleEndpointGetSecurityInfo0(
  HANDLE               engineHandle,
  SECURITY_INFORMATION securityInfo,
  PSID                 *sidOwner,
  PSID                 *sidGroup,
  PACL                 *dacl,
  PACL                 *sacl,
  PSECURITY_DESCRIPTOR *securityDescriptor
);
```

### パラメーター

`engineHandle`

フィルター エンジンとの開いているセッションのハンドル。 このハンドルは、FwpmEngineOpen0 を呼び出してセッションを開いたときに取得されます。

`securityInfo`

セキュリティ情報フラグのセット。 詳細については、インストール可能なファイル システム ドライバーのドキュメントのSECURITY\_INFORMATIONの説明を参照してください。

`sidOwner`

セキュリティ所有者のセキュリティ識別子。

`sidGroup`

セキュリティ グループのセキュリティ識別子。

`dacl`

随意アクセス制御リスト。

`sacl`

システム アクセス制御リスト。

`securityDescriptor`

セキュリティ記述子の構造。

### 戻り値

**FwpsAleEndpointGetSecurityInfo0** 関数は、次の NTSTATUS コードのいずれかを返します。

| リターン コード | Description |
| --- | --- |
| STATUS\_SUCCESS | 関数は成功しました。 |
| その他の状態コード | エラーが発生しました。 |

### Requirements

| Requirement | 価値 |
| --- | --- |
| **Header** | fwpsu.h |
| **Library** | fwpuclnt.lib |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointsetsecurityinfo0"} -->
## FwpsAleEndpointSetSecurityInfo0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointsetsecurityinfo0
- Summary: アプリケーション層強制 (ALE) エンドポイント列挙セッションに関するセキュリティ情報を設定します。

アプリケーション層強制 (ALE) エンドポイント列挙セッションに関するセキュリティ情報を設定します。

注

**FwpsAleEndpointSetSecurityInfo0** は、 **FwpsAleEndpointSetSecurityInfo** の特定のバージョンです。 詳しくは、 [WFP のバージョンに依存しない名前と、特定のバージョンの Windows を対象とする方法に関するページ](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows)をご覧ください。

### 構文

```cpp
DWORD FwpsAleEndpointSetSecurityInfo0(
  HANDLE               engineHandle,
  SECURITY_INFORMATION securityInfo,
  const SID            *sidOwner,
  const SID            *sidGroup,
  const ACL            *dacl,
  const ACL            *sacl
);
```

### パラメーター

`engineHandle`

フィルター エンジンとの開いているセッションのハンドル。 このハンドルは、 **FwpmEngineOpen0** を呼び出してセッションを開いたときに取得されます。

`securityInfo`

セキュリティ情報フラグのセット。 詳細については、インストール可能なファイル システム ドライバーのドキュメントの **SECURITY\_INFORMATION** の説明を参照してください。

`sidOwner`

セキュリティ所有者のセキュリティ識別子。

`sidGroup`

セキュリティ グループのセキュリティ識別子。

`dacl`

随意アクセス制御リスト。

`sacl`

システム アクセス制御リスト。

### Requirements

| Requirement | 価値 |
| --- | --- |
| **Header** | fwpsu.h |
| **Library** | fwpuclnt.lib |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nf-fwpsu-fwpsopentoken0"} -->
## FwpsOpenToken0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsopentoken0
- Summary: アクセス トークンを開きます。

アクセス トークンを開きます。

注

**FwpsOpenToken0** は、 **FwpsOpenToken** の特定のバージョンです。 詳しくは、 [WFP のバージョンに依存しない名前と、特定のバージョンの Windows を対象とする方法に関するページ](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows)をご覧ください。

### 構文

```cpp
DWORD FwpsOpenToken0(
  HANDLE engineHandle,
  LUID   modifiedId,
  DWORD  desiredAccess,
  HANDLE *accessToken
);
```

### パラメーター

`engineHandle`

フィルター エンジンへの開いているセッションのハンドル。 コールアウト ドライバーは、FwpmEngineOpen0 関数を呼び出して、フィルター エンジンへのセッションを開きます。

`modifiedId`

トークンが変更されるたびに変更される LUID を指定します。 アプリケーションでは、セキュリティ コンテキストが最後に使用されてから変更されたかどうかをテストするために、この値を使用できます。

`desiredAccess`

ACCESS\_MASKアクセス トークンへの要求されたアクセスの種類を指定する構造体です。 これらの要求されたアクセスの種類は、トークンの随意アクセス制御リスト (DACL) と比較して、許可または拒否されるアクセスを決定します。

`accessToken`

新しく開かれたアクセス トークンへのハンドルを受け取る呼び出し元によって割り当てられた変数へのポインター。

### 戻り値

**FwpsOpenToken0** 関数は、次の NTSTATUS コードのいずれかを返します。

| リターン コード | Description |
| --- | --- |
| STATUS\_SUCCESS | アクセス トークンが正常に開かれました。 |
| その他の状態コード | エラーが発生しました。 |

### Requirements

| Requirement | 価値 |
| --- | --- |
| **Header** | fwpsu.h |
| **Library** | fwpuclnt.lib |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/ns-fwpsu-fwps_incoming_metadata_values0"} -->
## FWPS_INCOMING_METADATA_VALUES0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ns-fwpsu-fwps_incoming_metadata_values0
- Summary: フィルター エンジンが吹き出しの classifyFn 吹き出し関数に渡すメタデータ値を定義します。

フィルター エンジンが吹き出しの **classifyFn** 吹き出し関数に渡すメタデータ値を定義します。

注意

**FWPS\_INCOMING\_METADATA\_VALUES0** は、特定のバージョンの **FWPS\_INCOMING\_METADATA\_VALUES**です。 詳細については、「 [WFP のバージョンに依存しない名前」と「特定のバージョンの Windows を対象とする](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows)」を参照してください。

### 構文

```cpp
typedef struct FWPS_INCOMING_METADATA_VALUES0_ {
  UINT32                          currentMetadataValues;
  UINT32                          flags;
  UINT64                          reserved;
  FWPS_DISCARD_METADATA0          discardMetadata;
  UINT64                          flowHandle;
  UINT32                          ipHeaderSize;
  UINT32                          transportHeaderSize;
  FWP_BYTE_BLOB                   *processPath;
  UINT64                          token;
  UINT64                          processId;
  UINT32                          sourceInterfaceIndex;
  UINT32                          destinationInterfaceIndex;
  ULONG                           compartmentId;
  FWPS_INBOUND_FRAGMENT_METADATA0 fragmentMetadata;
  ULONG                           pathMtu;
  HANDLE                          completionHandle;
  UINT64                          transportEndpointHandle;
  SCOPE_ID                        remoteScopeId;
  WSACMSGHDR                      *controlData;
  ULONG                           controlDataLength;
  FWP_DIRECTION                   packetDirection;
  PVOID                           headerIncludeHeader;
  ULONG                           headerIncludeHeaderLength;
  IP_ADDRESS_PREFIX               destinationPrefix;
  UINT16                          frameLength;
  UINT64                          parentEndpointHandle;
  UINT32                          icmpIdAndSequence;
  DWORD                           localRedirectTargetPID;
  SOCKADDR                        *originalDestination;
  HANDLE                          redirectRecords;
  UINT32                          currentL2MetadataValues;
  UINT32                          l2Flags;
  UINT32                          ethernetMacHeaderSize;
  UINT32                          wiFiOperationMode;
  HANDLE                          vSwitchPacketContext;
  PVOID                           subProcessTag;
  UINT64                          reserved1;
} FWPS_INCOMING_METADATA_VALUES0;
```

### メンバー

`currentMetadataValues`

構造体に設定されるメタデータ値を指定する[メタデータ フィールド識別子](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/metadata-field-identifiers)の組み合わせのビットごとの OR を含む **UINT32** 値。

`flags`

フィルター エンジンによって内部的に使用されます。 吹き出しドライバーは、このメンバーを無視する必要があります。

`reserved`

システムで使用するために予約されています。 吹き出しドライバーは、このメンバーを無視する必要があります。

`discardMetadata`

データ [が](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_discard_metadata0) 破棄された理由を説明するFWPS\_DISCARD\_METADATA0構造体。 このメンバーには、FWPS\_METADATA\_FIELD\_DISCARD\_REASON **フラグが***currentMetadataValues* メンバーに設定されている場合にのみ、有効なデータが含まれます。

`flowHandle`

データ フローのハンドル。 このメンバーには、FWPS\_METADATA\_FIELD\_FLOW\_HANDLE **フラグが***currentMetadataValues* メンバーに設定されている場合にのみ、有効なデータが含まれます。

`ipHeaderSize`

IP ヘッダーのオフセット (バイト単位)。

受信パスでは、 *ipHeaderSize* は *transportHeaderSize* メンバーと組み合わせて使用する場合、データ オフセットの場所から IP ヘッダーの先頭に退避するバイト数を指定します。

次の受信 ICMP エラー 層では、 *ipHeaderSize* だけで、データ オフセットから IP ヘッダーの先頭に退避する合計バイト数を指定します。

FWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V4

FWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V6

FWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V4\_DISCARD

FWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V6\_DISCARD

送信パスで、 *ipHeaderSize* が 0 より大きい場合は、データ オフセットの場所から IP ヘッダーの末尾に進むバイト数を指定します。

このメンバーは、次のレイヤーの送信パスには適用されません。

FWPS\_LAYER\_DATAGRAM\_DATA\_V4

FWPS\_LAYER\_DATAGRAM\_DATA\_V6

FWPS\_LAYER\_DATAGRAM\_DATA\_V4\_DISCARD

FWPS\_LAYER\_DATAGRAM\_DATA\_V6\_DISCARD

このメンバーには、FWPS\_METADATA\_FIELD\_IP\_HEADER\_SIZE **フラグが***currentMetadataValues* メンバーに設定されている場合にのみ、有効なデータが含まれます。

`transportHeaderSize`

トランスポート ヘッダーのオフセットまたはサイズ (バイト単位)。

受信パスでは、 *transportHeaderSize* は、データ オフセットの場所からトランスポート ヘッダーの末尾に退避するバイト数を指定します。

次の受信 ICMP エラー 層で、 *transportHeaderSize* は ICMP ヘッダーのサイズを指定します。

FWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V4

FWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V6

FWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V4\_DISCARD

FWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V6\_DISCARD

送信パスでは、 *transportHeaderSize* は、データ オフセットの場所からトランスポート ヘッダーの末尾に進むバイト数を指定します。

このメンバーには、FWPS\_METADATA\_FIELD\_TRANSPORT\_HEADER\_SIZE **フラグが***currentMetadataValues* メンバーに設定されている場合にのみ、有効なデータが含まれます。

`processPath`

エンドポイント [を所有](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob) するプロセスへの完全なパスを含むFWP\_BYTE\_BLOB構造体へのポインター。 このメンバーには、FWPS\_METADATA\_FIELD\_PROCESS\_PATH **フラグが***currentMetadataValues* メンバーに設定されている場合にのみ、有効なデータが含まれます。

`token`

ユーザーのアクセス許可を検証するために使用されるトークンのハンドル。 このメンバーには、FWPS\_METADATA\_FIELD\_TOKEN **フラグが***currentMetadataValues* メンバーに設定されている場合にのみ、有効なデータが含まれます。

`processId`

エンドポイントを所有するプロセスのプロセス ID。 このメンバーには、 **FWPS\_METADATA\_FIELD\_PROCESS\_ID** フラグが *currentMetadataValues* メンバーに設定されている場合にのみ、有効なデータが含まれます。

`sourceInterfaceIndex`

受信パケットが受信されたネットワーク インターフェイスのインデックス。 このメンバーには、FWPS\_METADATA\_FIELD\_SOURCE\_INTERFACE\_INDEX **フラグが***currentMetadataValues* メンバーに設定されている場合にのみ、有効なデータが含まれます。

`destinationInterfaceIndex`

送信パケットが送信されるネットワーク インターフェイスのインデックス。 このメンバーには、FWPS\_METADATA\_FIELD\_DESTINATION\_INTERFACE\_INDEX **フラグが***currentMetadataValues* メンバーに設定されている場合にのみ、有効なデータが含まれます。

`compartmentId`

パケットが受信されたか、または送信されているルーティング コンパートメントの識別子。 変更されたパケットは、元のパケットに示されているのと同じルーティング コンパートメントに挿入し直す必要があります。 このメンバーには、FWPS\_METADATA\_FIELD\_COMPARTMENT\_ID **フラグが***currentMetadataValues* メンバーに設定されている場合にのみ、有効なデータが含まれます。

`fragmentMetadata`

受信したパケット フラグメントのフラグメント データを記述する [FWPS_INBOUND_FRAGMENT_METADATA0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_inbound_fragment_metadata0) 構造体。 このメンバーには、FWPS\_METADATA\_FIELD\_FRAGMENT\_DATA **フラグが***currentMetadataValues* メンバーに設定されている場合にのみ、有効なデータが含まれます。

`pathMtu`

送信パケットのパス最大伝送単位 (パス MTU)。 この値は、ネットワークが断片化なしで送信できる最大の物理パケット サイズ (バイト単位) を示します。このメンバーには、*currentMetadataValues* メンバーに **FWPS\_METADATA\_FIELD\_PATH\_MTU** フラグが設定されている場合にのみ有効なデータが含まれます。

`completionHandle`

現在のフィルター処理操作を実行するために必要な完了ハンドル。 このメンバーには、 **FWPS\_METADATA\_FIELD\_COMPLETION\_HANDLE** フラグが *currentMetadataValues* メンバーに設定されている場合にのみ、有効なデータが含まれます。

`transportEndpointHandle`

送信トランスポート層に挿入されるパケットの末尾を示すエンドポイント ハンドル。 このメンバーには、FWPS\_METADATA\_FIELD\_TRANSPORT\_ENDPOINT\_HANDLE **フラグが***currentMetadataValues* メンバーに設定されている場合にのみ、有効なデータが含まれます。

`remoteScopeId`

送信トランスポート層の挿入で使用されるリモート スコープ識別子。 このメンバーには、FWPS\_METADATA\_FIELD\_REMOTE\_SCOPE\_ID **フラグが***currentMetadataValues* メンバーに設定されている場合にのみ、有効なデータが含まれます。

`controlData`

省略可能なソケット コントロール データ オブジェクト。 このメンバーには、FWPS\_METADATA\_FIELD\_TRANSPORT\_CONTROL\_DATA **フラグが***currentMetadataValues* メンバーに設定されている場合にのみ、有効なデータが含まれます。 **WSACMSGHDR** タイプの詳細については、[CMSGHDR](https://learn.microsoft.com/ja-jp/windows/win32/api/ws2def/ns-ws2def-wsacmsghdr) を参照してください。

`controlDataLength`

*controlData* メンバーの長さ (バイト単位)。

`packetDirection`

**FWP\_DIRECTION**のいずれかの定数値で指定されたネットワーク トラフィック (受信または送信) の方向。 このメンバーは、再認証分類操作中に、アプリケーション層強制 (ALE) 接続または受信/受け入れレイヤーで設定されます。 詳細については、「解説」を参照してください。

このメンバーには、FWPS\_METADATA\_FIELD\_PACKET\_DIRECTION **フラグが***currentMetadataValues* メンバーに設定されている場合にのみ、有効なデータが含まれます。

`headerIncludeHeader`

パケットが生ソケットから送信された場合の IP ヘッダーへのポインター。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でのみ使用できます。

`headerIncludeHeaderLength`

*headerIncludeHeader* が指す IP ヘッダーの長さ (バイト単位)。

Windows Server 2008、Windows Vista SP1、およびそれ以降のバージョンの Windows でのみ使用できます。

`destinationPrefix`

宛先プレフィックス。

Windows 7 以降のバージョンの Windows でのみ使用できます。

`frameLength`

フレームの長さ。

Windows 7 以降のバージョンの Windows でのみ使用できます。

`parentEndpointHandle`

エンドポイントの親のハンドル。

Windows 7 以降のバージョンの Windows でのみ使用できます。

`icmpIdAndSequence`

ICMP 識別子とシーケンス。

Windows 7 以降のバージョンの Windows でのみ使用できます。

`localRedirectTargetPID`

リダイレクトされた接続を担当するプロセスの PID。

Windows 7 以降のバージョンの Windows でのみ使用できます。

`originalDestination`

リダイレクトされた接続の元の宛先。

Windows 7 以降のバージョンの Windows でのみ使用できます。

`redirectRecords`

リダイレクト状態を取得するために **FwpsQueryConnectionRedirectState0** 関数に渡すことができるリダイレクト レコード ハンドル。

Windows 8 以降のバージョンの Windows でのみ使用できます。

`currentL2MetadataValues`

設定するレイヤー 2 の値を指定するフラグを含むビットマスク。 1 つ以上の値をビットごとの OR と組み合わせることができます。

Windows 8 以降のバージョンの Windows でのみ使用できます。

| 値 | 意味 |
| --- | --- |
| FWPS\_L2\_METADATA\_FIELD\_ETHERNET\_MAC\_HEADER\_SIZE | ethernetMacHeaderSize メンバーの値は、MAC ヘッダーのサイズを示します。 |
| FWPS\_L2\_METADATA\_FIELD\_WIFI\_OPERATION\_MODE | wiFiOperationMode メンバーの値は、現在の Native 802.11 操作モードを示します。 |
| FWPS\_L2\_METADATA\_FIELD\_VSWITCH\_SOURCE\_PORT\_ID | vSwitchSourcePortId メンバーの値は、仮想スイッチのソース ポートの識別子を示します。 |
| FWPS\_L2\_METADATA\_FIELD\_VSWITCH\_SOURCE\_NIC\_INDEX | vSwitchSourceNicIndex メンバーの値は、仮想スイッチ上のソース NIC のインデックスを示します。 |
| FWPS\_L2\_METADATA\_FIELD\_VSWITCH\_PACKET\_CONTEXT | vSwitchPacketContext メンバーの値は、仮想スイッチ パケット コンテキストへの HANDLE を示します。 |
| FWPS\_L2\_METADATA\_FIELD\_VSWITCH\_DESTINATION\_PORT\_ID | vSwitchDestinationPortId メンバーの値は、仮想スイッチの宛先ポートの識別子を示します。 |

`l2Flags`

ビットごとの OR と組み合わせることができるレイヤー 2 フラグを含むビットマスク。

Windows 8 以降のバージョンの Windows でのみ使用できます。

| 値 | 意味 |
| --- | --- |
| FWPS\_L2\_INCOMING\_FLAG\_IS\_RAW\_IPV4\_FRAMING | 生の IP4 フレーミングを示します。 |
| FWPS\_L2\_INCOMING\_FLAG\_IS\_RAW\_IPV6\_FRAMING | 生の IP6 フレーミングを示します。 |
| FWPS\_L2\_INCOMING\_FLAG\_RECLASSIFY\_MULTI\_DESTINATION | このフラグは、イングレス時に 1 回見られた NBL が複数の NBL に分散され、それぞれが異なる VM 宛てであり、このディストリビューションの最初の NBL がコールアウト ドライバーに既に示されていることを示します。分散グループの最初の NBL には、このフラグは設定されません。 グループの後続のすべての NBL には、このフラグが設定されます。挿入する目的で、コールアウト ドライバーは NBL を複製し、元のパケットをブロックして吸収し、最初の表示のFWPS\_RIGHT\_ACTION\_WRITE フラグをクリアする必要があります。 次に、複製を変更し、イングレス パスに挿入します。後続のすべての表示では、元のパケットをブロックして吸収し、複製のFWPS\_RIGHT\_ACTION\_WRITE フラグをクリアする必要があります。 挿入された複製がイングレスから出ると、再配布され、すべての兆候がFWPS\_PACKET\_INJECTED\_BY\_SELFまたはFWPS\_PACKET\_PREVIOUSLY\_INJECTED\_BY\_SELFのインジェクション状態になります。Windows 8 以降のバージョンの Windows でのみ使用できます。 |

`ethernetMacHeaderSize`

**FWPS\_L2\_METADATA\_FIELD\_802\_3\_MAC\_HEADER\_SIZE** フラグが設定されている場合の MAC ヘッダーのサイズ (バイト単位)。 このフラグは、受信 802.3 レイヤーにのみ設定されます。

Windows 8 以降のバージョンの Windows でのみ使用できます。

`wiFiOperationMode`

**FWPS\_L2\_METADATA\_FIELD\_802\_11\_OPERATION\_MODE** フラグが設定されている場合の現在の Native 802.11 操作モード。 詳細については、「 **DOT11\_CURRENT\_OPERATION\_MODE**」を参照してください。

Windows 8 以降のバージョンの Windows でのみ使用できます。

`vSwitchPacketContext`

仮想スイッチ パケット コンテキストへのハンドル。

Windows 8 以降のバージョンの Windows でのみ使用できます。

`subProcessTag`

予約済み。

`reserved1`

予約済み。

### 注釈

フィルター エンジンは、吹き出しの **classifyFn** 吹き出し関数に**FWPS\_INCOMING\_METADATA\_VALUES0**構造体へのポインターを渡します。 構造体に含まれるメタデータ値はフィルター エンジンによって処理されませんが、追加情報を提供するために吹き出しの **classifyFn** 吹き出し関数に提供されます。

吹き出しドライバーは、次のマクロを使用して、特定のメタデータ値が **FWPS\_INCOMING\_METADATA\_VALUES0** 構造体に存在するかどうかをテストできます。

```cpp
FWPS_IS_METADATA_FIELD_PRESENT(metadataValues, metadataField)
```

**FWPS\_METADATA\_FIELD\_PACKET\_DIRECTION**メタデータ値が**FWPS\_INCOMING\_METADATA\_VALUES0**構造体に存在する場合、*packetDirection* メンバーは、再認証の分類操作中にパケットが受信または送信されたかどうかを指定します。 それ以外の場合、 **FWPS\_METADATA\_FIELD\_PACKET\_DIRECTION** メタデータ値は存在しません。

吹き出しドライバーは、パケットを検査するときに、次のガイドラインに従う必要があります。

- ALE 接続または受信/受け入れレイヤーでは、*packetDirection* がFWP\_DIRECTION\_OUTBOUNDに設定され、**FWPS\_METADATA\_FIELD\_PACKET\_DIRECTION** **メタデータ値**が存在する場合、コールアウト ドライバーはパケットに有効な IP ヘッダーが含まれていると想定しないでください。
- ALE 接続レイヤーで、 **FWPS\_METADATA\_FIELD\_PACKET\_DIRECTION** メタデータ値が存在しない場合、引き出しドライバーはパケットの方向 **をFWP\_DIRECTION\_OUTBOUND**と想定する必要があります。
- ALE 受信/受け入れ層で、FWPS\_METADATA\_FIELD\_PACKET\_DIRECTIONメタデータ値が存在しない場合、引き出しドライバーはパケットの方向 **をFWP\_DIRECTION\_INBOUND**と想定する必要があります。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes"} -->
## Fwptypes.h ヘッダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes

このヘッダーは、複数のテクノロジで使用されます。 詳細については、次を参照してください。

- [ネットワーク ドライバー、Windows Vista 以降](https://learn.microsoft.com/ja-jp/windows/win32/api/_netvista/)
- [Windows フィルタリング プラットフォーム](https://learn.microsoft.com/ja-jp/windows/win32/api/_fwp/)

fwptypes.h には、次のプログラミング インターフェイスが含まれています。

### 構造

| - |
| --- |
| [FWP_BYTE_ARRAY16](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array16)正確に 16 バイトの配列を格納します。 |
| [FWP_BYTE_ARRAY6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array6)正確に 6 バイトの配列を格納します。 予約済み。 |
| [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob)可変バイト数を含む配列を格納します。 |
| [FWP_CONDITION_VALUE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_condition_value0)フィルターの一致をテストするときにフィルター条件で使用される値を格納します。 |
| [FWP_RANGE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_range0)値の範囲を指定します。 |
| [FWP_TOKEN_INFORMATION](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_token_information)FWP\_TOKEN\_INFORMATION構造体は、ユーザー モード分類に使用されるセキュリティ識別子のセットを定義します。 |
| [FWP_V4_ADDR_AND_MASK](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_v4_addr_and_mask)ホスト順に IPv4 アドレスとマスクを指定します。 |
| [FWP_V6_ADDR_AND_MASK](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_v6_addr_and_mask)IPv6 アドレスとマスクを指定します。 |
| [FWP_VALUE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_value0)さまざまなデータ型のいずれかを指定できるデータ値を定義します。 |
| [FWPM_DISPLAY_DATA0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwpm_display_data0)オプションのフレンドリ名と、オブジェクトの説明 (省略可能) を格納します。 |
| [IPSEC_VIRTUAL_IF_TUNNEL_INFO0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-ipsec_virtual_if_tunnel_info0)仮想インターフェイス トンネリングに固有の情報を格納するために使用されます。 |

### 列挙

| - |
| --- |
| [FWP_AF](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_af)FWP\_AF列挙型。 |
| [FWP_CLASSIFY_OPTION_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_classify_option_type)FWP\_CLASSIFY\_OPTION\_TYPE列挙型は、実行時の分類時に吹き出しと shim によって使用されます。FWP\_CLASSIFY\_OPTION\_TYPEは、ユニキャスト、マルチキャスト、および疎ソース マッピング状態のタイムアウト オプションを指定し、送信マルチキャストおよびブロードキャスト トラフィックに対する状態作成のブロックまたはアクセス許可を有効にします。 |
| [FWP_DATA_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_data_type)FWP\_VALUE0またはFWP\_CONDITION\_VALUE0structureに格納できるデータ型。 |
| [FWP_DIRECTION](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_direction)ネットワーク トラフィックの方向。 |
| [FWP_ETHER_ENCAP_METHOD](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_ether_encap_method)イーサネット II および SNAP トラフィックをカプセル化する方法を指定します。 予約済み。 |
| [FWP_FILTER_ENUM_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_filter_enum_type)フィルター列挙条件の解釈方法を指定します。 |
| [FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_ip_version)IP バージョンを指定します。 (FWP\_IP\_VERSION) |
| [FWP_MATCH_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_match_type)フィルター条件で使用できる一致の種類が異なります。 |
| [FWP_NETWORK_CONNECTION_POLICY_SETTING_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_network_connection_policy_setting_type)TBD |
| [FWP_VSWITCH_NETWORK_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_vswitch_network_type)vSwitch のネットワークの種類を指定します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ne-fwptypes-fwp_af"} -->
## FWP_AF (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_af
- Summary: FWP_AF列挙型。

**FWP\_AF**列挙型は、アドレス ファミリを指定します。

### 構文

```cpp
typedef enum FWP_NE_FAMILY_ {
  FWP_AF_INET,
  FWP_AF_INET6,
  FWP_AF_ETHER,
  FWP_AF_NONE
} FWP_AF;
```

### 定数

| - |
| --- |
| `FWP_AF_INET`アドレスを IPv4 アドレスとして指定します。 |
| `FWP_AF_INET6`アドレスを IPv6 アドレスとして指定します。 |
| `FWP_AF_ETHER`予約済み。 |
| `FWP_AF_NONE`アドレス ファミリがまだ識別されていない場合に使用されるプレースホルダー値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ne-fwptypes-fwp_classify_option_type"} -->
## FWP_CLASSIFY_OPTION_TYPE (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_classify_option_type
- Summary: FWP_CLASSIFY_OPTION_TYPE列挙型は、実行時の分類時に吹き出しと shim によって使用されます。FWP_CLASSIFY_OPTION_TYPEは、ユニキャスト、マルチキャスト、および疎ソース マッピング状態のタイムアウト オプションを指定し、送信マルチキャストおよびブロードキャスト トラフィックに対する状態作成のブロックまたはアクセス許可を有効にします。

**FWP\_CLASSIFY\_OPTION\_TYPE**列挙型は、実行時の分類時に吹き出しと shim によって使用されます。

**FWP\_CLASSIFY\_OPTION\_TYPE** は、ユニキャスト、マルチキャスト、および疎ソース マッピング状態のタイムアウト オプションを指定し、送信マルチキャストおよびブロードキャスト トラフィックに対する状態作成のブロックまたはアクセス許可を有効にします。

### 構文

```cpp
typedef enum FWP_CLASSIFY_OPTION_TYPE_ {
  FWP_CLASSIFY_OPTION_MULTICAST_STATE = 0,
  FWP_CLASSIFY_OPTION_LOOSE_SOURCE_MAPPING,
  FWP_CLASSIFY_OPTION_UNICAST_LIFETIME,
  FWP_CLASSIFY_OPTION_MCAST_BCAST_LIFETIME,
  FWP_CLASSIFY_OPTION_SECURE_SOCKET_SECURITY_FLAGS,
  FWP_CLASSIFY_OPTION_SECURE_SOCKET_AUTHIP_MM_POLICY_KEY,
  FWP_CLASSIFY_OPTION_SECURE_SOCKET_AUTHIP_QM_POLICY_KEY,
  FWP_CLASSIFY_OPTION_LOCAL_ONLY_MAPPING,
  FWP_CLASSIFY_OPTION_MAX
} FWP_CLASSIFY_OPTION_TYPE;
```

### 定数

| - |
| --- |
| `FWP_CLASSIFY_OPTION_MULTICAST_STATE`値: *0*送信トラフィックのマルチキャスト条件を指定します。 使用可能な値については [、「FWPM_CLASSIFY_OPTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_classify_option0) 」を参照してください。 |
| `FWP_CLASSIFY_OPTION_LOOSE_SOURCE_MAPPING`吹き出しフィルターのソース マッピング条件を指定します。 使用可能な値については [、「FWPM_CLASSIFY_OPTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_classify_option0) 」を参照してください。 ルーズ ソース マッピングを使用すると、リモート ピアからのユニキャスト応答は、ソース アドレス全体ではなく、ポート番号のみに一致します。 |
| `FWP_CLASSIFY_OPTION_UNICAST_LIFETIME`ユニキャスト状態の有効期間を秒単位で指定します。 |
| `FWP_CLASSIFY_OPTION_MCAST_BCAST_LIFETIME`マルチキャスト/ブロードキャスト状態の有効期間を秒単位で指定します。 |
| `FWP_CLASSIFY_OPTION_SECURE_SOCKET_SECURITY_FLAGS`引き出し線がエンドポイントでセキュリティで保護されたソケット設定を設定できることを指定します。 このようなフラグは、全体的なセキュリティ レベルを上げることのみが許可されます。 使用できる値は、 *Mstcpip.h* ヘッダー ファイルで定義されています。<br><br>| 値 | 意味 |<br>| --- | --- |<br>| SOCKET\_SETTINGS\_GUARANTEE\_ENCRYPTION 0x00000001 | トラフィックの暗号化が保証されていることを示します。 既定のポリシーで暗号化を使用しない保護方法が優先される場合は、このフラグを設定する必要があります。 このフラグが設定されていて、何らかの理由で暗号化できない場合、パケットは送信されず、接続は確立されません。 |<br>| SOCKET\_SETTINGS\_ALLOW\_INSECURE 0x00000002 | クリア テキスト接続が許可されることを示します。 このフラグが設定されている場合、送信されたパケットの一部または全部がクリア テキストで送信されます。特に、ピアとのセキュリティをネゴシエートできなかった場合です。**メモ** このフラグが設定されていない場合、セキュリティ ネゴシエーションが失敗した場合でも、パケットがクリア テキストで送信されないことが保証されます。 |<br><br>**メモ** Windows 7、Windows Server 2008 R2 以降でのみ使用できます。 |
| --- |
| `FWP_CLASSIFY_OPTION_SECURE_SOCKET_AUTHIP_MM_POLICY_KEY`引き出し線で、接続に使用する特定のメイン モード (MM) ポリシーを指定できるようにします。 **メモ** Windows 7、Windows Server 2008 R2 以降でのみ使用できます。 |
| `FWP_CLASSIFY_OPTION_SECURE_SOCKET_AUTHIP_QM_POLICY_KEY`コールアウトで、接続に使用する特定のクイック モード (QM) ポリシーを指定できます。 **メモ** Windows 7、Windows Server 2008 R2 以降でのみ使用できます。 |
| `FWP_CLASSIFY_OPTION_LOCAL_ONLY_MAPPING` |
| `FWP_CLASSIFY_OPTION_MAX`テスト目的の最大値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ne-fwptypes-fwp_data_type"} -->
## FWP_DATA_TYPE (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_data_type
- Summary: FWP_VALUE0またはFWP_CONDITION_VALUE0structureに格納できるデータ型。

[FWP_VALUE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_value0)または[FWP_CONDITION_VALUE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_condition_value0)構造体。

### 構文

```cpp
typedef enum FWP_DATA_TYPE_ {
  FWP_EMPTY = 0,
  FWP_UINT8,
  FWP_UINT16,
  FWP_UINT32,
  FWP_UINT64,
  FWP_INT8,
  FWP_INT16,
  FWP_INT32,
  FWP_INT64,
  FWP_FLOAT,
  FWP_DOUBLE,
  FWP_BYTE_ARRAY16_TYPE,
  FWP_BYTE_BLOB_TYPE,
  FWP_SID,
  FWP_SECURITY_DESCRIPTOR_TYPE,
  FWP_TOKEN_INFORMATION_TYPE,
  FWP_TOKEN_ACCESS_INFORMATION_TYPE,
  FWP_UNICODE_STRING_TYPE,
  FWP_BYTE_ARRAY6_TYPE,
  FWP_SINGLE_DATA_TYPE_MAX = 0xff,
  FWP_V4_ADDR_MASK,
  FWP_V6_ADDR_MASK,
  FWP_RANGE_TYPE,
  FWP_DATA_TYPE_MAX
} FWP_DATA_TYPE;
```

### 定数

| - |
| --- |
| `FWP_EMPTY`値: *0*データがないことを示します。 |
| `FWP_UINT8`符号なし 8 ビット整数値を示します。 |
| `FWP_UINT16`符号なし 16 ビット整数値を示します。 |
| `FWP_UINT32`符号なし 32 ビット整数値を示します。 |
| `FWP_UINT64`符号なし 64 ビット整数値を示します。 |
| `FWP_INT8`符号付き 8 ビット整数値を示します。 |
| `FWP_INT16`符号付き 16 ビット整数値を示します。 |
| `FWP_INT32`符号付き 32 ビット整数値を示します。 |
| `FWP_INT64`符号付き 64 ビット整数値を示します。 |
| `FWP_FLOAT`単精度浮動小数点値へのポインターを示します。 |
| `FWP_DOUBLE`倍精度浮動小数点値へのポインターを示します。 |
| `FWP_BYTE_ARRAY16_TYPE`[FWP_BYTE_ARRAY16](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_array16)構造体へのポインターを示します。 |
| `FWP_BYTE_BLOB_TYPE`[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob)構造体へのポインターを示します。 |
| `FWP_SID`SID へのポインターを示します。 |
| `FWP_SECURITY_DESCRIPTOR_TYPE`セキュリティ記述子を記述する [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob) 構造体へのポインターを示します。 |
| `FWP_TOKEN_INFORMATION_TYPE`トークン情報を記述する [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob) 構造体へのポインターを示します。 |
| `FWP_TOKEN_ACCESS_INFORMATION_TYPE`トークン アクセス情報を記述する [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob) 構造体へのポインターを示します。 |
| `FWP_UNICODE_STRING_TYPE`null で終わる Unicode 文字列へのポインターを示します。 |
| `FWP_BYTE_ARRAY6_TYPE`予約済み。 |
| `FWP_SINGLE_DATA_TYPE_MAX`値: *0xff*将来利用するために予約されています。 |
| `FWP_V4_ADDR_MASK`[FWP_V4_ADDR_AND_MASK](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_v4_addr_and_mask)構造体へのポインターを示します。 |
| `FWP_V6_ADDR_MASK`[FWP_V6_ADDR_AND_MASK](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_v6_addr_and_mask)構造体へのポインターを示します。 |
| `FWP_RANGE_TYPE`[FWP_RANGE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_range0)構造体へのポインターを示します。 |
| `FWP_DATA_TYPE_MAX`テスト目的の最大値。 |

### 注釈

構造体ごとにすべてのデータ型が有効なわけではありません。許可されるを決定するには、各構造体のタグ付き共用体を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ne-fwptypes-fwp_direction"} -->
## FWP_DIRECTION (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_direction
- Summary: ネットワーク トラフィックの方向。

**FWP\_DIRECTION**列挙型は、ネットワーク トラフィックの方向を指定します。

### 構文

```cpp
typedef enum FWP_DIRECTION_ {
  FWP_DIRECTION_OUTBOUND = 0,
  FWP_DIRECTION_INBOUND,
  FWP_DIRECTION_MAX
} FWP_DIRECTION;
```

### 定数

| - |
| --- |
| `FWP_DIRECTION_OUTBOUND`値: *0*送信トラフィックを指定します。 |
| `FWP_DIRECTION_INBOUND`受信トラフィックを指定します。 |
| `FWP_DIRECTION_MAX`テスト目的の最大値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ne-fwptypes-fwp_ether_encap_method"} -->
## FWP_ETHER_ENCAP_METHOD (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_ether_encap_method
- Summary: イーサネット II および SNAP トラフィックをカプセル化する方法を指定します。 予約済み。

**FWP\_ETHER\_ENCAP\_METHOD**列挙型は、イーサネット II および SNAP トラフィックをカプセル化する方法を指定します。 予約済み。

### 構文

```cpp
typedef enum FWP_ETHER_ENCAP_METHOD_ {
  FWP_ETHER_ENCAP_METHOD_ETHER_V2 = 0,
  FWP_ETHER_ENCAP_METHOD_SNAP = 1,
  FWP_ETHER_ENCAP_METHOD_SNAP_W_OUI_ZERO = 3
} FWP_ETHER_ENCAP_METHOD;
```

### 定数

| - |
| --- |
| `FWP_ETHER_ENCAP_METHOD_ETHER_V2`値: *0*イーサネット V2 カプセル化を指定します。 |
| `FWP_ETHER_ENCAP_METHOD_SNAP`値: *1*不明な組織固有識別子 (OUI) とサービス アクセス ポイント (SAP) プレフィックスを使用して、サブネット アクセス プロトコル (SNAP) カプセル化を指定します。 |
| `FWP_ETHER_ENCAP_METHOD_SNAP_W_OUI_ZERO`値: *3*認識された OUI と SAP プレフィックス 03.AA を使用して SNAP カプセル化を指定します。AA.00.00.00 + Ethertype。 |

### 注釈

この列挙は予約されています。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ne-fwptypes-fwp_filter_enum_type"} -->
## FWP_FILTER_ENUM_TYPE (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_filter_enum_type
- Summary: フィルター列挙型の条件を解釈する方法を指定します。

**FWP\_FILTER\_ENUM\_TYPE**列挙型は、フィルター列挙型の条件を解釈する方法を指定します。

### 構文

```cpp
typedef enum FWP_FILTER_ENUM_TYPE_ {
  FWP_FILTER_ENUM_FULLY_CONTAINED = 0,
  FWP_FILTER_ENUM_OVERLAPPING,
  FWP_FILTER_ENUM_TYPE_MAX
} FWP_FILTER_ENUM_TYPE;
```

### 定数

| - |
| --- |
| `FWP_FILTER_ENUM_FULLY_CONTAINED`値: *0*列挙条件を完全に含むフィルターのみを返します。 |
| `FWP_FILTER_ENUM_OVERLAPPING`列挙条件を完全に含むフィルターを含む、列挙型条件と重複するフィルターを返します。 |
| `FWP_FILTER_ENUM_TYPE_MAX`テスト目的の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ne-fwptypes-fwp_ip_version"} -->
## FWP_IP_VERSION (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_ip_version
- Summary: IP バージョンを指定します。 (FWP_IP_VERSION)

**FWP\_IP\_VERSION**列挙型は、IP バージョンを指定します。

### 構文

```cpp
typedef enum FWP_IP_VERSION_ {
  FWP_IP_VERSION_V4 = 0,
  FWP_IP_VERSION_V6,
  FWP_IP_VERSION_NONE,
  FWP_IP_VERSION_MAX
} FWP_IP_VERSION;
```

### 定数

| - |
| --- |
| `FWP_IP_VERSION_V4`値: *0*IPv4 を指定します。 |
| `FWP_IP_VERSION_V6`IPv6 を指定します。 |
| `FWP_IP_VERSION_NONE`予約済み。 |
| `FWP_IP_VERSION_MAX`テスト目的の最大値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ne-fwptypes-fwp_match_type"} -->
## FWP_MATCH_TYPE (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_match_type
- Summary: フィルター条件で使用できる一致の種類が異なります。

**FWP\_MATCH\_TYPE**列挙型は、フィルター条件で許可されるさまざまな一致の種類を指定します。

### 構文

```cpp
typedef enum FWP_MATCH_TYPE_ {
  FWP_MATCH_EQUAL = 0,
  FWP_MATCH_GREATER,
  FWP_MATCH_LESS,
  FWP_MATCH_GREATER_OR_EQUAL,
  FWP_MATCH_LESS_OR_EQUAL,
  FWP_MATCH_RANGE,
  FWP_MATCH_FLAGS_ALL_SET,
  FWP_MATCH_FLAGS_ANY_SET,
  FWP_MATCH_FLAGS_NONE_SET,
  FWP_MATCH_EQUAL_CASE_INSENSITIVE,
  FWP_MATCH_NOT_EQUAL,
  FWP_MATCH_PREFIX,
  FWP_MATCH_NOT_PREFIX,
  FWP_MATCH_TYPE_MAX
} FWP_MATCH_TYPE;
```

### 定数

| - |
| --- |
| `FWP_MATCH_EQUAL`値: *0*値が条件値と等しいかどうかをテストします。 すべてのデータ型で **FWP\_MATCH\_EQUAL**がサポートされます。 |
| `FWP_MATCH_GREATER`値が条件値より大きいかどうかをテストします。並べ替え可能なデータ型のみが **FWP\_MATCH\_GREATER**をサポートします。 並べ替え可能なデータ型は、すべての整数型、FWP\_BYTE\_ARRAY16\_TYPE、FWP\_BYTE\_BLOB\_TYPE、およびFWP\_UNICODE\_STRING\_TYPEで構成されます。 |
| `FWP_MATCH_LESS`値が条件値より小さいかどうかをテストします。並べ替え可能なデータ型のみが **FWP\_MATCH\_LESS**をサポートします。 |
| `FWP_MATCH_GREATER_OR_EQUAL`値が条件値以上かどうかをテストします。並べ替え可能なデータ型のみが **FWP\_MATCH\_GREATER\_OR\_EQUAL**をサポートします。 |
| `FWP_MATCH_LESS_OR_EQUAL`値が条件値以下かどうかをテストします。並べ替え可能なデータ型のみが **FWP\_MATCH\_LESS\_OR\_EQUAL**をサポートします。 |
| `FWP_MATCH_RANGE`値が指定された条件値の範囲内にあるかどうかをテストします。並べ替え可能なデータ型のみが **FWP\_MATCH\_RANGE**をサポートします。 |
| `FWP_MATCH_FLAGS_ALL_SET`すべてのフラグが設定されているかどうかをテストします。**FWP\_MATCH\_FLAGS\_ALL\_SET**をサポートするのは、符号なし整数データ型のみです。 |
| `FWP_MATCH_FLAGS_ANY_SET`フラグが設定されているかどうかをテストします。**FWP\_MATCH\_FLAGS\_ANY\_SET**をサポートするのは、符号なし整数データ型のみです。 |
| `FWP_MATCH_FLAGS_NONE_SET`フラグが設定されていないかどうかをテストします。**FWP\_MATCH\_FLAGS\_NONE\_SET**をサポートするのは、符号なし整数データ型のみです。 |
| `FWP_MATCH_EQUAL_CASE_INSENSITIVE`値が条件値と等しいかどうかをテストします。 このテストでは、大文字と小文字が区別されません。FWP\_UNICODE\_STRING\_TYPE データ型のみが **FWP\_MATCH\_EQUAL\_CASE\_INSENSITIVE**をサポートします。 |
| `FWP_MATCH_NOT_EQUAL`値が条件値と等しくないかどうかをテストします。並べ替え可能なデータ型のみが **FWP\_MATCH\_NOT\_EQUAL**をサポートします。**メモ** Windows 7 および Windows Server 2008 R2 でのみ使用できます。 |
| `FWP_MATCH_PREFIX`*このフラグには誤解を招く名前があります。* 値が条件値 (プレフィックスではなくサフィックス) で **終わる** かどうかをテストします。型FWP\_BYTE\_BLOB\_TYPE(文字列が含まれている場合)、この一致型FWP\_UNICODE\_STRING\_TYPEサポートされます。 |
| `FWP_MATCH_NOT_PREFIX`*このフラグには誤解を招く名前があります。* 値が条件値で **終** わらないかどうかをテストします。つまり、プレフィックスではなくサフィックスをチェックします。型FWP\_BYTE\_BLOB\_TYPE(文字列が含まれている場合)、この一致型FWP\_UNICODE\_STRING\_TYPEサポートされます。 |
| `FWP_MATCH_TYPE_MAX`テスト目的の最大値。 新しい SDK を使用して再コンパイルすると変更される可能性があるため、コードではこの値に依存しないでください。 |

### 解説

一般に、値データ型とフィルター条件データ型は同じである必要があります。 基本フィルター エンジン (BFE) では、データ変換は実行されません。 たとえば、FWP\_UINT32値をFWP\_UINT16値と比較することはできません。

この規則の例外は次のとおりです。

- IPv4 アドレスを含むFWP\_UINT32 フィールドは、FWP\_V4\_ADDR\_MASK値と比較できます。
- IPv6 アドレスを含むFWP\_BYTE\_ARRAY16\_TYPE フィールドは、FWP\_V6\_ADDR\_MASK値と比較できます。
- FWP\_TOKEN\_INFORMATION\_TYPE フィールドは、フィルターを追加するときにFWP\_SECURITY\_DESCRIPTOR\_TYPE値と比較できます。
- FWP\_TOKEN\_ACCESS\_INFORMATION\_TYPE フィールドは、フィルターを追加するときにFWP\_SECURITY\_DESCRIPTOR\_TYPE値と比較できます。
- FWP\_TOKEN\_INFORMATION\_TYPE フィールドは、列挙時にFWP\_SID値と比較できます。
- FWP\_TOKEN\_ACCESS\_INFORMATION\_TYPE フィールドは、列挙時にFWP\_SID値と比較できます。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **ヘッダー** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ne-fwptypes-fwp_network_connection_policy_setting_type"} -->
## FWP_NETWORK_CONNECTION_POLICY_SETTING_TYPE - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_network_connection_policy_setting_type
- Summary: TBD

TBD

### 構文

```cpp
typedef enum FWP_NETWORK_CONNECTION_POLICY_SETTING_TYPE_ {
  FWP_NETWORK_CONNECTION_POLICY_SOURCE_ADDRESS,
  FWP_NETWORK_CONNECTION_POLICY_NEXT_HOP_INTERFACE,
  FWP_NETWORK_CONNECTION_POLICY_NEXT_HOP,
  FWP_NETWORK_CONNECTION_POLICY_MAX
} FWP_NETWORK_CONNECTION_POLICY_SETTING_TYPE;
```

### 定数

| - |
| --- |
| `FWP_NETWORK_CONNECTION_POLICY_SOURCE_ADDRESS`TBD |
| `FWP_NETWORK_CONNECTION_POLICY_NEXT_HOP_INTERFACE`TBD |
| `FWP_NETWORK_CONNECTION_POLICY_NEXT_HOP`TBD |
| `FWP_NETWORK_CONNECTION_POLICY_MAX`TBD |

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ne-fwptypes-fwp_vswitch_network_type"} -->
## FWP_VSWITCH_NETWORK_TYPE (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_vswitch_network_type
- Summary: vSwitch のネットワークの種類を指定します。

**FWP\_VSWITCH\_NETWORK\_TYPE**列挙は、vSwitch のネットワークの種類を指定します。

### 構文

```cpp
typedef enum FWP_VSWITCH_NETWORK_TYPE_ {
  FWP_VSWITCH_NETWORK_TYPE_UNKNOWN = 0,
  FWP_VSWITCH_NETWORK_TYPE_PRIVATE,
  FWP_VSWITCH_NETWORK_TYPE_INTERNAL,
  FWP_VSWITCH_NETWORK_TYPE_EXTERNAL
} FWP_VSWITCH_NETWORK_TYPE;
```

### 定数

| - |
| --- |
| `FWP_VSWITCH_NETWORK_TYPE_UNKNOWN`値: *0*不明なネットワークの種類を指定します。 |
| `FWP_VSWITCH_NETWORK_TYPE_PRIVATE`プライベート ネットワークを指定します。 |
| `FWP_VSWITCH_NETWORK_TYPE_INTERNAL`内部ネットワークを指定します。 |
| `FWP_VSWITCH_NETWORK_TYPE_EXTERNAL`外部ネットワークを指定します。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array16"} -->
## FWP_BYTE_ARRAY16 (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array16
- Summary: 正確に 16 バイトの配列を格納します。

**FWP\_BYTE\_ARRAY16**構造体には、正確に 16 バイトの配列が格納されます。

### 構文

```cpp
typedef struct FWP_BYTE_ARRAY16_ {
  UINT8 byteArray16[16];
} FWP_BYTE_ARRAY16;
```

### メンバー

`byteArray16[16]`

16 バイトの配列。

### 注釈

このデータ型は、IPv6 アドレスに役立ちます。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array6"} -->
## FWP_BYTE_ARRAY6 (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array6
- Summary: 正確に 6 バイトの配列を格納します。 予約済み。

**FWP\_BYTE\_ARRAY6**構造体には、正確に 6 バイトの配列が格納されます。 予約済み。

### 構文

```cpp
typedef struct FWP_BYTE_ARRAY6_ {
  UINT8 byteArray6[6];
} FWP_BYTE_ARRAY6;
```

### メンバー

`byteArray6[6]`

6 バイトの配列。

### 解説

この構造体は予約されています。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob"} -->
## FWP_BYTE_BLOB (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob
- Summary: 可変バイト数を含む配列を格納します。

**FWP\_BYTE\_BLOB**構造体には、可変バイト数を含む配列が格納されます。

### 構文

```cpp
typedef struct FWP_BYTE_BLOB_ {
  UINT32 size;
  UINT8  *data;
} FWP_BYTE_BLOB;
```

### メンバー

`size`

配列内のバイト数。

`data`

配列へのポインター。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ns-fwptypes-fwp_condition_value0"} -->
## FWP_CONDITION_VALUE0 (fwptypes.h)  - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_condition_value0
- Summary: フィルターの一致をテストするときにフィルター条件で使用される値を格納します。

**FWP\_CONDITION\_VALUE0**構造体には、フィルターの一致をテストするときにフィルター条件で使用される値が含まれています。

### 構文

```cpp
typedef struct FWP_CONDITION_VALUE0_ {
  FWP_DATA_TYPE type;
  union {
    UINT8                 uint8;
    UINT16                uint16;
    UINT32                uint32;
    UINT64                *uint64;
    INT8                  int8;
    INT16                 int16;
    INT32                 int32;
    INT64                 *int64;
    float                 float32;
    double                *double64;
    FWP_BYTE_ARRAY16      *byteArray16;
    FWP_BYTE_BLOB         *byteBlob;
    SID                   *sid;
    FWP_BYTE_BLOB         *sd;
    FWP_TOKEN_INFORMATION *tokenInformation;
    FWP_BYTE_BLOB         *tokenAccessInformation;
    LPWSTR                unicodeString;
    FWP_BYTE_ARRAY6       *byteArray6;
    FWP_V4_ADDR_AND_MASK  *v4AddrMask;
    FWP_V6_ADDR_AND_MASK  *v6AddrMask;
    FWP_RANGE0            *rangeValue;
  };
} FWP_CONDITION_VALUE0;
```

### メンバー

`type`

条件値のデータ型を指定します。

詳細については、「 [FWP_DATA_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_data_type) 」を参照してください。

`uint8`

**型**がFWP\_UINT8されている場合に使用できます。

符号なし 8 ビット整数。

`uint16`

**type** がFWP\_UINT16されている場合に使用できます。

符号なし 16 ビット整数。

`uint32`

**型**がFWP\_UINT32されている場合に使用できます。

符号なし 32 ビット整数。

`uint64`

**型**がFWP\_UINT64場合に使用できます。

符号なし 64 ビット整数へのポインター。

注意

この値を null にすることはできません。

`int8`

**型**がFWP\_INT8されている場合に使用できます。

符号付き 8 ビット整数。

`int16`

**型**がFWP\_INT16場合に使用できます。

符号付き 16 ビット整数。

`int32`

**型**がFWP\_INT32されている場合に使用できます。

符号付き 32 ビット整数。

`int64`

**型**がFWP\_INT64されている場合に使用できます。

符号付き 64 ビット整数へのポインター。

注意

この値を null にすることはできません。

`float32`

**型**がFWP\_FLOAT場合に使用できます。

単精度浮動小数点数値。

`double64`

**型**がFWP\_DOUBLEされている場合に使用できます。

倍精度浮動小数点値を指すポインターです。

注意

この値を null にすることはできません。

`byteArray16`

**型**がFWP\_BYTE\_ARRAY16\_TYPEされている場合に使用できます。

[FWP_BYTE_ARRAY16](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array16)構造体へのポインター。

注意

この値を null にすることはできません。

`byteBlob`

**型**がFWP\_BYTE\_BLOB\_TYPEされている場合に使用できます。

[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob)構造体へのポインター。

注意

[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob) 構造体を null にすることはできません。

`sid`

**型**がFWP\_SIDされている場合に使用できます。

セキュリティ識別子 (SID) 構造体へのポインター。

注意

このセキュリティ識別子は null にすることはできません。

`sd`

**型**がFWP\_SECURITY\_DESCRIPTOR\_TYPEされている場合に使用できます。

[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob)構造体に含まれるセキュリティ記述子へのポインター。

注意

 フィルター条件で使用する場合、セキュリティ記述子を null にすることはできません。 さらに、自己相対形式である必要があります。

`tokenInformation`

**型**がFWP\_TOKEN\_INFORMATION\_TYPEされている場合に使用できます。

[FWP_TOKEN_INFORMATION](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_token_information)構造体に含まれるトークン情報へのポインター。

`tokenAccessInformation`

**型**がFWP\_TOKEN\_ACCESS\_INFORMATION\_TYPEされている場合に使用できます。

[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob)構造体に含まれるトークン アクセス情報へのポインター。

注意

[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_blob) 構造体を null にすることはできません。

`unicodeString`

**型**がFWP\_UNICODE\_STRING\_TYPEされている場合に使用できます。

null で終わる Unicode 文字列へのポインター。

注意

この値を null にすることはできません。

`byteArray6`

**型**がFWP\_BYTE\_ARRAY6\_TYPEされている場合に使用できます。

[FWP_BYTE_ARRAY6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array6)構造体へのポインター。

注意

この値を null にすることはできません。

注意

Windows 7 および Windows Server 2008 R2 でのみ使用できます。

`v4AddrMask`

**型**がFWP\_V4\_ADDR\_MASKされている場合に使用できます。

[FWP_V4_ADDR_AND_MASK](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_v4_addr_and_mask)構造体に含まれる IPv4 アドレスへのポインター。

`v6AddrMask`

**型**がFWP\_V6\_ADDR\_MASKされている場合に使用できます。

[FWP_V6_ADDR_AND_MASK](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_v6_addr_and_mask)構造体に含まれる IPv6 アドレスへのポインター。

`rangeValue`

**型**がFWP\_RANGE\_TYPEされている場合に使用できます。

[FWP_RANGE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_range0)構造体に含まれる範囲へのポインター。

### 注釈

**FWP\_CONDITION\_VALUE0**のデータ型は、比較対象の[FWP_VALUE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_value0)のデータ型と互換性がある必要があります。 ただし、これは、データ型が必ずしも同じである必要があるという意味ではありません。 たとえば、FWP\_V4\_ADDR\_MASKは、IPv4 アドレスを含むFWP\_UINT32と比較できます。 FWP\_CONDITION\_VALUE0とFWP\_VALUE0の互換性[規則の詳細](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_match_type)については、「**FWP\_MATCH\_TYPE**」を参照してください。

**FWP\_CONDITION\_VALUE0** は、FWP\_CONDITION\_VALUEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ns-fwptypes-fwp_range0"} -->
## FWP_RANGE0 (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_range0
- Summary: 値の範囲を指定します。

**FWP\_RANGE0**構造体は、値の範囲を指定します。

### 構文

```cpp
typedef struct FWP_RANGE0_ {
  FWP_VALUE0 valueLow;
  FWP_VALUE0 valueHigh;
} FWP_RANGE0;
```

### メンバー

`valueLow`

範囲の値が小さい。

詳細については、「 [FWP_VALUE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_value0) 」を参照してください。

`valueHigh`

範囲の高い値。

詳細については、「 [FWP_VALUE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_value0) 」を参照してください。

### 解説

要素 **valueLow** と **valueHigh** は同じデータ型である必要があり、 **valueHigh** は **valueLow** 以上である必要があります。

範囲は常に包括的です。 したがって、値が **valueLow** または **valueHigh** と等しい場合は、その範囲に含まれます。

**FWP\_RANGE0** は、FWP\_RANGEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ns-fwptypes-fwp_token_information"} -->
## FWP_TOKEN_INFORMATION (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_token_information
- Summary: FWP_TOKEN_INFORMATION構造体は、ユーザー モード分類に使用される一連のセキュリティ識別子を定義します。

**FWP\_TOKEN\_INFORMATION**構造体は、ユーザー モード分類に使用される一連のセキュリティ識別子を定義します。

### 構文

```cpp
typedef struct FWP_TOKEN_INFORMATION_ {
  ULONG               sidCount;
  PSID_AND_ATTRIBUTES sids;
  ULONG               restrictedSidCount;
  PSID_AND_ATTRIBUTES restrictedSids;
} FWP_TOKEN_INFORMATION;
```

### メンバー

`sidCount`

**sids** 配列[に](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid_and_attributes)格納されているSID\_AND\_ATTRIBUTES構造体の数。

`sids`

ユーザーとグループのセキュリティ情報を含む [SID_AND_ATTRIBUTES](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid_and_attributes) 構造体の配列。

`restrictedSidCount`

**restrictedSids** 配列に格納されている[SID_AND_ATTRIBUTES](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid_and_attributes)構造体の数。

`restrictedSids`

制限付き SID のセキュリティ情報を含む [SID_AND_ATTRIBUTES](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-sid_and_attributes) 構造体の配列。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ns-fwptypes-fwp_v4_addr_and_mask"} -->
## FWP_V4_ADDR_AND_MASK (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_v4_addr_and_mask
- Summary: ホスト順に IPv4 アドレスとマスクを指定します。

**FWP\_V4\_ADDR\_AND\_MASK**構造体は、ホスト順に IPv4 アドレスとマスクを指定します。

### 構文

```cpp
typedef struct FWP_V4_ADDR_AND_MASK_ {
  UINT32 addr;
  UINT32 mask;
} FWP_V4_ADDR_AND_MASK;
```

### メンバー

`addr`

IPv4 アドレスを指定します。

`mask`

IPv4 マスクを指定します。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ns-fwptypes-fwp_v6_addr_and_mask"} -->
## FWP_V6_ADDR_AND_MASK (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_v6_addr_and_mask
- Summary: IPv6 アドレスとマスクを指定します。

**FWP\_V6\_ADDR\_AND\_MASK**構造体は、IPv6 アドレスとマスクを指定します。

### 構文

```cpp
typedef struct FWP_V6_ADDR_AND_MASK_ {
  UINT8 addr[16];
  UINT8 prefixLength;
} FWP_V6_ADDR_AND_MASK;
```

### メンバー

`addr[16]`

IPv6 アドレス **を** 含むサイズFWP\_V6\_ADDR\_SIZEバイトの配列。 **FWP\_V6\_ADDR\_SIZE** は 16 にマップされます。

`prefixLength`

IPv6 アドレスのプレフィックス長を指定する値。

### 解説

マスクは、ビット単位の幅で指定されます。 たとえば、prefixLength が 16 の場合、16 1 のマスクの後に 112 0 が続きます。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ns-fwptypes-fwp_value0"} -->
## FWP_VALUE0 (fwptypes.h)  - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_value0
- Summary: さまざまなデータ型のいずれかを指定できるデータ値を定義します。

**FWP\_VALUE0**構造体は、さまざまなデータ型の 1 つであるデータ値を定義します。

### 構文

```cpp
typedef struct FWP_VALUE0_ {
  FWP_DATA_TYPE type;
  union {
    UINT8                 uint8;
    UINT16                uint16;
    UINT32                uint32;
    UINT64                *uint64;
    INT8                  int8;
    INT16                 int16;
    INT32                 int32;
    INT64                 *int64;
    float                 float32;
    double                *double64;
    FWP_BYTE_ARRAY16      *byteArray16;
    FWP_BYTE_BLOB         *byteBlob;
    SID                   *sid;
    FWP_BYTE_BLOB         *sd;
    FWP_TOKEN_INFORMATION *tokenInformation;
    FWP_BYTE_BLOB         *tokenAccessInformation;
    LPWSTR                unicodeString;
    FWP_BYTE_ARRAY6       *byteArray6;
  };
} FWP_VALUE0;
```

### メンバー

`type`

この値のデータ型。

詳細については、「 [FWP_DATA_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_data_type) 」を参照してください。

`uint8`

case(FWP\_UINT8)

符号なし 8 ビット整数。

`uint16`

case(FWP\_UINT16)

符号なし 16 ビット整数。

`uint32`

case(FWP\_UINT32)

符号なし 32 ビット整数。

`uint64`

case(FWP\_UINT64)

符号なし 64 ビット整数へのポインター。

`int8`

case(FWP\_INT8)

符号付き 8 ビット整数。

`int16`

case(FWP\_INT16)

符号付き 16 ビット整数。

`int32`

case(FWP\_INT32)

符号付き 32 ビット整数。

`int64`

case(FWP\_INT64)

符号付き 64 ビット整数へのポインター。

`float32`

case(FWP\_FLOAT)

単精度浮動小数点数値。

`double64`

case(FWP\_DOUBLE)

倍精度浮動小数点値を指すポインターです。

`byteArray16`

case(FWP\_BYTE\_ARRAY16\_TYPE)

[FWP_BYTE_ARRAY16](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_array16)構造体へのポインター。

`byteBlob`

case(FWP\_BYTE\_BLOB\_TYPE)

[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob)構造体へのポインター。

`sid`

case(FWP\_SID)

SID へのポインター。

`sd`

case(FWP\_SECURITY\_DESCRIPTOR\_TYPE)

[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob)構造体に含まれるセキュリティ記述子へのポインター。 BLOB に含まれるデータは [、SECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-security_descriptor) 構造です。

`tokenInformation`

case(FWP\_TOKEN\_INFORMATION\_TYPE)

[FWP_TOKEN_INFORMATION](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_token_information)構造体へのポインター。

`tokenAccessInformation`

case(FWP\_TOKEN\_ACCESS\_INFORMATION\_TYPE)

[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob)構造体に含まれるトークン アクセス情報へのポインター。 BLOB に含まれるデータは [、TOKEN_ACCESS_INFORMATION](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-token_access_information) 構造です。

`unicodeString`

case(FWP\_UNICODE\_STRING\_TYPE)

null で終わる Unicode 文字列へのポインター。

`byteArray6`

case(FWP\_BYTE\_ARRAY6\_TYPE)

予約済み。

### 解説

名前のない共用体の場合は、switch\_type(FWP\_DATA\_TYPE)、switch\_is(型)。

これは、主にフィルター エンジンに受信値を指定するために使用されます。

IP アドレスがFWP\_UINT32形式で格納されている場合、または IP ポートがFWP\_UINT16形式で格納されている場合は、ネットワーク順ではなくホスト順に格納されます。

**FWP\_VALUE0** は、FWP\_VALUEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ns-fwptypes-fwpm_display_data0"} -->
## FWPM_DISPLAY_DATA0 (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwpm_display_data0
- Summary: オブジェクトのオプションのフレンドリ名と説明 (省略可能) を格納します。

**FWPM\_DISPLAY\_DATA0**構造体には、オプションのフレンドリ名と、オブジェクトの説明 (省略可能) が格納されます。

### 構文

```cpp
typedef struct FWPM_DISPLAY_DATA0_ {
  wchar_t *name;
  wchar_t *description;
} FWPM_DISPLAY_DATA0;
```

### メンバー

`name`

オプションのフレンドリ名。

`description`

省略可能な説明。

### 注釈

MUI をサポートするために、両方の文字列に間接文字列を含める場合があります。 詳細については、「 [SHLoadIndirectString](https://learn.microsoft.com/ja-jp/windows/desktop/api/shlwapi/nf-shlwapi-shloadindirectstring) 」を参照してください。

**FWPM\_DISPLAY\_DATA0** は、FWPM\_DISPLAY\_DATAの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwptypes/ns-fwptypes-ipsec_virtual_if_tunnel_info0"} -->
## IPSEC_VIRTUAL_IF_TUNNEL_INFO0 (fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-ipsec_virtual_if_tunnel_info0
- Summary: 仮想インターフェイス トンネリングに固有の情報を格納するために使用されます。

**IPSEC\_VIRTUAL\_IF\_TUNNEL\_INFO0**構造は、仮想インターフェイス トンネリングに固有の情報を格納するために使用されます。

### 構文

```cpp
typedef struct IPSEC_VIRTUAL_IF_TUNNEL_INFO0_ {
  UINT64 virtualIfTunnelId;
  UINT64 trafficSelectorId;
} IPSEC_VIRTUAL_IF_TUNNEL_INFO0;
```

### メンバー

`virtualIfTunnelId`

仮想インターフェイス トンネル状態の ID。

`trafficSelectorId`

仮想インターフェイス トンネリング トラフィック セレクターの ID。

### 解説

**IPSEC\_VIRTUAL\_IF\_TUNNEL\_INFO0**構造は、インターネット キー Exchange バージョン 2 (IKEv2) にのみ適用されます。

**IPSEC\_VIRTUAL\_IF\_TUNNEL\_INFO0** は、IPSEC\_VIRTUAL\_IF\_TUNNEL\_INFOの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | fwptypes.h (Ipsectypes.h を含む) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes"} -->
## Iketypes.h ヘッダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes

このヘッダーは、Windows フィルター プラットフォームで使用されます。 詳細については、次を参照してください。

- [Windows フィルタリング プラットフォーム](https://learn.microsoft.com/ja-jp/windows/win32/api/_fwp/)

iketypes.h には、次のプログラミング インターフェイスが含まれています。

### 構造

| - |
| --- |
| [IKEEXT_AUTHENTICATION_METHOD0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_authentication_method0)IKE/AuthIP 認証のさまざまなパラメーターを指定します。 |
| [IKEEXT_AUTHENTICATION_METHOD1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_authentication_method1)IKE/Authip 認証のさまざまなパラメーターを指定します。 (IKEEXT\_AUTHENTICATION\_METHOD1) |
| [IKEEXT_AUTHENTICATION_METHOD2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_authentication_method2)IKE/Authip 認証のさまざまなパラメーターを指定します。 (IKEEXT\_AUTHENTICATION\_METHOD2) |
| [IKEEXT_CERT_EKUS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cert_ekus0)証明書の拡張キー使用法 (EKU) プロパティに関する情報が含まれます。 |
| [IKEEXT_CERT_NAME0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cert_name0)認証方法の証明書の選択 "サブジェクト" 条件を指定します。 |
| [IKEEXT_CERT_ROOT_CONFIG0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cert_root_config0)IKE、AuthIP、または IKEv2 証明書のルート構成を格納します。 |
| [IKEEXT_CERTIFICATE_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication0)証明書を使用した認証のさまざまなパラメーターを指定するために使用されます。 (IKEEXT\_CERTIFICATE\_AUTHENTICATION0) |
| [IKEEXT_CERTIFICATE_AUTHENTICATION1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication1)証明書を使用した認証のさまざまなパラメーターを指定するために使用されます。 (IKEEXT\_CERTIFICATE\_AUTHENTICATION1) |
| [IKEEXT_CERTIFICATE_AUTHENTICATION2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication2)証明書を使用した認証のさまざまなパラメーターを指定するために使用されます。 (IKEEXT\_CERTIFICATE\_AUTHENTICATION2) |
| [IKEEXT_CERTIFICATE_CREDENTIAL0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_credential0)証明書認証に固有の資格情報を格納するために使用されます。 (IKEEXT\_CERTIFICATE\_CREDENTIAL0) |
| [IKEEXT_CERTIFICATE_CREDENTIAL1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_credential1)証明書認証に固有の資格情報を格納するために使用されます。 (IKEEXT\_CERTIFICATE\_CREDENTIAL1) |
| [IKEEXT_CERTIFICATE_CRITERIA0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_criteria0)認証方法に適用する一連の条件が含まれます。 |
| [IKEEXT_CIPHER_ALGORITHM0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cipher_algorithm0)IKE/AuthIP 暗号化アルゴリズムに関する情報を格納します。 |
| [IKEEXT_COMMON_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_common_statistics0)IKE と Authip に共通するさまざまな統計。 (IKEEXT\_COMMON\_STATISTICS0) |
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
| [IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_common_statistics0)IKE と Authip に共通するさまざまな統計。 (IKEEXT\_IP\_VERSION\_SPECIFIC\_COMMON\_STATISTICS0) |
| [IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_common_statistics1)キー モジュールに共通するさまざまな統計情報 (IKE、Authip、IKEv2)。 |
| [IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_keymodule_statistics0)キーモジュールと IP バージョンに固有のさまざまな統計。 |
| [IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_keymodule_statistics1)キー モジュール (IKE、Authip、IKEv2) と IP バージョンに固有のさまざまな統計情報。 |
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
| [IKEEXT_PROPOSAL0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_proposal0)IKE/AuthIP メイン モード提案を格納するために使用されます。 |
| [IKEEXT_RESERVED_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_reserved_authentication0)内部使用のために予約されています。 |
| [IKEEXT_SA_DETAILS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_sa_details0)IKE、AuthIP、または IKEv2 セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 |
| [IKEEXT_SA_DETAILS1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_sa_details1)IKE、AuthIP、IKEv2 セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 (IKEEXT\_SA\_DETAILS1) |
| [IKEEXT_SA_DETAILS2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_sa_details2)IKE、AuthIP、IKEv2 セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 (IKEEXT\_SA\_DETAILS2) |
| [IKEEXT_SA_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_sa_enum_template0)IKE/AuthIP セキュリティ アソシエーション (CA) を列挙するために使用される列挙テンプレートです。 |
| [IKEEXT_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_statistics0)さまざまな IKE/AuthIP 統計を格納します。 |
| [IKEEXT_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_statistics1)さまざまな IKE、AuthIP、IKEv2 統計を格納します。 |
| [IKEEXT_TRAFFIC0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_traffic0)IKE/Authip トラフィックを指定します。 |

### 列挙

| - |
| --- |
| [IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_impersonation_type)認証に Authenticated Internet Protocol (AuthIP) を使用するときに実行する偽装の種類を指定します。 |
| [IKEEXT_AUTHENTICATION_METHOD_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_method_type)インターネット キー交換 (IKE)、認証済みインターネット プロトコル (AuthIP)、または IKEv2 で使用される認証方法の種類を指定します。 |
| [IKEEXT_CERT_CONFIG_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_cert_config_type)証明書の構成の種類を示します。 |
| [IKEEXT_CERT_CRITERIA_NAME_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_cert_criteria_name_type)証明書の選択 "サブジェクト" 条件に使用できる NAME フィールドの種類を指定します。 |
| [IKEEXT_CIPHER_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_cipher_type)インターネット キー交換 (IKE) メッセージと認証済みインターネット プロトコル (AuthIP) メッセージの暗号化に使用される暗号化アルゴリズムの種類を指定します。 |
| [IKEEXT_DH_GROUP](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_dh_group)インターネット キー交換 (IKE) と認証インターネット プロトコル (AuthIP) キーの生成に使用される Diffie Hellman グループの種類を指定します。 |
| [IKEEXT_EM_SA_STATE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_em_sa_state)認証済みインターネット プロトコル (AuthIP) プロトコルの一部である拡張モード (EM) ネゴシエーション交換の状態。 |
| [IKEEXT_INTEGRITY_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_integrity_type)インターネット キー交換 (IKE) および認証済みインターネット プロトコル (AuthIP) メッセージの整合性保護に使用されるハッシュ アルゴリズムの種類を指定します。 |
| [IKEEXT_KEY_MODULE_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_key_module_type)キーモジュールの種類を指定します。 |
| [IKEEXT_MM_SA_STATE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_mm_sa_state)認証インターネット プロトコル (AuthIP) とインターネット キー交換 (IKE) プロトコルの一部であるメイン モード (MM) ネゴシエーション交換の状態。 |
| [IKEEXT_QM_SA_STATE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_qm_sa_state)認証インターネット プロトコル (AuthIP) とインターネット キー交換 (IKE) プロトコルの一部であるクイック モード (QM) ネゴシエーション交換の状態。 |
| [IKEEXT_SA_ROLE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_sa_role)インターネット キー交換 (IKE) と認証済みインターネット プロトコル (AuthIP) メイン モードまたはクイック モード ネゴシエーションのセキュリティ アソシエーション (SA) ロール。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_impersonation_type"} -->
## IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_impersonation_type
- Summary: 認証に Authenticated Internet Protocol (AuthIP) を使用するときに実行する偽装の種類を指定します。

**IKEEXT\_AUTHENTICATION\_IMPERSONATION\_TYPE**列挙型は、認証に Authenticated Internet Protocol (AuthIP) を使用するときに実行する偽装の種類を指定します。

### 構文

```cpp
typedef enum IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE_ {
  IKEEXT_IMPERSONATION_NONE = 0,
  IKEEXT_IMPERSONATION_SOCKET_PRINCIPAL,
  IKEEXT_IMPERSONATION_MAX
} IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE;
```

### 定数

| - |
| --- |
| `IKEEXT_IMPERSONATION_NONE`値: *0*偽装を指定しません。 |
| `IKEEXT_IMPERSONATION_SOCKET_PRINCIPAL`ソケット プリンシパルの偽装を指定します。 |
| `IKEEXT_IMPERSONATION_MAX`テスト目的の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_method_type"} -->
## IKEEXT_AUTHENTICATION_METHOD_TYPE (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_method_type
- Summary: インターネット キー交換 (IKE)、認証済みインターネット プロトコル (AuthIP)、または IKEv2 によって使用される認証方法の種類を指定します。

**IKEEXT\_AUTHENTICATION\_METHOD\_TYPE**列挙型は、インターネット キー交換 (IKE)、認証済みインターネット プロトコル (AuthIP)、または IKEv2 によって使用される認証方法の種類を指定します。

### 構文

```cpp
typedef enum IKEEXT_AUTHENTICATION_METHOD_TYPE_ {
  IKEEXT_PRESHARED_KEY = 0,
  IKEEXT_CERTIFICATE,
  IKEEXT_KERBEROS,
  IKEEXT_ANONYMOUS,
  IKEEXT_SSL,
  IKEEXT_NTLM_V2,
  IKEEXT_IPV6_CGA,
  IKEEXT_CERTIFICATE_ECDSA_P256,
  IKEEXT_CERTIFICATE_ECDSA_P384,
  IKEEXT_SSL_ECDSA_P256,
  IKEEXT_SSL_ECDSA_P384,
  IKEEXT_EAP,
  IKEEXT_RESERVED,
  IKEEXT_AUTHENTICATION_METHOD_TYPE_MAX
} IKEEXT_AUTHENTICATION_METHOD_TYPE;
```

### 定数

| - |
| --- |
| `IKEEXT_PRESHARED_KEY`値: *0*事前共有キーの認証方法を指定します。 IKE でのみ使用できます。 |
| `IKEEXT_CERTIFICATE`証明書の認証方法を指定します。 IKE と IKEv2 でのみ使用できます。 |
| `IKEEXT_KERBEROS`Kerberos 認証方法を指定します。 |
| `IKEEXT_ANONYMOUS`匿名認証方法を指定します。 AuthIP でのみ使用できます。 |
| `IKEEXT_SSL`Secure Sockets Layer (SSL) 認証方法を指定します。 AuthIP でのみ使用できます。 |
| `IKEEXT_NTLM_V2`Microsoft Windows NT LAN Manager (NTLM) V2 認証方法を指定します。 AuthIP でのみ使用できます。 |
| `IKEEXT_IPV6_CGA`IPv6 暗号化によって生成されたアドレス (CGA) 認証方法を指定します。 IKE でのみ使用できます。 |
| `IKEEXT_CERTIFICATE_ECDSA_P256`楕円曲線デジタル署名アルゴリズム (ECDSA) 256 証明書認証方法を指定します。 IKE と IKEv2 でのみ使用できます。**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| `IKEEXT_CERTIFICATE_ECDSA_P384`ECDSA-384 証明書の認証方法を指定します。 IKE と IKEv2 でのみ使用できます。**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| `IKEEXT_SSL_ECDSA_P256`ECDSA-256 SSL 認証方法を指定します。 AuthIP でのみ使用できます。**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| `IKEEXT_SSL_ECDSA_P384`ECDSA-384 SSL 認証方法を指定します。 AuthIP でのみ使用できます。**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| `IKEEXT_EAP`拡張認証プロトコル (EAP) 認証方法を指定します。 IKEv2 でのみ使用できます。**メモ** Windows Server 2008 R2、Windows 7 以降でのみ使用できます。 |
| `IKEEXT_RESERVED`予約済み。 使用しないでください。**メモ** Windows Server 2012、Windows 8 以降でのみ使用できます。 |
| `IKEEXT_AUTHENTICATION_METHOD_TYPE_MAX`テスト目的の最大値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ne-iketypes-ikeext_cert_config_type"} -->
## IKEEXT_CERT_CONFIG_TYPE (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_cert_config_type
- Summary: 証明書の構成の種類を示します。

**IKEEXT\_CERT\_CONFIG\_TYPE**列挙型は、証明書構成の種類を示します。

### 構文

```cpp
typedef enum IKEEXT_CERT_CONFIG_TYPE_ {
  IKEEXT_CERT_CONFIG_EXPLICIT_TRUST_LIST = 0,
  IKEEXT_CERT_CONFIG_ENTERPRISE_STORE,
  IKEEXT_CERT_CONFIG_TRUSTED_ROOT_STORE,
  IKEEXT_CERT_CONFIG_UNSPECIFIED,
  IKEEXT_CERT_CONFIG_TYPE_MAX
} IKEEXT_CERT_CONFIG_TYPE;
```

### 定数

| - |
| --- |
| `IKEEXT_CERT_CONFIG_EXPLICIT_TRUST_LIST`値: *0*明示的な信頼リストが認証に使用されます。 |
| `IKEEXT_CERT_CONFIG_ENTERPRISE_STORE`エンタープライズ ストアは、認証の信頼リストとして使用されます。 |
| `IKEEXT_CERT_CONFIG_TRUSTED_ROOT_STORE`信頼されたルート CA ストアは、認証の信頼リストとして使用されます。 |
| `IKEEXT_CERT_CONFIG_UNSPECIFIED`構成で指定された方向 (受信または送信) での証明書認証はありません。Windows 7、Windows Server 2008 R2 以降でのみ使用できます。 |
| `IKEEXT_CERT_CONFIG_TYPE_MAX`テスト目的の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ne-iketypes-ikeext_cert_criteria_name_type"} -->
## IKEEXT_CERT_CRITERIA_NAME_TYPE (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_cert_criteria_name_type
- Summary: 証明書の選択 "サブジェクト" 条件に使用できる NAME フィールドの種類を指定します。

**IKEEXT\_CERT\_CRITERIA\_NAME\_TYPE**列挙型は、証明書の選択 "サブジェクト" 条件に使用できる NAME フィールドの種類を指定します。

### 構文

```cpp
typedef enum IKEEXT_CERT_CRITERIA_NAME_TYPE_ {
  IKEEXT_CERT_CRITERIA_DNS = 0,
  IKEEXT_CERT_CRITERIA_UPN,
  IKEEXT_CERT_CRITERIA_RFC822,
  IKEEXT_CERT_CRITERIA_CN,
  IKEEXT_CERT_CRITERIA_OU,
  IKEEXT_CERT_CRITERIA_O,
  IKEEXT_CERT_CRITERIA_DC,
  IKEEXT_CERT_CRITERIA_NAME_TYPE_MAX
} IKEEXT_CERT_CRITERIA_NAME_TYPE;
```

### 定数

| - |
| --- |
| `IKEEXT_CERT_CRITERIA_DNS`値: *0*証明書のサブジェクト代替名の DNS 名。 |
| `IKEEXT_CERT_CRITERIA_UPN`証明書のサブジェクト代替名の UPN 名。 |
| `IKEEXT_CERT_CRITERIA_RFC822`証明書のサブジェクト代替名の RFC 822 名。 |
| `IKEEXT_CERT_CRITERIA_CN`証明書のサブジェクト内の CN。 |
| `IKEEXT_CERT_CRITERIA_OU`証明書のサブジェクトの OU。 |
| `IKEEXT_CERT_CRITERIA_O`証明書のサブジェクトの O。 |
| `IKEEXT_CERT_CRITERIA_DC`証明書のサブジェクトの DC。 |
| `IKEEXT_CERT_CRITERIA_NAME_TYPE_MAX`テスト目的の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ne-iketypes-ikeext_cipher_type"} -->
## IKEEXT_CIPHER_TYPE (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_cipher_type
- Summary: インターネット キー交換 (IKE) メッセージと認証済みインターネット プロトコル (AuthIP) メッセージの暗号化に使用される暗号化アルゴリズムの種類を指定します。

**IKEEXT\_CIPHER\_TYPE**列挙型は、インターネット キー交換 (IKE) メッセージと認証済みインターネット プロトコル (AuthIP) メッセージの暗号化に使用される暗号化アルゴリズムの種類を指定します。

### 構文

```cpp
typedef enum IKEEXT_CIPHER_TYPE_ {
  IKEEXT_CIPHER_DES = 0,
  IKEEXT_CIPHER_3DES,
  IKEEXT_CIPHER_AES_128,
  IKEEXT_CIPHER_AES_192,
  IKEEXT_CIPHER_AES_256,
  IKEEXT_CIPHER_AES_GCM_128_16ICV,
  IKEEXT_CIPHER_AES_GCM_256_16ICV,
  IKEEXT_CIPHER_TYPE_MAX
} IKEEXT_CIPHER_TYPE;
```

### 定数

| - |
| --- |
| `IKEEXT_CIPHER_DES`値: *0*DES 暗号化を指定します。 |
| `IKEEXT_CIPHER_3DES`3DES 暗号化を指定します。 |
| `IKEEXT_CIPHER_AES_128`AES-128 暗号化を指定します。 |
| `IKEEXT_CIPHER_AES_192`AES-192 暗号化を指定します。 |
| `IKEEXT_CIPHER_AES_256`AES-256 暗号化を指定します。 |
| `IKEEXT_CIPHER_AES_GCM_128_16ICV` |
| `IKEEXT_CIPHER_AES_GCM_256_16ICV` |
| `IKEEXT_CIPHER_TYPE_MAX`テスト目的の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ne-iketypes-ikeext_dh_group"} -->
## IKEEXT_DH_GROUP (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_dh_group
- Summary: インターネット キー交換 (IKE) と認証インターネット プロトコル (AuthIP) キーの生成に使用される Diffie Hellman グループの種類を指定します。

**IKEEXT\_DH\_GROUP**列挙型は、インターネット キー交換 (IKE) と認証インターネット プロトコル (AuthIP) キーの生成に使用される Diffie Hellman グループの種類を指定します。

### 構文

```cpp
typedef enum IKEEXT_DH_GROUP_ {
  IKEEXT_DH_GROUP_NONE = 0,
  IKEEXT_DH_GROUP_1,
  IKEEXT_DH_GROUP_2,
  IKEEXT_DH_GROUP_14,
  IKEEXT_DH_GROUP_2048,
  IKEEXT_DH_ECP_256,
  IKEEXT_DH_ECP_384,
  IKEEXT_DH_GROUP_24,
  IKEEXT_DH_GROUP_MAX
} IKEEXT_DH_GROUP;
```

### 定数

| - |
| --- |
| `IKEEXT_DH_GROUP_NONE`値: *0*Diffie Hellman グループを指定しません。 AuthIP でのみ使用できます。 |
| `IKEEXT_DH_GROUP_1`Diffie Hellman グループ 1 を指定します。 |
| `IKEEXT_DH_GROUP_2`Diffie Hellman グループ 2 を指定します。 |
| `IKEEXT_DH_GROUP_14`Diffie Hellman グループ 14 を指定します。**メモ**Windows 8とWindows Server 2012でのみ使用できます。 |
| `IKEEXT_DH_GROUP_2048`Diffie Hellman グループ 14 を指定します。**メモ** このグループは、導入時に Diffie Hellman グループ 2048 と呼ばれます。 その後、名前は標準の用語に合わせて変更されています。 |
| `IKEEXT_DH_ECP_256`Diffie Hellman ECP グループ 256 を指定します。 |
| `IKEEXT_DH_ECP_384`Diffie Hellman ECP グループ 384 を指定します。 |
| `IKEEXT_DH_GROUP_24`Diffie Hellman グループ 24 を指定します。**メモ**Windows 8とWindows Server 2012でのみ使用できます。 |
| `IKEEXT_DH_GROUP_MAX`テスト目的の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ne-iketypes-ikeext_em_sa_state"} -->
## IKEEXT_EM_SA_STATE (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_em_sa_state
- Summary: 認証済みインターネット プロトコル (AuthIP) プロトコルの一部である拡張モード (EM) ネゴシエーション交換の状態。

**IKEEXT\_EM\_SA\_STATE**列挙型は、認証済みインターネット プロトコル (AuthIP) プロトコルの一部である拡張モード (EM) ネゴシエーション交換の状態を定義します。

### 構文

```cpp
typedef enum IKEEXT_EM_SA_STATE_ {
  IKEEXT_EM_SA_STATE_NONE = 0,
  IKEEXT_EM_SA_STATE_SENT_ATTS,
  IKEEXT_EM_SA_STATE_SSPI_SENT,
  IKEEXT_EM_SA_STATE_AUTH_COMPLETE,
  IKEEXT_EM_SA_STATE_FINAL,
  IKEEXT_EM_SA_STATE_COMPLETE,
  IKEEXT_EM_SA_STATE_MAX
} IKEEXT_EM_SA_STATE;
```

### 定数

| - |
| --- |
| `IKEEXT_EM_SA_STATE_NONE`値: *0*初期状態。 拡張モード パケットがピアに送信されていません。 |
| `IKEEXT_EM_SA_STATE_SENT_ATTS`最初のパケットがピアに送信されました。 |
| `IKEEXT_EM_SA_STATE_SSPI_SENT`2 番目のパケットがピアに送信されました。 |
| `IKEEXT_EM_SA_STATE_AUTH_COMPLETE`3 番目のパケットがピアに送信されました。 |
| `IKEEXT_EM_SA_STATE_FINAL`最終的なパケットがピアに送信されました。 |
| `IKEEXT_EM_SA_STATE_COMPLETE`拡張モードが完了しました。 |
| `IKEEXT_EM_SA_STATE_MAX`テスト目的の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ne-iketypes-ikeext_integrity_type"} -->
## IKEEXT_INTEGRITY_TYPE (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_integrity_type
- Summary: インターネット キー交換 (IKE) および認証済みインターネット プロトコル (AuthIP) メッセージの整合性保護に使用されるハッシュ アルゴリズムの種類を指定します。

**IKEEXT\_INTEGRITY\_TYPE**列挙型は、インターネット キー交換 (IKE) メッセージと認証済みインターネット プロトコル (AuthIP) メッセージの整合性保護に使用されるハッシュ アルゴリズムの種類を指定します。

### 構文

```cpp
typedef enum IKEEXT_INTEGRITY_TYPE_ {
  IKEEXT_INTEGRITY_MD5 = 0,
  IKEEXT_INTEGRITY_SHA1,
  IKEEXT_INTEGRITY_SHA_256,
  IKEEXT_INTEGRITY_SHA_384,
  IKEEXT_INTEGRITY_TYPE_MAX
} IKEEXT_INTEGRITY_TYPE;
```

### 定数

| - |
| --- |
| `IKEEXT_INTEGRITY_MD5`値: *0*MD5 ハッシュ アルゴリズムを指定します。 |
| `IKEEXT_INTEGRITY_SHA1`SHA1 ハッシュ アルゴリズムを指定します。 |
| `IKEEXT_INTEGRITY_SHA_256`256 ビット SHA 暗号化を指定します。**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| `IKEEXT_INTEGRITY_SHA_384`384 ビット SHA 暗号化を指定します。**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| `IKEEXT_INTEGRITY_TYPE_MAX`テスト目的の最大値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ne-iketypes-ikeext_key_module_type"} -->
## IKEEXT_KEY_MODULE_TYPE (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_key_module_type
- Summary: キーモジュールの種類を指定します。

**IKEEXT\_KEY\_MODULE\_TYPE**列挙型は、キーモジュールの種類を指定します。

### 構文

```cpp
typedef enum IKEEXT_KEY_MODULE_TYPE_ {
  IKEEXT_KEY_MODULE_IKE = 0,
  IKEEXT_KEY_MODULE_AUTHIP,
  IKEEXT_KEY_MODULE_IKEV2,
  IKEEXT_KEY_MODULE_MAX
} IKEEXT_KEY_MODULE_TYPE;
```

### 定数

| - |
| --- |
| `IKEEXT_KEY_MODULE_IKE`値: *0*インターネット キー交換 (IKE) キー モジュールを指定します。 |
| `IKEEXT_KEY_MODULE_AUTHIP`認証済みインターネット プロトコル (AuthIP) キー モジュールを指定します。 |
| `IKEEXT_KEY_MODULE_IKEV2`インターネット キー Exchange バージョン 2 (IKEv2) キーモジュールを指定します。Windows 7、Windows Server 2008 R2 以降でのみ使用できます。 |
| `IKEEXT_KEY_MODULE_MAX`テスト目的の最大値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ne-iketypes-ikeext_mm_sa_state"} -->
## IKEEXT_MM_SA_STATE (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_mm_sa_state
- Summary: 認証インターネット プロトコル (AuthIP) とインターネット キー交換 (IKE) プロトコルの一部であるメイン モード (MM) ネゴシエーション交換の状態。

**IKEEXT\_MM\_SA\_STATE**列挙型は、認証済みインターネット プロトコル (AuthIP) プロトコルとインターネット キー交換 (IKE) プロトコルの一部であるメイン モード (MM) ネゴシエーション交換の状態を定義します。

### 構文

```cpp
typedef enum IKEEXT_MM_SA_STATE_ {
  IKEEXT_MM_SA_STATE_NONE = 0,
  IKEEXT_MM_SA_STATE_SA_SENT,
  IKEEXT_MM_SA_STATE_SSPI_SENT,
  IKEEXT_MM_SA_STATE_FINAL,
  IKEEXT_MM_SA_STATE_FINAL_SENT,
  IKEEXT_MM_SA_STATE_COMPLETE,
  IKEEXT_MM_SA_STATE_MAX
} IKEEXT_MM_SA_STATE;
```

### 定数

| - |
| --- |
| `IKEEXT_MM_SA_STATE_NONE`値: *0*初期状態。 ピアにパケットが送信されていません。 |
| `IKEEXT_MM_SA_STATE_SA_SENT`最初のパケットがピアに送信されました |
| `IKEEXT_MM_SA_STATE_SSPI_SENT`SSPI 認証のために、2 番目のパケットがピアに送信されました。 |
| `IKEEXT_MM_SA_STATE_FINAL`3 番目のパケットがピアに送信されました。 |
| `IKEEXT_MM_SA_STATE_FINAL_SENT`最終的なパケットがピアに送信されました。 |
| `IKEEXT_MM_SA_STATE_COMPLETE`MM が完了しました。 |
| `IKEEXT_MM_SA_STATE_MAX`テスト目的の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ne-iketypes-ikeext_qm_sa_state"} -->
## IKEEXT_QM_SA_STATE (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_qm_sa_state
- Summary: 認証インターネット プロトコル (AuthIP) とインターネット キー交換 (IKE) プロトコルの一部であるクイック モード (QM) ネゴシエーション交換の状態。

**IKEEXT\_QM\_SA\_STATE**列挙型は、認証インターネット プロトコル (AuthIP) プロトコルとインターネット キー交換 (IKE) プロトコルの一部であるクイック モード (QM) ネゴシエーション交換の状態を定義します。

### 構文

```cpp
typedef enum IKEEXT_QM_SA_STATE_ {
  IKEEXT_QM_SA_STATE_NONE = 0,
  IKEEXT_QM_SA_STATE_INITIAL,
  IKEEXT_QM_SA_STATE_FINAL,
  IKEEXT_QM_SA_STATE_COMPLETE,
  IKEEXT_QM_SA_STATE_MAX
} IKEEXT_QM_SA_STATE;
```

### 定数

| - |
| --- |
| `IKEEXT_QM_SA_STATE_NONE`値: *0*初期状態。 QM パケットがピアに送信されていません。 |
| `IKEEXT_QM_SA_STATE_INITIAL`最初のパケットがピアに送信されました。 |
| `IKEEXT_QM_SA_STATE_FINAL`最終的なパケットがピアに送信されました。 |
| `IKEEXT_QM_SA_STATE_COMPLETE`QM が完了しました。 |
| `IKEEXT_QM_SA_STATE_MAX`テスト目的の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ne-iketypes-ikeext_sa_role"} -->
## IKEEXT_SA_ROLE (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_sa_role
- Summary: インターネット キー交換 (IKE) と認証済みインターネット プロトコル (AuthIP) メイン モードまたはクイック モード ネゴシエーションのセキュリティ アソシエーション (SA) ロール。

**IKEEXT\_SA\_ROLE**列挙型は、インターネット キー交換 (IKE) と認証済みインターネット プロトコル (AuthIP) メイン モードまたはクイック モード ネゴシエーションのセキュリティ関連付け (SA) ロールを定義します。

### 構文

```cpp
typedef enum IKEEXT_SA_ROLE_ {
  IKEEXT_SA_ROLE_INITIATOR = 0,
  IKEEXT_SA_ROLE_RESPONDER,
  IKEEXT_SA_ROLE_MAX
} IKEEXT_SA_ROLE;
```

### 定数

| - |
| --- |
| `IKEEXT_SA_ROLE_INITIATOR`値: *0*SA はイニシエーターです。 |
| `IKEEXT_SA_ROLE_RESPONDER`SA はレスポンダーです。 |
| `IKEEXT_SA_ROLE_MAX`テスト目的の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_authentication_method0"} -->
## IKEEXT_AUTHENTICATION_METHOD0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_authentication_method0
- Summary: IKE/AuthIP 認証のさまざまなパラメーターを指定します。

[IKEEXT_AUTHENTICATION_METHOD1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_authentication_method1)を使用できます。Windows 8 では、[IKEEXT_AUTHENTICATION_METHOD2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_authentication_method2)を使用できます。

### 構文

```cpp
typedef struct IKEEXT_AUTHENTICATION_METHOD0_ {
  IKEEXT_AUTHENTICATION_METHOD_TYPE authenticationMethodType;
  union {
    IKEEXT_PRESHARED_KEY_AUTHENTICATION0 presharedKeyAuthentication;
    IKEEXT_CERTIFICATE_AUTHENTICATION0   certificateAuthentication;
    IKEEXT_KERBEROS_AUTHENTICATION0      kerberosAuthentication;
    IKEEXT_NTLM_V2_AUTHENTICATION0       ntlmV2Authentication;
    IKEEXT_CERTIFICATE_AUTHENTICATION0   sslAuthentication;
    IKEEXT_IPV6_CGA_AUTHENTICATION0      cgaAuthentication;
  };
} IKEEXT_AUTHENTICATION_METHOD0;
```

### メンバー

`authenticationMethodType`

[IKEEXT_AUTHENTICATION_METHOD_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_method_type)で指定された認証方法の種類。

`presharedKeyAuthentication`

**authenticationMethodType** が**IKEEXT\_PRESHARED\_KEY**されている場合に使用できます。

詳細については、「 [IKEEXT_PRESHARED_KEY_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_preshared_key_authentication0) 」を参照してください。

`certificateAuthentication`

**authenticationMethodType** がIKEEXT\_CERTIFICATE、**IKEEXT\_CERTIFICATE\_ECDSA\_P256**、または**IKEEXT\_CERTIFICATE\_ECDSA\_P384**の場合**に**使用できます。

詳細については、「 [IKEEXT_CERTIFICATE_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication0) 」を参照してください。

`kerberosAuthentication`

**authenticationMethodType** が**IKEEXT\_KERBEROS**されている場合に使用できます。

詳細については、「 [IKEEXT_KERBEROS_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_eap_authentication0) 」を参照してください。

`ntlmV2Authentication`

**authenticationMethodType** が**IKEEXT\_NTLM\_V2**されている場合に使用できます。

詳細については、「 [IKEEXT_NTLM_V2_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_eap_authentication0) 」を参照してください。

`sslAuthentication`

**authenticationMethodType** がIKEEXT\_SSL、**IKEEXT\_SSL\_ECDSA\_P256**、または**IKEEXT\_SSL\_ECDSA\_P384**されている場合に使用できます。

詳細については、「 [IKEEXT_CERTIFICATE_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication0) 」を参照してください。

`cgaAuthentication`

**authenticationMethodType** が**IKEEXT\_IPV6\_CGA**されている場合に使用できます。 IKE でのみ使用できます。

詳細については、「 [IKEEXT_IPV6_CGA_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_ipv6_cga_authentication0) 」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_authentication_method1"} -->
## IKEEXT_AUTHENTICATION_METHOD1 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_authentication_method1
- Summary: IKE/Authip 認証のさまざまなパラメーターを指定します。 (IKEEXT_AUTHENTICATION_METHOD1)

[IKEEXT_AUTHENTICATION_METHOD0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_authentication_method0)を使用できます。

### 構文

```cpp
typedef struct IKEEXT_AUTHENTICATION_METHOD1_ {
  IKEEXT_AUTHENTICATION_METHOD_TYPE authenticationMethodType;
  union {
    IKEEXT_PRESHARED_KEY_AUTHENTICATION1 presharedKeyAuthentication;
    IKEEXT_CERTIFICATE_AUTHENTICATION1   certificateAuthentication;
    IKEEXT_KERBEROS_AUTHENTICATION0      kerberosAuthentication;
    IKEEXT_NTLM_V2_AUTHENTICATION0       ntlmV2Authentication;
    IKEEXT_CERTIFICATE_AUTHENTICATION1   sslAuthentication;
    IKEEXT_IPV6_CGA_AUTHENTICATION0      cgaAuthentication;
    IKEEXT_EAP_AUTHENTICATION0           eapAuthentication;
  };
} IKEEXT_AUTHENTICATION_METHOD1;
```

### メンバー

`authenticationMethodType`

[IKEEXT_AUTHENTICATION_METHOD_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_method_type)で指定された認証方法の種類。

`presharedKeyAuthentication`

**authenticationMethodType** が**IKEEXT\_PRESHARED\_KEY**されている場合に使用できます。

詳細については、「 [IKEEXT_PRESHARED_KEY_AUTHENTICATION1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_preshared_key_authentication1) 」を参照してください。

`certificateAuthentication`

**authenticationMethodType** がIKEEXT\_CERTIFICATE、**IKEEXT\_CERTIFICATE\_ECDSA\_P256**、または**IKEEXT\_CERTIFICATE\_ECDSA\_P384**の場合**に**使用できます。

詳細については、「 [IKEEXT_CERTIFICATE_AUTHENTICATION1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication1) 」を参照してください。

`kerberosAuthentication`

**authenticationMethodType** が**IKEEXT\_KERBEROS**されている場合に使用できます。

詳細については、「 [IKEEXT_KERBEROS_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_eap_authentication0) 」を参照してください。

`ntlmV2Authentication`

**authenticationMethodType** が**IKEEXT\_NTLM\_V2**されている場合に使用できます。

詳細については、「 [IKEEXT_NTLM_V2_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_eap_authentication0) 」を参照してください。

`sslAuthentication`

**authenticationMethodType** がIKEEXT\_SSL、**IKEEXT\_SSL\_ECDSA\_P256**、または**IKEEXT\_SSL\_ECDSA\_P384**の場合に使用できます。

詳細については、「 [IKEEXT_CERTIFICATE_AUTHENTICATION1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication1) 」を参照してください。

`cgaAuthentication`

**authenticationMethodType** が**IKEEXT\_IPV6\_CGA**されている場合に使用できます。

詳細については、「 [IKEEXT_IPV6_CGA_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_ipv6_cga_authentication0) 」を参照してください。

`eapAuthentication`

**authenticationMethodType** が**IKEEXT\_EAP**されている場合に使用できます。

詳細については、「 [IKEEXT_EAP_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_eap_authentication0) 」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_authentication_method2"} -->
## IKEEXT_AUTHENTICATION_METHOD2 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_authentication_method2
- Summary: IKE/Authip 認証のさまざまなパラメーターを指定します。 (IKEEXT_AUTHENTICATION_METHOD2)

**IKEEXT\_AUTHENTICATION\_METHOD2**構造体は、IKE/Authip 認証のさまざまなパラメーターを指定します。 [IKEEXT_AUTHENTICATION_METHOD0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_authentication_method0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_AUTHENTICATION_METHOD2_ {
  IKEEXT_AUTHENTICATION_METHOD_TYPE authenticationMethodType;
  union {
    IKEEXT_PRESHARED_KEY_AUTHENTICATION1 presharedKeyAuthentication;
    IKEEXT_CERTIFICATE_AUTHENTICATION2   certificateAuthentication;
    IKEEXT_KERBEROS_AUTHENTICATION1      kerberosAuthentication;
    IKEEXT_RESERVED_AUTHENTICATION0      reservedAuthentication;
    IKEEXT_NTLM_V2_AUTHENTICATION0       ntlmV2Authentication;
    IKEEXT_CERTIFICATE_AUTHENTICATION2   sslAuthentication;
    IKEEXT_IPV6_CGA_AUTHENTICATION0      cgaAuthentication;
    IKEEXT_EAP_AUTHENTICATION0           eapAuthentication;
  };
} IKEEXT_AUTHENTICATION_METHOD2;
```

### メンバー

`authenticationMethodType`

種類: **[IKEEXT_AUTHENTICATION_METHOD_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_method_type)**

認証方法の種類。

`presharedKeyAuthentication`

種類: **[IKEEXT_PRESHARED_KEY_AUTHENTICATION1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_preshared_key_authentication1)**

**authenticationMethodType** が**IKEEXT\_PRESHARED\_KEY**されている場合に使用できます。

`certificateAuthentication`

種類: **[IKEEXT_CERTIFICATE_AUTHENTICATION2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication2)**

**authenticationMethodType** がIKEEXT\_CERTIFICATE、**IKEEXT\_CERTIFICATE\_ECDSA\_P256**、または**IKEEXT\_CERTIFICATE\_ECDSA\_P384**の場合**に**使用できます。

`kerberosAuthentication`

種類: [IKEEXT_KERBEROS_AUTHENTICATION1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication1)

**authenticationMethodType** が**IKEEXT\_KERBEROS**されている場合に使用できます。

`reservedAuthentication`

種類: [IKEEXT_RESERVED_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_eap_authentication0)

**authenticationMethodType** が**IKEEXT\_RESERVED**されている場合に使用できます。

`ntlmV2Authentication`

種類: [IKEEXT_NTLM_V2_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_eap_authentication0)

**authenticationMethodType** が**IKEEXT\_NTLM\_V2**されている場合に使用できます。

`sslAuthentication`

種類: **[IKEEXT_CERTIFICATE_AUTHENTICATION2](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication2)**

**authenticationMethodType** がIKEEXT\_SSL、**IKEEXT\_SSL\_ECDSA\_P256**、または**IKEEXT\_SSL\_ECDSA\_P384**の場合に使用できます。

`cgaAuthentication`

種類: [IKEEXT_IPV6_CGA_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_ipv6_cga_authentication0)

**authenticationMethodType** が**IKEEXT\_IPV6\_CGA**されている場合に使用できます。

`eapAuthentication`

種類: [IKEEXT_EAP_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_eap_authentication0)

**authenticationMethodType** が**IKEEXT\_EAP**されている場合に使用できます。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_cert_ekus0"} -->
## IKEEXT_CERT_EKUS0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cert_ekus0
- Summary: 証明書の拡張キー使用法 (EKU) プロパティに関する情報が含まれます。

**IKEEXT\_CERT\_EKUS0**構造体には、証明書の拡張キー使用法 (EKU) プロパティに関する情報が含まれています。

### 構文

```cpp
typedef struct IKEEXT_CERT_EKUS0_ {
  ULONG numEku;
  LPSTR *eku;
} IKEEXT_CERT_EKUS0;
```

### メンバー

`numEku`

種類: **ULONG**

eku メンバー内の **EKU** の数。

`eku`

種類: **LPSTR\***

EKU オブジェクト識別子 (OID) の一覧。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_cert_name0"} -->
## IKEEXT_CERT_NAME0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cert_name0
- Summary: 認証方法の証明書の選択 "サブジェクト" 条件を指定します。

**IKEEXT\_CERT\_NAME0**構造体は、認証方法の証明書の選択 "サブジェクト" 条件を指定します。

### 構文

```cpp
typedef struct IKEEXT_CERT_NAME0_ {
  IKEEXT_CERT_CRITERIA_NAME_TYPE nameType;
  LPWSTR                         certName;
} IKEEXT_CERT_NAME0;
```

### メンバー

`nameType`

種類: [IKEEXT_CERT_CRITERIA_NAME_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_cert_criteria_name_type)

NAME フィールドの型。

`certName`

種類: **LPWSTR**

"subject" 条件の照合に使用する文字列。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_cert_root_config0"} -->
## IKEEXT_CERT_ROOT_CONFIG0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cert_root_config0
- Summary: IKE、AuthIP、または IKEv2 証明書のルート構成を格納します。

**IKEEXT\_CERT\_ROOT\_CONFIG0**構造体には、IKE、AuthIP、または IKEv2 証明書のルート構成が格納されます。

### 構文

```cpp
typedef struct IKEEXT_CERT_ROOT_CONFIG0_ {
  FWP_BYTE_BLOB certData;
  UINT32        flags;
} IKEEXT_CERT_ROOT_CONFIG0;
```

### メンバー

`certData`

証明書ルートの X509/ASN.1 でエンコードされた名前。

詳細については、「 [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob) 」を参照してください。

`flags`

次の値の組み合わせ。

| IKE/AuthIP/IKEv2 証明書フラグ | 意味 |
| --- | --- |
| - **IKEEXT\_CERT\_FLAG\_ENABLE\_ACCOUNT\_MAPPING** | このルートにチェーンするエンド ホスト証明書の証明書からアカウントへのマッピングを有効にします。 |
| - **IKEEXT\_CERT\_FLAG\_DISABLE\_REQUEST\_PAYLOAD** | このルートに対して Cert 要求ペイロードを送信しないでください。 |
| - **IKEEXT\_CERT\_FLAG\_USE\_NAP\_CERTIFICATE** | ネットワーク アクセス保護 (NAP) 証明書の処理を有効にします。 |
| - **IKEEXT\_CERT\_FLAG\_INTERMEDIATE\_CA** | 対応する証明機関 (CA) は中間 CA であり、ROOT CA である必要はありません。 <br>このフラグを指定しない場合、名前は ROOT CA を参照する必要があります。 |
| - **IKEEXT\_CERT\_FLAG\_IGNORE\_INIT\_CERT\_MAP\_FAILURE** | イニシエーターのマッピング エラーを無視します。 IKE と IKEv2 でのみ使用できます。 <br>**IKEEXT\_CERT\_FLAG\_ENABLE\_ACCOUNT\_MAPPING**も指定されている場合にのみ設定できます。 既定では、IKE と IKEv2 は、イニシエーター上であっても、アカウント マッピングエラーに対する証明書を無視しません。<br><br>Windows 7、Windows Server 2008 R2 以降でのみ使用できます。 |
| - **IKEEXT\_CERT\_FLAG\_PREFER\_NAP\_CERTIFICATE\_OUTBOUND** | NAP 証明書は、ローカル証明書の選択に適しています。 |
| - **IKEEXT\_CERT\_FLAG\_SELECT\_NAP\_CERTIFICATE** | 送信用の NAP 証明書を選択します。 <br>Windows 8とWindows Server 2012でのみ使用できます。 |
| - **IKEEXT\_CERT\_FLAG\_VERIFY\_NAP\_CERTIFICATE** | 受信証明書が NAP であることを確認します。 <br>Windows 8とWindows Server 2012でのみ使用できます。 |
| - **IKEEXT\_CERT\_FLAG\_FOLLOW\_RENEWAL\_CERTIFICATE** | 送信用のローカル証明書を選択するときは、証明書の更新プロパティに従います。 <br>証明書のハッシュが指定されている場合にのみ適用されます。<br><br>Windows 8とWindows Server 2012でのみ使用できます。 |

### 注釈

**IKEEXT\_CERT\_ROOT\_CONFIG0** は、IKEEXT\_CERT\_ROOT\_CONFIGの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication0"} -->
## IKEEXT_CERTIFICATE_AUTHENTICATION0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication0
- Summary: 証明書を使用した認証のさまざまなパラメーターを指定するために使用されます。 (IKEEXT_CERTIFICATE_AUTHENTICATION0)

[IKEEXT_CERTIFICATE_AUTHENTICATION1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_certificate_authentication1)を使用できます。 Windows 8 の場合は、 [IKEEXT_CERTIFICATE_AUTHENTICATION2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_certificate_authentication2) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_CERTIFICATE_AUTHENTICATION0_ {
  IKEEXT_CERT_CONFIG_TYPE inboundConfigType;
  union {
    struct {
      UINT32                   inboundRootArraySize;
      IKEEXT_CERT_ROOT_CONFIG0 *inboundRootArray;
    };
    IKEEXT_CERT_ROOT_CONFIG0 *inboundEnterpriseStoreConfig;
    IKEEXT_CERT_ROOT_CONFIG0 *inboundTrustedRootStoreConfig;
  };
  IKEEXT_CERT_CONFIG_TYPE outboundConfigType;
  union {
    struct {
      UINT32                   outboundRootArraySize;
      IKEEXT_CERT_ROOT_CONFIG0 *outboundRootArray;
    };
    IKEEXT_CERT_ROOT_CONFIG0 *outboundEnterpriseStoreConfig;
    IKEEXT_CERT_ROOT_CONFIG0 *outboundTrustedRootStoreConfig;
  };
  UINT32                  flags;
} IKEEXT_CERTIFICATE_AUTHENTICATION0;
```

### メンバー

`inboundConfigType`

受信ピア証明書検証用の証明書構成の種類。

詳細については、「 [IKEEXT_CERT_CONFIG_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_cert_config_type) 」を参照してください。

`inboundRootArraySize`

**inboundRootArray** メンバー内の要素の数。

**inboundConfigType** がIKEEXT\_CERT\_CONFIG\_EXPLICIT\_TRUST\_LISTされている場合**に**使用できます。

`inboundRootArray`

ピア証明書チェーンを検証するための明示的な信頼リスト。

**inboundConfigType** がIKEEXT\_CERT\_CONFIG\_EXPLICIT\_TRUST\_LISTされている場合**に**使用できます。

詳細については、「 [IKEEXT_CERT_ROOT_CONFIG0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cert_root_config0) 」を参照してください。

`inboundEnterpriseStoreConfig`

ピア証明書チェーンを検証するためのエンタープライズ ストアの構成。

**inboundConfigType** が**IKEEXT\_CERT\_CONFIG\_ENTERPRISE\_STORE**されている場合に使用できます。

詳細については、「 [IKEEXT_CERT_ROOT_CONFIG0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cert_root_config0) 」を参照してください。

`inboundTrustedRootStoreConfig`

ピア証明書チェーンを検証するための信頼されたルート ストアの構成。

**inboundConfigType** が**IKEEXT\_CERT\_CONFIG\_TRUSTED\_ROOT\_STORE**されている場合に使用できます。

詳細については、「 [IKEEXT_CERT_ROOT_CONFIG0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cert_root_config0) 」を参照してください。

`outboundConfigType`

送信ローカル証明書検証用の証明書構成の種類。

詳細については、「 [IKEEXT_CERT_CONFIG_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_cert_config_type) 」を参照してください。

`outboundRootArraySize`

**outboundRootArray** メンバー内の要素の数。

**outboundConfigType** が**IKEEXT\_CERT\_CONFIG\_EXPLICIT\_TRUST\_LIST**されている場合に使用できます。

`outboundRootArray`

ピアに送信する証明書チェーンを選択するための明示的な信頼リスト。

**outboundConfigType** が**IKEEXT\_CERT\_CONFIG\_EXPLICIT\_TRUST\_LIST**されている場合に使用できます。

詳細については、「 [IKEEXT_CERT_ROOT_CONFIG0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cert_root_config0) 」を参照してください。

`outboundEnterpriseStoreConfig`

証明書チェーンを選択するためのエンタープライズ ストア構成。

**outboundConfigType** がIKEEXT\_CERT\_CONFIG\_ENTERPRISE\_STOREされている場合**に**使用できます。

詳細については、「 [IKEEXT_CERT_ROOT_CONFIG0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cert_root_config0) 」を参照してください。

`outboundTrustedRootStoreConfig`

証明書チェーンを選択するための信頼されたルート ストアの構成。

**outboundConfigType** が**IKEEXT\_CERT\_CONFIG\_ROOT\_STORE**されている場合に使用できます。

詳細については、「 [IKEEXT_CERT_ROOT_CONFIG0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cert_root_config0) 」を参照してください。

`flags`

証明書の認証特性を指定する次の値の組み合わせ。

| IKE/AuthIP 証明書認証フラグ | 説明 |
| --- | --- |
| - **IKEEXT\_CERT\_AUTH\_FLAG\_SSL\_ONE\_WAY** | SSL 一方向認証を有効にします。 <br>AuthIP にのみ適用されます。 |
| - **IKEEXT\_CERT\_AUTH\_FLAG\_DISABLE\_CRL\_CHECK** | CRL チェックを無効にします。 既定では、弱い CRL チェックが有効になっています。 弱いチェックは、CRL が正常に検索され、証明書が取り消された場合にのみ、証明書が拒否されることを意味します。 |
| - **IKEEXT\_CERT\_AUTH\_ENABLE\_CRL\_CHECK\_STRONG** | 強力な CRL チェックを有効にします。 厳密なチェックは、証明書が失効していることが判明した場合、または失効チェックの実行中に他のエラー (CRL を取得できなかったなど) が発生した場合に、証明書が拒否されることを意味します。 |
| - **IKEEXT\_CERT\_AUTH\_DISABLE\_SSL\_CERT\_VALIDATION** | SSL 検証には、サーバーからのサーバー認証 EKU など、特定の EKU が必要です。 このフラグは、サーバー認証 EKU チェックを無効にしますが、他の IKE スタイルの証明書検証は引き続き実行します。 <br>AuthIP にのみ適用されます。 |
| - **IKEEXT\_CERT\_AUTH\_ALLOW\_HTTP\_CERT\_LOOKUP** | HTTP URL からのピア証明書情報の参照を許可します。 <br>IKEv2 にのみ適用されます。<br><br>Windows 7、Windows Server 2008 R2 以降でのみ使用できます。 |
| - **IKEEXT\_CERT\_AUTH\_URL\_CONTAINS\_BUNDLE** | 証明書認証ポリシーで指定された URL が、エンコードされた証明書バンドルを指していることを示します。 このフラグが指定されていない場合、IKEv2 は URL がエンコードされた証明書を指していると見なします。 <br>IKEv2 にのみ適用されます。<br><br>Windows 7、Windows Server 2008 R2 以降でのみ使用できます。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication1"} -->
## IKEEXT_CERTIFICATE_AUTHENTICATION1 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication1
- Summary: 証明書を使用した認証のさまざまなパラメーターを指定するために使用されます。 (IKEEXT_CERTIFICATE_AUTHENTICATION1)

[IKEEXT_CERTIFICATE_AUTHENTICATION2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_certificate_authentication2)を使用できます。 Windows Vista の場合は、 [IKEEXT_CERTIFICATE_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_certificate_authentication0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_CERTIFICATE_AUTHENTICATION1_ {
  IKEEXT_CERT_CONFIG_TYPE inboundConfigType;
  union {
    struct {
      UINT32                   inboundRootArraySize;
      IKEEXT_CERT_ROOT_CONFIG0 *inboundRootArray;
    };
    IKEEXT_CERT_ROOT_CONFIG0 *inboundEnterpriseStoreConfig;
    IKEEXT_CERT_ROOT_CONFIG0 *inboundTrustedRootStoreConfig;
  };
  IKEEXT_CERT_CONFIG_TYPE outboundConfigType;
  union {
    struct {
      UINT32                   outboundRootArraySize;
      IKEEXT_CERT_ROOT_CONFIG0 *outboundRootArray;
    };
    IKEEXT_CERT_ROOT_CONFIG0 *outboundEnterpriseStoreConfig;
    IKEEXT_CERT_ROOT_CONFIG0 *outboundTrustedRootStoreConfig;
  };
  UINT32                  flags;
  FWP_BYTE_BLOB           localCertLocationUrl;
} IKEEXT_CERTIFICATE_AUTHENTICATION1;
```

### メンバー

`inboundConfigType`

受信ピア証明書検証用の証明書構成の種類。

詳細については、「 [IKEEXT_CERT_CONFIG_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_cert_config_type) 」を参照してください。

`inboundRootArraySize`

**inboundRootArray** メンバー内の要素の数。

**inboundConfigType** がIKEEXT\_CERT\_CONFIG\_EXPLICIT\_TRUST\_LISTされている場合**に**使用できます。

`inboundRootArray`

ピア証明書チェーンを検証するための明示的な信頼リスト。

**inboundConfigType** がIKEEXT\_CERT\_CONFIG\_EXPLICIT\_TRUST\_LISTされている場合**に**使用できます。

詳細については、「 [IKEEXT_CERT_ROOT_CONFIG0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cert_root_config0) 」を参照してください。

`inboundEnterpriseStoreConfig`

ピア証明書チェーンを検証するためのエンタープライズ ストアの構成。

**inboundConfigType** が**IKEEXT\_CERT\_CONFIG\_ENTERPRISE\_STORE**されている場合に使用できます。

詳細については、「 [IKEEXT_CERT_ROOT_CONFIG0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cert_root_config0) 」を参照してください。

`inboundTrustedRootStoreConfig`

ピア証明書チェーンを検証するための信頼されたルート ストアの構成。

**inboundConfigType** が**IKEEXT\_CERT\_CONFIG\_TRUSTED\_ROOT\_STORE**されている場合に使用できます。

詳細については、「 [IKEEXT_CERT_ROOT_CONFIG0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cert_root_config0) 」を参照してください。

`outboundConfigType`

送信ローカル証明書検証用の証明書構成の種類。

詳細については、「 [IKEEXT_CERT_CONFIG_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_cert_config_type) 」を参照してください。

`outboundRootArraySize`

**outboundRootArray** メンバー内の要素の数。

**outboundConfigType** が**IKEEXT\_CERT\_CONFIG\_EXPLICIT\_TRUST\_LIST**されている場合に使用できます。

`outboundRootArray`

ピアに送信する証明書チェーンを選択するための明示的な信頼リスト。

**outboundConfigType** が**IKEEXT\_CERT\_CONFIG\_EXPLICIT\_TRUST\_LIST**されている場合に使用できます。

詳細については、「 [IKEEXT_CERT_ROOT_CONFIG0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cert_root_config0) 」を参照してください。

`outboundEnterpriseStoreConfig`

証明書チェーンを選択するためのエンタープライズ ストア構成。

**outboundConfigType** がIKEEXT\_CERT\_CONFIG\_ENTERPRISE\_STOREされている場合**に**使用できます。

詳細については、「 [IKEEXT_CERT_ROOT_CONFIG0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cert_root_config0) 」を参照してください。

`outboundTrustedRootStoreConfig`

証明書チェーンを選択するための信頼されたルート ストアの構成。

**outboundConfigType** が**IKEEXT\_CERT\_CONFIG\_ROOT\_STORE**されている場合に使用できます。

詳細については、「 [IKEEXT_CERT_ROOT_CONFIG0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cert_root_config0) 」を参照してください。

`flags`

証明書の認証特性を指定する次の値の組み合わせ。

| IKE/AuthIP 証明書認証フラグ | 意味 |
| --- | --- |
| - **IKEEXT\_CERT\_AUTH\_FLAG\_SSL\_ONE\_WAY** | SSL 一方向認証を有効にします。 <br>AuthIP にのみ適用されます。 |
| - **IKEEXT\_CERT\_AUTH\_FLAG\_DISABLE\_CRL\_CHECK** | CRL チェックを無効にします。 既定では、弱い CRL チェックが有効になっています。 弱いチェックは、CRL が正常に検索され、証明書が取り消された場合にのみ、証明書が拒否されることを意味します。 |
| - **IKEEXT\_CERT\_AUTH\_ENABLE\_CRL\_CHECK\_STRONG** | 強力な CRL チェックを有効にします。 厳密なチェックは、証明書が失効していることが判明した場合、または失効チェックの実行中に他のエラー (CRL を取得できなかったなど) が発生した場合に、証明書が拒否されることを意味します。 |
| - **IKEEXT\_CERT\_AUTH\_DISABLE\_SSL\_CERT\_VALIDATION** | SSL サーバー認証拡張キー使用法 (EKU) チェックを無効にします。 他の種類の AuthIP 検証も引き続き実行されます。 <br>AuthIP にのみ適用されます。 |
| - **IKEEXT\_CERT\_AUTH\_ALLOW\_HTTP\_CERT\_LOOKUP** | HTTP URL からのピア証明書情報の参照を許可します。 <br>IKEv2 にのみ適用されます。 |
| - **IKEEXT\_CERT\_AUTH\_URL\_CONTAINS\_BUNDLE** | 証明書認証ポリシーで指定された URL は、エンコードされた証明書バンドルを指します。 このフラグが指定されていない場合、IKEv2 は URL がエンコードされた証明書を指していると見なします。 <br>IKEv2 にのみ適用されます。 |

`localCertLocationUrl`

エンコードされた証明書または証明書バンドルを指す HTTP URL。IKEv2 によってピアへのローカル コンピューターの認証に使用されます。

IKEv2 にのみ適用されます。

詳細については、「 [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob) 」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication2"} -->
## IKEEXT_CERTIFICATE_AUTHENTICATION2 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication2
- Summary: 証明書を使用した認証のさまざまなパラメーターを指定するために使用されます。 (IKEEXT_CERTIFICATE_AUTHENTICATION2)

**IKEEXT\_CERTIFICATE\_AUTHENTICATION2**構造は、証明書を使用した認証のさまざまなパラメーターを指定するために使用されます。 [IKEEXT_CERTIFICATE_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_certificate_authentication0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_CERTIFICATE_AUTHENTICATION2_ {
  IKEEXT_CERT_CONFIG_TYPE inboundConfigType;
  union {
    struct {
      UINT32                       inboundRootArraySize;
      IKEEXT_CERTIFICATE_CRITERIA0 *inboundRootCriteria;
    };
    struct {
      UINT32                       inboundEnterpriseStoreArraySize;
      IKEEXT_CERTIFICATE_CRITERIA0 *inboundEnterpriseStoreCriteria;
    };
    struct {
      UINT32                       inboundRootStoreArraySize;
      IKEEXT_CERTIFICATE_CRITERIA0 *inboundTrustedRootStoreCriteria;
    };
  };
  IKEEXT_CERT_CONFIG_TYPE outboundConfigType;
  union {
    struct {
      UINT32                       outboundRootArraySize;
      IKEEXT_CERTIFICATE_CRITERIA0 *outboundRootCriteria;
    };
    struct {
      UINT32                       outboundEnterpriseStoreArraySize;
      IKEEXT_CERTIFICATE_CRITERIA0 *outboundEnterpriseStoreCriteria;
    };
    struct {
      UINT32                       outboundRootStoreArraySize;
      IKEEXT_CERTIFICATE_CRITERIA0 *outboundTrustedRootStoreCriteria;
    };
  };
  UINT32                  flags;
  FWP_BYTE_BLOB           localCertLocationUrl;
} IKEEXT_CERTIFICATE_AUTHENTICATION2;
```

### メンバー

`inboundConfigType`

種類: [IKEEXT_CERT_CONFIG_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_cert_config_type)

受信ピア証明書検証用の証明書構成の種類。

`inboundRootArraySize`

種類: **UINT32**

**inboundRootCriteria** メンバー内の要素の数。

**inboundConfigType** がIKEEXT\_CERT\_CONFIG\_EXPLICIT\_TRUST\_LISTされている場合**に**使用できます。

`inboundRootCriteria`

種類: [IKEEXT_CERTIFICATE_CRITERIA0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_certificate_criteria0)\*

ピア証明書チェーンの検証に使用する必要がある明示的な信頼された機関を含む証明書条件の一覧。

**inboundConfigType** がIKEEXT\_CERT\_CONFIG\_EXPLICIT\_TRUST\_LISTされている場合**に**使用できます。

`inboundEnterpriseStoreArraySize`

種類: **UINT32**

**inboundEnterpriseStoreCriteria** メンバー内の要素の数。

**inboundConfigType** が**IKEEXT\_CERT\_CONFIG\_ENTERPRISE\_STORE**されている場合に使用できます。

`inboundEnterpriseStoreCriteria`

種類: [IKEEXT_CERTIFICATE_CRITERIA0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_certificate_criteria0)\*

ピア証明書チェーンの検証に使用する必要があるエンタープライズ ストアの条件の一覧。

**inboundConfigType** が**IKEEXT\_CERT\_CONFIG\_ENTERPRISE\_STORE**されている場合に使用できます。

`inboundRootStoreArraySize`

種類: **UINT32**

**inboundTrustedRootStoreCriteria** メンバー内の要素の数。

**inboundConfigType** が**IKEEXT\_CERT\_CONFIG\_TRUSTED\_ROOT\_STORE**されている場合に使用できます。

`inboundTrustedRootStoreCriteria`

種類: [IKEEXT_CERTIFICATE_CRITERIA0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_certificate_criteria0)\*

ピア証明書チェーンの検証に使用する必要がある信頼されたルート ストアの条件の一覧。

**inboundConfigType** が**IKEEXT\_CERT\_CONFIG\_TRUSTED\_ROOT\_STORE**されている場合に使用できます。

`outboundConfigType`

種類: [IKEEXT_CERT_CONFIG_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_cert_config_type)

送信ローカル証明書検証用の証明書構成の種類。

`outboundRootArraySize`

種類: **UINT32**

**outboundRootCriteria** メンバー内の要素の数。

**outboundConfigType** が**IKEEXT\_CERT\_CONFIG\_EXPLICIT\_TRUST\_LIST**されている場合に使用できます。

`outboundRootCriteria`

種類: [IKEEXT_CERTIFICATE_CRITERIA0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_certificate_criteria0)\*

ピアに送信される証明書チェーンを選択するために使用する必要がある、明示的な信頼された機関を含む証明書の条件の一覧。

**outboundConfigType** が**IKEEXT\_CERT\_CONFIG\_EXPLICIT\_TRUST\_LIST**されている場合に使用できます。

`outboundEnterpriseStoreArraySize`

種類: **UINT32**

**outboundEnterpriseStoreCriteria** メンバー内の要素の数。

**outboundConfigType** がIKEEXT\_CERT\_CONFIG\_ENTERPRISE\_STOREされている場合**に**使用できます。

`outboundEnterpriseStoreCriteria`

種類: [IKEEXT_CERTIFICATE_CRITERIA0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_certificate_criteria0)\*

ピアに送信される証明書チェーンを選択するために使用するエンタープライズ ストアの条件の一覧。

**outboundConfigType** がIKEEXT\_CERT\_CONFIG\_ENTERPRISE\_STOREされている場合**に**使用できます。

`outboundRootStoreArraySize`

種類: **UINT32**

**outboundRootStoreArraySize** メンバー内の要素の数。

**outboundConfigType** が**IKEEXT\_CERT\_CONFIG\_TRUSTED\_ROOT\_STORE**されている場合に使用できます。

`outboundTrustedRootStoreCriteria`

種類: [IKEEXT_CERTIFICATE_CRITERIA0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_certificate_criteria0)\*

ピアに送信される証明書チェーンを選択するために使用する必要がある信頼されたルート ストアの条件の一覧。

**outboundConfigType** が**IKEEXT\_CERT\_CONFIG\_TRUSTED\_ROOT\_STORE**されている場合に使用できます。

`flags`

種類: **UINT32**

証明書の認証特性を指定する次の値の組み合わせ。

| IKE/AuthIP 証明書認証フラグ | 説明 |
| --- | --- |
| - **IKEEXT\_CERT\_AUTH\_FLAG\_SSL\_ONE\_WAY** | SSL 一方向認証を有効にします。 <br>AuthIP にのみ適用されます。 |
| - **IKEEXT\_CERT\_AUTH\_FLAG\_DISABLE\_CRL\_CHECK** | CRL チェックを無効にします。 既定では、弱い CRL チェックが有効になっています。 弱いチェックは、CRL が正常に検索され、証明書が取り消された場合にのみ、証明書が拒否されることを意味します。 |
| - **IKEEXT\_CERT\_AUTH\_ENABLE\_CRL\_CHECK\_STRONG** | 強力な CRL チェックを有効にします。 厳密なチェックは、証明書が失効していることが判明した場合、または失効チェックの実行中に他のエラー (CRL を取得できなかったなど) が発生した場合に、証明書が拒否されることを意味します。 |
| - **IKEEXT\_CERT\_AUTH\_DISABLE\_SSL\_CERT\_VALIDATION** | SSL サーバー認証拡張キー使用法 (EKU) チェックを無効にします。 他の種類の AuthIP 検証も引き続き実行されます。 <br>AuthIP にのみ適用されます。 |
| - **IKEEXT\_CERT\_AUTH\_ALLOW\_HTTP\_CERT\_LOOKUP** | HTTP URL からのピア証明書情報の参照を許可します。 <br>IKEv2 にのみ適用されます。 |
| - **IKEEXT\_CERT\_AUTH\_URL\_CONTAINS\_BUNDLE** | 証明書認証ポリシーで指定された URL は、エンコードされた証明書バンドルを指します。 このフラグが指定されていない場合、IKEv2 は URL がエンコードされた証明書を指していると見なします。 <br>IKEv2 にのみ適用されます。 |

`localCertLocationUrl`

種類: [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob)

エンコードされた証明書または証明書バンドルを指す HTTP URL。IKEv2 によってピアへのローカル コンピューターの認証に使用されます。

IKEv2 にのみ適用されます。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_credential0"} -->
## IKEEXT_CERTIFICATE_CREDENTIAL0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_credential0
- Summary: 証明書認証に固有の資格情報を格納するために使用されます。 (IKEEXT_CERTIFICATE_CREDENTIAL0)

**IKEEXT\_CERTIFICATE\_CREDENTIAL0**構造は、証明書認証に固有の資格情報を格納するために使用されます。 [IKEEXT_CERTIFICATE_CREDENTIAL1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_certificate_credential1) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_CERTIFICATE_CREDENTIAL0_ {
  FWP_BYTE_BLOB subjectName;
  FWP_BYTE_BLOB certHash;
  UINT32        flags;
} IKEEXT_CERTIFICATE_CREDENTIAL0;
```

### メンバー

`subjectName`

認証に使用される証明書のエンコードされたサブジェクト名。

詳細については、「 [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob) 」を参照してください。

`certHash`

証明書の SHA 拇印。

詳細については、「 [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob) 」を参照してください。

`flags`

指定できる値

##### IKEEXT\_CERT\_CREDENTIAL\_FLAG\_NAP\_CERT

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_credential1"} -->
## IKEEXT_CERTIFICATE_CREDENTIAL1 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_credential1
- Summary: 証明書認証に固有の資格情報を格納するために使用されます。 (IKEEXT_CERTIFICATE_CREDENTIAL1)

[IKEEXT_CERTIFICATE_CREDENTIAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_certificate_credential0)を使用できます。

### 構文

```cpp
typedef struct IKEEXT_CERTIFICATE_CREDENTIAL1_ {
  FWP_BYTE_BLOB subjectName;
  FWP_BYTE_BLOB certHash;
  UINT32        flags;
  FWP_BYTE_BLOB certificate;
} IKEEXT_CERTIFICATE_CREDENTIAL1;
```

### メンバー

`subjectName`

認証に使用される証明書のエンコードされたサブジェクト名。 エンコードされた名前を文字列に変換するには、 [CertNameToStr](https://learn.microsoft.com/ja-jp/windows/desktop/api/wincrypt/nf-wincrypt-certnametostra) を使用します。

詳細については、「 [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob) 」を参照してください。

`certHash`

証明書の SHA 拇印。

詳細については、「 [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob) 」を参照してください。

`flags`

指定できる値

##### IKEEXT\_CERT\_CREDENTIAL\_FLAG\_NAP\_CERT

`certificate`

エンコードされた証明書。 [CertCreateCertificateContext](https://learn.microsoft.com/ja-jp/windows/desktop/api/wincrypt/nf-wincrypt-certcreatecertificatecontext) を使用して、エンコードされた証明書から証明書コンテキストを作成します。

詳細については、「 [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob) 」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_criteria0"} -->
## IKEEXT_CERTIFICATE_CRITERIA0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_criteria0
- Summary: 認証方法に適用する一連の条件が含まれます。

**IKEEXT\_CERTIFICATE\_CRITERIA0**構造体には、認証方法に適用する一連の条件が含まれています。

### 構文

```cpp
typedef struct IKEEXT_CERTIFICATE_CRITERIA0_ {
  FWP_BYTE_BLOB     certData;
  FWP_BYTE_BLOB     certHash;
  IKEEXT_CERT_EKUS0 *eku;
  IKEEXT_CERT_NAME0 *name;
  UINT32            flags;
} IKEEXT_CERTIFICATE_CRITERIA0;
```

### メンバー

`certData`

種類: [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob)

ルート証明書の X509/ASN.1 でエンコードされた名前。 Enterprise または信頼されたルート ストアの構成を指定する場合は、空にする必要があります。

`certHash`

種類: [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob)

終了証明書の ID、拇印、または HASH を表す 16 文字の 16 進数文字列。

`eku`

種類: [IKEEXT_CERT_EKUS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cert_ekus0)\*

エンド証明書の条件に対して選択された特定の拡張キー使用法 (EKU) オブジェクト識別子 (OID)。

`name`

種類: [IKEEXT_CERT_NAME0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cert_name0)\*

終了証明書の条件に対して選択された名前/サブジェクト。

`flags`

型: **UINT32**

システムで使用するために予約されています。

### 注釈

**certData** メンバーはルート証明書のエンコードされた名前を参照し、**certHash**、**eku**、**および name** メンバーは終了証明書の条件を参照します。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_cipher_algorithm0"} -->
## IKEEXT_CIPHER_ALGORITHM0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cipher_algorithm0
- Summary: IKE/AuthIP 暗号化アルゴリズムに関する情報を格納します。

**IKEEXT\_CIPHER\_ALGORITHM0**構造体には、IKE/AuthIP 暗号化アルゴリズムに関する情報が格納されます。

### 構文

```cpp
typedef struct IKEEXT_CIPHER_ALGORITHM0_ {
  IKEEXT_CIPHER_TYPE algoIdentifier;
  UINT32             keyLen;
  UINT32             rounds;
} IKEEXT_CIPHER_ALGORITHM0;
```

### メンバー

`algoIdentifier`

暗号化アルゴリズムの種類。

詳細については、「 [IKEEXT_CIPHER_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_cipher_type) 」を参照してください。

`keyLen`

未使用のパラメーターは、常に 0 に設定します。

`rounds`

未使用のパラメーターは、常に 0 に設定します。

### 注釈

**IKEEXT\_CIPHER\_ALGORITHM0** は、IKEEXT\_CIPHER\_ALGORITHMの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_common_statistics0"} -->
## IKEEXT_COMMON_STATISTICS0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_common_statistics0
- Summary: IKE と Authip に共通するさまざまな統計。 (IKEEXT_COMMON_STATISTICS0)

**IKEEXT\_COMMON\_STATISTICS0**構造体には、IKE と Authip に共通するさまざまな統計情報が含まれています。 [IKEEXT_COMMON_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_common_statistics1) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_COMMON_STATISTICS0_ {
  IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS0 v4Statistics;
  IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS0 v6Statistics;
  UINT32                                        totalPacketsReceived;
  UINT32                                        totalInvalidPacketsReceived;
  UINT32                                        currentQueuedWorkitems;
} IKEEXT_COMMON_STATISTICS0;
```

### メンバー

`v4Statistics`

IPv4 の一般的な統計情報。

詳細については、「 [IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_common_statistics0) 」を参照してください。

`v6Statistics`

IPv6 の一般的な統計情報。

詳細については、「 [IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_common_statistics0) 」を参照してください。

`totalPacketsReceived`

受信したパケットの合計数。

`totalInvalidPacketsReceived`

受信した無効なパケットの合計数。

`currentQueuedWorkitems`

キューに登録され、処理を待機している作業項目の現在の数。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_common_statistics1"} -->
## IKEEXT_COMMON_STATISTICS1 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_common_statistics1
- Summary: IKE、Authip、および IKEv2 に共通するさまざまな統計情報。

**IKEEXT\_COMMON\_STATISTICS1**構造体には、IKE、Authip、IKEv2 に共通するさまざまな統計情報が含まれています。 [IKEEXT_COMMON_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_common_statistics0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_COMMON_STATISTICS1_ {
  IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS1 v4Statistics;
  IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS1 v6Statistics;
  UINT32                                        totalPacketsReceived;
  UINT32                                        totalInvalidPacketsReceived;
  UINT32                                        currentQueuedWorkitems;
} IKEEXT_COMMON_STATISTICS1;
```

### メンバー

`v4Statistics`

IPv4 の一般的な統計情報。

詳細については、「 [IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_common_statistics1) 」を参照してください。

`v6Statistics`

IPv6 の一般的な統計情報。

詳細については、「 [IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_common_statistics1) 」を参照してください。

`totalPacketsReceived`

受信したパケットの合計数。

`totalInvalidPacketsReceived`

受信した無効なパケットの合計数。

`currentQueuedWorkitems`

キューに登録され、処理を待機している作業項目の現在の数。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_cookie_pair0"} -->
## IKEEXT_COOKIE_PAIR0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cookie_pair0
- Summary: IKE/Authip Cookie のペアを格納するために使用されます。

IKE/Authip Cookie のペアを格納するために使用される **IKEEXT\_COOKIE\_PAIR0** 構造。

### 構文

```cpp
typedef struct IKEEXT_COOKIE_PAIR0_ {
  IKEEXT_COOKIE initiator;
  IKEEXT_COOKIE responder;
} IKEEXT_COOKIE_PAIR0;
```

### メンバー

`initiator`

イニシエーター Cookie。 IKEEXT\_COOKIEは UINT64 です。

`responder`

レスポンダー Cookie。 IKEEXT\_COOKIEは UINT64 です。

### 解説

**IKEEXT\_COOKIE\_PAIR0** は、IKEEXT\_COOKIE\_PAIRの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_credential0"} -->
## IKEEXT_CREDENTIAL0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credential0
- Summary: 認証に使用される資格情報を格納するために使用されます。 (IKEEXT_CREDENTIAL0)

**IKEEXT\_CREDENTIAL0**構造体は、認証に使用される資格情報を格納するために使用されます。 [IKEEXT_CREDENTIAL1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential1) を使用できます。 Windows 8 の場合は、 [IKEEXT_CREDENTIAL2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential2) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_CREDENTIAL0_ {
  IKEEXT_AUTHENTICATION_METHOD_TYPE        authenticationMethodType;
  IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE impersonationType;
  union {
    IKEEXT_PRESHARED_KEY_AUTHENTICATION0 *presharedKey;
    IKEEXT_CERTIFICATE_CREDENTIAL0       *certificate;
    IKEEXT_NAME_CREDENTIAL0              *name;
  };
} IKEEXT_CREDENTIAL0;
```

### メンバー

`authenticationMethodType`

認証方法の種類。

詳細については、「 [IKEEXT_AUTHENTICATION_METHOD_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_method_type) 」を参照してください。

`impersonationType`

偽装の種類。

詳細については、「 [IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_impersonation_type) 」を参照してください。

`presharedKey`

**authenticationMethodType** が**IKEEXT\_PRESHARED\_KEY**されている場合に使用できます。

詳細については、「 [IKEEXT_PRESHARED_KEY_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_preshared_key_authentication0) 」を参照してください。

`certificate`

**authenticationMethodType** が次のいずれかの値である場合に使用できます。

**IKEEXT\_CERTIFICATE** **IKEEXT\_CERTIFICATE\_ECDSA\_P256** **IKEEXT\_CERTIFICATE\_ECDSA\_P384 IKEEXT\_SSL** **IKEEXT\_SSL\_ECDSA\_P256** **IKEEXT\_SSL\_ECDSA\_P384** **IKEEXT\_IPV6\_CGA** 詳細については、「[IKEEXT_CERTIFICATE_CREDENTIAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_certificate_credential0)」を参照してください。

`name`

**authenticationMethodType** が次のいずれかの値である場合に使用できます。

**IKEEXT\_KERBEROS** **IKEEXT\_NTML\_V2** 詳細については、「 [IKEEXT_NAME_CREDENTIAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_name_credential0) 」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_credential1"} -->
## IKEEXT_CREDENTIAL1 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credential1
- Summary: 認証に使用される資格情報を格納するために使用されます。 (IKEEXT_CREDENTIAL1)

**IKEEXT\_CREDENTIAL1**構造体は、認証に使用される資格情報を格納するために使用されます。 [IKEEXT_CREDENTIAL2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential2) を使用できます。 Windows Vista の場合は、 [IKEEXT_CREDENTIAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_CREDENTIAL1_ {
  IKEEXT_AUTHENTICATION_METHOD_TYPE        authenticationMethodType;
  IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE impersonationType;
  union {
    IKEEXT_PRESHARED_KEY_AUTHENTICATION1 *presharedKey;
    IKEEXT_CERTIFICATE_CREDENTIAL1       *certificate;
    IKEEXT_NAME_CREDENTIAL0              *name;
  };
} IKEEXT_CREDENTIAL1;
```

### メンバー

`authenticationMethodType`

認証方法の種類。

詳細については、「 [IKEEXT_AUTHENTICATION_METHOD_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_method_type) 」を参照してください。

`impersonationType`

偽装の種類。

詳細については、「 [IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_impersonation_type) 」を参照してください。

`presharedKey`

**authenticationMethodType** が**IKEEXT\_PRESHARED\_KEY**されている場合に使用できます。

詳細については、「 [IKEEXT_PRESHARED_KEY_AUTHENTICATION1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_preshared_key_authentication1) 」を参照してください。

`certificate`

**authenticationMethodType** が次のいずれかの値である場合に使用できます。

**IKEEXT\_CERTIFICATE** **IKEEXT\_CERTIFICATE\_ECDSA\_P256 IKEEXT\_CERTIFICATE\_ECDSA\_P384** **IKEEXT\_SSL** **IKEEXT\_SSL\_ECDSA\_P256** **IKEEXT\_SSL\_ECDSA\_P384** **IKEEXT\_IPV6\_CGA** 詳細については**、「**[IKEEXT_CERTIFICATE_CREDENTIAL1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_certificate_credential1)」を参照してください。

`name`

**authenticationMethodType** が次のいずれかの値である場合に使用できます。

**IKEEXT\_KERBEROS** **IKEEXT\_NTML\_V2** 詳細については、「 [IKEEXT_NAME_CREDENTIAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_name_credential0) 」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_credential2"} -->
## IKEEXT_CREDENTIAL2 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credential2
- Summary: 認証に使用される資格情報を格納するために使用されます。 (IKEEXT_CREDENTIAL2)

**IKEEXT\_CREDENTIAL2**構造体は、認証に使用される資格情報を格納するために使用されます。 [IKEEXT_CREDENTIAL1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential1) を使用できます。 Windows Vista の場合は、 [IKEEXT_CREDENTIAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_CREDENTIAL2_ {
  IKEEXT_AUTHENTICATION_METHOD_TYPE        authenticationMethodType;
  IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE impersonationType;
  union {
    IKEEXT_PRESHARED_KEY_AUTHENTICATION1 *presharedKey;
    IKEEXT_CERTIFICATE_CREDENTIAL1       *certificate;
    IKEEXT_NAME_CREDENTIAL0              *name;
  };
} IKEEXT_CREDENTIAL2;
```

### メンバー

`authenticationMethodType`

種類: **[IKEEXT_AUTHENTICATION_METHOD_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_method_type)**

認証方法の種類。

`impersonationType`

種類: **[IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_impersonation_type)**

偽装の種類。

`presharedKey`

種類: **[IKEEXT_PRESHARED_KEY_AUTHENTICATION1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_preshared_key_authentication1)\***

**authenticationMethodType** が**IKEEXT\_PRESHARED\_KEY**されている場合に使用できます。

`certificate`

種類: [IKEEXT_CERTIFICATE_CREDENTIAL1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_certificate_credential1)\*

**authenticationMethodType** が次のいずれかの値である場合に使用できます。

**IKEEXT\_SSL\_ECDSA\_P256** **IKEEXT\_SSL\_ECDSA\_P384 IKEEXT\_IPV6\_CGA** **IKEEXT\_CERTIFICATE\_ECDSA\_P256** **IKEEXT\_SSL** **IKEEXT\_CERTIFICATE\_ECDSA\_P384** **IKEEXT\_CERTIFICATE**

`name`

種類: [IKEEXT_NAME_CREDENTIAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_name_credential0)\*

**authenticationMethodType** が次のいずれかの値である場合に使用できます。

**IKEEXT\_KERBEROS** **IKEEXT\_NTML\_V2** **IKEEXT\_RESERVED**

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_credential_pair0"} -->
## IKEEXT_CREDENTIAL_PAIR0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credential_pair0
- Summary: 認証に使用される資格情報を格納するために使用されます。 (IKEEXT_CREDENTIAL_PAIR0)

**IKEEXT\_CREDENTIAL\_PAIR0**構造体は、認証に使用される資格情報を格納するために使用されます。 [IKEEXT_CREDENTIAL_PAIR2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential_pair2) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_CREDENTIAL_PAIR0_ {
  IKEEXT_CREDENTIAL0 localCredentials;
  IKEEXT_CREDENTIAL0 peerCredentials;
} IKEEXT_CREDENTIAL_PAIR0;
```

### メンバー

`localCredentials`

認証に使用されるローカル資格情報。

詳細については、「 [IKEEXT_CREDENTIAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential0) 」を参照してください。

`peerCredentials`

認証に使用されるピア資格情報。

詳細については、「 [IKEEXT_CREDENTIAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential0) 」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_credential_pair1"} -->
## IKEEXT_CREDENTIAL_PAIR1 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credential_pair1
- Summary: 認証に使用される資格情報を格納するために使用されます。 (IKEEXT_CREDENTIAL_PAIR1)

**IKEEXT\_CREDENTIAL\_PAIR1**構造体は、認証に使用される資格情報を格納するために使用されます。 [IKEEXT_CREDENTIAL_PAIR2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential_pair2) を使用できます。 Windows Vista の場合は、 [IKEEXT_CREDENTIAL_PAIR0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential_pair0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_CREDENTIAL_PAIR1_ {
  IKEEXT_CREDENTIAL1 localCredentials;
  IKEEXT_CREDENTIAL1 peerCredentials;
} IKEEXT_CREDENTIAL_PAIR1;
```

### メンバー

`localCredentials`

認証に使用されるローカル資格情報。

詳細については、「 [IKEEXT_CREDENTIAL1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential1) 」を参照してください。

`peerCredentials`

認証に使用されるピア資格情報。

詳細については、「 [IKEEXT_CREDENTIAL1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential1) 」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_credential_pair2"} -->
## IKEEXT_CREDENTIAL_PAIR2 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credential_pair2
- Summary: 認証に使用される資格情報を格納するために使用されます。 (IKEEXT_CREDENTIAL_PAIR2)

**IKEEXT\_CREDENTIAL\_PAIR2**構造体は、認証に使用される資格情報を格納するために使用されます。 [IKEEXT_CREDENTIAL_PAIR1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential_pair1) を使用できます。 Windows Vista の場合は、 [IKEEXT_CREDENTIAL_PAIR0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential_pair0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_CREDENTIAL_PAIR2_ {
  IKEEXT_CREDENTIAL2 localCredentials;
  IKEEXT_CREDENTIAL2 peerCredentials;
} IKEEXT_CREDENTIAL_PAIR2;
```

### メンバー

`localCredentials`

種類: [IKEEXT_CREDENTIAL2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential2)

認証に使用されるローカル資格情報。

`peerCredentials`

種類: [IKEEXT_CREDENTIAL2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential2)

認証に使用されるピア資格情報。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_credentials0"} -->
## IKEEXT_CREDENTIALS0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credentials0
- Summary: 複数の資格情報ペアを格納するために使用されます。 (IKEEXT_CREDENTIALS0)

**IKEEXT\_CREDENTIALS0**構造は、複数の資格情報ペアを格納するために使用されます。[IKEEXT_CREDENTIALS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credentials1) を使用できます。 Windows 8の場合は、[IKEEXT_CREDENTIALS2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credentials2)を使用できます。

### 構文

```cpp
typedef struct IKEEXT_CREDENTIALS0_ {
  UINT32                  numCredentials;
  IKEEXT_CREDENTIAL_PAIR0 *credentials;
} IKEEXT_CREDENTIALS0;
```

### メンバー

`numCredentials`

配列内の [IKEEXT_CREDENTIAL_PAIR0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential_pair0) 構造体の数。

`credentials`

[size\_is(numCredentials)]

[IKEEXT_CREDENTIAL_PAIR0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential_pair0)構造体の配列へのポインター。

### 注釈

IKE のペアは 1 つだけです。

AuthIP には 1 つのペアがあり、EM が有効になっている場合は 2 つのペアがあります。

MM 認証は常にインデックス 0 です。

EM 認証が発生した場合、インデックス 1 です。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_credentials1"} -->
## IKEEXT_CREDENTIALS1 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credentials1
- Summary: 複数の資格情報ペアを格納するために使用されます。 (IKEEXT_CREDENTIALS1)

**IKEEXT\_CREDENTIALS1**構造体は、複数の資格情報ペアを格納するために使用されます。 [IKEEXT_CREDENTIALS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credentials0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_CREDENTIALS1_ {
  UINT32                  numCredentials;
  IKEEXT_CREDENTIAL_PAIR1 *credentials;
} IKEEXT_CREDENTIALS1;
```

### メンバー

`numCredentials`

配列内の [IKEEXT_CREDENTIAL_PAIR1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential_pair1) 構造体の数。

`credentials`

[size\_is(numCredentials)]

[IKEEXT_CREDENTIAL_PAIR1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential_pair1)構造体の配列へのポインター。

### 解説

IKE と IKEv2 のペアは 1 つだけです。

AuthIP には 1 つのペアがあり、EM が有効になっている場合は 2 つのペアがあります。

MM 認証は常にインデックス 0 です。

EM 認証が発生した場合、インデックス 1 です。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_credentials2"} -->
## IKEEXT_CREDENTIALS2 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_credentials2
- Summary: 複数の資格情報ペアを格納するために使用されます。 (IKEEXT_CREDENTIALS2)

**IKEEXT\_CREDENTIALS2**構造は、複数の資格情報ペアを格納するために使用されます。 [IKEEXT_CREDENTIALS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credentials1) を使用できます。 Windows Vista の場合は、 [IKEEXT_CREDENTIALS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credentials0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_CREDENTIALS2_ {
  UINT32                  numCredentials;
  IKEEXT_CREDENTIAL_PAIR2 *credentials;
} IKEEXT_CREDENTIALS2;
```

### メンバー

`numCredentials`

種類: **UINT32**

配列内の [IKEEXT_CREDENTIAL_PAIR2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential_pair2) 構造体の数。

`credentials`

種類: [IKEEXT_CREDENTIAL_PAIR2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential_pair2)\*

[size\_is(numCredentials)]

[IKEEXT_CREDENTIAL_PAIR2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credential_pair2)構造体の配列へのポインター。

### 注釈

IKE と IKEv2 のペアは 1 つだけです。

AuthIP には 1 つのペアがあり、EM が有効になっている場合は 2 つのペアがあります。

MM 認証は常にインデックス 0 です。

EM 認証が発生した場合、インデックス 1 です。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_eap_authentication0"} -->
## IKEEXT_EAP_AUTHENTICATION0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_eap_authentication0
- Summary: 拡張認証プロトコル (EAP) 認証に必要な情報を格納します。

**IKEEXT\_EAP\_AUTHENTICATION0**構造には、拡張認証プロトコル (EAP) 認証に必要な情報が格納されます。

この構造は IKEv2 にのみ適用されます。

### 構文

```cpp
typedef struct IKEEXT_EAP_AUTHENTICATION0__ {
  UINT32 flags;
} IKEEXT_EAP_AUTHENTICATION0;
```

### メンバー

`flags`

次の値の組み合わせ。

| 事前共有キー認証フラグ。 | 説明 |
| --- | --- |
| - **IKEEXT\_EAP\_FLAG\_LOCAL\_AUTH\_ONLY** | リモート コンピューターに対するローカル コンピューターの認証にのみ EAP 認証を使用するように指定します。 |
| - **IKEEXT\_EAP\_FLAG\_REMOTE\_AUTH\_ONLY** | EAP 認証は、ローカル コンピューターに対するリモート コンピューターの認証にのみ使用されるように指定します。 |

### 解説

**IKEEXT\_EAP\_AUTHENTICATION0** は、IKEEXT\_EAP\_AUTHENTICATIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_em_policy0"} -->
## IKEEXT_EM_POLICY0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_em_policy0
- Summary: AuthIP の拡張モード ネゴシエーション ポリシーを格納するために使用されます。 (IKEEXT_EM_POLICY0)

**IKEEXT\_EM\_POLICY0**構造は、AuthIP の拡張モード ネゴシエーション ポリシーを格納するために使用されます。 [IKEEXT_EM_POLICY2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_em_policy2) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_EM_POLICY0_ {
  UINT32                                   numAuthenticationMethods;
  IKEEXT_AUTHENTICATION_METHOD0            *authenticationMethods;
  IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE initiatorImpersonationType;
} IKEEXT_EM_POLICY0;
```

### メンバー

`numAuthenticationMethods`

配列内の認証方法の数。

`authenticationMethods`

size\_is(numAuthenticationMethods)

[IKEEXT_AUTHENTICATION_METHOD0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_authentication_method0)で指定された、受け入れ可能な認証方法の配列。

`initiatorImpersonationType`

偽装の種類。

詳細については、「 [IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_impersonation_type) 」を参照してください。

### 注釈

AuthIP にのみ適用されます。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_em_policy1"} -->
## IKEEXT_EM_POLICY1 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_em_policy1
- Summary: AuthIP の拡張モード ネゴシエーション ポリシーを格納するために使用されます。 (IKEEXT_EM_POLICY1)

**IKEEXT\_EM\_POLICY1**構造体は、AuthIP の拡張モード ネゴシエーション ポリシーを格納するために使用されます。 [IKEEXT_EM_POLICY2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_em_policy2) を使用できます。 Windows Vista の場合は、 [IKEEXT_EM_POLICY0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_em_policy0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_EM_POLICY1_ {
  UINT32                                   numAuthenticationMethods;
  IKEEXT_AUTHENTICATION_METHOD1            *authenticationMethods;
  IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE initiatorImpersonationType;
} IKEEXT_EM_POLICY1;
```

### メンバー

`numAuthenticationMethods`

配列内の認証方法の数。

`authenticationMethods`

size\_is(numAuthenticationMethods)

[IKEEXT_AUTHENTICATION_METHOD1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_authentication_method1)で指定された、受け入れ可能な認証方法の配列。

`initiatorImpersonationType`

偽装の種類。

詳細については、「 [IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_impersonation_type) 」を参照してください。

### 注釈

AuthIP にのみ適用されます。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_em_policy2"} -->
## IKEEXT_EM_POLICY2 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_em_policy2
- Summary: AuthIP の拡張モード ネゴシエーション ポリシーを格納するために使用されます。 (IKEEXT_EM_POLICY2)

**IKEEXT\_EM\_POLICY2**構造体は、AuthIP の拡張モード ネゴシエーション ポリシーを格納するために使用されます。 [IKEEXT_EM_POLICY0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_em_policy0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_EM_POLICY2_ {
  UINT32                                   numAuthenticationMethods;
  IKEEXT_AUTHENTICATION_METHOD2            *authenticationMethods;
  IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE initiatorImpersonationType;
} IKEEXT_EM_POLICY2;
```

### メンバー

`numAuthenticationMethods`

種類: **UINT32**

配列内の認証方法の数。

`authenticationMethods`

種類: [IKEEXT_AUTHENTICATION_METHOD2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_authentication_method2)\*

size\_is(numAuthenticationMethods)

受け入れ可能な認証方法の配列。

`initiatorImpersonationType`

種類: **[IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_impersonation_type)**

偽装の種類。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_integrity_algorithm0"} -->
## IKEEXT_INTEGRITY_ALGORITHM0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_integrity_algorithm0
- Summary: IKE/AuthIP ハッシュ アルゴリズムを格納します。

**IKEEXT\_INTEGRITY\_ALGORITHM0**構造体には、IKE/AuthIP ハッシュ アルゴリズムが格納されます。

### 構文

```cpp
typedef struct IKEEXT_INTEGRITY_ALGORITHM0_ {
  IKEEXT_INTEGRITY_TYPE algoIdentifier;
} IKEEXT_INTEGRITY_ALGORITHM0;
```

### メンバー

`algoIdentifier`

ハッシュ アルゴリズムの種類。

詳細については、「 [IKEEXT_INTEGRITY_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_integrity_type) 」を参照してください。

### 解説

**IKEEXT\_INTEGRITY\_ALGORITHM0** は、IKEEXT\_INTEGRITY\_ALGORITHMの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_common_statistics0"} -->
## IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_common_statistics0
- Summary: IKE と Authip に共通するさまざまな統計。 (IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS0)

**IKEEXT\_IP\_VERSION\_SPECIFIC\_COMMON\_STATISTICS0**構造体には、IKE と Authip に共通するさまざまな統計情報が含まれています。 [IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_ip_version_specific_common_statistics1) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS0_ {
  UINT32 totalSocketReceiveFailures;
  UINT32 totalSocketSendFailures;
} IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS0;
```

### メンバー

`totalSocketReceiveFailures`

UDP 500/4500 ソケット受信エラーの合計数。

`totalSocketSendFailures`

UDP 500/4500 ソケット送信エラーの合計数。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_common_statistics1"} -->
## IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS1 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_common_statistics1
- Summary: キー モジュールに共通するさまざまな統計情報 (IKE、Authip、IKEv2)。

**IKEEXT\_IP\_VERSION\_SPECIFIC\_COMMON\_STATISTICS1**構造体には、キーモジュール (IKE、Authip、IKEv2) に共通するさまざまな統計情報が含まれています。 [IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_ip_version_specific_common_statistics0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS1_ {
  UINT32 totalSocketReceiveFailures;
  UINT32 totalSocketSendFailures;
} IKEEXT_IP_VERSION_SPECIFIC_COMMON_STATISTICS1;
```

### メンバー

`totalSocketReceiveFailures`

UDP 500/4500 ソケット受信エラーの合計数。

`totalSocketSendFailures`

UDP 500/4500 ソケット送信エラーの合計数。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_keymodule_statistics0"} -->
## IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_keymodule_statistics0
- Summary: キーモジュールと IP バージョンに固有のさまざまな統計。

**IKEEXT\_IP\_VERSION\_SPECIFIC\_KEYMODULE\_STATISTICS0**構造体には、キーモジュールと IP バージョンに固有のさまざまな統計が含まれています。 [IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_ip_version_specific_keymodule_statistics1) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS0_ {
  UINT32 currentActiveMainModes;
  UINT32 totalMainModesStarted;
  UINT32 totalSuccessfulMainModes;
  UINT32 totalFailedMainModes;
  UINT32 totalResponderMainModes;
  UINT32 currentNewResponderMainModes;
  UINT32 currentActiveQuickModes;
  UINT32 totalQuickModesStarted;
  UINT32 totalSuccessfulQuickModes;
  UINT32 totalFailedQuickModes;
  UINT32 totalAcquires;
  UINT32 totalReinitAcquires;
  UINT32 currentActiveExtendedModes;
  UINT32 totalExtendedModesStarted;
  UINT32 totalSuccessfulExtendedModes;
  UINT32 totalFailedExtendedModes;
  UINT32 totalImpersonationExtendedModes;
  UINT32 totalImpersonationMainModes;
} IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS0;
```

### メンバー

`currentActiveMainModes`

アクティブなメイン モードの現在の数。

`totalMainModesStarted`

メイン モード ネゴシエーションの合計数。

`totalSuccessfulMainModes`

成功したメイン モード ネゴシエーションの合計数。

`totalFailedMainModes`

失敗したメイン モード ネゴシエーションの合計数。

`totalResponderMainModes`

ピアによって外部から開始されたメイン モード ネゴシエーションの合計数。

`currentNewResponderMainModes`

初期状態のままである、新しく作成されたレスポンダーのメイン モードの現在の数。

`currentActiveQuickModes`

アクティブなクイック モード CA の現在の数。

`totalQuickModesStarted`

クイック モード ネゴシエーションの合計数。

`totalSuccessfulQuickModes`

成功したクイック モード ネゴシエーションの合計数。

`totalFailedQuickModes`

失敗したクイック モード ネゴシエーションの合計数。

`totalAcquires`

BFE から受信した取得の合計数。

`totalReinitAcquires`

内部的に再開された取得の合計数。

`currentActiveExtendedModes`

アクティブな拡張モードの現在の数。

`totalExtendedModesStarted`

拡張モード ネゴシエーションの合計数。

`totalSuccessfulExtendedModes`

成功した拡張モード ネゴシエーションの合計数。

`totalFailedExtendedModes`

失敗した拡張モード ネゴシエーションの合計数。

`totalImpersonationExtendedModes`

偽装を使用した、成功した拡張モード ネゴシエーションの合計数。

`totalImpersonationMainModes`

偽装を使用したメイン モード モード ネゴシエーションが成功した合計数。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_keymodule_statistics1"} -->
## IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS1 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_keymodule_statistics1
- Summary: キー モジュール (IKE、Authip、IKEv2) と IP バージョンに固有のさまざまな統計情報。

**IKEEXT\_IP\_VERSION\_SPECIFIC\_KEYMODULE\_STATISTICS1**構造には、キー モジュール (IKE、Authip、IKEv2) および IP バージョンに固有のさまざまな統計情報が含まれています。
**IKEEXT\_IP\_VERSION\_SPECIFIC\_KEYMODULE\_STATISTICS1**は、Windows 7 以降で使用されるIKEEXT\_IP\_VERSION\_SPECIFIC\_KEYMODULE\_STATISTICSの特定の実装であることに**注意**してください。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows Vista の場合は、IKEEXT\_IP\_VERSION\_SPECIFIC\_KEYMODULE\_STATISTICS0を使用できます。
### 構文

```cpp
typedef struct IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS1_ {
  UINT32 currentActiveMainModes;
  UINT32 totalMainModesStarted;
  UINT32 totalSuccessfulMainModes;
  UINT32 totalFailedMainModes;
  UINT32 totalResponderMainModes;
  UINT32 currentNewResponderMainModes;
  UINT32 currentActiveQuickModes;
  UINT32 totalQuickModesStarted;
  UINT32 totalSuccessfulQuickModes;
  UINT32 totalFailedQuickModes;
  UINT32 totalAcquires;
  UINT32 totalReinitAcquires;
  UINT32 currentActiveExtendedModes;
  UINT32 totalExtendedModesStarted;
  UINT32 totalSuccessfulExtendedModes;
  UINT32 totalFailedExtendedModes;
  UINT32 totalImpersonationExtendedModes;
  UINT32 totalImpersonationMainModes;
} IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS1;
```

### メンバー

`currentActiveMainModes`

アクティブなメイン モードの CA の現在の数。

`totalMainModesStarted`

メイン モード ネゴシエーションの合計数。

`totalSuccessfulMainModes`

成功したメイン モード ネゴシエーションの合計数。

`totalFailedMainModes`

失敗したメイン モード ネゴシエーションの合計数。

`totalResponderMainModes`

ピアによって外部から開始されたメイン モード ネゴシエーションの合計数。

`currentNewResponderMainModes`

初期状態のままの新しく作成されたレスポンダー メイン モードの現在の数。

`currentActiveQuickModes`

アクティブなクイック モードの CA の現在の数。

`totalQuickModesStarted`

クイック モード ネゴシエーションの合計数。

`totalSuccessfulQuickModes`

成功したクイック モード ネゴシエーションの合計数。

`totalFailedQuickModes`

失敗したクイック モード ネゴシエーションの合計数。

`totalAcquires`

BFE から受信した取得の合計数。

`totalReinitAcquires`

内部的に再開された取得の合計数。

`currentActiveExtendedModes`

アクティブな拡張モードの CA の現在の数。

`totalExtendedModesStarted`

拡張モード ネゴシエーションの合計数。

`totalSuccessfulExtendedModes`

拡張モード ネゴシエーションが成功した合計数。

`totalFailedExtendedModes`

失敗した拡張モード ネゴシエーションの合計数。

`totalImpersonationExtendedModes`

偽装を使用した拡張モード ネゴシエーションが成功した合計数。

`totalImpersonationMainModes`

偽装を使用したメイン モード モード ネゴシエーションが成功した合計数。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_ipv6_cga_authentication0"} -->
## IKEEXT_IPV6_CGA_AUTHENTICATION0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ipv6_cga_authentication0
- Summary: IPV6 暗号化によって生成されたアドレス (CGA) 認証のさまざまなパラメーターを指定するために使用されます。

**IKEEXT\_IPV6\_CGA\_AUTHENTICATION0**構造は、IPV6 暗号化によって生成されたアドレス (CGA) 認証のさまざまなパラメーターを指定するために使用されます。

### 構文

```cpp
typedef struct IKEEXT_IPV6_CGA_AUTHENTICATION0_ {
  wchar_t          *keyContainerName;
  wchar_t          *cspName;
  UINT32           cspType;
  FWP_BYTE_ARRAY16 cgaModifier;
  BYTE             cgaCollisionCount;
} IKEEXT_IPV6_CGA_AUTHENTICATION0;
```

### メンバー

`keyContainerName`

CGA の生成に使用された公開キーと秘密キーのペアのキー コンテナー名。

[CRYPT_KEY_PROV_INFO](https://learn.microsoft.com/ja-jp/windows/desktop/api/wincrypt/ns-wincrypt-crypt_key_prov_info)構造体の **pwszContainerName** メンバーと同じセマンティクス。

`cspName`

キー コンテナーを格納する CSP の名前。 **NULL の**場合、既定のプロバイダーが使用されます。

[CRYPT_KEY_PROV_INFO](https://learn.microsoft.com/ja-jp/windows/desktop/api/wincrypt/ns-wincrypt-crypt_key_prov_info)構造体の **pwszProvName** メンバーと同じセマンティクス。

`cspType`

キー コンテナーを格納する CSP の種類。

[CRYPT_KEY_PROV_INFO](https://learn.microsoft.com/ja-jp/windows/desktop/api/wincrypt/ns-wincrypt-crypt_key_prov_info)構造体の **dwProvType** メンバーと同じセマンティクス。

`cgaModifier`

CGA 生成時に使用される修飾子を含む [FWP_BYTE_ARRAY16](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_array16) 構造体。

詳細については、「CGA RFC」を参照してください。

`cgaCollisionCount`

CGA 生成中に使用される競合数。

詳細については、「CGA RFC」を参照してください。

### 注釈

**IKEEXT\_IPV6\_CGA\_AUTHENTICATION0** は、IKEEXT\_IPV6\_CGA\_AUTHENTICATIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_kerberos_authentication0"} -->
## IKEEXT_KERBEROS_AUTHENTICATION0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_kerberos_authentication0
- Summary: 事前共有キー認証に必要な情報が含まれます。 (IKEEXT_KERBEROS_AUTHENTICATION0)

**IKEEXT\_KERBEROS\_AUTHENTICATION0**構造体には、事前共有キー認証に必要な情報が含まれています。 [IKEEXT_KERBEROS_AUTHENTICATION1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication1) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_KERBEROS_AUTHENTICATION0__ {
  UINT32 flags;
} IKEEXT_KERBEROS_AUTHENTICATION0;
```

### メンバー

`flags`

次の値の組み合わせ。

| Kerberos 認証フラグ | 説明 |
| --- | --- |
| - **IKEEXT\_KERB\_AUTH\_DISABLE\_INITIATOR\_TOKEN\_GENERATION** | ピアの名前文字列からピア トークンのイニシエーター生成を無効にします。 |
| - **IKEEXT\_KERB\_AUTH\_DONT\_ACCEPT\_EXPLICIT\_CREDENTIALS** | ピアが明示的な資格情報を使用している場合は、接続を拒否します。 <br>AuthIP にのみ適用されます。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_kerberos_authentication1"} -->
## IKEEXT_KERBEROS_AUTHENTICATION1 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_kerberos_authentication1
- Summary: 事前共有キー認証に必要な情報が含まれています。 (IKEEXT_KERBEROS_AUTHENTICATION1)

**IKEEXT\_KERBEROS\_AUTHENTICATION1**構造体には、事前共有キー認証に必要な情報が含まれています。 [IKEEXT_KERBEROS_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_eap_authentication0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_KERBEROS_AUTHENTICATION1__ {
  UINT32  flags;
  wchar_t *proxyServer;
} IKEEXT_KERBEROS_AUTHENTICATION1;
```

### メンバー

`flags`

型: **UINT32**

次の値の組み合わせ。

| Kerberos 認証フラグ | 意味 |
| --- | --- |
| - **IKEEXT\_KERB\_AUTH\_DISABLE\_INITIATOR\_TOKEN\_GENERATION** | ピアの名前文字列からのピア トークンのイニシエーター生成を無効にします。 |
| - **IKEEXT\_KERB\_AUTH\_DONT\_ACCEPT\_EXPLICIT\_CREDENTIALS** | ピアが明示的な資格情報を使用している場合は、接続を拒否します。 <br>AuthIP にのみ適用されます。 |
| - **IKEEXT\_KERB\_AUTH\_FORCE\_PROXY\_ON\_INITIATOR** | イニシエーターとして機能する場合は、Kerberos プロキシ サーバーを強制的に使用します。 |

`proxyServer`

種類: **wchar\_t\***

Kerberos プロキシ サーバー。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_keymodule_statistics0"} -->
## IKEEXT_KEYMODULE_STATISTICS0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_keymodule_statistics0
- Summary: キーモジュールに固有のさまざまな統計が含まれています。 (IKEEXT_KEYMODULE_STATISTICS0)

**IKEEXT\_KEYMODULE\_STATISTICS0**構造体には、キーモジュールに固有のさまざまな統計が含まれています。 [IKEEXT_KEYMODULE_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_keymodule_statistics1) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_KEYMODULE_STATISTICS0_ {
  IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS0 v4Statistics;
  IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS0 v6Statistics;
  UINT32                                           errorFrequencyTable[97];
  UINT32                                           mainModeNegotiationTime;
  UINT32                                           quickModeNegotiationTime;
  UINT32                                           extendedModeNegotiationTime;
} IKEEXT_KEYMODULE_STATISTICS0;
```

### メンバー

`v4Statistics`

IPv4 の一般的な統計情報。

詳細については、「 [IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_keymodule_statistics0) 」を参照してください。

`v6Statistics`

IPv6 の一般的な統計情報。

詳細については、「 [IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_keymodule_statistics0) 」を参照してください。

`errorFrequencyTable[97]`

ネゴシエーション中に発生したさまざまな IKE Win32 エラー コードの頻度を示す表。 エラー コードの範囲は、ERROR\_IPSEC\_IKE\_NEG\_STATUS\_BEGINからERROR\_IPSEC\_IKE\_NEG\_STATUS\_ENDまでです。

テーブル サイズ (IKEEXT\_ERROR\_CODE\_COUNT) は 84 (ERROR\_IPSEC\_IKE\_NEG\_STATUS\_END - ERROR\_IPSEC\_IKE\_NEG\_STATUS\_BEGIN) です。

`mainModeNegotiationTime`

現在のメイン モード ネゴシエーション時間。

`quickModeNegotiationTime`

現在のクイック モード ネゴシエーション時間。

`extendedModeNegotiationTime`

現在の拡張モード ネゴシエーション時間。 このメンバーは Authip にのみ適用されます。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_keymodule_statistics1"} -->
## IKEEXT_KEYMODULE_STATISTICS1 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_keymodule_statistics1
- Summary: キーモジュールに固有のさまざまな統計が含まれています。 (IKEEXT_KEYMODULE_STATISTICS1)

**IKEEXT\_KEYMODULE\_STATISTICS1**構造体には、キーモジュールに固有のさまざまな統計が含まれています。 [IKEEXT_KEYMODULE_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_keymodule_statistics0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_KEYMODULE_STATISTICS1_ {
  IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS1 v4Statistics;
  IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS1 v6Statistics;
  UINT32                                           errorFrequencyTable[97];
  UINT32                                           mainModeNegotiationTime;
  UINT32                                           quickModeNegotiationTime;
  UINT32                                           extendedModeNegotiationTime;
} IKEEXT_KEYMODULE_STATISTICS1;
```

### メンバー

`v4Statistics`

IPv4 の一般的な統計情報。

詳細については、「 [IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_keymodule_statistics1) 」を参照してください。

`v6Statistics`

IPv6 の一般的な統計情報。

詳細については、「 [IKEEXT_IP_VERSION_SPECIFIC_KEYMODULE_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ip_version_specific_keymodule_statistics1) 」を参照してください。

`errorFrequencyTable[97]`

ネゴシエーション中に発生したさまざまな IKE Win32 エラー コードの頻度を示す表。 エラー コードの範囲は、ERROR\_IPSEC\_IKE\_NEG\_STATUS\_BEGINからERROR\_IPSEC\_IKE\_NEG\_STATUS\_ENDまでです。

テーブル サイズ (IKEEXT\_ERROR\_CODE\_COUNT) は 84 (ERROR\_IPSEC\_IKE\_NEG\_STATUS\_END - ERROR\_IPSEC\_IKE\_NEG\_STATUS\_BEGIN) です。

`mainModeNegotiationTime`

現在のメイン モード ネゴシエーション時間。

`quickModeNegotiationTime`

現在のクイック モード ネゴシエーション時間。

`extendedModeNegotiationTime`

現在の拡張モード ネゴシエーション時間。 このメンバーは AuthIp にのみ適用されます。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_name_credential0"} -->
## IKEEXT_NAME_CREDENTIAL0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_name_credential0
- Summary: 資格情報名の情報を格納するために使用されます。

**IKEEXT\_NAME\_CREDENTIAL0**構造体は、資格情報の名前情報を格納するために使用されます。

### 構文

```cpp
typedef struct IKEEXT_NAME_CREDENTIAL0_ {
  wchar_t *principalName;
} IKEEXT_NAME_CREDENTIAL0;
```

### メンバー

`principalName`

プリンシパルの名前。

### 注釈

**IKEEXT\_NAME\_CREDENTIAL0** は、IKEEXT\_NAME\_CREDENTIALの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_ntlm_v2_authentication0"} -->
## IKEEXT_NTLM_V2_AUTHENTICATION0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ntlm_v2_authentication0
- Summary: Microsoft Windows NT LAN Manager (NTLM) V2 認証に必要な情報が含まれています。

**IKEEXT\_NTLM\_V2\_AUTHENTICATION0**構造体には、Microsoft Windows NT LAN Manager (NTLM) V2 認証に必要な情報が含まれています。

### 構文

```cpp
typedef struct IKEEXT_NTLM_V2_AUTHENTICATION0__ {
  UINT32 flags;
} IKEEXT_NTLM_V2_AUTHENTICATION0;
```

### メンバー

`flags`

使用できる値:

| NTLM 認証フラグ | 意味 |
| --- | --- |
| - **IKEEXT\_NTLM\_V2\_AUTH\_DONT\_ACCEPT\_EXPLICIT\_CREDENTIALS** | ピアが明示的な資格情報を使用している場合は、接続を拒否します。 |

### 注釈

**IKEEXT\_NTLM\_V2\_AUTHENTICATION0** は、IKEEXT\_NTLM\_V2\_AUTHENTICATIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_policy0"} -->
## IKEEXT_POLICY0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy0
- Summary: IKE/AuthIP メイン モード ネゴシエーション ポリシーを格納するために使用されます。 (IKEEXT_POLICY0)

**IKEEXT\_POLICY0**構造体は、IKE/AuthIP メイン モード ネゴシエーション ポリシーを格納するために使用されます。 [IKEEXT_POLICY1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_policy1) を使用できます。 Windows 8 の場合は、 [IKEEXT_POLICY2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_policy2) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_POLICY0_ {
  UINT32                                   softExpirationTime;
  UINT32                                   numAuthenticationMethods;
  IKEEXT_AUTHENTICATION_METHOD0            *authenticationMethods;
  IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE initiatorImpersonationType;
  UINT32                                   numIkeProposals;
  IKEEXT_PROPOSAL0                         *ikeProposals;
  UINT32                                   flags;
  UINT32                                   maxDynamicFilters;
} IKEEXT_POLICY0;
```

### メンバー

`softExpirationTime`

未使用のパラメーターは、常に 0 に設定します。

`numAuthenticationMethods`

認証方法の数。

`authenticationMethods`

受け入れ可能な認証方法の配列。

詳細については、「 [IKEEXT_AUTHENTICATION_METHOD0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_authentication_method0) 」を参照してください。

`initiatorImpersonationType`

偽装の種類。 AuthIP にのみ適用されます。

詳細については、「 [IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_impersonation_type) 」を参照してください。

`numIkeProposals`

メイン モード提案の数。

`ikeProposals`

メイン モード提案の配列。

詳細については、「 [IKEEXT_PROPOSAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_proposal0) 」を参照してください。

`flags`

次の値の組み合わせ。

| IKE/AuthIP ポリシー フラグ | 説明 |
| --- | --- |
| - **IKEEXT\_POLICY\_FLAG\_DISABLE\_DIAGNOSTICS** | IKE/Authip の特殊な診断 モードを無効にします。 これにより、IKE/AuthIp がピアから認証されていない通知を受け入れたり、MS\_STATUS通知をピアに送信したりできなくなります。 |
| - **IKEEXT\_POLICY\_FLAG\_NO\_MACHINE\_LUID\_VERIFY** | マシン LUID の SA 検証を無効にします。 |
| - **IKEEXT\_POLICY\_FLAG\_NO\_IMPERSONATION\_LUID\_VERIFY** | マシン偽装 LUID の SA 検証を無効にします。 <br>AuthIP にのみ適用されます。 |
| - **IKEEXT\_POLICY\_FLAG\_ENABLE\_OPTIONAL\_DH** | ポリシーで構成されている内容に関係なく、DH を含まない DH 提案をレスポンダーが受け入れるようにします。 <br>AuthIP にのみ適用されます。 |

`maxDynamicFilters`

このポリシーを使用してネゴシエートされた SA に対して追加できる、リモート IP アドレスとトランスポート層ごとの動的 IPsec フィルターの最大数。

動的フィルターの追加を無効にするには、これを 0 に設定します。 イニシエーターによって提案された QM トラフィックがレスポンダーのトラフィック構成のサブセットである場合、動的フィルターは IKE/AuthIP によってレスポンダーに追加されます。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_policy1"} -->
## IKEEXT_POLICY1 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy1
- Summary: IKE/AuthIP メイン モード ネゴシエーション ポリシーを格納するために使用されます。 (IKEEXT_POLICY1)

**IKEEXT\_POLICY1**構造体は、IKE/AuthIP メイン モード ネゴシエーション ポリシーを格納するために使用されます。 [IKEEXT_POLICY0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_policy0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_POLICY1_ {
  UINT32                                   softExpirationTime;
  UINT32                                   numAuthenticationMethods;
  IKEEXT_AUTHENTICATION_METHOD1            *authenticationMethods;
  IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE initiatorImpersonationType;
  UINT32                                   numIkeProposals;
  IKEEXT_PROPOSAL0                         *ikeProposals;
  UINT32                                   flags;
  UINT32                                   maxDynamicFilters;
  UINT32                                   retransmitDurationSecs;
} IKEEXT_POLICY1;
```

### メンバー

`softExpirationTime`

IPsec ソフト SA の有効期間 (秒単位)。 呼び出し元はこれを 0 に設定する必要があります。

`numAuthenticationMethods`

認証方法の数。

`authenticationMethods`

許容される認証方法の配列。

詳細については、「 [IKEEXT_AUTHENTICATION_METHOD1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_authentication_method1) 」を参照してください。

`initiatorImpersonationType`

偽装の種類。 AuthIP にのみ適用されます。

詳細については、「 [IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_impersonation_type) 」を参照してください。

`numIkeProposals`

メイン モード提案の数。

`ikeProposals`

メイン モード提案の配列。

詳細については、「 [IKEEXT_PROPOSAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_proposal0) 」を参照してください。

`flags`

次の値の組み合わせ。

| IKE/AuthIP ポリシー フラグ | 説明 |
| --- | --- |
| - **IKEEXT\_POLICY\_FLAG\_DISABLE\_DIAGNOSTICS** | IKE/Authip の特殊な診断 モードを無効にします。 これにより、IKE/AuthIp がピアからの認証されていない通知を受け入れるか、MS\_STATUS通知をピアに送信できなくなります。 |
| - **IKEEXT\_POLICY\_FLAG\_NO\_MACHINE\_LUID\_VERIFY** | マシン LUID の SA 検証を無効にします。 |
| - **IKEEXT\_POLICY\_FLAG\_NO\_IMPERSONATION\_LUID\_VERIFY** | マシン偽装 LUID の SA 検証を無効にします。 |
| - **IKEEXT\_POLICY\_FLAG\_ENABLE\_OPTIONAL\_DH** | ポリシーで構成されている内容に関係なく、DH を含まない DH 提案をレスポンダーが受け入れるようにします。 このフラグは、AuthIP が使用されている場合にのみ有効です。 |

`maxDynamicFilters`

このポリシーを使用してネゴシエートされた SA に対して追加できる、リモート IP アドレスとトランスポート層ごとの動的 IPsec フィルターの最大数。

動的フィルターの追加を無効にするには、これを 0 に設定します。 イニシエーターによって提案された QM トラフィックがレスポンダーのトラフィック構成のサブセットである場合、動的フィルターは IKE/AuthIP によってレスポンダーに追加されます。

`retransmitDurationSecs`

SA がタイムアウトするまでに IKEv2 SA ネゴシエーション パケットが再送信される秒数。呼び出し元はこれを少なくとも 120 秒に設定する必要があります。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_policy2"} -->
## IKEEXT_POLICY2 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy2
- Summary: IKE/AuthIP メイン モード ネゴシエーション ポリシーを格納するために使用されます。 (IKEEXT_POLICY2)

**IKEEXT\_POLICY2**構造は、IKE/AuthIP メイン モード ネゴシエーション ポリシーを格納するために使用されます。 [IKEEXT_POLICY0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_policy0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_POLICY2_ {
  UINT32                                   softExpirationTime;
  UINT32                                   numAuthenticationMethods;
  IKEEXT_AUTHENTICATION_METHOD2            *authenticationMethods;
  IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE initiatorImpersonationType;
  UINT32                                   numIkeProposals;
  IKEEXT_PROPOSAL0                         *ikeProposals;
  UINT32                                   flags;
  UINT32                                   maxDynamicFilters;
  UINT32                                   retransmitDurationSecs;
} IKEEXT_POLICY2;
```

### Members

`softExpirationTime`

型: **UINT32**

IPsec ソフト SA の有効期間 (秒単位)。 呼び出し元はこれを 0 に設定する必要があります。

`numAuthenticationMethods`

型: **UINT32**

認証方法の数。

`authenticationMethods`

型: [IKEEXT_AUTHENTICATION_METHOD2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_authentication_method2)\*

受け入れ可能な認証方法の配列。

`initiatorImpersonationType`

型: **[IKEEXT_AUTHENTICATION_IMPERSONATION_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_impersonation_type)**

偽装の種類。 AuthIP にのみ適用されます。

`numIkeProposals`

型: **UINT32**

メイン モード提案の数。

`ikeProposals`

型: [IKEEXT_PROPOSAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_proposal0)\*

メイン モード提案の配列。

`flags`

型: **UINT32**

次の値の組み合わせ。

| IKE/AuthIP ポリシー フラグ | Meaning |
| --- | --- |
| - **IKEEXT\_POLICY\_FLAG\_DISABLE\_DIAGNOSTICS** | IKE/Authip の特殊な診断モードを無効にします。 これにより、IKE/AuthIp がピアから認証されていない通知を受け入れたり、MS\_STATUS通知をピアに送信したりできなくなります。 |
| - **IKEEXT\_POLICY\_FLAG\_NO\_MACHINE\_LUID\_VERIFY** | マシン LUID の SA 検証を無効にします。 |
| - **IKEEXT\_POLICY\_FLAG\_NO\_IMPERSONATION\_LUID\_VERIFY** | マシン偽装 LUID の SA 検証を無効にします。 |
| - **IKEEXT\_POLICY\_FLAG\_ENABLE\_OPTIONAL\_DH** | ポリシーで構成されている内容に関係なく、レスポンダーが DH の提案 (DH なしを含む) を受け入れるようにします。 このフラグは、AuthIP が使用されている場合にのみ有効です。 |
| - **IKEEXT\_POLICY\_FLAG\_POINT\_TO\_SITE** | IKE ポリシーがポイント対サイト VPN 接続用であることを指定します。通常、仮想ネットワークに接続する個々のクライアントによって使用されます。 |

`maxDynamicFilters`

型: **UINT32**

このポリシーを使用してネゴシエートされた SA に対して追加できる、リモート IP アドレスとトランスポート層ごとの動的 IPsec フィルターの最大数。

動的フィルターの追加を無効にするには、これを 0 に設定します。 イニシエーターによって提案された QM トラフィックがレスポンダーのトラフィック構成のサブセットである場合、動的フィルターは、レスポンダーの IKE/AuthIP によって追加されます。

`retransmitDurationSecs`

型: **UINT32**

SA がタイムアウトするまでに IKEv2 SA ネゴシエーション パケットが再送信される秒数。呼び出し元はこれを少なくとも 120 秒に設定する必要があります。

### Requirements

| Requirement | 価値 |
| --- | --- |
| **サポートされる最小クライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_preshared_key_authentication0"} -->
## IKEEXT_PRESHARED_KEY_AUTHENTICATION0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_preshared_key_authentication0
- Summary: 事前共有キー認証に必要な情報を格納します。 (IKEEXT_PRESHARED_KEY_AUTHENTICATION0)

**IKEEXT\_PRESHARED\_KEY\_AUTHENTICATION0**構造には、事前共有キー認証に必要な情報が格納されます。 [IKEEXT_PRESHARED_KEY_AUTHENTICATION1](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication1) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_PRESHARED_KEY_AUTHENTICATION0__ {
  FWP_BYTE_BLOB presharedKey;
} IKEEXT_PRESHARED_KEY_AUTHENTICATION0;
```

### メンバー

`presharedKey`

[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob)によって指定された事前共有キー。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_preshared_key_authentication1"} -->
## IKEEXT_PRESHARED_KEY_AUTHENTICATION1 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_preshared_key_authentication1
- Summary: 事前共有キー認証に必要な情報を格納します。 (IKEEXT_PRESHARED_KEY_AUTHENTICATION1)

**IKEEXT\_PRESHARED\_KEY\_AUTHENTICATION1**構造には、事前共有キー認証に必要な情報が格納されます。 [IKEEXT_PRESHARED_KEY_AUTHENTICATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_eap_authentication0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_PRESHARED_KEY_AUTHENTICATION1__ {
  FWP_BYTE_BLOB presharedKey;
  UINT32        flags;
} IKEEXT_PRESHARED_KEY_AUTHENTICATION1;
```

### メンバー

`presharedKey`

[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob)によって指定された事前共有キー。

`flags`

次の値の組み合わせ。

| 事前共有キー認証フラグ | 意味 |
| --- | --- |
| - **IKEEXT\_PSK\_FLAG\_LOCAL\_AUTH\_ONLY** | 事前共有キー認証は、リモート コンピューターに対するローカル コンピューターの認証にのみ使用されるように指定します。 <br>IKEv2 にのみ適用されます。 |
| - **IKEEXT\_PSK\_FLAG\_REMOTE\_AUTH\_ONLY** | 事前共有キー認証は、ローカル コンピューターに対するリモート コンピューターの認証にのみ使用されるように指定します。 <br>IKEv2 にのみ適用されます。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_proposal0"} -->
## IKEEXT_PROPOSAL0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_proposal0
- Summary: IKE/AuthIP メイン モード提案を格納するために使用されます。

**IKEEXT\_PROPOSAL0**構造は、IKE/AuthIP メイン モード提案を格納するために使用されます。

### 構文

```cpp
typedef struct IKEEXT_PROPOSAL0_ {
  IKEEXT_CIPHER_ALGORITHM0    cipherAlgorithm;
  IKEEXT_INTEGRITY_ALGORITHM0 integrityAlgorithm;
  UINT32                      maxLifetimeSeconds;
  IKEEXT_DH_GROUP             dhGroup;
  UINT32                      quickModeLimit;
} IKEEXT_PROPOSAL0;
```

### メンバー

`cipherAlgorithm`

[IKEEXT_CIPHER_ALGORITHM0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cipher_algorithm0)によって指定された暗号化アルゴリズムのパラメーター。

`integrityAlgorithm`

[IKEEXT_INTEGRITY_ALGORITHM0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_integrity_algorithm0)で指定されたハッシュ アルゴリズムのパラメーター。

`maxLifetimeSeconds`

メイン モード セキュリティ アソシエーション (SA) の有効期間 (秒単位)。

`dhGroup`

[IKEEXT_DH_GROUP](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_dh_group)で指定された Diffie Hellman グループ。

`quickModeLimit`

このメイン モード SA から生成できる IPsec クイック モード SA の最大数。0 (ゼロ) は無限を意味します。

### 注釈

提案では、この提案から生成される可能性がある IKE/AuthIP メイン モード SA のさまざまなパラメーターについて説明します。

**IKEEXT\_PROPOSAL0** は、IKEEXT\_PROPOSALの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_reserved_authentication0"} -->
## IKEEXT_RESERVED_AUTHENTICATION0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_reserved_authentication0
- Summary: 内部使用のために予約されています。

**IKEEXT\_RESERVED\_AUTHENTICATION0**構造体は、内部使用のために予約されています。 使用しないでください。

### 構文

```cpp
typedef struct IKEEXT_RESERVED_AUTHENTICATION0__ {
  UINT32 flags;
} IKEEXT_RESERVED_AUTHENTICATION0;
```

### メンバー

`flags`

型: **UINT32**

次の値の組み合わせ。

| 値 | 説明 |
| --- | --- |
| - **IKEEXT\_RESERVED\_AUTH\_DISABLE\_INITIATOR\_TOKEN\_GENERATION** | 内部使用のために予約されています。 |

### 必要条件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_sa_details0"} -->
## IKEEXT_SA_DETAILS0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_sa_details0
- Summary: IKE、AuthIP、または IKEv2 セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。

**IKEEXT\_SA\_DETAILS0**構造体は、IKE、AuthIP、または IKEv2 セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 [IKEEXT_SA_DETAILS2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_sa_details2) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_SA_DETAILS0_ {
  UINT64                 saId;
  IKEEXT_KEY_MODULE_TYPE keyModuleType;
  FWP_IP_VERSION         ipVersion;
  union {
    IPSEC_V4_UDP_ENCAPSULATION0 *v4UdpEncapsulation;
  };
  IKEEXT_TRAFFIC0        ikeTraffic;
  IKEEXT_PROPOSAL0       ikeProposal;
  IKEEXT_COOKIE_PAIR0    cookiePair;
  IKEEXT_CREDENTIALS0    ikeCredentials;
  GUID                   ikePolicyKey;
  UINT64                 virtualIfTunnelId;
} IKEEXT_SA_DETAILS0;
```

### メンバー

`saId`

セキュリティアソシエーションを識別する LUID。

`keyModuleType`

キー モジュールの種類。

詳細については、「 [IKEEXT_KEY_MODULE_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_key_module_type) 」を参照してください。

`ipVersion`

[FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version)で指定された IP バージョン。

`v4UdpEncapsulation`

NAT が検出された場合、メイン モードに対応する UDP ポートを格納する、 [IPSEC_V4_UDP_ENCAPSULATION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_v4_udp_encapsulation0) 構造体を指します。

**ipVersion** が**FWP\_IP\_VERSION\_V4**されている場合に使用できます。

`ikeTraffic`

[IKEEXT_TRAFFIC0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_traffic0)で指定されたこの IKE SA に対応するトラフィック。

`ikeProposal`

IKEEXT\_PROPOSAL0で指定されたこの IKE SA に対応する[メイン](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_proposal0) モード提案。

`cookiePair`

[IKEEXT_COOKIE_PAIR0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cookie_pair0)で指定された SA Cookie。

`ikeCredentials`

[IKEEXT_CREDENTIALS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credentials0)で指定された SA の資格情報。

`ikePolicyKey`

この SA に対応するメイン モード ポリシー プロバイダー コンテキストの GUID。

`virtualIfTunnelId`

仮想インターフェイストンネリング状態への ID/ハンドル。

IKEv2 にのみ適用されます。

Windows 7、Windows Server 2008 R2 以降でのみ使用できます。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_sa_details1"} -->
## IKEEXT_SA_DETAILS1 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_sa_details1
- Summary: IKE、AuthIP、IKEv2 セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 (IKEEXT_SA_DETAILS1)

**IKEEXT\_SA\_DETAILS1**構造体は、IKE、AuthIP、IKEv2 セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 [IKEEXT_SA_DETAILS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_sa_details0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_SA_DETAILS1_ {
  UINT64                 saId;
  IKEEXT_KEY_MODULE_TYPE keyModuleType;
  FWP_IP_VERSION         ipVersion;
  union {
    IPSEC_V4_UDP_ENCAPSULATION0 *v4UdpEncapsulation;
  };
  IKEEXT_TRAFFIC0        ikeTraffic;
  IKEEXT_PROPOSAL0       ikeProposal;
  IKEEXT_COOKIE_PAIR0    cookiePair;
  IKEEXT_CREDENTIALS1    ikeCredentials;
  GUID                   ikePolicyKey;
  UINT64                 virtualIfTunnelId;
  FWP_BYTE_BLOB          correlationKey;
} IKEEXT_SA_DETAILS1;
```

### メンバー

`saId`

セキュリティアソシエーションを識別する LUID。

`keyModuleType`

キー モジュールの種類。

詳細については、「 [IKEEXT_KEY_MODULE_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_key_module_type) 」を参照してください。

`ipVersion`

[FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version)で指定された IP バージョン。

`v4UdpEncapsulation`

NAT が検出された場合、メイン モードに対応する UDP ポートを格納する、 [IPSEC_V4_UDP_ENCAPSULATION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_v4_udp_encapsulation0) 構造体を指します。

**ipVersion** が**FWP\_IP\_VERSION\_V4**されている場合に使用できます。

`ikeTraffic`

[IKEEXT_TRAFFIC0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_traffic0)で指定されたこの IKE SA に対応するトラフィック。

`ikeProposal`

IKEEXT\_PROPOSAL0で指定されたこの IKE SA に対応する[メイン](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_proposal0) モード提案。

`cookiePair`

[IKEEXT_COOKIE_PAIR0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cookie_pair0)で指定された SA Cookie。

`ikeCredentials`

[IKEEXT_CREDENTIALS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credentials1)で指定された SA の資格情報。

`ikePolicyKey`

この SA に対応するメイン モード ポリシー プロバイダー コンテキストの GUID。

`virtualIfTunnelId`

仮想インターフェイストンネリング状態への ID/ハンドル。 IKEv2 にのみ適用されます。

`correlationKey`

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_sa_details2"} -->
## IKEEXT_SA_DETAILS2 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_sa_details2
- Summary: IKE、AuthIP、および IKEv2 セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 (IKEEXT_SA_DETAILS2)

**IKEEXT\_SA\_DETAILS2**構造体は、IKE、AuthIP、および IKEv2 セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 [IKEEXT_SA_DETAILS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_sa_details1) を使用できます。 Windows Vista の場合は、 [IKEEXT_SA_DETAILS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_sa_details0) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_SA_DETAILS2_ {
  UINT64                 saId;
  IKEEXT_KEY_MODULE_TYPE keyModuleType;
  FWP_IP_VERSION         ipVersion;
  union {
    IPSEC_V4_UDP_ENCAPSULATION0 *v4UdpEncapsulation;
  };
  IKEEXT_TRAFFIC0        ikeTraffic;
  IKEEXT_PROPOSAL0       ikeProposal;
  IKEEXT_COOKIE_PAIR0    cookiePair;
  IKEEXT_CREDENTIALS2    ikeCredentials;
  GUID                   ikePolicyKey;
  UINT64                 virtualIfTunnelId;
  FWP_BYTE_BLOB          correlationKey;
} IKEEXT_SA_DETAILS2;
```

### メンバー

`saId`

型: **UINT64**

セキュリティ関連付けを識別する LUID。

`keyModuleType`

種類: [IKEEXT_KEY_MODULE_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ne-iketypes-ikeext_key_module_type)

キー モジュールの種類。

`ipVersion`

種類: [FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version)

IP バージョン。

`v4UdpEncapsulation`

種類: [IPSEC_V4_UDP_ENCAPSULATION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_v4_udp_encapsulation0)\*

NAT が検出された場合は、メイン モードに対応する UDP ポートを格納します。

**ipVersion** がFWP\_IP\_VERSION\_V4されている場合**に**使用できます。

`ikeTraffic`

種類: [IKEEXT_TRAFFIC0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_traffic0)

この IKE SA に対応するトラフィック。

`ikeProposal`

種類: [IKEEXT_PROPOSAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_proposal0)

この IKE SA に対応するメインモード提案。

`cookiePair`

種類: [IKEEXT_COOKIE_PAIR0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_cookie_pair0)

SA Cookie。

`ikeCredentials`

種類: [IKEEXT_CREDENTIALS2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_credentials2)

SA の資格情報。

`ikePolicyKey`

種類: **GUID**

この SA に対応するメイン モード ポリシー プロバイダー コンテキストの GUID。

`virtualIfTunnelId`

型: **UINT64**

仮想インターフェイスのトンネリング状態に対する ID/ハンドル。 IKEv2 にのみ適用されます。

`correlationKey`

種類: [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob)

外部アプリケーションがこの SA との交換を暗号化的にバインドできるようにするための認証から派生したキー。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_sa_enum_template0"} -->
## IKEEXT_SA_ENUM_TEMPLATE0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_sa_enum_template0
- Summary: IKE/AuthIP セキュリティ アソシエーション (CA) を列挙するために使用される列挙テンプレートです。

**IKEEXT\_SA\_ENUM\_TEMPLATE0**構造体は、IKE/AuthIP セキュリティ アソシエーション (CA) を列挙するために使用される列挙テンプレートです。

### 構文

```cpp
typedef struct IKEEXT_SA_ENUM_TEMPLATE0_ {
  FWP_CONDITION_VALUE0 localSubNet;
  FWP_CONDITION_VALUE0 remoteSubNet;
  FWP_BYTE_BLOB        localMainModeCertHash;
} IKEEXT_SA_ENUM_TEMPLATE0;
```

### メンバー

`localSubNet`

ローカル アドレスが指定されたサブネット上にある CA と一致します。 次のいずれかの型である必要があります。

- FWP\_UINT32
- FWP\_BYTE\_ARRAY16\_TYPE
- FWP\_V4\_ADDR\_MASK
- FWP\_V6\_ADDR\_MASK

 詳細については、[FWP\_CONDITION\_VALUE0](https://learn.microsoft.com/windows/desktop/api/fwptypes/ns-fwptypes-fwp\_condition\_value0) を参照してください。
`remoteSubNet`

リモート アドレスが指定されたサブネット上にある CA と一致します。 次のいずれかの型である必要があります。

- FWP\_UINT32
- FWP\_BYTE\_ARRAY16\_TYPE
- FWP\_V4\_ADDR\_MASK
- FWP\_V6\_ADDR\_MASK

 詳細については、[FWP\_CONDITION\_VALUE0](https://learn.microsoft.com/windows/desktop/api/fwptypes/ns-fwptypes-fwp\_condition\_value0) を参照してください。
`localMainModeCertHash`

一致するローカル メイン モードの SHA 拇印を持つ CA と一致します。 存在しない場合、このメンバーの長さは 0 になります。

詳細については、「 [FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob) 」を参照してください。

### 解説

**IKEEXT\_SA\_ENUM\_TEMPLATE0** は、IKEEXT\_SA\_ENUM\_TEMPLATEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_statistics0"} -->
## IKEEXT_STATISTICS0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_statistics0
- Summary: さまざまな IKE/AuthIP 統計を格納します。

**IKEEXT\_STATISTICS0**構造体には、さまざまな IKE/AuthIP 統計が格納されます。 [IKEEXT_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_statistics1) を使用できます。

### 構文

```cpp
typedef struct IKEEXT_STATISTICS0_ {
  IKEEXT_KEYMODULE_STATISTICS0 ikeStatistics;
  IKEEXT_KEYMODULE_STATISTICS0 authipStatistics;
  IKEEXT_COMMON_STATISTICS0    commonStatistics;
} IKEEXT_STATISTICS0;
```

### メンバー

`ikeStatistics`

IKE に固有の統計。

詳細については、「 [IKEEXT_KEYMODULE_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_keymodule_statistics0) 」を参照してください。

`authipStatistics`

AuthIP に固有の統計。

詳細については、「 [IKEEXT_KEYMODULE_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_keymodule_statistics0) 」を参照してください。

`commonStatistics`

IKE と AuthIP に共通の統計。

詳細については、「 [IKEEXT_COMMON_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_common_statistics0) 」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_statistics1"} -->
## IKEEXT_STATISTICS1 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_statistics1
- Summary: さまざまな IKE、AuthIP、および IKEv2 統計を格納します。

[IKEEXT_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_statistics0)構造体には、さまざまな IKE、AuthIP、および IKEv2 統計が格納されます。 [IKEEXT_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_statistics0) は、Windows 7 以降で使用されるIKEEXT\_STATISTICSの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows Vista の場合は、 **IKEEXT\_STATISTICS0** を使用できます。

### 構文

```cpp
typedef struct IKEEXT_STATISTICS1_ {
  IKEEXT_KEYMODULE_STATISTICS1 ikeStatistics;
  IKEEXT_KEYMODULE_STATISTICS1 authipStatistics;
  IKEEXT_KEYMODULE_STATISTICS1 ikeV2Statistics;
  IKEEXT_COMMON_STATISTICS1    commonStatistics;
} IKEEXT_STATISTICS1;
```

### メンバー

`ikeStatistics`

IKE に固有の統計。

詳細については、「 [IKEEXT_KEYMODULE_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_keymodule_statistics1) 」を参照してください。

`authipStatistics`

AuthIP に固有の統計。

詳細については、「 [IKEEXT_KEYMODULE_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_keymodule_statistics1) 」を参照してください。

`ikeV2Statistics`

IKEv2 に固有の統計。

詳細については、「 [IKEEXT_KEYMODULE_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_keymodule_statistics1) 」を参照してください。

`commonStatistics`

IKE、AuthIP、および IKEv2 に共通の統計。

詳細については、「 [IKEEXT_COMMON_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_common_statistics1) 」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/iketypes/ns-iketypes-ikeext_traffic0"} -->
## IKEEXT_TRAFFIC0 (iketypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_traffic0
- Summary: IKE/Authip トラフィックを指定します。

**IKEEXT\_TRAFFIC0**構造体は、IKE/Authip トラフィックを指定します。

### 構文

```cpp
typedef struct IKEEXT_TRAFFIC0_ {
  FWP_IP_VERSION ipVersion;
  union {
    UINT32 localV4Address;
    UINT8  localV6Address[16];
  };
  union {
    UINT32 remoteV4Address;
    UINT8  remoteV6Address[16];
  };
  UINT64         authIpFilterId;
} IKEEXT_TRAFFIC0;
```

### メンバー

`ipVersion`

[FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version)で指定された IP バージョン。

`localV4Address`

トラフィックのローカル アドレス。

**ipVersion** がFWP\_IP\_VERSION\_V4されている場合**に**使用できます。

`localV6Address[16]`

トラフィックのローカル アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されている場合に使用できます。

`remoteV4Address`

トラフィックのリモート アドレス。

**ipVersion** がFWP\_IP\_VERSION\_V4されている場合**に**使用できます。

`remoteV6Address[16]`

トラフィックのリモート アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されている場合に使用できます。

`authIpFilterId`

拡張モード (EM) フィルターに一致するクイック モード (QM) ポリシーから ID をフィルター処理します。

### 解説

**IKEEXT\_TRAFFIC0** は、IKEEXT\_TRAFFICの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | iketypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes"} -->
## Ipsectypes.h ヘッダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes

このヘッダーは、Windows フィルター プラットフォームで使用されます。 詳細については、次を参照してください。

- [Windows フィルタリング プラットフォーム](https://learn.microsoft.com/ja-jp/windows/win32/api/_fwp/)

ipsectypes.h には、次のプログラミング インターフェイスが含まれています。

### 構造

| - |
| --- |
| [IPSEC_ADDRESS_INFO0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_address_info0)モバイルの追加アドレス情報を格納するために使用されます。 |
| [IPSEC_AGGREGATE_DROP_PACKET_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_drop_packet_statistics0)集約された IPsec カーネル パケット ドロップ統計を格納します。IPSEC\_AGGREGATE\_DROP\_PACKET\_STATISTICS0は、Windows Vista で使用されるIPSEC\_AGGREGATE\_DROP\_PACKET\_STATISTICSの具体的な実装であることに注意してください。 |
| [IPSEC_AGGREGATE_DROP_PACKET_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_drop_packet_statistics1)集約された IPsec カーネル パケット ドロップ統計を格納します。 |
| [IPSEC_AGGREGATE_SA_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_sa_statistics0)集約された IPsec カーネル セキュリティ アソシエーション (SA) 統計情報を格納します。 |
| [IPSEC_AH_DROP_PACKET_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_ah_drop_packet_statistics0)IPsec AH ドロップ パケット統計情報を格納します。 |
| [IPSEC_AUTH_AND_CIPHER_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_auth_and_cipher_transform0)IPsec クイック モード ポリシーで SA 変換のハッシュと暗号化固有の情報を一緒に格納するために使用されます。 |
| [IPSEC_AUTH_TRANSFORM_ID0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_auth_transform_id0)IPsec セキュリティ アソシエーション (SA) で使用されるハッシュ アルゴリズムを一意に識別するために使用されます。 |
| [IPSEC_AUTH_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_auth_transform0)SA 変換のハッシュ固有の情報を指定します。 |
| [IPSEC_CIPHER_TRANSFORM_ID0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_cipher_transform_id0)IPsec SA で使用される暗号化アルゴリズムを一意に識別するために使用される情報を指定します。 |
| [IPSEC_CIPHER_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_cipher_transform0)SA 変換の暗号化固有の情報を IPsec クイック モード ポリシーに格納するために使用されます。 |
| [IPSEC_DOSP_OPTIONS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_options0)IPsec DoS Protection の構成パラメーターを格納するために使用されます。 |
| [IPSEC_DOSP_STATE_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_state_enum_template0)IPSEC\_DOSP\_STATE\_ENUM\_TEMPLATE0構造体。 |
| [IPSEC_DOSP_STATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_state0)IPsec DoS Protection の状態情報を格納するために使用されます。 |
| [IPSEC_DOSP_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_statistics0)IPSEC\_DOSP\_STATISTICS0構造体。 |
| [IPSEC_ESP_DROP_PACKET_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_esp_drop_packet_statistics0)ESP ドロップ パケット統計情報を格納します。 |
| [IPSEC_GETSPI0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_getspi0)IPSEC\_GETSPI0構造体には、IPsec ドライバーにセキュリティ パラメーター インデックス (SPI) を要求するときに指定する必要がある情報が含まれています。注 IPSEC\_GETSPI0は、Windows Vista で使用されるIPSEC\_GETSPIの具体的な実装です。 |
| [IPSEC_GETSPI1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_getspi1)IPSEC\_GETSPI1構造体には、IPsec ドライバーからセキュリティ パラメーター インデックス (SPI) を要求するときに指定する必要がある情報が含まれています。IPSEC\_GETSPI1は、Windows 7 以降で使用IPSEC\_GETSPIの具体的な実装であることに注意してください。 |
| [IPSEC_ID0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_id0)IPsec によって認証される ID に対応する情報が含まれます。 |
| [IPSEC_KEY_MANAGER0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_key_manager0)キー管理コールバックを IPsec に登録するために使用されます。 |
| [IPSEC_KEYING_POLICY0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keying_policy0)IPsec に対して試行されるキー モジュールの順序指定されていないセットを定義します。 (IPSEC\_KEYING\_POLICY0) |
| [IPSEC_KEYING_POLICY1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keying_policy1)IPsec に対して試行されるキー モジュールの順序指定されていないセットを定義します。 (IPSEC\_KEYING\_POLICY1) |
| [IPSEC_KEYMODULE_STATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keymodule_state0)インターネット プロトコル セキュリティ (IPsec) キーモジュール固有の情報を格納します。 |
| [IPSEC_PROPOSAL0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_proposal0)IPsec クイック モードの提案を格納するために使用します。 |
| [IPSEC_SA_AUTH_AND_CIPHER_INFORMATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_auth_and_cipher_information0)IPsec セキュリティ アソシエーション (SA) の認証アルゴリズムと暗号化アルゴリズムに関する情報を格納します。 |
| [IPSEC_SA_AUTH_INFORMATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_auth_information0)IPsec セキュリティ アソシエーション (SA) の認証アルゴリズムに関する情報を格納します。 |
| [IPSEC_SA_BUNDLE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_bundle0)IPsec セキュリティ アソシエーション (SA) バンドルに関する情報を格納するために使用されます。 (IPSEC\_SA\_BUNDLE0) |
| [IPSEC_SA_BUNDLE1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_bundle1)IPsec セキュリティ アソシエーション (SA) バンドルに関する情報を格納するために使用されます。 (IPSEC\_SA\_BUNDLE1) |
| [IPSEC_SA_CIPHER_INFORMATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_cipher_information0)IPsec セキュリティ アソシエーション (SA) の暗号化アルゴリズムに関する情報を格納します。 |
| [IPSEC_SA_CONTEXT_CHANGE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_change0)IPsec セキュリティ アソシエーション (SA) コンテキストの変更に関する情報が含まれます。 |
| [IPSEC_SA_CONTEXT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_enum_template0)セキュリティ関連付け (SA) コンテキストを列挙するために使用される列挙テンプレート。 |
| [IPSEC_SA_CONTEXT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_subscription0)特定の IPsec セキュリティ アソシエーション (SA) コンテキストに関する通知をサブスクライブするために使用される情報を格納します。 |
| [IPSEC_SA_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context0)受信と送信の SA ペアをカプセル化します。 |
| [IPSEC_SA_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context1)受信と送信のセキュリティ アソシエーション (SA) のペアをカプセル化します。 |
| [IPSEC_SA_DETAILS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_details0)IPsec セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 (IPSEC\_SA\_DETAILS0) |
| [IPSEC_SA_DETAILS1](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_details1)IPsec セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 (IPSEC\_SA\_DETAILS1) |
| [IPSEC_SA_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_enum_template0)IPsec セキュリティ 関連付け (CA) の列挙を制限するために使用されるテンプレートを指定します。 |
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
| [IPSEC_V4_UDP_ENCAPSULATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_v4_udp_encapsulation0)セキュリティ ペイロード (ESP) カプセル化カプセル化用のユーザー データグラム プロトコル (UDP) カプセル化ポートを格納します。 |

### 列挙

| - |
| --- |
| [IPSEC_AUTH_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_auth_type)データ配信元の認証と整合性保護のために IPsec SA で使用されるハッシュ アルゴリズムの種類を示します。 |
| [IPSEC_CIPHER_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_cipher_type)データ プライバシーのために IPsec SA で使用される暗号化アルゴリズムの種類を示します。 |
| [IPSEC_FAILURE_POINT](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_failure_point)IPsec が失敗した時点。 |
| [IPSEC_PFS_GROUP](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_pfs_group)クイック モード PFS (Perfect Forward Secrecy) に使用する Diffie Hellman アルゴリズムを指定します。 |
| [IPSEC_SA_CONTEXT_EVENT_TYPE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_sa_context_event_type0)IPsec セキュリティ アソシエーション (SA) コンテキスト変更イベントの種類を指定します。 |
| [IPSEC_TOKEN_MODE](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_token_mode)トークンを取得できるさまざまな IPsec モード。 |
| [IPSEC_TOKEN_PRINCIPAL](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_token_principal)アクセス トークン プリンシパル。 |
| [IPSEC_TOKEN_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_token_type)IPsec トークンの種類。 |
| [IPSEC_TRAFFIC_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_traffic_type)記述する IPsec トラフィックの種類を指定します。 |
| [IPSEC_TRANSFORM_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_transform_type)IPsec セキュリティ アソシエーション (SA) 変換の種類を示します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_auth_type"} -->
## IPSEC_AUTH_TYPE (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_auth_type
- Summary: データ配信元の認証と整合性保護のために IPsec SA で使用されるハッシュ アルゴリズムの種類を示します。

**IPSEC\_AUTH\_TYPE**列挙型は、データ配信元の認証と整合性保護のために IPsec SA で使用されるハッシュ アルゴリズムの種類を示します。

### 構文

```cpp
typedef enum IPSEC_AUTH_TYPE_ {
  IPSEC_AUTH_MD5 = 0,
  IPSEC_AUTH_SHA_1,
  IPSEC_AUTH_SHA_256,
  IPSEC_AUTH_AES_128,
  IPSEC_AUTH_AES_192,
  IPSEC_AUTH_AES_256,
  IPSEC_AUTH_MAX
} IPSEC_AUTH_TYPE;
```

### 定数

| - |
| --- |
| `IPSEC_AUTH_MD5`値: *0*MD5 ハッシュ アルゴリズムを指定します。 詳細については [、RFC 1321](https://www.ietf.org/rfc/rfc1321.txt) を参照してください。 |
| `IPSEC_AUTH_SHA_1`SHA 1 ハッシュ アルゴリズムを指定します。 詳細については、NIST、FIPS PUB 180-1 を参照してください。 |
| `IPSEC_AUTH_SHA_256`SHA 256 ハッシュ アルゴリズムを指定します。詳細については、「NIST、ドラフト FIPS PUB 180-2」を参照してください。**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| `IPSEC_AUTH_AES_128`128 ビット AES ハッシュ アルゴリズムを指定します。**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| `IPSEC_AUTH_AES_192`192 ビット AES ハッシュ アルゴリズムを指定します。**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| `IPSEC_AUTH_AES_256`256 ビットの AES ハッシュ アルゴリズムを指定します。**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| `IPSEC_AUTH_MAX`テスト目的の最大値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_cipher_type"} -->
## IPSEC_CIPHER_TYPE (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_cipher_type
- Summary: データ プライバシーのために IPsec SA で使用される暗号化アルゴリズムの種類を示します。

**IPSEC\_CIPHER\_TYPE**列挙型は、データ プライバシーのために IPsec SA で使用される暗号化アルゴリズムの種類を示します。

### 構文

```cpp
typedef enum IPSEC_CIPHER_TYPE_ {
  IPSEC_CIPHER_TYPE_DES = 1,
  IPSEC_CIPHER_TYPE_3DES,
  IPSEC_CIPHER_TYPE_AES_128,
  IPSEC_CIPHER_TYPE_AES_192,
  IPSEC_CIPHER_TYPE_AES_256,
  IPSEC_CIPHER_TYPE_MAX
} IPSEC_CIPHER_TYPE;
```

### 定数

| - |
| --- |
| `IPSEC_CIPHER_TYPE_DES`値: *1*DES 暗号化を指定します。 |
| `IPSEC_CIPHER_TYPE_3DES`3DES 暗号化を指定します。 |
| `IPSEC_CIPHER_TYPE_AES_128`AES-128 暗号化を指定します。 |
| `IPSEC_CIPHER_TYPE_AES_192`AES-192 暗号化を指定します。 |
| `IPSEC_CIPHER_TYPE_AES_256`AES-256 暗号化を指定します。 |
| `IPSEC_CIPHER_TYPE_MAX`テスト専用の最大値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_failure_point"} -->
## IPSEC_FAILURE_POINT (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_failure_point
- Summary: どの時点で IPsec が失敗したか。

**IPSEC\_FAILURE\_POINT**列挙型は、IPsec が失敗した時点を指定します。

### 構文

```cpp
typedef enum IPSEC_FAILURE_POINT_ {
  IPSEC_FAILURE_NONE = 0,
  IPSEC_FAILURE_ME,
  IPSEC_FAILURE_PEER,
  IPSEC_FAILURE_POINT_MAX
} IPSEC_FAILURE_POINT;
```

### 定数

| - |
| --- |
| `IPSEC_FAILURE_NONE`値: *0*IPsec は失敗していません。 |
| `IPSEC_FAILURE_ME`ローカル システムは障害ポイントです。 |
| `IPSEC_FAILURE_PEER`ピア システムは障害ポイントです。 |
| `IPSEC_FAILURE_POINT_MAX`テストのみの最大値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_pfs_group"} -->
## IPSEC_PFS_GROUP (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_pfs_group
- Summary: クイック モード PFS (Perfect Forward Secrecy) に使用する Diffie Hellman アルゴリズムを指定します。

**IPSEC\_PFS\_GROUP**列挙型は、クイック モード PFS (Perfect Forward Secrecy) に使用する Diffie Hellman アルゴリズムを指定します。

### 構文

```cpp
typedef enum IPSEC_PFS_GROUP_ {
  IPSEC_PFS_NONE = 0,
  IPSEC_PFS_1,
  IPSEC_PFS_2,
  IPSEC_PFS_2048,
  IPSEC_PFS_14,
  IPSEC_PFS_ECP_256,
  IPSEC_PFS_ECP_384,
  IPSEC_PFS_MM,
  IPSEC_PFS_24,
  IPSEC_PFS_MAX
} IPSEC_PFS_GROUP;
```

### 定数

| - |
| --- |
| `IPSEC_PFS_NONE`値: *0*クイック モード PFS を指定しません。 |
| `IPSEC_PFS_1`Diffie Hellman グループ 1 を指定します。 |
| `IPSEC_PFS_2`Diffie Hellman グループ 2 を指定します。 |
| `IPSEC_PFS_2048`Diffie Hellman グループ 14 を指定します。 |
| `IPSEC_PFS_14`Diffie Hellman グループ 14 を指定します。**メモ** このグループは、導入時に Diffie Hellman グループ 2048 と呼ばれます。 その後、名前は標準用語と一致するように変更されています。**メモ**Windows 8とWindows Server 2012でのみ使用できます。 |
| `IPSEC_PFS_ECP_256`Diffie Hellman ECP グループ 256 を指定します。 |
| `IPSEC_PFS_ECP_384`Diffie Hellman ECP グループ 384 を指定します。 |
| `IPSEC_PFS_MM`このクイック モードを含むメイン モードと同じ Diffie Hellman を使用します。 |
| `IPSEC_PFS_24`Diffie Hellman グループ 24 を指定します。**メモ**Windows 8とWindows Server 2012でのみ使用できます。 |
| `IPSEC_PFS_MAX`テストのみの最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_sa_context_event_type0"} -->
## IPSEC_SA_CONTEXT_EVENT_TYPE0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_sa_context_event_type0
- Summary: IPsec セキュリティ関連付け (SA) コンテキスト変更イベントの種類を指定します。

**IPSEC\_SA\_CONTEXT\_EVENT\_TYPE0**列挙は、IPsec セキュリティ関連付け (SA) コンテキスト変更イベントの種類を指定します。

### 構文

```cpp
typedef enum IPSEC_SA_CONTEXT_EVENT_TYPE0_ {
  IPSEC_SA_CONTEXT_EVENT_ADD = 1,
  IPSEC_SA_CONTEXT_EVENT_DELETE,
  IPSEC_SA_CONTEXT_EVENT_MAX
} IPSEC_SA_CONTEXT_EVENT_TYPE0;
```

### 定数

| - |
| --- |
| `IPSEC_SA_CONTEXT_EVENT_ADD`値: *1*新しい IPsec SA コンテキストが追加されました。 |
| `IPSEC_SA_CONTEXT_EVENT_DELETE`IPsec SA コンテキストが削除されました。 |
| `IPSEC_SA_CONTEXT_EVENT_MAX`テスト目的の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_token_mode"} -->
## IPSEC_TOKEN_MODE (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_token_mode
- Summary: トークンを取得できるさまざまな IPsec モード。

**IPSEC\_TOKEN\_MODE**列挙型は、トークンを取得できるさまざまな IPsec モードを指定します。

### 構文

```cpp
typedef enum IPSEC_TOKEN_MODE_ {
  IPSEC_TOKEN_MODE_MAIN = 0,
  IPSEC_TOKEN_MODE_EXTENDED,
  IPSEC_TOKEN_MODE_MAX
} IPSEC_TOKEN_MODE;
```

### 定数

| - |
| --- |
| `IPSEC_TOKEN_MODE_MAIN`値: *0*トークンは、メイン モードで取得されました。 |
| `IPSEC_TOKEN_MODE_EXTENDED`トークンは拡張モードで取得されました。 |
| `IPSEC_TOKEN_MODE_MAX`テストのみの最大値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_token_principal"} -->
## IPSEC_TOKEN_PRINCIPAL (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_token_principal
- Summary: アクセス トークン プリンシパル。

**IPSEC\_TOKEN\_PRINCIPAL**列挙型は、アクセス トークン プリンシパルを指定します。

### 構文

```cpp
typedef enum IPSEC_TOKEN_PRINCIPAL_ {
  IPSEC_TOKEN_PRINCIPAL_LOCAL = 0,
  IPSEC_TOKEN_PRINCIPAL_PEER,
  IPSEC_TOKEN_PRINCIPAL_MAX
} IPSEC_TOKEN_PRINCIPAL;
```

### 定数

| - |
| --- |
| `IPSEC_TOKEN_PRINCIPAL_LOCAL`値: *0*IPsec アクセス トークンのプリンシパルは "ローカル" です。 |
| `IPSEC_TOKEN_PRINCIPAL_PEER`IPsec アクセス トークンのプリンシパルは "ピア" です。 |
| `IPSEC_TOKEN_PRINCIPAL_MAX`テスト専用の最大値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_token_type"} -->
## IPSEC_TOKEN_TYPE (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_token_type
- Summary: IPsec トークンの種類。

**IPSEC\_TOKEN\_TYPE**列挙型は、IPsec トークンの種類を指定します。

### 構文

```cpp
typedef enum IPSEC_TOKEN_TYPE_ {
  IPSEC_TOKEN_TYPE_MACHINE = 0,
  IPSEC_TOKEN_TYPE_IMPERSONATION,
  IPSEC_TOKEN_TYPE_MAX
} IPSEC_TOKEN_TYPE;
```

### 定数

| - |
| --- |
| `IPSEC_TOKEN_TYPE_MACHINE`値: *0*マシン トークン。 |
| `IPSEC_TOKEN_TYPE_IMPERSONATION`偽装トークン。 |
| `IPSEC_TOKEN_TYPE_MAX`テストのみの最大値。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_traffic_type"} -->
## IPSEC_TRAFFIC_TYPE (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_traffic_type
- Summary: 記述する IPsec トラフィックの種類を指定します。

**IPSEC\_TRAFFIC\_TYPE**列挙型は、記述する IPsec トラフィックの種類を指定します。

### 構文

```cpp
typedef enum IPSEC_TRAFFIC_TYPE_ {
  IPSEC_TRAFFIC_TYPE_TRANSPORT = 0,
  IPSEC_TRAFFIC_TYPE_TUNNEL,
  IPSEC_TRAFFIC_TYPE_MAX
} IPSEC_TRAFFIC_TYPE;
```

### 定数

| - |
| --- |
| `IPSEC_TRAFFIC_TYPE_TRANSPORT`値: *0*トランスポート トラフィックを指定します。 |
| `IPSEC_TRAFFIC_TYPE_TUNNEL`トンネル トラフィックを指定します。 |
| `IPSEC_TRAFFIC_TYPE_MAX`テスト専用の最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_transform_type"} -->
## IPSEC_TRANSFORM_TYPE (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ne-ipsectypes-ipsec_transform_type
- Summary: IPsec セキュリティ関連付け (SA) 変換の種類を示します。

**IPSEC\_TRANSFORM\_TYPE**列挙型は、IPsec セキュリティ関連付け (SA) 変換の種類を示します。

### 構文

```cpp
typedef enum IPSEC_TRANSFORM_TYPE_ {
  IPSEC_TRANSFORM_AH = 1,
  IPSEC_TRANSFORM_ESP_AUTH,
  IPSEC_TRANSFORM_ESP_CIPHER,
  IPSEC_TRANSFORM_ESP_AUTH_AND_CIPHER,
  IPSEC_TRANSFORM_ESP_AUTH_FW,
  IPSEC_TRANSFORM_TYPE_MAX
} IPSEC_TRANSFORM_TYPE;
```

### 定数

| - |
| --- |
| `IPSEC_TRANSFORM_AH`値: *1*認証ヘッダー (AH) 変換を指定します。 |
| `IPSEC_TRANSFORM_ESP_AUTH`カプセル化セキュリティ ペイロード (ESP) 認証専用変換を指定します。 |
| `IPSEC_TRANSFORM_ESP_CIPHER`ESP 暗号変換を指定します。 |
| `IPSEC_TRANSFORM_ESP_AUTH_AND_CIPHER`ESP 認証と暗号変換を指定します。 |
| `IPSEC_TRANSFORM_ESP_AUTH_FW`最初のパケットを 2 回送信することを指定します。ESP/AH カプセル化では 1 回、クリア テキストでは 1 回です。 その後、セッション全体がクリア テキストで送信されます。初期パケットを使用すると、既存のファイアウォール規則を接続に適用できます。 後続のクリア テキスト データ ストリームを使用すると、仲介者はストリームを変更できます。**メモ** Windows Server 2008 R2、Windows 7 以降でのみ使用できます。 |
| `IPSEC_TRANSFORM_TYPE_MAX`テストのみの最大値。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_address_info0"} -->
## IPSEC_ADDRESS_INFO0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_address_info0
- Summary: モバイルの追加アドレス情報を格納するために使用されます。

**IPSEC\_ADDRESS\_INFO0**構造は、モバイルの追加アドレス情報を格納するために使用されます。

### 構文

```cpp
typedef struct IPSEC_ADDRESS_INFO0_ {
  UINT32           numV4Addresses;
  UINT32           *v4Addresses;
  UINT32           numV6Addresses;
  FWP_BYTE_ARRAY16 *v6Addresses;
} IPSEC_ADDRESS_INFO0;
```

### メンバー

`numV4Addresses`

**v4Addresses** メンバーに格納されている IPv4 アドレスの数。

`v4Addresses`

ピアに示す IPv4 ローカル アドレスの配列。

`numV6Addresses`

**v6Addresses** メンバーに格納されている IPv6 アドレスの数。

`v6Addresses`

ピアに示す IPv6 ローカル アドレスの配列。

### 解説

**IPSEC\_ADDRESS\_INFO0** は、IPSEC\_ADDRESS\_INFOの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_drop_packet_statistics0"} -->
## IPSEC_AGGREGATE_DROP_PACKET_STATISTICS0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_drop_packet_statistics0
- Summary: 集約された IPsec カーネル パケット ドロップ統計情報を格納します。注 IPSEC_AGGREGATE_DROP_PACKET_STATISTICS0は、Windows Vista で使用されるIPSEC_AGGREGATE_DROP_PACKET_STATISTICSの特定の実装です。

[IPSEC_AGGREGATE_DROP_PACKET_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_drop_packet_statistics1)を使用できます。

### 構文

```cpp
typedef struct IPSEC_AGGREGATE_DROP_PACKET_STATISTICS0_ {
  UINT32 invalidSpisOnInbound;
  UINT32 decryptionFailuresOnInbound;
  UINT32 authenticationFailuresOnInbound;
  UINT32 udpEspValidationFailuresOnInbound;
  UINT32 replayCheckFailuresOnInbound;
  UINT32 invalidClearTextInbound;
  UINT32 saNotInitializedOnInbound;
  UINT32 receiveOverIncorrectSaInbound;
  UINT32 secureReceivesNotMatchingFilters;
} IPSEC_AGGREGATE_DROP_PACKET_STATISTICS0;
```

### メンバー

`invalidSpisOnInbound`

受信での無効な SPI の数。

`decryptionFailuresOnInbound`

受信時の復号化エラーの数。

`authenticationFailuresOnInbound`

受信時の認証エラーの数。

`udpEspValidationFailuresOnInbound`

受信時の UDP ESP 検証エラーの数。

`replayCheckFailuresOnInbound`

受信時の再生チェックエラーの数。

`invalidClearTextInbound`

受信時の無効なクリア テキスト インスタンスの数。

`saNotInitializedOnInbound`

完全に初期化されていない CA で受信したパケットの受信ドロップの数。

`receiveOverIncorrectSaInbound`

特性がパケットと一致しなかった CA で受信したパケットの受信ドロップの数。

`secureReceivesNotMatchingFilters`

受信 IPsec トランスポート層フィルターと一致しなかった受信 IPsec セキュリティで保護されたパケットの数。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_drop_packet_statistics1"} -->
## IPSEC_AGGREGATE_DROP_PACKET_STATISTICS1 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_drop_packet_statistics1
- Summary: 集約された IPsec カーネル パケット ドロップ統計を格納します。

**IPSEC\_AGGREGATE\_DROP\_PACKET\_STATISTICS1**構造体には、集約された IPsec カーネル パケット ドロップ統計が格納されます。 [IPSEC_AGGREGATE_DROP_PACKET_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_drop_packet_statistics0) を使用できます。

### 構文

```cpp
typedef struct IPSEC_AGGREGATE_DROP_PACKET_STATISTICS1_ {
  UINT32 invalidSpisOnInbound;
  UINT32 decryptionFailuresOnInbound;
  UINT32 authenticationFailuresOnInbound;
  UINT32 udpEspValidationFailuresOnInbound;
  UINT32 replayCheckFailuresOnInbound;
  UINT32 invalidClearTextInbound;
  UINT32 saNotInitializedOnInbound;
  UINT32 receiveOverIncorrectSaInbound;
  UINT32 secureReceivesNotMatchingFilters;
  UINT32 totalDropPacketsInbound;
} IPSEC_AGGREGATE_DROP_PACKET_STATISTICS1;
```

### メンバー

`invalidSpisOnInbound`

受信時の無効な SPIs の数。

`decryptionFailuresOnInbound`

受信時の復号化エラーの数。

`authenticationFailuresOnInbound`

受信時の認証エラーの数。

`udpEspValidationFailuresOnInbound`

受信時の UDP ESP 検証エラーの数。

`replayCheckFailuresOnInbound`

受信時の再生チェックエラーの数。

`invalidClearTextInbound`

受信時の無効なクリア テキスト インスタンスの数。

`saNotInitializedOnInbound`

完全に初期化されていない CA で受信したパケットの受信ドロップの数。

`receiveOverIncorrectSaInbound`

特性がパケットと一致しなかった CA で受信したパケットの受信ドロップの数。

`secureReceivesNotMatchingFilters`

受信 IPsec トランスポート層フィルターに一致しなかった受信 IPsec で保護されたパケットの数。

`totalDropPacketsInbound`

すべてのパケットの受信ドロップの数。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_sa_statistics0"} -->
## IPSEC_AGGREGATE_SA_STATISTICS0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_sa_statistics0
- Summary: 集約された IPsec カーネル セキュリティ アソシエーション (SA) 統計情報を格納します。

**IPSEC\_AGGREGATE\_SA\_STATISTICS0**構造体には、集約された IPsec カーネル セキュリティ アソシエーション (SA) 統計情報が格納されます。

### 構文

```cpp
typedef struct IPSEC_AGGREGATE_SA_STATISTICS0_ {
  UINT32 activeSas;
  UINT32 pendingSaNegotiations;
  UINT32 totalSasAdded;
  UINT32 totalSasDeleted;
  UINT32 successfulRekeys;
  UINT32 activeTunnels;
  UINT32 offloadedSas;
} IPSEC_AGGREGATE_SA_STATISTICS0;
```

### メンバー

`activeSas`

アクティブな CA の数。

`pendingSaNegotiations`

保留中の SA ネゴシエーションの数。

`totalSasAdded`

追加された CA の合計数。

`totalSasDeleted`

削除された CA の合計数。

`successfulRekeys`

成功した再キーの数。

`activeTunnels`

アクティブなトンネルの数。

`offloadedSas`

オフロードされた CA の数。

### 解説

**IPSEC\_AGGREGATE\_SA\_STATISTICS0** は、IPSEC\_AGGREGATE\_SA\_STATISTICSの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_ah_drop_packet_statistics0"} -->
## IPSEC_AH_DROP_PACKET_STATISTICS0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_ah_drop_packet_statistics0
- Summary: IPsec AH ドロップ パケット統計情報を格納します。

**IPSEC\_AH\_DROP\_PACKET\_STATISTICS0**構造体には、IPsec AH ドロップ パケット統計情報が格納されます。

### 構文

```cpp
typedef struct IPSEC_AH_DROP_PACKET_STATISTICS0_ {
  UINT32 invalidSpisOnInbound;
  UINT32 authenticationFailuresOnInbound;
  UINT32 replayCheckFailuresOnInbound;
  UINT32 saNotInitializedOnInbound;
} IPSEC_AH_DROP_PACKET_STATISTICS0;
```

### メンバー

`invalidSpisOnInbound`

受信時の無効な SPIs の数。

`authenticationFailuresOnInbound`

受信時の認証エラーの数。

`replayCheckFailuresOnInbound`

受信時の再生チェックエラーの数。

`saNotInitializedOnInbound`

完全に初期化されていない CA で受信したパケットの受信ドロップの数。

### 解説

**IPSEC\_AH\_DROP\_PACKET\_STATISTICS0** は、IPSEC\_AH\_DROP\_PACKET\_STATISTICSの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_auth_and_cipher_transform0"} -->
## IPSEC_AUTH_AND_CIPHER_TRANSFORM0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_auth_and_cipher_transform0
- Summary: IPsec クイック モード ポリシーで SA 変換のハッシュと暗号化固有の情報を一緒に格納するために使用されます。

**IPSEC\_AUTH\_AND\_CIPHER\_TRANSFORM0**構造は、IPsec クイック モード ポリシーで SA 変換のハッシュと暗号化固有の情報を一緒に格納するために使用されます。

### 構文

```cpp
typedef struct IPSEC_AUTH_AND_CIPHER_TRANSFORM0_ {
  IPSEC_AUTH_TRANSFORM0   authTransform;
  IPSEC_CIPHER_TRANSFORM0 cipherTransform;
} IPSEC_AUTH_AND_CIPHER_TRANSFORM0;
```

### メンバー

`authTransform`

[IPSEC_AUTH_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_auth_transform0)で指定されたハッシュ固有の情報。

`cipherTransform`

[IPSEC_CIPHER_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_cipher_transform0)で指定された暗号化固有の情報。

### 解説

**IPSEC\_AUTH\_AND\_CIPHER\_TRANSFORM0** は、IPSEC\_AUTH\_AND\_CIPHER\_TRANSFORMの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_auth_transform0"} -->
## IPSEC_AUTH_TRANSFORM0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_auth_transform0
- Summary: SA 変換のハッシュ固有の情報を指定します。

**IPSEC\_AUTH\_TRANSFORM0**構造体は、SA 変換のハッシュ固有の情報を指定します。

### 構文

```cpp
typedef struct IPSEC_AUTH_TRANSFORM0_ {
  IPSEC_AUTH_TRANSFORM_ID0 authTransformId;
  IPSEC_CRYPTO_MODULE_ID   *cryptoModuleId;
} IPSEC_AUTH_TRANSFORM0;
```

### メンバー

`authTransformId`

[IPSEC_AUTH_TRANSFORM_ID0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_auth_transform_id0)で指定されたハッシュ アルゴリズムの識別子。

指定できる値

| 値 | 意味 |
| --- | --- |
| - **IPSEC\_AUTH\_TRANSFORM\_ID\_HMAC\_MD5\_96** | IPSEC\_AUTH\_MD5、IPSEC\_AUTH\_CONFIG\_HMAC\_MD5\_96 |
| - **IPSEC\_AUTH\_TRANSFORM\_ID\_HMAC\_SHA\_1\_96** | IPSEC\_AUTH\_SHA\_1、IPSEC\_AUTH\_CONFIG\_HMAC\_SHA\_1\_96 |
| - **IPSEC\_AUTH\_TRANSFORM\_ID\_HMAC\_SHA\_256\_128** | IPSEC\_AUTH\_SHA\_256、IPSEC\_AUTH\_CONFIG\_HMAC\_SHA\_256\_128**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| - **IPSEC\_AUTH\_TRANSFORM\_ID\_GCM\_AES\_128** | IPSEC\_AUTH\_AES\_128、IPSEC\_AUTH\_CONFIG\_GCM\_AES\_128**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| - **IPSEC\_AUTH\_TRANSFORM\_ID\_GCM\_AES\_192** | IPSEC\_AUTH\_AES\_192、IPSEC\_AUTH\_CONFIG\_GCM\_AES\_192**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| - **IPSEC\_AUTH\_TRANSFORM\_ID\_GCM\_AES\_256** | IPSEC\_AUTH\_AES\_256、IPSEC\_AUTH\_CONFIG\_GCM\_AES\_256**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |

`cryptoModuleId`

未使用のパラメーターは、常に NULL に設定 **します**。

### 注釈

**IPSEC\_AUTH\_TRANSFORM0** は、IPSEC\_AUTH\_TRANSFORMの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_auth_transform_id0"} -->
## IPSEC_AUTH_TRANSFORM_ID0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_auth_transform_id0
- Summary: IPsec セキュリティ関連付け (SA) で使用されるハッシュ アルゴリズムを一意に識別するために使用されます。

**IPSEC\_AUTH\_TRANSFORM\_ID0**構造は、IPsec セキュリティ関連付け (SA) で使用されるハッシュ アルゴリズムを一意に識別するために使用されます。

### 構文

```cpp
typedef struct IPSEC_AUTH_TRANSFORM_ID0_ {
  IPSEC_AUTH_TYPE   authType;
  IPSEC_AUTH_CONFIG authConfig;
} IPSEC_AUTH_TRANSFORM_ID0;
```

### メンバー

`authType`

[IPSEC_AUTH_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_auth_type)で指定されたハッシュ アルゴリズムの型。

`authConfig`

**UINT8** にマップされる**IPSEC\_AUTH\_CONFIG**によって指定された IPsec SA ハッシュ アルゴリズムの追加の構成情報。

指定できる値

| IPsec 認証の構成 | 説明 |
| --- | --- |
| - **IPSEC\_AUTH\_CONFIG\_HMAC\_MD5\_96** | HMAC (ハッシュ メッセージ認証コード) 秘密キー認証アルゴリズム。 <br>MD5 (メッセージ ダイジェスト) データ整合性とデータ配信元認証アルゴリズム。 |
| - **IPSEC\_AUTH\_CONFIG\_HMAC\_SHA\_1\_96** | HMAC 秘密鍵認証アルゴリズム。 <br>SHA-1 (セキュリティで保護されたハッシュ アルゴリズム) データ整合性とデータ配信元認証アルゴリズム。 |
| - **IPSEC\_AUTH\_CONFIG\_HMAC\_SHA\_256\_128** | HMAC 秘密鍵認証アルゴリズム。 <br>SHA-256 データ整合性とデータ配信元認証アルゴリズム。<br>**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| - **IPSEC\_AUTH\_CONFIG\_GCM\_AES\_128** | GCM (Galois カウンター モード) 秘密キー認証アルゴリズム。 <br>128 ビット キーを使用した AES(Advanced Encryption Standard) データ整合性とデータ配信元認証アルゴリズム。<br>**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| - **IPSEC\_AUTH\_CONFIG\_GCM\_AES\_192** | GCM 秘密鍵認証アルゴリズム。 <br>192 ビット キーを使用した AES データ整合性とデータ配信元認証アルゴリズム。<br>**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| - **IPSEC\_AUTH\_CONFIG\_GCM\_AES\_256** | GCM 秘密鍵認証アルゴリズム。 <br>256 ビット キーを使用した AES データ整合性とデータ配信元認証アルゴリズム。<br>**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |

### 解説

**IPSEC\_AUTH\_TRANSFORM\_ID0** は、IPSEC\_AUTH\_TRANSFORM\_IDの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_cipher_transform0"} -->
## IPSEC_CIPHER_TRANSFORM0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_cipher_transform0
- Summary: SA 変換の暗号化固有の情報を IPsec クイック モード ポリシーに格納するために使用されます。

**IPSEC\_CIPHER\_TRANSFORM0**構造は、SA 変換の暗号化固有の情報を IPsec クイック モード ポリシーに格納するために使用されます。

### 構文

```cpp
typedef struct IPSEC_CIPHER_TRANSFORM0_ {
  IPSEC_CIPHER_TRANSFORM_ID0 cipherTransformId;
  IPSEC_CRYPTO_MODULE_ID     *cryptoModuleId;
} IPSEC_CIPHER_TRANSFORM0;
```

### メンバー

`cipherTransformId`

[IPSEC_CIPHER_TRANSFORM_ID0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_cipher_transform_id0)で指定された暗号化アルゴリズムの識別子。

指定できる値

| 値 | 意味 |
| --- | --- |
| - **IPSEC\_CIPHER\_TRANSFORM\_ID\_CBC\_DES** | IPSEC\_CIPHER\_TYPE\_DES、IPSEC\_CIPHER\_CONFIG\_CBC\_DES |
| - **IPSEC\_CIPHER\_TRANSFORM\_ID\_CBC\_3DES** | IPSEC\_CIPHER\_TYPE\_3DES、IPSEC\_CIPHER\_CONFIG\_CBC\_3DES |
| - **IPSEC\_CIPHER\_TRANSFORM\_ID\_AES\_128** | IPSEC\_CIPHER\_TYPE\_AES\_128、IPSEC\_CIPHER\_CONFIG\_CBC\_AES\_128 |
| - **IPSEC\_CIPHER\_TRANSFORM\_ID\_AES\_192** | IPSEC\_CIPHER\_TYPE\_AES\_192、IPSEC\_CIPHER\_CONFIG\_CBC\_AES\_192 |
| - **IPSEC\_CIPHER\_TRANSFORM\_ID\_AES\_256** | IPSEC\_CIPHER\_TYPE\_AES\_256、IPSEC\_CIPHER\_CONFIG\_CBC\_AES\_256 |
| - **IPSEC\_CIPHER\_TRANSFORM\_ID\_GCM\_AES\_128** | IPSEC\_CIPHER\_TYPE\_AES\_128、IPSEC\_CIPHER\_CONFIG\_GCM\_AES\_128**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| - **IPSEC\_CIPHER\_TRANSFORM\_ID\_GCM\_AES\_192** | IPSEC\_CIPHER\_TYPE\_AES\_192、IPSEC\_CIPHER\_CONFIG\_GCM\_AES\_192**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
| - **IPSEC\_CIPHER\_TRANSFORM\_ID\_GCM\_AES\_256** | IPSEC\_CIPHER\_TYPE\_AES\_256、IPSEC\_CIPHER\_CONFIG\_GCM\_AES\_256**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |

`cryptoModuleId`

未使用のパラメーターは、常に NULL に設定 **します**。

### 注釈

**IPSEC\_CIPHER\_TRANSFORM0** は、IPSEC\_CIPHER\_TRANSFORMの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_cipher_transform_id0"} -->
## IPSEC_CIPHER_TRANSFORM_ID0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_cipher_transform_id0
- Summary: IPsec SA で使用される暗号化アルゴリズムを一意に識別するために使用される情報を指定します。

**IPSEC\_CIPHER\_TRANSFORM\_ID0**構造体は、IPsec SA で使用される暗号化アルゴリズムを一意に識別するために使用される情報を指定します。

### 構文

```cpp
typedef struct IPSEC_CIPHER_TRANSFORM_ID0_ {
  IPSEC_CIPHER_TYPE   cipherType;
  IPSEC_CIPHER_CONFIG cipherConfig;
} IPSEC_CIPHER_TRANSFORM_ID0;
```

### メンバー

`cipherType`

[IPSEC_CIPHER_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_cipher_type)で指定された暗号化アルゴリズムの種類。

`cipherConfig`

**UINT8** にマップされる**IPSEC\_CIPHER\_CONFIG**で指定された暗号化アルゴリズムの追加の構成情報。

指定できる値

| IPsec 暗号化の構成 | 説明 |
| --- | --- |
| - **IPSEC\_CIPHER\_CONFIG\_CBC\_DES** | DES (Data Encryption Standard) アルゴリズム。 <br>CBC (暗号ブロック チェーン) の動作モード。 |
| - **IPSEC\_CIPHER\_CONFIG\_CBC\_3DES** | 3DES アルゴリズム。 <br>CBC モードの操作。 |
| - **IPSEC\_CIPHER\_CONFIG\_CBC\_AES\_128** | AES-128 (Advanced Encryption Standard) アルゴリズム。 <br>CBC モードの操作。 |
| - **IPSEC\_CIPHER\_CONFIG\_CBC\_AES\_192** | AES-192 アルゴリズム。 <br>CBC モードの操作。 |
| - **IPSEC\_CIPHER\_CONFIG\_CBC\_AES\_256** | AES-256 アルゴリズム。 <br>CBC モードの操作。 |
| - **IPSEC\_CIPHER\_CONFIG\_GCM\_AES\_128** | AES-128 アルゴリズム。 <br>GCM (Galois カウンター モード) モードの動作。<br>**メモ** Windows Server 2008、WINDOWS Vista SP1 以降でのみ使用できます。 |
| - **IPSEC\_CIPHER\_CONFIG\_GCM\_AES\_192** | AES-192 アルゴリズム。 <br>GCM (Galois カウンター モード) モードの動作。<br>**メモ** Windows Server 2008、WINDOWS Vista SP1 以降でのみ使用できます。 |
| - **IPSEC\_CIPHER\_CONFIG\_GCM\_AES\_256** | AES-256 アルゴリズム。 <br>GCM (Galois カウンター モード) モードの動作。<br>**メモ** Windows Server 2008、WINDOWS Vista SP1 以降でのみ使用できます。 |

### 解説

**IPSEC\_CIPHER\_TRANSFORM\_ID0** は、IPSEC\_CIPHER\_TRANSFORM\_IDの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->
