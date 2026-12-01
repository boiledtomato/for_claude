# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Windows Filtering Platform API リファレンス (fwpmu / IPsec など) (part 4)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 69

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes"} -->
## Ipsectypes.h ヘッダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2019-01-11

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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
| - **IPSEC\_CIPHER\_TRANSFORM\_ID\_AES\_256 ** | IPSEC\_CIPHER\_TYPE\_AES\_256、IPSEC\_CIPHER\_CONFIG\_CBC\_AES\_256 |
| - **IPSEC\_CIPHER\_TRANSFORM\_ID\_GCM\_AES\_128 ** | IPSEC\_CIPHER\_TYPE\_AES\_128、IPSEC\_CIPHER\_CONFIG\_GCM\_AES\_128**メモ** Windows Server 2008、Windows Vista SP1 以降でのみ使用できます。 |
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_options0"} -->
## IPSEC_DOSP_OPTIONS0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_options0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec DoS Protection の構成パラメーターを格納するために使用されます。

**IPSEC\_DOSP\_OPTIONS0**構造体は、IPsec DoS Protection の構成パラメーターを格納するために使用されます。

### 構文

```cpp
typedef struct IPSEC_DOSP_OPTIONS0_ {
  UINT32               stateIdleTimeoutSeconds;
  UINT32               perIPRateLimitQueueIdleTimeoutSeconds;
  UINT8                ipV6IPsecUnauthDscp;
  UINT32               ipV6IPsecUnauthRateLimitBytesPerSec;
  UINT32               ipV6IPsecUnauthPerIPRateLimitBytesPerSec;
  UINT8                ipV6IPsecAuthDscp;
  UINT32               ipV6IPsecAuthRateLimitBytesPerSec;
  UINT8                icmpV6Dscp;
  UINT32               icmpV6RateLimitBytesPerSec;
  UINT8                ipV6FilterExemptDscp;
  UINT32               ipV6FilterExemptRateLimitBytesPerSec;
  UINT8                defBlockExemptDscp;
  UINT32               defBlockExemptRateLimitBytesPerSec;
  UINT32               maxStateEntries;
  UINT32               maxPerIPRateLimitQueues;
  UINT32               flags;
  UINT32               numPublicIFLuids;
  UINT64               *publicIFLuids;
  UINT32               numInternalIFLuids;
  UINT64               *internalIFLuids;
  FWP_V6_ADDR_AND_MASK publicV6AddrMask;
  FWP_V6_ADDR_AND_MASK internalV6AddrMask;
} IPSEC_DOSP_OPTIONS0;
```

### メンバー

`stateIdleTimeoutSeconds`

アイドル タイムアウトまでの秒数。 この値は 0 より大きくする必要があります。

`perIPRateLimitQueueIdleTimeoutSeconds`

IP レート制限キュー オブジェクトごとのアイドル タイムアウト。 この値は 0 より大きくする必要があります。

`ipV6IPsecUnauthDscp`

認証されていない受信 IPv6 IPsec トラフィックの DSCP マーキング。 この値は 63 以下である必要があります。 このカテゴリの DSCP マーキングを無効にするには、IPSEC\_DOSP\_DSCP\_DISABLE\_VALUEを指定します。

`ipV6IPsecUnauthRateLimitBytesPerSec`

認証されていない受信 IPv6 IPsec トラフィックのレート制限。 このカテゴリのレート制限を無効にするには、IPSEC\_DOSP\_RATE\_LIMIT\_DISABLE\_VALUEを指定します。

`ipV6IPsecUnauthPerIPRateLimitBytesPerSec`

内部 IP アドレスあたりの認証されていない受信 IPv6 IPsec トラフィックのレート制限。 このカテゴリのレート制限を無効にするには、IPSEC\_DOSP\_RATE\_LIMIT\_DISABLE\_VALUEを指定します。

`ipV6IPsecAuthDscp`

認証された受信 IPv6 IPsec トラフィックの DSCP マーキング。 値は 63 以下である必要があります。 このカテゴリの DSCP マーキングを無効にするには、IPSEC\_DOSP\_DSCP\_DISABLE\_VALUEを指定します。

`ipV6IPsecAuthRateLimitBytesPerSec`

認証された受信 IPv6 IPsec トラフィックのレート制限。 このカテゴリのレート制限を無効にするには、IPSEC\_DOSP\_RATE\_LIMIT\_DISABLE\_VALUEを指定します。

`icmpV6Dscp`

受信 ICMPv6 トラフィックの DSCP マーキング。 値は 63 以下である必要があります。 このカテゴリの DSCP マーキングを無効にするには、IPSEC\_DOSP\_DSCP\_DISABLE\_VALUEを指定します。

`icmpV6RateLimitBytesPerSec`

受信 ICMPv6 トラフィックのレート制限。 このカテゴリのレート制限を無効にするには、IPSEC\_DOSP\_RATE\_LIMIT\_DISABLE\_VALUEを指定します。

`ipV6FilterExemptDscp`

受信 IPv6 フィルター除外トラフィックの DSCP マーキング。 値は 63 以下である必要があります。 このカテゴリの DSCP マーキングを無効にするには、IPSEC\_DOSP\_DSCP\_DISABLE\_VALUEを指定します。

`ipV6FilterExemptRateLimitBytesPerSec`

受信 IPV6 フィルター除外トラフィックのレート制限。 このカテゴリのレート制限を無効にするには、IPSEC\_DOSP\_RATE\_LIMIT\_DISABLE\_VALUEを指定します。

`defBlockExemptDscp`

インバウンドデフォルトブロック除外トラフィックの DSCP マーキング。 値は 63 以下である必要があります。 このカテゴリの DSCP マーキングを無効にするには、IPSEC\_DOSP\_DSCP\_DISABLE\_VALUEを指定します。

`defBlockExemptRateLimitBytesPerSec`

受信の既定ブロック除外トラフィックのレート制限。 このカテゴリのレート制限を無効にするには、IPSEC\_DOSP\_RATE\_LIMIT\_DISABLE\_VALUEを指定します。

`maxStateEntries`

テーブル内の状態エントリの最大数。 値は 0 よりも大きくする必要があります。

`maxPerIPRateLimitQueues`

内部 IP アドレスあたりの受信認証されていない IPv6 IPsec トラフィックのレート制限キューの最大数。 値は 0 よりも大きくする必要があります。

`flags`

次の値の組み合わせ。

| IPsec DoS Protection オプション フラグ | 意味 |
| --- | --- |
| - **IPSEC\_DOSP\_FLAG\_ENABLE\_IKEV1** | IKEv1 キーモジュールを許可します。 既定では、ブロックされます。 |
| - **IPSEC\_DOSP\_FLAG\_ENABLE\_IKEV2** | IKEv2 キーモジュールを許可します。 既定では、ブロックされます。 |
| - **IPSEC\_DOSP\_FLAG\_DISABLE\_AUTHIP** | AuthIP キー モジュールをブロックします。 既定では、許可されています。 |
| - **IPSEC\_DOSP\_FLAG\_DISABLE\_DEFAULT\_BLOCK** | 一致するすべての IPv4 トラフィックと IPsec 以外の IPv6 トラフィックを許可します。 既定では、IPv6 ICMP を除くすべての IPv4 トラフィックと IPsecIPv6 以外のトラフィックはブロックされます。 |
| - **IPSEC\_DOSP\_FLAG\_FILTER\_BLOCK** | 一致するすべての IPv6 トラフィックをブロックします。 |
| - **IPSEC\_DOSP\_FLAG\_FILTER\_EXEMPT** | 一致するすべての IPv6 トラフィックを許可します。 |

`numPublicIFLuids`

DOS 保護を有効にする必要がある、インターネットに接続するパブリック インターフェイス識別子の数。

`publicIFLuids`

DOS 保護を有効にする必要がある、インターネットに接続するパブリック インターフェイス識別子の配列へのポインター。

`numInternalIFLuids`

DOS 保護を有効にする必要がある内部ネットワーク接続インターフェイス識別子の数。

`internalIFLuids`

DOS 保護を有効にする必要がある内部ネットワーク接続インターフェイス識別子の配列へのポインター。

`publicV6AddrMask`

[FWP_V6_ADDR_AND_MASK](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_v6_addr_and_mask)で指定されている、このポリシーのオプションのパブリック IPv6 アドレスまたはサブネット。

`internalV6AddrMask`

[FWP_V6_ADDR_AND_MASK](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_v6_addr_and_mask)で指定されている、このポリシーのオプションの内部 IPv6 アドレスまたはサブネット。

### 注釈

**IPSEC\_DOSP\_OPTIONS0** は、IPSEC\_DOSP\_OPTIONSの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_state0"} -->
## IPSEC_DOSP_STATE0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_state0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec DoS Protection の状態情報を格納するために使用されます。

**IPSEC\_DOSP\_STATE0**構造体は、IPsec DoS Protection の状態情報を格納するために使用されます。

### 構文

```cpp
typedef struct IPSEC_DOSP_STATE0_ {
  UINT8  publicHostV6Addr[16];
  UINT8  internalHostV6Addr[16];
  UINT64 totalInboundIPv6IPsecAuthPackets;
  UINT64 totalOutboundIPv6IPsecAuthPackets;
  UINT32 durationSecs;
} IPSEC_DOSP_STATE0;
```

### メンバー

`publicHostV6Addr[16]`

パブリック ホストの IPv6 アドレス。

`internalHostV6Addr[16]`

内部ホストの IPv6 アドレス。

`totalInboundIPv6IPsecAuthPackets`

状態エントリの作成後に許可された受信 IPv6 IPsec パケットの合計数。

`totalOutboundIPv6IPsecAuthPackets`

状態エントリの作成後に許可された送信 IPv6 IPsec パケットの合計数。

`durationSecs`

状態エントリが作成されてからの時間 (秒単位)。

### 注釈

**IPSEC\_DOSP\_STATE0** は、IPSEC\_DOSP\_STATEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_state_enum_template0"} -->
## IPSEC_DOSP_STATE_ENUM_TEMPLATE0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_state_enum_template0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPSEC_DOSP_STATE_ENUM_TEMPLATE0構造体。

**IPSEC\_DOSP\_STATE\_ENUM\_TEMPLATE0**構造体は、IPsec DoS Protection 状態エントリを列挙するために使用されます。

### 構文

```cpp
typedef struct IPSEC_DOSP_STATE_ENUM_TEMPLATE0_ {
  FWP_V6_ADDR_AND_MASK publicV6AddrMask;
  FWP_V6_ADDR_AND_MASK internalV6AddrMask;
} IPSEC_DOSP_STATE_ENUM_TEMPLATE0;
```

### メンバー

`publicV6AddrMask`

パブリック IPv6 アドレスを指定する [FWP_V6_ADDR_AND_MASK](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_v6_addr_and_mask) 構造体。

`internalV6AddrMask`

内部 IPv6 アドレスを指定する [FWP_V6_ADDR_AND_MASK](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_v6_addr_and_mask) 構造体。

### 解説

**IPSEC\_DOSP\_STATE\_ENUM\_TEMPLATE0** は、IPSEC\_DOSP\_STATE\_ENUM\_TEMPLATEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_statistics0"} -->
## IPSEC_DOSP_STATISTICS0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_statistics0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPSEC_DOSP_STATISTICS0構造体。

**IPSEC\_DOSP\_STATISTICS0**構造体は、IPsec DoS Protection の統計情報を格納するために使用されます。

### 構文

```cpp
typedef struct IPSEC_DOSP_STATISTICS0_ {
  UINT64 totalStateEntriesCreated;
  UINT64 currentStateEntries;
  UINT64 totalInboundAllowedIPv6IPsecUnauthPkts;
  UINT64 totalInboundRatelimitDiscardedIPv6IPsecUnauthPkts;
  UINT64 totalInboundPerIPRatelimitDiscardedIPv6IPsecUnauthPkts;
  UINT64 totalInboundOtherDiscardedIPv6IPsecUnauthPkts;
  UINT64 totalInboundAllowedIPv6IPsecAuthPkts;
  UINT64 totalInboundRatelimitDiscardedIPv6IPsecAuthPkts;
  UINT64 totalInboundOtherDiscardedIPv6IPsecAuthPkts;
  UINT64 totalInboundAllowedICMPv6Pkts;
  UINT64 totalInboundRatelimitDiscardedICMPv6Pkts;
  UINT64 totalInboundAllowedIPv6FilterExemptPkts;
  UINT64 totalInboundRatelimitDiscardedIPv6FilterExemptPkts;
  UINT64 totalInboundDiscardedIPv6FilterBlockPkts;
  UINT64 totalInboundAllowedDefBlockExemptPkts;
  UINT64 totalInboundRatelimitDiscardedDefBlockExemptPkts;
  UINT64 totalInboundDiscardedDefBlockPkts;
  UINT64 currentInboundIPv6IPsecUnauthPerIPRateLimitQueues;
} IPSEC_DOSP_STATISTICS0;
```

### メンバー

`totalStateEntriesCreated`

コンピューターが最後に起動されてから作成された状態エントリの合計数。

`currentStateEntries`

テーブル内の状態エントリの現在の数。

`totalInboundAllowedIPv6IPsecUnauthPkts`

コンピューターが最後に起動されてから許可された受信 IPv6 IPsec 認証されていないパケットの合計数。

`totalInboundRatelimitDiscardedIPv6IPsecUnauthPkts`

コンピューターが最後に起動されてからレート制限のために破棄された受信 IPv6 IPsec 認証されていないパケットの合計数。

`totalInboundPerIPRatelimitDiscardedIPv6IPsecUnauthPkts`

コンピューターが最後に起動されてから内部 IP アドレスレート制限によって破棄された受信 IPv6 IPsec 認証されていないパケットの合計数。

`totalInboundOtherDiscardedIPv6IPsecUnauthPkts`

コンピューターが最後に起動されてから他のすべての理由で破棄された受信 IPV6 IPsec 認証されていないパケットの合計数。

