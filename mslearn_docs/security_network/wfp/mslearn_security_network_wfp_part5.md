# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Windows Filtering Platform (概要・プログラミングガイド) (part 5)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 64

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrulefilterbyprotocolport"} -->
## MSFT\_NetFirewallRuleFilterByProtocolPort クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrulefilterbyprotocolport
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: プロトコルまたはポートでWindowsファイアウォール規則をフィルター処理します。

プロトコルまたはポートでWindowsファイアウォール規則をフィルター処理します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallRuleFilterByProtocolPort : MSFT_NetFirewallRuleFilters
{
  MSFT_NetFirewallRule       REF GroupComponent;
  MSFT_NetProtocolPortFilter REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetFirewallRuleFilterByProtocolPort** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetFirewallRuleFilterByProtocolPort** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetFirewallRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ファイアウォール規則。
- PartComponent **の**
    - - データ型: **MSFT\_NetProtocolPortFilter**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

規則に適用されるプロトコル/ポート フィルター。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrulefilterbysecurity"} -->
## MSFT\_NetFirewallRuleFilterBySecurity クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrulefilterbysecurity
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク層のセキュリティによってWindowsファイアウォール規則をフィルター処理します。

ネットワーク層のセキュリティによってWindowsファイアウォール規則をフィルター処理します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallRuleFilterBySecurity : MSFT_NetFirewallRuleFilters
{
  MSFT_NetFirewallRule               REF GroupComponent;
  MSFT_NetNetworkLayerSecurityFilter REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetFirewallRuleFilterBySecurity** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetFirewallRuleFilterBySecurity** クラスには、次のプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetFirewallRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ファイアウォール規則。
- PartComponent **の**
    - - データ型: **MSFT\_NetNetworkLayerSecurityFilter**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

規則に適用されるセキュリティ フィルター。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrulefilterbyservice"} -->
## MSFT\_NetFirewallRuleFilterByService クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrulefilterbyservice
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: サービスによってWindowsファイアウォール規則Windowsフィルター処理します。

サービスによってWindowsファイアウォール規則Windowsフィルター処理します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallRuleFilterByService : MSFT_NetFirewallRuleFilters
{
  MSFT_NetFirewallRule  REF GroupComponent;
  MSFT_NetServiceFilter REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetFirewallRuleFilterByService** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetFirewallRuleFilterByService** クラスには、次のプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetFirewallRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ファイアウォール規則。
- PartComponent **の**
    - - データ型: **MSFT\_NetServiceFilter**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ルールに適用されるサービス フィルター。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrulefilters"} -->
## MSFT\_NetFirewallRuleFilters クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrulefilters
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ファイアウォール規則をフィルターに関連付けます。 このクラスのインスタンスは走査でき、関連付けられたフィルターの値は変更できますが、このクラスのインスタンスは作成または削除できません。

ファイアウォール規則をフィルターに関連付けます。 このクラスのインスタンスは走査でき、関連付けられたフィルターの値は変更できますが、このクラスのインスタンスは作成または削除できません。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallRuleFilters : MSFT_NetPolicyRuleFilters
{
  MSFT_NetFirewallRule REF GroupComponent;
};
```

### メンバーズ

**MSFT\_NetFirewallRuleFilters** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetFirewallRuleFilters** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetFirewallRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ファイアウォール規則。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallruleinprofile"} -->
## MSFT\_NetFirewallRuleInProfile クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallruleinprofile
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ファイアウォール規則を、そのプロファイルに関連付けます。

ファイアウォール規則を、そのプロファイルに関連付けます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallRuleInProfile : MSFT_NetRuleInProfile
{
  MSFT_NetFirewallRule    REF PartComponent;
  MSFT_NetFirewallProfile REF GroupComponent;
  uint16                      Priority;
};
```

### メンバーズ

**MSFT\_NetFirewallRuleInProfile** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetFirewallRuleInProfile** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetFirewallProfile**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ファイアウォール プロファイル。
- PartComponent **の**
    - - データ型: **MSFT\_NetFirewallRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ファイアウォール プロファイル。
- **優先度**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netgpo"} -->
## MSFT\_NetGPO クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netgpo
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このクラスにはインスタンスがありません。 ローカルにキャッシュされたグループ ポリシー オブジェクトを管理するために使用されます。

このクラスにはインスタンスがありません。 ローカルにキャッシュされたグループ ポリシー オブジェクトを管理するために使用されます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetGPO : CIM_SettingData
{
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**MSFT\_NetGPO** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetGPO** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| [**開く**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/open-msft-netgpo) | GPO を読み取り、結果をローカルにキャッシュする |
| [**保存**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/save-msft-netgpo) | ローカルのキャッシュされた GPO 情報を AD に書き戻す |

#### プロパティ

**MSFT\_NetGPO** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

CimInstance.ToString() で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

PolicyStore 内でこのインスタンスを一意に識別する文字列。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netikeauthproposal"} -->
## MSFT\_NetIKEAuthProposal クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netikeauthproposal
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 認証提案を表します。

認証提案を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetIKEAuthProposal : CIM_IKEProposal
{
};
```

### メンバーズ

**MSFT\_NetIKEAuthProposal** クラスはメンバーを定義しません。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netikeauthset"} -->
## MSFT\_NetIKEAuthSet クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netikeauthset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: SA のネゴシエート時に使用する優先順の認証スイートの一覧。

SA のネゴシエート時に使用する優先順の認証スイートの一覧。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetIKEAuthSet : CIM_IKEAction
{
  string RuleGroup;
  string DisplayName;
  string DisplayGroup;
  string Proposals[];
  uint16 PrimaryStatus;
  uint32 StatusCode;
  string Status;
  uint16 EnforcementStatus[];
  uint16 PolicyStoreSourceType;
  string PolicyStoreSource;
};
```

### メンバーズ

**MSFT\_NetIKEAuthSet** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetIKEAuthSet** クラスには、これらのプロパティがあります。

- **DisplayGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットが属するグループ。 このフィールドは RuleGroup の値に基づいており、このフィールドへの変更は無視されます。
- DisplayName **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットのローカライズされた名前。 このフィールドの値は、ElementName の値に基づいています。 このフィールドの変更は無視されます。
- **EnforcementStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得された場合は、ルールの現在の適用状態を記述します。

- **無効な** (0)
- **フル** (1)
- **FirewallOffInProfile** (2)
- **CategoryOff** (3)
- **DisabledObject** (4)
- **InactiveProfile** (5)
- **LocalAddressResolutionEmpty** (6)
- **RemoteAddressResolutionEmpty** (7)
- **LocalPortResolutionEmpty** (8)
- **RemotePortResolutionEmpty** (9)
- **InterfaceResolutionEmpty** (10)
- **ApplicationResolutionEmpty** (11)
- **RemoteMachineEmpty** (12)
- **RemoteUserEmpty** (13)
- **LocalGlobalOpenPortsDisallowed** (14)
- **LocalAuthorizedApplicationsDisallowed** (15)
- **LocalFirewallRulesDisallowed** (16)
- **LocalConsecRulesDisallowed** (17)
- **NotTargetPlatform** (18)
- **OptimizedOut** (19)
- **LocalUserEmpty** (20)
- **TransportMachinesEmpty** (21)
- **TunnelMachinesEmpty** (22)
- **TupleResolutionEmpty** (23)
- **PolicyStoreSource**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得され、TracePolicyStoreSource オプションが設定されている場合は、この規則の元の PolicyStore へのパスが含まれます。
- **PolicyStoreSourceType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得され、TracePolicyStoreSource オプションが設定されている場合、この規則の元の PolicyStore の種類が記述されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。 PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。 "OK" は、ManagedElement が正常に機能していることを示します。 "低下" は、ManagedElement が通常より低く機能していることを示します。 "Error" は、ManagedElement がエラー状態であることを示します。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約済み** (...)
- **ベンダー予約** (0x8000.. )
- **提案**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

優先順に、このセット内の提案。
- **RuleGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットが属するグループのロケールに依存しない名前。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ルールの詳細な状態 (文字列)。
- StatusCode **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

数値エラー コードとしてのルールの詳細な状態。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netikebasicauthproposal"} -->
## MSFT\_NetIKEBasicAuthProposal クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netikebasicauthproposal
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 認証提案を表します。 このクラスのインスタンスは、MSFT\_NetIKEP1AuthSet および MSFT\_NetIKEP2AuthSet 内の埋め込みインスタンスとしてのみ存在します。

認証提案を表します。 このクラスのインスタンスは、MSFT\_NetIKEP1AuthSetおよびMSFT\_NetIKEP2AuthSet内の埋め込みインスタンスとしてのみ存在します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetIKEBasicAuthProposal : MSFT_NetIKEAuthProposal
{
  uint16 AuthenticationMethod;
  uint64 MaxLifetimeSeconds;
  uint64 MaxLifetimeKilobytes;
  uint16 CipherAlgorithm;
  string OtherCipherAlgorithm;
  uint16 HashAlgorithm;
  string OtherHashAlgorithm;
  string OtherAuthenticationMethod;
  uint16 GroupId;
  string VendorID;
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**MSFT\_NetIKEBasicAuthProposal** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetIKEBasicAuthProposal** クラスには、次のプロパティがあります。

- **AuthenticationMethod**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

提案された認証を指定します。 メソッドの一覧は、RFC2409の付録 A から生成されました。 列挙体は RFC リストとは異なり、IKESAEndpoint.AuthenticationMethod の値と一致します。

- 事前共有キー**の ** (2)
- **匿名** (65001)
- **Kerberos (プリンシパルとしてのマシン)** (65002)
- **NTLM (プリンシパルとしてのマシン)** (65003)
- **Kerberos (プリンシパルとしてのユーザー)** (65004)
- **NTLM (プリンシパルとしてのユーザー)** (65005)
- **X.509 証明書 (プリンシパルとしてのマシン)** (65005)
- **X.509 証明書 (プリンシパルとしてのユーザー)** (65007)
- **X.509 証明書 (マシンの正常性)** (65008)
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CipherAlgorithm**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- GroupId **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- hashAlgorithm **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- MaxLifetimeKilobytes **を** する
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **MaxLifetimeSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OtherAuthenticationMethod**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- その他のCipherAlgorithm
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- OtherHashAlgorithm **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **VendorID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netikecertauthproposal"} -->
## MSFT\_NetIKECertAuthProposal クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netikecertauthproposal
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 証明書を使用してリモート ピアを認証する認証提案を表します。 このクラスのインスタンスは、MSFT\_NetIKEP1AuthSet および MSFT\_NetIKEP2AuthSet 内の埋め込みインスタンスとしてのみ存在します。

証明書を使用してリモート ピアを認証する認証提案を表します。 このクラスのインスタンスは、MSFT\_NetIKEP1AuthSetおよびMSFT\_NetIKEP2AuthSet内の埋め込みインスタンスとしてのみ存在します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetIKECertAuthProposal : MSFT_NetIKEAuthProposal
{
  string  TrustedCA;
  uint16  TrustedCAType;
  boolean ExcludeCAName;
  boolean MapToAccount;
  uint16  SigningAlgorithm;
  string  CertName;
  uint16  CertNameType;
  string  EKUs[];
  string  Thumbprint;
  boolean FollowRenewal;
  boolean SelectionCriteria;
  boolean ValidationCriteria;
  uint16  AuthenticationMethod;
  uint64  MaxLifetimeSeconds;
  uint64  MaxLifetimeKilobytes;
  uint16  CipherAlgorithm;
  string  OtherCipherAlgorithm;
  uint16  HashAlgorithm;
  string  OtherHashAlgorithm;
  string  OtherAuthenticationMethod;
  uint16  GroupId;
  string  VendorID;
  string  InstanceID;
  string  Caption;
  string  Description;
  string  ElementName;
};
```

### メンバーズ

**MSFT\_NetIKECertAuthProposal** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetIKECertAuthProposal** クラスには、これらのプロパティがあります。

- **AuthenticationMethod**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

提案された認証を指定します。 メソッドの一覧は、RFC2409の付録 A から生成されました。 列挙体は RFC リストとは異なり、IKESAEndpoint.AuthenticationMethod の値と一致します。

- 事前共有キー**の ** (2)
- **匿名** (65001)
- **Kerberos (プリンシパルとしてのマシン)** (65002)
- **NTLM (プリンシパルとしてのマシン)** (65003)
- **Kerberos (プリンシパルとしてのユーザー)** (65004)
- **NTLM (プリンシパルとしてのユーザー)** (65005)
- **X.509 証明書 (プリンシパルとしてのマシン)** (65005)
- **X.509 証明書 (プリンシパルとしてのユーザー)** (65007)
- **X.509 証明書 (マシンの正常性)** (65008)
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CertName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

証明書に含める必要がある名前。
- **CertNameType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

CertName で使用される名前の種類。

- **なし** (0)
- **DNS** (1)
- **UPN** (2)
- **RFC822** (3)
- **CN** (4)
- **OU** (5)
- **O** (6)
- **DC** (7)
- **CipherAlgorithm**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **EKU**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

受け入れる EKU。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- ExcludeCAName **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフラグが設定されている場合、証明機関名は除外されます。 このフラグは、最初の認証でのみ設定する必要があります。
- **FollowRenewal**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

証明書の更新に従うかどうか。
- GroupId **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- hashAlgorithm **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- MapToAccount **を** する
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフラグが設定されている場合、Windowsは証明書をドメイン アカウントにマップしようとします。
- MaxLifetimeKilobytes **を** する
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **MaxLifetimeSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OtherAuthenticationMethod**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- その他のCipherAlgorithm
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- OtherHashAlgorithm **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **SelectionCriteria**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

提供する証明書を選択するときに、証明書の条件 (CertName、EKU、拇印) を使用する必要があるかどうか。
- **SigningAlgorithm**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

使用する証明書署名アルゴリズムを指定します。

- **RSA** (1)
- **256 ビット Elliptic-Curve DSA** (2)
- **384 ビット Elliptic-Curve DSA** (3)
- **拇印**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

受け入れる拇印。
- TrustedCA **を** する
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

この CA によって発行された証明書のみを許可する必要があります。
- TrustedCAType **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ルート TrustedCA からの証明書のみを受け入れるか、TrustedCA の子である中間 CA からの証明書を受け入れるかを示します。

- **ルート CA** (1)
- **Intermediate CA** (2)
- **ValidationCriteria**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

提示された証明書の検証に証明書の条件 (CertName、EKU、拇印) を使用する必要があるかどうか。
- **VendorID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netikecryptoproposal"} -->
## MSFT\_NetIKECryptoProposal クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netikecryptoproposal
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 提案する暗号アルゴリズムのスイートを表します。

提案する暗号アルゴリズムのスイートを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetIKECryptoProposal : CIM_IKEProposal
{
};
```

### メンバーズ

**MSFT\_NetIKECryptoProposal** クラスはメンバーを定義しません。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netikecryptoset"} -->
## MSFT\_NetIKECryptoSet クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netikecryptoset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: SA のネゴシエート時に使用する優先順の暗号スイートの一覧。

SA のネゴシエート時に使用する優先順の暗号スイートの一覧。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetIKECryptoSet : CIM_IKEAction
{
  string RuleGroup;
  string DisplayName;
  string DisplayGroup;
  string Proposals[];
  uint16 PrimaryStatus;
  uint32 StatusCode;
  string Status;
  uint16 EnforcementStatus[];
  uint16 PolicyStoreSourceType;
  string PolicyStoreSource;
};
```

### メンバーズ

**MSFT\_NetIKECryptoSet** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetIKECryptoSet** クラスには、これらのプロパティがあります。

- **DisplayGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットが属するグループ。 このフィールドは RuleGroup の値に基づいており、このフィールドへの変更は無視されます。
- DisplayName **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットのローカライズされた名前。 このフィールドの値は、ElementName の値に基づいています。 このフィールドの変更は無視されます。
- **EnforcementStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得された場合は、ルールの現在の適用状態を記述します。

- **無効な** (0)
- **フル** (1)
- **FirewallOffInProfile** (2)
- **CategoryOff** (3)
- **DisabledObject** (4)
- **InactiveProfile** (5)
- **LocalAddressResolutionEmpty** (6)
- **RemoteAddressResolutionEmpty** (7)
- **LocalPortResolutionEmpty** (8)
- **RemotePortResolutionEmpty** (9)
- **InterfaceResolutionEmpty** (10)
- **ApplicationResolutionEmpty** (11)
- **RemoteMachineEmpty** (12)
- **RemoteUserEmpty** (13)
- **LocalGlobalOpenPortsDisallowed** (14)
- **LocalAuthorizedApplicationsDisallowed** (15)
- **LocalFirewallRulesDisallowed** (16)
- **LocalConsecRulesDisallowed** (17)
- **NotTargetPlatform** (18)
- **OptimizedOut** (19)
- **LocalUserEmpty** (20)
- **TransportMachinesEmpty** (21)
- **TunnelMachinesEmpty** (22)
- **TupleResolutionEmpty** (23)
- **PolicyStoreSource**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得され、TracePolicyStoreSource オプションが設定されている場合は、この規則の元の PolicyStore へのパスが含まれます。
- **PolicyStoreSourceType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得され、TracePolicyStoreSource オプションが設定されている場合、この規則の元の PolicyStore の種類が記述されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。 PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。 "OK" は、ManagedElement が正常に機能していることを示します。 "低下" は、ManagedElement が通常より低く機能していることを示します。 "Error" は、ManagedElement がエラー状態であることを示します。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約済み** (...)
- **ベンダー予約** (0x8000.. )
- **提案**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

優先順に、このセット内の提案。
- **RuleGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットが属するグループのロケールに依存しない名前。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ルールの詳細な状態 (文字列)。
- StatusCode **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

数値エラー コードとしてのルールの詳細な状態。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netikekerbauthproposal"} -->
## MSFT\_NetIKEKerbAuthProposal クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netikekerbauthproposal
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: Kerberos の認証提案を表します。

Kerberos の認証提案を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetIKEKerbAuthProposal : MSFT_NetIKEAuthProposal
{
  string KerbProxy;
  uint16 AuthenticationMethod;
  uint64 MaxLifetimeSeconds;
  uint64 MaxLifetimeKilobytes;
  uint16 CipherAlgorithm;
  string OtherCipherAlgorithm;
  uint16 HashAlgorithm;
  string OtherHashAlgorithm;
  string OtherAuthenticationMethod;
  uint16 GroupId;
  string VendorID;
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**MSFT\_NetIKEKerbAuthProposal** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetIKEKerbAuthProposal** クラスには、これらのプロパティがあります。

- **AuthenticationMethod**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

提案された認証を指定します。 メソッドの一覧は、RFC2409の付録 A から生成されました。 列挙体は RFC リストとは異なり、IKESAEndpoint.AuthenticationMethod の値と一致します。

- 事前共有キー**の ** (2)
- **匿名** (65001)
- **Kerberos (プリンシパルとしてのマシン)** (65002)
- **NTLM (プリンシパルとしてのマシン)** (65003)
- **Kerberos (プリンシパルとしてのユーザー)** (65004)
- **NTLM (プリンシパルとしてのユーザー)** (65005)
- **X.509 証明書 (プリンシパルとしてのマシン)** (65005)
- **X.509 証明書 (プリンシパルとしてのユーザー)** (65007)
- **X.509 証明書 (マシンの正常性)** (65008)
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CipherAlgorithm**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- GroupId **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- hashAlgorithm **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- KerbProxy **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

リモート認証時に使用する Kerberos プロキシ サーバー。
- MaxLifetimeKilobytes **を** する
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **MaxLifetimeSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OtherAuthenticationMethod**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- その他のCipherAlgorithm
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- OtherHashAlgorithm **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **VendorID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netikemmcryptoproposal"} -->
## MSFT\_NetIKEMMCryptoProposal クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netikemmcryptoproposal
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: メイン モードで提案する暗号スイートを表します。

メイン モードで提案する暗号スイートを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetIKEMMCryptoProposal : MSFT_NetIKECryptoProposal
{
  uint16 AuthenticationMethod;
  uint16 CipherAlgorithm;
  uint16 HashAlgorithm;
  uint16 GroupID;
  uint64 MaxLifetimeSeconds;
  uint64 MaxLifetimeKilobytes;
  string OtherCipherAlgorithm;
  string OtherHashAlgorithm;
  string OtherAuthenticationMethod;
  string VendorID;
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**MSFT\_NetIKEMMCryptoProposal** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetIKEMMCryptoProposal** クラスには、これらのプロパティがあります。

- **AuthenticationMethod**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

提案された認証を指定します。 メソッドの一覧は、RFC2409の付録 A から生成されました。 列挙体は RFC リストとは異なり、IKESAEndpoint.AuthenticationMethod の値と一致します。

- 事前共有キー**の ** (2)
- **匿名** (65001)
- **Kerberos (プリンシパルとしてのマシン)** (65002)
- **NTLM (プリンシパルとしてのマシン)** (65003)
- **Kerberos (プリンシパルとしてのユーザー)** (65004)
- **NTLM (プリンシパルとしてのユーザー)** (65005)
- **X.509 証明書 (プリンシパルとしてのマシン)** (65005)
- **X.509 証明書 (プリンシパルとしてのユーザー)** (65007)
- **X.509 証明書 (マシンの正常性)** (65008)
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CipherAlgorithm**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

提案された暗号化アルゴリズムを指定します。

- **なし** (0)
- **DES** (2)
- **3DES** (6)
- **AES-128** (65001)
- **AES-192** (65002)
- **AES-256** (65003)
- **AES-GCM-128** (65004)
- **AES-GCM-192** (65005)
- **AES-GCM-256** (65006)
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- GroupID **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

プロパティ GroupId は、提案されたフェーズ 1 のセキュリティ アソシエーション キー交換グループを指定します。 RFC2412からの既知のグループ識別子、付録 E は、グループ 1='768 ビット 素数'、グループ 2='1024 ビット 素数'、グループ 3 ='155 ビット フィールド要素を持つ楕円曲線グループ'、グループ 4= '185 ビット フィールド要素を持つ大きな楕円曲線グループ'、およびグループ 5='1536 ビット 素数' です。 Windows 8では、グループ 1、2、14、19、20、および 24 のみを使用できます。

- **なし** (0)
- **DH グループ 1** (1)
- **DH グループ 2** (2)
- **DH グループ 14** (14)
- **DH グループ 19** (19)
- **DH グループ 20** (20)
- **DH グループ 24** (24)
- hashAlgorithm **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

提案されたハッシュ アルゴリズムを指定します。

- **なし** (0)
- **MD5** (2)
- **SHA-1** (3)
- **SHA-256** (65001)
- **SHA-384** (65002)
- **AES-GMAC-128** (65003)
- **AES-GMAC-192** (65004)
- **AES-GMAC-256** (65005)
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- MaxLifetimeKilobytes **を** する
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **MaxLifetimeSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OtherAuthenticationMethod**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- その他のCipherAlgorithm
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- OtherHashAlgorithm **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **VendorID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netikemmcryptoset"} -->
## MSFT\_NetIKEMMCryptoSet クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netikemmcryptoset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: メイン モードまたは接続セキュリティ規則の場合は、メイン モード ネゴシエーションのパラメーターを設定し、ネゴシエートする必要がある暗号提案を記述します。

メイン モードまたは接続セキュリティ規則の場合は、メイン モード ネゴシエーションのパラメーターを設定し、ネゴシエートする必要がある暗号提案を記述します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetIKEMMCryptoSet : MSFT_NetIKECryptoSet
{
  boolean ForceDiffieHellman;
  uint32  MaxLifetimeSessions;
  uint32  MaxLifetimeMinutes;
  string  RuleGroup;
  string  DisplayGroup;
  string  Proposals[];
  uint16  PrimaryStatus;
  uint32  StatusCode;
  string  Status;
  uint16  EnforcementStatus[];
  uint16  PolicyStoreSourceType;
  string  PolicyStoreSource;
  uint16  ExchangeMode;
  uint16  UseIKEIdentityType;
  string  VendorID;
  uint16  AggressiveModeGroupID;
  uint64  MinLifetimeSeconds;
  uint64  IdleDurationSeconds;
  uint64  MinLifetimeKilobytes;
  boolean DoPacketLogging;
  string  SystemCreationClassName;
  string  SystemName;
  string  PolicyRuleCreationClassName;
  string  PolicyRuleName;
  string  CreationClassName;
  string  PolicyActionName;
  boolean DoActionLogging;
  string  CommonName;
  string  PolicyKeywords[];
  string  InstanceID;
  string  Caption;
  string  DisplayName;
  string  Description;
  string  ElementName;
};
```

### メンバーズ

**MSFT\_NetIKEMMCryptoSet** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetIKEMMCryptoSet** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| CloneObject[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netikemmcryptoset) | このセットをコピーします。 |
| [**名前の変更**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/rename-msft-netikemmcryptoset) | このセットの名前を変更します。 |

#### プロパティ

**MSFT\_NetIKEMMCryptoSet** クラスには、これらのプロパティがあります。

- **AggressiveModeGroupID**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: **オーバーライド**、 **MaxLen** ( 64 )

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行文字列) です。
- **CommonName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

セットの簡単な説明。 間接文字列を指定できます。 間接文字列の場合、上書きされない可能性があります。
- **DisplayGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットが属するグループ。 このフィールドは RuleGroup の値に基づいており、このフィールドへの変更は無視されます。
- DisplayName **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットのローカライズされた名前。 このフィールドの値は、ElementName の値に基づいています。 このフィールドの変更は無視されます。
- DoActionLogging **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- doPacketLogging **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

セットのロケールに依存しない名前。 間接文字列を指定できます。
- **EnforcementStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得された場合は、ルールの現在の適用状態を記述します。

- **無効な** (0)
- **フル** (1)
- **FirewallOffInProfile** (2)
- **CategoryOff** (3)
- **DisabledObject** (4)
- **InactiveProfile** (5)
- **LocalAddressResolutionEmpty** (6)
- **RemoteAddressResolutionEmpty** (7)
- **LocalPortResolutionEmpty** (8)
- **RemotePortResolutionEmpty** (9)
- **InterfaceResolutionEmpty** (10)
- **ApplicationResolutionEmpty** (11)
- **RemoteMachineEmpty** (12)
- **RemoteUserEmpty** (13)
- **LocalGlobalOpenPortsDisallowed** (14)
- **LocalAuthorizedApplicationsDisallowed** (15)
- **LocalFirewallRulesDisallowed** (16)
- **LocalConsecRulesDisallowed** (17)
- **NotTargetPlatform** (18)
- **OptimizedOut** (19)
- **LocalUserEmpty** (20)
- **TransportMachinesEmpty** (21)
- **TunnelMachinesEmpty** (22)
- **TupleResolutionEmpty** (23)
- **ExchangeMode**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ForceDiffieHellman**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

セキュリティ強化のために Diffie-Hellman を使用する必要があります。
- **IdleDurationSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

PolicyStore 内でこのインスタンスを一意に識別する文字列。
- MaxLifetimeMinutes **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

この MMSA が再確立されるまでの最大時間。
- MaxLifetimeSessions **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

再確立する前に、この MMSA を使用して確立できる QM SA の最大数。
- **MinLifetimeKilobytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **MinLifetimeSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **PolicyActionName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- PolicyKeywords **の**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **PolicyRuleCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **PolicyRuleName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **PolicyStoreSource**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得され、TracePolicyStoreSource オプションが設定されている場合は、この規則の元の PolicyStore へのパスが含まれます。
- **PolicyStoreSourceType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得され、TracePolicyStoreSource オプションが設定されている場合、この規則の元の PolicyStore の種類が記述されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。 PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。 "OK" は、ManagedElement が正常に機能していることを示します。 "低下" は、ManagedElement が通常より低く機能していることを示します。 "Error" は、ManagedElement がエラー状態であることを示します。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約済み** (...)
- **ベンダー予約** (0x8000.. )
- **提案**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

優先順に、このセット内の提案。
- **RuleGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットが属するグループのロケールに依存しない名前。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ルールの詳細な状態 (文字列)。
- StatusCode **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

数値エラー コードとしてのルールの詳細な状態。
- **SystemCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- UseIKEIdentityType **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **VendorID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netikep1authset"} -->
## MSFT\_NetIKEP1AuthSet クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netikep1authset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 認証のフェーズ 1 で使用される認証提案のセット。

認証のフェーズ 1 で使用される認証提案のセット。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetIKEP1AuthSet : MSFT_NetIKEAuthSet
{
  string  RuleGroup;
  string  DisplayGroup;
  string  Proposals[];
  uint16  PrimaryStatus;
  uint32  StatusCode;
  string  Status;
  uint16  EnforcementStatus[];
  uint16  PolicyStoreSourceType;
  string  PolicyStoreSource;
  uint16  ExchangeMode;
  uint16  UseIKEIdentityType;
  string  VendorID;
  uint16  AggressiveModeGroupID;
  uint64  MinLifetimeSeconds;
  uint64  IdleDurationSeconds;
  uint64  MinLifetimeKilobytes;
  boolean DoPacketLogging;
  string  SystemCreationClassName;
  string  SystemName;
  string  PolicyRuleCreationClassName;
  string  PolicyRuleName;
  string  CreationClassName;
  string  PolicyActionName;
  boolean DoActionLogging;
  string  CommonName;
  string  PolicyKeywords[];
  string  InstanceID;
  string  Caption;
  string  DisplayName;
  string  Description;
  string  ElementName;
};
```

### メンバーズ

**MSFT\_NetIKEP1AuthSet** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetIKEP1AuthSet** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| CloneObject[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netikep1authset) | このセットをコピーします。 |
| [**名前の変更**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/rename-msft-netikep1authset) | このセットの名前を変更します。 |

#### プロパティ

**MSFT\_NetIKEP1AuthSet** クラスには、これらのプロパティがあります。

- **AggressiveModeGroupID**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: **オーバーライド**、 **MaxLen** ( 64 )

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行文字列) です。
- **CommonName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

セットの簡単な説明。 間接文字列を指定できます。 間接文字列の場合、上書きされない可能性があります。
- **DisplayGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットが属するグループ。 このフィールドは RuleGroup の値に基づいており、このフィールドへの変更は無視されます。
- DisplayName **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットのローカライズされた名前。 このフィールドの値は、ElementName の値に基づいています。 このフィールドの変更は無視されます。
- DoActionLogging **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- doPacketLogging **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

セットのロケールに依存しない名前。 間接文字列を指定できます。
- **EnforcementStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得された場合は、ルールの現在の適用状態を記述します。

- **無効な** (0)
- **フル** (1)
- **FirewallOffInProfile** (2)
- **CategoryOff** (3)
- **DisabledObject** (4)
- **InactiveProfile** (5)
- **LocalAddressResolutionEmpty** (6)
- **RemoteAddressResolutionEmpty** (7)
- **LocalPortResolutionEmpty** (8)
- **RemotePortResolutionEmpty** (9)
- **InterfaceResolutionEmpty** (10)
- **ApplicationResolutionEmpty** (11)
- **RemoteMachineEmpty** (12)
- **RemoteUserEmpty** (13)
- **LocalGlobalOpenPortsDisallowed** (14)
- **LocalAuthorizedApplicationsDisallowed** (15)
- **LocalFirewallRulesDisallowed** (16)
- **LocalConsecRulesDisallowed** (17)
- **NotTargetPlatform** (18)
- **OptimizedOut** (19)
- **LocalUserEmpty** (20)
- **TransportMachinesEmpty** (21)
- **TunnelMachinesEmpty** (22)
- **TupleResolutionEmpty** (23)
- **ExchangeMode**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **IdleDurationSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

PolicyStore 内でこのインスタンスを一意に識別する文字列。
- **MinLifetimeKilobytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **MinLifetimeSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **PolicyActionName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- PolicyKeywords **の**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **PolicyRuleCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **PolicyRuleName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **PolicyStoreSource**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得され、TracePolicyStoreSource オプションが設定されている場合は、この規則の元の PolicyStore へのパスが含まれます。
- **PolicyStoreSourceType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得され、TracePolicyStoreSource オプションが設定されている場合、この規則の元の PolicyStore の種類が記述されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。 PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。 "OK" は、ManagedElement が正常に機能していることを示します。 "低下" は、ManagedElement が通常より低く機能していることを示します。 "Error" は、ManagedElement がエラー状態であることを示します。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約済み** (...)
- **ベンダー予約** (0x8000.. )
- **提案**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

優先順に、このセット内の提案。
- **RuleGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットが属するグループのロケールに依存しない名前。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ルールの詳細な状態 (文字列)。
- StatusCode **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

数値エラー コードとしてのルールの詳細な状態。
- **SystemCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- UseIKEIdentityType **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **VendorID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netikep2authset"} -->
## MSFT\_NetIKEP2AuthSet クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netikep2authset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 認証のフェーズ 2 で使用できる一連の認証提案。

認証のフェーズ 2 で使用できる一連の認証提案。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetIKEP2AuthSet : MSFT_NetIKEAuthSet
{
  string  RuleGroup;
  string  DisplayGroup;
  string  Proposals[];
  uint16  PrimaryStatus;
  uint32  StatusCode;
  string  Status;
  uint16  EnforcementStatus[];
  uint16  PolicyStoreSourceType;
  string  PolicyStoreSource;
  uint16  ExchangeMode;
  uint16  UseIKEIdentityType;
  string  VendorID;
  uint16  AggressiveModeGroupID;
  uint64  MinLifetimeSeconds;
  uint64  IdleDurationSeconds;
  uint64  MinLifetimeKilobytes;
  boolean DoPacketLogging;
  string  SystemCreationClassName;
  string  SystemName;
  string  PolicyRuleCreationClassName;
  string  PolicyRuleName;
  string  CreationClassName;
  string  PolicyActionName;
  boolean DoActionLogging;
  string  CommonName;
  string  PolicyKeywords[];
  string  InstanceID;
  string  Caption;
  string  DisplayName;
  string  Description;
  string  ElementName;
};
```

### メンバーズ

**MSFT\_NetIKEP2AuthSet** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetIKEP2AuthSet** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| CloneObject[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netikep2authset) | このセットをコピーします。 |
| [**名前の変更**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/rename-msft-netikep2authset) | このセットの名前を変更します。 |

#### プロパティ

**MSFT\_NetIKEP2AuthSet** クラスには、これらのプロパティがあります。

- **AggressiveModeGroupID**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: **オーバーライド**、 **MaxLen** ( 64 )

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行文字列) です。
- **CommonName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

セットの簡単な説明。 間接文字列を指定できます。 間接文字列の場合、上書きされない可能性があります。
- **DisplayGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットが属するグループ。 このフィールドは RuleGroup の値に基づいており、このフィールドへの変更は無視されます。
- DisplayName **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットのローカライズされた名前。 このフィールドの値は、ElementName の値に基づいています。 このフィールドの変更は無視されます。
- DoActionLogging **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- doPacketLogging **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

セットのロケールに依存しない名前。 間接文字列を指定できます。
- **EnforcementStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得された場合は、ルールの現在の適用状態を記述します。

- **無効な** (0)
- **フル** (1)
- **FirewallOffInProfile** (2)
- **CategoryOff** (3)
- **DisabledObject** (4)
- **InactiveProfile** (5)
- **LocalAddressResolutionEmpty** (6)
- **RemoteAddressResolutionEmpty** (7)
- **LocalPortResolutionEmpty** (8)
- **RemotePortResolutionEmpty** (9)
- **InterfaceResolutionEmpty** (10)
- **ApplicationResolutionEmpty** (11)
- **RemoteMachineEmpty** (12)
- **RemoteUserEmpty** (13)
- **LocalGlobalOpenPortsDisallowed** (14)
- **LocalAuthorizedApplicationsDisallowed** (15)
- **LocalFirewallRulesDisallowed** (16)
- **LocalConsecRulesDisallowed** (17)
- **NotTargetPlatform** (18)
- **OptimizedOut** (19)
- **LocalUserEmpty** (20)
- **TransportMachinesEmpty** (21)
- **TunnelMachinesEmpty** (22)
- **TupleResolutionEmpty** (23)
- **ExchangeMode**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **IdleDurationSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

PolicyStore 内でこのインスタンスを一意に識別する文字列。
- **MinLifetimeKilobytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **MinLifetimeSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **PolicyActionName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- PolicyKeywords **の**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **PolicyRuleCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **PolicyRuleName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **PolicyStoreSource**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得され、TracePolicyStoreSource オプションが設定されている場合は、この規則の元の PolicyStore へのパスが含まれます。
- **PolicyStoreSourceType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得され、TracePolicyStoreSource オプションが設定されている場合、この規則の元の PolicyStore の種類が記述されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。 PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。 "OK" は、ManagedElement が正常に機能していることを示します。 "低下" は、ManagedElement が通常より低く機能していることを示します。 "Error" は、ManagedElement がエラー状態であることを示します。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約済み** (...)
- **ベンダー予約** (0x8000.. )
- **提案**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

優先順に、このセット内の提案。
- **RuleGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットが属するグループのロケールに依存しない名前。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ルールの詳細な状態 (文字列)。
- StatusCode **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

数値エラー コードとしてのルールの詳細な状態。
- **SystemCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- UseIKEIdentityType **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **VendorID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netikepskauthproposal"} -->
## MSFT\_NetIKEPSKAuthProposal クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netikepskauthproposal
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 事前共有キー認証の提案。

事前共有キー認証の提案。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetIKEPSKAuthProposal : MSFT_NetIKEAuthProposal
{
  string PreSharedKey;
  uint16 AuthenticationMethod;
  uint64 MaxLifetimeSeconds;
  uint64 MaxLifetimeKilobytes;
  uint16 CipherAlgorithm;
  string OtherCipherAlgorithm;
  uint16 HashAlgorithm;
  string OtherHashAlgorithm;
  string OtherAuthenticationMethod;
  uint16 GroupId;
  string VendorID;
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**MSFT\_NetIKEPSKAuthProposal** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetIKEPSKAuthProposal** クラスには、これらのプロパティがあります。

- **AuthenticationMethod**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

提案された認証を指定します。 メソッドの一覧は、RFC2409の付録 A から生成されました。 列挙体は RFC リストとは異なり、IKESAEndpoint.AuthenticationMethod の値と一致します。

- 事前共有キー**の ** (2)
- **匿名** (65001)
- **Kerberos (プリンシパルとしてのマシン)** (65002)
- **NTLM (プリンシパルとしてのマシン)** (65003)
- **Kerberos (プリンシパルとしてのユーザー)** (65004)
- **NTLM (プリンシパルとしてのユーザー)** (65005)
- **X.509 証明書 (プリンシパルとしてのマシン)** (65005)
- **X.509 証明書 (プリンシパルとしてのユーザー)** (65007)
- **X.509 証明書 (マシンの正常性)** (65008)
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CipherAlgorithm**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- GroupId **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- hashAlgorithm **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- MaxLifetimeKilobytes **を** する
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **MaxLifetimeSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OtherAuthenticationMethod**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- その他のCipherAlgorithm
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- OtherHashAlgorithm **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- PreSharedKey **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

認証で使用するキー。
- **VendorID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netikeqmcryptoproposal"} -->
## MSFT\_NetIKEQMCryptoProposal クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netikeqmcryptoproposal
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: クイック モードで提案する暗号スイートを表します。

クイック モードで提案する暗号スイートを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetIKEQMCryptoProposal : MSFT_NetIKECryptoProposal
{
  uint16 HashAlgorithmAH;
  uint16 HashAlgorithmESP;
  uint16 Encapsulation;
  uint32 MaxLifetimeMinutes;
  uint16 AuthenticationMethod;
  uint16 CipherAlgorithm;
  uint64 MaxLifetimeSeconds;
  uint64 MaxLifetimeKilobytes;
  string OtherCipherAlgorithm;
  uint16 HashAlgorithm;
  string OtherHashAlgorithm;
  string OtherAuthenticationMethod;
  uint16 GroupId;
  string VendorID;
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**MSFT\_NetIKEQMCryptoProposal** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetIKEQMCryptoProposal** クラスには、これらのプロパティがあります。

- **AuthenticationMethod**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

提案された認証を指定します。 メソッドの一覧は、RFC2409の付録 A から生成されました。 列挙体は RFC リストとは異なり、IKESAEndpoint.AuthenticationMethod の値と一致します。

- 事前共有キー**の ** (2)
- **匿名** (65001)
- **Kerberos (プリンシパルとしてのマシン)** (65002)
- **NTLM (プリンシパルとしてのマシン)** (65003)
- **Kerberos (プリンシパルとしてのユーザー)** (65004)
- **NTLM (プリンシパルとしてのユーザー)** (65005)
- **X.509 証明書 (プリンシパルとしてのマシン)** (65005)
- **X.509 証明書 (プリンシパルとしてのユーザー)** (65007)
- **X.509 証明書 (マシンの正常性)** (65008)
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CipherAlgorithm**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

提案された暗号化アルゴリズムを指定します。

- **なし** (0)
- **DES** (2)
- **3DES** (6)
- **AES-128** (65001)
- **AES-192** (65002)
- **AES-256** (65003)
- **AES-GCM-128** (65004)
- **AES-GCM-192** (65005)
- **AES-GCM-256** (65006)
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **カプセル化**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

使用するカプセル化の種類。

- **AH** (1)
- **ESP** (2)
- **AH/ESP** (3)
- **なし** (0)
- GroupId **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- hashAlgorithm **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- hashAlgorithmAH **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

AH で使用するハッシュ アルゴリズム。

- **なし** (0)
- **MD5** (2)
- **SHA-1** (3)
- **SHA-256** (65001)
- **SHA-384** (65002)
- **AES-GMAC-128** (65003)
- **AES-GMAC-192** (65004)
- **AES-GMAC-256** (65005)
- hashAlgorithmESP **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ESP で使用するハッシュ アルゴリズム。

- **なし** (0)
- **MD5** (2)
- **SHA-1** (3)
- **SHA-256** (65001)
- **SHA-384** (65002)
- **AES-GMAC-128** (65003)
- **AES-GMAC-192** (65004)
- **AES-GMAC-256** (65005)
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- MaxLifetimeKilobytes **を** する
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

Quick-Mode SA のキー更新前の最大有効期間 (KB 単位)。
- MaxLifetimeMinutes **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

Quick-Mode SA のキー更新前の最大有効期間 (分単位)。
- **MaxLifetimeSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OtherAuthenticationMethod**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- その他のCipherAlgorithm
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- OtherHashAlgorithm **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **VendorID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netikeqmcryptoset"} -->
## MSFT\_NetIKEQMCryptoSet クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netikeqmcryptoset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: クイック モード ネゴシエーションのパラメーターと、交換中に提案する必要がある暗号セットのディクテーションを指定します。

クイック モード ネゴシエーションのパラメーターと、交換中に提案する必要がある暗号セットのディクテーションを指定します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetIKEQMCryptoSet : MSFT_NetIKECryptoSet
{
  uint16  PfsGroupID;
  string  RuleGroup;
  string  DisplayGroup;
  string  Proposals[];
  uint16  PrimaryStatus;
  uint32  StatusCode;
  string  Status;
  uint16  EnforcementStatus[];
  uint16  PolicyStoreSourceType;
  string  PolicyStoreSource;
  uint16  ExchangeMode;
  uint16  UseIKEIdentityType;
  string  VendorID;
  uint16  AggressiveModeGroupID;
  uint64  MinLifetimeSeconds;
  uint64  IdleDurationSeconds;
  uint64  MinLifetimeKilobytes;
  boolean DoPacketLogging;
  string  SystemCreationClassName;
  string  SystemName;
  string  PolicyRuleCreationClassName;
  string  PolicyRuleName;
  string  CreationClassName;
  string  PolicyActionName;
  boolean DoActionLogging;
  string  CommonName;
  string  PolicyKeywords[];
  string  InstanceID;
  string  Caption;
  string  DisplayName;
  string  Description;
  string  ElementName;
};
```

### メンバーズ

**MSFT\_NetIKEQMCryptoSet** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetIKEQMCryptoSet** クラスには、次のメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| CloneObject[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netikeqmcryptoset) | このセットをコピーします。 |
| [**名前の変更**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/rename-msft-netikeqmcryptoset) | このセットの名前を変更します。 |

#### プロパティ

**MSFT\_NetIKEQMCryptoSet** クラスには、これらのプロパティがあります。

- **AggressiveModeGroupID**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: **オーバーライド**、 **MaxLen** ( 64 )

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行文字列) です。
- **CommonName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

セットの簡単な説明。 間接文字列を指定できます。 間接文字列の場合、上書きされない可能性があります。
- **DisplayGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットが属するグループ。 このフィールドは RuleGroup の値に基づいており、このフィールドへの変更は無視されます。
- DisplayName **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットのローカライズされた名前。 このフィールドの値は、ElementName の値に基づいています。 このフィールドの変更は無視されます。
- DoActionLogging **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- doPacketLogging **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

セットのロケールに依存しない名前。 間接文字列を指定できます。
- **EnforcementStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得された場合は、ルールの現在の適用状態を記述します。

- **無効な** (0)
- **フル** (1)
- **FirewallOffInProfile** (2)
- **CategoryOff** (3)
- **DisabledObject** (4)
- **InactiveProfile** (5)
- **LocalAddressResolutionEmpty** (6)
- **RemoteAddressResolutionEmpty** (7)
- **LocalPortResolutionEmpty** (8)
- **RemotePortResolutionEmpty** (9)
- **InterfaceResolutionEmpty** (10)
- **ApplicationResolutionEmpty** (11)
- **RemoteMachineEmpty** (12)
- **RemoteUserEmpty** (13)
- **LocalGlobalOpenPortsDisallowed** (14)
- **LocalAuthorizedApplicationsDisallowed** (15)
- **LocalFirewallRulesDisallowed** (16)
- **LocalConsecRulesDisallowed** (17)
- **NotTargetPlatform** (18)
- **OptimizedOut** (19)
- **LocalUserEmpty** (20)
- **TransportMachinesEmpty** (21)
- **TunnelMachinesEmpty** (22)
- **TupleResolutionEmpty** (23)
- **ExchangeMode**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **IdleDurationSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

PolicyStore 内でこのインスタンスを一意に識別する文字列。
- **MinLifetimeKilobytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **MinLifetimeSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- PfsGroupID **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

PFS で使用するグループの Diffie-Hellman

- **DH グループ 1** (1)
- **DH グループ 2** (2)
- **DH グループ 14** (14)
- **DH グループ 19** (19)
- **DH グループ 20** (20)
- **DH グループ 24** (24)
- **PolicyActionName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- PolicyKeywords **の**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **PolicyRuleCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **PolicyRuleName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **PolicyStoreSource**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得され、TracePolicyStoreSource オプションが設定されている場合は、この規則の元の PolicyStore へのパスが含まれます。
- **PolicyStoreSourceType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得され、TracePolicyStoreSource オプションが設定されている場合、この規則の元の PolicyStore の種類が記述されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。 PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。 "OK" は、ManagedElement が正常に機能していることを示します。 "低下" は、ManagedElement が通常より低く機能していることを示します。 "Error" は、ManagedElement がエラー状態であることを示します。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約済み** (...)
- **ベンダー予約** (0x8000.. )
- **提案**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

優先順に、このセット内の提案。
- **RuleGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このセットが属するグループのロケールに依存しない名前。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ルールの詳細な状態 (文字列)。
- StatusCode **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

数値エラー コードとしてのルールの詳細な状態。
- **SystemCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- UseIKEIdentityType **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **VendorID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netinterfacefilter"} -->
## MSFT\_NetInterfaceFilter クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netinterfacefilter
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 送受信されるインターフェイスに基づいてトラフィックをフィルター処理します。

送受信されるインターフェイスに基づいてトラフィックをフィルター処理します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetInterfaceFilter : CIM_FilterEntryBase
{
  string   InterfaceAlias[];
  string   Name;
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  boolean  IsNegated;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
};
```

### メンバーズ

**MSFT\_NetInterfaceFilter** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetInterfaceFilter** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

CimInstance.ToString() で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

PolicyStore 内でこのインスタンスを一意に識別する文字列。
- **InterfaceAlias**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

トラフィックが適用されるインターフェイス。 LUID または Alias で指定できます。
- IsNegated **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **SystemCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netinterfacetypefilter"} -->
## MSFT\_NetInterfaceTypeFilter クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netinterfacetypefilter
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 送受信されるインターフェイスの種類に基づいてトラフィックをフィルター処理します。

送受信されるインターフェイスの種類に基づいてトラフィックをフィルター処理します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetInterfaceTypeFilter : CIM_FilterEntryBase
{
  uint32   InterfaceType;
  string   Name;
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  boolean  IsNegated;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
};
```

### メンバーズ

**MSFT\_NetInterfaceTypeFilter** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetInterfaceTypeFilter** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

CimInstance.ToString() で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

PolicyStore 内でこのインスタンスを一意に識別する文字列。
- **InterfaceType**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

フィルター処理するインターフェイスの種類を指定します。

- **ローカル エリア ネットワーク** (1)
- **リモート アクセス** (4)
- **ワイヤレス** (2)
- IsNegated **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **SystemCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netipsecdospsetting"} -->
## MSFT\_NetIPsecDoSPSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netipsecdospsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IPsec のサービス拒否防止設定。

IPsec のサービス拒否防止設定。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetIPsecDoSPSetting : MSFT_NetSettingData
{
  uint32 StateIdleTimeoutSeconds;
  uint32 PerIPRateLimitQueueIdleTimeoutSeconds;
  uint32 IpV6IPsecUnauthDscp;
  uint32 IpV6IPsecUnauthRateLimitBytesPerSec;
  uint32 IpV6IPsecUnauthPerIPRateLimitBytesPerSec;
  uint16 IpV6IPsecAuthDscp;
  uint32 IpV6IPsecAuthRateLimitBytesPerSec;
  uint16 IcmpV6Dscp;
  uint32 IcmpV6RateLimitBytesPerSec;
  uint32 IpV6FilterExemptDscp;
  uint32 IpV6FilterExemptRateLimitBytesPerSec;
  uint16 DefBlockExemptDscp;
  uint32 DefBlockExemptRateLimitBytesPerSec;
  uint32 MaxStateEntries;
  uint32 MaxPerIPRateLimitQueues;
  uint32 EnabledKeyingModules;
  uint32 FilteringFlags;
  string PublicInterfaceAliases[];
  string PrivateInterfaceAliases[];
  string PublicV6Address;
  string PrivateV6Address;
  uint16 EffectiveAddressFamily;
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**MSFT\_NetIPsecDoSPSetting** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetIPsecDoSPSetting** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

CimInstance.ToString() で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。
- DefBlockExemptDscp **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

受信デフォルト ブロック除外トラフィックの DSCP (RFC 2474) マーキング。 値は 63 以下である必要があります。
- DefBlockExemptRateLimitBytesPerSec **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

受信の既定ブロック除外トラフィックのレート制限。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **EffectiveAddressFamily**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

現在保護されているアドレス ファミリ (またはファミリ)。

- **IPv4** (1)
- **IPv6** (2)
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- EnabledKeyingModules **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

有効なキーモジュールの 1 つ。

- **IkeV1** (1)
- **IkeV2** (2)
- **AuthIp** (4)
- **FilteringFlags**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

フィルター処理フラグのビットごとの組み合わせ。

- **DisableDefaultBlock** (8)
- **FilterBlock** (16)
- **FilterExempt** (32)
- IcmpV6Dscp **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

受信 ICMPv6 トラフィックの DSCP (RFC 2474) マーキング。 値は 63 以下である必要があります。
- **IcmpV6RateLimitBytesPerSec**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

受信 ICMPv6 トラフィックのレート制限。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

PolicyStore 内でこのインスタンスを一意に識別する文字列。
- ipV6FilterExemptDscp **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

受信 IPv6 フィルター除外トラフィックの DSCP (RFC 2474) マーキング。 値は 63 以下である必要があります。
- **IpV6FilterExemptRateLimitBytesPerSec**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

受信 IPv6 フィルター除外トラフィックのレート制限。
- ipV6IPsecAuthDscp **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

認証された受信 IPv6 IPsec トラフィックの DSCP (RFC 2474) マーキング。 値は 63 以下である必要があります。
- **IpV6IPsecAuthRateLimitBytesPerSec**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

認証済みの受信 IPv6 IPsec トラフィックのレート制限。
- ipV6IPsecUnauthDscp **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

認証されていない受信 IPv6 IPsec トラフィックの DSCP (RFC 2474) マーキング。 値は 63 以下である必要があります。
- **IpV6IPsecUnauthPerIPRateLimitBytesPerSec**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

認証されていない受信 IPv6 IPsec トラフィックの内部 IP アドレス レート制限ごと。
- **IpV6IPsecUnauthRateLimitBytesPerSec**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

認証されていない受信 IPv6 IPsec トラフィックの内部 IP アドレス レート制限ごと。
- MaxPerIPRateLimitQueues **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

認証されていない受信 IPv6 IPsec トラフィックの内部 IP アドレスあたりのレート制限キューの最大数。 値は 0 より大きくする必要があります。
- MaxStateEntries **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

テーブル内の状態エントリの最大数。 値は 0 より大きくする必要があります。
- **PerIPRateLimitQueueIdleTimeoutSeconds**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

内部 IP アドレスあたりのレート制限キューのアイドル タイムアウト (秒単位)。 値は 0 より大きくする必要があります。
- **PrivateInterfaceAliases**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

プライベート ネットワーク インターフェイス。
- **PrivateV6Address**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このポリシーが指定されているオプションのプライベート IPv6 アドレスまたはサブネット。
- **PublicInterfaceAliases**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

パブリック ネットワークエイリアス。
- **PublicV6Address**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オプションのパブリック IPv6 アドレスまたはサブネット。このポリシーが指定されています。
- **StateIdleTimeoutSeconds**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

状態エントリのアイドル タイムアウト (秒単位)。 値は 0 より大きくする必要があります。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netipsecidentity"} -->
## MSFT\_NetIPsecIdentity クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netipsecidentity
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IPsec によって使用される ID。

IPsec によって使用される ID

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetIPsecIdentity
{
  uint32 ImpersonationType;
  uint32 AuthenticationMethod;
  uint32 Flags;
  string Identity;
};
```

### メンバーズ

**MSFT\_NetIPsecIdentity** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetIPsecIdentity** クラスには、次のプロパティがあります。

- **AuthenticationMethod**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

この ID で使用される認証方法
- **フラグの**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ID フラグ
- **ID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

同一性
- **ImpersonationType**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ImpersonationType

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netmainmoderule"} -->
## MSFT\_NetMainModeRule クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netmainmoderule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: メイン モード認証の動作を変更する規則。

メイン モード認証の動作を変更する規則。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetMainModeRule : MSFT_NetSARule
{
  string  Platforms[];
  string  RuleGroup;
  string  DisplayGroup;
  uint16  Profiles;
  string  MainModeCryptoSet;
  string  QuickModeCryptoSet;
  string  Phase1AuthSet;
  string  Phase2AuthSet;
  uint16  PrimaryStatus;
  uint32  StatusCode;
  string  Status;
  uint16  EnforcementStatus[];
  uint16  PolicyStoreSourceType;
  string  PolicyStoreSource;
  string  SystemCreationClassName;
  string  SystemName;
  string  CreationClassName;
  string  PolicyRuleName;
  uint16  ConditionListType;
  string  RuleUsage;
  uint16  Priority;
  boolean Mandatory;
  uint16  SequencedActions;
  uint16  ExecutionStrategy;
  uint16  PolicyDecisionStrategy;
  string  PolicyRoles[];
  uint16  Enabled = 1;
  string  CommonName;
  string  PolicyKeywords[];
  string  InstanceID;
  string  Caption;
  string  DisplayName;
  string  Description;
  string  ElementName;
};
```

### メンバーズ

**MSFT\_NetMainModeRule** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetMainModeRule** クラスには、次のメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| CloneObject[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netmainmoderule) | このルールをコピーします。 |
| を無効にする | このルールを無効にします。 |
| を有効にする | このルールを有効にします。 |
| [**名前の変更**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/rename-msft-netmainmoderule) | このルールの名前を変更します。 |

#### プロパティ

**MSFT\_NetMainModeRule** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: **オーバーライド**、 **MaxLen** ( 64 )

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行文字列) です。
- **CommonName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ConditionListType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ルールの簡単な説明。 間接文字列を指定できます。 間接文字列の場合、上書きされない可能性があります。
- **DisplayGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このルールが属するグループ。 このフィールドは RuleGroup の値に基づいており、このフィールドへの変更は無視されます。
- DisplayName **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このルールのローカライズされた名前。 このフィールドの値は、ElementName の値に基づいています。 このフィールドの変更は無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ルールのロケールに依存しない名前。 間接文字列を指定できます。
- **Enabled**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このルールが管理上有効か無効かを示します。

- **有効** (1)
- **無効** (2)
- **EnforcementStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得された場合は、ルールの現在の適用状態を記述します。

- **無効な** (0)
- **フル** (1)
- **FirewallOffInProfile** (2)
- **CategoryOff** (3)
- **DisabledObject** (4)
- **InactiveProfile** (5)
- **LocalAddressResolutionEmpty** (6)
- **RemoteAddressResolutionEmpty** (7)
- **LocalPortResolutionEmpty** (8)
- **RemotePortResolutionEmpty** (9)
- **InterfaceResolutionEmpty** (10)
- **ApplicationResolutionEmpty** (11)
- **RemoteMachineEmpty** (12)
- **RemoteUserEmpty** (13)
- **LocalGlobalOpenPortsDisallowed** (14)
- **LocalAuthorizedApplicationsDisallowed** (15)
- **LocalFirewallRulesDisallowed** (16)
- **LocalConsecRulesDisallowed** (17)
- **NotTargetPlatform** (18)
- **OptimizedOut** (19)
- **LocalUserEmpty** (20)
- **TransportMachinesEmpty** (21)
- **TunnelMachinesEmpty** (22)
- **TupleResolutionEmpty** (23)
- **ExecutionStrategy**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

PolicyStore 内でこのインスタンスを一意に識別する文字列。
- **MainModeCryptoSet**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

メイン モードに使用する CryptoSet の InstanceID。
- **必須**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **Phase1AuthSet**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

フェーズ 1 認証に使用する AuthSet の InstanceID。
- **Phase2AuthSet**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

フェーズ 2 認証に使用する AuthSet の InstanceID。
- **プラットフォームの**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

ルールが適用できるプラットフォームを指定します。 null の場合、ルールはすべてのプラットフォームに適用されます (既定値)。 各エントリは Major.Minor+ という形式になります (例: 6.0、6.1 以降、6.2)。 + が指定されている場合は、ルールがそのバージョン以上に適用されることを意味します。 たとえば、Windows Vistaは 6 または 6.0、Windows 7 以降は 6.1 以降として表すことができます。 + は、リスト内の最後の項目にのみ添付できます。 6.0 以降は null (すべてのプラットフォーム) と同じものを意味するため無効です。
- **PolicyDecisionStrategy**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- PolicyKeywords **の**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **PolicyRoles**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **PolicyRuleName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **PolicyStoreSource**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得され、TracePolicyStoreSource オプションが設定されている場合は、この規則の元の PolicyStore へのパスが含まれます。
- **PolicyStoreSourceType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得され、TracePolicyStoreSource オプションが設定されている場合、この規則の元の PolicyStore の種類が記述されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。 PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。 "OK" は、ManagedElement が正常に機能していることを示します。 "低下" は、ManagedElement が通常より低く機能していることを示します。 "Error" は、ManagedElement がエラー状態であることを示します。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約済み** (...)
- **ベンダー予約** (0x8000.. )
- **優先度**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **プロファイルの**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このルールがアクティブになっているプロファイル。

- **なし** (0)
- **パブリック** (0x4)
- **プライベート** (0x2)
- **ドメイン** (0x1)
- **すべての** (0x7)
- QuickModeCryptoSet **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

クイック モードに使用する CryptoSet の InstanceID。
- **RuleGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このルールが属するグループのロケールに依存しない名前。 このフィールドが null 以外の場合、セキュリティが強化されたファイアウォールWindowsは、この規則がWindows コンポーネントまたはインストールされているアプリケーションに属し、ルールの一部 (名前、説明、プログラム、サービスを含むがこれらに限定されない) が保護されていることを前提としています。
- **RuleUsage**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **SequencedActions**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ルールの詳細な状態 (文字列)。
- StatusCode **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

数値エラー コードとしてのルールの詳細な状態。
- **SystemCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netmainmoderulefilterbyaddress"} -->
## MSFT\_NetMainModeRuleFilterByAddress クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netmainmoderulefilterbyaddress
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: メイン モードルールをアドレスでフィルター処理します。

メイン モードルールをアドレスでフィルター処理します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetMainModeRuleFilterByAddress : MSFT_NetMainModeRuleFilters
{
  MSFT_NetMainModeRule  REF GroupComponent;
  MSFT_NetAddressFilter REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetMainModeRuleFilterByAddress** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetMainModeRuleFilterByAddress** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetMainModeRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

フィルター処理されるメイン モードルール。
- PartComponent **の**
    - - データ型: **MSFT\_NetAddressFilter**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ルールに適用されるアドレス フィルター。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netmainmoderulefilters"} -->
## MSFT\_NetMainModeRuleFilters クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netmainmoderulefilters
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: メイン モード ルールをフィルターに関連付けます。 このクラスのインスタンスは走査でき、関連付けられたフィルターの値は変更できますが、このクラスのインスタンスは作成または削除できません。

メイン モード ルールをフィルターに関連付けます。 このクラスのインスタンスは走査でき、関連付けられたフィルターの値は変更できますが、このクラスのインスタンスは作成または削除できません。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetMainModeRuleFilters : MSFT_NetPolicyRuleFilters
{
  MSFT_NetMainModeRule REF GroupComponent;
};
```

### メンバーズ

**MSFT\_NetMainModeRuleFilters** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetMainModeRuleFilters** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetMainModeRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

フィルター処理されるメイン モードルール。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netmainmoderuleinprofile"} -->
## MSFT\_NetMainModeRuleInProfile クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netmainmoderuleinprofile
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ルールが特定のファイアウォール プロファイルに適用されることを示します。

ルールが特定のファイアウォール プロファイルに適用されることを示します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetMainModeRuleInProfile : MSFT_NetRuleInProfile
{
  MSFT_NetMainModeRule    REF PartComponent;
  MSFT_NetFirewallProfile REF GroupComponent;
  uint16                      Priority;
};
```

### メンバーズ

**MSFT\_NetMainModeRuleInProfile** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetMainModeRuleInProfile** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetFirewallProfile**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ファイアウォール プロファイル。
- PartComponent **の**
    - - データ型: **MSFT\_NetMainModeRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

メイン モードルール。
- **優先度**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netmainmoderulemmauthset"} -->
## MSFT\_NetMainModeRuleMMAuthSet クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netmainmoderulemmauthset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: メイン モードルールをフェーズ 1 認証セットに関連付けます。

メイン モードルールをフェーズ 1 認証セットに関連付けます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetMainModeRuleMMAuthSet : MSFT_NetSARuleMMAuth
{
  MSFT_NetMainModeRule REF GroupComponent;
  MSFT_NetIKEP1AuthSet REF PartComponent;
  uint16                   ActionOrder;
};
```

### メンバーズ

**MSFT\_NetMainModeRuleMMAuthSet** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetMainModeRuleMMAuthSet** クラスには、これらのプロパティがあります。

- **ActionOrder**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **GroupComponent**
    - - データ型: **MSFT\_NetMainModeRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

メイン モードルール。
- PartComponent **の**
    - - データ型: **MSFT\_NetIKEP1AuthSet**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

規則によって使用されるフェーズ 1 認証セット。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netmainmoderulemmcryptoset"} -->
## MSFT\_NetMainModeRuleMMCryptoSet クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netmainmoderulemmcryptoset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: メイン モード ルールをメイン モード暗号化セットに関連付けます。

メイン モード ルールをメイン モード暗号化セットに関連付けます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetMainModeRuleMMCryptoSet : MSFT_NetSARuleMMCrypto
{
  MSFT_NetMainModeRule   REF GroupComponent;
  MSFT_NetIKEMMCryptoSet REF PartComponent;
  uint16                     ActionOrder;
};
```

### メンバーズ

**MSFT\_NetMainModeRuleMMCryptoSet** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetMainModeRuleMMCryptoSet** クラスには、これらのプロパティがあります。

- **ActionOrder**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **GroupComponent**
    - - データ型: **MSFT\_NetMainModeRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

メイン モードルール。
- PartComponent **の**
    - - データ型: **MSFT\_NetIKEMMCryptoSet**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

このルールで使用されるメイン モードの暗号化セット。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netmainmodesa"} -->
## MSFT\_NetMainModeSA クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netmainmodesa
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MainMode SA。

MainMode SA。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetMainModeSA : CIM_IKESAEndpoint
{
  uint16   KeyModule;
  string   LocalEndpoint;
  string   RemoteEndpoint;
  uint32   MaxQMSAs;
  string   LocalFirstId;
  string   LocalSecondId;
  string   RemoteFirstId;
  string   RemoteSecondId;
  string   OtherGroupId;
  uint64   ExtendedFilterId;
  uint16   LocalUdpEncapsulationPort;
  uint16   RemoteUdpEncapsulationPort;
  string   IkePolicyKey;
  uint64   VirtualIfTunnelId;
  uint16   AuthenticationMethod;
  uint16   CipherAlgorithm;
  uint16   GroupId;
  uint16   HashAlgorithm;
  uint64   InitiatorCookie;
  string   OtherAuthenticationMethod;
  string   OtherCipherAlgorithm;
  string   OtherHashAlgorithm;
  uint64   ResponderCookie;
  string   VendorID;
  uint64   IdleDurationSeconds;
  uint64   LifetimeKilobytes;
  uint64   LifetimeSeconds;
  boolean  PacketLoggingActive;
  uint8    RefreshThresholdSecondsPercentage;
  uint8    RefreshThresholdKbytesPercentage;
  string   NameFormat;
  string   OtherTypeDescription;
  uint16   ProtocolIFType;
  uint16   ProtocolType;
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  string   Name;
  uint16   AvailableRequestedStates[];
  uint16   EnabledDefault;
  uint16   EnabledState;
  string   OtherEnabledState;
  uint16   RequestedState;
  datetime TimeOfLastStateChange;
  uint16   TransitioningToState;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
};
```

### メンバーズ

**MSFT\_NetMainModeSA** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetMainModeSA** クラスには、これらのプロパティがあります。

- **AuthenticationMethod**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- AvailableRequestedStates **の**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

CimInstance.ToString() で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。
- **CipherAlgorithm**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

SA によって使用される実際の暗号化アルゴリズム。

- **なし** (0)
- **DES** (2)
- **3DES** (6)
- **AES-128** (65001)
- **AES-192** (65002)
- **AES-256** (65003)
- **AES-GCM-128** (65004)
- **AES-GCM-192** (65005)
- **AES-GCM-256** (65006)
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- EnabledDefault **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- EnabledState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- ExtendedFilterId **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

拡張モード・フィルターと一致する QM ポリシーからのフィルター ID
- GroupId **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

GroupId プロパティは、フェーズ 1 のセキュリティ アソシエーション キー交換グループを提供します。 RFC2412からの既知のグループ識別子、付録 E は、グループ 1='768 ビット 素数'、グループ 2='1024 ビット 素数'、グループ 3 ='155 ビット フィールド要素を持つ楕円曲線グループ'、グループ 4= '185 ビット フィールド要素を持つ大きな楕円曲線グループ'、およびグループ 5='1536 ビット 素数' です。 Windows 8では、グループ 1、2、14、19、20、および 24 のみを使用できます。

- **なし** (0)
- **DH グループ 1** (1)
- **DH グループ 2** (2)
- **DH グループ 14** (14)
- **DH グループ 19** (19)
- **DH グループ 20** (20)
- **DH グループ 24** (24)
- hashAlgorithm **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

SA によって使用される実際のハッシュ アルゴリズム。

- **なし** (0)
- **MD5** (2)
- **SHA-1** (3)
- **SHA-256** (65001)
- **SHA-384** (65002)
- **AES-GMAC-128** (65003)
- **AES-GMAC-192** (65004)
- **AES-GMAC-256** (65005)
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **IdleDurationSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **IkePolicyKey**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

この SA に対応するメイン モード ポリシー プロバイダー コンテキストの GUID
- **InitiatorCookie**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

PolicyStore 内でこのインスタンスを一意に識別する文字列。
- **KeyModule**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

SA とその子 SA のネゴシエートに使用されるキー モジュール。
- **LifetimeKilobytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **LifetimeSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **LocalEndpoint**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

SA が適用されるローカル エンドポイントのアドレス。
- **LocalFirstId**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

最初の認証ローカル ID
- **LocalSecondId**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

2 番目の認証ローカル ID
- **LocalUdpEncapsulationPort**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

NAT-T のローカル UDP カプセル化ポート
- MaxQMSA **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

再ネゴシエーションが必要になる前に、この SA で確立できるクイック モード SA の最大数。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **NameFormat**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OtherAuthenticationMethod**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- その他のCipherAlgorithm
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OtherEnabledState**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- OtherGroupId **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

GroupId の拡張機能
- OtherHashAlgorithm **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OtherTypeDescription**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **PacketLoggingActive**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ProtocolIFType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ProtocolType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **RefreshThresholdKbytesPercentage**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み
- 修飾子: **MinValue** (0)、MaxValue **(100)**、**オーバーライド** ("RefreshThresholdKbytesPercentage")

このプロパティは無視されます。
- **RefreshThresholdSecondsPercentage**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み
- 修飾子: **MinValue** (0)、MaxValue **(100)、オーバーライド ("RefreshThresholdSecondsPercentage") を** します。

このプロパティは無視されます。
- RemoteEndpoint **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

SA が適用されるリモート エンドポイントのアドレス。
- **RemoteFirstId**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

最初の認証リモート ID
- **RemoteSecondId**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

2 番目の認証リモート ID
- RemoteUdpEncapsulationPort **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

NAT-T のリモート UDP カプセル化ポート
- RequestedState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ResponderCookie**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **SystemCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **TimeOfLastStateChange**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **TransitioningToState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **VendorID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- VirtualIfTunnelId **を** する
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

ID/ハンドルから仮想インターフェイスへのトンネリング状態

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netnetworklayersecurityfilter"} -->
## MSFT\_NetNetworkLayerSecurityFilter クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netnetworklayersecurityfilter
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: トラフィックが暗号化されているかどうかなど、特定の高レベルのセキュリティ制約に基づいてトラフィックをフィルター処理します。 トラフィックが規則を通過するには、接続セキュリティ規則を作成する必要があります。

トラフィックが暗号化されているかどうかなど、特定の高レベルのセキュリティ制約に基づいてトラフィックをフィルター処理します。 トラフィックが規則を通過するには、接続セキュリティ規則を作成する必要があります。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetNetworkLayerSecurityFilter : CIM_FilterEntryBase
{
  uint16   Authentication;
  uint16   Encryption;
  boolean  OverrideBlockRules;
  string   LocalUsers;
  string   RemoteUsers;
  string   RemoteMachines;
  string   Name;
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  boolean  IsNegated;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
};
```

### メンバーズ

**MSFT\_NetNetworkLayerSecurityFilter** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetNetworkLayerSecurityFilter** クラスには、これらのプロパティがあります。

- **認証**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

認証を要求するかどうか。 NoEncapsulation は、すべてのパケットではなく、トラフィック フローの開始時に 1 回だけ認証が必要であることを意味します。

- **NotRequired** (0)
- **必須** (1)
- **NoEncapsulation** (2)
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

CimInstance.ToString() で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **暗号化**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

暗号化を要求するかどうか。 動的暗号化とは、最初のパケットが保護されていても暗号化されないことを意味します。

- **NotRequired** (0)
- **必須** (1)
- **動的** (2)
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

PolicyStore 内でこのインスタンスを一意に識別する文字列。
- IsNegated **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **LocalUsers**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

この規則で許可されているローカル ユーザーを記述する SDDL 文字列。 これが空の場合、すべてのユーザーが許可されます。 LocalUsers/RemoteUsers/RemoteMachines が指定されている場合は、接続的に適用されます。これは "Allow-Bypass" ルールであり、ProtectionLevel を None (認証が必要) の上に設定する必要があります。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OverrideBlockRules**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このルールをブロック ルールよりも優先するかどうかを指定します。 この設定は、特定の RemoteUsers または RemoteMachines での認証を必要とする許可ルールにのみ適用できます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- RemoteMachines **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

この規則で許可されているリモート マシンを記述する SDDL 文字列。 これが空の場合、すべてのユーザーが許可されます。 LocalUsers/RemoteUsers/RemoteMachines が指定されている場合は、接続的に適用されます。これは "Allow-Bypass" ルールであり、ProtectionLevel を None (認証が必要) の上に設定する必要があります。
- **RemoteUsers**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

この規則で許可されているリモート ユーザーを記述する SDDL 文字列。 これが空の場合、すべてのユーザーが許可されます。 LocalUsers/RemoteUsers/RemoteMachines が指定されている場合は、接続的に適用されます。これは "Allow-Bypass" ルールであり、ProtectionLevel を None (認証が必要) の上に設定する必要があります。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **SystemCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netpolicyrulefilters"} -->
## MSFT\_NetPolicyRuleFilters クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netpolicyrulefilters
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ポリシー ルールをフィルターに関連付けます。

ポリシー ルールをフィルターに関連付けます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetPolicyRuleFilters : CIM_Component
{
  CIM_PolicyRule      REF GroupComponent;
  CIM_FilterEntryBase REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetPolicyRuleFilters** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetPolicyRuleFilters** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **CIM\_PolicyRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ルール。
- PartComponent **の**
    - - データ型: **CIM\_FilterEntryBase**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ルールに関連付けられているフィルター。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netprotocolportfilter"} -->
## MSFT\_NetProtocolPortFilter クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netprotocolportfilter
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: プロトコルとポートに基づいてトラフィックをフィルター処理します。

プロトコルとポートに基づいてトラフィックをフィルター処理します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetProtocolPortFilter : CIM_FilterEntryBase
{
  string   Protocol;
  string   RemotePort[];
  string   LocalPort[];
  string   IcmpType[];
  uint32   DynamicTransport;
  string   Name;
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  boolean  IsNegated;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
};
```

### メンバーズ

**MSFT\_NetProtocolPortFilter** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetProtocolPortFilter** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

CimInstance.ToString() で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- DynamicTransport **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アドレス、プロトコル、ポートの従来のタプルではなく、特定の種類の仮想トランスポートによってエンドポイントとの間のトラフィックをフィルター処理できます。

- **0**
- **1**
- **2**
- **4**
- **8**
- **16**
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- IcmpType **を** する
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

プロトコルが ICMPv4 または ICMPv6 の場合にのみ適用されます。 このフィルターが適用される ICMP の種類とコードのペア。 型とコードの値が 0 から 255 までの数値である、ICMP 型 (0 から 255)、または Type.Code 形式の ICMP 型/コード ペアを指定できます。
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

PolicyStore 内でこのインスタンスを一意に識別する文字列。
- IsNegated **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **LocalPort**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

プロトコルが TCP または UDP の場合にのみ適用されます。 このフィルターが適用されるローカル ポート。 数値または範囲 0 から 65535、または Any、RPC、RPC-EPMap、IPHTTPSIn、PlayToDiscovery のいずれかです。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **プロトコル**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィルターが適用される IP プロトコル番号。 0 から 255、または ICMPv4、ICMPv6、TCP、UDP のいずれかです。
- **RemotePort**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

プロトコルが TCP または UDP の場合にのみ適用されます。 このフィルターが適用されるリモート ポート。 0 から 65535 の数値または範囲、または任意の IPHTTPSOut のいずれかを指定できます。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **SystemCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netquickmodesa"} -->
## MSFT\_NetQuickModeSA クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netquickmodesa
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: クイック モード SA。

クイック モード SA。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetQuickModeSA : CIM_IPsecSAEndpoint
{
  string   LocalEndpoint;
  string   RemoteEndpoint;
  uint16   LocalPort;
  uint16   RemotePort;
  uint64   TrafficLuid;
  UINT8    IpProtocol;
  string   InterfaceAlias;
  uint64   RealIfProfileId;
  uint16   LocalUdpEncapsulationPort;
  uint16   RemoteUdpEncapsulationPort;
  uint32   Flags;
  string   TransportLayerFilterName;
  uint64   MmSaId;
  uint32   FirstTransformType;
  uint32   FirstIntegrityAlgorithm;
  uint32   FirstCipherAlgorithm;
  uint32   SecondTransformType;
  uint32   SecondIntegrityAlgorithm;
  uint32   SecondCipherAlgorithm;
  uint32   SecondSPI;
  string   PeerV4PrivateAddress;
  uint32   PfsGroupId;
  uint64   QuickModeFilterId;
  uint64   LifetimePackets;
  uint32   NdAllowClearTimeoutSeconds;
  uint32   NapContext;
  uint32   QmSaId;
  uint64   VirtualIfTunnelId;
  uint64   TrafficSelectorId;
  string   MmTargetName;
  string   EmTargetName;
  uint64   ExplicitCredentials;
  uint16   DFHandling;
  uint16   EncapsulationMode;
  boolean  InboundDirection;
  boolean  PFSInUse;
  uint32   SPI;
  uint64   IdleDurationSeconds;
  uint64   LifetimeKilobytes;
  uint64   LifetimeSeconds;
  boolean  PacketLoggingActive;
  uint8    RefreshThresholdSecondsPercentage;
  uint8    RefreshThresholdKbytesPercentage;
  string   NameFormat;
  string   OtherTypeDescription;
  uint16   ProtocolIFType;
  uint16   ProtocolType;
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  string   Name;
  uint16   AvailableRequestedStates[];
  uint16   EnabledDefault;
  uint16   EnabledState;
  string   OtherEnabledState;
  uint16   RequestedState;
  datetime TimeOfLastStateChange;
  uint16   TransitioningToState;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
};
```

### メンバーズ

**MSFT\_NetQuickModeSA** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetQuickModeSA** クラスには、これらのプロパティがあります。

- AvailableRequestedStates **の**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

CimInstance.ToString() で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- DFHandling **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **EmTargetName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

拡張モード ターゲット SPN
- EnabledDefault **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- EnabledState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **EncapsulationMode**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- ExplicitCredentials **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

明示的な資格情報の省略可能なハンドル
- **FirstCipherAlgorithm**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

最初の操作の暗号アルゴリズム

- **なし** (0)
- **DES** (2)
- **3DES** (6)
- **AES-128** (65001)
- **AES-192** (65002)
- **AES-256** (65003)
- **AES-GCM-128** (65004)
- **AES-GCM-192** (65005)
- **AES-GCM-256** (65006)
- **FirstIntegrityAlgorithm**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

最初の操作の整合性アルゴリズム

- **なし** (0)
- **MD5** (2)
- **SHA-1** (3)
- **SHA-256** (65001)
- **AES-GMAC-128** (65003)
- **AES-GMAC-192** (65004)
- **AES-GMAC-256** (65005)
- **FirstTransformType**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

First Transform 型
- **フラグの**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

SA フラグ
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **IdleDurationSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- InboundDirection **を** する
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

PolicyStore 内でこのインスタンスを一意に識別する文字列。
- **InterfaceAlias**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ローカル インターフェイスのエイリアス
- IpProtocol **の**
    - - データ型: **UINT8**
- アクセスの種類: 読み取り専用

このトラフィックの IP プロトコル。 トラフィックが一致するフィルターよりも一般的な場合にのみ指定されます
- **LifetimeKilobytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **LifetimePackets**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

パケット数によるリフティング
- **LifetimeSeconds**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **LocalEndpoint**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

SA が適用されるローカル エンドポイントのアドレス。
- **LocalPort**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

SA が適用されるローカル コンピューター のポート。すべてのポートに対して 0。
- **LocalUdpEncapsulationPort**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

NAT トラバーサル用のローカル Udp カプセル化ポート
- mmSaId **を** する
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

関連付けられているメイン モードの ID
- mmTargetName **を** する
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

メイン モード ターゲット SPN
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **NameFormat**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **NapContext**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ネットワーク アクセス保護コンテキスト
- **NdAllowClearTimeoutSeconds**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

タイムアウト後、IPsec SA はネゴシエーション検出モードでクリアに入ってくるパケットの受け入れを停止する必要があります
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OtherEnabledState**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OtherTypeDescription**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **PacketLoggingActive**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **PeerV4PrivateAddress**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

NAT の背後にあるピアのプライベート アドレス
- PfsGroupId **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

完全前方秘密グループ ID

- **なし** (0)
- **DH グループ 1** (1)
- **DH グループ 2** (2)
- **DH グループ 14** (14)
- **DH グループ 19** (19)
- **DH グループ 20** (20)
- **DH グループ 24** (24)
- **メイン モード** と同じです (65535)
- PFSInUse **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ProtocolIFType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ProtocolType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- QmSaId **を** する
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

同時 CA のタイブラキングの識別子
- QuickModeFilterId **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

この SA に対応するFWPS\_LAYER\_IPSEC\_XX層 FWPS フィルターの LUID
- **RealIfProfileId**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

トラフィックが送信される、またはネットワークから送信される実際のインターフェイスに対応するプロファイル ID。
- **RefreshThresholdKbytesPercentage**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み
- 修飾子: **MinValue** (0)、MaxValue **(100)**、**オーバーライド** ("RefreshThresholdKbytesPercentage")

このプロパティは無視されます。
- **RefreshThresholdSecondsPercentage**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み
- 修飾子: **MinValue** (0)、MaxValue **(100)、オーバーライド ("RefreshThresholdSecondsPercentage") を** します。

このプロパティは無視されます。
- RemoteEndpoint **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

SA が適用されるリモート エンドポイントのアドレス。
- **RemotePort**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

SA が適用されるリモート マシン ポート。すべてのポートに対して 0。
- RemoteUdpEncapsulationPort **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

NAT トラバーサル用のリモート Udp カプセル化ポート
- RequestedState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **SecondCipherAlgorithm**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

2 番目の操作の暗号アルゴリズム

- **なし** (0)
- **DES** (2)
- **3DES** (6)
- **AES-128** (65001)
- **AES-192** (65002)
- **AES-256** (65003)
- **AES-GCM-128** (65004)
- **AES-GCM-192** (65005)
- **AES-GCM-256** (65006)
- **SecondIntegrityAlgorithm**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

2 番目の操作の整合性アルゴリズム

- **なし** (0)
- **MD5** (2)
- **SHA-1** (3)
- **SHA-256** (65001)
- **AES-GMAC-128** (65003)
- **AES-GMAC-192** (65004)
- **AES-GMAC-256** (65005)
- SecondSPI **を** する
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

最初の操作の spi
- SecondTransformType **を** する
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

2 番目の変換の種類
- **SPI**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **SystemCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **TimeOfLastStateChange**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **TrafficLuid**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

トラフィックの種類がトランスポート モードの場合、これは、このトラフィックに対応する FWPS トランスポート層フィルターの LUID です。 トラフィックの種類がトンネル モードの場合、これは関連付けられている QM ポリシーの LUID です。 トンネル モードでは、これはトンネルの QM トラフィック セレクターを表します。
- **TrafficSelectorId**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

トラフィック セレクターを Virtual-IF する ID/ハンドル
- **TransitioningToState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **TransportLayerFilterName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

一致するトランスポート フィルターの名前
- VirtualIfTunnelId **を** する
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

トンネル状態を Virtual-IF する ID/ハンドル

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netruleinprofile"} -->
## MSFT\_NetRuleInProfile クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netruleinprofile
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ルールが特定のファイアウォール プロファイルに適用されることを示します。

ルールが特定のファイアウォール プロファイルに適用されることを示します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetRuleInProfile : CIM_PolicySetComponent
{
  MSFT_NetFirewallProfile REF GroupComponent;
  CIM_PolicyRule          REF PartComponent;
  uint16                      Priority;
};
```

### メンバーズ

**MSFT\_NetRuleInProfile** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetRuleInProfile** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetFirewallProfile**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ファイアウォール プロファイル。
- PartComponent **の**
    - - データ型: **CIM\_PolicyRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

プロファイル内のポリシールール。
- **優先度**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netsaactioninsarule"} -->
## MSFT\_NetSAActionInSARule クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netsaactioninsarule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IPsec 規則を認証セットと暗号化セットにリンクします。

IPsec 規則を認証セットと暗号化セットにリンクします。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetSAActionInSARule : CIM_PolicyActionInPolicyRule
{
  CIM_SARule   REF GroupComponent;
  CIM_SAAction REF PartComponent;
  uint16           ActionOrder;
};
```

### メンバーズ

**MSFT\_NetSAActionInSARule** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetSAActionInSARule** クラスには、これらのプロパティがあります。

- **ActionOrder**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **GroupComponent**
    - - データ型: **CIM\_SARule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

IPsec 規則。
- PartComponent **の**
    - - データ型: **CIM\_SAAction**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

認証/暗号化セット。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netsaassociation"} -->
## MSFT\_NetSAAssociation クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netsaassociation
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MainMode SA。

MainMode SA。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetSAAssociation : CIM_Phase1SAUsedForPhase2
{
  CIM_SecurityAssociationEndpoint REF Antecedent;
  CIM_IPsecSAEndpoint             REF Dependent;
};
```

### メンバーズ

**MSFT\_NetSAAssociation** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetSAAssociation** クラスには、これらのプロパティがあります。

- **継続元**
    - - データ型: **CIM\_SecurityAssociationEndpoint**
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- 依存 **の**
    - - データ型: **CIM\_IPsecSAEndpoint**
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netsarule"} -->
## MSFT\_NetSARule クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netsarule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IPsec 規則を表します。 サブタイプは、接続セキュリティ規則 (MSFT\_NetConSecRule) とメイン モード規則 (MSFT\_NetMainModeRule) を区別します。

IPsec 規則を表します。 サブタイプは、接続セキュリティ規則 (MSFT\_NetConSecRule) とメイン モード規則 (MSFT\_NetMainModeRule) を区別します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetSARule : CIM_SARule
{
  string Platforms[];
  string RuleGroup;
  string DisplayName;
  string DisplayGroup;
  uint16 Profiles;
  string MainModeCryptoSet;
  string QuickModeCryptoSet;
  string Phase1AuthSet;
  string Phase2AuthSet;
  uint16 PrimaryStatus;
  uint32 StatusCode;
  string Status;
  uint16 EnforcementStatus[];
  uint16 PolicyStoreSourceType;
  string PolicyStoreSource;
};
```

### メンバーズ

**MSFT\_NetSARule** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetSARule** クラスには、これらのプロパティがあります。

- **DisplayGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このルールが属するグループ。 このフィールドは RuleGroup の値に基づいており、このフィールドへの変更は無視されます。
- DisplayName **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このルールのローカライズされた名前。 このフィールドの値は、ElementName の値に基づいています。 このフィールドの変更は無視されます。
- **EnforcementStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得された場合は、ルールの現在の適用状態を記述します。

- **無効な** (0)
- **フル** (1)
- **FirewallOffInProfile** (2)
- **CategoryOff** (3)
- **DisabledObject** (4)
- **InactiveProfile** (5)
- **LocalAddressResolutionEmpty** (6)
- **RemoteAddressResolutionEmpty** (7)
- **LocalPortResolutionEmpty** (8)
- **RemotePortResolutionEmpty** (9)
- **InterfaceResolutionEmpty** (10)
- **ApplicationResolutionEmpty** (11)
- **RemoteMachineEmpty** (12)
- **RemoteUserEmpty** (13)
- **LocalGlobalOpenPortsDisallowed** (14)
- **LocalAuthorizedApplicationsDisallowed** (15)
- **LocalFirewallRulesDisallowed** (16)
- **LocalConsecRulesDisallowed** (17)
- **NotTargetPlatform** (18)
- **OptimizedOut** (19)
- **LocalUserEmpty** (20)
- **TransportMachinesEmpty** (21)
- **TunnelMachinesEmpty** (22)
- **TupleResolutionEmpty** (23)
- **MainModeCryptoSet**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

メイン モードに使用する MainModeCryptoSet の InstanceID。
- **Phase1AuthSet**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

フェーズ 1 認証に使用する Phase1AuthenticationSet の InstanceID。
- **Phase2AuthSet**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

フェーズ 2 認証に使用する Phase2AuthenticationSet の InstanceID。
- **プラットフォームの**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

ルールが適用できるプラットフォームを指定します。 null の場合、ルールはすべてのプラットフォームに適用されます (既定値)。 各エントリは Major.Minor+ という形式になります (例: 6.0、6.1 以降、6.2)。 + が指定されている場合は、ルールがそのバージョン以上に適用されることを意味します。 たとえば、Windows Vistaは 6 または 6.0、Windows 7 以降は 6.1 以降として表すことができます。 + は、リスト内の最後の項目にのみ添付できます。 6.0 以降は null (すべてのプラットフォーム) と同じものを意味するため無効です。
- **PolicyStoreSource**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得され、TracePolicyStoreSource オプションが設定されている場合は、この規則の元の PolicyStore へのパスが含まれます。
- **PolicyStoreSourceType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このオブジェクトが ActiveStore から取得され、TracePolicyStoreSource オプションが設定されている場合、この規則の元の PolicyStore の種類が記述されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。 PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。 "OK" は、ManagedElement が正常に機能していることを示します。 "低下" は、ManagedElement が通常より低く機能していることを示します。 "Error" は、ManagedElement がエラー状態であることを示します。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約済み** (...)
- **ベンダー予約** (0x8000.. )
- **プロファイルの**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このルールがアクティブになっているプロファイル。

- **任意の** (0)
- **パブリック** (0x4)
- **プライベート** (0x2)
- **ドメイン** (0x1)
- QuickModeCryptoSet **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

クイック モードに使用する QuickModeCryptoSet の InstanceID。
- **RuleGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このルールが属するグループのロケールに依存しない名前。 このフィールドが null 以外の場合、セキュリティが強化されたファイアウォールWindowsは、この規則がWindows コンポーネントまたはインストールされているアプリケーションに属し、ルールの一部 (名前、説明、プログラム、サービスを含むがこれらに限定されない) が保護されていることを前提としています。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ルールの詳細な状態 (文字列)。
- StatusCode **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

数値エラー コードとしてのルールの詳細な状態。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netsaruleemauth"} -->
## MSFT\_NetSARuleEMAuth クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netsaruleemauth
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IPsec 規則をフェーズ 2 認証セットに関連付けます。

IPsec 規則をフェーズ 2 認証セットに関連付けます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetSARuleEMAuth : MSFT_NetSAActionInSARule
{
  CIM_SARule           REF GroupComponent;
  MSFT_NetIKEP2AuthSet REF PartComponent;
  uint16                   ActionOrder;
};
```

### メンバーズ

**MSFT\_NetSARuleEMAuth** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetSARuleEMAuth** クラスには、これらのプロパティがあります。

- **ActionOrder**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **GroupComponent**
    - - データ型: **CIM\_SARule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

IPsec 規則。
- PartComponent **の**
    - - データ型: **MSFT\_NetIKEP2AuthSet**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

規則によって使用されるフェーズ 2 認証セット。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netsarulemmauth"} -->
## MSFT\_NetSARuleMMAuth クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netsarulemmauth
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IPsec 規則をフェーズ 1 認証セットに関連付けます。

IPsec 規則をフェーズ 1 認証セットに関連付けます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetSARuleMMAuth : MSFT_NetSAActionInSARule
{
  CIM_SARule           REF GroupComponent;
  MSFT_NetIKEP1AuthSet REF PartComponent;
  uint16                   ActionOrder;
};
```

### メンバーズ

**MSFT\_NetSARuleMMAuth** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetSARuleMMAuth** クラスには、これらのプロパティがあります。

- **ActionOrder**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **GroupComponent**
    - - データ型: **CIM\_SARule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

IPsec 規則。
- PartComponent **の**
    - - データ型: **MSFT\_NetIKEP1AuthSet**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

規則によって使用されるフェーズ 1 認証セット。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netsarulemmcrypto"} -->
## MSFT\_NetSARuleMMCrypto クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netsarulemmcrypto
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IPsec 規則をメイン モードの暗号化セットに関連付けます。

IPsec 規則をメイン モードの暗号化セットに関連付けます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetSARuleMMCrypto : MSFT_NetSAActionInSARule
{
  CIM_SARule             REF GroupComponent;
  MSFT_NetIKEMMCryptoSet REF PartComponent;
  uint16                     ActionOrder;
};
```

### メンバーズ

**MSFT\_NetSARuleMMCrypto** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetSARuleMMCrypto** クラスには、これらのプロパティがあります。

- **ActionOrder**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **GroupComponent**
    - - データ型: **CIM\_SARule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

IPsec 規則。
- PartComponent **の**
    - - データ型: **MSFT\_NetIKEMMCryptoSet**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

このルールで使用されるメイン モード暗号化セット。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netsaruleqmcrypto"} -->
## MSFT\_NetSARuleQMCrypto クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netsaruleqmcrypto
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IPsec 規則をクイック モード暗号化セットに関連付けます。

IPsec 規則をクイック モード暗号化セットに関連付けます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetSARuleQMCrypto : MSFT_NetSAActionInSARule
{
  CIM_SARule             REF GroupComponent;
  MSFT_NetIKEQMCryptoSet REF PartComponent;
  uint16                     ActionOrder;
};
```

### メンバーズ

**MSFT\_NetSARuleQMCrypto** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetSARuleQMCrypto** クラスには、これらのプロパティがあります。

- **ActionOrder**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **GroupComponent**
    - - データ型: **CIM\_SARule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

IPsec 規則。
- PartComponent **の**
    - - データ型: **MSFT\_NetIKEQMCryptoSet**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

このルールで使用されるクイック モード暗号化セット。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netsecdeltacollection"} -->
## MSFT\_NetSecDeltaCollection クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netsecdeltacollection
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IPSec ポリシーデルタ。

IPSec ポリシーデルタ

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetSecDeltaCollection : CIM_SettingData
{
  uint16 Action;
  string IPv6Addresses[];
  string IPv4Addresses[];
  string PolicyStore;
  string IPsecRuleName;
  uint16 EndpointType;
  string NameResolutionFailures[];
  string IPsecRuleDisplayName;
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**MSFT\_NetSecDeltaCollection** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetSecDeltaCollection** クラスには、これらのプロパティがあります。

- **アクションの**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

アクション

- の追加 (0)
- **削除** (1)
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

CimInstance.ToString() で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **EndpointType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

エンドポイントの種類

- **Endpoint1** (0)
- **Endpoint2** (1)
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約済み
- IPsecRuleDisplayName **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

IPsec 規則の DisplayName。
- IPsecRuleName **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

IPsec 規則名
- **IPv4Addresses**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

V4 アドレスの配列
- **IPv6Addresses**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

V6 アドレスの配列
- **NameResolutionFailures**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

名前解決に失敗した名前の配列
- **PolicyStore**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ポリシー ストア

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netsecuritysettingdata"} -->
## MSFT\_NetSecuritySettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netsecuritysettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IPsec のグローバル設定。

IPsec のグローバル設定。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetSecuritySettingData : MSFT_NetSettingData
{
  uint16 EnableStatefulFtp;
  uint16 EnableStatefulPptp;
  uint16 Profile;
  uint16 CertValidationLevel;
  uint32 MaxSAIdleTimeSeconds;
  uint16 AllowIPsecThroughNAT;
  uint16 KeyEncoding;
  uint32 Exemptions;
  uint16 RequireFullAuthSupport;
  string RemoteMachineTunnelAuthorizationList;
  string RemoteUserTunnelAuthorizationList;
  string RemoteMachineTransportAuthorizationList;
  string RemoteUserTransportAuthorizationList;
  uint16 EnablePacketQueuing;
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**MSFT\_NetSecuritySettingData** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetSecuritySettingData** クラスには、これらのプロパティがあります。

- AllowIPsecThroughNAT **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

IPsec が使用されている場合は、NAT トラバーサルを有効にするために追加の作業が必要です。 この設定は、どの側 NAT トラバーサルを試行するかを示します。

- **なし** (0)
- **サーバー** (1)
- **両方の** (2)
- **NotConfigured** (65535)
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

CimInstance.ToString() で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。
- **CertValidationLevel**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

証明書が拒否される原因となる証明書の問題の種類を指定します。

- **なし** (0)
- **CRL チェック** の試行 (1)
- CRL チェック**が必要な ** (2)
- **NotConfigured** (65535)
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- EnablePacketQueuing **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

RSS に似た機能のパケットの IPSec キューを切り替える

- **NotConfigured** (0)
- **Receive** (1)
- **転送** (2)
- EnableStatefulFtp **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ステートフル FTP を有効にするかどうか。

- **False** (0)
- **True** (1)
- **NotConfigured** (2)
- EnableStatefulPptp **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ステートフル PPTP を有効にするかどうか。

- **False** (0)
- **True** (1)
- **NotConfigured** (2)
- **除外**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

トラフィックの除外

- **なし** (0)
- **NeighborDiscovery** (1)
- **Icmp** (2)
- **RouterDiscovery** (4)
- **Dhcp** (8)
- NotConfigured**の ** (4294967295)
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約済み
- **KeyEncoding**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

事前共有キーをエンコードする方法。

- **UTF-16** (0)
- **UTF-8** (1)
- **NotConfigured** (65535)
- MaxSAIdleTimeSeconds **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

SA が停止する前にアイドル状態になる可能性がある最大時間 (秒単位)。 0 は未構成を意味します。
- **プロファイル**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

現在のプロファイル。 これは ActiveStore でのみ有効です。

- **なし** (0)
- **パブリック** (0x4)
- **プライベート** (0x2)
- **ドメイン** (0x1)
- **該当しない** (0xffff)
- **RemoteMachineTransportAuthorizationList**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

リモート マシン トランスポート SA 承認用の SDDL
- RemoteMachineTunnelAuthorizationList **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

リモート マシン トンネル SA 承認用の SDDL
- RemoteUserTransportAuthorizationList **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

リモート ユーザー トランスポート SA 承認用の SDDL
- RemoteUserTunnelAuthorizationList **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

リモート ユーザー トンネル SA 承認用の SDDL
- RequireFullAuthSupport **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

キー モジュールごとに完全な認証セットを日和見的に一致させる

- **False** (0)
- **True** (1)
- **NotConfigured** (2)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netservicefilter"} -->
## MSFT\_NetServiceFilter クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netservicefilter
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 送受信されるサービスWindowsに基づいてトラフィックをフィルター処理します。

送受信されるサービスWindowsに基づいてトラフィックをフィルター処理します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetServiceFilter : CIM_FilterEntryBase
{
  string   ServiceName;
  string   Name;
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  boolean  IsNegated;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
};
```

### メンバーズ

**MSFT\_NetServiceFilter** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetServiceFilter** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

CimInstance.ToString() で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **CreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

PolicyStore 内でこのインスタンスを一意に識別する文字列。
- IsNegated **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **ServiceName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

フィルター処理するサービスの短い名前。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **SystemCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

WMI プロバイダーによる内部使用専用に予約されています。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netsettingdata-wfascim"} -->
## MSFT\_NetSettingData クラス (WFasCim) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netsettingdata-wfascim
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT\_NetIPsecDoSPSetting や MSFT\_NetSecuritySettingData などのネットワーク設定データにアクセスするクラスの基本クラスとして機能します。

[**MSFT\_NetIPsecDoSPSetting**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netipsecdospsetting) や [**MSFT\_NetSecuritySettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netsecuritysettingdata)など、ネットワーク設定データにアクセスするクラスの基底クラスとして機能します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetSettingData : CIM_SettingData
{
};
```

### メンバーズ

**MSFT\_NetSettingData** クラスはメンバーを定義しません。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/network-security-classes"} -->
## WFasCim プロバイダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/network-security-classes
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2024-05-17
- Summary: WFasCim プロバイダーは、ネットワーク セキュリティとフィルター処理機能を公開します。

このセクションでは、 で定義され、`WFasCim.mof` で実装された Windows ファイアウォールと高度なセキュリティ共通情報モジュール (WFasCim) プロバイダー クラス (`WFasCim.dll` 用) のリファレンス情報を提供します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/open-msft-netgpo"} -->
## MSFT\_NetGPO クラスの Open メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/open-msft-netgpo
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: グループ ポリシー オブジェクト (GPO) を読み取り、結果をローカルにキャッシュします。

グループ ポリシー オブジェクト (GPO) を読み取り、結果をローカルにキャッシュします。

### 構文

```mof
uint32 Open(
  [in]  string PolicyStore,
  [in]  string DomainController,
  [out] String GPOSession
);
```

### パラメーター

- *PolicyStore* [in]
    - ポリシー ストアの名前。
- *DomainController* [in]
    - ドメイン コントローラーの名前。
- *GPOSession* [out]
    - このメソッドから制御が戻るときに、GPO セッション識別子が格納されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/queryisolationtype-msft-netaddressfilter"} -->
## MSFT\_NetAddressFilter クラスの QueryIsolationType メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/queryisolationtype-msft-netaddressfilter
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 指定したネットワーク アドレスがイントラネットまたはインターネット ネットワークを指しているかどうかを判断します。

指定したネットワーク アドレスがイントラネットまたはインターネット ネットワークを指しているかどうかを判断します。

### 構文

```mof
uint32 QueryIsolationType(
  [in]  uint32 InterfaceIndex,
  [in]  string RemoteAddress,
  [out] uint32 IsolationType
);
```

### パラメーター

- *InterfaceIndex* [in]
    - ネットワーク アドレスのネットワーク インターフェイスのインデックス。
- *RemoteAddress* [in]
    - リモート ネットワーク アドレス。
- *IsolationType* [out]
    - ネットワーク アドレスがイントラネットまたはインターネット ネットワークを指しているかどうかを示す値を受け取ります。 このパラメーターは、次のいずれかの値を返します。

| 価値 | 意味 |
| --- | --- |
| - 0 | ネットワーク アドレスはイントラネット ネットワークを指します。 |
| - 1 | ネットワーク アドレスはインターネット ネットワークを指します。 |

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8.1 |
| サポートされている最小サーバー | Windows Server 2012 R2 |
| Namespace | Root\standardcimv2 |
| MOF | - WFasCim.Mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/registerhypervvmcreator-msft-netfirewallhypervvmcreator"} -->
## MSFT_NetFirewallHyperVVMCreator クラスの RegisterHyperVVMCreator メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/registerhypervvmcreator-msft-netfirewallhypervvmcreator
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2024-05-17
- Summary: Hyper-V VM Creator をファイアウォール サービスに登録します。

Hyper-V VM Creator をファイアウォール サービスに登録します。

### 構文

```mof
uint32 RegisterHyperVVMCreator(
  [in] string VMCreatorId, 
  [in] string FriendlyName
); 
```

### パラメーター

`VMCreatorId` [in]

登録するHyper-V VM Creator の一意の GUID 識別子の文字列表現。

`FriendlyName` [in]

Hyper-V VM Creator のフレンドリ名。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | WFasCim.mof |
| DLL | WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/rename-msft-netconsecrule"} -->
## MSFT\_NetConSecRule クラスの名前変更メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/rename-msft-netconsecrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このルールの名前を変更します。

このルールの名前を変更します。

### 構文

```mof
uint32 Rename(
  [in] string NewName
);
```

### パラメーター

- *NewName* [in]
    - ルールの新しい名前。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/rename-msft-netfirewallhypervrule"} -->
## MSFT_NetFirewallHyperVRule クラスの Rename メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/rename-msft-netfirewallhypervrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2024-05-16
- Summary: このルールの名前を変更します。

このルールの名前を変更します。

### 構文

```mof
uint32 Rename
(
  [in] string NewName
);
```

### パラメーター

`NewName` [in]

ルールの新しい名前。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | WFasCim.mof |
| DLL | WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/rename-msft-netfirewallrule"} -->
## MSFT\_NetFirewallRule クラスの名前変更メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/rename-msft-netfirewallrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このルールの名前を変更します。

このルールの名前を変更します。

### 構文

```mof
uint32 Rename(
  [in] string NewName
);
```

### パラメーター

- *NewName* [in]
    - ルールの新しい名前。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/rename-msft-netikemmcryptoset"} -->
## MSFT\_NetIKEMMCryptoSet クラスの名前変更メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/rename-msft-netikemmcryptoset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このセットの名前を変更します。

このセットの名前を変更します。

### 構文

```mof
uint32 Rename(
  [in] string NewName
);
```

### パラメーター

- *NewName* [in]
    - セットの新しい名前。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/rename-msft-netikep1authset"} -->
## MSFT\_NetIKEP1AuthSet クラスの名前変更メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/rename-msft-netikep1authset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このセットの名前を変更します。

このセットの名前を変更します。

### 構文

```mof
uint32 Rename(
  [in] string NewName
);
```

### パラメーター

- *NewName* [in]
    - セットの新しい名前。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/rename-msft-netikep2authset"} -->
## MSFT\_NetIKEP2AuthSet クラスの名前変更メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/rename-msft-netikep2authset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このセットの名前を変更します。

このセットの名前を変更します。

### 構文

```mof
uint32 Rename(
  [in] string NewName
);
```

### パラメーター

- *NewName* [in]
    - セットの新しい名前。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/rename-msft-netikeqmcryptoset"} -->
## MSFT\_NetIKEQMCryptoSet クラスの名前変更メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/rename-msft-netikeqmcryptoset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このセットの名前を変更します。

このセットの名前を変更します。

### 構文

```mof
uint32 Rename(
  [in] string NewName
);
```

### パラメーター

- *NewName* [in]
    - セットの新しい名前。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/rename-msft-netmainmoderule"} -->
## MSFT\_NetMainModeRule クラスの名前変更メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/rename-msft-netmainmoderule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このルールの名前を変更します。

このルールの名前を変更します。

### 構文

```mof
uint32 Rename(
  [in] string NewName
);
```

### パラメーター

- *NewName* [in]
    - ルールの新しい名前。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/save-msft-netgpo"} -->
## MSFT\_NetGPO クラスの Save メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/save-msft-netgpo
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ローカル のキャッシュされたグループ ポリシー オブジェクト (GPO) 情報を Active Directory Domain Services (AD DS) に書き戻します。

ローカル のキャッシュされたグループ ポリシー オブジェクト (GPO) 情報を Active Directory Domain Services (AD DS) に書き戻します。

### 構文

```mof
uint32 Save(
  [in] String GPOSession
);
```

### パラメーター

- *GPOSession* [in]
    - GPO セッション識別子。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/setpolicydelta-msft-netconsecrule"} -->
## MSFT\_NetConSecRule クラスの SetPolicyDelta メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/setpolicydelta-msft-netconsecrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IPsec ポリシーのデルタを適用します。

IPsec ポリシーのデルタを適用する

### 構文

```mof
uint32 SetPolicyDelta(
        uint16  Action,
  [in]  string  IPv6Addresses[],
  [in]  string  IPv4Addresses[],
        uint16  EndpointType,
  [in]  boolean PassThru,
  [out] String  Output[]
);
```

### パラメーター

- *アクションの*
    - アクション

- の追加 (0)
- **削除** (1)
- *IPv6Addresses* [in]
    - IPv6 アドレス
- *IPv4Addresses* [in]
    - IPv4 アドレス
- *EndpointType*
    - エンドポイントの種類

- **Endpoint1** (0)
- **Endpoint2** (1)
- *PassThru* [in]
    - PassThru
- *出力* [出力]
    - Output NetConSecRule

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/syncpolicydelta-msft-netconsecrule"} -->
## MSFT\_NetConSecRule クラスの SyncPolicyDelta メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/syncpolicydelta-msft-netconsecrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IPsec ポリシーを同期します。

IPsec ポリシーを同期する

### 構文

```mof
uint32 SyncPolicyDelta(
  [in]  string Servers[],
  [in]  string Domains[],
  [in]  uint16 EndpointType,
  [in]  uint16 AddressType,
  [in]  string DnsServers[],
  [out] String Output[]
);
```

### パラメーター

- *サーバー* [入力]
    - サーバー
- *ドメイン* [入力]
    - ドメイン
- *EndpointType* [in]
    - エンドポイントの種類

- **Endpoint1** (0)
- **Endpoint2** (1)
- *AddressType* [in]
    - アドレスの種類

- **IPv4** (0)
- **IPv6** (1)
- *DnsServers* [in]
    - 名前解決を実行するサーバー
- *出力* [出力]
    - Delta コレクション

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/unregisterhypervvmcreator-msft-netfirewallhypervvmcreator"} -->
## MSFT_NetFirewallHyperVVMCreator クラスの UnregisterHyperVVMCreator メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/unregisterhypervvmcreator-msft-netfirewallhypervvmcreator
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2024-05-17
- Summary: Hyper-V VM Creator をファイアウォール サービスに登録解除します。

Hyper-V VM Creator をファイアウォール サービスに登録解除します。

### 構文

```mof
uint32 UnregisterHyperVVMCreator(
  [in] string VMCreatorId
); 
```

### パラメーター

`VMCreatorId` [in]

登録解除するHyper-V VM Creator の一意の GUID 識別子の文字列表現。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | WFasCim.mof |
| DLL | WFasCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/updatedynamickeywordaddress-msft-netfirewalldynamickeywordaddress"} -->
## MSFT_NetFirewallDynamicKeywordAddress クラスの UpdateDynamicKeywordAddress メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/updatedynamickeywordaddress-msft-netfirewalldynamickeywordaddress
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2024-05-14
- Summary: 動的キーワード アドレスを更新します。

動的キーワード アドレスを更新します。

### 構文

```mof
uint32 UpdateDynamicKeywordAddress
(
  [in] string Id,
  [in] string Addresses,
  [in] boolean Append
);
```

### パラメーター

`Id` [in]

更新するキーワードの GUID。

`Addresses` [in]

キーワードを更新するアドレス、サブネット、または範囲のコンマ区切りのリスト。 このフィールドの文字列形式は、'Addresses' フィールドと一致します。

`Append` [in]

キーワードの既存のアドレスにアドレスを追加する場合は TRUE、上書きする場合は FALSE。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | WFasCim.mof |
| DLL | WFasCim.dll |
<!-- /MSL-PAGE -->
