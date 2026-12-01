# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Windows Filtering Platform (概要・プログラミングガイド) (part 4)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 106

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol"} -->
## MSFT\_NetBaseIPProtocol クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MICROSOFT TCP/IP WMI v. 2 プロバイダーの MSFT\_NetIPv4Protocol クラスと MSFT\_NetIPv6Protocol クラスの基本クラス。

Microsoft TCP/IP WMI v. 2 プロバイダーの MSFT\_NetIPv4Protocol および <2>MSFT\_NetIPv6Protocol クラス。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[UMLPackagePath("CIM::Core::Service"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetBaseIPProtocol : CIM_ProtocolEndpoint
{
  string   InstanceID;
  string   Caption;
  string   ElementName;
  datetime InstallDate;
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   OtherEnabledState;
  uint16   RequestedState = 12;
  uint16   EnabledDefault = 2;
  uint16   TransitioningToState = 12;
  uint16   AvailableRequestedStates[];
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  string   Description;
  string   Name;
  uint16   OperationalStatus[];
  uint16   EnabledState;
  datetime TimeOfLastStateChange;
  string   NameFormat;
  uint16   ProtocolType;
  uint16   ProtocolIFType;
  string   OtherTypeDescription;
  uint32   DefaultHopLimit;
  uint32   NeighborCacheLimit;
  uint32   RouteCacheLimit;
  uint32   ReassemblyLimit;
  uint8    IcmpRedirects;
  uint32   SourceRoutingBehavior;
  uint8    DhcpMediaSense;
  uint8    MediaSenseEventLog;
  uint32   MldLevel;
  uint32   MldVersion;
  uint8    MulticastForwarding;
  uint8    GroupForwardedFragments;
  uint8    RandomizeIdentifiers;
  uint8    AddressMaskReply;
};
```

### メンバー

**MSFT\_NetBaseIPProtocol** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetBaseIPProtocol** クラスには、これらのメソッドがあります。

| メソッド | 説明 |
| --- | --- |
| [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol-requeststatechange) | 要素の状態を *RequestedState* パラメーターで指定された値に変更するように要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、その参照が出力パラメーター *ジョブ* で返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。 |

#### プロパティ

**MSFT\_NetBaseIPProtocol** クラスには、これらのプロパティがあります。

- **AddressMaskReply**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

コンピュータが ICMP アドレス マスク パケットに応答するかどうか。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | コンピュータは ICMP アドレス マスク パケットに応答しません。 |
| - **有効**<br>- 1 | コンピュータは ICMP アドレス マスク パケットに応答しません。 |
- AvailableRequestedStates **の**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange", "CIM\_EnabledLogicalElementCapabilities.RequestedStatesSupported")

AvailableRequestedStates は、状態変更を開始するために使用される、RequestStateChange メソッドの RequestedState パラメーターに使用できる値を示します。 一覧表示される値は、選択した値が CIM\_EnabledLogicalElement の現在の状態の関数である CIM\_EnabledLogicalElementCapabilities の関連付けられたインスタンスの RequestedStatesSupported プロパティに含まれる値のサブセットである必要があります。 実装が現在の状態の関数として可能な値のセットを通知できる場合、このプロパティは null 以外になる可能性があります。 実装が現在の状態の関数として使用可能な値のセットを判断できない場合、このプロパティは null になります。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- **オフライン** (6)
- **テスト** (7)
- **延期** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **DMTF 予約済み** (12 65535)
- **キャプション**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの簡単な説明テキストが含まれています。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

インストルメンテーションがこの要素と通信する機能を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | 現時点では、インストルメンテーションで **CommunicationStatus** プロパティをレポートできないことを示します。 |
| - **利用不可**<br>- 1 | インストルメンテーションでこのプロパティを報告できるが、意図的にこの要素を報告しないことを示します。 |
| - **通信 OK**<br>- 2 | 要素との通信が確立されていることを示します。 |
| - **通信の切断**<br>- 3 | 要素が過去に接続されたが、現在到達不能であることを示します。 |
| - **連絡先なし**<br>- 4 | インストルメンテーションにこの要素の接続情報が含まれているが、通信できなかったことを示します。 |
| - **DMTF 予約済み**<br>- 5 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
- **CreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

インスタンスの作成で使用されるクラスまたはサブクラスの名前を示します。 このクラスの他のキー プロパティと一緒に使うと、このクラスとそのサブクラスのすべてのインスタンスを一意に識別できます。

このプロパティは、[**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **DefaultHopLimit**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

送信されるパケットの既定のホップ制限。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

Description プロパティは、オブジェクトの説明テキストを提供します。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

**PrimaryStatus** プロパティを補完する、追加の状態の詳細を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **利用不可**<br>- 0 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **詳細情報なし**<br>- 1 | **PrimaryStatus** が **[OK]** に設定されている場合など、**PrimaryStatus** プロパティに詳細を追加する必要がないことを示します。 |
| - **負荷**<br>- 2 | 要素が機能するが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **予測される障害**<br>- 3 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **回復不可能なエラー**<br>- 4 | この要素が、人間の介入を必要とするエラー状態にあることを示します。 |
| - **サポートするエンティティでエラー**<br>- 5 | この要素が依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **DMTF 予約済み**<br>- 6 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
- **DhcpMediaSense**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

TCP/IP スタックのメディア検出機能をオンにするかどうか。

| 値 | 意味 |
| --- | --- |
| - **有効**<br>- 1 | TCP/IP スタックのメディア検出機能をオンにします。 |
| - **無効**<br>- 0 | TCP/IP スタックのメディア検出機能をオフにします。 |
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- EnabledDefault **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み

要素の有効な状態に対する管理者のデフォルト構成またはスタートアップ構成を示す列挙値。 既定では、要素は "有効" (値 = 2) です。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **Enabled‭** (2)
- **無効** (3)
- **該当なし** (5)
- **有効だがオフライン** (6)
- **デフォルトなし** (7)
- **休止** (9)
- **DMTF 予約済み** (10 32767)
- **ベンダー予約済み** (32768 65535)
- EnabledState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

EnabledState は、要素の有効状態と無効状態を示す整数列挙型です。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | 要素の状態が不明です。 |
| - **その他**<br>- 1 | 要素は、ここに記載されているもの以外の状態です。 |
| - **有効**<br>- 2 | 要素は、コマンドを実行しているか、または実行している可能性があり、キューに登録されたコマンドを処理し、新しい要求をキューに入れます。 |
| - **無効**<br>- 3 | 要素はコマンドを実行せず、新しい要求を削除します。 |
| - **シャットダウン**<br>- 4 | 要素は Disabled 状態に移行中です。 |
| - **該当なし**<br>- 5 | この要素は有効化も無効化もできません。 |
| - **有効だがオフライン**<br>- 6 | 要素はコマンドを完了している可能性があり、新しい要求は削除されます。 |
| - **テスト中**<br>- 7 | 要素がテスト状態にあります。 |
| - **遅延**<br>- 8 | 要素はコマンドを完了している可能性があり、新しい要求はキューに入ります。 |
| - **休止**<br>- 9 | 要素は有効ですが、制限付きモードです。 |
| - **開始中**<br>- 10 | 要素は Enabled 状態に移行中です。 新しい要求がキューに入ります。 |
| - **DMTF 予約済み**<br>- 11 32767 |  |
| - **ベンダー予約済み**<br>- 32768 65535 |  |
- **GroupForwardedFragments**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

フラグメントを転送する前にグループ化するかどうか。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | フラグメントは転送前にグループ化されません。 |
| - **有効**<br>- 1 | フラグメントは転送前にグループ化されます。 |
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

この要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもそのサブコンポーネントの正常性を表すわけではありません。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | この実装では、現時点で **HealthState** を報告できません。 |
| - **[OK]**<br>- 5 | 要素は完全に機能しており、通常の操作パラメーター内で動作し、エラーは発生しません。 |
| - **低下/警告**<br>- 10 | 要素は作業指示書にあり、すべての機能が備わっています。 ただし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - **軽微な障害**<br>- 15 | すべての機能が利用可能ですが、一部が機能低下する可能性があります。 |
| - **重大な障害**<br>- 20 | 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。 |
| - **重大なエラー**<br>- 二十五 | 要素は機能しておらず、回復できない可能性があります。 |
| - **回復不可能なエラー**<br>- 30 | 要素が完全に失敗しており、復旧できません。 この要素によって提供されるすべての機能が失われました。 |
| - **DMTF 予約済み**<br>- 31 = *値* | DMTF は、将来、**HealthStates** 値を追加するために連続体の未使用部分を予約しました。 |
- **IcmpRedirects**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

インターネット制御メッセージ プロトコル (ICMP) リダイレクト パケットに応答して、パス キャッシュが更新されるかどうか。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | パス キャッシュは、ICMP リダイレクト パケットに応答して更新されません。 |
| - **有効**<br>- 1 | パス キャッシュは、ICMP リダイレクト パケットに応答して更新されます。 |
- **InstallDate**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

そのオブジェクトがインストールされたタイミングを示します。 値がないのは、そのオブジェクトがインストールされていないことを示すわけではありません。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

含有する名前空間の範囲内で、このクラスのインスタンスを不透明かつ一意に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* は、**InstanceID** を定義するビジネス エンティティが所有する著作権、商標、またはその他の一意の名前が含まれるか、認識されたグローバル機関によって割り当てられている登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが *OrgID* と*LocalID* の間にある必要があります。 そのため、 *OrgID* にはコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、別の基盤となる、実際の要素を識別するために再利用することはできません。
>
> 上記のパターンを使用しない場合、定義するエンティティは、定義した **InstanceID** が、この名前空間のプロバイダーまたは他のプロバイダーによって生成される **InstanceID** で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF)により定義されたインスタンスの場合、パターンは *OrgID* を CIM に設定して使用する必要があります。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- **MediaSenseEventLog**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

メディア検出機能のログ記録をオンにするかどうか。

| 値 | 意味 |
| --- | --- |
| - **有効**<br>- 1 | メディア検出機能のログ記録をオンにします。 |
| - **無効**<br>- 0 | メディア検出機能のログ記録をオフにします。 |
- **MldLevel**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

マルチキャストサポートのレベル。

| 値 | 意味 |
| --- | --- |
| - **なし**<br>- 0 | マルチキャスト パケットは送信も受信もできません。 |
| - **SendOnly**<br>- 1 | マルチキャスト パケットは送信できますが、受信できません。 |
| - **すべて**<br>- 2 | マルチキャスト パケットは送信も受信もできます。 |
- **MldVersion**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

ホストがサポートするインターネット グループ管理プロトコル (IGMP) とマルチキャスト リスナー検出 (MLD) の最大バージョン。

- **バージョン 1** (2)
- **バージョン 2** (3)
- **バージョン 3** (4)
- **MulticastForwarding**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

マルチキャスト パケットを転送するかどうか。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | マルチキャスト パケットは転送されません。 |
| - **有効**<br>- 1 | マルチキャスト パケットは転送されます。 |
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)、[**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)

デバイス上のポートまたはインターフェイスでこのプロトコル エンドポイントを識別する文字列。 一意性を確保するには、Name プロパティの先頭または末尾に Type プロパティまたは OtherTypeDescription プロパティの情報を付加する必要があります。 選択したメソッドは、このクラスの NameFormat プロパティで説明されています。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- **NameFormat**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

NameFormat には、Name プロパティの値が一意であることを確認するために選択された名前付けヒューリスティックが含まれています。 たとえば、ポートまたはインターフェイスの名前の前に、このインスタンスの ProtocolEndpoint の種類 (IPv4 など)、その後にアンダースコアを付加することができます。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- **NeighborCacheLimit**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

近隣キャッシュの最大エントリ数。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

この要素の現在の操作状態を示します。 このプロパティを使用すると、要素の現在の状態について、詳細を提供することができます。 また、切り替えの状態を示すこともできます。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | 現時点では、インストルメンテーションで **OperatingStatus** プロパティをレポートできないことを示します。 |
| - **利用不可**<br>- 1 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **サービス**<br>- 2 | 要素が構成、保守、クリーニング、またはその他の方法で管理される処理中であることを示します。 |
| - **開始中**<br>- 3 | 要素が初期化されていることを示します。 |
| - **停車**<br>- 4 | 要素が順序立った停止をさせられていることを示します。 |
| - **停止**<br>- 5 | 要素が意図的に停止されていることを示します。 |
| - **中止**<br>- 6 | 要素が予期しない方法で停止したことを示します。 |
| - **休眠**<br>- 7 | 要素が非アクティブまたは休止していることを示します。 |
| - **完了**<br>- 8 | 要素がその操作を完了したことを示します。 操作の成功または失敗を示すには、**PrimaryStatus** プロパティ値として **OK**、**Error**、または **Degraded** を使用することをお勧めします。 |
| - **移行**<br>- 9 | 要素がホスト要素間を移動していることを示します。 |
| - **移住**<br>- 10 | 要素がホスト要素から移動していることを示します。 |
| - **参入中**<br>- 11 | 要素が新しいホスト要素に移動していることを示します。 |
| - **スナップショット**<br>- 12 | 要素のスナップショット コピーが作成されていることを示します。 |
| - **シャットダウン**<br>- 13 | 要素が突然停止させられていることを示します。 |
| - **テスト中**<br>- 14 | 要素がテスト機能を実行していることを示します。 |
| - **移行**<br>- 15 | 要素が状態の間にあり、どちらの状態でも完全には使用できないことを示します。 使用可能な場合は、より具体的な移行を示す別の値を使用します。 |
| - **サービス中**<br>- 16 | 要素がサービス中であり、動作していることを示します。 |
| - **DMTF 予約済み**<br>- 17 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

この要素の現在の状態のインジケーターが含まれています。 **OperationalStatus** の最初の値には、この要素のプライマリ状態が含まれている必要があります。

注

**OperationalStatus** プロパティは、非推奨の **Status** プロパティに代わるものです。 管理アプリケーションで既存の **Status** プロパティが広く使用されているため、Microsoftプロバイダーまたはインストルメンテーションでは、**Status** プロパティと **OperationalStatus** プロパティの両方を提供することを強くお勧めします。 インストルメント化されると、**Status** は (単一値であるため)、この要素のプライマリ状態も提供する必要があります。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | この時点では実装で ** OperationalStatus** を報告できないことを示します。 |
| - **その他**<br>- 1 | 未定義の状態を示します。 |
| - **[OK]**<br>- 2 | エラーのない完全な機能を示します。 |
| - **劣化**<br>- 3 | 要素が動作していて、すべての機能が提供されていることを示します。 ただし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - **負荷**<br>- 4 | 要素は機能していますが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **予測される障害**<br>- 5 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **エラー**<br>- 6 | エラーが発生したことを示します。 |
| - **回復不可能なエラー**<br>- 7 | 回復不可能なエラーが発生しました。 |
| - **開始中**<br>- 8 | ジョブが開始しています。 |
| - **停車**<br>- 9 | ジョブが停止しています。 |
| - **停止**<br>- 10 | 要素は意図的に停止されました。 |
| - **サービス中**<br>- 11 | 要素が構成、保守、クリーニング、またはその他の方法で管理されていることを示します。 |
| - **連絡先なし**<br>- 12 | 監視システムがこの要素を認識していながら、要素との通信を確立できずにいることを示します。 |
| - **通信の切断**<br>- 13 | オブジェクトは存在しており、過去に正常に接続されましたが、現在は到達できないことを示します。 |
| - **中止**<br>- 14 | 予期しない方法でジョブが停止したことを示します。 ジョブの状態と構成を更新する必要がある場合があります。 |
| - **休眠**<br>- 15 | ジョブが非アクティブであることを示します。 |
| - **サポートするエンティティでエラー**<br>- 16 | このジョブが依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **完了**<br>- 十七 | ジョブが操作を完了したことを示します。 この値は、完了操作が **OK** で**完了済み**か (正常)、**Error**で完了済みか (失敗)、**Degraded** で完了済みか (操作は完了したが OK で完了しなかった、またはエラーが報告されなかった) をクライアントが判断できるように、**OK**、**Error**、または **Degraded** と組み合わせる必要があります。 |
| - **電源モード**<br>- 18 | "POWER MODE" は、関連する PowerManagementService の関連付けに含まれる、他の電源モデル情報があることを示しています。 |
| - **DMTF 予約済み**<br>- 19 32767 | DMTF は、将来、*OperationalStatus* 値を追加するためにこの部分の範囲を予約しています。 |
| - **ベンダー予約済み**<br>- 32768 65535 | Microsoftは、将来、*OperationalStatus* 値の未使用部分を予約しました。 |
- **OtherEnabledState**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**EnabledState** プロパティが 1 (「その他」) に設定されている場合、要素の有効または無効の状態を表す文字列。 **EnabledState** が 1 以外の値である場合、このプロパティを Null に設定する必要があります。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。
- **OtherTypeDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ProtocolEndpoint.ProtocolType"、"CIM\_ProtocolEndpoint.ProtocolIFType")

このクラス (またはそのサブクラスのいずれか) の Type プロパティが 1 (その他) に設定されている場合のプロトコル エンドポイントの種類について説明します。 Type プロパティが 1 以外の値である場合、このプロパティを Null に設定する必要があります。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus"、"CIM\_ManagedSystemElement.HealthState")

大まかな状態値を示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

有効な値は以下です。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約済み** (4 32767)
- **Vendor Reserved** (32768 = *値*)
- **ProtocolIFType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ProtocolEndpoint.OtherTypeDescription")

IANA ifType MIB と同期される列挙型。 ifType MIB は、URL http://www.iana.org/assignments/ianaiftype-mib で保持されます。 また、DMTF によって定義された追加の値も含まれます。 このプロパティは、ProtocolEndpoint クラスのインスタンスを分類するために使用されます。 ProtocolIFType が 1 (Other) に設定されている場合は、OtherTypeDescription 文字列プロパティで型情報を指定する必要があることに注意してください。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

- **不明な** (0)
- **その他** (1)
- **通常 1822** (2)
- **HDH 1822** (3)
- **DDN X.25** (4)
- **RFC877 X.25** (5)
- **イーサネット CSMA/CD** (6)
- **ISO 802.3 CSMA/CD** (7)
- **ISO 802.4 Token Bus** (8)
- **ISO 802.5 トークン リング** (9)
- **ISO 802.6 MAN** (10)
- **StarLAN** (11)
- **Proteon 10Mbit** (12)
- **Proteon 80Mbit** (13)
- **HyperChannel** (14)
- **FDDI** (15)
- **LAP-B** (16)
- **SDLC** (17)
- **DS1** (18)
- **E1** (19)
- **Basic ISDN** (20)
- **プライマリ ISDN** (21)
- **独自のポイントツーポイント シリアル** (22)
- **PPP** (23)
- **ソフトウェア ループバック** (24)
- **EON** (25)
- **イーサネット 3Mbit** (26)
- **NSIP** (27)
- **SLIP** (28)
- **Ultra** (29)
- **DS3** (30)
- **SIP** (31)
- **フレーム リレー** (32)
- **RS-232** (33)
- **Parallel** (34)
- **ARCNet** (35)
- **ARCNet Plus** (36)
- **ATM** (37)
- **MIO X.25** (38)
- **SONET** (39)
- **X.25 PLE** (40)
- **ISO 802.211c** (41)
- **LocalTalk** (42)
- **SMDS DXI** (43)
- **フレーム リレー サービス** (44)
- **V.35** (45)
- **HSSI** (46)
- **HIPPI** (47)
- **モデム** (48)
- **AAL5** (49)
- **SONET パス** (50)
- **SONET VT** (51)
- **SMDS ICIP** (52)
- **独自の仮想/内部** (53)
- **専用マルチプレクサー** (54)
- **IEEE 802.12** (55)
- **Fibre Channel** (18)
- **HIPPI インターフェイス** (57)
- **フレーム リレー相互接続** (58)
- **802.3 用 ATM エミュレート LAN** (59)
- **802.5 用 ATM エミュレート LAN** (60)
- **ATM エミュレート回線** (61)
- **高速イーサネット (100BaseT)** (62)
- **ISDN** (63)
- **V.11** (64)
- **V.36** (65)
- **G703 at 64K** (66)
- **G703 at 2Mb** (67)
- **QLLC** (68)
- **Fast Ethernet 100BaseFX** (69)
- **チャンネル** (70)
- **IEEE 802.11** (71)
- **IBM 260/370 OEMI チャネル** (72)
- **ESCON** (73)
- **データ リンク切り替え** (74)
- **ISDN S/T インターフェイス** (75)
- **ISDN S/T Interface** (75)
- **LAP-D** (77)
- **IP スイッチ** (78)
- **リモート ソース ルート ブリッジング** (79)
- **ATM 論理** (80)
- **DS0** (81)
- **DS0 バンドル** (82)
- **BSC** (83)
- **Async** (84)
- **コンバット ネット ラジオ** (85)
- **ISO 802.5r DTR** (86)
- **Ext Pos Loc レポート システム** (87)
- **Appletalk リモート アクセス プロトコル** (88)
- **独自のコネクションレス** (89)
- **ITU X.29 Host PAD** (90)
- **ITU X.3 ターミナル PAD** (91)
- **フレーム リレー MPI** (92)
- **ITU X.213** (93)
- **ADSL** (94)
- **RADSL** (95)
- **SDSL** (96)
- **VDSL** (97)
- **ISO 802.5 CRFP** (98)
- **Myrinet** (99)
- **音声の送受信** (100)
- **Voice Foreign Exchange Office** (101)
- **Voice Foreign Exchange Service** (102)
- **音声カプセル化** (103)
- **ボイス オーバー IP** (104)
- **ATM DXI** (105)
- **ATM FUNI** (106)
- **ATM IMA** (107)
- **PPP マルチリンク バンドル** (108)
- **CDLC 経由の IP** (109)
- **CLAW 経由の IP** (110)
- **Stack to Stack** (111)
- **仮想 IP アドレス** (112)
- **MPC** (113)
- **ATM 経由の IP** (114)
- **ISO 802.5j ファイバー トークン リング** (115)
- **TDLC** (116)
- **ギガビット イーサネット** (117)
- **HDLC** (118)
- **LAP-F** (119)
- **V.37** (120)
- **X.25 MLP** (121)
- **X.25 ハント グループ** (122)
- **HDLC のトランスプ** (123)
- **インタリーブ チャンネル** (124)
- **高速チャンネル** (125)
- **IP (IP ネットワーク内の APPN HPR の場合)** (126)
- **CATV MAC レイヤー** (127)
- **CATV ダウンストリーム** (128)
- **CATV アップストリーム** (129)
- **Avalon 12MPP スイッチ** (130)
- **Tunnel** (131)
- **コーヒー** (132)
- **回線エミュレーション サービス** (133)
- **ATM サブインターフェイス** (134)
- **802.1Q を使用したレイヤー 2 VLAN** (135)
- **IP を使用したレイヤー 3 VLAN ** (136)
- **IPX を使用したレイヤー 3 VLAN ** (137)
- **デジタル電源ライン** (138)
- **IP 経由のマルチメディア メール** (139)
- **DTM** (140)
- **DCN** (141)
- **IP 転送** (142)
- **MSDSL** (143)
- **IEEE 1394** (144)
- **IF-GSN/HIPPI-6400** (145)
- **DVB-RCC MAC レイヤー** (146)
- **DVB-RCC ダウンストリーム** (147)
- **DVB-RCC アップストリーム** (148)
- **ATM 仮想** (149)
- **MPLS トンネル** (150)
- **SRP** (151)
- **ATM 経由の音声** (152)
- **フレーム リレー経由の音声** (153)
- **ISDL** (154)
- **複合リンク** (155)
- **SS7 シグナリング リンク** (156)
- **独自の P2P ワイヤレス** (157)
- **フレーム フォワード** (158)
- **ATM 経由の RFC1483 マルチプロトコル** (159)
- **USB** (160)
- **IEEE 802.3ad リンク集約** (161)
- **BGP ポリシー アカウンティング** (162)
- **FRF .16 マルチリンク FR** (163)
- **H.323 ゲートキーパー** (164)
- **H.323 プロキシ** (165)
- **MPLS** (166)
- **マルチ周波数シグナリング リンク** (167)
- **HDSL-2** (168)
- **S-HDSL** (169)
- **DS1 ファシリティ データ リンク** (170)
- **SONET/SDH 経由のパケット** (171)
- **DVB-ASI 入力** (172)
- **DVB-ASI 出力** (173)
- **電源ライン** (174)
- **非施設関連シグナリング** (175)
- **TR008** (176)
- **GR303 RDT** (177)
- **GR303 IDT** (178)
- **ISUP** (179)
- **独自のワイヤレス MAC レイヤ** (180)
- **独自のワイヤレス ダウンストリーム** (181)
- **独自のワイヤレス アップストリーム** (182)
- **HIPERLAN Type 2** (183)
- **独自のブロードバンド ワイヤレス アクセス ポイントからマルチポイント** (184)
- **SONET オーバーヘッド チャンネル** (185)
- **デジタル ラッパー オーバーヘッド チャンネル** (186)
- **ATM 接続層 2** (187)
- **無線 MAC** (188)
- **ATM 無線** (189)
- **マシン間トランク** (190)
- **MVL DSL** (191)
- **長い読み取り DSL** (192)
- **フレーム リレー DLCI エンドポイント** (193)
- **ATM VCI エンドポイント** (194)
- **光チャンネル** (195)
- **光トランスポート** (196)
- **専用 ATM** (197)
- **ボイス オーバー ケーブル** (198)
- **インフィニバンド** (199)
- **TE Link** (200)
- **Q.2931** (201)
- **仮想トランク グループ** (202)
- **SIP トランク グループ** (203)
- **SIP シグナリング** (204)
- **CATV アップストリーム チャンネル** (205)
- **エコネット** (206)
- **FSAN 155Mb PON** (207)
- **FSAN 622Mb PON** (208)
- **透明橋** (209)
- **路線グループ** (210)
- **Voice E&M 機能グループ** (211)
- **音声 FGD EANA** (212)
- **Voice DID** (213)
- **MPEG トランスポート** (214)
- **6To4** (215)
- **GTP** (216)
- **Paradyne EtherLoop 1** (217)
- **Paradyne EtherLoop 2** (218)
- **光チャンネル グループ** (219)
- **HomePNA** (220)
- **GFP** (221)
- **ciscoISLvlan** (222)
- **actelisMetaLOOP** (223)
- **Fcip** (224)
- **IANA 予約済み** (225 4095)
- **IPv4** (4096)
- **IPv6** (4097)
- **IPv4/v6** (4098)
- **IPX** (4099)
- **DECnet** (4100)
- **SNA** (4101)
- **CONP** (4102)
- **CLNP** (4103)
- **ブドウ (** 4104)
- **XNS** (4105)
- **ISDN B チャンネル エンドポイント** (4106)
- **ISDN D チャンネル エンドポイント** (4107)
- **BGP** (4108)
- **OSPF** (4109)
- **UDP** (4110)
- **TCP** (4111)
- **802.11a** (4112)
- **802.11b** (4113)
- **802.11g** (4114)
- **802.11h** (4115)
- **NFS** (4200)
- **CIFS** (4201)
- **DAFS** (4202)
- **WebDAV** (4203)
- **HTTP** (4204)
- **FTP** (4205)
- **NDMP** (4300)
- **Telnet** (4400)
- **SSH** (4401)
- **SM CLP** (4402)
- **SMTP** (4403)
- **LDAP** (4404)
- **RDP** (4405)
- **HTTPS** (4406)
- **DMTF 予約済み** (4407 32767)
- **ベンダー予約済み** (32768 65535)
- **ProtocolType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ProtocolEndpoint.ProtocolIFType")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ProtocolEndpoint.OtherTypeDescription")

注: ProtocolIFType 列挙型の代わりとなり、このプロパティは非推奨となります。 この非推奨は、IETF の IF-MIB とこの CIM クラスの間の整合性を改善するために行われました。

非推奨の説明: ProtocolType は、このクラスのさまざまなインスタンスを分類するための情報を提供する列挙体です。 ほとんどのインスタンスでは、この列挙型の情報とサブクラスの定義が重複しています。 ただし、ProtocolEndpoint の特定のサブクラスが必要ない場合がいくつかあります (たとえば、ProtocolEndpoint のファイバー チャンネル サブクラスはありません)。 そのため、エンドポイントの種類を定義するには、このプロパティが必要です。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

- **不明な** (0)
- **その他** (1)
- **IPv4** (2)
- **IPv6** (3)
- **IPX** (4)
- **AppleTalk** (5)
- **DECnet** (6)
- **SNA** (7)
- **CONP** (8)
- **CLNP** (9)
- **ブドウ (** 10)
- **XNS** (11)
- **ATM** (12)
- **フレーム リレー** (13)
- **イーサネット** (14)
- **TokenRing** (15)
- **FDDI** (16)
- **Infiniband** (17)
- **ファイバー チャンネル** (18)
- **ISDN BRI エンドポイント** (19)
- **ISDN B チャンネル エンドポイント** (20)
- **ISDN D チャンネル エンドポイント** (21)
- **IPv4/v6** (22)
- **BGP** (23)
- **OSPF** (24)
- **MPLS** (25)
- **UDP** (26)
- **TCP** (27)
- **RandomizeIdentifiers**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

インターフェイス識別子をランダム化するかどうか。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | インターフェイス識別子はランダム化されません。 |
| - **有効**<br>- 1 | インターフェイス識別子はランダム化されます。 |
- **ReassemblyLimit**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

再構築バッファーの最大サイズ (バイト単位)。
- RequestedState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**RequestedState** は、要素に対して最後に要求された状態または望ましい状態を示す整数列挙型です。 要素の実際の状態は **EnabledState** で表されます。 このプロパティは、最後に要求された状態と現在の有効または無効な状態を比較するために指定します。 **EnabledState** が 5 (「適用不可」) に設定されている場合、このプロパティは意味を持たないことに注意してください。 既定では、要素の **RequestedState** は 5 ("変更なし") です。 **RequestedState** 列挙の値の説明については、**EnabledState** プロパティの説明を参照してください。 **RequestedState** には、**EnabledState** の状態に基づいて構築される 2 つの新しい値があることに注意してください。 これらは "再起動" (10) と "リセット" (11) です。 再起動とは、"シャットダウン" を実行してから、"有効" 状態に移行することを意味します。 リセットは、要素が最初に "無効" になり、次に "有効" になることを示します。 "Shut Down" と "Disabled" の要求の区別にも注意する必要があります。 シャットダウンは、既存の状態を完全に消去するために、無効の状態への順序の切り替えを要求します。また、電源の取り外しが必要になる場合があります。 無効の状態は、コマンドや要求の処理を実行または受け入れないように、要素の即時無効化を要求します。 このプロパティは、メソッドの呼び出しの結果 ([**CIM\_Service**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/startservice-method-in-class-cim-service) の [**StartService**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/stopservice-method-in-class-cim-service) や [**StopService**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-service) など) として設定されるか、サブクラスで WRITEable としてオーバーライドおよび定義できます。 このメソッド アプローチは、操作の明示的な呼び出しと結果コードの戻り値を許可するため、WRITEable プロパティよりも優れていると見なされます。 [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)の特定のインスタンスが [**RequestStateChange**](https://learn.microsoft.com/ja-jp/previous-versions//cc137002%28v=vs.85%29) をサポートしていない可能性があります。 この場合、値 12 ("Not Applicable") が使用されます。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **不明な** (0)
- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- **変更なし** (5)
- **オフライン** (6)
- **テスト** (7)
- 遅延 (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **適用不可** (12)
- **DMTF 予約済み** (13 32767)
- **ベンダー予約済み** (32768 65535)
- **RouteCacheLimit**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

ルート キャッシュの最大エントリ数。
- **SourceRoutingBehavior**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

送信元ルーティング パケットの動作。 RFC 5095 では、ソース ルーティング IPv6 パケットの転送のサポートが削除され、Forward** の**値は DontForward** と同じ効果**を持ちます。

- **転送** (0)
- **DontForward** (1)
- **ドロップ** (2)
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

注

このプロパティは非推奨となり、OperationalStatus** プロパティに**置き換えられます。 下位互換性のために **Status** プロパティの使用を選択する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

有効な値は以下です。

- ("OK")
- ("Error")
- ("Degraded")
- ("不明")
- ("Pred Fail")
- ("Starting")
- ("Stopping")
- ("Service")
- ("負荷")
- ("NonRecover")
- ("No Contact")
- ("Lost Comm")
- ("Stopped")
- **StatusDescriptions**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

**OperationalStatus** 配列内の対応する値の説明を示します。 たとえば、**OperationalStatus** プロパティの要素に **Stopping** の値が含まれている場合、このプロパティ内の同じ配列インデックスにある要素に、オブジェクトが停止されている理由に関する説明が含まれている場合があります。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。
- **SystemCreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier), [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256), [**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.CreationClassName")

スコーピング システムの CreationClassName。

このプロパティは、[**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier), [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256), [**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.Name")

スコーピング システムの名前。

このプロパティは、[**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **TimeOfLastStateChange**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

要素の EnabledState が最後に変更された日時。 要素の状態が変更されておらず、このプロパティが設定されている場合は、0 サイクル間隔の値に設定する必要があります。 状態変更が要求されたが、拒否された場合、またはまだ処理されていない場合は、このプロパティを更新しないでください。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- **TransitioningToState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange","CIM\_EnabledLogicalElement.RequestedState", "CIM\_EnabledLogicalElement.EnabledState")

TransitioningToState は、インスタンスが遷移するターゲットの状態を示します。

値 5「変更なし」は、移行が進行中でないことを示します。値 12「適用不可」は、実装が進行中の移行の表示をサポートしていないことを示す必要があります。

5 または 12 以外の値は、要素が遷移中の状態を識別します。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **不明な** (0)
- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- **変更なし** (5)
- **オフライン** (6)
- **テスト** (7)
- **延期** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **適用不可** (12)
- **DMTF 予約済み** (13 65535)

### 要件

| Requirement | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol-requeststatechange"} -->
## MSFT\_NetBaseIPProtocol クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol-requeststatechange
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 要素の状態を RequestedState パラメーターで指定された値に変更することを要求します。

*RequestedState* パラメーターで指定された値に要素の状態を変更することを要求します。 要求された状態の変更が行われると、要素の EnabledState と RequestedState は同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、ConcreteJob の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、ConcreteJob が作成され、その参照が出力パラメーター Job で返されます。 その他のリターン コードは、エラー状態を示します。

### 構文

```mof
uint32 RequestStateChange(
  [in]  uint16          RequestedState,
  [out] CIM_ConcreteJob Job,
  [in]  datetime        TimeoutPeriod
);
```

### パラメーター

- *RequestedState* [in]
    - 要素に対して要求された状態。 この情報は、RequestStateChange メソッドのリターン コードが 0 ('Completed with No Error')、3 ('Timeout')、または 4096 (0x1000) ('Job Started') の場合、インスタンスの RequestedState プロパティに配置されます。 *RequestedState* 値の詳細については、EnabledState プロパティと RequestedState プロパティの説明を参照してください。

- **有効** (2)
- **無効** (3)
- **シャットダウン** (4)
- オフライン**の ** (6)
- **テスト** (7)
- **遅延** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **DMTF 予約** (12 32767)
- **ベンダー予約** (32768 65535)
- *ジョブ* [出力]
    - ジョブへの参照を含む [**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) (タスクが完了した場合は null になる可能性があります)。
- *TimeoutPeriod* [in]
    - クライアントが新しい状態への移行にかかる最大時間を指定するタイムアウト期間。 間隔の形式は、この期間を指定するために使用する必要があります。 値 0 または null パラメーターは、クライアントに移行の時間要件がないことを示します。 このプロパティに 0 または null が含まれていない場合、実装がこのパラメーターをサポートしていない場合は、'Use Of Timeout Parameter Not Supported' のリターン コードを返す必要があります。

### 戻り値

- エラー **なしで完了した** (0)
- **サポートされていない** (1)
- **不明または未指定のエラー** (2)
- **タイムアウト期間内に完了できません** (3)
- **失敗した** (4)
- **無効なパラメーター** (5)
- 使用中の  (6)
- **DMTF 予約** (7 4095)
- **メソッド パラメーターのチェック - ジョブの開始** (4096)
- **無効な状態遷移** (4097)
- **タイムアウト パラメーターの使用はサポートされていません** (4098)
- **ビジー** (4099)
- **メソッド予約** (4100 32767)
- **ベンダー固有の** (32768 65535)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netcompartment"} -->
## MSFT\_NetCompartment クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netcompartment
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: TCP/IP (インターネット プロトコル スイート) プロバイダーのルーティング コンパートメントを表します。

TCP/IP (インターネット プロトコル スイート) プロバイダーのルーティング コンパートメントを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::Settings"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetCompartment : MSFT_NetSettingData
{
  string Caption;
  string Description;
  string InstanceID;
  string ElementName;
  uint32 CompartmentId;
  string CompartmentGuid;
  string CompartmentDescription;
  uint32 CompartmentType;
};
```

### メンバーズ

**MSFT\_NetCompartment** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetCompartment** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの短いテキスト説明が含まれています。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **CompartmentDescription**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ルーティング コンパートメントのわかりやすい説明を取得します。

\*\*Windows 8.1、Windows Server 2012 R2、Windows 8、Windows Server 2012: \*\*

このプロパティは、Windows 10およびWindows Server 2016前にはサポートされていません。
- **CompartmentGuid**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ルーティング コンパートメントのグローバル一意識別子 (GUID) を取得します。

\*\*Windows 8.1、Windows Server 2012 R2、Windows 8、Windows Server 2012: \*\*

このプロパティは、Windows 10およびWindows Server 2016前にはサポートされていません。
- **CompartmentId**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ルーティング コンパートメントの識別子を取得します。
- **CompartmentType**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ルーティング コンパートメントの種類を取得します。

\*\*Windows 8.1、Windows Server 2012 R2、Windows 8、Windows Server 2012: \*\*

このプロパティは、Windows 10およびWindows Server 2016前にはサポートされていません。

- **未指定の** (0)
- **ネイティブ** (1)
- **RoutingDomain** (2)
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのテキストの説明を提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**必須**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)

このインスタンスのわかりやすい名前。 さらに、わかりやすい名前は、検索またはクエリのインデックス プロパティとして使用できます。 (注: 名前は名前空間内で一意である必要はありません)。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-settingdata)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

含まれる名前空間のスコープ内で、このクラスのインスタンスを一意かつ不透明に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* には、**InstanceID**を定義するビジネス エンティティが所有する、著作権、商標、またはその他の一意の名前を含めるか、認識されたグローバル機関によって割り当てられた登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが、*OrgID* と*LocalID*の間にある必要があります。 そのため、 *OrgID* にはコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、さまざまな基になる実際の要素を識別するために再利用しないでください。
>
> 上記のパターンを使用しない場合、定義エンティティは、結果として得られる **InstanceID** がこの名前空間に対してこのプロバイダーまたは他のプロバイダーによって生成された **InstanceID**で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF) 定義インスタンスの場合、パターンは、*OrgID* CIM に設定して使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-settingdata)から継承されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8.1 |
| サポートされている最小サーバー | Windows Server 2012 R2 |
| Namespace | Root\standardcimv2 |
| MOF | - NetTCPIP.Mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netipaddress"} -->
## MSFT\_NetIPAddress クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipaddress
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IPv4 アドレスと IPv6 アドレスの表現。

IPv4 アドレスと IPv6 アドレスの表現。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[UMLPackagePath("CIM::Network::ProtocolEndpoints"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetIPAddress : CIM_IPProtocolEndpoint
{
  string   InstanceID;
  string   Caption;
  string   ElementName;
  datetime InstallDate;
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   OtherEnabledState;
  uint16   RequestedState = 12;
  uint16   EnabledDefault = 2;
  uint16   TransitioningToState = 12;
  uint16   AvailableRequestedStates[];
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  string   Description;
  string   Name;
  uint16   OperationalStatus[];
  uint16   EnabledState;
  datetime TimeOfLastStateChange;
  string   NameFormat;
  uint16   ProtocolType;
  string   OtherTypeDescription;
  uint16   ProtocolIFType = 4096;
  string   IPv4Address;
  string   IPv6Address;
  string   Address;
  string   SubnetMask;
  uint8    PrefixLength;
  uint16   AddressType;
  uint16   IPVersionSupport;
  uint16   AddressOrigin = 0;
  uint32   InterfaceIndex;
  string   InterfaceAlias;
  string   IPAddress;
  uint16   AddressFamily;
  uint8    Type;
  uint8    Store;
  uint16   PrefixOrigin;
  uint16   SuffixOrigin;
  uint16   AddressState;
  datetime ValidLifetime;
  datetime PreferredLifetime;
  boolean  SkipAsSource;
};
```

### メンバー

**MSFT\_NetIPAddress** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetIPAddress** クラスでは、次のメソッドを使用できます。

| メソッド | 説明 |
| --- | --- |
| [**作成**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/create-msft-netipaddress) | IP アドレスのタグを作成します。 |
| [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipaddress-requeststatechange) | 要素の状態を *RequestedState* パラメーターで指定された値に変更するように要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、その参照が出力パラメーター *ジョブ* で返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。 |

#### プロパティ

**MSFT\_NetIPAddress** クラスには、次のプロパティがあります。

- **住所**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_IPProtocolEndpoint.IPv4Address"、"CIM\_IPProtocolEndpoint.IPv6Address")

このプロトコル エンドポイントが表す IP アドレス。このクラスの **AddressType** プロパティで定義されている適切な規約に従って書式設定されます (例: 171.79.6.40)。 この単一のプロパティは、特定の IPv4 および v6 アドレスに置き換えるために非推奨とされます。

このプロパティは [**CIM\_IPProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-ipprotocolendpoint) から継承されます。
- **AddressFamily**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

この IP アドレスのアドレス ファミリが v4 か v6 かを示します。

| 値 | 意味 |
| --- | --- |
| - **IPv4**<br>- 2 | アドレス ファミリは IPv4 です |
| - **IPv6**<br>- 23 | アドレス ファミリは IPv6 です |
- **AddressOrigin**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

IP アドレス、サブネット マスク、ゲートウェイが IPProtocolEndpoint に割り当てられた方法を識別します。

このプロパティは [**CIM\_IPProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-ipprotocolendpoint) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **Unknown**<br>- 0 |  |
| - **Other**<br>- 1 |  |
| - **Not Applicable**<br>- 2 |  |
| - **Static**<br>- 3 | 値は手動で割り当てられました。 |
| - **DHCP**<br>- 4 | 値は、動的ホスト構成プロトコルを使用して割り当てられました。 RFC 2131 および関連を参照してください。 |
| - **BOOTP**<br>- 5 | 値は BOOTP を使用して割り当てられました。 RFC 951 および関連を参照してください。 |
| - **IPv4 Link Local**<br>- 6 | 値は、IPv4 リンク ローカル プロトコルを使用して割り当てられました。 RFC 3927 を参照してください。 |
| - **DHCPv6**<br>- 7 | 値は DHCPv6 を使用して割り当てられました。 RFC 3315 を参照してください。 |
| - **IPv6AutoConfig**<br>- 8 | 値は、IPv6 AutoConfig プロトコルを使用して割り当てられました。 RFC 4862 を参照してください。 |
| - **DMTF Reserved**<br>- 9 32767 |  |
| - **Vendor Reserved**<br>- 32768 65535 |  |
- **AddressState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

アドレスの有効期間の状態。

- **Invalid** (0)
- **Tentative** (1)
- **Duplicate** (2)
- **Deprecated** (3)
- **Preferred** (4)
- **［アドレスの種類］**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("値なし")

Address プロパティの形式を記述する列挙型。 クラスには IPv4 と v6 の両方のアドレスが含まれており、不要であるため、非推奨とされます。

このプロパティは [**CIM\_IPProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-ipprotocolendpoint) から継承されます。

- **Unknown** (0)
- **IPv4** (1)
- **IPv6** (2)
- AvailableRequestedStates **の**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange", "CIM\_EnabledLogicalElementCapabilities.RequestedStatesSupported")

AvailableRequestedStates は、状態変更を開始するために使用される、RequestStateChange メソッドの RequestedState パラメーターに使用できる値を示します。 一覧表示される値は、選択した値が CIM\_EnabledLogicalElement の現在の状態の関数である CIM\_EnabledLogicalElementCapabilities の関連付けられたインスタンスの RequestedStatesSupported プロパティに含まれる値のサブセットである必要があります。 実装が現在の状態の関数として可能な値のセットを通知できる場合、このプロパティは null 以外になる可能性があります。 実装が現在の状態の関数として使用可能な値のセットを判断できない場合、このプロパティは null になります。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **Enabled** (2)
- **Disabled** (3)
- **Shut Down** (4)
- **Offline** (6)
- **Test** (7)
- **Defer** (8)
- **Quiesce** (9)
- **Reboot** (10)
- **Reset** (11)
- **DMTF Reserved** (12 65535)
- **キャプション**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの簡単な説明テキストが含まれています。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

インストルメンテーションがこの要素と通信する機能を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **Unknown**<br>- 0 | 現時点では、インストルメンテーションで **CommunicationStatus** プロパティをレポートできないことを示します。 |
| - **Not Available**<br>- 1 | インストルメンテーションでこのプロパティを報告できるが、意図的にこの要素を報告しないことを示します。 |
| - **Communication OK**<br>- 2 | 要素との通信が確立されていることを示します。 |
| - **Lost Communication**<br>- 3 | 要素が過去に接続されたが、現在到達不能であることを示します。 |
| - **No Contact**<br>- 4 | インストルメンテーションにこの要素の接続情報が含まれているが、通信できなかったことを示します。 |
| - **DMTF Reserved**<br>- 5 32767 | 予約済み。 |
| - **Vendor Reserved**<br>- 32768 = *値* | 予約済み。 |
- **CreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

インスタンスの作成で使用されるクラスまたはサブクラスの名前を示します。 このクラスの他のキー プロパティと一緒に使うと、このクラスとそのサブクラスのすべてのインスタンスを一意に識別できます。

このプロパティは、[**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

Description プロパティは、オブジェクトの説明テキストを提供します。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

**PrimaryStatus** プロパティを補完する、追加の状態の詳細を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **Not Available**<br>- 0 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **No Additional Information**<br>- 1 | **PrimaryStatus** が **[OK]** に設定されている場合など、**PrimaryStatus** プロパティに詳細を追加する必要がないことを示します。 |
| - **Stressed**<br>- 2 | 要素が機能するが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **Predictive Failure**<br>- 3 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **Non-Recoverable Error**<br>- 4 | この要素が、人間の介入を必要とするエラー状態にあることを示します。 |
| - **Supporting Entity in Error**<br>- 5 | この要素が依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **DMTF Reserved**<br>- 6 32767 | 予約済み。 |
| - **Vendor Reserved**<br>- 32768 = *値* | 予約済み。 |
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- EnabledDefault **の**
    - - データ型: **uint16**
- アクセスのタイプ: 読み取り/書き込み

要素の有効な状態に対する管理者のデフォルト構成またはスタートアップ構成を示す列挙値。 既定では、要素は "有効" (値 = 2) です。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **Enabled** (2)
- **Disabled** (3)
- **Not Applicable** (5)
- **Enabled but Offline** (6)
- **No Default** (7)
- **Quiesce** (9)
- **DMTF Reserved** (10 32767)
- **Vendor Reserved** (32768 65535)
- EnabledState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

EnabledState は、要素の有効状態と無効状態を示す整数列挙型です。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **Unknown**<br>- 0 | 要素の状態が不明です。 |
| - **Other**<br>- 1 | 要素は、ここに記載されているもの以外の状態です。 |
| - **Enabled**<br>- 2 | 要素は、コマンドを実行しているか、または実行している可能性があり、キューに登録されたコマンドを処理し、新しい要求をキューに入れます。 |
| - **Disabled**<br>- 3 | 要素はコマンドを実行せず、新しい要求を削除します。 |
| - **Shutting Down**<br>- 4 | 要素は Disabled 状態に移行中です。 |
| - **Not Applicable**<br>- 5 | この要素は有効化も無効化もできません。 |
| - **Enabled but Offline**<br>- 6 | 要素はコマンドを完了している可能性があり、新しい要求は削除されます。 |
| - **In Test**<br>- 7 | 要素がテスト状態にあります。 |
| - **Deferred**<br>- 8 | 要素はコマンドを完了している可能性があり、新しい要求はキューに入ります。 |
| - **Quiesce**<br>- 9 | 要素は有効ですが、制限付きモードです。 |
| - **Starting**<br>- 10 | 要素は Enabled 状態に移行中です。 新しい要求がキューに入ります。 |
| - **DMTF Reserved**<br>- 11 32767 |  |
| - **Vendor Reserved**<br>- 32768 65535 |  |
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

この要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもそのサブコンポーネントの正常性を表すわけではありません。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **Unknown**<br>- 0 | この実装では、現時点で **HealthState** を報告できません。 |
| - **OK**<br>- 5 | 要素は完全に機能しており、通常の操作パラメーター内で動作し、エラーは発生しません。 |
| - **Degraded/Warning**<br>- 10 | 要素は作業指示書にあり、すべての機能が備わっています。 ただし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - **Minor failure**<br>- 15 | すべての機能が利用可能ですが、一部が機能低下する可能性があります。 |
| - **Major failure**<br>- 20 | 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。 |
| - **Critical failure**<br>- 二十五 | 要素は機能しておらず、回復できない可能性があります。 |
| - **Non-recoverable error**<br>- 30 | 要素が完全に失敗しており、復旧できません。 この要素によって提供されるすべての機能が失われました。 |
| - **DMTF Reserved**<br>- 31 = *値* | DMTF は、将来、**HealthStates** 値を追加するために連続体の未使用部分を予約しました。 |
- **InstallDate**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

そのオブジェクトがインストールされたタイミングを示します。 値がないのは、そのオブジェクトがインストールされていないことを示すわけではありません。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

含有する名前空間の範囲内で、このクラスのインスタンスを不透明かつ一意に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* は、**InstanceID** を定義するビジネス エンティティが所有する著作権、商標、またはその他の一意の名前が含まれるか、認識されたグローバル機関によって割り当てられている登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが *OrgID* と*LocalID* の間にある必要があります。 そのため、 *OrgID* にはコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、別の基盤となる、実際の要素を識別するために再利用することはできません。
>
> 上記のパターンを使用しない場合、定義するエンティティは、定義した **InstanceID** が、この名前空間のプロバイダーまたは他のプロバイダーによって生成される **InstanceID** で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF)により定義されたインスタンスの場合、パターンは *OrgID* を CIM に設定して使用する必要があります。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- **InterfaceAlias**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

ユーザー フレンドリ インターフェイス名。
- **InterfaceIndex**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ユーザー フレンドリ インターフェイス インデックス。
- **IPAddress**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

IP アドレス。
- **IPv4Address**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

この ProtocolEndpoint が表す IPv4 アドレス。

このプロパティは [**CIM\_IPProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-ipprotocolendpoint) から継承されます。
- **IPv6Address**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

この ProtocolEndpoint が表す IPv6 アドレス。

このプロパティは [**CIM\_IPProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-ipprotocolendpoint) から継承されます。
- **IPVersionSupport**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ProtocolEndpoint.ProtocolIFType")

このプロパティは、このエンドポイントに対するさまざまなバージョンの IP プロトコルのサポートを明示的に定義します。 ProtocolIFType では、エンドポイントを IPv4 のみ (値 = 4096)、IPv6 のみ (値 = 4097)、または IPv4/v6 (値 = 4098) として記述することで、この機能も提供されるため、非推奨となっています。

このプロパティは [**CIM\_IPProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-ipprotocolendpoint) から継承されます。

- **Unknown** (0)
- **IPv4 Only** (1)
- **IPv6 Only** (2)
- **Both IPv4 and IPv6** (3)
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)、[**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)

デバイス上のポートまたはインターフェイスでこのプロトコル エンドポイントを識別する文字列。 一意性を確保するには、Name プロパティの先頭または末尾に Type プロパティまたは OtherTypeDescription プロパティの情報を付加する必要があります。 選択したメソッドは、このクラスの NameFormat プロパティで説明されています。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- **NameFormat**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

NameFormat には、Name プロパティの値が一意であることを確認するために選択された名前付けヒューリスティックが含まれています。 たとえば、ポートまたはインターフェイスの名前の前に、このインスタンスの ProtocolEndpoint の種類 (IPv4 など)、その後にアンダースコアを付加することができます。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

この要素の現在の操作状態を示します。 このプロパティを使用すると、要素の現在の状態について、詳細を提供することができます。 また、切り替えの状態を示すこともできます。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **Unknown**<br>- 0 | 現時点では、インストルメンテーションで **OperatingStatus** プロパティをレポートできないことを示します。 |
| - **Not Available**<br>- 1 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **Servicing**<br>- 2 | 要素が構成、保守、クリーニング、またはその他の方法で管理される処理中であることを示します。 |
| - **Starting**<br>- 3 | 要素が初期化されていることを示します。 |
| - **Stopping**<br>- 4 | 要素が順序立った停止をさせられていることを示します。 |
| - **Stopped**<br>- 5 | 要素が意図的に停止されていることを示します。 |
| - **Aborted**<br>- 6 | 要素が予期しない方法で停止したことを示します。 |
| - **Dormant**<br>- 7 | 要素が非アクティブまたは休止していることを示します。 |
| - **Completed**<br>- 8 | 要素がその操作を完了したことを示します。 操作の成功または失敗を示すには、**PrimaryStatus** プロパティ値として **OK**、**Error**、または **Degraded** を使用することをお勧めします。 |
| - **Migrating**<br>- 9 | 要素がホスト要素間を移動していることを示します。 |
| - **Emigrating**<br>- 10 | 要素がホスト要素から移動していることを示します。 |
| - **Immigrating**<br>- 11 | 要素が新しいホスト要素に移動していることを示します。 |
| - **Snapshotting**<br>- 12 | 要素のスナップショット コピーが作成されていることを示します。 |
| - **Shutting Down**<br>- 13 | 要素が突然停止させられていることを示します。 |
| - **In Test**<br>- 14 | 要素がテスト機能を実行していることを示します。 |
| - **Transitioning**<br>- 15 | 要素が状態の間にあり、どちらの状態でも完全には使用できないことを示します。 使用可能な場合は、より具体的な移行を示す別の値を使用します。 |
| - **In Service**<br>- 16 | 要素がサービス中であり、動作していることを示します。 |
| - **DMTF Reserved**<br>- 17 32767 | 予約済み。 |
| - **Vendor Reserved**<br>- 32768 = *値* | 予約済み。 |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

この要素の現在の状態のインジケーターが含まれています。 **OperationalStatus** の最初の値には、この要素のプライマリ状態が含まれている必要があります。

注

**OperationalStatus** プロパティは、非推奨の **Status** プロパティに代わるものです。 管理アプリケーションで既存の **Status** プロパティが広く使用されているため、Microsoftプロバイダーまたはインストルメンテーションでは、**Status** プロパティと **OperationalStatus** プロパティの両方を提供することを強くお勧めします。 インストルメント化されると、**Status** は (単一値であるため)、この要素のプライマリ状態も提供する必要があります。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **Unknown**<br>- 0 | この時点では実装で ** OperationalStatus** を報告できないことを示します。 |
| - **Other**<br>- 1 | 未定義の状態を示します。 |
| - **OK**<br>- 2 | エラーのない完全な機能を示します。 |
| - **Degraded**<br>- 3 | 要素が動作していて、すべての機能が提供されていることを示します。 ただし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - **Stressed**<br>- 4 | 要素は機能していますが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **Predictive Failure**<br>- 5 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **Error**<br>- 6 | エラーが発生したことを示します。 |
| - **Non-Recoverable Error**<br>- 7 | 回復不可能なエラーが発生しました。 |
| - **Starting**<br>- 8 | ジョブが開始しています。 |
| - **Stopping**<br>- 9 | ジョブが停止しています。 |
| - **Stopped**<br>- 10 | 要素は意図的に停止されました。 |
| - **In Service**<br>- 11 | 要素が構成、保守、クリーニング、またはその他の方法で管理されていることを示します。 |
| - **No Contact**<br>- 12 | 監視システムがこの要素を認識していながら、要素との通信を確立できずにいることを示します。 |
| - **Lost Communication**<br>- 13 | オブジェクトは存在しており、過去に正常に接続されましたが、現在は到達できないことを示します。 |
| - **Aborted**<br>- 14 | 予期しない方法でジョブが停止したことを示します。 ジョブの状態と構成を更新する必要がある場合があります。 |
| - **Dormant**<br>- 15 | ジョブが非アクティブであることを示します。 |
| - **Supporting Entity in Error**<br>- 16 | このジョブが依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **Completed**<br>- 十七 | ジョブが操作を完了したことを示します。 この値は、完了操作が **OK** で**完了済み**か (正常)、**Error**で完了済みか (失敗)、**Degraded** で完了済みか (操作は完了したが OK で完了しなかった、またはエラーが報告されなかった) をクライアントが判断できるように、**OK**、**Error**、または **Degraded** と組み合わせる必要があります。 |
| - **Power Mode**<br>- 18 | "POWER MODE" は、関連する PowerManagementService の関連付けに含まれる、他の電源モデル情報があることを示しています。 |
| - **DMTF Reserved**<br>- 19 32767 | DMTF は、将来、*OperationalStatus* 値を追加するためにこの部分の範囲を予約しています。 |
| - **Vendor Reserved**<br>- 32768 65535 | Microsoftは、将来、*OperationalStatus* 値の未使用部分を予約しました。 |
- **OtherEnabledState**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**EnabledState** プロパティが 1 (「その他」) に設定されている場合、要素の有効または無効の状態を表す文字列。 **EnabledState** が 1 以外の値である場合、このプロパティを Null に設定する必要があります。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。
- **OtherTypeDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ProtocolEndpoint.ProtocolType"、"CIM\_ProtocolEndpoint.ProtocolIFType")

このクラス (またはそのサブクラスのいずれか) の Type プロパティが 1 (その他) に設定されている場合のプロトコル エンドポイントの種類について説明します。 Type プロパティが 1 以外の値である場合、このプロパティを Null に設定する必要があります。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- **PreferredLifetime**
    - - データ型: **datetime**
- アクセスのタイプ: 読み取り/書き込み

アドレスが優先される有効期間。 既定値は無限です。
- **PrefixLength**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

このプロトコル エンドポイントの IPv6 アドレスのプレフィックス長 (定義されている場合)。

このプロパティは [**CIM\_IPProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-ipprotocolendpoint) から継承されます。
- PrefixOrigin **の**
    - - データ型: **uint16**
- アクセスのタイプ: 読み取り/書き込み

このアドレスのプレフィックスの配信元。

- **Other** (0)
- **Manual** (1)
- **WellKnown** (2)
- **Dhcp** (3)
- **RouterAdvertisement** (4)
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus"、"CIM\_ManagedSystemElement.HealthState")

大まかな状態値を示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

有効な値は以下です。

- **Unknown** (0)
- **OK** (1)
- **Degraded** (2)
- **Error** (3)
- **DMTF Reserved** (4 32767)
- **Vendor Reserved** (32768 = *値* )
- **ProtocolIFType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ProtocolEndpoint.OtherTypeDescription")

ProtocolIFType の列挙型は、ProtocolEndpoint のこのサブクラスの IP 関連値と予約値に制限されます。

このプロパティは [**CIM\_IPProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-ipprotocolendpoint) から継承されます。

- **Other** (1)
- **IANA Reserved** (225 4095)
- **IPv4** (4096)
- **IPv6** (4097)
- **IPv4/v6** (4098)
- **DMTF Reserved** (4301 32767)
- **Vendor Reserved** (32768 65535)
- **ProtocolType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ProtocolEndpoint.ProtocolIFType")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ProtocolEndpoint.OtherTypeDescription")

注: ProtocolIFType 列挙型の代わりとなり、このプロパティは非推奨となります。 この非推奨は、IETF の IF-MIB とこの CIM クラスの間の整合性を改善するために行われました。

非推奨の説明: ProtocolType は、このクラスのさまざまなインスタンスを分類するための情報を提供する列挙体です。 ほとんどのインスタンスでは、この列挙型の情報とサブクラスの定義が重複しています。 ただし、ProtocolEndpoint の特定のサブクラスが必要ない場合がいくつかあります (たとえば、ProtocolEndpoint のファイバー チャンネル サブクラスはありません)。 そのため、エンドポイントの種類を定義するには、このプロパティが必要です。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

- **Unknown** (0)
- **Other** (1)
- **IPv4** (2)
- **IPv6** (3)
- **IPX** (4)
- **AppleTalk** (5)
- **DECnet** (6)
- **SNA** (7)
- **CONP** (8)
- **CLNP** (9)
- **VINES** (10)
- **XNS** (11)
- **ATM** (12)
- **Frame Relay** (13)
- **Ethernet** (14)
- **TokenRing** (15)
- **FDDI** (16)
- **Infiniband** (17)
- **Fibre Channel** (18)
- **ISDN BRI Endpoint** (19)
- **ISDN B Channel Endpoint** (20)
- **ISDN D Channel Endpoint** (21)
- **IPv4/v6** (22)
- **BGP** (23)
- **OSPF** (24)
- **MPLS** (25)
- **UDP** (26)
- **TCP** (27)
- RequestedState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**RequestedState** は、要素に対して最後に要求された状態または望ましい状態を示す整数列挙型です。 要素の実際の状態は **EnabledState** で表されます。 このプロパティは、最後に要求された状態と現在の有効または無効な状態を比較するために指定します。 **EnabledState** が 5 (「適用不可」) に設定されている場合、このプロパティは意味を持たないことに注意してください。 既定では、要素の **RequestedState** は 5 ("変更なし") です。 **RequestedState** 列挙の値の説明については、**EnabledState** プロパティの説明を参照してください。 **RequestedState** には、**EnabledState** の状態に基づいて構築される 2 つの新しい値があることに注意してください。 これらは "再起動" (10) と "リセット" (11) です。 再起動とは、"シャットダウン" を実行してから、"有効" 状態に移行することを意味します。 リセットは、要素が最初に "無効" になり、次に "有効" になることを示します。 "Shut Down" と "Disabled" の要求の区別にも注意する必要があります。 シャットダウンは、既存の状態を完全に消去するために、無効の状態への順序の切り替えを要求します。また、電源の取り外しが必要になる場合があります。 無効の状態は、コマンドや要求の処理を実行または受け入れないように、要素の即時無効化を要求します。 このプロパティは、メソッドの呼び出しの結果 ([**CIM\_Service**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/startservice-method-in-class-cim-service) の [**StartService**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/stopservice-method-in-class-cim-service) や [**StopService**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-service) など) として設定されるか、サブクラスで WRITEable としてオーバーライドおよび定義できます。 このメソッド アプローチは、操作の明示的な呼び出しと結果コードの戻り値を許可するため、WRITEable プロパティよりも優れていると見なされます。 [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)の特定のインスタンスが [**RequestStateChange**](https://learn.microsoft.com/ja-jp/previous-versions//cc137002%28v=vs.85%29) をサポートしていない可能性があります。 この場合、値 12 ("Not Applicable") が使用されます。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **Unknown** (0)
- **Enabled** (2)
- **Disabled** (3)
- **Shut Down** (4)
- **No Change** (5)
- **Offline** (6)
- **Test** (7)
- **Deferred** (8)
- **Quiesce** (9)
- **Reboot** (10)
- **Reset** (11)
- **Not Applicable** (12)
- **DMTF Reserved** (13 32767)
- **Vendor Reserved** (32768 65535)
- SkipAsSource **の**
    - - データ型: **boolean**
- アクセスのタイプ: 読み取り/書き込み

明示的に要求されない限り、送信パケットの送信元アドレスとしてアドレスを使用しない場合は true。
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

注

このプロパティは非推奨となり、OperationalStatus** プロパティに**置き換えられます。 下位互換性のために **Status** プロパティの使用を選択する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

有効な値は以下です。

- ("OK")
- ("Error")
- ("Degraded")
- ("不明")
- ("Pred Fail")
- ("Starting")
- ("Stopping")
- ("Service")
- ("負荷")
- ("NonRecover")
- ("No Contact")
- ("Lost Comm")
- ("Stopped")
- **StatusDescriptions**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

**OperationalStatus** 配列内の対応する値の説明を示します。 たとえば、**OperationalStatus** プロパティの要素に **Stopping** の値が含まれている場合、このプロパティ内の同じ配列インデックスにある要素に、オブジェクトが停止されている理由に関する説明が含まれている場合があります。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。
- **店**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

セットがアクティブか永続的かについて説明します。

| 値 | 意味 |
| --- | --- |
| - **Persistent**<br>- 0 | Set は永続的 (既定値) です。 |
| - **Active**<br>- 1 | 設定は次の起動時までしか続きません。 |
- **SubnetMask**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

このプロトコル エンドポイントの IPv4 アドレスのマスク (定義されている場合)。

このプロパティは [**CIM\_IPProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-ipprotocolendpoint) から継承されます。
- **SuffixOrigin**
    - - データ型: **uint16**
- アクセスのタイプ: 読み取り/書き込み

このアドレスのサフィックスの配信元。

- **Other** (0)
- **Manual** (1)
- **WellKnown** (2)
- **Dhcp** (3)
- **Link** (4)
- **Random** (5)
- **SystemCreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier), [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256), [**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.CreationClassName")

スコーピング システムの CreationClassName。

このプロパティは、[**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier), [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256), [**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.Name")

スコーピング システムの名前。

このプロパティは、[**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **TimeOfLastStateChange**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

要素の EnabledState が最後に変更された日時。 要素の状態が変更されておらず、このプロパティが設定されている場合は、0 サイクル間隔の値に設定する必要があります。 状態変更が要求されたが、拒否された場合、またはまだ処理されていない場合は、このプロパティを更新しないでください。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- **TransitioningToState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange","CIM\_EnabledLogicalElement.RequestedState", "CIM\_EnabledLogicalElement.EnabledState")

TransitioningToState は、インスタンスが遷移するターゲットの状態を示します。

値 5「変更なし」は、移行が進行中でないことを示します。値 12「適用不可」は、実装が進行中の移行の表示をサポートしていないことを示す必要があります。

5 または 12 以外の値は、要素が遷移中の状態を識別します。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **Unknown** (0)
- **Enabled** (2)
- **Disabled** (3)
- **Shut Down** (4)
- **No Change** (5)
- **Offline** (6)
- **Test** (7)
- **Defer** (8)
- **Quiesce** (9)
- **Reboot** (10)
- **Reset** (11)
- **Not Applicable** (12)
- **DMTF Reserved** (13 65535)
- **タイプ**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

アドレスのタイプです。

| 値 | 意味 |
| --- | --- |
| - **Unicast**<br>- 1 | アドレスをユニキャスト アドレスとしてマークします。 これは既定値です。 |
| - **Anycast**<br>- 2 | アドレスをエニーキャスト アドレスとしてマークします |
- ValidLifetime **を** する
    - - データ型: **datetime**
- アクセスのタイプ: 読み取り/書き込み

アドレスが有効な有効期間。 既定値は無限です。

### 要件

| Requirement | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netipaddress-requeststatechange"} -->
## MSFT\_NetIPAddress クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipaddress-requeststatechange
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 要素の状態を RequestedState パラメーターで指定された値に変更することを要求します。

*RequestedState* パラメーターで指定された値に要素の状態を変更することを要求します。 要求された状態の変更が行われると、要素の EnabledState と RequestedState は同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、ConcreteJob の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、ConcreteJob が作成され、その参照が出力パラメーター Job で返されます。 その他のリターン コードは、エラー状態を示します。

### 構文

```mof
uint32 RequestStateChange(
  [in]  uint16          RequestedState,
  [out] CIM_ConcreteJob Job,
  [in]  datetime        TimeoutPeriod
);
```

### パラメーター

- *RequestedState* [in]
    - 要素に対して要求された状態。 この情報は、RequestStateChange メソッドのリターン コードが 0 ('Completed with No Error')、3 ('Timeout')、または 4096 (0x1000) ('Job Started') の場合、インスタンスの RequestedState プロパティに配置されます。 *RequestedState* 値の詳細については、EnabledState プロパティと RequestedState プロパティの説明を参照してください。

- **有効** (2)
- **無効** (3)
- **シャットダウン** (4)
- オフライン**の ** (6)
- **テスト** (7)
- **遅延** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **DMTF 予約** (12 32767)
- **ベンダー予約** (32768 65535)
- *ジョブ* [出力]
    - ジョブへの参照を含む [**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) (タスクが完了した場合は null になる可能性があります)。
- *TimeoutPeriod* [in]
    - クライアントが新しい状態への移行にかかる最大時間を指定するタイムアウト期間。 間隔の形式は、この期間を指定するために使用する必要があります。 値 0 または null パラメーターは、クライアントに移行の時間要件がないことを示します。 このプロパティに 0 または null が含まれていない場合、実装がこのパラメーターをサポートしていない場合は、'Use Of Timeout Parameter Not Supported' のリターン コードを返す必要があります。

### 戻り値

- エラー **なしで完了した** (0)
- **サポートされていない** (1)
- **不明または未指定のエラー** (2)
- **タイムアウト期間内に完了できません** (3)
- **失敗した** (4)
- **無効なパラメーター** (5)
- 使用中の  (6)
- **DMTF 予約** (7 4095)
- **メソッド パラメーターのチェック - ジョブの開始** (4096)
- **無効な状態遷移** (4097)
- **タイムアウト パラメーターの使用はサポートされていません** (4098)
- **ビジー** (4099)
- **メソッド予約** (4100 32767)
- **ベンダー固有の** (32768 65535)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netipinterface"} -->
## MSFT\_NetIPInterface クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipinterface
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: TCP/IP (インターネット プロトコル スイート) ネットワーク インターフェイスを表します。

TCP/IP (インターネット プロトコル スイート) ネットワーク インターフェイスを表します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[UMLPackagePath("CIM::Network::ProtocolEndpoints"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetIPInterface : CIM_LANEndpoint
{
  string   InstanceID;
  string   Caption;
  string   ElementName;
  datetime InstallDate;
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   OtherEnabledState;
  uint16   RequestedState = 12;
  uint16   EnabledDefault = 2;
  uint16   TransitioningToState = 12;
  uint16   AvailableRequestedStates[];
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  string   Description;
  string   Name;
  uint16   OperationalStatus[];
  uint16   EnabledState;
  datetime TimeOfLastStateChange;
  string   NameFormat;
  uint16   ProtocolType;
  uint16   ProtocolIFType;
  string   OtherTypeDescription;
  string   LANID;
  uint16   LANType;
  string   OtherLANType;
  string   MACAddress;
  string   AliasAddresses[];
  string   GroupAddresses[];
  uint32   MaxDataSize;
  uint32   InterfaceIndex;
  string   InterfaceAlias;
  uint16   AddressFamily;
  uint8    Forwarding;
  uint8    Advertising;
  uint32   NlMtu;
  uint32   InterfaceMetric;
  uint8    NeighborUnreachabilityDetection;
  uint32   BaseReachableTime;
  uint32   RetransmitTime;
  uint32   DadTransmits;
  uint8    RouterDiscovery;
  uint8    ManagedAddressConfiguration;
  uint8    OtherStatefulConfiguration;
  uint8    WeakHostSend;
  uint8    WeakHostReceive;
  uint8    IgnoreDefaultRoutes;
  datetime AdvertisedRouterLifetime;
  uint8    AdvertiseDefaultRoute;
  uint32   CurrentHopLimit;
  uint8    Store;
  uint8    ForceArpNdWolPattern;
  uint8    DirectedMacWolPattern;
  uint8    EcnMarking;
  uint8    Dhcp;
  uint32   ReachableTime;
  uint8    AutomaticMetric;
  uint8    NeighborDiscoverySupported;
  uint8    ConnectionState;
  uint32   DadRetransmitTime;
  uint32   CompartmentId;
  uint32   IsolationId;
  uint64   LowestIfNetLuid;
};
```

### メンバー

**MSFT\_NetIPInterface** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetIPInterface** クラスには、次のメソッドがあります。

| メソッド | 説明 |
| --- | --- |
| [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipinterface-requeststatechange) | 要素の状態を *RequestedState* パラメーターで指定された値に変更するように要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、その参照が出力パラメーター *ジョブ* で返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。 |

#### プロパティ

**MSFT\_NetIPInterface** クラスには、次のプロパティがあります。

- **AddressFamily**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

インターフェイスが IPv4 アドレス ファミリと IPv6 アドレス ファミリのどちらを使用するかを示す値を取得します。 このプロパティは次の値のいずれかを取得します。

| 値 | 意味 |
| --- | --- |
| - **IPv4**<br>- 2 | IPv4 アドレス ファミリ。 |
| - **IPv6**<br>- 23 | IPv6 アドレス ファミリ。 |
- **AdvertiseDefaultRoute**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

インターフェイスが自身を既定のルーターとしてアドバタイズするかどうかを示す値を取得および設定します。 このプロパティには次の値のいずれかを含めることができます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | インターフェイスは、それ自体を既定のルーターとしてアドバタイズしません。 |
| - **有効**<br>- 1 | インターフェイスは、それ自体を既定のルーターとしてアドバタイズします。 |
- **AdvertisedRouterLifetime**
    - - データ型: **datetime**
- アクセスの種類: 読み取り/書き込み

ルーターの有効期間を取得および設定します。
- **広告**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

ルーター アドバタイズをインターフェイスに送信するかどうかを示す値を取得および設定します。 このパラメーターには、次の値のいずれかを含めることができます。 既定では、ルーター アドバタイズはルーターに送信されません。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | インターフェイスにルーター アドバタイズを送信しない |
| - **有効**<br>- 1 | インターフェイスにルーター アドバタイズを送信する |
- **AliasAddresses**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用

LAN エンドポイントとの通信に使用できるその他のユニキャスト アドレス。

このプロパティは [**CIM\_LANEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-lanendpoint) から継承されます。
- **AutomaticMetric**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

自動メトリックが有効かどうかを示す値を取得または設定します。 このプロパティには次の値のいずれかを含めることができます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | 自動メトリックが無効になっています。 |
| - **有効**<br>- 1 | 自動メトリックが有効になっています。 |
- AvailableRequestedStates **の**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange", "CIM\_EnabledLogicalElementCapabilities.RequestedStatesSupported")

AvailableRequestedStates は、状態変更を開始するために使用される、RequestStateChange メソッドの RequestedState パラメーターに使用できる値を示します。 一覧表示される値は、選択した値が CIM\_EnabledLogicalElement の現在の状態の関数である CIM\_EnabledLogicalElementCapabilities の関連付けられたインスタンスの RequestedStatesSupported プロパティに含まれる値のサブセットである必要があります。 実装が現在の状態の関数として可能な値のセットを通知できる場合、このプロパティは null 以外になる可能性があります。 実装が現在の状態の関数として使用可能な値のセットを判断できない場合、このプロパティは null になります。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- **オフライン** (6)
- **テスト** (7)
- **延期** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **DMTF 予約済み** (12 65535)
- BaseReachableTime **を** する
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

ベースの到達可能な時間 (ミリ秒単位) を取得および設定します。
- **キャプション**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの簡単な説明テキストが含まれています。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

インストルメンテーションがこの要素と通信する機能を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | 現時点では、インストルメンテーションで **CommunicationStatus** プロパティをレポートできないことを示します。 |
| - **利用不可**<br>- 1 | インストルメンテーションでこのプロパティを報告できるが、意図的にこの要素を報告しないことを示します。 |
| - **通信 OK**<br>- 2 | 要素との通信が確立されていることを示します。 |
| - **通信の切断**<br>- 3 | 要素が過去に接続されたが、現在到達不能であることを示します。 |
| - **連絡先なし**<br>- 4 | インストルメンテーションにこの要素の接続情報が含まれているが、通信できなかったことを示します。 |
| - **DMTF 予約済み**<br>- 5 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
- **CompartmentId**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ルーティング コンポーネントの識別子を取得します。
- **コネクションステート**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

インターフェイスの接続の状態を取得します。 このプロパティには次の値のいずれかを含めることができます。

- **切断 (** 0)
- **接続済み** (1)
- **CreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

インスタンスの作成で使用されるクラスまたはサブクラスの名前を示します。 このクラスの他のキー プロパティと一緒に使うと、このクラスとそのサブクラスのすべてのインスタンスを一意に識別できます。

このプロパティは [**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **CurrentHopLimit**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

インターフェイスの送信トラフィックのホップ制限を取得および設定します。
- **DadRetransmitTime**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

重複アドレス検出 (DAD) の再送信時間 (ミリ秒単位) を取得および設定します。
- **DadTransmits**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

重複アドレス検出送信の数を取得および設定します。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

Description プロパティは、オブジェクトの説明テキストを提供します。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

**PrimaryStatus** プロパティを補完する、追加の状態の詳細を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **利用不可**<br>- 0 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **詳細情報なし**<br>- 1 | **PrimaryStatus** が **[OK]** に設定されている場合など、**PrimaryStatus** プロパティに詳細を追加する必要がないことを示します。 |
| - **負荷**<br>- 2 | 要素が機能するが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **予測される障害**<br>- 3 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **回復不可能なエラー**<br>- 4 | この要素が、人間の介入を必要とするエラー状態にあることを示します。 |
| - **サポートするエンティティでエラー**<br>- 5 | この要素が依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **DMTF 予約済み**<br>- 6 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
- **DHCP**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

DHCP がインターフェイスで有効かどうかを示す値を取得または設定します。 このプロパティには次の値のいずれかを含めることができます。

- **無効** (0)
- **有効** (1)
- **DirectedMacWolPattern**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

インターフェイスでダイレクト MAC の WOL パターンが有効かどうかを示す値を取得および設定します。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | ダイレクト MAC の WOL パターンが無効になっています。 |
| - **有効**<br>- 1 | ダイレクト MAC の WOL パターンが有効になっています。 |
- **EcnMarking**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

送信パケットの ECN コードポイントを制御するかどうかを示す値を取得および設定します。 4 つの可能な値: - Disabled - UseEct1 - UseEct0 - AppDecide") : 修正された ToSubclass、Values{"Disabled"、"UseEct1"、"UseEct0"、"AppDecide"

- **無効** (0)
- **UseEct1** (1)
- **UseEct0** (2)
- **AppDecide** (3)
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- EnabledDefault **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み

要素の有効な状態に対する管理者のデフォルト構成またはスタートアップ構成を示す列挙値。 既定では、要素は "有効" (値 = 2) です。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **Enabled‭** (2)
- **無効** (3)
- **該当なし** (5)
- **有効だがオフライン** (6)
- **デフォルトなし** (7)
- **休止** (9)
- **DMTF 予約済み** (10 32767)
- **ベンダー予約済み** (32768 65535)
- EnabledState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

EnabledState は、要素の有効状態と無効状態を示す整数列挙型です。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | 要素の状態が不明です。 |
| - **その他**<br>- 1 | 要素は、ここに記載されているもの以外の状態です。 |
| - **有効**<br>- 2 | 要素は、コマンドを実行しているか、または実行している可能性があり、キューに登録されたコマンドを処理し、新しい要求をキューに入れます。 |
| - **無効**<br>- 3 | 要素はコマンドを実行せず、新しい要求を削除します。 |
| - **シャットダウン**<br>- 4 | 要素は Disabled 状態に移行中です。 |
| - **該当なし**<br>- 5 | この要素は有効化も無効化もできません。 |
| - **有効だがオフライン**<br>- 6 | 要素はコマンドを完了している可能性があり、新しい要求は削除されます。 |
| - **テスト中**<br>- 7 | 要素がテスト状態にあります。 |
| - **遅延**<br>- 8 | 要素はコマンドを完了している可能性があり、新しい要求はキューに入ります。 |
| - **休止**<br>- 9 | 要素は有効ですが、制限付きモードです。 |
| - **開始中**<br>- 10 | 要素は Enabled 状態に移行中です。 新しい要求がキューに入ります。 |
| - **DMTF 予約済み**<br>- 11 32767 |  |
| - **ベンダー予約済み**<br>- 32768 65535 |  |
- **ForceArpNdWolPattern**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

ARP、近隣探索、および Wake-on-LAN (WOL) パターンがインターフェイスで有効かどうかを示す値を取得および設定します。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | ARP、近隣探索、および WOL パターンが無効になっています。 |
| - **有効**<br>- 1 | ARP、近隣探索、および WOL パターンが有効になっています。 |
- **回送**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

転送がインターフェイスで有効かどうかを示す値を取得または設定します。 このパラメーターには、次の値のいずれかを含めることができます。 転送は、既定で有効になっています。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | 転送が有効になっています。 |
| - **有効**<br>- 1 | 転送が無効になっています。 |
- **GroupAddresses**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用

LAN エンドポイントがリッスンするマルチキャスト アドレス。

このプロパティは [**CIM\_LANEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-lanendpoint) から継承されます。
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

この要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもそのサブコンポーネントの正常性を表すわけではありません。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | この実装では、現時点で **HealthState** を報告できません。 |
| - **[OK]**<br>- 5 | 要素は完全に機能しており、通常の操作パラメーター内で動作し、エラーは発生しません。 |
| - **低下/警告**<br>- 10 | 要素は作業指示書にあり、すべての機能が備わっています。 ただし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - **軽微な障害**<br>- 15 | すべての機能が利用可能ですが、一部が機能低下する可能性があります。 |
| - **重大な障害**<br>- 20 | 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。 |
| - **重大なエラー**<br>- 二十五 | 要素は機能しておらず、回復できない可能性があります。 |
| - **回復不可能なエラー**<br>- 30 | 要素が完全に失敗しており、復旧できません。 この要素によって提供されるすべての機能が失われました。 |
| - **DMTF 予約済み**<br>- 31 = *値* | DMTF は、将来、追加の **HealthStates** 値のために連続体の未使用部分を予約しました。 |
- **IgnoreDefaultRoutes**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

インターフェイスが既定のルートを無視するかどうかを示す値を取得および設定します。 このプロパティには次の値のいずれかを含めることができます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | インターフェイスでは、既定のルートは無視されません。 |
| - **有効**<br>- 1 | インターフェイスでは、既定のルートを無視します。 |
- **InstallDate**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

そのオブジェクトがインストールされたタイミングを示します。 値がないのは、そのオブジェクトがインストールされていないことを示すわけではありません。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

含有する名前空間の範囲内で、このクラスのインスタンスを不透明かつ一意に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* は、**InstanceID** を定義するビジネス エンティティが所有する著作権、商標、またはその他の一意の名前が含まれるか、認識されたグローバル機関によって割り当てられている登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが *OrgID* と*LocalID* の間にある必要があります。 そのため、 *OrgID* にはコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、別の基盤となる、実際の要素を識別するために再利用することはできません。
>
> 上記のパターンを使用しない場合、定義するエンティティは、定義した **InstanceID** が、この名前空間のプロバイダーまたは他のプロバイダーによって生成される **InstanceID** で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF)により定義されたインスタンスの場合、パターンは *OrgID* を CIM に設定して使用する必要があります。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- **InterfaceAlias**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの別名を取得します。
- **InterfaceIndex**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

インターフェイス インデックスを取得します。
- **InterfaceMetric**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

インターフェイス ルートに適用されるインターフェイス メトリックを取得および設定します。
- **IsolationId**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ネットワーク分離識別子を取得します。
- **LANID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_LANConnectivitySegment.LANID"、"CIM\_LANSegment.LANID")

エンドポイントが接続されている LAN セグメントのラベルまたは識別子。 エンドポイントが現在アクティブまたは接続されていない場合、またはこの情報が不明な場合、LANID は NULL になります。

このプロパティは [**CIM\_LANEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-lanendpoint) から継承されます。
- **LANType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ProtocolEndpoint.ProtocolType")[**、ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_LANConnectivitySegment.ConnectivityType"、"CIM\_LANSegment.LANType")

LAN で使用されるテクノロジの種類を示します。 このプロパティは、**ProtocolType** の代わりに非推奨となっています。これは [**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されたリストであり、ここで指定された値を含みます。

このプロパティは [**CIM\_LANEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-lanendpoint) から継承されます。

- **不明な** (0)
- **その他** (1)
- **イーサネット** (2)
- **TokenRing** (3)
- **FDDI** (4)
- **LowestIfNetLuid**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

TCP/IP スタック内の最も低いインターフェイスのローカル一意識別子 (LUID) を取得します。

**Windows 8 および Windows Server 2012:** このプロパティは、R2 をWindows 8.1してWindows Server 2012する前にサポートされていません。
- **MACアドレス**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (12)

LAN エンドポイントとの通信に使用されるプリンシパル ユニキャスト アドレス。 MAC アドレスは 12 桁の 16 進数 (例: "010203040506") で書式設定され、各ペアは MAC アドレスの 6 オクテットの 1 つを RFC 2469 に従った "正規" ビット順で表します。

このプロパティは [**CIM\_LANEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-lanendpoint) から継承されます。
- **ManagedAddressConfiguration**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

インターフェイスがステートフル プロトコル取得ネットワーク アドレスを使用するかどうかを示す値を取得および設定します。 ルーター検出が有効で、インターフェイスでアドバタイズが無効になっている場合、このプロパティは無視されます。 このプロパティには次の値のいずれかを含めることができます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | 自動メトリックが無効になっています。 |
| - **有効**<br>- 1 | 自動メトリックが有効になっています。 |
- **MaxDataSize**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用
- 修飾子: [**Units**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Bits")

LAN エンドポイントによって送受信される可能性がある最大の情報フィールド。

このプロパティは [**CIM\_LANEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-lanendpoint) から継承されます。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)、[**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)

デバイス上のポートまたはインターフェイスでこのプロトコル エンドポイントを識別する文字列。 一意性を確保するには、Name プロパティの先頭または末尾に Type プロパティまたは OtherTypeDescription プロパティの情報を付加する必要があります。 選択したメソッドは、このクラスの NameFormat プロパティで説明されています。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- **NameFormat**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

NameFormat には、Name プロパティの値が一意であることを確認するために選択された名前付けヒューリスティックが含まれています。 たとえば、ポートまたはインターフェイスの名前の前に、このインスタンスの ProtocolEndpoint の種類 (IPv4 など)、その後にアンダースコアを付加することができます。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- **NeighborDiscoverySupported**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

近隣検索がサポートされているかどうかを示す値を取得します。 このプロパティには次の値のいずれかを含めることができます。

| 値 | 意味 |
| --- | --- |
| - **いいえ**<br>- 0 | 近隣探索はサポートされていません。 |
| - **はい**<br>- 1 | 近隣探索がサポートされています。 |
- **NeighborUnreachabilityDetection**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

インターフェイスで近隣の到達不能検出 (NUD) が有効になっているかどうかを示す値を取得します。 このパラメーターには、次の値のいずれかを含めることができます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | NUD が有効になっています。 |
| - **有効**<br>- 1 | NUD が無効になっています。 |
- NlMtu **を** する
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

インターフェイスのネットワーク 層の最大伝送単位 (MTU) をバイト単位で取得および設定します。 既定値は、リンクの自然な MTU です。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

この要素の現在の操作状態を示します。 このプロパティを使用すると、要素の現在の状態について、詳細を提供することができます。 また、切り替えの状態を示すこともできます。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | 現時点では、インストルメンテーションで **OperatingStatus** プロパティをレポートできないことを示します。 |
| - **利用不可**<br>- 1 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **サービス**<br>- 2 | 要素が構成、保守、クリーニング、またはその他の方法で管理される処理中であることを示します。 |
| - **開始中**<br>- 3 | 要素が初期化されていることを示します。 |
| - **停車**<br>- 4 | 要素が順序立った停止をさせられていることを示します。 |
| - **停止**<br>- 5 | 要素が意図的に停止されていることを示します。 |
| - **中止**<br>- 6 | 要素が予期しない方法で停止したことを示します。 |
| - **休眠**<br>- 7 | 要素が非アクティブまたは休止していることを示します。 |
| - **完了**<br>- 8 | 要素がその操作を完了したことを示します。 操作の成功または失敗を示すには、**PrimaryStatus** プロパティ値として **OK**、**Error**、または **Degraded** を使用することをお勧めします。 |
| - **移行**<br>- 9 | 要素がホスト要素間を移動していることを示します。 |
| - **移住**<br>- 10 | 要素がホスト要素から移動していることを示します。 |
| - **参入中**<br>- 11 | 要素が新しいホスト要素に移動していることを示します。 |
| - **スナップショット**<br>- 12 | 要素のスナップショット コピーが作成されていることを示します。 |
| - **シャットダウン**<br>- 13 | 要素が突然停止させられていることを示します。 |
| - **テスト中**<br>- 14 | 要素がテスト機能を実行していることを示します。 |
| - **移行**<br>- 15 | 要素が状態の間にあり、どちらの状態でも完全には使用できないことを示します。 使用可能な場合は、より具体的な移行を示す別の値を使用します。 |
| - **サービス中**<br>- 16 | 要素がサービス中であり、動作していることを示します。 |
| - **DMTF 予約済み**<br>- 17 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

この要素の現在の状態のインジケーターが含まれています。 **OperationalStatus** の最初の値には、この要素のプライマリ状態が含まれている必要があります。

注

**OperationalStatus** プロパティは、非推奨の **Status** プロパティに代わるものです。 管理アプリケーションで既存の **Status** プロパティが広く使用されているため、Microsoftプロバイダーまたはインストルメンテーションでは、**Status** プロパティと **OperationalStatus** プロパティの両方を提供することを強くお勧めします。 インストルメント化されると、**Status** は (単一値であるため)、この要素のプライマリ状態も提供する必要があります。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | この時点では実装で ** OperationalStatus** を報告できないことを示します。 |
| - **その他**<br>- 1 | 未定義の状態を示します。 |
| - **[OK]**<br>- 2 | エラーのない完全な機能を示します。 |
| - **劣化**<br>- 3 | 要素が動作していて、すべての機能が提供されていることを示します。 ただし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - **負荷**<br>- 4 | 要素は機能していますが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **予測される障害**<br>- 5 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **エラー**<br>- 6 | エラーが発生したことを示します。 |
| - **回復不可能なエラー**<br>- 7 | 回復不可能なエラーが発生しました。 |
| - **開始中**<br>- 8 | ジョブが開始しています。 |
| - **停車**<br>- 9 | ジョブが停止しています。 |
| - **停止**<br>- 10 | 要素は意図的に停止されました。 |
| - **サービス中**<br>- 11 | 要素が構成、保守、クリーニング、またはその他の方法で管理されていることを示します。 |
| - **連絡先なし**<br>- 12 | 監視システムがこの要素を認識していながら、要素との通信を確立できずにいることを示します。 |
| - **通信の切断**<br>- 13 | オブジェクトは存在しており、過去に正常に接続されましたが、現在は到達できないことを示します。 |
| - **中止**<br>- 14 | 予期しない方法でジョブが停止したことを示します。 ジョブの状態と構成を更新する必要がある場合があります。 |
| - **休眠**<br>- 15 | ジョブが非アクティブであることを示します。 |
| - **サポートするエンティティでエラー**<br>- 16 | このジョブが依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **完了**<br>- 十七 | ジョブが操作を完了したことを示します。 この値は、完了操作が **OK** で**完了済み**か (正常)、**Error**で完了済みか (失敗)、**Degraded** で完了済みか (操作は完了したが OK で完了しなかった、またはエラーが報告されなかった) をクライアントが判断できるように、**OK**、**Error**、または **Degraded** と組み合わせる必要があります。 |
| - **電源モード**<br>- 18 | "POWER MODE" は、関連する PowerManagementService の関連付けに含まれる、他の電源モデル情報があることを示しています。 |
| - **DMTF 予約済み**<br>- 19 32767 | DMTF は、将来、*OperationalStatus* 値を追加するためにこの部分の範囲を予約しています。 |
| - **ベンダー予約済み**<br>- 32768 65535 | Microsoftは、将来、*OperationalStatus* 値の未使用部分を予約しました。 |
- **OtherEnabledState**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**EnabledState** プロパティが 1 (「その他」) に設定されている場合、要素の有効または無効の状態を表す文字列。 **EnabledState** が 1 以外の値である場合、このプロパティを Null に設定する必要があります。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。
- **OtherLANType**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ProtocolEndpoint.OtherTypeDescription")[**、ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_LANConnectivitySegment.OtherTypeDescription"、"CIM\_LANEndpoint.LANType")

LANType プロパティの値が 1 (つまり"その他") に等しい場合に LAN で使用されるテクノロジの種類を記述する自由形式の文字列。 このプロパティは、その目的が、**CIM\_ProtocolEndpoint** から継承された [OtherTypeDescription](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) と重複するため、非推奨とされます。

このプロパティは [**CIM\_LANEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-lanendpoint) から継承されます。
- **OtherStatefulConfiguration**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

インターフェイスがステートフル プロトコル取得構成情報を使用するかどうかを示す値を取得および設定します。 ルーター検出が有効で、インターフェイスでアドバタイズが無効になっている場合、このプロパティは無視されます。 このプロパティには次の値のいずれかを含めることができます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | 自動メトリックが無効になっています。 |
| - **有効**<br>- 1 | 自動メトリックが有効になっています。 |
- **OtherTypeDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ProtocolEndpoint.ProtocolType"、"CIM\_ProtocolEndpoint.ProtocolIFType")

このクラス (またはそのサブクラスのいずれか) の Type プロパティが 1 (その他) に設定されている場合のプロトコル エンドポイントの種類について説明します。 Type プロパティが 1 以外の値である場合、このプロパティを Null に設定する必要があります。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus"、"CIM\_ManagedSystemElement.HealthState")

大まかな状態値を示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

有効な値は以下です。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約済み** (4 32767)
- **Vendor Reserved** (32768 = *値*)
- **ProtocolIFType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ProtocolEndpoint.OtherTypeDescription")

IANA ifType MIB と同期される列挙型。 ifType MIB は、URL http://www.iana.org/assignments/ianaiftype-mib で保持されます。 また、DMTF によって定義された追加の値も含まれます。 このプロパティは、ProtocolEndpoint クラスのインスタンスを分類するために使用されます。 ProtocolIFType が 1 (Other) に設定されている場合は、OtherTypeDescription 文字列プロパティで型情報を指定する必要があることに注意してください。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

- **不明な** (0)
- **その他** (1)
- **通常 1822** (2)
- **HDH 1822** (3)
- **DDN X.25** (4)
- **RFC877 X.25** (5)
- **イーサネット CSMA/CD** (6)
- **ISO 802.3 CSMA/CD** (7)
- **ISO 802.4 Token Bus** (8)
- **ISO 802.5 トークン リング** (9)
- **ISO 802.6 MAN** (10)
- **StarLAN** (11)
- **Proteon 10Mbit** (12)
- **Proteon 80Mbit** (13)
- **HyperChannel** (14)
- **FDDI** (15)
- **LAP-B** (16)
- **SDLC** (17)
- **DS1** (18)
- **E1** (19)
- **Basic ISDN** (20)
- **プライマリ ISDN** (21)
- **独自のポイントツーポイント シリアル** (22)
- **PPP** (23)
- **ソフトウェア ループバック** (24)
- **EON** (25)
- **イーサネット 3Mbit** (26)
- **NSIP** (27)
- **SLIP** (28)
- **Ultra** (29)
- **DS3** (30)
- **SIP** (31)
- **フレーム リレー** (32)
- **RS-232** (33)
- **Parallel** (34)
- **ARCNet** (35)
- **ARCNet Plus** (36)
- **ATM** (37)
- **MIO X.25** (38)
- **SONET** (39)
- **X.25 PLE** (40)
- **ISO 802.211c** (41)
- **LocalTalk** (42)
- **SMDS DXI** (43)
- **フレーム リレー サービス** (44)
- **V.35** (45)
- **HSSI** (46)
- **HIPPI** (47)
- **モデム** (48)
- **AAL5** (49)
- **SONET パス** (50)
- **SONET VT** (51)
- **SMDS ICIP** (52)
- **独自の仮想/内部** (53)
- **専用マルチプレクサー** (54)
- **IEEE 802.12** (55)
- **Fibre Channel** (18)
- **HIPPI インターフェイス** (57)
- **フレーム リレー相互接続** (58)
- **802.3 用 ATM エミュレート LAN** (59)
- **802.5 用 ATM エミュレート LAN** (60)
- **ATM エミュレート回線** (61)
- **高速イーサネット (100BaseT)** (62)
- **ISDN** (63)
- **V.11** (64)
- **V.36** (65)
- **G703 at 64K** (66)
- **G703 at 2Mb** (67)
- **QLLC** (68)
- **Fast Ethernet 100BaseFX** (69)
- **チャンネル** (70)
- **IEEE 802.11** (71)
- **IBM 260/370 OEMI チャネル** (72)
- **ESCON** (73)
- **データ リンク切り替え** (74)
- **ISDN S/T インターフェイス** (75)
- **ISDN S/T Interface** (75)
- **LAP-D** (77)
- **IP スイッチ** (78)
- **リモート ソース ルート ブリッジング** (79)
- **ATM 論理** (80)
- **DS0** (81)
- **DS0 バンドル** (82)
- **BSC** (83)
- **Async** (84)
- **コンバット ネット ラジオ** (85)
- **ISO 802.5r DTR** (86)
- **Ext Pos Loc レポート システム** (87)
- **Appletalk リモート アクセス プロトコル** (88)
- **独自のコネクションレス** (89)
- **ITU X.29 Host PAD** (90)
- **ITU X.3 ターミナル PAD** (91)
- **フレーム リレー MPI** (92)
- **ITU X.213** (93)
- **ADSL** (94)
- **RADSL** (95)
- **SDSL** (96)
- **VDSL** (97)
- **ISO 802.5 CRFP** (98)
- **Myrinet** (99)
- **音声の送受信** (100)
- **Voice Foreign Exchange Office** (101)
- **Voice Foreign Exchange Service** (102)
- **音声カプセル化** (103)
- **ボイス オーバー IP** (104)
- **ATM DXI** (105)
- **ATM FUNI** (106)
- **ATM IMA** (107)
- **PPP マルチリンク バンドル** (108)
- **CDLC 経由の IP** (109)
- **CLAW 経由の IP** (110)
- **Stack to Stack** (111)
- **仮想 IP アドレス** (112)
- **MPC** (113)
- **ATM 経由の IP** (114)
- **ISO 802.5j ファイバー トークン リング** (115)
- **TDLC** (116)
- **ギガビット イーサネット** (117)
- **HDLC** (118)
- **LAP-F** (119)
- **V.37** (120)
- **X.25 MLP** (121)
- **X.25 ハント グループ** (122)
- **HDLC のトランスプ** (123)
- **インタリーブ チャンネル** (124)
- **高速チャンネル** (125)
- **IP (IP ネットワーク内の APPN HPR の場合)** (126)
- **CATV MAC レイヤー** (127)
- **CATV ダウンストリーム** (128)
- **CATV アップストリーム** (129)
- **Avalon 12MPP スイッチ** (130)
- **Tunnel** (131)
- **コーヒー** (132)
- **回線エミュレーション サービス** (133)
- **ATM サブインターフェイス** (134)
- **802.1Q を使用したレイヤー 2 VLAN** (135)
- **IP を使用したレイヤー 3 VLAN ** (136)
- **IPX を使用したレイヤー 3 VLAN ** (137)
- **デジタル電源ライン** (138)
- **IP 経由のマルチメディア メール** (139)
- **DTM** (140)
- **DCN** (141)
- **IP 転送** (142)
- **MSDSL** (143)
- **IEEE 1394** (144)
- **IF-GSN/HIPPI-6400** (145)
- **DVB-RCC MAC レイヤー** (146)
- **DVB-RCC ダウンストリーム** (147)
- **DVB-RCC アップストリーム** (148)
- **ATM 仮想** (149)
- **MPLS トンネル** (150)
- **SRP** (151)
- **ATM 経由の音声** (152)
- **フレーム リレー経由の音声** (153)
- **ISDL** (154)
- **複合リンク** (155)
- **SS7 シグナリング リンク** (156)
- **独自の P2P ワイヤレス** (157)
- **フレーム フォワード** (158)
- **ATM 経由の RFC1483 マルチプロトコル** (159)
- **USB** (160)
- **IEEE 802.3ad リンク集約** (161)
- **BGP ポリシー アカウンティング** (162)
- **FRF .16 マルチリンク FR** (163)
- **H.323 ゲートキーパー** (164)
- **H.323 プロキシ** (165)
- **MPLS** (166)
- **マルチ周波数シグナリング リンク** (167)
- **HDSL-2** (168)
- **S-HDSL** (169)
- **DS1 ファシリティ データ リンク** (170)
- **SONET/SDH 経由のパケット** (171)
- **DVB-ASI 入力** (172)
- **DVB-ASI 出力** (173)
- **電源ライン** (174)
- **非施設関連シグナリング** (175)
- **TR008** (176)
- **GR303 RDT** (177)
- **GR303 IDT** (178)
- **ISUP** (179)
- **独自のワイヤレス MAC レイヤ** (180)
- **独自のワイヤレス ダウンストリーム** (181)
- **独自のワイヤレス アップストリーム** (182)
- **HIPERLAN Type 2** (183)
- **独自のブロードバンド ワイヤレス アクセス ポイントからマルチポイント** (184)
- **SONET オーバーヘッド チャンネル** (185)
- **デジタル ラッパー オーバーヘッド チャンネル** (186)
- **ATM 接続層 2** (187)
- **無線 MAC** (188)
- **ATM 無線** (189)
- **マシン間トランク** (190)
- **MVL DSL** (191)
- **長い読み取り DSL** (192)
- **フレーム リレー DLCI エンドポイント** (193)
- **ATM VCI エンドポイント** (194)
- **光チャンネル** (195)
- **光トランスポート** (196)
- **専用 ATM** (197)
- **ボイス オーバー ケーブル** (198)
- **インフィニバンド** (199)
- **TE Link** (200)
- **Q.2931** (201)
- **仮想トランク グループ** (202)
- **SIP トランク グループ** (203)
- **SIP シグナリング** (204)
- **CATV アップストリーム チャンネル** (205)
- **エコネット** (206)
- **FSAN 155Mb PON** (207)
- **FSAN 622Mb PON** (208)
- **透明橋** (209)
- **路線グループ** (210)
- **Voice E&M 機能グループ** (211)
- **音声 FGD EANA** (212)
- **Voice DID** (213)
- **MPEG トランスポート** (214)
- **6To4** (215)
- **GTP** (216)
- **Paradyne EtherLoop 1** (217)
- **Paradyne EtherLoop 2** (218)
- **光チャンネル グループ** (219)
- **HomePNA** (220)
- **GFP** (221)
- **ciscoISLvlan** (222)
- **actelisMetaLOOP** (223)
- **Fcip** (224)
- **IANA 予約済み** (225 4095)
- **IPv4** (4096)
- **IPv6** (4097)
- **IPv4/v6** (4098)
- **IPX** (4099)
- **DECnet** (4100)
- **SNA** (4101)
- **CONP** (4102)
- **CLNP** (4103)
- **ブドウ (** 4104)
- **XNS** (4105)
- **ISDN B チャンネル エンドポイント** (4106)
- **ISDN D チャンネル エンドポイント** (4107)
- **BGP** (4108)
- **OSPF** (4109)
- **UDP** (4110)
- **TCP** (4111)
- **802.11a** (4112)
- **802.11b** (4113)
- **802.11g** (4114)
- **802.11h** (4115)
- **NFS** (4200)
- **CIFS** (4201)
- **DAFS** (4202)
- **WebDAV** (4203)
- **HTTP** (4204)
- **FTP** (4205)
- **NDMP** (4300)
- **Telnet** (4400)
- **SSH** (4401)
- **SM CLP** (4402)
- **SMTP** (4403)
- **LDAP** (4404)
- **RDP** (4405)
- **HTTPS** (4406)
- **DMTF 予約済み** (4407 32767)
- **ベンダー予約済み** (32768 65535)
- **ProtocolType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ProtocolEndpoint.ProtocolIFType")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ProtocolEndpoint.OtherTypeDescription")

注: ProtocolIFType 列挙型の代わりとなり、このプロパティは非推奨となります。 この非推奨は、IETF の IF-MIB とこの CIM クラスの間の整合性を改善するために行われました。

非推奨の説明: ProtocolType は、このクラスのさまざまなインスタンスを分類するための情報を提供する列挙体です。 ほとんどのインスタンスでは、この列挙型の情報とサブクラスの定義が重複しています。 ただし、ProtocolEndpoint の特定のサブクラスが必要ない場合がいくつかあります (たとえば、ProtocolEndpoint のファイバー チャンネル サブクラスはありません)。 そのため、エンドポイントの種類を定義するには、このプロパティが必要です。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

- **不明な** (0)
- **その他** (1)
- **IPv4** (2)
- **IPv6** (3)
- **IPX** (4)
- **AppleTalk** (5)
- **DECnet** (6)
- **SNA** (7)
- **CONP** (8)
- **CLNP** (9)
- **ブドウ (** 10)
- **XNS** (11)
- **ATM** (12)
- **フレーム リレー** (13)
- **イーサネット** (14)
- **TokenRing** (15)
- **FDDI** (16)
- **Infiniband** (17)
- **ファイバー チャンネル** (18)
- **ISDN BRI エンドポイント** (19)
- **ISDN B チャンネル エンドポイント** (20)
- **ISDN D チャンネル エンドポイント** (21)
- **IPv4/v6** (22)
- **BGP** (23)
- **OSPF** (24)
- **MPLS** (25)
- **UDP** (26)
- **TCP** (27)
- **ReachableTime**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

インターフェイスの到達可能時間 (ミリ秒単位) を取得します。
- RequestedState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**RequestedState** は、要素に対して最後に要求された状態または望ましい状態を示す整数列挙型です。 要素の実際の状態は **EnabledState** で表されます。 このプロパティは、最後に要求された状態と現在の有効または無効な状態を比較するために指定します。 **EnabledState** が 5 (「適用不可」) に設定されている場合、このプロパティは意味を持たないことに注意してください。 既定では、要素の **RequestedState** は 5 ("変更なし") です。 **RequestedState** 列挙の値の説明については、**EnabledState** プロパティの説明を参照してください。 **RequestedState** には、**EnabledState** の状態に基づいて構築される 2 つの新しい値があることに注意してください。 これらは "再起動" (10) と "リセット" (11) です。 再起動とは、"シャットダウン" を実行してから、"有効" 状態に移行することを意味します。 リセットは、要素が最初に "無効" になり、次に "有効" になることを示します。 "Shut Down" と "Disabled" の要求の区別にも注意する必要があります。 シャットダウンは、既存の状態を完全に消去するために、無効の状態への順序の切り替えを要求します。また、電源の取り外しが必要になる場合があります。 無効の状態は、コマンドや要求の処理を実行または受け入れないように、要素の即時無効化を要求します。 このプロパティは、メソッドの呼び出しの結果 ([**CIM\_Service**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/startservice-method-in-class-cim-service) の [**StartService**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/stopservice-method-in-class-cim-service) や [**StopService**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-service) など) として設定されるか、サブクラスで WRITEable としてオーバーライドおよび定義できます。 このメソッド アプローチは、操作の明示的な呼び出しと結果コードの戻り値を許可するため、WRITEable プロパティよりも優れていると見なされます。 [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)の特定のインスタンスが [**RequestStateChange**](https://learn.microsoft.com/ja-jp/previous-versions//cc137002%28v=vs.85%29) をサポートしていない可能性があります。 この場合、値 12 ("Not Applicable") が使用されます。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **不明な** (0)
- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- **変更なし** (5)
- **オフライン** (6)
- **テスト** (7)
- 遅延 (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **適用不可** (12)
- **DMTF 予約済み** (13 32767)
- **ベンダー予約済み** (32768 65535)
- RetransmitTime **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

再送信時間 (ミリ秒単位) を取得および設定します。
- **RouterDiscovery**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

ルーター検出がインターフェイスで有効かどうかを示す値を取得および設定します。 このプロパティには次の値のいずれかを含めることができます。

- **無効** (0)
- **有効** (1)
- **ControlledByDHCP** (2)
- **No Change** (255)
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

注

このプロパティは非推奨となり、OperationalStatus** プロパティに**置き換えられます。 下位互換性のために **Status** プロパティの使用を選択する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

有効な値は以下です。

- ("OK")
- ("Error")
- ("Degraded")
- ("不明")
- ("Pred Fail")
- ("Starting")
- ("Stopping")
- ("Service")
- ("負荷")
- ("NonRecover")
- ("No Contact")
- ("Lost Comm")
- ("Stopped")
- **StatusDescriptions**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

**OperationalStatus** 配列内の対応する値の説明を示します。 たとえば、**OperationalStatus** プロパティの要素に **Stopping** の値が含まれている場合、このプロパティ内の同じ配列インデックスにある要素に、オブジェクトが停止されている理由に関する説明が含まれている場合があります。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。
- **店**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

再起動後にインターフェイス ストアが保持されるかどうかを示す値を取得します。 このプロパティには次の値のいずれかを含めることができます。

| 値 | 意味 |
| --- | --- |
| - **粘り強い**<br>- 0 | インターフェイス ストアは、再起動後も保持されます。 |
| - **アクティブ**<br>- 1 | インターフェイス ストアは、再起動後も保持されません。 |
- **SystemCreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier), [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256), [**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.CreationClassName")

スコーピング システムの CreationClassName。

このプロパティは [**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier), [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256), [**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.Name")

スコーピング システムの名前。

このプロパティは [**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **TimeOfLastStateChange**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

要素の EnabledState が最後に変更された日時。 要素の状態が変更されておらず、このプロパティが設定されている場合は、0 サイクル間隔の値に設定する必要があります。 状態変更が要求されたが、拒否された場合、またはまだ処理されていない場合は、このプロパティを更新しないでください。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- **TransitioningToState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange","CIM\_EnabledLogicalElement.RequestedState", "CIM\_EnabledLogicalElement.EnabledState")

TransitioningToState は、インスタンスが遷移するターゲットの状態を示します。

値 5「変更なし」は、移行が進行中でないことを示します。値 12「適用不可」は、実装が進行中の移行の表示をサポートしていないことを示す必要があります。

5 または 12 以外の値は、要素が遷移中の状態を識別します。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **不明な** (0)
- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- **変更なし** (5)
- **オフライン** (6)
- **テスト** (7)
- **延期** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **適用不可** (12)
- **DMTF 予約済み** (13 65535)
- **WeakHostReceive**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

弱いホスト受信が有効かどうかを示す値を取得および設定します。 このプロパティには次の値のいずれかを含めることができます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | 弱いホスト受信が無効になっています。 |
| - **有効**<br>- 1 | 弱いホスト受信が有効になっています。 |
- **WeakHostSend**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

弱いホスト送信が有効かどうかを示す値を取得および設定します。 このプロパティには次の値のいずれかを含めることができます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | 弱いホスト送信が無効になっています。 |
| - **有効**<br>- 1 | 弱いホスト送信が有効になっています。 |

### 要件

| Requirement | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netipinterface-requeststatechange"} -->
## MSFT\_NetIPInterface クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipinterface-requeststatechange
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 要素の状態を RequestedState パラメーターで指定された値に変更することを要求します。

*RequestedState* パラメーターで指定された値に要素の状態を変更することを要求します。 要求された状態の変更が行われると、要素の EnabledState と RequestedState は同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、ConcreteJob の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、ConcreteJob が作成され、その参照が出力パラメーター Job で返されます。 その他のリターン コードは、エラー状態を示します。

### 構文

```mof
uint32 RequestStateChange(
  [in]  uint16          RequestedState,
  [out] CIM_ConcreteJob Job,
  [in]  datetime        TimeoutPeriod
);
```

### パラメーター

- *RequestedState* [in]
    - 要素に対して要求された状態。 この情報は、RequestStateChange メソッドのリターン コードが 0 ('Completed with No Error')、3 ('Timeout')、または 4096 (0x1000) ('Job Started') の場合、インスタンスの RequestedState プロパティに配置されます。 *RequestedState* 値の詳細については、EnabledState プロパティと RequestedState プロパティの説明を参照してください。

- **有効** (2)
- **無効** (3)
- **シャットダウン** (4)
- オフライン**の ** (6)
- **テスト** (7)
- **遅延** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **DMTF 予約** (12 32767)
- **ベンダー予約** (32768 65535)
- *ジョブ* [出力]
    - ジョブへの参照を含む [**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) (タスクが完了した場合は null になる可能性があります)。
- *TimeoutPeriod* [in]
    - クライアントが新しい状態への移行にかかる最大時間を指定するタイムアウト期間。 間隔の形式は、この期間を指定するために使用する必要があります。 値 0 または null パラメーターは、クライアントに移行の時間要件がないことを示します。 このプロパティに 0 または null が含まれていない場合、実装がこのパラメーターをサポートしていない場合は、'Use Of Timeout Parameter Not Supported' のリターン コードを返す必要があります。

### 戻り値

- エラー **なしで完了した** (0)
- **サポートされていない** (1)
- **不明または未指定のエラー** (2)
- **タイムアウト期間内に完了できません** (3)
- **失敗した** (4)
- **無効なパラメーター** (5)
- 使用中の  (6)
- **DMTF 予約** (7 4095)
- **メソッド パラメーターのチェック - ジョブの開始** (4096)
- **無効な状態遷移** (4097)
- **タイムアウト パラメーターの使用はサポートされていません** (4098)
- **ビジー** (4099)
- **メソッド予約** (4100 32767)
- **ベンダー固有の** (32768 65535)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netipinterfaceadapter"} -->
## MSFT\_NetIPInterfaceAdapter クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipinterfaceadapter
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: TCP/IP ネットワーク インターフェイスとネットワーク ポートの間の関連付けを表します。

TCP/IP ネットワーク インターフェイスとネットワーク ポートの間の関連付けを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Association, UMLPackagePath("CIM::Device::Ports"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetIPInterfaceAdapter : CIM_PortImplementsEndpoint
{
  MSFT_NetIPInterface REF Antecedent;
  CIM_NetworkPort     REF Dependent;
};
```

### メンバーズ

**MSFT\_NetIPInterfaceAdapter** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetIPInterfaceAdapter** クラスには、これらのプロパティがあります。

- **継続元**
    - - データ型: **MSFT\_NetIPInterface**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("継続元")

ネットワーク ポートに関連付けられている [**MSFT\_NetIPInterface**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipinterface) オブジェクト。
- 依存 **の**
    - - データ型: **CIM\_NetworkPort**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("依存")

IP インターフェイスに関連付けられている [**CIM\_NetworkPort**](https://learn.microsoft.com/ja-jp/previous-versions//cc136873%28v=vs.85%29) オブジェクト。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netipinterfaceipaddress"} -->
## MSFT\_NetIPInterfaceIPAddress クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipinterfaceipaddress
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: TCP/IP ネットワーク インターフェイスと IP アドレスの間の関連付けを表します。

TCP/IP ネットワーク インターフェイスと IP アドレスの間の関連付けを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Association, UMLPackagePath("CIM::Network::ProtocolEndpoints"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetIPInterfaceIPAddress : CIM_BindsToLANEndpoint
{
  uint16                  FrameType;
  MSFT_NetIPInterface REF Antecedent;
  MSFT_NetIPAddress   REF Dependent;
};
```

### メンバーズ

**MSFT\_NetIPInterfaceIPAddress** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetIPInterfaceIPAddress** クラスには、これらのプロパティがあります。

- **継続元**
    - - データ型: **MSFT\_NetIPInterface**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("継続元")

IP アドレスに関連付けられている [**MSFT\_NetIPInterface**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipinterface) オブジェクト。
- 依存 **の**
    - - データ型: **MSFT\_NetIPAddress**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("依存")

IP インターフェイスに関連付けられている [**MSFT\_NetIPAddress**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipaddress) オブジェクト。
- **FrameType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ここでは、LAN エンドポイントにバインドされている上位レイヤーの SAP またはエンドポイントのフレーミング方法について説明します。 "Raw802.3" は IPX プロトコルでのみ使用されることがわかっていることに注意してください。

このプロパティは、[**CIM\_BindsToLANEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-bindstolanendpoint)から継承されます。

- **不明な** (0)
- **イーサネット** (1)
- **802.2** (2)
- **SNAP** (3)
- **Raw802.3** (4)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netipinterfaceneighbor"} -->
## MSFT\_NetIPInterfaceNeighbor クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipinterfaceneighbor
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: TCP/IP ネットワーク インターフェイスと TCP/IP ネイバーの間の関連付けを表します。

TCP/IP ネットワーク インターフェイスと TCP/IP ネイバーの間の関連付けを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Association, UMLPackagePath("CIM::Network::ProtocolEndpoints"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetIPInterfaceNeighbor : CIM_BindsToLANEndpoint
{
  uint16                  FrameType;
  MSFT_NetIPInterface REF Antecedent;
  MSFT_NetNeighbor    REF Dependent;
};
```

### メンバーズ

**MSFT\_NetIPInterfaceNeighbor** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetIPInterfaceNeighbor** クラスには、これらのプロパティがあります。

- **継続元**
    - - データ型: **MSFT\_NetIPInterface**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("継続元")

近隣ノードに到達するために使用する [**MSFT\_NetIPInterface**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipinterface) オブジェクト。
- 依存 **の**
    - - データ型: **MSFT\_NetNeighbor**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("依存")

IP インターフェイスに関連付けられている近隣ノードの [**MSFT\_NetNeighbor**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netneighbor) オブジェクト。
- **FrameType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ここでは、LAN エンドポイントにバインドされている上位レイヤーの SAP またはエンドポイントのフレーミング方法について説明します。 "Raw802.3" は IPX プロトコルでのみ使用されることがわかっていることに注意してください。

このプロパティは、[**CIM\_BindsToLANEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-bindstolanendpoint)から継承されます。

- **不明な** (0)
- **イーサネット** (1)
- **802.2** (2)
- **SNAP** (3)
- **Raw802.3** (4)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netipinterfaceroute"} -->
## MSFT\_NetIPInterfaceRoute クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipinterfaceroute
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: TCP/IP ネットワーク インターフェイスと IP ルートの間の関連付けを表します。

TCP/IP ネットワーク インターフェイスと IP ルートの間の関連付けを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Association, UMLPackagePath("CIM::Network::Routes"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetIPInterfaceRoute : CIM_RouteUsesEndpoint
{
  CIM_LANEndpoint REF Antecedent;
  MSFT_NetRoute   REF Dependent;
};
```

### メンバーズ

**MSFT\_NetIPInterfaceRoute** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetIPInterfaceRoute** クラスには、これらのプロパティがあります。

- **継続元**
    - - データ型: **CIM\_LANEndpoint**
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**最大**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1)、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("継続元")

ルートの宛先に到達するために使用される TCP/IP ネットワーク インターフェイスに関連付けられている通信エンドポイントの [**CIM\_LANEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-lanendpoint) オブジェクト。
- 依存 **の**
    - - データ型: **MSFT\_NetRoute**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("依存")

インターフェイスに関連付けられているルートの [**MSFT\_NetRoute**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netroute) オブジェクト。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netipv4protocol"} -->
## MSFT\_NetIPv4Protocol クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipv4protocol
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: Microsoft TCP/IP WMI v2 プロバイダーの IPv4 プロトコルを表します。

Microsoft TCP/IP WMI v2 プロバイダーの IPv4 プロトコルを表します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[UMLPackagePath("CIM::Core::Service"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetIPv4Protocol : MSFT_NetBaseIPProtocol
{
  string   InstanceID;
  string   Caption;
  string   ElementName;
  datetime InstallDate;
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   OtherEnabledState;
  uint16   RequestedState = 12;
  uint16   EnabledDefault = 2;
  uint16   TransitioningToState = 12;
  uint16   AvailableRequestedStates[];
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  string   Description;
  string   Name;
  uint16   OperationalStatus[];
  uint16   EnabledState;
  datetime TimeOfLastStateChange;
  string   NameFormat;
  uint16   ProtocolType;
  uint16   ProtocolIFType;
  string   OtherTypeDescription;
  uint32   DefaultHopLimit;
  uint32   NeighborCacheLimit;
  uint32   RouteCacheLimit;
  uint32   ReassemblyLimit;
  uint8    IcmpRedirects;
  uint32   SourceRoutingBehavior;
  uint8    DhcpMediaSense;
  uint8    MediaSenseEventLog;
  uint32   MldLevel;
  uint32   MldVersion;
  uint8    MulticastForwarding;
  uint8    GroupForwardedFragments;
  uint8    RandomizeIdentifiers;
  uint8    AddressMaskReply;
  uint32   MinimumMtu;
};
```

### メンバー

**MSFT\_NetIPv4Protocol** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetIPv4Protocol** クラスには、これらのメソッドがあります。

| メソッド | 説明 |
| --- | --- |
| [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipv4protocol-requeststatechange) | 要素の状態を *RequestedState* パラメーターで指定された値に変更するように要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、その参照が出力パラメーター *ジョブ* で返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。 |

#### プロパティ

**MSFT\_NetIPv4Protocol** クラスには、これらのプロパティがあります。

- **AddressMaskReply**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み
- 適合条件:

コンピュータが ICMP アドレス マスク パケットに応答するかどうか。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | コンピュータは ICMP アドレス マスク パケットに応答しません。 |
| - **有効**<br>- 1 | コンピュータは ICMP アドレス マスク パケットに応答しません。 |
- AvailableRequestedStates **の**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange", "CIM\_EnabledLogicalElementCapabilities.RequestedStatesSupported")

AvailableRequestedStates は、状態変更を開始するために使用される、RequestStateChange メソッドの RequestedState パラメーターに使用できる値を示します。 一覧表示される値は、選択した値が CIM\_EnabledLogicalElement の現在の状態の関数である CIM\_EnabledLogicalElementCapabilities の関連付けられたインスタンスの RequestedStatesSupported プロパティに含まれる値のサブセットである必要があります。 実装が現在の状態の関数として可能な値のセットを通知できる場合、このプロパティは null 以外になる可能性があります。 実装が現在の状態の関数として使用可能な値のセットを判断できない場合、このプロパティは null になります。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- **オフライン** (6)
- **テスト** (7)
- **延期** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **DMTF 予約済み** (12 65535)
- **キャプション**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの簡単な説明テキストが含まれています。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

インストルメンテーションがこの要素と通信する機能を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | 現時点では、インストルメンテーションで **CommunicationStatus** プロパティをレポートできないことを示します。 |
| - **利用不可**<br>- 1 | インストルメンテーションでこのプロパティを報告できるが、意図的にこの要素を報告しないことを示します。 |
| - **通信 OK**<br>- 2 | 要素との通信が確立されていることを示します。 |
| - **通信の切断**<br>- 3 | 要素が過去に接続されたが、現在到達不能であることを示します。 |
| - **連絡先なし**<br>- 4 | インストルメンテーションにこの要素の接続情報が含まれているが、通信できなかったことを示します。 |
| - **DMTF 予約済み**<br>- 5 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
- **CreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

インスタンスの作成で使用されるクラスまたはサブクラスの名前を示します。 このクラスの他のキー プロパティと一緒に使うと、このクラスとそのサブクラスのすべてのインスタンスを一意に識別できます。

このプロパティは、[**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **DefaultHopLimit**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み
- 適合条件:

送信されるパケットの既定のホップ制限。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

Description プロパティは、オブジェクトの説明テキストを提供します。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

**PrimaryStatus** プロパティを補完する、追加の状態の詳細を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **利用不可**<br>- 0 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **詳細情報なし**<br>- 1 | **PrimaryStatus** が **[OK]** に設定されている場合など、**PrimaryStatus** プロパティに詳細を追加する必要がないことを示します。 |
| - **負荷**<br>- 2 | 要素が機能するが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **予測される障害**<br>- 3 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **回復不可能なエラー**<br>- 4 | この要素が、人間の介入を必要とするエラー状態にあることを示します。 |
| - **サポートするエンティティでエラー**<br>- 5 | この要素が依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **DMTF 予約済み**<br>- 6 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
- **DhcpMediaSense**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み
- 適合条件:

TCP/IP スタックのメディア検出機能をオンにするかどうか。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

| 値 | 意味 |
| --- | --- |
| - **有効**<br>- 1 | TCP/IP スタックのメディア検出機能をオンにします。 |
| - **無効**<br>- 0 | TCP/IP スタックのメディア検出機能をオフにします。 |
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- EnabledDefault **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み

要素の有効な状態に対する管理者のデフォルト構成またはスタートアップ構成を示す列挙値。 既定では、要素は "有効" (値 = 2) です。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **Enabled‭** (2)
- **無効** (3)
- **該当なし** (5)
- **有効だがオフライン** (6)
- **デフォルトなし** (7)
- **休止** (9)
- **DMTF 予約済み** (10 32767)
- **ベンダー予約済み** (32768 65535)
- EnabledState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

EnabledState は、要素の有効状態と無効状態を示す整数列挙型です。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | 要素の状態が不明です。 |
| - **その他**<br>- 1 | 要素は、ここに記載されているもの以外の状態です。 |
| - **有効**<br>- 2 | 要素は、コマンドを実行しているか、または実行している可能性があり、キューに登録されたコマンドを処理し、新しい要求をキューに入れます。 |
| - **無効**<br>- 3 | 要素はコマンドを実行せず、新しい要求を削除します。 |
| - **シャットダウン**<br>- 4 | 要素は Disabled 状態に移行中です。 |
| - **該当なし**<br>- 5 | この要素は有効化も無効化もできません。 |
| - **有効だがオフライン**<br>- 6 | 要素はコマンドを完了している可能性があり、新しい要求は削除されます。 |
| - **テスト中**<br>- 7 | 要素がテスト状態にあります。 |
| - **遅延**<br>- 8 | 要素はコマンドを完了している可能性があり、新しい要求はキューに入ります。 |
| - **休止**<br>- 9 | 要素は有効ですが、制限付きモードです。 |
| - **開始中**<br>- 10 | 要素は Enabled 状態に移行中です。 新しい要求がキューに入ります。 |
| - **DMTF 予約済み**<br>- 11 32767 |  |
| - **ベンダー予約済み**<br>- 32768 65535 |  |
- **GroupForwardedFragments**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み
- 適合条件:

フラグメントを転送する前にグループ化するかどうか。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | フラグメントは転送前にグループ化されません。 |
| - **有効**<br>- 1 | フラグメントは転送前にグループ化されます。 |
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

この要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもそのサブコンポーネントの正常性を表すわけではありません。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | この実装では、現時点で **HealthState** を報告できません。 |
| - **[OK]**<br>- 5 | 要素は完全に機能しており、通常の操作パラメーター内で動作し、エラーは発生しません。 |
| - **低下/警告**<br>- 10 | 要素は作業指示書にあり、すべての機能が備わっています。 ただし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - **軽微な障害**<br>- 15 | すべての機能が利用可能ですが、一部が機能低下する可能性があります。 |
| - **重大な障害**<br>- 20 | 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。 |
| - **重大なエラー**<br>- 二十五 | 要素は機能しておらず、回復できない可能性があります。 |
| - **回復不可能なエラー**<br>- 30 | 要素が完全に失敗しており、復旧できません。 この要素によって提供されるすべての機能が失われました。 |
| - **DMTF 予約済み**<br>- 31 = *値* | DMTF は、将来、**HealthStates** 値を追加するために連続体の未使用部分を予約しました。 |
- **IcmpRedirects**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み
- 適合条件:

インターネット制御メッセージ プロトコル (ICMP) リダイレクト パケットに応答して、パス キャッシュが更新されるかどうか。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | パス キャッシュは、ICMP リダイレクト パケットに応答して更新されません。 |
| - **有効**<br>- 1 | パス キャッシュは、ICMP リダイレクト パケットに応答して更新されます。 |
- **InstallDate**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

そのオブジェクトがインストールされたタイミングを示します。 値がないのは、そのオブジェクトがインストールされていないことを示すわけではありません。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

含有する名前空間の範囲内で、このクラスのインスタンスを不透明かつ一意に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* は、**InstanceID** を定義するビジネス エンティティが所有する著作権、商標、またはその他の一意の名前が含まれるか、認識されたグローバル機関によって割り当てられている登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが *OrgID* と*LocalID* の間にある必要があります。 そのため、 *OrgID* にはコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、別の基盤となる、実際の要素を識別するために再利用することはできません。
>
> 上記のパターンを使用しない場合、定義するエンティティは、定義した **InstanceID** が、この名前空間のプロバイダーまたは他のプロバイダーによって生成される **InstanceID** で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF)により定義されたインスタンスの場合、パターンは *OrgID* を CIM に設定して使用する必要があります。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- **MediaSenseEventLog**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み
- 適合条件:

メディア検出機能のログ記録をオンにするかどうか。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

| 値 | 意味 |
| --- | --- |
| - **有効**<br>- 1 | メディア検出機能のログ記録をオンにします。 |
| - **無効**<br>- 0 | メディア検出機能のログ記録をオフにします。 |
- **MinimumMtu**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

IPv4 MTU の最小値。 既定値は 576 です。 値は 352 から 576 の範囲で指定できます。

\*\*Windows 8.1、Windows Server 2012 R2、Windows 8、Windows Server 2012: \*\*

このプロパティは、Windows 10およびWindows Server 2016前にはサポートされていません。
- **MldLevel**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み
- 適合条件:

マルチキャストサポートのレベル。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

| 値 | 意味 |
| --- | --- |
| - **なし**<br>- 0 | マルチキャスト パケットは送信も受信もできません。 |
| - **SendOnly**<br>- 1 | マルチキャスト パケットは送信できますが、受信できません。 |
| - **すべて**<br>- 2 | マルチキャスト パケットは送信も受信もできます。 |
- **MldVersion**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み
- 適合条件:

ホストがサポートするインターネット グループ管理プロトコル (IGMP) とマルチキャスト リスナー検出 (MLD) の最大バージョン。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

- **バージョン 1** (2)
- **バージョン 2** (3)
- **バージョン 3** (4)
- **MulticastForwarding**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み
- 適合条件:

マルチキャスト パケットを転送するかどうか。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | マルチキャスト パケットは転送されません。 |
| - **有効**<br>- 1 | マルチキャスト パケットは転送されます。 |
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)、[**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)

デバイス上のポートまたはインターフェイスでこのプロトコル エンドポイントを識別する文字列。 一意性を確保するには、Name プロパティの先頭または末尾に Type プロパティまたは OtherTypeDescription プロパティの情報を付加する必要があります。 選択したメソッドは、このクラスの NameFormat プロパティで説明されています。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- **NameFormat**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

NameFormat には、Name プロパティの値が一意であることを確認するために選択された名前付けヒューリスティックが含まれています。 たとえば、ポートまたはインターフェイスの名前の前に、このインスタンスの ProtocolEndpoint の種類 (IPv4 など)、その後にアンダースコアを付加することができます。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- **NeighborCacheLimit**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み
- 適合条件:

近隣キャッシュの最大エントリ数。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

この要素の現在の操作状態を示します。 このプロパティを使用すると、要素の現在の状態について、詳細を提供することができます。 また、切り替えの状態を示すこともできます。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | 現時点では、インストルメンテーションで **OperatingStatus** プロパティをレポートできないことを示します。 |
| - **利用不可**<br>- 1 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **サービス**<br>- 2 | 要素が構成、保守、クリーニング、またはその他の方法で管理される処理中であることを示します。 |
| - **開始中**<br>- 3 | 要素が初期化されていることを示します。 |
| - **停車**<br>- 4 | 要素が順序立った停止をさせられていることを示します。 |
| - **停止**<br>- 5 | 要素が意図的に停止されていることを示します。 |
| - **中止**<br>- 6 | 要素が予期しない方法で停止したことを示します。 |
| - **休眠**<br>- 7 | 要素が非アクティブまたは休止していることを示します。 |
| - **完了**<br>- 8 | 要素がその操作を完了したことを示します。 操作の成功または失敗を示すには、**PrimaryStatus** プロパティ値として **OK**、**Error**、または **Degraded** を使用することをお勧めします。 |
| - **移行**<br>- 9 | 要素がホスト要素間を移動していることを示します。 |
| - **移住**<br>- 10 | 要素がホスト要素から移動していることを示します。 |
| - **参入中**<br>- 11 | 要素が新しいホスト要素に移動していることを示します。 |
| - **スナップショット**<br>- 12 | 要素のスナップショット コピーが作成されていることを示します。 |
| - **シャットダウン**<br>- 13 | 要素が突然停止させられていることを示します。 |
| - **テスト中**<br>- 14 | 要素がテスト機能を実行していることを示します。 |
| - **移行**<br>- 15 | 要素が状態の間にあり、どちらの状態でも完全には使用できないことを示します。 使用可能な場合は、より具体的な移行を示す別の値を使用します。 |
| - **サービス中**<br>- 16 | 要素がサービス中であり、動作していることを示します。 |
| - **DMTF 予約済み**<br>- 17 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

この要素の現在の状態のインジケーターが含まれています。 **OperationalStatus** の最初の値には、この要素のプライマリ状態が含まれている必要があります。

注

**OperationalStatus** プロパティは、非推奨の **Status** プロパティに代わるものです。 管理アプリケーションで既存の **Status** プロパティが広く使用されているため、Microsoftプロバイダーまたはインストルメンテーションでは、**Status** プロパティと **OperationalStatus** プロパティの両方を提供することを強くお勧めします。 インストルメント化されると、**Status** は (単一値であるため)、この要素のプライマリ状態も提供する必要があります。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | この時点では実装で ** OperationalStatus** を報告できないことを示します。 |
| - **その他**<br>- 1 | 未定義の状態を示します。 |
| - **[OK]**<br>- 2 | エラーのない完全な機能を示します。 |
| - **劣化**<br>- 3 | 要素が動作していて、すべての機能が提供されていることを示します。 ただし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - **負荷**<br>- 4 | 要素は機能していますが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **予測される障害**<br>- 5 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **エラー**<br>- 6 | エラーが発生したことを示します。 |
| - **回復不可能なエラー**<br>- 7 | 回復不可能なエラーが発生しました。 |
| - **開始中**<br>- 8 | ジョブが開始しています。 |
| - **停車**<br>- 9 | ジョブが停止しています。 |
| - **停止**<br>- 10 | 要素は意図的に停止されました。 |
| - **サービス中**<br>- 11 | 要素が構成、保守、クリーニング、またはその他の方法で管理されていることを示します。 |
| - **連絡先なし**<br>- 12 | 監視システムがこの要素を認識していながら、要素との通信を確立できずにいることを示します。 |
| - **通信の切断**<br>- 13 | オブジェクトは存在しており、過去に正常に接続されましたが、現在は到達できないことを示します。 |
| - **中止**<br>- 14 | 予期しない方法でジョブが停止したことを示します。 ジョブの状態と構成を更新する必要がある場合があります。 |
| - **休眠**<br>- 15 | ジョブが非アクティブであることを示します。 |
| - **サポートするエンティティでエラー**<br>- 16 | このジョブが依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **完了**<br>- 十七 | ジョブが操作を完了したことを示します。 この値は、完了操作が **OK** で**完了済み**か (正常)、**Error**で完了済みか (失敗)、**Degraded** で完了済みか (操作は完了したが OK で完了しなかった、またはエラーが報告されなかった) をクライアントが判断できるように、**OK**、**Error**、または **Degraded** と組み合わせる必要があります。 |
| - **電源モード**<br>- 18 | "POWER MODE" は、関連する PowerManagementService の関連付けに含まれる、他の電源モデル情報があることを示しています。 |
| - **DMTF 予約済み**<br>- 19 32767 | DMTF は、将来、*OperationalStatus* 値を追加するためにこの部分の範囲を予約しています。 |
| - **ベンダー予約済み**<br>- 32768 65535 | Microsoftは、将来、*OperationalStatus* 値の未使用部分を予約しました。 |
- **OtherEnabledState**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**EnabledState** プロパティが 1 (「その他」) に設定されている場合、要素の有効または無効の状態を表す文字列。 **EnabledState** が 1 以外の値である場合、このプロパティを Null に設定する必要があります。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。
- **OtherTypeDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ProtocolEndpoint.ProtocolType"、"CIM\_ProtocolEndpoint.ProtocolIFType")

このクラス (またはそのサブクラスのいずれか) の Type プロパティが 1 (その他) に設定されている場合のプロトコル エンドポイントの種類について説明します。 Type プロパティが 1 以外の値である場合、このプロパティを Null に設定する必要があります。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus"、"CIM\_ManagedSystemElement.HealthState")

大まかな状態値を示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

有効な値は以下です。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約済み** (4 32767)
- **Vendor Reserved** (32768 = *値*)
- **ProtocolIFType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ProtocolEndpoint.OtherTypeDescription")

IANA ifType MIB と同期される列挙型。 ifType MIB は、URL http://www.iana.org/assignments/ianaiftype-mib で保持されます。 また、DMTF によって定義された追加の値も含まれます。 このプロパティは、ProtocolEndpoint クラスのインスタンスを分類するために使用されます。 ProtocolIFType が 1 (Other) に設定されている場合は、OtherTypeDescription 文字列プロパティで型情報を指定する必要があることに注意してください。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

- **不明な** (0)
- **その他** (1)
- **通常 1822** (2)
- **HDH 1822** (3)
- **DDN X.25** (4)
- **RFC877 X.25** (5)
- **イーサネット CSMA/CD** (6)
- **ISO 802.3 CSMA/CD** (7)
- **ISO 802.4 Token Bus** (8)
- **ISO 802.5 トークン リング** (9)
- **ISO 802.6 MAN** (10)
- **StarLAN** (11)
- **Proteon 10Mbit** (12)
- **Proteon 80Mbit** (13)
- **HyperChannel** (14)
- **FDDI** (15)
- **LAP-B** (16)
- **SDLC** (17)
- **DS1** (18)
- **E1** (19)
- **Basic ISDN** (20)
- **プライマリ ISDN** (21)
- **独自のポイントツーポイント シリアル** (22)
- **PPP** (23)
- **ソフトウェア ループバック** (24)
- **EON** (25)
- **イーサネット 3Mbit** (26)
- **NSIP** (27)
- **SLIP** (28)
- **Ultra** (29)
- **DS3** (30)
- **SIP** (31)
- **フレーム リレー** (32)
- **RS-232** (33)
- **Parallel** (34)
- **ARCNet** (35)
- **ARCNet Plus** (36)
- **ATM** (37)
- **MIO X.25** (38)
- **SONET** (39)
- **X.25 PLE** (40)
- **ISO 802.211c** (41)
- **LocalTalk** (42)
- **SMDS DXI** (43)
- **フレーム リレー サービス** (44)
- **V.35** (45)
- **HSSI** (46)
- **HIPPI** (47)
- **モデム** (48)
- **AAL5** (49)
- **SONET パス** (50)
- **SONET VT** (51)
- **SMDS ICIP** (52)
- **独自の仮想/内部** (53)
- **専用マルチプレクサー** (54)
- **IEEE 802.12** (55)
- **Fibre Channel** (18)
- **HIPPI インターフェイス** (57)
- **フレーム リレー相互接続** (58)
- **802.3 用 ATM エミュレート LAN** (59)
- **802.5 用 ATM エミュレート LAN** (60)
- **ATM エミュレート回線** (61)
- **高速イーサネット (100BaseT)** (62)
- **ISDN** (63)
- **V.11** (64)
- **V.36** (65)
- **G703 at 64K** (66)
- **G703 at 2Mb** (67)
- **QLLC** (68)
- **Fast Ethernet 100BaseFX** (69)
- **チャンネル** (70)
- **IEEE 802.11** (71)
- **IBM 260/370 OEMI チャネル** (72)
- **ESCON** (73)
- **データ リンク切り替え** (74)
- **ISDN S/T インターフェイス** (75)
- **ISDN S/T Interface** (75)
- **LAP-D** (77)
- **IP スイッチ** (78)
- **リモート ソース ルート ブリッジング** (79)
- **ATM 論理** (80)
- **DS0** (81)
- **DS0 バンドル** (82)
- **BSC** (83)
- **Async** (84)
- **コンバット ネット ラジオ** (85)
- **ISO 802.5r DTR** (86)
- **Ext Pos Loc レポート システム** (87)
- **Appletalk リモート アクセス プロトコル** (88)
- **独自のコネクションレス** (89)
- **ITU X.29 Host PAD** (90)
- **ITU X.3 ターミナル PAD** (91)
- **フレーム リレー MPI** (92)
- **ITU X.213** (93)
- **ADSL** (94)
- **RADSL** (95)
- **SDSL** (96)
- **VDSL** (97)
- **ISO 802.5 CRFP** (98)
- **Myrinet** (99)
- **音声の送受信** (100)
- **Voice Foreign Exchange Office** (101)
- **Voice Foreign Exchange Service** (102)
- **音声カプセル化** (103)
- **ボイス オーバー IP** (104)
- **ATM DXI** (105)
- **ATM FUNI** (106)
- **ATM IMA** (107)
- **PPP マルチリンク バンドル** (108)
- **CDLC 経由の IP** (109)
- **CLAW 経由の IP** (110)
- **Stack to Stack** (111)
- **仮想 IP アドレス** (112)
- **MPC** (113)
- **ATM 経由の IP** (114)
- **ISO 802.5j ファイバー トークン リング** (115)
- **TDLC** (116)
- **ギガビット イーサネット** (117)
- **HDLC** (118)
- **LAP-F** (119)
- **V.37** (120)
- **X.25 MLP** (121)
- **X.25 ハント グループ** (122)
- **HDLC のトランスプ** (123)
- **インタリーブ チャンネル** (124)
- **高速チャンネル** (125)
- **IP (IP ネットワーク内の APPN HPR の場合)** (126)
- **CATV MAC レイヤー** (127)
- **CATV ダウンストリーム** (128)
- **CATV アップストリーム** (129)
- **Avalon 12MPP スイッチ** (130)
- **Tunnel** (131)
- **コーヒー** (132)
- **回線エミュレーション サービス** (133)
- **ATM サブインターフェイス** (134)
- **802.1Q を使用したレイヤー 2 VLAN** (135)
- **IP を使用したレイヤー 3 VLAN ** (136)
- **IPX を使用したレイヤー 3 VLAN ** (137)
- **デジタル電源ライン** (138)
- **IP 経由のマルチメディア メール** (139)
- **DTM** (140)
- **DCN** (141)
- **IP 転送** (142)
- **MSDSL** (143)
- **IEEE 1394** (144)
- **IF-GSN/HIPPI-6400** (145)
- **DVB-RCC MAC レイヤー** (146)
- **DVB-RCC ダウンストリーム** (147)
- **DVB-RCC アップストリーム** (148)
- **ATM 仮想** (149)
- **MPLS トンネル** (150)
- **SRP** (151)
- **ATM 経由の音声** (152)
- **フレーム リレー経由の音声** (153)
- **ISDL** (154)
- **複合リンク** (155)
- **SS7 シグナリング リンク** (156)
- **独自の P2P ワイヤレス** (157)
- **フレーム フォワード** (158)
- **ATM 経由の RFC1483 マルチプロトコル** (159)
- **USB** (160)
- **IEEE 802.3ad リンク集約** (161)
- **BGP ポリシー アカウンティング** (162)
- **FRF .16 マルチリンク FR** (163)
- **H.323 ゲートキーパー** (164)
- **H.323 プロキシ** (165)
- **MPLS** (166)
- **マルチ周波数シグナリング リンク** (167)
- **HDSL-2** (168)
- **S-HDSL** (169)
- **DS1 ファシリティ データ リンク** (170)
- **SONET/SDH 経由のパケット** (171)
- **DVB-ASI 入力** (172)
- **DVB-ASI 出力** (173)
- **電源ライン** (174)
- **非施設関連シグナリング** (175)
- **TR008** (176)
- **GR303 RDT** (177)
- **GR303 IDT** (178)
- **ISUP** (179)
- **独自のワイヤレス MAC レイヤ** (180)
- **独自のワイヤレス ダウンストリーム** (181)
- **独自のワイヤレス アップストリーム** (182)
- **HIPERLAN Type 2** (183)
- **独自のブロードバンド ワイヤレス アクセス ポイントからマルチポイント** (184)
- **SONET オーバーヘッド チャンネル** (185)
- **デジタル ラッパー オーバーヘッド チャンネル** (186)
- **ATM 接続層 2** (187)
- **無線 MAC** (188)
- **ATM 無線** (189)
- **マシン間トランク** (190)
- **MVL DSL** (191)
- **長い読み取り DSL** (192)
- **フレーム リレー DLCI エンドポイント** (193)
- **ATM VCI エンドポイント** (194)
- **光チャンネル** (195)
- **光トランスポート** (196)
- **専用 ATM** (197)
- **ボイス オーバー ケーブル** (198)
- **インフィニバンド** (199)
- **TE Link** (200)
- **Q.2931** (201)
- **仮想トランク グループ** (202)
- **SIP トランク グループ** (203)
- **SIP シグナリング** (204)
- **CATV アップストリーム チャンネル** (205)
- **エコネット** (206)
- **FSAN 155Mb PON** (207)
- **FSAN 622Mb PON** (208)
- **透明橋** (209)
- **路線グループ** (210)
- **Voice E&M 機能グループ** (211)
- **音声 FGD EANA** (212)
- **Voice DID** (213)
- **MPEG トランスポート** (214)
- **6To4** (215)
- **GTP** (216)
- **Paradyne EtherLoop 1** (217)
- **Paradyne EtherLoop 2** (218)
- **光チャンネル グループ** (219)
- **HomePNA** (220)
- **GFP** (221)
- **ciscoISLvlan** (222)
- **actelisMetaLOOP** (223)
- **Fcip** (224)
- **IANA 予約済み** (225 4095)
- **IPv4** (4096)
- **IPv6** (4097)
- **IPv4/v6** (4098)
- **IPX** (4099)
- **DECnet** (4100)
- **SNA** (4101)
- **CONP** (4102)
- **CLNP** (4103)
- **ブドウ (** 4104)
- **XNS** (4105)
- **ISDN B チャンネル エンドポイント** (4106)
- **ISDN D チャンネル エンドポイント** (4107)
- **BGP** (4108)
- **OSPF** (4109)
- **UDP** (4110)
- **TCP** (4111)
- **802.11a** (4112)
- **802.11b** (4113)
- **802.11g** (4114)
- **802.11h** (4115)
- **NFS** (4200)
- **CIFS** (4201)
- **DAFS** (4202)
- **WebDAV** (4203)
- **HTTP** (4204)
- **FTP** (4205)
- **NDMP** (4300)
- **Telnet** (4400)
- **SSH** (4401)
- **SM CLP** (4402)
- **SMTP** (4403)
- **LDAP** (4404)
- **RDP** (4405)
- **HTTPS** (4406)
- **DMTF 予約済み** (4407 32767)
- **ベンダー予約済み** (32768 65535)
- **ProtocolType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ProtocolEndpoint.ProtocolIFType")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ProtocolEndpoint.OtherTypeDescription")

注: ProtocolIFType 列挙型の代わりとなり、このプロパティは非推奨となります。 この非推奨は、IETF の IF-MIB とこの CIM クラスの間の整合性を改善するために行われました。

非推奨の説明: ProtocolType は、このクラスのさまざまなインスタンスを分類するための情報を提供する列挙体です。 ほとんどのインスタンスでは、この列挙型の情報とサブクラスの定義が重複しています。 ただし、ProtocolEndpoint の特定のサブクラスが必要ない場合がいくつかあります (たとえば、ProtocolEndpoint のファイバー チャンネル サブクラスはありません)。 そのため、エンドポイントの種類を定義するには、このプロパティが必要です。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

- **不明な** (0)
- **その他** (1)
- **IPv4** (2)
- **IPv6** (3)
- **IPX** (4)
- **AppleTalk** (5)
- **DECnet** (6)
- **SNA** (7)
- **CONP** (8)
- **CLNP** (9)
- **ブドウ (** 10)
- **XNS** (11)
- **ATM** (12)
- **フレーム リレー** (13)
- **イーサネット** (14)
- **TokenRing** (15)
- **FDDI** (16)
- **Infiniband** (17)
- **ファイバー チャンネル** (18)
- **ISDN BRI エンドポイント** (19)
- **ISDN B チャンネル エンドポイント** (20)
- **ISDN D チャンネル エンドポイント** (21)
- **IPv4/v6** (22)
- **BGP** (23)
- **OSPF** (24)
- **MPLS** (25)
- **UDP** (26)
- **TCP** (27)
- **RandomizeIdentifiers**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み
- 適合条件:

インターフェイス識別子をランダム化するかどうか。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | インターフェイス識別子はランダム化されません。 |
| - **有効**<br>- 1 | インターフェイス識別子はランダム化されます。 |
- **ReassemblyLimit**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み
- 適合条件:

再構築バッファーの最大サイズ (バイト単位)。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。
- RequestedState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**RequestedState** は、要素に対して最後に要求された状態または望ましい状態を示す整数列挙型です。 要素の実際の状態は **EnabledState** で表されます。 このプロパティは、最後に要求された状態と現在の有効または無効な状態を比較するために指定します。 **EnabledState** が 5 (「適用不可」) に設定されている場合、このプロパティは意味を持たないことに注意してください。 既定では、要素の **RequestedState** は 5 ("変更なし") です。 **RequestedState** 列挙の値の説明については、**EnabledState** プロパティの説明を参照してください。 **RequestedState** には、**EnabledState** の状態に基づいて構築される 2 つの新しい値があることに注意してください。 これらは "再起動" (10) と "リセット" (11) です。 再起動とは、"シャットダウン" を実行してから、"有効" 状態に移行することを意味します。 リセットは、要素が最初に "無効" になり、次に "有効" になることを示します。 "Shut Down" と "Disabled" の要求の区別にも注意する必要があります。 シャットダウンは、既存の状態を完全に消去するために、無効の状態への順序の切り替えを要求します。また、電源の取り外しが必要になる場合があります。 無効の状態は、コマンドや要求の処理を実行または受け入れないように、要素の即時無効化を要求します。 このプロパティは、メソッドの呼び出しの結果 ([**CIM\_Service**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/startservice-method-in-class-cim-service) の [**StartService**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/stopservice-method-in-class-cim-service) や [**StopService**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-service) など) として設定されるか、サブクラスで WRITEable としてオーバーライドおよび定義できます。 このメソッド アプローチは、操作の明示的な呼び出しと結果コードの戻り値を許可するため、WRITEable プロパティよりも優れていると見なされます。 [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)の特定のインスタンスが [**RequestStateChange**](https://learn.microsoft.com/ja-jp/previous-versions//cc137002%28v=vs.85%29) をサポートしていない可能性があります。 この場合、値 12 ("Not Applicable") が使用されます。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **不明な** (0)
- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- **変更なし** (5)
- **オフライン** (6)
- **テスト** (7)
- 遅延 (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **適用不可** (12)
- **DMTF 予約済み** (13 32767)
- **ベンダー予約済み** (32768 65535)
- **RouteCacheLimit**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み
- 適合条件:

ルート キャッシュの最大エントリ数。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。
- **SourceRoutingBehavior**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み
- 適合条件:

送信元ルーティング パケットの動作。 RFC 5095 では、ソース ルーティング IPv6 パケットの転送のサポートが削除され、Forward** の**値は DontForward** と同じ効果**を持ちます。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

- **転送** (0)
- **DontForward** (1)
- **ドロップ** (2)
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

注

このプロパティは非推奨となり、OperationalStatus** プロパティに**置き換えられます。 下位互換性のために **Status** プロパティの使用を選択する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

有効な値は以下です。

- ("OK")
- ("Error")
- ("Degraded")
- ("不明")
- ("Pred Fail")
- ("Starting")
- ("Stopping")
- ("Service")
- ("負荷")
- ("NonRecover")
- ("No Contact")
- ("Lost Comm")
- ("Stopped")
- **StatusDescriptions**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

**OperationalStatus** 配列内の対応する値の説明を示します。 たとえば、**OperationalStatus** プロパティの要素に **Stopping** の値が含まれている場合、このプロパティ内の同じ配列インデックスにある要素に、オブジェクトが停止されている理由に関する説明が含まれている場合があります。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。
- **SystemCreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier), [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256), [**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.CreationClassName")

スコーピング システムの CreationClassName。

このプロパティは、[**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier), [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256), [**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.Name")

スコーピング システムの名前。

このプロパティは、[**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **TimeOfLastStateChange**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

要素の EnabledState が最後に変更された日時。 要素の状態が変更されておらず、このプロパティが設定されている場合は、0 サイクル間隔の値に設定する必要があります。 状態変更が要求されたが、拒否された場合、またはまだ処理されていない場合は、このプロパティを更新しないでください。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- **TransitioningToState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange","CIM\_EnabledLogicalElement.RequestedState", "CIM\_EnabledLogicalElement.EnabledState")

TransitioningToState は、インスタンスが遷移するターゲットの状態を示します。

値 5「変更なし」は、移行が進行中でないことを示します。値 12「適用不可」は、実装が進行中の移行の表示をサポートしていないことを示す必要があります。

5 または 12 以外の値は、要素が遷移中の状態を識別します。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **不明な** (0)
- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- **変更なし** (5)
- **オフライン** (6)
- **テスト** (7)
- **延期** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **適用不可** (12)
- **DMTF 予約済み** (13 65535)

### 要件

| Requirement | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netipv4protocol-requeststatechange"} -->
## MSFT\_NetIPv4Protocol クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipv4protocol-requeststatechange
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 要素の状態を RequestedState パラメーターで指定された値に変更することを要求します。

*RequestedState* パラメーターで指定された値に要素の状態を変更することを要求します。 要求された状態の変更が行われると、要素の EnabledState と RequestedState は同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、ConcreteJob の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、ConcreteJob が作成され、その参照が出力パラメーター Job で返されます。 その他のリターン コードは、エラー状態を示します。

### 構文

```mof
uint32 RequestStateChange(
  [in]  uint16          RequestedState,
  [out] CIM_ConcreteJob Job,
  [in]  datetime        TimeoutPeriod
);
```

### パラメーター

- *RequestedState* [in]
    - 要素に対して要求された状態。 この情報は、RequestStateChange メソッドのリターン コードが 0 ('Completed with No Error')、3 ('Timeout')、または 4096 (0x1000) ('Job Started') の場合、インスタンスの RequestedState プロパティに配置されます。 *RequestedState* 値の詳細については、EnabledState プロパティと RequestedState プロパティの説明を参照してください。

- **有効** (2)
- **無効** (3)
- **シャットダウン** (4)
- オフライン**の ** (6)
- **テスト** (7)
- **遅延** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **DMTF 予約** (12 32767)
- **ベンダー予約** (32768 65535)
- *ジョブ* [出力]
    - ジョブへの参照を含む [**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) (タスクが完了した場合は null になる可能性があります)。
- *TimeoutPeriod* [in]
    - クライアントが新しい状態への移行にかかる最大時間を指定するタイムアウト期間。 間隔の形式は、この期間を指定するために使用する必要があります。 値 0 または null パラメーターは、クライアントに移行の時間要件がないことを示します。 このプロパティに 0 または null が含まれていない場合、実装がこのパラメーターをサポートしていない場合は、'Use Of Timeout Parameter Not Supported' のリターン コードを返す必要があります。

### 戻り値

- エラー **なしで完了した** (0)
- **サポートされていない** (1)
- **不明または未指定のエラー** (2)
- **タイムアウト期間内に完了できません** (3)
- **失敗した** (4)
- **無効なパラメーター** (5)
- 使用中の  (6)
- **DMTF 予約** (7 4095)
- **メソッド パラメーターのチェック - ジョブの開始** (4096)
- **無効な状態遷移** (4097)
- **タイムアウト パラメーターの使用はサポートされていません** (4098)
- **ビジー** (4099)
- **メソッド予約** (4100 32767)
- **ベンダー固有の** (32768 65535)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netipv6protocol"} -->
## MSFT\_NetIPv6Protocol クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipv6protocol
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: Microsoft TCP/IP WMI v2 プロバイダーの IPv6 プロトコルを表します。

Microsoft TCP/IP WMI v2 プロバイダーの IPv6 プロトコルを表します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[UMLPackagePath("CIM::Core::Service"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetIPv6Protocol : MSFT_NetBaseIPProtocol
{
  string   InstanceID;
  string   Caption;
  string   ElementName;
  datetime InstallDate;
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   OtherEnabledState;
  uint16   RequestedState = 12;
  uint16   EnabledDefault = 2;
  uint16   TransitioningToState = 12;
  uint16   AvailableRequestedStates[];
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  string   Description;
  string   Name;
  uint16   OperationalStatus[];
  uint16   EnabledState;
  datetime TimeOfLastStateChange;
  string   NameFormat;
  uint16   ProtocolType;
  uint16   ProtocolIFType;
  string   OtherTypeDescription;
  uint32   DefaultHopLimit;
  uint32   NeighborCacheLimit;
  uint32   RouteCacheLimit;
  uint32   ReassemblyLimit;
  uint8    IcmpRedirects;
  uint32   SourceRoutingBehavior;
  uint8    DhcpMediaSense;
  uint8    MediaSenseEventLog;
  uint32   MldLevel;
  uint32   MldVersion;
  uint8    MulticastForwarding;
  uint8    GroupForwardedFragments;
  uint8    RandomizeIdentifiers;
  uint8    AddressMaskReply;
  uint32   UseTemporaryAddresses;
  uint32   MaxDadAttempts;
  datetime MaxValidLifetime;
  datetime MaxPreferredLifetime;
  datetime RegenerateTime;
  datetime MaxRandomTime;
};
```

### メンバー

**MSFT\_NetIPv6Protocol** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetIPv6Protocol** クラスには、これらのメソッドがあります。

| メソッド | 説明 |
| --- | --- |
| [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipv6protocol-requeststatechange) | 要素の状態を *RequestedState* パラメーターで指定された値に変更するように要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、その参照が出力パラメーター *ジョブ* で返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。 |

#### プロパティ

**MSFT\_NetIPv6Protocol** クラスには、これらのプロパティがあります。

- **AddressMaskReply**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

コンピュータが ICMP アドレス マスク パケットに応答するかどうか。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | コンピュータは ICMP アドレス マスク パケットに応答しません。 |
| - **有効**<br>- 1 | コンピュータは ICMP アドレス マスク パケットに応答しません。 |
- AvailableRequestedStates **の**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange", "CIM\_EnabledLogicalElementCapabilities.RequestedStatesSupported")

AvailableRequestedStates は、状態変更を開始するために使用される、RequestStateChange メソッドの RequestedState パラメーターに使用できる値を示します。 一覧表示される値は、選択した値が CIM\_EnabledLogicalElement の現在の状態の関数である CIM\_EnabledLogicalElementCapabilities の関連付けられたインスタンスの RequestedStatesSupported プロパティに含まれる値のサブセットである必要があります。 実装が現在の状態の関数として可能な値のセットを通知できる場合、このプロパティは null 以外になる可能性があります。 実装が現在の状態の関数として使用可能な値のセットを判断できない場合、このプロパティは null になります。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- **オフライン** (6)
- **テスト** (7)
- **延期** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **DMTF 予約済み** (12 65535)
- **キャプション**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの簡単な説明テキストが含まれています。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

インストルメンテーションがこの要素と通信する機能を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | 現時点では、インストルメンテーションで **CommunicationStatus** プロパティをレポートできないことを示します。 |
| - **利用不可**<br>- 1 | インストルメンテーションでこのプロパティを報告できるが、意図的にこの要素を報告しないことを示します。 |
| - **通信 OK**<br>- 2 | 要素との通信が確立されていることを示します。 |
| - **通信の切断**<br>- 3 | 要素が過去に接続されたが、現在到達不能であることを示します。 |
| - **連絡先なし**<br>- 4 | インストルメンテーションにこの要素の接続情報が含まれているが、通信できなかったことを示します。 |
| - **DMTF 予約済み**<br>- 5 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
- **CreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

インスタンスの作成で使用されるクラスまたはサブクラスの名前を示します。 このクラスの他のキー プロパティと一緒に使うと、このクラスとそのサブクラスのすべてのインスタンスを一意に識別できます。

このプロパティは、[**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **DefaultHopLimit**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

送信されるパケットの既定のホップ制限。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

Description プロパティは、オブジェクトの説明テキストを提供します。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

**PrimaryStatus** プロパティを補完する、追加の状態の詳細を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **利用不可**<br>- 0 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **詳細情報なし**<br>- 1 | **PrimaryStatus** が **[OK]** に設定されている場合など、**PrimaryStatus** プロパティに詳細を追加する必要がないことを示します。 |
| - **負荷**<br>- 2 | 要素が機能するが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **予測される障害**<br>- 3 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **回復不可能なエラー**<br>- 4 | この要素が、人間の介入を必要とするエラー状態にあることを示します。 |
| - **サポートするエンティティでエラー**<br>- 5 | この要素が依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **DMTF 予約済み**<br>- 6 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
- **DhcpMediaSense**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

TCP/IP スタックのメディア検出機能をオンにするかどうか。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

| 値 | 意味 |
| --- | --- |
| - **有効**<br>- 1 | TCP/IP スタックのメディア検出機能をオンにします。 |
| - **無効**<br>- 0 | TCP/IP スタックのメディア検出機能をオフにします。 |
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- EnabledDefault **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み

要素の有効な状態に対する管理者のデフォルト構成またはスタートアップ構成を示す列挙値。 既定では、要素は "有効" (値 = 2) です。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **Enabled‭** (2)
- **無効** (3)
- **該当なし** (5)
- **有効だがオフライン** (6)
- **デフォルトなし** (7)
- **休止** (9)
- **DMTF 予約済み** (10 32767)
- **ベンダー予約済み** (32768 65535)
- EnabledState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

EnabledState は、要素の有効状態と無効状態を示す整数列挙型です。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | 要素の状態が不明です。 |
| - **その他**<br>- 1 | 要素は、ここに記載されているもの以外の状態です。 |
| - **有効**<br>- 2 | 要素は、コマンドを実行しているか、または実行している可能性があり、キューに登録されたコマンドを処理し、新しい要求をキューに入れます。 |
| - **無効**<br>- 3 | 要素はコマンドを実行せず、新しい要求を削除します。 |
| - **シャットダウン**<br>- 4 | 要素は Disabled 状態に移行中です。 |
| - **該当なし**<br>- 5 | この要素は有効化も無効化もできません。 |
| - **有効だがオフライン**<br>- 6 | 要素はコマンドを完了している可能性があり、新しい要求は削除されます。 |
| - **テスト中**<br>- 7 | 要素がテスト状態にあります。 |
| - **遅延**<br>- 8 | 要素はコマンドを完了している可能性があり、新しい要求はキューに入ります。 |
| - **休止**<br>- 9 | 要素は有効ですが、制限付きモードです。 |
| - **開始中**<br>- 10 | 要素は Enabled 状態に移行中です。 新しい要求がキューに入ります。 |
| - **DMTF 予約済み**<br>- 11 32767 |  |
| - **ベンダー予約済み**<br>- 32768 65535 |  |
- **GroupForwardedFragments**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

フラグメントを転送する前にグループ化するかどうか。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | フラグメントは転送前にグループ化されません。 |
| - **有効**<br>- 1 | フラグメントは転送前にグループ化されます。 |
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

この要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもそのサブコンポーネントの正常性を表すわけではありません。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | この実装では、現時点で **HealthState** を報告できません。 |
| - **[OK]**<br>- 5 | 要素は完全に機能しており、通常の操作パラメーター内で動作し、エラーは発生しません。 |
| - **低下/警告**<br>- 10 | 要素は作業指示書にあり、すべての機能が備わっています。 ただし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - **軽微な障害**<br>- 15 | すべての機能が利用可能ですが、一部が機能低下する可能性があります。 |
| - **重大な障害**<br>- 20 | 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。 |
| - **重大なエラー**<br>- 二十五 | 要素は機能しておらず、回復できない可能性があります。 |
| - **回復不可能なエラー**<br>- 30 | 要素が完全に失敗しており、復旧できません。 この要素によって提供されるすべての機能が失われました。 |
| - **DMTF 予約済み**<br>- 31 = *値* | DMTF は、将来、**HealthStates** 値を追加するために連続体の未使用部分を予約しました。 |
- **IcmpRedirects**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

インターネット制御メッセージ プロトコル (ICMP) リダイレクト パケットに応答して、パス キャッシュが更新されるかどうか。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | パス キャッシュは、ICMP リダイレクト パケットに応答して更新されません。 |
| - **有効**<br>- 1 | パス キャッシュは、ICMP リダイレクト パケットに応答して更新されます。 |
- **InstallDate**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

そのオブジェクトがインストールされたタイミングを示します。 値がないのは、そのオブジェクトがインストールされていないことを示すわけではありません。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

含有する名前空間の範囲内で、このクラスのインスタンスを不透明かつ一意に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* は、**InstanceID** を定義するビジネス エンティティが所有する著作権、商標、またはその他の一意の名前が含まれるか、認識されたグローバル機関によって割り当てられている登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが *OrgID* と*LocalID* の間にある必要があります。 そのため、 *OrgID* にはコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、別の基盤となる、実際の要素を識別するために再利用することはできません。
>
> 上記のパターンを使用しない場合、定義するエンティティは、定義した **InstanceID** が、この名前空間のプロバイダーまたは他のプロバイダーによって生成される **InstanceID** で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF)により定義されたインスタンスの場合、パターンは *OrgID* を CIM に設定して使用する必要があります。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- **MaxDadAttempts**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

重複するアドレスを検出する試行の最大数。 既定値は 5 です。
- **MaxPreferredLifetime**
    - - データ型: **datetime**
- アクセスの種類: 読み取り/書き込み

一時アドレスが優先される最大時間。 既定値は 1 日です。
- **MaxRandomTime**
    - - データ型: **datetime**
- アクセスの種類: 読み取り/書き込み

起動時にランダムな遅延を計算するときに使用する最大時間。 既定値は 10 分です。
- **MaxValidLifetime**
    - - データ型: **datetime**
- アクセスの種類: 読み取り/書き込み

一時アドレスが有効な最大時間。 既定値は 7 日間です。
- **MediaSenseEventLog**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

メディア検出機能のログ記録をオンにするかどうか。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

| 値 | 意味 |
| --- | --- |
| - **有効**<br>- 1 | メディア検出機能のログ記録をオンにします。 |
| - **無効**<br>- 0 | メディア検出機能のログ記録をオフにします。 |
- **MldLevel**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

マルチキャストサポートのレベル。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

| 値 | 意味 |
| --- | --- |
| - **なし**<br>- 0 | マルチキャスト パケットは送信も受信もできません。 |
| - **SendOnly**<br>- 1 | マルチキャスト パケットは送信できますが、受信できません。 |
| - **すべて**<br>- 2 | マルチキャスト パケットは送信も受信もできます。 |
- **MldVersion**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

ホストがサポートするインターネット グループ管理プロトコル (IGMP) とマルチキャスト リスナー検出 (MLD) の最大バージョン。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

- **バージョン 1** (2)
- **バージョン 2** (3)
- **バージョン 3** (4)
- **MulticastForwarding**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

マルチキャスト パケットを転送するかどうか。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | マルチキャスト パケットは転送されません。 |
| - **有効**<br>- 1 | マルチキャスト パケットは転送されます。 |
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)、[**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)

デバイス上のポートまたはインターフェイスでこのプロトコル エンドポイントを識別する文字列。 一意性を確保するには、Name プロパティの先頭または末尾に Type プロパティまたは OtherTypeDescription プロパティの情報を付加する必要があります。 選択したメソッドは、このクラスの NameFormat プロパティで説明されています。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- **NameFormat**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

NameFormat には、Name プロパティの値が一意であることを確認するために選択された名前付けヒューリスティックが含まれています。 たとえば、ポートまたはインターフェイスの名前の前に、このインスタンスの ProtocolEndpoint の種類 (IPv4 など)、その後にアンダースコアを付加することができます。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- **NeighborCacheLimit**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

近隣キャッシュの最大エントリ数。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

この要素の現在の操作状態を示します。 このプロパティを使用すると、要素の現在の状態について、詳細を提供することができます。 また、切り替えの状態を示すこともできます。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | 現時点では、インストルメンテーションで **OperatingStatus** プロパティをレポートできないことを示します。 |
| - **利用不可**<br>- 1 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **サービス**<br>- 2 | 要素が構成、保守、クリーニング、またはその他の方法で管理される処理中であることを示します。 |
| - **開始中**<br>- 3 | 要素が初期化されていることを示します。 |
| - **停車**<br>- 4 | 要素が順序立った停止をさせられていることを示します。 |
| - **停止**<br>- 5 | 要素が意図的に停止されていることを示します。 |
| - **中止**<br>- 6 | 要素が予期しない方法で停止したことを示します。 |
| - **休眠**<br>- 7 | 要素が非アクティブまたは休止していることを示します。 |
| - **完了**<br>- 8 | 要素がその操作を完了したことを示します。 操作の成功または失敗を示すには、**PrimaryStatus** プロパティ値として **OK**、**Error**、または **Degraded** を使用することをお勧めします。 |
| - **移行**<br>- 9 | 要素がホスト要素間を移動していることを示します。 |
| - **移住**<br>- 10 | 要素がホスト要素から移動していることを示します。 |
| - **参入中**<br>- 11 | 要素が新しいホスト要素に移動していることを示します。 |
| - **スナップショット**<br>- 12 | 要素のスナップショット コピーが作成されていることを示します。 |
| - **シャットダウン**<br>- 13 | 要素が突然停止させられていることを示します。 |
| - **テスト中**<br>- 14 | 要素がテスト機能を実行していることを示します。 |
| - **移行**<br>- 15 | 要素が状態の間にあり、どちらの状態でも完全には使用できないことを示します。 使用可能な場合は、より具体的な移行を示す別の値を使用します。 |
| - **サービス中**<br>- 16 | 要素がサービス中であり、動作していることを示します。 |
| - **DMTF 予約済み**<br>- 17 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

この要素の現在の状態のインジケーターが含まれています。 **OperationalStatus** の最初の値には、この要素のプライマリ状態が含まれている必要があります。

注

**OperationalStatus** プロパティは、非推奨の **Status** プロパティに代わるものです。 管理アプリケーションで既存の **Status** プロパティが広く使用されているため、Microsoftプロバイダーまたはインストルメンテーションでは、**Status** プロパティと **OperationalStatus** プロパティの両方を提供することを強くお勧めします。 インストルメント化されると、**Status** は (単一値であるため)、この要素のプライマリ状態も提供する必要があります。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | この時点では実装で ** OperationalStatus** を報告できないことを示します。 |
| - **その他**<br>- 1 | 未定義の状態を示します。 |
| - **[OK]**<br>- 2 | エラーのない完全な機能を示します。 |
| - **劣化**<br>- 3 | 要素が動作していて、すべての機能が提供されていることを示します。 ただし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - **負荷**<br>- 4 | 要素は機能していますが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **予測される障害**<br>- 5 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **エラー**<br>- 6 | エラーが発生したことを示します。 |
| - **回復不可能なエラー**<br>- 7 | 回復不可能なエラーが発生しました。 |
| - **開始中**<br>- 8 | ジョブが開始しています。 |
| - **停車**<br>- 9 | ジョブが停止しています。 |
| - **停止**<br>- 10 | 要素は意図的に停止されました。 |
| - **サービス中**<br>- 11 | 要素が構成、保守、クリーニング、またはその他の方法で管理されていることを示します。 |
| - **連絡先なし**<br>- 12 | 監視システムがこの要素を認識していながら、要素との通信を確立できずにいることを示します。 |
| - **通信の切断**<br>- 13 | オブジェクトは存在しており、過去に正常に接続されましたが、現在は到達できないことを示します。 |
| - **中止**<br>- 14 | 予期しない方法でジョブが停止したことを示します。 ジョブの状態と構成を更新する必要がある場合があります。 |
| - **休眠**<br>- 15 | ジョブが非アクティブであることを示します。 |
| - **サポートするエンティティでエラー**<br>- 16 | このジョブが依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **完了**<br>- 十七 | ジョブが操作を完了したことを示します。 この値は、完了操作が **OK** で**完了済み**か (正常)、**Error**で完了済みか (失敗)、**Degraded** で完了済みか (操作は完了したが OK で完了しなかった、またはエラーが報告されなかった) をクライアントが判断できるように、**OK**、**Error**、または **Degraded** と組み合わせる必要があります。 |
| - **電源モード**<br>- 18 | "POWER MODE" は、関連する PowerManagementService の関連付けに含まれる、他の電源モデル情報があることを示しています。 |
| - **DMTF 予約済み**<br>- 19 32767 | DMTF は、将来、*OperationalStatus* 値を追加するためにこの部分の範囲を予約しています。 |
| - **ベンダー予約済み**<br>- 32768 65535 | Microsoftは、将来、*OperationalStatus* 値の未使用部分を予約しました。 |
- **OtherEnabledState**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**EnabledState** プロパティが 1 (「その他」) に設定されている場合、要素の有効または無効の状態を表す文字列。 **EnabledState** が 1 以外の値である場合、このプロパティを Null に設定する必要があります。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。
- **OtherTypeDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ProtocolEndpoint.ProtocolType"、"CIM\_ProtocolEndpoint.ProtocolIFType")

このクラス (またはそのサブクラスのいずれか) の Type プロパティが 1 (その他) に設定されている場合のプロトコル エンドポイントの種類について説明します。 Type プロパティが 1 以外の値である場合、このプロパティを Null に設定する必要があります。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus"、"CIM\_ManagedSystemElement.HealthState")

大まかな状態値を示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

有効な値は以下です。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約済み** (4 32767)
- **Vendor Reserved** (32768 = *値*)
- **ProtocolIFType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ProtocolEndpoint.OtherTypeDescription")

IANA ifType MIB と同期される列挙型。 ifType MIB は、URL http://www.iana.org/assignments/ianaiftype-mib で保持されます。 また、DMTF によって定義された追加の値も含まれます。 このプロパティは、ProtocolEndpoint クラスのインスタンスを分類するために使用されます。 ProtocolIFType が 1 (Other) に設定されている場合は、OtherTypeDescription 文字列プロパティで型情報を指定する必要があることに注意してください。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

- **不明な** (0)
- **その他** (1)
- **通常 1822** (2)
- **HDH 1822** (3)
- **DDN X.25** (4)
- **RFC877 X.25** (5)
- **イーサネット CSMA/CD** (6)
- **ISO 802.3 CSMA/CD** (7)
- **ISO 802.4 Token Bus** (8)
- **ISO 802.5 トークン リング** (9)
- **ISO 802.6 MAN** (10)
- **StarLAN** (11)
- **Proteon 10Mbit** (12)
- **Proteon 80Mbit** (13)
- **HyperChannel** (14)
- **FDDI** (15)
- **LAP-B** (16)
- **SDLC** (17)
- **DS1** (18)
- **E1** (19)
- **Basic ISDN** (20)
- **プライマリ ISDN** (21)
- **独自のポイントツーポイント シリアル** (22)
- **PPP** (23)
- **ソフトウェア ループバック** (24)
- **EON** (25)
- **イーサネット 3Mbit** (26)
- **NSIP** (27)
- **SLIP** (28)
- **Ultra** (29)
- **DS3** (30)
- **SIP** (31)
- **フレーム リレー** (32)
- **RS-232** (33)
- **Parallel** (34)
- **ARCNet** (35)
- **ARCNet Plus** (36)
- **ATM** (37)
- **MIO X.25** (38)
- **SONET** (39)
- **X.25 PLE** (40)
- **ISO 802.211c** (41)
- **LocalTalk** (42)
- **SMDS DXI** (43)
- **フレーム リレー サービス** (44)
- **V.35** (45)
- **HSSI** (46)
- **HIPPI** (47)
- **モデム** (48)
- **AAL5** (49)
- **SONET パス** (50)
- **SONET VT** (51)
- **SMDS ICIP** (52)
- **独自の仮想/内部** (53)
- **専用マルチプレクサー** (54)
- **IEEE 802.12** (55)
- **Fibre Channel** (18)
- **HIPPI インターフェイス** (57)
- **フレーム リレー相互接続** (58)
- **802.3 用 ATM エミュレート LAN** (59)
- **802.5 用 ATM エミュレート LAN** (60)
- **ATM エミュレート回線** (61)
- **高速イーサネット (100BaseT)** (62)
- **ISDN** (63)
- **V.11** (64)
- **V.36** (65)
- **G703 at 64K** (66)
- **G703 at 2Mb** (67)
- **QLLC** (68)
- **Fast Ethernet 100BaseFX** (69)
- **チャンネル** (70)
- **IEEE 802.11** (71)
- **IBM 260/370 OEMI チャネル** (72)
- **ESCON** (73)
- **データ リンク切り替え** (74)
- **ISDN S/T インターフェイス** (75)
- **ISDN S/T Interface** (75)
- **LAP-D** (77)
- **IP スイッチ** (78)
- **リモート ソース ルート ブリッジング** (79)
- **ATM 論理** (80)
- **DS0** (81)
- **DS0 バンドル** (82)
- **BSC** (83)
- **Async** (84)
- **コンバット ネット ラジオ** (85)
- **ISO 802.5r DTR** (86)
- **Ext Pos Loc レポート システム** (87)
- **Appletalk リモート アクセス プロトコル** (88)
- **独自のコネクションレス** (89)
- **ITU X.29 Host PAD** (90)
- **ITU X.3 ターミナル PAD** (91)
- **フレーム リレー MPI** (92)
- **ITU X.213** (93)
- **ADSL** (94)
- **RADSL** (95)
- **SDSL** (96)
- **VDSL** (97)
- **ISO 802.5 CRFP** (98)
- **Myrinet** (99)
- **音声の送受信** (100)
- **Voice Foreign Exchange Office** (101)
- **Voice Foreign Exchange Service** (102)
- **音声カプセル化** (103)
- **ボイス オーバー IP** (104)
- **ATM DXI** (105)
- **ATM FUNI** (106)
- **ATM IMA** (107)
- **PPP マルチリンク バンドル** (108)
- **CDLC 経由の IP** (109)
- **CLAW 経由の IP** (110)
- **Stack to Stack** (111)
- **仮想 IP アドレス** (112)
- **MPC** (113)
- **ATM 経由の IP** (114)
- **ISO 802.5j ファイバー トークン リング** (115)
- **TDLC** (116)
- **ギガビット イーサネット** (117)
- **HDLC** (118)
- **LAP-F** (119)
- **V.37** (120)
- **X.25 MLP** (121)
- **X.25 ハント グループ** (122)
- **HDLC のトランスプ** (123)
- **インタリーブ チャンネル** (124)
- **高速チャンネル** (125)
- **IP (IP ネットワーク内の APPN HPR の場合)** (126)
- **CATV MAC レイヤー** (127)
- **CATV ダウンストリーム** (128)
- **CATV アップストリーム** (129)
- **Avalon 12MPP スイッチ** (130)
- **Tunnel** (131)
- **コーヒー** (132)
- **回線エミュレーション サービス** (133)
- **ATM サブインターフェイス** (134)
- **802.1Q を使用したレイヤー 2 VLAN** (135)
- **IP を使用したレイヤー 3 VLAN ** (136)
- **IPX を使用したレイヤー 3 VLAN ** (137)
- **デジタル電源ライン** (138)
- **IP 経由のマルチメディア メール** (139)
- **DTM** (140)
- **DCN** (141)
- **IP 転送** (142)
- **MSDSL** (143)
- **IEEE 1394** (144)
- **IF-GSN/HIPPI-6400** (145)
- **DVB-RCC MAC レイヤー** (146)
- **DVB-RCC ダウンストリーム** (147)
- **DVB-RCC アップストリーム** (148)
- **ATM 仮想** (149)
- **MPLS トンネル** (150)
- **SRP** (151)
- **ATM 経由の音声** (152)
- **フレーム リレー経由の音声** (153)
- **ISDL** (154)
- **複合リンク** (155)
- **SS7 シグナリング リンク** (156)
- **独自の P2P ワイヤレス** (157)
- **フレーム フォワード** (158)
- **ATM 経由の RFC1483 マルチプロトコル** (159)
- **USB** (160)
- **IEEE 802.3ad リンク集約** (161)
- **BGP ポリシー アカウンティング** (162)
- **FRF .16 マルチリンク FR** (163)
- **H.323 ゲートキーパー** (164)
- **H.323 プロキシ** (165)
- **MPLS** (166)
- **マルチ周波数シグナリング リンク** (167)
- **HDSL-2** (168)
- **S-HDSL** (169)
- **DS1 ファシリティ データ リンク** (170)
- **SONET/SDH 経由のパケット** (171)
- **DVB-ASI 入力** (172)
- **DVB-ASI 出力** (173)
- **電源ライン** (174)
- **非施設関連シグナリング** (175)
- **TR008** (176)
- **GR303 RDT** (177)
- **GR303 IDT** (178)
- **ISUP** (179)
- **独自のワイヤレス MAC レイヤ** (180)
- **独自のワイヤレス ダウンストリーム** (181)
- **独自のワイヤレス アップストリーム** (182)
- **HIPERLAN Type 2** (183)
- **独自のブロードバンド ワイヤレス アクセス ポイントからマルチポイント** (184)
- **SONET オーバーヘッド チャンネル** (185)
- **デジタル ラッパー オーバーヘッド チャンネル** (186)
- **ATM 接続層 2** (187)
- **無線 MAC** (188)
- **ATM 無線** (189)
- **マシン間トランク** (190)
- **MVL DSL** (191)
- **長い読み取り DSL** (192)
- **フレーム リレー DLCI エンドポイント** (193)
- **ATM VCI エンドポイント** (194)
- **光チャンネル** (195)
- **光トランスポート** (196)
- **専用 ATM** (197)
- **ボイス オーバー ケーブル** (198)
- **インフィニバンド** (199)
- **TE Link** (200)
- **Q.2931** (201)
- **仮想トランク グループ** (202)
- **SIP トランク グループ** (203)
- **SIP シグナリング** (204)
- **CATV アップストリーム チャンネル** (205)
- **エコネット** (206)
- **FSAN 155Mb PON** (207)
- **FSAN 622Mb PON** (208)
- **透明橋** (209)
- **路線グループ** (210)
- **Voice E&M 機能グループ** (211)
- **音声 FGD EANA** (212)
- **Voice DID** (213)
- **MPEG トランスポート** (214)
- **6To4** (215)
- **GTP** (216)
- **Paradyne EtherLoop 1** (217)
- **Paradyne EtherLoop 2** (218)
- **光チャンネル グループ** (219)
- **HomePNA** (220)
- **GFP** (221)
- **ciscoISLvlan** (222)
- **actelisMetaLOOP** (223)
- **Fcip** (224)
- **IANA 予約済み** (225 4095)
- **IPv4** (4096)
- **IPv6** (4097)
- **IPv4/v6** (4098)
- **IPX** (4099)
- **DECnet** (4100)
- **SNA** (4101)
- **CONP** (4102)
- **CLNP** (4103)
- **ブドウ (** 4104)
- **XNS** (4105)
- **ISDN B チャンネル エンドポイント** (4106)
- **ISDN D チャンネル エンドポイント** (4107)
- **BGP** (4108)
- **OSPF** (4109)
- **UDP** (4110)
- **TCP** (4111)
- **802.11a** (4112)
- **802.11b** (4113)
- **802.11g** (4114)
- **802.11h** (4115)
- **NFS** (4200)
- **CIFS** (4201)
- **DAFS** (4202)
- **WebDAV** (4203)
- **HTTP** (4204)
- **FTP** (4205)
- **NDMP** (4300)
- **Telnet** (4400)
- **SSH** (4401)
- **SM CLP** (4402)
- **SMTP** (4403)
- **LDAP** (4404)
- **RDP** (4405)
- **HTTPS** (4406)
- **DMTF 予約済み** (4407 32767)
- **ベンダー予約済み** (32768 65535)
- **ProtocolType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ProtocolEndpoint.ProtocolIFType")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ProtocolEndpoint.OtherTypeDescription")

注: ProtocolIFType 列挙型の代わりとなり、このプロパティは非推奨となります。 この非推奨は、IETF の IF-MIB とこの CIM クラスの間の整合性を改善するために行われました。

非推奨の説明: ProtocolType は、このクラスのさまざまなインスタンスを分類するための情報を提供する列挙体です。 ほとんどのインスタンスでは、この列挙型の情報とサブクラスの定義が重複しています。 ただし、ProtocolEndpoint の特定のサブクラスが必要ない場合がいくつかあります (たとえば、ProtocolEndpoint のファイバー チャンネル サブクラスはありません)。 そのため、エンドポイントの種類を定義するには、このプロパティが必要です。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

- **不明な** (0)
- **その他** (1)
- **IPv4** (2)
- **IPv6** (3)
- **IPX** (4)
- **AppleTalk** (5)
- **DECnet** (6)
- **SNA** (7)
- **CONP** (8)
- **CLNP** (9)
- **ブドウ (** 10)
- **XNS** (11)
- **ATM** (12)
- **フレーム リレー** (13)
- **イーサネット** (14)
- **TokenRing** (15)
- **FDDI** (16)
- **Infiniband** (17)
- **ファイバー チャンネル** (18)
- **ISDN BRI エンドポイント** (19)
- **ISDN B チャンネル エンドポイント** (20)
- **ISDN D チャンネル エンドポイント** (21)
- **IPv4/v6** (22)
- **BGP** (23)
- **OSPF** (24)
- **MPLS** (25)
- **UDP** (26)
- **TCP** (27)
- **RandomizeIdentifiers**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

インターフェイス識別子をランダム化するかどうか。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

| 値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | インターフェイス識別子はランダム化されません。 |
| - **有効**<br>- 1 | インターフェイス識別子はランダム化されます。 |
- **ReassemblyLimit**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

再構築バッファーの最大サイズ (バイト単位)。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。
- **RegenerateTime**
    - - データ型: **datetime**
- アクセスの種類: 読み取り/書き込み

一時アドレスが非推奨になり、新しいアドレスが生成されるまでの時間。 既定の 値は 5 秒です。
- RequestedState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**RequestedState** は、要素に対して最後に要求された状態または望ましい状態を示す整数列挙型です。 要素の実際の状態は **EnabledState** で表されます。 このプロパティは、最後に要求された状態と現在の有効または無効な状態を比較するために指定します。 **EnabledState** が 5 (「適用不可」) に設定されている場合、このプロパティは意味を持たないことに注意してください。 既定では、要素の **RequestedState** は 5 ("変更なし") です。 **RequestedState** 列挙の値の説明については、**EnabledState** プロパティの説明を参照してください。 **RequestedState** には、**EnabledState** の状態に基づいて構築される 2 つの新しい値があることに注意してください。 これらは "再起動" (10) と "リセット" (11) です。 再起動とは、"シャットダウン" を実行してから、"有効" 状態に移行することを意味します。 リセットは、要素が最初に "無効" になり、次に "有効" になることを示します。 "Shut Down" と "Disabled" の要求の区別にも注意する必要があります。 シャットダウンは、既存の状態を完全に消去するために、無効の状態への順序の切り替えを要求します。また、電源の取り外しが必要になる場合があります。 無効の状態は、コマンドや要求の処理を実行または受け入れないように、要素の即時無効化を要求します。 このプロパティは、メソッドの呼び出しの結果 ([**CIM\_Service**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/startservice-method-in-class-cim-service) の [**StartService**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/stopservice-method-in-class-cim-service) や [**StopService**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-service) など) として設定されるか、サブクラスで WRITEable としてオーバーライドおよび定義できます。 このメソッド アプローチは、操作の明示的な呼び出しと結果コードの戻り値を許可するため、WRITEable プロパティよりも優れていると見なされます。 [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)の特定のインスタンスが [**RequestStateChange**](https://learn.microsoft.com/ja-jp/previous-versions//cc137002%28v=vs.85%29) をサポートしていない可能性があります。 この場合、値 12 ("Not Applicable") が使用されます。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **不明な** (0)
- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- **変更なし** (5)
- **オフライン** (6)
- **テスト** (7)
- 遅延 (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **適用不可** (12)
- **DMTF 予約済み** (13 32767)
- **ベンダー予約済み** (32768 65535)
- **RouteCacheLimit**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

ルート キャッシュの最大エントリ数。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。
- **SourceRoutingBehavior**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

送信元ルーティング パケットの動作。 RFC 5095 では、ソース ルーティング IPv6 パケットの転送のサポートが削除され、Forward** の**値は DontForward** と同じ効果**を持ちます。

このプロパティは、MSFT\_NetBaseIPProtocol[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol)継承されます。

- **転送** (0)
- **DontForward** (1)
- **ドロップ** (2)
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

注

このプロパティは非推奨となり、OperationalStatus** プロパティに**置き換えられます。 下位互換性のために **Status** プロパティの使用を選択する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

有効な値は以下です。

- ("OK")
- ("Error")
- ("Degraded")
- ("不明")
- ("Pred Fail")
- ("Starting")
- ("Stopping")
- ("Service")
- ("負荷")
- ("NonRecover")
- ("No Contact")
- ("Lost Comm")
- ("Stopped")
- **StatusDescriptions**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

**OperationalStatus** 配列内の対応する値の説明を示します。 たとえば、**OperationalStatus** プロパティの要素に **Stopping** の値が含まれている場合、このプロパティ内の同じ配列インデックスにある要素に、オブジェクトが停止されている理由に関する説明が含まれている場合があります。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。
- **SystemCreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier), [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256), [**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.CreationClassName")

スコーピング システムの CreationClassName。

このプロパティは、[**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier), [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256), [**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.Name")

スコーピング システムの名前。

このプロパティは、[**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **TimeOfLastStateChange**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

要素の EnabledState が最後に変更された日時。 要素の状態が変更されておらず、このプロパティが設定されている場合は、0 サイクル間隔の値に設定する必要があります。 状態変更が要求されたが、拒否された場合、またはまだ処理されていない場合は、このプロパティを更新しないでください。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。
- **TransitioningToState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange","CIM\_EnabledLogicalElement.RequestedState", "CIM\_EnabledLogicalElement.EnabledState")

TransitioningToState は、インスタンスが遷移するターゲットの状態を示します。

値 5「変更なし」は、移行が進行中でないことを示します。値 12「適用不可」は、実装が進行中の移行の表示をサポートしていないことを示す必要があります。

5 または 12 以外の値は、要素が遷移中の状態を識別します。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **不明な** (0)
- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- **変更なし** (5)
- **オフライン** (6)
- **テスト** (7)
- **延期** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **適用不可** (12)
- **DMTF 予約済み** (13 65535)
- **UseTemporaryAddresses**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

一時アドレスを使用するかどうか。

| 値 | 意味 |
| --- | --- |
| - **いいえ**<br>- 0 | 一時アドレスは使用しないでください。 |
| - **はい**<br>- 1 | 一時アドレスを使用します。 |
| - **Always (常に)**<br>- 2 | 乱数を常に生成します。 |
| - **カウンター**<br>- 3 | インターフェイスごとのカウンターで一時アドレスを使用します。 |

### 要件

| Requirement | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netipv6protocol-requeststatechange"} -->
## MSFT\_NetIPv6Protocol クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipv6protocol-requeststatechange
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 要素の状態を RequestedState パラメーターで指定された値に変更することを要求します。

*RequestedState* パラメーターで指定された値に要素の状態を変更することを要求します。 要求された状態の変更が行われると、要素の EnabledState と RequestedState は同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、ConcreteJob の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、ConcreteJob が作成され、その参照が出力パラメーター Job で返されます。 その他のリターン コードは、エラー状態を示します。

### 構文

```mof
uint32 RequestStateChange(
  [in]  uint16          RequestedState,
  [out] CIM_ConcreteJob Job,
  [in]  datetime        TimeoutPeriod
);
```

### パラメーター

- *RequestedState* [in]
    - 要素に対して要求された状態。 この情報は、RequestStateChange メソッドのリターン コードが 0 ('Completed with No Error')、3 ('Timeout')、または 4096 (0x1000) ('Job Started') の場合、インスタンスの RequestedState プロパティに配置されます。 *RequestedState* 値の詳細については、EnabledState プロパティと RequestedState プロパティの説明を参照してください。

- **有効** (2)
- **無効** (3)
- **シャットダウン** (4)
- オフライン**の ** (6)
- **テスト** (7)
- **遅延** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **DMTF 予約** (12 32767)
- **ベンダー予約** (32768 65535)
- *ジョブ* [出力]
    - ジョブへの参照を含む [**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) (タスクが完了した場合は null になる可能性があります)。
- *TimeoutPeriod* [in]
    - クライアントが新しい状態への移行にかかる最大時間を指定するタイムアウト期間。 間隔の形式は、この期間を指定するために使用する必要があります。 値 0 または null パラメーターは、クライアントに移行の時間要件がないことを示します。 このプロパティに 0 または null が含まれていない場合、実装がこのパラメーターをサポートしていない場合は、'Use Of Timeout Parameter Not Supported' のリターン コードを返す必要があります。

### 戻り値

- エラー **なしで完了した** (0)
- **サポートされていない** (1)
- **不明または未指定のエラー** (2)
- **タイムアウト期間内に完了できません** (3)
- **失敗した** (4)
- **無効なパラメーター** (5)
- 使用中の  (6)
- **DMTF 予約** (7 4095)
- **メソッド パラメーターのチェック - ジョブの開始** (4096)
- **無効な状態遷移** (4097)
- **タイムアウト パラメーターの使用はサポートされていません** (4098)
- **ビジー** (4099)
- **メソッド予約** (4100 32767)
- **ベンダー固有の** (32768 65535)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netneighbor"} -->
## MSFT\_NetNeighbor クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netneighbor
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: TCIP/IP (インターネット プロトコル スイート) 近隣を表します。

TCIP/IP (インターネット プロトコル スイート) 近隣を表します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[UMLPackagePath("CIM::Core::Service"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetNeighbor : CIM_RemoteServiceAccessPoint
{
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  uint16   EnabledState = 5;
  string   OtherEnabledState;
  uint16   RequestedState = 12;
  uint16   EnabledDefault = 2;
  datetime TimeOfLastStateChange;
  uint16   TransitioningToState = 12;
  uint16   AvailableRequestedStates[];
  string   Name;
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  string   AccessInfo;
  uint16   InfoFormat;
  string   OtherInfoFormatDescription;
  uint16   AccessContext = 0;
  string   OtherAccessContext;
  string   IPAddress;
  uint32   InterfaceIndex;
  string   InterfaceAlias;
  string   LinkLayerAddress;
  uint8    Store;
  uint8    State;
  uint16   AddressFamily;
};
```

### メンバー

**MSFT\_NetNeighbor** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetNeighbor** クラスには、これらのメソッドがあります。

| メソッド | 説明 |
| --- | --- |
| [**作成**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/create-msft-netneighbor) | TCP/IP ネイバーを作成します。 |
| [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netneighbor-requeststatechange) | 要素の状態を *RequestedState* パラメーターで指定された値に変更するように要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、その参照が出力パラメーター *ジョブ* で返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。 |

#### プロパティ

**MSFT\_NetNeighbor** クラスには、これらのプロパティがあります。

- **AccessContext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_RemoteServiceAccessPoint.OtherAccessContext")

AccessContext プロパティは、この RemoteServiceAccessPoint がホスト システムで再生しているロールを識別します。

このプロパティは、CIM\_RemoteServiceAccessPoint[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-remoteserviceaccesspoint)継承されます。

- **Unknown** (0)
- **Other** (1)
- **Default Gateway** (2)
- **DNS Server** (3)
- **SNMP Trap Destination** (4)
- **MPLS Tunnel Destination** (5)
- **DHCP Server** (6)
- **SMTP Server** (7)
- **LDAP Server** (8)
- **Network Time Protocol (NTP) Server** (9)
- **Management Service** (10)
- **DMTF Reserved** (11 32767)
- **Vendor Reserved** (32768 65535)
- **AccessInfo**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_RemoteServiceAccessPoint.InfoFormat")

リモート接続のアクセス情報またはアドレス指定情報、もしくはこの情報の組み合わせ。 この情報には、ホスト名、ネットワーク アドレス、または同様の情報を指定できます。

このプロパティは、CIM\_RemoteServiceAccessPoint[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-remoteserviceaccesspoint)継承されます。
- **AddressFamily**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

近隣のアドレス ファミリを指定する値を取得します。 このプロパティには、次の値のいずれかが含まれます。

| 値 | 意味 |
| --- | --- |
| - **IPv4**<br>- 2 | アドレス ファミリは IPv4 です。 |
| - **IPv6**<br>- 23 | アドレス ファミリは IPv6 です。 |
- AvailableRequestedStates **の**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange", "CIM\_EnabledLogicalElementCapabilities.RequestedStatesSupported")

AvailableRequestedStates は、状態変更を開始するために使用される、RequestStateChange メソッドの RequestedState パラメーターに使用できる値を示します。 一覧表示される値は、選択した値が CIM\_EnabledLogicalElement の現在の状態の関数である CIM\_EnabledLogicalElementCapabilities の関連付けられたインスタンスの RequestedStatesSupported プロパティに含まれる値のサブセットである必要があります。 実装が現在の状態の関数として可能な値のセットを通知できる場合、このプロパティは null 以外になる可能性があります。 実装が現在の状態の関数として使用可能な値のセットを判断できない場合、このプロパティは null になります。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **Enabled** (2)
- **Disabled** (3)
- **Shut Down** (4)
- **Offline** (6)
- **Test** (7)
- **Defer** (8)
- **Quiesce** (9)
- **Reboot** (10)
- **Reset** (11)
- **DMTF Reserved** (12 65535)
- **キャプション**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの簡単な説明テキストが含まれています。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

インストルメンテーションがこの要素と通信する機能を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **Unknown**<br>- 0 | 現時点では、インストルメンテーションで **CommunicationStatus** プロパティをレポートできないことを示します。 |
| - **Not Available**<br>- 1 | インストルメンテーションでこのプロパティを報告できるが、意図的にこの要素を報告しないことを示します。 |
| - **Communication OK**<br>- 2 | 要素との通信が確立されていることを示します。 |
| - **Lost Communication**<br>- 3 | 要素が過去に接続されたが、現在到達不能であることを示します。 |
| - **No Contact**<br>- 4 | インストルメンテーションにこの要素の接続情報が含まれているが、通信できなかったことを示します。 |
| - **DMTF Reserved**<br>- 5 32767 | 予約済み。 |
| - **Vendor Reserved**<br>- 32768 = *値* | 予約済み。 |
- **CreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

インスタンスの作成で使用されるクラスまたはサブクラスの名前を示します。 このクラスの他のキー プロパティと一緒に使うと、このクラスとそのサブクラスのすべてのインスタンスを一意に識別できます。

このプロパティは、[**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのテキストによる説明を提供します。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

**PrimaryStatus** プロパティを補完する、追加の状態の詳細を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **Not Available**<br>- 0 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **No Additional Information**<br>- 1 | **PrimaryStatus** が **[OK]** に設定されている場合など、**PrimaryStatus** プロパティに詳細を追加する必要がないことを示します。 |
| - **Stressed**<br>- 2 | 要素が機能するが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **Predictive Failure**<br>- 3 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **Non-Recoverable Error**<br>- 4 | この要素が、人間の介入を必要とするエラー状態にあることを示します。 |
| - **Supporting Entity in Error\*\*&lt;/dt&gt; &lt;dt&gt;5&lt;/dt&gt; &lt;/dl&gt; | Indicates that an element on which this element depends is in error. This element might be \*\*OK** しかし、依存要素の状態のために機能することはできません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |  |
| - **DMTF Reserved**<br>- 6 32767 | 予約済み。 |
| - **Vendor Reserved**<br>- 32768 = *値* | 予約済み。 |
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- EnabledDefault **の**
    - - データ型: **uint16**
- アクセスのタイプ: 読み取り/書き込み

要素の有効な状態に対する管理者のデフォルト構成またはスタートアップ構成を示す列挙値。 既定では、要素は "有効" (値 = 2) です。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **Enabled** (2)
- **Disabled** (3)
- **Not Applicable** (5)
- **Enabled but Offline** (6)
- **No Default** (7)
- **Quiesce** (9)
- **DMTF Reserved** (10 32767)
- **Vendor Reserved** (32768 65535)
- EnabledState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

要素の有効または無効の状態を示します。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **Unknown**<br>- 0 |  |
| - **Other**<br>- 1 |  |
| - **Enabled**<br>- 2 | 要素は、コマンドを実行しているか、または実行している可能性があり、キューに登録されたコマンドを処理し、新しい要求をキューに入れます。 |
| - **Disabled**<br>- 3 | 要素はコマンドを実行せず、新しい要求を削除します。 |
| - **Shutting Down**<br>- 4 | 要素は Disabled 状態に移行中です。 |
| - **Not Applicable**<br>- 5 | この要素は有効化も無効化もできません。 |
| - **Enabled but Offline**<br>- 6 | 要素はコマンドを完了している可能性があり、新しい要求は削除されます。 |
| - **In Test**<br>- 7 | 要素がテスト状態にあります。 |
| - **Deferred**<br>- 8 | 要素はコマンドを完了している可能性があり、新しい要求はキューに入ります。 |
| - **Quiesce**<br>- 9 | 要素は有効ですが、制限付きモードです。 要素の動作は有効な状態 (2) に似ていますが、制限された一連のコマンドのみを処理します。 その他のすべての要求はキューに入ります。 |
| - **Starting**<br>- 10 | 要素は有効な状態 (2) に移行中です。 新しい要求がキューに入ります。 |
| - **DMTF Reserved**<br>- 11 32767 | 予約済み。 |
| - **Vendor Reserved**<br>- 32768 65535 | 予約済み。 |
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

この要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもそのサブコンポーネントの正常性を表すわけではありません。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **Unknown**<br>- 0 | この実装では、現時点で **HealthState** を報告できません。 |
| - **OK**<br>- 5 | 要素は完全に機能しており、通常の操作パラメーター内で動作し、エラーは発生しません。 |
| - **Degraded/Warning**<br>- 10 | 要素は作業指示書にあり、すべての機能が備わっています。 ただし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - **Minor failure**<br>- 15 | すべての機能が利用可能ですが、一部が機能低下する可能性があります。 |
| - **Major failure**<br>- 20 | 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。 |
| - **Critical failure**<br>- 二十五 | 要素は機能しておらず、回復できない可能性があります。 |
| - **Non-recoverable error**<br>- 30 | 要素が完全に失敗しており、復旧できません。 この要素によって提供されるすべての機能が失われました。 |
| - **DMTF Reserved**<br>- 31 = *値* | DMTF は、将来、**HealthStates** 値を追加するために連続体の未使用部分を予約しました。 |
- **InfoFormat**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_RemoteServiceAccessPoint.OtherInfoFormatDescription")

AccessInfo プロパティの形式と解釈を記述する列挙整数。

206\'Parameterized URL\'- a URL containing ${parameterName} 文字列。 これらの文字列は、名前付きパラメーターの値で全体を置き換えることを目的としています。 このようなパラメーターの解釈は、このサブクラスでは定義されていません。

例として、\'CompanyURL\' という名前のパラメーターの値が 'www.DMTF.org' で、AccessInfo の値が 'http://${CompanyURL}' の場合、結果の URL は 'http://www.dmtf.org' になります。

このプロパティは、CIM\_RemoteServiceAccessPoint[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-remoteserviceaccesspoint)継承されます。

| 値 | 意味 |
| --- | --- |
| - **Other**<br>- 1 |  |
| - **Host Name**<br>- 2 |  |
| - **IPv4 Address**<br>- 3 |  |
| - **IPv6 Address**<br>- 4 |  |
| - **IPX Address**<br>- 5 |  |
| - **DECnet Address**<br>- 6 |  |
| - **SNA Address**<br>- 7 |  |
| - **Autonomous System Number**<br>- 8 |  |
| - **MPLS Label**<br>- 9 |  |
| - **IPv4 Subnet Address**<br>- 10 |  |
| - **IPv6 Subnet Address**<br>- 11 |  |
| - **IPv4 Address Range**<br>- 12 |  |
| - **IPv6 Address Range**<br>- 13 |  |
| - **Dial String**<br>- 100 |  |
| - **Ethernet Address**<br>- 101 |  |
| - **Token Ring Address**<br>- 102 |  |
| - **ATM Address**<br>- 103 |  |
| - **Frame Relay Address**<br>- 104 |  |
| - **URL**<br>- 200 |  |
| - **FQDN**<br>- 201 |  |
| - **User FQDN**<br>- 202 |  |
| - **DER ASN1 DN**<br>- 203 |  |
| - **DER ASN1 GN**<br>- 204 |  |
| - **Key ID**<br>- 205 |  |
| - **Parameterized URL**<br>- 206 |  |
| - **DMTF Reserved**<br>- 207 32767 |  |
| - **Vendor Reserved**<br>- 32768 65535 |  |
- **InstallDate**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

そのオブジェクトがインストールされたタイミングを示します。 値がないのは、そのオブジェクトがインストールされていないことを示すわけではありません。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

含有する名前空間の範囲内で、このクラスのインスタンスを不透明かつ一意に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* は、**InstanceID** を定義するビジネス エンティティが所有する著作権、商標、またはその他の一意の名前が含まれるか、認識されたグローバル機関によって割り当てられている登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが *OrgID* と*LocalID* の間にある必要があります。 そのため、 *OrgID* にはコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、別の基盤となる、実際の要素を識別するために再利用することはできません。
>
> 上記のパターンを使用しない場合、定義するエンティティは、定義した **InstanceID** が、この名前空間のプロバイダーまたは他のプロバイダーによって生成される **InstanceID** で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF)により定義されたインスタンスの場合、パターンは *OrgID* を CIM に設定して使用する必要があります。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- **InterfaceAlias**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

ネイバーのインターフェイス エイリアスを取得します。
- **InterfaceIndex**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ネイバーのインターフェイス インデックスを取得します。
- **IPAddress**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

近隣のネットワーク アドレスを取得します。
- **LinkLayerAddress**
    - - データ型: **string**
- アクセスのタイプ: 読み取り/書き込み

近隣のリンク 層アドレスを取得します。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)、[**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)

サービス アクセス ポイント (SAP) を一意に識別し、管理されている機能を示します。 この機能の詳細については、オブジェクトの Description プロパティを参照してください。

このプロパティは、[**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

この要素の現在の操作状態を示します。 このプロパティを使用すると、要素の現在の状態について、詳細を提供することができます。 また、切り替えの状態を示すこともできます。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしないことを示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **Unknown**<br>- 0 | 現時点では、インストルメンテーションで **OperatingStatus** プロパティをレポートできないことを示します。 |
| - **Not Available**<br>- 1 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **Servicing**<br>- 2 | 要素が構成、保守、クリーニング、またはその他の方法で管理される処理中であることを示します。 |
| - **Starting**<br>- 3 | 要素が初期化されていることを示します。 |
| - **Stopping**<br>- 4 | 要素が順序立った停止をさせられていることを示します。 |
| - **Stopped**<br>- 5 | 要素が意図的に停止されていることを示します。 |
| - **Aborted**<br>- 6 | 要素が予期しない方法で停止したことを示します。 |
| - **Dormant**<br>- 7 | 要素が非アクティブまたは休止していることを示します。 |
| - **Completed**<br>- 8 | 要素がその操作を完了したことを示します。 操作の成功または失敗を示すには、**PrimaryStatus** プロパティ値として **OK**、**Error**、または **Degraded** を使用することをお勧めします。 |
| - **Migrating**<br>- 9 | 要素がホスト要素間を移動していることを示します。 |
| - **Emigrating**<br>- 10 | 要素がホスト要素から移動していることを示します。 |
| - **Immigrating**<br>- 11 | 要素が新しいホスト要素に移動していることを示します。 |
| - **Snapshotting**<br>- 12 | 要素のスナップショット コピーが作成されていることを示します。 |
| - **Shutting Down**<br>- 13 | 要素が突然停止させられていることを示します。 |
| - **In Test**<br>- 14 | 要素がテスト機能を実行していることを示します。 |
| - **Transitioning**<br>- 15 | 要素が状態の間にあり、どちらの状態でも完全には使用できないことを示します。 使用可能な場合は、より具体的な移行を示す別の値を使用します。 |
| - **In Service**<br>- 16 | 要素がサービス中であり、動作していることを示します。 |
| - **DMTF Reserved**<br>- 17 32767 | 予約済み。 |
| - **Vendor Reserved**<br>- 32768 = *値* | 予約済み。 |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

この要素の現在の状態のインジケーターが含まれています。 **OperationalStatus** の最初の値には、この要素のプライマリ状態が含まれている必要があります。

注

**OperationalStatus** プロパティは、非推奨の **Status** プロパティに代わるものです。 管理アプリケーションで既存の **Status** プロパティが広く使用されているため、Microsoftプロバイダーまたはインストルメンテーションでは、**Status** プロパティと **OperationalStatus** プロパティの両方を提供することを強くお勧めします。 インストルメント化されると、**Status** は (単一値であるため)、この要素のプライマリ状態も提供する必要があります。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **Unknown**<br>- 0 | この時点では実装で ** OperationalStatus** を報告できないことを示します。 |
| - **Other**<br>- 1 | 未定義の状態を示します。 |
| - **OK**<br>- 2 | エラーのない完全な機能を示します。 |
| - **Degraded**<br>- 3 | 要素が動作していて、すべての機能が提供されていることを示します。 ただし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - **Stressed**<br>- 4 | 要素は機能していますが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **Predictive Failure**<br>- 5 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **Error**<br>- 6 | エラーが発生したことを示します。 |
| - **Non-Recoverable Error**<br>- 7 | 回復不可能なエラーが発生しました。 |
| - **Starting**<br>- 8 | ジョブが開始しています。 |
| - **Stopping**<br>- 9 | ジョブが停止しています。 |
| - **Stopped**<br>- 10 | 要素は意図的に停止されました。 |
| - **In Service**<br>- 11 | 要素が構成、保守、クリーニング、またはその他の方法で管理されていることを示します。 |
| - **No Contact**<br>- 12 | 監視システムがこの要素を認識していながら、要素との通信を確立できずにいることを示します。 |
| - **Lost Communication**<br>- 13 | オブジェクトは存在しており、過去に正常に接続されましたが、現在は到達できないことを示します。 |
| - **Aborted**<br>- 14 | 予期しない方法でジョブが停止したことを示します。 ジョブの状態と構成を更新する必要がある場合があります。 |
| - **Dormant**<br>- 15 | ジョブが非アクティブであることを示します。 |
| - **Supporting Entity in Error**<br>- 16 | このジョブが依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **Completed**<br>- 十七 | ジョブが操作を完了したことを示します。 この値は、完了操作が **OK** で**完了済み**か (正常)、**Error**で完了済みか (失敗)、**Degraded** で完了済みか (操作は完了したが OK で完了しなかった、またはエラーが報告されなかった) をクライアントが判断できるように、**OK**、**Error**、または **Degraded** と組み合わせる必要があります。 |
| - **Power Mode**<br>- 18 | "POWER MODE" は、関連する PowerManagementService の関連付けに含まれる、他の電源モデル情報があることを示しています。 |
| - **DMTF Reserved**<br>- 19 32767 | DMTF は、将来、*OperationalStatus* 値を追加するためにこの部分の範囲を予約しています。 |
| - **Vendor Reserved**<br>- 32768 65535 | Microsoftは、将来、*OperationalStatus* 値の未使用部分を予約しました。 |
- **OtherAccessContext**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_RemoteServiceAccessPoint.AccessContext")

AccessContext プロパティの値が 1 の "その他" の場合、これは、ホスティング システムでの RemoteServiceAccessPoint の役割に関する詳細情報を提供する自由形式の文字列です。

このプロパティは、CIM\_RemoteServiceAccessPoint[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-remoteserviceaccesspoint)継承されます。
- **OtherEnabledState**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**EnabledState** プロパティが 1 (「その他」) に設定されている場合、要素の有効または無効の状態を表す文字列。 **EnabledState** が 1 以外の値である場合、このプロパティを Null に設定する必要があります。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。
- **OtherInfoFormatDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_RemoteServiceAccessPoint.InfoFormat")

プロパティ InfoFormat が 1 (その他) に設定されている場合の形式について説明します。

このプロパティは、CIM\_RemoteServiceAccessPoint[**から**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-remoteserviceaccesspoint)継承されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus"、"CIM\_ManagedSystemElement.HealthState")

大まかな状態値を示します。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

有効な値は以下です。

- **Unknown** (0)
- **OK** (1)
- **Degraded** (2)
- **Error** (3)
- **DMTF Reserved** (4 32767)
- **Vendor Reserved** (32768 = *値* )
- RequestedState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**RequestedState** は、要素に対して最後に要求された状態または望ましい状態を示す整数列挙型です。 要素の実際の状態は **EnabledState** で表されます。 このプロパティは、最後に要求された状態と現在の有効または無効な状態を比較するために指定します。 **EnabledState** が 5 (「適用不可」) に設定されている場合、このプロパティは意味を持たないことに注意してください。 既定では、要素の **RequestedState** は 5 ("変更なし") です。 **RequestedState** 列挙の値の説明については、**EnabledState** プロパティの説明を参照してください。 **RequestedState** には、**EnabledState** の状態に基づいて構築される 2 つの新しい値があることに注意してください。 これらは "再起動" (10) と "リセット" (11) です。 再起動とは、"シャットダウン" を実行してから、"有効" 状態に移行することを意味します。 リセットは、要素が最初に "無効" になり、次に "有効" になることを示します。 "Shut Down" と "Disabled" の要求の区別にも注意する必要があります。 シャットダウンは、既存の状態を完全に消去するために、無効の状態への順序の切り替えを要求します。また、電源の取り外しが必要になる場合があります。 無効の状態は、コマンドや要求の処理を実行または受け入れないように、要素の即時無効化を要求します。 このプロパティは、メソッドの呼び出しの結果 ([**CIM\_Service**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/startservice-method-in-class-cim-service) の [**StartService**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/stopservice-method-in-class-cim-service) や [**StopService**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-service) など) として設定されるか、サブクラスで WRITEable としてオーバーライドおよび定義できます。 このメソッド アプローチは、操作の明示的な呼び出しと結果コードの戻り値を許可するため、WRITEable プロパティよりも優れていると見なされます。 [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)の特定のインスタンスが [**RequestStateChange**](https://learn.microsoft.com/ja-jp/previous-versions//cc137002%28v=vs.85%29) をサポートしていない可能性があります。 この場合、値 12 ("Not Applicable") が使用されます。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **Unknown** (0)
- **Enabled** (2)
- **Disabled** (3)
- **Shut Down** (4)
- **No Change** (5)
- **Offline** (6)
- **Test** (7)
- **Deferred** (8)
- **Quiesce** (9)
- **Reboot** (10)
- **Reset** (11)
- **Not Applicable** (12)
- **DMTF Reserved** (13 32767)
- **Vendor Reserved** (32768 65535)
- **状態**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

ネイバーの検出状態を取得します。 このプロパティには、次の値のいずれかが含まれます。

| 値 | 意味 |
| --- | --- |
| - **Unreachable**<br>- 0 |  |
| - **Incomplete**<br>- 1 |  |
| - **Probe**<br>- 2 |  |
| - **Delay**<br>- 3 |  |
| - **Stale**<br>- 4 |  |
| - **Reachable**<br>- 5 |  |
| - **Permanent**<br>- 6 |  |
| - 7 | 未定 |
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

注

このプロパティは非推奨となり、OperationalStatus** プロパティに**置き換えられます。 下位互換性のために **Status** プロパティの使用を選択する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

有効な値は以下です。

- ("OK")
- ("Error")
- ("Degraded")
- ("不明")
- ("Pred Fail")
- ("Starting")
- ("Stopping")
- ("Service")
- ("負荷")
- ("NonRecover")
- ("No Contact")
- ("Lost Comm")
- ("Stopped")
- **StatusDescriptions**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

**OperationalStatus** 配列内の対応する値の説明を示します。 たとえば、**OperationalStatus** プロパティの要素に **Stopping** の値が含まれている場合、このプロパティ内の同じ配列インデックスにある要素に、オブジェクトが停止されている理由に関する説明が含まれている場合があります。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。
- **店**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

再起動後にネイバーのインターフェイス ストアが永続化されるかどうかを示す値を取得します。 このプロパティには、次の値のいずれかが含まれます。

| 値 | 意味 |
| --- | --- |
| - **Persistent**<br>- 0 | インターフェイス ストアは、再起動後も保持されます。 |
| - **Active**<br>- 1 | インターフェイス ストアは、再起動後も保持されません。 |
- **SystemCreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier), [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256), [**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.CreationClassName")

スコーピング システムの CreationClassName。

このプロパティは、[**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier), [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256), [**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.Name")

スコーピング システムの名前。

このプロパティは、[**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint) から継承されます。
- **TimeOfLastStateChange**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

要素の有効な状態が最後に変更された日時。 要素の状態が変更されておらず、このプロパティが設定されている場合は、0 サイクル間隔の値に設定する必要があります。 状態変更が要求されたが、拒否された場合、またはまだ処理されていない場合は、このプロパティを更新しないでください。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。
- **TransitioningToState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange","CIM\_EnabledLogicalElement.RequestedState", "CIM\_EnabledLogicalElement.EnabledState")

TransitioningToState は、インスタンスが遷移するターゲットの状態を示します。

値 5「変更なし」は、移行が進行中でないことを示します。値 12「適用不可」は、実装が進行中の移行の表示をサポートしていないことを示す必要があります。

5 または 12 以外の値は、要素が遷移中の状態を識別します。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

- **Unknown** (0)
- **Enabled** (2)
- **Disabled** (3)
- **Shut Down** (4)
- **No Change** (5)
- **Offline** (6)
- **Test** (7)
- **Defer** (8)
- **Quiesce** (9)
- **Reboot** (10)
- **Reset** (11)
- **Not Applicable** (12)
- **DMTF Reserved** (13 65535)

### 要件

| Requirement | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netneighbor-requeststatechange"} -->
## MSFT\_NetNeighbor クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netneighbor-requeststatechange
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 要素の状態を RequestedState パラメーターで指定された値に変更することを要求します。

*RequestedState* パラメーターで指定された値に要素の状態を変更することを要求します。 要求された状態の変更が行われると、要素の EnabledState と RequestedState は同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、ConcreteJob の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、ConcreteJob が作成され、その参照が出力パラメーター Job で返されます。 その他のリターン コードは、エラー状態を示します。

### 構文

```mof
uint32 RequestStateChange(
  [in]  uint16          RequestedState,
  [out] CIM_ConcreteJob Job,
  [in]  datetime        TimeoutPeriod
);
```

### パラメーター

- *RequestedState* [in]
    - 要素に対して要求された状態。 この情報は、RequestStateChange メソッドのリターン コードが 0 ('Completed with No Error')、3 ('Timeout')、または 4096 (0x1000) ('Job Started') の場合、インスタンスの RequestedState プロパティに配置されます。 *RequestedState* 値の詳細については、EnabledState プロパティと RequestedState プロパティの説明を参照してください。

- **有効** (2)
- **無効** (3)
- **シャットダウン** (4)
- オフライン**の ** (6)
- **テスト** (7)
- **遅延** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **DMTF 予約** (12 32767)
- **ベンダー予約** (32768 65535)
- *ジョブ* [出力]
    - ジョブへの参照を含む [**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) (タスクが完了した場合は null になる可能性があります)。
- *TimeoutPeriod* [in]
    - クライアントが新しい状態への移行にかかる最大時間を指定するタイムアウト期間。 間隔の形式は、この期間を指定するために使用する必要があります。 値 0 または null パラメーターは、クライアントに移行の時間要件がないことを示します。 このプロパティに 0 または null が含まれていない場合、実装がこのパラメーターをサポートしていない場合は、'Use Of Timeout Parameter Not Supported' のリターン コードを返す必要があります。

### 戻り値

- エラー **なしで完了した** (0)
- **サポートされていない** (1)
- **不明または未指定のエラー** (2)
- **タイムアウト期間内に完了できません** (3)
- **失敗した** (4)
- **無効なパラメーター** (5)
- 使用中の  (6)
- **DMTF 予約** (7 4095)
- **メソッド パラメーターのチェック - ジョブの開始** (4096)
- **無効な状態遷移** (4097)
- **タイムアウト パラメーターの使用はサポートされていません** (4098)
- **ビジー** (4099)
- **メソッド予約** (4100 32767)
- **ベンダー固有の** (32768 65535)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netoffloadglobalsetting"} -->
## MSFT\_NetOffloadGlobalSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netoffloadglobalsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MICROSOFT TCP/IP WMI v2 プロバイダーの機能をオフロードするための設定を表します。

MICROSOFT TCP/IP WMI v2 プロバイダーの機能をオフロードするための設定を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::Settings"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetOffloadGlobalSetting : MSFT_NetSettingData
{
  string Caption;
  string Description;
  string InstanceID;
  string ElementName;
  uint8  ReceiveSideScaling;
  uint8  ReceiveSegmentCoalescing;
  uint8  Chimney;
  uint8  TaskOffload;
  uint8  NetworkDirect;
  uint8  PacketCoalescingFilter;
  uint8  NetworkDirectAcrossIPSubnets;
};
```

### メンバーズ

**MSFT\_NetOffloadGlobalSetting** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetOffloadGlobalSetting** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの短いテキスト説明が含まれています。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **チムニー**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

TCP チムニー オフロードを有効にするかどうか。 TCP チムニー オフロードの詳細については、TCP チムニー オフロード を参照してください。

| 価値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | TCP のチムニー オフロードがオフになっています。 |
| - **有効**<br>- 1 | TCP のチムニー オフロードがオンになっています。 |
| - **自動**<br>- 2 |  |
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのテキストの説明を提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**必須**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)

このインスタンスのわかりやすい名前。 さらに、わかりやすい名前は、検索またはクエリのインデックス プロパティとして使用できます。 (注: 名前は名前空間内で一意である必要はありません)。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-settingdata)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

含まれる名前空間のスコープ内で、このクラスのインスタンスを一意かつ不透明に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* には、**InstanceID**を定義するビジネス エンティティが所有する、著作権、商標、またはその他の一意の名前を含めるか、認識されたグローバル機関によって割り当てられた登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが、*OrgID* と*LocalID*の間にある必要があります。 そのため、 *OrgID* にはコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、さまざまな基になる実際の要素を識別するために再利用しないでください。
>
> 上記のパターンを使用しない場合、定義エンティティは、結果として得られる **InstanceID** がこの名前空間に対してこのプロバイダーまたは他のプロバイダーによって生成された **InstanceID**で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF) 定義インスタンスの場合、パターンは、*OrgID* CIM に設定して使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-settingdata)から継承されます。
- **NetworkDirect**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

NetworkDirect を有効にするかどうかを指定します。

| 価値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | NetworkDirect がオフになっています。 |
| - **有効**<br>- 1 | NetworkDirect がオンになっています。 |
- **NetworkDirectAcrossIPSubnets**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

ローカル IP サブネットの外部で NetworkDirect 接続を許可するかどうかを指定します。

| 価値 | 意味 |
| --- | --- |
| - ブロック **の**<br>- 0 | ローカル IP サブネット外の NetworkDirect 接続は許可されません。 |
| - 許可<br>- 1 | ローカル IP サブネットの外部にある NetworkDirect 接続が許可されます。 |
- PacketCoalescingFilter **の**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

パケット結合フィルターを有効にするかどうか。 パケット結合の詳細については、「NDIS パケット結合 を参照してください。

| 価値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | パケット結合フィルターがオフになっています。 |
| - **有効**<br>- 1 | パケット結合フィルターがオンになっています。 |
- ReceiveSegmentCoalescing **の**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

受信セグメント結合 (RSC) を有効にするかどうか。 RSC の詳細については、「[Receive Segment Coalescing](https://msdn.microsoft.com/library/windows/hardware/jj853324)」を参照してください。

| 価値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | RSC がオフになっています。 |
| - **有効**<br>- 1 | RSC がオンになっています。 |
- ReceiveSideScaling **の**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

受信側のスケーリング (RSS) を有効にするかどうかを指定します。 RSS の詳細については、「[Receive Side Scaling](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/receive-side-scaling-version-2-rssv2-)」を参照してください。

| 価値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | RSS がオフになっています。 |
| - **有効**<br>- 1 | RSS が有効になっています。 |
- **TaskOffload**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

TCP/IP タスク オフロードを有効にするかどうか。 TCP/IP タスク オフロードの詳細については、「[TCP/IP タスク オフロード](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/task-offload)」を参照してください。

| 価値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | TCP/IP タスク オフロードがオフになっています。 |
| - **有効**<br>- 1 | TCP/IP タスク オフロードがオンになっています。 |

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netprefixpolicy"} -->
## MSFT\_NetPrefixPolicy クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netprefixpolicy
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: Microsoft TCP/IP WMI v2 プロバイダーのプレフィックス ポリシーを表します。

Microsoft TCP/IP WMI v2 プロバイダーのプレフィックス ポリシーを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::CoreElements"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetPrefixPolicy : CIM_ManagedElement
{
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
  string Prefix;
  uint32 Precedence;
  uint32 Label;
  uint8  Store;
};
```

### メンバーズ

**MSFT\_NetPrefixPolicy** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetPrefixPolicy** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| [**の作成**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/create-msft-netprefixpolicy) | プレフィックス ポリシーを作成します。 |

#### プロパティ

**MSFT\_NetPrefixPolicy** クラスには、次のプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの短いテキスト説明が含まれています。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのテキストの説明を提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

含まれる名前空間のスコープ内で、このクラスのインスタンスを一意かつ不透明に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* には、**InstanceID**を定義するビジネス エンティティが所有する、著作権、商標、またはその他の一意の名前を含めるか、認識されたグローバル機関によって割り当てられた登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが、*OrgID* と*LocalID*の間にある必要があります。 そのため、 *OrgID* にはコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、さまざまな基になる実際の要素を識別するために再利用しないでください。
>
> 上記のパターンを使用しない場合、定義エンティティは、結果として得られる **InstanceID** がこの名前空間に対してこのプロバイダーまたは他のプロバイダーによって生成された **InstanceID**で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF) 定義インスタンスの場合、パターンは、*OrgID* CIM に設定して使用する必要があります。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **ラベル**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

宛先アドレス プレフィックスで使用するために特定の送信元アドレス プレフィックスを優先するポリシーを許可するラベル値。
- **優先順位**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

ポリシー テーブル内の優先順位の値。宛先アドレスの並べ替えに使用されます。
- **プレフィックス**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

ポリシーのプレフィックス。
- **ストアの**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用
- 修飾子: キー

変更が永続的か、または次回コンピューターが起動するまで続くかどうか。

| 価値 | 意味 |
| --- | --- |
| - 永続的な **の**<br>- 0 | 変更は永続的です。 |
| - アクティブな **の**<br>- 1 | この変更は、次回コンピューターが起動するまでのみ続きます。 |

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netroute"} -->
## MSFT\_NetRoute クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netroute
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: TCP/IP (インターネット プロトコル スイート) WMIv2 プロバイダーの IP ルートを表します。

TCP/IP (インターネット プロトコル スイート) WMIv2 プロバイダーの IP ルートを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Network::Routes"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetRoute : CIM_NextHopRoute
{
  string   Caption;
  string   Description;
  string   ElementName;
  string   InstanceID;
  string   DestinationAddress;
  uint16   AdminDistance;
  uint16   RouteMetric;
  boolean  IsStatic;
  uint16   TypeOfRoute = 3;
  string   DestinationPrefix;
  uint32   InterfaceIndex;
  string   InterfaceAlias;
  string   NextHop;
  uint8    Publish;
  datetime ValidLifetime;
  datetime PreferredLifetime;
  uint8    Store;
  uint16   AddressFamily;
  uint16   Protocol;
};
```

### メンバーズ

**MSFT\_NetRoute** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetRoute** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| [**の作成**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/create-msft-netroute) | IP ルートを作成します。 |
| [**検索**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/find-msft-netroute) | 指定したリモート アドレスへの IP ルートを取得します。 |

#### プロパティ

**MSFT\_NetRoute** クラスには、これらのプロパティがあります。

- **AddressFamily**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ルートで IPv4 アドレス ファミリと IPv6 アドレス ファミリのどちらを使用するかを示す値を取得します。 このプロパティは、次のいずれかの値を取得します。

- **IPv4** (2)
- **IPv6** (23)
- **AdminDistance**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

システムまたはルーティング サービスによって指定された既定の距離をオーバーライドする、このルートの特定の管理距離。

このプロパティは、[**CIM\_NextHopRoute**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-nexthoproute)から継承されます。
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの短いテキスト説明が含まれています。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのテキストの説明を提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- DestinationAddress **を** する
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

到達する宛先として機能するアドレス。

このプロパティは、[**CIM\_NextHopRoute**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-nexthoproute)から継承されます。
- DestinationPrefix **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ルートの宛先プレフィックスを取得します。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

含まれる名前空間のスコープ内で、このクラスのインスタンスを一意かつ不透明に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* には、**InstanceID**を定義するビジネス エンティティが所有する、著作権、商標、またはその他の一意の名前を含めるか、認識されたグローバル機関によって割り当てられた登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが、*OrgID* と*LocalID*の間にある必要があります。 そのため、*OrgID* にコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、さまざまな基になる実際の要素を識別するために再利用しないでください。
>
> 上記のパターンを使用しない場合、定義エンティティは、結果として得られる **InstanceID** がこの名前空間に対してこのプロバイダーまたは他のプロバイダーによって生成された **InstanceID**で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF) 定義インスタンスの場合、パターンは、*OrgID* CIM に設定して使用する必要があります。

このプロパティは、[**CIM\_NextHopRoute**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-nexthoproute)から継承されます。
- **InterfaceAlias**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ルートのインターフェイス エイリアスを取得します。
- **InterfaceIndex**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ルートのインターフェイス インデックスを取得します。
- IsStatic **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

**TRUE** はこれが静的ルートであることを示し、FALSE  は動的に学習されたルートを示します。

このプロパティは、[**CIM\_NextHopRoute**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-nexthoproute)から継承されます。
- NextHop **を** する
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ルートの次ホップのアドレスを取得します。
- **PreferredLifetime**
    - - データ型: datetime
- アクセスの種類: 読み取り/書き込み

ルートの有効期間の優先終了時刻を取得および設定します。 このプロパティの既定値は無限です。
- **プロトコル**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ルートの学習元のプロトコル。

| 価値 | 意味 |
| --- | --- |
| - **その他の**<br>- 1 | その他のプロトコル |
| - **ローカル**<br>- 2 | ローカル ルーティング |
| - **NetMgmt**<br>- 3 | ネットワーク管理静的ルーティング プロトコル (NETMGMT) |
| - Icmp **を** する<br>- 4 | インターネット制御メッセージ プロトコル (ICMP) |
| - **Egp**<br>- 5 | 外部ゲートウェイ プロトコル (EGP) |
| - Ggp **を** する<br>- 6 | ゲートウェイ間プロトコル (GGP) |
| - **Hello**<br>- 7 | Hellospeak プロトコル (HELLO) |
| - **Rip**<br>- 8 | ルーティング情報プロトコル (RIP) |
| - isIs **の**<br>- 9 | 中間システムから中間システム (IS-IS) |
| - **EsIs**<br>- 10 | エンド システムから中間システム (ES-IS) |
| - Igrp **を** する<br>- 11 | 内部ゲートウェイ ルーティング プロトコル (IGRP) |
| - Bbn **を** する<br>- 12 | BBN プロトコル |
| - **Ospf**<br>- 13 | 最短パスを最初に開く (OSPF) |
| - bgp **の**<br>- 14 | ボーダー ゲートウェイ プロトコル (BGP) |
| - Idpr **の**<br>- 15 | ドメイン間ルーティング プロトコル (IDPR) |
| - **Eigrp**<br>- 16 | 拡張内部ゲートウェイ ルーティング プロトコル (EIGRP) |
| - Dvmrp **を** する<br>- 17 | 距離ベクトル マルチキャスト ルーティング プロトコル (DVMRP) |
| - **Rpl**<br>- 18 | Low-Power および損失ネットワークのルーティング プロトコル (RPL) |
| - dhcp **の**<br>- 19 | 動的ホスト構成プロトコル (DHCP) |
- **発行**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

ルートをアドバタイズする方法を示す値を取得および設定します。 このプロパティの既定値は 0 です。

| 価値 | 意味 |
| --- | --- |
| - なし<br>- 0 | ルートをアドバタイズしないでください。 |
| - **年齢**<br>- 1 | 特定の間隔でルートをアドバタイズします。 |
| - **はい**<br>- 2 | ルートを無期限にアドバタイズします。 |
- **RouteMetric**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

同じ宛先に到達する他のルートと比較して、このルートの基本設定に関する数値を示します。

このプロパティは、[**CIM\_NextHopRoute**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-nexthoproute)から継承されます。
- **ストアの**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

再起動後にルートの状態が保持されるかどうかを示す値を取得します。 このプロパティには、次のいずれかの値を含めることができます。

| 価値 | 意味 |
| --- | --- |
| - 永続的な **の**<br>- 0 | ルートの状態は、再起動後も保持されます。 |
| - アクティブな **の**<br>- 1 | ルートの状態は、再起動後も保持されません。 |
- TypeOfRoute **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ルートの種類を示します。

このプロパティは、[**CIM\_NextHopRoute**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-nexthoproute)から継承されます。

- **管理者定義のルート** (2)
- 計算されたルート**の ** (3)
- **実績ルート** (4)
- ValidLifetime **を** する
    - - データ型: datetime
- アクセスの種類: 読み取り/書き込み

ルートの有効期間の有効な終了時刻を取得および設定します。 このプロパティの既定値は無限です。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netsettingdata-nettcpip"} -->
## MSFT\_NetSettingData クラス (NetTCPIP) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netsettingdata-nettcpip
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT\_NetCompartment や MSFT\_NetOffloadGlobalSetting など、ネットワーク設定へのアクセスを提供するクラスの基底クラスとして機能します。

[**MSFT\_NetCompartment**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netcompartment) や [**MSFT\_NetOffloadGlobalSetting**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netoffloadglobalsetting)など、ネットワーク設定へのアクセスを提供するクラスの基底クラスとして機能します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetSettingData : CIM_SettingData
{
  string Caption;
  string Description;
  string InstanceID;
  string ElementName;
};
```

### メンバーズ

**MSFT\_NetSettingData** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetSettingData** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの短いテキスト説明が含まれています。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのテキストの説明を提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**必須**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)

このインスタンスのわかりやすい名前。 さらに、わかりやすい名前は、検索またはクエリのインデックス プロパティとして使用できます。 (注: 名前は名前空間内で一意である必要はありません)。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-settingdata)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

含まれる名前空間のスコープ内で、このクラスのインスタンスを一意かつ不透明に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* には、**InstanceID**を定義するビジネス エンティティが所有する、著作権、商標、またはその他の一意の名前を含めるか、認識されたグローバル機関によって割り当てられた登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが、*OrgID* と*LocalID*の間にある必要があります。 そのため、 *OrgID* にはコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、さまざまな基になる実際の要素を識別するために再利用しないでください。
>
> 上記のパターンを使用しない場合、定義エンティティは、結果として得られる **InstanceID** がこの名前空間に対してこのプロバイダーまたは他のプロバイダーによって生成された **InstanceID**で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF) 定義インスタンスの場合、パターンは、*OrgID* CIM に設定して使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-settingdata)から継承されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-nettcpconnection"} -->
## MSFT\_NetTCPConnection クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettcpconnection
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: Microsoft TCP/IP WMI v2 プロバイダーの TCP 接続を表します。

Microsoft TCP/IP WMI v2 プロバイダーの TCP 接続を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Network::Pipes"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetTCPConnection : MSFT_NetTransportConnection
{
  string   Caption;
  string   Description;
  string   ElementName;
  datetime InstallDate;
  string   Name;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   OtherEnabledState;
  uint16   EnabledDefault = 2;
  datetime TimeOfLastStateChange;
  uint16   TransitioningToState = 12;
  uint16   AvailableRequestedStates[];
  string   InstanceID;
  uint16   EnabledState;
  uint16   RequestedState = 5;
  uint16   Directionality;
  uint16   AggregationBehavior;
  string   LocalAddress;
  uint16   LocalPort;
  string   RemoteAddress;
  uint16   RemotePort;
  uint8    State;
  uint8    AppliedSetting;
  uint32   OwningProcess;
  datetime CreationTime;
  uint8    OffloadState;
};
```

### メンバーズ

**MSFT\_NetTCPConnection** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetTCPConnection** クラスには、次のメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| RequestStateChange[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettcpconnection-requeststatechange) | *RequestedState* パラメーターで指定された値に要素の状態を変更することを要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、ジョブ 出力パラメーターでその参照が返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。 |

#### プロパティ

**MSFT\_NetTCPConnection** クラスには、これらのプロパティがあります。

- **AggregationBehavior**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

パイプが下位レベルのパイプで構成されているかどうかを示します。その場合、これらの下位レベルのパイプを (並列または順番に) 集計する方法を示します。 組み合わされる NetworkPipe の特定のインスタンスについては、NetworkPipeComposition アソシエーションを使用して説明します。

このプロパティは、[**CIM\_NetworkPipe**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe)から継承されます。

- **不明な** (0)
- **Lower-Level コンポジション** (2)
- **並列結合** (3)
- シーケンス**で結合された ** (4)
- AppliedSetting **の**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

この TCP 接続に適用される設定の名前。 これらの設定の詳細については、[**MSFT\_NetTCPSetting**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettcpsetting)を参照してください。

- **インターネット** (0)
- **データセンター** (1)
- **互換性** (2)
- **InternetCustom** (3)
- **DatacenterCustom** (4)
- AvailableRequestedStates **の**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange", "CIM\_EnabledLogicalElementCapabilities.RequestedStatesSupported")

AvailableRequestedStates は、状態変更を開始するために使用される、RequestStateChange メソッドの RequestedState パラメーターに使用できる値を示します。 一覧表示される値は、選択した値がCIM\_EnabledLogicalElementの現在の状態の関数であるCIM\_EnabledLogicalElementCapabilitiesの関連付けられたインスタンスの RequestedStatesSupported プロパティに含まれる値のサブセットである必要があります。 実装が使用可能な値のセットを現在の状態の関数としてアドバタイズできる場合、このプロパティは null 以外になる可能性があります。 実装が現在の状態の関数として使用可能な値のセットを判断できない場合、このプロパティは null になります。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。

- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- オフライン**の ** (6)
- **テスト** (7)
- **遅延** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **DMTF 予約** (12 65535)
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの短いテキスト説明が含まれています。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

インストルメンテーションがこの要素と通信する機能を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしていないことを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値観 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 現在、インストルメンテーションで **CommunicationStatus** プロパティをレポートできないことを示します。 |
| - **利用できない**<br>- 1 | インストルメンテーションでこのプロパティを報告できるが、意図的にこの要素を報告しないことを示します。 |
| - **通信 OK**<br>- 2 | 要素との通信が確立されていることを示します。 |
| - 失われた通信 **を** する<br>- 3 | 要素が過去に接続されたが、現在到達不能であることを示します。 |
| - **連絡先なし**<br>- 4 | インストルメンテーションにこの要素の連絡先情報が含まれているが、通信できなかったことを示します。 |
| - **DMTF 予約済み**<br>- 5 32767 | 引っ込み思案。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 引っ込み思案。 |
- **CreationTime**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

TCP 接続の作成時刻。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのテキストの説明を提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

**PrimaryStatus** プロパティを補完する追加の状態の詳細を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしていないことを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値観 | 意味 |
| --- | --- |
| - **利用できない**<br>- 0 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - 追加情報のない<br>- 1 | **PrimaryStatus** が [OK] **に設定されている場合など、PrimaryStatus プロパティに詳細**追加する必要がないことを示します。 |
| - ストレス<br>- 2 | 要素が機能するが、注意が必要であることを示します。 オーバーロードと過熱は、**ストレス** 状態の例です。 |
| - 予測エラー **の**<br>- 3 | 要素が名目上機能するが、近い将来に故障を予測することを示します。 |
| - 回復不可能なエラー **を** する<br>- 4 | この要素が、人間の介入を必要とするエラー状態にあることを示します。 |
| - エラー **でのサポート エンティティの**<br>- 5 | この要素が依存する要素がエラーであることを示します。 この要素は OK  可能性がありますが、依存要素の状態のため機能できません。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。 |
| - **DMTF 予約済み**<br>- 6 32767 | 引っ込み思案。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 引っ込み思案。 |
- **方向の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

パイプの方向を示します。 一方向パイプの場合、ソースとシンクは関連付けのプロパティ (SourceOrSink) EndpointOfNetworkPipe によって示されます。

このプロパティは、[**CIM\_NetworkPipe**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe)から継承されます。

- **不明な** (0)
- **双方向** (2)
- **一方向** (3)
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- EnabledDefault **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み

要素の Enabled State に対する管理者の既定またはスタートアップ構成を示す列挙値。 既定では、要素は "Enabled" (値 = 2) です。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。

- **Enabled‭** (2)
- **無効** (3)
- **該当しない** (5)
- **有効だがオフライン** (6)
- **既定の** なし (7)
- **休止** (9)
- **DMTF 予約** (10 32767)
- **ベンダー予約** (32768 65535)
- EnabledState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.OtherEnabledState")

EnabledState は、要素の有効状態と無効状態を示す整数列挙型です。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

このプロパティは、[**CIM\_NetworkPipe**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 要素の状態が不明です。 |
| - **その他の**<br>- 1 | 要素は、ここに記載されているもの以外の状態です。 |
| - **有効**<br>- 2 | 要素は、コマンドを実行しているか、または実行している可能性があり、キューに登録されたコマンドを処理し、新しい要求をキューに入れます。 |
| - **無効**<br>- 3 | 要素はコマンドを実行せず、新しい要求を削除します。 |
| - **シャットダウン**<br>- 4 | 要素は Disabled 状態に移動中です。 |
| - **該当しない**<br>- 5 | この要素は、有効または無効をサポートしていません。 |
| - **有効になっているがオフライン**<br>- 6 | 要素はコマンドを完了している可能性があり、新しい要求は削除されます。 |
| - テスト **での**<br>- 7 | 要素がテスト状態です。 |
| - 遅延 **の**<br>- 8 | 要素はコマンドを完了している可能性がありますが、新しい要求をキューに入れます。 |
| - **休止**<br>- 9 | 要素は有効ですが、制限付きモードです。 |
| - **開始**<br>- 10 | 要素は、Enabled 状態に移動中です。 新しい要求がキューに入れられます。 |
| - **DMTF 予約済み**<br>- 11 32767 |  |
| - **ベンダー予約済み**<br>- 32768 65535 |  |
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもサブコンポーネントの正常性を表すわけではありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値観 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 現時点では、**HealthState** を報告できません。 |
| - **[OK]**<br>- 5 | 要素は完全に機能し、通常の操作パラメーター内で動作しており、エラーは発生しません。 |
| - **低下/警告**<br>- 10 | 要素は正常に動作しており、すべての機能が提供されます。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - **マイナー エラーの**<br>- 15 | すべての機能を利用できますが、一部の機能が低下する可能性があります。 |
| - **重大な障害**<br>- 20 | 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。 |
| - 重大な障害 **の**<br>- 二十五 | 要素は機能せず、回復できない可能性があります。 |
| - 回復不可能なエラー **の**<br>- 30 | 要素が完全に失敗し、復旧できません。 この要素によって提供されるすべての機能が失われました。 |
| - **DMTF 予約済み**<br>- 31 = *値* | DMTF は、将来、追加の **HealthStates** 値のために、連続体の未使用部分を予約しました。 |
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

オブジェクトがインストールされたタイミングを示します。 値がない場合、オブジェクトがインストールされていないことは示されません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

含まれる名前空間のスコープ内で、このクラスのインスタンスを一意かつ不透明に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* には、**InstanceID**を定義するビジネス エンティティが所有する、著作権、商標、またはその他の一意の名前を含めるか、認識されたグローバル機関によって割り当てられた登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが、*OrgID* と*LocalID*の間にある必要があります。 そのため、 *OrgID* にはコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、さまざまな基になる実際の要素を識別するために再利用しないでください。
>
> 上記のパターンを使用しない場合、定義エンティティは、結果として得られる **InstanceID** がこの名前空間に対してこのプロバイダーまたは他のプロバイダーによって生成された **InstanceID**で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF) 定義インスタンスの場合、パターンは、*OrgID* CIM に設定して使用する必要があります。

このプロパティは、[**CIM\_NetworkPipe**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe)から継承されます。
- **ローカル アドレス**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

トランスポート接続のローカル アドレス。

このプロパティは、[**MSFT\_NetTransportConnection**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettransportconnection)から継承されます。
- **ローカル ポート**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

トランスポート接続のローカル ポート。

このプロパティは、[**MSFT\_NetTransportConnection**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettransportconnection)から継承されます。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

ジョブのこのインスタンスのわかりやすい名前を示します。 さらに、わかりやすい名前を検索またはクエリのプロパティとして使用できます。

>
> [!ヒント]**Name** は、名前空間内で一意である必要はありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。
- **OffloadState**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

TCP 接続の接続オフロード状態。

- **InHost** (0)
- **オフロード** (1)
- **オフロード** (2)
- のアップロード (3)
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

要素の現在の操作条件を示します。 このプロパティは、要素の現在の状態の詳細を提供するために使用できます。 また、遷移状態を示すこともできます。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしていないことを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | この時点で、インストルメンテーションが **OperatingStatus** プロパティを報告できないことを示します。 |
| - **利用できない**<br>- 1 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **サービス**<br>- 2 | 要素が構成、維持、クリーニング、またはその他の方法で管理される処理中であることを示します。 |
| - **開始**<br>- 3 | 要素が初期化されていることを示します。 |
| - **停止**<br>- 4 | 要素が順序付けされた停止に持ち込まれていることを示します。 |
| - 停止した **の**<br>- 5 | 要素が意図的に停止されていることを示します。 |
| - 中止された **の**<br>- 6 | 要素が予期しない方法で停止したことを示します。 |
| - **休止中の**<br>- 7 | 要素が非アクティブまたは休止状態であることを示します。 |
| - **完了**<br>- 8 | 要素がその操作を完了したことを示します。 操作の成功または失敗を示すには、**PrimaryStatus** プロパティ値 **OK**、**エラー**、または **低下** を使用することをお勧めします。 |
| - の移行<br>- 9 | 要素がホスト要素間で移動されていることを示します。 |
| - **のエミグラッティング**<br>- 10 | 要素がホスト要素から移動中であることを示します。 |
| - **未加工の**<br>- 11 | 要素が新しいホスト要素に移動されていることを示します。 |
| - スナップショット **の**<br>- 12 | 要素のスナップショット コピーが作成されていることを示します。 |
| - **シャットダウン**<br>- 13 | 要素が突然停止していることを示します。 |
| - テスト **での**<br>- 14 | 要素がテスト関数を実行していることを示します。 |
| - **移行**<br>- 15 | 要素が状態間にあり、どちらの状態でも完全には使用できないことを示します。 使用可能な場合は、より具体的な遷移を示す別の値を使用します。 |
| - **サービス中**<br>- 16 | 要素がサービスおよび運用中であることを示します。 |
| - **DMTF 予約済み**<br>- 17 32767 | 引っ込み思案。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 引っ込み思案。 |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

要素の現在の状態のインジケーターが含まれています。 **OperationalStatus** の最初の値には、要素のプライマリ 状態が含まれている必要があります。

手記

OperationalStatus 、非推奨の **Status** プロパティが置き換えられます。 管理アプリケーションで既存の **Status** プロパティが広く使用されているため、Microsoftプロバイダーまたはインストルメンテーションでは、**Status** プロパティと **OperationalStatus** プロパティの両方を提供することを強くお勧めします。 インストルメント化すると、**Status** (単一値であるため) も要素のプライマリ状態を提供する必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値観 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | この時点で、実装 **OperationalStatus** について報告できないことを示します。 |
| - **その他の**<br>- 1 | 未定義の状態を示します。 |
| - **[OK]**<br>- 2 | エラーのない完全な機能を示します。 |
| - **低下した**<br>- 3 | 要素が動作していて、すべての機能が提供されていることを示します。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - ストレス<br>- 4 | 要素が機能しているが、注意が必要であることを示します。 オーバーロードと過熱は、**ストレス** 状態の例です。 |
| - 予測エラー **の**<br>- 5 | 要素が名目上機能しているが、近い将来に障害を予測していることを示します。 |
| - **エラー**<br>- 6 | エラーが発生したことを示します。 |
| - 回復不可能なエラー **を** する<br>- 7 | 回復不可能なエラーが発生しました。 |
| - **開始**<br>- 8 | ジョブが開始中です。 |
| - **停止**<br>- 9 | ジョブが停止しています。 |
| - 停止した **の**<br>- 10 | 要素は意図的に停止されました。 |
| - **サービス中**<br>- 11 | 要素が構成、維持、クリーンアップ、またはその他の方法で管理されていることを示します。 |
| - **連絡先なし**<br>- 12 | 監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。 |
| - 失われた通信 **を** する<br>- 13 | ジョブが存在することがわかっており、過去に正常に接続されたが、現在到達不能であることを示します。 |
| - 中止された **の**<br>- 14 | 予期しない方法でジョブが停止したことを示します。 ジョブの状態と構成を更新する必要がある場合があります。 |
| - **休止中の**<br>- 15 | ジョブが非アクティブであることを示します。 |
| - エラー **でのサポート エンティティの**<br>- 16 | このジョブが依存する要素がエラーであることを示します。 この要素は OK  可能性がありますが、依存要素の状態のため機能できません。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。 |
| - **完了**<br>- 十七 | ジョブがその操作を完了したことを示します。 この値は、**OK**、**Error**Error と組み合わせる必要があります。 または **低下した** を使用して、完全な操作 **完了した** **OK** (成功)、**エラー** で完了 (失敗)、または **低下した** で完了した (操作が完了したが、OK が完了しなかったか、エラーが報告されなかった) かをクライアントが確認できるようにします。 |
| - **電源モードの**<br>- 18 | "Power Mode" は、関連する PowerManagementService 関連付けに含まれる追加の電源モデル情報が要素にあることを示します。 |
| - **DMTF 予約済み**<br>- 19 32767 | DMTF は、将来、OperationalStatus *値* 追加するために範囲のこの部分を予約しました。 |
| - **ベンダー予約済み**<br>- 32768 65535 | Microsoftは、将来、*OperationalStatus* 値の未使用部分を予約しました。 |
- **OtherEnabledState**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**EnabledState** プロパティが 1 ("Other") に設定されている場合の要素の有効または無効の状態を表す文字列。 EnabledState **が 1 以外の値** 場合は、このプロパティを null に設定する必要があります。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。
- **OwningProcess**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

TCP 接続の所有プロセスの PID。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus", "CIM\_ManagedSystemElement.HealthState")

高レベルの状態値を示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

指定できる値は次のとおりです。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約** (4 32767)
- **ベンダー予約** (32768 = *値*)
- RemoteAddress **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

TCP 接続のリモート アドレス。
- **リモート ポート**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

TCP 接続のリモート ポート。
- RequestedState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

RequestedState は、要求されたメカニズムに関係なく、要素に対して最後に要求された状態または必要な状態を示す整数列挙型です。 要素の実際の状態は EnabledState で表されます。 このプロパティは、最後に要求された状態と現在の有効または無効な状態を比較するために提供されます。 EnabledState が 5 ("Not Applicable") に設定されている場合、このプロパティは意味を持たないことに注意してください。 RequestedState 列挙体の値の説明については、EnabledState プロパティの説明を参照してください。

このプロパティは、[**CIM\_NetworkPipe**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 要素に対して最後に要求された状態が不明です。 |
| - **有効**<br>- 2 |  |
| - **無効**<br>- 3 | は、コマンドや要求の処理を実行または受け入れないように、要素の即時無効化を要求します。 |
| - **シャットダウン**<br>- 4 | 既存の状態を完全に消去するために、Disabled 状態への順序の切り替えを要求します。また、電源の取り外しが必要になる場合があります。 |
| - **変更なし**<br>- 5 | 最後に要求された状態が "不明" (0) であることを示す代わりに非推奨になりました。 最後に要求された状態または目的の状態が不明な場合、RequestedState の値は "Unknown" (0) になりますが、値 "No Change" (5) が設定されている可能性があります。 |
| - オフライン **の**<br>- 6 | 要素は、Enabled に移行するように要求されましたが、オフライン EnabledState です。 |
| - **テスト**<br>- 7 |  |
| - 遅延 **の**<br>- 8 |  |
| - **休止**<br>- 9 |  |
| - **再起動**<br>- 10 | "シャットダウン" を実行した後、"有効" 状態に移行することを指します。 |
| - **リセット**<br>- 11 | Reset は、要素が最初に "Disabled" で、次に "Enabled" であることを示します。 |
| - **該当しない**<br>- 12 | EnabledLogicalElement では、最後の RequestedState の知識はサポートされていません。 |
| - **DMTF 予約済み**<br>- 13 32767 |  |
| - **ベンダー予約済み**<br>- 32768 65535 |  |
- **状態**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

TCP 接続の状態。

| 価値 | 意味 |
| --- | --- |
| - **終了済**<br>- 1 | 接続状態をまったく表しません。 |
| - **listen**<br>- 2 | 任意のリモート TCP とポートからの接続要求を待機しています。 |
| - **SynSent**<br>- 3 | 接続要求 (SYN パケット) を送信した後、一致する接続要求を待機しています。 |
| - **SynReceived**<br>- 4 | 接続要求 (SYN パケット) を受信して送信した後、接続要求の確認を待機しています。 |
| - **確立された**<br>- 5 | 開いている接続を表し、受信したデータをユーザーに配信できます。 これは、TCP 接続のデータ転送フェーズの通常の状態です。 |
| - **FinWait1**<br>- 6 | リモート TCP からの接続終了要求、または以前に送信された接続終了要求の受信確認を待機しています。 |
| - **FinWait2**<br>- 7 | リモート TCP からの接続終了要求を待機しています。 |
| - CloseWait **を** する<br>- 8 | ローカル ユーザーからの接続終了要求を待機しています。 |
| - **閉会**<br>- 9 | リモート TCP からの接続終了要求受信確認を待機しています。 |
| - LastAck **を** する<br>- 10 | 以前にリモート TCP に送信された接続終了要求の受信確認を待機しています。 |
| - TimeWait **を** する<br>- 11 | リモート TCP が接続終了要求の受信確認を受信したことを確認するのに十分な時間を待機しています。 |
| - DeleteTCB **の**<br>- 12 | 各 TCP エントリの情報を保持するために使用されるデータ構造である伝送制御ブロック (TCB) の削除を表します。 |
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨の**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、maxLen(10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

手記

このプロパティは非推奨となり、**OperationalStatus** プロパティに置き換えられます。 下位互換性のために **Status** プロパティを使用する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

指定できる値は次のとおりです。

- ("OK")
- ("Error")
- ("Degraded")
- ("不明")
- ("Pred Fail")
- ("Starting")
- ("Stopping")
- ("Service")
- ("負荷")
- ("NonRecover")
- ("No Contact")
- ("Lost Comm")
- ("Stopped")
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

**OperationalStatus** 配列内の対応する値の説明を示します。 たとえば、**OperationalStatus** プロパティの要素に **停止**値が含まれている場合、このプロパティ内の同じ配列インデックスにある要素に、オブジェクトが停止されている理由に関する説明が含まれている可能性があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。
- **TimeOfLastStateChange**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

要素の有効な状態が最後に変更された日時。 要素の状態が変更されておらず、このプロパティが設定されている場合は、0 間隔の値に設定する必要があります。 状態の変更が要求されたが、拒否された場合、またはまだ処理されていない場合は、プロパティを更新しないでください。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。
- **TransitioningToState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange", "CIM\_EnabledLogicalElement.RequestedState", "CIM\_EnabledLogicalElement.EnabledState")

TransitioningToState は、インスタンスが遷移しているターゲットの状態を示します。

値 5 "変更なし" は、移行が進行中でないことを示します。値 12 "Not Applicable" は、実装が進行中の移行を表していないことを示す必要があります。

5 または 12 以外の値は、要素が遷移中の状態を識別する必要があります。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。

- **不明な** (0)
- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- **変更なし** (5)
- オフライン**の ** (6)
- **テスト** (7)
- **遅延** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **該当しない** (12)
- **DMTF 予約** (13 65535)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-nettcpconnection-requeststatechange"} -->
## MSFT\_NetTCPConnection クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettcpconnection-requeststatechange
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 要素の状態を RequestedState パラメーターで指定された値に変更することを要求します。

*RequestedState* パラメーターで指定された値に要素の状態を変更することを要求します。 要求された状態の変更が行われると、要素の EnabledState と RequestedState は同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、ConcreteJob の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、ConcreteJob が作成され、その参照が出力パラメーター Job で返されます。 その他のリターン コードは、エラー状態を示します。

### 構文

```mof
uint32 RequestStateChange(
  [in]  uint16          RequestedState,
  [out] CIM_ConcreteJob Job,
  [in]  datetime        TimeoutPeriod
);
```

### パラメーター

- *RequestedState* [in]
    - 要素に対して要求された状態。 この情報は、RequestStateChange メソッドのリターン コードが 0 ('Completed with No Error')、3 ('Timeout')、または 4096 (0x1000) ('Job Started') の場合、インスタンスの RequestedState プロパティに配置されます。 *RequestedState* 値の詳細については、EnabledState プロパティと RequestedState プロパティの説明を参照してください。

- **有効** (2)
- **無効** (3)
- **シャットダウン** (4)
- オフライン**の ** (6)
- **テスト** (7)
- **遅延** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **DMTF 予約** (12 32767)
- **ベンダー予約** (32768 65535)
- *ジョブ* [出力]
    - ジョブへの参照を含む [**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) (タスクが完了した場合は null になる可能性があります)。
- *TimeoutPeriod* [in]
    - クライアントが新しい状態への移行にかかる最大時間を指定するタイムアウト期間。 間隔の形式は、この期間を指定するために使用する必要があります。 値 0 または null パラメーターは、クライアントに移行の時間要件がないことを示します。 このプロパティに 0 または null が含まれていない場合、実装がこのパラメーターをサポートしていない場合は、'Use Of Timeout Parameter Not Supported' のリターン コードを返す必要があります。

### 戻り値

- エラー **なしで完了した** (0)
- **サポートされていない** (1)
- **不明または未指定のエラー** (2)
- **タイムアウト期間内に完了できません** (3)
- **失敗した** (4)
- **無効なパラメーター** (5)
- 使用中の  (6)
- **DMTF 予約** (7 4095)
- **メソッド パラメーターのチェック - ジョブの開始** (4096)
- **無効な状態遷移** (4097)
- **タイムアウト パラメーターの使用はサポートされていません** (4098)
- **ビジー** (4099)
- **メソッド予約** (4100 32767)
- **ベンダー固有の** (32768 65535)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-nettcpsetting"} -->
## MSFT\_NetTCPSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettcpsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: Microsoft TCP/IP (インターネット プロトコル スイート) WMIv2 プロバイダーの TCP パラメーター設定を表します。

Microsoft TCP/IP (インターネット プロトコル スイート) WMIv2 プロバイダーの TCP パラメーター設定を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Policy"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetTCPSetting : CIM_PolicyAction
{
  string  InstanceID;
  string  Caption;
  string  Description;
  string  ElementName;
  string  CommonName;
  string  PolicyKeywords[];
  string  SystemCreationClassName;
  string  SystemName;
  string  PolicyRuleCreationClassName;
  string  PolicyRuleName;
  string  CreationClassName;
  string  PolicyActionName;
  boolean DoActionLogging;
  string  SettingName;
  uint32  MinRto;
  uint32  InitialCongestionWindow;
  uint8   CwndRestart;
  uint8   MemoryPressureProtection;
  uint8   CongestionProvider;
  uint8   AutoTuningLevelLocal;
  uint8   EcnCapability;
  uint8   Timestamps;
  uint32  InitialRto;
  uint8   ScalingHeuristics;
  uint16  DynamicPortRangeStartPort;
  uint16  DynamicPortRangeNumberOfPorts;
  uint8   AutoTuningLevelGroupPolicy;
  uint8   AutoTuningLevelEffective;
  uint32  DelayedAckTimeout;
  uint8   DelayedAckFrequency;
  uint8   AutomaticUseCustom;
  uint8   NonSackRttResiliency;
  uint8   ForceWS;
  uint8   MaxSynRetransmissions;
  uint16  AutoReusePortRangeStartPort;
  uint16  AutoReusePortRangeNumberOfPorts;
};
```

### メンバーズ

**MSFT\_NetTCPSetting** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetTCPSetting** クラスには、これらのプロパティがあります。

- AutomaticUseCustom **の**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

自動テンプレート設定でカスタム テンプレートと既定のテンプレートのどちらを指定するかを示す値を取得および設定します。 このプロパティには、次のいずれかの値を含めることができます。

| 価値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | 自動テンプレート設定では、既定のテンプレートを指定します。 |
| - **有効**<br>- 1 | 自動テンプレート設定では、カスタム テンプレートを指定します。 |
- AutoReusePortRangeNumberOfPorts **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み

自動再利用ポート範囲の **AutoReusePortRangeStartPort** プロパティから開始するポートの数。

\*\*Windows 8.1、Windows Server 2012 R2、Windows 8、Windows Server 2012: \*\*

このプロパティは、Windows 10およびWindows Server 2016前にはサポートされていません。
- AutoReusePortRangeStartPort **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み

1025 から 65535 までの自動再利用ポート番号を開始します。

\*\*Windows 8.1、Windows Server 2012 R2、Windows 8、Windows Server 2012: \*\*

このプロパティは、Windows 10およびWindows Server 2016前にはサポートされていません。
- AutoTuningLevelEffective **の**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

自動チューニング レベルがグループ ポリシーまたはローカル設定によって決定されるかどうかを示す値を取得します。

| 価値 | 意味 |
| --- | --- |
| - **ローカル**<br>- 0 | 自動チューニング レベルは、ローカル設定によって決まります。 |
| - **GroupPolicy**<br>- 1 | 自動チューニング レベルは、グループ ポリシーによって決まります。 |
- AutoTuningLevelGroupPolicy **の**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

グループ ポリシーの自動チューニング レベルを取得および設定します。 このパラメーターには、次のいずれかの値を含めることができます。

| 価値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | 自動チューニング レベルが無効になっています。 |
| - **高度に設定された**<br>- 1 | 自動チューニング レベルは高度に制限されています。 |
| - 制限付き **の**<br>- 2 | 自動チューニング レベルは制限されています。 |
| - **標準**<br>- 3 | 自動チューニング レベルは正常です。 |
| - **試験的**<br>- 4 | 自動チューニング レベルは試験段階です。 |
- AutoTuningLevelLocal **の**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

ローカルの自動チューニング レベルを取得および設定します。 このプロパティには、次のいずれかの値が含まれています。

| 価値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 |  |
| - **高度に設定された**<br>- 1 | 高度な制限 |
| - 制限付き **の**<br>- 2 |  |
| - **標準**<br>- 3 |  |
| - **試験的**<br>- 4 |  |
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの短いテキスト説明が含まれています。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **CommonName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このポリシー関連オブジェクトのわかりやすい名前。

このプロパティは、[**CIM\_Policy**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policy)から継承されます。
- **CongestionProvider**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

TCP 輻輳プロバイダーの設定を取得および設定します。 このプロパティには、次のいずれかの値が含まれています。

| 価値 | 意味 |
| --- | --- |
| - 既定の **を** する<br>- 0 |  |
| - CTCP **を** する<br>- 2 | 複合 TCP (CTCP) |
| - DCTCP **を** する<br>- 3 | Datacenter TCP (DCTCP) |
- **CreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

インスタンスの作成で使用されるクラスまたはサブクラスの名前を示します。 このクラスの他のキー プロパティと共に使用する場合、このプロパティを使用すると、このクラスとそのサブクラスのすべてのインスタンスを一意に識別できます。

このプロパティは、[**CIM\_PolicyAction**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policyaction)から継承されます。
- CwndRestart **を** する
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

混雑したウィンドウが再起動されるかどうかを示す値を取得および設定します。 このプロパティには、次のいずれかの値が含まれています。

| 価値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | 混雑したウィンドウは再起動されません。 |
| - **有効**<br>- 1 | 混雑したウィンドウが再起動されます。 |
- **DelayedAckFrequency**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

ACK タイマーを無視する未解決の受信確認 (ACK) の数を取得および設定します。 このパラメーター値の範囲は 1 から 255 です。
- DelayedAckTimeout **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

TCP 遅延 ACK タイムアウト (ミリ秒単位) を取得および設定します。 このプロパティには、10 ~ 600 の値を含めることができます。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのテキストの説明を提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- DoActionLogging **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アクションの実行時にログ メッセージが生成されます。

このプロパティは、[**CIM\_PolicyAction**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policyaction)から継承されます。
- **DynamicPortRangeNumberOfPorts**
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み

動的ポート範囲のポートの数を取得および設定します。
- DynamicPortRangeStartPort **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み

動的ポート範囲の開始ポートを取得および設定します。 プロパティには、1 ~ 65535 の値を含めることができます。
- **EcnCapability**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

明示的輻輳通知 (ECN) 機能を取得および設定します。 このプロパティには、次のいずれかの値が含まれています。

| 価値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | ECN は無効になっています。 |
| - **有効**<br>- 1 | ECN が有効になっています。 |
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- ForceWS **の**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

強制ウィンドウスケーリングが有効かどうかを示す値を取得および設定します。

**Windows 8 および Windows Server 2012:** このプロパティは、R2 をWindows 8.1してWindows Server 2012する前にサポートされていません。

| 価値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | 強制ウィンドウのスケーリングが無効になっています。 |
| - **有効**<br>- 1 | 強制ウィンドウのスケーリングが有効になっています。 |
- **InitialCongestionWindow**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

初期輻輳ウィンドウの最大セグメント サイズを取得および設定します。 プロパティ値の範囲は 2 ~ 64 です。
- InitialRto **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

再送信タイムアウトを取得して設定します (ミリ秒単位)。 このプロパティの既定値は 3000 です。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

含まれる名前空間のスコープ内で、このクラスのインスタンスを一意かつ不透明に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* には、**InstanceID**を定義するビジネス エンティティが所有する、著作権、商標、またはその他の一意の名前を含めるか、認識されたグローバル機関によって割り当てられた登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが、*OrgID* と*LocalID*の間にある必要があります。 そのため、 *OrgID* にはコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、さまざまな基になる実際の要素を識別するために再利用しないでください。
>
> 上記のパターンを使用しない場合、定義エンティティは、結果として得られる **InstanceID** がこの名前空間に対してこのプロバイダーまたは他のプロバイダーによって生成された **InstanceID**で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF) 定義インスタンスの場合、パターンは、*OrgID* CIM に設定して使用する必要があります。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- MaxSynRetransmissions **を** する
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

SYN パケットとの接続の再確立を試行する回数を取得および設定します。 このプロパティには、2 ~ 8 の範囲の値を含めることができます。

**Windows 8 および Windows Server 2012:** このプロパティは、R2 をWindows 8.1してWindows Server 2012する前にサポートされていません。
- **MemoryPressureProtection**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

メモリ圧力保護の設定を取得および設定します。 このプロパティには、次のいずれかの値が含まれています。

| 価値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | メモリ負荷保護を無効にします。 |
| - **有効**<br>- 1 | メモリ圧力保護を有効にします。 |
| - 既定の **を** する<br>- 2 | メモリ負荷保護の状態をシステムの既定値に復元します。 |
- MinRto **を** する
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

TCP 再送信タイムアウト (ミリ秒単位) を取得および設定します。 プロパティ値の範囲は 20 ミリ秒から 300 ミリ秒です。
- nonSackRttResiliency **を** する
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

選択的受信確認 (SACK) をサポートしていないクライアント Round-Trip 時間 (RTT) の回復性を有効にする値を取得および設定します。

**Windows 8 および Windows Server 2012:** このプロパティは、R2 をWindows 8.1してWindows Server 2012する前にサポートされていません。

| 価値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | SACK をサポートしていないクライアントの RTT 回復性を無効にします。 |
| - **有効**<br>- 1 | SACK をサポートしていないクライアントの RTT 回復性を有効にします。 |
- **PolicyActionName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

このポリシー アクションのわかりやすい名前。

このプロパティは、[**CIM\_PolicyAction**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policyaction)から継承されます。
- PolicyKeywords **の**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

ポリシー オブジェクトを特徴付け/分類するためのキーワードの配列。 キーワードは、次の 2 種類のいずれかです。

- これと他の MOF、または DMTF ホワイト ペーパーで定義されているキーワード。 これらのキーワードは、ベンダーに依存しない、インストールに依存しないポリシー オブジェクトの特徴付け方法を提供します。
- ポリシー オブジェクトを特徴付けするためのインストールに依存するキーワード。 たとえば、"エンジニアリング"、"課金"、"2000 年 12 月のレビュー" などがあります。

この MOF では、**UNKNOWN**、**CONFIGURATION**、**USAGE**、**SECURITY**、**SERVICE**、**MOTIVATIONAL**、**INSTALLATION**、**EVENT**を定義します。 これらの概念はわかりやすいものであり、SLA/ポリシーホワイト ペーパーで詳しく説明されています。 1 つの追加キーワードとして、**POLICY**が定義されています。 このキーワードの役割は、一部の実装では、他の方法では識別できない可能性があるポリシー関連のインスタンスを識別することです。 POLICY  キーワードは、上記で指定した他のキーワードと相互に排他的ではありません。

このプロパティは、[**CIM\_Policy**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policy)から継承されます。
- **PolicyRuleCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

ルール固有のポリシー アクションの場合、このアクションが関連付けられているポリシー ルール オブジェクトの **CreationClassName**。 再利用可能なポリシー アクションの場合は、特別な値 'NO RULE' を使用して、このアクションが再利用可能であり、1 つのポリシー ルールに関連付けられていないことを示す必要があります。

このプロパティは、[**CIM\_PolicyAction**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policyaction)から継承されます。
- **PolicyRuleName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

ルール固有のポリシー アクションの場合、このアクションが関連付けられているポリシー ルール オブジェクトの名前。 再利用可能なポリシー アクションの場合は、特別な値 'NO RULE' を使用して、このアクションが再利用可能であり、1 つのポリシー ルールに関連付けられていないことを示す必要があります。

このプロパティは、[**CIM\_PolicyAction**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policyaction)から継承されます。
- **ScalingHeuristics**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

ウィンドウスケーリングヒューリスティックが有効かどうかを示す値を取得および設定します。

| 価値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | ウィンドウのスケーリングヒューリスティックが無効になっています。 |
| - **有効**<br>- 1 | ウィンドウスケーリングヒューリスティックが有効になっています。 |
- **SettingName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

設定の名前を取得します。 このプロパティには、次のいずれかの値が含まれています。

- DatacenterCustom
- InternetCustom
- データセンター
- Compat
- インターネット
- 自動
- **SystemCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

このポリシー アクションが定義されているスコープ内の System オブジェクトの作成で使用されるクラスまたはサブクラスの名前。

このプロパティは、ポリシー アクションのこのインスタンスが存在するスコープ内の System オブジェクトを識別するのに役立ちます。 ルール固有のポリシー アクションの場合、これはポリシー ルールが定義されているコンテキストのシステムです。 再利用可能なポリシー アクションの場合、これは、アクションを保持する PolicyRepository (System のサブクラス) のインスタンスです。

このプロパティと SystemName 類似プロパティは、System クラスのインスタンスから伝達されたキーを表していません。 代わりに、このクラスのコンテキストで定義されているプロパティです。このプロパティは、ポリシー アクション InPolicyRepository 関連付けを介して直接、または PolicyActionInPolicyRule 集計を介して間接的に、このポリシー アクションが関連付けられている System のインスタンスの値を繰り返します。

このプロパティは、[**CIM\_PolicyAction**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policyaction)から継承されます。
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

このポリシー アクションのスコープが定義されている System オブジェクトの名前。

このプロパティは、ポリシー アクションのこのインスタンスが存在するスコープ内の System オブジェクトの識別を完了します。 ルール固有のポリシー アクションの場合、これはポリシー ルールが定義されているコンテキストのシステムです。 再利用可能なポリシー アクションの場合、これは、アクションを保持する PolicyRepository (System のサブクラス) のインスタンスです。

このプロパティは、[**CIM\_PolicyAction**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policyaction)から継承されます。
- **タイムスタンプ**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み

RFC タイムスタンプ設定を取得および設定します。 このプロパティには、次のいずれかの値が含まれています。

| 価値 | 意味 |
| --- | --- |
| - **無効**<br>- 0 | TCP タイムスタンプを無効にします。 |
| - **有効**<br>- 1 | 送信接続で TCP タイムスタンプを有効にし、受信接続で TCP タイムスタンプを使用できるようにします。 |
| - **許可**<br>- 2 | 受信接続が TCP タイムスタンプのネゴシエートを試みる場合は、TCP タイムスタンプを有効にします。 |

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-nettransportconnection"} -->
## MSFT\_NetTransportConnection クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettransportconnection
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MICROSOFT TCP/IP WMI v2 プロバイダーのトランスポート接続を表します。

MICROSOFT TCP/IP WMI v2 プロバイダーのトランスポート接続を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Network::Pipes"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetTransportConnection : CIM_NetworkPipe
{
  string   Caption;
  string   Description;
  string   ElementName;
  datetime InstallDate;
  string   Name;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   OtherEnabledState;
  uint16   EnabledDefault = 2;
  datetime TimeOfLastStateChange;
  uint16   TransitioningToState = 12;
  uint16   AvailableRequestedStates[];
  string   InstanceID;
  uint16   EnabledState;
  uint16   RequestedState = 5;
  uint16   Directionality;
  uint16   AggregationBehavior;
  string   LocalAddress;
  uint16   LocalPort;
};
```

### メンバーズ

**MSFT\_NetTransportConnection** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetTransportConnection** クラスには、次のメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| RequestStateChange[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettransportconnection-requeststatechange) | *RequestedState* パラメーターで指定された値に要素の状態を変更することを要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、ジョブ 出力パラメーターでその参照が返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。 |

#### プロパティ

**MSFT\_NetTransportConnection** クラスには、これらのプロパティがあります。

- **AggregationBehavior**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

パイプが下位レベルのパイプで構成されているかどうかを示します。その場合、これらの下位レベルのパイプを (並列または順番に) 集計する方法を示します。 組み合わされる NetworkPipe の特定のインスタンスについては、NetworkPipeComposition アソシエーションを使用して説明します。

このプロパティは、[**CIM\_NetworkPipe**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe)から継承されます。

- **不明な** (0)
- **Lower-Level コンポジション** (2)
- **並列結合** (3)
- シーケンス**で結合された ** (4)
- AvailableRequestedStates **の**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange", "CIM\_EnabledLogicalElementCapabilities.RequestedStatesSupported")

AvailableRequestedStates は、状態変更を開始するために使用される、RequestStateChange メソッドの RequestedState パラメーターに使用できる値を示します。 一覧表示される値は、選択した値がCIM\_EnabledLogicalElementの現在の状態の関数であるCIM\_EnabledLogicalElementCapabilitiesの関連付けられたインスタンスの RequestedStatesSupported プロパティに含まれる値のサブセットである必要があります。 実装が使用可能な値のセットを現在の状態の関数としてアドバタイズできる場合、このプロパティは null 以外になる可能性があります。 実装が現在の状態の関数として使用可能な値のセットを判断できない場合、このプロパティは null になります。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。

- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- オフライン**の ** (6)
- **テスト** (7)
- **遅延** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **DMTF 予約** (12 65535)
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの短いテキスト説明が含まれています。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

インストルメンテーションがこの要素と通信する機能を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしていないことを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値観 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 現在、インストルメンテーションで **CommunicationStatus** プロパティをレポートできないことを示します。 |
| - **利用できない**<br>- 1 | インストルメンテーションでこのプロパティを報告できるが、意図的にこの要素を報告しないことを示します。 |
| - **通信 OK**<br>- 2 | 要素との通信が確立されていることを示します。 |
| - 失われた通信 **を** する<br>- 3 | 要素が過去に接続されたが、現在到達不能であることを示します。 |
| - **連絡先なし**<br>- 4 | インストルメンテーションにこの要素の連絡先情報が含まれているが、通信できなかったことを示します。 |
| - **DMTF 予約済み**<br>- 5 32767 | 引っ込み思案。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 引っ込み思案。 |
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのテキストの説明を提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

**PrimaryStatus** プロパティを補完する追加の状態の詳細を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしていないことを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値観 | 意味 |
| --- | --- |
| - **利用できない**<br>- 0 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - 追加情報のない<br>- 1 | **PrimaryStatus** が [OK] **に設定されている場合など、PrimaryStatus プロパティに詳細**追加する必要がないことを示します。 |
| - ストレス<br>- 2 | 要素が機能するが、注意が必要であることを示します。 オーバーロードと過熱は、**ストレス** 状態の例です。 |
| - 予測エラー **の**<br>- 3 | 要素が名目上機能するが、近い将来に故障を予測することを示します。 |
| - 回復不可能なエラー **を** する<br>- 4 | この要素が、人間の介入を必要とするエラー状態にあることを示します。 |
| - エラー **でのサポート エンティティの**<br>- 5 | この要素が依存する要素がエラーであることを示します。 この要素は OK  可能性がありますが、依存要素の状態のため機能できません。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。 |
| - **DMTF 予約済み**<br>- 6 32767 | 引っ込み思案。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 引っ込み思案。 |
- **方向の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

パイプの方向を示します。 一方向パイプの場合、ソースとシンクは関連付けのプロパティ (SourceOrSink) EndpointOfNetworkPipe によって示されます。

このプロパティは、[**CIM\_NetworkPipe**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe)から継承されます。

- **不明な** (0)
- **双方向** (2)
- **一方向** (3)
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- EnabledDefault **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み

要素の Enabled State に対する管理者の既定またはスタートアップ構成を示す列挙値。 既定では、要素は "Enabled" (値 = 2) です。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。

- **Enabled‭** (2)
- **無効** (3)
- **該当しない** (5)
- **有効だがオフライン** (6)
- **既定の** なし (7)
- **休止** (9)
- **DMTF 予約** (10 32767)
- **ベンダー予約** (32768 65535)
- EnabledState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.OtherEnabledState")

EnabledState は、要素の有効状態と無効状態を示す整数列挙型です。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

このプロパティは、[**CIM\_NetworkPipe**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 要素の状態が不明です。 |
| - **その他の**<br>- 1 | 要素は、ここに記載されているもの以外の状態です。 |
| - **有効**<br>- 2 | 要素は、コマンドを実行しているか、または実行している可能性があり、キューに登録されたコマンドを処理し、新しい要求をキューに入れます。 |
| - **無効**<br>- 3 | 要素はコマンドを実行せず、新しい要求を削除します。 |
| - **シャットダウン**<br>- 4 | 要素は Disabled 状態に移動中です。 |
| - **該当しない**<br>- 5 | この要素は、有効または無効をサポートしていません。 |
| - **有効になっているがオフライン**<br>- 6 | 要素はコマンドを完了している可能性があり、新しい要求は削除されます。 |
| - テスト **での**<br>- 7 | 要素がテスト状態です。 |
| - 遅延 **の**<br>- 8 | 要素はコマンドを完了している可能性がありますが、新しい要求をキューに入れます。 |
| - **休止**<br>- 9 | 要素は有効ですが、制限付きモードです。 |
| - **開始**<br>- 10 | 要素は、Enabled 状態に移動中です。 新しい要求がキューに入れられます。 |
| - **DMTF 予約済み**<br>- 11 32767 |  |
| - **ベンダー予約済み**<br>- 32768 65535 |  |
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもサブコンポーネントの正常性を表すわけではありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値観 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 現時点では、**HealthState** を報告できません。 |
| - **[OK]**<br>- 5 | 要素は完全に機能し、通常の操作パラメーター内で動作しており、エラーは発生しません。 |
| - **低下/警告**<br>- 10 | 要素は正常に動作しており、すべての機能が提供されます。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - **マイナー エラーの**<br>- 15 | すべての機能を利用できますが、一部の機能が低下する可能性があります。 |
| - **重大な障害**<br>- 20 | 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。 |
| - 重大な障害 **の**<br>- 二十五 | 要素は機能せず、回復できない可能性があります。 |
| - 回復不可能なエラー **の**<br>- 30 | 要素が完全に失敗し、復旧できません。 この要素によって提供されるすべての機能が失われました。 |
| - **DMTF 予約済み**<br>- 31 = *値* | DMTF は、将来、追加の **HealthStates** 値のために、連続体の未使用部分を予約しました。 |
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

オブジェクトがインストールされたタイミングを示します。 値がない場合、オブジェクトがインストールされていないことは示されません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

含まれる名前空間のスコープ内で、このクラスのインスタンスを一意かつ不透明に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* には、**InstanceID**を定義するビジネス エンティティが所有する、著作権、商標、またはその他の一意の名前を含めるか、認識されたグローバル機関によって割り当てられた登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが、*OrgID* と*LocalID*の間にある必要があります。 そのため、 *OrgID* にはコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、さまざまな基になる実際の要素を識別するために再利用しないでください。
>
> 上記のパターンを使用しない場合、定義エンティティは、結果として得られる **InstanceID** がこの名前空間に対してこのプロバイダーまたは他のプロバイダーによって生成された **InstanceID**で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF) 定義インスタンスの場合、パターンは、*OrgID* CIM に設定して使用する必要があります。

このプロパティは、[**CIM\_NetworkPipe**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe)から継承されます。
- **ローカル アドレス**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

トランスポート接続のローカル アドレス。
- **ローカル ポート**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

トランスポート接続のローカル ポート。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

ジョブのこのインスタンスのわかりやすい名前を示します。 さらに、わかりやすい名前を検索またはクエリのプロパティとして使用できます。

>
> [!ヒント]**Name** は、名前空間内で一意である必要はありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

要素の現在の操作条件を示します。 このプロパティは、要素の現在の状態の詳細を提供するために使用できます。 また、遷移状態を示すこともできます。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしていないことを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | この時点で、インストルメンテーションが **OperatingStatus** プロパティを報告できないことを示します。 |
| - **利用できない**<br>- 1 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **サービス**<br>- 2 | 要素が構成、維持、クリーニング、またはその他の方法で管理される処理中であることを示します。 |
| - **開始**<br>- 3 | 要素が初期化されていることを示します。 |
| - **停止**<br>- 4 | 要素が順序付けされた停止に持ち込まれていることを示します。 |
| - 停止した **の**<br>- 5 | 要素が意図的に停止されていることを示します。 |
| - 中止された **の**<br>- 6 | 要素が予期しない方法で停止したことを示します。 |
| - **休止中の**<br>- 7 | 要素が非アクティブまたは休止状態であることを示します。 |
| - **完了**<br>- 8 | 要素がその操作を完了したことを示します。 操作の成功または失敗を示すには、**PrimaryStatus** プロパティ値 **OK**、**エラー**、または **低下** を使用することをお勧めします。 |
| - の移行<br>- 9 | 要素がホスト要素間で移動されていることを示します。 |
| - **のエミグラッティング**<br>- 10 | 要素がホスト要素から移動中であることを示します。 |
| - **未加工の**<br>- 11 | 要素が新しいホスト要素に移動されていることを示します。 |
| - スナップショット **の**<br>- 12 | 要素のスナップショット コピーが作成されていることを示します。 |
| - **シャットダウン**<br>- 13 | 要素が突然停止していることを示します。 |
| - テスト **での**<br>- 14 | 要素がテスト関数を実行していることを示します。 |
| - **移行**<br>- 15 | 要素が状態間にあり、どちらの状態でも完全には使用できないことを示します。 使用可能な場合は、より具体的な遷移を示す別の値を使用します。 |
| - **サービス中**<br>- 16 | 要素がサービスおよび運用中であることを示します。 |
| - **DMTF 予約済み**<br>- 17 32767 | 引っ込み思案。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 引っ込み思案。 |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

要素の現在の状態のインジケーターが含まれています。 **OperationalStatus** の最初の値には、要素のプライマリ 状態が含まれている必要があります。

手記

OperationalStatus 、非推奨の **Status** プロパティが置き換えられます。 管理アプリケーションで既存の **Status** プロパティが広く使用されているため、Microsoftプロバイダーまたはインストルメンテーションでは、**Status** プロパティと **OperationalStatus** プロパティの両方を提供することを強くお勧めします。 インストルメント化すると、**Status** (単一値であるため) も要素のプライマリ状態を提供する必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値観 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | この時点で、実装 **OperationalStatus** について報告できないことを示します。 |
| - **その他の**<br>- 1 | 未定義の状態を示します。 |
| - **[OK]**<br>- 2 | エラーのない完全な機能を示します。 |
| - **低下した**<br>- 3 | 要素が動作していて、すべての機能が提供されていることを示します。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - ストレス<br>- 4 | 要素が機能しているが、注意が必要であることを示します。 オーバーロードと過熱は、**ストレス** 状態の例です。 |
| - 予測エラー **の**<br>- 5 | 要素が名目上機能しているが、近い将来に障害を予測していることを示します。 |
| - **エラー**<br>- 6 | エラーが発生したことを示します。 |
| - 回復不可能なエラー **を** する<br>- 7 | 回復不可能なエラーが発生しました。 |
| - **開始**<br>- 8 | ジョブが開始中です。 |
| - **停止**<br>- 9 | ジョブが停止しています。 |
| - 停止した **の**<br>- 10 | 要素は意図的に停止されました。 |
| - **サービス中**<br>- 11 | 要素が構成、維持、クリーンアップ、またはその他の方法で管理されていることを示します。 |
| - **連絡先なし**<br>- 12 | 監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。 |
| - 失われた通信 **を** する<br>- 13 | ジョブが存在することがわかっており、過去に正常に接続されたが、現在到達不能であることを示します。 |
| - 中止された **の**<br>- 14 | 予期しない方法でジョブが停止したことを示します。 ジョブの状態と構成を更新する必要がある場合があります。 |
| - **休止中の**<br>- 15 | ジョブが非アクティブであることを示します。 |
| - エラー **でのサポート エンティティの**<br>- 16 | このジョブが依存する要素がエラーであることを示します。 この要素は OK  可能性がありますが、依存要素の状態のため機能できません。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。 |
| - **完了**<br>- 十七 | ジョブがその操作を完了したことを示します。 この値は、**OK**、**Error**Error と組み合わせる必要があります。 または **低下した** を使用して、完全な操作 **完了した** **OK** (成功)、**エラー** で完了 (失敗)、または **低下した** で完了した (操作が完了したが、OK が完了しなかったか、エラーが報告されなかった) かをクライアントが確認できるようにします。 |
| - **電源モードの**<br>- 18 | "Power Mode" は、関連する PowerManagementService 関連付けに含まれる追加の電源モデル情報が要素にあることを示します。 |
| - **DMTF 予約済み**<br>- 19 32767 | DMTF は、将来、OperationalStatus *値* 追加するために範囲のこの部分を予約しました。 |
| - **ベンダー予約済み**<br>- 32768 65535 | Microsoftは、将来、*OperationalStatus* 値の未使用部分を予約しました。 |
- **OtherEnabledState**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**EnabledState** プロパティが 1 ("Other") に設定されている場合の要素の有効または無効の状態を表す文字列。 EnabledState **が 1 以外の値** 場合は、このプロパティを null に設定する必要があります。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus", "CIM\_ManagedSystemElement.HealthState")

高レベルの状態値を示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

指定できる値は次のとおりです。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約** (4 32767)
- **ベンダー予約** (32768 = *値*)
- RequestedState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

RequestedState は、要求されたメカニズムに関係なく、要素に対して最後に要求された状態または必要な状態を示す整数列挙型です。 要素の実際の状態は EnabledState で表されます。 このプロパティは、最後に要求された状態と現在の有効または無効な状態を比較するために提供されます。 EnabledState が 5 ("Not Applicable") に設定されている場合、このプロパティは意味を持たないことに注意してください。 RequestedState 列挙体の値の説明については、EnabledState プロパティの説明を参照してください。

このプロパティは、[**CIM\_NetworkPipe**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 要素に対して最後に要求された状態が不明です。 |
| - **有効**<br>- 2 |  |
| - **無効**<br>- 3 | は、コマンドや要求の処理を実行または受け入れないように、要素の即時無効化を要求します。 |
| - **シャットダウン**<br>- 4 | 既存の状態を完全に消去するために、Disabled 状態への順序の切り替えを要求します。また、電源の取り外しが必要になる場合があります。 |
| - **変更なし**<br>- 5 | 最後に要求された状態が "不明" (0) であることを示す代わりに非推奨になりました。 最後に要求された状態または目的の状態が不明な場合、RequestedState の値は "Unknown" (0) になりますが、値 "No Change" (5) が設定されている可能性があります。 |
| - オフライン **の**<br>- 6 | 要素は、Enabled に移行するように要求されましたが、オフライン EnabledState です。 |
| - **テスト**<br>- 7 |  |
| - 遅延 **の**<br>- 8 |  |
| - **休止**<br>- 9 |  |
| - **再起動**<br>- 10 | "シャットダウン" を実行した後、"有効" 状態に移行することを指します。 |
| - **リセット**<br>- 11 | Reset は、要素が最初に "Disabled" で、次に "Enabled" であることを示します。 |
| - **該当しない**<br>- 12 | EnabledLogicalElement では、最後の RequestedState の知識はサポートされていません。 |
| - **DMTF 予約済み**<br>- 13 32767 |  |
| - **ベンダー予約済み**<br>- 32768 65535 |  |
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨の**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、maxLen(10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

手記

このプロパティは非推奨となり、**OperationalStatus** プロパティに置き換えられます。 下位互換性のために **Status** プロパティを使用する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

指定できる値は次のとおりです。

- ("OK")
- ("Error")
- ("Degraded")
- ("不明")
- ("Pred Fail")
- ("Starting")
- ("Stopping")
- ("Service")
- ("負荷")
- ("NonRecover")
- ("No Contact")
- ("Lost Comm")
- ("Stopped")
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

**OperationalStatus** 配列内の対応する値の説明を示します。 たとえば、**OperationalStatus** プロパティの要素に **停止**値が含まれている場合、このプロパティ内の同じ配列インデックスにある要素に、オブジェクトが停止されている理由に関する説明が含まれている可能性があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。
- **TimeOfLastStateChange**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

要素の有効な状態が最後に変更された日時。 要素の状態が変更されておらず、このプロパティが設定されている場合は、0 間隔の値に設定する必要があります。 状態の変更が要求されたが、拒否された場合、またはまだ処理されていない場合は、プロパティを更新しないでください。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。
- **TransitioningToState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange", "CIM\_EnabledLogicalElement.RequestedState", "CIM\_EnabledLogicalElement.EnabledState")

TransitioningToState は、インスタンスが遷移しているターゲットの状態を示します。

値 5 "変更なし" は、移行が進行中でないことを示します。値 12 "Not Applicable" は、実装が進行中の移行を表していないことを示す必要があります。

5 または 12 以外の値は、要素が遷移中の状態を識別する必要があります。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。

- **不明な** (0)
- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- **変更なし** (5)
- オフライン**の ** (6)
- **テスト** (7)
- **遅延** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **該当しない** (12)
- **DMTF 予約** (13 65535)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-nettransportconnection-requeststatechange"} -->
## MSFT\_NetTransportConnection クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettransportconnection-requeststatechange
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 要素の状態を RequestedState パラメーターで指定された値に変更することを要求します。

*RequestedState* パラメーターで指定された値に要素の状態を変更することを要求します。 要求された状態の変更が行われると、要素の EnabledState と RequestedState は同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、ConcreteJob の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、ConcreteJob が作成され、その参照が出力パラメーター Job で返されます。 その他のリターン コードは、エラー状態を示します。

### 構文

```mof
uint32 RequestStateChange(
  [in]  uint16          RequestedState,
  [out] CIM_ConcreteJob Job,
  [in]  datetime        TimeoutPeriod
);
```

### パラメーター

- *RequestedState* [in]
    - 要素に対して要求された状態。 この情報は、RequestStateChange メソッドのリターン コードが 0 ('Completed with No Error')、3 ('Timeout')、または 4096 (0x1000) ('Job Started') の場合、インスタンスの RequestedState プロパティに配置されます。 *RequestedState* 値の詳細については、EnabledState プロパティと RequestedState プロパティの説明を参照してください。

- **有効** (2)
- **無効** (3)
- **シャットダウン** (4)
- オフライン**の ** (6)
- **テスト** (7)
- **遅延** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **DMTF 予約** (12 32767)
- **ベンダー予約** (32768 65535)
- *ジョブ* [出力]
    - ジョブへの参照を含む [**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) (タスクが完了した場合は null になる可能性があります)。
- *TimeoutPeriod* [in]
    - クライアントが新しい状態への移行にかかる最大時間を指定するタイムアウト期間。 間隔の形式は、この期間を指定するために使用する必要があります。 値 0 または null パラメーターは、クライアントに移行の時間要件がないことを示します。 このプロパティに 0 または null が含まれていない場合、実装がこのパラメーターをサポートしていない場合は、'Use Of Timeout Parameter Not Supported' のリターン コードを返す必要があります。

### 戻り値

- エラー **なしで完了した** (0)
- **サポートされていない** (1)
- **不明または未指定のエラー** (2)
- **タイムアウト期間内に完了できません** (3)
- **失敗した** (4)
- **無効なパラメーター** (5)
- 使用中の  (6)
- **DMTF 予約** (7 4095)
- **メソッド パラメーターのチェック - ジョブの開始** (4096)
- **無効な状態遷移** (4097)
- **タイムアウト パラメーターの使用はサポートされていません** (4098)
- **ビジー** (4099)
- **メソッド予約** (4100 32767)
- **ベンダー固有の** (32768 65535)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-nettransportfilter"} -->
## MSFT\_NetTransportFilter クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettransportfilter
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: Microsoft TCP/IP WMI v2 プロバイダーのトランスポート プロトコル パラメーター設定のフィルターを表します。

Microsoft TCP/IP WMI v2 プロバイダーのトランスポート プロトコル パラメーター設定のフィルターを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Network::Filtering"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetTransportFilter : CIM_FilterEntryBase
{
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   Name;
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  boolean  IsNegated;
  uint16   Protocol;
  uint16   LocalPortStart;
  uint16   LocalPortEnd;
  uint16   RemotePortStart;
  uint16   RemotePortEnd;
  string   DestinationPrefix;
  string   SettingName;
};
```

### メンバーズ

**MSFT\_NetTransportFilter** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetTransportFilter** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの短いテキスト説明が含まれています。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

インストルメンテーションがこの要素と通信する機能を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしていないことを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値観 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 現在、インストルメンテーションで **CommunicationStatus** プロパティをレポートできないことを示します。 |
| - **利用できない**<br>- 1 | インストルメンテーションでこのプロパティを報告できるが、意図的にこの要素を報告しないことを示します。 |
| - **通信 OK**<br>- 2 | 要素との通信が確立されていることを示します。 |
| - 失われた通信 **を** する<br>- 3 | 要素が過去に接続されたが、現在到達不能であることを示します。 |
| - **連絡先なし**<br>- 4 | インストルメンテーションにこの要素の連絡先情報が含まれているが、通信できなかったことを示します。 |
| - **DMTF 予約済み**<br>- 5 32767 | 引っ込み思案。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 引っ込み思案。 |
- **CreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

インスタンスの作成で使用されるクラスまたはサブクラスの名前。 このクラスの他のキー プロパティと共に使用する場合、このプロパティを使用すると、このクラスとそのサブクラスのすべてのインスタンスを一意に識別できます。

このプロパティは、[**CIM\_FilterEntryBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-filterentrybase)から継承されます。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのテキストの説明を提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- DestinationPrefix **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

フィルター処理する宛先プレフィックス。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

**PrimaryStatus** プロパティを補完する追加の状態の詳細を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしていないことを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値観 | 意味 |
| --- | --- |
| - **利用できない**<br>- 0 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - 追加情報のない<br>- 1 | **PrimaryStatus** が [OK] **に設定されている場合など、PrimaryStatus プロパティに詳細**追加する必要がないことを示します。 |
| - ストレス<br>- 2 | 要素が機能するが、注意が必要であることを示します。 オーバーロードと過熱は、**ストレス** 状態の例です。 |
| - 予測エラー **の**<br>- 3 | 要素が名目上機能するが、近い将来に故障を予測することを示します。 |
| - 回復不可能なエラー **を** する<br>- 4 | この要素が、人間の介入を必要とするエラー状態にあることを示します。 |
| - エラー **でのサポート エンティティの**<br>- 5 | この要素が依存する要素がエラーであることを示します。 この要素は OK  可能性がありますが、依存要素の状態のため機能できません。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。 |
| - **DMTF 予約済み**<br>- 6 32767 | 引っ込み思案。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 引っ込み思案。 |
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもサブコンポーネントの正常性を表すわけではありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値観 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 現時点では、**HealthState** を報告できません。 |
| - **[OK]**<br>- 5 | 要素は完全に機能し、通常の操作パラメーター内で動作しており、エラーは発生しません。 |
| - **低下/警告**<br>- 10 | 要素は正常に動作しており、すべての機能が提供されます。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - **マイナー エラーの**<br>- 15 | すべての機能を利用できますが、一部の機能が低下する可能性があります。 |
| - **重大な障害**<br>- 20 | 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。 |
| - 重大な障害 **の**<br>- 二十五 | 要素は機能せず、回復できない可能性があります。 |
| - 回復不可能なエラー **の**<br>- 30 | 要素が完全に失敗し、復旧できません。 この要素によって提供されるすべての機能が失われました。 |
| - **DMTF 予約済み**<br>- 31 = *値* | DMTF は、将来、追加の **HealthStates** 値のために、連続体の未使用部分を予約しました。 |
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

オブジェクトがインストールされたタイミングを示します。 値がない場合、オブジェクトがインストールされていないことは示されません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

含まれる名前空間のスコープ内で、このクラスのインスタンスを一意かつ不透明に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* には、**InstanceID**を定義するビジネス エンティティが所有する、著作権、商標、またはその他の一意の名前を含めるか、認識されたグローバル機関によって割り当てられた登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが、*OrgID* と*LocalID*の間にある必要があります。 そのため、 *OrgID* にはコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、さまざまな基になる実際の要素を識別するために再利用しないでください。
>
> 上記のパターンを使用しない場合、定義エンティティは、結果として得られる **InstanceID** がこの名前空間に対してこのプロバイダーまたは他のプロバイダーによって生成された **InstanceID**で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF) 定義インスタンスの場合、パターンは、*OrgID* CIM に設定して使用する必要があります。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- IsNegated **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

FilterEntryBase サブクラスのプロパティで説明されている一致条件を否定する必要があることを示すブール値。 このプロパティは、単純な否定でフィルター処理する場合 (たとえば、162 を除くすべてのソース ポートを選択する場合) に使いやすくするために定義されています。 ソース/宛先アドレス、ポート、DiffServ コード ポイントに基づいて IPHeadersFilter を定義するなど、複数の条件でフィルター処理する場合は、このブール値を True に設定することはお勧めしません。

このプロパティは、[**CIM\_FilterEntryBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-filterentrybase)から継承されます。
- **LocalPortEnd**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ローカル ポート番号の末尾。
- **LocalPortStart**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ローカル ポート番号の先頭。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)、キー

フィルター エントリが認識され、一意に識別されるラベルを定義します。

このプロパティは、[**CIM\_FilterEntryBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-filterentrybase)から継承されます。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

要素の現在の操作条件を示します。 このプロパティは、要素の現在の状態の詳細を提供するために使用できます。 また、遷移状態を示すこともできます。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしていないことを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | この時点で、インストルメンテーションが **OperatingStatus** プロパティを報告できないことを示します。 |
| - **利用できない**<br>- 1 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **サービス**<br>- 2 | 要素が構成、維持、クリーニング、またはその他の方法で管理される処理中であることを示します。 |
| - **開始**<br>- 3 | 要素が初期化されていることを示します。 |
| - **停止**<br>- 4 | 要素が順序付けされた停止に持ち込まれていることを示します。 |
| - 停止した **の**<br>- 5 | 要素が意図的に停止されていることを示します。 |
| - 中止された **の**<br>- 6 | 要素が予期しない方法で停止したことを示します。 |
| - **休止中の**<br>- 7 | 要素が非アクティブまたは休止状態であることを示します。 |
| - **完了**<br>- 8 | 要素がその操作を完了したことを示します。 操作の成功または失敗を示すには、**PrimaryStatus** プロパティ値 **OK**、**エラー**、または **低下** を使用することをお勧めします。 |
| - の移行<br>- 9 | 要素がホスト要素間で移動されていることを示します。 |
| - **のエミグラッティング**<br>- 10 | 要素がホスト要素から移動中であることを示します。 |
| - **未加工の**<br>- 11 | 要素が新しいホスト要素に移動されていることを示します。 |
| - スナップショット **の**<br>- 12 | 要素のスナップショット コピーが作成されていることを示します。 |
| - **シャットダウン**<br>- 13 | 要素が突然停止していることを示します。 |
| - テスト **での**<br>- 14 | 要素がテスト関数を実行していることを示します。 |
| - **移行**<br>- 15 | 要素が状態間にあり、どちらの状態でも完全には使用できないことを示します。 使用可能な場合は、より具体的な遷移を示す別の値を使用します。 |
| - **サービス中**<br>- 16 | 要素がサービスおよび運用中であることを示します。 |
| - **DMTF 予約済み**<br>- 17 32767 | 引っ込み思案。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 引っ込み思案。 |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

要素の現在の状態のインジケーターが含まれています。 **OperationalStatus** の最初の値には、要素のプライマリ 状態が含まれている必要があります。

手記

OperationalStatus 、非推奨の **Status** プロパティが置き換えられます。 管理アプリケーションで既存の **Status** プロパティが広く使用されているため、Microsoftプロバイダーまたはインストルメンテーションでは、**Status** プロパティと **OperationalStatus** プロパティの両方を提供することを強くお勧めします。 インストルメント化すると、**Status** (単一値であるため) も要素のプライマリ状態を提供する必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値観 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | この時点で、実装 **OperationalStatus** について報告できないことを示します。 |
| - **その他の**<br>- 1 | 未定義の状態を示します。 |
| - **[OK]**<br>- 2 | エラーのない完全な機能を示します。 |
| - **低下した**<br>- 3 | 要素が動作していて、すべての機能が提供されていることを示します。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - ストレス<br>- 4 | 要素が機能しているが、注意が必要であることを示します。 オーバーロードと過熱は、**ストレス** 状態の例です。 |
| - 予測エラー **の**<br>- 5 | 要素が名目上機能しているが、近い将来に障害を予測していることを示します。 |
| - **エラー**<br>- 6 | エラーが発生したことを示します。 |
| - 回復不可能なエラー **を** する<br>- 7 | 回復不可能なエラーが発生しました。 |
| - **開始**<br>- 8 | ジョブが開始中です。 |
| - **停止**<br>- 9 | ジョブが停止しています。 |
| - 停止した **の**<br>- 10 | 要素は意図的に停止されました。 |
| - **サービス中**<br>- 11 | 要素が構成、維持、クリーンアップ、またはその他の方法で管理されていることを示します。 |
| - **連絡先なし**<br>- 12 | 監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。 |
| - 失われた通信 **を** する<br>- 13 | ジョブが存在することがわかっており、過去に正常に接続されたが、現在到達不能であることを示します。 |
| - 中止された **の**<br>- 14 | 予期しない方法でジョブが停止したことを示します。 ジョブの状態と構成を更新する必要がある場合があります。 |
| - **休止中の**<br>- 15 | ジョブが非アクティブであることを示します。 |
| - エラー **でのサポート エンティティの**<br>- 16 | このジョブが依存する要素がエラーであることを示します。 この要素は OK  可能性がありますが、依存要素の状態のため機能できません。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。 |
| - **完了**<br>- 十七 | ジョブがその操作を完了したことを示します。 この値は、**OK**、**Error**Error と組み合わせる必要があります。 または **低下した** を使用して、完全な操作 **完了した** **OK** (成功)、**エラー** で完了 (失敗)、または **低下した** で完了した (操作が完了したが、OK が完了しなかったか、エラーが報告されなかった) かをクライアントが確認できるようにします。 |
| - **電源モードの**<br>- 18 | "Power Mode" は、関連する PowerManagementService 関連付けに含まれる追加の電源モデル情報が要素にあることを示します。 |
| - **DMTF 予約済み**<br>- 19 32767 | DMTF は、将来、OperationalStatus *値* 追加するために範囲のこの部分を予約しました。 |
| - **ベンダー予約済み**<br>- 32768 65535 | Microsoftは、将来、*OperationalStatus* 値の未使用部分を予約しました。 |
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus", "CIM\_ManagedSystemElement.HealthState")

高レベルの状態値を示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

指定できる値は次のとおりです。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約** (4 32767)
- **ベンダー予約** (32768 = *値*)
- **プロトコル**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

フィルターを適用するプロトコルを指定します。

- **TCP** (6)
- **UDP** (17)
- RemotePortEnd **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

リモート ポート番号の末尾。
- RemotePortStart **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

リモート ポート番号の先頭。
- **SettingName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

フィルターに関連付けられている設定の名前。 設定の詳細については、[**MSFT\_NetTCPSetting**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettcpsetting)を参照してください。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨の**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、maxLen(10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

手記

このプロパティは非推奨となり、**OperationalStatus** プロパティに置き換えられます。 下位互換性のために **Status** プロパティを使用する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

指定できる値は次のとおりです。

- ("OK")
- ("Error")
- ("Degraded")
- ("不明")
- ("Pred Fail")
- ("Starting")
- ("Stopping")
- ("Service")
- ("負荷")
- ("NonRecover")
- ("No Contact")
- ("Lost Comm")
- ("Stopped")
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

**OperationalStatus** 配列内の対応する値の説明を示します。 たとえば、**OperationalStatus** プロパティの要素に **停止**値が含まれている場合、このプロパティ内の同じ配列インデックスにある要素に、オブジェクトが停止されている理由に関する説明が含まれている可能性があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。
- **SystemCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー、MaxLen[**(256)、\[伝達\](/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ComputerSystem.CreationClassName") を**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)します。

スコープ コンピューター システムの CreationClassName。

このプロパティは、[**CIM\_FilterEntryBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-filterentrybase)から継承されます。
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、maxLen[**(256)、\[伝達\](/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ComputerSystem.Name") を**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)します。

スコープ ComputerSystem の名前。

このプロパティは、[**CIM\_FilterEntryBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-filterentrybase)から継承されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-nettransportfiltertcpsetting"} -->
## MSFT\_NetTransportFilterTCPSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettransportfiltertcpsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 間の関連付けを表します。

トランスポート フィルターと TCP 設定の間の関連付けを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Association, UMLPackagePath("CIM::Core::CoreElements"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetTransportFilterTCPSetting : CIM_Dependency
{
  MSFT_NetTransportFilter REF Antecedent;
  MSFT_NetTCPSetting      REF Dependent;
};
```

### メンバーズ

**MSFT\_NetTransportFilterTCPSetting** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetTransportFilterTCPSetting** クラスには、これらのプロパティがあります。

- **継続元**
    - - データ型: **MSFT\_NetTransportFilter**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("継続元")

TCP 設定に関連付けられたフィルターの [**MSFT\_NetTransportFilter**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettransportfilter) オブジェクト。
- 依存 **の**
    - - データ型: **MSFT\_NetTCPSetting**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("依存")

フィルターに関連付けられている TCP 設定の [**MSFT\_NetTCPSetting**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettcpsetting) オブジェクト。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netudpendpoint"} -->
## MSFT\_NetUDPEndpoint クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netudpendpoint
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: Microsoft TCP/IP WMI v2 プロバイダーの UDP 接続を表します。

Microsoft TCP/IP WMI v2 プロバイダーの UDP 接続を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Network::Pipes"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetUDPEndpoint : MSFT_NetTransportConnection
{
  string   Caption;
  string   Description;
  string   ElementName;
  datetime InstallDate;
  string   Name;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   OtherEnabledState;
  uint16   EnabledDefault = 2;
  datetime TimeOfLastStateChange;
  uint16   TransitioningToState = 12;
  uint16   AvailableRequestedStates[];
  string   InstanceID;
  uint16   EnabledState;
  uint16   RequestedState = 5;
  uint16   Directionality;
  uint16   AggregationBehavior;
  string   LocalAddress;
  uint16   LocalPort;
};
```

### メンバーズ

**MSFT\_NetUDPEndpoint** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetUDPEndpoint** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| RequestStateChange[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netudpendpoint-requeststatechange) | *RequestedState* パラメーターで指定された値に要素の状態を変更することを要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、ジョブ 出力パラメーターでその参照が返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。 |

#### プロパティ

**MSFT\_NetUDPEndpoint** クラスには、これらのプロパティがあります。

- **AggregationBehavior**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

パイプが下位レベルのパイプで構成されているかどうかを示します。その場合、これらの下位レベルのパイプを (並列または順番に) 集計する方法を示します。 組み合わされる NetworkPipe の特定のインスタンスについては、NetworkPipeComposition アソシエーションを使用して説明します。

このプロパティは、[**CIM\_NetworkPipe**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe)から継承されます。

- **不明な** (0)
- **Lower-Level コンポジション** (2)
- **並列結合** (3)
- シーケンス**で結合された ** (4)
- AvailableRequestedStates **の**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange", "CIM\_EnabledLogicalElementCapabilities.RequestedStatesSupported")

AvailableRequestedStates は、状態変更を開始するために使用される、RequestStateChange メソッドの RequestedState パラメーターに使用できる値を示します。 一覧表示される値は、選択した値がCIM\_EnabledLogicalElementの現在の状態の関数であるCIM\_EnabledLogicalElementCapabilitiesの関連付けられたインスタンスの RequestedStatesSupported プロパティに含まれる値のサブセットである必要があります。 実装が使用可能な値のセットを現在の状態の関数としてアドバタイズできる場合、このプロパティは null 以外になる可能性があります。 実装が現在の状態の関数として使用可能な値のセットを判断できない場合、このプロパティは null になります。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。

- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- オフライン**の ** (6)
- **テスト** (7)
- **遅延** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **DMTF 予約** (12 65535)
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの短いテキスト説明が含まれています。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

インストルメンテーションがこの要素と通信する機能を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしていないことを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値観 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 現在、インストルメンテーションで **CommunicationStatus** プロパティをレポートできないことを示します。 |
| - **利用できない**<br>- 1 | インストルメンテーションでこのプロパティを報告できるが、意図的にこの要素を報告しないことを示します。 |
| - **通信 OK**<br>- 2 | 要素との通信が確立されていることを示します。 |
| - 失われた通信 **を** する<br>- 3 | 要素が過去に接続されたが、現在到達不能であることを示します。 |
| - **連絡先なし**<br>- 4 | インストルメンテーションにこの要素の連絡先情報が含まれているが、通信できなかったことを示します。 |
| - **DMTF 予約済み**<br>- 5 32767 | 引っ込み思案。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 引っ込み思案。 |
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのテキストの説明を提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

**PrimaryStatus** プロパティを補完する追加の状態の詳細を示します。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしていないことを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値観 | 意味 |
| --- | --- |
| - **利用できない**<br>- 0 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - 追加情報のない<br>- 1 | **PrimaryStatus** が [OK] **に設定されている場合など、PrimaryStatus プロパティに詳細**追加する必要がないことを示します。 |
| - ストレス<br>- 2 | 要素が機能するが、注意が必要であることを示します。 オーバーロードと過熱は、**ストレス** 状態の例です。 |
| - 予測エラー **の**<br>- 3 | 要素が名目上機能するが、近い将来に故障を予測することを示します。 |
| - 回復不可能なエラー **を** する<br>- 4 | この要素が、人間の介入を必要とするエラー状態にあることを示します。 |
| - エラー **でのサポート エンティティの**<br>- 5 | この要素が依存する要素がエラーであることを示します。 この要素は OK  可能性がありますが、依存要素の状態のため機能できません。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。 |
| - **DMTF 予約済み**<br>- 6 32767 | 引っ込み思案。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 引っ込み思案。 |
- **方向の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

パイプの方向を示します。 一方向パイプの場合、ソースとシンクは関連付けのプロパティ (SourceOrSink) EndpointOfNetworkPipe によって示されます。

このプロパティは、[**CIM\_NetworkPipe**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe)から継承されます。

- **不明な** (0)
- **双方向** (2)
- **一方向** (3)
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- EnabledDefault **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み

要素の Enabled State に対する管理者の既定またはスタートアップ構成を示す列挙値。 既定では、要素は "Enabled" (値 = 2) です。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。

- **Enabled‭** (2)
- **無効** (3)
- **該当しない** (5)
- **有効だがオフライン** (6)
- **既定の** なし (7)
- **休止** (9)
- **DMTF 予約** (10 32767)
- **ベンダー予約** (32768 65535)
- EnabledState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.OtherEnabledState")

EnabledState は、要素の有効状態と無効状態を示す整数列挙型です。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

このプロパティは、[**CIM\_NetworkPipe**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 要素の状態が不明です。 |
| - **その他の**<br>- 1 | 要素は、ここに記載されているもの以外の状態です。 |
| - **有効**<br>- 2 | 要素は、コマンドを実行しているか、または実行している可能性があり、キューに登録されたコマンドを処理し、新しい要求をキューに入れます。 |
| - **無効**<br>- 3 | 要素はコマンドを実行せず、新しい要求を削除します。 |
| - **シャットダウン**<br>- 4 | 要素は Disabled 状態に移動中です。 |
| - **該当しない**<br>- 5 | この要素は、有効または無効をサポートしていません。 |
| - **有効になっているがオフライン**<br>- 6 | 要素はコマンドを完了している可能性があり、新しい要求は削除されます。 |
| - テスト **での**<br>- 7 | 要素がテスト状態です。 |
| - 遅延 **の**<br>- 8 | 要素はコマンドを完了している可能性がありますが、新しい要求をキューに入れます。 |
| - **休止**<br>- 9 | 要素は有効ですが、制限付きモードです。 |
| - **開始**<br>- 10 | 要素は、Enabled 状態に移動中です。 新しい要求がキューに入れられます。 |
| - **DMTF 予約済み**<br>- 11 32767 |  |
| - **ベンダー予約済み**<br>- 32768 65535 |  |
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもサブコンポーネントの正常性を表すわけではありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値観 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 現時点では、**HealthState** を報告できません。 |
| - **[OK]**<br>- 5 | 要素は完全に機能し、通常の操作パラメーター内で動作しており、エラーは発生しません。 |
| - **低下/警告**<br>- 10 | 要素は正常に動作しており、すべての機能が提供されます。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - **マイナー エラーの**<br>- 15 | すべての機能を利用できますが、一部の機能が低下する可能性があります。 |
| - **重大な障害**<br>- 20 | 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。 |
| - 重大な障害 **の**<br>- 二十五 | 要素は機能せず、回復できない可能性があります。 |
| - 回復不可能なエラー **の**<br>- 30 | 要素が完全に失敗し、復旧できません。 この要素によって提供されるすべての機能が失われました。 |
| - **DMTF 予約済み**<br>- 31 = *値* | DMTF は、将来、追加の **HealthStates** 値のために、連続体の未使用部分を予約しました。 |
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

オブジェクトがインストールされたタイミングを示します。 値がない場合、オブジェクトがインストールされていないことは示されません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

含まれる名前空間のスコープ内で、このクラスのインスタンスを一意かつ不透明に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* には、**InstanceID**を定義するビジネス エンティティが所有する、著作権、商標、またはその他の一意の名前を含めるか、認識されたグローバル機関によって割り当てられた登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが、*OrgID* と*LocalID*の間にある必要があります。 そのため、 *OrgID* にはコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、さまざまな基になる実際の要素を識別するために再利用しないでください。
>
> 上記のパターンを使用しない場合、定義エンティティは、結果として得られる **InstanceID** がこの名前空間に対してこのプロバイダーまたは他のプロバイダーによって生成された **InstanceID**で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF) 定義インスタンスの場合、パターンは、*OrgID* CIM に設定して使用する必要があります。

このプロパティは、[**CIM\_NetworkPipe**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe)から継承されます。
- **ローカル アドレス**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

トランスポート接続のローカル アドレス。

このプロパティは、[**MSFT\_NetTransportConnection**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettransportconnection)から継承されます。
- **ローカル ポート**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

トランスポート接続のローカル ポート。

このプロパティは、[**MSFT\_NetTransportConnection**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-nettransportconnection)から継承されます。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

ジョブのこのインスタンスのわかりやすい名前を示します。 さらに、わかりやすい名前を検索またはクエリのプロパティとして使用できます。

>
> [!ヒント]**Name** は、名前空間内で一意である必要はありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

要素の現在の操作条件を示します。 このプロパティは、要素の現在の状態の詳細を提供するために使用できます。 また、遷移状態を示すこともできます。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしていないことを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | この時点で、インストルメンテーションが **OperatingStatus** プロパティを報告できないことを示します。 |
| - **利用できない**<br>- 1 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **サービス**<br>- 2 | 要素が構成、維持、クリーニング、またはその他の方法で管理される処理中であることを示します。 |
| - **開始**<br>- 3 | 要素が初期化されていることを示します。 |
| - **停止**<br>- 4 | 要素が順序付けされた停止に持ち込まれていることを示します。 |
| - 停止した **の**<br>- 5 | 要素が意図的に停止されていることを示します。 |
| - 中止された **の**<br>- 6 | 要素が予期しない方法で停止したことを示します。 |
| - **休止中の**<br>- 7 | 要素が非アクティブまたは休止状態であることを示します。 |
| - **完了**<br>- 8 | 要素がその操作を完了したことを示します。 操作の成功または失敗を示すには、**PrimaryStatus** プロパティ値 **OK**、**エラー**、または **低下** を使用することをお勧めします。 |
| - の移行<br>- 9 | 要素がホスト要素間で移動されていることを示します。 |
| - **のエミグラッティング**<br>- 10 | 要素がホスト要素から移動中であることを示します。 |
| - **未加工の**<br>- 11 | 要素が新しいホスト要素に移動されていることを示します。 |
| - スナップショット **の**<br>- 12 | 要素のスナップショット コピーが作成されていることを示します。 |
| - **シャットダウン**<br>- 13 | 要素が突然停止していることを示します。 |
| - テスト **での**<br>- 14 | 要素がテスト関数を実行していることを示します。 |
| - **移行**<br>- 15 | 要素が状態間にあり、どちらの状態でも完全には使用できないことを示します。 使用可能な場合は、より具体的な遷移を示す別の値を使用します。 |
| - **サービス中**<br>- 16 | 要素がサービスおよび運用中であることを示します。 |
| - **DMTF 予約済み**<br>- 17 32767 | 引っ込み思案。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 引っ込み思案。 |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

要素の現在の状態のインジケーターが含まれています。 **OperationalStatus** の最初の値には、要素のプライマリ 状態が含まれている必要があります。

手記

OperationalStatus 、非推奨の **Status** プロパティが置き換えられます。 管理アプリケーションで既存の **Status** プロパティが広く使用されているため、Microsoftプロバイダーまたはインストルメンテーションでは、**Status** プロパティと **OperationalStatus** プロパティの両方を提供することを強くお勧めします。 インストルメント化すると、**Status** (単一値であるため) も要素のプライマリ状態を提供する必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

| 価値観 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | この時点で、実装 **OperationalStatus** について報告できないことを示します。 |
| - **その他の**<br>- 1 | 未定義の状態を示します。 |
| - **[OK]**<br>- 2 | エラーのない完全な機能を示します。 |
| - **低下した**<br>- 3 | 要素が動作していて、すべての機能が提供されていることを示します。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります |
| - ストレス<br>- 4 | 要素が機能しているが、注意が必要であることを示します。 オーバーロードと過熱は、**ストレス** 状態の例です。 |
| - 予測エラー **の**<br>- 5 | 要素が名目上機能しているが、近い将来に障害を予測していることを示します。 |
| - **エラー**<br>- 6 | エラーが発生したことを示します。 |
| - 回復不可能なエラー **を** する<br>- 7 | 回復不可能なエラーが発生しました。 |
| - **開始**<br>- 8 | ジョブが開始中です。 |
| - **停止**<br>- 9 | ジョブが停止しています。 |
| - 停止した **の**<br>- 10 | 要素は意図的に停止されました。 |
| - **サービス中**<br>- 11 | 要素が構成、維持、クリーンアップ、またはその他の方法で管理されていることを示します。 |
| - **連絡先なし**<br>- 12 | 監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。 |
| - 失われた通信 **を** する<br>- 13 | ジョブが存在することがわかっており、過去に正常に接続されたが、現在到達不能であることを示します。 |
| - 中止された **の**<br>- 14 | 予期しない方法でジョブが停止したことを示します。 ジョブの状態と構成を更新する必要がある場合があります。 |
| - **休止中の**<br>- 15 | ジョブが非アクティブであることを示します。 |
| - エラー **でのサポート エンティティの**<br>- 16 | このジョブが依存する要素がエラーであることを示します。 この要素は OK  可能性がありますが、依存要素の状態のため機能できません。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。 |
| - **完了**<br>- 十七 | ジョブがその操作を完了したことを示します。 この値は、**OK**、**Error**Error と組み合わせる必要があります。 または **低下した** を使用して、完全な操作 **完了した** **OK** (成功)、**エラー** で完了 (失敗)、または **低下した** で完了した (操作が完了したが、OK が完了しなかったか、エラーが報告されなかった) かをクライアントが確認できるようにします。 |
| - **電源モードの**<br>- 18 | "Power Mode" は、関連する PowerManagementService 関連付けに含まれる追加の電源モデル情報が要素にあることを示します。 |
| - **DMTF 予約済み**<br>- 19 32767 | DMTF は、将来、OperationalStatus *値* 追加するために範囲のこの部分を予約しました。 |
| - **ベンダー予約済み**<br>- 32768 65535 | Microsoftは、将来、*OperationalStatus* 値の未使用部分を予約しました。 |
- **OtherEnabledState**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**EnabledState** プロパティが 1 ("Other") に設定されている場合の要素の有効または無効の状態を表す文字列。 EnabledState **が 1 以外の値** 場合は、このプロパティを null に設定する必要があります。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus", "CIM\_ManagedSystemElement.HealthState")

高レベルの状態値を示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

指定できる値は次のとおりです。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約** (4 32767)
- **ベンダー予約** (32768 = *値*)
- RequestedState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

RequestedState は、要求されたメカニズムに関係なく、要素に対して最後に要求された状態または必要な状態を示す整数列挙型です。 要素の実際の状態は EnabledState で表されます。 このプロパティは、最後に要求された状態と現在の有効または無効な状態を比較するために提供されます。 EnabledState が 5 ("Not Applicable") に設定されている場合、このプロパティは意味を持たないことに注意してください。 RequestedState 列挙体の値の説明については、EnabledState プロパティの説明を参照してください。

このプロパティは、[**CIM\_NetworkPipe**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 要素に対して最後に要求された状態が不明です。 |
| - **有効**<br>- 2 |  |
| - **無効**<br>- 3 | は、コマンドや要求の処理を実行または受け入れないように、要素の即時無効化を要求します。 |
| - **シャットダウン**<br>- 4 | 既存の状態を完全に消去するために、Disabled 状態への順序の切り替えを要求します。また、電源の取り外しが必要になる場合があります。 |
| - **変更なし**<br>- 5 | 最後に要求された状態が "不明" (0) であることを示す代わりに非推奨になりました。 最後に要求された状態または目的の状態が不明な場合、RequestedState の値は "Unknown" (0) になりますが、値 "No Change" (5) が設定されている可能性があります。 |
| - オフライン **の**<br>- 6 | 要素は、Enabled に移行するように要求されましたが、オフライン EnabledState です。 |
| - **テスト**<br>- 7 |  |
| - 遅延 **の**<br>- 8 |  |
| - **休止**<br>- 9 |  |
| - **再起動**<br>- 10 | "シャットダウン" を実行した後、"有効" 状態に移行することを指します。 |
| - **リセット**<br>- 11 | Reset は、要素が最初に "Disabled" で、次に "Enabled" であることを示します。 |
| - **該当しない**<br>- 12 | EnabledLogicalElement では、最後の RequestedState の知識はサポートされていません。 |
| - **DMTF 予約済み**<br>- 13 32767 |  |
| - **ベンダー予約済み**<br>- 32768 65535 |  |
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨の**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、maxLen(10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

手記

このプロパティは非推奨となり、**OperationalStatus** プロパティに置き換えられます。 下位互換性のために **Status** プロパティを使用する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。

指定できる値は次のとおりです。

- ("OK")
- ("Error")
- ("Degraded")
- ("不明")
- ("Pred Fail")
- ("Starting")
- ("Stopping")
- ("Service")
- ("負荷")
- ("NonRecover")
- ("No Contact")
- ("Lost Comm")
- ("Stopped")
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

**OperationalStatus** 配列内の対応する値の説明を示します。 たとえば、**OperationalStatus** プロパティの要素に **停止**値が含まれている場合、このプロパティ内の同じ配列インデックスにある要素に、オブジェクトが停止されている理由に関する説明が含まれている可能性があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。
- **TimeOfLastStateChange**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

要素の有効な状態が最後に変更された日時。 要素の状態が変更されておらず、このプロパティが設定されている場合は、0 間隔の値に設定する必要があります。 状態の変更が要求されたが、拒否された場合、またはまだ処理されていない場合は、プロパティを更新しないでください。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。
- **TransitioningToState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange", "CIM\_EnabledLogicalElement.RequestedState", "CIM\_EnabledLogicalElement.EnabledState")

TransitioningToState は、インスタンスが遷移しているターゲットの状態を示します。

値 5 "変更なし" は、移行が進行中でないことを示します。値 12 "Not Applicable" は、実装が進行中の移行を表していないことを示す必要があります。

5 または 12 以外の値は、要素が遷移中の状態を識別する必要があります。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。

- **不明な** (0)
- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- **変更なし** (5)
- オフライン**の ** (6)
- **テスト** (7)
- **遅延** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **該当しない** (12)
- **DMTF 予約** (13 65535)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netudpendpoint-requeststatechange"} -->
## MSFT\_NetUDPEndpoint クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netudpendpoint-requeststatechange
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 要素の状態を RequestedState パラメーターで指定された値に変更することを要求します。

*RequestedState* パラメーターで指定された値に要素の状態を変更することを要求します。 要求された状態の変更が行われると、要素の EnabledState と RequestedState は同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、ConcreteJob の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、ConcreteJob が作成され、その参照が出力パラメーター Job で返されます。 その他のリターン コードは、エラー状態を示します。

### 構文

```mof
uint32 RequestStateChange(
  [in]  uint16          RequestedState,
  [out] CIM_ConcreteJob Job,
  [in]  datetime        TimeoutPeriod
);
```

### パラメーター

- *RequestedState* [in]
    - 要素に対して要求された状態。 この情報は、RequestStateChange メソッドのリターン コードが 0 ('Completed with No Error')、3 ('Timeout')、または 4096 (0x1000) ('Job Started') の場合、インスタンスの RequestedState プロパティに配置されます。 *RequestedState* 値の詳細については、EnabledState プロパティと RequestedState プロパティの説明を参照してください。

- **有効** (2)
- **無効** (3)
- **シャットダウン** (4)
- オフライン**の ** (6)
- **テスト** (7)
- **遅延** (8)
- **休止** (9)
- **再起動** (10)
- **リセット** (11)
- **DMTF 予約** (12 32767)
- **ベンダー予約** (32768 65535)
- *ジョブ* [出力]
    - ジョブへの参照を含む [**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) (タスクが完了した場合は null になる可能性があります)。
- *TimeoutPeriod* [in]
    - クライアントが新しい状態への移行にかかる最大時間を指定するタイムアウト期間。 間隔の形式は、この期間を指定するために使用する必要があります。 値 0 または null パラメーターは、クライアントに移行の時間要件がないことを示します。 このプロパティに 0 または null が含まれていない場合、実装がこのパラメーターをサポートしていない場合は、'Use Of Timeout Parameter Not Supported' のリターン コードを返す必要があります。

### 戻り値

- エラー **なしで完了した** (0)
- **サポートされていない** (1)
- **不明または未指定のエラー** (2)
- **タイムアウト期間内に完了できません** (3)
- **失敗した** (4)
- **無効なパラメーター** (5)
- 使用中の  (6)
- **DMTF 予約** (7 4095)
- **メソッド パラメーターのチェック - ジョブの開始** (4096)
- **無効な状態遷移** (4097)
- **タイムアウト パラメーターの使用はサポートされていません** (4098)
- **ビジー** (4099)
- **メソッド予約** (4100 32767)
- **ベンダー固有の** (32768 65535)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netudpsetting"} -->
## MSFT\_NetUDPSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netudpsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: Microsoft TCP/IP WMI v2 プロバイダーの UDP パラメーター設定を表します。

Microsoft TCP/IP WMI v2 プロバイダーの UDP パラメーター設定を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Policy"), ClassVersion("1.0.0"), dynamic, provider("nettcpip"), AMENDMENT]
class MSFT_NetUDPSetting : CIM_PolicyAction
{
  string  InstanceID;
  string  Caption;
  string  Description;
  string  ElementName;
  string  CommonName;
  string  PolicyKeywords[];
  string  SystemCreationClassName;
  string  SystemName;
  string  PolicyRuleCreationClassName;
  string  PolicyRuleName;
  string  CreationClassName;
  string  PolicyActionName;
  boolean DoActionLogging;
  uint16  DynamicPortRangeStartPort;
  uint16  DynamicPortRangeNumberOfPorts;
};
```

### メンバーズ

**MSFT\_NetUDPSetting** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetUDPSetting** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの短いテキスト説明が含まれています。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **CommonName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このポリシー関連オブジェクトのわかりやすい名前。

このプロパティは、[**CIM\_Policy**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policy)から継承されます。
- **CreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

インスタンスの作成で使用されるクラスまたはサブクラスの名前を示します。 このクラスの他のキー プロパティと共に使用する場合、このプロパティを使用すると、このクラスとそのサブクラスのすべてのインスタンスを一意に識別できます。

このプロパティは、[**CIM\_PolicyAction**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policyaction)から継承されます。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのテキストの説明を提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- DoActionLogging **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アクションの実行時にログ メッセージが生成されます。

このプロパティは、[**CIM\_PolicyAction**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policyaction)から継承されます。
- **DynamicPortRangeNumberOfPorts**
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み

DynamicPortRangeStartPort **の値から始まる、動的ポート範囲**ポートの数。
- DynamicPortRangeStartPort **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み

動的ポート範囲の開始のポート番号。 値は 1 から 65535 の間である必要があります。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

含まれる名前空間のスコープ内で、このクラスのインスタンスを一意かつ不透明に識別します。

>
> [!重要]名前空間内で一意性を確保するには、**InstanceID** の値を次のパターンで構築する必要があります。
>
> *OrgID*: LocalID*を* する
>
> *OrgID* には、**InstanceID**を定義するビジネス エンティティが所有する、著作権、商標、またはその他の一意の名前を含めるか、認識されたグローバル機関によって割り当てられた登録済み ID である必要があります。 これは、スキーマ クラス名の構造に似ています。 さらに、一意性を確保するには、**InstanceID** の最初のコロンが、*OrgID* と*LocalID*の間にある必要があります。 そのため、 *OrgID* にはコロン (':') を含めてはなりません。
>
> *LocalID* はビジネス エンティティによって選択され、さまざまな基になる実際の要素を識別するために再利用しないでください。
>
> 上記のパターンを使用しない場合、定義エンティティは、結果として得られる **InstanceID** がこの名前空間に対してこのプロバイダーまたは他のプロバイダーによって生成された **InstanceID**で再利用されないようにする必要があります。
>
> 分散管理タスク フォース (DMTF) 定義インスタンスの場合、パターンは、*OrgID* CIM に設定して使用する必要があります。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **PolicyActionName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

このポリシー アクションのわかりやすい名前。

このプロパティは、[**CIM\_PolicyAction**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policyaction)から継承されます。
- PolicyKeywords **の**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

ポリシー オブジェクトを特徴付け/分類するためのキーワードの配列。 キーワードは、次の 2 種類のいずれかです。

- これと他の MOF、または DMTF ホワイト ペーパーで定義されているキーワード。 これらのキーワードは、ベンダーに依存しない、インストールに依存しないポリシー オブジェクトの特徴付け方法を提供します。
- ポリシー オブジェクトを特徴付けするためのインストールに依存するキーワード。 たとえば、"エンジニアリング"、"課金"、"2000 年 12 月のレビュー" などがあります。

この MOF では、**UNKNOWN**、**CONFIGURATION**、**USAGE**、**SECURITY**、**SERVICE**、**MOTIVATIONAL**、**INSTALLATION**、**EVENT**を定義します。 これらの概念はわかりやすいものであり、SLA/ポリシーホワイト ペーパーで詳しく説明されています。 1 つの追加キーワードとして、**POLICY**が定義されています。 このキーワードの役割は、一部の実装では、他の方法では識別できない可能性があるポリシー関連のインスタンスを識別することです。 POLICY  キーワードは、上記で指定した他のキーワードと相互に排他的ではありません。

このプロパティは、[**CIM\_Policy**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policy)から継承されます。
- **PolicyRuleCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

ルール固有のポリシー アクションの場合、このアクションが関連付けられているポリシー ルール オブジェクトの **CreationClassName**。 再利用可能なポリシー アクションの場合は、特別な値 'NO RULE' を使用して、このアクションが再利用可能であり、1 つのポリシー ルールに関連付けられていないことを示す必要があります。

このプロパティは、[**CIM\_PolicyAction**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policyaction)から継承されます。
- **PolicyRuleName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

ルール固有のポリシー アクションの場合、このアクションが関連付けられているポリシー ルール オブジェクトの名前。 再利用可能なポリシー アクションの場合は、特別な値 'NO RULE' を使用して、このアクションが再利用可能であり、1 つのポリシー ルールに関連付けられていないことを示す必要があります。

このプロパティは、[**CIM\_PolicyAction**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policyaction)から継承されます。
- **SystemCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

このポリシー アクションが定義されているスコープ内の System オブジェクトの作成で使用されるクラスまたはサブクラスの名前。

このプロパティは、ポリシー アクションのこのインスタンスが存在するスコープ内の System オブジェクトを識別するのに役立ちます。 ルール固有のポリシー アクションの場合、これはポリシー ルールが定義されているコンテキストのシステムです。 再利用可能なポリシー アクションの場合、これは、アクションを保持する PolicyRepository (System のサブクラス) のインスタンスです。

このプロパティと SystemName 類似プロパティは、System クラスのインスタンスから伝達されたキーを表していません。 代わりに、このクラスのコンテキストで定義されているプロパティです。このプロパティは、ポリシー アクション InPolicyRepository 関連付けを介して直接、または PolicyActionInPolicyRule 集計を介して間接的に、このポリシー アクションが関連付けられている System のインスタンスの値を繰り返します。

このプロパティは、[**CIM\_PolicyAction**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policyaction)から継承されます。
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

このポリシー アクションのスコープが定義されている System オブジェクトの名前。

このプロパティは、ポリシー アクションのこのインスタンスが存在するスコープ内の System オブジェクトの識別を完了します。 ルール固有のポリシー アクションの場合、これはポリシー ルールが定義されているコンテキストのシステムです。 再利用可能なポリシー アクションの場合、これは、アクションを保持する PolicyRepository (System のサブクラス) のインスタンスです。

このプロパティは、[**CIM\_PolicyAction**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policyaction)から継承されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/net-tcpip-classes"} -->
## NetTCPIP プロバイダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/net-tcpip-classes
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このセクションでは、NetTCPIP プロバイダー クラスのリファレンス情報を提供します。

このセクションでは、NetTCPIP **プロバイダー クラス** 参照情報を提供します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/addcertbinding-msft-netiphttpsconfiguration"} -->
## MSFT\_NetIPHttpsConfiguration クラスの AddCertBinding メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/addcertbinding-msft-netiphttpsconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: プロファイルに HTTP SSL 証明書を追加します。

プロファイルに HTTP SSL 証明書を追加します。

### 構文

```mof
uint32 AddCertBinding(
  [in] string  CertificateHash,
  [in] string  ApplicationId,
  [in] string  IpPort,
  [in] string  CertificateStoreName,
  [in] boolean NullEncryption
);
```

### パラメーター

- CertificateHash *の* [in]
    - 未定
- *ApplicationId* [in]
    - 未定
- *IpPort* [in]
    - 未定
- *CertificateStoreName* [in]
    - 未定
- *NullEncryption* [in]
    - 未定

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/disable-msft-netdnstransitionconfiguration"} -->
## MSFT\_NetDnsTransitionConfiguration クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/disable-msft-netdnstransitionconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: DNS 64 をオフにします。

DNS 64 をオフにします。

### 構文

```mof
uint32 Disable(
  [in]  boolean                            PassThru,
  [out] MSFT_NetDnsTransitionConfiguration OutputObject
);
```

### パラメーター

- *PassThru* [in]
    - **OutputObject** パラメーターで DNS64 をオフにした結果として、メソッドが *[MSFT_NetDnsTransitionConfiguration](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionconfiguration)* オブジェクトを出力するかどうかを指定します。
- *OutputObject* [out]
    - DNS64 をオフにした結果として発生する [**MSFT\_NetDnsTransitionConfiguration**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionconfiguration) オブジェクトを受け取ります。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/disable-msft-netnattransitionconfiguration"} -->
## MSFT\_NetNatTransitionConfiguration クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/disable-msft-netnattransitionconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: NAT64 をオフにします。

NAT64 をオフにします。

### 構文

```mof
uint32 Disable(
  [in]  boolean                            PassThru,
  [out] MSFT_NetNatTransitionConfiguration OutputObject
);
```

### パラメーター

- *PassThru* [in]
    - **OutputObject** パラメーターで NAT64 をオフにした結果、メソッドが *[MSFT_NetNatTransitionConfiguration](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netnattransitionconfiguration)* オブジェクトを出力するかどうかを指定します。
- *OutputObject* [out]
    - NAT64 をオフにした結果として発生する [**MSFT\_NetNatTransitionConfiguration**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netnattransitionconfiguration) オブジェクトを受け取ります。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/disableprofile-msft-netiphttpsconfiguration"} -->
## MSFT\_NetIPHttpsConfiguration クラスの DisableProfile メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/disableprofile-msft-netiphttpsconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IP-HTTPs プロファイルの手動アクティブ化をオフにします。

IP-HTTPs プロファイルの手動アクティブ化をオフにします。

### 構文

```mof
uint32 DisableProfile();
```

### パラメーター

このメソッドにはパラメーターがありません。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| ヘッダ | - Rtccore.h |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/enable-msft-netdnstransitionconfiguration"} -->
## MSFT\_NetDnsTransitionConfiguration クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/enable-msft-netdnstransitionconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: DNS64 をオンにします。

DNS64 をオンにします。

### 構文

```mof
uint32 Enable(
  [in]  boolean                            PassThru,
  [out] MSFT_NetDnsTransitionConfiguration OutputObject
);
```

### パラメーター

- *PassThru* [in]
    - **OutputObject** パラメーターで DNS64 をオンにした結果として得た *[MSFT_NetDnsTransitionConfiguration](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionconfiguration)* オブジェクトをメソッドが出力するかどうかを指定します。
- *OutputObject* [out]
    - DNS64 をオンにした結果の [**MSFT\_NetDnsTransitionConfiguration**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionconfiguration) オブジェクトを受け取ります。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/enable-msft-netnattransitionconfiguration"} -->
## MSFT\_NetNatTransitionConfiguration クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/enable-msft-netnattransitionconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: NAT64 をオンにします。

NAT64 をオンにします。

### 構文

```mof
uint32 Enable(
  [in]  boolean                            PassThru,
  [out] MSFT_NetNatTransitionConfiguration OutputObject
);
```

### パラメーター

- *PassThru* [in]
    - **OutputObject** パラメーターで NAT64 をオンにした結果の *[MSFT_NetNatTransitionConfiguration](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netnattransitionconfiguration)* オブジェクトをメソッドが出力するかどうかを指定します。
- *OutputObject* [out]
    - NAT64 をオンにした結果の [**MSFT\_NetNatTransitionConfiguration**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netnattransitionconfiguration) オブジェクトを受け取ります。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/enableprofile-msft-netiphttpsconfiguration"} -->
## MSFT\_NetIPHttpsConfiguration クラスの EnableProfile メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/enableprofile-msft-netiphttpsconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 指定した IP-HTTPs プロファイルを手動でアクティブにします。

指定した IP-HTTPs プロファイルを手動でアクティブにします。

### 構文

```mof
uint32 EnableProfile(
  [in] string Profile
);
```

### パラメーター

- *プロファイル* [入力]
    - アクティブ化する IP-HTTPs プロファイルの名前を指定します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| ヘッダ | - Rtccore.h |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/msft-net6to4configuration"} -->
## MSFT\_Net6to4Configuration クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-net6to4configuration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: すべての 6to4 インターフェイスで共有されるグローバル 6to4 構成を表します。

すべての 6to4 インターフェイスで共有されるグローバル 6to4 構成を表します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetTtCim")]
class MSFT_Net6to4Configuration : MSFT_NetSettingData
{
  string PolicyStore;
  uint32 State;
  uint32 ResolutionInterval;
  string RelayName;
  uint32 RelayState;
};
```

### メンバー

**MSFT\_Net6to4Configuration** クラスには、次の種類のメンバーがあります。

- Methods
- プロパティ

#### メソッド

**MSFT\_Net6to4Configuration** クラスには、次のメソッドがあります。

| Method | 説明 |
| --- | --- |
| [**GetConfig**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/raserverpsprov/getconfigurationversion-ps-remoteaccesslocal) | 指定したポリシー ストアに基づく構成を取得します。 |
| [**Reset**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/reset-msft-net6to4configuration) | 6to4 構成をリセットします。 |

#### プロパティ

**MSFT\_Net6to4Configuration** クラスには、次のプロパティがあります。

- **PolicyStore**
    - - データ型: **string**
- アクセスのタイプ: 読み取り/書き込み

6to4 構成ポリシーの取得元となるストアを指定します。
- **RelayName**
    - - データ型: **string**
- アクセスのタイプ: 読み取り/書き込み

6to4 リレーの名前を指定します。
- **RelayState**
    - - データ型: **uint32**
- アクセスのタイプ: 読み取り/書き込み

次のいずれかの値を使用して、リレーの名前解決の状態について説明します。

- **デフォルト** (0)
- **自動同期** (1)
- **有効** (2)
- **Disabled** (3 )
- **ResolutionInterval**
    - - データ型: **uint32**
- アクセスのタイプ: 読み取り/書き込み

解決の間隔を分単位で指定します。
- **State**
    - - データ型: **uint32**
- アクセスのタイプ: 読み取り/書き込み

次のいずれかの値を使用して、6to4 サービスの状態を指定します。

- **デフォルト** (0)
- **自動同期** (1)
- **有効** (2)
- **Disabled** (3 )

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCIMV2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/msft-net6to4state"} -->
## MSFT\_Net6to4State クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-net6to4state
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: インターフェイスごとの 6to4 構成設定を表します。

インターフェイスごとの 6to4 構成設定を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetTtCim")]
class MSFT_Net6to4State : CIM_ElementSettingData
{
  MSFT_NetIPInterface       REF ManagedElement;
  MSFT_Net6to4Configuration REF SettingData;
};
```

### メンバーズ

**MSFT\_Net6to4State** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_Net6to4State** クラスには、これらのプロパティがあります。

- **ManagedElement**
    - - データ型: **MSFT\_NetIPInterface**
- アクセスの種類: 読み取り/書き込み

6to4 トンネル インターフェイスを指定します。
- **SettingData**
    - - データ型: **MSFT\_Net6to4Configuration**
- アクセスの種類: 読み取り/書き込み

インターフェイスに関連付けられている 6to4 グローバル設定を指定します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCIMV2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionconfiguration"} -->
## MSFT\_NetDnsTransitionConfiguration クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: DNS64 の構成設定を提供します。

DNS64 の構成設定を提供します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetTtCim")]
class MSFT_NetDnsTransitionConfiguration : MSFT_NetSettingData
{
  uint32  State;
  boolean OnlySendAQuery;
  uint32  Latency;
  boolean AlwaysSynthesize;
  string  PrefixMapping[];
  string  ExclusionList[];
  string  SendInterface[];
  string  AcceptInterface[];
};
```

### メンバーズ

**MSFT\_NetDnsTransitionConfiguration** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetDnsTransitionConfiguration** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| を無効にする | DNS 64 をオフにします。 |
| を有効にする | DNS64 をオンにします。 |
| [**リセット**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/reset-msft-netdnstransitionconfiguration) | DNS64 の構成をリセットします。 |

#### プロパティ

**MSFT\_NetDnsTransitionConfiguration** クラスには、これらのプロパティがあります。

- AcceptInterface **を** する
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り/書き込み

受信クエリを受け入れるインターフェイスの名前を指定します。
- **AlwaysSynthesize**
    - - データ型: ブール型
- アクセスの種類: 読み取り/書き込み

A レコードが見つかった場合でも、合成された AAAA 応答を返すかどうかを示します。
- **ExclusionList**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り/書き込み

DNS64 で変換しないアドレスの一覧を指定します。
- **待機時間の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

AAAA レコードと A レコードのクエリ間の遅延をミリ秒単位 (ミリ秒) で示します。
- **OnlySendAQuery**
    - - データ型: ブール型
- アクセスの種類: 読み取り/書き込み

A レコード (32 ビット IPv4 アドレス) に対してのみクエリを送信するか、A レコードのクエリを送信する前に AAAA レコード (128 ビット IPv6 アドレス) のクエリを送信するかを示します。
- PrefixMapping **の**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り/書き込み

IPv4 アドレス範囲から IPv4 プレフィックスへのマッピングを示します。
- **SendInterface**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り/書き込み

送信クエリを送信するインターフェイスの名前を指定します。
- **State**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

DNS64 が有効になっているかどうかを示します。

| 価値 | 意味 |
| --- | --- |
| - **Enabled**<br>- 0 | DNS 64 が有効になっています。 |
| - **Disabled**<br>- 1 | DNS 64 がオフになっています。 |

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitioninterfaceassociation"} -->
## MSFT\_NetDnsTransitionInterfaceAssociation クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitioninterfaceassociation
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: DNS64 設定と受け入れ/送信インターフェイスの間の関連付けを説明します。

DNS64 設定と受け入れ/送信インターフェイスの間の関連付けを説明します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetTtCim")]
class MSFT_NetDnsTransitionInterfaceAssociation : CIM_ElementSettingData
{
  MSFT_NetAdapter                  REF ManagedElement;
  MSFT_NetDnsTransitionSettingData REF SettingData;
};
```

### メンバーズ

**MSFT\_NetDnsTransitionInterfaceAssociation** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetDnsTransitionInterfaceAssociation** クラスには、これらのプロパティがあります。

- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り/書き込み

DNS クエリを送受信するネットワーク インターフェイスを指定します。
- **SettingData**
    - - データ型: **MSFT\_NetDnsTransitionSettingData**
- アクセスの種類: 読み取り/書き込み

このインターフェイスに関連付けられている DNS64 設定を指定します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCIMV2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionmonitoring"} -->
## MSFT\_NetDnsTransitionMonitoring クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionmonitoring
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: DNS64 クエリのカウンターを提供します。

DNS64 クエリのカウンターを提供します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetTtCim")]
class MSFT_NetDnsTransitionMonitoring : MSFT_NetSettingData
{
  uint32 NumAAAAQueriesSucceeded;
  uint32 NumAAAAQueriesFailed;
  uint32 NumAAAAQueriesSynthesized;
  uint32 NumAAAAQueriesIn6ArpaPtr;
  uint32 NumOtherQueriesSucceeded;
  uint32 NumOtherQueriesFailed;
};
```

### メンバーズ

**MSFT\_NetDnsTransitionMonitoring** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetDnsTransitionMonitoring** クラスには、これらのプロパティがあります。

- **NumAAAAQueriesFailed**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

失敗した AAAA クエリの数を示します。
- numAAAAQueriesIn6ArpaPtr **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

変換された PTR (FQDN ポインターを含むレコード) クエリの数を示します。
- numAAAAQueriesSucceeded **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

成功した AAAA (128 ビット IPv6 アドレス) クエリの数を示します。
- numAAAAQueriesSynthesized **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

合成された AAAA クエリの数を示します。
- **NumOtherQueriesFailed**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

失敗した AAAA 以外のクエリの数を示します。
- numOtherQueriesSucceededed **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

成功した AAAA 以外のクエリの数を示します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/msft-netiphttpsconfiguration"} -->
## MSFT\_NetIPHttpsConfiguration クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netiphttpsconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IP over HTTPS (IP-HTTPs) トンネリング プロトコルの構成設定を提供します。

IP over HTTPS (IP-HTTPs) トンネリング プロトコルの構成設定を提供します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetTtCim")]
class MSFT_NetIPHttpsConfiguration : MSFT_NetSettingData
{
  uint32  ConfigurationType;
  uint32  Type;
  uint32  State;
  uint32  AuthMode;
  string  ServerURL;
  string  Profile;
  boolean ProfileActivated;
  boolean StrongCRLRequired;
  string  PolicyStore;
};
```

### メンバーズ

**MSFT\_NetIPHttpsConfiguration** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetIPHttpsConfiguration** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| AddCertBinding[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/addcertbinding-msft-netiphttpsconfiguration) | プロファイルに HTTP SSL 証明書を追加します。 |
| DisableProfile[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/disableprofile-msft-netiphttpsconfiguration) | IP-HTTPs プロファイルの手動アクティブ化をオフにします。 |
| EnableProfile[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/enableprofile-msft-netiphttpsconfiguration) | 指定した IP-HTTPs プロファイルを手動でアクティブにします。 |
| RemoveCertBinding[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/removecertbinding-msft-netiphttpsconfiguration) | プロファイルからすべての HTTP SSL 証明書を削除します。 |
| [**名前の変更**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/rename-msft-netiphttpsconfiguration) | IP-HTTPs プロファイルの名前を変更します。 |
| [**リセット**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/reset-msft-netiphttpsconfiguration) | IP-HTTP の構成をリセットします。 |

#### プロパティ

**MSFT\_NetIPHttpsConfiguration** クラスには、次のプロパティがあります。

- **AuthMode**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

サーバーが着信 IP-HTTPS クライアント接続を認証する必要があるかどうかを示します。

| 価値 | 意味 |
| --- | --- |
| - **なし**<br>- 0 | IP-HTTPS サーバーは、クライアント IP-HTTPS 認証しません。 |
| - 証明書 **の**<br>- 1 | IP-HTTPS サーバーは、クライアント IP-HTTPS 認証するために必要です。 |
- **ConfigurationType**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

このインスタンスの構成の種類を示します。

- **ローカル** (0)
- **GroupPolicy** (1)
- **ProfileGP** (2)
- **PolicyStore**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

この構成オブジェクトを格納するポリシー ストアを示します。
- **プロファイル**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

プロファイルのフレンドリ名を示します。
- **ProfileActivated**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

プロファイルがアクティブかどうかを示します。
- **ServerURL**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

サーバー インターフェイスが HTTP(S) 要求をリッスンする URL、またはクライアント インターフェイスが HTTP(S) 要求を送信する URL を示します。
- **State**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

インターフェイスの状態を示します。

- **既定の** (0)
- **有効** (1)
- **無効** (2)
- StrongCRLRequired **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

強力な署名が証明書失効リスト (CRL) に含まれるかどうかを確認するかどうかを示します。
- **型の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

インターフェイスの種類を示します。

- **クライアント** (0)
- **サーバー** (1)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/msft-netiphttpsstate"} -->
## MSFT\_NetIpHTTPsState クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netiphttpsstate
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: インターフェイスごとの IP-HTTPs 構成設定を表します。

インターフェイスごとの IP-HTTPs 構成設定を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetTtCim")]
class MSFT_NetIpHTTPsState : CIM_ElementSettingData
{
  MSFT_NetIPInterface       REF ManagedElement;
  MSFT_Net6to4Configuration REF SettingData;
  string                        InterfaceStatus;
  uint32                        LastErrorCode;
};
```

### メンバーズ

**MSFT\_NetIpHTTPsState** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetIpHTTPsState** クラスには、これらのプロパティがあります。

- **InterfaceStatus**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

IP-HTTPs インターフェイスの状態を示します。
- LastErrorCode **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

IP-HTTPs インターフェイスで発生した最後のエラーのエラー コードを示します。
- **ManagedElement**
    - - データ型: **MSFT\_NetIPInterface**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド** ("ManagedElement")

関連付けの IP インターフェイスを定義します。
- **SettingData**
    - - データ型: **MSFT\_Net6to4Configuration**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**、**オーバーライド** ("SettingData")

グローバル 6to4 設定を定義します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCIMV2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/msft-netisatapconfiguration"} -->
## MSFT\_NetISATAPConfiguration クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netisatapconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: すべての ISATAP インターフェイス間で共有されるグローバル ISATAP 構成を表します。

すべての ISATAP インターフェイス間で共有されるグローバル ISATAP 構成を表します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetTtCim")]
class MSFT_NetISATAPConfiguration : MSFT_NetSettingData
{
  string PolicyStore;
  uint32 State;
  string Router;
  uint32 ResolutionState;
  uint32 ResolutionInterval;
};
```

### メンバー

**MSFT\_NetISATAPConfiguration** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetISATAPConfiguration** クラスには、これらのメソッドがあります。

| Method | 説明 |
| --- | --- |
| [**GetConfig**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/raserverpsprov/getconfigurationversion-ps-remoteaccesslocal) | 指定したポリシー ストアに基づく構成を取得します。 |

#### プロパティ

**MSFT\_NetISATAPConfiguration** クラスには、これらのプロパティがあります。

- **PolicyStore**
    - - データ型: **string**
- アクセスのタイプ: 読み取り/書き込み

ISATAP 構成ポリシーの取得元となるストアを指定します。
- **ResolutionInterval**
    - - データ型: **uint32**
- アクセスのタイプ: 読み取り/書き込み

解決の間隔を分単位で指定します。
- **ResolutionState**
    - - データ型: **uint32**
- アクセスのタイプ: 読み取り/書き込み

次のいずれかの値を使用して、ISATAP 解決の状態を指定します。

- **デフォルト** (0)
- **自動同期** (1)
- **有効** (2)
- **無効** (3)
- **ルーター**
    - - データ型: **string**
- アクセスのタイプ: 読み取り/書き込み

ISATAP ルーターの名前を指定します。
- **State**
    - - データ型: **uint32**
- アクセスのタイプ: 読み取り/書き込み

次のいずれかの値を使用して、ISATAP サービスの状態について説明します。

- **デフォルト** (0)
- **自動同期** (1)
- **有効** (2)
- **無効** (3)

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCIMV2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/msft-netisatapstate"} -->
## MSFT\_NetISATAPState クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netisatapstate
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: インターフェイスごとの ISATAP 構成設定を表します。

インターフェイスごとの ISATAP 構成設定を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetTtCim")]
class MSFT_NetISATAPState : CIM_ElementSettingData
{
  MSFT_NetIPInterface         REF ManagedElement;
  MSFT_NetISATAPConfiguration REF SettingData;
};
```

### メンバーズ

**MSFT\_NetISATAPState** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetISATAPState** クラスには、これらのプロパティがあります。

- **ManagedElement**
    - - データ型: **MSFT\_NetIPInterface**
- アクセスの種類: 読み取り/書き込み

ISATAP トンネル インターフェイスを指定します。
- **SettingData**
    - - データ型: **MSFT\_NetISATAPConfiguration**
- アクセスの種類: 読み取り/書き込み

このインターフェイスに関連付けられている ISATAP グローバル設定を指定します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCIMV2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/msft-netnattransitionconfiguration"} -->
## MSFT\_NetNatTransitionConfiguration クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netnattransitionconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アドレス変換 (NAT) の構成設定を提供します。

ネットワーク アドレス変換 (NAT) の構成設定を提供します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetTtCim")]
class MSFT_NetNatTransitionConfiguration : MSFT_NetSettingData
{
  string InstanceName;
  uint32 PolicyStore;
  uint32 State;
  string InboundInterface[];
  string OutboundInterface[];
  string PrefixMapping[];
  string IPv4AddressPortPool[];
         TcpMappingTimeout;
};
```

### メンバーズ

**MSFT\_NetNatTransitionConfiguration** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetNatTransitionConfiguration** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| を無効にする | NAT64 をオフにします。 |
| を有効にする | NAT64 をオンにします。 |

#### プロパティ

**MSFT\_NetNatTransitionConfiguration** クラスには、これらのプロパティがあります。

- InboundInterface **の**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り/書き込み

受信インターフェイスの名前を示します。
- **InstanceName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

Windows NAT のこのインスタンスの名前を示します。
- IPv4AddressPortPool **の**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り/書き込み

専用 IPv4 アドレス プールおよびポート範囲にあるアドレスとポートを示します。
- **OutboundInterface**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り/書き込み

送信インターフェイスの名前を示します。
- **PolicyStore**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

この構成オブジェクトを格納するストアを指定します。

- **PersistentStore** (0)
- **ActiveStore** (1)
- PrefixMapping **の**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り/書き込み

IPv4 アドレス範囲を IPv6 プレフィックスにマップする方法を示します。
- **State**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

NAT が有効になっているかどうかを示します。

| 価値 | 意味 |
| --- | --- |
| - **Disabled**<br>- 0 | NAT がオフになっています。 |
| - **Enabled**<br>- 1 | NAT が有効になっています。 |
- TcpMappingTimeout **の**
    - - アクセスの種類: 読み取り/書き込み

確立された TCP セッションがタイムアウトするまでアイドル状態を維持できる時間を示します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/msft-netnattransitioninterfaceassociation"} -->
## MSFT\_NetNatTransitionInterfaceAssociation クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netnattransitioninterfaceassociation
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: NAT64 設定と受信/送信インターフェイスの間の関連付けを説明します。

NAT64 設定と受信/送信インターフェイスの間の関連付けを説明します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetTtCim")]
class MSFT_NetNatTransitionInterfaceAssociation : CIM_ElementSettingData
{
  MSFT_NetAdapter                  REF ManagedElement;
  MSFT_NetNatTransitionSettingData REF SettingData;
};
```

### メンバーズ

**MSFT\_NetNatTransitionInterfaceAssociation** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetNatTransitionInterfaceAssociation** クラスには、これらのプロパティがあります。

- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り/書き込み

DNS クエリの送受信に使用するネットワーク インターフェイスを指定します。
- **SettingData**
    - - データ型: **MSFT\_NetNatTransitionSettingData**
- アクセスの種類: 読み取り/書き込み

このインターフェイスに関連付けられている NAT64 設定を定義します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCIMV2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/msft-netnattransitionmonitoring"} -->
## MSFT\_NetNatTransitionMonitoring クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netnattransitionmonitoring
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: NAT の現在のアクティブなセッションについて説明します。

NAT の現在のアクティブなセッションについて説明します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetTtCim")]
class MSFT_NetNatTransitionMonitoring : MSFT_NetSettingData
{
  uint32 TransportProtocol;
  string InboundAddress;
  string OutboundAddress;
  string NatOutboundAddress;
};
```

### メンバーズ

**MSFT\_NetNatTransitionMonitoring** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetNatTransitionMonitoring** クラスには、これらのプロパティがあります。

- InboundAddress **を** する
    - - データ型: 文字列
- アクセスの種類: 読み取り/書き込み

受信アドレスとポートを指定します。
- NatOutboundAddress **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り/書き込み

NAT 送信アドレスとポートを指定します。
- outboundAddress **を** する
    - - データ型: 文字列
- アクセスの種類: 読み取り/書き込み

送信アドレスとポートを指定します。
- **TransportProtocol**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

変換するトランスポート プロトコルを指定します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCIMV2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/msft-netsettingdata-nettcim"} -->
## MSFT\_NetSettingData クラス (NetTtCim) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netsettingdata-nettcim
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT\_Net6to4Configuration、MSFT\_NetDnsTransitionConfiguration、MSFT\_NetDnsTransitionMonitoring、MSFT\_NetIPHttpsConfiguration、MSFT\_NetISATAPConfiguration、MSFT\_NetNatTransitionConfiguration、MSFT\_NetNatTransitionMonitoring、MSFT\_NetTeredoConfiguration などのネットワーク設定データを含むクラスの基本クラスを定義します。

[**MSFT\_Net6to4Configuration**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-net6to4configuration)、[**MSFT\_NetDnsTransitionConfiguration**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionconfiguration)、[**MSFT\_NetDnsTransitionMonitoring**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionmonitoring)、[**MSFT\_NetIPHttpsConfiguration**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netiphttpsconfiguration)、[**MSFT\_NetISATAPConfiguration**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netisatapconfiguration)、[**MSFT\_NetNatTransitionConfiguration**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netnattransitionconfiguration)、[**MSFT\_NetNatTransitionMonitoring**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netnattransitionmonitoring)、[**MSFT\_NetTeredoConfiguration**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netteredoconfiguration)などのネットワーク設定データを含むクラスの基底クラスを定義します。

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
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/msft-netteredoconfiguration"} -->
## MSFT\_NetTeredoConfiguration クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netteredoconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: すべての Teredo インターフェイス間で共有されるグローバル Teredo 構成を表します。

すべての Teredo インターフェイス間で共有されるグローバル Teredo 構成を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetTtCim")]
class MSFT_NetTeredoConfiguration : MSFT_NetSettingData
{
  string     PolicyStore;
  uint32     Type;
  string     ServerName;
  uint32 REF msft_netteredoconfiguration;
  uint32     ClientPort;
  boolean    ServerShunt;
  string     ServerVirtualIP;
  boolean    DefaultQualified;
};
```

### メンバーズ

**MSFT\_NetTeredoConfiguration** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetTeredoConfiguration** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| [**リセット**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/reset-msft-netteredoconfiguration) | Teredo 構成をリセットします。 |

#### プロパティ

**MSFT\_NetTeredoConfiguration** クラスには、これらのプロパティがあります。

- **ClientPort**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

クライアントの UDP ポートを指定します。
- DefaultQualified **の**
    - - データ型: ブール型
- アクセスの種類: 書き込み専用

Teredo を通信の準備完了として設定します。これは、修飾と呼ばれるプロセスです。 既定では、Teredo は使用されていないときに休止状態になります。認定プロセスは、休止状態からそれを引き出します。
- **msft\_netteredoconfiguration**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

クライアントの更新間隔を秒単位で指定します。
- **PolicyStore**
    - - データ型: 文字列
- アクセスの種類: 読み取り/書き込み

Teredo 構成ポリシーの取得元となるストアを指定します。
- **ServerName**
    - - データ型: 文字列
- アクセスの種類: 読み取り/書き込み

Teredo サーバーの名前または IPv4 アドレスを指定します。
- **ServerShunt**
    - - データ型: ブール型
- アクセスの種類: 読み取り/書き込み

Teredo サーバーの Teredo Relay 機能で高スループットのためにトンネル ミニポートと IPv4 ルーティング層をバイパスするかどうかを示します。
- **ServerVirtualIP**
    - - データ型: 文字列
- アクセスの種類: 読み取り/書き込み

サーバー仮想 IP の IPv4 アドレスを表します。 Teredo クライアントとして実行している場合は適用されません。
- **型の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

次のいずれかの値を使用して Teredo サービスについて説明します。

- 既定  (0)
- **リレー** (1)
- **クライアント** (2)
- **サーバー** (3)
- **無効** (4)
- 自動**の ** (5)
- **enterpriseclient** (6)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCIMV2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/msft-netteredostate"} -->
## MSFT\_NetTeredoState クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netteredostate
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: インターフェイスごとの Teredo 構成設定を表します。

インターフェイスごとの Teredo 構成設定を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetTtCim")]
class MSFT_NetTeredoState : CIM_ElementSettingData
{
  MSFT_NetIPInterface         REF ManagedElement;
  MSFT_NetTeredoConfiguration REF SettingData;
  string                          State;
  string                          Error;
};
```

### メンバーズ

**MSFT\_NetTeredoState** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetTeredoState** クラスには、これらのプロパティがあります。

- **エラー**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

Teredo インターフェイスのエラーを指定します。
- **ManagedElement**
    - - データ型: **MSFT\_NetIPInterface**
- アクセスの種類: 読み取り/書き込み

Teredo トンネル インターフェイスを指定します。
- **SettingData**
    - - データ型: **MSFT\_NetTeredoConfiguration**
- アクセスの種類: 読み取り/書き込み

このインターフェイスに関連付けられている Teredo グローバル設定を指定します。
- **State**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

Teredo インターフェイスの状態を指定します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCIMV2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/network-transition-classes"} -->
## NetTtCim プロバイダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/network-transition-classes
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このセクションでは、NetTtCim.mof で定義され、NetTtCim.dllで実装される NetTtCim プロバイダー クラスのリファレンス情報を提供します。

このセクションでは、NetTtCim.mof で定義され、NetTtCim.dllで実装 **NetTtCim** プロバイダー クラスのリファレンス情報を提供します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/removecertbinding-msft-netiphttpsconfiguration"} -->
## MSFT\_NetIPHttpsConfiguration クラスの RemoveCertBinding メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/removecertbinding-msft-netiphttpsconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: プロファイルからすべての HTTP SSL 証明書を削除します。

プロファイルからすべての HTTP SSL 証明書を削除します。

### 構文

```mof
uint32 RemoveCertBinding();
```

### パラメーター

このメソッドにはパラメーターがありません。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/rename-msft-netiphttpsconfiguration"} -->
## MSFT\_NetIPHttpsConfiguration クラスの名前変更メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/rename-msft-netiphttpsconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IP-HTTPs プロファイルの名前を変更します。

IP-HTTPs プロファイルの名前を変更します。

### 構文

```mof
uint32 Rename(
  [in]  string                       NewName,
  [in]  boolean                      PassThru,
  [out] MSFT_NetIPHttpsConfiguration OutputObject
);
```

### パラメーター

- *NewName* [in]
    - プロファイルの新しい名前を指定します。
- *PassThru* [in]
    - *OutputObject* パラメーターで、名前が変更されたプロファイルを表すオブジェクトをメソッドが出力するかどうかを指定します。
- *OutputObject* [out]
    - 名前が変更されたプロファイルの [**MSFT\_NetIPHttpsConfiguration**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netiphttpsconfiguration) オブジェクトを受け取ります。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/reset-msft-net6to4configuration"} -->
## MSFT\_Net6to4Configuration クラスの Reset メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/reset-msft-net6to4configuration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 6to4 構成をリセットします。

6to4 構成をリセットします。

### 構文

```mof
uint32 Reset(
  [in]  boolean                   State,
  [in]  boolean                   AutoSharing,
  [in]  boolean                   RelayName,
  [in]  boolean                   RelayState,
  [in]  boolean                   ResolutionInterval,
  [in]  boolean                   PassThru,
  [out] MSFT_Net6to4Configuration OutputObject
);
```

### パラメーター

- *状態* [in]
    - **MSFT\_Net6to4Configuration** オブジェクトの [State](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-net6to4configuration) プロパティをリセットするかどうかを指定します。
- 自動共有 *の* [入力]
    - **MSFT\_Net6to4Configuration** オブジェクトの [AutoSharing](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-net6to4configuration) プロパティをリセットするかどうかを指定します。
- *RelayName* [in]
    - **MSFT\_Net6to4Configuration** オブジェクトの [RelayName](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-net6to4configuration) プロパティをリセットするかどうかを指定します。
- *RelayState* [in]
    - **MSFT\_Net6to4Configuration** オブジェクトの [RelayState](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-net6to4configuration) プロパティをリセットするかどうかを指定します。
- *ResolutionInterval* [in]
    - **MSFT\_Net6to4Configuration** オブジェクトの [Resolution](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-net6to4configuration) プロパティをリセットするかどうかを指定します。
- *PassThru* [in]
    - *OutputObject* パラメーターで、リセット 6to4 構成を表すオブジェクトをメソッドが出力するかどうかを指定します。
- *OutputObject* [out]
    - リセット [**MSFT\_Net6to4Configuration**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-net6to4configuration) オブジェクトを受け取ります。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/reset-msft-netdnstransitionconfiguration"} -->
## MSFT\_NetDnsTransitionConfiguration クラスの Reset メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/reset-msft-netdnstransitionconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: DNS64 の構成をリセットします。

DNS64 の構成をリセットします。

### 構文

```mof
uint32 Reset(
  [in]  boolean                            State,
  [in]  boolean                            OnlySendAQuery,
  [in]  boolean                            Latency,
  [in]  boolean                            AlwaysSynthesize,
  [in]  boolean                            PrefixMapping,
  [in]  boolean                            SendInterface,
  [in]  boolean                            AcceptInterface,
  [in]  boolean                            PassThru,
  [out] MSFT_NetDnsTransitionConfiguration OutputObject
);
```

### パラメーター

- *状態* [in]
    - **MSFT\_NetDnsTransitionConfiguration** オブジェクトの [State](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionconfiguration) プロパティをリセットするかどうかを示します。
- *OnlySendAQuery* [in]
    - **MSFT\_NetDnsTransitionConfiguration** オブジェクトの [OnlySendAQuery](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionconfiguration) プロパティをリセットするかどうかを示します。
- *待機時間の* [in]
    - **MSFT\_NetDnsTransitionConfiguration** オブジェクトの [Latency](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionconfiguration) プロパティをリセットするかどうかを示します。
- *AlwaysSynthesize* [in]
    - **MSFT\_NetDnsTransitionConfiguration** オブジェクトの [AlwaysSynthesize](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionconfiguration) プロパティをリセットするかどうかを示します。
- *PrefixMapping* [in]
    - **MSFT\_NetDnsTransitionConfiguration** オブジェクトの [PrefixMapping](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionconfiguration) プロパティをリセットするかどうかを示します。
- *SendInterface* [in]
    - **MSFT\_NetDnsTransitionConfiguration** オブジェクトの [SendInterface](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionconfiguration) プロパティをリセットするかどうかを示します。
- *AcceptInterface* [in]
    - **MSFT\_NetDnsTransitionConfiguration** オブジェクトの [AcceptInterface](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionconfiguration) プロパティをリセットするかどうかを示します。
- *PassThru* [in]
    - *OutputObject* パラメーターで、リセット DNS64 構成を表すオブジェクトをメソッドが出力するかどうかを指定します。
- *OutputObject* [out]
    - リセット [**MSFT\_NetDnsTransitionConfiguration**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netdnstransitionconfiguration) オブジェクトを受け取ります。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/reset-msft-netiphttpsconfiguration"} -->
## MSFT\_NetIPHttpsConfiguration クラスの Reset メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/reset-msft-netiphttpsconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IP-HTTP の構成をリセットします。

IP-HTTP の構成をリセットします。

### 構文

```mof
uint32 Reset(
  [in]  boolean                      State,
  [in]  boolean                      AuthMode,
  [in]  boolean                      StrongCRLRequired,
  [in]  boolean                      PassThru,
  [out] MSFT_NetIPHttpsConfiguration OutputObject
);
```

### パラメーター

- *状態* [in]
    - **MSFT\_NetIPHttpsConfiguration** オブジェクトの [State](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netiphttpsconfiguration) プロパティをリセットするかどうかを指定します。
- *AuthMode* [in]
    - **MSFT\_NetIPHttpsConfiguration** オブジェクトの [AuthMode](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netiphttpsconfiguration) プロパティをリセットするかどうかを指定します。
- *StrongCRLRequired* [in]
    - **MSFT\_NetIPHttpsConfiguration** オブジェクト [StrongCRLRequired](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netiphttpsconfiguration) プロパティをリセットするかどうかを指定します。
- *PassThru* [in]
    - *OutputObject* パラメーターで、リセット IP-HTTPs 構成を表すオブジェクトをメソッドが出力するかどうかを指定します。
- *OutputObject* [out]
    - リセット [**MSFT\_NetIPHttpsConfiguration**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netiphttpsconfiguration) オブジェクトを受け取ります。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/reset-msft-netisatapconfiguration"} -->
## MSFT\_NetISATAPConfiguration クラスの Reset メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/reset-msft-netisatapconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ISATAP 構成をリセットします。

ISATAP 構成をリセットします。

### 構文

```mof
uint32 Reset(
  [in]  boolean                     State,
  [in]  boolean                     Router,
  [in]  boolean                     ResolutionState,
  [in]  boolean                     ResolutionInterval,
  [in]  boolean                     PassThru,
  [out] MSFT_NetISATAPConfiguration OutputObject
);
```

### パラメーター

- *状態* [in]
    - **MSFT\_NetISATAPConfiguration** オブジェクトの [State](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netisatapconfiguration) プロパティをリセットするかどうかを指定します。
- *ルーター* [入力]
    - **MSFT\_NetISATAPConfiguration** オブジェクトの [Router](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netisatapconfiguration) プロパティをリセットするかどうかを指定します。
- *ResolutionState* [in]
    - **MSFT\_NetISATAPConfiguration** オブジェクトの [ResolutionState](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netisatapconfiguration) プロパティをリセットするかどうかを指定します。
- *ResolutionInterval* [in]
    - **MSFT\_NetISATAPConfiguration** オブジェクトの [ResolutionInterval](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netisatapconfiguration) プロパティをリセットするかどうかを指定します。
- *PassThru* [in]
    - *OutputObject* パラメーターで、リセット ISATAP 構成を表すオブジェクトをメソッドが出力するかどうかを指定します。
- *OutputObject* [out]
    - リセット [**MSFT\_NetISATAPConfiguration**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netisatapconfiguration) オブジェクトを受け取ります。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netttcimprov/reset-msft-netteredoconfiguration"} -->
## MSFT\_NetTeredoConfiguration クラスの Reset メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/reset-msft-netteredoconfiguration
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: Teredo 構成をリセットします。

Teredo 構成をリセットします。

### 構文

```mof
uint32 Reset(
  [in]  boolean                     Type,
  [in]  boolean                     ServerName,
  [in]  boolean RefreshInterval     In,
  [in]  boolean                     ServerVirtualIP,
  [in]  boolean                     DefaultQualified,
  [in]  boolean                     ServerShunt,
  [in]  boolean                     PassThru,
  [out] MSFT_NetTeredoConfiguration OutputObject
);
```

### パラメーター

- *Type [in]*
    - **MSFT\_NetTeredoConfiguration** オブジェクトの [Type](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netteredoconfiguration) プロパティをリセットするかどうかを指定します。
- *ServerName* [in]
    - **MSFT\_NetTeredoConfiguration** オブジェクトの [ServerName](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netteredoconfiguration) プロパティをリセットするかどうかを指定します。
- *In* [in]
    - **MSFT\_NetTeredoConfiguration** オブジェクトの [RefreshInterval](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netteredoconfiguration) プロパティをリセットするかどうかを指定します。
- *ServerVirtualIP* [in]
    - **MSFT\_NetTeredoConfiguration** オブジェクトの [ServerVirtualIP](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netteredoconfiguration) プロパティをリセットするかどうかを指定します。
- *DefaultQualified* [in]
    - **MSFT\_NetTeredoConfiguration** オブジェクトの [DefaultQualified](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netteredoconfiguration) プロパティをリセットするかどうかを指定します。
- *ServerShunt* [in]
    - **MSFT\_NetTeredoConfiguration** オブジェクトの [ServerShunt](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netteredoconfiguration) プロパティをリセットするかどうかを指定します。
- *PassThru* [in]
    - *OutputObject* パラメーターのリセット Teredo 構成を表すオブジェクトをメソッドが出力するかどうかを指定します。
- *OutputObject* [out]
    - リセット [**MSFT\_NetTeredoConfiguration**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/msft-netteredoconfiguration) オブジェクトを受け取ります。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetTtCim.mof |
| DLL | - NetTtCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netconsecrule"} -->
## MSFT\_NetConSecRule クラスの CloneObject メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netconsecrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このルールをコピーします。

このルールをコピーします。

### 構文

```mof
uint32 CloneObject(
  [in] string NewName,
  [in] string NewPolicyStore,
  [in] string NewGPOSession
);
```

### パラメーター

- *NewName* [in]
    - ルールの新しい名前。
- *NewPolicyStore* [in]
    - ルールの新しいポリシー ストア。
- *NewGPOSession* [in]
    - 規則の新しい GPOSession。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netfirewallrule"} -->
## MSFT\_NetFirewallRule クラスの CloneObject メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netfirewallrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このルールをコピーします。

このルールをコピーします。

### 構文

```mof
uint32 CloneObject(
  [in] string NewName,
  [in] string NewPolicyStore,
  [in] string NewGPOSession
);
```

### パラメーター

- *NewName* [in]
    - ルールの新しい名前。
- *NewPolicyStore* [in]
    - ルールの新しいポリシー ストア。
- *NewGPOSession* [in]
    - 規則の新しい GPOSession。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netikemmcryptoset"} -->
## MSFT\_NetIKEMMCryptoSet クラスの CloneObject メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netikemmcryptoset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このセットをコピーします。

このセットをコピーします。

### 構文

```mof
uint32 CloneObject(
  [in] string NewName,
  [in] string NewID,
  [in] string NewPolicyStore,
  [in] string NewGPOSession
);
```

### パラメーター

- *NewName* [in]
    - セットの新しい名前。
- *NewID* [in]
    - セットの新しい ID。
- *NewPolicyStore* [in]
    - セットの新しいポリシー ストア。
- *NewGPOSession* [in]
    - セットの新しい GPOSession。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netikep1authset"} -->
## MSFT\_NetIKEP1AuthSet クラスの CloneObject メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netikep1authset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このセットをコピーします。

このセットをコピーします。

### 構文

```mof
uint32 CloneObject(
  [in] string NewName,
  [in] string NewID,
  [in] string NewPolicyStore,
  [in] string NewGPOSession
);
```

### パラメーター

- *NewName* [in]
    - セットの新しい名前。
- *NewID* [in]
    - セットの新しい ID。
- *NewPolicyStore* [in]
    - セットの新しいポリシー ストア。
- *NewGPOSession* [in]
    - セットの新しい GPOSession。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netikep2authset"} -->
## MSFT\_NetIKEP2AuthSet クラスの CloneObject メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netikep2authset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このセットをコピーします。

このセットをコピーします。

### 構文

```mof
uint32 CloneObject(
  [in] string NewName,
  [in] string NewID,
  [in] string NewPolicyStore,
  [in] string NewGPOSession
);
```

### パラメーター

- *NewName* [in]
    - セットの新しい名前。
- *NewID* [in]
    - セットの新しい ID。
- *NewPolicyStore* [in]
    - セットの新しいポリシー ストア。
- *NewGPOSession* [in]
    - セットの新しい GPOSession。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netikeqmcryptoset"} -->
## MSFT\_NetIKEQMCryptoSet クラスの CloneObject メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netikeqmcryptoset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このセットをコピーします。

このセットをコピーします。

### 構文

```mof
uint32 CloneObject(
  [in] string NewName,
  [in] string NewID,
  [in] string NewPolicyStore,
  [in] string NewGPOSession
);
```

### パラメーター

- *NewName* [in]
    - セットの新しい名前。
- *NewID* [in]
    - セットの新しい ID。
- *NewPolicyStore* [in]
    - セットの新しいポリシー ストア。
- *NewGPOSession* [in]
    - セットの新しい GPOSession。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netmainmoderule"} -->
## MSFT\_NetMainModeRule クラスの CloneObject メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netmainmoderule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このルールをコピーします。

このルールをコピーします。

### 構文

```mof
uint32 CloneObject(
  [in] string NewName,
  [in] string NewPolicyStore,
  [in] string NewGPOSession
);
```

### パラメーター

- *NewName* [in]
    - ルールの新しい名前。
- *NewPolicyStore* [in]
    - ルールの新しいポリシー ストア。
- *NewGPOSession* [in]
    - 規則の新しい GPOSession。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/disable-msft-netconsecrule"} -->
## MSFT\_NetConSecRule クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/disable-msft-netconsecrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このルールを無効にします。

このルールを無効にします。

### 構文

```mof
uint32 Disable();
```

### パラメーター

このメソッドにはパラメーターがありません。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/disable-msft-netfirewallhypervrule"} -->
## MSFT_NetFirewallHyperVRule クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/disable-msft-netfirewallhypervrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2024-05-16
- Summary: このルールを無効にします。

このルールを無効にします。

### 構文

```mof
uint32 Disable();
```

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/disable-msft-netfirewallrule"} -->
## MSFT\_NetFirewallRule クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/disable-msft-netfirewallrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このルールを無効にします。

このルールを無効にします。

### 構文

```mof
uint32 Disable();
```

### パラメーター

このメソッドにはパラメーターがありません。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/disable-msft-netmainmoderule"} -->
## MSFT\_NetMainModeRule クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/disable-msft-netmainmoderule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このルールを無効にします。

このルールを無効にします。

### 構文

```mof
uint32 Disable();
```

### パラメーター

このメソッドにはパラメーターがありません。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/enable-msft-netconsecrule"} -->
## MSFT\_NetConSecRule クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/enable-msft-netconsecrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このルールを有効にします。

このルールを有効にします。

### 構文

```mof
uint32 Enable();
```

### パラメーター

このメソッドにはパラメーターがありません。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/enable-msft-netfirewallhypervrule"} -->
## MSFT_NetFirewallHyperVRule クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/enable-msft-netfirewallhypervrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2024-05-16
- Summary: このルールを有効にします。

このルールを有効にします。

### 構文

```mof
uint32 Enable();
```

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/enable-msft-netfirewallrule"} -->
## MSFT\_NetFirewallRule クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/enable-msft-netfirewallrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このルールを有効にします。

このルールを有効にします。

### 構文

```mof
uint32 Enable();
```

### パラメーター

このメソッドにはパラメーターがありません。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/enable-msft-netmainmoderule"} -->
## MSFT\_NetMainModeRule クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/enable-msft-netmainmoderule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このルールを有効にします。

このルールを有効にします。

### 構文

```mof
uint32 Enable();
```

### パラメーター

このメソッドにはパラメーターがありません。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/enumeratefull-msft-netconsecrule"} -->
## MSFT\_NetConSecRule クラスの EnumerateFull メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/enumeratefull-msft-netconsecrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: すべての接続セキュリティ規則の依存部分を列挙します。

すべての接続セキュリティ規則の依存部分を列挙します。

### 構文

```mof
uint32 EnumerateFull(
  [out] string Dependents[]
);
```

### パラメーター

- *依存* [out]
    - このメソッドから制御が戻るときに、依存部分の配列が格納されます。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/enumeratefull-msft-netfirewallhypervrule"} -->
## MSFT_NetFirewallHyperVRule クラスの EnumerateFull メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/enumeratefull-msft-netfirewallhypervrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2024-05-16
- Summary: すべてのルールのすべてのフィールドを列挙します。

すべてのルールのすべてのフィールドを列挙します。

### 構文

```mof
uint32 EnumerateFull
(
  [stream, out, EmbeddedInstance("CIM_ManagedSystemElement")] string Dependents[]
);
```

### パラメーター

`EnumerateFull` [stream, out, EmbeddedInstance("CIM\_ManagedSystemElement")]

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/enumeratefull-msft-netfirewallrule"} -->
## MSFT\_NetFirewallRule クラスの EnumerateFull メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/enumeratefull-msft-netfirewallrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: すべてのWindowsファイアウォール規則の依存部分を列挙します。

すべてのWindowsファイアウォール規則の依存部分を列挙します。

### 構文

```mof
uint32 EnumerateFull(
  [out] string Dependents[]
);
```

### パラメーター

- *依存* [out]
    - このメソッドから制御が戻るときに、依存部分の配列が格納されます。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/find-msft-netconsecrule"} -->
## MSFT\_NetConSecRule クラスのメソッドを検索する - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/find-msft-netconsecrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 指定した接続セキュリティ規則を取得します。

指定した接続セキュリティ規則を取得します。

### 構文

```mof
uint32 Find(
  [in]  string             LocalAddress,
  [in]  string             RemoteAddress,
  [in]  string             Protocol,
  [in]  uint16             LocalPort,
  [in]  uint16             RemotePort,
  [out] MSFT_NetConSecRule CmdletOutput[]
);
```

### パラメーター

- *LocalAddress* [in]
    - 規則で指定されたローカル アドレス。
- *RemoteAddress* [in]
    - 規則で指定されたリモート アドレス。
- *プロトコル* [in]
    - 規則のプロトコル。
- *LocalPort* [in]
    - 規則で指定されたローカル ポート。
- *RemotePort* [in]
    - 規則で指定されたリモート ポート。
- *CmdletOutput* [out]
    - 取得したルールを受け取る [**MSFT\_NetConSecRule**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netconsecrule) オブジェクト。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netaddressfilter"} -->
## MSFT\_NetAddressFilter クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netaddressfilter
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アドレス フィルターを表します。

ネットワーク アドレス フィルターを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetAddressFilter : CIM_FilterEntryBase
{
  string   RemoteAddress[];
  string   LocalAddress[];
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  string   Name;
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

**MSFT\_NetAddressFilter** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetAddressFilter** クラスには、次のメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| [**QueryIsolationType**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/queryisolationtype-msft-netaddressfilter) | 指定したネットワーク アドレスがイントラネットまたはインターネット ネットワークを指しているかどうかを判断します。 |

#### プロパティ

**MSFT\_NetAddressFilter** クラスには、これらのプロパティがあります。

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
- **LocalAddress**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

アドレス、サブネット、範囲、または一部のトークンの配列: Any、LocalSubnet、DefaultGateway、DHCP、WINS、DNS、インターネット、イントラネット、IntranetRemoteAccess、PlayToTargets。 'Any' キーワードは単独でのみ使用できます。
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
- RemoteAddress **の**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

アドレス、サブネット、範囲、または一部のトークンの配列: Any、LocalSubnet、DefaultGateway、DHCP、WINS、DNS、インターネット、イントラネット、IntranetRemoteAccess、PlayToTargets。 'Any' キーワードは単独でのみ使用できます。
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netapplicationfilter"} -->
## MSFT\_NetApplicationFilter クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netapplicationfilter
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: トラフィックを送受信しているローカル アプリケーションに基づいてトラフィックをフィルター処理します。

トラフィックを送受信しているローカル アプリケーションに基づいてトラフィックをフィルター処理します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetApplicationFilter : CIM_FilterEntryBase
{
  string   AppPath;
  string   Package;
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

**MSFT\_NetApplicationFilter** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetApplicationFilter** クラスには、これらのプロパティがあります。

- **AppPath**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

フィルター処理するトラフィックを含む実行可能ファイルのパスとファイル名。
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
- **パッケージ**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

SID として指定された、この規則が適用されるアプリケーション パッケージ。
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netconsecrule"} -->
## MSFT\_NetConSecRule クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netconsecrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 接続セキュリティ規則。

接続セキュリティ規則。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetConSecRule : MSFT_NetSARule
{
  uint16  Mode;
  boolean AllowSetKey;
  boolean AllowWatchKey;
  uint32  MaxReturnPathLifetimeSeconds;
  uint16  InboundSecurity;
  uint16  OutboundSecurity;
  uint16  KeyModule;
  boolean RequireAuthorization;
  string  Users;
  string  Machines;
  string  LocalTunnelEndpoint[];
  string  RemoteTunnelEndpointDNSName;
  string  RemoteTunnelEndpoint[];
  boolean BypassTunnelIfEncrypted;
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

**MSFT\_NetConSecRule** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetConSecRule** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| CloneObject[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netconsecrule) | このルールをコピーします。 |
| を無効にする | このルールを無効にします。 |
| を有効にする | このルールを有効にします。 |
| [**EnumerateFull**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/enumeratefull-msft-netconsecrule) | すべてのルールのすべての部分を列挙する |
| [**検索**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/find-msft-netconsecrule) | 指定した接続セキュリティ規則を取得します。 |
| [**名前の変更**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/rename-msft-netconsecrule) | このルールの名前を変更します。 |
| SetPolicyDelta[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/setpolicydelta-msft-netconsecrule) | IPsec ポリシーのデルタを適用する |
| [**SyncPolicyDelta**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/syncpolicydelta-msft-netconsecrule) | IPsec ポリシーを同期する |

#### プロパティ

**MSFT\_NetConSecRule** クラスには、これらのプロパティがあります。

- AllowSetKey **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

信頼された中継局に、この規則によって作成された SA のキーの設定を許可するかどうか。
- AllowWatchKey **を** する
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

この SA の暗号化キーが変更されたときに信頼された中継局に通知を受け取れるようにするかどうかを指定します。
- **BypassTunnelIfEncrypted**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

トンネルをバイパスするために既に暗号化されているトラフィックを許可します。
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
- InboundSecurity **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

受信トラフィックに対してセキュリティをどの程度積極的に適用するかを決定します。

- **Never** (0)
- **要求** (1)
- が必要です (2)
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

PolicyStore 内でこのインスタンスを一意に識別する文字列。
- **KeyModule**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

使用するキー モジュール。

- **IKEv1** (0x1)
- **IKEv2** (0x4)
- **AuthIP** (0x2)
- **LocalTunnelEndpoint**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

ローカル トンネル エンドポイント アドレス。
- **Machines**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

SDDL 文字列として指定された、トランスポート モードの許可されたマシン。
- **MainModeCryptoSet**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

メイン モードに使用する MainModeCryptoSet の InstanceID。
- **必須**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **MaxReturnPathLifetimeSeconds**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

転送パス全体でこの規則によって作成された SA の最大有効期間 (秒単位)。
- **モードの**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

使用する必要がある IPsec カプセル化モード。

- **トランスポート モード** (1)
- **トンネル モード** (2)
- OutboundSecurity **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

送信トラフィックに対してセキュリティをどの程度積極的に適用するかを決定します。

- **Never** (0)
- **要求** (1)
- が必要です (2)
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

- **任意の** (0)
- **パブリック** (0x4)
- **プライベート** (0x2)
- **ドメイン** (0x1)
- QuickModeCryptoSet **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

クイック モードに使用する QuickModeCryptoSet の InstanceID。
- RemoteTunnelEndpoint **の**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

リモート トンネル エンドポイント。
- **RemoteTunnelEndpointDNSName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

許可されたリモート エンドポイントの一覧に解決される Fully-Qualified ドメイン名。 存在する場合、RemoteEndpoint の値は最初に使用されますが、この名前が解決されるすべての IP アドレスに置き換えられます。
- RequireAuthorization **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

エンドポイントの承認が必要です。 承認リストは、IPsec グローバルの一部です。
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
- **ユーザー**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

SDDL 文字列として指定された、トランスポート モードの承認されたユーザー。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netconsecruleemauthset"} -->
## MSFT\_NetConSecRuleEMAuthSet クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netconsecruleemauthset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 接続セキュリティ規則をフェーズ 2 認証セットに関連付けます。

接続セキュリティ規則をフェーズ 2 認証セットに関連付けます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetConSecRuleEMAuthSet : MSFT_NetSARuleEMAuth
{
  MSFT_NetConSecRule   REF GroupComponent;
  MSFT_NetIKEP2AuthSet REF PartComponent;
  uint16                   ActionOrder;
};
```

### メンバーズ

**MSFT\_NetConSecRuleEMAuthSet** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetConSecRuleEMAuthSet** クラスには、これらのプロパティがあります。

- **ActionOrder**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **GroupComponent**
    - - データ型: **MSFT\_NetConSecRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

接続セキュリティ規則。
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netconsecrulefilterbyaddress"} -->
## MSFT\_NetConSecRuleFilterByAddress クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netconsecrulefilterbyaddress
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: アドレスで接続セキュリティ規則をフィルター処理します。

アドレスで接続セキュリティ規則をフィルター処理します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetConSecRuleFilterByAddress : MSFT_NetConSecRuleFilters
{
  MSFT_NetConSecRule    REF GroupComponent;
  MSFT_NetAddressFilter REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetConSecRuleFilterByAddress** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetConSecRuleFilterByAddress** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetConSecRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

フィルター処理される接続セキュリティ規則。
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netconsecrulefilterbyinterface"} -->
## MSFT\_NetConSecRuleFilterByInterface クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netconsecrulefilterbyinterface
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: インターフェイスで接続セキュリティ規則をフィルター処理します。

インターフェイスで接続セキュリティ規則をフィルター処理します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetConSecRuleFilterByInterface : MSFT_NetConSecRuleFilters
{
  MSFT_NetConSecRule      REF GroupComponent;
  MSFT_NetInterfaceFilter REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetConSecRuleFilterByInterface** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetConSecRuleFilterByInterface** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetConSecRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

フィルター処理される接続セキュリティ規則。
- PartComponent **の**
    - - データ型: **MSFT\_NetInterfaceFilter**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ルールに適用されるインターフェイス フィルター。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netconsecrulefilterbyinterfacetype"} -->
## MSFT\_NetConSecRuleFilterByInterfaceType クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netconsecrulefilterbyinterfacetype
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: インターフェイスの種類別に接続セキュリティ規則をフィルター処理します。

インターフェイスの種類別に接続セキュリティ規則をフィルター処理します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetConSecRuleFilterByInterfaceType : MSFT_NetConSecRuleFilters
{
  MSFT_NetConSecRule          REF GroupComponent;
  MSFT_NetInterfaceTypeFilter REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetConSecRuleFilterByInterfaceType** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetConSecRuleFilterByInterfaceType** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetConSecRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

フィルター処理される接続セキュリティ規則。
- PartComponent **の**
    - - データ型: **MSFT\_NetInterfaceTypeFilter**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ルールに適用されるインターフェイス型フィルター。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netconsecrulefilterbyprotocolport"} -->
## MSFT\_NetConSecRuleFilterByProtocolPort クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netconsecrulefilterbyprotocolport
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: プロトコルまたはポートで接続セキュリティ規則をフィルター処理します。

プロトコルまたはポートで接続セキュリティ規則をフィルター処理します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetConSecRuleFilterByProtocolPort : MSFT_NetConSecRuleFilters
{
  MSFT_NetConSecRule         REF GroupComponent;
  MSFT_NetProtocolPortFilter REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetConSecRuleFilterByProtocolPort** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetConSecRuleFilterByProtocolPort** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetConSecRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

フィルター処理される接続セキュリティ規則。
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netconsecrulefilters"} -->
## MSFT\_NetConSecRuleFilters クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netconsecrulefilters
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 接続セキュリティ規則をフィルターに関連付けます。 このクラスのインスタンスは走査でき、関連付けられたフィルターの値は変更できますが、このクラスのインスタンスは作成または削除できません。

接続セキュリティ規則をフィルターに関連付けます。 このクラスのインスタンスは走査でき、関連付けられたフィルターの値は変更できますが、このクラスのインスタンスは作成または削除できません。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetConSecRuleFilters : MSFT_NetPolicyRuleFilters
{
  MSFT_NetConSecRule REF GroupComponent;
};
```

### メンバーズ

**MSFT\_NetConSecRuleFilters** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetConSecRuleFilters** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetConSecRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

フィルター処理される接続セキュリティ規則。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netconsecruleinprofile"} -->
## MSFT\_NetConSecRuleInProfile クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netconsecruleinprofile
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ルールが特定のファイアウォール プロファイルに適用されることを示します。

ルールが特定のファイアウォール プロファイルに適用されることを示します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetConSecRuleInProfile : MSFT_NetRuleInProfile
{
  MSFT_NetConSecRule      REF PartComponent;
  MSFT_NetFirewallProfile REF GroupComponent;
  uint16                      Priority;
};
```

### メンバーズ

**MSFT\_NetConSecRuleInProfile** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetConSecRuleInProfile** クラスには、次のプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetFirewallProfile**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ファイアウォール プロファイル。
- PartComponent **の**
    - - データ型: **MSFT\_NetConSecRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

接続セキュリティ規則。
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netconsecrulemmauthset"} -->
## MSFT\_NetConSecRuleMMAuthSet クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netconsecrulemmauthset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IPsec 規則をフェーズ 1 認証セットに関連付けます。

IPsec 規則をフェーズ 1 認証セットに関連付けます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetConSecRuleMMAuthSet : MSFT_NetSARuleMMAuth
{
  MSFT_NetConSecRule   REF GroupComponent;
  MSFT_NetIKEP1AuthSet REF PartComponent;
  uint16                   ActionOrder;
};
```

### メンバーズ

**MSFT\_NetConSecRuleMMAuthSet** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetConSecRuleMMAuthSet** クラスには、これらのプロパティがあります。

- **ActionOrder**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **GroupComponent**
    - - データ型: **MSFT\_NetConSecRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

接続セキュリティ規則。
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netconsecruleqmcryptoset"} -->
## MSFT\_NetConSecRuleQMCryptoSet クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netconsecruleqmcryptoset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 接続セキュリティ規則をクイック モード暗号化セットに関連付けます。

接続セキュリティ規則をクイック モード暗号化セットに関連付けます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetConSecRuleQMCryptoSet : MSFT_NetSARuleQMCrypto
{
  MSFT_NetConSecRule     REF GroupComponent;
  MSFT_NetIKEQMCryptoSet REF PartComponent;
  uint16                     ActionOrder;
};
```

### メンバーズ

**MSFT\_NetConSecRuleQMCryptoSet** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetConSecRuleQMCryptoSet** クラスには、これらのプロパティがあります。

- **ActionOrder**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **GroupComponent**
    - - データ型: **MSFT\_NetConSecRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

接続セキュリティ規則。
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewalldynamickeywordaddress"} -->
## MSFT_NetFirewallDynamicKeywordAddress クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewalldynamickeywordaddress
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2024-05-14
- Summary: このクラスは、Windows Defender Firewall 動的キーワード アドレスを表します。

このクラスは、Windows Defender Firewall 動的キーワード アドレスを表します。

詳細については、Powershell のドキュメント [New-NetFirewallDynamicKeywordAddress](https://learn.microsoft.com/ja-jp/powershell/module/netsecurity/new-netfirewalldynamickeywordaddress)を参照してください。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallDynamicKeywordAddress : CIM_ManagedElement
{
  string Id;
  string Keyword;
  string Addresses;
  boolean AutoResolve;
  uint16 PolicyStoreSourceType;
  string PolicyStoreSource;
  uint32 UpdateDynamicKeywordAddress
  (
    string Id,
    string Addresses,
    boolean Append
  );
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
}
```

### メンバーズ

**MSFT\_NetFirewallDynamicKeywordAddress** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetFirewallDynamicKeywordAddress** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| UpdateDynamicKeywordAddress[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/updatedynamickeywordaddress-msft-netfirewalldynamickeywordaddress) | 動的キーワード アドレスを更新します。 |

#### プロパティ

**MSFT\_NetFirewallDynamicKeywordAddress** クラスには、これらのプロパティがあります。

`Id`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

修飾子: キー 、**オーバーライド**

このキーワードを一意に識別する GUID。

`Keyword`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

修飾子: **オーバーライド**

このキーワードの名前。 'AutoResolve' フラグが 'TRUE' の場合は、解決可能な名前にする必要があります。

`Addresses`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

修飾子: **オーバーライド**

このキーワードの名前。 'AutoResolve' フラグが 'TRUE' の場合は、解決可能な名前にする必要があります。

このキーワードが表すアドレス、サブネット、または範囲のコンマ区切りのリスト。 'AutoResolve' フラグが 'TRUE' の場合は、作成時にこれを設定しないでください。 有効な形式には、厳密な 4 部構成のドット付き 10 進表記 (例: 10.0.0.10) の有効な IPv4 アドレス、RFC 4291 のセクション 2.2 で説明されているインターネット標準形式の有効な IPv6 アドレス (例: 2620:1ec:c11::200)、スペースを含まない "開始アドレス - 終了アドレス" の形式の IPv4 アドレス範囲 (たとえば、10.0.0.0-10.0.0.255) スペースを含まない "開始アドレス - 終了アドレス" の形式の IPv6 アドレス範囲 (例: 2001:db8:abcd:12::-2001:db8:abcd:12:ffff:ffff:ffff:ffff:ffff)、ネットワーク プレフィックス表記を使用して指定された有効な IPv4 サブネット (たとえば、10.0.0.0/24)、プレフィックス長表記を使用して指定された有効な IPv6 サブネット (例: 2001:db8:abcd:0012::/64)"。

`AutoResolve`

データ型: ブール型

アクセスの種類: 読み取り/書き込み

修飾子: **オーバーライド**

"TRUE" 値は、ファイアウォール サービス外のコンポーネントが 'Keyword' を解決し、このオブジェクト内のアドレスを更新する役割を担っていることを示します。 この値が 'TRUE' の場合、'Keyword' 値は解決可能な名前である必要があります。

`PolicyStoreSourceType`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

この値は、この動的キーワード アドレスの元の PolicyStore の種類を示すサーバーによって設定されます。 この値は、'PolicyStore' が 'Local' の場合は 1、'PolicyStore' が 'MDM' の場合は 6 です。

`PolicyStoreSource`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

この値は、この動的キーワード アドレスの元の PolicyStore を示すサーバーによって設定されます。 この値は、オブジェクトがローカル コンピューター上に作成された場合は "Local"、Mobile デバイス管理 経由でオブジェクトが作成された場合は "MDM" になります。

`InstanceID`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: キー 、**オーバーライド**

WMI プロバイダーによる内部使用専用に予約されています。

`Caption`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

`CimInstance.ToString()`で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。

`Description`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

`ElementName`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallhypervport"} -->
## MSFT_NetFirewallHyperVPort クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallhypervport
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2024-05-16
- Summary: 特定のWindows Defenderファイアウォール Hyper-V ポートを表します。

特定のWindows Defenderファイアウォール Hyper-V ポートを表します。

詳細については、Get-NetFirewallHyperVPort Powershell のドキュメントを参照してください。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallHyperVPort : CIM_ManagedElement
{
  string SwitchName;
  string PortName;
  string VMCreatorId;
  string InterfaceGuid;
  string PartitionGuid;
  uint16 Constrained;
  uint16 Profile;
  uint16 NetworkType;
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**MSFT\_NetFirewallHyperVPort** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetFirewallHyperVPort** クラスには、これらのプロパティがあります。

`SwitchName`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

このオブジェクトが適用される vswitch の名前。

`PortName`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

このオブジェクトが適用される vswitch ポートの名前。

`VMCreatorId`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

このオブジェクトの VM Creator の一意識別子。

`InterfaceGuid`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

このポートのインターフェイス GUID。

`PartitionGuid`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

このポートのパーティション GUID。

`Constrained`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

このオブジェクトのトラフィックが制約されているかどうか。 制約付きの値は、このインターフェイスでローカル サブネット トラフィックのみが許可されることを意味します。

**NotConstrained** (0)

**制約付き** (1)

`Profile`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

このポートのネットワーク プロファイル。

**パブリック** (0x4)

**プライベート** (0x2)

**ドメイン** (0x1)

`NetworkType`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

このポートのネットワークの種類。

**不明な** (0x0)

**FSE** (0x1)

**NAT** (0x2)

`InstanceID`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: キー 、**オーバーライド**

WMI プロバイダーによる内部使用専用に予約されています。

`Caption`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

`CimInstance.ToString()`で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。

`Description`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

`ElementName`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallhypervprofile"} -->
## MSFT_NetFirewallHyperVProfile クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallhypervprofile
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2024-05-16
- Summary: VM の作成者とプロファイルの種類Windows Defender適用できるファイアウォールHyper-V設定を表します。

VM の作成者とプロファイルの種類Windows Defender適用できるファイアウォールHyper-V設定を表します。

詳細については、Set-NetFirewallHyperVProfile Powershell のドキュメントを参照してください。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallHyperVProfile : CIM_ManagedElement
{
  string Name;
  uint16 Profile;
  uint16 Enabled;
  uint16 DefaultInboundAction;
  uint16 DefaultOutboundAction;
  uint16 AllowLocalFirewallRules;
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**MSFT\_NetFirewallHyperVProfile** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetFirewallHyperVProfile** クラスには、これらのプロパティがあります。

`Name`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

これらの設定が適用される VM 作成者 ID の一意識別子。

`Profile`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

これらの設定が適用されるネットワーク プロファイル。

**パブリック** (0x4)

**プライベート** (0x2)

**ドメイン** (0x1)

`Enabled`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

この VM の種類に対してファイアウォールが有効になっているかどうか。

**無効** (0)

**有効** (1)

**NotConfigured** (2)

`DefaultInboundAction`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

受信トラフィックの既定のアクション。

**NotConfigured** (0)

 を許可する (2)

**ブロック** (4)

`DefaultOutboundAction`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

送信トラフィックの既定のアクション。

**NotConfigured** (0)

 を許可する (2)

**ブロック** (4)

`AllowLocalFirewallRules`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

ローカル ファイアウォール規則を、エンタープライズ設定と共に有効なポリシーにマージするかどうかを決定します。

**無効** (0)

**有効** (1)

**NotConfigured** (2)

`InstanceID`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: キー 、**オーバーライド**

WMI プロバイダーによる内部使用専用に予約されています。

`Caption`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

`CimInstance.ToString()`で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。

`Description`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

`ElementName`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallhypervrule"} -->
## MSFT_NetFirewallHyperVRule クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallhypervrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2024-05-17
- Summary: Windows DefenderファイアウォールのHyper-V規則を表します。

Windows DefenderファイアウォールのHyper-V規則を表します。

詳細については、New-NetFirewallHyperVRule Powershell のドキュメントを参照してください。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallHyperVRule : CIM_PolicyRule
{
  string DisplayName;
  uint16 RulePriority;
  uint16 Direction;
  string VMCreatorId;
  string Protocol;
  string LocalAddresses[];
  string LocalPorts[];
  string RemoteAddresses[];
  string RemotePorts[];
  uint16 Action;
  uint16 EnforcementStatus;
  uint16 PolicyStoreSourceType;
  string PortStatuses[];
  uint16 Profiles;
  uint32 Enable();
  uint32 Disable();
  uint32 Rename
  (
    string NewName
  );
  uint32 EnumerateFull
  (
    string Dependents[]
  );
  string SystemCreationClassName;
  string SystemName;
  string CreationClassName;
  string PolicyRuleName;
  uint16 ConditionListType;
  string RuleUsage;
  uint16 Priority;
  boolean Mandatory;
  uint16 SequencedActions;
  uint16 ExecutionStrategy;
  uint16 PolicyDecisionStrategy;
  string PolicyRoles[];
  uint16 Enabled = 1;
  string CommonName;
  string PolicyKeywords[];
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**MSFT\_NetFirewallHyperVRule** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetFirewallHyperVRule** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| を無効にする | このルールを無効にします。 |
| を有効にする | このルールを有効にします。 |
| [**EnumerateFull**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/enumeratefull-msft-netfirewallhypervrule) | すべてのルールのすべてのフィールドを列挙します。 |
| [**名前の変更**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/rename-msft-netfirewallhypervrule) | このルールの名前を変更します。 |

#### プロパティ

**MSFT\_NetFirewallHyperVRule** クラスには、これらのプロパティがあります。

`DisplayName`

データ型: 文字列

アクセスの種類: 読み取り専用

このルールのローカライズされた名前。 このフィールドの値は、*ElementName*の値に基づいています。 このフィールドの変更は無視されます。

`RulePriority`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

ルールを評価する順序を決定します。 優先順位の低いルールが最初に評価されます。 この値が 0 (未設定) の場合、システムはアクション ブロックを持つルールに値 1 を割り当て、2 をアクション許可のルールに割り当てます。

`Direction`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

この規則と一致するトラフィックの方向を指定します。

**受信** (1)

**送信** (2)

`VMCreatorId`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

この規則が適用される VM 作成者の一意識別子を指定します。 NULL GUID 値は、この規則がシステム上のすべてのHyper-Vポートに適用されることを意味します。

`Protocol`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

このフィルターが適用される IANA インターネット プロトコル番号。 0 から 255、または TCP、UDP のいずれかを指定できます。

`LocalAddresses`

データ型: **文字列**[]

アクセスの種類: 読み取り/書き込み

IP アドレス、サブネット、または範囲の配列。 有効な形式には、厳密な 4 部構成のドット付き 10 進表記 (例: 10.0.0.10) の有効な IPv4 アドレス、RFC 4291 のセクション 2.2 で説明されているインターネット標準形式の有効な IPv6 アドレス (例: 2620:1ec:c11::200)、スペースを含まない "開始アドレス - 終了アドレス" の形式の IPv4 アドレス範囲 (たとえば、10.0.0.0-10.0.0.255) スペースを含まない "開始アドレス - 終了アドレス" の形式の IPv6 アドレス範囲 (例: 2001:db8:abcd:12::-2001:db8:abcd:12:ffff:ffff:ffff:ffff:ffff)、ネットワーク プレフィックス表記を使用して指定された有効な IPv4 サブネット (たとえば、10.0.0.0/24)、プレフィックス長表記を使用して指定された有効な IPv6 サブネット (例: 2001:db8:abcd:0012::/64)"。

`LocalPorts`

データ型: **文字列**[]

アクセスの種類: 読み取り/書き込み

このフィルターが適用されるローカル ポート (プロトコルが TCP または UDP の場合にのみ適用されます)。 数値または範囲 0 から 65535、または Any、RPC、RPC-EPMap、IPHTTPSIn、PlayToDiscovery のいずれかです。

`RemoteAddresses`

データ型: **文字列**[]

アクセスの種類: 読み取り/書き込み

IP アドレス、サブネット、または範囲の配列。 有効な形式には、厳密な 4 部構成のドット付き 10 進表記 (例: 10.0.0.10) の有効な IPv4 アドレス、RFC 4291 のセクション 2.2 で説明されているインターネット標準形式の有効な IPv6 アドレス (例: 2620:1ec:c11::200)、スペースを含まない "開始アドレス - 終了アドレス" の形式の IPv4 アドレス範囲 (たとえば、10.0.0.0-10.0.0.255) スペースを含まない "開始アドレス - 終了アドレス" の形式の IPv6 アドレス範囲 (例: 2001:db8:abcd:12::-2001:db8:abcd:12:ffff:ffff:ffff:ffff:ffff)、ネットワーク プレフィックス表記を使用して指定された有効な IPv4 サブネット (たとえば、10.0.0.0/24)、プレフィックス長表記を使用して指定された有効な IPv6 サブネット (例: 2001:db8:abcd:0012::/64)"。

`RemotePorts`

データ型: **文字列**[]

アクセスの種類: 読み取り/書き込み

このフィルターが適用されるリモート ポート (プロトコルが TCP または UDP の場合にのみ適用されます)。 0 から 65535 の数値または範囲、または任意の IPHTTPSOut のいずれかを指定できます。

`Action`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

この規則に一致するトラフィックに対して実行するアクションを指定します。

 を許可する (2)

**ブロック** (4)

`EnforcementStatus`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

この規則の現在の適用状態について説明します。

**無効な** (0)

**FullyEnforced** (1)

**PartiallyEnforced** (2)

**NoApplicablePorts** (3)

**ParsingError** (4)

**エラー** (5)

`PolicyStoreSourceType`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

この規則の元の PolicyStore の種類について説明します。

**不明な** (0)

**ローカル** (1)

**動的** (3)

**生成された** (5)

**MDM** (6)

**HostFirewallLocal** (8)

**HostFirewallGroupPolicy** (9)

**HostFirewallDynamic** (10)

**HostFirewallMDM** (11)

`PortStatuses`

データ型: **文字列**[]

アクセスの種類: 読み取り/書き込み

この規則が適用されている各ポートの状態の一覧。

`Profiles`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

このルールがアクティブになっているプロファイルのビットマスク。

**任意の** (0)

**パブリック** (0x4)

**プライベート** (0x2)

**ドメイン** (0x1)

`SystemCreationClassName`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

WMI プロバイダーによる内部使用専用に予約されています。

`SystemName`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

WMI プロバイダーによる内部使用専用に予約されています。

`CreationClassName`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

WMI プロバイダーによる内部使用専用に予約されています。

`PolicyRuleName`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

WMI プロバイダーによる内部使用専用に予約されています。

`ConditionListType`

データ型: **uint16**

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

`RuleUsage`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

`Priority`

データ型: **uint16**

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

`Mandatory`

データ型: ブール型

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

`SequencedActions`

データ型: **uint16**

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

`ExecutionStrategy`

データ型: **uint16**

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

`PolicyDecisionStrategy`

データ型: **uint16**

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

`PolicyRoles`

データ型: **文字列**[]

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

`Profiles`

データ型: **uint16**

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このルールが管理上有効か無効かを示します。 既定値は "1" (有効) です。

**有効** (1)

**無効** (2)

`CommonName`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

`PolicyKeywords`

データ型: **文字列**[]

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

`InstanceID`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

PolicyStore 内でこのインスタンスを一意に識別する文字列。

`Caption`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**、maxLen  (64)

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行の文字列) です。

`Description`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

修飾子: **オーバーライド**

ルールの簡単な説明。 間接的な文字列である可能性があります。 間接文字列の場合は、上書きされない可能性があります。

`ElementName`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

修飾子: **オーバーライド**

ルールのロケールに依存しない名前。 間接的な文字列である可能性があります。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallhypervruleportstatus"} -->
## MSFT_NetFirewallHyperVRulePortStatus クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallhypervruleportstatus
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2024-05-16
- Summary: 特定のポートのファイアウォール規則の状態を表します。

特定のポートのファイアウォール規則の状態を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallHyperVRulePortStatus
{
  string Port;
  uint16 Status;
};
```

### メンバーズ

**MSFT\_NetFirewallHyperVRulePortStatus** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetFirewallHyperVRulePortStatus** クラスには、これらのプロパティがあります。

`Port`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

Hyper-Vこの規則が適用されている Port オブジェクトです。

`Status`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

この状態は、このポートでこの規則が適用される適用レベルを示します。 *強制* または *エラー*になります。

**不明な** (0)

**強制** (1)

**エラー** (2)

**EmptyResolution** (3)

**PortNotFound** (4)

**RuleInactive** (5)

**VMCreatorNotApplicable** (6)

**ProfileNotApplicable** (7)

**ProfileDisabled** (8)

**LocalRulesDisallowed** (9)

**ConstrainedInterfaceNotApplicable** (10)

InboundRuleOptimizedOut **の** (11)

**LocalAddressRuleNotApplicable** (12)

**HostFirewallDisabled** (13)

**HostFirewallSettingConflict** (14)

**HostFirewallLocalRulesDisallowed** (15)

**HostFirewallRuleCategoryDisabled** (16)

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallhypervvmcreator"} -->
## MSFT_NetFirewallHyperVVMCreator クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallhypervvmcreator
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2024-05-17
- Summary: 特定の Windows Defender ファイアウォール Hyper-V VM Creator を表します。

特定の Windows Defender ファイアウォール Hyper-V VM Creator を表します。

詳細については、Get-NetFirewallHyperVVMCreator Powershell のドキュメントを参照してください。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallHyperVVMCreator : CIM_ManagedElement
{
  string VMCreatorId;
  string FriendlyName;
  uint32 RegisterHyperVVMCreator
  (
    string VMCreatorId, 
    string FriendlyName
  ); 
  uint32 UnregisterHyperVVMCreator
  (
    string VMCreatorId
  );
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**MSFT\_NetFirewallHyperVVMCreator** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetFirewallHyperVVMCreator** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| RegisterHyperVVMCreator[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/registerhypervvmcreator-msft-netfirewallhypervvmcreator) | Hyper-V VM Creator をファイアウォール サービスに登録します。 |
| UnregisterHyperVVMCreator[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/unregisterhypervvmcreator-msft-netfirewallhypervvmcreator) | Hyper-V VM Creator をファイアウォール サービスに登録解除します。 |

#### プロパティ

**MSFT\_NetFirewallHyperVVMCreator** クラスには、これらのプロパティがあります。

`VMCreatorId`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

この VM Creator の一意識別子として機能する文字列形式の GUID。 この値は、Hyper-Vファイアウォール ポリシー オブジェクト全体で使用され、この VM Creator によって作成されたHyper-V ポートに適用のスコープが設定されます。

`FriendlyName`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

この VM Creator のフレンドリ名。

`InstanceID`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: キー 、**オーバーライド**

WMI プロバイダーによる内部使用専用に予約されています。

`Caption`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

`CimInstance.ToString()`で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。

`Description`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

`ElementName`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallhypervvmsetting"} -->
## MSFT_NetFirewallHyperVVMSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallhypervvmsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2024-05-17
- Summary: VM の種類Windows DefenderファイアウォールのHyper-V設定を表します。

VM の種類Windows DefenderファイアウォールのHyper-V設定を表します。

詳細については、Powershell のドキュメント [Set-NetFirewallHyperVVMSetting](https://learn.microsoft.com/ja-jp/powershell/module/netsecurity/set-netfirewallhypervvmsetting)を参照してください。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallHyperVVMSetting : CIM_ManagedElement
{
  string Name;
  uint16 Enabled;
  uint16 DefaultInboundAction;
  uint16 DefaultOutboundAction;
  uint16 LoopbackEnabled;
  uint16 AllowHostPolicyMerge;
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**MSFT\_NetFirewallHyperVVMSetting** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetFirewallHyperVVMSetting** クラスには、これらのプロパティがあります。

`Name`

データ型: 文字列

アクセスの種類: 読み取り/書き込み

これらの設定が適用される VM 作成者 ID の一意識別子。

`Enabled`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

この VM の種類に対してファイアウォールが有効になっているかどうか。

**無効** (0)

**有効** (1)

**NotConfigured** (2)

`DefaultInboundAction`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

受信トラフィックの既定のアクション。

**NotConfigured** (0)

 を許可する (2)

**ブロック** (4)

`DefaultOutboundAction`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

送信トラフィックの既定のアクション。

**NotConfigured** (0)

 を許可する (2)

**ブロック** (4)

`LoopbackEnabled`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

この VM の種類に対してループバックが有効になっているかどうか。

**無効** (0)

**有効** (1)

**NotConfigured** (2)

`AllowHostPolicyMerge`

データ型: **uint16**

アクセスの種類: 読み取り/書き込み

ホスト ファイアウォールの規則と設定を有効なポリシーにマージするかどうかを決定します。

**無効** (0)

**有効** (1)

**NotConfigured** (2)

`InstanceID`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: キー 、**オーバーライド**

WMI プロバイダーによる内部使用専用に予約されています。

`Caption`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

`CimInstance.ToString()`で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。

`Description`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

`ElementName`

データ型: 文字列

アクセスの種類: 読み取り専用

修飾子: **オーバーライド**

このフィールドは無視されます。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallprofile"} -->
## MSFT\_NetFirewallProfile クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallprofile
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 特定のファイアウォール プロファイルを表します。 任意のインターフェイスで、特定の時点で複数のプロファイルが有効になる場合があります。

特定のファイアウォール プロファイルを表します。 任意のインターフェイスで、特定の時点で複数のプロファイルが有効になる場合があります。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallProfile : CIM_ManagedElement
{
  string Name;
  uint16 Enabled;
  uint16 DefaultInboundAction;
  uint16 DefaultOutboundAction;
  uint16 AllowInboundRules;
  uint16 AllowLocalFirewallRules;
  uint16 AllowLocalIPsecRules;
  uint16 AllowUserApps;
  uint16 AllowUserPorts;
  uint16 AllowUnicastResponseToMulticast;
  uint16 NotifyOnListen;
  string LogFileName;
  uint64 LogMaxSizeKilobytes;
  uint16 LogAllowed;
  uint16 LogBlocked;
  uint16 LogIgnored;
  string DisabledInterfaceAliases[];
  uint16 EnableStealthModeForIPsec;
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**MSFT\_NetFirewallProfile** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetFirewallProfile** クラスには、これらのプロパティがあります。

- AllowInboundRules **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

これが当てはまる場合、管理者は、未承諾の受信トラフィックを受け入れることを許可するファイアウォール規則を作成できます。 これが false の場合、このような規則は無視されます。
- AllowLocalFirewallRules **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ローカル ファイアウォール規則をグループ ポリシー設定と共に有効なポリシーにマージするかどうかを決定します。
- AllowLocalIPsecRules **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

グループ ポリシーの規則と共に、ローカル IPsec 規則を有効なポリシーにマージするかどうかを決定します。
- AllowUnicastResponseToMulticast **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

マルチキャスト トラフィックへのユニキャスト応答を許可するかどうか。
- AllowUserApps **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

レガシ ファイアウォールで作成されたユーザーが許可するアプリケーションを尊重するかどうか。
- AllowUserPorts **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

レガシ ファイアウォールで作成されたグローバルに開かれたポートを尊重するかどうか。
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

CimInstance.ToString() で使用されます。 デバッグ時にこのインスタンスを記述するための短い文字列。
- DefaultInboundAction **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

受信トラフィックの既定のアクション。
- DefaultOutboundAction **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

送信トラフィックの既定のアクション。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **DisabledInterfaceAliases**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

ファイアウォール プロファイルが無効になっているインターフェイス。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **Enabled**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロファイルでファイアウォールが有効になっているかどうか。
- EnableStealthModeForIPsec **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

IPsec で保護されたトラフィックにステルス モードを使用するかどうか。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

WMI プロバイダーによる内部使用専用に予約済み
- LogAllowed **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

許可されたパケットをログに記録するかどうか。
- LogBlocked **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ブロックされたトラフィックをログに記録するかどうか。
- **LogFileName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ファイアウォール ログを格納するファイル名。
- LogIgnored **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ルールが無視されたときにイベントをログに記録するかどうかを指定します。
- **LogMaxSizeKilobytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

ログ ファイルがローテーションされる前に到達できる最大サイズ。 **uint32** 値、または [未構成] の **MAXUINT64** を指定できます。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

プロファイルの名前。
- **NotifyOnListen**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

true の場合、閉じているポートでアプリケーションがリッスンすると、ユーザーに通知されます。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrule"} -->
## MSFT\_NetFirewallRule クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrule
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: Windowsファイアウォール規則を表します。

Windowsファイアウォール規則を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallRule : CIM_PolicyRule
{
  uint16  Profiles;
  boolean LooseSourceMapping;
  boolean LocalOnlyMapping;
  string  RuleGroup;
  string  DisplayName;
  string  DisplayGroup;
  uint16  EdgeTraversalPolicy;
  string  Platforms[];
  uint16  Direction;
  uint16  Action;
  uint16  PrimaryStatus;
  uint32  StatusCode;
  string  Status;
  uint16  EnforcementStatus[];
  uint16  PolicyStoreSourceType;
  string  PolicyStoreSource;
  string  Owner;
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
  string  Description;
  string  ElementName;
};
```

### メンバーズ

**MSFT\_NetFirewallRule** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetFirewallRule** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| CloneObject[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/cloneobject-msft-netfirewallrule) | このルールをコピーします。 |
| を無効にする | このルールを無効にします。 |
| を有効にする | このルールを有効にします。 |
| [**EnumerateFull**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/enumeratefull-msft-netfirewallrule) | Desc |
| [**名前の変更**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/rename-msft-netfirewallrule) | このルールの名前を変更します。 |

#### プロパティ

**MSFT\_NetFirewallRule** クラスには、これらのプロパティがあります。

- **アクションの**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

この規則に一致するトラフィックに対して実行するアクションを指定します。

- を許可する (2)
- **AllowBypass** (3)
- **ブロック** (4)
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
- **方向**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

この規則と一致するトラフィックの方向を指定します。

- **受信** (1)
- **送信** (2)
- **DisplayGroup**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このルールが属するグループ。 このフィールドは RuleGroup の値に基づいており、このフィールドへの変更は無視されます。
- DisplayName **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このルールのローカライズされた名前。 このフィールドの値は、ElementName の値に基づいています。 このフィールドの変更は無視されます。
- **EdgeTraversalPolicy**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このファイアウォール規則でエッジ トラバーサル ケースを処理する方法を指定します。

- **ブロック** (0)
- を許可する (1)
- ユーザー**に延期する ** (2)
- **App** に延期する (3)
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
- **LocalOnlyMapping**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

ローカル アドレスとポートのみに基づいて UDP パケットを会話にグループ化するかどうか。 UDP にのみ適用されます。
- LooseSourceMapping **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

ローカル アドレス、ローカル ポート、リモート ポートに基づいて UDP パケットを会話にグループ化するかどうか。 UDP にのみ適用されます。
- **必須**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

このフィールドは無視されます。
- **所有者**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

SID としてのファイアウォール規則の所有者。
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

- **任意の** (0)
- **パブリック** (0x4)
- **プライベート** (0x2)
- **ドメイン** (0x1)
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrulefilterbyaddress"} -->
## MSFT\_NetFirewallRuleFilterByAddress クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrulefilterbyaddress
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: FirewallRule を AddressFilter に関連付けます。

FirewallRule を AddressFilter に関連付けます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallRuleFilterByAddress : MSFT_NetFirewallRuleFilters
{
  MSFT_NetFirewallRule  REF GroupComponent;
  MSFT_NetAddressFilter REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetFirewallRuleFilterByAddress** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetFirewallRuleFilterByAddress** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetFirewallRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ファイアウォール規則。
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrulefilterbyapplication"} -->
## MSFT\_NetFirewallRuleFilterByApplication クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrulefilterbyapplication
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: アプリケーション別にWindowsファイアウォール規則をフィルター処理します。

アプリケーション別にWindowsファイアウォール規則をフィルター処理します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallRuleFilterByApplication : MSFT_NetFirewallRuleFilters
{
  MSFT_NetFirewallRule      REF GroupComponent;
  MSFT_NetApplicationFilter REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetFirewallRuleFilterByApplication** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetFirewallRuleFilterByApplication** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetFirewallRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ファイアウォール規則。
- PartComponent **の**
    - - データ型: **MSFT\_NetApplicationFilter**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ルールに適用されるアプリケーション フィルター。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrulefilterbyinterface"} -->
## MSFT\_NetFirewallRuleFilterByInterface クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrulefilterbyinterface
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: インターフェイスによってWindowsファイアウォール規則をフィルター処理します。

インターフェイスによってWindowsファイアウォール規則をフィルター処理します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallRuleFilterByInterface : MSFT_NetFirewallRuleFilters
{
  MSFT_NetFirewallRule    REF GroupComponent;
  MSFT_NetInterfaceFilter REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetFirewallRuleFilterByInterface** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetFirewallRuleFilterByInterface** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetFirewallRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ファイアウォール規則。
- PartComponent **の**
    - - データ型: **MSFT\_NetInterfaceFilter**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ルールに適用されるインターフェイス フィルター。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrulefilterbyinterfacetype"} -->
## MSFT\_NetFirewallRuleFilterByInterfaceType クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/msft-netfirewallrulefilterbyinterfacetype
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: インターフェイスの種類別にWindowsファイアウォール規則をフィルター処理します。

インターフェイスの種類別にWindowsファイアウォール規則をフィルター処理します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetFirewallRuleFilterByInterfaceType : MSFT_NetFirewallRuleFilters
{
  MSFT_NetFirewallRule        REF GroupComponent;
  MSFT_NetInterfaceTypeFilter REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetFirewallRuleFilterByInterfaceType** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetFirewallRuleFilterByInterfaceType** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetFirewallRule**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ファイアウォール規則。
- PartComponent **の**
    - - データ型: **MSFT\_NetInterfaceTypeFilter**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ルールに適用されるインターフェイス型フィルター。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - WFasCim.mof |
| DLL | - WFasCim.dll |
<!-- /MSL-PAGE -->