`totalInboundAllowedIPv6IPsecAuthPkts`

コンピューターが最後に起動されてから許可された受信 IPv6 IPsec 認証パケットの合計数。

`totalInboundRatelimitDiscardedIPv6IPsecAuthPkts`

コンピューターが最後に起動されてからレート制限のために破棄された受信 IPv6 IPsec 認証パケットの合計数。

`totalInboundOtherDiscardedIPv6IPsecAuthPkts`

コンピューターが最後に起動されてから他のすべての理由で破棄された受信 IPV6 IPsec 認証パケットの合計数。

`totalInboundAllowedICMPv6Pkts`

コンピューターが最後に起動されてから許可された受信 ICMPv6 パケットの合計数。

`totalInboundRatelimitDiscardedICMPv6Pkts`

コンピューターが最後に起動されてからレート制限のために破棄された受信 ICMPv6 パケットの合計数。

`totalInboundAllowedIPv6FilterExemptPkts`

コンピューターが最後に起動されてから許可された受信 IPv6 フィルター除外パケットの合計数。

`totalInboundRatelimitDiscardedIPv6FilterExemptPkts`

コンピューターが最後に起動されてからレート制限が原因で破棄された受信 IPv6 フィルター除外パケットの合計数。

`totalInboundDiscardedIPv6FilterBlockPkts`

コンピューターが最後に起動されてから破棄された受信 IPv6 フィルターブロックパケットの合計数。

`totalInboundAllowedDefBlockExemptPkts`

コンピューターが最後に起動されてから許可された受信の既定ブロック除外パケットの合計数。

`totalInboundRatelimitDiscardedDefBlockExemptPkts`

コンピューターが最後に起動されてからレート制限のために破棄された受信の既定ブロック除外パケットの合計数。

`totalInboundDiscardedDefBlockPkts`

コンピューターが最後に起動されてから破棄された受信既定ブロック パケットの合計数。

`currentInboundIPv6IPsecUnauthPerIPRateLimitQueues`

受信 IPv6 認証されていない IPsec トラフィックの内部 IP アドレスレート制限キューごとの現在の数。

### 解説

**IPSEC\_DOSP\_STATISTICS0** は、IPSEC\_DOSP\_STATISTICSの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_esp_drop_packet_statistics0"} -->
## IPSEC_ESP_DROP_PACKET_STATISTICS0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_esp_drop_packet_statistics0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: ESP ドロップ パケット統計情報を格納します。

**IPSEC\_ESP\_DROP\_PACKET\_STATISTICS0**構造体には、ESP ドロップ パケット統計情報が格納されます。

### 構文

```cpp
typedef struct IPSEC_ESP_DROP_PACKET_STATISTICS0_ {
  UINT32 invalidSpisOnInbound;
  UINT32 decryptionFailuresOnInbound;
  UINT32 authenticationFailuresOnInbound;
  UINT32 replayCheckFailuresOnInbound;
  UINT32 saNotInitializedOnInbound;
} IPSEC_ESP_DROP_PACKET_STATISTICS0;
```

### メンバー

`invalidSpisOnInbound`

受信での無効な SPI の数。

`decryptionFailuresOnInbound`

受信時の復号化エラーの数。

`authenticationFailuresOnInbound`

受信時の認証エラーの数。

`replayCheckFailuresOnInbound`

受信時の再生チェックエラーの数。

`saNotInitializedOnInbound`

完全に初期化されていない CA で受信したパケットの受信ドロップの数。

### 注釈

**IPSEC\_ESP\_DROP\_PACKET\_STATISTICS0** は、IPSEC\_ESP\_DROP\_PACKET\_STATISTICSの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_getspi0"} -->
## IPSEC_GETSPI0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_getspi0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPSEC_GETSPI0構造体には、IPsec ドライバーにセキュリティ パラメーター インデックス (SPI) を要求するときに指定する必要がある情報が含まれています。注 IPSEC_GETSPI0は、Windows Vista で使用されるIPSEC_GETSPIの具体的な実装です。

**IPSEC\_GETSPI0**構造体には、IPsec ドライバーにセキュリティ パラメーター インデックス (SPI) を要求するときに指定する必要がある情報が含まれています。 [IPSEC_GETSPI1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_getspi1) を使用できます。

### 構文

```cpp
typedef struct IPSEC_GETSPI0_ {
  IPSEC_TRAFFIC0         inboundIpsecTraffic;
  FWP_IP_VERSION         ipVersion;
  union {
    IPSEC_V4_UDP_ENCAPSULATION0 *inboundUdpEncapsulation;
  };
  IPSEC_CRYPTO_MODULE_ID *rngCryptoModuleID;
} IPSEC_GETSPI0;
```

### メンバー

`inboundIpsecTraffic`

受信 IPsec SA のトラフィック特性を記述する [IPSEC_TRAFFIC0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_traffic0) 構造体。

`ipVersion`

受信 IPsec トラフィックの IP バージョンを示す [FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version) 値。

`inboundUdpEncapsulation`

IPsec NAT トラバーサル (NATT) UDP カプセル化ポートを指定する省略可能な [IPSEC_V4_UDP_ENCAPSULATION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_v4_udp_encapsulation0) 構造体。

**ipVersion** が**FWP\_IP\_VERSION\_V4**されている場合に使用できます。

`rngCryptoModuleID`

使用されていません。 **IPSEC\_CRYPTO\_MODULE\_ID**は **GUID** 値です。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_getspi1"} -->
## IPSEC_GETSPI1 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_getspi1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPSEC_GETSPI1構造体には、IPsec ドライバーからセキュリティ パラメーター インデックス (SPI) を要求するときに指定する必要がある情報が含まれています。IPSEC_GETSPI1は、Windows 7 以降で使用IPSEC_GETSPIの具体的な実装であることに注意してください。

**IPSEC\_GETSPI1**構造体には、IPsec ドライバーにセキュリティ パラメーター インデックス (SPI) を要求するときに指定する必要がある情報が含まれています。 [IPSEC_GETSPI0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_getspi0) を使用できます。

### 構文

```cpp
typedef struct IPSEC_GETSPI1_ {
  IPSEC_TRAFFIC1         inboundIpsecTraffic;
  FWP_IP_VERSION         ipVersion;
  union {
    IPSEC_V4_UDP_ENCAPSULATION0 *inboundUdpEncapsulation;
  };
  IPSEC_CRYPTO_MODULE_ID *rngCryptoModuleID;
} IPSEC_GETSPI1;
```

### メンバー

`inboundIpsecTraffic`

受信 IPsec SA のトラフィック特性を記述する [IPSEC_TRAFFIC1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_traffic1) 構造体。

`ipVersion`

受信 IPsec トラフィックの IP バージョンを示す [FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version) 値。

`inboundUdpEncapsulation`

IPsec NAT トラバーサル (NATT) UDP カプセル化ポートを指定する省略可能な [IPSEC_V4_UDP_ENCAPSULATION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_v4_udp_encapsulation0) 構造体。

**ipVersion** が**FWP\_IP\_VERSION\_V4**されている場合に使用できます。

`rngCryptoModuleID`

使用されていません。 **IPSEC\_CRYPTO\_MODULE\_ID**は **GUID** 値です。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_id0"} -->
## IPSEC_ID0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_id0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec によって認証される ID に対応する情報が含まれます。

**IPSEC\_ID0**構造体には、IPsec によって認証される ID に対応する情報が含まれています。

### 構文

```cpp
typedef struct IPSEC_ID0_ {
  wchar_t      *mmTargetName;
  wchar_t      *emTargetName;
  UINT32       numTokens;
  IPSEC_TOKEN0 *tokens;
  UINT64       explicitCredentials;
  UINT64       logonId;
} IPSEC_ID0;
```

### メンバー

`mmTargetName`

オプションメインモードのターゲット サービス プリンシパル名 (SPN)。 これは多くの場合、コンピューター名です。

`emTargetName`

オプションの拡張モードターゲット SPN。

`numTokens`

省略可能。 トークン メンバー [に](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_token0) 存在するIPSEC\_TOKEN0構造体 **の** 数。

`tokens`

[IPSEC_TOKEN0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_token0)構造体の省略可能な配列。

`explicitCredentials`

明示的な資格情報への省略可能なハンドル。

`logonId`

未使用のパラメーター。 これは常に 0 である必要があります。

### 注釈

**IPSEC\_ID0** は、IPSEC\_IDの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_key_manager0"} -->
## IPSEC_KEY_MANAGER0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_key_manager0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: キー管理コールバックを IPsec に登録するために使用されます。

**IPSEC\_KEY\_MANAGER0**構造体は、キー管理コールバックを IPsec に登録するために使用されます。

### 構文

```cpp
typedef struct _IPSEC_KEY_MANAGER0 {
  GUID               keyManagerKey;
  FWPM_DISPLAY_DATA0 displayData;
  UINT32             flags;
  UINT8              keyDictationTimeoutHint;
} IPSEC_KEY_MANAGER0;
```

### メンバー

`keyManagerKey`

種類: **GUID**

キー マネージャーを一意に識別します。

`displayData`

種類: [FWPM_DISPLAY_DATA0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwpm_display_data0)

フィルターに関連付けられている注釈が含まれます。

`flags`

種類: **UINT32**

指定できる値

| 値 | 説明 |
| --- | --- |
| - **IPSEC\_KEY\_MANAGER\_FLAG\_DICTATE\_KEY** | TIA がキー通知を受け入れ、キーをディクテーションできる可能性があることを指定します。 このフラグが設定されていない場合、TIA はキー通知のみを受け入れることができ、キーをディクテーションすることはできません。 |

`keyDictationTimeoutHint`

種類: **UINT8**

登録を成功させるために **keyDictation** コールバックが返される時間 (秒単位)。 既定のタイムアウト (5 秒) を使用するには、このフィールドを **0** に設定します。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keying_policy0"} -->
## IPSEC_KEYING_POLICY0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keying_policy0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec に対して試行されるキーモジュールの順序付けされていないセットを定義します。 (IPSEC_KEYING_POLICY0)

[IPSEC_KEYING_POLICY1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_keying_policy1)を使用できます。

### 構文

```cpp
typedef struct IPSEC_KEYING_POLICY0_ {
  UINT32 numKeyMods;
  GUID   *keyModKeys;
} IPSEC_KEYING_POLICY0;
```

### メンバー

`numKeyMods`

配列内のキーモジュールの数。

`keyModKeys`

個別のキー モジュールの配列。

### 注釈

**IPSEC\_KEYING\_POLICY0** は、IPSEC\_KEYING\_POLICYの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keying_policy1"} -->
## IPSEC_KEYING_POLICY1 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keying_policy1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec に対して試行されるキーモジュールの順序付けされていないセットを定義します。 (IPSEC_KEYING_POLICY1)

構造体は、IPsec に対して試行されるキーモジュールの順序付けされていないセットを定義します。[IPSEC_KEYING_POLICY0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_keying_policy0) を使用できます。

### 構文

```cpp
typedef struct IPSEC_KEYING_POLICY1_ {
  UINT32 numKeyMods;
  GUID   *keyModKeys;
  UINT32 flags;
} IPSEC_KEYING_POLICY1;
```

### メンバー

`numKeyMods`

種類: **UINT32**

配列内のキーモジュールの数。

`keyModKeys`

型: **GUID\***

個別のキー モジュールの配列。

`flags`

種類: **UINT32**

指定できる値

| 値 | 意味 |
| --- | --- |
| - **IPSEC\_KEYING\_POLICY\_FLAG\_TERMINATING\_MATCH** | イニシエーターとして機能するときに、Kerberos プロキシ サーバーを強制的に使用します。 |

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keymodule_state0"} -->
## IPSEC_KEYMODULE_STATE0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keymodule_state0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: インターネット プロトコル セキュリティ (IPsec) キーモジュール固有の情報を格納します。

**IPSEC\_KEYMODULE\_STATE0**構造体には、インターネット プロトコル セキュリティ (IPsec) キーモジュール固有の情報が格納されます。

### 構文

```cpp
typedef struct IPSEC_KEYMODULE_STATE0_ {
  GUID          keyModuleKey;
  FWP_BYTE_BLOB stateBlob;
} IPSEC_KEYMODULE_STATE0;
```

### メンバー

`keyModuleKey`

キーモジュールの識別子。

`stateBlob`

不透明なキー付けモジュール固有の情報を含むバイト BLOB。

### 解説

**IPSEC\_KEYMODULE\_STATE0** は、IPSEC\_KEYMODULE\_STATEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_proposal0"} -->
## IPSEC_PROPOSAL0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_proposal0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec クイック モードの提案を格納するために使用されます。

**IPSEC\_PROPOSAL0**構造は、IPsec クイック モード提案を格納するために使用されます。

### 構文

```cpp
typedef struct IPSEC_PROPOSAL0_ {
  IPSEC_SA_LIFETIME0  lifetime;
  UINT32              numSaTransforms;
  IPSEC_SA_TRANSFORM0 *saTransforms;
  IPSEC_PFS_GROUP     pfsGroup;
} IPSEC_PROPOSAL0;
```

### メンバー

`lifetime`

[IPSEC_SA_LIFETIME0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_lifetime0)で指定された IPsec セキュリティ関連付け (SA) の有効期間。 0 にすることはできません。

`numSaTransforms`

IPsec SA 変換の数。 指定できる値は 1 と 2 のみです。 AH と ESP 変換を指定する場合にのみ、2 を使用します。

`saTransforms`

[IPSEC_SA_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_transform0)で指定された IPsec SA 変換の配列。

`pfsGroup`

[IPSEC_PFS_GROUP](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_pfs_group)で指定された IPsec SA の完全転送秘密 (PFS) グループ。

### 注釈

提案では、この提案から生成される可能性がある IPsec SA のさまざまなパラメーターについて説明します。

