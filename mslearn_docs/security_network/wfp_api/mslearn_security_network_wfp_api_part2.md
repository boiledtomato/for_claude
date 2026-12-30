# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Windows Filtering Platform API リファレンス (fwpmu / IPsec など) (part 2)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 166

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd1"} -->
## FwpmIPsecTunnelAdd1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmipsectunneladd1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-04-30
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
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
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

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmlayercreateenumhandle0"} -->
## FwpmLayerCreateEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayercreateenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: レイヤー オブジェクトのセットを列挙するために使用するハンドルを作成します。

**FwpmLayerCreateEnumHandle0** 関数は、レイヤー オブジェクトのセットを列挙するために使用されるハンドルを作成します。

### 構文

```cpp
DWORD FwpmLayerCreateEnumHandle0(
  [in]           HANDLE                          engineHandle,
  [in, optional] const FWPM_LAYER_ENUM_TEMPLATE0 *enumTemplate,
  [out]          HANDLE                          *enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] enumTemplate`

種類: [FWPM_LAYER_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_layer_enum_template0)\*

列挙を選択的に制限するテンプレート。

`[out] enumHandle`

種類: **HANDLE\***

レイヤー列挙のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*enumTemplate* が **NULL の**場合は、すべてのレイヤーが返されます。

列挙子は "ライブ" ではありません。 **つまり、FwpmLayerCreateEnumHandle0** の呼び出しが返された後にシステムに加えられた変更は反映されません。 結果が最新であることを確認する必要がある場合は、同じ明示的なトランザクション内から **FwpmLayerCreateEnumHandle0** と [FwpmLayerEnum0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmlayerenum0) を呼び出す必要があります。

呼び出し元は、 [FwpmLayerDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmlayerdestroyenumhandle0) の呼び出しによって返されたハンドルを解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) レイヤーのコンテナーにFWPM\_ACTRL\_ENUMアクセスし、 **レイヤーへのアクセスFWPM\_ACTRL\_READ** 必要があります。 呼び出し元が **FWPM\_ACTRL\_READ** アクセス権を持つレイヤーのみが返されます。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmLayerCreateEnumHandle0** は、FwpmLayerCreateEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmlayerdestroyenumhandle0"} -->
## FwpmLayerDestroyEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayerdestroyenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FwpmFilterCreateEnumHandle0 によって返されるハンドルを解放します。 (FwpmLayerDestroyEnumHandle0)

**FwpmLayerDestroyEnumHandle0** 関数は[、FwpmFilterCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfiltercreateenumhandle0) によって返されるハンドルを解放します。

### 構文

