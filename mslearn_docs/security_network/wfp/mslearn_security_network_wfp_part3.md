# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Windows Filtering Platform (概要・プログラミングガイド) (part 3)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 63

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement"} -->
## CIM_EnabledLogicalElement WMI クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement
- Summary: 論理デバイスやサービス アクセス ポイントなど、有効または無効になっている要素の概念を抽象化します。

論理デバイスやサービス アクセス ポイントなど、有効または無効になっている要素の概念を抽象化します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[UMLPackagePath("CIM::Core::CoreElements"), Abstract, Version("2.22.0"), AMENDMENT]
class CIM_EnabledLogicalElement : CIM_LogicalElement
{
  string   InstanceID;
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
  uint16   EnabledState = 5;
  string   OtherEnabledState;
  uint16   RequestedState = 12;
  uint16   EnabledDefault = 2;
  datetime TimeOfLastStateChange;
  uint16   TransitioningToState = 12;
  uint16   AvailableRequestedStates[];
};
```

### メンバー

**CIM\_EnabledLogicalElement** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**CIM\_EnabledLogicalElement** クラスには、これらのメソッドがあります。

| メソッド | 説明 |
| --- | --- |
| [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement-requeststatechange) | 要素の状態を *RequestedState* パラメーターで指定された値に変更するように要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、その参照が出力パラメーター *ジョブ* で返されます。 その他のリターン コードは、エラー状態を示します。 |

#### プロパティ

**CIM\_EnabledLogicalElement** クラスには、これらのメソッドがあります。

- AvailableRequestedStates **の**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange", "CIM\_EnabledLogicalElementCapabilities.RequestedStatesSupported")

AvailableRequestedStates は、状態変更を開始するために使用される、RequestStateChange メソッドの RequestedState パラメーターに使用できる値を示します。 一覧表示される値は、選択した値が CIM\_EnabledLogicalElement の現在の状態の関数である CIM\_EnabledLogicalElementCapabilities の関連付けられたインスタンスの RequestedStatesSupported プロパティに含まれる値のサブセットである必要があります。 実装が現在の状態の関数として可能な値のセットを通知できる場合、このプロパティは null 以外になる可能性があります。 実装が使用可能な値のセットを現在の状態の関数として判断できない場合、このプロパティは null になります。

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
| - **利用不可**<br>- 0 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **詳細情報なし**<br>- 1 | **PrimaryStatus** が **[OK]** に設定されている場合など、**PrimaryStatus** プロパティに詳細を追加する必要がないことを示します。 |
| - **負荷**<br>- 2 | 要素が機能するが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **予測される障害**<br>- 3 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **回復不可能なエラー**<br>- 4 | この要素が、人間の介入を必要とするエラー状態にあることを示します。 |
| - **サポートするエンティティでエラー**<br>- 5 | この要素が依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **DMTF 予約済み**<br>- 6 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- EnabledDefault **の**
    - - データ型: **uint16**
- アクセスのタイプ: 読み取り/書き込み

要素の有効な状態に対する管理者のデフォルト構成またはスタートアップ構成を示す列挙値。 既定では、要素は "有効" (値 = 2) です。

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

要素の有効または無効の状態を示します。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 |  |
| - **その他**<br>- 1 |  |
| - **有効**<br>- 2 | 要素は、コマンドを実行しているか、または実行している可能性があり、キューに登録されたコマンドを処理し、新しい要求をキューに入れます。 |
| - **無効**<br>- 3 | 要素はコマンドを実行せず、新しい要求を削除します。 |
| - **シャットダウン**<br>- 4 | 要素は Disabled 状態に移行中です。 |
| - **該当なし**<br>- 5 | この要素は有効化も無効化もできません。 |
| - **有効だがオフライン**<br>- 6 | 要素はコマンドを完了している可能性があり、新しい要求は削除されます。 |
| - **テスト中**<br>- 7 | 要素がテスト状態にあります。 |
| - **遅延**<br>- 8 | 要素はコマンドを完了している可能性があり、新しい要求はキューに入ります。 |
| - **休止**<br>- 9 | 要素は有効ですが、制限付きモードです。 要素の動作は有効な状態 (2) に似ていますが、制限された一連のコマンドのみを処理します。 その他のすべての要求はキューに入ります。 |
| - **開始中**<br>- 10 | 要素は有効な状態 (2) に移行中です。 新しい要求がキューに入ります。 |
| - **DMTF 予約済み**<br>- 11 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 65535 | 予約済み。 |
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
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

ジョブのこのインスタンスのユーザー フレンドリ名を示します。 さらに、ユーザー フレンドリ名は、検索またはクエリのプロパティとして使用できます。

>
> [!ヒント]**名前**は名前空間内で一意である必要はありません。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。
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

**OperationalStatus** プロパティは、非推奨の **Status** プロパティに代わるものです。 管理アプリケーション内で既存の **Status** プロパティが広く使用されているため、Microsoft はプロバイダーまたはインストルメンテーションで **Status** と **OperationalStatus** プロパティの両方を指定することを強くお勧めします。 インストルメント化されると、**Status** は (単一値であるため)、この要素のプライマリ状態も提供する必要があります。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | この時点では実装で  **OperationalStatus** を報告できないことを示します。 |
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
| - **ベンダー予約済み**<br>- 32768 65535 | Microsoft では、将来、*OperationalStatus* 値を追加するために、この未使用部分の範囲を予約しています。 |
- **OtherEnabledState**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**EnabledState** プロパティが 1 (「その他」) に設定されている場合、要素の有効または無効の状態を表す文字列。 **EnabledState** プロパティが 1 以外の値である場合、このプロパティを Null に設定する必要があります。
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
- **ベンダー予約済み** (32768 = *値*)
- RequestedState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

**RequestedState** は、要素に対して最後に要求された状態または望ましい状態を示す整数列挙型です。 要素の実際の状態は **EnabledState** で表されます。 このプロパティは、最後に要求された状態と現在の有効または無効な状態を比較するために指定します。 **EnabledState** が 5 (「適用不可」) に設定されている場合、このプロパティは意味を持たないことに注意してください。 既定では、要素の **RequestedState** は 5 ("変更なし") です。 **RequestedState** 列挙の値の説明については、**EnabledState** プロパティの説明を参照してください。 **RequestedState** には、**EnabledState** の状態に基づいて構築される 2 つの新しい値があることに注意してください。 これらは "再起動" (10) と "リセット" (11) です。 再起動とは、"シャットダウン" を実行してから、"有効" 状態に移行することを意味します。 リセットは、要素が最初に "無効" になり、次に "有効" になることを示します。 "Shut Down" と "Disabled" の要求の区別にも注意する必要があります。 シャットダウンは、既存の状態を完全に消去するために、無効の状態への順序の切り替えを要求します。また、電源の取り外しが必要になる場合があります。 無効の状態は、コマンドや要求の処理を実行または受け入れないように、要素の即時無効化を要求します。 このプロパティは、メソッドの呼び出しの結果 ([**CIM\_Service**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/startservice-method-in-class-cim-service) の [**StartService**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/stopservice-method-in-class-cim-service) や [**StopService**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-service) など) として設定されるか、サブクラスで WRITEable としてオーバーライドおよび定義できます。 このメソッド アプローチは、操作の明示的な呼び出しと結果コードの戻り値を許可するため、WRITEable プロパティよりも優れていると見なされます。 **CIM\_EnabledLogicalElement**の特定のインスタンスが [**RequestStateChange**](https://learn.microsoft.com/ja-jp/previous-versions//cc137002%28v=vs.85%29) をサポートしていない可能性があります。 この場合、値 12 ("適用できません") が使用されます。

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
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

注

このプロパティは非推奨となり、OperationalStatus **プロパティに**置き換えられます。 下位互換性のために **Status** プロパティの使用を選択する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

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
- **TimeOfLastStateChange**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

要素の有効な状態が最後に変更された日時。 要素の状態が変更されておらず、このプロパティが設定されている場合は、0 サイクル間隔の値に設定する必要があります。 状態変更が要求されたが、拒否された場合、またはまだ処理されていない場合は、このプロパティを更新しないでください。
- **TransitioningToState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange","CIM\_EnabledLogicalElement.RequestedState", "CIM\_EnabledLogicalElement.EnabledState")

TransitioningToState は、インスタンスが遷移するターゲットの状態を示します。

値 5「変更なし」は、移行が進行中でないことを示します。値 12「適用不可」は、実装が進行中の移行の表示をサポートしていないことを示す必要があります。

5 または 12 以外の値は、要素が移行処理中の状態を識別します。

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

| 要件 | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| [DLL] | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement-requeststatechange"} -->
## CIM_EnabledLogicalElement WMI クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement-requeststatechange
- Summary: 要素の状態を RequestedState パラメーターで指定された値に変更することを要求します。

*RequestedState* パラメーターで指定された値に要素の状態を変更することを要求します。 要求された状態の変更が行われると、要素の EnabledState と RequestedState は同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、ConcreteJob の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、ConcreteJob が作成され、その参照が出力パラメーター Job で返されます。 その他のリターン コードは、エラー状態を示します。

### 構文

```mof
uint32 RequestStateChange(
  [in]  uint16              RequestedState,
  [out] CIM_ConcreteJob REF Job,
  [in]  datetime            TimeoutPeriod
);
```

### パラメーター

- *RequestedState* [in]
    - 要素に対して要求された状態。 この情報は、RequestStateChange メソッドのリターン コードが 0 ('Completed with No Error')、3 ('Timeout')、または 4096 (0x1000) ('Job Started') の場合、インスタンスの RequestedState プロパティに配置されます。 *RequestedState* 値の詳細については、EnabledState プロパティと RequestedState プロパティの説明を参照してください。

- **Enabled** (2)
- **Disabled** (3)
- **シャットダウン** (4)
- オフライン**の**  (6)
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

| 要件 | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-error"} -->
## CIM_ERROR WMI クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-error
- Summary: CIM 操作の失敗に関連する重大度、原因、推奨されるアクション、およびその他のデータに関する情報を含む特殊なクラス。 この種類のインスタンスは、CIM 操作への応答の一部として含まれる場合があります。

CIM 操作の失敗に関連する重大度、原因、推奨されるアクション、およびその他のデータに関する情報を含む特殊なクラス。 この種類のインスタンスは、CIM 操作への応答の一部として含まれる場合があります。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Indication, Exception, UMLPackagePath("CIM::Interop"), Version("2.22.1"), AMENDMENT]
class CIM_Error
{
  uint16 ErrorType;
  string OtherErrorType;
  string OwningEntity;
  string MessageID;
  string Message;
  string MessageArguments[];
  uint16 PerceivedSeverity;
  uint16 ProbableCause;
  string ProbableCauseDescription;
  string RecommendedActions[];
  string ErrorSource;
  uint16 ErrorSourceFormat = 0;
  string OtherErrorSourceFormat;
  uint32 CIMStatusCode;
  string CIMStatusCodeDescription;
};
```

### メンバーズ

**CIM\_Error** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**CIM\_Error** クラスには、これらのプロパティがあります。

- CIMStatusCode **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Error.CIMStatusCodeDescription")

このインスタンスを特徴付けする CIM 状態コード。 このプロパティは、準拠している CIM サーバーまたはリスナーが返すことができる状態コードを定義します。 すべての状態コードが各操作に対して有効なわけではないことに注意してください。 各操作の仕様では、その操作によって返される可能性がある状態コードを定義する必要があります。

指定できる値は次のとおりです。

| 価値 | 意味 |
| --- | --- |
| - **CIM\_ERR\_FAILED**<br>- 1 | より具体的なエラー コードでカバーされていない一般的なエラーが発生しました。 |
| - **CIM\_ERR\_ACCESS\_DENIED**<br>- 2 | CIM リソースへのアクセスをクライアントで使用できませんでした。 |
| - **CIM\_ERR\_INVALID\_NAMESPACE**<br>- 3 | ターゲット名前空間が存在しません。 |
| - **CIM\_ERR\_INVALID\_PARAMETER**<br>- 4 | メソッドに渡された 1 つ以上のパラメーター値が無効でした。 |
| - **CIM\_ERR\_INVALID\_CLASS**<br>- 5 | 指定したクラスが存在しません。 |
| - **CIM\_ERR\_NOT\_FOUND**<br>- 6 | 要求されたオブジェクトが見つかりませんでした。 |
| - **CIM\_ERR\_NOT\_SUPPORTED**<br>- 7 | 要求された操作はサポートされていません。 |
| - **CIM\_ERR\_CLASS\_HAS\_CHILDREN**<br>- 8 | このクラスにはインスタンスがあるため、操作を実行できません。 |
| - **CIM\_ERR\_CLASS\_HAS\_INSTANCES**<br>- 9 | このクラスにはインスタンスがあるため、操作を実行できません。 |
| - **CIM\_ERR\_INVALID\_SUPERCLASS**<br>- 10 | 指定されたスーパークラスが存在しないため、操作を実行できません。 |
| - **CIM\_ERR\_ALREADY\_EXISTS**<br>- 11 | オブジェクトが既に存在するため、操作を実行できません。 |
| - **CIM\_ERR\_NO\_SUCH\_PROPERTY**<br>- 12 | 指定されたプロパティが存在しません。 |
| - **CIM\_ERR\_TYPE\_MISMATCH**<br>- 13 | 指定された値は型と互換性がありません。 |
| - **CIM\_ERR\_QUERY\_LANGUAGE\_NOT\_SUPPORTED**<br>- 14 | クエリ言語が認識されないか、サポートされていません。 |
| - **CIM\_ERR\_INVALID\_QUERY**<br>- 15 | 指定したクエリ言語に対してクエリが無効です。 |
| - **CIM\_ERR\_METHOD\_NOT\_AVAILABLE**<br>- 16 | extrinsic メソッドを実行できませんでした。 |
| - **CIM\_ERR\_METHOD\_NOT\_FOUND**<br>- 17 | 指定された extrinsic メソッドが存在しません。 |
| - **CIM\_ERR\_UNEXPECTED\_RESPONSE**<br>- 18 | 非同期操作に対して返された応答が予期されませんでした。 |
| - **CIM\_ERR\_INVALID\_RESPONSE\_DESTINATION**<br>- 19 | 非同期応答の指定された宛先が無効です。 |
| - **CIM\_ERR\_NAMESPACE\_NOT\_EMPTY**<br>- 20 | 指定した名前空間が空ではありません。 |
| - **CIM\_ERR\_INVALID\_ENUMERATION\_CONTEXT**<br>- 21 | 指定された列挙コンテキストが無効です。 |
| - **CIM\_ERR\_INVALID\_OPERATION\_TIMEOUT**<br>- 22 | 指定した名前空間が空ではありません。 |
| - **CIM\_ERR\_PULL\_HAS\_BEEN\_ABANDONED**<br>- 23 | 指定した名前空間が空ではありません。 |
| - **CIM\_ERR\_PULL\_CANNOT\_BE\_ABANDONED**<br>- 24 | プル操作を破棄しようとしましたが失敗しました。 |
| - **CIM\_ERR\_FILTERED\_ENUMERATION\_NOT\_SUPPORTED**<br>- 25 | フィルター処理された列挙はサポートされていません。 |
| - **CIM\_ERR\_CONTINUATION\_ON\_ERROR\_NOT\_SUPPORTED**<br>- 26 | エラー時の続行はサポートされていません。 |
| - **CIM\_ERR\_SERVER\_LIMITS\_EXCEEDED**<br>- 27 | WBEM サーバーの制限を超えました (メモリ、接続など)。 |
| - **CIM\_ERR\_SERVER\_IS\_SHUTTING\_DOWN**<br>- 28 | WBEM サーバーがシャットダウン中です。 |
| - **CIM\_ERR\_QUERY\_FEATURE\_NOT\_SUPPORTED**<br>- 29 | 指定されたクエリ機能はサポートされていません。 |
| - **DMTF 予約済み**<br>- 30 65535 | 将来の使用のために予約されています。 |
- CIMStatusCodeDescription **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Error.CIMStatusCode")

**CIMStatusCode** プロパティの人間が判読できる説明を含む自由形式の文字列。 この説明は拡張できますが、CIMStatusCode 値と一致している必要があります。
- ErrorSource **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Error.ErrorSourceFormat")

エラーを生成するエンティティまたはインスタンスを識別します。 このエンティティが CIM スキーマでモデル化されている場合、このプロパティには、文字列パラメーターとしてエンコードされたインスタンスのパスが含まれます。 モデル化されていない場合、このプロパティには、エラーを生成したエンティティに名前を付けた識別文字列が含まれます。 パスまたは識別文字列は、**ErrorSourceFormat** プロパティに従って書式設定されます。
- ErrorSourceFormat **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Error.ErrorSource", "CIM\_Error.OtherErrorSourceFormat")

**ErrorSource** プロパティの形式について説明します。

指定できる値は次のとおりです。

| 価値 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 形式が不明であるか、CIM クライアント アプリケーションで意味を持って解釈できません。 |
| - **その他の**<br>- 1 | 形式は、OtherErrorSourceFormat プロパティの値によって定義されます。 |
| - CIMObjectPath **を** する<br>- 2 | CIM インフラストラクチャ仕様で定義されている CIM オブジェクト パス。 |
| - **DMTF 予約済み**<br>- 3 65535 | 将来の使用のために予約されています。 |
- **ErrorType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Error.OtherErrorType")

エラーの主な分類。

指定できる値は次のとおりです。

| 価値 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 不明。 |
| - **その他の**<br>- 1 | 他。 |
| - **通信エラー**<br>- 2 | この種類のエラーは、主に、あるポイントから別のポイントに情報を伝達するために必要なプロシージャやプロセスに関連付けられます。 |
| - サービス品質エラー **の**<br>- 3 | サービスの品質エラー。 この種類のエラーは、主に機能やパフォーマンスが低下する障害に関連しています。 |
| - **ソフトウェア エラー**<br>- 4 | この種類のエラーは、主にソフトウェアまたは処理エラーに関連付けられています。 |
| - **ハードウェア エラーの**<br>- 5 | この種類のエラーは、主に機器またはハードウェアの故障に関連しています。 |
| - **環境エラーの**<br>- 6 | この種類のエラーは、主に施設に関連する障害状態、またはその他の環境上の考慮事項に関連します。 |
| - **セキュリティ エラー**<br>- 7 | この種類のエラーは、セキュリティ違反、ウイルスの検出、および同様の問題に関連しています。 |
| - **オーバーサブスクリプション エラー**<br>- 8 | この種類のエラーは、主に、操作を完了するのに十分なリソースを割り当てできなかった場合に関連付けられます。 |
| - **使用できないリソース エラーの**<br>- 9 | この種類のエラーは、主に、必要なリソースにアクセスできない場合に関連付けられます。 |
| - サポートされていない操作エラー **の**<br>- 10 | この種類のエラーは、主にサポートされていない要求に関連付けられています。 |
| - **DMTF 予約済み**<br>- 11 65535 |  |
- **メッセージ**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Error.MessageID", "CIM\_Error.MessageArguments")

書式設定されたメッセージ。 このメッセージは、**MessageArguments** プロパティで指定された動的要素の一部またはすべてを、**MessageID**で定義された静的要素と組み合わせることによって構築されます。
- **MessageArguments**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Error.MessageID", "CIM\_Error.Message")

メッセージの動的コンテンツを含む配列。
- **MessageID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**必須**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Error.Message"、"CIM\_Error.MessageArguments")

**OwningEntity**のスコープ内で、メッセージの形式を一意に識別する外部で定義された文字列。
- OtherErrorSourceFormat **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Error.ErrorSourceFormat")

**ErrorSourceFormat**のその他の値について説明します。 **ErrorSourceFormat** が他の 場合、このプロパティは null以外である必要があります。 **ErrorSourceFormat**の他のすべての値については、このプロパティを NULL 設定する必要があります。
- **OtherErrorType**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Error.ErrorType")

**ErrorType** プロパティが [その他の **]**場合のエラーを記述する自由形式の文字列。
- **OwningEntity**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このインスタンスで説明されている Message の形式の定義を所有するエンティティを一意に識別する文字列。 **OwningEntity** には、形式を定義するビジネス エンティティまたは標準本体が所有する、著作権、商標、またはその他の一意の名前を含める必要があります。
- **認識の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

通知によって決定されるエラーの重大度を表す列挙値。

指定できる値は次のとおりです。

| 価値 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 重大度は不明です。 |
| - **その他の**<br>- 1 | 重大度の値は OtherSeverity プロパティにあります。 |
| - **情報**<br>- 2 | 有益な応答を提供します。 |
| - **低下/警告**<br>- 3 | アクションが必要な場合があります。 |
| - **マイナー**<br>- 4 | アクションは必要ですが、現時点では状況は深刻ではありません。 |
| - **メジャー**<br>- 5 | アクションはすぐに必要です。 |
| - **Critical**<br>- 6 | アクションはすぐに必要であり、スコープは広い範囲です。 |
| - 致命的な **/回復不可能な**<br>- 7 | エラーが発生しましたが、アクションを実行するには遅すぎます。 |
| - **DMTF 予約済み**<br>- 8 65535 | 将来の使用のために予約されています。 |
- **ProbableCause**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Error.ProbableCauseDescription")

エラーの考えられる原因を説明する列挙値。

指定できる値は次のとおりです。