**IPSEC\_PROPOSAL0** は、IPSEC\_PROPOSALの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa0"} -->
## IPSEC_SA0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ関連付け (SA) に関する情報を格納するために使用されます。

**IPSEC\_SA0**構造は、IPsec セキュリティ 関連付け (SA) に関する情報を格納するために使用されます。

### 構文

```cpp
typedef struct IPSEC_SA0_ {
  IPSEC_SA_SPI         spi;
  IPSEC_TRANSFORM_TYPE saTransformType;
  union {
    IPSEC_SA_AUTH_INFORMATION0            *ahInformation;
    IPSEC_SA_AUTH_INFORMATION0            *espAuthInformation;
    IPSEC_SA_CIPHER_INFORMATION0          *espCipherInformation;
    IPSEC_SA_AUTH_AND_CIPHER_INFORMATION0 *espAuthAndCipherInformation;
    IPSEC_SA_AUTH_INFORMATION0            *espAuthFwInformation;
  };
} IPSEC_SA0;
```

### メンバー

`spi`

IPsec SA のセキュリティ パラメーター インデックス (SPI)。 **IPSEC\_SA\_SPI** は ipsectypes.h で UINT32 として定義されます。

`saTransformType`

IPsec セキュリティ プロトコルを指定する SA の変換の種類。

詳細については、「 [IPSEC_TRANSFORM_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_transform_type) 」を参照してください。

`ahInformation`

SA 変換のセキュリティ アルゴリズム。 **saTransformType** が**IPSEC\_TRANSFORM\_AH**されている場合に使用できます。

詳細については、「 [IPSEC_SA_AUTH_INFORMATION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_auth_information0) 」を参照してください。

`espAuthInformation`

SA 変換のセキュリティ アルゴリズム。 **saTransformType** がIPSEC\_TRANSFORM\_ESP\_AUTHされている場合**に**使用できます。

詳細については、「 [IPSEC_SA_AUTH_INFORMATION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_auth_information0) 」を参照してください。

`espCipherInformation`

SA 変換のセキュリティ アルゴリズム。 **saTransformType** が**IPSEC\_TRANSFORM\_ESP\_CIPHER**されている場合に使用できます。

詳細については、「 [IPSEC_SA_CIPHER_INFORMATION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_cipher_information0) 」を参照してください。

`espAuthAndCipherInformation`

SA 変換のセキュリティ アルゴリズム。 **saTransformType** が**IPSEC\_TRANSFORM\_ESP\_AUTH\_AND\_CIPHER**されている場合に使用できます。

詳細については、「 [IPSEC_SA_AUTH_AND_CIPHER_INFORMATION0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_auth_and_cipher_information0) 」を参照してください。

`espAuthFwInformation`

SA 変換のセキュリティ アルゴリズム。 **saTransformType** がIPSEC\_TRANSFORM\_ESP\_AUTH\_FWされている場合**に**使用できます。
**メモ** Windows Server 2008 R2、Windows 7 以降でのみ使用できます。
### 注釈

**IPSEC\_SA0** は、IPSEC\_SAの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_auth_and_cipher_information0"} -->
## IPSEC_SA_AUTH_AND_CIPHER_INFORMATION0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_auth_and_cipher_information0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ 関連付け (SA) の認証アルゴリズムと暗号化アルゴリズムに関する情報を格納します。

**IPSEC\_SA\_AUTH\_AND\_CIPHER\_INFORMATION0**構造には、IPsec セキュリティ 関連付け (SA) の認証アルゴリズムと暗号化アルゴリズムに関する情報が格納されます。

### 構文

```cpp
typedef struct IPSEC_SA_AUTH_AND_CIPHER_INFORMATION0_ {
  IPSEC_SA_CIPHER_INFORMATION0 saCipherInformation;
  IPSEC_SA_AUTH_INFORMATION0   saAuthInformation;
} IPSEC_SA_AUTH_AND_CIPHER_INFORMATION0;
```

### メンバー

`saCipherInformation`

[IPSEC_SA_CIPHER_INFORMATION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_cipher_information0)で指定された暗号化アルゴリズム情報。

`saAuthInformation`

[IPSEC_SA_AUTH_INFORMATION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_auth_information0)で指定された認証アルゴリズム情報。

### 注釈

**IPSEC\_SA\_AUTH\_AND\_CIPHER\_INFORMATION0** は、IPSEC\_SA\_AUTH\_AND\_CIPHER\_INFORMATIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_auth_information0"} -->
## IPSEC_SA_AUTH_INFORMATION0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_auth_information0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ関連付け (SA) の認証アルゴリズムに関する情報を格納します。

**IPSEC\_SA\_AUTH\_INFORMATION0**構造体には、IPsec セキュリティ 関連付け (SA) の認証アルゴリズムに関する情報が格納されます。

### 構文

```cpp
typedef struct IPSEC_SA_AUTH_INFORMATION0_ {
  IPSEC_AUTH_TRANSFORM0 authTransform;
  FWP_BYTE_BLOB         authKey;
} IPSEC_SA_AUTH_INFORMATION0;
```

### メンバー

`authTransform`

[IPSEC_AUTH_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_auth_transform0)で指定された認証アルゴリズムの詳細。

`authKey`

[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob)構造に格納されている認証アルゴリズムに使用されるキー。

### 解説

**IPSEC\_SA\_AUTH\_INFORMATION0** は、IPSEC\_SA\_AUTH\_INFORMATIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_bundle0"} -->
## IPSEC_SA_BUNDLE0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_bundle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ 関連付け (SA) バンドルに関する情報を格納するために使用されます。 (IPSEC_SA_BUNDLE0)

**IPSEC\_SA\_BUNDLE0**構造は、IPsec セキュリティ関連付け (SA) バンドルに関する情報を格納するために使用されます。 [IPSEC_SA_BUNDLE1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_bundle1) を使用できます。

### 構文

```cpp
typedef struct IPSEC_SA_BUNDLE0_ {
  UINT32                 flags;
  IPSEC_SA_LIFETIME0     lifetime;
  UINT32                 idleTimeoutSeconds;
  UINT32                 ndAllowClearTimeoutSeconds;
  IPSEC_ID0              *ipsecId;
  UINT32                 napContext;
  UINT32                 qmSaId;
  UINT32                 numSAs;
  IPSEC_SA0              *saList;
  IPSEC_KEYMODULE_STATE0 *keyModuleState;
  FWP_IP_VERSION         ipVersion;
  union {
    UINT32 peerV4PrivateAddress;
  };
  UINT64                 mmSaId;
  IPSEC_PFS_GROUP        pfsGroup;
} IPSEC_SA_BUNDLE0;
```

### メンバー

`flags`

次の値の組み合わせ。

| IPsec SA バンドル フラグ | 説明 |
| --- | --- |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_ND\_SECURE** | ネゴシエーション検出は、セキュリティで保護されたリングで有効になります。 |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_ND\_BOUNDARY** | のネゴシエーション検出は、信頼されていない境界ゾーンで有効になっています。 |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_ND\_PEER\_NAT\_BOUNDARY** | ピアは信頼されていない境界ゾーン リングにあり、NAT は邪魔です。 ネゴシエーション検出で使用されます。 |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_GUARANTEE\_ENCRYPTION** | これは、保証された暗号化を必要とする接続の SA であることを示します。 |
| - ** IPSEC\_SA\_BUNDLE\_FLAG\_NLB** | これは NLB サーバーの SA であることを示します。 |
| - ** IPSEC\_SA\_BUNDLE\_FLAG\_NO\_MACHINE\_LUID\_VERIFY** | この SA がマシン LUID 検証をバイパスする必要があることを示します。 |
| - ** IPSEC\_SA\_BUNDLE\_FLAG\_NO\_IMPERSONATION\_LUID\_VERIFY** | この SA が偽装 LUID 検証をバイパスする必要があることを示します。 |
| - ** IPSEC\_SA\_BUNDLE\_FLAG\_NO\_EXPLICIT\_CRED\_MATCH** | この SA が明示的な資格情報ハンドルの一致をバイパスする必要があることを示します。 |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_ALLOW\_NULL\_TARGET\_NAME\_MATCH** | ピア名で形成された SA が、関連付けられたピア ターゲットを持たないトラフィックを伝送できるようにします。 |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_CLEAR\_DF\_ON\_TUNNEL** | IPsec トンネル パケットの外部 IP ヘッダーの **DontFragment** ビットをクリアします。 このフラグは、トンネル モードの CA にのみ適用されます。 |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_ASSUME\_UDP\_CONTEXT\_OUTBOUND** | 既定のカプセル化ポート (4500 および 4000) は、関連付けられた IPsec-NAT-shim コンテキストを持たない送信接続のパケットとこの SA を照合するときに使用できます。 |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_ND\_PEER\_BOUNDARY** | ピアでネゴシエーション検出が有効になっており、境界ネットワーク上にあります。 |

`lifetime`

[IPSEC_SA_LIFETIME0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_lifetime0)で指定されたバンドル内のすべての CA の有効期間。

`idleTimeoutSeconds`

バンドル内の CA がアイドル状態になり (トラフィックが非アクティブであるため)、タイムアウト (秒単位) になり、有効期限が切れます。

`ndAllowClearTimeoutSeconds`

タイムアウト (秒単位)。 その後、IPsec SA はクリアに入ってくるパケットの受け入れを停止する必要があります。

ネゴシエーションの検出に使用されます。

`ipsecId`

オプションの IPsec ID 情報を含む [IPSEC_ID0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_id0) 構造体へのポインター。

`napContext`

ネットワーク アクセス保護 (NAP) ピアの資格情報。

`qmSaId`

有効期限が切れる SA を選択するときに IPsec によって使用される SA 識別子。 IPsec SA ペアの場合、 **qmSaId** は、開始マシンと応答マシンの間、および受信と送信の SA バンドル間で同じである必要があります。 IPsec ペアが異なる場合、 **qmSaId は** 異なっている必要があります。

`numSAs`

バンドル内の CA の数。 指定できる値は 1 と 2 のみです。 AH + ESP CA を指定する場合にのみ 2 を使用します。

`saList`

バンドル内の IPsec CA の配列。 AH + ESP SA の場合は、ESP SA にインデックス [0] を、AH SA の場合はインデックス [1] を使用します。

詳細については、「 [IPSEC_SA0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa0) 」を参照してください。

`keyModuleState`

[IPSEC_KEYMODULE_STATE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_keymodule_state0)で指定されたオプションのキーモジュール固有の情報。

`ipVersion`

[FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version)で指定された IP バージョン。

`peerV4PrivateAddress`

**ipVersion** がFWP\_IP\_VERSION\_V4されている場合**に**使用できます。 ピアがネットワーク アドレス変換 (NAT) デバイスの背後にある場合、このメンバーはピアのプライベート アドレスを格納します。

`mmSaId`

この ID を使用して、この IPsec SA を生成した IKE SA と関連付けます。

`pfsGroup`

この SA に対してクイック モードの完全前方秘密 (PFS) が有効になっているかどうかを指定します。有効な場合は、PFS に使用された Diffie-Hellman グループが含まれます。

詳細については、「 [IPSEC_PFS_GROUP](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_pfs_group) 」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_bundle1"} -->
## IPSEC_SA_BUNDLE1 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_bundle1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ アソシエーション (SA) バンドルに関する情報を格納するために使用されます。 (IPSEC_SA_BUNDLE1)

**IPSEC\_SA\_BUNDLE1**構造体は、IPsec セキュリティ アソシエーション (SA) バンドルに関する情報を格納するために使用されます。 [IPSEC_SA_BUNDLE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_bundle0) を使用できます。

### 構文

```cpp
typedef struct IPSEC_SA_BUNDLE1_ {
  UINT32                 flags;
  IPSEC_SA_LIFETIME0     lifetime;
  UINT32                 idleTimeoutSeconds;
  UINT32                 ndAllowClearTimeoutSeconds;
  IPSEC_ID0              *ipsecId;
  UINT32                 napContext;
  UINT32                 qmSaId;
  UINT32                 numSAs;
  IPSEC_SA0              *saList;
  IPSEC_KEYMODULE_STATE0 *keyModuleState;
  FWP_IP_VERSION         ipVersion;
  union {
    UINT32 peerV4PrivateAddress;
  };
  UINT64                 mmSaId;
  IPSEC_PFS_GROUP        pfsGroup;
  GUID                   saLookupContext;
  UINT64                 qmFilterId;
} IPSEC_SA_BUNDLE1;
```

### メンバー

`flags`

次の値の組み合わせ。

| IPsec SA バンドル フラグ | 意味 |
| --- | --- |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_ND\_SECURE** | ネゴシエーション検出は、セキュリティで保護されたリングで有効になっています。 |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_ND\_BOUNDARY** | 信頼されていない境界ゾーンで有効になっている のネゴシエーション検出。 |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_ND\_PEER\_NAT\_BOUNDARY** | ピアは信頼されていない境界ゾーン リングにあり、ネットワーク アドレス変換 (NAT) は方法です。 ネゴシエーション検出で使用されます。 |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_GUARANTEE\_ENCRYPTION** | これは、保証された暗号化を必要とする接続の SA であることを示します。 |
| - ** IPSEC\_SA\_BUNDLE\_FLAG\_NLB** | これは NLB サーバーの SA であることを示します。 |
| - ** IPSEC\_SA\_BUNDLE\_FLAG\_NO\_MACHINE\_LUID\_VERIFY** | この SA がマシン LUID 検証をバイパスする必要があることを示します。 |
| - ** IPSEC\_SA\_BUNDLE\_FLAG\_NO\_IMPERSONATION\_LUID\_VERIFY** | この SA が偽装 LUID 検証をバイパスする必要があることを示します。 |
| - ** IPSEC\_SA\_BUNDLE\_FLAG\_NO\_EXPLICIT\_CRED\_MATCH** | この SA が明示的な資格情報ハンドルの照合をバイパスする必要があることを示します。 |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_ALLOW\_NULL\_TARGET\_NAME\_MATCH** | ピア名で形成された SA が、ピア ターゲットが関連付けられていないトラフィックを伝送できるようにします。 |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_CLEAR\_DF\_ON\_TUNNEL** | IPsec トンネリングされたパケットの外部 IP ヘッダーの **DontFragment** ビットをクリアします。 このフラグは、トンネル モードの CA にのみ適用されます。 |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_ASSUME\_UDP\_CONTEXT\_OUTBOUND** | 既定のカプセル化ポート (4500 および 4000) は、IPsec-NAT-shim コンテキストが関連付けられていない送信接続のパケットとこの SA を照合するときに使用できます。 |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_ND\_PEER\_BOUNDARY** | ピアでネゴシエーション検出が有効になっており、境界ネットワーク上にあります。 |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_SUPPRESS\_DUPLICATE\_DELETION** | 重複する SA 削除ロジックを抑制します。 THis ロジックは、不要な重複 SA を防ぐために、送信 SA が追加されたときにカーネルによって実行されます。 |
| - **IPSEC\_SA\_BUNDLE\_FLAG\_PEER\_SUPPORTS\_GUARANTEE\_ENCRYPTION** | ピア コンピューターが、保証された暗号化を必要とする接続に対して個別の SA のネゴシエートをサポートしていることを示します。 |