```cpp
DWORD FwpmLayerDestroyEnumHandle0(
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

[FwpmLayerCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmlayercreateenumhandle0) の呼び出しによって作成されたレイヤー列挙のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

**FwpmLayerDestroyEnumHandle0** は、FwpmLayerDestroyEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmlayerenum0"} -->
## FwpmLayerEnum0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayerenum0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: レイヤー列挙子から結果の次のページを返します。

**FwpmLayerEnum0** 関数は、レイヤー列挙子から結果の次のページを返します。

### 構文

```cpp
DWORD FwpmLayerEnum0(
  [in]  HANDLE      engineHandle,
  [in]  HANDLE      enumHandle,
  [in]  UINT32      numEntriesRequested,
  [out] FWPM_LAYER0 ***entries,
  [out] UINT32      *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[FwpmLayerCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmlayercreateenumhandle0) の呼び出しによって作成されたレイヤー列挙のハンドル。

`[in] numEntriesRequested`

種類: **UINT32**

要求されたレイヤー エントリの数。

`[out] entries`

種類: [FWPM_LAYER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_layer0)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

型: **UINT32\***

返されるレイヤー エントリの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | レイヤーが正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙体は使い果たされます。

返されるエントリの配列 (個々のエントリ自体ではなく) は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって解放する必要があります。

同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目に続く項目の次のセットが返されます。

**FwpmLayerEnum0** は、FwpmLayerEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmlayergetbyid0"} -->
## FwpmLayerGetById0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayergetbyid0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: レイヤー オブジェクトを取得します。 (FwpmLayerGetById0)

**FwpmLayerGetById0** 関数は、レイヤー オブジェクトを取得します。

### 構文

```cpp
DWORD FwpmLayerGetById0(
  [in]  HANDLE      engineHandle,
  [in]  UINT16      id,
  [out] FWPM_LAYER0 **layer
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

種類: **UINT16**

目的のレイヤーの識別子。 使用可能な値の一覧については、Windows フィルター プラットフォームの WDK ドキュメントの [「ランタイム フィルターレイヤー識別子](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/run-time-filtering-layer-identifiers) 」を参照してください。

`[out] layer`

種類: [FWPM_LAYER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_layer0)\*\*

レイヤー情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | レイヤーが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

呼び出し元には、レイヤーへの [アクセスFWPM_ACTRL_READ](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) 必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmLayerGetById0** は、FwpmLayerGetById の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmlayergetbykey0"} -->
## FwpmLayerGetByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayergetbykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: レイヤー オブジェクトを取得します。 (FwpmLayerGetByKey0)

**FwpmLayerGetByKey0** 関数は、レイヤー オブジェクトを取得します。

### 構文

```cpp
DWORD FwpmLayerGetByKey0(
  [in]  HANDLE      engineHandle,
  [in]  const GUID  *key,
  [out] FWPM_LAYER0 **layer
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] key`

型: **const GUID\***

レイヤーの一意識別子。 使用可能な GUID 値の一覧については、「 [レイヤー識別子のフィルター処理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/management-filtering-layer-identifiers-) 」を参照してください。

`[out] layer`

種類: [FWPM_LAYER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_layer0)\*\*

レイヤー情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | レイヤーが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

呼び出し元には、レイヤーへの [アクセスFWPM_ACTRL_READ](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) 必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmLayerGetByKey0** は、FwpmLayerGetByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmlayergetsecurityinfobykey0"} -->
## FwpmLayerGetSecurityInfoByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayergetsecurityinfobykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: レイヤー オブジェクトのセキュリティ記述子のコピーを取得します。

**FwpmLayerGetSecurityInfoByKey0** 関数は、レイヤー オブジェクトのセキュリティ記述子のコピーを取得します。

### 構文

```cpp
DWORD FwpmLayerGetSecurityInfoByKey0(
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

レイヤーの一意識別子。 使用可能な GUID 値の一覧については、「 [レイヤー識別子のフィルター処理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/management-filtering-layer-identifiers-) 」を参照してください。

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

*キー* パラメーターが **NULL** の場合、または **NULL** GUID の場合、この関数はレイヤー コンテナーのセキュリティ情報を管理します。

返される *securityDescriptor* パラメーターは [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しを通じて解放する必要があります。 他の 4 つの (省略可能) 返されるパラメーターは、 *securityDescriptor* パラメーター内のアドレスを指しているため、解放しないでください。

この関数は、標準の Win32 [GetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-getsecurityinfo) 関数と同様に動作します。 呼び出し元には、 **GetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmLayerGetSecurityInfoByKey0** は、FwpmLayerGetSecurityInfoByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmlayersetsecurityinfobykey0"} -->
## FwpmLayerSetSecurityInfoByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmlayersetsecurityinfobykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: レイヤー オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。

**FwpmLayerSetSecurityInfoByKey0** 関数は、レイヤー オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。

### 構文

```cpp
DWORD FwpmLayerSetSecurityInfoByKey0(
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

レイヤーの一意識別子。 使用可能な GUID 値の一覧については、「 [レイヤー識別子のフィルター処理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/management-filtering-layer-identifiers-) 」を参照してください。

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

*キー* パラメーターが **NULL** の場合、または **NULL** GUID の場合、この関数はレイヤー コンテナーのセキュリティ情報を管理します。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、標準の Win32 [SetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-setsecurityinfo) 関数と同様に動作します。 呼び出し元には **、SetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmLayerSetSecurityInfoByKey0** は、FwpmLayerSetSecurityInfoByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventcreateenumhandle0"} -->
## FwpmNetEventCreateEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventcreateenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: ネットワーク イベントのセットを列挙するために使用するハンドルを作成します。

**FwpmNetEventCreateEnumHandle0** 関数は、ネットワーク イベントのセットを列挙するために使用されるハンドルを作成します。

### 構文

```cpp
DWORD FwpmNetEventCreateEnumHandle0(
  [in]           HANDLE                              engineHandle,
  [in, optional] const FWPM_NET_EVENT_ENUM_TEMPLATE0 *enumTemplate,
  [out]          HANDLE                              *enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] enumTemplate`

種類: [FWPM_NET_EVENT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_enum_template0)\*

列挙を選択的に制限するテンプレート。

`[out] enumHandle`

種類: **HANDLE\***

ネットワーク イベント列挙のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*enumTemplate* が **NULL の**場合は、すべてのネットワーク イベント オブジェクトが返されます。

呼び出し元は、返されるハンドルを解放するために [FwpmNetEventDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventdestroyenumhandle0) を呼び出す必要があります。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は、イベントのコンテナーに [FWPM_ACTRL_ENUM](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) アクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmNetEventCreateEnumHandle0** は、FwpmNetEventCreateEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventdestroyenumhandle0"} -->
## FwpmNetEventDestroyEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventdestroyenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FwpmNetEventCreateEnumHandle0 によって返されるハンドルを解放します。

**FwpmNetEventDestroyEnumHandle0** 関数は[、FwpmNetEventCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventcreateenumhandle0) によって返されるハンドルを解放します。

### 構文

```cpp
DWORD FwpmNetEventDestroyEnumHandle0(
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

[FwpmNetEventCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventcreateenumhandle0) の呼び出しによって作成されたネットワーク イベント列挙のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

**FwpmNetEventDestroyEnumHandle0** は、FwpmNetEventDestroyEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum0"} -->
## FwpmNetEventEnum0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: ネットワーク イベント列挙子から結果の次のページを返します。 (FwpmNetEventEnum0)

**FwpmNetEventEnum0** 関数は、ネットワーク イベント列挙子から結果の次のページを返します。
**注** **FwpmNetEventEnum0** は、Windows Vista で使用される FwpmNetEventEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合、 [FwpmNetEventEnum1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventenum1) を使用できます。 Windows 8では、[FwpmNetEventEnum2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventenum2) を使用できます。
### 構文

```cpp
DWORD FwpmNetEventEnum0(
  [in]  HANDLE          engineHandle,
  [in]  HANDLE          enumHandle,
  [in]  UINT32          numEntriesRequested,
  [out] FWPM_NET_EVENT0 ***entries,
  [out] UINT32          *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[FwpmNetEventCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventcreateenumhandle0) の呼び出しによって作成されたネットワーク イベント列挙のハンドル。

`[in] numEntriesRequested`

型: **UINT32**

要求された列挙エントリの数。

`[out] entries`

種類: [FWPM_NET_EVENT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event0)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

種類: **UINT32\***

返される列挙エントリの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | ネットワーク イベントが正常に列挙されました。 |
| - **FWP\_E\_NET\_EVENTS\_DISABLED**<br>- 0x80320013 | ネットワーク診断イベントのコレクションは無効になっています。 [FwpmEngineSetOption0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmenginesetoption0) を呼び出して有効にします。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙は使い果たされます。

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって、返されるエントリの配列 (個々のエントリ自体ではない) を解放する必要があります。

同じ *enumHandle* パラメーターを使用する後続の呼び出しでは、現在のエントリ バッファー内のイベントに続くイベントの次のセット *が* 返されます。

**FwpmNetEventEnum0 は** 、 *enumHandle* パラメーターの作成前にログに記録されたイベントのみを返します。 詳細については、「[Logging](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/logging)」 (ログ記録) を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum1"} -->
## FwpmNetEventEnum1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: ネットワーク イベント列挙子から結果の次のページを返します。 (FwpmNetEventEnum1)

**FwpmNetEventEnum1** 関数は、ネットワーク イベント列挙子からの結果の次のページを返します。
**注** **FwpmNetEventEnum1** は、Windows 7 以降で使用される FwpmNetEventEnum の具体的な実装です。 詳細については、「WFP Version-Independent 名の [と Windows](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) の特定のバージョンを対象とする」を参照してください。 Windows 8 では、FwpmNetEventEnum2を使用できます。 Windows Vista では、fwpmNetEventEnum0  を使用できます。
### 構文

```cpp
DWORD FwpmNetEventEnum1(
  [in]  HANDLE          engineHandle,
  [in]  HANDLE          enumHandle,
  [in]  UINT32          numEntriesRequested,
  [out] FWPM_NET_EVENT1 ***entries,
  [out] UINT32          *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 FwpmEngineOpen0呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[FwpmNetEventCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventcreateenumhandle0)の呼び出しによって作成されたネットワーク イベント列挙体のハンドル。

`[in] numEntriesRequested`

型: **UINT32**

要求された列挙エントリの数。

`[out] entries`

型: [FWPM_NET_EVENT1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event1)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

型: **UINT32\***

返される列挙エントリの数。

### 戻り値

型: DWORD

| 戻りコード/値 | 形容 |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | ネットワーク イベントが正常に列挙されました。 |
| - **FWP\_E\_NET\_EVENTS\_DISABLED**<br>- 0x80320013 | ネットワーク診断イベントのコレクションが無効になっています。 FwpmEngineSetOption0呼び出して有効にします。 |
| - **FWP\_E\_\* エラー コードの**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「[WFP エラー コードの](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes)」を参照してください。 |
| - **RPC\_\* エラー コードの**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 備考

*numEntriesReturned* が *numEntriesRequested*より小さい場合、列挙体は使い果たされます。

返されるエントリの配列 (個々のエントリ自体ではなく) は、FwpmFreeMemory0呼び出しによって解放する必要があります。

同じ *enumHandle* パラメーターを使用する後続の呼び出しでは、バッファーの現在の *エントリ内のイベントの次のセット* 返されます。

**FwpmNetEventEnum1** は、*enumHandle* パラメーターの作成前にログに記録されたイベントのみを返します。 詳細については、「[ログ記録の](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/logging)」を参照してください。

### 必要条件

| 要件 | 価値 |
| --- | --- |
| **サポートされる最小クライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされる最小サーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| ターゲット プラットフォーム の | ウィンドウズ |
| **ヘッダー** | fwpmu.h |
| **ライブラリ** | Fwpuclnt.lib |
| **DLL** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum2"} -->
## FwpmNetEventEnum2 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum2
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: ネットワーク イベント列挙子から結果の次のページを返します。 (FwpmNetEventEnum2)

**FwpmNetEventEnum2** 関数は、ネットワーク イベント列挙子から結果の次のページを返します。
**注** **FwpmNetEventEnum2** は、Windows 8 以降で使用される FwpmNetEventEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合、 [FwpmNetEventEnum1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventenum1) を使用できます。 Windows Vista の場合、 [FwpmNetEventEnum0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventenum0) を使用できます。
### 構文

```cpp
DWORD FwpmNetEventEnum2(
  [in]  HANDLE          engineHandle,
  [in]  HANDLE          enumHandle,
  [in]  UINT32          numEntriesRequested,
  [out] FWPM_NET_EVENT2 ***entries,
  [out] UINT32          *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[FwpmNetEventCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventcreateenumhandle0) の呼び出しによって作成されたネットワーク イベント列挙のハンドル。

`[in] numEntriesRequested`

型: **UINT32**

要求された列挙エントリの数。

`[out] entries`

種類: [FWPM_NET_EVENT2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event2)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

種類: **UINT32\***

返される列挙エントリの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | ネットワーク イベントが正常に列挙されました。 |
| - **FWP\_E\_NET\_EVENTS\_DISABLED**<br>- 0x80320013 | ネットワーク診断イベントのコレクションは無効になっています。 [FwpmEngineSetOption0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmenginesetoption0) を呼び出して有効にします。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙は使い果たされます。

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって、返されるエントリの配列 (個々のエントリ自体ではない) を解放する必要があります。

同じ *enumHandle* パラメーターを使用する後続の呼び出しでは、現在のエントリ バッファー内のイベントに続くイベントの次のセット *が* 返されます。

**FwpmNetEventEnum2** は、 *enumHandle* パラメーターの作成前にログに記録されたイベントのみを返します。 詳細については、「[Logging](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/logging)」 (ログ記録) を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum3"} -->
## FwpmNetEventEnum3 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum3
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: ネットワーク イベント列挙子から結果の次のページを返します。 (FwpmNetEventEnum3)

**FwpmNetEventEnum3** 関数は、ネットワーク イベント列挙子から結果の次のページを返します。
**注** **FwpmNetEventEnum3** は、Windows 10 バージョン 1607 以降で使用される **FwpmNetEventEnum** の具体的な実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 8 の場合、 [FwpmNetEventEnum2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventenum2) を使用できます。 Windows 7 の場合、 [FwpmNetEventEnum1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventenum1) を使用できます。 Windows Vista の場合、 [FwpmNetEventEnum0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventenum0) を使用できます。
### 構文

```cpp
DWORD FwpmNetEventEnum3(
  [in]  HANDLE          engineHandle,
  [in]  HANDLE          enumHandle,
  [in]  UINT32          numEntriesRequested,
  [out] FWPM_NET_EVENT3 ***entries,
  [out] UINT32          *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

[FwpmNetEventCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventcreateenumhandle0) の呼び出しによって作成されたネットワーク イベント列挙のハンドル。

`[in] numEntriesRequested`

要求された列挙エントリの数。

`[out] entries`

列挙エントリのアドレス。

`[out] numEntriesReturned`

返される列挙エントリの数。

### 戻り値

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | ネットワーク イベントが正常に列挙されました。 |
| - **FWP\_E\_NET\_EVENTS\_DISABLED**<br>- 0x80320013 | ネットワーク診断イベントのコレクションは無効になっています。 [FwpmEngineSetOption0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmenginesetoption0) を呼び出して有効にします。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙は使い果たされます。

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって、返されるエントリの配列 (個々のエントリ自体ではない) を解放する必要があります。

同じ *enumHandle* パラメーターを使用する後続の呼び出しでは、現在のエントリ バッファー内のイベントに続くイベントの次のセット *が* 返されます。

**FwpmNetEventEnum3** は、 *enumHandle* パラメーターの作成前にログに記録されたイベントのみを返します。 詳細については、「[Logging](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/logging)」 (ログ記録) を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 10バージョン 1607 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2016 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum4"} -->
## FwpmNetEventEnum4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum4
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-05-01
- Summary: ネットワーク イベント列挙子から結果の次のページを取得します。

ネットワーク イベント列挙子から結果の次のページを取得します。

### 構文

```cpp
DWORD FwpmNetEventEnum4(
  HANDLE          engineHandle,
  HANDLE          enumHandle,
  UINT32          numEntriesRequested,
  FWPM_NET_EVENT4 ***entries,
  UINT32          *numEntriesReturned
);
```

### パラメーター

`engineHandle`

型: \_In\_ **[HANDLE](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

フィルター エンジンとのオープン セッションへのハンドル。 フィルター エンジンとのセッションを開くには、 [FwpmEngineOpen0 を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineopen0)呼び出します。

`enumHandle`

型: \_In\_ **[HANDLE](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

[FwpmNetEventCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventcreateenumhandle0) の呼び出しによって作成されたネットワーク イベント列挙へのハンドル。

`numEntriesRequested`

型: \_In\_ **[UINT32](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

要求された列挙エントリの数。

`entries`

型: \_Outptr\_result\_buffer\_(\*numEntriesReturned) **const [FWPM_NET_EVENT4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event4)\*\*\***

列挙エントリのアドレス。

`numEntriesReturned`

型: \_Out\_ **[UINT32](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)\***

返される列挙エントリの数。

### 戻り値

| リターン コード/値 | 説明 |
| --- | --- |
| ERROR\_SUCCESS0 | ネットワーク イベントが正常に列挙されました。 |
| FWP\_E\_NET\_EVENTS\_DISABLED0x80320013 | ネットワーク診断イベントのコレクションは無効になっています。 |
| [FwpmEngineSetOption0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmenginesetoption0) を呼び出して有効にします。 |  |
| FWP\_E\_\* エラー コード0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-error-codes)」を参照してください。 |
| RPC\_\* エラー コード0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙体は使い果たされます。

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfreememory0) を呼び出して、返されるエントリの配列 (個々のエントリ自体は解放しない) を解放する必要があります。

同じ *enumHandle* パラメーターを使用する後続の呼び出しでは、現在のエントリ バッファー内のイベントに続くイベントの次のセット *が* 返されます。

**FwpmNetEventEnum4** は、 *enumHandle* パラメーターの作成前にログに記録されたイベントのみを返します。 詳細については、「 [ログ記録](https://learn.microsoft.com/ja-jp/windows/win32/fwp/logging)」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum5"} -->
## FwpmNetEventEnum5 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventenum5
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-05-01
- Summary: ネットワーク イベント列挙子から結果の次のページを取得します。

ネットワーク イベント列挙子から結果の次のページを取得します。

### 構文

```cpp
DWORD FwpmNetEventEnum5(
  HANDLE          engineHandle,
  HANDLE          enumHandle,
  UINT32          numEntriesRequested,
  FWPM_NET_EVENT5 ***entries,
  UINT32          *numEntriesReturned
);
```

### パラメーター

`engineHandle`

型: \_In\_ **[HANDLE](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

フィルター エンジンとのオープン セッションへのハンドル。 フィルター エンジンとのセッションを開くには、 [FwpmEngineOpen0 を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineopen0)呼び出します。

`enumHandle`

型: \_In\_ **[HANDLE](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

[FwpmNetEventCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventcreateenumhandle0) の呼び出しによって作成されたネットワーク イベント列挙へのハンドル。

`numEntriesRequested`

型: \_In\_ **[UINT32](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

要求された列挙エントリの数。

`entries`

型: \_Outptr\_result\_buffer\_(\*numEntriesReturned) **const [FWPM_NET_EVENT5](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event5)\*\*\***

列挙エントリのアドレス。

`numEntriesReturned`

型: \_Out\_ **[UINT32](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)\***

返される列挙エントリの数。

### 戻り値

| リターン コード/値 | 説明 |
| --- | --- |
| ERROR\_SUCCESS0 | ネットワーク イベントが正常に列挙されました。 |
| FWP\_E\_NET\_EVENTS\_DISABLED0x80320013 | ネットワーク診断イベントのコレクションは無効になっています。 |
| [FwpmEngineSetOption0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmenginesetoption0) を呼び出して有効にします。 |  |
| FWP\_E\_\* エラー コード0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-error-codes)」を参照してください。 |
| RPC\_\* エラー コード0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙体は使い果たされます。

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfreememory0) を呼び出して、返されるエントリの配列 (個々のエントリ自体は解放しない) を解放する必要があります。

同じ *enumHandle* パラメーターを使用する後続の呼び出しでは、現在のエントリ バッファー内のイベントに続くイベントの次のセット *が* 返されます。

**FwpmNetEventEnum5** は、 *enumHandle* パラメーターの作成前にログに記録されたイベントのみを返します。 詳細については、「 [ログ記録](https://learn.microsoft.com/ja-jp/windows/win32/fwp/logging)」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsgetsecurityinfo0"} -->
## FwpmNetEventsGetSecurityInfo0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsgetsecurityinfo0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FwpmNetEventsGetSecurityInfo0 関数は、ネットワーク イベント オブジェクトのセキュリティ記述子のコピーを取得します。

**FwpmNetEventsGetSecurityInfo0** 関数は、ネットワーク イベント オブジェクトのセキュリティ記述子のコピーを取得します。

### 構文

```cpp
DWORD FwpmNetEventsGetSecurityInfo0(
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

フィルター エンジンへの開いているセッションのハンドル。 FwpmEngineOpen0呼び出して、フィルター エンジンへのセッションを開きます。

`[in] securityInfo`

型: **[SECURITY_INFORMATION](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/security-information)**

取得するセキュリティ情報の種類。

`[out, optional] sidOwner`

型: PSID

返されたセキュリティ記述子の所有者セキュリティ識別子 (SID)。

`[out, optional] sidGroup`

型: PSID

返されたセキュリティ記述子のプライマリ グループ セキュリティ識別子 (SID)。

`[out, optional] dacl`

型: PACL

返されたセキュリティ記述子の随意アクセス制御リスト (DACL)。

`[out, optional] sacl`

型: PACL

返されたセキュリティ記述子のシステム アクセス制御リスト (SACL)。

`[out] securityDescriptor`

型: **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-security_descriptor)\***

返されたセキュリティ記述子。

### 戻り値

型: DWORD

| 戻りコード/値 | 形容 |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | セキュリティ記述子が正常に取得されました。 |
| - **FWP\_E\_\* エラー コードの**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「[WFP エラー コードの](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes)」を参照してください。 |
| - **RPC\_\* エラー コードの**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 備考

返される securityDescriptor パラメーターは、FwpmFreeMemory0呼び出しを通じて解放する必要があります。 他の 4 つの (省略可能な) 返されるパラメーターは、*securityDescriptor* パラメーター内のアドレスを指しているため、解放しないでください。

この関数は、標準の Win32 [GetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-getsecurityinfo) 関数と同様に動作します。 呼び出し元には、**GetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmNetEventsGetSecurityInfo0** は、FwpmNetEventsGetSecurityInfo の特定の実装です。 詳細については、「WFP Version-Independent 名の [と Windows](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) の特定のバージョンを対象とする」を参照してください。

### 必要条件

| 要件 | 価値 |
| --- | --- |
| **サポートされる最小クライアント** | Windows Vista [デスクトップ アプリのみ] |
| **サポートされる最小サーバー** | Windows Server 2008 [デスクトップ アプリのみ] |
| ターゲット プラットフォーム の | ウィンドウズ |
| **ヘッダー** | fwpmu.h |
| **ライブラリ** | Fwpuclnt.lib |
| **DLL** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventssetsecurityinfo0"} -->
## FwpmNetEventsSetSecurityInfo0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventssetsecurityinfo0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: ネットワーク イベント オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。

**FwpmNetEventsSetSecurityInfo0** 関数は、ネットワーク イベント オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。

### 構文

```cpp
DWORD FwpmNetEventsSetSecurityInfo0(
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

### 解説

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、動的セッション内から呼び出すことはできません。 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。 セッションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、標準の Win32 [SetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-setsecurityinfo) 関数と同様に動作します。 呼び出し元には **、SetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmNetEventsSetSecurityInfo0** は、FwpmNetEventsSetSecurityInfo の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe0"} -->
## FwpmNetEventSubscribe0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 特定のネット イベントに関する通知の配信を要求するために使用されます。 (FwpmNetEventSubscribe0)

**FwpmNetEventSubscribe0** 関数は、特定のネット イベントに関する通知の配信を要求するために使用されます。
**注** **FwpmNetEventSubscribe0** は、Windows 7 で使用される FwpmNetEventSubscribe の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 8では、[FwpmNetEventSubscribe1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe1) を使用できます。
### 構文

```cpp
DWORD FwpmNetEventSubscribe0(
  [in]           HANDLE                             engineHandle,
  [in]           const FWPM_NET_EVENT_SUBSCRIPTION0 *subscription,
  [in]           FWPM_NET_EVENT_CALLBACK0           callback,
  [in, optional] void                               *context,
  [out]          HANDLE                             *eventsHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] subscription`

種類: [FWPM_NET_EVENT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_subscription0)\*

配信される通知。

`[in] callback`

種類: **[FWPM_NET_EVENT_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-fwpm_net_event_callback0)**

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

呼び出し元は、net イベント [の](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) コンテナーにFWPM\_ACTRL\_SUBSCRIBEアクセスする必要があります。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe1"} -->
## FwpmNetEventSubscribe1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 特定のネット イベントに関する通知の配信を要求するために使用されます。 (FwpmNetEventSubscribe1)

**FwpmNetEventSubscribe1** 関数は、特定のネット イベントに関する通知の配信を要求するために使用されます。
**メモ** **FwpmNetEventSubscribe1** は、Windows 8 以降で使用される FwpmNetEventSubscribe の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合、 [FwpmNetEventSubscribe0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe0) を使用できます。
### 構文

```cpp
DWORD FwpmNetEventSubscribe1(
  [in]           HANDLE                             engineHandle,
  [in]           const FWPM_NET_EVENT_SUBSCRIPTION0 *subscription,
  [in]           FWPM_NET_EVENT_CALLBACK1           callback,
  [in, optional] void                               *context,
  [out]          HANDLE                             *eventsHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] subscription`

種類: [FWPM_NET_EVENT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_subscription0)\*

配信される通知。

`[in] callback`

種類: **[FWPM_NET_EVENT_CALLBACK1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-fwpm_net_event_callback1)**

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

呼び出し元は、net イベントのコンテナー [にFWPM_ACTRL_SUBSCRIBEアクセス](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) する必要があります。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe2"} -->
## FwpmNetEventSubscribe2 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe2
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 特定のネット イベントに関する通知の配信を要求するために使用されます。 (FwpmNetEventSubscribe2)

**FwpmNetEventSubscribe2** 関数は、特定のネット イベントに関する通知の配信を要求するために使用されます。
**メモ** **FwpmNetEventSubscribe2** は、Windows 10 バージョン 1607 以降で使用される **FwpmNetEventSubscribe** の特定の実装です。 詳細については、「 [WFP Version-Independent名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 8の場合、[FwpmNetEventSubscribe1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe1) を使用できます。 Windows 7 の場合、 [FwpmNetEventSubscribe0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe0) を使用できます。
### 構文

```cpp
DWORD FwpmNetEventSubscribe2(
  [in]           HANDLE                             engineHandle,
  [in]           const FWPM_NET_EVENT_SUBSCRIPTION0 *subscription,
  [in]           FWPM_NET_EVENT_CALLBACK2           callback,
  [in, optional] void                               *context,
  [out]          HANDLE                             *eventsHandle
);
```

### パラメーター

`[in] engineHandle`

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] subscription`

配信される通知を記述する [FWPM_NET_EVENT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_subscription0) 構造。

`[in] callback`

通知を配信する準備ができたときに呼び出される [FWPM_NET_EVENT_CALLBACK2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback2) 型の関数へのポインター。

`[in, optional] context`

省略可能なコンテキスト ポインター。 このポインターは、イベントの詳細と共に *コールバック* 関数に渡されます。

`[out] eventsHandle`

新しく作成されたサブスクリプションを処理します。 サブスクリプションが不要になったら、 [FwpmNetEventUnsubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventunsubscribe0) を呼び出してこのハンドルを閉じます。

### 戻り値

| リターン コード/値 | 説明 |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は、net イベントのコンテナー [にFWPM_ACTRL_SUBSCRIBEアクセス](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) する必要があります。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 10、バージョン 1607 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2016 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe3"} -->
## FwpmNetEventSubscribe3 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe3
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-05-01
- Summary: 特定のネット イベントに関する通知の配信を要求するために使用されます。

特定のネット イベントに関する通知の配信を要求するために使用されます。

### 構文

```cpp
DWORD FwpmNetEventSubscribe3(
  HANDLE                             engineHandle,
  const FWPM_NET_EVENT_SUBSCRIPTION0 *subscription,
  FWPM_NET_EVENT_CALLBACK3           callback,
  void                               *context,
  HANDLE                             *eventsHandle
);
```

### パラメーター

`engineHandle`

型: \_In\_ **[HANDLE](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

フィルター エンジンとのオープン セッションへのハンドル。 フィルター エンジンとのセッションを開くには、 [FwpmEngineOpen0 を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineopen0)呼び出します。

`subscription`

配信される通知を記述する [FWPM_NET_EVENT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_subscription0) 構造体。

`callback`

[FWPM_NET_EVENT_CALLBACK3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback3)型の関数へのポインター。通知を配信する準備ができたときに呼び出されます。

`context`

省略可能なコンテキスト ポインター。 このポインターは、イベントの詳細と共に *コールバック* 関数に渡されます。

`eventsHandle`

新しく作成されたサブスクリプションを処理します。 サブスクリプションが不要になったら [、FwpmNetEventUnsubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventunsubscribe0) を呼び出してこのハンドルを閉じます。

### 戻り値

| リターン コード/値 | 説明 |
| --- | --- |
| ERROR\_SUCCESS0 | サブスクリプションが正常に作成されました。 |
| FWP\_E\_\* エラー コード0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-error-codes)」を参照してください。 |
| RPC\_\* エラー コード0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

トランザクション内でこの関数を呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/win32/fwp/object-management)」を参照してください。

この関数を呼び出すには、net イベント [の](https://learn.microsoft.com/ja-jp/windows/win32/fwp/access-right-identifiers) コンテナー FWPM\_ACTRL\_SUBSCRIBEアクセスする必要があります。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe4"} -->
## FwpmNetEventSubscribe4 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe4
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-05-01
- Summary: 特定のネット イベントに関する通知の配信を要求するために使用されます。

特定のネット イベントに関する通知の配信を要求するために使用されます。

### 構文

```cpp
DWORD FwpmNetEventSubscribe4(
  HANDLE                             engineHandle,
  const FWPM_NET_EVENT_SUBSCRIPTION0 *subscription,
  FWPM_NET_EVENT_CALLBACK4           callback,
  void                               *context,
  HANDLE                             *eventsHandle
);
```

### パラメーター

`engineHandle`

型: \_In\_ **[HANDLE](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

フィルター エンジンとのオープン セッションへのハンドル。 フィルター エンジンとのセッションを開くには、 [FwpmEngineOpen0 を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineopen0)呼び出します。

`subscription`

配信される通知を記述する [FWPM_NET_EVENT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_subscription0) 構造体。

`callback`

[FWPM_NET_EVENT_CALLBACK4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback4)型の関数へのポインター。通知を配信する準備ができたときに呼び出されます。

`context`

省略可能なコンテキスト ポインター。 このポインターは、イベントの詳細と共に *コールバック* 関数に渡されます。

`eventsHandle`

新しく作成されたサブスクリプションを処理します。 サブスクリプションが不要になったら [、FwpmNetEventUnsubscribe0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventunsubscribe0) を呼び出してこのハンドルを閉じます。

### 戻り値

| リターン コード/値 | 説明 |
| --- | --- |
| ERROR\_SUCCESS0 | サブスクリプションが正常に作成されました。 |
| FWP\_E\_\* エラー コード0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-error-codes)」を参照してください。 |
| RPC\_\* エラー コード0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

トランザクション内でこの関数を呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/win32/fwp/object-management)」を参照してください。

この関数を呼び出すには、net イベント [の](https://learn.microsoft.com/ja-jp/windows/win32/fwp/access-right-identifiers) コンテナー FWPM\_ACTRL\_SUBSCRIBEアクセスする必要があります。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscriptionsget0"} -->
## FwpmNetEventSubscriptionsGet0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventsubscriptionsget0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 現在のすべての net イベント通知サブスクリプションの配列を取得します。

**FwpmNetEventSubscriptionsGet0** 関数は、現在のすべての net イベント通知サブスクリプションの配列を取得します。

### 構文

```cpp
DWORD FwpmNetEventSubscriptionsGet0(
  [in]  HANDLE                       engineHandle,
  [out] FWPM_NET_EVENT_SUBSCRIPTION0 ***entries,
  [out] UINT32                       *numEntries
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[out] entries`

種類: [FWPM_NET_EVENT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_subscription0)\*\*\*

現在のネット イベント通知サブスクリプション。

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

**FwpmNetEventSubscriptionsGet0** は、FwpmNetEventSubscriptionsGet の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventunsubscribe0"} -->
## FwpmNetEventUnsubscribe0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmneteventunsubscribe0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: ネット イベント サブスクリプションをキャンセルし、通知の受信を停止するために使用されます。

**FwpmNetEventUnsubscribe0** 関数は、net イベント サブスクリプションをキャンセルし、通知の受信を停止するために使用されます。

### 構文

```cpp
DWORD FwpmNetEventUnsubscribe0(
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

サブスクライブされたイベント通知のハンドル。 これは、 [FwpmNetEventSubscribe0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe0) の呼び出しから返されるハンドルです。

これは **NULL** である可能性があります。この場合、関数は無効になります。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

コールバックが現在呼び出されている場合、この関数は完了するまで戻りません。 したがって、この関数を呼び出すときは、コールバックがデッドロックを受け取ろうとする可能性のあるロックを保持しないでください。

セッションを閉じる前にサブスクリプションを解除する必要はありません。サブスクライブ セッションが終了すると、すべてのサブスクリプションが自動的に取り消されます。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

**FwpmNetEventUnsubscribe0** は、FwpmNetEventUnsubscribe の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovideradd0"} -->
## FwpmProviderAdd0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovideradd0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 新しいプロバイダーをシステムに追加します。

**FwpmProviderAdd0** 関数は、新しいプロバイダーをシステムに追加します。

### 構文

```cpp
DWORD FwpmProviderAdd0(
  [in]           HANDLE               engineHandle,
  [in]           const FWPM_PROVIDER0 *provider,
  [in, optional] PSECURITY_DESCRIPTOR sd
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] provider`

種類: [FWPM_PROVIDER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider0)\*

追加するプロバイダー オブジェクト。

`[in, optional] sd`

種類: **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-security_descriptor)**

プロバイダー オブジェクトのセキュリティ情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダーが正常に追加されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元が null セキュリティ記述子を提供する場合、システムは既定のセキュリティ記述子を割り当てます。

ブート時オブジェクトは、TCP/IP ドライバーの起動時に基本フィルター エンジン (BFE) に追加され、BFE の初期化が完了すると削除されます。 永続オブジェクトは、BFE の開始時に追加されます。 ポリシー プロバイダーに永続的なポリシーがあり、関連付けられているサービスが無効になっている場合に適用されることを意図していない場合、呼び出し元は [FWPM_PROVIDER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider0) 構造体でオプションのサービス名を指定できます。 その後、このサービスは永続的なポリシー オブジェクトを所有します。 開始時に、BFE は次のタイプの永続オブジェクトのみをシステムに追加します。

- オブジェクトがプロバイダーに関連付けられていない。
- オブジェクトには、サービス名を指定しないプロバイダーが関連付けられています。
- オブジェクトには、関連付けられたプロバイダーと、関連付けられたサービスが自動開始に設定されています。

 この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。
呼び出し元には [、プロバイダーの](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) コンテナーへのアクセスFWPM\_ACTRL\_ADD必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmProviderAdd0** は、FwpmProviderAdd の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd0"} -->
## FwpmProviderContextAdd0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 新しいプロバイダー コンテキストをシステムに追加します。 (FwpmProviderContextAdd0)

**FwpmProviderContextAdd0** 関数は、新しいプロバイダー コンテキストをシステムに追加します。
**注** **FwpmProviderContextAdd0** は、Windows Vista で使用される FwpmProviderContextAdd の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合、 [FwpmProviderContextAdd1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd1) を使用できます。 Windows 8では、[FwpmProviderContextAdd2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd2) を使用できます。
### 構文

```cpp
DWORD FwpmProviderContextAdd0(
  [in]            HANDLE                       engineHandle,
  [in]            const FWPM_PROVIDER_CONTEXT0 *providerContext,
  [in, optional]  PSECURITY_DESCRIPTOR         sd,
  [out, optional] UINT64                       *id
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] providerContext`

種類: [FWPM_PROVIDER_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context0)\*

追加するプロバイダー コンテキスト オブジェクト。

`[in, optional] sd`

種類: **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-security_descriptor)**

プロバイダー コンテキスト オブジェクトに関連付けられているセキュリティ情報。

`[out, optional] id`

型: **UINT64\***

このプロバイダー コンテキストのランタイム識別子を受け取る変数へのポインター。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダー コンテキストが正常に追加されました。 |
| - **ERROR\_NOT\_SUPPORTED**<br>- 0x32 | **authenticationMethods** 配列の [FWPM\_IPSEC\_IKE\_MM\_CONTEXT](https://learn.microsoft.com/windows/desktop/api/fwpmtypes/ne-fwpmtypes-fwpm\_provider\_context\_type)および [IKEEXT\_IPV6\_CGA](https://learn.microsoft.com/windows/desktop/api/iketypes/ne-iketypes-ikeext\_authentication\_method\_type) 認証方法が、レジストリで暗号化によって生成されたアドレス (CGA) が有効になっていません。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

[FWPM_PROVIDER_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context0)構造体の一部のフィールドは、呼び出し元ではなくシステムによって割り当てられ、**FwpmProviderContextAdd0** の呼び出しでは無視されます。

呼び出し元が **NULL** セキュリティ記述子を提供する場合、システムは既定のセキュリティ記述子を割り当てます。

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は [FWPM_ACTRL_ADD](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) プロバイダー コンテキストのコンテナーにアクセスし、プロバイダーへのアクセス **をFWPM\_ACTRL\_ADD\_LINK** する必要があります (存在する場合)。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd1"} -->
## FwpmProviderContextAdd1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 新しいプロバイダー コンテキストをシステムに追加します。 (FwpmProviderContextAdd1)

**FwpmProviderContextAdd1** 関数は、新しいプロバイダー コンテキストをシステムに追加します。
**注** **FwpmProviderContextAdd1** は、Windows 7 で使用される FwpmProviderContextAdd の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 8では、[FwpmProviderContextAdd2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd2) を使用できます。 Windows Vista の場合、 [FwpmProviderContextAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd0) を使用できます。
### 構文

```cpp
DWORD FwpmProviderContextAdd1(
  [in]            HANDLE                       engineHandle,
  [in]            const FWPM_PROVIDER_CONTEXT1 *providerContext,
  [in, optional]  PSECURITY_DESCRIPTOR         sd,
  [out, optional] UINT64                       *id
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] providerContext`

種類: [FWPM_PROVIDER_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context1)\*

追加するプロバイダー コンテキスト オブジェクト。

`[in, optional] sd`

種類: **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-security_descriptor)**

プロバイダー コンテキスト オブジェクトに関連付けられているセキュリティ情報。

`[out, optional] id`

型: **UINT64\***

このプロバイダー コンテキストのランタイム識別子を受け取る変数へのポインター。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダー コンテキストが正常に追加されました。 |
| - **ERROR\_NOT\_SUPPORTED**<br>- 0x32 | **authenticationMethods** 配列の [IKEEXT\_IPV6\_CGA](https://learn.microsoft.com/windows/desktop/api/iketypes/ne-iketypes-ikeext\_authentication\_method\_type) 認証方法ですが、暗号化によって生成されたアドレス (CGA) はレジストリで有効になっていません。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

[FWPM_PROVIDER_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context1)構造体の一部のフィールドは、呼び出し元ではなくシステムによって割り当てられ、**FwpmProviderContextAdd1** の呼び出しでは無視されます。

呼び出し元が **NULL** セキュリティ記述子を提供する場合、システムは既定のセキュリティ記述子を割り当てます。

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は [FWPM_ACTRL_ADD](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) プロバイダー コンテキストのコンテナーにアクセスし、プロバイダーへのアクセス **をFWPM\_ACTRL\_ADD\_LINK** する必要があります (存在する場合)。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd2"} -->
## FwpmProviderContextAdd2 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd2
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 新しいプロバイダー コンテキストをシステムに追加します。 (FwpmProviderContextAdd2)

**FwpmProviderContextAdd2** 関数は、新しいプロバイダー コンテキストをシステムに追加します。
**注** **FwpmProviderContextAdd2** は、Windows 8で使用される FwpmProviderContextAdd の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合、 [FwpmProviderContextAdd1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd1) を使用できます。 Windows Vista の場合、 [FwpmProviderContextAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd0) を使用できます。
### 構文

```cpp
DWORD FwpmProviderContextAdd2(
  [in]            HANDLE                       engineHandle,
  [in]            const FWPM_PROVIDER_CONTEXT2 *providerContext,
  [in, optional]  PSECURITY_DESCRIPTOR         sd,
  [out, optional] UINT64                       *id
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] providerContext`

種類: **[FWPM_PROVIDER_CONTEXT2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2)\***

追加するプロバイダー コンテキスト オブジェクト。

`[in, optional] sd`

種類: **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-security_descriptor)**

プロバイダー コンテキスト オブジェクトに関連付けられているセキュリティ情報。

`[out, optional] id`

種類: **UINT64\***

このプロバイダー コンテキストのランタイム識別子を受け取る変数へのポインター。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダー コンテキストが正常に追加されました。 |
| - **ERROR\_NOT\_SUPPORTED**<br>- 0x32 | **authenticationMethods** 配列の [FWPM\_IPSEC\_IKE\_MM\_CONTEXT](https://learn.microsoft.com/windows/desktop/api/fwpmtypes/ne-fwpmtypes-fwpm\_provider\_context\_type)および [IKEEXT\_IPV6\_CGA](https://learn.microsoft.com/windows/desktop/api/iketypes/ne-iketypes-ikeext\_authentication\_method\_type) 認証方法がレジストリで有効になっていませんが、暗号化によって生成されたアドレス (CGA) はレジストリで有効になっていません。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

[FWPM_PROVIDER_CONTEXT2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2)構造体の一部のフィールドは、呼び出し元ではなくシステムによって割り当てられ、**FwpmProviderContextAdd2** の呼び出しでは無視されます。

呼び出し元が **NULL** セキュリティ記述子を提供する場合、システムは既定のセキュリティ記述子を割り当てます。

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**では失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) プロバイダー コンテキストのコンテナーにFWPM\_ACTRL\_ADDアクセスし、プロバイダーへのアクセス **をFWPM\_ACTRL\_ADD\_LINK** する必要があります (存在する場合)。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd3"} -->
## FwpmProviderContextAdd3 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd3
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-05-01
- Summary: 新しいプロバイダー コンテキストをシステムに追加します。

新しいプロバイダー コンテキストをシステムに追加します。

### 構文

```cpp
DWORD FwpmProviderContextAdd3(
  HANDLE                       engineHandle,
  const FWPM_PROVIDER_CONTEXT3 *providerContext,
  PSECURITY_DESCRIPTOR         sd,
  UINT64                       *id
);
```

### パラメーター

`engineHandle`

型: \_In\_ **[HANDLE](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

フィルター エンジンを使用して開いているセッションへのハンドル。 フィルター エンジンとのセッションを開くには、 [FwpmEngineOpen0 を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineopen0)呼び出します。

`providerContext`

型: \_In\_ **[FWPM_PROVIDER_CONTEXT3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context3)\***

追加するプロバイダー コンテキスト オブジェクト。

`sd`

種類: \_In\_opt\_ **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/win32/api/winnt/ns-winnt-security_descriptor)**

プロバイダー コンテキスト オブジェクトに関連付けられているオプションのセキュリティ情報。

`id`

型: **[UINT64](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types) \_Out\_opt\_\***

このプロバイダー コンテキストのランタイム識別子を受け取る変数へのポインター。

### 戻り値

種類: **[DWORD](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)\***

| リターン コード/値 | 説明 |
| --- | --- |
| ERROR\_SUCCESS0 | プロバイダー コンテキストが正常に追加されました。 |
| ERROR\_NOT\_SUPPORTED0x32 | [FWPM_IPSEC_IKE_MM_CONTEXT](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-fwpm_provider_context_type)と[IKEEXT_IPV6_CGA](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_authentication_method_type)認証方法は *authenticationMethods* 配列にありますが、暗号化によって生成されたアドレス (CGA) はレジストリで有効になっていません。 |
| FWP\_E\_\* エラー コード0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-error-codes)」を参照してください。 |
| RPC\_\* エラー コード0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

[FWPM_PROVIDER_CONTEXT2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2)構造体の一部のフィールドは、呼び出し元ではなくシステムによって割り当てられ、**FwpmProviderContextAdd3** の呼び出しでは無視されます。

**NULL** セキュリティ記述子を指定すると、システムによって既定のセキュリティ記述子が割り当てられます。

読み取り専用トランザクション内でこの関数を呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**では失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/win32/fwp/object-management)」を参照してください。

この関数を呼び出すには、プロバイダー コンテキストの [コンテナーにFWPM_ACTRL_ADD](https://learn.microsoft.com/ja-jp/windows/win32/fwp/access-right-identifiers) アクセスし、プロバイダーへのアクセス **をFWPM\_ACTRL\_ADD\_LINK** する必要があります (存在する場合)。 詳細については、「 [アクセス制御](https://learn.microsoft.com/ja-jp/windows/win32/fwp/access-control)」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextcreateenumhandle0"} -->
## FwpmProviderContextCreateEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextcreateenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー コンテキストのセットを列挙するために使用するハンドルを作成します。

**FwpmProviderContextCreateEnumHandle0** 関数は、プロバイダー コンテキストのセットを列挙するために使用されるハンドルを作成します。

### 構文

```cpp
DWORD FwpmProviderContextCreateEnumHandle0(
  [in]           HANDLE                                     engineHandle,
  [in, optional] const FWPM_PROVIDER_CONTEXT_ENUM_TEMPLATE0 *enumTemplate,
  [out]          HANDLE                                     *enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] enumTemplate`

型: **const [FWPM_PROVIDER_CONTEXT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_enum_template0)\***

列挙を選択的に制限するテンプレート。

`[out] enumHandle`

種類: **HANDLE\***

プロバイダー コンテキスト列挙のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*enumTemplate* が **NULL の**場合は、すべてのプロバイダー コンテキストが返されます。

列挙子は "ライブ" ではありません。 **つまり、FwpmProviderContextCreateEnumHandle0** の呼び出しが返された後にシステムに加えられた変更は反映されません。 結果が最新であることを確認する必要がある場合は、同じ明示的なトランザクション内から **FwpmProviderContextCreateEnumHandle0** と [FwpmProviderContextEnum0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum0) を呼び出す必要があります。

呼び出し元は、 [FwpmProviderContextDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextdestroyenumhandle0) の呼び出しによって返されたハンドルを解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) プロバイダー コンテキストのコンテナーにFWPM\_ACTRL\_ENUMアクセスし、プロバイダー コンテキストへのアクセス **FWPM\_ACTRL\_READ** 必要があります。 呼び出し元が **FWPM\_ACTRL\_READ** アクセス権を持つプロバイダー コンテキストのみが返されます。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmProviderContextCreateEnumHandle0** は、FwpmProviderContextCreateEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextdeletebyid0"} -->
## FwpmProviderContextDeleteById0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextdeletebyid0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: システム からプロバイダー コンテキストを削除します。

**FwpmProviderContextDeleteById0** 関数は、システム からプロバイダー コンテキストを削除します。

### 構文

```cpp
DWORD FwpmProviderContextDeleteById0(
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

システムから削除されるオブジェクトのランタイム識別子。 これは、このオブジェクトの [FwpmProviderContextAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd0) というアプリケーションがシステムから受信したランタイム識別子です。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダー コンテキストが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**では失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、対応するオブジェクトが同じセッション中に追加された場合、動的セッション内で呼び出すことができます。 別の動的セッション中に追加されたオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_WRONG\_SESSION**で失敗します。 動的セッション中に追加されなかったオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。

呼び出し元には、プロバイダー コンテキストへの [DELETE](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/standard-access-rights) アクセスが必要です。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmProviderContextDeleteById0** は、FwpmProviderContextDeleteById の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextdeletebykey0"} -->
## FwpmProviderContextDeleteByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextdeletebykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: システムからプロバイダー コンテキストを削除します。

**FwpmProviderContextDeleteByKey0** 関数は、システムからプロバイダー コンテキストを削除します。

### 構文

```cpp
DWORD FwpmProviderContextDeleteByKey0(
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

システムから削除されるオブジェクトの一意識別子。 これは、アプリケーションがこのオブジェクトに [対して FwpmProviderContextAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd0) を呼び出したときに指定されたのと同じ GUID へのポインターです。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダー コンテキストが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、対応するオブジェクトが同じセッション中に追加された場合、動的セッション内で呼び出すことができます。 この関数が別の動的セッション中に追加されたオブジェクトに対して呼び出されると、 **FWP\_E\_WRONG\_SESSION**で失敗します。 動的セッション中に追加されなかったオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。

呼び出し元には、プロバイダー コンテキストへの [DELETE](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/standard-access-rights) アクセスが必要です。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmProviderContextDeleteByKey0** は、FwpmProviderContextDeleteByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextdestroyenumhandle0"} -->
## FwpmProviderContextDestroyEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextdestroyenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FwpmProviderContextCreateEnumHandle0 によって返されるハンドルを解放します。

**FwpmProviderContextDestroyEnumHandle0** 関数は[、FwpmProviderContextCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextcreateenumhandle0) によって返されるハンドルを解放します。

### 構文

```cpp
DWORD FwpmProviderContextDestroyEnumHandle0(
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

[FwpmProviderContextCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextcreateenumhandle0) の呼び出しによって作成されたプロバイダー コンテキスト列挙のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

**FwpmProviderContextDestroyEnumHandle0** は、FwpmProviderContextDestroyEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum0"} -->
## FwpmProviderContextEnum0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー コンテキスト列挙子から結果の次のページを返します。 (FwpmProviderContextEnum0)

**FwpmProviderContextEnum0** 関数は、プロバイダー コンテキスト列挙子から結果の次のページを返します。
**注** **FwpmProviderContextEnum0** は、Windows Vista で使用される FwpmProviderContextEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合、 [FwpmProviderContextEnum1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum1) を使用できます。 Windows 8 の場合、 [FwpmProviderContextEnum2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum2) を使用できます。
### 構文

```cpp
DWORD FwpmProviderContextEnum0(
  [in]  HANDLE                 engineHandle,
  [in]  HANDLE                 enumHandle,
  [in]  UINT32                 numEntriesRequested,
  [out] FWPM_PROVIDER_CONTEXT0 ***entries,
  [out] UINT32                 *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[FwpmProviderContextCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextcreateenumhandle0) の呼び出しによって作成されたプロバイダー コンテキスト列挙のハンドル。

`[in] numEntriesRequested`

型: **UINT32**

要求されたプロバイダー コンテキスト オブジェクトの数。

`[out] entries`

種類: [FWPM_PROVIDER_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context0)\*\*\*

返されるプロバイダー コンテキスト オブジェクト。

`[out] numEntriesReturned`

種類: **UINT32\***

返されるプロバイダー コンテキスト オブジェクトの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダー コンテキストが正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙は使い果たされます。

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって、返されるエントリの配列 (個々のエントリ自体ではない) を解放する必要があります。

同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目に続く項目の次のセットが返されます。

**FwpmProviderContextEnum0 は**、列挙ハンドルが作成された時点で取得されたプロバイダー コンテキストのスナップショットで動作します。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum1"} -->
## FwpmProviderContextEnum1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー コンテキスト列挙子から結果の次のページを返します。 (FwpmProviderContextEnum1)

**FwpmProviderContextEnum1** 関数は、プロバイダー コンテキスト列挙子から結果の次のページを返します。
**注** **FwpmProviderContextEnum1** は、Windows 7 で使用される FwpmProviderContextEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 8では、[FwpmProviderContextEnum2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum2) を使用できます。 Windows Vista の場合、 [FwpmProviderContextEnum0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum0) を使用できます。
### 構文

```cpp
DWORD FwpmProviderContextEnum1(
  [in]  HANDLE                 engineHandle,
  [in]  HANDLE                 enumHandle,
  [in]  UINT32                 numEntriesRequested,
  [out] FWPM_PROVIDER_CONTEXT1 ***entries,
  [out] UINT32                 *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[FwpmProviderContextCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextcreateenumhandle0) の呼び出しによって作成されたプロバイダー コンテキスト列挙のハンドル。

`[in] numEntriesRequested`

型: **UINT32**

要求されたプロバイダー コンテキスト オブジェクトの数。

`[out] entries`

種類: [FWPM_PROVIDER_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context1)\*\*\*

返されるプロバイダー コンテキスト オブジェクト。

`[out] numEntriesReturned`

種類: **UINT32\***

返されるプロバイダー コンテキスト オブジェクトの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダー コンテキストが正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙は使い果たされます。

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって、返されるエントリの配列 (個々のエントリ自体ではない) を解放する必要があります。

同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目に続く項目の次のセットが返されます。

**FwpmProviderContextEnum1** は、列挙ハンドルの作成時に取得されたプロバイダー コンテキストのスナップショットで動作します。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum2"} -->
## FwpmProviderContextEnum2 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum2
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー コンテキスト列挙子から結果の次のページを返します。 (FwpmProviderContextEnum2)

**FwpmProviderContextEnum2** 関数は、プロバイダー コンテキスト列挙子から結果の次のページを返します。
**注** **FwpmProviderContextEnum2** は、Windows 8で使用される FwpmProviderContextEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合、 [FwpmProviderContextEnum1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum1) を使用できます。 Windows Vista の場合、 [FwpmProviderContextEnum0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum0) を使用できます。
### 構文

```cpp
DWORD FwpmProviderContextEnum2(
  [in]  HANDLE                 engineHandle,
  [in]  HANDLE                 enumHandle,
  [in]  UINT32                 numEntriesRequested,
  [out] FWPM_PROVIDER_CONTEXT2 ***entries,
  [out] UINT32                 *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[FwpmProviderContextCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextcreateenumhandle0) の呼び出しによって作成されたプロバイダー コンテキスト列挙のハンドル。

`[in] numEntriesRequested`

種類: **UINT32**

要求されたプロバイダー コンテキスト オブジェクトの数。

`[out] entries`

種類: [FWPM_PROVIDER_CONTEXT2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2)\*\*\*

返されるプロバイダー コンテキスト オブジェクト。

`[out] numEntriesReturned`

型: **UINT32\***

返されるプロバイダー コンテキスト オブジェクトの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダー コンテキストが正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙体は使い果たされます。

返されるエントリの配列 (個々のエントリ自体ではなく) は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって解放する必要があります。

同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目に続く項目の次のセットが返されます。

**FwpmProviderContextEnum2** は、列挙ハンドルの作成時に取得されたプロバイダー コンテキストのスナップショットで機能します。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum3"} -->
## FwpmProviderContextEnum3 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum3
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-05-02
- Summary: プロバイダー コンテキスト列挙子から結果の次のページを返します。

プロバイダー コンテキスト列挙子から結果の次のページを返します。

### 構文

```cpp
DWORD FwpmProviderContextEnum3(
  HANDLE                 engineHandle,
  HANDLE                 enumHandle,
  UINT32                 numEntriesRequested,
  FWPM_PROVIDER_CONTEXT3 ***entries,
  UINT32                 *numEntriesReturned
);
```

### パラメーター

`engineHandle`

型: \_In\_ **[HANDLE](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

フィルター エンジンを使用して開いているセッションへのハンドル。 フィルター エンジンとのセッションを開くには、 [FwpmEngineOpen0 を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineopen0)呼び出します。

`enumHandle`

型: \_In\_ **[HANDLE](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

[FwpmProviderContextCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextcreateenumhandle0) の呼び出しによって作成されたネットワーク イベント列挙へのハンドル。

`numEntriesRequested`

型: \_In\_ **[UINT32](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

要求されたプロバイダー コンテキスト オブジェクトの数。

`entries`

型: \_Outptr\_result\_buffer\_(\*numEntriesReturned) **[FWPM_PROVIDER_CONTEXT3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context3)\*\*\***

返されるプロバイダー コンテキスト オブジェクト。

`numEntriesReturned`

型: \_Out\_ **[UINT32](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)\***

返されるプロバイダー コンテキスト オブジェクトの数。

### 戻り値

種類: **[DWORD](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)\***

| リターン コード/値 | 説明 |
| --- | --- |
| ERROR\_SUCCESS0 | プロバイダー コンテキストが正常に列挙されました。 |
| FWP\_E\_\* エラー コード0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-error-codes)」を参照してください。 |
| RPC\_\* エラー コード0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙体は使い果たされます。

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfreememory0) を呼び出して、返されるエントリの配列 (個々のエントリ自体は解放しない) を解放する必要があります。

同じ *enumHandle* パラメーターを使用する後続の呼び出しでは、最後の出力バッファー内のイベントに続く次のイベント セットが返されます。

**FwpmProviderContextEnum3** は、列挙ハンドルの作成時に取得されたプロバイダー コンテキストのスナップショットで機能します。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid0"} -->
## FwpmProviderContextGetById0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー コンテキストを取得します。 (FwpmProviderContextGetById0)

**FwpmProviderContextGetById0** 関数は、プロバイダー コンテキストを取得します。
**注** **FwpmProviderContextGetById0** は、Windows Vista で使用される FwpmProviderContextGetById の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合、 [FwpmProviderContextGetById1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid1) を使用できます。 Windows 8では、[FwpmProviderContextGetById2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid2) を使用できます。
### 構文

```cpp
DWORD FwpmProviderContextGetById0(
  [in]  HANDLE                 engineHandle,
  [in]  UINT64                 id,
  [out] FWPM_PROVIDER_CONTEXT0 **providerContext
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

種類: **UINT64**

目的のオブジェクトのランタイム識別子。 これは、アプリケーションがこのオブジェクトの [FwpmProviderContextAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd0) を呼び出したときにシステムから受信したランタイム識別子である必要があります。

`[out] providerContext`

種類: [FWPM_PROVIDER_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context0)\*\*

プロバイダー コンテキスト情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダー コンテキストが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) プロバイダー コンテキストFWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid1"} -->
## FwpmProviderContextGetById1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー コンテキストを取得します。 (FwpmProviderContextGetById1)

**FwpmProviderContextGetById1** 関数は、プロバイダー コンテキストを取得します。
**注** **FwpmProviderContextGetById1** は、Windows 7 で使用される FwpmProviderContextGetById の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 8では、[FwpmProviderContextGetById2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid2) を使用できます。 Windows Vista の場合、 [FwpmProviderContextGetById0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid0) を使用できます。
### 構文

```cpp
DWORD FwpmProviderContextGetById1(
  [in]  HANDLE                 engineHandle,
  [in]  UINT64                 id,
  [out] FWPM_PROVIDER_CONTEXT1 **providerContext
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

種類: **UINT64**

目的のオブジェクトのランタイム識別子。 これは、アプリケーションがこのオブジェクトの [FwpmProviderContextAdd1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd1) を呼び出したときにシステムから受信したランタイム識別子である必要があります。

`[out] providerContext`

種類: [FWPM_PROVIDER_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context1)\*\*

プロバイダー コンテキスト情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダー コンテキストが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) プロバイダー コンテキストFWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid2"} -->
## FwpmProviderContextGetById2 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid2
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー コンテキストを取得します。 (FwpmProviderContextGetById2)

**FwpmProviderContextGetById2** 関数はプロバイダー コンテキストを取得します。
**メモ** **FwpmProviderContextGetById2** は、Windows 8で使用される FwpmProviderContextGetById の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合、 [FwpmProviderContextGetById1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid1) を使用できます。 Windows Vista の場合、 [FwpmProviderContextGetById0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid0) を使用できます。
### 構文

```cpp
DWORD FwpmProviderContextGetById2(
  [in]  HANDLE                 engineHandle,
  [in]  UINT64                 id,
  [out] FWPM_PROVIDER_CONTEXT2 **providerContext
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

型: **UINT64**

目的のオブジェクトの実行時識別子。 これは、アプリケーションがこのオブジェクトの [FwpmProviderContextAdd2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd2) を呼び出したときにシステムから受信したランタイム識別子である必要があります。

`[out] providerContext`

種類: [FWPM_PROVIDER_CONTEXT2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2)\*\*

プロバイダー コンテキスト情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダー コンテキストが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

呼び出し元は、プロバイダー コンテキスト [FWPM_ACTRL_READ](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) アクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid3"} -->
## FwpmProviderContextGetById3 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid3
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-05-02
- Summary: プロバイダー コンテキストを取得します。

プロバイダー コンテキストを取得します。

### 構文

```cpp
DWORD FwpmProviderContextGetById3(
  HANDLE                 engineHandle,
  UINT64                 id,
  FWPM_PROVIDER_CONTEXT3 **providerContext
);
```

### パラメーター

`engineHandle`

型: \_In\_ **[HANDLE](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

フィルター エンジンとのオープン セッションへのハンドル。 フィルター エンジンとのセッションを開くには、 [FwpmEngineOpen0 を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineopen0)呼び出します。

`id`

型: \_In\_ **[UINT64](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

`providerContext`

型: \_Outptr\_ **[FWPM_PROVIDER_CONTEXT3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context3)\*\***

追加するプロバイダー コンテキスト オブジェクト。

### 戻り値

型: **[DWORD](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)\***

| リターン コード/値 | 説明 |
| --- | --- |
| ERROR\_SUCCESS0 | プロバイダー コンテキストが正常に取得されました。 |
| FWP\_E\_\* エラー コード0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-error-codes)」を参照してください。 |
| RPC\_\* エラー コード0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfreememory0) を呼び出して、返されたオブジェクトを解放する必要があります。

この関数を呼び出すには、プロバイダー コンテキスト [FWPM_ACTRL_READ](https://learn.microsoft.com/ja-jp/windows/win32/fwp/access-right-identifiers) アクセスする必要があります。 詳細については、「 [アクセス制御](https://learn.microsoft.com/ja-jp/windows/win32/fwp/access-control)」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey0"} -->
## FwpmProviderContextGetByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー コンテキストを取得します。 (FwpmProviderContextGetByKey0)

**FwpmProviderContextGetByKey0** 関数はプロバイダー コンテキストを取得します。
**メモ** **FwpmProviderContextGetByKey0** は、Windows Vista で使用される FwpmProviderContextGetByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合、 [FwpmProviderContextGetByKey1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey1) を使用できます。 Windows 8の場合、[FwpmProviderContextGetByKey2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey2) を使用できます。
### 構文

```cpp
DWORD FwpmProviderContextGetByKey0(
  [in]  HANDLE                 engineHandle,
  [in]  const GUID             *key,
  [out] FWPM_PROVIDER_CONTEXT0 **providerContext
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] key`

型: **const GUID\***

プロバイダー コンテキストを一意に識別する GUID へのポインター。 これは、このオブジェクトの [FwpmProviderContextAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd0) というアプリケーションで指定されたのと同じ GUID へのポインターです。

`[out] providerContext`

種類: [FWPM_PROVIDER_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context0)\*\*

プロバイダー コンテキスト情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダー コンテキストが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

呼び出し元は、プロバイダー コンテキスト [FWPM_ACTRL_READ](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) アクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey1"} -->
## FwpmProviderContextGetByKey1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー コンテキストを取得します。 (FwpmProviderContextGetByKey1)

**FwpmProviderContextGetByKey1** 関数は、プロバイダー コンテキストを取得します。
**注** **FwpmProviderContextGetByKey1** は、Windows 7 で使用される FwpmProviderContextGetByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 8では、[FwpmProviderContextGetByKey2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey2) を使用できます。 Windows Vista の場合、 [FwpmProviderContextGetByKey0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey0) を使用できます。
### 構文

```cpp
DWORD FwpmProviderContextGetByKey1(
  [in]  HANDLE                 engineHandle,
  [in]  const GUID             *key,
  [out] FWPM_PROVIDER_CONTEXT1 **providerContext
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] key`

型: **const GUID\***

プロバイダー コンテキストを一意に識別する GUID へのポインター。 これは、アプリケーションがこのオブジェクトに [対して FwpmProviderContextAdd1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd1) を呼び出したときに指定されたのと同じ GUID へのポインターです。

`[out] providerContext`

種類: [FWPM_PROVIDER_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context1)\*\*

プロバイダー コンテキスト情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダー コンテキストが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) プロバイダー コンテキストFWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey2"} -->
## FwpmProviderContextGetByKey2 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey2
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー コンテキストを取得します。 (FwpmProviderContextGetByKey2)

**FwpmProviderContextGetByKey2** 関数は、プロバイダー コンテキストを取得します。
**注** **FwpmProviderContextGetByKey2** は、Windows 8 で使用される FwpmProviderContextGetByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合、 [FwpmProviderContextGetByKey1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey1) を使用できます。 Windows Vista の場合、 [FwpmProviderContextGetByKey0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey0) を使用できます。
### 構文

```cpp
DWORD FwpmProviderContextGetByKey2(
  [in]  HANDLE                 engineHandle,
  [in]  const GUID             *key,
  [out] FWPM_PROVIDER_CONTEXT2 **providerContext
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] key`

型: **const GUID\***

プロバイダー コンテキストを一意に識別する GUID へのポインター。 これは、アプリケーションがこのオブジェクトに [対して FwpmProviderContextAdd2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd2) を呼び出したときに指定されたのと同じ GUID へのポインターです。

`[out] providerContext`

種類: [FWPM_PROVIDER_CONTEXT2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2)\*\*

プロバイダー コンテキスト情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダー コンテキストが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) プロバイダー コンテキストFWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey3"} -->
## FwpmProviderContextGetByKey3 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey3
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-05-02
- Summary: プロバイダー コンテキストを取得します。

プロバイダー コンテキストを取得します。

### 構文

```cpp
DWORD FwpmProviderContextGetByKey3(
  HANDLE                 engineHandle,
  const GUID             *key,
  FWPM_PROVIDER_CONTEXT3 **providerContext
);
```

### パラメーター

`engineHandle`

型: \_In\_ **[HANDLE](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

フィルター エンジンとのオープン セッションへのハンドル。 フィルター エンジンとのセッションを開くには、 [FwpmEngineOpen0 を](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmengineopen0)呼び出します。

`key`

型: \_In\_ **const [GUID](https://learn.microsoft.com/ja-jp/windows/win32/api/guiddef/ns-guiddef-guid)\***

プロバイダー コンテキストを一意に識別する **GUID** へのポインター。 これは、アプリケーションがこのオブジェクトに[対して FwpmProviderContextAdd3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd3) を呼び出したときに指定されたのと同じ **GUID** へのポインターです。

`providerContext`

型: \_Outptr\_ **[FWPM_PROVIDER_CONTEXT3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context3)\*\***

プロバイダー コンテキスト情報。

### 戻り値

型: **[DWORD](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)\***

| リターン コード/値 | 説明 |
| --- | --- |
| ERROR\_SUCCESS0 | プロバイダー コンテキストが正常に取得されました。 |
| FWP\_E\_\* エラー コード0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-error-codes)」を参照してください。 |
| RPC\_\* エラー コード0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmfreememory0) を呼び出して、返されたオブジェクトを解放する必要があります。

この関数を呼び出すには、プロバイダー コンテキスト [FWPM_ACTRL_READ](https://learn.microsoft.com/ja-jp/windows/win32/fwp/access-right-identifiers) アクセスする必要があります。 詳細については、「 [アクセス制御](https://learn.microsoft.com/ja-jp/windows/win32/fwp/access-control)」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetsecurityinfobykey0"} -->
## FwpmProviderContextGetSecurityInfoByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetsecurityinfobykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー コンテキスト オブジェクトのセキュリティ記述子のコピーを取得します。

**FwpmProviderContextGetSecurityInfoByKey0** 関数は、プロバイダー コンテキスト オブジェクトのセキュリティ記述子のコピーを取得します。

### 構文

```cpp
DWORD FwpmProviderContextGetSecurityInfoByKey0(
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

プロバイダー コンテキストの一意識別子。 これは、このオブジェクトの [FwpmProviderContextAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd0) というアプリケーションで指定されたのと同じ GUID へのポインターです。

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

*キー* パラメーターが **NULL** の場合、または **NULL** GUID の場合、この関数はプロバイダー コンテキスト コンテナーのセキュリティ情報を管理します。

返される *securityDescriptor* パラメーターは [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しを通じて解放する必要があります。 他の 4 つの (省略可能) 返されるパラメーターは、 *securityDescriptor* パラメーター内のアドレスを指しているため、解放しないでください。

この関数は、標準の Win32 [GetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-getsecurityinfo) 関数と同様に動作します。 呼び出し元には、 **GetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmProviderContextGetSecurityInfoByKey0** は、FwpmProviderContextGetSecurityInfoByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextsetsecurityinfobykey0"} -->
## FwpmProviderContextSetSecurityInfoByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextsetsecurityinfobykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー コンテキスト オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。

**FwpmProviderContextSetSecurityInfoByKey0** 関数は、プロバイダー コンテキスト オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。

### 構文

```cpp
DWORD FwpmProviderContextSetSecurityInfoByKey0(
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

プロバイダー コンテキスト オブジェクトの一意識別子。 これは、このオブジェクトの [FwpmProviderContextAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd0) というアプリケーションで指定されたのと同じ GUID へのポインターです。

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

*キー* パラメーターが **NULL** の場合、または **NULL** GUID の場合、この関数はプロバイダー コンテキスト コンテナーのセキュリティ情報を管理します。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、対応するオブジェクトが同じセッション中に追加された場合、動的セッション内で呼び出すことができます。 別の動的セッション中に追加されたオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_WRONG\_SESSION**で失敗します。 動的セッション中に追加されなかったオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。

この関数は、標準の Win32 [SetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-setsecurityinfo) 関数と同様に動作します。 呼び出し元には **、SetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmProviderContextSetSecurityInfoByKey0** は、FwpmProviderContextSetSecurityInfoByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextsubscribechanges0"} -->
## FwpmProviderContextSubscribeChanges0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextsubscribechanges0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 特定のプロバイダー コンテキストの変更に関する通知の配信を要求するために使用されます。

**FwpmProviderContextSubscribeChanges0** 関数は、特定のプロバイダー コンテキストでの変更に関する通知の配信を要求するために使用されます。

### 構文

```cpp
DWORD FwpmProviderContextSubscribeChanges0(
  [in]           HANDLE                                    engineHandle,
  [in]           const FWPM_PROVIDER_CONTEXT_SUBSCRIPTION0 *subscription,
  [in]           FWPM_PROVIDER_CONTEXT_CHANGE_CALLBACK0    callback,
  [in, optional] void                                      *context,
  [out]          HANDLE                                    *changeHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] subscription`

型: **const [FWPM_PROVIDER_CONTEXT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_subscription0)\***

配信する通知。

`[in] callback`

種類: **[FWPM_PROVIDER_CONTEXT_CHANGE_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-fwpm_provider_context_change_callback0)**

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

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) プロバイダー コンテキストのコンテナーにFWPM\_ACTRL\_SUBSCRIBEアクセスし、プロバイダー コンテキストへのアクセス **FWPM\_ACTRL\_READ** 必要があります。 サブスクライバーは、アクセスが **FWPM\_ACTRL\_READ** プロバイダー コンテキストについてのみ通知を受け取ります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmProviderContextSubscribeChanges0** は、FwpmProviderContextSubscribeChanges の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextsubscriptionsget0"} -->
## FwpmProviderContextSubscriptionsGet0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextsubscriptionsget0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 現在のすべてのプロバイダー コンテキスト変更通知サブスクリプションの配列を取得します。

**FwpmProviderContextSubscriptionsGet0** 関数は、現在のすべてのプロバイダー コンテキスト変更通知サブスクリプションの配列を取得します。

### 構文

```cpp
DWORD FwpmProviderContextSubscriptionsGet0(
  [in]  HANDLE                              engineHandle,
  [out] FWPM_PROVIDER_CONTEXT_SUBSCRIPTION0 ***entries,
  [out] UINT32                              *numEntries
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[out] entries`

種類: **[FWPM_PROVIDER_CONTEXT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context_subscription0)\*\*\***

現在のプロバイダー コンテキスト変更通知サブスクリプション。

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

呼び出し元は、プロバイダー コンテキスト [の](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) コンテナーにFWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmProviderContextSubscriptionsGet0** は、FwpmProviderContextSubscriptionsGet の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextunsubscribechanges0"} -->
## FwpmProviderContextUnsubscribeChanges0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercontextunsubscribechanges0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー コンテキスト変更サブスクリプションをキャンセルし、変更通知の受信を停止するために使用されます。

**FwpmProviderContextUnsubscribeChanges0** 関数は、プロバイダー コンテキスト変更サブスクリプションをキャンセルし、変更通知の受信を停止するために使用されます。

### 構文

```cpp
DWORD FwpmProviderContextUnsubscribeChanges0(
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

サブスクライブされた変更通知のハンドル。 これは、 [FwpmProviderContextSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextsubscribechanges0) によって返されるハンドルです。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

コールバックが現在呼び出されている場合、この関数は完了するまで戻りません。 したがって、この関数を呼び出すときは、コールバックがデッドロックを受け取ろうとする可能性のあるロックを保持しないでください。

セッションを閉じる前にサブスクリプションを解除する必要はありません。サブスクライブ セッションが終了すると、すべてのサブスクリプションが自動的に取り消されます。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

**FwpmProviderContextUnsubscribeChanges0** は、FwpmProviderContextUnsubscribeChanges の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercreateenumhandle0"} -->
## FwpmProviderCreateEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidercreateenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダーのセットを列挙するために使用するハンドルを作成します。

**FwpmProviderCreateEnumHandle0** 関数は、プロバイダーのセットを列挙するために使用されるハンドルを作成します。

### 構文

```cpp
DWORD FwpmProviderCreateEnumHandle0(
  [in]           HANDLE                             engineHandle,
  [in, optional] const FWPM_PROVIDER_ENUM_TEMPLATE0 *enumTemplate,
  [out]          HANDLE                             *enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] enumTemplate`

種類: [FWPM_PROVIDER_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_enum_template0)\*

列挙を選択的に制限するテンプレート。

`[out] enumHandle`

種類: **HANDLE\***

プロバイダー列挙のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*enumTemplate* が **NULL の**場合は、すべてのプロバイダーが返されます。

列挙子は "ライブ" ではありません。 **つまり、FwpmProviderCreateEnumHandle0** の呼び出しが返された後にシステムに加えられた変更は反映されません。 結果が最新であることを確認する必要がある場合は、同じ明示的なトランザクション内から **FwpmProviderCreateEnumHandle0** と [FwpmProviderEnum0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmproviderenum0) を呼び出す必要があります。

呼び出し元は、 [FwpmProviderDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmproviderdestroyenumhandle0) の呼び出しによって返されたハンドルを解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) プロバイダーのコンテナーにFWPM\_ACTRL\_ENUMアクセスし、プロバイダーへの **アクセスFWPM\_ACTRL\_READ** 必要があります。 呼び出し元が **FWPM\_ACTRL\_READ** アクセス権を持つプロバイダーのみが返されます。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmProviderCreateEnumHandle0** は、FwpmProviderCreateEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmproviderdeletebykey0"} -->
## FwpmProviderDeleteByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmproviderdeletebykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: システムからプロバイダーを削除します。

**FwpmProviderDeleteByKey0** 関数は、システムからプロバイダーを削除します。

### 構文

```cpp
DWORD FwpmProviderDeleteByKey0(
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

システムから削除されるオブジェクトの一意識別子。 これは、 [アプリケーションが FwpmProviderAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovideradd0) と呼ばれるときに指定されたのと同じ GUID です。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダーが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**では失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、対応するオブジェクトが同じセッション中に追加された場合、動的セッション内で呼び出すことができます。 別の動的セッション中に追加されたオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_WRONG\_SESSION**で失敗します。 動的セッション中に追加されなかったオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。

呼び出し元には、プロバイダーへの [DELETE](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/standard-access-rights) アクセス権が必要です。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmProviderDeleteByKey0** は、FwpmProviderDeleteByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmproviderdestroyenumhandle0"} -->
## FwpmProviderDestroyEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmproviderdestroyenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FwpmProviderCreateEnumHandle0 によって返されるハンドルを解放します。

**FwpmProviderDestroyEnumHandle0** 関数は[、FwpmProviderCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercreateenumhandle0) によって返されるハンドルを解放します。

### 構文

```cpp
DWORD FwpmProviderDestroyEnumHandle0(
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

[FwpmProviderCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercreateenumhandle0) の呼び出しによって作成されたプロバイダー列挙のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

**FwpmProviderDestroyEnumHandle0** は、FwpmProviderDestroyEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmproviderenum0"} -->
## FwpmProviderEnum0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmproviderenum0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー列挙子から結果の次のページを返します。

**FwpmProviderEnum0** 関数は、プロバイダー列挙子から結果の次のページを返します。

### 構文

```cpp
DWORD FwpmProviderEnum0(
  [in]  HANDLE         engineHandle,
  [in]  HANDLE         enumHandle,
  [in]  UINT32         numEntriesRequested,
  [out] FWPM_PROVIDER0 ***entries,
  [out] UINT32         *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[FwpmProviderCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercreateenumhandle0) の呼び出しによって作成されたプロバイダー列挙のハンドル。

`[in] numEntriesRequested`

型: **UINT32**

要求されたプロバイダー エントリの数。

`[out] entries`

種類: [FWPM_PROVIDER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider0)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

種類: **UINT32\***

返されるプロバイダー オブジェクトの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダーが正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙は使い果たされます。

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって、返されるエントリの配列 (個々のエントリ自体ではない) を解放する必要があります。

同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目に続く項目の次のセットが返されます。

**FwpmProviderEnum0 は**、列挙ハンドルが作成された時点で取得されたプロバイダーのスナップショットで動作します。

**FwpmProviderEnum0** は、FwpmProviderEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidergetbykey0"} -->
## FwpmProviderGetByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidergetbykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダーを取得します。

**FwpmProviderGetByKey0** 関数はプロバイダーを取得します。

### 構文

```cpp
DWORD FwpmProviderGetByKey0(
  [in]  HANDLE         engineHandle,
  [in]  const GUID     *key,
  [out] FWPM_PROVIDER0 **provider
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] key`

型: **const GUID\***

目的のオブジェクトのランタイム識別子。 これは、 [アプリケーションが FwpmProviderAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovideradd0) と呼ばれるときに指定されたのと同じ GUID です。

`[out] provider`

種類: [FWPM_PROVIDER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider0)\*\*

プロバイダー情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | プロバイダーが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

呼び出し元は、プロバイダー [FWPM_ACTRL_READ](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) アクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmProviderGetByKey0** は、FwpmProviderGetByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidergetsecurityinfobykey0"} -->
## FwpmProviderGetSecurityInfoByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidergetsecurityinfobykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー オブジェクトのセキュリティ記述子のコピーを取得します。

**FwpmProviderGetSecurityInfoByKey0** 関数は、プロバイダー オブジェクトのセキュリティ記述子のコピーを取得します。

### 構文

```cpp
DWORD FwpmProviderGetSecurityInfoByKey0(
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

対象のオブジェクトの一意のキー。 これは、このオブジェクトに [対して FwpmProviderAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovideradd0) というアプリケーションが指定したのと同じ GUID である必要があります。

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

*キー* パラメーターが **NULL** の場合、または **NULL** GUID の場合、この関数はプロバイダー コンテナーのセキュリティ情報を管理します。

返される *securityDescriptor* パラメーターは [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しを通じて解放する必要があります。 他の 4 つの (省略可能) 返されるパラメーターは、 *securityDescriptor* パラメーター内のアドレスを指しているため、解放しないでください。

この関数は、標準の Win32 [GetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-getsecurityinfo) 関数と同様に動作します。 呼び出し元には、 **GetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmProviderGetSecurityInfoByKey0** は、FwpmProviderGetSecurityInfoByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidersetsecurityinfobykey0"} -->
## FwpmProviderSetSecurityInfoByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidersetsecurityinfobykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。

**FwpmProviderSetSecurityInfoByKey0** 関数は、プロバイダー オブジェクトのセキュリティ記述子に指定されたセキュリティ情報を設定します。

### 構文

```cpp
DWORD FwpmProviderSetSecurityInfoByKey0(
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

プロバイダーの一意識別子。 これは、このオブジェクトの [FwpmProviderAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovideradd0) というアプリケーションで指定されたのと同じ GUID です。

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

*キー* パラメーターが **NULL** の場合、または **NULL** GUID の場合、この関数はプロバイダー コンテナーのセキュリティ情報を管理します。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、対応するオブジェクトが同じセッション中に追加された場合、動的セッション内で呼び出すことができます。 別の動的セッション中に追加されたオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_WRONG\_SESSION**で失敗します。 動的セッション中に追加されなかったオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。

この関数は、標準の Win32 [SetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-setsecurityinfo) 関数と同様に動作します。 呼び出し元には **、SetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmProviderSetSecurityInfoByKey0** は、FwpmProviderSetSecurityInfoByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidersubscribechanges0"} -->
## FwpmProviderSubscribeChanges0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidersubscribechanges0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 特定のプロバイダーの変更に関する通知の配信を要求するために使用されます。

**FwpmProviderSubscribeChanges0** 関数は、特定のプロバイダーの変更に関する通知の配信を要求するために使用されます。

### 構文

```cpp
DWORD FwpmProviderSubscribeChanges0(
  [in]           HANDLE                            engineHandle,
  [in, optional] const FWPM_PROVIDER_SUBSCRIPTION0 *subscription,
  [in]           FWPM_PROVIDER_CHANGE_CALLBACK0    callback,
  [in, optional] void                              *context,
  [out]          HANDLE                            *changeHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] subscription`

種類: [FWPM_PROVIDER_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_subscription0)\*

配信する通知。

`[in] callback`

種類: **[FWPM_PROVIDER_CHANGE_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-fwpm_provider_change_callback0)**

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

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) プロバイダーのコンテナーにFWPM\_ACTRL\_SUBSCRIBEアクセスし、プロバイダーへの **アクセスFWPM\_ACTRL\_READ** 必要があります。 サブスクライバーは **、FWPM\_ACTRL\_READアクセス** 権を持つプロバイダーに対してのみ通知を受け取ります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmProviderSubscribeChanges0** は、FwpmProviderSubscribeChanges の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidersubscriptionsget0"} -->
## FwpmProviderSubscriptionsGet0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmprovidersubscriptionsget0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 現在のすべてのプロバイダー変更通知サブスクリプションの配列を取得します。

**FwpmProviderSubscriptionsGet0** 関数は、現在のすべてのプロバイダー変更通知サブスクリプションの配列を取得します。

### 構文

```cpp
DWORD FwpmProviderSubscriptionsGet0(
  [in]  HANDLE                      engineHandle,
  [out] FWPM_PROVIDER_SUBSCRIPTION0 ***entries,
  [out] UINT32                      *numEntries
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[out] entries`

種類: [FWPM_PROVIDER_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_subscription0)\*\*\*

現在のプロバイダー変更通知サブスクリプション。

`[out] numEntries`

種類: **UINT32\***

返されるエントリの数を含む **UINT32** 変数へのポインター。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

返される配列 (ただし、配列内の個々のエントリではない) は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しを通じて解放する必要があります。

呼び出し元には [、プロバイダーの](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) コンテナーへのアクセスFWPM\_ACTRL\_READ必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmProviderSubscriptionsGet0** は、FwpmProviderSubscriptionsGet の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmproviderunsubscribechanges0"} -->
## FwpmProviderUnsubscribeChanges0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmproviderunsubscribechanges0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: プロバイダー変更サブスクリプションをキャンセルし、変更通知の受信を停止するために使用されます。

**FwpmProviderUnsubscribeChanges0** 関数は、プロバイダー変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。

### 構文

```cpp
DWORD FwpmProviderUnsubscribeChanges0(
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

サブスクライブされた変更通知のハンドル。 これは、 [FwpmProviderSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidersubscribechanges0) の呼び出しによって返されるハンドルです。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

コールバックが現在呼び出されている場合、この関数は完了するまで戻りません。 したがって、この関数を呼び出すときは、コールバックがデッドロックを受け取ろうとする可能性のあるロックを保持しないでください。

セッションを閉じる前に登録を解除する必要はありません。サブスクライブ セッションが終了すると、すべてのサブスクリプションが自動的に取り消されます。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

**FwpmProviderUnsubscribeChanges0** は、FwpmProviderUnsubscribeChanges の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsessioncreateenumhandle0"} -->
## FwpmSessionCreateEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsessioncreateenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: セッション オブジェクトのセットを列挙するために使用するハンドルを作成します。

**FwpmSessionCreateEnumHandle0** 関数は、セッション オブジェクトのセットを列挙するために使用されるハンドルを作成します。

### 構文

```cpp
DWORD FwpmSessionCreateEnumHandle0(
  [in]           HANDLE                            engineHandle,
  [in, optional] const FWPM_SESSION_ENUM_TEMPLATE0 *enumTemplate,
  [out]          HANDLE                            *enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] enumTemplate`

種類: [FWPM_SESSION_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_session_enum_template0)\*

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

### 注釈

*enumTemplate* が **NULL の**場合、すべてのセッション オブジェクトが返されます。

呼び出し元は [、FwpmSessionDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsessiondestroyenumhandle0) の呼び出しによって返されたハンドルを解放する必要があります。

**FwpmSessionCreateEnumHandle0** をトランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) フィルター エンジンFWPM\_ACTRL\_ENUMアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmSessionCreateEnumHandle0** は、FwpmSessionCreateEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsessiondestroyenumhandle0"} -->
## FwpmSessionDestroyEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsessiondestroyenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FwpmSessionCreateEnumHandle0 によって返されるハンドルを解放します。

**FwpmSessionDestroyEnumHandle0** 関数は[、FwpmSessionCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsessioncreateenumhandle0) によって返されるハンドルを解放します。

### 構文

```cpp
DWORD FwpmSessionDestroyEnumHandle0(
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

[FwpmSessionCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsessioncreateenumhandle0) の呼び出しによって作成されたセッション列挙のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

**FwpmSessionDestroyEnumHandle0** は、FwpmSessionDestroyEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsessionenum0"} -->
## FwpmSessionEnum0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsessionenum0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: セッション列挙子から結果の次のページを返します。

**FwpmSessionEnum0** 関数は、セッション列挙子から結果の次のページを返します。

### 構文

```cpp
DWORD FwpmSessionEnum0(
  [in]  HANDLE        engineHandle,
  [in]  HANDLE        enumHandle,
  [in]  UINT32        numEntriesRequested,
  [out] FWPM_SESSION0 ***entries,
  [out] UINT32        *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[FwpmSessionCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsessioncreateenumhandle0) の呼び出しによって作成されたセッション列挙のハンドル。

`[in] numEntriesRequested`

種類: **UINT32**

要求されたセッション エントリの数。

`[out] entries`

種類: [FWPM_SESSION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_session0)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

型: **UINT32\***

返されるセッション オブジェクトの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | セッションが正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙体は使い果たされます。

返されるエントリの配列 (個々のエントリ自体ではなく) は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって解放する必要があります。

同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目に続く項目の次のセットが返されます。

**FwpmSessionEnum0 は**、列挙ハンドルの作成時に取得されたセッションのスナップショットで機能します。

**FwpmSessionEnum0** は、FwpmSessionEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayeradd0"} -->
## FwpmSubLayerAdd0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayeradd0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 新しいサブレイヤーをシステムに追加します。

**FwpmSubLayerAdd0** 関数は、新しいサブレイヤーをシステムに追加します。

### 構文

```cpp
DWORD FwpmSubLayerAdd0(
  [in]           HANDLE               engineHandle,
  [in]           const FWPM_SUBLAYER0 *subLayer,
  [in, optional] PSECURITY_DESCRIPTOR sd
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] subLayer`

種類: [FWPM_SUBLAYER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer0)\*

追加するサブレイヤー。

`[in, optional] sd`

種類: **[PSECURITY_DESCRIPTOR](https://learn.microsoft.com/ja-jp/windows/desktop/api/winnt/ns-winnt-security_descriptor)**

サブレイヤー オブジェクトのセキュリティ情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブレイヤーが正常に追加されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元が null セキュリティ記述子を提供する場合、システムは既定のセキュリティ記述子を割り当てます。

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**では失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) サブレイヤーのコンテナーにFWPM\_ACTRL\_ADDアクセスし、プロバイダーへのアクセス **をFWPM\_ACTRL\_ADD\_LINK** する必要があります (存在する場合)。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmSubLayerAdd0** は、FwpmSubLayerAdd の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

##### 例

次の C++ の例は、サブレイヤー オブジェクトの初期化と、サブレイヤー キーをフィルター オブジェクトに追加する方法を示しています。

```cpp
#include <windows.h>
#include <fwpmu.h>
#include <rpc.h>
#include <stdio.h>

#pragma comment(lib, "Fwpuclnt.lib")
#pragma comment(lib, "Rpcrt4.lib")

void main()
{
    FWPM_FILTER0    fwpFilter;
    FWPM_SUBLAYER0    fwpFilterSubLayer;
    HANDLE engineHandle = NULL;     
    DWORD  result = ERROR_SUCCESS; 
    RPC_STATUS rpcStatus = RPC_S_OK;
     
    memset(&fwpFilterSubLayer, 0, sizeof(fwpFilterSubLayer));
    rpcStatus = UuidCreate(&fwpFilterSubLayer.subLayerKey);
          
    if (RPC_S_OK != rpcStatus)
    {
           printf("UuidCreate failed (%d).\n", rpcStatus);
           return;
    }

    result = FwpmEngineOpen0( NULL, RPC_C_AUTHN_WINNT, NULL, NULL, &engineHandle );
    if (result != ERROR_SUCCESS)
    {
        printf("FwpmEngineOpen0 failed.\n");
        return;
    }

    fwpFilterSubLayer.displayData.name = L"MyFilterSublayer";
    fwpFilterSubLayer.displayData.description = L"My filter sublayer";
    fwpFilterSubLayer.flags = 0;
    fwpFilterSubLayer.weight = 0x100;
            
    printf("Adding filter sublayer.\n");
      result = FwpmSubLayerAdd0(engineHandle, &fwpFilterSubLayer, NULL);

      if (result != ERROR_SUCCESS)
      {           
           printf("FwpmSubLayerAdd0 failed (%d).\n", result);
           return;
    }

    // Add sublayer key to a filter.
    memset(&fwpFilter, 0, sizeof(FWPM_FILTER0));

    if (&fwpFilterSubLayer.subLayerKey != NULL)
        fwpFilter.subLayerKey = fwpFilterSubLayer.subLayerKey;

    // Finish initializing filter...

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayercreateenumhandle0"} -->
## FwpmSubLayerCreateEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayercreateenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: サブレイヤーのセットを列挙するために使用するハンドルを作成します。

**FwpmSubLayerCreateEnumHandle0** 関数は、サブレイヤーのセットを列挙するために使用されるハンドルを作成します。

### 構文

```cpp
DWORD FwpmSubLayerCreateEnumHandle0(
  [in]           HANDLE                             engineHandle,
  [in, optional] const FWPM_SUBLAYER_ENUM_TEMPLATE0 *enumTemplate,
  [out]          HANDLE                             *enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] enumTemplate`

種類: [FWPM_SUBLAYER_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_enum_template0)\*

列挙を選択的に制限するテンプレート。

`[out] enumHandle`

種類: **HANDLE\***

サブレイヤー列挙のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*enumTemplate* が **NULL の**場合、すべてのサブレイヤーが返されます。

列挙子は "ライブ" ではありません。つまり、 **FwpmSubLayerCreateEnumHandle0** が返された後にシステムに加えられた変更は反映されません。 結果が最新であることを確認する必要がある場合は、同じ明示的なトランザクション内から **FwpmSubLayerCreateEnumHandle0** と [FwpmSubLayerEnum0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsublayerenum0) を呼び出す必要があります。

呼び出し元は [、FwpmSubLayerDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsublayerdestroyenumhandle0) の呼び出しによって返されたハンドルを解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) サブレイヤーのコンテナーにFWPM\_ACTRL\_ENUMアクセスし、 **サブ** レイヤーへのアクセスをFWPM\_ACTRL\_READする必要があります。 呼び出し元が **FWPM\_ACTRL\_READ** アクセス権を持つサブレイヤーのみが返されます。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmSubLayerCreateEnumHandle0** は、FwpmSubLayerCreateEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayerdeletebykey0"} -->
## FwpmSubLayerDeleteByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayerdeletebykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: システムからサブレイヤーをキーで削除します。

**FwpmSubLayerDeleteByKey0** 関数は、そのキーによってシステムからサブレイヤーを削除します。

### 構文

```cpp
DWORD FwpmSubLayerDeleteByKey0(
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

システムから削除するサブレイヤーの一意識別子。 これは、アプリケーションが [FwpmSubLayerAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsublayeradd0) と呼ばれるときに指定されたのと同じ GUID です。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブレイヤーが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

この関数は、読み取り専用トランザクション内から呼び出すことはできません。 **FWP\_E\_INCOMPATIBLE\_TXN**では失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、対応するオブジェクトが同じセッション中に追加された場合、動的セッション内で呼び出すことができます。 別の動的セッション中に追加されたオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_WRONG\_SESSION**で失敗します。 動的セッション中に追加されなかったオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。

呼び出し元には、サブレイヤーへの [DELETE](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/standard-access-rights) アクセスが必要です。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmSubLayerDeleteByKey0** は、FwpmSubLayerDeleteByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayerdestroyenumhandle0"} -->
## FwpmSubLayerDestroyEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayerdestroyenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FwpmSubLayerCreateEnumHandle0 によって返されるハンドルを解放します。

**FwpmSubLayerDestroyEnumHandle0** 関数は[、FwpmSubLayerCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsublayercreateenumhandle0) によって返されるハンドルを解放します。

### 構文

```cpp
DWORD FwpmSubLayerDestroyEnumHandle0(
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

[FwpmSubLayerCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsublayercreateenumhandle0) の呼び出しによって作成されたサブレイヤー列挙体のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

**FwpmSubLayerDestroyEnumHandle0** は、FwpmSubLayerDestroyEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayerenum0"} -->
## FwpmSubLayerEnum0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayerenum0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: サブレイヤー列挙子から結果の次のページを返します。

**FwpmSubLayerEnum0** 関数は、サブレイヤー列挙子から結果の次のページを返します。

### 構文

```cpp
DWORD FwpmSubLayerEnum0(
  [in]  HANDLE         engineHandle,
  [in]  HANDLE         enumHandle,
  [in]  UINT32         numEntriesRequested,
  [out] FWPM_SUBLAYER0 ***entries,
  [out] UINT32         *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[FwpmSubLayerCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsublayercreateenumhandle0) の呼び出しによって作成されたサブレイヤー列挙のハンドル。

`[in] numEntriesRequested`

種類: **UINT32**

要求されたサブレイヤー エントリの数。

`[out] entries`

種類: [FWPM_SUBLAYER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer0)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

型: **UINT32\***

返されるサブレイヤー オブジェクトの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブレイヤーが正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙体は使い果たされます。

返されるエントリの配列 (個々のエントリ自体ではなく) は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって解放する必要があります。

同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目に続く項目の次のセットが返されます。

**FwpmSubLayerEnum0 は**、列挙ハンドルの作成時に取得されたサブレイヤーのスナップショットに対して機能します。

**FwpmSubLayerEnum0** は、FwpmSubLayerEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayergetbykey0"} -->
## FwpmSubLayerGetByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayergetbykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: サブレイヤーをそのキーで取得します。

**FwpmSubLayerGetByKey0** 関数は、そのキーによってサブレイヤーを取得します。

### 構文

```cpp
DWORD FwpmSubLayerGetByKey0(
  [in]  HANDLE         engineHandle,
  [in]  const GUID     *key,
  [out] FWPM_SUBLAYER0 **subLayer
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] key`

型: **const GUID\***

サブレイヤーの一意識別子。 これは、アプリケーションが [FwpmSubLayerAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsublayeradd0) を呼び出したときに指定されたのと同じ GUID です。

`[out] subLayer`

種類: [FWPM_SUBLAYER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer0)\*\*

サブレイヤー情報。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブレイヤーが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

呼び出し元は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって返されたオブジェクトを解放する必要があります。

呼び出し元 [は、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) サブレイヤー FWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmSubLayerGetByKey0** は、FwpmSubLayerGetByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayergetsecurityinfobykey0"} -->
## FwpmSubLayerGetSecurityInfoByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayergetsecurityinfobykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: サブレイヤーのセキュリティ記述子のコピーを取得します。

**FwpmSubLayerGetSecurityInfoByKey0** 関数は、サブレイヤーのセキュリティ記述子のコピーを取得します。

### 構文

```cpp
DWORD FwpmSubLayerGetSecurityInfoByKey0(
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

サブレイヤーの一意識別子。 これは、 [アプリケーションが FwpmSubLayerAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsublayeradd0) と呼ばれるときに指定されたのと同じ GUID である必要があります。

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

*キー* パラメーターが **NULL** の場合、または **NULL** GUID の場合、この関数はサブレイヤー コンテナーのセキュリティ情報を管理します。

返される *securityDescriptor* パラメーターは [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しを通じて解放する必要があります。 他の 4 つの (省略可能) 返されるパラメーターは、 *securityDescriptor* パラメーター内のアドレスを指しているため、解放しないでください。

この関数は、標準の Win32 [GetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-getsecurityinfo) 関数と同様に動作します。 呼び出し元には、 **GetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmSubLayerGetSecurityInfoByKey0** は、FwpmSubLayerGetSecurityInfoByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayersetsecurityinfobykey0"} -->
## FwpmSubLayerSetSecurityInfoByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayersetsecurityinfobykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: サブレイヤーのセキュリティ記述子に指定されたセキュリティ情報を設定します。

**FwpmSubLayerSetSecurityInfoByKey0** 関数は、サブレイヤーのセキュリティ記述子に指定されたセキュリティ情報を設定します。

### 構文

```cpp
DWORD FwpmSubLayerSetSecurityInfoByKey0(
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

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] key`

型: **const GUID\***

サブレイヤーの一意識別子。 これは、アプリケーションが [FwpmSubLayerAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsublayeradd0) を呼び出したときに指定された GUID と同じである必要があります。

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

*キー* パラメーターが **NULL** の場合、または **NULL** GUID の場合、この関数はサブレイヤー コンテナーのセキュリティ情報を管理します。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、対応するオブジェクトが同じセッション中に追加された場合、動的セッション内で呼び出すことができます。 この関数が別の動的セッション中に追加されたオブジェクトに対して呼び出されると、 **FWP\_E\_WRONG\_SESSION**で失敗します。 動的セッション中に追加されなかったオブジェクトに対してこの関数が呼び出されると、 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。

この関数は、標準の Win32 [SetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-setsecurityinfo) 関数と同様に動作します。 呼び出し元には **、SetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmSubLayerSetSecurityInfoByKey0** は、FwpmSubLayerSetSecurityInfoByKey の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayersubscribechanges0"} -->
## FwpmSubLayerSubscribeChanges0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayersubscribechanges0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 特定のサブレイヤーの変更に関する通知の配信を要求するために使用されます。

**FwpmSubLayerSubscribeChanges0** 関数は、特定のサブレイヤーの変更に関する通知の配信を要求するために使用されます。

### 構文

```cpp
DWORD FwpmSubLayerSubscribeChanges0(
  [in]           HANDLE                            engineHandle,
  [in]           const FWPM_SUBLAYER_SUBSCRIPTION0 *subscription,
  [in]           FWPM_SUBLAYER_CHANGE_CALLBACK0    callback,
  [in, optional] void                              *context,
  [out]          HANDLE                            *changeHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] subscription`

種類: [FWPM_SUBLAYER_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_subscription0)\*

配信する通知。

`[in] callback`

種類: **[FWPM_SUBLAYER_CHANGE_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-fwpm_sublayer_change_callback0)**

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

### 解説

サブスクライバーは、サブスクライブに使用されたのと同じセッション ハンドルで行われた変更に関する通知を受け取りません。 これは、サブスクライバーは自分で行った変更を既に把握しているため、他のユーザーが行った変更のみを表示する必要があるためです。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) サブレイヤーのコンテナーにFWPM\_ACTRL\_SUBSCRIBEアクセスし、サブレイヤーへのアクセス **をFWPM\_ACTRL\_READ** する必要があります。 サブスクライバーは **、FWPM\_ACTRL\_READアクセス** 権を持つサブレイヤーについてのみ通知を受け取ります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmSubLayerSubscribeChanges0** は、FwpmSubLayerSubscribeChanges の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayersubscriptionsget0"} -->
## FwpmSubLayerSubscriptionsGet0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayersubscriptionsget0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 現在のすべてのサブレイヤー変更通知サブスクリプションの配列を取得します。

**FwpmSubLayerSubscriptionsGet0** 関数は、現在のすべてのサブレイヤー変更通知サブスクリプションの配列を取得します。

### 構文

```cpp
DWORD FwpmSubLayerSubscriptionsGet0(
  [in]  HANDLE                      engineHandle,
  [out] FWPM_SUBLAYER_SUBSCRIPTION0 ***entries,
  [out] UINT32                      *numEntries
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[out] entries`

種類: [FWPM_SUBLAYER_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_sublayer_subscription0)\*\*\*

現在のサブレイヤー変更通知サブスクリプション。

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

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) サブレイヤーのコンテナーにFWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmSubLayerSubscriptionsGet0** は、FwpmSubLayerSubscriptionsGet の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayerunsubscribechanges0"} -->
## FwpmSubLayerUnsubscribeChanges0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsublayerunsubscribechanges0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: サブレイヤー変更サブスクリプションをキャンセルし、変更通知の受信を停止するために使用されます。

**FwpmSubLayerUnsubscribeChanges0** 関数を使用して、サブレイヤーの変更サブスクリプションをキャンセルし、変更通知の受信を停止します。

### 構文

```cpp
DWORD FwpmSubLayerUnsubscribeChanges0(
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

サブスクライブされた変更通知のハンドル。 これは、 [FwpmSubLayerSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsublayersubscribechanges0) の呼び出しから返されるハンドルです。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

コールバックが現在呼び出されている場合、この関数は完了するまで戻りません。 したがって、この関数を呼び出すときは、コールバックがデッドロックを受け取ろうとする可能性のあるロックを保持しないでください。

セッションを閉じる前にサブスクリプションを解除する必要はありません。サブスクライブ セッションが終了すると、すべてのサブスクリプションが自動的に取り消されます。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

**FwpmSubLayerUnsubscribeChanges0** は、FwpmSubLayerUnsubscribeChanges の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsystemportsget0"} -->
## FwpmSystemPortsGet0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsystemportsget0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: すべてのシステム ポートの種類の配列を取得します。

**FwpmSystemPortsGet0** 関数は、すべてのシステム ポートの種類の配列を取得します。

### 構文

```cpp
DWORD FwpmSystemPortsGet0(
  [in, optional] HANDLE             engineHandle,
  [out]          FWPM_SYSTEM_PORTS0 **sysPorts
);
```

### パラメーター

`[in, optional] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションの省略可能なハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[out] sysPorts`

種類: [FWPM_SYSTEM_PORTS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmtypes/ns-fwpmtypes-fwpm_system_ports0)\*\*

システム ポートの種類の配列。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

返される配列 (ただし、配列内の個々のエントリではない) は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しを通じて解放する必要があります。

**FwpmSystemPortsGet0** は、FwpmSystemPortsGet の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsystemportssubscribe0"} -->
## FwpmSystemPortsSubscribe0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsystemportssubscribe0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 特定のシステム ポートに関する通知の配信を要求するために使用されます。

**FwpmSystemPortsSubscribe0** 関数は、特定のシステム ポートに関する通知の配信を要求するために使用されます。

### 構文

```cpp
DWORD FwpmSystemPortsSubscribe0(
  [in, optional] HANDLE                      engineHandle,
                 void                        *reserved,
  [in]           FWPM_SYSTEM_PORTS_CALLBACK0 callback,
  [in, optional] void                        *context,
  [out]          HANDLE                      *sysPortsHandle
);
```

### パラメーター

`[in, optional] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`reserved`

型: **void\***

予約済み。

`[in] callback`

種類: **[FWPM_SYSTEM_PORTS_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-fwpm_system_ports_callback0)**

通知を配信する準備ができたときに呼び出される関数ポインター。

`[in, optional] context`

型: **void\***

省略可能なコンテキスト ポインター。 このポインターは、システム ポートの詳細と共に *コールバック* 関数に渡されます。

`[out] sysPortsHandle`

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

**FwpmSystemPortsSubscribe0** は、FwpmSystemPortsSubscribe の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmsystemportsunsubscribe0"} -->
## FwpmSystemPortsUnsubscribe0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmsystemportsunsubscribe0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: システム ポート サブスクリプションをキャンセルし、通知の受信を停止するために使用されます。

**FwpmSystemPortsUnsubscribe0** 関数は、システム ポート サブスクリプションをキャンセルし、通知の受信を停止するために使用されます。

### 構文

```cpp
DWORD FwpmSystemPortsUnsubscribe0(
  [in, optional] HANDLE engineHandle,
  [in, out]      HANDLE sysPortsHandle
);
```

### パラメーター

`[in, optional] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, out] sysPortsHandle`

型: **HANDLE**

サブスクライブされたシステム ポート通知のハンドル。 これは、 [FwpmSystemPortsSubscribe0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmsystemportssubscribe0) の呼び出しから返されるハンドルです。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

無効なオブジェクト ハンドルを使用してサブスクリプションを解除すると、戻り値は ERROR\_SUCCESS になりますが、実際のサブスクリプションは、有効なパラメーターを使用してサブスクライブ解除 API が呼び出されるまで保持されます。

コールバックが現在呼び出されている場合、この関数は完了するまで戻りません。 したがって、この関数を呼び出すときは、コールバックがデッドロックを受け取ろうとする可能性のあるロックを保持しないでください。

セッションを閉じる前にサブスクリプションを解除する必要はありません。サブスクライブ セッションが終了すると、すべてのサブスクリプションが自動的に取り消されます。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

**FwpmSystemPortsUnsubscribe0** は、FwpmSystemPortsUnsubscribe の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmtransactionabort0"} -->
## FwpmTransactionAbort0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmtransactionabort0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 現在のセッション内の現在のトランザクションを中止およびロールバックします。

**FwpmTransactionAbort0** 関数を使用すると、現在のセッション内の現在のトランザクションが中止およびロールバックされます。

### 構文

```cpp
DWORD FwpmTransactionAbort0(
  [in] HANDLE engineHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | トランザクションは中止されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

この関数は、トランザクション内からのみ呼び出すことができます。 それ以外の場合は、 **FWP\_E\_NO\_TXN\_IN\_PROGRESS**で失敗します。

**FwpmTransactionAbort0** は、FwpmTransactionAbort の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmtransactionbegin0"} -->
## FwpmTransactionBegin0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmtransactionbegin0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 現在のセッション内で明示的なトランザクションを開始します。

**FwpmTransactionBegin0** 関数は、現在のセッション内で明示的なトランザクションを開始します。

### 構文

```cpp
DWORD FwpmTransactionBegin0(
  [in] HANDLE engineHandle,
  [in] UINT32 flags
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] flags`

種類: **UINT32**

指定できる値

| トランザクション フラグ | 意味 |
| --- | --- |
| - 0 | 読み取り/書き込みトランザクションを開始します。 |
| - **FWPM\_TXN\_READ\_ONLY** | 読み取り専用トランザクションを開始します。 |

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | トランザクションが正常に開始されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

読み取り専用トランザクションの場合、呼び出し元 [は](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) フィルター エンジンFWPM\_ACTRL\_BEGIN\_READ\_TXNアクセスする必要があります。 読み取り/書き込みトランザクションの場合、呼び出し元はフィルター **エンジンFWPM\_ACTRL\_BEGIN\_WRITE\_TXNアクセス** する必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**FwpmTransactionBegin0** は、FwpmTransactionBegin の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

##### 例

次の C++ の例は、 [FWP トランザクションで FwpmFilterAdd0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfilteradd0) 関数をラップする方法を示しています。

```cpp
#include <windows.h>
#include <fwpmu.h>
#include <stdio.h>

#pragma comment(lib, "Fwpuclnt.lib")

void main()
{
    HANDLE engineHandle = NULL; 

    FWPM_FILTER0      fwpFilter;

    RtlZeroMemory(&fwpFilter, sizeof(FWPM_FILTER0));
    fwpFilter.layerKey = FWPM_LAYER_ALE_AUTH_RECV_ACCEPT_V4;
    fwpFilter.action.type = FWP_ACTION_BLOCK;
    fwpFilter.weight.type = FWP_EMPTY;
    fwpFilter.numFilterConditions = 0;

    DWORD  result = ERROR_SUCCESS; 
    DWORD fwpTxStatus = ERROR_SUCCESS;

    printf("Opening filter engine.\n");
    result = FwpmEngineOpen0(NULL, RPC_C_AUTHN_WINNT, NULL, NULL, &engineHandle);
      if (result != ERROR_SUCCESS)
      {            
        printf("FwpmEngineOpen0 failed (%d).\n", result);
        return;
    }
             
      printf("Adding filter to permit traffic for Application 1.\n");
      fwpTxStatus = FwpmTransactionBegin0(engineHandle, NULL);
      if (fwpTxStatus != ERROR_SUCCESS)
      {            
        printf("FwpmTransactionBegin0 failed (%d).\n", fwpTxStatus);
        return;
    }

    result = FwpmFilterAdd0(engineHandle, &fwpFilter, NULL, NULL);
      if (result != ERROR_SUCCESS)
      {            
        printf("FwpmFilterAdd0 failed (%d).\n", result);
        return;
    }

    result = FwpmTransactionCommit0(engineHandle);
    if (result != ERROR_SUCCESS)
    {            
        printf("FwpmTransactionCommit0 failed (%d).\n", result);
        return;
    }
    else
    {
        printf("Filter transaction (adding a filter) committed successfully.\n");
    }

    return;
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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmtransactioncommit0"} -->
## FwpmTransactionCommit0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmtransactioncommit0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 現在のセッション内の現在のトランザクションをコミットします。

**FwpmTransactionCommit0** 関数は、現在のセッション内の現在のトランザクションをコミットします。

### 構文

```cpp
DWORD FwpmTransactionCommit0(
  [in] HANDLE engineHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | トランザクションが正常にコミットされました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

この関数は、トランザクション内からのみ呼び出すことができます。 それ以外の場合は、 **FWP\_E\_NO\_TXN\_IN\_PROGRESS**で失敗します。

**FwpmTransactionCommit0** は、FwpmTransactionCommit の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmvswitcheventsgetsecurityinfo0"} -->
## FwpmvSwitchEventsGetSecurityInfo0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmvswitcheventsgetsecurityinfo0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: vSwitch イベントのセキュリティ記述子のコピーを取得します。

**FwpmvSwitchEventsGetSecurityInfo0** 関数は、vSwitch イベントのセキュリティ記述子のコピーを取得します。

### 構文

```cpp
DWORD FwpmvSwitchEventsGetSecurityInfo0(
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

**FwpmvSwitchEventsGetSecurityInfo0** は、FwpmvSwitchEventsGetSecurityInfo の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmvswitcheventssetsecurityinfo0"} -->
## FwpmvSwitchEventsSetSecurityInfo0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmvswitcheventssetsecurityinfo0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: vSwitch イベントのセキュリティ記述子に指定されたセキュリティ情報を設定します。

**FwpmvSwitchEventsSetSecurityInfo0** 関数は、vSwitch イベントのセキュリティ記述子に指定されたセキュリティ情報を設定します。

### 構文

```cpp
DWORD FwpmvSwitchEventsSetSecurityInfo0(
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
| - **ERROR\_SUCCESS**<br>- 0 | セキュリティ情報が正常に設定されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、動的セッション内から呼び出すことはできません。 **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。 セッションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、標準の Win32 [SetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-setsecurityinfo) 関数と同様に動作します。 呼び出し元には **、SetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**FwpmvSwitchEventsSetSecurityInfo0** は、FwpmvSwitchEventsSetSecurityInfo の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmvswitcheventsubscribe0"} -->
## FwpmvSwitchEventSubscribe0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmvswitcheventsubscribe0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 特定の vSwitch イベントに関する通知の配信を要求するために使用されます。

**FwpmvSwitchEventSubscribe0** 関数は、特定の vSwitch イベントに関する通知の配信を要求するために使用されます。

### 構文

```cpp
DWORD FwpmvSwitchEventSubscribe0(
  [in]           HANDLE                                 engineHandle,
  [in]           const FWPM_VSWITCH_EVENT_SUBSCRIPTION0 *subscription,
  [in]           FWPM_VSWITCH_EVENT_CALLBACK0           callback,
  [in, optional] void                                   *context,
  [out]          HANDLE                                 *subscriptionHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] subscription`

型: **const [FWPM_VSWITCH_EVENT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_vswitch_event_subscription0)\***

配信される通知。

`[in] callback`

種類: **[FWPM_VSWITCH_EVENT_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-fwpm_vswitch_event_callback0)**

通知を配信する準備ができたときに呼び出される関数ポインター。

`[in, optional] context`

型: **void\***

省略可能なコンテキスト ポインター。 このポインターは、イベントの詳細と共に *コールバック* 関数に渡されます。

`[out] subscriptionHandle`

種類: **HANDLE\***

新しく作成されたサブスクリプションを処理します。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) 仮想スイッチ イベントのコンテナーにFWPM\_ACTRL\_SUBSCRIBEアクセスする必要があります。

**FwpmvSwitchEventSubscribe0** は、FwpmvSwitchEventSubscribe の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-fwpmvswitcheventunsubscribe0"} -->
## FwpmvSwitchEventUnsubscribe0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-fwpmvswitcheventunsubscribe0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: vSwitch イベント サブスクリプションをキャンセルし、通知の受信を停止するために使用されます。

**FwpmvSwitchEventUnsubscribe0** 関数は、vSwitch イベント サブスクリプションをキャンセルし、通知の受信を停止するために使用されます。

### 構文

```cpp
DWORD FwpmvSwitchEventUnsubscribe0(
  [in]      HANDLE engineHandle,
  [in, out] HANDLE subscriptionHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, out] subscriptionHandle`

型: **HANDLE**

サブスクライブされたイベント通知のハンドル。 これは、 [FwpmvSwitchEventSubscribe0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmvswitcheventsubscribe0) の呼び出しから返されるハンドルです。

これは **NULL** である可能性があります。この場合、関数は無効になります。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | サブスクリプションが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

コールバックが現在呼び出されている場合、この関数は完了するまで戻りません。 したがって、この関数を呼び出すときは、コールバックがデッドロックを受け取ろうとする可能性のあるロックを保持しないでください。

セッションを閉じる前にサブスクリプションを解除する必要はありません。サブスクライブ セッションが終了すると、すべてのサブスクリプションが自動的に取り消されます。

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

**FwpmvSwitchEventUnsubscribe0** は、FwpmvSwitchEventUnsubscribe の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ikeextgetstatistics0"} -->
## IkeextGetStatistics0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextgetstatistics0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: インターネット キー交換 (IKE) と認証済みインターネット プロトコル (AuthIP) の統計情報を取得します。 (IkeextGetStatistics0)

**IkeextGetStatistics0** 関数は、インターネット キー交換 (IKE) と認証済みインターネット プロトコル (AuthIP) の統計情報を取得します。
**メモ** **IkeextGetStatistics0** は、Windows Vista で使用される IkeextGetStatistics の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 以降では、 [IkeextGetStatistics1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextgetstatistics1) を使用できます。
### 構文

```cpp
DWORD IkeextGetStatistics0(
  [in]  HANDLE             engineHandle,
  [out] IKEEXT_STATISTICS0 *ikeextStatistics
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

[FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) の以前の呼び出しによって生成されたフィルター エンジンへの開いているセッションを処理します。

`[out] ikeextStatistics`

種類: [IKEEXT_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_statistics0)\*

IKE/AuthIP 統計organizationの最上位オブジェクト。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 情報が正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IKE/AuthIP セキュリティ アソシエーション データベースにFWPM\_ACTRL\_READ\_STATSアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ikeextgetstatistics1"} -->
## IkeextGetStatistics1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextgetstatistics1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: インターネット キー交換 (IKE) と認証済みインターネット プロトコル (AuthIP) の統計情報を取得します。 (IkeextGetStatistics1)

**IkeextGetStatistics1** 関数は、インターネット キー交換 (IKE) と認証済みインターネット プロトコル (AuthIP) の統計情報を取得します。
**メモ** **IkeextGetStatistics1** は、Windows 7 以降で使用される IkeextGetStatistics の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows Vista の場合、 [IkeextGetStatistics0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextgetstatistics0) を使用できます。
### 構文

```cpp
DWORD IkeextGetStatistics1(
  [in]  HANDLE             engineHandle,
  [out] IKEEXT_STATISTICS1 *ikeextStatistics
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

[FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) の以前の呼び出しによって生成されたフィルター エンジンへの開いているセッションを処理します。

`[out] ikeextStatistics`

種類: [IKEEXT_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_statistics1)\*

IKE/AuthIP 統計organizationの最上位オブジェクト。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 情報が正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IKE/AuthIP セキュリティ 関連付けデータベースにFWPM\_ACTRL\_READ\_STATSアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ikeextsacreateenumhandle0"} -->
## IkeextSaCreateEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsacreateenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: インターネット キー交換 (IKE) オブジェクトと Authenticated Internet Protocol (AuthIP) セキュリティ アソシエーション (SA) オブジェクトのセットを列挙するために使用されるハンドルを作成します。

**IkeextSaCreateEnumHandle0** 関数は、一連のインターネット キー交換 (IKE) オブジェクトと Authenticated Internet Protocol (AuthIP) セキュリティ アソシエーション (SA) オブジェクトを列挙するために使用されるハンドルを作成します。

### 構文

```cpp
DWORD IkeextSaCreateEnumHandle0(
  [in]           HANDLE                         engineHandle,
  [in, optional] const IKEEXT_SA_ENUM_TEMPLATE0 *enumTemplate,
  [out]          HANDLE                         *enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

[FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) の以前の呼び出しによって生成されたフィルター エンジンへの開いているセッションを処理します。

`[in, optional] enumTemplate`

種類: [IKEEXT_SA_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_sa_enum_template0)\*

列挙を選択的に制限するためのテンプレート。

`[out] enumHandle`

種類: **HANDLE\***

**HANDLE** 変数のアドレス。 関数の戻り値には、新しく作成された列挙体のハンドルが含まれます。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙が正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*enumTemplate* が **NULL の**場合、すべての IKE/AuthIP SA オブジェクトが返されます。

呼び出し元は、返されたハンドルを解放するために [IkeextSaDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsadestroyenumhandle0) を呼び出す必要があります。

呼び**出し元**には[、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers)IKE/AuthIP セキュリティ アソシエーション データベースへのFWPM\_ACTRL\_ENUMとFWPM\_ACTRL\_READアクセス権が必要です。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**IkeextSaCreateEnumHandle0** は、IkeextSaCreateEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ikeextsadbgetsecurityinfo0"} -->
## IkeextSaDbGetSecurityInfo0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsadbgetsecurityinfo0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IkeextSaDbGetSecurityInfo0 関数は、セキュリティ関連付け (SA) データベースのセキュリティ記述子のコピーを取得します。

**IkeextSaDbGetSecurityInfo0** 関数は、セキュリティ関連付け (SA) データベースのセキュリティ記述子のコピーを取得します。

### 構文

```cpp
DWORD IkeextSaDbGetSecurityInfo0(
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

[FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) の以前の呼び出しによって生成されたフィルター エンジンへの開いているセッションを処理します。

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

返される *securityDescriptor* パラメーターは [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しを通じて解放する必要があります。 他の 4 つの (省略可能) 返されるパラメーターは、 *securityDescriptor* パラメーター内のアドレスを指しているため、解放しないでください。

この関数は、標準の Win32 [GetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-getsecurityinfo) 関数と同様に動作します。 呼び出し元には、 **GetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**IkeextSaDbGetSecurityInfo0** は、IkeextSaDbGetSecurityInfo の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ikeextsadbsetsecurityinfo0"} -->
## IkeextSaDbSetSecurityInfo0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsadbsetsecurityinfo0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IkeextSaDbSetSecurityInfo0 関数は、IKE/AuthIP セキュリティ関連付けデータベースのセキュリティ記述子に指定されたセキュリティ情報を設定します。

**IkeextSaDbSetSecurityInfo0** 関数は、IKE/AuthIP セキュリティ関連付けデータベースのセキュリティ記述子に指定されたセキュリティ情報を設定します。

### 構文

```cpp
DWORD IkeextSaDbSetSecurityInfo0(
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

[FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) の以前の呼び出しによって生成されたフィルター エンジンへの開いているセッションを処理します。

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
| - **ERROR\_SUCCESS**<br>- 0 | セキュリティ情報が正常に設定されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

この関数は、標準の Win32 [SetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-setsecurityinfo) 関数と同様に動作します。 呼び出し元には **、SetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**IkeextSaDbSetSecurityInfo0** は、IkeextSaDbSetSecurityInfo の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ikeextsadeletebyid0"} -->
## IkeextSaDeleteById0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsadeletebyid0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IkeextSaDeleteById0 関数は、データベースからセキュリティ アソシエーション (SA) を削除します。

**IkeextSaDeleteById0** 関数は、データベースからセキュリティ アソシエーション (SA) を削除します。

### 構文

```cpp
DWORD IkeextSaDeleteById0(
  [in] HANDLE engineHandle,
  [in] UINT64 id
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

[FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) の以前の呼び出しによって生成されたフィルター エンジンへの開いているセッションを処理します。

`[in] id`

種類: **UINT64**

SA 識別子。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | SA が正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

**IkeextSaDeleteById0** は、IkeextSaDeleteById の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ikeextsadestroyenumhandle0"} -->
## IkeextSaDestroyEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsadestroyenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IkeextSaCreateEnumHandle0 によって返されるハンドルを解放します。

**IkeextSaDestroyEnumHandle0** 関数は[、IkeextSaCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsacreateenumhandle0) によって返されるハンドルを解放します。

### 構文

```cpp
DWORD IkeextSaDestroyEnumHandle0(
  [in] HANDLE engineHandle,
  [in] HANDLE enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

[FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) の以前の呼び出しによって生成されたフィルター エンジンへの開いているセッションを処理します。

`[in] enumHandle`

型: **HANDLE**

破棄する列挙体のハンドル。 以前は [、IkeextSaCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsacreateenumhandle0) の呼び出しによって作成されました。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙が正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

**IkeextSaDestroyEnumHandle0** は、IkeextSaDestroyEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ikeextsaenum0"} -->
## IkeextSaEnum0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsaenum0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IKE/AuthIP セキュリティ アソシエーション (SA) 列挙子から結果の次のページを返します。 (IkeextSaEnum0)

**IkeextSaEnum0** 関数は、IKE/AuthIP セキュリティ アソシエーション (SA) 列挙子から結果の次のページを返します。
**注** **IkeextSaEnum0** は、Windows Vista で使用される IkeextSaEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合、 [IkeextSaEnum1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsaenum1) を使用できます。 Windows 8では、[IkeextSaEnum2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsaenum2) を使用できます。
### 構文

```cpp
DWORD IkeextSaEnum0(
  [in]  HANDLE             engineHandle,
  [in]  HANDLE             enumHandle,
  [in]  UINT32             numEntriesRequested,
  [out] IKEEXT_SA_DETAILS0 ***entries,
  [out] UINT32             *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

IKE/AuthIP SA 列挙体のハンドル。 列挙ハンドルを取得するには、 [IkeextSaCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsacreateenumhandle0) を呼び出します。

`[in] numEntriesRequested`

型: **UINT32**

要求された列挙エントリの数。

`[out] entries`

種類: [IKEEXT_SA_DETAILS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_sa_details0)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

種類: **UINT32\***

返される列挙エントリの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | CA が正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙は使い果たされます。

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって、返されるエントリの配列 (個々のエントリ自体ではない) を解放する必要があります。

同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目に続く項目の次のセットが返されます。

**IkeextSaEnum0 は**、列挙ハンドルが作成された時点で取得された CA のスナップショットで動作します。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ikeextsaenum1"} -->
## IkeextSaEnum1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsaenum1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IKE/AuthIP セキュリティ 関連付け (SA) 列挙子から結果の次のページを返します。 (IkeextSaEnum1)

**IkeextSaEnum1** 関数は、IKE/AuthIP セキュリティ 関連付け (SA) 列挙子から結果の次のページを返します。
**メモ** **IkeextSaEnum1** は、Windows 7 で使用される IkeextSaEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 8では、[IkeextSaEnum2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsaenum2) を使用できます。 Windows Vista の場合、 [IkeextSaEnum0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsaenum0) を使用できます。
### 構文

```cpp
DWORD IkeextSaEnum1(
  [in]  HANDLE             engineHandle,
  [in]  HANDLE             enumHandle,
  [in]  UINT32             numEntriesRequested,
  [out] IKEEXT_SA_DETAILS1 ***entries,
  [out] UINT32             *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

IKE/AuthIP SA 列挙のハンドル。 [IkeextSaCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsacreateenumhandle0) を呼び出して列挙ハンドルを取得します。

`[in] numEntriesRequested`

種類: **UINT32**

要求された列挙エントリの数。

`[out] entries`

種類: [IKEEXT_SA_DETAILS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_sa_details1)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

型: **UINT32\***

返される列挙エントリの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | CA が正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙体は使い果たされます。

返されるエントリの配列 (個々のエントリ自体ではなく) は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって解放する必要があります。

同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目に続く項目の次のセットが返されます。

**IkeextSaEnum1** は、列挙ハンドルの作成時に取得された CA のスナップショットに対して機能します。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ikeextsaenum2"} -->
## IkeextSaEnum2 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsaenum2
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IKE/AuthIP セキュリティ アソシエーション (SA) 列挙子から結果の次のページを返します。 (IkeextSaEnum2)

**IkeextSaEnum2** 関数は、IKE/AuthIP セキュリティ アソシエーション (SA) 列挙子から結果の次のページを返します。
**注** **IkeextSaEnum2** は、Windows 8 で使用される IkeextSaEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合、 [IkeextSaEnum1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsaenum1) を使用できます。 Windows Vista の場合、 [IkeextSaEnum0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsaenum0) を使用できます。
### 構文

```cpp
DWORD IkeextSaEnum2(
  [in]  HANDLE             engineHandle,
  [in]  HANDLE             enumHandle,
  [in]  UINT32             numEntriesRequested,
  [out] IKEEXT_SA_DETAILS2 ***entries,
  [out] UINT32             *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

IKE/AuthIP SA 列挙体のハンドル。 列挙ハンドルを取得するには、 [IkeextSaCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsacreateenumhandle0) を呼び出します。

`[in] numEntriesRequested`

型: **UINT32**

要求された列挙エントリの数。

`[out] entries`

種類: [IKEEXT_SA_DETAILS2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_sa_details2)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

種類: **UINT32\***

返される列挙エントリの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | CA が正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙は使い果たされます。

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって、返されるエントリの配列 (個々のエントリ自体ではない) を解放する必要があります。

同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目に続く項目の次のセットが返されます。

**IkeextSaEnum2** は、列挙ハンドルが作成された時点で取得された CA のスナップショットで動作します。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ikeextsagetbyid0"} -->
## IkeextSaGetById0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsagetbyid0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: データベースから IKE/AuthIP セキュリティ アソシエーション (SA) を取得します。 (IkeextSaGetById0)

**IkeextSaGetById0** 関数は、データベースから IKE/AuthIP セキュリティ アソシエーション (SA) を取得します。
**メモ** **IkeextSaGetById0** は、Windows Vista で使用される IkeextSaGetById の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 では、 [IkeextSaGetById1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsagetbyid1) を使用できます。 Windows 8では、[IkeextSaGetById2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsagetbyid2) を使用できます。
### 構文

```cpp
DWORD IkeextSaGetById0(
  [in]  HANDLE             engineHandle,
  [in]  UINT64             id,
  [out] IKEEXT_SA_DETAILS0 **sa
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

種類: **UINT64**

SA 識別子。

`[out] sa`

種類: [IKEEXT_SA_DETAILS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_sa_details0)\*\*

SA の詳細のアドレス。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | SA が正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は[、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって *sa* を解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IKE/AuthIP セキュリティ 関連付けデータベースにFWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ikeextsagetbyid1"} -->
## IkeextSaGetById1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsagetbyid1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: データベースから IKE/AuthIP セキュリティ アソシエーション (SA) を取得します。 (IkeextSaGetById1)

**IkeextSaGetById1** 関数は、データベースから IKE/AuthIP セキュリティ アソシエーション (SA) を取得します。
**メモ** **IkeextSaGetById1** は、Windows 7 で使用される IkeextSaGetById の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 8では、[IkeextSaGetById2](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsagetbyid2) を使用できます。 Windows Vista の場合、 [IkeextSaGetById0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsagetbyid0) を使用できます。
### 構文

```cpp
DWORD IkeextSaGetById1(
  [in]           HANDLE             engineHandle,
  [in]           UINT64             id,
  [in, optional] GUID               *saLookupContext,
  [out]          IKEEXT_SA_DETAILS1 **sa
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

型: **UINT64**

SA 識別子。

`[in, optional] saLookupContext`

型: **GUID\***

SA からその SA を経由するデータ接続に伝達される SA 参照コンテキストへのオプションのポインター。 これは、Winsock API [WSAQuerySocketSecurity](https://learn.microsoft.com/ja-jp/windows/desktop/api/ws2tcpip/nf-ws2tcpip-wsaquerysocketsecurity) 関数を使用してソケット セキュリティ プロパティを照会する任意のアプリケーションで使用でき、アプリケーションが接続の詳細な IPsec 認証情報を取得できるようにします。

`[out] sa`

種類: [IKEEXT_SA_DETAILS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_sa_details1)\*\*

SA の詳細のアドレス。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | SA が正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は[、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって *sa* を解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IKE/AuthIP セキュリティ 関連付けデータベースにFWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ikeextsagetbyid2"} -->
## IkeextSaGetById2 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ikeextsagetbyid2
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: データベースから IKE/AuthIP セキュリティ アソシエーション (SA) を取得します。 (IkeextSaGetById2)

**IkeextSaGetById2** 関数は、データベースから IKE/AuthIP セキュリティ アソシエーション (SA) を取得します。
**メモ** **IkeextSaGetById2** は、Windows 8で使用される IkeextSaGetById の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 の場合、 [IkeextSaGetById1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsagetbyid1) を使用できます。 Windows Vista の場合、 [IkeextSaGetById0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ikeextsagetbyid0) を使用できます。
### 構文

```cpp
DWORD IkeextSaGetById2(
  [in]           HANDLE             engineHandle,
  [in]           UINT64             id,
  [in, optional] GUID               *saLookupContext,
  [out]          IKEEXT_SA_DETAILS2 **sa
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

型: **UINT64**

SA 識別子。

`[in, optional] saLookupContext`

型: **GUID\***

SA からその SA を経由するデータ接続に伝達される SA 参照コンテキストへのオプションのポインター。 これは、Winsock API [WSAQuerySocketSecurity](https://learn.microsoft.com/ja-jp/windows/desktop/api/ws2tcpip/nf-ws2tcpip-wsaquerysocketsecurity) 関数を使用してソケット セキュリティ プロパティを照会する任意のアプリケーションで使用でき、アプリケーションが接続の詳細な IPsec 認証情報を取得できるようにします。

`[out] sa`

種類: [IKEEXT_SA_DETAILS2](https://learn.microsoft.com/ja-jp/windows/desktop/api/iketypes/ns-iketypes-ikeext_sa_details2)\*\*

SA の詳細のアドレス。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | SA が正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は[、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって *sa* を解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IKE/AuthIP セキュリティ 関連付けデータベースにFWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecdospgetsecurityinfo0"} -->
## IPsecDospGetSecurityInfo0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecdospgetsecurityinfo0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec DoS Protection データベースのセキュリティ記述子のコピーを取得します。

**IPsecDospGetSecurityInfo0** 関数は、IPsec DoS Protection データベースのセキュリティ記述子のコピーを取得します。

### 構文

```cpp
DWORD IPsecDospGetSecurityInfo0(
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

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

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

返される *securityDescriptor* パラメーターは [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しを通じて解放する必要があります。 他の 4 つの (省略可能) 返されるパラメーターは、 *securityDescriptor* パラメーター内のアドレスを指しているため、解放することはできません。

この関数は、標準の Win32 [GetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-getsecurityinfo) 関数と同様に動作します。 呼び出し元には **、GetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**IPsecDospGetSecurityInfo0** は、IPsecDospGetSecurityInfo の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecdospgetstatistics0"} -->
## IPsecDospGetStatistics0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecdospgetstatistics0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsecDospGetStatistics0 関数は、インターネット プロトコル セキュリティ (IPsec) DoS Protection 統計を取得します。

**IPsecDospGetStatistics0** 関数は、インターネット プロトコル セキュリティ (IPsec) DoS Protection 統計を取得します。

### 構文

```cpp
DWORD IPsecDospGetStatistics0(
  [in]  HANDLE                 engineHandle,
  [out] IPSEC_DOSP_STATISTICS0 *idpStatistics
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[out] idpStatistics`

種類: [IPSEC_DOSP_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_dosp_statistics0)\*

IPsec DoS Protection 統計organizationの最上位オブジェクト。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec DoS Protection の統計情報が正常に返されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IPsec DoS Protection コンポーネントFWPM\_ACTRL\_READ\_STATSアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**IPsecDospGetStatistics0** は、IPsecDospGetStatistics の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecdospsetsecurityinfo0"} -->
## IPsecDospSetSecurityInfo0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecdospsetsecurityinfo0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsecDospSetSecurityInfo0 関数は、IPsec DoS Protection データベースのセキュリティ記述子に指定されたセキュリティ情報を設定します。

**IPsecDospSetSecurityInfo0** 関数は、IPsec DoS Protection データベースのセキュリティ記述子に指定されたセキュリティ情報を設定します。

### 構文

```cpp
DWORD IPsecDospSetSecurityInfo0(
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

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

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

この関数は、標準の Win32 [SetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-setsecurityinfo) 関数と同様に動作します。 呼び出し元には **、SetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**IPsecDospSetSecurityInfo0** は、IPsecDospSetSecurityInfo の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecdospstatecreateenumhandle0"} -->
## IPsecDospStateCreateEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecdospstatecreateenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec DoS Protection オブジェクトのセットを列挙するために使用するハンドルを作成します。

**IPsecDospStateCreateEnumHandle0** 関数は、IPsec DoS Protection オブジェクトのセットを列挙するために使用されるハンドルを作成します。

### 構文

```cpp
DWORD IPsecDospStateCreateEnumHandle0(
  [in]           HANDLE                                engineHandle,
  [in, optional] const IPSEC_DOSP_STATE_ENUM_TEMPLATE0 *enumTemplate,
  [out]          HANDLE                                *enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] enumTemplate`

型: **const [IPSEC_DOSP_STATE_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_dosp_state_enum_template0)\***

列挙を選択的に制限するためのテンプレート。

`[out] enumHandle`

種類: **HANDLE\***

**HANDLE** 変数のアドレス。 関数の戻り値には、新しく作成された列挙のハンドルが含まれます。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙が正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*enumTemplate* が **NULL の**場合、すべての IPsec DoS Protection オブジェクトが返されます。

呼び出し元は、返されるハンドルを解放するために [IPsecDospStateDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecdospstatedestroyenumhandle0) を呼び出す必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IPsec DoS Protection コンポーネントFWPM\_ACTRL\_READ\_STATSアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**IPsecDospStateCreateEnumHandle0** は、IPsecDospStateCreateEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecdospstatedestroyenumhandle0"} -->
## IPsecDospStateDestroyEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecdospstatedestroyenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsecDospStateCreateEnumHandle0 によって返されるハンドルを解放します。

**IPsecDospStateDestroyEnumHandle0** 関数は、[IPsecDospStateCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecdospstatecreateenumhandle0) によって返されるハンドルを解放します。

### 構文

```cpp
DWORD IPsecDospStateDestroyEnumHandle0(
  [in]      HANDLE engineHandle,
  [in, out] HANDLE enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, out] enumHandle`

型: **HANDLE**

破棄する列挙体のハンドル。 以前に [IPsecDospStateCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecdospstatecreateenumhandle0) の呼び出しによって作成されました。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙が正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

**IPsecDospStateDestroyEnumHandle0** は、IPsecDospStateDestroyEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecdospstateenum0"} -->
## IPsecDospStateEnum0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecdospstateenum0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec DoS Protection 状態列挙子から結果の次のページを返します。 各 IPsec DoS Protection 状態エントリは、IPsec DoS Protection 認証チェックに正常に合格したフローに対応します。

**IPsecDospStateEnum0** 関数は、IPsec DoS Protection 状態列挙子から結果の次のページを返します。 各 IPsec DoS Protection 状態エントリは、IPsec DoS Protection 認証チェックに正常に合格したフローに対応します。

### 構文

```cpp
DWORD IPsecDospStateEnum0(
  [in]  HANDLE            engineHandle,
  [in]  HANDLE            enumHandle,
  [in]  UINT32            numEntriesRequested,
  [out] IPSEC_DOSP_STATE0 ***entries,
  [out] UINT32            *numEntries
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

IPsec DoS Protection 列挙体のハンドル。 列挙ハンドルを取得するには、 [IPsecDospStateCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecdospstatecreateenumhandle0) を呼び出します。

`[in] numEntriesRequested`

型: **UINT32**

要求された列挙エントリの数。

`[out] entries`

種類: [IPSEC_DOSP_STATE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_dosp_state0)\*\*\*

列挙エントリのアドレス。

`[out] numEntries`

種類: **UINT32\***

返される列挙エントリの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 結果が正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

numEntries が *numEntriesRequested* より小さい場合、列挙体は使い果たされます。

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって、返されるエントリの配列 (個々のエントリ自体ではない) を解放する必要があります。

同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目に続く項目の次のセットが返されます。

**IPsecDospStateEnum0** は、IPsecDospStateEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecgetstatistics0"} -->
## IPsecGetStatistics0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecgetstatistics0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: インターネット プロトコル セキュリティ (IPsec) の統計情報を取得します。 (IPsecGetStatistics0)

**IPsecGetStatistics0** 関数は、インターネット プロトコル セキュリティ (IPsec) 統計を取得します。
**注** **IPsecGetStatistics0** は、Windows Vista で使用される IPsecGetStatistics の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 以降では、 [IPsecGetStatistics1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecgetstatistics1) を使用できます。
### 構文

```cpp
DWORD IPsecGetStatistics0(
  [in]  HANDLE            engineHandle,
  [out] IPSEC_STATISTICS0 *ipsecStatistics
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[out] ipsecStatistics`

種類: [IPSEC_STATISTICS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_statistics0)\*

IPsec 統計organizationの最上位オブジェクト。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec 統計が正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IPsec セキュリティ 関連付けデータベースにFWPM\_ACTRL\_READ\_STATSアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecgetstatistics1"} -->
## IPsecGetStatistics1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecgetstatistics1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: インターネット プロトコル セキュリティ (IPsec) の統計情報を取得します。 (IPsecGetStatistics1)

**IPsecGetStatistics1** 関数は、インターネット プロトコル セキュリティ (IPsec) 統計を取得します。
**注** **IPsecGetStatistics1** は、Windows 7 以降で使用される IPsecGetStatistics の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows Vista の場合、 [IPsecGetStatistics0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecgetstatistics0) を使用できます。
### 構文

```cpp
DWORD IPsecGetStatistics1(
  [in]  HANDLE            engineHandle,
  [out] IPSEC_STATISTICS1 *ipsecStatistics
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[out] ipsecStatistics`

種類: [IPSEC_STATISTICS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_statistics1)\*

IPsec 統計organizationの最上位オブジェクト。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec 統計が正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IPsec セキュリティ 関連付けデータベースにFWPM\_ACTRL\_READ\_STATSアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanageraddandregister0"} -->
## IPsecKeyManagerAddAndRegister0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanageraddandregister0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 信頼された中間エージェント (TIA) を IPsec に登録します。

**IPsecKeyManagerAddAndRegister0** 関数は、信頼された中間エージェント (TIA) を IPsec に登録します。

### 構文

```cpp
DWORD IPsecKeyManagerAddAndRegister0(
  [in]  HANDLE                             engineHandle,
  [in]  const IPSEC_KEY_MANAGER0           *keyManager,
  [in]  const IPSEC_KEY_MANAGER_CALLBACKS0 *keyManagerCallbacks,
  [out] HANDLE                             *keyMgmtHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] keyManager`

型: **const [IPSEC_KEY_MANAGER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_key_manager0)\***

IPsec が呼び出すキー管理コールバックのセット。

`[in] keyManagerCallbacks`

型: **const [IPSEC_KEY_MANAGER_CALLBACKS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/ns-fwpmu-ipsec_key_manager_callbacks0)\***

SA ネゴシエーションのさまざまな段階で IPsec によって呼び出される必要があるコールバックのセット。

`[out] keyMgmtHandle`

種類: **HANDLE\***

新しく作成された登録のアドレス。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | TIA が正常に登録されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |
| - **FWP\_E\_ALREADY\_EXISTS**<br>- 0x80320009L | キーをディクテーションするために別の TIA が既に登録されているため、TIA は正常に登録されませんでした。 |
| - **FWP\_E\_INVALID\_INTERVAL**<br>- 0x80320021L | *keyDictationTimeoutHint* が最大許容値 10 秒を超えたため、TIA が正常に登録されませんでした。 |
| - **SEC\_E\_CANNOT\_INSTALL**<br>- 0x80090307L | バイナリ イメージで **IMAGE\_DLLCHARACTERISTICS\_FORCE\_INTEGRITY** プロパティが設定されていないため、TIA が正常に登録されませんでした。 |

### 注釈

**IPSEC\_KEY\_MANAGER\_FLAG\_DICTATE\_KEY** フラグが keyManager に設定されている場合は、**keyManagerCallbacks** の 3 つのコールバック メンバーすべてを指定する必要があります。それ以外の場合は、**keyNotify** コールバックのみを指定する必要があります

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanagergetsecurityinfobykey0"} -->
## IPsecKeyManagerGetSecurityInfoByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanagergetsecurityinfobykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: キー マネージャーへのアクセスを制御するセキュリティ記述子のコピーを取得します。

**IPsecKeyManagerGetSecurityInfoByKey0** 関数は、キー マネージャーへのアクセスを制御するセキュリティ記述子のコピーを取得します。

### 構文

```cpp
DWORD IPsecKeyManagerGetSecurityInfoByKey0(
  [in]            HANDLE               engineHandle,
                  const void           *reserved,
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

フィルター エンジンへの開いているセッションへのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`reserved`

型: **const void\***

予約済み。 NULL に設定する必要があります。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanagersetsecurityinfobykey0"} -->
## IPsecKeyManagerSetSecurityInfoByKey0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanagersetsecurityinfobykey0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: キー マネージャーへのアクセスを制御するセキュリティ記述子に指定されたセキュリティ情報を設定します。

**IPsecKeyManagerSetSecurityInfoByKey0** 関数は、キー マネージャーへのアクセスを制御するセキュリティ記述子に指定されたセキュリティ情報を設定します。

### 構文

```cpp
DWORD IPsecKeyManagerSetSecurityInfoByKey0(
  [in]           HANDLE               engineHandle,
                 const void           *reserved,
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

`reserved`

型: **const void\***

予約済み。 NULL として指定する必要があります。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanagersget0"} -->
## IPsecKeyManagersGet0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanagersget0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 現在の信頼された中間エージェント (TIA) の一覧を返します。

**IPsecKeyManagersGet0** 関数は、現在の信頼された中間エージェント (TIA) の一覧を返します。

### 構文

```cpp
DWORD IPsecKeyManagersGet0(
  [in]  HANDLE             engineHandle,
  [out] IPSEC_KEY_MANAGER0 ***entries,
  [out] UINT32             *numEntries
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[out] entries`

種類: **[IPSEC_KEY_MANAGER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_key_manager0)\*\*\***

現在のすべての TIA。

`[out] numEntries`

種類: **UINT32\***

返されるエントリの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 現在の TICA の一覧が正常に返されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって、返されるエントリの配列 (個々のエントリ自体ではない) を解放する必要があります。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanagerunregisteranddelete0"} -->
## IPsecKeyManagerUnregisterAndDelete0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipseckeymanagerunregisteranddelete0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 以前に IPsec に登録されていた信頼された中間エージェント (TIA) の登録を解除します。

**IPsecKeyManagerUnregisterAndDelete0** 関数は、以前に IPsec に登録されていた信頼された中間エージェント (TIA) の登録を解除します。

### 構文

```cpp
DWORD IPsecKeyManagerUnregisterAndDelete0(
  [in] HANDLE engineHandle,
  [in] HANDLE keyMgmtHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] keyMgmtHandle`

型: **HANDLE**

以前に作成した登録のアドレス。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | TIA は正常に登録解除されました。 |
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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextaddinbound0"} -->
## IPsecSaContextAddInbound0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextaddinbound0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsecSaContextAddInbound0 関数は、既存の SA コンテキストに受信 IPsec セキュリティ アソシエーション (SA) バンドルを追加します。注 IPsecSaContextAddInbound0 は、Windows Vista で使用される IPsecSaContextAddInbound の特定の実装です。

**IPsecSaContextAddInbound0** 関数は、既存の SA コンテキストに受信 IPsec セキュリティ アソシエーション (SA) バンドルを追加します。
**注** **IPsecSaContextAddInbound0** は、Windows Vista で使用される IPsecSaContextAddInbound の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 以降では、 [IPsecSaContextAddInbound1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextaddinbound1) を使用できます。
### 構文

```cpp
DWORD IPsecSaContextAddInbound0(
  [in] HANDLE                 engineHandle,
  [in] UINT64                 id,
  [in] const IPSEC_SA_BUNDLE0 *inboundBundle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

種類: **UINT64**

既存の IPsec SA コンテキストの識別子。 これは、[IPsecSaContextCreate0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreate0) の呼び出しによって *id* パラメーターで返される値です。

`[in] inboundBundle`

種類: [IPSEC_SA_BUNDLE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_bundle0)\*

SA コンテキストに追加される受信 IPsec SA バンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec SA バンドルが SA コンテキストに正常に追加されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextaddinbound1"} -->
## IPsecSaContextAddInbound1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextaddinbound1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsecSaContextAddInbound1 関数は、既存の SA コンテキストに受信 IPsec セキュリティ 関連付け (SA) バンドルを追加します。メモ IPsecSaContextAddInbound1 は、Windows 7 以降で使用される IPsecSaContextAddInbound の特定の実装です。

**IPsecSaContextAddInbound1** 関数は、既存の SA コンテキストに受信 IPsec セキュリティ 関連付け (SA) バンドルを追加します。
**メモ** **IPsecSaContextAddInbound1** は、Windows 7 以降で使用される IPsecSaContextAddInbound の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows Vista の場合、 [IPsecSaContextAddInbound0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextaddinbound0) を使用できます。
### 構文

```cpp
DWORD IPsecSaContextAddInbound1(
  [in] HANDLE                 engineHandle,
  [in] UINT64                 id,
  [in] const IPSEC_SA_BUNDLE1 *inboundBundle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

型: **UINT64**

既存の IPsec SA コンテキストの識別子。 これは、[IPsecSaContextCreate1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreate1) の呼び出しによって *id* パラメーターで返される値です。

`[in] inboundBundle`

種類: [IPSEC_SA_BUNDLE1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_bundle1)\*

SA コンテキストに追加する受信 IPsec SA バンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec SA バンドルが SA コンテキストに正常に追加されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextaddoutbound0"} -->
## IPsecSaContextAddOutbound0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextaddoutbound0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsecSaContextAddOutbound0 関数は、既存の SA コンテキストに送信 IPsec セキュリティ関連付け (SA) バンドルを追加します。メモ IPsecSaContextAddOutbound0 は、Windows Vista で使用される IPsecSaContextAddOutbound の特定の実装です。

**IPsecSaContextAddOutbound0** 関数は、既存の SA コンテキストに送信 IPsec セキュリティ関連付け (SA) バンドルを追加します。
**メモ** **IPsecSaContextAddOutbound0** は、Windows Vista で使用される IPsecSaContextAddOutbound の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 以降では、 [IPsecSaContextAddOutbound1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextaddoutbound1) を使用できます。
### 構文

```cpp
DWORD IPsecSaContextAddOutbound0(
  [in] HANDLE                 engineHandle,
  [in] UINT64                 id,
  [in] const IPSEC_SA_BUNDLE0 *outboundBundle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

型: **UINT64**

既存の IPsec SA コンテキストの識別子。 これは、[IPsecSaContextCreate0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreate0) の呼び出しによって *id* パラメーターで返される値です。

`[in] outboundBundle`

種類: [IPSEC_SA_BUNDLE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_bundle0)\*

SA コンテキストに追加する送信 IPsec SA バンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec SA バンドルが SA コンテキストに正常に追加されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextaddoutbound1"} -->
## IPsecSaContextAddOutbound1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextaddoutbound1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsecSaContextAddOutbound1 関数は、既存の SA コンテキストに送信 IPsec セキュリティ関連付け (SA) バンドルを追加します。メモ IPsecSaContextAddOutbound1 は、Windows 7 以降で使用される IPsecSaContextAddOutbound の特定の実装です。

**IPsecSaContextAddOutbound1** 関数は、既存の SA コンテキストに送信 IPsec セキュリティ関連付け (SA) バンドルを追加します。
**メモ** **IPsecSaContextAddOutbound1** は、Windows 7 以降で使用される IPsecSaContextAddOutbound の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows Vista の場合、 [IPsecSaContextAddOutbound0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextaddoutbound0) を使用できます。
### 構文

```cpp
DWORD IPsecSaContextAddOutbound1(
  [in] HANDLE                 engineHandle,
  [in] UINT64                 id,
  [in] const IPSEC_SA_BUNDLE1 *outboundBundle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

型: **UINT64**

既存の IPsec SA コンテキストの識別子。 これは、[IPsecSaContextCreate1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreate1) の呼び出しによって *id* パラメーターで返される値です。

`[in] outboundBundle`

種類: [IPSEC_SA_BUNDLE1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_bundle1)\*

SA コンテキストに追加する送信 IPsec SA バンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec SA バンドルが SA コンテキストに正常に追加されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextcreate0"} -->
## IPsecSaContextCreate0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextcreate0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ関連付け (SA) コンテキストを作成します。 (IPsecSaContextCreate0)

**IPsecSaContextCreate0** 関数は、IPsec セキュリティ関連付け (SA) コンテキストを作成します。
**メモ** **IPsecSaContextCreate0** は、Windows Vista で使用される IPsecSaContextCreate の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 以降では、 [IPsecSaContextCreate1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreate1) を使用できます。
### 構文

```cpp
DWORD IPsecSaContextCreate0(
  [in]            HANDLE               engineHandle,
  [in]            const IPSEC_TRAFFIC0 *outboundTraffic,
  [out, optional] UINT64               *inboundFilterId,
  [out]           UINT64               *id
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] outboundTraffic`

種類: [IPSEC_TRAFFIC0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_traffic0)\*

SA の送信トラフィック。

`[out, optional] inboundFilterId`

種類: **UINT64\***

呼び出し元によって指定された *outboundTraffic* パラメーターに対応する、キャッシュされた受信フィルターのオプションのフィルター識別子。 ベース フィルター エンジン (BFE) は、受信フィルター識別子をキャッシュし、キャッシュされた値 (使用可能な場合) を返す場合があります。 呼び出し元は、BFE にキャッシュされた値がない場合のケースを処理する必要があります。この場合、このパラメーターは 0 に設定されます。

`[out] id`

種類: **UINT64\***

IPsec SA コンテキストの識別子。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec SA コンテキストが正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、動的セッション内から呼び出すことはできません。 呼び出しは **、FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。 動的セッションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IPsec セキュリティ 関連付けデータベースFWPM\_ACTRL\_ADDアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextcreate1"} -->
## IPsecSaContextCreate1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextcreate1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ関連付け (SA) コンテキストを作成します。 (IPsecSaContextCreate1)

**IPsecSaContextCreate1** 関数は、IPsec セキュリティ関連付け (SA) コンテキストを作成します。
**メモ** **IPsecSaContextCreate1** は、Windows 7 以降で使用される IPsecSaContextCreate の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows Vista の場合、 [IPsecSaContextCreate0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreate0) を使用できます。
### 構文

```cpp
DWORD IPsecSaContextCreate1(
  [in]            HANDLE                              engineHandle,
  [in]            const IPSEC_TRAFFIC1                *outboundTraffic,
  [in, optional]  const IPSEC_VIRTUAL_IF_TUNNEL_INFO0 *virtualIfTunnelInfo,
  [out, optional] UINT64                              *inboundFilterId,
  [out]           UINT64                              *id
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] outboundTraffic`

種類: [IPSEC_TRAFFIC1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_traffic0)\*

SA の送信トラフィック。

`[in, optional] virtualIfTunnelInfo`

種類: [IPSEC_VIRTUAL_IF_TUNNEL_INFO0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwptypes/ns-fwptypes-ipsec_virtual_if_tunnel_info0)\*

仮想インターフェイスのトンネリングに関連する詳細。

`[out, optional] inboundFilterId`

種類: **UINT64\***

呼び出し元によって指定された *outboundTraffic* パラメーターに対応する、キャッシュされた受信フィルターのオプションのフィルター識別子。 ベース フィルター エンジン (BFE) は、受信フィルター識別子をキャッシュし、キャッシュされた値 (使用可能な場合) を返す場合があります。 呼び出し元は、BFE にキャッシュされた値がない場合のケースを処理する必要があります。この場合、このパラメーターは 0 に設定されます。

`[out] id`

種類: **UINT64\***

IPsec SA コンテキストの識別子。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec SA コンテキストが正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、動的セッション内から呼び出すことはできません。 呼び出しは **、FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。 動的セッションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IPsec セキュリティ 関連付けデータベースFWPM\_ACTRL\_ADDアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextcreateenumhandle0"} -->
## IPsecSaContextCreateEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextcreateenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ関連付け (SA) コンテキスト オブジェクトのセットを列挙するために使用されるハンドルを作成します。

**IPsecSaContextCreateEnumHandle0** 関数は、IPsec セキュリティ 関連付け (SA) コンテキスト オブジェクトのセットを列挙するために使用されるハンドルを作成します。

### 構文

```cpp
DWORD IPsecSaContextCreateEnumHandle0(
  [in]           HANDLE                                engineHandle,
  [in, optional] const IPSEC_SA_CONTEXT_ENUM_TEMPLATE0 *enumTemplate,
  [out]          HANDLE                                *enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] enumTemplate`

型: **const [IPSEC_SA_CONTEXT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_enum_template0)\***

列挙を選択的に制限するテンプレート。

`[out] enumHandle`

種類: **HANDLE\***

**HANDLE** 変数のアドレス。 関数の戻り値には、SA コンテキスト列挙のハンドルが含まれます。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

*enumTemplate* が **NULL の**場合は、すべての IPsec SA オブジェクトが返されます。

呼び出し元は、返されるハンドルを解放するために [IPsecSaContextDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextdestroyenumhandle0) を呼び出す必要があります。

呼び出し元は[、FWPM_ACTRL_ENUM](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers)**し、**IPsec セキュリティ 関連付けデータベースにFWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**IPsecSaContextCreateEnumHandle0** は、IPsecSaContextCreateEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextdeletebyid0"} -->
## IPsecSaContextDeleteById0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextdeletebyid0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ アソシエーション (SA) コンテキストを削除します。

**IPsecSaContextDeleteById0** 関数は、IPsec セキュリティ アソシエーション (SA) コンテキストを削除します。

### 構文

```cpp
DWORD IPsecSaContextDeleteById0(
  [in] HANDLE engineHandle,
  [in] UINT64 id
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

種類: **UINT64**

システムから削除されるオブジェクトのランタイム識別子。 この識別子は、アプリケーションが [IPsecSaContextCreate0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreate0) を呼び出したときにシステムから受信されました。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec SA コンテキストが正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

この関数は、動的セッション内から呼び出すことはできません。 呼び出しは **、FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**で失敗します。 動的セッションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元には、IPsec セキュリティ 関連付けデータベースへの [DELETE](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/standard-access-rights) アクセスが必要です。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**IPsecSaContextDeleteById0** は、IPsecSaContextDeleteById の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextdestroyenumhandle0"} -->
## IPsecSaContextDestroyEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextdestroyenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsecSaContextCreateEnumHandle0 によって返されるハンドルを解放します。

**IPsecSaContextDestroyEnumHandle0** 関数は、[IPsecSaContextCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreateenumhandle0) によって返されるハンドルを解放します。

### 構文

```cpp
DWORD IPsecSaContextDestroyEnumHandle0(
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

[IPsecSaContextCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreateenumhandle0) によって返される IPsec セキュリティ関連付け (SA) コンテキスト列挙のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙子が正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

**IPsecSaContextDestroyEnumHandle0** は、IPsecSaContextDestroyEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextenum0"} -->
## IPsecSaContextEnum0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextenum0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ関連付け (SA) コンテキスト列挙子から結果の次のページを返します。 (IPsecSaContextEnum0)

**IPsecSaContextEnum0** 関数は、IPsec セキュリティ関連付け (SA) コンテキスト列挙子から結果の次のページを返します。
**注** **IPsecSaContextEnum0** は、Windows Vista で使用される IPsecSaContextEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 以降では、 [IPsecSaContextEnum1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextenum1) を使用できます。
### 構文

```cpp
DWORD IPsecSaContextEnum0(
  [in]  HANDLE            engineHandle,
  [in]  HANDLE            enumHandle,
  [in]  UINT32            numEntriesRequested,
  [out] IPSEC_SA_CONTEXT0 ***entries,
  [out] UINT32            *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[IPsecSaContextCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreateenumhandle0) によって返される SA コンテキスト列挙のハンドル。

`[in] numEntriesRequested`

型: **UINT32**

要求された SA コンテキストの数。

`[out] entries`

種類: [IPSEC_SA_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_context0)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

種類: **UINT32\***

返される SA コンテキストの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec SA コンテキストが正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙は使い果たされます。

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって、返されるエントリの配列 (個々のエントリ自体ではない) を解放する必要があります。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextenum1"} -->
## IPsecSaContextEnum1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextenum1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ関連付け (SA) コンテキスト列挙子から結果の次のページを返します。 (IPsecSaContextEnum1)

**IPsecSaContextEnum1** 関数は、IPsec セキュリティ関連付け (SA) コンテキスト列挙子から結果の次のページを返します。
**メモ** **IPsecSaContextEnum1** は、Windows 7 以降で使用される IPsecSaContextEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows Vista の場合、 [IPsecSaContextEnum0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextenum0) を使用できます。
### 構文

```cpp
DWORD IPsecSaContextEnum1(
  [in]  HANDLE            engineHandle,
  [in]  HANDLE            enumHandle,
  [in]  UINT32            numEntriesRequested,
  [out] IPSEC_SA_CONTEXT1 ***entries,
  [out] UINT32            *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

[IPsecSaContextCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreateenumhandle0) によって返される SA コンテキスト列挙のハンドル。

`[in] numEntriesRequested`

種類: **UINT32**

要求された SA コンテキストの数。

`[out] entries`

種類: [IPSEC_SA_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_context1)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

型: **UINT32\***

返される SA コンテキストの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec SA コンテキストが正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙体は使い果たされます。

返されるエントリの配列 (個々のエントリ自体ではなく) は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって解放する必要があります。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextexpire0"} -->
## IPsecSaContextExpire0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextexpire0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ関連付け (SA) コンテキストの有効期限が切れる必要があることを示します。

**IPsecSaContextExpire0** 関数は、IPsec セキュリティ関連付け (SA) コンテキストの有効期限が切れている必要があることを示します。

### 構文

```cpp
DWORD IPsecSaContextExpire0(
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

SA コンテキストのランタイム識別子。 この識別子は、アプリケーションが [IPsecSaContextCreate0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreate0) を呼び出したときにシステムから受信されました。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec SA コンテキストの有効期限が正常に切れています。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

SA コンテキストの有効期限が切れると、対応する送信 SA が直ちに削除されますが、受信 SA の削除は 1 分間延期されます。 これにより、引き続きネットワーク上にある可能性がある受信 IPsec で保護されたトラフィックの処理が可能になります。

呼び出し元には、IPsec セキュリティ 関連付けデータベースへの [DELETE](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/standard-access-rights) アクセスが必要です。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**IPsecSaContextExpire0** は、IPsecSaContextExpire の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextgetbyid0"} -->
## IPsecSaContextGetById0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextgetbyid0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ アソシエーション (SA) コンテキストを取得します。 (IPsecSaContextGetById0)

**IPsecSaContextGetById0** 関数は、IPsec セキュリティ アソシエーション (SA) コンテキストを取得します。
**注** **IPsecSaContextGetById0** は、Windows Vista で使用される IPsecSaContextGetById の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 以降では、 [IPsecSaContextGetById1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextgetbyid1) を使用できます。
### 構文

```cpp
DWORD IPsecSaContextGetById0(
  [in]  HANDLE            engineHandle,
  [in]  UINT64            id,
  [out] IPSEC_SA_CONTEXT0 **saContext
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

種類: **UINT64**

SA コンテキストのランタイム識別子。 この識別子は、アプリケーションが [IPsecSaContextCreate0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreate0) を呼び出したときにシステムから受信されました。

`[out] saContext`

種類: [IPSEC_SA_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_context0)\*\*

IPsec SA コンテキストのアドレス。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec SA コンテキストが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は、[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって、返されたオブジェクト *saContext* を解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IPsec セキュリティ 関連付けデータベースにFWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextgetbyid1"} -->
## IPsecSaContextGetById1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextgetbyid1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ関連付け (SA) コンテキストを取得します。 (IPsecSaContextGetById1)

**IPsecSaContextGetById1** 関数は、IPsec セキュリティ関連付け (SA) コンテキストを取得します。
**メモ** **IPsecSaContextGetById1** は、Windows 7 以降で使用される IPsecSaContextGetById の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows Vista の場合、 [IPsecSaContextGetById0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextgetbyid0) を使用できます。
### 構文

```cpp
DWORD IPsecSaContextGetById1(
  [in]  HANDLE            engineHandle,
  [in]  UINT64            id,
  [out] IPSEC_SA_CONTEXT1 **saContext
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

型: **UINT64**

SA コンテキストのランタイム識別子。 この識別子は、アプリケーションが [IPsecSaContextCreate0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreate0) を呼び出したときにシステムから受信されました。

`[out] saContext`

種類: [IPSEC_SA_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_context1)\*\*

IPsec SA コンテキストのアドレス。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec SA コンテキストが正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は、[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって、返されるオブジェクト *saContext* を解放する必要があります。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IPsec セキュリティ 関連付けデータベースにFWPM\_ACTRL\_READアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextgetspi0"} -->
## IPsecSaContextGetSpi0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextgetspi0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: セキュリティ アソシエーション (SA) コンテキストのセキュリティ パラメーター インデックス (SPI) を取得します。 (IPsecSaContextGetSpi0)

**IPsecSaContextGetSpi0** 関数は、セキュリティ アソシエーション (SA) コンテキストのセキュリティ パラメーター インデックス (SPI) を取得します。
**注** **IPsecSaContextGetSpi0** は、Windows Vista で使用される IPsecSaContextGetSpi の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 以降では、 [IPsecSaContextGetSpi1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextgetspi1) を使用できます。
### 構文

```cpp
DWORD IPsecSaContextGetSpi0(
  [in]  HANDLE              engineHandle,
  [in]  UINT64              id,
  [in]  const IPSEC_GETSPI0 *getSpi,
  [out] IPSEC_SA_SPI        *inboundSpi
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

種類: **UINT64**

SA コンテキストのランタイム識別子。 この識別子は、アプリケーションが [IPsecSaContextCreate0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreate0) を呼び出したときにシステムから受信されました。

`[in] getSpi`

種類: [IPSEC_GETSPI0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_getspi0)\*

受信 IPsec トラフィック。

`[out] inboundSpi`

種類: **IPSEC\_SA\_SPI\***

受信 SA SPI。 **IPSEC\_SA\_SPI**データ型は **UINT32** データ型にマップされます。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec SA コンテキストの SPI が正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IPsec セキュリティ 関連付けデータベースFWPM\_ACTRL\_ADDアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextgetspi1"} -->
## IPsecSaContextGetSpi1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextgetspi1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: セキュリティ 関連付け (SA) コンテキストのセキュリティ パラメーター インデックス (SPI) を取得します。 (IPsecSaContextGetSpi1)

**IPsecSaContextGetSpi1** 関数は、セキュリティ 関連付け (SA) コンテキストのセキュリティ パラメーター インデックス (SPI) を取得します。
**メモ** **IPsecSaContextGetSpi1** は、Windows 7 以降で使用される IPsecSaContextGetSpi の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows Vista の場合、 [IPsecSaContextGetSpi0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextgetspi0) を使用できます。
### 構文

```cpp
DWORD IPsecSaContextGetSpi1(
  [in]  HANDLE              engineHandle,
  [in]  UINT64              id,
  [in]  const IPSEC_GETSPI1 *getSpi,
  [out] IPSEC_SA_SPI        *inboundSpi
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

型: **UINT64**

SA コンテキストのランタイム識別子。 この識別子は、アプリケーションが [IPsecSaContextCreate1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreate1) を呼び出したときにシステムから受信されました。

`[in] getSpi`

種類: [IPSEC_GETSPI1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_getspi1)\*

受信 IPsec トラフィック。

`[out] inboundSpi`

種類: **IPSEC\_SA\_SPI\***

受信 SA SPI。 **IPSEC\_SA\_SPI**データ型は **UINT32** データ型にマップされます。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec SA コンテキストの SPI が正常に取得されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IPsec セキュリティ 関連付けデータベースFWPM\_ACTRL\_ADDアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextsetspi0"} -->
## IPsecSaContextSetSpi0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextsetspi0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: セキュリティ アソシエーション (SA) コンテキストのセキュリティ パラメーター インデックス (SPI) を設定します。

**IPsecSaContextSetSpi0** 関数は、セキュリティ アソシエーション (SA) コンテキストのセキュリティ パラメーター インデックス (SPI) を設定します。

### 構文

```cpp
DWORD IPsecSaContextSetSpi0(
  [in] HANDLE              engineHandle,
  [in] UINT64              id,
  [in] const IPSEC_GETSPI1 *getSpi,
  [in] IPSEC_SA_SPI        inboundSpi
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] id`

種類: **UINT64**

SA コンテキストのランタイム識別子。 この識別子は、アプリケーションが [IPsecSaContextCreate1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextcreate1) を呼び出したときにシステムから受信されました。

`[in] getSpi`

種類: [IPSEC_GETSPI1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_getspi1)\*

受信 IPsec トラフィック。

`[in] inboundSpi`

種類: **IPSEC\_SA\_SPI**

受信 SA SPI。 **IPSEC\_SA\_SPI**データ型は **UINT32** データ型にマップされます。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec SA コンテキストの SPI が正常に設定されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IPsec セキュリティ 関連付けデータベースFWPM\_ACTRL\_ADDアクセスする必要があります。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**IPsecSaContextSetSpi0** は、IPsecSaContextSetSpi の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextsubscribe0"} -->
## IPsecSaContextSubscribe0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextsubscribe0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 特定の IPsec セキュリティ関連付け (SA) コンテキストに関する通知の配信を要求するために使用されます。

**IPsecSaContextSubscribe0** 関数は、特定の IPsec セキュリティ関連付け (SA) コンテキストに関する通知の配信を要求するために使用されます。

### 構文

```cpp
DWORD IPsecSaContextSubscribe0(
  [in]           HANDLE                               engineHandle,
  [in]           const IPSEC_SA_CONTEXT_SUBSCRIPTION0 *subscription,
  [in]           IPSEC_SA_CONTEXT_CALLBACK0           callback,
  [in, optional] void                                 *context,
  [out]          HANDLE                               *eventsHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] subscription`

型: **const [IPSEC_SA_CONTEXT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_subscription0)\***

配信される通知。

`[in] callback`

種類: **[IPSEC_SA_CONTEXT_CALLBACK0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-ipsec_sa_context_callback0)**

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

### 解説

この関数は、トランザクション内から呼び出すことはできません。 **FWP\_E\_TXN\_IN\_PROGRESS**で失敗します。 トランザクションの詳細については、「 [オブジェクト管理](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/object-management) 」を参照してください。

呼び出し元は [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IPsec SA コンテキストのコンテナーにFWPM\_ACTRL\_SUBSCRIBEアクセスする必要があります。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextsubscriptionsget0"} -->
## IPsecSaContextSubscriptionsGet0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextsubscriptionsget0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: 現在のすべての IPsec セキュリティ関連付け (SA) 変更通知サブスクリプションの配列を取得します。

**IPsecSaContextSubscriptionsGet0** 関数は、現在のすべての IPsec セキュリティ関連付け (SA) 変更通知サブスクリプションの配列を取得します。

### 構文

```cpp
DWORD IPsecSaContextSubscriptionsGet0(
  [in]  HANDLE                         engineHandle,
  [out] IPSEC_SA_CONTEXT_SUBSCRIPTION0 ***entries,
  [out] UINT32                         *numEntries
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[out] entries`

種類: **[IPSEC_SA_CONTEXT_SUBSCRIPTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_sa_context_subscription0)\*\*\***

現在の IPsec SA 通知サブスクリプション。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextunsubscribe0"} -->
## IPsecSaContextUnsubscribe0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextunsubscribe0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ アソシエーション (SA) の変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。

**IPsecSaContextUnsubscribe0** 関数は、IPsec セキュリティ アソシエーション (SA) の変更サブスクリプションを取り消し、変更通知の受信を停止するために使用されます。

### 構文

```cpp
DWORD IPsecSaContextUnsubscribe0(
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

サブスクライブされた SA 変更通知のハンドル。 これは、 [IPsecSaContextSubscribe0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacontextsubscribe0) の呼び出しから返されるハンドルです。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextupdate0"} -->
## IPsecSaContextUpdate0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacontextupdate0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ関連付け (SA) コンテキストを更新します。

**IPsecSaContextUpdate0** 関数は、IPsec セキュリティ関連付け (SA) コンテキストを更新します。

### 構文

```cpp
DWORD IPsecSaContextUpdate0(
  [in] HANDLE                  engineHandle,
  [in] UINT64                  flags,
  [in] const IPSEC_SA_CONTEXT1 *newValues
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] flags`

種類: **UINT32**

更新中の [IPSEC_SA_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_context1) 構造体の特定のフィールドを示すフラグ。

指定できる値

| IPsec SA フラグ | 意味 |
| --- | --- |
| - **IPSEC\_SA\_DETAILS\_UPDATE\_TRAFFIC** | [IPSEC\_SA\_DETAILS1](https://learn.microsoft.com/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec\_sa\_details1) 構造体を更新します。 |
| - **IPSEC\_SA\_DETAILS\_UPDATE\_UDP\_ENCAPSULATION** | [IPSEC\_SA\_DETAILS1](https://learn.microsoft.com/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec\_sa\_details1) 構造体を更新します。 |
| - **IPSEC\_SA\_BUNDLE\_UPDATE\_FLAGS** | [IPSEC\_SA\_BUNDLE1](https://learn.microsoft.com/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec\_sa\_bundle1) 構造体を更新します。 |
| - **IPSEC\_SA\_BUNDLE\_UPDATE\_NAP\_CONTEXT** | [IPSEC\_SA\_BUNDLE1](https://learn.microsoft.com/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec\_sa\_bundle1) 構造体を更新します。 |
| - **IPSEC\_SA\_BUNDLE\_UPDATE\_KEY\_MODULE\_STATE** | [IPSEC\_SA\_BUNDLE1](https://learn.microsoft.com/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec\_sa\_bundle1) 構造体を更新します。 |
| - **IPSEC\_SA\_BUNDLE\_UPDATE\_PEER\_V4\_PRIVATE\_ADDRESS** | [IPSEC\_SA\_BUNDLE1](https://learn.microsoft.com/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec\_sa\_bundle1) 構造体を更新します。 |
| - **IPSEC\_SA\_BUNDLE\_UPDATE\_MM\_SA\_ID** | [IPSEC\_SA\_BUNDLE1](https://learn.microsoft.com/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec\_sa\_bundle1) 構造体を更新します。 |

`[in] newValues`

種類: [IPSEC_SA_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_context1)\*

受信と送信の SA ペア。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | IPsec SA コンテキストが正常に更新されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

**IPsecSaContextUpdate0** は、IPsecSaContextUpdate の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsacreateenumhandle0"} -->
## IPsecSaCreateEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsacreateenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: インターネット プロトコル セキュリティ (IPsec) セキュリティ アソシエーション (SA) オブジェクトのセットを列挙するために使用されるハンドルを作成します。

**IPsecSaCreateEnumHandle0** 関数は、一連のインターネット プロトコル セキュリティ (IPsec) セキュリティ関連付け (SA) オブジェクトを列挙するために使用されるハンドルを作成します。

### 構文

```cpp
DWORD IPsecSaCreateEnumHandle0(
  [in]           HANDLE                        engineHandle,
  [in, optional] const IPSEC_SA_ENUM_TEMPLATE0 *enumTemplate,
  [out]          HANDLE                        *enumHandle
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in, optional] enumTemplate`

種類: [IPSEC_SA_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_enum_template0)\*

列挙を選択的に制限するテンプレート。

`[out] enumHandle`

種類: **HANDLE\***

新しく作成された列挙体のハンドル。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙が正常に作成されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*enumTemplate* が **NULL の**場合、すべての IPsec SA オブジェクトが返されます。

呼び出し元は、返されたハンドルを解放するために [IPsecSaDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsadestroyenumhandle0) を呼び出す必要があります。

呼び出し元には [、](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-right-identifiers) IPsec セキュリティ 関連付けデータベースへの **FWPM\_ACTRL\_READとFWPM\_ACTRL\_ENUM** アクセスが必要です。 詳細については、「[Access Control](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/access-control)」を参照してください。

**IPsecSaCreateEnumHandle0** は、IPsecSaCreateEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsadbgetsecurityinfo0"} -->
## IPsecSaDbGetSecurityInfo0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsadbgetsecurityinfo0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ関連付け (SA) データベースのセキュリティ記述子のコピーを取得します。

**IPsecSaDbGetSecurityInfo0** 関数は、IPsec セキュリティ関連付け (SA) データベースのセキュリティ記述子のコピーを取得します。

### 構文

```cpp
DWORD IPsecSaDbGetSecurityInfo0(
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

### 注釈

返される *securityDescriptor* パラメーターは [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しを通じて解放する必要があります。 他の 4 つの (省略可能) 返されるパラメーターは、 *securityDescriptor* パラメーター内のアドレスを指しているため、解放しないでください。

この関数は、標準の Win32 [GetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-getsecurityinfo) 関数と同様に動作します。 呼び出し元には、 **GetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**IPsecSaDbGetSecurityInfo0** は、IPsecSaDbGetSecurityInfo の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsadbsetsecurityinfo0"} -->
## IPsecSaDbSetSecurityInfo0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsadbsetsecurityinfo0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティアソシエーションデータベースのセキュリティ記述子に指定されたセキュリティ情報を設定します。

**IPsecSaDbSetSecurityInfo0** 関数は、IPsec セキュリティ関連付けデータベースのセキュリティ記述子に指定されたセキュリティ情報を設定します。

### 構文

```cpp
DWORD IPsecSaDbSetSecurityInfo0(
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
| - **ERROR\_SUCCESS**<br>- 0 | セキュリティ情報が正常に設定されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

この関数は、標準の Win32 [SetSecurityInfo](https://learn.microsoft.com/ja-jp/windows/desktop/api/aclapi/nf-aclapi-setsecurityinfo) 関数と同様に動作します。 呼び出し元には **、SetSecurityInfo** リファレンス トピックで説明されているのと同じ標準アクセス権が必要です。

**IPsecSaDbSetSecurityInfo0** は、IPsecSaDbSetSecurityInfo の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsadestroyenumhandle0"} -->
## IPsecSaDestroyEnumHandle0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsadestroyenumhandle0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsecSaCreateEnumHandle0 によって返されるハンドルを解放します。

**IPsecSaDestroyEnumHandle0** 関数は、[IPsecSaCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacreateenumhandle0) によって返されるハンドルを解放します。

### 構文

```cpp
DWORD IPsecSaDestroyEnumHandle0(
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

破棄する列挙体のハンドル。 以前に [IPsecSaCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacreateenumhandle0) の呼び出しによって作成されました。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | 列挙が正常に削除されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 注釈

**IPsecSaDestroyEnumHandle0** は、IPsecSaDestroyEnumHandle の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsaenum0"} -->
## IPsecSaEnum0 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsaenum0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ アソシエーション (SA) 列挙子から結果の次のページを返します。 (IPsecSaEnum0)

**IPsecSaEnum0** 関数は、IPsec セキュリティ アソシエーション (SA) 列挙子から結果の次のページを返します。
**注** **IPsecSaEnum0** は、Windows Vista で使用される IPsecSaEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows 7 以降では、 [IPsecSaEnum1](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsaenum1) を使用できます。
### 構文

```cpp
DWORD IPsecSaEnum0(
  [in]  HANDLE            engineHandle,
  [in]  HANDLE            enumHandle,
  [in]  UINT32            numEntriesRequested,
  [out] IPSEC_SA_DETAILS0 ***entries,
  [out] UINT32            *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションのハンドル。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

IPsec SA 列挙体のハンドル。 列挙ハンドルを取得するには、 [IPsecSaCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacreateenumhandle0) を呼び出します。

`[in] numEntriesRequested`

型: **UINT32**

要求された列挙エントリの数。

`[out] entries`

種類: [IPSEC_SA_DETAILS0](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_details0)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

種類: **UINT32\***

返される列挙エントリの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | CA が正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙は使い果たされます。

[FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって、返されるエントリの配列 (個々のエントリ自体ではない) を解放する必要があります。

同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目に続く項目の次のセットが返されます。

**IPsecSaEnum0 は**、列挙ハンドルが作成された時点で取得された CA のスナップショットで機能します。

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

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/nf-fwpmu-ipsecsaenum1"} -->
## IPsecSaEnum1 関数 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nf-fwpmu-ipsecsaenum1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: IPsec セキュリティ関連付け (SA) 列挙子から結果の次のページを返します。 (IPsecSaEnum1)

**IPsecSaEnum1** 関数は、IPsec セキュリティ関連付け (SA) 列挙子から結果の次のページを返します。
**メモ** **IPsecSaEnum1** は、Windows 7 以降で使用される IPsecSaEnum の特定の実装です。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。 Windows Vista の場合、 [IPsecSaEnum0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsaenum0) を使用できます。
### 構文

```cpp
DWORD IPsecSaEnum1(
  [in]  HANDLE            engineHandle,
  [in]  HANDLE            enumHandle,
  [in]  UINT32            numEntriesRequested,
  [out] IPSEC_SA_DETAILS1 ***entries,
  [out] UINT32            *numEntriesReturned
);
```

### パラメーター

`[in] engineHandle`

型: **HANDLE**

フィルター エンジンへの開いているセッションを処理します。 [FwpmEngineOpen0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出して、フィルター エンジンへのセッションを開きます。

`[in] enumHandle`

型: **HANDLE**

IPsec SA 列挙のハンドル。 列挙ハンドルを取得するには、 [IPsecSaCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-ipsecsacreateenumhandle0) を呼び出します。

`[in] numEntriesRequested`

種類: **UINT32**

要求された列挙エントリの数。

`[out] entries`

種類: [IPSEC_SA_DETAILS1](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_sa_details1)\*\*\*

列挙エントリのアドレス。

`[out] numEntriesReturned`

型: **UINT32\***

返される列挙エントリの数。

### 戻り値

型: **DWORD**

| リターン コード/値 | Description |
| --- | --- |
| - **ERROR\_SUCCESS**<br>- 0 | CA が正常に列挙されました。 |
| - **FWP\_E\_\* エラー コード**<br>- 0x80320001 — 0x80320039 | Windows フィルタリング プラットフォーム (WFP) 固有のエラー。 詳細については、「 [WFP エラー コード](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-error-codes) 」を参照してください。 |
| - **RPC\_\* エラー コード**<br>- 0x80010001 — 0x80010122 | リモートまたはローカルのファイアウォール エンジンとの通信に失敗しました。 |

### 解説

*numEntriesReturned* が *numEntriesRequested* より小さい場合、列挙体は使い果たされます。

返されるエントリの配列 (個々のエントリ自体ではなく) は [、FwpmFreeMemory0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmfreememory0) の呼び出しによって解放する必要があります。

同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目に続く項目の次のセットが返されます。

**IPsecSaEnum1** は、列挙ハンドルの作成時に取得された CA のスナップショットで機能します。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2008 R2 [デスクトップ アプリのみ] |
| **対象プラットフォーム** | Windows |
| **ヘッダー** | fwpmu.h |
| **Library** | Fwpuclnt.lib |
| **[DLL]** | Fwpuclnt.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpmu/ns-fwpmu-ipsec_key_manager_callbacks0"} -->
## IPSEC_KEY_MANAGER_CALLBACKS0 (fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/ns-fwpmu-ipsec_key_manager_callbacks0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: SA ネゴシエーションのさまざまな段階で IPsec によって呼び出される必要があるコールバックのセットを指定します。

**IPSEC\_KEY\_MANAGER\_CALLBACKS0**構造体は、SA ネゴシエーションのさまざまな段階で IPsec によって呼び出される必要があるコールバックのセットを指定します

### 構文

```cpp
typedef struct _IPSEC_KEY_MANAGER_CALLBACKS0 {
  GUID                                   reserved;
  UINT32                                 flags;
  IPSEC_KEY_MANAGER_KEY_DICTATION_CHECK0 keyDictationCheck;
  IPSEC_KEY_MANAGER_DICTATE_KEY0         keyDictation;
  IPSEC_KEY_MANAGER_NOTIFY_KEY0          keyNotify;
} IPSEC_KEY_MANAGER_CALLBACKS0;
```

### メンバー

`reserved`

種類: **GUID**

システムで使用するために予約されています。

`flags`

種類: **UINT32**

システムで使用するために予約されています。

`keyDictationCheck`

種類: **[IPSEC_KEY_MANAGER_KEY_DICTATION_CHECK0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-ipsec_key_manager_key_dictation_check0)**

トラステッド中間エージェント (TIA) がネゴシエートされる SA のキーを指示することを指定します。 **IPSEC\_DICTATE\_KEY** フラグが設定されている場合にのみ使用されます。

`keyDictation`

種類: **[IPSEC_KEY_MANAGER_DICTATE_KEY0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-ipsec_key_manager_dictate_key0)**

TIA がネゴシエートされる SA のキーをディクテーションできるようにします。 **IPSEC\_DICTATE\_KEY** フラグが設定されている場合にのみ使用されます。

`keyNotify`

種類: **[IPSEC_KEY_MANAGER_NOTIFY_KEY0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-ipsec_key_manager_notify_key0)**

ネゴシエートされている SA のキーを TIA に通知します。

### 注釈

**IPSEC\_KEY\_MANAGER\_FLAG\_DICTATE\_KEY** フラグが設定されている場合は、3 つのコールバックをすべて指定する必要があります。それ以外の場合は、**keyNotify** コールバックのみを指定する必要があります。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8 [デスクトップ アプリのみ] |
| **サポートされている最小のサーバー** | Windows Server 2012 [デスクトップ アプリのみ] |
| **Header** | fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpstypes"} -->
## Fwpstypes.h ヘッダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2019-01-11

このヘッダーは、ネットワーク ドライバー、Windows Vista 以降で使用されます。 詳細については、次を参照してください。

- [ネットワーク ドライバー、Windows Vista 以降](https://learn.microsoft.com/ja-jp/windows/win32/api/_netvista/)

fwpstypes.h には、次のプログラミング インターフェイスが含まれています。

### 構造

| - |
| --- |
| [FWPS_ACTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_action0)FWPS\_ACTION0構造体は、フィルターのすべてのフィルター条件が true の場合にフィルター エンジンが実行する実行時アクションを指定します。FWPS\_ACTION0は特定のバージョンのFWPS\_ACTIONであることに注意してください。 |
| [FWPS_ALE_ENDPOINT_ENUM_TEMPLATE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_ale_endpoint_enum_template0)FWPS\_ALE\_ENDPOINT\_ENUM\_TEMPLATE0構造体は、列挙するアプリケーション層強制 (ALE) エンドポイントのテンプレートを指定します。FWPS\_ALE\_ENDPOINT\_ENUM\_TEMPLATE0は特定のバージョンのFWPS\_ALE\_ENDPOINT\_ENUM\_TEMPLATEであることに注意してください。 |
| [FWPS_ALE_ENDPOINT_PROPERTIES0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_ale_endpoint_properties0)FWPS\_ALE\_ENDPOINT\_PROPERTIES0構造体は、アプリケーション層強制 (ALE) エンドポイントのプロパティを指定します。FWPS\_ALE\_ENDPOINT\_PROPERTIES0は特定のバージョンのFWPS\_ALE\_ENDPOINT\_PROPERTIESであることに注意してください。 |
| [FWPS_CLASSIFY_OUT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_classify_out0)FWPS\_CLASSIFY\_OUT0構造体は、吹き出しの classifyFn 吹き出し関数の呼び出し元に返されるデータを定義します。FWPS\_CLASSIFY\_OUT0は特定のバージョンのFWPS\_CLASSIFY\_OUTであることに注意してください。 |
| [FWPS_DISCARD_METADATA0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_discard_metadata0)FWPS\_DISCARD\_METADATA0構造は、フィルター エンジン、ネットワーク層、またはトランスポート層によって破棄されたデータを記述します。FWPS\_DISCARD\_METADATA0は特定のバージョンのFWPS\_DISCARD\_METADATAであることに注意してください。 |
| [FWPS_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter_condition0)FWPS\_FILTER\_CONDITION0構造体は、フィルターの実行時フィルター条件を定義します。FWPS\_FILTER\_CONDITION0は特定のバージョンのFWPS\_FILTER\_CONDITIONであることに注意してください。 |
| [FWPS_FILTER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter0)FWPS\_FILTER0構造体は、フィルター エンジンでランタイム フィルターを定義します。注 FWPS\_FILTER0は、Windows Vista 以降で使用FWPS\_FILTERの特定のバージョンです。 |
| [FWPS_FILTER1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter1)FWPS\_FILTER1構造体は、フィルター エンジンの実行時フィルターを定義します。注 FWPS\_FILTER1は、Windows 7 以降で使用されるFWPS\_FILTERの特定のバージョンです。 |
| [FWPS_FILTER2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter2)FWPS\_FILTER2構造体は、フィルター エンジンの実行時フィルターを定義します。FWPS\_FILTER2は、Windows 8 以降で使用されるFWPS\_FILTERの特定のバージョンです。 |
| [FWPS_FILTER3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter3)フィルター エンジンで実行時フィルターを定義します。 |
| [FWPS_INBOUND_FRAGMENT_METADATA0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_inbound_fragment_metadata0)FWPS\_INBOUND\_FRAGMENT\_METADATA0構造体は、受信したパケット フラグメントのフラグメント データを記述します。FWPS\_INBOUND\_FRAGMENT\_METADATA0は特定のバージョンのFWPS\_INBOUND\_FRAGMENT\_METADATAであることに注意してください。 |
| [FWPS_INCOMING_VALUE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_incoming_value0)FWPS\_INCOMING\_VALUE0構造体は、個々のデータ値を定義します。FWPS\_INCOMING\_VALUE0は特定のバージョンのFWPS\_INCOMING\_VALUEであることに注意してください。 |
| [FWPS_INCOMING_VALUES0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_incoming_values0)FWPS\_INCOMING\_VALUES0構造体は、フィルター エンジンによって吹き出しの classifyFn 吹き出し関数に渡されるデータ値を定義します。FWPS\_INCOMING\_VALUES0は特定のバージョンのFWPS\_INCOMING\_VALUESであることに注意してください。 |

### 列挙

| - |
| --- |
| [FWPS_DISCARD_MODULE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ne-fwpstypes-fwps_discard_module0)FWPS\_DISCARD\_MODULE0列挙型は、データを破棄したモジュールの型を指定します。FWPS\_DISCARD\_MODULE0は特定のバージョンのFWPS\_DISCARD\_MODULEであることに注意してください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpstypes/ne-fwpstypes-fwps_discard_module0"} -->
## FWPS_DISCARD_MODULE0 (fwpstypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ne-fwpstypes-fwps_discard_module0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FWPS_DISCARD_MODULE0列挙型は、データを破棄したモジュールの型を指定します。FWPS_DISCARD_MODULE0は特定のバージョンのFWPS_DISCARD_MODULEであることに注意してください。

**FWPS\_DISCARD\_MODULE0**列挙型は、データを破棄したモジュールの型を指定します。
**FWPS\_DISCARD\_MODULE0**は特定のバージョンのFWPS\_DISCARD\_MODULEであることに**注意** **してください**。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。
### 構文

```cpp
typedef enum FWPS_DISCARD_MODULE0_ {
  FWPS_DISCARD_MODULE_NETWORK = 0,
  FWPS_DISCARD_MODULE_TRANSPORT,
  FWPS_DISCARD_MODULE_GENERAL,
  FWPS_DISCARD_MODULE_MAX
} FWPS_DISCARD_MODULE0;
```

### 定数

| - |
| --- |
| `FWPS_DISCARD_MODULE_NETWORK`値: *0*データはネットワーク 層によって破棄されました。 |
| `FWPS_DISCARD_MODULE_TRANSPORT`データはトランスポート層によって破棄されました。 |
| `FWPS_DISCARD_MODULE_GENERAL`データはフィルター エンジンによって破棄されました。 |
| `FWPS_DISCARD_MODULE_MAX`この列挙体の最大値。 この値は、NDIS の将来のバージョンで変更される可能性があります ヘッダー ファイルとバイナリ。 |

### 注釈

[FWPS_DISCARD_METADATA0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpstypes/ns-fwpstypes-fwps_discard_metadata0)構造体には、データを破棄したモジュールの種類を指定する FWPS\_DISCARD\_MODULE0 型のメンバーが含まれています。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista 以降でサポートされています。 |
| **Header** | fwpstypes.h (Fwpsk.h を含む) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpstypes/ns-fwpstypes-fwps_action0"} -->
## FWPS_ACTION0 (fwpstypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_action0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FWPS_ACTION0構造体は、フィルターのすべてのフィルター条件が true の場合にフィルター エンジンが実行する実行時アクションを指定します。FWPS_ACTION0は特定のバージョンのFWPS_ACTIONであることに注意してください。

**FWPS\_ACTION0**構造体は、フィルターのすべてのフィルター条件が true の場合にフィルター エンジンが実行する実行時アクションを指定します。
**FWPS\_ACTION0**は特定のバージョンのFWPS\_ACTIONであることに**注意** **してください**。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。
### 構文

```cpp
typedef struct FWPS_ACTION0_ {
  FWP_ACTION_TYPE type;
  UINT32          calloutId;
} FWPS_ACTION0;
```

### メンバー

`type`

フィルターのすべてのフィルター条件が true の場合にフィルター エンジンが実行するアクションを表す**FWP\_ACTION\_TYPE値。** 吹き出しの [notifyFn](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/_netvista/) または [classifyFn](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/_netvista/) 吹き出し関数に渡されるフィルターの場合、このメンバーは次のいずれかの値になります。

##### FWP\_ACTION\_CALLOUT\_TERMINATING

吹き出しドライバーの [classifyFn](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/_netvista/) 吹き出し関数が、データに対して実行されるアクションに対して次のいずれかの値を返す必要があることを指定します。

###### FWP\_ACTION\_BLOCK

データの送受信をブロックします。

###### FWP\_ACTION\_PERMIT

データの送受信を許可します。

引き出しドライバーの [classifyFn](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/_netvista/) 吹き出し関数が、データに対して実行されるアクションの他の値を返す場合、引き出しドライバーの classifyFn 吹き出し関数が **FWP\_ACTION\_BLOCK**返された場合と同じように処理されます。

##### FWP\_ACTION\_CALLOUT\_INSPECTION

吹き出しドライバーの [classifyFn](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/_netvista/) 吹き出し関数が、データに対して実行されるアクションの次の値を返す必要があることを指定します。

###### FWP\_ACTION\_CONTINUE

次のフィルターに進みます。

吹き出しドライバーの [classifyFn](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/_netvista/) 吹き出し関数が、データに対して実行されるアクションの他の値を返す場合、引き出しドライバーの classifyFn 吹き出し関数が **FWP\_ACTION\_CONTINUE**返された場合と同じように処理されます。

##### FWP\_ACTION\_CALLOUT\_UNKNOWN

吹き出しドライバーの [classifyFn](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/_netvista/) 吹き出し関数が、データに対して実行されるアクションの次の値のいずれかを返すことができることを指定します。

###### FWP\_ACTION\_BLOCK

データの送受信をブロックします。

###### FWP\_ACTION\_PERMIT

データの送受信を許可します。

###### FWP\_ACTION\_CONTINUE

次のフィルターに進みます。

`calloutId`

フィルターのすべてのフィルター条件が true の場合にフィルター エンジンが呼び出す吹き出しの実行時識別子。 これは、引き出し線ドライバーが [FwpsCalloutRegister0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nf-fwpsk-fwpscalloutregister0) 関数を呼び出して、吹き出しをフィルター エンジンに登録したときに返された識別子と同じです。

### 注釈

FWPS\_ACTION0構造体は、FWPS\_FILTER0構造体内 [に](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpstypes/ns-fwpstypes-fwps_filter0) 含まれています。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista 以降で使用できます。 |
| **Header** | fwpstypes.h (Fwpsk.h を含む) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpstypes/ns-fwpstypes-fwps_ale_endpoint_enum_template0"} -->
## FWPS_ALE_ENDPOINT_ENUM_TEMPLATE0 (fwpstypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_ale_endpoint_enum_template0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FWPS_ALE_ENDPOINT_ENUM_TEMPLATE0構造体は、列挙するアプリケーション層強制 (ALE) エンドポイントのテンプレートを指定します。FWPS_ALE_ENDPOINT_ENUM_TEMPLATE0は特定のバージョンのFWPS_ALE_ENDPOINT_ENUM_TEMPLATEであることに注意してください。

**FWPS\_ALE\_ENDPOINT\_ENUM\_TEMPLATE0**構造体は、列挙するアプリケーション層強制 (ALE) エンドポイントのテンプレートを指定します。
**FWPS\_ALE\_ENDPOINT\_ENUM\_TEMPLATE0**は特定のバージョンのFWPS\_ALE\_ENDPOINT\_ENUM\_TEMPLATEであることに**注意** **してください**。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。
### 構文

```cpp
typedef struct FWPS_ALE_ENDPOINT_ENUM_TEMPLATE0_ {
  FWP_CONDITION_VALUE0 localSubNet;
  FWP_CONDITION_VALUE0 remoteSubNet;
  FWP_CONDITION_VALUE0 ipProtocol;
  FWP_CONDITION_VALUE0 localPort;
  FWP_CONDITION_VALUE0 remotePort;
} FWPS_ALE_ENDPOINT_ENUM_TEMPLATE0;
```

### メンバー

`localSubNet`

列挙テンプレートのローカル サブネット部分。

`remoteSubNet`

列挙テンプレートのリモート サブネット部分。

`ipProtocol`

列挙テンプレートの IP プロトコル部分。

`localPort`

列挙テンプレートのローカル ポート部分。

`remotePort`

列挙テンプレートのリモート ポート部分。

### 注釈

この構造体を使用して、エンドポイントを列挙するときに結果を絞り込むことができます。 使用する場合は、 [FwpsAleEndpointCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nf-fwpsk-fwpsaleendpointcreateenumhandle0) を呼び出して列挙ハンドルを作成するときに指定されます。 設定されたメンバーは、 [FwpsAleEndpointEnum0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nf-fwpsk-fwpsaleendpointenum0) によって返される列挙結果を制限するために使用されます。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 以降で使用できます。 |
| **Header** | fwpstypes.h (Fwpsk.h を含む) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpstypes/ns-fwpstypes-fwps_ale_endpoint_properties0"} -->
## FWPS_ALE_ENDPOINT_PROPERTIES0 (fwpstypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_ale_endpoint_properties0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FWPS_ALE_ENDPOINT_PROPERTIES0構造体は、アプリケーション層強制 (ALE) エンドポイントのプロパティを指定します。FWPS_ALE_ENDPOINT_PROPERTIES0は特定のバージョンのFWPS_ALE_ENDPOINT_PROPERTIESであることに注意してください。

**FWPS\_ALE\_ENDPOINT\_PROPERTIES0**構造体は、アプリケーション層強制 (ALE) エンドポイントのプロパティを指定します。
**FWPS\_ALE\_ENDPOINT\_PROPERTIES0**は特定のバージョンのFWPS\_ALE\_ENDPOINT\_PROPERTIESであることに注意**してください**。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。
### 構文

```cpp
typedef struct FWPS_ALE_ENDPOINT_PROPERTIES0_ {
  UINT64         endpointId;
  FWP_IP_VERSION ipVersion;
  union {
    UINT32 localV4Address;
    UINT8  localV6Address[16];
  };
  union {
    UINT32 remoteV4Address;
    UINT8  remoteV6Address[16];
  };
  UINT8          ipProtocol;
  UINT16         localPort;
  UINT16         remotePort;
  UINT64         localTokenModifiedId;
  UINT64         mmSaId;
  UINT64         qmSaId;
  UINT32         ipsecStatus;
  UINT32         flags;
  FWP_BYTE_BLOB  appId;
} FWPS_ALE_ENDPOINT_PROPERTIES0;
```

### メンバー

`endpointId`

エンドポイントの一意識別子。

`ipVersion`

[FWP_IP_VERSION](https://learn.microsoft.com/ja-jp/previous-versions/windows/hardware/drivers/ff552435%28v=vs.85%29)列挙からの値として表されるエンドポイントのインターネット プロトコル バージョン。

`localV4Address`

IPv4 エンドポイントのローカル アドレス。

`localV6Address[16]`

IPv6 エンドポイントのローカル アドレス。

`remoteV4Address`

IPv4 エンドポイントのリモート アドレス。

`remoteV6Address[16]`

IPv6 エンドポイントのリモート アドレス。

`ipProtocol`

エンドポイントで使用されているプロトコル。

`localPort`

エンドポイントのローカル ポート番号。

`remotePort`

エンドポイントのリモート ポート番号。

`localTokenModifiedId`

ローカル トークンの変更された識別子。

`mmSaId`

この ID を使用して、この IPsec セキュリティ アソシエーション (SA) と、それを生成したインターネット キー Exchange (IKE) SA を関連付けます。

`qmSaId`

有効期限が切れる SA を選択するときに IPsec によって使用される SA 識別子。 IPsec SA ペアの場合、qmSaId は、開始側マシンと応答側マシン間、およびインバウンドおよびアウトバウンド SA バンドル間で同じである必要があります。 IPsec ペアが異なる場合、qmSaId は異なる必要があります。

`ipsecStatus`

エンドポイントの IPsec 状態。

`flags`

このメンバーは将来使用するために予約されています。

`appId`

エンドポイントに関連付けられているアプリケーション識別子。

### 解説

[FwpsAleEndpointEnum0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nf-fwpsk-fwpsaleendpointenum0) を呼び出して列挙されたエンドポイントは、FWPS\_ALE\_ENDPOINT\_PROPERTIES0構造体によって定義されます。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 以降で使用できます。 |
| **Header** | fwpstypes.h (Fwpsk.h を含む) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpstypes/ns-fwpstypes-fwps_classify_out0"} -->
## FWPS_CLASSIFY_OUT0 (fwpstypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_classify_out0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FWPS_CLASSIFY_OUT0構造体は、吹き出しの classifyFn 吹き出し関数の呼び出し元に返されるデータを定義します。FWPS_CLASSIFY_OUT0は特定のバージョンのFWPS_CLASSIFY_OUTであることに注意してください。

**FWPS\_CLASSIFY\_OUT0**構造体は、吹き出しの [classifyFn](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/_netvista/) 吹き出し関数の呼び出し元に返されるデータを定義します。
**FWPS\_CLASSIFY\_OUT0**は特定のバージョンのFWPS\_CLASSIFY\_OUTであることに注意**してください**。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。
### 構文

```cpp
typedef struct FWPS_CLASSIFY_OUT0_ {
  FWP_ACTION_TYPE actionType;
  UINT64          outContext;
  UINT64          filterId;
  UINT32          rights;
  UINT32          flags;
  UINT32          reserved;
} FWPS_CLASSIFY_OUT0;
```

### メンバー

`actionType`

吹き出しドライバーの [classifyFn](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0) 吹き出し関数によって決定される推奨されるアクションを指定する**FWP\_ACTION\_TYPE**値。 吹き出しドライバーは、この変数を次のいずれかの値に設定します。

##### FWP\_ACTION\_BLOCK

データの送受信をブロックします。

##### FWP\_ACTION\_CONTINUE

フィルター エンジンの次のフィルターに対してデータの送受信をブロックまたは許可する決定を渡します。

##### FWP\_ACTION\_NONE

データに対して何も実行しません。

##### FWP\_ACTION\_NONE\_NO\_MATCH

列挙されたフィルター データ型と一致しないため、データに対して何も実行しません。

##### FWP\_ACTION\_PERMIT

データの送受信を許可します。

このメンバーへの書き込みアクセスは、**権限**メンバーの **FWPS\_RIGHT\_ACTION\_WRITE** フラグによって制御されます。 **FWPS\_RIGHT\_ACTION\_WRITE** フラグが設定されている場合、引き出し線ドライバーは、上記の値のいずれかをこのメンバーに書き込むことができます。 **FWPS\_RIGHT\_ACTION\_WRITE** フラグが設定されていない場合、引き出しドライバーは、フィルター エンジンのより高い重みフィルターによって以前に返された**FWP\_ACTION\_PERMIT**アクションを拒否しない限り、このメンバーに書き込むべきではありません。 このような状況では、引き出し線ドライバーは、このメンバーを **FWP\_ACTION\_BLOCK**に設定します。

`outContext`

システムで使用するために予約されています。 吹き出しドライバーでは、このメンバーを使用しないでください。

`filterId`

システムで使用するために予約されています。 吹き出しドライバーでは、このメンバーを使用しないでください。

`rights`

この構造体内の他のメンバーへの書き込みアクセスを制御するフラグ。 使用可能なフラグは次のとおりです。

##### FWPS\_RIGHT\_ACTION\_WRITE

このフラグが設定されている場合、引き出し線ドライバーは、この構造体の **actionType** メンバーに書き込むことができます。 このフラグが設定されていない場合、引き出しドライバーは、フィルター エンジンのより高い重みフィルターによって以前に返された**FWP\_ACTION\_PERMIT**アクションを拒否している場合にのみ、この構造体の **actionType** メンバーに書き込むことができます。

`flags`

データに対して実行されるアクションに影響を与えるフラグ。 使用可能なフラグは次のとおりです。

##### FWPS\_CLASSIFY\_OUT\_FLAG\_ABSORB

ブロックされたデータは、イベントログや監査を行わずにサイレントに削除されます。 これは通常、元のパケットを吸収し、変更されたパケットをさらに処理するパケット変更に使用されます。

actionType メンバーが **FWP\_ACTION\_BLOCK** に設定されている場合、このフラグは次のレイヤーに適用されます。

    - FWPS\_LAYER\_INBOUND\_MAC\_FRAME\_NATIVE
    - FWPS\_LAYER\_OUTBOUND\_MAC\_FRAME\_NATIVE
    - FWPS\_LAYER\_INBOUND\_MAC\_FRAME\_ETHERNET
    - FWPS\_LAYER\_OUTBOUND\_MAC\_FRAME\_ETHERNET
    - FWPS\_LAYER\_INGRESS\_VSWITCH\_ETHERNET
    - FWPS\_LAYER\_EGRESS\_VSWITCH\_ETHERNET
    - FWPS\_LAYER\_INBOUND\_IPPACKET\_V4
    - FWPS\_LAYER\_INBOUND\_IPPACKET\_V6
    - FWPS\_LAYER\_OUTBOUND\_IPPACKET\_V4
    - FWPS\_LAYER\_OUTBOUND\_IPPACKET\_V6
    - FWPS\_LAYER\_INBOUND\_TRANSPORT\_V4
    - FWPS\_LAYER\_INBOUND\_TRANSPORT\_V6
    - FWPS\_LAYER\_OUTBOUND\_TRANSPORT\_V4
    - FWPS\_LAYER\_OUTBOUND\_TRANSPORT\_V6
    - FWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V4
    - FWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V6
    - FWPS\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V4
    - FWPS\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V6
    - FWPS\_LAYER\_DATAGRAM\_DATA\_V4
    - FWPS\_LAYER\_DATAGRAM\_DATA\_V6
    - FWPS\_LAYER\_STREAM\_PACKET\_V4
    - FWPS\_LAYER\_STREAM\_PACKET\_V6
    - FWPS\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4
    - FWPS\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V6
    - FWPS\_LAYER\_ALE\_AUTH\_CONNECT\_V4
    - FWPS\_LAYER\_ALE\_AUTH\_CONNECT\_V6

このフラグは、FWPS\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V4およびFWPS\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V6レイヤーで設定することもできます。 ただし、これらのレイヤーはコンテキストをフローに関連付けることを目的としているため、これを行うことはお勧めしません。

このフラグが設定されていない場合、ブロッキング アクションは通常のイベント ログと監査の対象になります。

##### FWPS\_CLASSIFY\_OUT\_FLAG\_BUFFER\_LIMIT\_REACHED

フィルター エンジンは、ストリーム データのフィルター エンジンのデータ バッファーがいっぱいになると、このフラグを設定します。 これは、引き出し線の [classifyFn](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0) 吹き出し関数が、バッファー制限に達するまで[、FWPS_STREAM_CALLOUT_IO_PACKET0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/ns-fwpsk-fwps_stream_callout_io_packet0_)構造体の **streamAction** メンバーを**FWPS\_STREAM\_ACTION\_NEED\_MORE\_DATA**に設定することで、より多くのデータを繰り返し要求する場合に発生する可能性があります。 このフラグが設定されている場合、引き出しドライバーの *classifyFn* 吹き出し関数は、すべてのストリーム データを許可またはブロックする必要があります。

このフラグは、ストリーム レイヤーでのみ適用できます。

##### FWPS\_CLASSIFY\_OUT\_FLAG\_NO\_MORE\_DATA

Streamストリームが切断された後にデータが要求されました。

`reserved`

システムで使用するために予約されています。 吹き出しドライバーでは、このメンバーを使用しないでください。

### 注釈

フィルター エンジンは、吹き出しの [classifyFn](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0) 吹き出し関数に**FWPS\_CLASSIFY\_OUT0**構造体へのポインターを渡します。 コールアウト ドライバーは、この構造体を使用して呼び出し元にデータを返します。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista 以降で使用できます。 |
| **Header** | fwpstypes.h (Fwpsk.h、Fwpmtypes.h、Fwpmk.h を含む) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpstypes/ns-fwpstypes-fwps_discard_metadata0"} -->
## FWPS_DISCARD_METADATA0 (fwpstypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_discard_metadata0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FWPS_DISCARD_METADATA0構造は、フィルター エンジン、ネットワーク層、またはトランスポート層によって破棄されたデータを記述します。FWPS_DISCARD_METADATA0は特定のバージョンのFWPS_DISCARD_METADATAであることに注意してください。

**FWPS\_DISCARD\_METADATA0**構造体は、フィルター エンジン、ネットワーク層、またはトランスポート層によって破棄されたデータを記述します。
**FWPS\_DISCARD\_METADATA0**は特定のバージョンのFWPS\_DISCARD\_METADATAであることに**注意** **してください**。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。
### 構文

```cpp
typedef struct FWPS_DISCARD_METADATA0_ {
  FWPS_DISCARD_MODULE0 discardModule;
  UINT32               discardReason;
  UINT64               filterId;
} FWPS_DISCARD_METADATA0;
```

### メンバー

`discardModule`

データ [を](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpstypes/ne-fwpstypes-fwps_discard_module0) 破棄したモジュールの種類を示すFWPS\_DISCARD\_MODULE0型。

`discardReason`

データが破棄された理由を示す UINT32 値。 各種類のモジュールの破棄理由識別子の説明については、「 [理由識別子の破棄](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/general-discard-reasons)」を参照してください。

`filterId`

データが破棄される原因となったフィルター エンジン内のフィルターの実行時識別子を指定する UINT64 値。

### 解説

FWPS\_DISCARD\_METADATA0構造体には、フィルター エンジンが吹き出しの [classifyFn](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0) 吹き出し関数に渡すFWPS\_INCOMING\_METADATA\_VALUES0構造体の **currentMetadataValues** メンバーに[FWPS_METADATA_FIELD_DISCARD_REASON](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/ns-fwpsk-fwps_incoming_metadata_values0_) フラグが設定されている場合にのみ、有効なデータが含まれます。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista 以降で使用できます。 |
| **Header** | fwpstypes.h (Fwpsk.h を含む) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter0"} -->
## FWPS_FILTER0 (fwpstypes.h)  - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-05-03
- Summary: FWPS_FILTER0構造体は、フィルター エンジンでランタイム フィルターを定義します。注 FWPS_FILTER0は、Windows Vista 以降で使用FWPS_FILTERの特定のバージョンです。

**FWPS\_FILTER0**構造体は、フィルター エンジンの実行時フィルターを定義します。 [FWPS_FILTER2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter2) を使用できます。 Windows 7 では、 [FWPS_FILTER1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter1) を使用できます。

### 構文

```cpp
typedef struct FWPS_FILTER0_ {
  UINT64                 filterId;
  FWP_VALUE0             weight;
  UINT16                 subLayerWeight;
  UINT16                 flags;
  UINT32                 numFilterConditions;
  FWPS_FILTER_CONDITION0 *filterCondition;
  FWPS_ACTION0           action;
  UINT64                 context;
  FWPM_PROVIDER_CONTEXT0 *providerContext;
} FWPS_FILTER0;
```

### メンバー

`filterId`

フィルター エンジン内のフィルターを識別するランタイム識別子。

`weight`

[フィルター エンジン内](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_value0)の他のフィルターに関連するフィルターの重要度を指定する値を含むFWP\_VALUE0構造体。 **重みの**値が大きいフィルターが最初に呼び出されます。 **FWP\_VALUE0**構造体で指定されたデータ型は**、FWP\_UINT64**またはFWP\_EMPTYです。 **FWP\_VALUE0**構造体で指定されたデータ型がFWP\_EMPTYされている場合、フィルター エンジンは、フィルター エンジン内の他のフィルターと比較して、フィルターがデータをテストする方法に基づいて、フィルターに重みを自動的に割り当てます。

`subLayerWeight`

フィルター エンジン内の他のサブレイヤーに対するフィルターのサブレイヤーの重要度を示す 値です。 **subLayerWeight** 値が大きいサブレイヤーにあるフィルターは、最初に呼び出されます。

`flags`

吹き出しの [classifyFn0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0) 吹き出し関数がネットワーク データを処理するときに実行する必要があるアクションを指定するフラグ。 使用可能なフラグは次のとおりです。

| 値 | 意味 |
| --- | --- |
| FWPS\_FILTER\_FLAG\_CLEAR\_ACTION\_RIGHT | このフラグは、吹き出しの [classifyFn0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0) 吹き出し関数に対して、提案されたアクションのFWP\_ACTION\_BLOCKまたはFWP\_ACTION\_PERMITを返すときに常にFWPS\_RIGHT\_ACTION\_WRITE フラグをクリアする必要があることを示します。 このフラグが設定されていない場合、吹き出しの ***classifyFn0*** 吹き出し関数は、提案されたアクションのFWP\_ACTION\_BLOCKを返すときにのみ、FWPS\_RIGHT\_ACTION\_WRITE フラグをクリアする必要があります。 |
| FWPS\_FILTER\_FLAG\_PERMIT\_IF\_CALLOUT\_UNREGISTERED | このフラグは、吹き出しの [classifyFn0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0) 吹き出し関数に対して、吹き出しが登録されていない場合は、吹き出しを許可フィルターとして扱う必要があることを示します。 |
| FWPS\_FILTER\_FLAG\_OR\_CONDITIONS | 同じフィールドには複数の条件があります。 `OR` セマンティクスが適用されました。 |
| FWPS\_FILTER\_FLAG\_HAS\_SECURITY\_REALM\_PROVIDER\_CONTEXT | フィルターは、IPsec セキュリティ領域 ID のプロバイダー コンテキストを参照します。 |
| FWPS\_FILTER\_FLAG\_SILENT\_MODE | フィルターはサイレント モードです。 |
| FWPS\_FILTER\_FLAG\_IPSEC\_NO\_ACQUIRE\_INITIATE | パケットがこのフラグを持つフィルターの IPsec ポリシーと一致する場合は、IPsec の取得を開始しないでください。 |
| FWPS\_FILTER\_FLAG\_RESERVED0 | システムで使用するために予約されています。 |
| FWPS\_FILTER\_FLAG\_RESERVED1 | システムで使用するために予約されています。 |
| FWPS\_FILTER\_FLAG\_RESERVED2 | システムで使用するために予約されています。 |

`numFilterConditions`

**filterCondition** メンバーが指す配列内の[FWPS_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter_condition0)構造体の数。 このメンバーは 0 にすることができます。

`filterCondition`

[FWPS_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter_condition0)構造体の配列へのポインター。 これらの構造体は、フィルターの実行時フィルター条件を定義します。 **numFilterConditions** メンバーが 0 の場合、このポインターは **NULL になります**。

`action`

フィルター [のすべての](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_action0) フィルター条件が true の場合にフィルターが実行する必要があるアクションを指定するFWPS\_ACTION0構造体。

`context`

フィルターに関連付けられているコンテキスト値。 吹き出しは、フィルター がフィルター エンジンに追加されたときに、引き出しドライバーの [notifyFn0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_notify_fn0) 吹き出し関数内から引き出しドライバーが提供するコンテキスト構造を指すよう、このメンバーを設定できます。 フィルター エンジンに不透明なこのコンテキスト構造は、引き出しドライバーの [classifyFn0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0) 吹き出し関数によって使用され、フィルター エンジンによる呼び出し間のドライバー固有のデータまたは状態情報を引き出しドライバーの ***classifyFn0*** 吹き出し関数に保持できます。

`providerContext`

[FWPM_PROVIDER_CONTEXT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context0)構造体として書式設定されたプロバイダー コンテキストへのポインター。 フィルターで吹き出しが使用され、吹き出しにFWPM\_CALLOUT\_FLAG\_USES\_PROVIDER\_CONTEXT フラグが設定されている場合、このメンバーには、対応する [FWPM_FILTER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter0) 構造体のプロバイダー コンテキストが含まれます。 それ以外の場合、このパラメーターは **NULL です**。

### 注釈

フィルター エンジンは、 **コール** アウトの [notifyFn0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_notify_fn0) および [classifyFn0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0) 吹き出し関数にFWPS\_FILTER0構造体へのポインターを渡します。

フィルターのアクションは、フィルターのすべてのフィルター条件が true の場合にのみ実行されます。 フィルターでフィルター条件が指定されていない場合、指定されたアクションは常に実行されます。

**ProviderContext** メンバーは、コールアウト ドライバーが基本フィルター エンジン (BFE) を呼び出さずにプロバイダー コンテキストを取得するためのメカニズムを提供します。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista 以降で使用できます。 |
| **Header** | fwpstypes.h (Fwpsk.h を含む) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter1"} -->
## FWPS_FILTER1 (fwpstypes.h)  - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-05-03
- Summary: FWPS_FILTER1構造体は、フィルター エンジンの実行時フィルターを定義します。注 FWPS_FILTER1は、Windows 7 以降で使用されるFWPS_FILTERの特定のバージョンです。

**FWPS\_FILTER1**構造体は、フィルター エンジンの実行時フィルターを定義します。 [FWPS_FILTER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter0) を使用できます。

### 構文

```cpp
typedef struct FWPS_FILTER1_ {
  UINT64                 filterId;
  FWP_VALUE0             weight;
  UINT16                 subLayerWeight;
  UINT16                 flags;
  UINT32                 numFilterConditions;
  FWPS_FILTER_CONDITION0 *filterCondition;
  FWPS_ACTION0           action;
  UINT64                 context;
  FWPM_PROVIDER_CONTEXT1 *providerContext;
} FWPS_FILTER1;
```

### メンバー

`filterId`

フィルター エンジン内のフィルターを識別するランタイム識別子。

`weight`

フィルター エンジン内の他のフィルターに対するフィルターの重要度を指定する値を含む [FWP_VALUE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_value0) 構造体。 **重みの**値が大きいフィルターは、最初に呼び出されます。 **FWP\_VALUE0**構造体で指定されたデータ型は**、FWP\_UINT64**またはFWP\_EMPTYです。 **FWP\_VALUE0**構造体で指定されたデータ型がFWP\_EMPTYされている場合、フィルター エンジンは、フィルター エンジン内の他のフィルターと比較して、フィルターがデータをテストする具体的な方法に基づいて、フィルターに重みを自動的に割り当てます。

`subLayerWeight`

フィルター エンジン内の他のサブレイヤーに対するフィルターのサブレイヤーの重要度を示す 値。 **subLayerWeight** 値が高いサブレイヤーにあるフィルターは、最初に呼び出されます。

`flags`

ネットワーク データを処理するときに吹き出しの [classifyFn1](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn1) 吹き出し関数が実行する必要があるアクションを指定するフラグ。 使用可能なフラグは次のとおりです。

| 値 | 意味 |
| --- | --- |
| FWPS\_FILTER\_FLAG\_CLEAR\_ACTION\_RIGHT | このフラグは、吹き出しの [classifyFn0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0) 吹き出し関数に対して、提案されたアクションのFWP\_ACTION\_BLOCKまたはFWP\_ACTION\_PERMITを返すときに、常にFWPS\_RIGHT\_ACTION\_WRITE フラグをクリアする必要があることを示します。 このフラグが設定されていない場合、吹き出しの ***classifyFn0*** 吹き出し関数は、提案されたアクションのFWP\_ACTION\_BLOCKを返すときにのみ、FWPS\_RIGHT\_ACTION\_WRITE フラグをクリアする必要があります。 |
| FWPS\_FILTER\_FLAG\_PERMIT\_IF\_CALLOUT\_UNREGISTERED | このフラグは、吹き出しが登録されていない場合、引き出し線を許可フィルターとして扱う必要があることを吹き出しの [classifyFn0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0) 吹き出し関数に示します。 |

`numFilterConditions`

**filterCondition** メンバーが指す配列内の[FWPS_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter_condition0)構造体の数。 このメンバーは 0 にすることができます。

`filterCondition`

[FWPS_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter_condition0)構造体の配列へのポインター。 これらの構造体は、フィルターの実行時フィルター条件を定義します。 **numFilterConditions** メンバーが 0 の場合、このポインターは **NULL になります**。

`action`

フィルターのすべてのフィルター条件が true の場合にフィルターが実行する必要があるアクションを指定する[FWPS_ACTION0構造体。](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_action0)

`context`

フィルターに関連付けられているコンテキスト値。 吹き出しは、フィルター がフィルター エンジンに追加されたときに、引き出し線ドライバーの [notifyFn1](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_notify_fn1) 吹き出し関数内から引き出しドライバーが指定したコンテキスト構造を指すこのメンバーを設定できます。 フィルター エンジンに対して不透明なこのコンテキスト構造は、引き出し線ドライバーの [classifyFn1](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn1) 吹き出し関数によって使用され、フィルター エンジンによる呼び出し間のドライバー固有のデータまたは状態情報を、引き出しドライバーの ***classifyFn1*** 吹き出し関数に保持できます。

`providerContext`

プロバイダー コンテキストへのポインター。 [これは、FWPM_PROVIDER_CONTEXT1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context1) 構造体として書式設定されます。 フィルターで吹き出しが使用され、吹き出しにFWPM\_CALLOUT\_FLAG\_USES\_PROVIDER\_CONTEXT フラグが設定されている場合、このメンバーには、対応する [FWPM_FILTER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter0) 構造体のプロバイダー コンテキストが含まれます。 それ以外の場合、このパラメーターは **NULL です**。

### 注釈

フィルター エンジンは、引き出し線の [notifyFn1 と classifyFn1](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_notify_fn1) 吹き出し関数に**FWPS\_FILTER1構造体への**ポインター[を](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn1)渡します。

フィルターのアクションは、フィルターのすべてのフィルター条件が true の場合にのみ実行されます。 フィルターでフィルター条件が指定されていない場合、指定されたアクションは常に実行されます。

**ProviderContext** メンバーは、引き出し線ドライバーがベース フィルター エンジン (BFE) を呼び出さずにプロバイダー コンテキストを取得するためのメカニズムを提供します。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 7 以降で使用できます。 |
| **Header** | fwpstypes.h (Fwpsk.h を含む) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter2"} -->
## FWPS_FILTER2 (fwpstypes.h)  - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter2
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-05-03
- Summary: FWPS_FILTER2構造体は、フィルター エンジンの実行時フィルターを定義します。FWPS_FILTER2は、Windows 8 以降で使用されるFWPS_FILTERの特定のバージョンであることに注意してください。

フィルター エンジンで実行時フィルターを定義します。 [FWPS_FILTER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter0)を使用できます。

### 構文

```cpp
typedef struct FWPS_FILTER2_ {
  UINT64                 filterId;
  FWP_VALUE0             weight;
  UINT16                 subLayerWeight;
  UINT16                 flags;
  UINT32                 numFilterConditions;
  FWPS_FILTER_CONDITION0 *filterCondition;
  FWPS_ACTION0           action;
  UINT64                 context;
  FWPM_PROVIDER_CONTEXT2 *providerContext;
} FWPS_FILTER2;
```

### メンバー

`filterId`

フィルター エンジン内のフィルターを識別するランタイム識別子。

`weight`

フィルター エンジン内の他のフィルターに対するフィルターの重要度を指定する値を含む [FWP_VALUE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_value0) 構造体。 **重みの**値が大きいフィルターは、最初に呼び出されます。 **FWP\_VALUE0**構造体で指定されたデータ型は**、FWP\_UINT64**またはFWP\_EMPTYです。 **FWP\_VALUE0**構造体で指定されたデータ型がFWP\_EMPTYされている場合、フィルター エンジンは、フィルター エンジン内の他のフィルターと比較して、フィルターがデータをテストする具体的な方法に基づいて、フィルターに重みを自動的に割り当てます。

`subLayerWeight`

フィルター エンジン内の他のサブレイヤーに対するフィルターのサブレイヤーの重要度を示す 値。 **subLayerWeight** 値が高いサブレイヤーにあるフィルターは、最初に呼び出されます。

`flags`

ネットワーク データを処理するときに吹き出しの [classifyFn2](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn2) 吹き出し関数が実行する必要があるアクションを指定するフラグ。 使用可能なフラグは次のとおりです。

| 値 | 意味 |
| --- | --- |
| FWPS\_FILTER\_FLAG\_CLEAR\_ACTION\_RIGHT | このフラグは、吹き出しの [classifyFn0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0) 吹き出し関数に対して、提案されたアクションのFWP\_ACTION\_BLOCKまたはFWP\_ACTION\_PERMITを返すときに、常にFWPS\_RIGHT\_ACTION\_WRITE フラグをクリアする必要があることを示します。 このフラグが設定されていない場合、吹き出しの ***classifyFn0*** 吹き出し関数は、提案されたアクションのFWP\_ACTION\_BLOCKを返すときにのみ、FWPS\_RIGHT\_ACTION\_WRITE フラグをクリアする必要があります。 |
| FWPS\_FILTER\_FLAG\_PERMIT\_IF\_CALLOUT\_UNREGISTERED | このフラグは、吹き出しが登録されていない場合、引き出し線を許可フィルターとして扱う必要があることを吹き出しの [classifyFn0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0) 吹き出し関数に示します。 |

`numFilterConditions`

**filterCondition** メンバーが指す配列内の[FWPS_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter_condition0)構造体の数。 このメンバーは 0 にすることができます。

`filterCondition`

[FWPS_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter_condition0)構造体の配列へのポインター。 これらの構造体は、フィルターの実行時フィルター条件を定義します。 **numFilterConditions** メンバーが 0 の場合、このポインターは **NULL になります**。

`action`

フィルターのすべてのフィルター条件が true の場合にフィルターが実行する必要があるアクションを指定する[FWPS_ACTION0構造体。](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_action0)

`context`

フィルターに関連付けられているコンテキスト値。 吹き出しは、フィルターがフィルター エンジンに追加されたときに、引き出しドライバーの [notifyFn2](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_notify_fn2) 吹き出し関数内から引き出しドライバーが指定したコンテキスト構造を指すこのメンバーを設定できます。 フィルター エンジンに対して不透明なこのコンテキスト構造は、引き出し線ドライバーの [classifyFn2](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn2) 吹き出し関数によって、フィルター エンジンによる呼び出し間のドライバー固有のデータまたは状態情報を保持するために使用できます***。***

`providerContext`

プロバイダー コンテキストへのポインター。 [これは、FWPM_PROVIDER_CONTEXT2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2) 構造体として書式設定されます。 フィルターで吹き出しが使用され、吹き出しにFWPM\_CALLOUT\_FLAG\_USES\_PROVIDER\_CONTEXT フラグが設定されている場合、このメンバーには、対応する [FWPM_FILTER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter0) 構造体のプロバイダー コンテキストが含まれます。 それ以外の場合、このパラメーターは **NULL です**。

### 注釈

フィルター エンジンは、引き出し線の [notifyFn2](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_notify_fn2) と [classifyFn2](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn2) 吹き出し関数に**FWPS\_FILTER2構造体への**ポインターを渡します。

フィルターのアクションは、フィルターのすべてのフィルター条件が true の場合にのみ実行されます。 フィルターでフィルター条件が指定されていない場合、指定されたアクションは常に実行されます。

**providerContext** メンバーは、引き出しドライバーがベース フィルター エンジン (BFE) を呼び出さずにプロバイダー コンテキストを取得するためのメカニズムを提供します。

この構造体は、**providerContext** メンバーの[構造体FWPM_PROVIDER_CONTEXT2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2)以前のバージョンと基本的に同じです。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows 8以降で使用できます。 |
| **Header** | fwpstypes.h (Fwpsk.h を含む) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter3"} -->
## FWPS_FILTER3 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter3
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-05-03
- Summary: フィルター エンジンで実行時フィルターを定義します。

フィルター エンジンで実行時フィルターを定義します。 [FWPS_FILTER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter0)、 [FWPS_FILTER1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter1)、 [FWPS_FILTER2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter2) を使用できます。

### 構文

```cpp
typedef struct FWPS_FILTER3_ {
  UINT64                 filterId;
  FWP_VALUE0             weight;
  UINT16                 subLayerWeight;
  UINT16                 flags;
  UINT32                 numFilterConditions;
  FWPS_FILTER_CONDITION0 *filterCondition;
  FWPS_ACTION0           action;
  UINT64                 context;
  FWPM_PROVIDER_CONTEXT3 *providerContext;
} FWPS_FILTER3;
```

### メンバー

`filterId`

型: **[UINT64](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

フィルター エンジン内のフィルターを識別するランタイム識別子。

`weight`

種類: **[FWP_VALUE0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_value0)**

フィルター エンジン内の他のフィルターに対するフィルターの重要度を示す 値。 重みの値が大きいフィルターは、最初に呼び出されます。 **FWP\_VALUE0**構造体で指定されたデータ型は**、FWP\_UINT64**または**FWP\_EMPTY**のいずれかです。 **FWP\_VALUE0**構造体で指定されたデータ型が**FWP\_EMPTY**されている場合、フィルター エンジンは、フィルター エンジン内の他のフィルターと比較してデータをテストする具体的な方法に基づいて、フィルターに重みを自動的に割り当てます。

`subLayerWeight`

種類: **[UINT16](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

フィルター エンジン内の他のサブレイヤーに対するフィルターのサブレイヤーの重要度を示す 値。 *subLayerWeight* 値が高いサブレイヤーにあるフィルターは、最初に呼び出されます。

`flags`

種類: **[UINT16](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

ネットワーク データを処理するときに吹き出しの [classifyFn2](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn2) 吹き出し関数が実行する必要があるアクションを指定するフラグ。 使用可能なフラグは次のとおりです。

| 値 | 意味 |
| --- | --- |
| FWPS\_FILTER\_FLAG\_CLEAR\_ACTION\_RIGHT | このフラグは、引き出し線の [classifyFn2](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn2) 吹き出し関数に対して、提案されたアクションのFWP\_ACTION\_BLOCKまたはFWP\_ACTION\_PERMITを返すときに、常にFWPS\_RIGHT\_ACTION\_WRITE フラグをクリアする必要があることを示します。 |
| FWPS\_FILTER\_FLAG\_PERMIT\_IF\_CALLOUT\_UNREGISTERED | このフラグは、吹き出しが登録されていない場合、引き出し線を許可フィルターとして扱う必要があることを吹き出しの [classifyFn2](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn2) 吹き出し関数に示します。 |

`numFilterConditions`

種類: **[UINT32](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

*filterCondition* が指す配列内の[FWPS_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter_condition0)構造体の数。 数値は 0 にすることができます。

`filterCondition`

種類: **[FWPS_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter_condition0)\***

[FWPS_FILTER_CONDITION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter_condition0)構造体の配列へのポインター。 これらの構造体は、フィルターの実行時フィルター条件を定義します。 *numFilterConditions* が 0 の場合、このポインターは NULL になります。

`action`

種類: **[FWPS_ACTION0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_action0)**

フィルターのすべてのフィルター条件が true の場合にフィルターが実行する必要があるアクションを指定します。

`context`

型: **[UINT64](https://learn.microsoft.com/ja-jp/windows/win32/winprog/windows-data-types)**

フィルターに関連付けられているコンテキスト値。 吹き出しは、フィルターがフィルター エンジンに追加されるときに、引き出しドライバーの [classifyFn2](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn2) 吹き出し関数内から引き出しドライバーが指定したコンテキスト構造を指すこのメンバーを設定できます。 フィルター エンジンに対して不透明なこのコンテキスト構造は、引き出し線ドライバーの [classifyFn2](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn2) 吹き出し関数によって、フィルター エンジンによる呼び出し間のドライバー固有のデータまたは状態情報を保持するために使用できます**。**

`providerContext`

種類: **[FWPM_PROVIDER_CONTEXT3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context3)\***

プロバイダー コンテキストへのポインター。 [これは、FWPM_PROVIDER_CONTEXT3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context3) 構造体として書式設定されます。 フィルターで吹き出しが使用され、吹き出しに **FWPM\_CALLOUT\_FLAG\_USES\_PROVIDER\_CONTEXT** フラグが設定されている場合、このメンバーには、対応する [FWPM_FILTER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_filter0) 構造体のプロバイダー コンテキストが含まれます。 それ以外の場合、このメンバーは NULL です。

### 注釈

フィルター エンジンは、 **引** き出し線の **notifyFn3** と **classifyFn3** 吹き出し関数にFWPS\_FILTER3構造体へのポインターを渡します。

フィルターのアクションは、フィルターのすべてのフィルター条件が true の場合にのみ実行されます。 フィルターでフィルター条件が指定されていない場合、指定されたアクションは常に実行されます。

*providerContext* メンバーは、引き出しドライバーがベース フィルター エンジン (BFE) を呼び出さずにプロバイダー コンテキストを取得するためのメカニズムを提供します。

この構造体は、*providerContext* メンバーの[構造体FWPM_PROVIDER_CONTEXT3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context3)以前のバージョンと基本的に同じです。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpstypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter_condition0"} -->
## FWPS_FILTER_CONDITION0 (fwpstypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter_condition0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FWPS_FILTER_CONDITION0構造体は、フィルターの実行時フィルター条件を定義します。FWPS_FILTER_CONDITION0は特定のバージョンのFWPS_FILTER_CONDITIONであることに注意してください。

**FWPS\_FILTER\_CONDITION0**構造体は、フィルターの実行時フィルター条件を定義します。
**FWPS\_FILTER\_CONDITION0**は特定のバージョンのFWPS\_FILTER\_CONDITIONであることに**注意** **してください**。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。
### 構文

```cpp
typedef struct FWPS_FILTER_CONDITION0_ {
  UINT16               fieldId;
  UINT16               reserved;
  FWP_MATCH_TYPE       matchType;
  FWP_CONDITION_VALUE0 conditionValue;
} FWPS_FILTER_CONDITION0;
```

### メンバー

`fieldId`

このフィルター条件によってテストされるデータ フィールドのデータ フィールド識別子。 このメンバーの数値の意味は、 **layerId** メンバーによって指定されたフィルターレイヤーに固有です。 各フィルターレイヤーのデータ フィールド識別子の説明については、「 [データ フィールド識別子](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/data-field-identifiers)」を参照してください。

`reserved`

システムで使用するために予約されています。 吹き出しドライバーは、このメンバーを無視する必要があります。

`matchType`

フィルター処理条件が true かどうかを[チェック](https://learn.microsoft.com/ja-jp/previous-versions/windows/hardware/drivers/ff552437%28v=vs.85%29)するために、フィルター エンジンがデータ フィールドでテストする一致の種類を指定するFWP\_MATCH\_TYPE値。

`conditionValue`

データ フィールドのテスト対象の値を指定する[FWP_CONDITION_VALUE0構造体。](https://learn.microsoft.com/ja-jp/previous-versions/windows/hardware/drivers/ff552430%28v=vs.85%29)

### 解説

[FWPS_FILTER0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpstypes/ns-fwpstypes-fwps_filter0)構造体の **filterCondition** メンバーは、フィルターの実行時フィルター条件を指定するFWPS\_FILTER\_CONDITION0構造体の配列を指します。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista 以降で使用できます。 |
| **Header** | fwpstypes.h (Fwpsk.h を含む) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpstypes/ns-fwpstypes-fwps_inbound_fragment_metadata0"} -->
## FWPS_INBOUND_FRAGMENT_METADATA0 (fwpstypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_inbound_fragment_metadata0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FWPS_INBOUND_FRAGMENT_METADATA0構造体は、受信したパケット フラグメントのフラグメント データを記述します。FWPS_INBOUND_FRAGMENT_METADATA0は特定のバージョンのFWPS_INBOUND_FRAGMENT_METADATAであることに注意してください。

**FWPS\_INBOUND\_FRAGMENT\_METADATA0**構造体は、受信したパケット フラグメントのフラグメント データを記述します。
**FWPS\_INBOUND\_FRAGMENT\_METADATA0**は特定のバージョンのFWPS\_INBOUND\_FRAGMENT\_METADATAであることに**注意** **してください**。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。
### 構文

```cpp
typedef struct FWPS_INBOUND_FRAGMENT_METADATA0_ {
  UINT32 fragmentIdentification;
  UINT16 fragmentOffset;
  ULONG  fragmentLength;
} FWPS_INBOUND_FRAGMENT_METADATA0;
```

### メンバー

`fragmentIdentification`

パケット フラグメントが属するパケットを識別する値。

`fragmentOffset`

パケットの先頭からのパケット フラグメントのオフセットをバイト単位で指定する 値。

`fragmentLength`

パケット フラグメントの長さをバイト単位で指定する 値。

### 注釈

FWPS\_INBOUND\_FRAGMENT\_METADATA0構造体には、フィルター エンジンが吹き出しの [classifyFn](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0) 吹き出し関数に渡すFWPS\_INCOMING\_METADATA\_VALUES0構造体の **currentMetadataValues** メンバーに[FWPS_METADATA_FIELD_FRAGMENT_DATA](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/ns-fwpsk-fwps_incoming_metadata_values0_) フラグが設定されている場合にのみ、有効なデータが含まれます。

### 要件

| 要件 | 値 |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista 以降で使用できます。 |
| **Header** | fwpstypes.h (Fwpsk.h を含む) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpstypes/ns-fwpstypes-fwps_incoming_value0"} -->
## FWPS_INCOMING_VALUE0 (fwpstypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_incoming_value0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FWPS_INCOMING_VALUE0構造体は、個々のデータ値を定義します。FWPS_INCOMING_VALUE0は特定のバージョンのFWPS_INCOMING_VALUEであることに注意してください。

**FWPS\_INCOMING\_VALUE0**構造体は、個々のデータ値を定義します。
**FWPS\_INCOMING\_VALUE0**は特定のバージョンのFWPS\_INCOMING\_VALUEであることに**注意** **してください**。 詳細については、「 [WFP Version-Independent 名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。
### 構文

```cpp
typedef struct FWPS_INCOMING_VALUE0_ {
  FWP_VALUE0 value;
} FWPS_INCOMING_VALUE0;
```

### メンバー

`value`

データ値を含む [FWP_VALUE0](https://learn.microsoft.com/ja-jp/previous-versions/windows/hardware/drivers/ff552450%28v=vs.85%29) 構造体。

### 解説

[FWPS_INCOMING_VALUES0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpstypes/ns-fwpstypes-fwps_incoming_values0)構造体には、吹き出しの [classifyFn](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0) 吹き出し関数に渡される受信データ値を含むFWPS\_INCOMING\_VALUE0構造体の配列へのポインターが含まれています。

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista 以降で使用できます。 |
| **Header** | fwpstypes.h (Fwpsk.h を含む) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpstypes/ns-fwpstypes-fwps_incoming_values0"} -->
## FWPS_INCOMING_VALUES0 (fwpstypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_incoming_values0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2018-12-05
- Summary: FWPS_INCOMING_VALUES0構造体は、フィルター エンジンによって吹き出しの classifyFn 吹き出し関数に渡されるデータ値を定義します。FWPS_INCOMING_VALUES0は特定のバージョンのFWPS_INCOMING_VALUESであることに注意してください。

**FWPS\_INCOMING\_VALUES0**構造体は、フィルター エンジンによって吹き出しの [classifyFn](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0) 吹き出し関数に渡されるデータ値を定義します。
**FWPS\_INCOMING\_VALUES0**は特定のバージョンのFWPS\_INCOMING\_VALUESであることに**注意** **してください**。 詳細については、「 [WFP Version-Independent名と特定のバージョンの Windows を対象](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/wfp-version-independent-names-and-targeting-specific-versions-of-windows) とする」を参照してください。
### 構文

```cpp
typedef struct FWPS_INCOMING_VALUES0_ {
  UINT16               layerId;
  UINT32               valueCount;
  FWPS_INCOMING_VALUE0 *incomingValue;
} FWPS_INCOMING_VALUES0;
```

### メンバー

`layerId`

データ値が取得されたフィルターレイヤーの実行時フィルターレイヤー識別子。 詳細については、「 [ランタイム フィルター レイヤー識別子](https://learn.microsoft.com/ja-jp/windows/desktop/FWP/management-filtering-layer-identifiers-)」を参照してください。

`valueCount`

**incomingValue** メンバーが指す配列内の[FWPS_INCOMING_VALUE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpstypes/ns-fwpstypes-fwps_incoming_value0)構造体の数。

`incomingValue`

データ値を含む [FWPS_INCOMING_VALUE0](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpstypes/ns-fwpstypes-fwps_incoming_value0) 構造体の配列へのポインター。

### 解説

フィルター エンジンは、FWPS\_INCOMING\_VALUES0構造体へのポインターを吹き出しの に渡します。

```
<a href="https://docs.microsoft.com/windows-hardware/drivers/ddi/content/fwpsk/nc-fwpsk-fwps_callout_classify_fn0">classifyFn</a> callout function. 
The values in this array depend on the **layerId**; each layer has an associated set of available indexes as outlined in the **FWPS_FIELDS_&lt;LAYER_ID&gt;** enumerations. 
For example, for the **ALE_AUTH_CONNECT_V4** layer, the available indexes are listed in the [FWPS_FIELDS_ALE_AUTH_CONNECT_V4 enumeration](windows-hardware/drivers/ddi/fwpsk/ne-fwpsk-fwps_fields_ale_auth_connect_v4_).
```

### 要件

| - | - |
| --- | --- |
| **サポートされている最小のクライアント** | Windows Vista 以降で使用できます。 |
| **ヘッダー** | fwpstypes.h (Fwpsk.h を含む) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu"} -->
## Fwpsu.h ヘッダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-05-23

このヘッダーは、Windows フィルター プラットフォームで使用されます。 詳細については、次を参照してください。

- [Windows フィルタリング プラットフォーム](https://learn.microsoft.com/ja-jp/windows/win32/api/_fwp/)

fwpsu.h には、次のプログラミング インターフェイスが含まれています。

### 関数

| - |
| --- |
| [FWPS_IS_L2_METADATA_FIELD_PRESENT](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwps_is_l2_metadata_field_present)TBD |
| [FWPS_IS_METADATA_FIELD_PRESENT](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwps_is_metadata_field_present)TBD |
| [FwpsAleEndpointCreateEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointcreateenumhandle0)他のアプリケーション層適用 (ALE) エンドポイント関数と共に使用してエンドポイント データを列挙できるハンドルを作成します。 |
| [FwpsAleEndpointDestroyEnumHandle0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointdestroyenumhandle0)FwpsAleEndpointCreateEnumHandle0 を呼び出して作成されたエンドポイント列挙ハンドルを破棄します。 |
| [FwpsAleEndpointEnum0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointenum0)アプリケーション層強制 (ALE) エンドポイントを列挙します。 |
| [FwpsAleEndpointGetById0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointgetbyid0)アプリケーション層の適用 (ALE) エンドポイントに関する情報を取得します。 |
| [FwpsAleEndpointGetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointgetsecurityinfo0)アプリケーション層強制 (ALE) エンドポイント列挙セッションに関するセキュリティ情報を取得します。 |
| [FwpsAleEndpointSetSecurityInfo0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsaleendpointsetsecurityinfo0)アプリケーション層適用 (ALE) エンドポイント列挙セッションに関するセキュリティ情報を設定します。 |
| [FwpsOpenToken0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nf-fwpsu-fwpsopentoken0)アクセス トークンを開きます。 |

### コールバック関数

| - |
| --- |
| [FWPS_CALLOUT_BOOTTIME_CALLOUT_DELETE_NOTIFY_FN0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_boottime_callout_delete_notify_fn0)TBD |
| [FWPS_CALLOUT_CLASSIFY_FN0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_classify_fn0)フィルター エンジンは、吹き出しによって処理されるデータがある場合は常に、吹き出しの classifyFn0 吹き出し関数を呼び出します。 |
| [FWPS_CALLOUT_CLASSIFY_FN1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_classify_fn1)フィルター エンジンは、吹き出しによって処理されるデータがある場合は常に、吹き出しの classifyFn1 吹き出し関数を呼び出します。 |
| [FWPS_CALLOUT_CLASSIFY_FN2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_classify_fn2)フィルター エンジンは、吹き出しによって処理されるデータがある場合は常に、吹き出しの classifyFn2 吹き出し関数を呼び出します。 |
| [FWPS_CALLOUT_CLASSIFY_FN3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_classify_fn3)TBD |
| [FWPS_CALLOUT_FLOW_DELETE_NOTIFY_FN0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_flow_delete_notify_fn0)フィルター エンジンは、吹き出しの flowDeleteFn 吹き出し関数を呼び出して、吹き出しによって処理されているデータ フローが終了していることを吹き出しに通知します。 |
| [FWPS_CALLOUT_NOTIFY_FN0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_notify_fn0)フィルター エンジンは、吹き出しの notifyFn0 吹き出し関数を呼び出して、引き出し線に関連付けられているイベントについて吹き出しドライバーに通知します。 |
| [FWPS_CALLOUT_NOTIFY_FN1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_notify_fn1)フィルター エンジンは、吹き出しの **notifyFn1** 吹き出し関数を呼び出して、引き出し線に関連付けられているイベントについて吹き出しドライバーに通知します。 |
| [FWPS_CALLOUT_NOTIFY_FN2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_notify_fn2)フィルター エンジンは、吹き出しの notifyFn2 吹き出し関数を呼び出して、引き出し線に関連付けられているイベントについて吹き出しドライバーに通知します。 |
| [FWPS_CALLOUT_NOTIFY_FN3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_notify_fn3)TBD |

### 構造

| - |
| --- |
| [FWPS_INCOMING_METADATA_VALUES0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ns-fwpsu-fwps_incoming_metadata_values0)フィルター エンジンが吹き出しの classifyFn 吹き出し関数に渡すメタデータ値を定義します。 |

### 列挙

| - |
| --- |
| [FWPS_BUILTIN_LAYERS](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_builtin_layers)組み込みの実行時フィルターレイヤー識別子を指定する定数を定義します。 それぞれは、ローカル一意識別子 (LUID) で表されます。これは、サイズが 64 ビットです。 |
| [FWPS_FIELDS_ALE_AUTH_CONNECT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_connect_v4)FWPS\_LAYER\_ALE\_AUTH\_CONNECT\_V4およびFWPS\_LAYER\_ALE\_AUTH\_CONNECT\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_AUTH_CONNECT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_connect_v6)FWPS\_LAYER\_ALE\_AUTH\_CONNECT\_V6およびFWPS\_LAYER\_ALE\_AUTH\_CONNECT\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_AUTH_LISTEN_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_listen_v4)FWPS\_LAYER\_ALE\_AUTH\_LISTEN\_V4およびFWPS\_LAYER\_ALE\_AUTH\_LISTEN\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_AUTH_LISTEN_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_listen_v6)FWPS\_LAYER\_ALE\_AUTH\_LISTEN\_V6およびFWPS\_LAYER\_ALE\_AUTH\_LISTEN\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_AUTH_RECV_ACCEPT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_recv_accept_v4)FWPS\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4およびFWPS\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_AUTH_RECV_ACCEPT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_auth_recv_accept_v6)FWPS\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V6およびFWPS\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_BIND_REDIRECT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_bind_redirect_v4)FWPS\_LAYER\_ALE\_BIND\_REDIRECT\_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_BIND_REDIRECT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_bind_redirect_v6)FWPS\_LAYER\_ALE\_BIND\_REDIRECT\_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_CONNECT_REDIRECT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_connect_redirect_v4)FWPS\_LAYER\_ALE\_CONNECT\_REDIRECT\_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_CONNECT_REDIRECT_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_connect_redirect_v6)FWPS\_LAYER\_ALE\_CONNECT\_REDIRECT\_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_ENDPOINT_CLOSURE_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_endpoint_closure_v4)FWPS\_LAYER\_ALE\_ENDPOINT\_CLOSURE\_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_ENDPOINT_CLOSURE_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_endpoint_closure_v6)FWPS\_LAYER\_ALE\_ENDPOINT\_CLOSURE\_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_ALE_FLOW_ESTABLISHED_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_ale_flow_established_v4)FWPS\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V4およびFWPS\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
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
| [FWPS_FIELDS_INBOUND_ICMP_ERROR_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_icmp_error_v4)FWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V4およびFWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INBOUND_ICMP_ERROR_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_icmp_error_v6)FWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V6およびFWPS\_LAYER\_INBOUND\_ICMP\_ERROR\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INBOUND_IPPACKET_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_ippacket_v4)FWPS\_LAYER\_INBOUND\_IPPACKET\_V4およびFWPS\_LAYER\_INBOUND\_IPPACKET\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INBOUND_IPPACKET_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_ippacket_v6)FWPS\_LAYER\_INBOUND\_IPPACKET\_V6レイヤーとFWPS\_LAYER\_INBOUND\_IPPACKET\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INBOUND_MAC_FRAME_ETHERNET](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_mac_frame_ethernet)FWPS\_LAYER\_INBOUND\_MAC\_FRAME\_ETHERNETランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INBOUND_MAC_FRAME_NATIVE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_mac_frame_native)FWPS\_LAYER\_INBOUND\_MAC\_FRAME\_ETHERNETランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_INBOUND_MAC_FRAME_NATIVE_FAST](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_mac_frame_native_fast)TBD |
| [FWPS_FIELDS_INBOUND_RESERVED2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_reserved2)内部使用のために予約されている値を持つ列挙型。 |
| [FWPS_FIELDS_INBOUND_TRANSPORT_FAST](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_inbound_transport_fast)TBD |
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
| [FWPS_FIELDS_OUTBOUND_ICMP_ERROR_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_icmp_error_v4)FWPS\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V4およびFWPS\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_ICMP_ERROR_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_icmp_error_v6)FWPS\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V6およびFWPS\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_IPPACKET_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_ippacket_v4)FWPS\_LAYER\_OUTBOUND\_IPPACKET\_V4およびFWPS\_LAYER\_OUTBOUND\_IPPACKET\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_IPPACKET_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_ippacket_v6)FWPS\_LAYER\_OUTBOUND\_IPPACKET\_V6およびFWPS\_LAYER\_OUTBOUND\_IPPACKET\_V6\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_MAC_FRAME_ETHERNET](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_mac_frame_ethernet)FWPS\_LAYER\_OUTBOUND\_MAC\_FRAME\_ETHERNETランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_MAC_FRAME_NATIVE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_mac_frame_native)FWPS\_LAYER\_OUTBOUND\_MAC\_FRAME\_NATIVEランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_MAC_FRAME_NATIVE_FAST](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_mac_frame_native_fast)TBD |
| [FWPS_FIELDS_OUTBOUND_NETWORK_POLICY_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_network_policy_v4)FWPS\_LAYER\_OUTBOUND\_NETWORK\_CONNECTION\_POLICY\_V4ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_NETWORK_POLICY_V6](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_network_policy_v6)FWPS\_LAYER\_OUTBOUND\_NETWORK\_CONNECTION\_POLICY\_V6ランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
| [FWPS_FIELDS_OUTBOUND_TRANSPORT_FAST](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_transport_fast)TBD |
| [FWPS_FIELDS_OUTBOUND_TRANSPORT_V4](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-fwps_fields_outbound_transport_v4)FWPS\_LAYER\_OUTBOUND\_TRANSPORT\_V4およびFWPS\_LAYER\_OUTBOUND\_TRANSPORT\_V4\_DISCARDランタイム フィルター レイヤーのデータ フィールド識別子を指定します。 |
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
| [INET_DISCARD_REASON](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-inet_discard_reason)データがトランスポート 層の 1 つによって破棄される可能性のある理由を定義します。 |
| [IP_DISCARD_REASON](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ne-fwpsu-ip_discard_reason)ネットワーク レイヤーの 1 つによってデータが破棄される可能性のある理由を定義します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_boottime_callout_delete_notify_fn0"} -->
## FWPS_CALLOUT_BOOTTIME_CALLOUT_DELETE_NOTIFY_FN0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_boottime_callout_delete_notify_fn0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-06-07
- Summary: TBD

TBD

### 構文

```cpp
FWPS_CALLOUT_BOOTTIME_CALLOUT_DELETE_NOTIFY_FN0 FwpsCalloutBoottimeCalloutDeleteNotifyFn0;

void FwpsCalloutBoottimeCalloutDeleteNotifyFn0(
  UINT32 calloutId
)
{...}
```

### パラメーター

`calloutId`

TBD

### 戻り値

なし

### 必要条件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_classify_fn0"} -->
## FWPS_CALLOUT_CLASSIFY_FN0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_classify_fn0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-06-07
- Summary: フィルター エンジンは、吹き出しによって処理されるデータがある場合は常に、吹き出しの classifyFn0 吹き出し関数を呼び出します。

フィルター エンジンは、吹き出しによって処理されるデータがある場合は常に、吹き出しの **classifyFn0** 吹き出し関数を呼び出します。

注意

**classifyFn0** は、Windows Vista 以降で使用される **classifyFn** の特定のバージョンです。 詳細については、「 [WFP のバージョンに依存しない名前」と「特定のバージョンの Windows を対象とする](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows)」を参照してください。 Windows 8 の場合、 **classifyFn2** を使用できます。 Windows 7 の場合、 **classifyFn1** を使用できます。

### 構文

```cpp
FWPS_CALLOUT_CLASSIFY_FN0 FwpsCalloutClassifyFn0;

void FwpsCalloutClassifyFn0(
  const FWPS_INCOMING_VALUES0 *inFixedValues,
  const FWPS_INCOMING_METADATA_VALUES0 *inMetaValues,
  void *layerData,
  const FWPS_FILTER0 *filter,
  UINT64 flowContext,
  FWPS_CLASSIFY_OUT0 *classifyOut
)
{...}
```

### パラメーター

`inFixedValues`

[FWPS_INCOMING_VALUES0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_incoming_values0)構造体へのポインター。 この構造体には、フィルター処理されるレイヤーの各データ フィールドの値が含まれます。

`inMetaValues`

[FWPS_INCOMING_METADATA_VALUES0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ns-fwpsu-fwps_incoming_metadata_values0)構造体へのポインター。 この構造体には、フィルター処理されるレイヤーの各メタデータ フィールドの値が含まれます。

`layerData`

フィルター処理されるレイヤーの生データを記述する構造体へのポインター。 このパラメーターは、フィルター処理されるレイヤーと**、classifyFn0** 吹き出し関数が呼び出される条件に応じて **NULL** になる場合があります。 ストリーム レイヤーの場合、このパラメーターは **FWPS\_STREAM\_CALLOUT\_IO\_PACKET0** 構造体を指します。 他のすべてのレイヤーについて、このパラメーターは **NULL** でない場合**、NET\_BUFFER\_LIST**構造体を指します。

`filter`

[FWPS_FILTER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter0)構造体へのポインター。 この構造体では、フィルターのアクションの吹き出しを指定するフィルターについて説明します。

`flowContext`

データ フローに関連付けられているコンテキストを含む UINT64 型の変数。 データ フローに関連付けられているコンテキストがない場合、このパラメーターは 0 です。 データ フローをサポートしていないフィルター レイヤーで吹き出しがフィルター エンジンに追加された場合、 **classifyFn0** 吹き出し関数はこのパラメーターを無視する必要があります。

`classifyOut`

**classifyFn0** 吹き出し関数が呼び出し元に返すデータを受け取る[FWPS_CLASSIFY_OUT0構造体への](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_classify_out0)ポインター。

### 戻り値

なし

### 解説

吹き出しドライバーは **、FwpsCalloutRegister0** 関数を呼び出すことによって、吹き出しの吹き出し関数をフィルター エンジンに登録します。

フィルター エンジンは、フィルターのアクションの吹き出しを指定するフィルター エンジンのフィルターに対して、すべてのテスト条件が true の場合に処理されるデータを含む吹き出しの **classifyFn0** 吹き出し関数を呼び出します。

吹き出しの **classifyFn0** 吹き出し関数は、次のいずれかの状況で **、FWPS\_CLASSIFY\_OUT0** 構造体の *rights* メンバーの [FWPS_RIGHT_ACTION_WRITE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_classify_out0) フラグをクリアする必要があります。

- **classifyFn0** 吹き出し関数が**、FWPS\_CLASSIFY\_OUT0**構造体の *actionType* メンバーを**FWP\_ACTION\_BLOCK**に設定する場合。
- **classifyFn0** 吹き出し関数が**FWPS\_CLASSIFY\_OUT0**構造体の *actionType* メンバーを**FWP\_ACTION\_PERMIT**に設定し、**FWPS\_FILTER0**構造体の *flags* メンバーに [FWPS_FILTER_FLAG_CLEAR_ACTION_RIGHT](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter0) フラグを設定する場合。
- 吹き出しが**、FwpsReferenceNetBufferList0** 関数の呼び出しで *intendToModify* パラメーターを **TRUE** に設定して、複製されたネット バッファー リストを変更することを示した場合。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_classify_fn1"} -->
## FWPS_CALLOUT_CLASSIFY_FN1 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_classify_fn1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-06-07
- Summary: フィルター エンジンは、吹き出しによって処理されるデータがある場合は常に、吹き出しの classifyFn1 吹き出し関数を呼び出します。

フィルター エンジンは、吹き出しによって処理されるデータがある場合は常に、吹き出しの **classifyFn1** 吹き出し関数を呼び出します。

注意

**classifyFn1** は、Windows 7 以降で使用される **classifyFn** の特定のバージョンです。 詳細については、「 [WFP のバージョンに依存しない名前」と「特定のバージョンの Windows を対象とする](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows)」を参照してください。 Windows 8 の場合、 **classifyFn2** を使用できます。 Windows Vista の場合、 **classifyFn0** を使用できます。

### 構文

```cpp
FWPS_CALLOUT_CLASSIFY_FN1 FwpsCalloutClassifyFn1;

void FwpsCalloutClassifyFn1(
  const FWPS_INCOMING_VALUES0 *inFixedValues,
  const FWPS_INCOMING_METADATA_VALUES0 *inMetaValues,
  void *layerData,
  const void *classifyContext,
  const FWPS_FILTER1 *filter,
  UINT64 flowContext,
  FWPS_CLASSIFY_OUT0 *classifyOut
)
{...}
```

### パラメーター

`inFixedValues`

[FWPS_INCOMING_VALUES0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_incoming_values0)構造体へのポインター。 この構造体には、フィルター処理されるレイヤーの各データ フィールドの値が含まれます。

`inMetaValues`

[FWPS_INCOMING_METADATA_VALUES0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ns-fwpsu-fwps_incoming_metadata_values0)構造体へのポインター。 この構造体には、フィルター処理されるレイヤーの各メタデータ フィールドの値が含まれます。

`layerData`

フィルター処理されるレイヤーの生データを記述する構造体へのポインター。 このパラメーターは、フィルター処理されるレイヤーと**、classifyFn1** 吹き出し関数が呼び出される条件に応じて **NULL** になる場合があります。 ストリーム レイヤーの場合、このパラメーターは **FWPS\_STREAM\_CALLOUT\_IO\_PACKET0** 構造体を指します。 他のすべてのレイヤーについて、このパラメーターは **NULL** でない場合**、NET\_BUFFER\_LIST**構造体を指します。

`classifyContext`

フィルター エンジンによって引き出しドライバーに関連付けられているコンテキスト データへのポインター。

`filter`

[FWPS_FILTER1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter1)構造体へのポインター。 この構造体では、フィルターのアクションの吹き出しを指定するフィルターについて説明します。

`flowContext`

データ フローに関連付けられているコンテキストを含む UINT64 型の変数。 データ フローに関連付けられているコンテキストがない場合、このパラメーターは 0 です。 データ フローをサポートしていないフィルター レイヤーで吹き出しがフィルター エンジンに追加された場合、 **classifyFn1** 吹き出し関数はこのパラメーターを無視する必要があります。

`classifyOut`

**classifyFn1** 吹き出し関数が呼び出し元に返すデータを受け取る[FWPS_CLASSIFY_OUT0構造体への](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_classify_out0)ポインター。

### 戻り値

なし

### 解説

吹き出しドライバーは **、FwpsCalloutRegister1** 関数を呼び出すことによって、吹き出しの吹き出し関数をフィルター エンジンに登録します。

フィルター エンジンは、フィルターのアクションの吹き出しを指定するフィルター エンジンのフィルターに対してすべてのテスト条件が true の場合に、データを処理する吹き出しの **classifyFn1** 吹き出し関数を呼び出します。

吹き出しの **classifyFn1** 吹き出し関数は、次のいずれかの状況で **、FWPS\_CLASSIFY\_OUT0** 構造体の *rights* メンバーの [FWPS_RIGHT_ACTION_WRITE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_classify_out0) フラグをクリアする必要があります。

- **classifyFn1** 吹き出し関数が**、FWPS\_CLASSIFY\_OUT0**構造体の *actionType* メンバーを**FWP\_ACTION\_BLOCK**に設定する場合。
- **classifyFn1** 吹き出し関数が**FWPS\_CLASSIFY\_OUT0**構造体の *actionType* メンバーを**FWP\_ACTION\_PERMIT**に設定し、**FWPS\_FILTER1**構造体の *flags* メンバーに [FWPS_FILTER_FLAG_CLEAR_ACTION_RIGHT](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter1) フラグを設定する場合。
- 吹き出しが**、FwpsReferenceNetBufferList0** 関数の呼び出しで *intendToModify* パラメーターを **TRUE** に設定して、複製されたネット バッファー リストを変更することを示した場合。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_classify_fn2"} -->
## FWPS_CALLOUT_CLASSIFY_FN2 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_classify_fn2
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-06-07
- Summary: フィルター エンジンは、吹き出しによって処理されるデータがある場合は常に、吹き出しの classifyFn2 吹き出し関数を呼び出します。

フィルター エンジンは、吹き出しによって処理されるデータがある場合は常に、吹き出しの **classifyFn2** 吹き出し関数を呼び出します。

注意

**classifyFn2** は、Windows 8 以降で使用される **classifyFn** の特定のバージョンです。 詳細については、「 [WFP のバージョンに依存しない名前」および「特定のバージョンの Windows を対象とする](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows)」を参照してください。 Windows 7 の場合、 **classifyFn1** を使用できます。 Windows Vista の場合、 **classifyFn0** を使用できます。

### 構文

```cpp
FWPS_CALLOUT_CLASSIFY_FN2 FwpsCalloutClassifyFn2;

void FwpsCalloutClassifyFn2(
  const FWPS_INCOMING_VALUES0 *inFixedValues,
  const FWPS_INCOMING_METADATA_VALUES0 *inMetaValues,
  void *layerData,
  const void *classifyContext,
  const FWPS_FILTER2 *filter,
  UINT64 flowContext,
  FWPS_CLASSIFY_OUT0 *classifyOut
)
{...}
```

### パラメーター

`inFixedValues`

[FWPS_INCOMING_VALUES0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_incoming_values0)構造体へのポインター。 この構造体には、フィルター処理されるレイヤーの各データ フィールドの値が含まれます。

`inMetaValues`

[FWPS_INCOMING_METADATA_VALUES0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ns-fwpsu-fwps_incoming_metadata_values0)構造体へのポインター。 この構造体には、フィルター処理されるレイヤーの各メタデータ フィールドの値が含まれます。

`layerData`

フィルター処理されるレイヤーの生データを記述する構造体へのポインター。 このパラメーターは、フィルター処理されるレイヤーと**、classifyFn2** 吹き出し関数が呼び出される条件に応じて **NULL** になる場合があります。 ストリーム レイヤーの場合、このパラメーターは **FWPS\_STREAM\_CALLOUT\_IO\_PACKET0** 構造体を指します。 他のすべてのレイヤーについて、このパラメーターは **NULL** でない場合**、NET\_BUFFER\_LIST**構造体を指します。

`classifyContext`

フィルター エンジンによって引き出しドライバーに関連付けられているコンテキスト データへのポインター。

`filter`

[FWPS_FILTER2](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter2)構造体へのポインター。 この構造体は、フィルターのアクションの吹き出しを指定するフィルターを記述します。

`flowContext`

データ フローに関連付けられているコンテキストを含む UINT64 型の変数。 データ フローに関連付けられているコンテキストがない場合、このパラメーターは 0 になります。 データ フローをサポートしていないフィルター レイヤーで吹き出しをフィルター エンジンに追加する場合、 **classifyFn2** 吹き出し関数はこのパラメーターを無視する必要があります。

`classifyOut`

**classifyFn2** 吹き出し関数が呼び出し元に返すデータを受け取る[FWPS_CLASSIFY_OUT0構造体への](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_classify_out0)ポインター。

### 戻り値

なし

### 解説

吹き出しドライバーは、 **FwpsCalloutRegister2** 関数を呼び出すことによって、吹き出しの吹き出し関数をフィルター エンジンに登録します。

フィルター エンジンは、フィルターのアクションの吹き出しを指定するフィルター エンジンのフィルターに対して、すべてのテスト条件が true の場合に処理されるデータを含む吹き出しの **classifyFn2** 吹き出し関数を呼び出します。

吹き出しの **classifyFn1** 吹き出し関数は、次のいずれかの状況で[、FWPS_CLASSIFY_OUT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_classify_out0)構造体の*権限*メンバーのFWPS\_RIGHT\_ACTION\_WRITE フラグをクリアする必要があります。

- **classifyFn1** 吹き出し関数が**、FWPS\_CLASSIFY\_OUT0**構造体の *actionType* メンバーを**FWP\_ACTION\_BLOCK**に設定する場合。
- **classifyFn1** 吹き出し関数が**FWPS\_CLASSIFY\_OUT0**構造体の *actionType* メンバーを**FWP\_ACTION\_PERMIT**に設定し、**FWPS\_FILTER\_FLAG\_CLEAR\_ACTION\_RIGHT** フラグが[FWPS_FILTER1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter1)構造体の *flags* メンバーに設定されている場合。
- **FwpsReferenceNetBufferList0** 関数の呼び出しで *intendToModify* パラメーターを **TRUE** に設定して、複製ネット バッファー リストを変更することを示す吹き出しがある場合。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_classify_fn3"} -->
## FWPS_CALLOUT_CLASSIFY_FN3 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_classify_fn3
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-06-07
- Summary: TBD

コールアウト フィルターが一致したときに分類中に呼び出されるコールバック関数のバージョン 3。 違いは、このコールバックが [FWPS_FILTER3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter3) 構造体を返す点です。

### 構文

```cpp
FWPS_CALLOUT_CLASSIFY_FN3 FwpsCalloutClassifyFn3;

void FwpsCalloutClassifyFn3(
  const FWPS_INCOMING_VALUES0 *inFixedValues,
  const FWPS_INCOMING_METADATA_VALUES0 *inMetaValues,
  void *layerData,
  const void *classifyContext,
  const FWPS_FILTER3 *filter,
  UINT64 flowContext,
  FWPS_CLASSIFY_OUT0 *classifyOut
)
{...}
```

### パラメーター

`inFixedValues`

[FWPS_INCOMING_VALUES0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_incoming_values0)構造体へのポインター。 この構造体には、フィルター処理されるレイヤーの各データ フィールドの値が含まれます。

`inMetaValues`

[FWPS_INCOMING_METADATA_VALUES0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/ns-fwpsu-fwps_incoming_metadata_values0)構造体へのポインター。 この構造体には、フィルター処理されるレイヤーの各メタデータ フィールドの値が含まれます。

`layerData`

フィルター処理されるレイヤーの生データを記述する構造体へのポインター。 フィルター処理されるレイヤーと **classifyFn3** 吹き出し関数が呼び出される条件によっては、このパラメーターは **NULL** になる場合があります。 ストリーム レイヤーの場合、このパラメーターは **FWPS\_STREAM\_CALLOUT\_IO\_PACKET0** 構造体を指します。 他のすべてのレイヤーについて、このパラメーターは **NULL** でない場合**、NET\_BUFFER\_LIST**構造体を指します。

`classifyContext`

フィルター エンジンによって引き出しドライバーに関連付けられているコンテキスト データへのポインター。

`filter`

[FWPS_FILTER3](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter3)構造体へのポインター。 この構造体では、フィルターのアクションの吹き出しを指定するフィルターについて説明します。

`flowContext`

データ フローに関連付けられているコンテキストを含む UINT64 型の変数。 データ フローに関連付けられているコンテキストがない場合、このパラメーターは 0 です。 データ フローをサポートしていないフィルター レイヤーで吹き出しがフィルター エンジンに追加された場合、 **classifyFn3** 吹き出し関数はこのパラメーターを無視する必要があります。

`classifyOut`

**classifyFn3** 吹き出し関数が呼び出し元に返すデータを受け取る[FWPS_CLASSIFY_OUT0構造体への](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_classify_out0)ポインター。

### 戻り値

なし

### 解説

吹き出しドライバーは **、FwpsCalloutRegister2** 関数を呼び出すことによって、吹き出しの吹き出し関数をフィルター エンジンに登録します。

フィルター エンジンは、フィルターのアクションの吹き出しを指定するフィルター エンジンのフィルターに対してすべてのテスト条件が true の場合に、データを処理する吹き出しの **classifyFn3** 吹き出し関数を呼び出します。

吹き出しの **classifyFn1** 吹き出し関数は、次のいずれかの状況で **、FWPS\_CLASSIFY\_OUT0** 構造体の *rights* メンバーの [FWPS_RIGHT_ACTION_WRITE](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_classify_out0) フラグをクリアする必要があります。

- **classifyFn1** 吹き出し関数が**、FWPS\_CLASSIFY\_OUT0**構造体の *actionType* メンバーを**FWP\_ACTION\_BLOCK**に設定する場合。
- **classifyFn1** 吹き出し関数が**、FWPS\_CLASSIFY\_OUT0**構造体の *actionType* メンバーを**FWP\_ACTION\_PERMIT**に設定し、**FWPS\_FILTER3**構造体の *flags* メンバーに[FWPS_FILTER_FLAG_CLEAR_ACTION_RIGHT](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter3)フラグを設定する場合。
- 吹き出しが**、FwpsReferenceNetBufferList0** 関数の呼び出しで *intendToModify* パラメーターを **TRUE** に設定して、複製されたネット バッファー リストを変更することを示した場合。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_flow_delete_notify_fn0"} -->
## FWPS_CALLOUT_FLOW_DELETE_NOTIFY_FN0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_flow_delete_notify_fn0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-06-07
- Summary: フィルター エンジンは、吹き出しの flowDeleteFn 吹き出し関数を呼び出して、吹き出しによって処理されているデータ フローが終了していることを吹き出しに通知します。

フィルター エンジンは、吹き出しの **flowDeleteFn** 吹き出し関数を呼び出して、吹き出しによって処理されているデータ フローが終了していることを吹き出しに通知します。

### 構文

```cpp
FWPS_CALLOUT_FLOW_DELETE_NOTIFY_FN0 FwpsCalloutFlowDeleteNotifyFn0;

void FwpsCalloutFlowDeleteNotifyFn0(
  UINT16 layerId,
  UINT32 calloutId,
  UINT64 flowContext
)
{...}
```

### パラメーター

`layerId`

データ フローが終了するフィルターレイヤーのランタイム識別子。 詳細については、「 [レイヤー識別子のフィルター処理](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-)」を参照してください。

`calloutId`

フィルター エンジンの吹き出しの実行時識別子。 これは、吹き出しドライバーが **FwpsCalloutRegister0 または FwpsCalloutRegister1** 関数を呼び出して吹き出しをフィルター エンジンに登録したときに返された識別子と同じです。

`flowContext`

**FwpsFlowAssociateContext0** 関数の呼び出しによってデータ フローに関連付けられた最新のコンテキスト。

### 戻り値

なし

### 解説

コールアウト ドライバーは、 **FwpsCalloutRegister0** または **FwpsCalloutRegister1** 関数を呼び出すことによって、吹き出しの吹き出し関数をフィルター エンジンに登録します。

フィルター エンジンは、データ フローを終了するときに吹き出しの flowDeleteFn 吹き出し関数を呼び出して、吹き出しがデータ フローに関連付けられているコンテキストをクリーンアップできるようにします。 たとえば、この吹き出し関数は、最初に **classifyFn** が呼び出されることなく、RST から突然停止した後に呼び出されます。 フィルター エンジンは、吹き出しドライバーがデータ フローにコンテキストを関連付ける場合にのみ、この引き出し関数を呼び出します。 データ フローが終了すると、フィルター エンジンによってコンテキストがデータ フローから自動的に削除されます。

フィルター エンジンは、吹き出しの *flowDeleteFn* 吹き出し関数を呼び出します。これは、データ フローをサポートするフィルター レイヤーで吹き出しがフィルター エンジンに以前に追加され、吹き出しドライバーがコンテキストを処理するデータ フローに関連付ける場合のみです。 吹き出しドライバーが、引き出し線が処理するデータ フローにコンテキストを関連付けなかった場合は、吹き出しの *flowDeleteFn* 吹き出し関数を実装しないでください。 この状況では、引き出し線ドライバーは、フィルター エンジンに吹き出しを登録するときに、**FWPS\_CALLOUT0**構造体の *flowDeleteFn* メンバーを **NULL** に設定する必要があります。

**FWPS\_CALLOUT\_FLOW\_DELETE\_NOTIFY\_FN0**型は、次のように *flowDeleteFn* 関数へのポインターとして定義されます。

```cpp
typedef void (NTAPI *FWPS_CALLOUT_FLOW_DELETE_NOTIFY_FN0) flowDeleteFn
```

フィルター エンジンは、IRQL &lt;= DISPATCH\_LEVELで吹き出しの *flowDeleteFn* 吹き出し関数を呼び出します。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_notify_fn0"} -->
## FWPS_CALLOUT_NOTIFY_FN0 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_notify_fn0
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-06-07
- Summary: フィルター エンジンは、吹き出しの notifyFn0 吹き出し関数を呼び出して、引き出し線に関連付けられているイベントについて吹き出しドライバーに通知します。

フィルター エンジンは、吹き出しの **notifyFn0** 吹き出し関数を呼び出して、引き出し線に関連付けられているイベントについて吹き出しドライバーに通知します。

注意

**notifyFn0** は、Windows Vista 以降で使用される **notifyFn** の特定のバージョンです。 詳細については、「 [WFP のバージョンに依存しない名前」および「特定のバージョンの Windows を対象とする](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows)」を参照してください。 Windows 8 の場合、 **notifyFn2** を使用できます。 Windows 7 の場合、 **notifyFn1** を使用できます。

### 構文

```cpp
FWPS_CALLOUT_NOTIFY_FN0 FwpsCalloutNotifyFn0;

NTSTATUS FwpsCalloutNotifyFn0(
  FWPS_CALLOUT_NOTIFY_TYPE notifyType,
  const GUID *filterKey,
  FWPS_FILTER0 *filter
)
{...}
```

### パラメーター

`notifyType`

フィルター エンジンが吹き出しに送信する通知の種類を示す 値。 このパラメーターの有効な値は次のとおりです。

**FWPS\_CALLOUT\_NOTIFY\_ADD\_FILTER**。 フィルターのアクションの吹き出しを指定するフィルター エンジンにフィルターが追加されています。

**FWPS\_CALLOUT\_NOTIFY\_DELETE\_FILTER**。 フィルターのアクションの吹き出しを指定するフィルター エンジンからフィルターが削除されています。

**FWPS\_CALLOUT\_NOTIFY\_TYPE\_MAX**。 テスト目的の最大値。

`filterKey`

フィルターを追加または削除しているアプリケーションまたはドライバーによって指定された、フィルターの管理識別子へのポインター。 *notifyType* パラメーターが **FWPS\_CALLOUT\_NOTIFY\_DELETE\_FILTER** に設定されている場合は **NULL** にする必要があります。 詳細については、「解説」を参照してください。

`filter`

[FWPS_FILTER0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter0)構造体へのポインター。 この構造体は、フィルター エンジンに追加または削除されるフィルターを表します。

吹き出しの **notifyFn0** 吹き出し関数は、フィルターがフィルター エンジンに追加されたときに、この構造体の *コンテキスト* メンバーを、引き出しドライバーが指定したコンテキスト構造を指すよう設定できます。 このコンテキスト構造はフィルター エンジンに対して不透明であり、引き出し線ドライバーの **classifyFn0** 吹き出し関数で使用して、フィルター エンジンによる呼び出し間のドライバー固有のデータまたは状態情報を引き出しドライバーの **classifyFn0** 吹き出し関数に保持できます。

吹き出しの **notifyFn0** 吹き出し関数は、フィルター エンジンからフィルターが削除されたときに、フィルターに関連付けられている任意のコンテキストをクリーンアップできます。

### 戻り値

吹き出しの **notifyFn0** 関数は、次の **NTSTATUS** コードのいずれかを返します。

| リターン コード | 説明 |
| --- | --- |
| STATUS\_SUCCESS | 吹き出しドライバーは、フィルター エンジンからの通知を受け入れます。 |
| その他の状態コード | エラーが発生しました。 *notifyType* パラメーターが**FWPS\_CALLOUT\_NOTIFY\_ADD\_FILTER**場合、フィルターはフィルター エンジンに追加されません。 *notifyType* パラメーターが**FWPS\_CALLOUT\_NOTIFY\_DELETE\_FILTER**場合でも、フィルター はフィルター エンジンから削除されます。 |

### 注釈

吹き出しドライバーは、 **FwpsCalloutRegister0** 関数を呼び出すことによって、吹き出しの吹き出し関数をフィルター エンジンに登録します。

フィルター エンジンは、吹き出しの **notifyFn0** 吹き出し関数を呼び出して、引き出し線に関連付けられているイベントについて吹き出しドライバーに通知します。 吹き出しドライバーの **notifyFn0** 吹き出し関数が *notifyType* パラメーターで渡される通知の種類を認識しない場合、通知は無視され、 **STATUS\_SUCCESS**が返されます。

フィルターのアクションの吹き出しを指定するフィルターが既にフィルター エンジンに追加された後に、引き出し線ドライバーがフィルター エンジンに引き出し線を登録した場合、フィルター エンジンは引き出しドライバーの **notifyFn0** 吹き出し関数を呼び出して、既存のフィルターについて吹き出しを通知しません。 フィルター エンジンは、吹き出しドライバーの **notifyFn0** 吹き出し関数を呼び出して、フィルターのアクションの引き出し線を指定する新しいフィルターがフィルター エンジンに追加されたときに吹き出しを通知します。 このような場合、吹き出しの **notifyFn0** 吹き出し関数は、フィルターのアクションの吹き出しを指定するフィルター エンジン内のすべてのフィルターに対して呼び出されない場合があります。 吹き出しドライバーがフィルター エンジンの起動後に吹き出しを登録し、フィルターのアクションの吹き出しを指定するフィルター エンジン内のすべてのフィルターについて引き出し線を認識する必要がある場合、吹き出しドライバーは、フィルター エンジン内のすべてのフィルターを列挙し、フィルターのアクションの吹き出しを指定するフィルターの結果の一覧を並べ替えるために、適切な管理機能を呼び出す必要があります。 これらの [関数の呼び出しの詳細については、「他の Windows フィルター プラットフォーム関数](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/calling-other-windows-filtering-platform-functions) の呼び出し」を参照してください。

フィルターのアクションの吹き出しを指定するフィルターがフィルター エンジンから削除されると、フィルター エンジンは引き出しドライバーの **notifyFn0** 吹き出し関数を呼び出し、notifyType パラメーターにFWP\_CALLOUT\_NOTIFY\_DELETE\_FILTERを渡し、filterKey パラメーターに **NULL を** 渡します。 詳細については、「 [通知コールアウトの処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/processing-notify-callouts)」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_notify_fn1"} -->
## FWPS_CALLOUT_NOTIFY_FN1 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/api/fwpsu/nc-fwpsu-fwps_callout_notify_fn1
- Service: windows-api-desktop-tech / sdk-api-reference
- Article date: 2024-06-07
- Summary: フィルター エンジンは吹き出しの **notifyFn1** 吹き出し関数を呼び出して、吹き出しに関連付けられているイベントについてコールアウト ドライバーに通知します。

フィルター エンジンは、コールアウトの **notifyFn1** 吹き出し関数を呼び出して、引き出し線に関連付けられているイベントについてコールアウト ドライバーに通知します。

注意

**notifyFn1** は、Windows 7 以降で使用される **notifyFn** の特定のバージョンです。 詳細については、「 [WFP のバージョンに依存しない名前」と「特定のバージョンの Windows を対象とする](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows)」を参照してください。 Windows 8 の場合、 **notifyFn2** を使用できます。 Windows Vista の場合、 **notifyFn0** を使用できます。

### 構文

```cpp
FWPS_CALLOUT_NOTIFY_FN1 FwpsCalloutNotifyFn1;

NTSTATUS FwpsCalloutNotifyFn1(
  FWPS_CALLOUT_NOTIFY_TYPE notifyType,
  const GUID *filterKey,
  FWPS_FILTER1 *filter
)
{...}
```

### パラメーター

`notifyType`

フィルター エンジンが吹き出しに送信する通知の種類を示す 値。 このパラメーターの有効な値は次のとおりです。

**FWPS\_CALLOUT\_NOTIFY\_ADD\_FILTER**。 フィルターのアクションの吹き出しを指定するフィルター エンジンにフィルターが追加されています。

**FWPS\_CALLOUT\_NOTIFY\_DELETE\_FILTER**。 フィルターのアクションの吹き出しを指定するフィルター エンジンからフィルターが削除されています。

**FWPS\_CALLOUT\_NOTIFY\_TYPE\_MAX**。 テスト目的の最大値。

`filterKey`

フィルターを追加または削除しているアプリケーションまたはドライバーによって指定された、フィルターの管理識別子へのポインター。 *notifyType* パラメーターが **FWPS\_CALLOUT\_NOTIFY\_DELETE\_FILTER** に設定されている場合は **NULL にする**必要があります。 詳細については、「解説」を参照してください。

`filter`

[FWPS_FILTER1](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_filter1)構造体へのポインター。 この構造体は、フィルター エンジンに追加または削除されるフィルターについて説明します。

吹き出しの **notifyFn1** 吹き出し関数は、フィルターがフィルター エンジンに追加されるときに、この構造体の *コンテキスト* メンバーが引き出しドライバーから提供されるコンテキスト構造を指すよう設定できます。 このコンテキスト構造はフィルター エンジンに対して不透明であり、引き出しドライバーの **classifyFn1** 吹き出し関数によって、フィルター エンジンによる呼び出し間のドライバー固有のデータまたは状態情報を保持するために、吹き出しドライバーの **classifyFn1** 吹き出し関数で使用できます。

吹き出しの **notifyFn1** 吹き出し関数は、フィルター エンジンからフィルターが削除されたときに、フィルターに関連付けられている任意のコンテキストをクリーンアップできます。

### 戻り値

吹き出しの **notifyFn1** 関数は、次のいずれかの **NTSTATUS** コードを返します。

| リターン コード | 説明 |
| --- | --- |
| STATUS\_SUCCESS | 吹き出しドライバーは、フィルター エンジンからの通知を受け入れます。 |
| その他の状態コード | エラーが発生しました。 *notifyType* パラメーターが**FWPS\_CALLOUT\_NOTIFY\_ADD\_FILTER**されている場合、フィルターはフィルター エンジンに追加されません。 *notifyType* パラメーターが**FWPS\_CALLOUT\_NOTIFY\_DELETE\_FILTER**されている場合でも、フィルター はフィルター エンジンから削除されます。 |

### 注釈

吹き出しドライバーは **、FwpsCalloutRegister1** 関数を呼び出すことによって、吹き出しの吹き出し関数をフィルター エンジンに登録します。

フィルター エンジンは、コールアウトの **notifyFn1** 吹き出し関数を呼び出して、引き出し線に関連付けられているイベントについてコールアウト ドライバーに通知します。 吹き出しドライバーの **notifyFn1** 吹き出し関数が *notifyType* パラメーターで渡された通知の種類を認識しない場合は、通知を無視し、 **STATUS\_SUCCESS**を返します。

フィルター のアクションの吹き出しを指定するフィルターがフィルター エンジンに既に追加されている後に、引き出し線ドライバーがフィルター エンジンに引き出し線を登録する場合、フィルター エンジンは、既存のフィルターの吹き出しに関する吹き出しを通知する引き出しドライバーの **notifyFn1** 吹き出し関数を呼び出しません。 フィルター エンジンは、吹き出しドライバーの **notifyFn1** 吹き出し関数を呼び出して、フィルターのアクションの吹き出しを指定する新しいフィルターがフィルター エンジンに追加されたときに吹き出しを通知します。 このような場合、吹き出しの **notifyFn1** 吹き出し関数は、フィルターのアクションの吹き出しを指定するフィルター エンジン内のすべてのフィルターに対して呼び出されない場合があります。 吹き出しドライバーがフィルター エンジンの起動後に引き出し線を登録し、フィルターのアクションの吹き出しを指定するフィルター エンジン内のすべてのフィルターを引き出し線が認識する必要がある場合、吹き出しドライバーは、フィルター エンジン内のすべてのフィルターを列挙し、フィルターのアクションの吹き出しを指定するフィルターの結果の一覧を並べ替える適切な管理機能を呼び出す必要があります。 これらの関数 [の呼び出しの詳細については、「他の Windows フィルター プラットフォーム関数](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/calling-other-windows-filtering-platform-functions) の呼び出し」を参照してください。

フィルターのアクションの吹き出しを指定するフィルターがフィルター エンジンから削除されると、フィルター エンジンは引き出しドライバーの **notifyFn1** 吹き出し関数を呼び出し、notifyType パラメーターに FWP\_CALLOUT\_NOTIFY\_DELETE\_FILTERを渡し、filterKey パラメーターに **NULL を** 渡します。 詳細については、「 [通知コールアウトの処理](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/processing-notify-callouts)」を参照してください。

### 要件

| 要件 | 値 |
| --- | --- |
| **Header** | fwpsu.h |
<!-- /MSL-PAGE -->