| 価値 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 |  |
| - **その他の**<br>- 1 |  |
| - **アダプター/カード エラー**<br>- 2 |  |
| - **アプリケーション サブシステムの障害**<br>- 3 |  |
| - **帯域幅の削減**<br>- 4 |  |
| - **接続確立エラー**<br>- 5 |  |
| - **通信プロトコル エラー**<br>- 6 |  |
| - **通信サブシステム障害**<br>- 7 |  |
| - **構成/カスタマイズ エラー**<br>- 8 |  |
| - **輻輳**<br>- 9 |  |
| - 破損したデータ **を** する<br>- 10 |  |
| - **CPU サイクルの制限を超えた**<br>- 11 |  |
| - **データセット/モデム エラー**<br>- 12 |  |
| - **低下信号**<br>- 13 |  |
| - **DTE-DCE インターフェイス エラー**<br>- 14 |  |
| - **エンクロージャドアオープン**<br>- 15 |  |
| - **機器誤動作**<br>- 16 |  |
| - 過剰な振動 **を** する<br>- 17 |  |
| - **ファイル形式エラー**<br>- 18 |  |
| - **Fire Detected**<br>- 19 |  |
| - **洪水が検出された**<br>- 20 |  |
| - **フレーミング エラー**<br>- 21 |  |
| - **HVAC の問題の**<br>- 22 |  |
| - **湿度 許容できない**<br>- 23 |  |
| - **I/O デバイス エラー**<br>- 24 |  |
| - **入力デバイス エラー**<br>- 25 |  |
| - **LAN エラー**<br>- 26 |  |
| - **非毒性リーク検出**<br>- 27 |  |
| - **ローカル ノード転送エラー**<br>- 28 |  |
| - フレーム **の** 損失<br>- 29 |  |
| - 信号 **の** 損失<br>- 30 |  |
| - **材料供給排気**<br>- 31 |  |
| - **マルチプレクサーの問題の**<br>- 32 |  |
| - メモリ不足 **の**<br>- 33 |  |
| - **出力デバイス エラー**<br>- 34 |  |
| - **パフォーマンス低下**<br>- 35 |  |
| - **電源の問題の**<br>- 36 |  |
| - **圧力許容できない**<br>- 37 |  |
| - **プロセッサの問題 (内部マシン エラー)**<br>- 38 |  |
| - **ポンプ故障**<br>- 39 |  |
| - **キューサイズが** を超えました<br>- 40 |  |
| - **受信失敗**<br>- 41 |  |
| - **Receiver Failure**<br>- 42 |  |
| - リモート ノード転送エラー **の**<br>- 43 |  |
| - 容量 **でリソースを** または近づきます<br>- 44 |  |
| - **応答時間の過剰な**<br>- 45 |  |
| - **再送信率が過剰な**<br>- 46 |  |
| - **ソフトウェア エラー**<br>- 47 |  |
| - **ソフトウェア プログラムが異常終了した**<br>- 48 |  |
| - **ソフトウェア プログラム エラー (正しくない結果)**<br>- 49 |  |
| - **ストレージ容量の問題の**<br>- 50 |  |
| - **温度許容できない**<br>- 51 |  |
| - **しきい値を超えた**<br>- 52 |  |
| - **タイミングの問題の**<br>- 53 |  |
| - **有毒漏れ検出**<br>- 54 |  |
| - **送信失敗**<br>- 55 |  |
| - **送信機の故障**<br>- 56 |  |
| - 基になるリソースを使用できない **を** する<br>- 57 |  |
| - **バージョンの不一致**<br>- 58 |  |
| - **以前のアラートがクリアされた**<br>- 59 |  |
| - **ログイン試行失敗**<br>- 60 |  |
| - **ソフトウェア ウイルスが検出された**<br>- 61 |  |
| - **ハードウェア セキュリティ侵害**<br>- 62 |  |
| - **サービス拒否が検出された**<br>- 63 |  |
| - セキュリティ資格情報の不一致 **の**<br>- 64 |  |
| - 不正アクセス **を** する<br>- 65 |  |
| - **アラーム受信**<br>- 66 |  |
| - ポインター **の** 損失<br>- 67 |  |
| - **ペイロードの不一致**<br>- 68 |  |
| - **転送エラー**<br>- 69 |  |
| - 過剰なエラー 率 **の**<br>- 70 |  |
| - **トレースの問題の**<br>- 71 |  |
| - **要素使用不可**<br>- 72 |  |
| - **要素が見つからない**<br>- 73 |  |
| - マルチフレーム **の** 損失<br>- 74 |  |
| - **ブロードキャスト チャネルエラーの**<br>- 75 |  |
| - **無効なメッセージの受信**<br>- 76 |  |
| - **ルーティングエラーの**<br>- 77 |  |
| - **バックプレーン障害**<br>- 78 |  |
| - **識別子の重複**<br>- 79 |  |
| - **保護パスの失敗の**<br>- 80 |  |
| - **同期の損失または不一致の**<br>- 81 |  |
| - **ターミナルの問題の**<br>- 82 |  |
| - リアルタイム クロック障害 **を** する<br>- 83 |  |
| - **アンテナ障害**<br>- 84 |  |
| - **バッテリ充電失敗**<br>- 85 |  |
| - **ディスク障害**<br>- 86 |  |
| - **頻度ホッピング エラーの**<br>- 87 |  |
| - 冗長性 **の損失の**<br>- 88 |  |
| - **電源障害**<br>- 89 |  |
| - **信号品質の問題の**<br>- 90 |  |
| - **バッテリ放電**<br>- 91 |  |
| - **バッテリ障害**<br>- 92 |  |
| - **商用電源の問題**<br>- 93 |  |
| - **ファン障害**<br>- 94 |  |
| - **エンジンの障害**<br>- 95 |  |
| - **センサー障害の**<br>- 96 |  |
| - **ヒューズ障害**<br>- 97 |  |
| - **ジェネレーターの障害**<br>- 98 |  |
| - **バッテリ残量不足**<br>- 99 |  |
| - **低燃料**<br>- 100 |  |
| - **低水**<br>- 101 |  |
| - **爆発性ガス**<br>- 102 |  |
| - **強風**<br>- 103 |  |
| - **アイスビルドアップ**<br>- 104 |  |
| - **スモーク**<br>- 105 |  |
| - **メモリの不一致**<br>- 106 |  |
| - **CPU サイクルの不足**<br>- 107 |  |
| - **ソフトウェア環境の問題の**<br>- 108 |  |
| - **ソフトウェアダウンロードエラーの**<br>- 109 |  |
| - **要素の再初期化された**<br>- 110 |  |
| - **タイムアウト**<br>- 111 |  |
| - ログの問題 **の**<br>- 112 |  |
| - **リークが検出された**<br>- 113 |  |
| - **保護メカニズムの障害**<br>- 114 |  |
| - リソース障害 **の保護の**<br>- 115 |  |
| - **データベースの不整合**<br>- 116 |  |
| - **認証エラーの**<br>- 117 |  |
| - **機密性の侵害**<br>- 118 |  |
| - **ケーブル改ざん**<br>- 119 |  |
| - 遅延情報 **の**<br>- 120 |  |
| - 重複する情報 **を** する<br>- 121 |  |
| - 不足している **の** 情報<br>- 122 |  |
| - **情報の変更**<br>- 123 |  |
| - **情報のシーケンス外の**<br>- 124 |  |
| - **キーの期限切れ**<br>- 125 |  |
| - **否認不可エラーの**<br>- 126 |  |
| - **時間外アクティビティ**<br>- 127 |  |
| - サービス外 **の**<br>- 128 |  |
| - **手続き型エラー**<br>- 129 |  |
| - 予期しない情報 **を** する<br>- 130 |  |
| - **DMTF 予約済み**<br>- 131 65535 | 将来の使用のために予約されています。 |
- **ProbableCauseDescription**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Error.ProbableCause")

エラーの考えられる原因を説明する自由形式の文字列。
- **RecommendedActions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

エラーを解決するために実行する推奨されるアクションを記述する自由形式の文字列。

### 必要条件

| 要件 | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-filterentrybase"} -->
## CIM\_FilterEntryBase クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-filterentrybase
- Summary: 集計 EntriesInFilterList を使用して FilterEntryBase の (サブクラスの) インスタンスを集計します。

集計 EntriesInFilterList を使用して FilterEntryBase の (サブクラスの) インスタンスを集計します。

FilterList によってグループ化されると、フィルター エントリは常に AND にまとめて表示されます。 パケット ヘッダー フィルター (IpHeadersFilter クラスで表される) や IPsec セキュリティ フィルターなど、さまざまな種類のフィルターを 1 つの FilterList に集約できます。 FilterList は、それを含むネットワーク デバイス (ComputerSystem など) に対して脆弱です。 そのため、ComputerSystem キーはこのクラスに伝達されます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Network::Filtering"), Abstract, Version("2.7.0"), AMENDMENT]
class CIM_FilterEntryBase : CIM_LogicalElement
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
};
```

### メンバーズ

**CIM\_FilterEntryBase** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**CIM\_FilterEntryBase** クラスには、これらのプロパティがあります。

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
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)、キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("名前")

フィルター エントリが認識され、一意に識別されるラベルを定義します。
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
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、maxLen[**(256)、\[伝達\](/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ComputerSystem.Name") を**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)します。

スコープ ComputerSystem の名前。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-ipprotocolendpoint"} -->
## CIM_IPProtocolEndpoint WMI クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-ipprotocolendpoint
- Summary: IP の実行専用の ProtocolEndpoint。

IP の実行専用の ProtocolEndpoint。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[UMLPackagePath("CIM::Network::ProtocolEndpoints"), Version("2.19.1"), AMENDMENT]
class CIM_IPProtocolEndpoint : CIM_ProtocolEndpoint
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
};
```

### メンバー

**CIM\_IPProtocolEndpoint** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**CIM\_IPProtocolEndpoint** クラスには、これらのメソッドがあります。

| メソッド | 説明 |
| --- | --- |
| [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-ipprotocolendpoint-requeststatechange) | 要素の状態を *RequestedState* パラメーターで指定された値に変更するように要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、その参照が出力パラメーター *ジョブ* で返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。 |

#### プロパティ

**CIM\_IPProtocolEndpoint** クラスには、これらのプロパティがあります。

- **住所**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_IPProtocolEndpoint.IPv4Address"、"CIM\_IPProtocolEndpoint.IPv6Address")

このプロトコル エンドポイントが表す IP アドレス。このクラスの **AddressType** プロパティで定義されている適切な規約に従って書式設定されます (例: 171.79.6.40)。 この単一のプロパティは、特定の IPv4 および v6 アドレスに置き換えるために非推奨とされます。
- **AddressOrigin**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

IP アドレス、サブネット マスク、ゲートウェイが IPProtocolEndpoint に割り当てられた方法を識別します。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 |  |
| - **その他**<br>- 1 |  |
| - **該当なし**<br>- 2 |  |
| - **静的**<br>- 3 | 値は手動で割り当てられました。 |
| - **[DHCP]**<br>- 4 | 値は、動的ホスト構成プロトコルを使用して割り当てられました。 RFC 2131 および関連を参照してください。 |
| - **BOOTP**<br>- 5 | 値は BOOTP を使用して割り当てられました。 RFC 951 および関連を参照してください。 |
| - **IPv4 リンクローカル**<br>- 6 | 値は、IPv4 リンク ローカル プロトコルを使用して割り当てられました。 RFC 3927 を参照してください。 |
| - **DHCPv6**<br>- 7 | 値は DHCPv6 を使用して割り当てられました。 RFC 3315 を参照してください。 |
| - **IPv6AutoConfig**<br>- 8 | 値は、IPv6 AutoConfig プロトコルを使用して割り当てられました。 RFC 4862 を参照してください。 |
| - **DMTF 予約済み**<br>- 9 32767 |  |
| - **ベンダー予約済み**<br>- 32768 65535 |  |
- **［アドレスの種類］**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("値なし")

Address プロパティの形式を記述する列挙型。 クラスには IPv4 と v6 の両方のアドレスが含まれており、不要であるため、非推奨とされます。

- **不明な** (0)
- **IPv4** (1)
- **IPv6** (2)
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
- **IPv4Address**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

この ProtocolEndpoint が表す IPv4 アドレス。
- **IPv6Address**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

この ProtocolEndpoint が表す IPv6 アドレス。
- **IPVersionSupport**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ProtocolEndpoint.ProtocolIFType")

このプロパティは、このエンドポイントに対するさまざまなバージョンの IP プロトコルのサポートを明示的に定義します。 ProtocolIFType では、エンドポイントを IPv4 のみ (値 = 4096)、IPv6 のみ (値 = 4097)、または IPv4/v6 (値 = 4098) として記述することで、この機能も提供されるため、非推奨となっています。

- **不明な** (0)
- **IPv4 のみ** (1)
- **IPv6 のみ** (2)
- **IPv4 と IPv6 の両方** (3)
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

**OperationalStatus** プロパティは、非推奨の **Status** プロパティに代わるものです。 管理アプリケーション内で既存の **Status** プロパティが広く使用されているため、Microsoft はプロバイダーまたはインストルメンテーションで **Status** と **OperationalStatus** プロパティの両方を指定することを強くお勧めします。 インストルメント化されると、**Status** は (単一値であるため)、この要素のプライマリ状態も提供する必要があります。

このプロパティは、[**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | この時点では実装で  **OperationalStatus** を報告できないことを示します。 |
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
| - **ベンダー予約済み**<br>- 32768 65535 | Microsoft では、将来、*OperationalStatus* 値を追加するために、この未使用部分の範囲を予約しています。 |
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
- **PrefixLength**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

このプロトコル エンドポイントの IPv6 アドレスのプレフィックス長 (定義されている場合)。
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
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ProtocolEndpoint.OtherTypeDescription")、[**Override**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("ProtocolIFType")

ProtocolIFType の列挙は、ProtocolEndpoint のこのサブクラスの IP 関連値と予約値に制限されます。

- **その他** (1)
- **IANA 予約済み** (225 4095)
- **IPv4** (4096)
- **IPv6** (4097)
- **IPv4/v6** (4098)
- **DMTF 予約済み** (4301 32767)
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
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

注

このプロパティは非推奨となり、OperationalStatus **プロパティに**置き換えられます。 下位互換性のために **Status** プロパティの使用を選択する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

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
- **SubnetMask**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

このプロトコル エンドポイントの IPv4 アドレスのマスク (定義されている場合)。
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

| 要件 | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| [DLL] | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-ipprotocolendpoint-requeststatechange"} -->
## CIM\_IPProtocolEndpoint クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-ipprotocolendpoint-requeststatechange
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
- オフライン**の**  (6)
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-job"} -->
## CIM\_Job クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-job
- Summary: スクリプトや印刷ジョブなど、実行作業単位を表す論理要素。 ジョブは、ジョブをスケジュールまたはキューに入れることができ、その実行が 1 つのシステムに限定されるわけではないという点で、プロセスとは異なります。

スクリプトや印刷ジョブなど、実行作業単位を表す論理要素。 ジョブは、ジョブをスケジュールまたはキューに入れることができ、その実行が 1 つのシステムに限定されるわけではないという点で、プロセスとは異なります。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::CoreElements"), Abstract, Version("2.10.0"), AMENDMENT]
class CIM_Job : CIM_LogicalElement
{
  string   InstanceID;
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
  string   JobStatus;
  datetime TimeSubmitted;
  datetime ScheduledStartTime;
  datetime StartTime;
  datetime ElapsedTime;
  uint32   JobRunTimes = 1;
  uint8    RunMonth;
  sint8    RunDay;
  sint8    RunDayOfWeek;
  datetime RunStartInterval;
  uint16   LocalOrUtcTime;
  datetime UntilTime;
  string   Notify;
  string   Owner;
  uint32   Priority;
  uint16   PercentComplete;
  boolean  DeleteOnCompletion;
  uint16   ErrorCode;
  string   ErrorDescription;
  uint16   RecoveryAction;
  string   OtherRecoveryAction;
};
```

### メンバーズ

**CIM\_Job** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**CIM\_Job** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| [**KillJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-job-killjob) | KillJob は、順序付けされたシャットダウンと即時の強制終了の間に区別がないため、非推奨とされています。 |

#### プロパティ

**CIM\_Job** クラスには、これらのプロパティがあります。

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
- DeleteOnCompletion **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り/書き込み

完了時にジョブを自動的に削除するかどうかを示します。 定期的なジョブの "完了" は、**JobRunTimes** プロパティまたは untilTime *プロパティ*、または手動による介入によってジョブが終了されたときに定義されることに注意してください。 このプロパティが false に設定され、ジョブが完了した場合、このプロパティを更新するのではなく、DeleteInstance  extrinsic メソッドを使用してジョブを削除する必要があります。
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
- **ElapsedTime**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

ジョブが実行されている時間間隔、またはジョブが完了した場合の合計実行時間。 このプロパティは JobProcessingStatistics クラスにも存在することに注意してください。 このクラスは、この単一値プロパティに "最後の" ランタイムのみを格納できるため、定期的なジョブの処理情報をキャプチャするために必要です。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- **ErrorCode**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Job.ErrorDescription")

ベンダー固有のエラー コード。 ジョブがエラーなしで完了した場合は、値を 0 に設定する必要があります。 このプロパティは JobProcessingStatistics クラスにも存在することに注意してください。 このクラスは、この単一値プロパティに "最後の" 実行エラーのみを格納できるため、定期的なジョブの処理情報をキャプチャするために必要です。
- **ErrorDescription**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Job.ErrorCode")

ベンダー エラーの説明を含む自由形式の文字列。 このプロパティは JobProcessingStatistics クラスにも存在することに注意してください。 このクラスは、この単一値プロパティに "最後の" 実行エラーのみを格納できるため、定期的なジョブの処理情報をキャプチャするために必要です。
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
- **JobRunTimes**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

ジョブを実行する必要がある回数。 値 1 はジョブが繰り返されないことを示し、ゼロ以外の値はジョブが繰り返される回数の制限を示します。 0 は、ジョブを処理できる回数に制限がないことを示しますが、UntilTime の後、または手動による介入によって終了されます。 既定では、ジョブは 1 回処理されます。
- JobStatus **を** する
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

ジョブの状態を表す自由形式の文字列。 プライマリ状態は、継承された OperationalStatus プロパティに反映されます。 JobStatus では、実装固有の追加の詳細が提供されます。
- **LocalOrUtcTime**
    - - データ型: **uint16**
- アクセスの種類: 読み取り/書き込み

このプロパティは、RunStartInterval プロパティと UntilTime プロパティで表される時刻がローカル時刻または UTC 時刻を表すかどうかを示します。 時刻の値は、列挙値 2 の "UTC 時刻" を使用して世界中で同期されます。

- **現地時刻** (1)
- **UTC 時刻** (2)
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

ジョブのこのインスタンスのわかりやすい名前を示します。 さらに、わかりやすい名前を検索またはクエリのプロパティとして使用できます。

>
> [!ヒント]**Name** は、名前空間内で一意である必要はありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)から継承されます。
- **通知**
    - - データ型: 文字列
- アクセスの種類: 読み取り/書き込み

ジョブの完了または失敗時に通知を受け取るユーザー。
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
- **OtherRecoveryAction**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Job.RecoveryAction")

インスタンスの RecoveryAction プロパティが 1 ("Other") の場合の復旧アクションを記述する文字列。
- **所有者**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_OwningJobElement")

ジョブを送信したユーザー、またはジョブの作成の原因となったサービス名またはメソッド名。
- **完了の割合**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**MinValue**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("0")、maxValue[**("101")、PUnit ("percent")、\[単位\](/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Percent") を**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)します。

この値が要求された時点で完了したジョブの割合。 このプロパティは JobProcessingStatistics クラスにも存在することに注意してください。 このクラスは、この単一値プロパティに \'last\' 実行データのみを格納できるため、定期的なジョブの処理情報をキャプチャするために必要です。

値 101 は未定義であり、仕様の次のメジャー リビジョンでは許可されないことに注意してください。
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
- **優先度**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

ジョブの実行の緊急性または重要度を示します。 数値が小さい方が優先度が高くなります。 このプロパティは JobProcessingStatistics クラスにも存在することに注意してください。 このクラスは、ジョブの結果に影響を与える設定情報をキャプチャするために必要です。
- **RecoveryAction**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Job.OtherRecoveryAction")

ジョブの実行に失敗した場合に実行される復旧アクションについて説明します。

| 価値 | 意味 |
| --- | --- |
| - **不明な**<br>- 0 | 実行する復旧アクションについては不明です。 |
| - **その他の**<br>- 1 | 回復アクションは、OtherRecoveryAction プロパティで指定されます。 |
| - **継続しない**<br>- 2 | ジョブの実行を停止し、その状態を適切に更新します。 |
| - 次のジョブ **で続行する**<br>- 3 | キュー内の次のジョブを続行します。 |
| - ジョブ **の再実行を** する<br>- 4 | ジョブを再実行する必要があります。 |
| - 復旧ジョブ **を実行する**<br>- 5 | RecoveryJob リレーションシップを使用して関連付けられているジョブを実行します。 回復ジョブは、実行元のキューに既に存在している必要があることに注意してください。 |
- **RunDay**
    - - データ型: **sint8**
- アクセスの種類: 読み取り/書き込み
- 修飾子: [**MinValue**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("-31")、[**MaxValue**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("31")、[**modelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Job.RunMonth"、"CIM\_Job.RunDayOfWeek"、"CIM\_Job.RunStartInterval")

ジョブを処理する月の日。 このプロパティには、DayOfWeek の値に応じて、2 つの解釈があります。 1 つのケースでは、RunDay はジョブが処理される月の日を定義します。 この解釈は、DayOfWeek が 0 の場合に使用されます。 正または負の整数は、RunDay を月の初めまたは終わりから計算する必要があるかどうかを示します。 たとえば、5 は RunMonth の 5 日目を示し、-1 は RunMonth の最後の日を示します。

RunDayOfWeek が 0 でない場合、RunDay はジョブが処理される月の日であり、RunDayOfWeek と組み合わせて定義されます。 たとえば、RunDay が 15 で、RunDayOfWeek が Saturday の場合、ジョブは RunMonth の 15 日目以降の最初の土曜日 (たとえば、月の第 3 土曜日) に処理されます。 RunDay が 20 で、RunDayOfWeek が -Saturday の場合は、RunMonth の 20 日以前の最初の土曜日を示します。 RunDay が -1 で、RunDayOfWeek が -Sunday の場合、これは RunMonth の最後の日曜日を示します。
- **RunDayOfWeek**
    - - データ型: **sint8**
- アクセスの種類: 読み取り/書き込み
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Job.RunMonth"、"CIM\_Job.RunDay"、"CIM\_Job.RunStartInterval")

ジョブが処理される曜日を示すために RunDay と組み合わせて使用される正または負の整数。 RunDayOfWeek は 0 に設定され、月の正確な日 (3 月 1 日など) を示します。 正の整数 (日曜日、月曜日、...、土曜日を表します) は、指定した RunDay 以降に曜日が見つかったことを意味します。 負の整数 (-Sunday、-Monday、...、-Saturdayを表します) は、曜日が RunDay の前後にあることを意味します。

- **-土曜日** (-7)
- **-friday** (-6)
- **-木曜日** (-5)
- **-水曜日** (-4)
- **-火曜日** (-3)
- **-月曜日** (-2)
- **-日曜日の** (-1)
- **ExactDayOfMonth** (0)
- **日曜日の** (1)
- **月曜日** (2)
- **火曜日** (3)
- **水曜日** (4)
- **木曜日** (5)
- **金曜日** (6)
- **土曜日** (7)
- **RunMonth**
    - - データ型: **uint8**
- アクセスの種類: 読み取り/書き込み
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Job.RunDay"、"CIM\_Job.RunDayOfWeek"、"CIM\_Job.RunStartInterval")

ジョブを処理する必要がある月。 1 月には 0、2 月には 1 を指定します。

- **1 月** (0)
- **2 月** (1)
- **3 月** (2)
- **4 月** (3)
- **5 月** (4)
- **6 月** (5)
- **7 月** (6)
- **8 月** (7)
- **9 月** (8)
- **10 月** (9)
- **11 月** (10)
- **12 月** (11)
- **RunStartInterval**
    - - データ型: datetime
- アクセスの種類: 読み取り/書き込み
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Job.RunMonth"、"CIM\_Job.RunDay"、"CIM\_Job.RunDayOfWeek"、"CIM\_Job.RunStartInterval")

ジョブを処理する午前 0 時以降の時間間隔。 例えば

00000000020000.000000:000

は、ジョブを 2 時、現地時刻、または UTC 時刻 (LocalOrUtcTime プロパティを使用して区別) 以降に実行する必要があることを示します。
- ScheduledStartTime **の**
    - - データ型: datetime
- アクセスの種類: 読み取り/書き込み
- 修飾子: [**非推奨の**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_Job.RunMonth"、"CIM\_Job.RunDay"、"CIM\_Job.RunDayOfWeek"、"CIM\_Job.RunStartInterval")

現在のジョブの開始がスケジュールされている時刻。 この時刻は、実際の日付と時刻、またはこのプロパティが要求された時刻を基準とした間隔で表すことができます。 すべてのゼロの値は、ジョブが既に実行されていることを示します。 このプロパティは、より表現力の高いスケジュール プロパティ、RunMonth、RunDay、RunDayOfWeek、および RunStartInterval の代わりに非推奨とされます。
- StartTime **の**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

ジョブが実際に開始された時刻。 この時刻は、実際の日付と時刻、またはこのプロパティが要求された時刻を基準とした間隔で表すことができます。 このプロパティは JobProcessingStatistics クラスにも存在することに注意してください。 このクラスは、この単一値プロパティに "最後の" ランタイムのみを格納できるため、定期的なジョブの処理情報をキャプチャするために必要です。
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
- TimeSubmitted **の**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

ジョブが実行に送信された時刻。 すべてのゼロの値は、所有する要素が日付と時刻を報告できないことを示します。 したがって、ScheduledStartTime と StartTime は、値が要求された時間を基準にした間隔として報告されます。
- UntilTime **を** する
    - - データ型: datetime
- アクセスの種類: 読み取り/書き込み
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_Job.LocalOrUtcTime")

ジョブが無効であるか、停止する時間。 この時刻は、実際の日付と時刻、またはこのプロパティが要求された時刻を基準とした間隔で表すことができます。 9 個すべての値は、ジョブを無期限に実行できることを示します。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-job-killjob"} -->
## CIM\_Job クラスの KillJob メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-job-killjob
- Summary: KillJob は、順序付けされたシャットダウンと即時の強制終了の間に区別がないため、非推奨とされています。 RequestStateChange には、この区別を可能にする Terminate オプションと Kill オプションが用意されています。

KillJob は、順序付けされたシャットダウンと即時の強制終了の間に区別がないため、非推奨とされています。 [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob-requeststatechange) では、この区別を可能にする [終了] オプションと [強制終了] オプションが提供されます。

このジョブと基になるプロセスを強制終了し、未解決の関連付けを削除するメソッド。

### 構文

```mof
uint32 KillJob(
  [in] boolean DeleteOnKill
);
```

### パラメーター

- *DeleteOnKill* [in]
    - 終了時にジョブを自動的に削除するかどうかを示します。 このパラメーターは、プロパティ DeleteOnCompletion よりも優先されます。

### 戻り値

- **成功** (0)
- **サポートされていない** (1)
- **不明な** (2)
- **タイムアウト** (3)
- **失敗した** (4)
- **アクセス拒否** (6)
- **見つかりません** (7)
- **DMTF 予約** (8 32767)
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-lanendpoint"} -->
## CIM\_LANEndpoint クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-lanendpoint
- Summary: 関連するインターフェイス デバイスが LAN に接続されている場合に、データ フレームを送受信できる通信エンドポイント。 LAN エンドポイントには、イーサネット、トークン リング、FDDI インターフェイスが含まれます。

関連するインターフェイス デバイスが LAN に接続されている場合に、データ フレームを送受信できる通信エンドポイント。 LAN エンドポイントには、イーサネット、トークン リング、FDDI インターフェイスが含まれます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[UMLPackagePath("CIM::Network::ProtocolEndpoints"), Version("2.7.0"), AMENDMENT]
class CIM_LANEndpoint : CIM_ProtocolEndpoint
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
};
```

### メンバー

**CIM\_LANEndpoint** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**CIM\_LANEndpoint** クラスには、これらのメソッドがあります。

| メソッド | 説明 |
| --- | --- |
| [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-lanendpoint-requeststatechange) | 要素の状態を *RequestedState* パラメーターで指定された値に変更するように要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、その参照が出力パラメーター *ジョブ* で返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。 |

#### プロパティ

**CIM\_LANEndpoint** クラスには、次のプロパティがあります。

- **AliasAddresses**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用

LAN エンドポイントとの通信に使用できるその他のユニキャスト アドレス。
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
- **GroupAddresses**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用

LAN エンドポイントがリッスンするマルチキャスト アドレス。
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
- **LANID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_LANConnectivitySegment.LANID"、"CIM\_LANSegment.LANID")

エンドポイントが接続されている LAN セグメントのラベルまたは識別子。 エンドポイントが現在アクティブではないか接続されていない場合、またはこの情報が不明な場合、LANID は NULL になります。
- **LANType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ProtocolEndpoint.ProtocolType")[**、ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_LANConnectivitySegment.ConnectivityType"、"CIM\_LANSegment.LANType")