`lifetime`

[IPSEC_SA_LIFETIME0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_lifetime0)で指定されたバンドル内のすべての CA の有効期間。

`idleTimeoutSeconds`

(トラフィックが非アクティブであるため) バンドル内の CA がアイドル状態になり、期限切れになるまでのタイムアウト (秒単位)。

`ndAllowClearTimeoutSeconds`

タイムアウト (秒単位)。 その後、IPsec SA はクリアで受信するパケットの受け入れを停止する必要があります。

ネゴシエーション検出に使用されます。

`ipsecId`

オプションの IPsec ID 情報を含む [IPSEC_ID0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_id0) 構造体へのポインター。

`napContext`

ネットワーク アクセス ポイント (NAP) ピアの資格情報。

`qmSaId`

有効期限が切れる SA を選択するときに IPsec によって使用される SA 識別子。 IPsec SA ペアの場合、 **qmSaId** は、開始側マシンと応答側マシン間、およびインバウンドおよびアウトバウンド SA バンドル間で同じである必要があります。 IPsec ペアが異なる場合、 **qmSaId は** 異なる必要があります。

`numSAs`

バンドル内の CA の数。 指定できる値は 1 と 2 のみです。 AH と ESP の CA を指定する場合にのみ、2 を使用します。

`saList`

バンドル内の IPsec CA の配列。 AH と ESP SA の場合は、ESP SA にインデックス 0 を、AH SA の場合はインデックス 1 を使用します。

詳細については、「 [IPSEC_SA0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa0) 」を参照してください。

`keyModuleState`

[IPSEC_KEYMODULE_STATE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_keymodule_state0)で指定されたオプションのキーモジュール固有の情報。

`ipVersion`

[FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version)で指定された IP バージョン。

`peerV4PrivateAddress`

**ipVersion** が**FWP\_IP\_VERSION\_V4**されている場合に使用できます。 ピアが NAT デバイスの背後にある場合、このメンバーはピアのプライベート アドレスを格納します。

`mmSaId`

この ID を使用して、この IPsec SA を生成した IKE SA と関連付けます。

`pfsGroup`

この SA に対してクイック モードの完全前方秘密 (PFS) が有効になっているかどうかを指定します。有効な場合は、PFS に使用された Diffie-Hellman グループが含まれます。

詳細については、「 [IPSEC_PFS_GROUP](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_pfs_group) 」を参照してください。

`saLookupContext`

SA からその SA 経由でフローするデータ接続に伝達される SA 参照コンテキスト。 これは、Winsock API [WSAQuerySocketSecurity](https://learn.microsoft.com/ja-jp/windows/desktop/api/ws2tcpip/nf-ws2tcpip-wsaquerysocketsecurity) 関数を使用してソケット セキュリティ プロパティに対してクエリを実行する任意のアプリケーションで使用でき、アプリケーションが接続の詳細な IPsec 認証情報を取得できるようにします。

`qmFilterId`

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_cipher_information0"} -->
## IPSEC_SA_CIPHER_INFORMATION0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_cipher_information0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ関連付け (SA) の暗号化アルゴリズムに関する情報を格納します。

**IPSEC\_SA\_CIPHER\_INFORMATION0**構造体には、IPsec セキュリティ関連付け (SA) の暗号化アルゴリズムに関する情報が格納されます。

### 構文

```cpp
typedef struct IPSEC_SA_CIPHER_INFORMATION0_ {
  IPSEC_CIPHER_TRANSFORM0 cipherTransform;
  FWP_BYTE_BLOB           cipherKey;
} IPSEC_SA_CIPHER_INFORMATION0;
```

### メンバー

`cipherTransform`

[IPSEC_CIPHER_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_cipher_transform0)で指定された暗号化アルゴリズム固有の詳細。

`cipherKey`

[FWP_BYTE_BLOB](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_byte_blob)で指定された暗号化アルゴリズムに使用されるキー。

### 解説

**IPSEC\_SA\_CIPHER\_INFORMATION0** は、IPSEC\_SA\_CIPHER\_INFORMATIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context0"} -->
## IPSEC_SA_CONTEXT0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 受信と送信の SA ペアをカプセル化します。

**IPSEC\_SA\_CONTEXT0**構造体は、受信と送信の SA ペアをカプセル化します。 [IPSEC_SA_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_context1) を使用できます。

### 構文

```cpp
typedef struct IPSEC_SA_CONTEXT0_ {
  UINT64            saContextId;
  IPSEC_SA_DETAILS0 *inboundSa;
  IPSEC_SA_DETAILS0 *outboundSa;
} IPSEC_SA_CONTEXT0;
```

### メンバー

`saContextId`

SA コンテキストを識別します。

`inboundSa`

受信 SA に関する情報を含む [IPSEC_SA_DETAILS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_details0) 構造体。

`outboundSa`

送信 SA に関する情報を含む [IPSEC_SA_DETAILS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_details0) 構造体。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context1"} -->
## IPSEC_SA_CONTEXT1 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 受信と送信のセキュリティ関連付け (SA) のペアをカプセル化します。

**IPSEC\_SA\_CONTEXT1**構造体は、受信と送信のセキュリティ関連付け (SA) のペアをカプセル化します。 [IPSEC_SA_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_context0) を使用できます。

### 構文

```cpp
typedef struct IPSEC_SA_CONTEXT1_ {
  UINT64            saContextId;
  IPSEC_SA_DETAILS1 *inboundSa;
  IPSEC_SA_DETAILS1 *outboundSa;
} IPSEC_SA_CONTEXT1;
```

### メンバー

`saContextId`

SA コンテキストを識別します。

`inboundSa`

受信 SA に関する情報を含む [IPSEC_SA_DETAILS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_details1) 構造体。

`outboundSa`

送信 SA に関する情報を含む [IPSEC_SA_DETAILS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_details1) 構造体。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_change0"} -->
## IPSEC_SA_CONTEXT_CHANGE0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_change0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ アソシエーション (SA) コンテキストの変更に関する情報が含まれています。

**IPSEC\_SA\_CONTEXT\_CHANGE0** 構造体には、IPsec セキュリティ アソシエーション (SA) コンテキストの変更に関する情報が含まれています。

### 構文

```cpp
typedef struct IPSEC_SA_CONTEXT_CHANGE0_ {
  IPSEC_SA_CONTEXT_EVENT_TYPE0 changeType;
  UINT64                       saContextId;
} IPSEC_SA_CONTEXT_CHANGE0;
```

### メンバーズ

`changeType`

型: [IPSEC_SA_CONTEXT_EVENT_TYPE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_sa_context_event_type0)

IPsec SA コンテキスト変更イベントの種類。

`saContextId`

型: UINT64

変更された IPsec SA コンテキストの識別子。

### 必要条件

| 要件 | 価値 |
| --- | --- |
| **サポートされる最小クライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされる最小サーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **ヘッダー** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_enum_template0"} -->
## IPSEC_SA_CONTEXT_ENUM_TEMPLATE0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_enum_template0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: セキュリティ関連付け (SA) コンテキストを列挙するために使用される列挙テンプレート。

**IPSEC\_SA\_CONTEXT\_ENUM\_TEMPLATE0**構造体は、セキュリティ関連付け (SA) コンテキストを列挙するために使用される列挙テンプレートです。

### 構文

```cpp
typedef struct IPSEC_SA_CONTEXT_ENUM_TEMPLATE0_ {
  FWP_CONDITION_VALUE0 localSubNet;
  FWP_CONDITION_VALUE0 remoteSubNet;
} IPSEC_SA_CONTEXT_ENUM_TEMPLATE0;
```

### メンバー

`localSubNet`

ローカル アドレスを含む SA コンテキストが返されるサブネットを指定する[FWP_CONDITION_VALUE0構造体。](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_condition_value0) このメンバーは空である可能性があります。

このメンバーに使用できる型の値は、 [FWP_V6_ADDR_AND_MASK](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_v6_addr_and_mask)です。

`remoteSubNet`

リモート アドレスを含む SA コンテキストが返されるサブネットを指定する [FWP_CONDITION_VALUE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_condition_value0) 構造体。 このメンバーは空である可能性があります。

このメンバーに使用できる型の値は、 [FWP_V6_ADDR_AND_MASK](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-fwp_v6_addr_and_mask)です。

### 解説

**IPSEC\_SA\_CONTEXT\_ENUM\_TEMPLATE0** は、IPSEC\_SA\_CONTEXT\_ENUM\_TEMPLATEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_subscription0"} -->
## IPSEC_SA_CONTEXT_SUBSCRIPTION0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_subscription0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 特定の IPsec セキュリティ関連付け (SA) コンテキストに関する通知をサブスクライブするために使用される情報を格納します。

**IPSEC\_SA\_CONTEXT\_SUBSCRIPTION0**構造体には、特定の IPsec セキュリティ関連付け (SA) コンテキストに関する通知のサブスクライブに使用される情報が格納されます。

### 構文

```cpp
typedef struct IPSEC_SA_CONTEXT_SUBSCRIPTION0_ {
  IPSEC_SA_CONTEXT_ENUM_TEMPLATE0 *enumTemplate;
  UINT32                          flags;
  GUID                            sessionKey;
} IPSEC_SA_CONTEXT_SUBSCRIPTION0;
```

### メンバー

`enumTemplate`

種類: **[IPSEC_SA_CONTEXT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_enum_template0)\***

サブスクリプションを制限するための列挙テンプレート。

`flags`

種類: **UINT32**

このメンバーは、システム使用のために予約されています。

`sessionKey`

種類: **GUID**

サブスクリプションを作成したセッションを識別します。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_details0"} -->
## IPSEC_SA_DETAILS0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_details0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 (IPSEC_SA_DETAILS0)

**IPSEC\_SA\_DETAILS0**構造体は、IPsec セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 [IPSEC_SA_DETAILS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_details1) を使用できます。

### 構文

```cpp
typedef struct IPSEC_SA_DETAILS0_ {
  FWP_IP_VERSION   ipVersion;
  FWP_DIRECTION    saDirection;
  IPSEC_TRAFFIC0   traffic;
  IPSEC_SA_BUNDLE0 saBundle;
  union {
    IPSEC_V4_UDP_ENCAPSULATION0 *udpEncapsulation;
  };
  FWPM_FILTER0     *transportFilter;
} IPSEC_SA_DETAILS0;
```

### メンバー

`ipVersion`

[FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version)で指定されているインターネット プロトコル (IP) のバージョン。

`saDirection`

[FWP_DIRECTION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_direction)で指定された IPsec SA の方向を示します。

`traffic`

[IPSEC_TRAFFIC0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_traffic0)で指定されているこの IPsec SA によってセキュリティ保護されているトラフィック。

`saBundle`

[IPSEC_SA_BUNDLE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_bundle0)で指定された SA のさまざまなパラメーター。

`udpEncapsulation`

SA で UDP-ESP カプセル化が有効になっている場合に UDP カプセル化ポートを格納する[IPSEC_V4_UDP_ENCAPSULATION0構造体。](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_v4_udp_encapsulation0)

**ipVersion** が**FWP\_IP\_VERSION\_V4**されている場合に使用できます。

`transportFilter`

[FWPM_FILTER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_filter0)で指定されているこの IPsec SA に対応するトランスポート層フィルター。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_details1"} -->
## IPSEC_SA_DETAILS1 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_details1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 (IPSEC_SA_DETAILS1)

**IPSEC\_SA\_DETAILS1**構造体は、IPsec セキュリティ アソシエーション (CA) を列挙するときに返される情報を格納するために使用されます。 [IPSEC_SA_DETAILS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_details0) を使用できます。

### 構文

```cpp
typedef struct IPSEC_SA_DETAILS1_ {
  FWP_IP_VERSION                ipVersion;
  FWP_DIRECTION                 saDirection;
  IPSEC_TRAFFIC1                traffic;
  IPSEC_SA_BUNDLE1              saBundle;
  union {
    IPSEC_V4_UDP_ENCAPSULATION0 *udpEncapsulation;
  };
  FWPM_FILTER0                  *transportFilter;
  IPSEC_VIRTUAL_IF_TUNNEL_INFO0 virtualIfTunnelInfo;
} IPSEC_SA_DETAILS1;
```

### メンバー

`ipVersion`

IP バージョンを指定する [FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version) 値。 トンネル モードでは、これは外部ヘッダーのバージョンです。

`saDirection`

IPsec SA の方向を示す [FWP_DIRECTION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_direction) 値。

`traffic`

この IPsec SA によってセキュリティ保護されるトラフィックを指定する [IPSEC_TRAFFIC1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_traffic1) 構造体。 トンネル モードでは、これにはトンネル エンドポイントとクイック モード (QM) トラフィック セレクターの両方が含まれます。

`saBundle`

SA のさまざまなパラメーターを指定する [IPSEC_SA_BUNDLE1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_bundle1) 構造体。

`udpEncapsulation`

SA で UDP-ESP カプセル化が有効になっている場合に UDP カプセル化ポートを格納する[IPSEC_V4_UDP_ENCAPSULATION0構造体。](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_v4_udp_encapsulation0)

**ipVersion** が**FWP\_IP\_VERSION\_V4**されている場合に使用できます。

`transportFilter`

この IPsec SA に対応するトランスポート層フィルターを指定する[FWPM_FILTER0構造体。](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_filter0)

`virtualIfTunnelInfo`

仮想インターフェイス トンネル情報を指定する [IPSEC_VIRTUAL_IF_TUNNEL_INFO0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-ipsec_virtual_if_tunnel_info0) 構造体。 インターネット キー Exchange バージョン 2 (IKEv2) でのみサポートされます。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_enum_template0"} -->
## IPSEC_SA_ENUM_TEMPLATE0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_enum_template0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ 関連付け (CA) の列挙を制限するために使用されるテンプレートを指定します。

**IPSEC\_SA\_ENUM\_TEMPLATE0**構造体は、IPsec セキュリティ アソシエーション (CA) の列挙を制限するために使用されるテンプレートを指定します。

### 構文

```cpp
typedef struct IPSEC_SA_ENUM_TEMPLATE0_ {
  FWP_DIRECTION saDirection;
} IPSEC_SA_ENUM_TEMPLATE0;
```

### メンバー

`saDirection`

SA の方向。

詳細については、「 [FWP_DIRECTION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_direction) 」を参照してください。

### 解説

**IPSEC\_SA\_ENUM\_TEMPLATE0** は、IPSEC\_SA\_ENUM\_TEMPLATEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_idle_timeout0"} -->
## IPSEC_SA_IDLE_TIMEOUT0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_idle_timeout0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec ポリシーのセキュリティ アソシエーション (SA) アイドル タイムアウト。

**IPSEC\_SA\_IDLE\_TIMEOUT0**構造体は、IPsec ポリシーのセキュリティ アソシエーション (SA) アイドル タイムアウトを指定します。

### 構文

```cpp
typedef struct IPSEC_SA_IDLE_TIMEOUT0_ {
  UINT32 idleTimeoutSeconds;
  UINT32 idleTimeoutSecondsFailOver;
} IPSEC_SA_IDLE_TIMEOUT0;
```

### メンバー

`idleTimeoutSeconds`

IPsec CA がアイドル状態になるまでの時間を秒単位で指定します。

`idleTimeoutSecondsFailOver`

ピア マシンがフェールオーバーをサポートしている場合に IPsec CA がアイドル状態になるまでの時間を秒単位で指定します。

### 注釈

**IPSEC\_SA\_IDLE\_TIMEOUT0** は、IPSEC\_SA\_IDLE\_TIMEOUTの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_lifetime0"} -->
## IPSEC_SA_LIFETIME0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_lifetime0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ関連付け (SA) の有効期間を秒単位/キロバイト/パケット単位で格納します。

**IPSEC\_SA\_LIFETIME0**構造体は、IPsec セキュリティ関連付け (SA) の有効期間を秒単位/キロバイト/パケット単位で格納します。

### 構文

```cpp
typedef struct IPSEC_SA_LIFETIME0_ {
  UINT32 lifetimeSeconds;
  UINT32 lifetimeKilobytes;
  UINT32 lifetimePackets;
} IPSEC_SA_LIFETIME0;
```

### メンバー

`lifetimeSeconds`

SA の有効期間 (秒単位)。

`lifetimeKilobytes`

SA の有効期間 (キロバイト単位)。

`lifetimePackets`

パケットの SA 有効期間。

### 解説

**IPSEC\_SA\_LIFETIME0** は、IPSEC\_SA\_LIFETIMEの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_transform0"} -->
## IPSEC_SA_TRANSFORM0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_transform0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ アソシエーション (SA) 変換を IPsec クイック モード ポリシーに格納するために使用されます。

**IPSEC\_SA\_TRANSFORM0**構造体は、IPsec セキュリティ アソシエーション (SA) 変換を IPsec クイック モード ポリシーに格納するために使用されます。

### 構文

```cpp
typedef struct IPSEC_SA_TRANSFORM0_ {
  IPSEC_TRANSFORM_TYPE ipsecTransformType;
  union {
    IPSEC_AUTH_TRANSFORM0            *ahTransform;
    IPSEC_AUTH_TRANSFORM0            *espAuthTransform;
    IPSEC_CIPHER_TRANSFORM0          *espCipherTransform;
    IPSEC_AUTH_AND_CIPHER_TRANSFORM0 *espAuthAndCipherTransform;
    IPSEC_AUTH_TRANSFORM0            *espAuthFwTransform;
  };
} IPSEC_SA_TRANSFORM0;
```

### メンバー

`ipsecTransformType`

SA 変換の種類。

詳細については、「 [IPSEC_TRANSFORM_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_transform_type) 」を参照してください。

`ahTransform`

SA 変換データ。 **ipsecTransformType** が**IPSEC\_TRANSFORM\_AH**されている場合に使用できます。

詳細については、「 [IPSEC_AUTH_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_auth_transform0) 」を参照してください。

`espAuthTransform`

SA 変換データ。 **ipsecTransformType** が**IPSEC\_TRANSFORM\_ESP\_AUTH**されている場合に使用できます。

詳細については、「 [IPSEC_AUTH_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_auth_transform0) 」を参照してください。

`espCipherTransform`

SA 変換データ。 **ipsecTransformType** がIPSEC\_TRANSFORM\_ESP\_CIPHERされている場合**に**使用できます。

詳細については、「 [IPSEC_CIPHER_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_cipher_transform0) 」を参照してください。

`espAuthAndCipherTransform`

SA 変換データ。 **ipsecTransformType** が**IPSEC\_TRANSFORM\_ESP\_AUTH\_AND\_CIPHER**されている場合に使用できます。

詳細については、「 [IPSEC_AUTH_AND_CIPHER_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_auth_and_cipher_transform0) 」を参照してください。

`espAuthFwTransform`

SA 変換データ。 **ipsecTransformType** が**IPSEC\_TRANSFORM\_ESP\_AUTH\_FW**されている場合に使用できます。

詳細については、「 [IPSEC_AUTH_TRANSFORM0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_auth_transform0) 」を参照してください。
**メモ** Windows Server 2008 R2、Windows 7 以降でのみ使用できます。
### 注釈

**IPSEC\_SA\_TRANSFORM0** は、IPSEC\_SA\_TRANSFORMの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_statistics0"} -->
## IPSEC_STATISTICS0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_statistics0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec 統計構造の最上位レベルです。 (IPSEC_STATISTICS0)

**IPSEC\_STATISTICS0**構造体は、IPsec 統計構造の最上位レベルです。 [IPSEC_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_statistics1) を使用できます。

### 構文

```cpp
typedef struct IPSEC_STATISTICS0_ {
  IPSEC_AGGREGATE_SA_STATISTICS0          aggregateSaStatistics;
  IPSEC_ESP_DROP_PACKET_STATISTICS0       espDropPacketStatistics;
  IPSEC_AH_DROP_PACKET_STATISTICS0        ahDropPacketStatistics;
  IPSEC_AGGREGATE_DROP_PACKET_STATISTICS0 aggregateDropPacketStatistics;
  IPSEC_TRAFFIC_STATISTICS0               inboundTrafficStatistics;
  IPSEC_TRAFFIC_STATISTICS0               outboundTrafficStatistics;
} IPSEC_STATISTICS0;
```

### メンバー

`aggregateSaStatistics`

[IPSEC_AGGREGATE_SA_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_sa_statistics0) IPsec 集計 SA 統計を含む構造体。

`espDropPacketStatistics`

[IPsec](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_esp_drop_packet_statistics0) ESP ドロップ パケット統計情報を含むIPSEC\_ESP\_DROP\_PACKET\_STATISTICS0構造。

`ahDropPacketStatistics`

[IPsec](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_ah_drop_packet_statistics0) AH ドロップ パケット統計情報を含むIPSEC\_AH\_DROP\_PACKET\_STATISTICS0構造。

`aggregateDropPacketStatistics`

[IPsec](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_drop_packet_statistics0) 集計ドロップ パケット統計情報を含むIPSEC\_AGGREGATE\_DROP\_PACKET\_STATISTICS0構造。

`inboundTrafficStatistics`

[IPsec](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_traffic_statistics0) 受信トラフィックの統計情報を含むIPSEC\_TRAFFIC\_STATISTICS0構造。

`outboundTrafficStatistics`

[IPsec](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_traffic_statistics0) 送信トラフィックの統計情報を含むIPSEC\_TRAFFIC\_STATISTICS0構造。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_statistics1"} -->
## IPSEC_STATISTICS1 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_statistics1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec 統計構造の最上位レベルです。 (IPSEC_STATISTICS1)

**IPSEC\_STATISTICS1**構造体は、IPsec 統計構造の最上位レベルです。 [IPSEC_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_statistics0) を使用できます。

### 構文

```cpp
typedef struct IPSEC_STATISTICS1_ {
  IPSEC_AGGREGATE_SA_STATISTICS0          aggregateSaStatistics;
  IPSEC_ESP_DROP_PACKET_STATISTICS0       espDropPacketStatistics;
  IPSEC_AH_DROP_PACKET_STATISTICS0        ahDropPacketStatistics;
  IPSEC_AGGREGATE_DROP_PACKET_STATISTICS1 aggregateDropPacketStatistics;
  IPSEC_TRAFFIC_STATISTICS1               inboundTrafficStatistics;
  IPSEC_TRAFFIC_STATISTICS1               outboundTrafficStatistics;
} IPSEC_STATISTICS1;
```

### メンバー

`aggregateSaStatistics`

[IPSEC_AGGREGATE_SA_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_sa_statistics0) IPsec 集計 SA 統計を含む構造体。

`espDropPacketStatistics`

[IPsec](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_esp_drop_packet_statistics0) ESP ドロップ パケット統計情報を含むIPSEC\_ESP\_DROP\_PACKET\_STATISTICS0構造体。

`ahDropPacketStatistics`

[IPsec](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_ah_drop_packet_statistics0) AH ドロップ パケット統計情報を含むIPSEC\_AH\_DROP\_PACKET\_STATISTICS0構造体。

`aggregateDropPacketStatistics`

[IPsec](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_aggregate_drop_packet_statistics1) 集計ドロップ パケット統計を含むIPSEC\_AGGREGATE\_DROP\_PACKET\_STATISTICS1構造体。

`inboundTrafficStatistics`

[IPsec](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_traffic_statistics1) 受信トラフィック統計を含むIPSEC\_TRAFFIC\_STATISTICS1構造体。

`outboundTrafficStatistics`

[IPsec](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_traffic_statistics1) 送信トラフィックの統計情報を含むIPSEC\_TRAFFIC\_STATISTICS1構造体。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_token0"} -->
## IPSEC_TOKEN0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_token0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec 固有のアクセス トークンに関するさまざまな情報。

**IPSEC\_TOKEN0**構造体には、IPsec 固有のアクセス トークンに関するさまざまな情報が含まれています。

### 構文

```cpp
typedef struct IPSEC_TOKEN0_ {
  IPSEC_TOKEN_TYPE      type;
  IPSEC_TOKEN_PRINCIPAL principal;
  IPSEC_TOKEN_MODE      mode;
  IPSEC_TOKEN_HANDLE    token;
} IPSEC_TOKEN0;
```

### メンバー

`type`

トークン [の](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_token_type) 種類を指定するIPSEC\_TOKEN\_TYPE値。

`principal`

トークン プリンシパルを指定する [IPSEC_TOKEN_PRINCIPAL](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_token_principal) 値。

`mode`

トークン [が](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_token_mode) 取得されたモードを示すIPSEC\_TOKEN\_MODE値。

`token`

アクセス トークンを処理します。 **IPSEC\_TOKEN\_HANDLE**は **UINT64 型です**。

### 注釈

**IPSEC\_TOKEN0** は、IPSEC\_TOKENの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_traffic0"} -->
## IPSEC_TRAFFIC0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_traffic0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec トラフィックを記述するパラメーターを指定します。 (IPSEC_TRAFFIC0)

**IPSEC\_TRAFFIC0**構造体は、IPsec トラフィックを記述するパラメーターを指定します。 [IPSEC_TRAFFIC1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_traffic1) を使用できます。

### 構文

```cpp
typedef struct IPSEC_TRAFFIC0_ {
  FWP_IP_VERSION     ipVersion;
  union {
    UINT32 localV4Address;
    UINT8  localV6Address[16];
  };
  union {
    UINT32 remoteV4Address;
    UINT8  remoteV6Address[16];
  };
  IPSEC_TRAFFIC_TYPE trafficType;
  union {
    UINT64 ipsecFilterId;
    UINT64 tunnelPolicyId;
  };
  UINT16             remotePort;
} IPSEC_TRAFFIC0;
```

### メンバー

`ipVersion`

インターネット プロトコル (IP) のバージョン。

詳細については、「 [FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version) 」を参照してください。

`localV4Address`

IPsec トラフィックのローカル IPv4 アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V4**されるときに指定されます。

`localV6Address[16]`

IPsec トラフィックのローカル IPv6 アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されるときに指定されます。

`remoteV4Address`

IPsec トラフィックのリモート IPv4 アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V4**されるときに指定されます。

`remoteV6Address[16]`

IPsec トラフィックのリモート IPv6 アドレス。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されるときに指定されます。

`trafficType`

IPsec トラフィックの種類。

詳細については、「 [IPSEC_TRAFFIC_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_traffic_type) 」を参照してください。

`ipsecFilterId`

このトラフィックに対応する FWPS トランスポート層フィルターの LUID。

**trafficType** が**IPSEC\_TRAFFIC\_TYPE\_TRANSPORT**されている場合に使用できます。

`tunnelPolicyId`

関連付けられたクイック モード (QM) トンネル ポリシーの LUID。

**trafficType** が**IPSEC\_TRAFFIC\_TYPE\_TUNNEL**されている場合に使用できます。

`remotePort`

このトラフィックのリモート TCP/UDP ポート。 これは、トランスポート層フィルターのリモート ポート条件が実際のリモート ポートよりも汎用的な場合に使用されます。

### 解説

**IPSEC\_TRAFFIC0**タイプは、SA に一致するトラフィックの特性を表します。

IPsec トランスポート モードの場合、 **localV*Address*** メンバーと **remoteVAddress** メンバーは IP アドレスを指定します。 **ipsecFilterId** メンバーは、一致するトラフィックのトランスポート プロトコル情報 (IP プロトコル、ポートなど) を (トランスポート層フィルター条件の一部として) 指定します。 ただし、 **remotePort** メンバーが 0 以外の場合、その値はトランスポート層フィルターで指定されたリモート ポートをオーバーライドします。

IPsec トンネル モードの場合、 **localV*Address*** メンバーと **remoteVAddress** メンバーは、外部 IP ヘッダー トンネル エンドポイントを指定します。 **tunnelPolicyId** メンバーは、一致するトラフィックの内部 IP ヘッダー アドレス、トランスポート プロトコル情報を ([FwpmIPsecTunnelAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmipsectunneladd0) で指定されたフィルター条件の一部として) 指定します。 トンネル モードには **remotePort** メンバーを指定しないでください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_traffic1"} -->
## IPSEC_TRAFFIC1 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_traffic1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec トラフィックを記述するパラメーターを指定します。 (IPSEC_TRAFFIC1)

**IPSEC\_TRAFFIC1**構造体は、IPsec トラフィックを記述するパラメーターを指定します。 [IPSEC_TRAFFIC0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_traffic0) を使用できます。

### 構文

```cpp
typedef struct IPSEC_TRAFFIC1_ {
  FWP_IP_VERSION     ipVersion;
  union {
    UINT32 localV4Address;
    UINT8  localV6Address[16];
  };
  union {
    UINT32 remoteV4Address;
    UINT8  remoteV6Address[16];
  };
  IPSEC_TRAFFIC_TYPE trafficType;
  union {
    UINT64 ipsecFilterId;
    UINT64 tunnelPolicyId;
  };
  UINT16             remotePort;
  UINT16             localPort;
  UINT8              ipProtocol;
  UINT64             localIfLuid;
  UINT32             realIfProfileId;
} IPSEC_TRAFFIC1;
```

### メンバー

`ipVersion`

IP バージョンを指定する [FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version) 値。 トンネル モードでは、これは外部ヘッダーのバージョンです。

`localV4Address`

IPsec トラフィックのローカル IPv4 アドレス。 トンネル モードでは、これはローカル トンネル エンドポイントです。

**ipVersion** が**FWP\_IP\_VERSION\_V4**されるときに指定されます。

`localV6Address[16]`

IPsec トラフィックのローカル IPv6 アドレス。 トンネル モードでは、これはローカル トンネル エンドポイントです。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されるときに指定されます。

`remoteV4Address`

IPsec トラフィックのリモート IPv4 アドレス。 トンネル モードでは、これはリモート トンネル エンドポイントです。

**ipVersion** が**FWP\_IP\_VERSION\_V4**されるときに指定されます。

`remoteV6Address[16]`

IPsec トラフィックのリモート IPv6 アドレス。 トンネル モードでは、これはリモート トンネル エンドポイントです。

**ipVersion** が**FWP\_IP\_VERSION\_V6**されるときに指定されます。

`trafficType`

IPsec トラフィックの種類。

詳細については、「 [IPSEC_TRAFFIC_TYPE](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ne-ipsectypes-ipsec_traffic_type) 」を参照してください。

`ipsecFilterId`

このトラフィックに対応する FWPS トランスポート層フィルターの LUID。

**trafficType** がIPSEC\_TRAFFIC\_TYPE\_TRANSPORTされている場合**に**使用できます。

`tunnelPolicyId`

関連付けられたクイック モード (QM) トンネル ポリシーの LUID。

**trafficType** が**IPSEC\_TRAFFIC\_TYPE\_TUNNEL**されている場合に使用できます。

`remotePort`

このトラフィックのリモート TCP/UDP ポート。 これは、トランスポート層フィルターのリモート ポート条件が実際のリモート ポートよりも汎用的な場合に使用されます。

`localPort`

このトラフィックのローカル TCP/UDP ポート。 これは、トランスポート層フィルターのローカル ポート条件が実際のローカル ポートよりも汎用的な場合に使用されます。

`ipProtocol`

このトラフィックの IP プロトコル。 これは、トランスポート層フィルターの IP プロトコル条件が実際の IP プロトコルよりも汎用的な場合に使用されます。

`localIfLuid`

上記で指定したローカル アドレスに対応するローカル インターフェイスの LUID。

`realIfProfileId`

トラフィックが使用している実際のインターフェイスに対応するプロファイル ID。

### 解説

**IPSEC\_TRAFFIC1**の種類は、SA に一致するトラフィックの特性を表します。

IPsec トランスポート モードの場合、 **localV*Address*** メンバーと **remoteVAddress** メンバーは IP アドレスを指定します。 **ipsecFilterId** メンバーは、(トランスポート層フィルター条件の一部として) 一致するトラフィックのトランスポート プロトコル情報 (IP プロトコル、ポートなど) を指定します。 ただし、 **localPort**、 **remotePort**、または **ipProtocol** メンバーが 0 以外の場合、その値はトランスポート層フィルターで指定された対応する値をオーバーライドします。

IPsec トンネル モードの場合、 **localV*Address*** メンバーと **remoteVAddress** メンバーは、外部 IP ヘッダー トンネル エンドポイントを指定します。 **tunnelPolicyId** メンバーは、([FwpmIPsecTunnelAdd1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmipsectunneladd1) で指定されたフィルター条件の一部として) 一致するトラフィックの内部 IP ヘッダー アドレスとトランスポート プロトコル情報を指定します。 **localPort**、**remotePort**、**ipProtocol** の各メンバーをトンネル モードに指定しないでください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_traffic_statistics0"} -->
## IPSEC_TRAFFIC_STATISTICS0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_traffic_statistics0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec トラフィックの統計情報を格納します。 (IPSEC_TRAFFIC_STATISTICS0)

**IPSEC\_TRAFFIC\_STATISTICS0**構造体には、IPsec トラフィックの統計情報が格納されます。 [IPSEC_TRAFFIC_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_traffic_statistics1) を使用できます。

### 構文

```cpp
typedef struct IPSEC_TRAFFIC_STATISTICS0_ {
  UINT64 encryptedByteCount;
  UINT64 authenticatedAHByteCount;
  UINT64 authenticatedESPByteCount;
  UINT64 transportByteCount;
  UINT64 tunnelByteCount;
  UINT64 offloadByteCount;
} IPSEC_TRAFFIC_STATISTICS0;
```

### メンバー

`encryptedByteCount`

暗号化されたバイト数を指定します。

`authenticatedAHByteCount`

認証された AH バイト数を指定します。

`authenticatedESPByteCount`

認証された ESP バイト数を指定します。

`transportByteCount`

トランスポート バイト数を指定します。

`tunnelByteCount`

トンネル バイト数を指定します。

`offloadByteCount`

オフロード バイト数を指定します。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_traffic_statistics1"} -->
## IPSEC_TRAFFIC_STATISTICS1 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_traffic_statistics1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec トラフィックの統計情報を格納します。 (IPSEC_TRAFFIC_STATISTICS1)

**IPSEC\_TRAFFIC\_STATISTICS1**構造体には、IPsec トラフィックの統計情報が格納されます。 [IPSEC_TRAFFIC_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_traffic_statistics0) を使用できます。

### 構文

```cpp
typedef struct IPSEC_TRAFFIC_STATISTICS1_ {
  UINT64 encryptedByteCount;
  UINT64 authenticatedAHByteCount;
  UINT64 authenticatedESPByteCount;
  UINT64 transportByteCount;
  UINT64 tunnelByteCount;
  UINT64 offloadByteCount;
  UINT64 totalSuccessfulPackets;
} IPSEC_TRAFFIC_STATISTICS1;
```

### メンバー

`encryptedByteCount`

暗号化されたバイト数を指定します。

`authenticatedAHByteCount`

認証された AH バイト数を指定します。

`authenticatedESPByteCount`

認証された ESP バイト数を指定します。

`transportByteCount`

トランスポート バイト数を指定します。

`tunnelByteCount`

トンネル バイト数を指定します。

`offloadByteCount`

オフロード バイト数を指定します。

`totalSuccessfulPackets`

正常に送信されたパケットの合計数。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy0"} -->
## IPSEC_TRANSPORT_POLICY0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: トランスポート モード IPsec のクイック モード ネゴシエーション ポリシーを格納します。 (IPSEC_TRANSPORT_POLICY0)

**IPSEC\_TRANSPORT\_POLICY0**構造体には、トランスポート モード IPsec のクイック モード ネゴシエーション ポリシーが格納されます。 [IPSEC_TRANSPORT_POLICY2](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy2) を使用できます。

### 構文

```cpp
typedef struct IPSEC_TRANSPORT_POLICY0_ {
  UINT32                 numIpsecProposals;
  IPSEC_PROPOSAL0        *ipsecProposals;
  UINT32                 flags;
  UINT32                 ndAllowClearTimeoutSeconds;
  IPSEC_SA_IDLE_TIMEOUT0 saIdleTimeout;
  IKEEXT_EM_POLICY0      *emPolicy;
} IPSEC_TRANSPORT_POLICY0;
```

### メンバー

`numIpsecProposals`

ポリシー内のクイック モード提案の数。

`ipsecProposals`

クイック モード提案の配列。

詳細については、「 [IPSEC_PROPOSAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_proposal0) 」を参照してください。

`flags`

次の値の組み合わせ。

| IPsec ポリシー フラグ | 説明 |
| --- | --- |
| - **IPSEC\_POLICY\_FLAG\_ND\_SECURE** | セキュリティで保護されたリングでネゴシエーションの検出を行います。 |
| - **IPSEC\_POLICY\_FLAG\_ND\_BOUNDARY** | 信頼されていない境界ゾーンでネゴシエーション検出を行います。 |
| - **IPSEC\_POLICY\_FLAG\_NAT\_ENCAP\_ALLOW\_PEER\_BEHIND\_NAT** | 設定されている場合、IPsec は、ローカル コンピューターまたはリモート コンピューターがネットワーク アドレス変換 (NAT) デバイスの背後にあるが、両方ではないことを想定します。 これにより、安全性は低くなりますが、より柔軟な動作が可能になります。 |
| - **IPSEC\_POLICY\_FLAG\_NAT\_ENCAP\_ALLOW\_GENERAL\_NAT\_TRAVERSAL** | 設定されている場合、ローカル、リモート、または両方のマシンが NAT デバイスの背後にある場合、IPsec は既定のポートを想定します。 |
| - **IPSEC\_POLICY\_FLAG\_DONT\_NEGOTIATE\_SECOND\_LIFETIME** | 設定されている場合、インターネット キー交換 (IKE) は、クイック モード ネゴシエーション中に "秒" の有効期間に ISAKMP 属性を送信しません。 |
| - **IPSEC\_POLICY\_FLAG\_DONT\_NEGOTIATE\_BYTE\_LIFETIME** | 設定した場合、IKE は、クイック モード ネゴシエーション中に 'byte' 有効期間の ISAKMP 属性を送信しません。 |

`ndAllowClearTimeoutSeconds`

タイムアウト (秒単位)。 その後、IPsec セキュリティ アソシエーション (SA) はクリアに入ってくるパケットの受け入れを停止する必要があります。 ネゴシエーションの検出に使用されます。

`saIdleTimeout`

IPsec ポリシーの SA アイドル タイムアウトを指定する [IPSEC_SA_IDLE_TIMEOUT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_idle_timeout0) 構造体。

`emPolicy`

AuthIP 拡張モード認証ポリシー。

詳細については、「 [IKEEXT_EM_POLICY0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_em_policy0) 」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy1"} -->
## IPSEC_TRANSPORT_POLICY1 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: トランスポート モード IPsec のクイック モード ネゴシエーション ポリシーを格納します。 (IPSEC_TRANSPORT_POLICY1)

**IPSEC\_TRANSPORT\_POLICY1**構造体には、トランスポート モード IPsec のクイック モード ネゴシエーション ポリシーが格納されます。 [IPSEC_TRANSPORT_POLICY2](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy2) を使用できます。

### 構文

```cpp
typedef struct IPSEC_TRANSPORT_POLICY1_ {
  UINT32                 numIpsecProposals;
  IPSEC_PROPOSAL0        *ipsecProposals;
  UINT32                 flags;
  UINT32                 ndAllowClearTimeoutSeconds;
  IPSEC_SA_IDLE_TIMEOUT0 saIdleTimeout;
  IKEEXT_EM_POLICY1      *emPolicy;
} IPSEC_TRANSPORT_POLICY1;
```

### メンバー

`numIpsecProposals`

ポリシー内のクイック モード提案の数。

`ipsecProposals`

クイック モード提案の配列。

詳細については、「 [IPSEC_PROPOSAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_proposal0) 」を参照してください。

`flags`

次の値の組み合わせ。

| IPsec ポリシー フラグ | 意味 |
| --- | --- |
| - **IPSEC\_POLICY\_FLAG\_ND\_SECURE** | セキュリティで保護されたリングでネゴシエーションの検出を行います。 |
| - **IPSEC\_POLICY\_FLAG\_ND\_BOUNDARY** | 信頼されていない境界ゾーンでネゴシエーション検出を行います。 |
| - **IPSEC\_POLICY\_FLAG\_NAT\_ENCAP\_ALLOW\_PEER\_BEHIND\_NAT** | 設定されている場合、IPsec は、ローカル コンピューターまたはリモート コンピューターがネットワーク アドレス変換 (NAT) デバイスの背後にあるが、両方ではないことを想定します。 これにより、安全性は低くなりますが、より柔軟な動作が可能になります。 |
| - **IPSEC\_POLICY\_FLAG\_NAT\_ENCAP\_ALLOW\_GENERAL\_NAT\_TRAVERSAL** | 設定されている場合、ローカル、リモート、または両方のマシンが NAT デバイスの背後にある場合、IPsec は既定のポートを想定します。 |
| - **IPSEC\_POLICY\_FLAG\_DONT\_NEGOTIATE\_SECOND\_LIFETIME** | 設定されている場合、インターネット キー交換 (IKE) は、クイック モード ネゴシエーション中に "秒" の有効期間に ISAKMP 属性を送信しません。 |
| - **IPSEC\_POLICY\_FLAG\_DONT\_NEGOTIATE\_BYTE\_LIFETIME** | 設定した場合、IKE は、クイック モード ネゴシエーション中に 'byte' 有効期間の ISAKMP 属性を送信しません。 |

`ndAllowClearTimeoutSeconds`

タイムアウト (秒単位)。 その後、IPsec セキュリティ アソシエーション (SA) はクリアに入ってくるパケットの受け入れを停止する必要があります。 ネゴシエーションの検出に使用されます。

`saIdleTimeout`

IPsec ポリシーの SA アイドル タイムアウトを指定する [IPSEC_SA_IDLE_TIMEOUT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_idle_timeout0) 構造体。

`emPolicy`

AuthIP 拡張モード認証ポリシー。

詳細については、「 [IKEEXT_EM_POLICY1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_em_policy1) 」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy2"} -->
## IPSEC_TRANSPORT_POLICY2 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy2
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: トランスポート モード IPsec のクイック モード ネゴシエーション ポリシーを格納します。 (IPSEC_TRANSPORT_POLICY2)

**IPSEC\_TRANSPORT\_POLICY2**構造体には、トランスポート モード IPsec のクイック モード ネゴシエーション ポリシーが格納されます。 [IPSEC_TRANSPORT_POLICY0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy0) を使用できます。

### 構文

```cpp
typedef struct IPSEC_TRANSPORT_POLICY2_ {
  UINT32                 numIpsecProposals;
  IPSEC_PROPOSAL0        *ipsecProposals;
  UINT32                 flags;
  UINT32                 ndAllowClearTimeoutSeconds;
  IPSEC_SA_IDLE_TIMEOUT0 saIdleTimeout;
  IKEEXT_EM_POLICY2      *emPolicy;
} IPSEC_TRANSPORT_POLICY2;
```

### メンバー

`numIpsecProposals`

型: **UINT32**

ポリシー内のクイック モード提案の数。

`ipsecProposals`

種類: [IPSEC_PROPOSAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_proposal0)\*

クイック モードの提案の配列。

`flags`

型: **UINT32**

次の値の組み合わせ。

| IPsec ポリシー フラグ | 意味 |
| --- | --- |
| - **IPSEC\_POLICY\_FLAG\_ND\_SECURE** | セキュリティで保護されたリングでネゴシエーション検出を行います。 |
| - **IPSEC\_POLICY\_FLAG\_ND\_BOUNDARY** | 信頼されていない境界ゾーンでネゴシエーション検出を行います。 |
| - **IPSEC\_POLICY\_FLAG\_NAT\_ENCAP\_ALLOW\_PEER\_BEHIND\_NAT** | 設定されている場合、IPsec では、ローカル コンピューターまたはリモート コンピューターのいずれかがネットワーク アドレス変換 (NAT) デバイスの背後にあると想定されますが、両方は想定されません。 これにより、安全性は低くなりますが、より柔軟な動作が可能になります。 |
| - **IPSEC\_POLICY\_FLAG\_NAT\_ENCAP\_ALLOW\_GENERAL\_NAT\_TRAVERSAL** | 設定されている場合、IPsec は、ローカル、リモート、または両方のマシンが NAT デバイスの背後にある場合に、既定のポートを想定します。 |
| - **IPSEC\_POLICY\_FLAG\_DONT\_NEGOTIATE\_SECOND\_LIFETIME** | 設定した場合、インターネット キー交換 (IKE) は、クイック モード ネゴシエーション中に "秒" の有効期間にわたって ISAKMP 属性を送信しません。 |
| - **IPSEC\_POLICY\_FLAG\_DONT\_NEGOTIATE\_BYTE\_LIFETIME** | 設定した場合、IKE は、クイック モード ネゴシエーション中に 'byte' の有効期間にわたって ISAKMP 属性を送信しません。 |
| - **IPSEC\_POLICY\_FLAG\_KEY\_MANAGER\_ALLOW\_DICTATE\_KEY** | クイック モード ポリシーのキーディクテーションを許可します。 AuthIP ポリシーにのみ適用されます。 |
| - **IPSEC\_POLICY\_FLAG\_KEY\_MANAGER\_ALLOW\_NOTIFY\_KEY ** | クイック モード ポリシーのキー通知を許可します。 AuthIP/IKE/IKEv2 ポリシーに適用されます。 |

`ndAllowClearTimeoutSeconds`

型: **UINT32**

タイムアウト (秒単位)。 その後、IPsec セキュリティ アソシエーション (SA) はクリアに入ってくるパケットの受け入れを停止する必要があります。 ネゴシエーション検出に使用されます。

`saIdleTimeout`

種類: [IPSEC_SA_IDLE_TIMEOUT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_idle_timeout0)

IPsec ポリシーの SA アイドル タイムアウト。

`emPolicy`

種類: [IKEEXT_EM_POLICY2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_em_policy2)\*

AuthIP 拡張モード認証ポリシー。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoint0"} -->
## IPSEC_TUNNEL_ENDPOINT0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoint0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: トンネル モード SA のエンドポイントのアドレス情報を格納するために使用されます。

**IPSEC\_TUNNEL\_ENDPOINT0**構造体は、トンネル モード SA のエンドポイントのアドレス情報を格納するために使用されます。

### 構文

```cpp
typedef struct IPSEC_TUNNEL_ENDPOINT0_ {
  FWP_IP_VERSION ipVersion;
  union {
    UINT32 v4Address;
    UINT8  v6Address[16];
  };
} IPSEC_TUNNEL_ENDPOINT0;
```

### Members

`ipVersion`

型: [FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version)

IP バージョンを指定します。 トンネル モードでは、これは外部ヘッダーのバージョンです。

`v4Address`

型: **UINT32**

case(FWP\_IP\_VERSION\_V4)

`v6Address[16]`

型: **UINT8[16]**

case(FWP\_IP\_VERSION\_V6)

### 注釈

トンネルのエンドポイント アドレスを含む名前のない共用体の場合は、switch\_type(FWP\_IP\_VERSION)、switch\_is(ipVersion)。

**IPSEC\_TUNNEL\_ENDPOINT0** は、IPSEC\_TUNNEL\_ENDPOINTの特定の実装です。 詳細については、「WFP Version-Independent 名の [と Windows](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) の特定のバージョンを対象とする」を参照してください。

### Requirements

| Requirement | 価値 |
| --- | --- |
| **サポートされる最小クライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints0"} -->
## IPSEC_TUNNEL_ENDPOINTS0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: トンネル モード SA のエンドポイントを格納するために使用されます。 (IPSEC_TUNNEL_ENDPOINTS0)

**IPSEC\_TUNNEL\_ENDPOINTS0**構造は、トンネル モード SA のエンドポイントを格納するために使用されます。 [IPSEC_TUNNEL_ENDPOINTS2](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints2) を使用できます。

### 構文

```cpp
typedef struct IPSEC_TUNNEL_ENDPOINTS0_ {
  FWP_IP_VERSION ipVersion;
  union {
    UINT32 localV4Address;
    UINT8  localV6Address[16];
  };
  union {
    UINT32 remoteV4Address;
    UINT8  remoteV6Address[16];
  };
} IPSEC_TUNNEL_ENDPOINTS0;
```

### メンバー

`ipVersion`

アドレスの IP バージョン。

詳細については、「 [FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version) 」を参照してください。

`localV4Address`

case(FWP\_IP\_VERSION\_V4)

`localV6Address[16]`

case(FWP\_IP\_VERSION\_V6)

switch\_type(FWP\_IP\_VERSION),switch\_is(ipVersion)

リモート トンネルのエンドポイント アドレスを含むタグ付き共用体。

`remoteV4Address`

case(FWP\_IP\_VERSION\_V4)

`remoteV6Address[16]`

case(FWP\_IP\_VERSION\_V6)

### 解説

ローカル トンネルのエンドポイント アドレスを含む名前のない共用体の場合は、switch\_type(FWP\_IP\_VERSION)、switch\_is(ipVersion)。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints1"} -->
## IPSEC_TUNNEL_ENDPOINTS1 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: トンネル モード SA のエンドポイントを格納するために使用されます。 (IPSEC_TUNNEL_ENDPOINTS1)

**IPSEC\_TUNNEL\_ENDPOINTS1**構造は、トンネル モード SA のエンドポイントを格納するために使用されます。 [IPSEC_TUNNEL_ENDPOINTS2](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints2) を使用できます。

### 構文

```cpp
typedef struct IPSEC_TUNNEL_ENDPOINTS1_ {
  FWP_IP_VERSION ipVersion;
  union {
    UINT32 localV4Address;
    UINT8  localV6Address[16];
  };
  union {
    UINT32 remoteV4Address;
    UINT8  remoteV6Address[16];
  };
  UINT64         localIfLuid;
} IPSEC_TUNNEL_ENDPOINTS1;
```

### メンバー

`ipVersion`

IP バージョンを指定する [FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version) 値。 トンネル モードでは、これは外部ヘッダーのバージョンです。

`localV4Address`

case(FWP\_IP\_VERSION\_V4)

`localV6Address[16]`

case(FWP\_IP\_VERSION\_V6)

switch\_type(FWP\_IP\_VERSION),switch\_is(ipVersion)

リモート トンネルのエンドポイント アドレスを含むタグ付き共用体。

`remoteV4Address`

case(FWP\_IP\_VERSION\_V4)

`remoteV6Address[16]`

case(FWP\_IP\_VERSION\_V6)

`localIfLuid`

上記で指定したローカル アドレスに対応するローカル インターフェイスの省略可能な LUID。

### 注釈

ローカル トンネルのエンドポイント アドレスを含む名前のない共用体の場合は、switch\_type(FWP\_IP\_VERSION)、switch\_is(ipVersion)。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints2"} -->
## IPSEC_TUNNEL_ENDPOINTS2 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints2
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: トンネル モード SA のエンドポイントを格納するために使用されます。 (IPSEC_TUNNEL_ENDPOINTS2)

**IPSEC\_TUNNEL\_ENDPOINTS2**構造体は、トンネル モード SA のエンドポイントを格納するために使用されます。 [IPSEC_TUNNEL_ENDPOINTS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints1) を使用できます。 Windows Vista では、 [IPSEC_TUNNEL_ENDPOINTS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints0) を使用できます。

### 構文

```cpp
typedef struct IPSEC_TUNNEL_ENDPOINTS2_ {
  FWP_IP_VERSION         ipVersion;
  union {
    UINT32 localV4Address;
    UINT8  localV6Address[16];
  };
  union {
    UINT32 remoteV4Address;
    UINT8  remoteV6Address[16];
  };
  UINT64                 localIfLuid;
  wchar_t                *remoteFqdn;
  UINT32                 numAddresses;
  IPSEC_TUNNEL_ENDPOINT0 *remoteAddresses;
} IPSEC_TUNNEL_ENDPOINTS2;
```

### Members

`ipVersion`

型: [FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ne-fwptypes-fwp_ip_version)

IP バージョンを指定します。 トンネル モードでは、これは外部ヘッダーのバージョンです。

`localV4Address`

型: **UINT32**

case(FWP\_IP\_VERSION\_V4)

`localV6Address[16]`

型: **UINT8[16]**

case(FWP\_IP\_VERSION\_V6)

switch\_type(FWP\_IP\_VERSION)、switch\_is(ipVersion)

リモート トンネルエンドポイントアドレスを含むタグ付き共用体。

`remoteV4Address`

型: **UINT32**

case(FWP\_IP\_VERSION\_V4)

`remoteV6Address[16]`

型: **UINT8[16]**

case(FWP\_IP\_VERSION\_V6)

`localIfLuid`

型: **UINT64**

上記で指定したローカル アドレスに対応するローカル インターフェイスの省略可能な LUID。

`remoteFqdn`

型: **wchar\_t\***

非対称トンネリングをサポートするための複数のリモート アドレスと完全修飾ドメイン名の構成。

`numAddresses`

型: **UINT32**

リモート トンネル アドレスの数。

`remoteAddresses`

型: [IPSEC_TUNNEL_ENDPOINT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoint0)\*

[size\_is(numAddresses)]

リモート トンネルエンドポイントアドレス情報。

### 注釈

ローカル トンネルのエンドポイント アドレスを含む名前のない共用体の場合は、switch\_type(FWP\_IP\_VERSION)、switch\_is(ipVersion)。

### Requirements

| Requirement | 価値 |
| --- | --- |
| **サポートされる最小クライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy0"} -->
## IPSEC_TUNNEL_POLICY0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: トンネル モード IPsec のクイック モード ネゴシエーション ポリシーを格納します。 (IPSEC_TUNNEL_POLICY0)

**IPSEC\_TUNNEL\_POLICY0**構造体には、トンネル モード IPsec のクイック モード ネゴシエーション ポリシーが格納されます。 [IPSEC_TUNNEL_POLICY2](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy2) を使用できます。

### 構文

```cpp
typedef struct IPSEC_TUNNEL_POLICY0_ {
  UINT32                  flags;
  UINT32                  numIpsecProposals;
  IPSEC_PROPOSAL0         *ipsecProposals;
  IPSEC_TUNNEL_ENDPOINTS0 tunnelEndpoints;
  IPSEC_SA_IDLE_TIMEOUT0  saIdleTimeout;
  IKEEXT_EM_POLICY0       *emPolicy;
} IPSEC_TUNNEL_POLICY0;
```

### メンバー

`flags`

次の値の組み合わせ。

| IPsec ポリシー フラグ | 意味 |
| --- | --- |
| - **IPSEC\_POLICY\_FLAG\_ND\_SECURE** | セキュリティで保護されたリングでネゴシエーション検出を行います。 |
| - **IPSEC\_POLICY\_FLAG\_ND\_BOUNDARY** | 信頼されていない境界ゾーンでネゴシエーション検出を行います。 |
| - **IPSEC\_POLICY\_FLAG\_CLEAR\_DF\_ON\_TUNNEL** | IPsec トンネリングされたパケットの外部 IP ヘッダーの "DontFragment" ビットをクリアします。 |
| - **IPSEC\_POLICY\_FLAG\_DONT\_NEGOTIATE\_SECOND\_LIFETIME** | 設定した場合、インターネット キー交換 (IKE) は、クイック モード ネゴシエーション中に "秒" の有効期間にわたって ISAKMP 属性を送信しません。 |
| - **IPSEC\_POLICY\_FLAG\_DONT\_NEGOTIATE\_BYTE\_LIFETIME** | 設定した場合、IKE は、クイック モード ネゴシエーション中に 'byte' の有効期間にわたって ISAKMP 属性を送信しません。 |

`numIpsecProposals`

ポリシー内のクイック モード提案の数。

`ipsecProposals`

クイック モードの提案の配列。

詳細については、「 [IPSEC_PROPOSAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_proposal0) 」を参照してください。

`tunnelEndpoints`

このポリシーから生成された IPsec セキュリティ アソシエーション (SA) のトンネル エンドポイント。

詳細については、「 [IPSEC_TUNNEL_ENDPOINTS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints0) 」を参照してください。

`saIdleTimeout`

IPsec ポリシーの SA アイドル タイムアウトを指定する [IPSEC_SA_IDLE_TIMEOUT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_idle_timeout0) 構造体。

`emPolicy`

AuthIP 拡張モード認証ポリシー。

詳細については、「 [IKEEXT_EM_POLICY0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_em_policy0) 」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy1"} -->
## IPSEC_TUNNEL_POLICY1 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: トンネル モード IPsec のクイック モード ネゴシエーション ポリシーを格納します。 (IPSEC_TUNNEL_POLICY1)

**IPSEC\_TUNNEL\_POLICY1**構造体には、トンネル モード IPsec のクイック モード ネゴシエーション ポリシーが格納されます。 [IPSEC_TUNNEL_POLICY2](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy2) を使用できます。

### 構文

```cpp
typedef struct IPSEC_TUNNEL_POLICY1_ {
  UINT32                  flags;
  UINT32                  numIpsecProposals;
  IPSEC_PROPOSAL0         *ipsecProposals;
  IPSEC_TUNNEL_ENDPOINTS1 tunnelEndpoints;
  IPSEC_SA_IDLE_TIMEOUT0  saIdleTimeout;
  IKEEXT_EM_POLICY1       *emPolicy;
} IPSEC_TUNNEL_POLICY1;
```

### メンバー

`flags`

次の値の組み合わせ。

| IPsec ポリシー フラグ | 説明 |
| --- | --- |
| - **IPSEC\_POLICY\_FLAG\_ND\_SECURE** | セキュリティで保護されたリングでネゴシエーションの検出を行います。 |
| - **IPSEC\_POLICY\_FLAG\_ND\_BOUNDARY** | 信頼されていない境界ゾーンでネゴシエーション検出を行います。 |
| - **IPSEC\_POLICY\_FLAG\_CLEAR\_DF\_ON\_TUNNEL** | IPsec トンネリング パケットの外部 IP ヘッダーの "DontFragment" ビットをクリアします。 |
| - **IPSEC\_POLICY\_FLAG\_DONT\_NEGOTIATE\_SECOND\_LIFETIME** | 設定されている場合、インターネット キー交換 (IKE) は、クイック モード ネゴシエーション中に "秒" の有効期間に ISAKMP 属性を送信しません。 |
| - **IPSEC\_POLICY\_FLAG\_DONT\_NEGOTIATE\_BYTE\_LIFETIME** | 設定した場合、IKE は、クイック モード ネゴシエーション中に 'byte' 有効期間の ISAKMP 属性を送信しません。 |
| - **IPSEC\_POLICY\_FLAG\_ENABLE\_V6\_IN\_V4\_TUNNELING** | IPv4 IPsec トンネリング内で IPv6 をネゴシエートします。 トンネル モード ポリシーにのみ適用され、IKEv2 でのみサポートされます。 |
| - **IPSEC\_POLICY\_FLAG\_ENABLE\_SERVER\_ADDR\_ASSIGNMENT** | アドレス割り当てのために RAS VPN サーバーへの呼び出しを有効にします。 トンネル モード ポリシーにのみ適用され、IKEv2 でのみサポートされます。 |
| - **IPSEC\_POLICY\_FLAG\_TUNNEL\_ALLOW\_OUTBOUND\_CLEAR\_CONNECTION** | 送信接続でトンネル ポリシーをバイパスできるようにします。 トンネル ゲートウェイのトンネル モード ポリシーにのみ適用されます。 トンネル クライアントでは設定しないでください。 |
| - **IPSEC\_POLICY\_FLAG\_TUNNEL\_BYPASS\_ALREADY\_SECURE\_CONNECTION** | ESP または UDP 500/4500 トラフィックがトンネルをバイパスすることを許可します。 トンネル モード ポリシーにのみ適用されます。 |
| - **IPSEC\_POLICY\_FLAG\_TUNNEL\_BYPASS\_ICMPV6** | ICMPv6 トラフィックがトンネルをバイパスすることを許可します。 トンネル モード ポリシーにのみ適用されます。 |

`numIpsecProposals`

ポリシー内のクイック モード提案の数。

`ipsecProposals`

クイック モード提案の配列。

詳細については、「 [IPSEC_PROPOSAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_proposal0) 」を参照してください。

`tunnelEndpoints`

このポリシーから生成された IPsec セキュリティ 関連付け (SA) のトンネル エンドポイント。

詳細については、「 [IPSEC_TUNNEL_ENDPOINTS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints1) 」を参照してください。

`saIdleTimeout`

IPsec ポリシーの SA アイドル タイムアウトを指定する [IPSEC_SA_IDLE_TIMEOUT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_idle_timeout0) 構造体。

`emPolicy`

AuthIP 拡張モード認証ポリシー。

詳細については、「 [IKEEXT_EM_POLICY1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_em_policy1) 」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy2"} -->
## IPSEC_TUNNEL_POLICY2 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy2
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: トンネル モード IPsec のクイック モード ネゴシエーション ポリシーを格納します。 (IPSEC_TUNNEL_POLICY2)

**IPSEC\_TUNNEL\_POLICY2**構造体には、トンネル モード IPsec のクイック モード ネゴシエーション ポリシーが格納されます。 [IPSEC_TUNNEL_POLICY1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy1) を使用できます。 Windows Vista では、 [IPSEC_TUNNEL_POLICY0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy0) を使用できます。

### 構文

```cpp
typedef struct IPSEC_TUNNEL_POLICY2_ {
  UINT32                  flags;
  UINT32                  numIpsecProposals;
  IPSEC_PROPOSAL0         *ipsecProposals;
  IPSEC_TUNNEL_ENDPOINTS2 tunnelEndpoints;
  IPSEC_SA_IDLE_TIMEOUT0  saIdleTimeout;
  IKEEXT_EM_POLICY2       *emPolicy;
  UINT32                  fwdPathSaLifetime;
} IPSEC_TUNNEL_POLICY2;
```

### Members

`flags`

型: **UINT32**

次の値の組み合わせ。

| IPsec ポリシー フラグ | Meaning |
| --- | --- |
| - **IPSEC\_POLICY\_FLAG\_ND\_SECURE** | セキュリティで保護されたリングでネゴシエーションの検出を行います。 |
| - **IPSEC\_POLICY\_FLAG\_ND\_BOUNDARY** | 信頼されていない境界ゾーンでネゴシエーション検出を行います。 |
| - **IPSEC\_POLICY\_FLAG\_CLEAR\_DF\_ON\_TUNNEL** | IPsec トンネリング パケットの外部 IP ヘッダーの "DontFragment" ビットをクリアします。 |
| - **IPSEC\_POLICY\_FLAG\_DONT\_NEGOTIATE\_SECOND\_LIFETIME** | 設定した場合、インターネット キー Exchange (IKE) は、クイック モード ネゴシエーション中に "秒" の有効期間にわたって ISAKMP 属性を送信しません。 |
| - **IPSEC\_POLICY\_FLAG\_DONT\_NEGOTIATE\_BYTE\_LIFETIME** | 設定した場合、IKE はクイック モード ネゴシエーション中に 'byte' の有効期間中に ISAKMP 属性を送信しません。 |
| - **IPSEC\_POLICY\_FLAG\_ENABLE\_V6\_IN\_V4\_TUNNELING** | IPv4 IPsec トンネリング内で IPv6 をネゴシエートします。 トンネル モード ポリシーにのみ適用され、IKEv2 でのみサポートされます。 |
| - **IPSEC\_POLICY\_FLAG\_ENABLE\_SERVER\_ADDR\_ASSIGNMENT** | アドレス割り当てのために RAS VPN サーバーへの呼び出しを有効にします。 トンネル モード ポリシーにのみ適用され、IKEv2 でのみサポートされます。 |
| - **IPSEC\_POLICY\_FLAG\_TUNNEL\_ALLOW\_OUTBOUND\_CLEAR\_CONNECTION** | 送信接続でトンネル ポリシーをバイパスできるようにします。 トンネル ゲートウェイのトンネル モード ポリシーにのみ適用されます。 トンネル クライアントでは設定しないでください。 |
| - **IPSEC\_POLICY\_FLAG\_TUNNEL\_BYPASS\_ALREADY\_SECURE\_CONNECTION** | ESP または UDP 500/4500 トラフィックがトンネルをバイパスすることを許可します。 トンネル モード ポリシーにのみ適用されます。 |
| - **IPSEC\_POLICY\_FLAG\_TUNNEL\_BYPASS\_ICMPV6** | ICMPv6 トラフィックがトンネルをバイパスすることを許可します。 トンネル モード ポリシーにのみ適用されます。 |
| - **IPSEC\_POLICY\_FLAG\_KEY\_MANAGER\_ALLOW\_DICTATE\_KEY** | クイック モード ポリシーのキーディクテーションを許可します。 AuthIP ポリシーにのみ適用されます。 |
| - **IPSEC\_POLICY\_FLAG\_KEY\_MANAGER\_ALLOW\_NOTIFY\_KEY ** | クイック モード ポリシーのキー通知を許可します。 AuthIP/IKE/IKEv2 ポリシーに適用されます。 |
| - **IPSEC\_POLICY\_FLAG\_POINT\_TO\_SITE\_TUNNEL** | 仮想ネットワークに接続する個々のクライアントによって使用されるポイント対サイト VPN トンネル用の IPsec ポリシーを指定します。 |

`numIpsecProposals`

型: **UINT32**

ポリシー内のクイック モード提案の数。

`ipsecProposals`

型: [IPSEC_PROPOSAL0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_proposal0)\*

クイック モード提案の配列。

`tunnelEndpoints`

型: [IPSEC_TUNNEL_ENDPOINTS2](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints2)

このポリシーから生成された IPsec セキュリティ アソシエーション (SA) のトンネル エンドポイント。

`saIdleTimeout`

型: [IPSEC_SA_IDLE_TIMEOUT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_idle_timeout0)

IPsec ポリシーの SA アイドル タイムアウトを指定します。

`emPolicy`

型: [IKEEXT_EM_POLICY2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_em_policy2)\*

AuthIP 拡張モード認証ポリシー。

`fwdPathSaLifetime`

型: **UINT32**

この接続の時間の長さを示す前方パス SA の有効期間。

### Requirements

| Requirement | 価値 |
| --- | --- |
| **サポートされる最小クライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_v4_udp_encapsulation0"} -->
## IPSEC_V4_UDP_ENCAPSULATION0 (ipsectypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_v4_udp_encapsulation0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: セキュリティ ペイロード (ESP) カプセル化カプセル化用のユーザー データグラム プロトコル (UDP) カプセル化ポートを格納します。

**IPSEC\_V4\_UDP\_ENCAPSULATION0**構造体には、セキュリティ ペイロード (ESP) カプセル化用のユーザー データグラム プロトコル (UDP) カプセル化ポートが格納されます。

### 構文

```cpp
typedef struct IPSEC_V4_UDP_ENCAPSULATION0_ {
  UINT16 localUdpEncapPort;
  UINT16 remoteUdpEncapPort;
} IPSEC_V4_UDP_ENCAPSULATION0;
```

### メンバー

`localUdpEncapPort`

ソース UDP カプセル化ポート。

`remoteUdpEncapPort`

宛先 UDP カプセル化ポート。

### 注釈

これは、IPsec NAT トラバーサル仕様の一部として NAT が検出された場合にのみ使用されます。

**IPSEC\_V4\_UDP\_ENCAPSULATION0** は、IPSEC\_V4\_UDP\_ENCAPSULATIONの特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| **Header** | ipsectypes.h |
<!-- /MSL-PAGE -->