LAN で使用されるテクノロジの種類を示します。 このプロパティは、**ProtocolType** の代わりに非推奨となっています。これは [**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint) から継承されたリストであり、ここで指定された値を含みます。

- **不明な** (0)
- **その他** (1)
- **イーサネット** (2)
- **TokenRing** (3)
- **FDDI** (4)
- **MACアドレス**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (12)

LAN エンドポイントとの通信に使用されるプリンシパル ユニキャスト アドレス。 MAC アドレスは 12 桁の 16 進数の数字 (例: "010203040506") で書式設定され、各ペアは MAC アドレスの 6 オクテットの 1 つを RFC 2469 に従った "標準" ビット順で表します。
- **MaxDataSize**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用
- 修飾子: [**Units**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Bits")

LAN エンドポイントによって送受信できる最大の情報フィールド。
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
| - **不明**<br>- 0 | この時点では実装で  **OperationalStatus** を報告できないことを示します。 |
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
- **IP を使用したレイヤー 3 VLAN**  (136)
- **IPX を使用したレイヤー 3 VLAN**  (137)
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
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

注

このプロパティは非推奨となり、OperationalStatus **プロパティに**置き換えられます。 下位互換性のために **Status** プロパティの使用を選択する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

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
| 名前空間 | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-lanendpoint-requeststatechange"} -->
## CIM\_LANEndpoint クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-lanendpoint-requeststatechange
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
- オフライン**の**  (6)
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice"} -->
## CIM\_LogicalDevice クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice
- Summary: ハードウェア エンティティの抽象化またはエミュレーション。物理ハードウェアで実現される場合と実現できない場合があります。

ハードウェア エンティティの抽象化またはエミュレーション。物理ハードウェアで実現される場合と実現できない場合があります。 LogicalDevice の操作または構成の管理に使用される LogicalDevice の特性は、LogicalDevice オブジェクトに含まれているか、それに関連付けられています。 プリンターの操作プロパティの例としては、サポートされている用紙サイズや検出されるエラーがあります。 センサー デバイスの構成プロパティの例としては、しきい値の設定があります。 LogicalDevice にはさまざまな構成が存在する可能性があります。 これらの構成は、設定オブジェクトに含まれていて、LogicalDevice に関連付けられている可能性があります。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[UMLPackagePath("CIM::Core::Device"), Abstract, Version("2.8.0"), AMENDMENT]
class CIM_LogicalDevice : CIM_EnabledLogicalElement
{
  string   InstanceID;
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
  uint16   EnabledState = 5;
  string   OtherEnabledState;
  uint16   RequestedState = 12;
  uint16   EnabledDefault = 2;
  datetime TimeOfLastStateChange;
  uint16   TransitioningToState = 12;
  uint16   AvailableRequestedStates[];
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  string   DeviceID;
  boolean  PowerManagementSupported;
  uint16   PowerManagementCapabilities[];
  uint16   Availability;
  uint16   StatusInfo;
  uint32   LastErrorCode;
  string   ErrorDescription;
  boolean  ErrorCleared;
  string   OtherIdentifyingInfo[];
  uint64   PowerOnHours;
  uint64   TotalPowerOnHours;
  string   IdentifyingDescriptions[];
  uint16   AdditionalAvailability[];
  uint64   MaxQuiesceTime;
};
```

### メンバー

**CIM\_LogicalDevice** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**CIM\_LogicalDevice** クラスには、これらのメソッドがあります。

| メソッド | 説明 |
| --- | --- |
| [**EnableDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-enabledevice) | このメソッドは非推奨となり、機能が直接重複する、より一般的な [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-requeststatechange) メソッドがその代わりとなります。 |
| [**OnlineDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-onlinedevice) | このメソッドは非推奨となり、機能が直接重複する、より一般的な [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-requeststatechange) メソッドがその代わりとなります。 |
| [**QuiesceDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-quiescedevice) | このメソッドは非推奨となり、機能が直接重複する、より一般的な [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-requeststatechange) メソッドがその代わりとなります。 |
| [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-requeststatechange) | 要素の状態を *RequestedState* パラメーターで指定された値に変更するように要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、その参照が出力パラメーター *ジョブ* で返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。 |
| [**リセット**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-reset) | 論理デバイスのリセットを要求します。 |
| [**RestoreProperties**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-restoreproperties) | デバイスがバッキング ストア内の現在の構成、セットアップ、状態の情報を再確立することを要求します。 |
| [**SaveProperties**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-saveproperties) | デバイスがバッキング ストア内の現在の構成、セットアップ、状態の情報をキャプチャすることを要求します。 |
| [**SetPowerState**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-setpowerstate) | デバイスの電源状態を設定します。 このメソッドの使用は非推奨とされました。 代わりに、関連付けられている PowerManagementService クラスで SetPowerState メソッドを使用します。 |

#### プロパティ

**CIM\_LogicalDevice** クラスには、これらのプロパティがあります。

- **AdditionalAvailability**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_LogicalDevice.Availability")

可用性プロパティで指定された追加の可用性とデバイスの状態。 Availability プロパティは、デバイスのプライマリ状態と可用性を示します。 場合によっては、デバイスの完全な状態を示すには十分ではありません。 このような場合は、AdditionalAvailability プロパティを使用して詳細情報を提供できます。 たとえば、デバイスのプライマリ可用性は "Off line" (値 = 8) でもかまいませんが、低電力状態 (AdditonalAvailability 値 = 14)、またはデバイスが診断 (AdditionalAvailability 値 = 5、"テスト中") を実行している可能性があります。

- **その他** (1)
- **不明** (2)
- **実行中/フルパワー** (3)
- **警告** (4)
- **テスト中** (5)
- **該当なし** (6)
- **電源オフ** (7)
- **オフライン** (8)
- **時間外** (9)
- **低下** (10)
- **未インストール** (11)
- **インストール エラー** (12)
- **省電力 - 不明** (13)
- **省電力 - 低電力モード** (14)
- **省電力 - スタンバイ** (15)
- **電源サイクル** (16)
- **省電力 - 警告** (17)
- **一時停止** (18)
- **準備できていない** (19)
- **未構成** (20)
- **休止** (21)
- **可用性**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_LogicalDevice.AdditionalAvailability")

デバイスのプライマリ可用性と状態。 (追加の状態の情報は、追加の Availability 配列プロパティを使用して指定できます)。

| 値 | 意味 |
| --- | --- |
| - **その他**<br>- 1 |  |
| - **不明**<br>- 2 |  |
| - **実行中/フルパワー**<br>- 3 |  |
| - **警告**<br>- 4 |  |
| - **テスト中**<br>- 5 |  |
| - **適用不可**<br>- 6 |  |
| - **電源オフ**<br>- 7 |  |
| - **オフライン**<br>- 8 |  |
| - **オフデューティ**<br>- 9 |  |
| - **劣化**<br>- 10 |  |
| - **未インストール**<br>- 11 |  |
| - **インストール エラー**<br>- 12 |  |
| - **省電力 - 不明**<br>- 13 | デバイスは省電力モードであることがわかっていますが、このモードの正確な状態は不明です |
| - **省電力 - 低電力モード**<br>- 14 | デバイスは省電力状態ですが、まだ機能しており、パフォーマンスが低下している可能性があります。 |
| - **省電力 - スタンバイ**<br>- 15 | デバイスは機能していませんが、すぐにフルパワーになる可能性があります。 |
| - **電源サイクル**<br>- 16 |  |
| - **省電力 - 警告**<br>- 十七 | デバイスは警告状態ですが、省電力モードでもあります。 |
| - **一時停止**<br>- 18 |  |
| - **準備未完了**<br>- 19 |  |
| - **未構成**<br>- 20 |  |
| - **休止**<br>- 21 (二十一) |  |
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
| - **利用不可**<br>- 0 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **詳細情報なし**<br>- 1 | **PrimaryStatus** が **[OK]** に設定されている場合など、**PrimaryStatus** プロパティに詳細を追加する必要がないことを示します。 |
| - **負荷**<br>- 2 | 要素が機能するが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **予測される障害**<br>- 3 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **回復不可能なエラー**<br>- 4 | この要素が、人間の介入を必要とするエラー状態にあることを示します。 |
| - **サポートするエンティティでエラー**<br>- 5 | この要素が依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **DMTF 予約済み**<br>- 6 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
- **DeviceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

論理デバイスに一意の名前を付けるアドレスまたはその他の識別情報。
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

要素の有効または無効の状態を示します。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 |  |
| - **その他**<br>- 1 |  |
| - **有効**<br>- 2 | 要素は、コマンドを実行しているか、または実行している可能性があり、キューに登録されたコマンドを処理し、新しい要求をキューに入れます。 |
| - **無効**<br>- 3 | 要素はコマンドを実行せず、新しい要求を削除します。 |
| - **シャットダウン**<br>- 4 | 要素は Disabled 状態に移行中です。 |
| - **適用不可**<br>- 5 | この要素は有効化も無効化もできません。 |
| - **有効だがオフライン**<br>- 6 | 要素はコマンドを完了している可能性があり、新しい要求は削除されます。 |
| - **テスト中**<br>- 7 | 要素がテスト状態にあります。 |
| - **遅延**<br>- 8 | 要素はコマンドを完了している可能性があり、新しい要求はキューに入ります。 |
| - **休止**<br>- 9 | 要素は有効ですが、制限付きモードです。 要素の動作は有効な状態 (2) に似ていますが、制限された一連のコマンドのみを処理します。 その他のすべての要求はキューに入ります。 |
| - **開始中**<br>- 10 | 要素は有効な状態 (2) に移行中です。 新しい要求がキューに入ります。 |
| - **DMTF 予約済み**<br>- 11 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 65535 | 予約済み。 |
- **ErrorCleared**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

**LastErrorCode** で報告されたエラーがクリアされたことを示すブール型プロパティ。
- **ErrorDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_DeviceErrorData.ErrorDescription")

**LastErrorCode** に記録されたエラーの詳細、および実行できる是正措置に関する情報についての詳細情報を指定する自由形式の文字列。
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
- **IdentifyingDescriptions**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [ArrayType ("Indexed")**\[、ModelCorrespondence\](/ja-jp/windows/win32/wmisdk/standard-qualifiers)** ("CIM_LogicalDevice.OtherIdentifyingInfo")](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)

OtherIdentifyingInfo 配列内のエントリの背後にある説明と詳細を指定する自由形式の文字列の配列。 この配列の各エントリは、同じインデックスにある OtherIdentifyingInfo のエントリに関連していることに注意してください。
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
- **LastErrorCode**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_DeviceErrorData.LastErrorCode")

論理デバイスによって報告された最後のエラー コードをキャプチャします。
- **MaxQuiesceTime**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("値なし")、[**単位**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("MilliSeconds")

このプロパティは非推奨とされました。 休止の使用を評価するときに、この単一のプロパティは、デバイスが自動的に休止状態を終了するタイミングを記述するのに適していないと判断されました。 実際、デバイスが休止状態を終了する可能性が最も高いシナリオは、最大時間ではなく、キューに登録された未処理の要求の数に基づいていると判断されました。 これは再評価され、後で再配置されます。

デバイスが「休止」状態で実行できる最大時間 (ミリ秒単位)。 デバイスの状態は、可用性プロパティと AdditionalAvailability プロパティで定義されます。ここで、「休止」は値 21 によって伝達されます。 制限時間の終了時に発生するのは、デバイス固有です。 デバイスは、必要を失ったり、オフラインにしたり、他のアクションを実行したりする可能性があります。 値 0 は、デバイスが無期限に休止できることを示します。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

ジョブのこのインスタンスのユーザー フレンドリ名を示します。 さらに、ユーザー フレンドリ名は、検索またはクエリのプロパティとして使用できます。

>
> [!ヒント]**名前**は名前空間内で一意である必要はありません。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。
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

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | この時点では実装で  **OperationalStatus** を報告できないことを示します。 |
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
- **OtherIdentifyingInfo**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [ArrayType ("Indexed")、**\[MaxLen\](/ja-jp/windows/win32/wmisdk/standard-qualifiers)** (256)、**\[ModelCorrespondence\](/ja-jp/windows/win32/wmisdk/standard-qualifiers)** ("CIM_LogicalDevice.IdentifyingDescriptions")](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)

DeviceID 情報以外に論理デバイスを識別するために使用できる追加データをキャプチャします。 たとえば、このプロパティのデバイスのオペレーティング システムのユーザー フレンドリ名を保持します。
- **PowerManagementCapabilities**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_PowerManagementCapabilities.PowerCapabilities")

デバイスの電源管理機能を記述する列挙配列。 このプロパティの使用は非推奨とされました。 代わりに、関連付けられている **PowerManagementCapabilities** クラスの **PowerCapabilites** プロパティを使用する必要があります。

- **不明な** (0)
- **サポートされていません** (1)
- **無効** (2)
- **有効** (3)
- **自動省電力モード** (4)
- **電源状態設定可能** ( 5)
- **電源サイクルがサポートされています** (6)
- **時間指定電源オンがサポートされています** (7)
- **PowerManagementSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_PowerManagementCapabilities")

デバイスを電源管理できることを示すブール値。 このプロパティの使用は非推奨とされました。 代わりに、関連付けられた **PowerManagementCapabilities** クラス (ElementCapabilities リレーションシップを使用して関連付けられている) の存在は、電源管理がサポートされていることを示します。
- **PowerOnHours**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: **カウンター**、 [**単位**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("時間")

最後の電源サイクル以降にこのデバイスの電源がオンになっている連続した時間数。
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
- **ベンダー予約済み** (32768 = *値*)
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
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

注

このプロパティは非推奨となり、OperationalStatus **プロパティに**置き換えられます。 下位互換性のために **Status** プロパティの使用を選択する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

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
- **StatusInfo**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

論理デバイスが有効 (値 = 3)、無効 (値 = 4)、またはその他の (1) または不明 (2) 状態のどちらであるかを示します。 このプロパティが論理デバイスに適用されない場合は、値 5 (「適用不可」) を使用する必要があります。 **StatusInfo** は非推奨となり、**CIM\_ManagedSystemElement** から継承される追加の列挙値 ([EnabledState](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)) を持つ、より明確な名前のプロパティがその代わりとなります。

- **その他** (1)
- **不明** (2)
- **有効** (3)
- **無効** (4)
- **該当なし** (5)
- **SystemCreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)、[**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.CreationClassName")

スコープ システムの作成クラス名。
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)、[**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.Name")

スコープ システムの名前。
- **TimeOfLastStateChange**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

要素の有効な状態が最後に変更された日時。 要素の状態が変更されておらず、このプロパティが設定されている場合は、0 サイクル間隔の値に設定する必要があります。 状態変更が要求されたが、拒否された場合、またはまだ処理されていない場合は、このプロパティを更新しないでください。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。
- **TotalPowerOnHours**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: **カウンター**、 [**単位**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("時間")

このデバイスに電源が入った合計時間数。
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
| 名前空間 | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-enabledevice"} -->
## CIM\_LogicalDevice クラスの EnableDevice メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-enabledevice
- Summary: EnableDevice メソッドは、このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに非推奨になりました。

EnableDevice メソッドは、このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに非推奨になりました。

LogicalDevice を有効 ("有効" 入力パラメーター = TRUE) または無効 (= FALSE) にすることを要求します。 成功した場合、Device\'s StatusInfo/EnabledState プロパティは目的の状態 (有効/無効) を反映する必要があります。 このメソッドの関数は RequestedState プロパティと重複しています。 RequestedState は、最後の状態要求のレコード (つまり永続化された値) を保持するためにモデルに追加されました。 EnableDevice メソッドを呼び出すと、RequestedState プロパティが適切に設定されます。

要求が正常に実行された場合、戻りコードは 0、要求がサポートされていない場合は 1、エラーが発生した場合は他の値にする必要があります。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

### 構文

```mof
uint32 EnableDevice(
  [in] boolean Enabled
);
```

### パラメーター

- *有効 [* 入力]
    - TRUE の場合、デバイスを有効にします。FALSE の場合はデバイスが無効になります。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-onlinedevice"} -->
## CIM\_LogicalDevice クラスの OnlineDevice メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-onlinedevice
- Summary: OnlineDevice メソッドは、このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに非推奨になりました。

OnlineDevice メソッドは、このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに非推奨になりました。

LogicalDevice をオンラインにする ("オンライン" 入力パラメーター = TRUE) またはオフラインにする (= FALSE) ことを要求します。 "オンライン" は、デバイスが要求を受け入れる準備が整っており、動作していて完全に機能していることを示します。 この場合、Device\の Availability プロパティの値は 3 ("Running/Full Power") に設定されます。 "オフライン" は、デバイスが電源を入れ、動作しているが、機能する要求を処理しないことを示します。 オフライン状態では、デバイスで診断を実行したり、操作アラートを生成したりできます。 たとえば、プリンターで [オフライン] ボタンが押されると、デバイスは印刷ジョブを処理できなくなりますが、診断やメンテナンスに使用できます。

このメソッドが成功した場合、デバイスの Availability プロパティと AdditionalAvailability プロパティには、更新された状態が反映されている必要があります。 デバイスをオンラインまたはオフラインにしようとしたときにエラーが発生した場合、デバイスは現在の状態のままである必要があります。 IE では、要求が失敗した場合は、デバイスを不確定な状態のままにしないでください。 デバイスを "オンライン" に戻すときは、"オフライン" モードから、可能であれば、デバイスを最後の "オンライン" 状態に復元する必要があります。 EnabledState/StatusInfo が "Enabled" で構成されているデバイスのみをオンラインにするか、オフラインにすることができます。

OnlineDevice は、成功した場合は 0、要求がまったくサポートされていない場合は 1、デバイスの現在の状態のために要求がサポートされていない場合は 2、他のエラーが発生した場合は他の値を返す必要があります。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

このメソッドの関数は RequestedState プロパティと重複しています。 RequestedState は、最後の状態要求のレコード (つまり永続化された値) を保持するためにモデルに追加されました。 OnlineDevice メソッドを呼び出すと、RequestedState プロパティが適切に設定されます。

### 構文

```mof
uint32 OnlineDevice(
  [in] boolean Online
);
```

### パラメーター

- *オンライン* [入力]
    - TRUE の場合は、デバイスをオンラインにします。FALSE の場合は、デバイスをオフラインにします。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-quiescedevice"} -->
## CIM\_LogicalDevice クラスの QuiesceDevice メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-quiescedevice
- Summary: このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに、QuiesceDevice メソッドは非推奨になりました。

このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに、QuiesceDevice メソッドは非推奨になりました。

LogicalDevice が現在のすべてのアクティビティ ("休止" 入力パラメーター = TRUE) または再開アクティビティ (= FALSE) をクリーンに停止することを要求します。 この方法でデバイスを休止するには、そのデバイスの可用性 (または追加の可用性) が "Running/Full Power" (値 = 3) で、EnabledStatus/StatusInfo が "Enabled" である必要があります。 たとえば、休止状態の場合、デバイスが診断のためにオフラインになったり、電源オフやホット スワップで無効になったりする場合があります。 メソッドがデバイスを "アンキース" するには、そのデバイスの可用性 (または AdditionalAvailability) が "Quiesced" (値 = 21) で、EnabledStatus/StatusInfo が "Enabled" である必要があります。 この場合、デバイスは "有効" 状態と "実行中/完全電源" 状態に戻ります。

メソッドのリターン コードは、休止の成功または失敗を示す必要があります。 成功した場合は 0、要求がまったくサポートされていない場合は 1、デバイスの現在の状態のために要求がサポートされていない場合は 2、他のエラーが発生した場合は他の値が返されます。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

### 構文

```mof
uint32 QuiesceDevice(
  [in] boolean Quiesce
);
```

### パラメーター

- *休止* [in]
    - TRUE に設定すると、FALSE がアクティビティを再開した場合は、すべてのアクティビティが正常に停止します。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-requeststatechange"} -->
## CIM\_LogicalDevice クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-requeststatechange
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
- オフライン**の**  (6)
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-reset"} -->
## CIM\_LogicalDevice クラスの Reset メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-reset
- Summary: LogicalDevice のリセットを要求します。

LogicalDevice のリセットを要求します。 要求が正常に実行された場合は戻り値は 0、要求がサポートされていない場合は 1、エラーが発生した場合は他の値にする必要があります。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

### 構文

```mof
uint32 Reset();
```

### パラメーター

このメソッドにはパラメーターがありません。

### 戻り値

未定

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\standardcimv2 |
| ヘッダ | - Webhost.h |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-restoreproperties"} -->
## CIM\_LogicalDevice クラスの RestoreProperties メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-restoreproperties
- Summary: デバイスがバッキング ストアから構成、セットアップ、状態の情報を再確立することを要求します。

デバイスがバッキング ストアから構成、セットアップ、状態の情報を再確立することを要求します。 目的は、(SaveProperties メソッドを使用して) この情報を以前にキャプチャし、それを使用してデバイスをこの以前の "条件" に返します。 この方法は、すべてのデバイスでサポートされていない場合があります。 メソッドは、成功した場合は 0、要求がサポートされていない場合は 1、他のエラーが発生した場合は他の値を返す必要があります。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

### 構文

```mof
uint32 RestoreProperties();
```

### パラメーター

このメソッドにはパラメーターがありません。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-saveproperties"} -->
## CIM\_LogicalDevice クラスの SaveProperties メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-saveproperties
- Summary: デバイスがバッキング ストア内の現在の構成、セットアップ、状態の情報をキャプチャすることを要求します。

デバイスがバッキング ストア内の現在の構成、セットアップ、状態の情報をキャプチャすることを要求します。 目標は、この情報を後で (RestoreProperties メソッドを使用して) 使用して、デバイスを現在の "条件" に戻す方法です。 この方法は、すべてのデバイスでサポートされていない場合があります。 メソッドは、成功した場合は 0、要求がサポートされていない場合は 1、他のエラーが発生した場合は他の値を返す必要があります。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

### 構文

```mof
uint32 SaveProperties();
```

### パラメーター

このメソッドにはパラメーターがありません。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-setpowerstate"} -->
## CIM\_LogicalDevice クラスの SetPowerState メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-setpowerstate
- Summary: デバイスの電源状態を設定します。 このメソッドの使用は非推奨になりました。 代わりに、関連付けられている PowerManagementService クラスで SetPowerState メソッドを使用します。

デバイスの電源状態を設定します。 このメソッドの使用は非推奨になりました。 代わりに、関連付けられている PowerManagementService クラスで SetPowerState メソッドを使用します。

### 構文

```mof
uint32 SetPowerState(
  [in] uint16   PowerState,
  [in] datetime Time
);
```

### パラメーター

- *PowerState* [in]
    - 設定する電源状態。

- **フル パワー** (1)
- **パワーセーブ - 低電力モード** (2)
- **省電力 - スタンバイ** (3)
- **省電力 - その他の** (4)
- **電源サイクル** (5)
- **電源オフ** (6)
- *時間* [入力]
    - 時刻は、通常の日時値または間隔値 (メソッド呼び出しの受信時に間隔が開始されます) として、電源状態を設定する必要があるタイミングを示します。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicalelement"} -->
## CIM\_LogicalElement クラス (NetTCPIP) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalelement
- Summary: ファイル、プロセス、論理デバイスなど、抽象システム コンポーネントを表す System のすべてのコンポーネントの基本クラス。

ファイル、プロセス、論理デバイスなど、抽象システム コンポーネントを表す System のすべてのコンポーネントの基本クラス。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::CoreElements"), Abstract, Version("2.6.0"), AMENDMENT]
class CIM_LogicalElement : CIM_ManagedSystemElement
{
  string   InstanceID;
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
};
```

### メンバーズ

**CIM\_LogicalElement** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**CIM\_LogicalElement** クラスには、次のプロパティがあります。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicalport"} -->
## CIM\_LogicalPort クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport
- Summary: デバイスのポートまたは接続ポイントの抽象化。 このオブジェクトは、ポートに含まれるデバイスからの独立した管理特性がある場合にインスタンス化する必要があります。 例として、ファイバー チャンネル ポートと USB ポートがあります。

デバイスのポートまたは接続ポイントの抽象化。 このオブジェクトは、ポートに含まれるデバイスからの独立した管理特性がある場合にインスタンス化する必要があります。 例として、ファイバー チャンネル ポートと USB ポートがあります。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[UMLPackagePath("CIM::Device::Ports"), Version("2.10.0"), AMENDMENT]
class CIM_LogicalPort : CIM_LogicalDevice
{
  string   InstanceID;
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
  uint16   EnabledState = 5;
  string   OtherEnabledState;
  uint16   RequestedState = 12;
  uint16   EnabledDefault = 2;
  datetime TimeOfLastStateChange;
  uint16   TransitioningToState = 12;
  uint16   AvailableRequestedStates[];
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  string   DeviceID;
  boolean  PowerManagementSupported;
  uint16   PowerManagementCapabilities[];
  uint16   Availability;
  uint16   StatusInfo;
  uint32   LastErrorCode;
  string   ErrorDescription;
  boolean  ErrorCleared;
  string   OtherIdentifyingInfo[];
  uint64   PowerOnHours;
  uint64   TotalPowerOnHours;
  string   IdentifyingDescriptions[];
  uint16   AdditionalAvailability[];
  uint64   MaxQuiesceTime;
  uint64   Speed;
  uint64   MaxSpeed;
  uint64   RequestedSpeed;
  uint16   UsageRestriction;
  uint16   PortType;
  string   OtherPortType;
};
```

### メンバー

**CIM\_LogicalPort** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**CIM\_LogicalPort** クラスには、これらのメソッドがあります。

| メソッド | 説明 |
| --- | --- |
| [**EnableDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-enabledevice) | このメソッドは、このメソッドによって提供される機能と直接重複する、より一般的な [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-requeststatechange) メソッドの代わりに非推奨になりました。  このメソッドは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。 |
| [**OnlineDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-onlinedevice) | このメソッドは、このメソッドによって提供される機能と直接重複する、より一般的な [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-requeststatechange) メソッドの代わりに非推奨になりました。  このメソッドは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。 |
| [**QuiesceDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-quiescedevice) | このメソッドは、このメソッドによって提供される機能と直接重複する、より一般的な [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-requeststatechange) メソッドの代わりに非推奨になりました。  このメソッドは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。 |
| [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-requeststatechange) | 要素の状態を *RequestedState* パラメーターで指定された値に変更するように要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、その参照が出力パラメーター *ジョブ* で返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。 |
| [**リセット**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-reset) | 論理デバイスのリセットを要求します。  このメソッドは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。 |
| [**RestoreProperties**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-restoreproperties) | デバイスがバッキング ストアから構成、セットアップ、状態の情報を再確立することを要求します。  このメソッドは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。 |
| [**SaveProperties**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-saveproperties) | デバイスがバッキング ストア内の現在の構成、セットアップ、状態の情報をキャプチャすることを要求します。  このメソッドは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。 |
| [**SetPowerState**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-setpowerstate) | デバイスの電源状態を設定します。 このメソッドの使用は非推奨とされました。 代わりに、関連付けられている PowerManagementService クラスで SetPowerState メソッドを使用します。 このメソッドは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。 |

#### プロパティ

**CIM\_LogicalPort** クラスには、これらのプロパティがあります。

- **AdditionalAvailability**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_LogicalDevice.Availability")

可用性プロパティで指定された追加の可用性とデバイスの状態。 Availability プロパティは、デバイスのプライマリ状態と可用性を示します。 場合によっては、デバイスの完全な状態を示すには十分ではありません。 このような場合は、AdditionalAvailability プロパティを使用して詳細情報を提供できます。 たとえば、デバイスのプライマリ可用性は "Off line" (値 = 8) でもかまいませんが、低電力状態 (AdditonalAvailability value=14)、またはデバイスが診断 (AdditionalAvailability 値 =5、"In Test") を実行している可能性があります。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。

- **その他** (1)
- **不明** (2)
- **実行中/フルパワー** (3)
- **警告** (4)
- **テスト中** (5)
- **該当なし** (6)
- **電源オフ** (7)
- **オフライン** (8)
- **時間外** (9)
- **低下** (10)
- **未インストール** (11)
- **インストール エラー** (12)
- **省電力 - 不明** (13)
- **省電力 - 低電力モード** (14)
- **省電力 - スタンバイ** (15)
- **電源サイクル** (16)
- **省電力 - 警告** (17)
- **一時停止** (18)
- **準備できていない** (19)
- **未構成** (20)
- **休止** (21)
- **可用性**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_LogicalDevice.AdditionalAvailability")

デバイスのプライマリ可用性と状態。 (追加の状態情報は、追加の可用性配列プロパティを使用して指定できます)。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **その他**<br>- 1 |  |
| - **不明**<br>- 2 |  |
| - **実行中/フルパワー**<br>- 3 |  |
| - **警告**<br>- 4 |  |
| - **テスト中**<br>- 5 |  |
| - **適用不可**<br>- 6 |  |
| - **電源オフ**<br>- 7 |  |
| - **オフライン**<br>- 8 |  |
| - **オフデューティ**<br>- 9 |  |
| - **劣化**<br>- 10 |  |
| - **未インストール**<br>- 11 |  |
| - **インストール エラー**<br>- 12 |  |
| - **省電力 - 不明**<br>- 13 | デバイスは省電力モードであることがわかっていますが、このモードの正確な状態は不明です |
| - **省電力 - 低電力モード**<br>- 14 | デバイスは省電力状態ですが、まだ機能しており、パフォーマンスが低下している可能性があります。 |
| - **省電力 - スタンバイ**<br>- 15 | デバイスは機能していませんが、すぐにフルパワーになる可能性があります。 |
| - **電源サイクル**<br>- 16 |  |
| - **省電力 - 警告**<br>- 十七 | デバイスは警告状態ですが、省電力モードでもあります。 |
| - **一時停止**<br>- 18 |  |
| - **準備未完了**<br>- 19 |  |
| - **未構成**<br>- 20 |  |
| - **休止**<br>- 21 (二十一) |  |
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

インスタンスの作成で使用されるクラスまたはサブクラスの名前を示します。 このプロパティをこのクラスの他のキー プロパティと一緒に使うと、このクラスとそのサブクラスのすべてのインスタンスを一意に識別できます。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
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
| - **利用不可**<br>- 0 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **詳細情報なし**<br>- 1 | **PrimaryStatus** が **[OK]** に設定されている場合など、**PrimaryStatus** プロパティに詳細を追加する必要がないことを示します。 |
| - **負荷**<br>- 2 | 要素が機能するが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **予測される障害**<br>- 3 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **回復不可能なエラー**<br>- 4 | この要素が、人間の介入を必要とするエラー状態にあることを示します。 |
| - **サポートするエンティティでエラー**<br>- 5 | この要素が依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **DMTF 予約済み**<br>- 6 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
- **DeviceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

論理デバイスに一意の名前を付けるアドレスまたはその他の識別情報

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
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

要素の有効または無効の状態を示します。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 |  |
| - **その他**<br>- 1 |  |
| - **有効**<br>- 2 | 要素は、コマンドを実行しているか、または実行している可能性があり、キューに登録されたコマンドを処理し、新しい要求をキューに入れます。 |
| - **無効**<br>- 3 | 要素はコマンドを実行せず、新しい要求を削除します。 |
| - **シャットダウン**<br>- 4 | 要素は Disabled 状態に移行中です。 |
| - **適用不可**<br>- 5 | この要素は有効化も無効化もできません。 |
| - **有効だがオフライン**<br>- 6 | 要素はコマンドを完了している可能性があり、新しい要求は削除されます。 |
| - **テスト中**<br>- 7 | 要素がテスト状態にあります。 |
| - **遅延**<br>- 8 | 要素はコマンドを完了している可能性があり、新しい要求はキューに入ります。 |
| - **休止**<br>- 9 | 要素は有効ですが、制限付きモードです。 要素の動作は有効な状態 (2) に似ていますが、制限された一連のコマンドのみを処理します。 その他のすべての要求はキューに入ります。 |
| - **開始中**<br>- 10 | 要素は有効な状態 (2) に移行中です。 新しい要求がキューに入ります。 |
| - **DMTF 予約済み**<br>- 11 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 65535 | 予約済み。 |
- **ErrorCleared**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

LastErrorCode **で**報告されたエラーがクリアされたことを示すブール型プロパティ。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
- **ErrorDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_DeviceErrorData.ErrorDescription")

**LastErrorCode** に記録されたエラーの詳細、および実行できる是正措置に関する情報についての詳細情報を提供する自由形式の文字列。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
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
- **IdentifyingDescriptions**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [ArrayType ("Indexed")**\[、ModelCorrespondence\](/ja-jp/windows/win32/wmisdk/standard-qualifiers)** ("CIM_LogicalDevice.OtherIdentifyingInfo")](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)

OtherIdentifyingInfo 配列内のエントリの背後にある説明と詳細を指定する自由形式の文字列の配列。 この配列の各エントリは、同じインデックスにある OtherIdentifyingInfo のエントリに関連していることに注意してください。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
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
- **LastErrorCode**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_DeviceErrorData.LastErrorCode")

論理デバイスによって報告された最後のエラー コードをキャプチャします。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
- **MaxQuiesceTime**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("値なし")、[**単位**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("MilliSeconds")

このプロパティは非推奨とされました。 休止の使用を評価するときに、この単一のプロパティは、デバイスが自動的に休止状態を終了するタイミングを記述するのに適していないと判断されました。 実際、デバイスが休止状態を終了する可能性が最も高いシナリオは、最大時間ではなく、キューに登録された未処理の要求の数に基づいていると判断されました。 これは再評価され、後で再配置されます。

デバイスが「休止」状態で実行できる最大時間 (ミリ秒単位)。 デバイスの状態は、可用性プロパティと AdditionalAvailability プロパティで定義されます。ここで、「休止」は値 21 によって伝達されます。 制限時間の終了時に発生するのは、デバイス固有です。 デバイスは、必要を失ったり、オフラインにしたり、他のアクションを実行したりする可能性があります。 値 0 は、デバイスが無期限に再メイン休止できることを示します。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
- **MaxSpeed**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: **PUnit** ("bit/second"), [**Units**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Bits per Second")

ポートの最大帯域幅 (1 秒あたりのビット数)。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

ジョブのこのインスタンスのユーザー フレンドリ名を示します。 さらに、ユーザー フレンドリ名は、検索またはクエリのプロパティとして使用できます。

>
> [!ヒント]**名前**は名前空間内で一意である必要はありません。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。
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

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | この時点では実装で  **OperationalStatus** を報告できないことを示します。 |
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
- **OtherIdentifyingInfo**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [ArrayType ("Indexed")、**\[MaxLen\](/ja-jp/windows/win32/wmisdk/standard-qualifiers)** (256)、**\[ModelCorrespondence\](/ja-jp/windows/win32/wmisdk/standard-qualifiers)** ("CIM_LogicalDevice.IdentifyingDescriptions")](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)

DeviceID 情報以外に論理デバイスを識別するために使用できる追加データをキャプチャします。 たとえば、このプロパティのデバイスのオペレーティング システムのユーザー フレンドリ名を保持します。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
- **OtherPortType**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_LogicalPort.PortType")

PortType が 1 ("その他") に設定されている場合のモジュールの種類について説明します。
- **PortType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_NetworkPort.OtherNetworkPortType")

サブクラスで Type プロパティの一貫性のある名前付けを強制し、NetworkPort のすべてのインスタンスに対して一意の列挙値を保証するように定義します。 1 ("その他") に設定すると、関連する **OtherPortType** プロパティにはポートの種類の文字列の説明が含まれます。 サブクラスが特定の種類のポートをオーバーライドして定義できるようにする値の範囲 (DMTF\_Reserved) が定義されています。

- **不明な** (0)
- **その他** (1)
- **利用不可** (2)
- **DMTF 予約済み** (3 15999)
- **ベンダー予約済み** (16000 65535)
- **PowerManagementCapabilities**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_PowerManagementCapabilities.PowerCapabilities")

デバイスの電源管理機能を記述する列挙配列。 このプロパティの使用は非推奨とされました。 代わりに、**関連付けられている PowerManagementCapabilities クラスの PowerCapabilites** プロパティを使用する必要があります。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。

- **不明な** (0)
- **サポートされていません** (1)
- **無効** (2)
- **有効** (3)
- **自動省電力モード** (4)
- **電源状態設定可能** ( 5)
- **電源サイクルがサポートされています** (6)
- **時間指定電源オンがサポートされています** (7)
- **PowerManagementSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_PowerManagementCapabilities")

デバイスを電源管理できることを示すブール値。 このプロパティの使用は非推奨とされました。 代わりに、関連付けられた **PowerManagementCapabilities クラス (ElementCapabilities** リレーションシップを使用して関連付けられている) の存在は、電源管理がサポートされていることを示します。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
- **PowerOnHours**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: **カウンター**、 [**単位**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("時間")

最後の電源サイクル以降にこのデバイスの電源がオンになっている連続した時間数。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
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
- **ベンダー予約済み** (32768 = *値*)
- **RequestedSpeed**
    - - データ型: **uint64**
- アクセスのタイプ: 読み取り/書き込み
- 修飾子: [ModelCorrespondence ("CIM_LogicalPort.Speed")、](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)[PUnit](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("bit/second")、**Units** ("Bits per Second")

ポートの要求された帯域幅 (1 秒あたりのビット数)。 実際の帯域幅は LogicalPort.Speed で報告されます。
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
- **速度**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: **PUnit** ("bit/second"), [**Units**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Bits per Second")

ポートの帯域幅 (1 秒あたりのビット数)。
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

注

このプロパティは非推奨となり、OperationalStatus **プロパティに**置き換えられます。 下位互換性のために **Status** プロパティの使用を選択する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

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
- **StatusInfo**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

論理デバイスが有効 (値 = 3)、無効 (値 = 4)、またはその他の (1) または不明 (2) 状態のどちらであるかを示します。 このプロパティが論理デバイスに適用されない場合は、値 5 (「適用不可」) を使用する必要があります。 **StatusInfo** は、CIM\_ManagedSystemElementから継承される追加の列挙値 ([EnabledState](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)) を持つより明確な名前のプロパティの代わりに非推奨になりました。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。

- **その他** (1)
- **不明** (2)
- **有効** (3)
- **無効** (4)
- **該当なし** (5)
- **SystemCreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)、[**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.CreationClassName")

スコープ システムの CreationClassName。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)、[**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.Name")

スコープ システムの名前。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
- **TimeOfLastStateChange**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

要素の有効な状態が最後に変更された日時。 要素の状態が変更されておらず、このプロパティが設定されている場合は、0 サイクル間隔の値に設定する必要があります。 状態変更が要求されたが、拒否された場合、またはまだ処理されていない場合は、このプロパティを更新しないでください。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。
- **TotalPowerOnHours**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: **カウンター**、 [**単位**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("時間")

このデバイスに電源が入った合計時間数。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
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
- **UsageRestriction**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

状況によっては、LogicalPort がフロントエンド ポートまたはバックエンド ポートとして識別される場合があります。 この状況の例としては、ディスク ドライブと通信するバックエンド ポートとホストと通信するフロントエンド ポートがあるストレージ アレイがあります。 ポートの使用に制限がない場合は、値を [制限なし] に設定する必要があります。

- **不明な** (0)
- **フロントエンドのみ** (2)
- **バックエンドのみ** (3)
- **制限なし** (4)

### 要件

| Requirement | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-enabledevice"} -->
## CIM\_LogicalPort クラスの EnableDevice メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-enabledevice
- Summary: EnableDevice メソッドは、このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに非推奨になりました。

EnableDevice メソッドは、このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに非推奨になりました。

LogicalDevice を有効 ("有効" 入力パラメーター = TRUE) または無効 (= FALSE) にすることを要求します。 成功した場合、Device\'s StatusInfo/EnabledState プロパティは目的の状態 (有効/無効) を反映する必要があります。 このメソッドの関数は RequestedState プロパティと重複しています。 RequestedState は、最後の状態要求のレコード (つまり永続化された値) を保持するためにモデルに追加されました。 EnableDevice メソッドを呼び出すと、RequestedState プロパティが適切に設定されます。

要求が正常に実行された場合、戻りコードは 0、要求がサポートされていない場合は 1、エラーが発生した場合は他の値にする必要があります。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

### 構文

```mof
uint32 EnableDevice(
  [in] boolean Enabled
);
```

### パラメーター

- *有効 [* 入力]
    - TRUE の場合、デバイスを有効にします。FALSE の場合はデバイスが無効になります。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-onlinedevice"} -->
## CIM\_LogicalPort クラスの OnlineDevice メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-onlinedevice
- Summary: OnlineDevice メソッドは、このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに非推奨になりました。

OnlineDevice メソッドは、このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに非推奨になりました。

LogicalDevice をオンラインにする ("オンライン" 入力パラメーター = TRUE) またはオフラインにする (= FALSE) ことを要求します。 "オンライン" は、デバイスが要求を受け入れる準備が整っており、動作していて完全に機能していることを示します。 この場合、Device\の Availability プロパティの値は 3 ("Running/Full Power") に設定されます。 "オフライン" は、デバイスが電源を入れ、動作しているが、機能する要求を処理しないことを示します。 オフライン状態では、デバイスで診断を実行したり、操作アラートを生成したりできます。 たとえば、プリンターで [オフライン] ボタンが押されると、デバイスは印刷ジョブを処理できなくなりますが、診断やメンテナンスに使用できます。

このメソッドが成功した場合、デバイスの Availability プロパティと AdditionalAvailability プロパティには、更新された状態が反映されている必要があります。 デバイスをオンラインまたはオフラインにしようとしたときにエラーが発生した場合、デバイスは現在の状態のままである必要があります。 IE では、要求が失敗した場合は、デバイスを不確定な状態のままにしないでください。 デバイスを "オンライン" に戻すときは、"オフライン" モードから、可能であれば、デバイスを最後の "オンライン" 状態に復元する必要があります。 EnabledState/StatusInfo が "Enabled" で構成されているデバイスのみをオンラインにするか、オフラインにすることができます。

OnlineDevice は、成功した場合は 0、要求がまったくサポートされていない場合は 1、デバイスの現在の状態のために要求がサポートされていない場合は 2、他のエラーが発生した場合は他の値を返す必要があります。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

このメソッドの関数は RequestedState プロパティと重複しています。 RequestedState は、最後の状態要求のレコード (つまり永続化された値) を保持するためにモデルに追加されました。 OnlineDevice メソッドを呼び出すと、RequestedState プロパティが適切に設定されます。

### 構文

```mof
uint32 OnlineDevice(
  [in] boolean Online
);
```

### パラメーター

- *オンライン* [入力]
    - TRUE の場合は、デバイスをオンラインにします。FALSE の場合は、デバイスをオフラインにします。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-quiescedevice"} -->
## CIM\_LogicalPort クラスの QuiesceDevice メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-quiescedevice
- Summary: このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに、QuiesceDevice メソッドは非推奨になりました。

このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに、QuiesceDevice メソッドは非推奨になりました。

LogicalDevice が現在のすべてのアクティビティ ("休止" 入力パラメーター = TRUE) または再開アクティビティ (= FALSE) をクリーンに停止することを要求します。 この方法でデバイスを休止するには、そのデバイスの可用性 (または追加の可用性) が "Running/Full Power" (値 = 3) で、EnabledStatus/StatusInfo が "Enabled" である必要があります。 たとえば、休止状態の場合、デバイスが診断のためにオフラインになったり、電源オフやホット スワップで無効になったりする場合があります。 メソッドがデバイスを "アンキース" するには、そのデバイスの可用性 (または AdditionalAvailability) が "Quiesced" (値 = 21) で、EnabledStatus/StatusInfo が "Enabled" である必要があります。 この場合、デバイスは "有効" 状態と "実行中/完全電源" 状態に戻ります。

メソッドのリターン コードは、休止の成功または失敗を示す必要があります。 成功した場合は 0、要求がまったくサポートされていない場合は 1、デバイスの現在の状態のために要求がサポートされていない場合は 2、他のエラーが発生した場合は他の値が返されます。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

### 構文

```mof
uint32 QuiesceDevice(
  [in] boolean Quiesce
);
```

### パラメーター

- *休止* [in]
    - TRUE に設定すると、FALSE がアクティビティを再開した場合は、すべてのアクティビティが正常に停止します。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-requeststatechange"} -->
## CIM\_LogicalPort クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-requeststatechange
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
- オフライン**の**  (6)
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-reset"} -->
## CIM\_LogicalPort クラスの Reset メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-reset
- Summary: LogicalDevice のリセットを要求します。

LogicalDevice のリセットを要求します。 要求が正常に実行された場合は戻り値は 0、要求がサポートされていない場合は 1、エラーが発生した場合は他の値にする必要があります。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

### 構文

```mof
uint32 Reset();
```

### パラメーター

このメソッドにはパラメーターがありません。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-restoreproperties"} -->
## CIM\_LogicalPort クラスの RestoreProperties メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-restoreproperties
- Summary: デバイスがバッキング ストアから構成、セットアップ、状態の情報を再確立することを要求します。

デバイスがバッキング ストアから構成、セットアップ、状態の情報を再確立することを要求します。 目的は、(SaveProperties メソッドを使用して) この情報を以前にキャプチャし、それを使用してデバイスをこの以前の "条件" に返します。 この方法は、すべてのデバイスでサポートされていない場合があります。 メソッドは、成功した場合は 0、要求がサポートされていない場合は 1、他のエラーが発生した場合は他の値を返す必要があります。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

### 構文

```mof
uint32 RestoreProperties();
```

### パラメーター

このメソッドにはパラメーターがありません。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-saveproperties"} -->
## CIM\_LogicalPort クラスの SaveProperties メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-saveproperties
- Summary: デバイスがバッキング ストア内の現在の構成、セットアップ、状態の情報をキャプチャすることを要求します。

デバイスがバッキング ストア内の現在の構成、セットアップ、状態の情報をキャプチャすることを要求します。 目標は、この情報を後で (RestoreProperties メソッドを使用して) 使用して、デバイスを現在の "条件" に戻す方法です。 この方法は、すべてのデバイスでサポートされていない場合があります。 メソッドは、成功した場合は 0、要求がサポートされていない場合は 1、他のエラーが発生した場合は他の値を返す必要があります。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

### 構文

```mof
uint32 SaveProperties();
```

### パラメーター

このメソッドにはパラメーターがありません。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-setpowerstate"} -->
## CIM\_LogicalPort クラスの SetPowerState メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport-setpowerstate
- Summary: デバイスの電源状態を設定します。 このメソッドの使用は非推奨になりました。 代わりに、関連付けられている PowerManagementService クラスで SetPowerState メソッドを使用します。

デバイスの電源状態を設定します。 このメソッドの使用は非推奨になりました。 代わりに、関連付けられている PowerManagementService クラスで SetPowerState メソッドを使用します。

### 構文

```mof
uint32 SetPowerState(
  [in] uint16   PowerState,
  [in] datetime Time
);
```

### パラメーター

- *PowerState* [in]
    - 設定する電源状態。

- **フル パワー** (1)
- **パワーセーブ - 低電力モード** (2)
- **省電力 - スタンバイ** (3)
- **省電力 - その他の** (4)
- **電源サイクル** (5)
- **電源オフ** (6)
- *時間* [入力]
    - 時刻は、通常の日時値または間隔値 (メソッド呼び出しの受信時に間隔が開始されます) として、電源状態を設定する必要があるタイミングを示します。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-managedelement"} -->
## CIM\_ManagedElement クラス (NetTCPIP) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement
- Summary: CIM スキーマ内の非アソシエーション クラスに共通のスーパークラス (または継承ツリーの最上位) を提供する抽象クラス。

CIM スキーマ内の非アソシエーション クラスに共通のスーパークラス (または継承ツリーの最上位) を提供する抽象クラス。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Abstract, UMLPackagePath("CIM::Core::CoreElements"), Version("2.19.0"), AMENDMENT]
class CIM_ManagedElement
{
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**CIM\_ManagedElement** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**CIM\_ManagedElement** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの短いテキスト説明が含まれています。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのテキストの説明を提供します。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

含まれる名前空間のスコープ内で、このクラスのインスタンスを一意かつ不透明に識別します。

>
> [!重要]
>
> 名前空間内で一意性を確保するために、**InstanceID** の値を次のパターンで構築する必要があります。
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement"} -->
## CIM\_ManagedSystemElement クラス (NetTCPIP) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement
- Summary: システム要素階層の基本クラス。

システム要素階層の基本クラス。 識別可能なシステム コンポーネントは、このクラスに含める候補です。 例としては、ファイルなどのソフトウェア コンポーネントがあります。ディスク ドライブやコントローラーなどのデバイス。およびチップやカードなどの物理コンポーネント。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::CoreElements"), Abstract, Version("2.22.0"), AMENDMENT]
class CIM_ManagedSystemElement : CIM_ManagedElement
{
  string   InstanceID;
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
};
```

### メンバーズ

**CIM\_ManagedSystemElement** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**CIM\_ManagedSystemElement** クラスには、次のプロパティがあります。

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
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

ジョブのこのインスタンスのわかりやすい名前を示します。 さらに、わかりやすい名前を検索またはクエリのプロパティとして使用できます。

>
> [!ヒント]**Name** は、名前空間内で一意である必要はありません。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

要素の現在の操作条件を示します。 このプロパティは、要素の現在の状態の詳細を提供するために使用できます。 また、遷移状態を示すこともできます。 **NULL** 値は、インストルメンテーションがこのプロパティをサポートしていないことを示します。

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

指定できる値は次のとおりです。

- **不明な** (0)
- **OK** (1)
- **低下した** (2)
- **エラー** (3)
- **DMTF 予約** (4 32767)
- **ベンダー予約** (32768 = *値*)
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨の**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、maxLen(10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

手記

このプロパティは非推奨となり、**OperationalStatus** プロパティに置き換えられます。 下位互換性のために **Status** プロパティを使用する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe"} -->
## CIM\_NetworkPipe クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe
- Summary: エンドポイント間の接続または証跡の状態と管理を表します。

エンドポイント間の接続または証跡の状態と管理を表します。

このオブジェクトは、エンドポイントではなく、パイプ自体の管理 (その状態、構成など) に重点を置いているため、エンドポイント ([**CIM\_ActiveConnection**](https://learn.microsoft.com/ja-jp/previous-versions//cc136779%28v=vs.85%29)) 間の関連付けとは異なります。ネットワーク パイプは、ネットワークのコンテキストで定義され、情報の転送を表します。 . . 間。 . . endpoints'。 これらの概念は、ITU の M.3100 仕様の Pipe オブジェクトの定義に沿っています。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Network::Pipes"), Version("2.19.0"), AMENDMENT]
class CIM_NetworkPipe : CIM_EnabledLogicalElement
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
};
```

### メンバーズ

**CIM\_NetworkPipe** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**CIM\_NetworkPipe** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| RequestStateChange[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe-requeststatechange) | *RequestedState* パラメーターで指定された値に要素の状態を変更することを要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、ジョブ 出力パラメーターでその参照が返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。 |

#### プロパティ

**CIM\_NetworkPipe** クラスには、これらのプロパティがあります。

- **AggregationBehavior**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

パイプが下位レベルのパイプで構成されているかどうかを示します。その場合、これらの下位レベルのパイプを (並列または順番に) 集計する方法を示します。 組み合わされる NetworkPipe の特定のインスタンスについては、NetworkPipeComposition アソシエーションを使用して説明します。

- **不明な** (0)
- **Lower-Level コンポジション** (2)
- **並列結合** (3)
- シーケンス**で結合された**  (4)
- AvailableRequestedStates **の**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.RequestStateChange", "CIM\_EnabledLogicalElementCapabilities.RequestedStatesSupported")

AvailableRequestedStates は、状態変更を開始するために使用される、RequestStateChange メソッドの RequestedState パラメーターに使用できる値を示します。 一覧表示される値は、選択した値がCIM\_EnabledLogicalElementの現在の状態の関数であるCIM\_EnabledLogicalElementCapabilitiesの関連付けられたインスタンスの RequestedStatesSupported プロパティに含まれる値のサブセットである必要があります。 実装が使用可能な値のセットを現在の状態の関数としてアドバタイズできる場合、このプロパティは null 以外になる可能性があります。 実装が現在の状態の関数として使用可能な値のセットを判断できない場合、このプロパティは null になります。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement)から継承されます。

- **Enabled‭** (2)
- **無効** (3)
- **シャットダウン** (4)
- オフライン**の**  (6)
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
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.OtherEnabledState")、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("EnabledState")

EnabledState は、要素の有効状態と無効状態を示す整数列挙型です。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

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
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("InstanceID")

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
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")、 のオーバーライド ("RequestedState")

RequestedState は、要求されたメカニズムに関係なく、要素に対して最後に要求された状態または必要な状態を示す整数列挙型です。 要素の実際の状態は EnabledState で表されます。 このプロパティは、最後に要求された状態と現在の有効または無効な状態を比較するために提供されます。 EnabledState が 5 ("Not Applicable") に設定されている場合、このプロパティは意味を持たないことに注意してください。 RequestedState 列挙体の値の説明については、EnabledState プロパティの説明を参照してください。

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
- オフライン**の**  (6)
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
| Namespace | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe-requeststatechange"} -->
## CIM\_NetworkPipe クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkpipe-requeststatechange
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
- オフライン**の**  (6)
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-networkport"} -->
## CIM\_NetworkPort クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport
- Summary: NetworkPort は、物理コネクタやネットワーク チップのセットアップや操作などのネットワーク通信ハードウェアをネットワーク スタックの最下位レイヤーで論理的に表現したものです。

NetworkPort は、物理コネクタやネットワーク チップのセットアップや操作などのネットワーク通信ハードウェアをネットワーク スタックの最下位レイヤーで論理的に表現したものです。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[UMLPackagePath("CIM::Device::Ports"), Version("2.10.0"), AMENDMENT]
class CIM_NetworkPort : CIM_LogicalPort
{
  string   InstanceID;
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
  uint16   EnabledState = 5;
  string   OtherEnabledState;
  uint16   RequestedState = 12;
  uint16   EnabledDefault = 2;
  datetime TimeOfLastStateChange;
  uint16   TransitioningToState = 12;
  uint16   AvailableRequestedStates[];
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  string   DeviceID;
  boolean  PowerManagementSupported;
  uint16   PowerManagementCapabilities[];
  uint16   Availability;
  uint16   StatusInfo;
  uint32   LastErrorCode;
  string   ErrorDescription;
  boolean  ErrorCleared;
  string   OtherIdentifyingInfo[];
  uint64   PowerOnHours;
  uint64   TotalPowerOnHours;
  string   IdentifyingDescriptions[];
  uint16   AdditionalAvailability[];
  uint64   MaxQuiesceTime;
  uint64   MaxSpeed;
  uint64   RequestedSpeed;
  uint16   UsageRestriction;
  uint16   PortType;
  string   OtherPortType;
  uint64   Speed;
  string   OtherNetworkPortType;
  uint16   PortNumber;
  uint16   LinkTechnology;
  string   OtherLinkTechnology;
  string   PermanentAddress;
  string   NetworkAddresses[];
  boolean  FullDuplex;
  boolean  AutoSense;
  uint64   SupportedMaximumTransmissionUnit;
  uint64   ActiveMaximumTransmissionUnit;
};
```

### メンバー

**CIM\_NetworkPort** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**CIM\_NetworkPort** クラスには、これらのメソッドがあります。

| メソッド | 説明 |
| --- | --- |
| [**EnableDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport-enabledevice) | このメソッドは、このメソッドによって提供される機能と直接重複する、より一般的な [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-requeststatechange) メソッドの代わりに非推奨になりました。  このメソッドは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。 |
| [**OnlineDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport-onlinedevice) | このメソッドは、このメソッドによって提供される機能と直接重複する、より一般的な [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-requeststatechange) メソッドの代わりに非推奨になりました。  このメソッドは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。 |
| [**QuiesceDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport-quiescedevice) | このメソッドは、このメソッドによって提供される機能と直接重複する、より一般的な [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice-requeststatechange) メソッドの代わりに非推奨になりました。  このメソッドは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。 |
| [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport-requeststatechange) | 要素の状態を *RequestedState* パラメーターで指定された値に変更するように要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、その参照が出力パラメーター *ジョブ* で返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。 |
| [**リセット**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport-reset) | 論理デバイスのリセットを要求します。  このメソッドは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。 |
| [**RestoreProperties**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport-restoreproperties) | デバイスがバッキング ストアから構成、セットアップ、状態の情報を再確立することを要求します。  このメソッドは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。 |
| [**SaveProperties**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport-saveproperties) | デバイスがバッキング ストア内の現在の構成、セットアップ、状態の情報をキャプチャすることを要求します。  このメソッドは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。 |
| [**SetPowerState**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport-setpowerstate) | デバイスの電源状態を設定します。 このメソッドの使用は非推奨とされました。 代わりに、関連付けられている PowerManagementService クラスで SetPowerState メソッドを使用します。 このメソッドは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。 |

#### プロパティ

**CIM\_NetworkPort** クラスには、これらのプロパティがあります。

- **ActiveMaximumTransmissionUnit**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: **PUnit** ("byte")、 [**Units**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Bytes")

サポートできるアクティブまたはネゴシエートされた最大転送単位 (MTU)。
- **AdditionalAvailability**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_LogicalDevice.Availability")

可用性プロパティで指定された追加の可用性とデバイスの状態。 Availability プロパティは、デバイスのプライマリ状態と可用性を示します。 場合によっては、デバイスの完全な状態を示すには十分ではありません。 このような場合は、AdditionalAvailability プロパティを使用して詳細情報を提供できます。 たとえば、デバイスのプライマリ可用性は "Off line" (値 = 8) でもかまいませんが、低電力状態 (AdditonalAvailability value=14)、またはデバイスが診断 (AdditionalAvailability 値 =5、"In Test") を実行している可能性があります。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。

- **その他** (1)
- **不明** (2)
- **実行中/フルパワー** (3)
- **警告** (4)
- **テスト中** (5)
- **該当なし** (6)
- **電源オフ** (7)
- **オフライン** (8)
- **時間外** (9)
- **低下** (10)
- **未インストール** (11)
- **インストール エラー** (12)
- **省電力 - 不明** (13)
- **省電力 - 低電力モード** (14)
- **省電力 - スタンバイ** (15)
- **電源サイクル** (16)
- **省電力 - 警告** (17)
- **一時停止** (18)
- **準備できていない** (19)
- **未構成** (20)
- **休止** (21)
- **AutoSense**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

NetworkPort が接続されているネットワーク メディアの速度やその他の通信特性を自動的に決定できるかどうかを示すブール値。
- **可用性**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_LogicalDevice.AdditionalAvailability")

デバイスのプライマリ可用性と状態。 (追加の状態情報は、追加の可用性配列プロパティを使用して指定できます)。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **その他**<br>- 1 |  |
| - **不明**<br>- 2 |  |
| - **実行中/フルパワー**<br>- 3 |  |
| - **警告**<br>- 4 |  |
| - **テスト中**<br>- 5 |  |
| - **適用不可**<br>- 6 |  |
| - **電源オフ**<br>- 7 |  |
| - **オフライン**<br>- 8 |  |
| - **オフデューティ**<br>- 9 |  |
| - **劣化**<br>- 10 |  |
| - **未インストール**<br>- 11 |  |
| - **インストール エラー**<br>- 12 |  |
| - **省電力 - 不明**<br>- 13 | デバイスは省電力モードであることがわかっていますが、このモードの正確な状態は不明です |
| - **省電力 - 低電力モード**<br>- 14 | デバイスは省電力状態ですが、まだ機能しており、パフォーマンスが低下している可能性があります。 |
| - **省電力 - スタンバイ**<br>- 15 | デバイスは機能していませんが、すぐにフルパワーになる可能性があります。 |
| - **電源サイクル**<br>- 16 |  |
| - **省電力 - 警告**<br>- 十七 | デバイスは警告状態ですが、省電力モードでもあります。 |
| - **一時停止**<br>- 18 |  |
| - **準備未完了**<br>- 19 |  |
| - **未構成**<br>- 20 |  |
| - **休止**<br>- 21 (二十一) |  |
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

インスタンスの作成で使用されるクラスまたはサブクラスの名前を示します。 このプロパティをこのクラスの他のキー プロパティと一緒に使うと、このクラスとそのサブクラスのすべてのインスタンスを一意に識別できます。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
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
| - **利用不可**<br>- 0 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **詳細情報なし**<br>- 1 | **PrimaryStatus** が **[OK]** に設定されている場合など、**PrimaryStatus** プロパティに詳細を追加する必要がないことを示します。 |
| - **負荷**<br>- 2 | 要素が機能するが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **予測される障害**<br>- 3 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **回復不可能なエラー**<br>- 4 | この要素が、人間の介入を必要とするエラー状態にあることを示します。 |
| - **サポートするエンティティでエラー**<br>- 5 | この要素が依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **DMTF 予約済み**<br>- 6 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
- **DeviceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

論理デバイスに一意の名前を付けるアドレスまたはその他の識別情報

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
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

要素の有効または無効の状態を示します。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 |  |
| - **その他**<br>- 1 |  |
| - **有効**<br>- 2 | 要素は、コマンドを実行しているか、または実行している可能性があり、キューに登録されたコマンドを処理し、新しい要求をキューに入れます。 |
| - **無効**<br>- 3 | 要素はコマンドを実行せず、新しい要求を削除します。 |
| - **シャットダウン**<br>- 4 | 要素は Disabled 状態に移行中です。 |
| - **適用不可**<br>- 5 | この要素は有効化も無効化もできません。 |
| - **有効だがオフライン**<br>- 6 | 要素はコマンドを完了している可能性があり、新しい要求は削除されます。 |
| - **テスト中**<br>- 7 | 要素がテスト状態にあります。 |
| - **遅延**<br>- 8 | 要素はコマンドを完了している可能性があり、新しい要求はキューに入ります。 |
| - **休止**<br>- 9 | 要素は有効ですが、制限付きモードです。 要素の動作は有効な状態 (2) に似ていますが、制限された一連のコマンドのみを処理します。 その他のすべての要求はキューに入ります。 |
| - **開始中**<br>- 10 | 要素は有効な状態 (2) に移行中です。 新しい要求がキューに入ります。 |
| - **DMTF 予約済み**<br>- 11 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 65535 | 予約済み。 |
- **ErrorCleared**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

LastErrorCode **で**報告されたエラーがクリアされたことを示すブール型プロパティ。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
- **ErrorDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_DeviceErrorData.ErrorDescription")

**LastErrorCode** に記録されたエラーの詳細、および実行できる是正措置に関する情報についての詳細情報を提供する自由形式の文字列。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
- **FullDuplex**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ポートが全二重モードで動作しているかどうか示すブール値。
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
- **IdentifyingDescriptions**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [ArrayType ("Indexed")**\[、ModelCorrespondence\](/ja-jp/windows/win32/wmisdk/standard-qualifiers)** ("CIM_LogicalDevice.OtherIdentifyingInfo")](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)

OtherIdentifyingInfo 配列内のエントリの背後にある説明と詳細を指定する自由形式の文字列の配列。 この配列の各エントリは、同じインデックスにある OtherIdentifyingInfo のエントリに関連していることに注意してください。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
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
- **LastErrorCode**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_DeviceErrorData.LastErrorCode")

論理デバイスによって報告された最後のエラー コードをキャプチャします。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
- **LinkTechnology**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_NetworkPort.OtherLinkTechnology")

リンクの種類の列挙。 1 ("その他") に設定すると、関連する OtherLinkTechnology プロパティにはリンクの種類の文字列の説明が含まれます。

- **不明な** (0)
- **その他** (1)
- **イーサネット** (2)
- **IB** (3)
- **FC** (4)
- **FDDI** (5)
- **ATM** (6)
- **トークン リング** (7)
- **フレーム リレー** (8)
- **赤外線** (9)
- **BlueTooth** (10)
- **ワイヤレス LAN** (11)
- **MaxQuiesceTime**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("値なし")、[**単位**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("MilliSeconds")

このプロパティは非推奨とされました。 休止の使用を評価するときに、この単一のプロパティは、デバイスが自動的に休止状態を終了するタイミングを記述するのに適していないと判断されました。 実際、デバイスが休止状態を終了する可能性が最も高いシナリオは、最大時間ではなく、キューに登録された未処理の要求の数に基づいていると判断されました。 これは再評価され、後で再配置されます。

デバイスが「休止」状態で実行できる最大時間 (ミリ秒単位)。 デバイスの状態は、可用性プロパティと AdditionalAvailability プロパティで定義されます。ここで、「休止」は値 21 によって伝達されます。 制限時間の終了時に発生するのは、デバイス固有です。 デバイスは、必要を失ったり、オフラインにしたり、他のアクションを実行したりする可能性があります。 値 0 は、デバイスが無期限に再メイン休止できることを示します。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
- **MaxSpeed**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: **PUnit** ("bit/second"), [**Units**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Bits per Second")

ポートの最大帯域幅 (1 秒あたりのビット数)。

このプロパティは [**CIM\_LogicalPort**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport) から継承されます。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

ジョブのこのインスタンスのユーザー フレンドリ名を示します。 さらに、ユーザー フレンドリ名は、検索またはクエリのプロパティとして使用できます。

>
> [!ヒント]**名前**は名前空間内で一意である必要はありません。

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。
- **NetworkAddresses**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

ポートのネットワーク アドレスを示す文字列の配列。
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

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | この時点では実装で  **OperationalStatus** を報告できないことを示します。 |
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
- **OtherIdentifyingInfo**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [ArrayType ("Indexed")、**\[MaxLen\](/ja-jp/windows/win32/wmisdk/standard-qualifiers)** (256)、**\[ModelCorrespondence\](/ja-jp/windows/win32/wmisdk/standard-qualifiers)** ("CIM_LogicalDevice.IdentifyingDescriptions")](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)

DeviceID 情報以外に論理デバイスを識別するために使用できる追加データをキャプチャします。 たとえば、このプロパティのデバイスのオペレーティング システムのユーザー フレンドリ名を保持します。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
- **OtherLinkTechnology**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_NetworkPort.LinkTechnology")

LinkTechnology が 1 "その他" に設定されている場合に LinkTechnology を記述します。
- **OtherNetworkPortType**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_NetworkPort.OtherPortType")[**、ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_LogicalPort.PortType")

CIM\_LogicalPort.PortType に代わり、このプロパティの使用は非推奨になります。

非推奨の説明: PortType が 1 ("その他") に設定されている場合のモジュールの種類
- **OtherPortType**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_LogicalPort.PortType")

PortType が 1 ("その他") に設定されている場合のモジュールの種類について説明します。

このプロパティは [**CIM\_LogicalPort**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport) から継承されます。
- **PermanentAddress**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

ポートにハードコードされたネットワーク アドレスを定義します。 この \'hardcoded\' アドレスは、ファームウェアのアップグレードまたはソフトウェア構成を使用して変更できます。 この変更が行われると、フィールドを同時に更新する必要があります。 NetworkAdapter に \'hardcoded\' アドレスが存在しない場合、PermanentAddress は Null のままにする必要があります。
- **PortNumber**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

NetworkPorts は、多くの場合、論理モジュールまたはネットワーク要素を基準にして番号付けされます。
- **PortType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_NetworkPort.OtherNetworkPortType")

サブクラスで Type プロパティの一貫性のある名前付けを強制し、NetworkPort のすべてのインスタンスに対して一意の列挙値を保証するように定義します。 1 ("その他") に設定すると、関連する **OtherPortType** プロパティにはポートの種類の文字列の説明が含まれます。 サブクラスが特定の種類のポートをオーバーライドして定義できるようにする値の範囲 (DMTF\_Reserved) が定義されています。

このプロパティは [**CIM\_LogicalPort**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport) から継承されます。

- **不明な** (0)
- **その他** (1)
- **利用不可** (2)
- **DMTF 予約済み** (3 15999)
- **ベンダー予約済み** (16000 65535)
- **PowerManagementCapabilities**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_PowerManagementCapabilities.PowerCapabilities")

デバイスの電源管理機能を記述する列挙配列。 このプロパティの使用は非推奨とされました。 代わりに、**関連付けられている PowerManagementCapabilities クラスの PowerCapabilites** プロパティを使用する必要があります。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。

- **不明な** (0)
- **サポートされていません** (1)
- **無効** (2)
- **有効** (3)
- **自動省電力モード** (4)
- **電源状態設定可能** ( 5)
- **電源サイクルがサポートされています** (6)
- **時間指定電源オンがサポートされています** (7)
- **PowerManagementSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_PowerManagementCapabilities")

デバイスを電源管理できることを示すブール値。 このプロパティの使用は非推奨とされました。 代わりに、関連付けられた **PowerManagementCapabilities クラス (ElementCapabilities** リレーションシップを使用して関連付けられている) の存在は、電源管理がサポートされていることを示します。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
- **PowerOnHours**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: **カウンター**、 [**単位**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("時間")

最後の電源サイクル以降にこのデバイスの電源がオンになっている連続した時間数。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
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
- **ベンダー予約済み** (32768 = *値*)
- **RequestedSpeed**
    - - データ型: **uint64**
- アクセスのタイプ: 読み取り/書き込み
- 修飾子: [ModelCorrespondence ("CIM_LogicalPort.Speed")、](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)[PUnit](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("bit/second")、**Units** ("Bits per Second")

ポートの要求された帯域幅 (1 秒あたりのビット数)。 実際の帯域幅は LogicalPort.Speed で報告されます。

このプロパティは [**CIM\_LogicalPort**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport) から継承されます。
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
- **速度**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: **PUnit** ("bit/second")、 [**Override**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Speed")、 [**Units**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Bits per Second")

ポートの現在の帯域幅 (1 秒あたりのビット数)。 帯域幅が異なるポート、または正確な推定ができないポートの場合、このプロパティは標準帯域幅を含んでいる必要があります。
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

注

このプロパティは非推奨となり、OperationalStatus **プロパティに**置き換えられます。 下位互換性のために **Status** プロパティの使用を選択する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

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
- **StatusInfo**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

論理デバイスが有効 (値 = 3)、無効 (値 = 4)、またはその他の (1) または不明 (2) 状態のどちらであるかを示します。 このプロパティが論理デバイスに適用されない場合は、値 5 (「適用不可」) を使用する必要があります。 **StatusInfo** は、CIM\_ManagedSystemElementから継承される追加の列挙値 ([EnabledState](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement)) を持つより明確な名前のプロパティの代わりに非推奨になりました。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。

- **その他** (1)
- **不明** (2)
- **有効** (3)
- **無効** (4)
- **該当なし** (5)
- **SupportedMaximumTransmissionUnit**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: **PUnit** ("byte")、 [**Units**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Bytes")

サポートできる最大転送単位 (MTU)。
- **SystemCreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)、[**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.CreationClassName")

スコープ システムの CreationClassName。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)、[**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.Name")

スコープ システムの名前。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
- **TimeOfLastStateChange**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

要素の有効な状態が最後に変更された日時。 要素の状態が変更されておらず、このプロパティが設定されている場合は、0 サイクル間隔の値に設定する必要があります。 状態変更が要求されたが、拒否された場合、またはまだ処理されていない場合は、このプロパティを更新しないでください。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。
- **TotalPowerOnHours**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: **カウンター**、 [**単位**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("時間")

このデバイスに電源が入った合計時間数。

このプロパティは [**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicaldevice) から継承されます。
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
- **UsageRestriction**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

状況によっては、LogicalPort がフロントエンド ポートまたはバックエンド ポートとして識別される場合があります。 この状況の例としては、ディスク ドライブと通信するバックエンド ポートとホストと通信するフロントエンド ポートがあるストレージ アレイがあります。 ポートの使用に制限がない場合は、値を [制限なし] に設定する必要があります。

このプロパティは [**CIM\_LogicalPort**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport) から継承されます。

- **不明な** (0)
- **フロントエンドのみ** (2)
- **バックエンドのみ** (3)
- **制限なし** (4)

### 要件

| Requirement | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-networkport-enabledevice"} -->
## CIM\_NetworkPort クラスの EnableDevice メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport-enabledevice
- Summary: EnableDevice メソッドは、このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに非推奨になりました。

EnableDevice メソッドは、このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに非推奨になりました。

LogicalDevice を有効 ("有効" 入力パラメーター = TRUE) または無効 (= FALSE) にすることを要求します。 成功した場合、Device\'s StatusInfo/EnabledState プロパティは目的の状態 (有効/無効) を反映する必要があります。 このメソッドの関数は RequestedState プロパティと重複しています。 RequestedState は、最後の状態要求のレコード (つまり永続化された値) を保持するためにモデルに追加されました。 EnableDevice メソッドを呼び出すと、RequestedState プロパティが適切に設定されます。

要求が正常に実行された場合、戻りコードは 0、要求がサポートされていない場合は 1、エラーが発生した場合は他の値にする必要があります。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

### 構文

```mof
uint32 EnableDevice(
  [in] boolean Enabled
);
```

### パラメーター

- *有効 [* 入力]
    - TRUE の場合、デバイスを有効にします。FALSE の場合はデバイスが無効になります。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-networkport-onlinedevice"} -->
## CIM\_NetworkPort クラスの OnlineDevice メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport-onlinedevice
- Summary: OnlineDevice メソッドは、このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに非推奨になりました。

OnlineDevice メソッドは、このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに非推奨になりました。

LogicalDevice をオンラインにする ("オンライン" 入力パラメーター = TRUE) またはオフラインにする (= FALSE) ことを要求します。 "オンライン" は、デバイスが要求を受け入れる準備が整っており、動作していて完全に機能していることを示します。 この場合、Device\の Availability プロパティの値は 3 ("Running/Full Power") に設定されます。 "オフライン" は、デバイスが電源を入れ、動作しているが、機能する要求を処理しないことを示します。 オフライン状態では、デバイスで診断を実行したり、操作アラートを生成したりできます。 たとえば、プリンターで [オフライン] ボタンが押されると、デバイスは印刷ジョブを処理できなくなりますが、診断やメンテナンスに使用できます。

このメソッドが成功した場合、デバイスの Availability プロパティと AdditionalAvailability プロパティには、更新された状態が反映されている必要があります。 デバイスをオンラインまたはオフラインにしようとしたときにエラーが発生した場合、デバイスは現在の状態のままである必要があります。 IE では、要求が失敗した場合は、デバイスを不確定な状態のままにしないでください。 デバイスを "オンライン" に戻すときは、"オフライン" モードから、可能であれば、デバイスを最後の "オンライン" 状態に復元する必要があります。 EnabledState/StatusInfo が "Enabled" で構成されているデバイスのみをオンラインにするか、オフラインにすることができます。

OnlineDevice は、成功した場合は 0、要求がまったくサポートされていない場合は 1、デバイスの現在の状態のために要求がサポートされていない場合は 2、他のエラーが発生した場合は他の値を返す必要があります。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

このメソッドの関数は RequestedState プロパティと重複しています。 RequestedState は、最後の状態要求のレコード (つまり永続化された値) を保持するためにモデルに追加されました。 OnlineDevice メソッドを呼び出すと、RequestedState プロパティが適切に設定されます。

### 構文

```mof
uint32 OnlineDevice(
  [in] boolean Online
);
```

### パラメーター

- *オンライン* [入力]
    - TRUE の場合は、デバイスをオンラインにします。FALSE の場合は、デバイスをオフラインにします。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-networkport-quiescedevice"} -->
## CIM\_NetworkPort クラスの QuiesceDevice メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport-quiescedevice
- Summary: このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに、QuiesceDevice メソッドは非推奨になりました。

このメソッドによって提供される機能と直接重複する、より一般的な RequestStateChange メソッドの代わりに、QuiesceDevice メソッドは非推奨になりました。

LogicalDevice が現在のすべてのアクティビティ ("休止" 入力パラメーター = TRUE) または再開アクティビティ (= FALSE) をクリーンに停止することを要求します。 この方法でデバイスを休止するには、そのデバイスの可用性 (または追加の可用性) が "Running/Full Power" (値 = 3) で、EnabledStatus/StatusInfo が "Enabled" である必要があります。 たとえば、休止状態の場合、デバイスが診断のためにオフラインになったり、電源オフやホット スワップで無効になったりする場合があります。 メソッドがデバイスを "アンキース" するには、そのデバイスの可用性 (または AdditionalAvailability) が "Quiesced" (値 = 21) で、EnabledStatus/StatusInfo が "Enabled" である必要があります。 この場合、デバイスは "有効" 状態と "実行中/完全電源" 状態に戻ります。

メソッドのリターン コードは、休止の成功または失敗を示す必要があります。 成功した場合は 0、要求がまったくサポートされていない場合は 1、デバイスの現在の状態のために要求がサポートされていない場合は 2、他のエラーが発生した場合は他の値が返されます。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

### 構文

```mof
uint32 QuiesceDevice(
  [in] boolean Quiesce
);
```

### パラメーター

- *休止* [in]
    - TRUE に設定すると、FALSE がアクティビティを再開した場合は、すべてのアクティビティが正常に停止します。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-networkport-requeststatechange"} -->
## CIM\_NetworkPort クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport-requeststatechange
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
- オフライン**の**  (6)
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-networkport-reset"} -->
## CIM\_NetworkPort クラスの Reset メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport-reset
- Summary: LogicalDevice のリセットを要求します。

LogicalDevice のリセットを要求します。 要求が正常に実行された場合は戻り値は 0、要求がサポートされていない場合は 1、エラーが発生した場合は他の値にする必要があります。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

### 構文

```mof
uint32 Reset();
```

### パラメーター

このメソッドにはパラメーターがありません。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-networkport-restoreproperties"} -->
## CIM\_NetworkPort クラスの RestoreProperties メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport-restoreproperties
- Summary: デバイスがバッキング ストアから構成、セットアップ、状態の情報を再確立することを要求します。

デバイスがバッキング ストアから構成、セットアップ、状態の情報を再確立することを要求します。 目的は、(SaveProperties メソッドを使用して) この情報を以前にキャプチャし、それを使用してデバイスをこの以前の "条件" に返します。 この方法は、すべてのデバイスでサポートされていない場合があります。 メソッドは、成功した場合は 0、要求がサポートされていない場合は 1、他のエラーが発生した場合は他の値を返す必要があります。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

### 構文

```mof
uint32 RestoreProperties();
```

### パラメーター

このメソッドにはパラメーターがありません。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-networkport-saveproperties"} -->
## CIM\_NetworkPort クラスの SaveProperties メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport-saveproperties
- Summary: デバイスがバッキング ストア内の現在の構成、セットアップ、状態の情報をキャプチャすることを要求します。

デバイスがバッキング ストア内の現在の構成、セットアップ、状態の情報をキャプチャすることを要求します。 目標は、この情報を後で (RestoreProperties メソッドを使用して) 使用して、デバイスを現在の "条件" に戻す方法です。 この方法は、すべてのデバイスでサポートされていない場合があります。 メソッドは、成功した場合は 0、要求がサポートされていない場合は 1、他のエラーが発生した場合は他の値を返す必要があります。 サブクラスでは、メソッドの ValueMap 修飾子を使用して、可能なリターン コードのセットを指定できます。 ValueMap の内容が \'translated\' である文字列は、サブクラスで Values 配列修飾子として指定することもできます。

### 構文

```mof
uint32 SaveProperties();
```

### パラメーター

このメソッドにはパラメーターがありません。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-networkport-setpowerstate"} -->
## CIM\_NetworkPort クラスの SetPowerState メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-networkport-setpowerstate
- Summary: デバイスの電源状態を設定します。 このメソッドの使用は非推奨になりました。 代わりに、関連付けられている PowerManagementService クラスで SetPowerState メソッドを使用します。

デバイスの電源状態を設定します。 このメソッドの使用は非推奨になりました。 代わりに、関連付けられている PowerManagementService クラスで SetPowerState メソッドを使用します。

### 構文

```mof
uint32 SetPowerState(
  [in] uint16   PowerState,
  [in] datetime Time
);
```

### パラメーター

- *PowerState* [in]
    - 設定する電源状態。

- **フル パワー** (1)
- **パワーセーブ - 低電力モード** (2)
- **省電力 - スタンバイ** (3)
- **省電力 - その他の** (4)
- **電源サイクル** (5)
- **電源オフ** (6)
- *時間* [入力]
    - 時刻は、通常の日時値または間隔値 (メソッド呼び出しの受信時に間隔が開始されます) として、電源状態を設定する必要があるタイミングを示します。

### 戻り値

未定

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-nexthoproute"} -->
## CIM NextHopRoute クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-nexthoproute
- Summary: ネットワークの目的地に到達するための一連の "ホップ" のいずれかを表します。 ルートは管理上定義されるか、特定のルーティング プロセスによって計算/学習されます。

ネットワークの目的地に到達するための一連の "ホップ" のいずれかを表します。 ルートは管理上定義されるか、特定のルーティング プロセスによって計算/学習されます。 ConcreteDependency アソシエーションは、ルートとそのルーティング サービスの間でインスタンス化され、これを示す場合があります。 (このシナリオでは、ルートはサービスに依存します。)

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[UMLPackagePath("CIM::Network::Routes"), Version("2.19.0"), AMENDMENT]
class CIM_NextHopRoute : CIM_ManagedElement
{
  string  Caption;
  string  Description;
  string  ElementName;
  string  InstanceID;
  string  DestinationAddress;
  uint16  AdminDistance;
  uint16  RouteMetric;
  boolean IsStatic;
  uint16  TypeOfRoute = 3;
};
```

### メンバー

**CIM\_NextHopRoute** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**CIM\_NextHopRoute** クラスには、これらのプロパティがあります。

- **AdminDistance**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

システムまたはルーティング サービスによって指定された既定の距離をオーバーライドする、このルートの特定の管理距離。
- **キャプション**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

オブジェクトの簡単な説明テキストが含まれています。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのテキストによる説明を提供します。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- DestinationAddress **を** する
    - - データ型: **string**
- アクセスの種類: 読み取り専用

到達する目的地として機能するアドレス。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名が含まれています。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) から継承されます。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**Override**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("InstanceID")

含まれている名前空間のスコープ内で、このクラスのインスタンスを一意かつ不透明に識別します。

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
> Distributed Management Task Force (DMTF) により定義されたインスタンスの場合、パターンは *OrgID* を CIM に設定して使用する必要があります。
- IsStatic **の**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

**TRUE** はこれが静的ルートであることを示し、**FALSE** は動的に学習されたルートを示します。
- **RouteMetric**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

同じ目的地に到達する他のルートと比較した、このルートの優先順位を数値で示します。
- TypeOfRoute **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ルートの種類を示します。

- **管理者定義のルート** (2)
- **計算されたルート** (3)
- **実際のルート** (4)

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-policy"} -->
## CIM\_Policy クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policy
- Summary: CIM\_Policy から派生したポリシー管理要素の共通プロパティを定義する抽象クラス。

CIM\_Policyから派生したポリシー管理要素の共通プロパティを定義する抽象クラス。 サブクラスは、管理ドメインまたは一連のドメイン内で一貫性のある一連のポリシーを形成するために連携するルールとルールのグループを作成するために使用されます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Policy"), Abstract, Version("2.6.0"), AMENDMENT]
class CIM_Policy : CIM_ManagedElement
{
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
  string CommonName;
  string PolicyKeywords[];
};
```

### メンバーズ

**CIM\_Policy** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**CIM\_Policy** クラスには、これらのプロパティがあります。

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
- PolicyKeywords **の**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

ポリシー オブジェクトを特徴付け/分類するためのキーワードの配列。 キーワードは、次の 2 種類のいずれかです。

- これと他の MOF、または DMTF ホワイト ペーパーで定義されているキーワード。 これらのキーワードは、ベンダーに依存しない、インストールに依存しないポリシー オブジェクトの特徴付け方法を提供します。
- ポリシー オブジェクトを特徴付けするためのインストールに依存するキーワード。 たとえば、"エンジニアリング"、"課金"、"2000 年 12 月のレビュー" などがあります。

この MOF では、**UNKNOWN**、**CONFIGURATION**、**USAGE**、**SECURITY**、**SERVICE**、**MOTIVATIONAL**、**INSTALLATION**、**EVENT**を定義します。 これらの概念はわかりやすいものであり、SLA/ポリシーホワイト ペーパーで詳しく説明されています。 1 つの追加キーワードとして、**POLICY**が定義されています。 このキーワードの役割は、一部の実装では、他の方法では識別できない可能性があるポリシー関連のインスタンスを識別することです。 POLICY  キーワードは、上記で指定した他のキーワードと相互に排他的ではありません。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-policyaction"} -->
## CIM\_PolicyAction クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-policyaction
- Summary: ポリシー ルールのポリシー条件が TRUE に評価された場合に実行される、ルール固有または再利用可能なポリシー アクションを表すクラス。

ポリシー ルールのポリシー条件が TRUE に評価された場合に実行される、ルール固有または再利用可能なポリシー アクションを表すクラス。 ポリシー アクションのすべての操作の詳細は、このオブジェクトのサブクラスで提供されるため、このクラスは抽象です。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Policy"), Abstract, Version("2.8.0"), AMENDMENT]
class CIM_PolicyAction : CIM_Policy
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
};
```

### メンバーズ

**CIM\_PolicyAction** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**CIM\_PolicyAction** クラスには、次のプロパティがあります。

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
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのテキストの説明を提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement)から継承されます。
- DoActionLogging **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アクションの実行時にログ メッセージが生成されます。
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
- **PolicyRuleName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

ルール固有のポリシー アクションの場合、このアクションが関連付けられているポリシー ルール オブジェクトの名前。 再利用可能なポリシー アクションの場合は、特別な値 'NO RULE' を使用して、このアクションが再利用可能であり、1 つのポリシー ルールに関連付けられていないことを示す必要があります。
- **SystemCreationClassName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

このポリシー アクションが定義されているスコープ内の System オブジェクトの作成で使用されるクラスまたはサブクラスの名前。

このプロパティは、ポリシー アクションのこのインスタンスが存在するスコープ内の System オブジェクトを識別するのに役立ちます。 ルール固有のポリシー アクションの場合、これはポリシー ルールが定義されているコンテキストのシステムです。 再利用可能なポリシー アクションの場合、これは、アクションを保持する PolicyRepository (System のサブクラス) のインスタンスです。

このプロパティと SystemName 類似プロパティは、System クラスのインスタンスから伝達されたキーを表していません。 代わりに、このクラスのコンテキストで定義されているプロパティです。このプロパティは、ポリシー アクション InPolicyRepository 関連付けを介して直接、または PolicyActionInPolicyRule 集計を介して間接的に、このポリシー アクションが関連付けられている System のインスタンスの値を繰り返します。
- **SystemName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**キー**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

このポリシー アクションのスコープが定義されている System オブジェクトの名前。

このプロパティは、ポリシー アクションのこのインスタンスが存在するスコープ内の System オブジェクトの識別を完了します。 ルール固有のポリシー アクションの場合、これはポリシー ルールが定義されているコンテキストのシステムです。 再利用可能なポリシー アクションの場合、これは、アクションを保持する PolicyRepository (System のサブクラス) のインスタンスです。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-portimplementsendpoint"} -->
## CIM\_PortImplementsEndpoint クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-portimplementsendpoint
- Summary: 論理ポートを、その上に実装されている 1 つ以上のプロトコル エンドポイントに関連付けます。

論理ポートを、その上に実装されている 1 つ以上のプロトコル エンドポイントに関連付けます。 このクラスは、[**DeviceSAPImplementation**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-devicesapimplementation) 関連付けを専門としています。 これは、参照されるエンドポイントがポート デバイスの操作に依存していることを示します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Association, UMLPackagePath("CIM::Device::Ports"), Version("2.10.0"), AMENDMENT]
class CIM_PortImplementsEndpoint : CIM_DeviceSAPImplementation
{
  CIM_LogicalPort      REF Antecedent;
  CIM_ProtocolEndpoint REF Dependent;
};
```

### メンバーズ

**CIM\_PortImplementsEndpoint** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**CIM\_PortImplementsEndpoint** クラスには、これらのプロパティがあります。

- **継続元**
    - - データ型: **CIM\_LogicalPort**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("継続元")

プロトコル エンドポイントの背後にあるデバイスを表す [**CIM\_LogicalPort**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-logicalport)。
- 依存 **の**
    - - データ型: **CIM\_ProtocolEndpoint**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("依存")

論理ポートに実装されている [**CIM\_ProtocolEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint)。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint"} -->
## CIM\_ProtocolEndpoint クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint
- Summary: データの送受信に使用できる通信ポイント。

データの送受信に使用できる通信ポイント。 プロトコル エンドポイントは、システムまたはコンピュータ インターフェイスを論理ネットワークにリンクします。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[UMLPackagePath("CIM::Core::Service"), Version("2.15.0"), AMENDMENT]
class CIM_ProtocolEndpoint : CIM_ServiceAccessPoint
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
};
```

### メンバー

**CIM\_ProtocolEndpoint** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**CIM\_ProtocolEndpoint** クラスには、これらのメソッドがあります。

| メソッド | 説明 |
| --- | --- |
| [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint-requeststatechange) | 要素の状態を *RequestedState* パラメーターで指定された値に変更するように要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、その参照が出力パラメーター *ジョブ* で返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。 |

#### プロパティ

**CIM\_ProtocolEndpoint** クラスには、次のプロパティがあります。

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
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Override**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Description")

Description プロパティは、オブジェクトの説明テキストを提供します。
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
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.OtherEnabledState")、[**Override**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("EnabledState")

EnabledState は、要素の有効状態と無効状態を示す整数列挙型です。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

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
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)、[**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**Override**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("名前")

デバイス上のポートまたはインターフェイスでこのプロトコル エンドポイントを識別する文字列。 一意性を確保するには、Name プロパティの先頭または末尾に Type プロパティまたは OtherTypeDescription プロパティの情報を付加する必要があります。 選択したメソッドは、このクラスの NameFormat プロパティで説明されています。
- **NameFormat**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)

NameFormat には、Name プロパティの値が一意であることを確認するために選択された名前付けヒューリスティックが含まれています。 たとえば、ポートまたはインターフェイスの名前の前に、このインスタンスの ProtocolEndpoint の種類 (IPv4 など)、その後にアンダースコアを付加することができます。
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
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")、[**Override**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("OperationalStatus")

この要素の現在の状態のインジケーターが含まれています。 **OperationalStatus** の最初の値には、この要素のプライマリ状態が含まれている必要があります。

注

**OperationalStatus** プロパティは、非推奨の **Status** プロパティに代わるものです。 管理アプリケーションで既存の **Status** プロパティが広く使用されているため、Microsoftプロバイダーまたはインストルメンテーションでは、**Status** プロパティと **OperationalStatus** プロパティの両方を提供することを強くお勧めします。 インストルメント化されると、**Status** は (単一値であるため)、この要素のプライマリ状態も提供する必要があります。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | この時点では実装で  **OperationalStatus** を報告できないことを示します。 |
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
- **IP を使用したレイヤー 3 VLAN**  (136)
- **IPX を使用したレイヤー 3 VLAN**  (137)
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
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

注

このプロパティは非推奨となり、OperationalStatus **プロパティに**置き換えられます。 下位互換性のために **Status** プロパティの使用を選択する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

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
- 修飾子: [**Override**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("TimeOfLastStateChange")

要素の EnabledState が最後に変更された日時。 要素の状態が変更されておらず、このプロパティが設定されている場合は、0 サイクル間隔の値に設定する必要があります。 状態変更が要求されたが、拒否された場合、またはまだ処理されていない場合は、このプロパティを更新しないでください。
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
| 名前空間 | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint-requeststatechange"} -->
## CIM\_ProtocolEndpoint クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-protocolendpoint-requeststatechange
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
- オフライン**の**  (6)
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-remoteserviceaccesspoint"} -->
## CIM\_RemoteServiceAccessPoint クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-remoteserviceaccesspoint
- Summary: RemoteServiceAccessPoint は、ローカル ネットワーク要素に認識されているリモート接続のアクセス情報またはアドレス指定情報、またはこの情報の組み合わせを記述します。

RemoteServiceAccessPoint は、ローカル ネットワーク要素に認識されているリモート接続のアクセス情報またはアドレス指定情報、またはこの情報の組み合わせを記述します。 この情報は、接続がリモートであるコンテキストであるため、ローカル ネットワーク要素によってスコープまたは含まれます。

リモート アクセス ポイントの関連性とその使用に関する情報は、RemoteServiceAccessPoint をサブクラス化するか、関連付けることによって記述されます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[UMLPackagePath("CIM::Core::Service"), Version("2.21.0"), AMENDMENT]
class CIM_RemoteServiceAccessPoint : CIM_ServiceAccessPoint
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
};
```

### メンバー

**CIM\_RemoteServiceAccessPoint** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**CIM\_RemoteServiceAccessPoint** クラスには、これらのメソッドがあります。

| メソッド | 説明 |
| --- | --- |
| [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-remoteserviceaccesspoint-requeststatechange) | 要素の状態を *RequestedState* パラメーターで指定された値に変更するように要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、その参照が出力パラメーター *ジョブ* で返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。 |

#### プロパティ

**CIM\_RemoteServiceAccessPoint** クラスには、次のプロパティがあります。

- **AccessContext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_RemoteServiceAccessPoint.OtherAccessContext")

AccessContext プロパティは、この RemoteServiceAccessPoint がホスト システムで再生しているロールを識別します。

- **不明な** (0)
- **その他** (1)
- **デフォルト ゲートウェイ** (2)
- **DNS サーバー** (3)
- **SNMP トラップ宛先** (4)
- **MPLS トンネル宛先** (5)
- **DHCP サーバー** (6)
- **SMTP サーバー** (7)
- **LDAP サーバー** (8)
- **ネットワーク タイム プロトコル (NTP) サーバー** (9)
- **管理サービス** (10)
- **DMTF 予約済み** (11 32767)
- **ベンダー予約済み** (32768 65535)
- **AccessInfo**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_RemoteServiceAccessPoint.InfoFormat")

リモート接続のアクセス情報またはアドレス指定情報、もしくはこの情報の組み合わせ。 この情報には、ホスト名、ネットワーク アドレス、または同様の情報を指定できます。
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
| - **利用不可**<br>- 0 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **詳細情報なし**<br>- 1 | **PrimaryStatus** が **[OK]** に設定されている場合など、**PrimaryStatus** プロパティに詳細を追加する必要がないことを示します。 |
| - **負荷**<br>- 2 | 要素が機能するが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **予測される障害**<br>- 3 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **回復不可能なエラー**<br>- 4 | この要素が、人間の介入を必要とするエラー状態にあることを示します。 |
| - **サポートするエンティティでエラー**<br>- 5 | この要素が依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **DMTF 予約済み**<br>- 6 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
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

要素の有効または無効の状態を示します。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 |  |
| - **その他**<br>- 1 |  |
| - **有効**<br>- 2 | 要素は、コマンドを実行しているか、または実行している可能性があり、キューに登録されたコマンドを処理し、新しい要求をキューに入れます。 |
| - **無効**<br>- 3 | 要素はコマンドを実行せず、新しい要求を削除します。 |
| - **シャットダウン**<br>- 4 | 要素は Disabled 状態に移行中です。 |
| - **該当なし**<br>- 5 | この要素は有効化も無効化もできません。 |
| - **有効だがオフライン**<br>- 6 | 要素はコマンドを完了している可能性があり、新しい要求は削除されます。 |
| - **テスト中**<br>- 7 | 要素がテスト状態にあります。 |
| - **遅延**<br>- 8 | 要素はコマンドを完了している可能性があり、新しい要求はキューに入ります。 |
| - **休止**<br>- 9 | 要素は有効ですが、制限付きモードです。 要素の動作は有効な状態 (2) に似ていますが、制限された一連のコマンドのみを処理します。 その他のすべての要求はキューに入ります。 |
| - **開始中**<br>- 10 | 要素は有効な状態 (2) に移行中です。 新しい要求がキューに入ります。 |
| - **DMTF 予約済み**<br>- 11 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 65535 | 予約済み。 |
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
- **InfoFormat**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_RemoteServiceAccessPoint.OtherInfoFormatDescription")

AccessInfo プロパティの形式と解釈を記述する列挙整数。

206\'Parameterized URL\'- a URL containing ${parameterName} 文字列。 これらの文字列は、名前付きパラメーターの値で全体を置き換えることを目的としています。 このようなパラメーターの解釈は、このサブクラスでは定義されていません。

例として、\'CompanyURL\' という名前のパラメーターの値が 'www.DMTF.org' で、AccessInfo の値が 'http://${CompanyURL}' の場合、結果の URL は 'http://www.dmtf.org' になります。

| 値 | 意味 |
| --- | --- |
| - **その他**<br>- 1 |  |
| - **ホスト名**<br>- 2 |  |
| - **[IPv4 アドレス]**<br>- 3 |  |
| - **[IPv6 アドレス]**<br>- 4 |  |
| - **IPX アドレス**<br>- 5 |  |
| - **DECnet アドレス**<br>- 6 |  |
| - **SNA アドレス**<br>- 7 |  |
| - **自律システム番号**<br>- 8 |  |
| - **MPLS ラベル**<br>- 9 |  |
| - **IPv4 サブネット アドレス**<br>- 10 |  |
| - **IPv6 サブネット アドレス**<br>- 11 |  |
| - **IPv4 アドレス範囲**<br>- 12 |  |
| - **IPv6 アドレス範囲**<br>- 13 |  |
| - **ダイヤル文字列**<br>- 100 |  |
| - **イーサネットのアドレス**<br>- 101 |  |
| - **トークン リング アドレス**<br>- 102 |  |
| - **ATM アドレス**<br>- 103 |  |
| - **フレーム リレー アドレス**<br>- 104 |  |
| - **関連URL**<br>- 200 |  |
| - **FQDN**<br>- 201 |  |
| - **ユーザー FQDN**<br>- 202 |  |
| - **DER ASN1 DN**<br>- 203 |  |
| - **DER ASN1 GN**<br>- 204 |  |
| - **キー ID**<br>- 205 |  |
| - **パラメーター化された URL**<br>- 206 |  |
| - **DMTF 予約済み**<br>- 207 32767 |  |
| - **ベンダー予約済み**<br>- 32768 65535 |  |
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

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | この時点では実装で  **OperationalStatus** を報告できないことを示します。 |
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
- **OtherAccessContext**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_RemoteServiceAccessPoint.AccessContext")

AccessContext プロパティの値が 1 の "Other" の場合、これは、ホスティング システムでの RemoteServiceAccessPoint の役割に関する詳細情報を提供する自由形式の文字列です。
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

プロパティ InfoFormat が 1 (Other) に設定されている場合の形式について説明します。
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
- **ベンダー予約済み** (32768 = *値*)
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
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

注

このプロパティは非推奨となり、OperationalStatus **プロパティに**置き換えられます。 下位互換性のために **Status** プロパティの使用を選択する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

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
| 名前空間 | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-remoteserviceaccesspoint-requeststatechange"} -->
## CIM\_RemoteServiceAccessPoint クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-remoteserviceaccesspoint-requeststatechange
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
- オフライン**の**  (6)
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-routeusesendpoint"} -->
## CIM RouteUsesEndpoint クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-routeusesendpoint
- Summary: RouteUsesEndpoint は、ネクスト ホップ ルートと、トラフィックを \'next hop\' に送信するために使用されるローカル エンドポイントの間の関係を示します。

RouteUsesEndpoint は、ネクスト ホップ ルートと、トラフィックを \'next hop\' に送信するために使用されるローカル エンドポイントの間の関係を示します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Association, UMLPackagePath("CIM::Network::Routes"), Version("2.7.0"), AMENDMENT]
class CIM_RouteUsesEndpoint : CIM_Dependency
{
  CIM_ProtocolEndpoint REF Antecedent;
  CIM_NextHopRoute     REF Dependent;
};
```

### メンバー

**CIM\_RouteUsesEndpoint** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**CIM\_RouteUsesEndpoint** クラスには、これらのプロパティがあります。

- **Antecedent**
    - - データ型: **CIM\_ProtocolEndpoint**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**Override**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Antecedent")、[**Max**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1)

ルートの目的地に到達するために使用されるエンドポイント。
- **Dependent**
    - - データ型: **CIM\_NextHopRoute**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**Override**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Dependent")

エンドポイントを使用するルート。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-sapsapdependency"} -->
## CIM\_SAPSAPDependency クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-sapsapdependency
- Summary: CIM\_SAPSAPDependency は、1 つの ServiceAccessPoint と別の ServiceAccessPoint との間の関連付けであり、前者がサービスを利用または接続するために後者が必要であることを示します。

CIM\_SAPSAPDependencyは、1 つの ServiceAccessPoint と別の ServiceAccessPoint との間の関連付けであり、前者がサービスを利用または接続するために後者が必要であることを示します。 たとえば、ネットワーク プリンターに印刷するには、ローカルの印刷アクセス ポイントで、基になるネットワーク関連の SAP (ProtocolEndpoints) を使用して印刷要求を送信する必要があります。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Association, UMLPackagePath("CIM::Core::Service"), Version("2.10.0"), AMENDMENT]
class CIM_SAPSAPDependency : CIM_Dependency
{
  CIM_ServiceAccessPoint REF Antecedent;
  CIM_ServiceAccessPoint REF Dependent;
};
```

### メンバーズ

**CIM\_SAPSAPDependency** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**CIM\_SAPSAPDependency** クラスには、これらのプロパティがあります。

- **継続元**
    - - データ型: **CIM\_ServiceAccessPoint**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("継続元")

必要なサービス アクセス ポイント (SAP) を含む [**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint)。
- 依存 **の**
    - - データ型: **CIM\_ServiceAccessPoint**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("依存")

基になる SAP に依存する [**CIM\_ServiceAccessPoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint)。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint"} -->
## CIM\_ServiceAccessPoint クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint
- Summary: CIM_ServiceAccessPoint は、サービスを使用または呼び出す機能を表します。 アクセスポイントは、他のエンティティがサービスを使用できるようになることを表します。

CIM\_ServiceAccessPoint は、サービスを使用または呼び出す機能を表します。 アクセスポイントは、他のエンティティがサービスを使用できるようになることを表します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[UMLPackagePath("CIM::Core::Service"), Abstract, Version("2.10.0"), AMENDMENT]
class CIM_ServiceAccessPoint : CIM_EnabledLogicalElement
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
};
```

### メンバー

**CIM\_ServiceAccessPoint** クラスには次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**CIM\_ServiceAccessPoint** クラスには、次のメソッドがあります。

| メソッド | 説明 |
| --- | --- |
| [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint-requeststatechange) | 要素の状態を *RequestedState* パラメーターで指定された値に変更するように要求します。 要求された状態の変更が行われると、要素の有効な状態と要求された状態が同じになります。 **RequestChangeState** メソッドを複数回呼び出すと、以前の要求が上書きされたり失われたりする可能性があります。 0 が返された場合、タスクは正常に完了し、[**CIM\_ConcreteJob**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-concretejob) の使用は必要ありません。 4096 (0x1000) が返された場合、タスクの完了には時間がかかり、**CIM\_ConcreteJob** が作成され、その参照が出力パラメーター *ジョブ* で返されます。 その他のリターン コードは、エラー状態を示します。 このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。 |

#### プロパティ

**CIM\_ServiceAccessPoint** クラスには、次のプロパティがあります。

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
| - **利用不可**<br>- 0 | インストルメンテーションでこのプロパティをレポートできるが、意図的にこの要素に対してレポートしないことを示します。 |
| - **詳細情報なし**<br>- 1 | **PrimaryStatus** が **[OK]** に設定されている場合など、**PrimaryStatus** プロパティに詳細を追加する必要がないことを示します。 |
| - **負荷**<br>- 2 | 要素が機能するが、注意が必要であることを示します。 **負荷** 状態にはたとえば、過負荷、過熱などがあります。 |
| - **予測される障害**<br>- 3 | 要素は名目的には機能していますが、近い将来に障害が発生する恐れがあることを示します。 |
| - **回復不可能なエラー**<br>- 4 | この要素が、人間の介入を必要とするエラー状態にあることを示します。 |
| - **サポートするエンティティでエラー**<br>- 5 | この要素が依存する要素がエラーであることを示します。 この要素は **OK** である可能性がありますが、依存要素の状態のため機能できません。 たとえば、ネットワーク サービスまたはエンドポイントが、下位層のネットワーク問題のために機能できない場合などです。 |
| - **DMTF 予約済み**<br>- 6 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 = *値* | 予約済み。 |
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

要素の有効または無効の状態を示します。 また、これらの要求された状態間の遷移を示すこともできます。 たとえば、シャットダウン (値 = 4) と開始 (値 = 10) は、有効と無効の間の一時的な状態です。

このプロパティは [**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-enabledlogicalelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 |  |
| - **その他**<br>- 1 |  |
| - **有効**<br>- 2 | 要素は、コマンドを実行しているか、または実行している可能性があり、キューに登録されたコマンドを処理し、新しい要求をキューに入れます。 |
| - **無効**<br>- 3 | 要素はコマンドを実行せず、新しい要求を削除します。 |
| - **シャットダウン**<br>- 4 | 要素は Disabled 状態に移行中です。 |
| - **該当なし**<br>- 5 | この要素は有効化も無効化もできません。 |
| - **有効だがオフライン**<br>- 6 | 要素はコマンドを完了している可能性があり、新しい要求は削除されます。 |
| - **テスト中**<br>- 7 | 要素がテスト状態にあります。 |
| - **遅延**<br>- 8 | 要素はコマンドを完了している可能性があり、新しい要求はキューに入ります。 |
| - **休止**<br>- 9 | 要素は有効ですが、制限付きモードです。 要素の動作は有効な状態 (2) に似ていますが、制限された一連のコマンドのみを処理します。 その他のすべての要求はキューに入ります。 |
| - **開始中**<br>- 10 | 要素は有効な状態 (2) に移行中です。 新しい要求がキューに入ります。 |
| - **DMTF 予約済み**<br>- 11 32767 | 予約済み。 |
| - **ベンダー予約済み**<br>- 32768 65535 | 予約済み。 |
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
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256)[**、key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier)、[**Override**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Name")

サービス アクセス ポイント (SAP) を一意に識別し、管理されている機能を示します。 この機能の詳細については、オブジェクトの Description プロパティを参照してください。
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

このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedsystemelement) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 | この時点では実装で  **OperationalStatus** を報告できないことを示します。 |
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
- **ベンダー予約済み** (32768 = *値*)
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
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

注

このプロパティは非推奨となり、OperationalStatus **プロパティに**置き換えられます。 下位互換性のために **Status** プロパティの使用を選択する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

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
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**key**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/key-qualifier), [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (256), [**Propagated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_System.Name")

スコーピング システムの名前。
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
| 名前空間 | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint-requeststatechange"} -->
## CIM\_ServiceAccessPoint クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint-requeststatechange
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
- オフライン**の**  (6)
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-settingdata"} -->
## CIM\_SettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-settingdata
- Summary: CIM\_ManagedElement インスタンスの構成パラメーターと操作パラメーターを表します。

[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-managedelement) インスタンスの構成パラメーターと操作パラメーターを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::Settings"), Abstract, Version("2.19.0"), AMENDMENT]
class CIM_SettingData : CIM_ManagedElement
{
  string Caption;
  string Description;
  string InstanceID;
  string ElementName;
};
```

### メンバーズ

**CIM\_SettingData** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**CIM\_SettingData** クラスには、これらのプロパティがあります。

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
- 修飾子: [**必須**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("ElementName")

このインスタンスのわかりやすい名前。 さらに、わかりやすい名前は、検索またはクエリのインデックス プロパティとして使用できます。 (注: 名前は名前空間内で一意である必要はありません)。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("InstanceID")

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/create-msft-netipaddress"} -->
## MSFT\_NetIPAddress クラスの Create メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/create-msft-netipaddress
- Summary: IPAddress を作成します。

IPAddress を作成します。

### 構文

```mof
uint32 Create(
  [in]  uint32            InterfaceIndex,
  [in]  string            InterfaceAlias,
  [in]  string            IPAddress,
  [in]  uint16            AddressFamily,
  [in]  uint8             PrefixLength,
  [in]  uint8             Type,
  [in]  uint16            PrefixOrigin,
  [in]  uint16            SuffixOrigin,
  [in]  uint16            AddressState,
  [in]  datetime          ValidLifetime,
  [in]  datetime          PreferredLifetime,
  [in]  boolean           SkipAsSource,
  [in]  string            DefaultGateway,
  [in]  string            PolicyStore,
  [in]  boolean           PassThru,
  [out] MSFT_NetIPAddress CmdletOutput[]
);
```

### パラメーター

- *InterfaceIndex* [in]
    - わかりやすいインターフェイス インデックス。
- *InterfaceAlias* [in]
    - わかりやすいインターフェイス名。
- *IPAddress* [in]
    - IP アドレス。
- *AddressFamily* [in]
    - この IP アドレスのアドレス ファミリが v4 か v6 かを示します。

| 価値 | 意味 |
| --- | --- |
| - **2**<br>- IPv4 | アドレス ファミリは IPv4 です |
| - **23**<br>- IPv6 | アドレス ファミリは IPv6 です |
- *PrefixLength* [in]
    - アドレスの種類。

| 価値 | 意味 |
| --- | --- |
| - **1**<br>- ユニキャスト | アドレスをユニキャスト アドレスとしてマークします。 これが既定値です。 |
| - **2**<br>- Anycast | アドレスをエニーキャスト アドレスとしてマークします |
- *型* [in]
    - アドレスの種類。

| 価値 | 意味 |
| --- | --- |
| - **1**<br>- ユニキャスト | アドレスをユニキャスト アドレスとしてマークします。 これが既定値です。 |
| - **2**<br>- Anycast | アドレスをエニーキャスト アドレスとしてマークします |
- *PrefixOrigin* [in]
    - このアドレスのプレフィックスの配信元。

- **0** (その他)
- **1** (手動)
- **2** (WellKnown)
- **3** (Dhcp)
- **4** (RouterAdvertisement)
- *SuffixOrigin* [in]
    - このアドレスのサフィックスの配信元。

- **0** (その他)
- **1** (手動)
- **2** (WellKnown)
- **3** (Dhcp)
- **4** (リンク)
- **5** (ランダム)
- *AddressState* [in]
    - アドレスの有効期間の状態。

- **0** (無効)
- **1** (仮)
- **2** (複製)
- **3** (非推奨)
- **4** (優先)
- *ValidLifetime* [in]
    - アドレスが有効な有効期間。 既定値は無限です。
- *PreferredLifetime* [in]
    - アドレスが優先される有効期間。 既定値は無限です。
- SkipAsSource *[in] の*
    - 明示的に要求されない限り、送信パケットの送信元アドレスとしてアドレスを使用しない場合は true。
- *DefaultGateway* [in]
    - 未定
- *PolicyStore* [in]
    - 未定
- *PassThru* [in]
    - *CmdletOutput* パラメーターで、新しく作成された IP アドレスを表すオブジェクトをメソッドが出力するかどうかを指定します。
- *CmdletOutput* [out]
    - [**MSFT\_NetIPAddress**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netipaddress) クラスの埋め込みインスタンス。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| ヘッダ | - Spcollec.h (Dxtmpl.h を含む) |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/create-msft-netneighbor"} -->
## MSFT\_NetNeighbor クラスの Create メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/create-msft-netneighbor
- Summary: 新しい TCP/IP ネイバーの MSFT\_NetNeighbor オブジェクトを作成します。

新しい TCP/IP ネイバーの [**MSFT\_NetNeighbor**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netneighbor) オブジェクトを作成します。

### 構文

```mof
uint32 Create(
  [in]  uint32           InterfaceIndex,
  [in]  string           InterfaceAlias,
  [in]  string           IPAddress,
  [in]  string           PolicyStore,
  [in]  string           LinkLayerAddress,
  [in]  uint8            State,
  [in]  uint16           AddressFamily,
  [in]  boolean          PassThru,
  [out] MSFT_NetNeighbor CmdletOutput[]
);
```

### パラメーター

- *InterfaceIndex* [in]
    - ネイバーのインターフェイス インデックスを指定します。
- *InterfaceAlias* [in]
    - ネイバーのインターフェイス エイリアスを指定します。
- *IPAddress* [in]
    - 近隣のネットワーク アドレスを指定します。
- *PolicyStore* [in]
    - 未定
- *LinkLayerAddress* [in]
    - 近隣のリンク 層アドレスを指定します。
- *状態* [in]
    - 近隣ノードの検出状態を指定します。 次のいずれかの値を指定できます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 到達 不能 |
| - 1 | 不完全 |
| - 2 | プローブ |
| - 3 | 遅延 |
| - 4 | 古い |
| - 5 | リーチャブル |
| - 6 | パーマネント |
- *AddressFamily* [in]
    - 近隣のアドレス ファミリを指定します。 次のいずれかの値を指定できます。

| 価値 | 意味 |
| --- | --- |
| - IPv4 **の**<br>- 2 | アドレス ファミリは IPv4 です。 |
| - IPv6 **の**<br>- 23 | アドレス ファミリは IPv6 です。 |
- *PassThru* [in]
    - *CmdletOutput* パラメーターで、新しく作成された TCP/IP 近隣を表すオブジェクトをメソッドが出力するかどうかを指定します。
- *CmdletOutput* [out]
    - 新しい [**MSFT\_NetNeighbor**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netneighbor) オブジェクトを受け取ります。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/create-msft-netprefixpolicy"} -->
## MSFT\_NetPrefixPolicy クラスの Create メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/create-msft-netprefixpolicy
- Summary: プレフィックス ポリシーを作成します。

プレフィックス ポリシーを作成します。

### 構文

```mof
uint32 Create(
  [in]  string               Prefix,
  [in]  uint32               Precedence,
  [in]  uint32               Label,
  [in]  string               PolicyStore,
  [in]  boolean              PassThru,
  [out] MSFT_NetPrefixPolicy CmdletOutput[]
);
```

### パラメーター

- *プレフィックス* [in]
    - ポリシーのプレフィックスを指定します。
- *優先順位* [in]
    - 宛先アドレスの並べ替えに使用されるポリシー テーブルの優先順位の値を指定します。
- *ラベル* [入力]
    - 宛先アドレス プレフィックスで使用するために特定の送信元アドレス プレフィックスを優先するポリシーを許可するラベル値を指定します。
- *PolicyStore* [in]
    - 未定
- *PassThru* [in]
    - *CmdletOutput* パラメーターで、新しく作成されたプレフィックス ポリシーを表すオブジェクトをメソッドが出力するかどうかを指定します。
- *CmdletOutput* [out]
    - 新しいプレフィックス ポリシーを表す [**MSFT\_NetPrefixPolicy**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netprefixpolicy) オブジェクトを受け取ります。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/create-msft-netroute"} -->
## MSFT\_NetRoute クラスの Create メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/create-msft-netroute
- Summary: IP ルートを作成します。

IP ルートを作成します。

### 構文

```mof
uint32 Create(
  [in]  uint32        InterfaceIndex,
  [in]  string        InterfaceAlias,
  [in]  string        DestinationPrefix,
  [in]  string        NextHop,
  [in]  uint8         Publish,
  [in]  uint16        RouteMetric,
  [in]  uint16        Protocol,
  [in]  datetime      ValidLifetime,
  [in]  datetime      PreferredLifetime,
  [in]  string        PolicyStore,
  [in]  uint16        AddressFamily,
  [in]  boolean       PassThru,
  [out] MSFT_NetRoute CmdletOutput[]
);
```

### パラメーター

- *InterfaceIndex* [in]
    - ルートのインターフェイス インデックス。
- *InterfaceAlias* [in]
    - ルートのインターフェイス エイリアス。
- DestinationPrefix *[in] の*
    - ルートの宛先プレフィックス。
- *NextHop* [in]
    - 未定
- *発行* [入力]
    - ルートをアドバタイズする方法を示す値。 このパラメーターには、次のいずれかの値を含めることができます。

| 価値 | 意味 |
| --- | --- |
| - 0 | ルートをアドバタイズしないでください。 |
| - 1 | 特定の間隔でルートをアドバタイズします。 |
| - 2 | ルートを無期限にアドバタイズします。 |
- *RouteMetric* [in]
    - ルート メトリック。
- *プロトコル* [in]
    - 未定

**Windows 8 および Windows Server 2012:** このパラメーターは、R2 をWindows 8.1してWindows Server 2012する前にサポートされていません。
- *ValidLifetime* [in]
    - ルートの有効期間の有効な終了時刻。 このパラメーターの既定値は無限です。
- *PreferredLifetime* [in]
    - ルートの有効期間の優先終了時刻。 このパラメーターの既定値は無限です
- *PolicyStore* [in]
    - 未定
- *AddressFamily* [in]
    - ルートが IPv4 アドレス ファミリと IPv6 アドレス ファミリのどちらを使用するかを示す値。 このパラメーターには、次のいずれかの値を含めることができます。

| 価値 | 意味 |
| --- | --- |
| - 2 | IPv4 |
| - 23 | IPv6 |
- *PassThru* [in]
    - *MSFT\_NetRoute* パラメーターがオブジェクトを返すかどうかを示す値。
- *CmdletOutput* [out]
    - 新しいルートを受け取る [**MSFT\_NetRoute**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netroute) オブジェクト。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/find-msft-netroute"} -->
## MSFT\_NetRoute クラスの Find メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/find-msft-netroute
- Summary: 指定したリモート アドレスへの IP ルートを取得します。

指定したリモート アドレスへの IP ルートを取得します。

### 構文

```mof
uint32 Find(
  [in]  uint32             InterfaceIndex,
  [in]  string             LocalIPAddress,
  [in]  string             RemoteIPAddress,
  [out] CIM_ManagedElement CmdletOutput[]
);
```

### パラメーター

- *InterfaceIndex* [in]
    - ルートのインターフェイス インデックス。
- *LocalIPAddress* [入力]
    - ルートのローカル IP アドレス。
- *RemoteIPAddress* [in]
    - ルートのリモート アドレス。
- *CmdletOutput* [出力]
    - [**ルートを受け取るCIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) オブジェクト。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8.1 |
| サポートされている最小のサーバー | Windows Server 2012 R2 |
| 名前空間 | Root\standardcimv2 |
| MOF | - NetTCPIP.Mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol"} -->
## MSFT\_NetBaseIPProtocol クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/msft-netbaseipprotocol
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
| - **不明**<br>- 0 | この時点では実装で  **OperationalStatus** を報告できないことを示します。 |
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
- **IP を使用したレイヤー 3 VLAN**  (136)
- **IPX を使用したレイヤー 3 VLAN**  (137)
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

送信元ルーティング パケットの動作。 RFC 5095 では、ソース ルーティング IPv6 パケットの転送のサポートが削除され、Forward **の**値は DontForward **と同じ効果**を持ちます。

- **転送** (0)
- **DontForward** (1)
- **ドロップ** (2)
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、[**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)

オブジェクトのプライマリ 状態を示す文字列が含まれています。

注

このプロパティは非推奨となり、OperationalStatus **プロパティに**置き換えられます。 下位互換性のために **Status** プロパティの使用を選択する場合は、**OperationalStatus** プロパティのセカンダリである必要があります。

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
- オフライン**の**  (6)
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
