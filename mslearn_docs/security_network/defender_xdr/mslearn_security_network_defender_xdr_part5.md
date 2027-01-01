# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender XDR・Exposure Management (part 5)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 78

---

<!-- MSL-PAGE {"url":"defender-xdr/sop-documentation-template"} -->
## 侵害された ID インシデント対応 SOP テンプレートを作成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/sop-documentation-template
- Summary: このテンプレートを使用して、Microsoft Defender XDRで侵害された ID インシデント対応の標準的な運用手順を作成およびカスタマイズします。

このSOPテンプレートを使用して、漏洩したアイデンティティインシデントのための再利用可能な標準作業手順(SOP)を作成します。 SOP を発行またはアップロードする前に、各プレースホルダーを組織固有の値に置き換えます。

注

このテンプレートは、開始点として意図された一般的な例です。 そのまま使用しないでください。 トリガー、決定ポイント、クエリ、エスカレーション パス、修復手順など、すべてのセクションをカスタマイズして、SOP として発行またはアップロードする前に、組織の環境、ツール、ロール、ポリシーに合わせます。

### 前提条件

このSOPをカスタマイズまたは公開する前に、以下の前提条件を確認してください:

- SOP を所有するユーザーと、組織の変更を承認できるユーザーを確認します。
- アナリストが `SigninLogs` データや SOP が参照するその他のソースにアクセスできることを確認します。
- SOP をガイド ブックとしてアップロードする場合は、「 [組織のインシデント対応のカスタマイズ](https://learn.microsoft.com/ja-jp/defender-xdr/security-upload-guide)」で、サポートされているファイルの種類、サイズ制限、およびアクセス許可の要件を確認します。
- ガイドブックのテキストに重点を置いたままにしておきます。 テキスト抽出の品質を低下させる可能性があるスクリーンショット、グラフ、複雑な書式設定は避けてください。

### SOP メタデータ

SOPの所有者、範囲、データソースを以下のメタデータフィールドに記録してください。

- **名前：**`<Compromised identity incident response SOP>`
- **バージョン：**`<v1.0>`
- **所有者：**`<Security operations team>`
- **適用対象:**`<location>`
- **プライマリ データ ソース:**`SigninLogs`、 `<Defender XDR incident data>`、 `<Identity provider logs>`、 `<Email telemetry>`、および `<Endpoint telemetry>`

### Purpose

侵害されたアイデンティティインシデント対応SOPを活用して、識別情報の侵害を示すインシデントをトリアージ、封じ込め、調査、修復、防止しましょう。 `<User>`、`<Group>`、または`<Business unit>`に影響を与えるインシデント中にアナリストが一貫して対応できるように、スコープ、意思決定ポイント、エスカレーション パスをカスタマイズします。

### トリガー (この SOP を呼び出すタイミング)

インシデント、アラート、ユーザー報告でアイデンティティが侵害される可能性が示唆された場合、侵害されたアイデンティティインシデント対応SOPを発動してください。

- アラートの例としては、 `Impossible travel`、 `Unfamiliar sign-in properties`、 `Password spray`、 `MFA fatigue`、 `Suspicious inbox forwarding rules`などがあります。
- `<User>`が予期しないMFAプロンプト、不審なサインイン通知、または自分が行っていないアカウント変更を報告した場合、侵害されたアイデンティティインシデント対応のSOPを活用してください。
- アナリストが異常な場所、リスクの高いIPアドレス、または見慣れないアプリケーションからの成功したサインインを観察した場合、漏洩したアイデンティティインシデント対応のSOPを発動してください。

### トリアージ フェーズ

まず、サインイン アクティビティが想定されているか疑わしいかを確認するクイック チェックから始めます。

#### サインイン アクティビティを検証する

影響を受ける ID の最近のサインイン イベントを確認します。 クエリを実行する前に、ユーザー フィルターを置き換えます。

```kusto
SigninLogs
| where UserPrincipalName =~ "<user@company.com>"
| where TimeGenerated > ago(48h)
| project TimeGenerated, IPAddress, Location, AppDisplayName, AuthenticationRequirement, ConditionalAccessStatus, ClientAppUsed
```

1. サインイン時間、IP アドレス、場所、アプリケーションをインシデントタイムラインと比較します。
2. ユーザーまたはマネージャーが説明できない成功したサインインを強調表示します。
3. 最初の疑わしいイベント、最新の疑わしいイベント、関連するアカウントまたはアプリを記録します。

#### 資格情報侵害インジケーターを確認する

概要ビューを使用して、繰り返し失敗した後にアクセスが成功したパターンがアカウントに表示されるかどうかを確認します。

```kusto
SigninLogs
| where UserPrincipalName =~ "<user@company.com>"
| where TimeGenerated >= ago(7d)
| summarize
    Failures = countif(ResultType != 0),
    Successes = countif(ResultType == 0)
    by IPAddress, bin(TimeGenerated, 1h)
```

1. 失敗したサインインが連続して発生し、その後に 1 回以上サインインが成功しているパターンを探します。
2. 同じ IP アドレス、場所、またはアプリケーションが複数のタイム バケットに表示されるかどうかに注意してください。
3. パターンがパスワード スプレー、資格情報の詰め込み、トークンの盗難、またはその他の疑わしい手法と一致しているかどうかを記録します。

#### ユーザーによる検証

次の行動を決める前に、影響を受けたユーザーに直接不審な活動を確認しましょう。

1. 承認されたチャネルを通じて `<User>` にお問い合わせください。
2. サインイン、場所、デバイス、アプリケーション、MFA プロンプトを認識するかどうかを確認します。
3. 最近 MFA 要求を承認したか、プロンプトに資格情報を入力したか、デバイスを共有したか、移動したかを確認します。
4. インシデント レコードでユーザーの応答をキャプチャします。

### 封じ込めフェーズ

完全な調査を完了する前にリスクを含めますが、最初に組織固有の承認ロジックを適用します。

#### ID を検証する

1. その ID がサービス プリンシパルまたはその他の非人間アイデンティティ (NHI) であるかどうかを確認します。 その場合は、シークレットのローテーション、アクセスの取り消し、または ID の無効化を行う前に、直接アカウント無効化アクションを一時停止し、 `<Service owner>` に通知します。
2. ID が緊急アクセス用アカウントかどうかを確認します。 その場合は、アクションを実行する前に `<Identity team lead>` と `<Incident commander>` に通知し、明示的な承認なしにアカウントを無効にしないでください。
3. 影響を受けるユーザーが、上級リーダーシップ、エグゼクティブ アシスタント、または別の高感度プロファイルであるかどうかを確認します。 その場合は、ユーザーに連絡したり中断を伴う対応を取ったりする前に、`<Incident commander>` と `<Communications lead>` に通知してください。

#### 識別情報を含む

以下の措置を用いて、証拠を保存し、ビジネスの混乱を最小限に抑えつつ、漏洩した身元を封じ込めましょう。

1. `<user@company.com>`のアクティブなセッションと更新トークンを取り消します。
2. ID の種類に基づいて、パスワード のリセットまたはシークレットのローテーションを強制します。
3. リスクがアクティブなままで、ビジネス承認で許可されている場合は、アカウントを一時的に無効にします。
4. ツールでこれらのアクションがサポートされている場合は、既知の悪意のある IP アドレス、デバイス、アプリケーション、またはトークンをブロックします。
5. インシデント ID、アラート、サインインのスクリーンショットまたはエクスポート、ユーザー ステートメントなど、証拠を保持します。

### 調査フェーズ

調査フェーズを使って、可能性のある侵入点を特定し、制御ギャップを確認し、爆発半径を定義します。

#### 根本原因分析を使用する

成功したサインインを使用して、攻撃者がアクセス権を取得した場所と、使用したアプリケーション パスを特定します。

```kusto
SigninLogs
| where UserPrincipalName =~ "<user@company.com>"
| where ResultType == 0
| order by TimeGenerated asc
| take 10
```

1. 悪意があると思われる、最初に確認された正常なサインインを特定します。
2. そのサインインを、アラート時間、ユーザーの証、フィッシングまたはパスワード スプレーインジケーターと比較します。
3. フィッシング、パスワードの再利用、敵対者の中間アクティビティ、トークンの盗難、MFA の疲労など、疑わしい根本原因を文書化します。

#### MFA を評価する

認証管理が失敗したか回避されたかを確認するために、MFAの状態と挙動を確認しましょう。

1. インシデント発生時に MFA が `<user@company.com>` に対して有効にされたかどうかを確認します。
2. 攻撃者が MFA を満たすか、MFA をバイパスしたか、新しい認証方法を登録したかを確認します。
3. 条件付きアクセス、認証の強度、トークン保護、または登録コントロールのギャップを特定します。
4. MFA メソッドをリセットする必要があるか、最近の MFA の変更を確認する必要があるかを記録します。

#### 爆発半径と衝撃を分析する

調査を終了する前に、アクセスの範囲と潜在的なビジネスへの影響を評価してください。

1. 電子メール、ファイル、コラボレーション ツール、クラウド リソース、または特権ロールにアクセスするためのインシデントの証拠を確認します。
2. 疑わしい受信トレイ ルール、転送ルール、同意付与、メールボックスアクセス、横移動、または権限昇格がないか確認します。
3. 侵害された ID がアクセスした関連アカウント、デバイス、アプリケーション、ワークロードを特定します。
4. ビジネスへの影響、データ公開、規制または法的報告の要件を見積もる。

### 修復フェーズ

攻撃者の永続化を削除し、ID を信頼された状態に戻すアクションを完了します。

#### 修復と回復

1. パスワードをリセットし、シークレットをローテーションし、すべてのアクティブなセッションに対して新しいサインインを要求します。
2. 悪意のある受信トレイ ルール、転送ルール、OAuth アプリの同意、または承認されていない認証方法を削除します。
3. 承認された MFA 設定を復元し、必要に応じて認証方法を再登録します。
4. エンドポイントの侵害が疑われる場合は、影響を受けるデバイスをスキャンまたは再イメージ化します。
5. ロールの割り当て、グループ メンバーシップ、アプリケーションのアクセス許可を確認し、承認されていないアクセスを削除します。
6. 完了したアクション、所有者、タイムスタンプ、証拠を使用してインシデント レコードを更新します。

### 防止フェーズ

インシデントの教訓を使用して、繰り返しの可能性を減らします。

#### 再発を防ぐ

1. フィッシングに強い MFA、強力な条件付きアクセス ポリシー、サインイン リスク制御を可能な場合に適用します。
2. レガシ認証を無効にし、未使用のサービス アカウント、アプリケーション、または資格情報を削除します。
3. 通常とは異なるサインイン、MFA の不正使用、トークンの不正使用、あり得ない移動、同意アクティビティの検出を改善します。
4. フィッシングやパスワードの再利用がインシデントに寄与した場合に、 `<User>`、 `<Team>`、または `<Business unit>` に、対象となるユーザー認識ガイダンスを提供します。
5. インシデントの後にこの SOP を確認し、組織のプレースホルダー、エスカレーション パス、しきい値を更新します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/split-incidents-into-tasks"} -->
## Microsoft Defenderポータル(Legacy)のタスクを活用したインシデント対応の効率化 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/split-incidents-into-tasks
- Summary: Microsoft Defender ポータルでタスクを作成および管理し、インシデントを共同で調査および解決します。

Note

この記事では、Microsoft Defenderポータルにおけるレガシーインシデントの体験について説明します。 インシデントケースはプレビュー段階であり、インシデント管理に推奨される経験です。 レガシーインシデント体験はこのプレビュー中も引き続き利用可能です。 推奨されるインシデントケースタスクの体験については、[Microsoft Defenderポータルの「インシデントケースタスク管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-case-tasks)」をご覧ください。

Microsoft Defender ポータルのタスクを使用して、運用チーム全体でインシデントを共同で調査および解決します。 インシデントを実用的なタスクに分割すると、運用効率が向上し、プロセス全体の説明責任が強化されます。

この記事では、タスクのしくみと、タスクを使用してMicrosoft Defender ポータルでインシデントを管理する方法について説明します。

### タスクのしくみ

調査を明確で実用的な手順に分割し、チーム全体に割り当てます。

タスクの使用は、次の場合に特に役立ちます。

- ジュニアアナリストの受け入れ
- マネージド セキュリティ サービス プロバイダー (MSSP) の操作
- コンプライアンス指向の組織での作業の追跡

タスク パネルには[、Security Copilotの概要、ガイド付き応答、レポートと](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-in-microsoft-365-defender)共にタスクが表示され、インシデントを閉じるのに必要な進行状況と残りのアクションの包括的なビューが提供されます。

一貫性、コラボレーション、説明責任を確保するために、各タスクを分類、優先順位付け、割り当て、追跡します。 タスクを閉じると、閉じるノートを追加して結果を文書化します。 これらのメモは、完全な事後分析をサポートし、チームが各調査から学ぶのに役立ちます。

### 必要なアクセス許可

タスクを操作するには、Defender ポータルでこれらのロールのいずれかが必要です。

| アクション | 必要なアクセス許可 |
| --- | --- |
| タスクの表示 | **読み取り専用** または **セキュリティ データの基本情報 (読み取り)** (**セキュリティ運用** グループ内) |
| タスクを作成する | **セキュリティ運用**グループ内の**すべてのアクセス許可 (読み取りおよび管理)**、または**応答 (管理)**のアクセス許可。 |

Defender ポータルでの統合 RBAC の詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)」](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)を参照してください。

### タスクの表示と管理

タスクを表示および管理するには:

1. Defender ポータル メニューで、[ **インシデント & アラート**&gt;**Incidents** ] を選択してインシデント キューを開きます。
2. キューからインシデントを選択します。
3. [**タスク]** を選択して[**タスク**] サイド パネルを開きます。このパネルには、インシデントに関連付けられているすべてのタスクとSecurity Copilot分析情報が一覧表示されます。

    [Image: Microsoft Defender ポータルの [タスク] サイド パネルとインシデントの詳細を示すスクリーンショット。]
4. 新しいタスクを作成するには、[ **タスクの追加**] を選択します。

    [Image: Microsoft Defender ポータルの [タスクの追加] ウィンドウを示すスクリーンショット。]

    タスクの詳細を入力し、[ **保存**] を選択します。
5. タスクの状態を更新するには、タスク プレビュー カードの **[状態]** ドロップダウンから状態を選択します。

    [Image: Microsoft Defender ポータルの [タスクの状態を更新] ドロップダウンが表示されたスクリーンショット。]
6. タスクを編集または削除するには、省略記号 (**...**) &gt;**編集** または **削除** を選択します。

### Azure portalを使用してMicrosoft Sentinelで作成されたタスクを自動化および同期する

Microsoft Sentinelを Defender ポータルにオンボードすると、Defender ポータルは、Azure portalを使用して、Sentinelで作成したタスクを自動的に同期します。

重要

同期は一方向です。Defender ポータルで作成したタスクは、Microsoft Sentinelに同期されません。

Defender ポータルはまだ自動タスクの作成をサポートしていませんが、引き続きタスク[自動化ルール](https://learn.microsoft.com/ja-jp/azure/sentinel/create-tasks-automation-rule)、[ロジック アプリ プレイブック](https://learn.microsoft.com/ja-jp/azure/sentinel/automation/create-tasks-playbook)、または[インシデント タスク REST API](https://learn.microsoft.com/ja-jp/rest/api/securityinsights/incident-tasks) をAzureで使用して、Defender ポータルに同期されるタスクを作成できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/streaming-api"} -->
## Microsoft Defender XDR イベントをストリーミングする - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api
- Summary: 高度なハンティング イベントを Event Hubs または Azure ストレージ アカウントにストリーミングするようにMicrosoft Defender XDRを構成する方法について説明します

**適用対象:**

- [Microsoft Defender XDR](https://go.microsoft.com/fwlink/p/?linkid=2118804)

注:

**MS Graph セキュリティ API を使用して、新しい API をお試しください**。 詳細情報: [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview?view=graph-rest-1.0&preserve-view=true)。 Microsoft Defender for Businessを使用している場合は、「[Microsoft Defender for Businessでストリーミング API (プレビュー) を使用する」](https://learn.microsoft.com/ja-jp/defender-business/mdb-streaming-api)を参照してください。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### 高度なハンティング イベントを Event Hubs や Azure ストレージ アカウントにStreamする

Microsoft Defender XDRでは、[Advanced Hunting](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) を使用して [Event Hubs](https://learn.microsoft.com/ja-jp/azure/event-hubs/) や [Azure ストレージ アカウント](https://learn.microsoft.com/ja-jp/azure/event-hubs/)へのストリーミング イベントをサポートします。

Microsoft Defender XDRストリーミング API の詳細については、[ビデオ](https://learn-video.azurefd.net/vod/player?id=56edfb3f-b612-4e4c-acb9-4bbd141bd535)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/streaming-api-event-hub"} -->
## Microsoft Defender XDR イベントを Azure Event Hubs にストリーミングする - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api-event-hub
- Summary: ダウンストリームの処理と統合のためにAzure Event HubsするようにイベントをストリーミングするようにMicrosoft Defender XDRを構成します。

Microsoft Defender XDRの設定方法を学び、Advanced HuntingイベントをAzure Event Hubsにストリーミングし、下りの処理、統合、長期保存が可能です。

この記事では、Microsoft Defender XDRストリーミングAPIを設定し、Advanced HuntingイベントをAzure Event Hubsに転送し、ダウンストリームの処理、統合、長期保存を行う方法について説明します。 セキュリティ管理者はこのガイドを使ってストリーミングの設定、イベントスキーマの理解、必要なイベントハブ容量の見積もりが可能です。 始める前に、イベントハブの環境と権限が整っているか確認するために、前提条件を確認してください。

**適用対象:**

- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

注:

**MS Graph セキュリティ API を使用して、新しい API をお試しください**。 詳細情報: [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### 前提条件

Microsoft Defenderでイベントハブへのデータをストリーミングする設定をする前に、以下の前提条件が満たされていることを確認してください。

1. Event Hubs を作成します (詳細については、「 [Event Hubs のセットアップ](https://learn.microsoft.com/ja-jp/defender-xdr/configure-event-hub#set-up-event-hubs)」を参照してください)。
2. Event Hubs 名前空間の作成 (詳細については、「 [Event Hubs 名前空間のセットアップ](https://learn.microsoft.com/ja-jp/defender-xdr/configure-event-hub#set-up-event-hubs-namespace)」を参照してください)。
3. このエンティティが Event Hubs にデータをエクスポートできるように、 **共同作成者** の権限を持つエンティティにアクセス許可を追加します。 アクセス許可の追加の詳細については、「アクセス[許可の追加](https://learn.microsoft.com/ja-jp/defender-xdr/configure-event-hub#add-permissions)」を参照してください。

注:

ストリーミング API は、Event Hubs またはストレージ アカウントAzure経由で統合できます。

### 生データ ストリーミングを有効にする

生データのストリーミングをAzureイベントハブに有効にするには、Microsoft Defenderポータルで以下の手順を踏みます:

1. [ポータルMicrosoft Defender](https://go.microsoft.com/fwlink/p/?linkid=2077139)***セキュリティ管理者***以上としてサインインします。
2. [ [ストリーミング API の設定\] ページ](https://sip.security.microsoft.com/settings/mtp_settings/raw_data_export)に移動します。
3. **[追加]** を選択します。
4. 新しい設定の名前を選択します。
5. [**イベントをAzureイベント ハブに転送**する] を選択します。
6. イベント データを 1 つの Event Hub にエクスポートするか、各イベント テーブルを Event Hubs 名前空間の別の Event Hubs にエクスポートするかを選択できます。
7. イベント データを 1 つの Event Hub にエクスポートするには、 **イベント ハブ名** と **イベント ハブの名前空間リソース ID を**入力します。

    **イベント ハブの名前空間リソース ID を**取得するには、Azure [ポータル](https://ms.portal.azure.com/)の [Azure Event Hubs名前空間] ページに移動します&gt;**[プロパティ**] タブ&gt;**リソース ID** のテキストをコピーします。

    [Image: Event Hub のリソース ID]
8. Microsoft [365 ストリーミング API のイベントの種類](https://learn.microsoft.com/ja-jp/defender-xdr/supported-event-types)のサポート状態を確認するには、イベント ストリーミング API でサポートされているMicrosoft Defender XDRイベントの種類に移動します。
9. ストリーミングするイベントを選択し、[保存] を選択 **します**。

### Azure イベント ハブのイベント スキーマ

以下のJSONサンプルは、ストリーミングAPIによってAzure Event Hubsに配信されるイベントペイロードの構造を示しています。

```JSON
{
   "records": [
               {
                  "time": "<The time Microsoft Defender XDR received the event>"
                  "tenantId": "<The Id of the tenant that the event belongs to>"
                  "category": "<The Advanced Hunting table name with 'AdvancedHunting-' prefix>"
                  "properties": { <Microsoft Defender XDR Advanced Hunting event as Json> }
               }
               ...
            ]
}
```

- Azure Event Hubs内の各 Event Hubs メッセージには、レコードの一覧が含まれています。
- 各レコードにはイベント名、Microsoft Defenderがイベントを受信した時刻、属するテナント(イベントはテナントからのみ取得)、そして「**properties**」というプロパティ内のJSON形式のイベントが含まれています。
- Microsoft Defenderイベントのスキーマの詳細については、「[Advanced Hunting」の概要](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)をご覧ください。
- Advanced Hunting の **DeviceInfo** テーブルには、デバイスのグループを含む **MachineGroup** という名前の列があります。 ここでは、すべてのイベントにもこの列が追加されています。

### データ型マッピング

イベントプロパティのデータ型を取得するには:

1. [Microsoft Defender XDR](https://go.microsoft.com/fwlink/p/?linkid=2077139)サインインし、[[高度なハンティング\] ページ](https://security.microsoft.com/hunting-package)に移動します。
2. `{EventType}`をイベント テーブル名に置き換え、次のクエリを実行して、そのイベントの列名とデータ型を取得します。

    ```kusto
    {EventType}
    | getschema
    | project ColumnName, ColumnType
    ```

- デバイス情報イベントの例を次に示します。

    [Image: デバイス情報のクエリ例]

### 初期 Event Hub 容量の見積もり

次の高度なハンティング クエリは、イベント/秒と推定 MB/秒に基づいて、データ ボリュームのスループットと初期イベント ハブ容量の大まかな見積もりを提供するのに役立ちます。"実際の" スループットをキャプチャするために、通常の営業時間中にクエリを実行することをお勧めします。

このクエリを使用して、過去 7 日間のテーブルの量を見積もります。 出力には、1 秒あたりの平均イベントと各テーブルの推定 MB/秒が表示されます。これを使用して、必要なイベント ハブのスループット ユニットを決定できます。

```kusto
let bytes_ = 1000;
union withsource=MDTables MyDefenderTable // TODO: Insert desired tables one by one separated by a comma (for example: DeviceEvents, DeviceInfo) or with a wildcard (Device*)
| where Timestamp > startofday(ago(7d))
| summarize count() by bin(Timestamp, 1m), MDTables
| extend EPS = count_ /60 
| summarize avg(EPS), estimatedMBPerSec = avg(EPS) * bytes_ / (1024*1024) by MDTables, bin(Timestamp, 3h)
| summarize avg_EPS=max(avg_EPS), estimatedMBPerSec = max(estimatedMBPerSec) by MDTables
| sort by toint(estimatedMBPerSec) desc
| project MDTables, avg_EPS, estimatedMBPerSec
```

各種 Event Hubs の制限を確認するには、[Azure Event Hubs のクォータと制限](https://learn.microsoft.com/ja-jp/azure/event-hubs/event-hubs-quotas)を参照してください。

### 作成されたリソースの監視

Azure Monitor を使用して、ストリーミング API によって作成されたリソースを**監視**できます。 ストリーミング API リソースを分析するためにログ データをエクスポートする方法については、[Azure Monitorでのワークスペース データのエクスポートLog Analytics](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/logs-data-export)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/streaming-api-storage"} -->
## Microsoft Defender XDR イベントをストレージ アカウントにストリーミングする - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api-storage
- Summary: 高度なハンティング イベントをストレージ アカウントにストリーミングするようにMicrosoft Defender XDRを構成する方法について説明します。

**適用対象:**

- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

注:

**MS Graph セキュリティ API を使用して、新しい API をお試しください**。 詳細情報: [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### 開始する前に

開始する前に、次の前提条件を満たす必要があります。

- テナントに [ストレージ アカウント](https://learn.microsoft.com/ja-jp/azure/storage/common/storage-account-overview) を作成します。
- [Azure portal](https://ms.portal.azure.com/) にサインインし、**サブスクリプション**&gt;**お使いのサブスクリプション**&gt;**リソース プロバイダー**&gt;**Microsoft.Insights に登録する** に移動します。

#### 共同作成者のアクセス許可を追加する

ストレージアカウントが作成された後、Streaming APIの設定を担当するユーザーアカウントにContributorの役割を割り当てます。

1. **ストレージ アカウント**&gt;**アクセス制御 (IAM)** に移動して、**追加** を選択します。
2. 貢献者の役割を割り当てたユーザーアカウントまたはサービスプリンシパルが「 **役割割り当て**」に記載されているか確認してください。

### 生データ ストリーミングを有効にする

注:

ストリーミングAPIを使用する際は、ターゲットAzure Storageアカウント設定で`Allow trusted Microsoft サービス to access this storage account`オプションを有効にして、Microsoft Defender for Endpointからのストリーミングを許可してください。

1. [Microsoft Defender ポータル](https://go.microsoft.com/fwlink/p/?linkid=2077139)に移動し、少なくともセキュリティ管理者のアクセス許可を持つアカウントを使用してサインインします。
2. **設定**&gt;**Microsoft Defender XDR**&gt;**Streaming API** に移動します。 **[ストリーミング API**] ページに直接移動するには、[[ストリーミング API 設定\] ページを使用します](https://security.microsoft.com/settings/mtp_settings/raw_data_export)。
3. **[追加]** を選択します。
4. 表示される [ **新しいストリーミング API 設定の追加]** ポップアップで、次の設定を構成します。

    - **[名前**]: 新しい設定の名前を選択します。
    - [**Azure Storage にイベントを転送**する] を選択します。
5. Azure portalでストレージ アカウントのAzure Resource Manager リソース ID を表示するには、次の手順に従います。

    1. [Azure portal](https://portal.azure.com)でストレージ アカウントに移動します。
    2. [ **概要** ] ページの [ **要点** ] セクションで、[ **JSON ビュー** ] リンクを選択します。
    3. ストレージ アカウントのリソース ID がページの上部に表示されます。 **[ストレージ アカウント リソース ID**] のテキストをコピーします。
    4. [ **新しいストリーミング API 設定の追加]** ポップアップで、ストリーミングする **イベントの種類** を選択します。
    5. 完了したら、[**送信**] を選択します。

### ストレージ アカウントのイベント スキーマ

エクスポートされたイベントはブロブコンテナに保存され、各行は定義されたJSONスキーマに従います。

- BLOB コンテナーは、イベントの種類ごとに作成されます。

    [Image: BLOB コンテナーの例]
- 以下のJSONサンプルは、各行の構造をブロブで示しており、ストリームイベントレコード内のフィールドやデータ型を識別できます。

    ```JSON
    {
            "time": "<The time Microsoft Defender XDR received the event>"
            "tenantId": "<Your tenant ID>"
            "category": "<The Advanced Hunting table name with 'AdvancedHunting-' prefix>"
            "properties": { <Microsoft Defender XDR Advanced Hunting event as Json> }
    }
    ```
- 各 BLOB には複数の行が含まれています。
- 各行には、イベント名、Defender for Endpoint がイベントを受信した時刻、そのイベントが属するテナント (テナントからのみイベントを取得します)、"properties" というプロパティの JSON 形式のイベントが含まれます。
- Microsoft Defenderイベントのスキーマの詳細については、「[Advanced Hunting」の概要](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)をご覧ください。

### データ型マッピング

イベント プロパティのデータ型を取得するには、次の手順に従います。

1. [Microsoft Defender ポータル](https://go.microsoft.com/fwlink/p/?linkid=2077139)に移動し、サインインします。
2. **[ハンティング**&gt;**Advanced ハンティング] に移動します**。 **[高度なハンティング**] ページに直接移動するには、[[高度なハンティング\] ページ](https://security.microsoft.com/advanced-hunting)を使用します。
3. **クエリ**タブで、以下のKustoクエリを実行して、特定のイベントテーブルの列名とデータ型を一覧にします。 この情報は、ストリーミングイベントプロパティを正しいスキーマにマッピングするのに役立ちます。 `{EventType}`を、検査する高度なハンティング テーブル名 (たとえば、`DeviceInfo`) に置き換えます。

    ```kusto
    {EventType}
    | getschema
    | project ColumnName, ColumnType
    ```

    次の例は、DeviceInfo イベントに対して返される列名とデータ型を示しています。そのため、イベント プロパティをスキーマにマップできます。

    [Image: デバイス情報クエリの例]

### 作成されたリソースの監視

Azure Monitor**を使用して**、Azure Storageエクスポート リソースと関連する診断を監視できます。 詳細については、「[ターゲットの監視 - Azure Monitor](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/logs-data-export?tabs=portal#monitor-destinations)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/submission-guide"} -->
## Microsoft による分析のためにファイルを送信する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/submission-guide
- Summary: マルウェア分析のためにファイルを Microsoft に送信する方法、申請を追跡する方法、および紛争検出について説明します。

マルウェアと思われるファイルがある場合、または誤って検出されたファイルがある場合は、分析のために当社に提出することができます。 このページには、分析用のファイルの送信に関するいくつかの一般的な質問に対する回答があります。

ヒント

組織のサブスクリプションに [Microsoft Defender for Endpoint Plan 2](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)、 [Microsoft Defender for Office 365 Plan 2](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)、または [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender) が含まれている場合は、 [新しい統合申請ポータル](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/unified-submissions-in-microsoft-365-defender-now-generally/ba-p/3270770)を使用できます。 詳細については、「 [Microsoft Defender for Endpoint でファイルを送信する](https://learn.microsoft.com/ja-jp/defender-endpoint/admin-submissions-mde)」を参照してください。

### 分析のためにファイルを Microsoft に送信するにはどうすればよいですか?

重要

2024 年 5 月 20 日から、 [ファイルの提出](https://www.microsoft.com/en-us/wdsi/filesubmission) は新しい [Microsoft Entra ID](https://www.microsoft.com/en-us/security/business/identity-access/microsoft-entra-id) に移行されます。 テナントでこのサービスへのアクセスを引き続き利用するために管理者の同意が必要な場合は、[ユーザーと管理者の同意の概要](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/user-admin-consent-overview) を参照し、アプリ ID: 6ba09155-cb24-475b-b24f-b4e28fc74365 に対して Directory.Read.All および User.Read の Graph アクセス許可を付与してください。

#### マルウェア ファイルを送信する

マルウェアと思われるファイルや、 [サンプル送信ポータル](https://www.microsoft.com/wdsi/filesubmission)で誤って検出されたファイルを送信できます。

使用していた製品と、ファイルを見つけたときに何をしていたかについての詳細な情報を提供することで、簡単な分析を完了できます。

サインインすると、申請を追跡できるようになります。

注:

Microsoft Defender for Endpoint Plan 2 または Microsoft Defender for Office プラン 2 がない場合でも、Microsoft セキュリティ インテリジェンス申請機能を使用できます。

#### 疑わしい電子メールの添付ファイルを送信する

[Microsoft Defender ポータル](https://security.microsoft.com/)を使用して、疑わしい電子メールの添付ファイルを Microsoft に送信してレビューを行います。 詳細については、「 [疑わしい電子メールの添付ファイルを Microsoft に送信する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)」を参照してください。

#### ファイルまたはファイルハッシュを送信

Microsoft Defender for Endpoint の統合申請機能を使用して、レビューのためにファイルとファイル ハッシュを Microsoft に送信します。 詳細については、「 [Microsoft Defender for Endpoint でファイルを送信する](https://learn.microsoft.com/ja-jp/defender-endpoint/admin-submissions-mde)」を参照してください。

### サンプルをメールで送信できますか?

いいえ。提出は [、サンプル提出ポータル](https://www.microsoft.com/wdsi/filesubmission)でのみ受け付けられます。

### サインインせずにサンプルを送信できますか?

いいえ。 エンタープライズ顧客の場合は、提出の優先順位を適切に設定できるようにサインインする必要があります。 現在ウイルスの発生やセキュリティ関連のインシデントが発生している場合は、指定された Microsoft サポート担当者に連絡するか、 [Microsoft サポート](https://support.microsoft.com/) にアクセスして直ちにサポートを受けてください。

### ソフトウェア アシュアランス ID (SAID) とは

[ソフトウェア アシュアランス ID (SAID)](https://www.microsoft.com/licensing/licensing-programs/software-assurance-default.aspx) は、エンタープライズのお客様がサポート資格を追跡するためのものです。 申請ポータルは SAID 情報を受け入れて保持し、有効な SAID を持つ顧客が優先順位の高い申請を行うことができます。

#### プログラムの検出に異議を唱えするにはどうすればよいですか?

問題[のファイルを](https://www.microsoft.com/wdsi/filesubmission)ソフトウェア開発者として送信します。 提出が最終的に決定されるまで待ちます。

提出の決定に満足していない場合は、提出結果に記載されている開発者連絡先フォームを使用して Microsoft にアクセスしてください。 必要に応じて、提供した情報を使用してさらに調査します。

Microsoft では、すべてのソフトウェア ベンダーと開発者に対して、 [Microsoft がマルウェアと望ましくないソフトウェアを識別する方法](https://learn.microsoft.com/ja-jp/defender-xdr/criteria)についてお読みいただくようお勧めします。

### 過去のサンプル提出を追跡または表示するにはどうすればよいですか?

申請履歴 [ページから申請](https://www.microsoft.com/wdsi/submissionhistory)を追跡できます。

### 申請の状態はどういう意味ですか?

各申請は、次のいずれかの状態の種類に表示されます。

- 送信済み - ファイルが受信されました
- 進行中 - アナリストがファイルのチェックを開始しました
- [終了] - アナリストによって最終的な決定が行われた

提出 [履歴ページ](https://www.microsoft.com/wdsi/submissionhistory)で送信したファイルの状態を確認できます。

### Microsoft が申請に優先順位を付ける方法

申請の処理には、専用のアナリスト リソースが必要です。 多数の申請を定期的に受け取るため、優先順位に基づいて処理します。 次の要因は、提出の優先順位付けに影響します。

- 多数のコンピューターに影響を与える可能性がある一般的なファイルが優先されます。
- 認証された顧客 (特に有効な [ソフトウェア アシュアランス ID (SAID)](https://www.microsoft.com/licensing/licensing-programs/software-assurance-default.aspx) を持つエンタープライズ顧客) が優先されます。
- SAID 所有者によって優先度が高いフラグが付けられた提出には、直ちに注意が払われます。

アナリストがケースの処理を開始する前に、お客様の提出が直ちにシステムによってスキャンされ、最新の判断が下されます。 同じファイルがアナリストによって既に処理されている可能性があることに注意してください。 判定の更新を確認するには、申請の詳細ページで [再スキャン] を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/supported-event-types"} -->
## Event Streaming API でサポートされる Microsoft Defender XDR のストリーミング イベントの種類 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/supported-event-types
- Summary: ストリーミング API でサポートされているストリーミング イベントの種類 (テーブル) について説明します

**適用対象:**

- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

注:

**MS Graph セキュリティ API を使用して、新しい API をお試しください**。 詳細情報: [Microsoft Graph セキュリティ API を使用する - Microsoft Graph |Microsoft Learn](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

イベント ストリーミング API は、より多くのイベントの種類をサポートするために絶えず拡張されています。 一般公開されているハンティング テーブル、現在パブリック プレビュー中、またはまだサポートされていないハンティング テーブルについて説明します。

### イベント ストリーミング API でのハンティング テーブルのサポート状態

次の表には、ストリーミング API のテーブルのサポートの状態が含まれており、すべての AH スキーマが含まれているわけではありません。 API の完全な一覧については、「 [スキーマ テーブルについて」を](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-schema-tables#learn-the-schema-tables)参照してください。

注:

ストリーミングデータは、Microsoft Defenderで一般公開されている列やフィールドのみが利用可能です。

| テーブル名 | 状態(商用) | GCC | GCC High | DoD |
| --- | --- | --- | --- | --- |
| **[AlertEvidence](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-alertevidence-table)** | GA | GA | GA | GA |
| **[AlertInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-alertinfo-table)** | GA | GA | GA | GA |
| **[BehaviorEntities](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-behaviorentities-table)** | 使用不可 | 使用不可 | 使用不可 | 使用不可 |
| **[BehaviorInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-behaviorinfo-table)** | 使用不可 | 使用不可 | 使用不可 | 使用不可 |
| **[CloudAppEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-cloudappevents-table)** | GA | GA | GA | GA |
| **[DeviceEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-deviceevents-table)** | GA | GA | GA | GA |
| **[DeviceFileCertificateInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-devicefilecertificateinfo-table)** | GA | GA | GA | GA |
| **[DeviceFileEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-devicefileevents-table)** | GA | GA | GA | GA |
| **[DeviceImageLoadEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-deviceimageloadevents-table)** | GA | GA | GA | GA |
| **[DeviceInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-deviceinfo-table)** | GA | GA | GA | GA |
| **[DeviceLogonEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-devicelogonevents-table)** | GA | GA | GA | GA |
| **[DeviceNetworkEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-devicenetworkevents-table)** | GA | GA | GA | GA |
| **[DeviceNetworkInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-devicenetworkinfo-table)** | GA | GA | GA | GA |
| **[DeviceProcessEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-deviceprocessevents-table)** | GA | GA | GA | GA |
| **[DeviceRegistryEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-deviceregistryevents-table)** | GA | GA | GA | GA |
| **[EmailAttachmentInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-emailattachmentinfo-table)** | GA | GA | GA | GA |
| **[EmailEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-emailevents-table)** | GA | GA | GA | GA |
| **[EmailPostDeliveryEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-emailpostdeliveryevents-table)** | GA | GA | GA | GA |
| **[EmailUrlInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-emailurlinfo-table)** | GA | GA | GA | GA |
| **[IdentityLogonEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identitylogonevents-table)** | GA | GA | GA | GA |
| **[IdentityQueryEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identityqueryevents-table)** | GA | GA | GA | GA |
| **[IdentityDirectoryEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identitydirectoryevents-table)** | GA | GA | GA | GA |
| **[UrlClickEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-urlclickevents-table)** | GA | GA | GA | GA |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/threat-analytics"} -->
## Microsoft Defender の脅威分析 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics
- Summary: 新たな脅威と攻撃手法と、それらを阻止する方法について説明します。 組織への影響を評価し、組織の回復性を評価します。

**適用対象:**

- Microsoft Defender XDR

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

脅威分析は、Microsoft セキュリティの専門家による製品内脅威インテリジェンス ソリューションです。 セキュリティ チームは、次のような新たな脅威に直面しながら、効率的な状態を維持するのに役立ちます。

- アクティブな脅威アクターとその攻撃活動
- 人気のある新しい攻撃手法
- 重大な脆弱性
- 一般的な攻撃対象領域
- 流行しているマルウェア

脅威分析では、Microsoft ファースト パーティ インテリジェンスに加えて、オープンソース インテリジェンス (OSINT) の記事 (公開されているソースから派生したキュレーションされた脅威レポート) も表示され、セキュリティ チームは Microsoft と外部の脅威インテリジェンスの両方を 1 つのエクスペリエンスで統一したビューで表示できます。

脅威分析には、Microsoft Defender ポータルのナビゲーション バーの左上、または組織に対する上位の脅威を示す専用のダッシュボード カードから、既知の影響と露出の両方でアクセスできます。

[Image: 脅威分析ランディングページのスクリーンショット]

アクティブまたは進行中の攻撃活動を可視化し、脅威の分析を通じて対処方法を把握することで、セキュリティ運用チームが情報に基づいた意思決定をすることができるようになります。

より高度な敵対者や新しい脅威が頻繁に出現し蔓延する中、次のことをすぐできることが重要です。

- 新たな脅威を特定して対応する
- 現在攻撃を受けているかどうかを確認する
- 資産に対する脅威の影響を評価する
- 脅威に対する回復性または脅威への露出を確認する
- 脅威を停止または封じ込めるために実行できる軽減策、回復、または防止アクションを特定する

各レポートには、追跡対象の脅威の分析と、その脅威に対する防御方法に関する広範なガイダンスが用意されています。 また、ネットワークからのデータも組み込まれており、脅威がアクティブかどうかと、該当する保護が適用されているかどうかを示します。

### 必要な役割と権限

Defender ポータルで Threat Analytics にアクセスするには、少なくとも 1 つのMicrosoft Defender製品のライセンスが必要です。 詳細については、[Microsoft Defenderの前提条件](https://learn.microsoft.com/ja-jp/defender-xdr/prerequisites)を参照してください。

注:

Microsoft Defender for Endpoint P1 ライセンスは、この前提条件の例外であり、脅威分析アクセス権を付与しません。

Microsoft Sentinel SIEM のお客様は、特定の脅威分析セクションまたはタブにのみアクセスできます。 [詳細情報](https://learn.microsoft.com/ja-jp/azure/sentinel/threat-analytics-sentinel)

Threat Analytics にアクセスするには、次のロールとアクセス許可も必要です。

- **セキュリティデータ基本(読み取り)**—脅威分析レポート、関連するインシデントおよびアラート、影響を受けた資産を表示するためのものです
- **脆弱性管理(読み取り)** および **エクスポージャー管理(読み取り)**—関連するエクスポージャー データと推奨される対応を確認

既定では、Defender ポータルで使用できるサービスへのアクセスは、 [Microsoft Entra グローバル ロール](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-permissions)を使用してまとめて管理されます。 特定の製品データへのアクセスをより柔軟に制御する必要があり、一元化されたアクセス許可管理に [Microsoft Defender 統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) をまだ使用していない場合は、サービスごとにカスタム ロールを作成することをお勧めします。 [カスタムロールの作成について詳しくはこちら](https://learn.microsoft.com/ja-jp/defender-xdr/custom-roles)

重要

サポートされている製品が 1 つしかない場合でも、すべての脅威分析レポートを可視化できます。 ただし、脅威に関連する製品の特定のインシデント、資産、公開、推奨されるアクションを確認するには、各製品とロールが必要です。

### 脅威分析レポートを表示する

各脅威分析レポートには、いくつかのセクションに関する情報が用意されています。

- **概要**
- **アナリストレポート**
- **関連インシデント**
- **影響を受ける資産**
- **エンドポイントの公開状況**
- **推奨されるアクション**
- **インジケーター** (プレビュー)

#### 概要: 脅威をすばやく理解し、その影響を評価し、防御を確認する

[ **概要]** セクションでは、詳細なアナリスト レポートのプレビューを提供します。 また、組織への脅威の影響と、正しく構成されていないデバイスとパッチが適用されていないデバイスを介した公開を示すグラフも提供されます。

[Image: アナリストレポート、認識セッション、関連インシデント、アラート、推奨アクション、影響を受けた資産を示す脅威分析レポートの概要のスクリーンショット。]

##### 脅威とその戦術、手法、手順を理解する

各レポートには、脅威に関する次の詳細が含まれており、該当する場合や利用可能な場合は常に、脅威の概要と、脅威が組織にどのような影響を与える可能性があるかを簡単に確認できます。

- **エイリアス**—他のセキュリティベンダーが脅威に付与した公開名を一覧表示します
- **発生源**—脅威が発生した国または地域を示します
- **関連インテリジェンス**—脅威に関連するその他の脅威分析レポートを一覧表示します
- **対象**—脅威の対象となる国や地域、産業を一覧表示します。
- **MITRE攻撃手法**—[MITRE ATT&CKフレームワーク](https://attack.mitre.org/)に基づく脅威の観察された戦術、手法、手順(TTP)を一覧表示します

##### 組織への影響を評価する

各レポートには、脅威の組織への影響に関する情報を提供できるように設計されたグラフが含まれています。

- **関連インシデント**—追跡された脅威が組織に与える影響の概要を以下のデータで提供します:
    - アクティブなアラートの数と、関連付けられているアクティブなインシデントの数
    - アクティブなインシデントの重大度
- **時間経過中のアラート**—関連する **アクティブ** および **解決済み** アラートの数を時間経過とともに示します。 解決されたアラートの数は、組織が脅威に関連付けられたアラートに応答する速度を示します。 理想的には、グラフには数日以内に解決されたアラートが表示されます。
- **影響を受けるアセット**—追跡対象の脅威に関連付けられているアクティブなアラートが少なくとも1つある個別のアセットの数を表示します。 脅威メールを受信するメールボックスに対してアラートがトリガーされます。 脅威メールの配信を引き起こすオーバーライドについては、組織レベルとユーザー レベルの両方のポリシーを確認します。

##### セキュリティの回復性と態勢を確認する

各レポートには、特定の脅威に対する組織の回復性の概要を示すグラフが含まれています。

- **推奨アクション**—**アクション ステータス**の割合、つまりセキュリティ体制を改善するために達成したポイント数を表示します。 脅威への対処に役立つ推奨アクションを実行します。 **[カテゴリ**] または [**状態**] でポイントの内訳を表示できます。
- **エンドポイントの公開状況**—脆弱なデバイスの数を表示します。 セキュリティ更新プログラムまたはパッチを適用して、脅威によって悪用された脆弱性に対処します。

#### アナリスト レポート: Microsoft セキュリティ研究者から専門家の分析情報を取得する

[ **アナリスト レポート** ] セクションでは、詳細なエキスパートの書き込みを読むことができます。 ほとんどのレポートでは、MITRE ATT&CK フレームワークにマップされた戦術と手法、推奨事項の網羅的なリスト、強力な [脅威ハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) ガイダンスなど、攻撃チェーンの詳細な説明が提供されます。

[アナリストレポートについて詳しくはこちら](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics-analyst-reports)

#### 関連インシデント: 関連するインシデントの表示と管理

**[関連インシデント]** タブには、追跡対象の脅威に関連するすべてのインシデントの一覧が表示されます。 インシデントの割り当て、または各インシデントにリンクされているアラートの管理ができます。

[Image: 脅威分析レポートの関連インシデントセクションのスクリーンショット。]

注:

脅威に関連するインシデントとアラートは、Microsoft Defender for Endpoint、Microsoft Defender for Identity、Microsoft Defender for Office 365、Microsoft Defender for Cloud Apps、Microsoft Defender for Cloud から発生します。

#### 影響を受ける資産: 影響を受けるデバイス、ユーザー、メールボックス、アプリ、クラウド リソースの一覧を取得する

[ **影響を受けた資産** ] タブには、時間の経過に伴う脅威の影響を受けた資産が表示されます。 次のように表示されます。

- アクティブなアラートの影響を受ける資産
- 解決されたアラートの影響を受ける資産
- すべての資産、またはアクティブなアラートと解決されたアラートの影響を受ける資産の合計数

資産は次のカテゴリに分類されます。

- デバイス
- ユーザー
- メールボックス
- アプリ
- クラウド リソース

[Image: 脅威分析レポートの「影響を受けた資産」セクションのスクリーンショット。]

#### エンドポイントの公開: セキュリティ更新プログラムの展開状態を把握する

[ **エンドポイントの公開** ] セクションでは、組織の **脅威に対する露出レベル** が提供されます。 公開レベルは、脅威が悪用する脆弱性と構成ミスの重大度と、これらの脆弱性を持つデバイスの数に基づいて計算されます。

このセクションでは、オンボードされたデバイスで見つかった脆弱性に対してサポートされているソフトウェア セキュリティ更新プログラムの展開状態についても説明します。 [Microsoft Defender 脆弱性管理](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/next-gen-threat-and-vuln-mgt)のデータが組み込まれており、レポート内のさまざまなリンクからの詳細なドリルダウン情報も提供されます。

[Image: 脅威分析レポートのエンドポイント露出セクション]

#### 推奨されるアクション: 軽減策の一覧とデバイスの状態を確認する

[ **推奨されるアクション** ] タブで、脅威に対する組織の回復性を高めるのに役立つ特定の実用的な推奨事項の一覧を確認します。 追跡対象の軽減策の一覧には、次のようなサポートされているセキュリティ構成が含まれています。

- クラウドによる保護
- 望ましくない可能性のあるアプリケーション (PUA) からの保護
- リアルタイム保護

[Image: 脆弱性詳細を示す脅威分析レポートの推奨アクションセクション]

#### インジケーター: 脅威の背後にある特定のインフラストラクチャと証拠を表示する (プレビュー)

[ **インジケーター** ] タブには、脅威に関連するすべての侵害インジケーター (IOC) の一覧が表示されます。 Microsoft の研究者は、脅威に関連する新しい証拠を見つけると、これらの IOC をリアルタイムで更新します。 この情報は、修復とプロアクティブハンティングを行うセキュリティ オペレーション センター (SOC) および脅威インテリジェンス アナリストに役立ちます。 一覧には期限切れの IOC も保持されるため、過去の脅威を調査し、環境内での影響を把握できます。

[Image: 脅威分析レポートのインジケータータブのスクリーンショット。]

重要

[ **インジケーター** ] タブの情報にアクセスできるのは、確認済みのお客様のみです。この情報にアクセスできない場合は、テナントを確認する必要があります。 [IOCへのアクセス方法について詳しくはこちら](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics-indicators)

### 脅威分析レポートをPDFにエクスポート

Microsoft Defenderポータルから脅威分析レポートをPDFにエクスポートし、オフラインでレビューし関係者と共有することができます。

エクスポートされたPDFには、利用可能な場合以下の情報が含まれています:

- **脅威コンテキスト:** 脅威アクターの別名、起源、および標的対象。
- **アナリストレポート:** 詳細な脅威分析、評価、攻撃手法、画像、ハイパーリンク。
- **関連インテリジェンス:** 関連する脅威分析レポートおよびその更新日へのリンク。

脅威分析レポートをPDFにエクスポートするには:

1. エクスポートしたい脅威分析レポートを開きます。
2. PDF **としてダウンロード**を選択してください。
3. ブラウザの印刷ダイアログで、ブラウザに応じて「**Microsoft Print to PDF**」または**「PDFとして保存**」を選択します。
4. レポートをPDFとして保存するには、**「印刷」**または**「保存」**を選択してください。

### 最新のレポートと脅威インテリジェンスで最新情報を入手する

脅威分析では、さまざまな Microsoft Defender および [Microsoft Security Copilot](https://learn.microsoft.com/ja-jp/copilot/security/microsoft-security-copilot) 機能を活用して統合し、環境に関連する新しいレポートや新しい脅威インテリジェンスが利用可能になったときに、お客様と SOC チームを更新し続けます。

#### 脅威インテリジェンス ブリーフィング エージェントを設定する

脅威インテリジェンス ブリーフィング エージェントを設定して、最新の脅威アクター アクティビティと内部および外部の脆弱性の両方に基づく詳細な技術分析を使用して、適切なタイミングで関連する脅威インテリジェンス レポートを取得します。 エージェントは、Microsoft の脅威データと顧客シグナルを関連付けて、脅威情報に重要なコンテキストを数分で追加し、アナリスト チームの時間や、インテリジェンスの収集と関連付けに費やす日数を節約します。

デプロイが完了すると、脅威インテリジェンス ブリーフィング エージェントが [脅威分析] ページの上部にバナーとして表示されます。

[Image: 脅威分析ページの上部にある Threat Intelligence Briefing Agent バナーのスクリーンショット。]

[Threat Intelligence Briefing Agent について詳しくはこちら](https://learn.microsoft.com/ja-jp/defender-xdr/threat-intel-briefing-agent-defender)

#### カスタム検出を設定し、脅威分析レポートにリンクする

[カスタム検出ルール](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules#2-create-new-rule-and-provide-alert-details)を設定し、脅威分析レポートにリンクします。 これらのルールがトリガーされ、アラートによってインシデントが生成された場合、そのインシデントにレポートが表示され、他の Microsoft が定義した検出と同様に、[ **関連インシデント** ] タブにインシデントが表示されます。

[Image: 脅威分析オプションが強調表示されたカスタム検出セットアップページのスクリーンショット。]

[カスタム検出ルールの作成と管理について詳しく学ぶ](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules)

#### レポートの更新に関する電子メール通知を設定する

脅威分析レポートで更新を送信する電子メール通知を設定します。 電子メール通知を作成するには、[Microsoft Defenderの脅威分析の更新に関する電子メール通知を取得する手順に](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-threat-analytics-notifications)従います。

### その他のレポートの詳細と制限事項

脅威分析データを確認するときは、次の要因を考慮してください。

- [ **推奨されるアクション** ] タブのチェックリストには、 [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score) で追跡された推奨事項のみが表示されます。 [ **アナリスト レポート** ] タブで、セキュリティ スコアで追跡されないその他の推奨アクションを確認します。
- 推奨されるアクションは、完全な回復性を保証するわけではありません。また、改善に必要な最善のアクションのみが反映されます。
- ウイルス対策関連の統計は、Microsoft Defender ウイルス対策設定に基づいています。
- 脅威分析のメイン ページの [ **デバイスの構成が正しくない** ] 列には、脅威に関連する推奨アクションがオンになっていない場合に、脅威の影響を受けるデバイスの数が表示されます。 ただし、Microsoft の研究者が推奨されるアクションをリンクしていない場合は、[ **デバイスの構成ミス** ] 列に状態 [ *利用できません*] が表示されます。
- [脅威分析] ページの [ **脆弱なデバイス** ] 列には、脅威にリンクされている脆弱性のいずれかに対して脆弱なソフトウェアを実行しているデバイスの数が表示されます。 ただし、Microsoft 研究者が脆弱性をリンクしていない場合は、[ **脆弱なデバイス** ] 列に状態 [ *利用できません*] が表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/threat-analytics-analyst-reports"} -->
## Microsoft Defender の脅威分析のアナリスト レポート セクションを理解する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics-analyst-reports
- Summary: 各脅威分析レポートのアナリスト レポート セクションについて説明します。 脅威、軽減策、検出、高度なハンティング クエリなどの情報を提供する方法について説明します。

**適用対象:**

- Microsoft Defender XDR

各 [脅威分析レポート](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics) には、動的セクションと *、アナリスト レポート*と呼ばれる包括的な記述されたセクションが含まれています。 このセクションにアクセスするには、追跡対象の脅威に関するレポートを開き、[ **アナリスト レポート** ] タブを選択します。

[Image: 脅威分析レポートのアナリスト レポート セクション]

*脅威分析レポートのアナリスト レポート セクション*

### さまざまなアナリスト レポートの種類を把握する

脅威分析レポートは、次のいずれかのカテゴリに分類できます。

- **アクティビティ** – 脅威アクターに関連付けられている特定の攻撃キャンペーンに関する情報を提供します。 このレポートでは、攻撃がどのように発生したか、なぜ攻撃を気にする必要があるのか、Microsoft が顧客を保護する方法について説明します。 アクティビティ レポートには、イベントのタイムライン、攻撃チェーン、動作や手法などの詳細も含まれる場合があります。
- **アクター** – 注目すべきサイバー攻撃の背後にある特定の Microsoft 追跡脅威アクターに関する情報を提供します。 このレポートでは、脅威アクターの動機、業界や地理的なターゲット、戦術、手法、手順 (TCP) について説明します。 アクター レポートには、脅威アクターの攻撃インフラストラクチャ、マルウェア (カスタムまたはオープン ソース)、使用した悪用、およびそれらが参加していた注目すべきイベントやキャンペーンに関する情報も含まれる場合があります。
- **コア脅威** – 複数のプロファイル レポートを要約して、これらのレポートを使用するか、またはこれらのレポートに関連する脅威の全体像を描きます。 たとえば、脅威アクターはさまざまな手法を使用してオンプレミスの資格情報を盗みます。また、オンプレミスの資格情報の盗難に関する脅威の概要は、ブルートフォース攻撃、Kerberos 攻撃、または情報盗用マルウェアに関する手法レポートにリンクしている可能性があります。 Microsoft 脅威インテリジェンスは、お客様の環境に影響を与える上位の脅威にセンサーを使用して、このレポートの種類にメリットがある可能性のある脅威を評価します。
- **手法** – 脅威アクターによって使用される特定の手法 (たとえば、PowerShell の悪意のある使用やビジネス 電子メール侵害 (BEC) での資格情報の収集など) と、その手法に関連するアクティビティを検出して Microsoft が顧客を保護する方法に関する情報を提供します。
- **ツール** – 脅威アクターに関連付けられている特定のカスタム ツールまたはオープン ソース ツールに関する情報を提供します。 このレポートでは、ツールの機能、それを使用する脅威アクターが達成しようとしている可能性のある目標、および Microsoft が関連するアクティビティを検出して顧客を保護する方法について説明します。
- **脆弱性** – 製品に影響を与える特定の一般的な脆弱性と露出 (CVE) ID または類似の CVEs のグループに関する情報を提供します。 脆弱性レポートでは、通常、脅威アクターや注目すべき攻撃キャンペーンによって使用される脆弱性など、注目すべき脆弱性について説明します。 脆弱性の種類、影響を受けたサービス、ゼロデイまたはインザワイルドの悪用、重大度スコアと潜在的な影響、Microsoft のカバレッジなど、1 つ以上の種類の情報について説明します。
- **OSINT** (プレビュー) – セキュリティ調査ブログ、脆弱性の開示、信頼できる OSINT フィードなど、一般公開されているオープンソース インテリジェンス (OSINT) ソースから派生した厳選された脅威インテリジェンスを提供します。 各 OSINT 記事には、通常、元のレポートの簡潔な概要、元のソースへの参照リンク、自動的に抽出された侵害のインジケーター (IOC)、マップされた MITRE ATT&CK の戦術と手法、および使用可能な場合の Microsoft 固有の分析または推奨されるアクションが含まれます。 OSINT の記事は、Microsoft ファースト パーティ インテリジェンスと同じ脅威分析エクスペリエンスに表示されますが、 **関連するインシデント**、 **影響を受けた資産**、 **エンドポイントの公開**、 **推奨されるアクション**など、環境固有のタブにはデータがまだ含まれていない場合があります。

### アナリスト レポートをスキャンする

アナリスト レポートの各セクションは、実用的な情報を提供します。 レポートはさまざまですが、ほとんどのレポートには次の表で説明するセクションが含まれています。

| レポート セクション | 説明 |
| --- | --- |
| エグゼクティブ サマリー | 脅威のスナップショット。最初に見たとき、その動機、注目すべきイベント、主要なターゲット、個別のツールと手法が含まれる場合があります。 この情報を使用して、業界、地理的な場所、ネットワークのコンテキストで脅威に優先順位を付ける方法を評価します。 |
| 概要 | 脅威に関する技術的な分析。レポートの種類によっては、攻撃の詳細や、攻撃者が新しい手法や攻撃対象領域を使用する方法が含まれる場合があります。このセクションには、より多くのコンテキストと詳細を提供するために、レポートの種類に応じて、見出しやサブセクションも異なります。 たとえば、脆弱性プロファイルには**影響を受けるテクノロジ**を一覧表示する別のセクションがあり、アクター プロファイルには**ツールと TCP と** **属性**セクションが含まれる場合があります。 |
| 検出/ハンティング クエリ | 脅威に関連 する アクティビティまたはコンポーネントを表示できる Microsoft セキュリティ ソリューションによって提供される特定の一般的な検出。 このセクションでは、可能な脅威アクティビティをプロアクティブに識別するための ハンティング クエリ も提供します。 ほとんどのクエリは、特に悪意のある可能性のあるコンポーネントや、悪意があると動的に評価できなかった動作を特定するために、検出を補完します。 |
| MITRE ATT&CK 手法の観察 | 観察された手法が[MITRE ATT&CK攻撃フレームワーク](https://attack.mitre.org/)にどのように対応するか |
| 推奨事項 | 脅威の影響を停止または減らすのに役立つ実行可能な手順。 このセクションには、脅威分析レポートの一部として動的に追跡されない軽減策も含まれています。 |
| 関連情報 | レポートの作成時にアナリストによって参照される Microsoft およびサード パーティのパブリケーション。 脅威分析コンテンツは、Microsoft の研究者によって検証されたデータに基づいています。 公開されているサードパーティのソースからの情報は、そのように明確に識別されます。 |
| 変更ログ | レポートが発行された時刻と、レポートに大幅な変更が加えられた時刻。 |

### 各脅威を検出する方法を理解する

アナリスト レポートには、脅威の検出に役立つさまざまな Microsoft ソリューションからの情報も提供されます。 該当する場合は、次のセクションに記載されている各製品から、この脅威に固有の検出が一覧表示されます。 これらの脅威固有の検出からのアラートは、[脅威分析] ページのアラート ステータス カードに表示されます。

一部のアナリスト レポートでは、疑わしい動作に一般的にフラグを設定するように設計され、追跡対象の脅威に関連付けられていない可能性があるアラートについても説明します。 このような場合、レポートは、関連のない脅威アクティビティによってアラートをトリガーできることと、[脅威分析] ページで提供されているステータス カードで監視されていないことを明確に示しています。

#### Microsoft Defender ウイルス対策

ウイルス対策検出は、 [Windows で Microsoft Defender ウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows) が有効になっているデバイスで使用できます。 これらの検出は、 [Microsoft セキュリティ インテリジェンス](https://www.microsoft.com/en-us/wdsi/threats/)のそれぞれのマルウェア百科事典の説明 (使用可能な場合) にリンクします。

#### Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）

エンドポイントの検出と応答 (EDR) アラートは、 [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-configure) にオンボードされているデバイスに対して発生します。 これらのアラートは、Defender for Endpoint センサーによって収集されたセキュリティ信号と、強力なシグナル ソースとして機能するその他のエンドポイント機能 (ウイルス対策、ネットワーク保護、改ざん防止など) に依存します。

#### Microsoft Defender for Office 365

アナリスト レポートには、 [Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about) からの検出と軽減策も含まれています。 Defender for Office 365 は、Microsoft 365 サブスクリプションにシームレスに統合され、メール、リンク (URL)、添付ファイル、コラボレーション ツールの脅威から保護します。

#### Microsoft Defender for Identity

[Defender for Identity](https://learn.microsoft.com/ja-jp/defender-for-identity/what-is) は、組織全体の ID 監視をセキュリティで保護するのに役立つクラウドベースのセキュリティ ソリューションです。 オンプレミスの Active Directory とクラウド ID の両方からのシグナルを使用して、組織に向けられた高度な脅威をより適切に特定、検出、調査するのに役立ちます。

#### Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）

[Defender for Cloud Apps は](https://learn.microsoft.com/ja-jp/defender-cloud-apps/what-is-defender-for-cloud-apps) 、SaaS アプリケーションに対して完全な保護を提供します。 クラウド アクセス セキュリティ ブローカー (CASB) の基本的な機能、SaaS セキュリティ体制管理 (SSPM) 機能、高度な脅威保護、アプリ間保護を使用して、クラウド アプリ データを監視および保護するのに役立ちます。

#### Microsoft Defender for Cloud

[Defender for Cloud](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-cloud-introduction) は、さまざまな脅威や脆弱性からクラウドベースのアプリケーションを保護するように設計されたセキュリティ対策とプラクティスで構成されるクラウドネイティブ アプリケーション保護プラットフォーム (CNAPP) です。

### 高度なハンティングを使用して微妙な脅威アーティファクトを見つける

検出では追跡対象の脅威を自動的に特定して停止できますが、多くの攻撃アクティビティでは、より多くの検査が必要な微妙なトレースが残されています。 攻撃アクティビティの中には、通常の動作を示すものもあります。そのため、動的に検出すると、操作上のノイズや誤検知が発生する可能性があります。 ハンティング クエリを使用すると、これらの潜在的に悪意のあるコンポーネントまたは動作を事前に見つけることができます。

#### Microsoft Defender の高度なハンティング クエリ

[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) では、Kusto クエリ言語に基づくクエリ インターフェイスが提供され、脅威アクティビティの微妙なインジケーターを簡単に見つけ出すことができます。 また、コンテキスト情報を表示し、インジケーターが脅威に接続されているかどうかを確認することもできます。

Microsoft アナリストは、高度なハンティング クエリをアナリスト レポートで調査し、 [高度なハンティング クエリ エディター](https://security.microsoft.com/advanced-hunting)で実行できます。 クエリを使用して、今後の一致に対するアラートをトリガーする [カスタム検出ルール](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules) を作成することもできます。

#### Microsoft Sentinel クエリ

アナリスト レポートには、 [Microsoft Sentinel のお客様に適用できるハンティング クエリ](https://learn.microsoft.com/ja-jp/azure/sentinel/hunting?tabs=azure-portal)を含めることもできます。

Microsoft Sentinel には、組織のデータ ソース全体でセキュリティ上の脅威を検出するための強力なハンティング検索ツールとクエリ ツールがあります。 セキュリティ アプリやスケジュールされた分析ルールによっても検出されない新しい異常を事前に確認するために、Sentinel ハンティング クエリを使用すると、ネットワーク上に既に存在するデータの問題を見つけるために適切な質問を行うことができます。

### 追加の軽減策を適用する

脅威分析は、特定の [セキュリティ更新プログラム](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics#endpoints-exposure-know-the-deployment-status-of-security-updates) と [セキュリティで保護された構成](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics#recommended-actions-review-list-of-mitigations-and-the-status-of-your-devices)の状態を動的に追跡します。 これらの種類の情報は、[ **エンドポイントの公開]** タブと [ **推奨されるアクション** ] タブのグラフとテーブルとして使用できます。 これらの推奨事項は反復可能であり、この脅威に適用され、他の脅威にも適用される可能性があります。

これらの追跡された推奨事項に加えて、アナリスト レポートでは、レポートで説明されている脅威または状況のみに固有であるため、動的に監視されない軽減策についても説明する場合があります。 動的に追跡されない重要な軽減策の例を次に示します。

- *.lnk*添付ファイルまたはその他の疑わしいファイルの種類を含む電子メールをブロックする
- ローカル管理者パスワードをランダム化する
- フィッシングメールやその他の脅威ベクトルについてエンド ユーザーを教育する
- 特定の[攻撃面の縮小ルールを](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction/)有効にする

**[エンドポイントの公開**] タブと [**推奨されるアクション**] タブを使用して、脅威に対するセキュリティ体制を評価できますが、これらの推奨事項を使用すると、セキュリティ体制の改善に向けた他の手順を実行できます。 アナリスト レポートのすべての軽減策ガイダンスを慎重に読み、可能な限り適用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/threat-analytics-indicators"} -->
## Microsoft Defenderの脅威分析のアクセス インジケーター (プレビュー) - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics-indicators
- Summary: 各脅威分析レポートのインジケーター セクションと、それにアクセスする方法について説明します

**適用対象:**

- Microsoft Defender XDR

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

各 [脅威分析レポート](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics) には、脅威に関連付けられているすべての侵害インジケーター (IOC) を一覧表示する *インジケーター* セクションが含まれています。 Microsoft の研究者は、脅威に関連する新しい証拠を見つけると、これらの IOC をリアルタイムで更新します。 これらの IOC とそのリアルタイム更新情報は、セキュリティ オペレーション センター (SOC) と脅威インテリジェンス アナリストによる修復対応やプロアクティブなハンティングを支援します。 一覧には期限切れの IOC も保持されるため、過去の脅威を調査し、環境内での影響を把握できます。

IOC は、一般的な脅威や脅威キャンペーンのコンテキストで重要な情報であるため、顧客がアクセスできるのは検証済みMicrosoft Defenderだけです。 この記事では、インジケーター セクションにアクセスできる場合にチェックする方法と、ロックを解除しない場合にロックを解除する方法について説明します。

### 脅威分析で IOC を表示する

インジケーター セクションにアクセスするには、[ **脅威分析** ] ページに移動し、追跡対象の脅威に関するレポートを開き、[ **インジケーター** ] タブを選択します。

認証済みの顧客であれば、 **Indicators** タブでIOCのリストをすぐに確認できます。

[Image: 脅威分析レポートの [インジケーター] タブのスクリーンショット。]

認証済み顧客でない場合、「 **Indicators」** タブに「Indicatorsへのアクセスが制限されている」というメッセージが表示されます。

[Image: 脅威分析レポートの制限付きインジケーター タブのスクリーンショット。]

### インジケーターへのアクセスのロックを解除する

**指標**タブをアンロックするには、以下の手順を踏み入れてください:

1. **指標**ページで「**検証完了**」を選択してください。
2. 必要な情報と補足書類を提出してください。
3. 「 **認証リクエストを送信**」を選択します。

認証には1時間以上かかることもあります。 終了後は「 **インジケーター」** タブを更新してください。テナントが検証されていれば、IOCのリストが表示されます。

注:

場合によっては、確認プロセス中に追加情報が必要になる場合があります。 これらの要件は電子メールで伝えます。

認証プロセスを経ても **Indicators** セクションにアクセスできない場合は、「 **Indicators** 」ページに表示されるメールアドレスにお問い合わせください。

[Image: 脅威分析レポートの制限付きインジケーター タブのスクリーンショット。連絡先のメール アドレスが表示されています。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/threat-intel-briefing-agent-defender"} -->
## Microsoft Defender の Security Copilot 脅威インテリジェンス ブリーフィング エージェント - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/threat-intel-briefing-agent-defender
- Summary: Microsoft Defender で Security Copilot 脅威インテリジェンス ブリーフィング エージェントが何を行うか、設定する方法、ブリーフィングを確認する方法、フィードバックを送信する方法について説明します。

注:

この記事では、Microsoft Defender ポータルでの脅威インテリジェンス ブリーフィング エージェントの埋め込みエクスペリエンスについて説明します。 Security Copilotでのスタンドアロン エクスペリエンスの詳細については、「[脅威インテリジェンス ブリーフィング エージェント (スタンドアロン エクスペリエンス)」](https://learn.microsoft.com/ja-jp/copilot/security/threat-intel-briefing-agent)を参照してください。

脅威インテリジェンス アナリストは、役に立つ実用的なブリーフィングを作成するときに、多くの課題に直面します。 ブリーフィングを作成するには、複数の脅威フィード、ツール、ポータルからデータを収集する必要があります。 アナリストは、このデータをフィルター処理、関連付け、分析して、リスクを組織にマップする必要があります。 この作業はすべて、レポートの作成を開始する前に行われます。 これらの手順は数時間から数日かかることがあるため、ブリーフィングが準備される前に脅威が変わることが多く、ブリーフィングが時代遅れになることもあります。

Microsoft Defender に含まれる Microsoft Security Copilot の脅威インテリジェンス ブリーフィング エージェントは、これらの課題に対処します。 最新の脅威アクター アクティビティと、内部と外部の両方の脆弱性情報に基づいて、数分で脅威インテリジェンスブリーフィングを生成します。 これは、CISO、セキュリティマネージャー、アナリストに重要な状況把握と防御業務の確かな基盤を提供する、用途に即したカスタマイズ済みレポートを作成することで、セキュリティチームの時間節約に役立ちます。

エージェントは、自動化と生成型 AI と広範な脅威インテリジェンス データを使用します。 ブリーフィングを作成する際に、前の手順の結果に基づいて次の各ステップを選択します。 これにより、どの脅威を含めてランク付けするかをリアルタイムで決定できます。 エージェントは、収集された脅威インテリジェンスと脆弱性の結果を、さまざまな対象ユーザーが読んで対処できる明確なレポートに変換します。

脅威インテリジェンス ブリーフィング エージェントは、Microsoft Defender for Endpoint と Microsoft Defender External Attack Surface を有効にしているお客様に最適です。これは、エージェントがこれらのファーストパーティ統合から得られるシグナルとインサイトに基づいて、正確で豊富なコンテキストを備えたレポートを提供するためです。 始める前に、必要な製品、プラグイン、権限が整っているか確認してください。

このビデオを見て、セットアップから最初のブリーフィングの生成まで、脅威インテリジェンスブリーフィング エージェントの動作を確認してください。

### 脅威インテリジェンス ブリーフィング エージェントの場所

脅威インテリジェンスブリーフィング エージェントは、Defender ポータルの [\[脅威分析](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics)] ページの上部にバナーとして表示されます。

[Image: [脅威分析] ページの上部にある [脅威インテリジェンスブリーフィング エージェント] バナーのスクリーンショット。]

脅威分析を開くには、ナビゲーション メニューの **[脅威インテリジェンス**&gt;**脅威分析** ] に移動します。

### 前提条件

脅威インテリジェンス ブリーフィング エージェントを設定する前に、次の製品、プラグイン、およびアクセス許可が設定されていることを確認します。

#### 必須製品

このエージェント[を](https://learn.microsoft.com/ja-jp/copilot/security/microsoft-security-copilot)実行するにはMicrosoft Security Copilotが必要です。

#### Security Copilot プラグイン

このエージェントを実行するには、次のプラグインが必要です。

- Microsoft 脅威インテリジェンス
- Microsoft 脅威インテリジェンス エージェント

次のプラグインは省略可能ですが、出力にさらにコンテキストを追加できます。

- Microsoft Defender 外部攻撃面管理

#### ユーザー アカウントのアクセス許可

重要

**アイデンティティおよび権限要件:** このエージェントはユーザーアカウントまたは新しい エージェントID(サービスプリンシパル)( 推奨)に接続する必要があります。 エージェントは、Defender 外部攻撃面管理とDefender 脆弱性の管理からデータを読み取ることができます。 エージェントを構成する前に、アカウントまたは ID に適切なアクセス許可を設定します。

エージェントまたは作成されたエージェント ID に接続されているユーザー アカウントには、次のアクセス許可が必要です。

**必要なアクセス許可:**

- **Microsoft Defender for Endpoint:** Defender 脆弱性の管理 データへのアクセス
- **セキュリティ閲覧者:** Threat Analytics とエージェントの結果へのアクセス
- **セキュリティ 管理:** エージェントのオンボードと構成へのアクセス

**オプションのアクセス許可:**

- **露出管理 (読み取り):**EASM (外部攻撃面管理) データを含む Microsoft セキュリティ露出管理分析情報へのアクセス

**ロールベースのアクセス:**

- 所有者と共同作成者は、脅威インテリジェンス ブリーフィング エージェントによって生成されたレポートをMicrosoft Security Copilot エージェント ライブラリ ページで確認できます

重要

アクセス許可を設定したら、ロールを有効にするために、Microsoft Defender[統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) モデルをアクティブにします。

ヒント

エージェントを実行するための専用サービス アカウントを使用して、職務の分離を維持し、セキュリティ監視を強化することを検討してください。

#### エージェントトリガー

このエージェントは、セットアップ時に構成した設定された時間間隔で実行するか、手動で実行します。

### エージェントの識別情報を設定する

サービス プリンシパルは、Microsoft Entra IDのアプリケーション ID であり、アプリが自身の代わりにリソースにアクセスできるようにします。 脅威インテリジェンス ブリーフィング エージェントは、Microsoft Defenderで必要な最小限の読み取りアクセス許可のみを持つ専用[エージェント ID](https://aka.ms/WhatAreAgentIdentities) (サービス プリンシパル) で実行できます。 このセクションでは、最も権限の低い役割を作成または再利用する方法、エージェントのサービスプリンシパルの登録方法、そして最も権限の低い役割を割り当てる方法について説明します。

脅威インテリジェンス ブリーフィング エージェントのエージェント ID を設定する前に、環境内にエージェントがあることを確認してください。 また、次の前提条件も満たしている必要があります。

- サービス プリンシパルを登録し、ロールを割り当てるテナント レベルの管理者権限。
- Azure CLI がインストールされ、認証されました (az login)。 詳細については、「[Azure CLI の概要](https://learn.microsoft.com/ja-jp/cli/azure/get-started-with-azure-cli)」を参照してください。
- Defender の統合 RBAC または同等のアクセス許可管理機能へのアクセス権。

エージェント ID を設定するには:

1. **最小限の特権ロールを作成または再利用する**

    次の最小アクセス許可を含むロールを作成するか、既存のロールを再利用します。

    - セキュリティ操作 &gt; セキュリティ データ &gt;**セキュリティ データの基本 (読み取り)**
    - セキュリティ態勢 &gt; 態勢管理 &gt;**脆弱性管理（読み取り）**

    少なくともこれらのレベルの読み取りアクセスを提供する他のロールを再利用できます。 最小限の特権とスコープの割り当てを狭く適用します。
2. **エージェントのサービス プリンシパル (エージェント ID) を登録する**

    まず、Microsoft Graphアクセス トークンを取得します。 以下のAzure CLIコマンドは、サービスプリンシパルを登録するために続くcurlリクエストで再利用するMicrosoft Graphベアラートークンを取得します。 テナント管理者として以下のコマンドを実行します:

    ```azurecli
    TOKEN=$(az account get-access-token \
       --tenant <your tenant ID> \
       --resource-type ms-graph \
       --query accessToken -o tsv)
    ```

    次に、Microsoft Graph に POST 要求を送信して、テナント内のエージェント ID 用のサービス プリンシパルを登録します。 このリクエストは、エージェントが認証に使用するサービスプリンシパルオブジェクトを作成します:

    ```azurecli
    curl -X POST https://graph.microsoft.com/v1.0/servicePrincipals \
       -H "Authorization: Bearer $TOKEN" \
       -H "Content-Type: application/json" \
       -d '{
          "appId": "43d7b169-1d9e-4d32-8cd8-06c5974ed90c"
       }'
    ```

    **任意:** サービスプリンシパルが正常に作成されたことを確認するために、以下のGETリクエストを実行します。 このリクエストは、Microsoft GraphでサービスプリンシパルをアプリIDで検索し、その詳細を返すため、セットアップを検証してから進めます。

    ```azurecli
    curl -X GET "https://graph.microsoft.com/v1.0/servicePrincipals?$filter=appId eq '43d7b169-1d9e-4d32-8cd8-06c5974ed90c'" \
      -H "Authorization: Bearer $TOKEN"
    ```
3. **最小特権ロールをサービス プリンシパルに割り当てる**

    1. Defender ポータルで、**設定**&gt;**ロールとアクセス権限 (統合 RBAC)**&gt;**割り当て**&gt;**割り当ての追加**に移動します
    2. 以下のパラメーターを指定します。
        - **プリンシパル：** 手順 2 で作成したサービス プリンシパルを選択します。
        - **役割：** 手順 1 で説明した 2 つの読み取りアクセス許可を持つカスタム ロールを選択します。
        - **スコープ：** 必要な最小限のスコープ (特定の資産またはサブスクリプション) を選択します。
    3. 割り当てを保存します。
4. **Defender for Endpoint ロールのアクセス許可を構成する**

    統合 RBAC ロールの割り当てに加えて、エージェント ID には、脆弱性とデバイス データにアクセスするために必要な Defender for Endpoint アクセス許可が必要です。

    1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
    2. **設定**&gt;**エンドポイント**&gt;**アクセス許可**&gt;**ロール** に移動します。
    3. 脅威インテリジェンスブリーフィング エージェント ("脅威インテリジェンスブリーフィング エージェント" など) に割り当てられているカスタム ロールを見つけます。
    4. ロールを編集し、次のアクセス許可が有効になっていることを確認します。
        - **高度なハンティング** – 読み取り
        - **脆弱性管理** – 閲覧
        - **マシン構成** – 読み取り
        - **デバイス インベントリ** – 読み取り
    5. 更新が行われた場合は、変更を保存します。
5. **エージェント ID へのデバイス グループ アクセスの付与**

    エージェント ID は、エンドポイントを含むデバイス グループにもアクセスできる必要があります。 このアクセスがないと、エージェントはデバイスの脆弱性データに対してクエリを実行できません。ブリーフィングの [公開レポート] セクションに "利用できない" と表示されたり、0 件の結果が返されたりすることがあります。

    1. Microsoft Defender ポータルで、**設定**&gt;**Endpoints**&gt;**Device Groups に移動します**。
    2. 運用エンドポイントを含むデバイス グループごとに、次の手順を実行します。
        1. デバイス グループを開きます。
        2. [ **ユーザー アクセス** ] セクションを選択します。
        3. Threat Intelligence Briefing Agent の ID 情報を追加します。
        4. **読み取り**アクセス権を割り当てる。
    3. 変更を保存します。
6. **アクセス許可が同期されるまで待ってから、エージェントを設定します**

    重要

    エージェントを実行する前に、アクセス許可の更新がMicrosoft Defenderサービス間で同期されるまでの時間を許可します。

    アクセス許可が同期されたら、 脅威インテリジェンスブリーフィング エージェントを設定 し、作成されたエージェント ID を接続します。

### エージェントを設定する

脅威インテリジェンス ブリーフィング エージェントを初めて実行するには、次の手順に従います。

1. [脅威分析] ページの上部にある [脅威インテリジェンスブリーフィング エージェント] バナーで、[ **エージェントのセットアップ**] を選択します。

    [Image: [脅威分析] ページの上部にある [脅威インテリジェンスブリーフィング エージェント] バナーのスクリーンショット。[エージェントのセットアップ] ボタンが強調表示されています。]
2. 表示されるポップアップ ウィンドウで、エージェントの詳細を確認し、[ **次へ**] を選択します。

    [Image: エージェントの詳細を示す [脅威インテリジェンス ブリーフィング エージェントのセットアップ] ページのスクリーンショット。]
3. ユーザー アカウントまたはエージェント ID を接続し、[ **続行**] を選択します。 この手順を完了する新しいウィンドウが開きます。

    [Image: ユーザー アカウントを接続する手順を示す [脅威インテリジェンス ブリーフィング エージェントのセットアップ] ページのスクリーンショット。]
4. エージェントが ID またはアカウントへの接続を完了するまで待ってから、[続行] を選択 **します**。

    [Image: ユーザー アカウントの詳細を示す [脅威インテリジェンス ブリーフィング エージェントのセットアップ] ページのスクリーンショット。]
5. エージェントの出力をカスタマイズするには、次のパラメーターを指定します。

    - **洞察 力：** エージェントがアクティブな脅威について調査する脆弱性の数。
    - **参照日数:** エージェントが、お客様の脆弱性に対する脅威を調査するために何日遡るかを示す日数。
    - **地域：** エージェントが関連する脅威をチェックする地理的領域。
    - **業界:** エージェントが関連する脅威を確認する対象のセクターまたは業種。
    - **スケジュールされた実行の設定:** エージェントを手動で実行するか、定期的にブリーフィングを送信するかを選択します。 既定では、エージェントは 7 日ごとに実行されます。
    - **生成された短い受信者:** エージェントがブリーフィングを送信するユーザーまたは配布グループのメール アドレス。

    [Image: さまざまなパラメーターを示す [脅威インテリジェンス ブリーフィング エージェントのセットアップ] ページのスクリーンショット。]
6. **エージェントのデプロイ** を選択します。 エージェントがアクティブ化されたら、[脅威分析] ページに戻るか、[ **エージェントの管理** ] を選択してエージェント パラメーターを更新できます。

    [Image: エージェントのデプロイが成功したことを示す [脅威インテリジェンス ブリーフィング エージェントのセットアップ] ページのスクリーンショット。]

### ブリーフィングを表示し、エージェントを管理する

[ **エージェントの実行** ] を選択して、アドホックまたは最新のブリーフィングを生成します。 [ **概要の表示]** を選択して、完全なレポートを表示します。

[Image: [脅威分析] ページの上部にある [脅威インテリジェンスブリーフィング エージェント] バナーのスクリーンショット。[概要の表示] ボタンと [エージェントの実行] ボタンが強調表示されています。]

[ **概要全体を表示**] を選択すると、サイド パネルが開き、脅威の概要と詳細なテクニカル分析が表示されます。 このパネルでは、アクティブに悪用された脆弱性と、組織に対する可能性のある影響について説明します。 レポートをマークダウン ファイルとしてダウンロードするか、その内容をコピーするには、パネルの上部にある一致するアイコンを選択します。

[Image: [脅威分析] ページの [脅威インテリジェンス ブリーフィング エージェント] サイド パネルのスクリーンショット。[ダウンロード] ボタンと [コピー] ボタンが強調表示されています。]

[ **エージェントの管理** ] を選択して、エージェントの設定を表示および管理します。

[Image: [脅威分析] ページの [脅威インテリジェンス ブリーフィング エージェント] サイド パネルのスクリーンショット。[エージェントの管理] ボタンが強調表示されています。]

エージェント設定には、次の方法でアクセスすることもできます。

- エージェント バナーで 3 つのドットを選択し、[エージェントの **管理**] を選択します。
- Defender ポータルで、セットアップと構成SettingsMicrosoft Defender XDRThreat Intelligence Briefing Agent に移動します。

    [Image: Defender ポータルの [脅威インテリジェンス ブリーフィング エージェントの設定] ページのスクリーンショット。]

### エージェントの出力に関する評価とフィードバックの提供

脅威インテリジェンスブリーフィング エージェントは、生成したレポートをSecurity Copilotスタンドアロン ポータルの [**アクティビティ**] に保存します。 Defender ポータルからこの [アクティビティ] ページにアクセスするには、[脅威インテリジェンス ブリーフィング エージェントの設定] ページで [ **エージェント アクティビティの表示** ] を選択します。

[Image: Defender ポータルの [脅威インテリジェンス ブリーフィング エージェントの設定] ページのスクリーンショット。[エージェント アクティビティの表示] ボタンが強調表示されています。]

[アクティビティ] ページには、脅威インテリジェンス ブリーフィング エージェントがレポート、生成方法、および状態を生成するために実行された時間が表示されます。 エージェントの出力を評価するには、いずれかのレポートを選択します。

[Image: Security Copilotスタンドアロン ポータルの [脅威インテリジェンス ブリーフィング エージェント] アクティビティ ページのスクリーンショット。]

脅威ブリーフィングの生成に向けたエージェントの進行状況を表示するには、[ **アクティビティの表示**] を選択します。 この選択により、アクティビティ マップが開き、アクティビティの詳細が表示されます。これにより、エージェントが実行して出力を生成する手順の透明性が提供されます。 脅威インテリジェンス ブリーフィング エージェントは、ブリーフィングを構築する際に、前のステップの結果に基づいて次のステップを動的に選択します。

[Image: Security Copilot スタンドアロン ポータルの脅威インテリジェンス ブリーフィング エージェント レポートのスクリーンショット。[アクティビティの表示] ボタンが強調表示されています。]

[Image: 脅威インテリジェンス ブリーフィング エージェント レポート アクティビティ マップのスクリーンショット。]

ブリーフィングに関するフィードバックを共有するには、**高評価**または**低評価**のアイコンを選択します。 表示されたウィンドウで、テキスト ボックスにフィードバックを入力し、[ **送信]** を選択します。 エージェントにフィードバックを送信してあなたの好みを学習できるようにしたり、Microsoft に送信して結果の改善に役立てたりすることができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/threat-intelligence-explorer"} -->
## Microsoft DefenderでIntel explorerを使う - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/threat-intelligence-explorer
- Summary: Microsoft DefenderポータルでIntel Explorerを使って脅威インテリジェンスを検索、作成、管理、調査する方法を学びましょう。

Intel Explorerは、Microsoft Defenderポータル内で脅威インテリジェンスを検索・調査するための集中的な体験を提供します。 また、Intel Explorerを使ってMicrosoft Sentinelの脅威インテリジェンスを作成・管理することもできます。

Intel Explorerを使って:

- 脅威インテリジェンスを検索し、フィルタリングしましょう。
- STIX脅威インテリジェンスオブジェクトを作成しましょう。
- インジェストルールで脅威インテリジェンスを管理しましょう。
- 脅威インテリジェンスオブジェクト間の関係管理。
- タグの追加や脅威インテリジェンスオブジェクトの編集。
- 指標や関連インフラの調査。
- Advanced Huntingで脅威インテリジェンスを検索。
- 支援されたTAXII目的地への脅威インテリジェンスをエクスポートします。

Note

レガシーのスタンドアロンであるMicrosoft Threat IntelligenceポータルとレガシーなIntel Explorerエクスペリエンスは、2026年8月1日に廃止されました。 この記事では、Microsoft Defenderポータルに統合された脅威インテリジェンスの体験について説明します。 詳細については、「 [新しい脅威インテリジェンス体験への移行](https://learn.microsoft.com/ja-jp/defender-xdr/threat-intelligence-transition)」をご覧ください。

### 前提条件

準備:

- 公開されているMicrosoft脅威インテリジェンスデータは、Microsoft Defender XDRの顧客に追加料金なしで利用可能です。
- Microsoft Sentinel脅威インテリジェンスを作成・管理するには、[Microsoft Sentinel Contributor](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#microsoft-sentinel-contributor)以上のロールの権限が必要です。
- 脅威インテリジェンスをインポートまたはエクスポートするには、Microsoft SentinelにThreat Intelligenceソリューションをインストールし、関連するコネクタを有効にしてください。 詳細については、「[Microsoft Sentinel における脅威インテリジェンスをインポート・エクスポートするための STIX/TAXII の使用](https://learn.microsoft.com/ja-jp/azure/sentinel/connect-threat-intelligence-taxii)」をご覧ください。

Important

Microsoft脅威インテリジェンスには、アクティブな悪意あるインフラや敵対者ツールの観察データが含まれます。 Intelエクスプローラーで疑わしいIPアドレス、ドメイン、その他の指標を安全に検索できます。 ウェブブラウザから疑わしい、または悪意のあるリソースに直接アクセスしないでください。

### 脅威インテリジェンスの検索とフィルタリング

Intel Explorerを使ってクエリを書かずに脅威インテリジェンスを検索し、フィルタリングできます。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **脅威インテリジェンス**&gt;**インテル エクスプローラー**を選択します。
3. 検索ボックスにキーワードや値を入力してください。
4. 脅威インテリジェンスの種類を選択します。

    結果を絞り込むには、利用可能なフィルターのうち1つ以上を使います。

    - **ターゲット産業**、 **ターゲット**地域、 **またはソース**:共通の脅威インテリジェンス属性で結果をフィルタリングします。
    - **フィルターを追加**:選択した脅威インテリジェンスタイプで利用可能な追加属性でフィルタリングします。
5. 脅威インテリジェンスオブジェクトを選択して詳細を開きます。

利用可能な情報は、選択したオブジェクトの種類によって異なります。 例えば、IPアドレスには以下が含まれます:

- 評価
- 関連する脅威インテリジェンス記事
- Services
- 解像 度
- 証明 書

Note

脅威インテリジェンスの変更がインテルエクスプローラーに表示されるまでに数分かかることがあります。 最近の変更が見当たらなければ、数分後にページをリフレッシュしてください。

Tip

`contoso[.]com`のようなデファングインジケーターを扱う際は、Intelエクスプローラーに値を入力する前に括弧を外してください。 悪意のあるインジケーターをウェブブラウザに直接入力しないでください。

### 脅威インテリジェンスを作成する

Intel Explorerを使ってSTIX脅威インテリジェンスオブジェクトを作成し、それらの間の関係を定義します。

#### STIXオブジェクトを作成する

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **脅威インテリジェンス**&gt;**インテル エクスプローラー**を選択します。
3. 「 **指標** 」タブを選択してください。
4. **新規**をクリックします。
5. **オブジェクトタイプ**を選択します。
6. オブジェクトの詳細を入力してください。

    [Image: IntelエクスプローラーのNew TIオブジェクトパネルのスクリーンショットで、インジケーター作成用のフィールドが示されています。]
7. 必要に応じて感度値や **信号機プロトコル(TLP)** 評価を指定してください。
8. 「 **追加** 」を選択してオブジェクトを作成します。

同じ共通メタデータを持つ別のオブジェクトを作成するには、「**追加**」ではなく「**追加」と「複製**」を選択してください。

サポートされているSTIXオブジェクトの詳細については、「[Microsoft Sentinelの脅威インテリジェン](https://learn.microsoft.com/ja-jp/azure/sentinel/understand-threat-intelligence#create-and-manage-threat-intelligence)ス」をご覧ください。

### インジェステートルールで脅威インテリジェンスを管理

インジェスションルールを使って、定義された条件に基づいて入ってくる脅威インテリジェンスを修正します。 例えば、ノイズを減らしたり、高価値指標の有効性を拡張したり、入ってくるオブジェクトにタグを追加したりすることができます。

摂取ルールを作成するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **脅威インテリジェンス**&gt;**インテル エクスプローラー**を選択します。
3. **「インジェスションルール**」を選択してください。
4. ルールの名前を入力します。
5. **オブジェクトタイプ**を選択します。
6. **［条件の追加］** を選択します。
7. 条件を設定してください。
8. [ **アクション]** を選択します。
9. アクションを選択します。
10. 追加設定が必要な場合は **「アクションを追加** 」を選択してください。
11. アクションの設定をしましょう。
12. 必要に応じてタグを追加してください。
13. ルール「 **順序**」を選択します。
14. ルールを有効にしたい場合は **ステータス** をオンにしてください。
15. [**] を選択し、[**] を追加します。

ルールは最も低い順序番号から最も高い順に進みます。 各ルールは摂取したすべての物体を評価します。

Note

オブジェクトの **「修正** 日」は、取り込みルールで変更されたときに更新されません。

詳細については、「 [脅威インテリジェンス インジェスト ルール](https://learn.microsoft.com/ja-jp/azure/sentinel/understand-threat-intelligence#configure-ingestion-rules)」を参照してください。

### 脅威インテリジェンスオブジェクト間の関係管理

関係性を使って脅威インテリジェンスオブジェクトをつなぎ、オブジェクトがどのように関連付けられているかの文脈を提供します。

関係性を追加または編集するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **脅威インテリジェンス**&gt;**インテル エクスプローラー**を選択します。
3. 脅威インテリジェンス対象を検索して選択します。
4. エンティティのサイドパネルで、関係セクションを見つけてください。
5. 新しい関係を追加したり、既存の関係を編集したりしてください。
6. 関係タイプと関連する脅威インテリジェンスオブジェクトを選択します。
7. 変更を保存。

一般的なSTIX関係には以下のようなものがあります:

| リレーションシップの種類 | 説明 |
| --- | --- |
| **複製**、 **派生**、 **関連** | STIXドメインオブジェクトの一般的な関係 |
| **ターゲット** | `Attack pattern`または`Threat actor`は`Identity`を対象とします |
| **用途** | `Threat actor`は`Attack pattern`を使用します |
| **属性付け** | `Threat actor`は`Identity`に起因します |
| **示す** | `Indicator`は`Attack pattern`またはを示します。`Threat actor` |
| **なりすます** | `Threat actor`が`Identity`になりすます |

詳細については、 [STIX 2.1の関係仕様](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html)を参照してください。

### 脅威インテリジェンスにタグを付ける

タグを使って脅威インテリジェンス対象をグループ化し、見つけやすくしましょう。

もしオブジェクトが脅威アクターやキャンペーンなど他の脅威インテリジェンスオブジェクトとの接続を表す場合は、タグの代わりに関係性を作成することを検討してください。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **脅威インテリジェンス**&gt;**インテル エクスプローラー**を選択します。
3. 更新したい脅威インテリジェンスオブジェクトを検索してください。
4. 同じタイプのオブジェクトを1つ以上選択します。
5. 「 **タグを追加」**を選択します。
6. 1つ以上のタグを入力してください。
7. 変更を保存します。

タグは自由形式なので、組織全体で一貫した命名規則を使いましょう。

### 脅威インテリジェンスを編集

脅威インテリジェンスオブジェクトは一度に一つずつ編集できます。

Microsoft Sentinelで直接作成されたオブジェクトについては、すべてのサポートフィールドが編集可能です。 脅威インテリジェンスプラットフォーム(TIP)やTAXIIサーバーなど、パートナーソースから取り込まれた脅威インテリジェンスでは、編集可能なフィールドは以下の通りです:

- タグ
- 有効期限
- 信頼度
- 取り消し

Intelエクスプローラーには、脅威インテリジェンスオブジェクトの最新バージョンのみが表示されます。

オブジェクトを編集するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **脅威インテリジェンス**&gt;**インテル エクスプローラー**を選択します。
3. 脅威インテリジェンス対象を検索してください。
4. オブジェクトを選択します。
5. **[編集]** を選択します。
6. 対応フィールドを更新してください。
7. 変更を保存します。

脅威インテリジェンスオブジェクトの更新方法については、「 [脅威インテリジェンスライフサイクル](https://learn.microsoft.com/ja-jp/azure/sentinel/understand-threat-intelligence#threat-intelligence-lifecycle)」をご覧ください。

### 拡張された指標情報を確認する

IPアドレスやドメインの指標には、調査時により多くの文脈を提供するために `GeoLocation` データや `WhoIs` データを含めることができます。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **脅威インテリジェンス**&gt;**インテル エクスプローラー**を選択します。
3. IPアドレスやドメインインジケーターを検索してください。
4. インジケーターを選択します。
5. 利用可能な `GeoLocation` や `WhoIs` 情報をよく確認してください。

[Image: インテルエクスプローラーのインジケーター詳細パネルのスクリーンショットで、インジケーター情報とWHOISデータが表示されます。]

Important

`GeoLocation` と `WhoIs` のエンリッチメントは現在プレビュー段階です。 [Azureプレビュー補足条項](https://azure.microsoft.com/support/legal/preview-supplemental-terms/)には、ベータ版、プレビュー版、またはまだ一般公開されていないAzure機能に適用される追加の法的用語が含まれています。

### 関連する脅威インテリジェンスを調査する

関連する脅威インテリジェンスを活用して、アーティファクトや指標から関連するMicrosoftの脅威調査やその他の脅威インテリジェンスオブジェクトへと移行しましょう。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **脅威インテリジェンス**&gt;**インテル エクスプローラー**を選択します。
3. アーティファクトや指標を探しましょう。
4. 検索結果を選択してください。
5. 関連する脅威インテリジェンスをレビューしてください。
6. 関連する脅威インテリジェンスオブジェクトを選択します。
7. オブジェクトの詳細を確認しましょう。
8. 調査を続けるために関連する指標を選択してください。

例えば、まず脆弱性から始め、関連するMicrosoft脅威インテリジェンスを確認し、報告された悪用活動に関連する指標を調査することができます。

### 関連インフラの調査

インフラ関係を利用してアーティファクト間のつながりを特定し、初期指標から調査を拡大します。

インフラストラクチャチェーンは、接続されたデータ間の関係性を用いて、敵対者やキャンペーンに関連する追加のインフラを特定するのに役立ちます。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **脅威インテリジェンス**&gt;**インテル エクスプローラー**を選択します。
3. IPアドレスやドメインを検索してください。
4. 検索結果を選択してください。
5. 利用可能なインフラ情報を確認してください。
6. 関連するアーティファクトを選択します。
7. 選択したアーティファクトのインテリジェンスを確認しましょう。
8. 調査を続けるために、関連する別の遺物を選択してください。

アーティファクトによって、インフラ情報には以下が含まれます:

- DNSおよびリバースDNSデータ
- 解像 度
- WHOIS 情報
- サブドメイン
- 証明 書
- Services
- トラッカー
- Components
- Cookie

ウォークスルーについては、「 [脅威インテリジェンスを集めてインフラチェーンを実行](https://learn.microsoft.com/ja-jp/defender-xdr/gathering-threat-intelligence-and-infrastructure-chaining)」をご覧ください。

### 脅威インテリジェンスをエクスポートする

Microsoft Sentinelの脅威インテリジェンスは、Intel Explorerから対応済みの外部へエクスポートできます。

例えば、 **Threat Intelligence - TAXII** データコネクタを使って脅威インテリジェンスを取り込むと、脅威インテリジェンスをTAXIIサーバーにエクスポートして双方向の情報共有が可能です。

Microsoft Sentinelは、TAXII 2.1ベースのプラットフォームへの脅威インテリジェンスエクスポートをサポートしています。

Important

エクスポートする脅威インテリジェンスデータとその送信先を慎重に考慮してください。これらは異なる地理的または規制地域に属している場合もあります。 データのエクスポートは元に戻せません。 データを所有しているか、第三者とエクスポートまたは共有する許可を持っているか確認してください。

脅威インテリジェンスをエクスポートするには:

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **脅威インテリジェンス**&gt;**インテル エクスプローラー**を選択します。
3. 1つ以上のSTIXオブジェクトを選択します。
4. **エクスポート**を選択します。
5. エクスポート **TI** ドロップダウンからサーバーを選択します。
6. **エクスポート**を選択します。

サーバーがない場合は、エクスポート用のTAXII 2.1サーバーを設定してください。 詳細については、「 [脅威インテリジェンスを有効にする - TAXIIエクスポートデータコネクタ](https://learn.microsoft.com/ja-jp/azure/sentinel/connect-threat-intelligence-taxii#enable-the-threat-intelligence---taxii-export-data-connector)ー」をご覧ください。

Important

脅威インテリジェンスエクスポートは一括処理を行います。 一括エクスポート操作が失敗した場合、Microsoft Sentinelは失敗した操作が一括操作履歴から削除されるまで、その後のエクスポート操作を一時停止します。

#### 輸出履歴を見る

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **脅威インテリジェンス**&gt;**インテル エクスプローラー**を選択します。
3. エクスポートされた脅威インテリジェンスオブジェクトを見つけてください。
4. エクスポート欄から**「** **エクスポート履歴を見る**」を選択してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/threat-intelligence-transition"} -->
## Microsoft Defenderにおける新しい脅威インテリジェンス体験への移行 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/threat-intelligence-transition
- Summary: Microsoft Defenderの脅威インテリジェンス体験で何が変わったのか、ナビゲーション、検索、フィルター、脅威インテリジェンスの種類、関係性などを学びましょう。

Microsoft Defenderポータルの新しい脅威インテリジェンス体験は、脅威インテリジェンスの機能を**概要と** **インテルエクスプローラー**の2つの主要なページに統合します。

もし以前DefenderポータルでThreat Analytics、Intel Management、またはその他のMicrosoftの脅威インテリジェンス体験を使っていたなら、この記事を使って新しい体験で導入された変更点を理解してください。

本記事で特に記載されていない限り、既存の脅威インテリジェンス能力は変更されていません。

### 航行の変更

Microsoft Defenderポータルの**脅威インテリジェン**スを利用して、以下にアクセスできます:

- **概要** - 組織に最も関連性の高い脅威をレビューし、最新の脅威、高影響の脅威、最も曝露性の高い脅威、脅威記事、そしてThreat Intelligence Briefing Agentのエグゼクティブサマリーを含みます。
- **Intel Explorer** - サポートされる脅威インテリジェンスの種類を横断して、検索、フィルタリング、調査を行います。

### 検索とフィルタリングの変更

Intel Explorerは、サポートされている脅威インテリジェンスタイプ間でキーワードベースの検索を提供します。

ターゲットとなる業界、ターゲット地域、情報源などのフィルターを使って結果を絞り込みましょう。 また、テーブル固有のフィルターを使って、選択した脅威インテリジェンスタイプのサポート属性をフィルタリングすることもできます。

### 脅威インテリジェンスの種類の変更

一部の脅威分析プロファイルタイプは、新しい脅威インテリジェンス体験で異なる名称を使用しています。

| 以前の脅威分析タイプ | 脅威インテリジェンスの種類 |
| --- | --- |
| 手法 | 攻撃パターン |
| 俳優 | 脅威アクター |
| Activity | キャンペーン |
| ツール | ツール |
| 脆弱性 | 脆弱性 |
| OSINT | レポート |
| 中核的な脅威 | レポート |

指標とアイデンティティは引き続き **「インジケーター** と **アイデンティティ**」として登場します。

### 関係の変化

関係情報は別の「 **関係」** タブからエンティティ詳細体験に移されました。 関係は別タブではなく、事業体詳細内から直接閲覧できるようになりました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/top-scoring-industry-tests"} -->
## 業界テストの上位スコアリング - Microsoft Defender - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/top-scoring-industry-tests
- Summary: Microsoft Defenderの最新のスコアと分析を表示します。 個別の試験 (AV-TEST、AV Comparatives、 SE Labs、MITRE ATT&CK) で高いスコアを一貫して達成しています。 最新のスコアと分析をご覧ください。

[Microsoft Defender XDR](https://www.microsoft.com/security/business/threat-protection/integrated-threat-protection)テクノロジは、独立したテストで一貫して高いスコアを達成し、エンタープライズ脅威保護機能の強さを実証します。 Microsoft は、これらのテスト スコアについて透明性を保つことを目指しています。 このページでは、結果の概要を示し、分析を提供します。

### Microsoft Defender

[Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)は、侵害前と侵害後の統合されたエンタープライズ防御スイートです。 エンドポイント、ID、メール、およびアプリケーション全体での検出、防止、調査、応答をネイティブに調整し、高度な攻撃に対する統合された保護を提供します。

Microsoft Defender は、[Microsoft Defender for Endpoint](https://www.microsoft.com/microsoft-365/windows/microsoft-defender-atp)、[Microsoft Defender for Office 365](https://www.microsoft.com/microsoft-365/exchange/advance-threat-protection)、[Microsoft Defender for Identity](https://azure.microsoft.com/features/azure-advanced-threat-protection/)、[Microsoft Entra ID 保護](https://learn.microsoft.com/ja-jp/azure/active-directory/identity-protection/overview-identity-protection)、および [Microsoft Defender for Cloud Apps](https://www.microsoft.com/microsoft-365/enterprise-mobility-security/cloud-app-security) の機能を 1 つのソリューションに統合します。

#### MITRE: 実際の検出、対応、および高度な攻撃から保護する方法を示しました

MITRE のテストアプローチの中心は、現実世界の攻撃をエミュレートして、ソリューションが十分に機能して、攻撃を検出し対応できるかどうかを理解することです。 テストがエンドポイントの検出と応答に重点を置いているのに対して、MITRE のシミュレートした APT29 攻撃は複数の攻撃ドメインにまたがり、単なるエンドポイント保護だけではなく、防御者の強化が行える機会を提供します。 Microsoft Microsoft Defenderを使用して、エンドポイントを超えて可視性を拡張します。

- Microsoft Defender XDR の ATT&CK ベースの評価 - 2022 年 4 月: [Microsoft Defender XDR は、2022 年の MITRE Engenuity ATT&CK® 評価で業界最高水準の防御力を実証](Microsoft セキュリティ ブログ: Microsoft Defender XDR は、2022 年の MITRE Engenuity ATT&CK® 評価で業界最高水準の防御力を実証)
- ATT&CK に基づく Microsoft Defender XDR の評価 - 2021 年 4 月: [この評価により、Microsoft Defender for Endpoint が複数のプラットフォームにわたって高度な攻撃を阻止することが実証されました](https://www.microsoft.com/security/blog/2021/04/21/)

Microsoft Defender XDR は、攻撃チェーンの各段階にわたってほぼ100%をカバーしました。 攻撃者のアクティビティに対して、先進的で実用的な可視性を提供しました。 可視性によって、特定の構成変更に依存していたセキュリティ運用センターおよびベンダー ソリューションの手動作業が大幅に削減されます。 Microsoft Defender XDRも可視性のギャップが最も少なく、攻撃者が検出されずに操作する能力が低下しました。

### 次世代の保護

[Windows のMicrosoft Defenderウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)は、一貫して独立したテストで高いパフォーマンスを発揮し、ウイルス対策市場で最も優れた選択肢である方法を示します。 これらのテストでは、ウイルス対策の結果のみが提供され、追加のセキュリティ保護のテストは行われないことに注意してください。

Microsoft Defender ウイルス対策は、現時点で最新の最も高度な脅威に対処する [Microsoft Defender for Endpoint Windows セキュリティ スタック](https://www.youtube.com/watch?v=Xy3MOxkX_o4)の[次世代保護機能](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/microsoft-defender-advanced-threat-protection)です。 場合によっては、サイバー攻撃は[キャンペーンが開始してから数ミリ秒後](https://cloudblogs.microsoft.com/microsoftsecure/2018/03/07/behavior-monitoring-combined-with-machine-learning-spoils-a-massive-dofoil-coin-mining-campaign)に停止するため、ユーザーは保護されていることに気付いていないことさえあります。 これは、Microsoft Defender Antivirus と他の Defender for Endpointの [エンドポイント保護プラットフォーム (EPP)](https://www.microsoft.com/security/blog/2019/08/23/gartner-names-microsoft-a-leader-in-2019-endpoint-protection-platforms-magic-quadrant/) 機能が、マルウェアを検出すると即座に停止するからです。 彼らは [機械学習](https://cloudblogs.microsoft.com/microsoftsecure/2018/06/07/machine-learning-vs-social-engineering)、[人工知能](https://cloudblogs.microsoft.com/microsoftsecure/2018/02/14/how-artificial-intelligence-stopped-an-emotet-outbreak)、行動分析、その他の高度なテクノロジを使用します。

#### AV-TEST: 最新テストでの保護スコア 6.0/6.0

AV テスト製品のレビューと認定レポートは、3 つのカテゴリ (保護、パフォーマンス、ユーザビリティ) でテストされます。 次のスコアは、実際のテストと AV テスト参照セット ("流行しているマルウェア" と呼ばれます) の 2 つのスコアのある保護カテゴリを対象としています。

- 2022 AV-TEST賞 – テスト済みITセキュリティ部門: [個人ユーザー向け最優秀高度保護および最優秀高度保護](https://www.av-test.org/en/news/av-test-award-2022-for-microsoft/)
- 2021 年 11 月から 12 月 AV-TEST ビジネス ユーザー テスト: [保護スコア 6.0/6.0](https://www.av-test.org/en/antivirus/business-windows-client/windows-10/december-2021/microsoft-defender-antivirus-4.18-212622/)^**最新**^

    Microsoft Defender ウイルス対策は、11 月と 12 月に 100% の完璧な保護スコア 6.0/6.0 を達成しました。 18,870 個のマルウェア サンプルが使用されました。
- 2021 年 9 月から 10 月の AV-TEST ビジネス ユーザー テスト: [保護スコア 6.0/6.0](https://www.av-test.org/en/antivirus/business-windows-client/windows-10/october-2021/microsoft-defender-antivirus-4.18-212518/)
- 2021 年 7 月から 8 月の AV-TEST ビジネス ユーザー テスト: [保護スコア 6.0/6.0](https://www.av-test.org/en/antivirus/business-windows-client/windows-10/august-2021/microsoft-defender-antivirus-4.18-212419/)
- 2021 年 5 月から 6 月の AV-TEST ビジネス ユーザー テスト: [保護スコア 6.0/6.0](https://www.av-test.org/en/antivirus/business-windows-client/windows-10/june-2021/microsoft-defender-antivirus-4.18-212318/)
- 2021 年 3 月から 4 月の AV-TEST ビジネス ユーザー テスト: [保護スコア 6.0/6.0](https://www.av-test.org/en/antivirus/business-windows-client/windows-10/april-2021/microsoft-defender-antivirus-4.18-212216/)
- 2021 年 1 月から 2 月 AV-TEST Business ユーザー テスト: [保護スコア 6.0/6.0](https://www.av-test.org/en/antivirus/business-windows-client/windows-10/february-2021/microsoft-defender-antivirus-4.18-212117/)

#### AV 比較: 最新のテストでの 99.8% の保護率

ビジネス セキュリティ テストは、次の 3 つの主要な部分で構成されています。オンライン マルウェア攻撃を模倣した実際の保護テスト、マルウェアがインターネットの外側 (USB など) からシステムに侵入するマルウェア保護テスト、およびシステムのパフォーマンスへの影響を確認するパフォーマンス テスト。

- ビジネス セキュリティ テスト 2021 (8 月から 11 月): [Real-World Protection Rate 99.8%](https://www.av-comparatives.org/tests/business-security-test-2021-august-november/)^**Latest**^

    Windows Defender ウイルス対策は、過去 1 年間の実際の保護率が一貫して高く、最新のテストで 99.8% を達成しています。
- ビジネスセキュリティテスト 2021（3月～6月）: [実環境における保護率 99.7%](https://www.av-comparatives.org/tests/business-security-test-2021-march-june/)
- Business Security Test 2020 (8 月から 11 月): [実世界保護率 99.8%](https://www.av-comparatives.org/tests/business-security-test-2020-august-november/)
- ビジネス セキュリティ テスト 2020 (3 月から 6 月): [Real-World 保護率 99.7%](https://www.av-comparatives.org/tests/business-security-test-2020-march-june/)

#### SE ラボ: 最新のテストで AAA 受賞

SE ラボでは、製品やサービスで使用されている攻撃を検出し、攻撃から保護する、さまざまなソリューションをテストします。 エンドポイント ソフトウェア、ネットワーク アプライアンス、クラウド サービスが含まれています。

- 2023年ベストEmailセキュリティサービス:[AAA賞](https://www.microsoft.com/en-us/security/blog/2023/02/21/microsoft-defender-for-office-365-named-best-email-security-service-of-2023-by-se-labs/)
- 年次報告書 2020 - 2021: [AAA賞](https://selabs.uk/wp-content/uploads/2021/11/annual-report-2021.pdf)^**最新**^
- エンタープライズ エンドポイントの保護: 2021 年 10 月～ 12 月: [AAA 賞](https://selabs.uk/wp-content/uploads/2021/12/oct-dec-2021-enterprise.pdf)
- エンタープライズ拡張セキュリティ (EDR): Kaspersky: 2021 年 8 月～ 9 月: [AAA 賞](https://selabs.uk/wp-content/uploads/2021/12/AS-EDR-Kaspersky-EDR-2021-1.pdf)
- Enterprise Advanced Security (EDR): CrowdStrike: 2021年8月～9月: [AAA賞](https://selabs.uk/wp-content/uploads/2021/12/AS-EDR-Crowdstrike-Falcon-2021-1.pdf)
- 違反対応 (NDR 検出): VMware NSX ネットワーク検知と応答: 2021 年 8 月: [AAA 賞](https://selabs.uk/wp-content/uploads/2021/10/NDR-VMware-NSX-detection-2021-1.pdf)
- エンタープライズ エンドポイントの保護: 2021 年 7 月～ 9 月: [AAA 賞](https://selabs.uk/wp-content/uploads/2021/11/july-sept-2021-enterprise.pdf)
- 違反対応 (保護): BlackBerry の保護と光学: 2021 年 7 月: [AAA 賞](https://selabs.uk/wp-content/uploads/2021/07/BRT-BlackBerry-Protect-protection-2021-1.pdf)
- エンタープライズ エンドポイントの保護: 2021 年 4 月～ 6 月[AAA 賞](https://selabs.uk/wp-content/uploads/2021/07/apr-jun-2021-enterprise-1.pdf)
- エンタープライズ エンドポイント保護: 2021 年 1 月から 3 月: [AAA アワード](https://selabs.uk/wp-content/uploads/2021/04/jan-mar-2021-enterprise.pdf)^**pdf**^

### エンドポイントの検出および応答

Microsoft Defender for Endpoint の [エンドポイント検出および対応](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/overview-endpoint-detection-response)機能により、高度な攻撃をほぼリアルタイムで検出して対策が可能になりました。 セキュリティ アナリストは、効率的にアラートの優先順位を設定し、違反の全容を可視化して、脅威に対処する対応策を講じることができます。

Microsoft Defender for Endpointの EDR およびエンドポイント保護機能は、業界のテストや出版物から良好な結果を受け取っています。 [SC ラボでは、2020 年 6 月にエンドポイント セキュリティ ツールを評価して、](https://www.scmagazine.com/home/reviews/sc-product-reviews-endpoint-security/) Microsoft Defender for Endpointに対して [星 5 つのうち 5](https://www.scmagazine.com/review/microsoft-defender-advanced-threat-protection/)を与えました。 Microsoft Defender for Endpoint は、セキュリティ機能をフル セットで使用して最新の脅威環境から組織を保護する Microsoft Defender for Endpoint の能力を高く讃えました。 SC ラボでは、エンドポイント セキュリティ ソリューションは包括的で統合されたソリューションであると認識しました。 また、攻撃チェーンがソリューションで完全にカバーされるので、エンドポイント保護とエンドポイント検出と応答機能の統合についても高く評価しました。

### テストはどの程度、実際の保護を表していますか?

独立したセキュリティ業界テストは、公平な方法で最高のウイルス対策およびセキュリティ製品を評価することを目的としています。 ただし、このトピックで強調されている評価のテスト内容を越える広範囲にわたる脅威が存在することをMicrosoft では認識しています。 たとえば、Microsoft のセキュリティ製品では、平均的な 1 か月間で 1 億件以上の新しい脅威を特定しています。 独立したテスターがそれらの脅威の 1% を取得してテストできる場合でも、20 または 30 の製品で 100 万件のテストを行うことになります。 つまり、マルウェア状勢の広大さにより、実際の脅威に対する保護の品質を評価することは非常に困難であるということです。

Microsoft Defender for Endpoint 内の機能は、業界のウイルス対策のテストに組み込まれていない [さらなる保護の層](https://cloudblogs.microsoft.com/microsoftsecure/2017/12/11/detonating-a-bad-rabbit-windows-defender-antivirus-and-layered-machine-learning-defenses)を提供し、最新かつ最も高度な脅威の一部に対処しています。 Defender for Endpoint. の残りの部分から AV を分離すると、 Microsoft のセキュリティ スタックが現実世界で動作する方法に関する部分的なイメージが作成されます。 たとえば、攻撃表面の縮小とエンドポイントの検出および応答機能を使用すると、マルウェアが最初からデバイスに移動するのを防ぐことができます。 Microsoft のセキュリティ スイートが現実世界のお客様をいかに効果的に保護しているかということを示しています。

[90 日間無料試用版](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/microsoft-defender-advanced-threat-protection)に登録するか、[既存のテナントでプレビュー機能を有効にする](https://www.microsoft.com/microsoft-365/windows/microsoft-defender-atp)ことにより、[Microsoft Defender for Endpoint に関する理解を深め](https://learn.microsoft.com/ja-jp/defender-xdr/preview)、ご自分のネットワークで評価してください。

[Microsoft Defender XDRの詳細を確認](https://www.microsoft.com/security/business/threat-protection/integrated-threat-protection)するか、[サービスの使用を開始します](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-enable)。

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/troubleshoot"} -->
## Microsoft Defender XDR サービスに関する問題のトラブルシューティング - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/troubleshoot
- Summary: ライセンス、アラート、ファイルの送信、ServiceNow 統合など、既知のMicrosoft Defender XDR サービスの問題の解決策と回避策を見つけます。

Microsoft Defender XDR サービスを使用すると、問題が発生する可能性があります。 次のセクションでは、解決策と回避策について説明します。 始める前に、あなたの環境がその [前提](https://learn.microsoft.com/ja-jp/defender-xdr/prerequisites)条件を満たしているかを確認してください。 ここで解決されていない問題に遭遇した場合は、[Microsoft サポートに連絡](https://support.microsoft.com/contactus)してください。

### Microsoft Defenderコンテンツが表示されない

ポータルのインシデント、アクション センター、ハンティングなどの機能がナビゲーション ウィンドウに表示されない場合は、テナントに適切なライセンスがあることを確認します。

詳細については、「 [Microsoft Defender XDR の前提条件](https://learn.microsoft.com/ja-jp/defender-xdr/prerequisites)」を参照してください。

### Microsoft Defender for Identity アラートが Microsoft Defender のインシデントに表示されない

Microsoft Defender for Identity をデプロイしたものの、そのアラートが Microsoft Defender のインシデントに表示されない場合は、Microsoft Defender for Cloud Apps と Microsoft Defender for Identity の統合が有効になっていることを確認してください。

詳細については、「[Microsoft Defender for Identity統合](https://learn.microsoft.com/ja-jp/cloud-app-security/mdi-integration)」を参照してください。

### 正当なファイル/URL が悪意のあるものとして検出されている

誤検知とは、悪意のあるファイルまたは URL として検出されるが、脅威ではないファイルまたは URL です。 インジケーターを作成し、除外を定義して、特定のファイル/URL のブロックを解除および許可できます。 [Defender for Endpoint での偽陽性/負のアドレスに関する](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-false-positives-negatives)ページを参照してください。

### Microsoft Defender ポータルでServiceNowチケットを使用できなくなりました

ServiceNow コネクタは、Microsoft Defender ポータルに表示されなくなりました。 ServiceNow Microsoft Defender XDRに接続するには、代わりにMicrosoft Graph Security APIを使用します。 詳細については、[Microsoft Graph Security APIを使用したセキュリティ ソリューションの統合に関するページを参照してください](https://learn.microsoft.com/ja-jp/graph/security-integration)。

ServiceNow コネクタは、プレビューとしてポータルで提供されました。 Microsoft Defender XDRインシデントから ServiceNow インシデントを作成できます。

### ファイルを送信できない

場合によっては、分析のために [Microsoft セキュリティ インテリジェンス Web サイト](https://www.microsoft.com/wdsi) に感染する可能性のあるファイルを送信しようとすると、管理者ブロックによって提出の問題が発生する可能性があります。 次のプロセスは、この問題を解決する方法を示しています。

#### 設定の確認

Azure [Enterpriseアプリケーションでユーザー同意設定](https://portal.azure.com/#view/Microsoft_AAD_IAM/ConsentPoliciesMenuBlade/%7E/UserSettings)を開きます。 [ **同意とアクセス許可**&gt;**ユーザーの同意設定**] で、[ **アプリケーションのユーザーの同意**] で選択されているオプションを確認します。

- **[ユーザーの同意を許可しない**] が選択されている場合は、顧客テナントのMicrosoft Entra管理者が組織に同意する必要があります。 Microsoft Entra IDの構成によっては、ユーザーが同じダイアログ ボックスから要求を送信できる場合があります。 管理者の同意を求めるオプションがない場合は、ユーザーがMicrosoft Entra管理者に追加する権限をリクエストする必要があります。詳細については、「必要なエンタープライズアプリケーション権限の実装」をご覧ください。
- **［選択したアクセス許可について、確認済みの発行元のアプリに対するユーザーの同意を許可する］** または **［Microsoft に同意設定の管理を許可する］** が選択されている場合は、Windows Defender Security Intelligence エンタープライズ アプリケーションでサインイン用に有効になっていることを確認してください。 この設定は、**ユーザーの同意設定**ではなく、アプリの **[プロパティ]** ページにあります。

    - 確認するには、[Azure ポータル](https://portal.azure.com/)で、**Microsoft Entra ID**&gt;**Manage**&gt;**Enterprise アプリケーション**&gt;**すべてのアプリケーション**に移動し、**セキュリティ インテリジェンスWindows Defender**検索して開きます。 **管理** で、**プロパティ** を開きます。 **[ユーザーがサインインできるように有効]** が [**はい**] に設定されていることを確認します。 **[いいえ**] に設定されている場合は、Microsoft Entra管理者に有効にするよう要求します。

#### 必要なエンタープライズ アプリケーションのアクセス許可を実装する

このプロセスには、テナント内のアプリケーション管理者以上が必要です。

1. [Azure portal](https://portal.azure.com/) にサインインする
2. **Microsoft Entra ID**&gt;**管理**&gt;**エンタープライズ アプリケーション**&gt;**すべてのアプリケーション** に移動します。
3. **Windows Defenderセキュリティ インテリジェンス**を検索して選択します。
4. ナビゲーション メニューの [ **セキュリティ**&gt;**Permissions**] に移動します。
5. [ **組織 &lt;管理者の同意を付与する&gt;**を選択し、確認します。 これを行うことができる場合は、次の図に示すように、このアプリケーションに必要な API アクセス許可を確認してください。 テナントの同意を提供します。

    [Image: Windows Defender セキュリティ インテリジェンスの API アクセス許可を示す管理者の同意ダイアログのスクリーンショット。]
6. 管理者が手動で同意を提供しようとしたら、ユーザー リクエストによるエンタープライズアプリケーション権限の承認 か、管理者として 認証して管理者の同意 を提供する回避策を試してみてください。

##### オプション 1: ユーザー要求でエンタープライズ アプリケーションのアクセス許可を承認する

Microsoft Entra管理者は、ユーザーがアプリに対して管理者の同意を要求できるようにする必要があります。

1. [Azure portal](https://portal.azure.com) にサインインする
2. **Microsoft Entra ID**&gt;**エンタープライズ アプリケーション**&gt;**セキュリティ**&gt;**同意とアクセス許可**&gt;**管理者の同意設定**に移動します。
3. [ **管理者の同意要求**] で、 **ユーザーが同意できないアプリに対して管理者の同意を要求できることを** 確認します。これは **[はい**] に設定されています。

**エンタープライズ アプリケーション**にリダイレクトされ&gt;**ユーザー設定**に移動したメッセージが表示されたら、[**同意とアクセス許可**] を開き、[**管理者の同意設定**] を選択します。

詳細については、「[管理者の同意ワークフローを構成する](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-admin-consent-workflow)」を参照してください。

この設定が確認されると、ユーザーは [Microsoft セキュリティ インテリジェンス](https://www.microsoft.com/wdsi/filesubmission)でエンタープライズ顧客のサインインを行い、正当な理由を含む管理者の同意を求める要求を送信できます。

[Image: エンタープライズ サインイン中の承認要求ダイアログのスクリーンショット。]

管理者は、アプリケーションのアクセス許可に対する[Azure 管理者の同意要求](https://portal.azure.com/#blade/Microsoft_AAD_IAM/StartboardApplicationsMenuBlade/AccessRequests/menuId/)を確認して承認できます。

同意を提供すると、テナント内のすべてのユーザーがアプリケーションを使用できるようになります。

##### オプション 2: 管理者としてアプリケーションを認証して管理者の同意を提供する

このプロセスでは、グローバル管理者が [Microsoft セキュリティ インテリジェンス](https://www.microsoft.com/wdsi/filesubmission)で Enterprise 顧客サインイン フローを通過する必要があります。

[Image: 組織の同意の [Microsoftアクセス許可要求] ダイアログのスクリーンショット。]

次に、管理者がアクセス許可を確認し、必ず **組織を代表して同意する** を選択してから、**承諾** を選択します。

テナント内のすべてのユーザーがこのアプリケーションを使用できるようになりました。

##### オプション3:アプリの権限を削除して再追加する

オプション1:ユーザーリクエストによるエンタープライズアプリケーション権限の承認も、オプション2:管理者として認証してアプリケーションを認証して管理者の同意を与えることも問題を解決しない場合は、(管理者として)以下の手順を試してみてください。

Warnung

既存のアプリケーション設定を削除すると、残りのステップを完了し再コンセントするまで、テナント内のすべてのユーザーがファイルを送信できなくなります。 進む前に現在の許可を確認してください。

1. アプリケーションの以前の構成を削除します。 [Azureポータルのエンタープライズアプリケーションページ](https://portal.azure.com/#view/Microsoft_AAD_IAM/StartboardApplicationsMenuBlade/%7E/AppAppsPreview)にアクセスしてください。
2. **Windows Defenderセキュリティ インテリジェンス**を検索して選択します。
3. ナビゲーション メニューで、[ **管理**&gt;**Properties**] に移動します。
4. [ **削除**] を選択します。

    [Image: [削除] オプションが表示された [エンタープライズ アプリケーションのプロパティ] ページのスクリーンショット。]
5. [Microsoft Entra IDプロパティページ](https://portal.azure.com/#blade/Microsoft_AAD_IAM/ActiveDirectoryMenuBlade/Properties)から`TenantID`をキャプチャしてください。
6. `{tenant-id}`を、以下の URL でこのアプリケーションに同意を与える必要がある特定のテナントに置き換えます。 ブラウザーに次の URL をコピーします。 `https://login.microsoftonline.com/{tenant-id}/v2.0/adminconsent?client_id=f0cf43e5-8a9b-451c-b2d5-7285c785684d&state=12345&redirect_uri=https%3a%2f%2fwww.microsoft.com%2fwdsi%2ffilesubmission&scope=openid+profile+email+offline_access`

    URLにはすでに必要な `client_id`、 `state`、 `redirect_uri`、 `scope` パラメータが含まれています。

    [Image: 組織に対して要求されたアクセス許可ダイアログのスクリーンショット。]
7. アプリケーションに必要なアクセス許可を確認し、[ **同意**する] を選択します。
8. Azure portalでアクセス許可が適用されていることを確認[します](https://portal.azure.com/#blade/Microsoft_AAD_IAM/ManagedAppMenuBlade/Permissions/appId/f0cf43e5-8a9b-451c-b2d5-7285c785684d/objectId/ce60a464-5fca-4819-8423-bcb46796b051)。

    [Image: 付与されたアクセス許可を確認するアクセス許可ページのスクリーンショット。]
9. 管理者以外のアカウントを持つエンタープライズ ユーザーとして [Microsoft セキュリティ インテリジェンス](https://www.microsoft.com/wdsi/filesubmission) にサインインして、アクセス権があるかどうかを確認します。

これらのトラブルシューティング手順に従った後に警告が解決されない場合は、Microsoft サポートに問い合わせてください。

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/understand-graph-icons"} -->
## Microsoft Defenderのグラフ アイコンと視覚化 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/understand-graph-icons
- Summary: Microsoft Defenderで攻撃パス、ブラスト半径、エンティティリレーションシップを視覚化するときにグラフ ノードとエッジで使用されるさまざまなアイコンについて説明します

Microsoft Defender対話型グラフを使用して、環境内のエンティティ間の攻撃パス、[爆発半径](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents#view-blast-radius-graphs)、リレーションシップを視覚化します。 これらの視覚化は、脅威または攻撃の可能性を鳥瞰的に把握し、あなたとセキュリティ運用 (SOC) チームが迅速に調査および [捜索](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-graph) できるようにします。

Defender ポータルで生成されたグラフは、 ノード と エッジで構成されます。 この記事では、これらの要素をグラフ化するために一般的に使用されるアイコンを列挙して定義します。

### ノード

**ノード**は、環境内のエンティティ (デバイス、ユーザー アカウント、IP アドレスなど) に関連します。 Defender ポータル グラフは、通常、ノードを次のいずれかの円形アイコンとして表します。

| **Icon** | **ノードの種類** | **エンティティ型の例** |
| --- | --- | --- |
| [Image: [全般] ノード アイコン。] | 全般 | アプリ サービス プラン |
| [Image: コンピューティング ノード アイコン。] | Compute | デバイス、仮想マシン、Microsoft Azure Logic App |
| [Image: ネットワーク ノード アイコン。] | ネットワーク | インターフェイス、パブリック IP アドレス、ネットワーク セキュリティ グループ |
| [Image: データ ノード アイコン。] | データ | SQL データ ストア、Azure Monitor Log Analytics ワークスペース、ストレージ アカウント、Azure Event Hubs |
| [Image: コンテナー ノード アイコン。] | Containers | Kubernetes クラスター |
| [Image: キー ノード アイコン。] | キー & シークレット | Key Vault |
| [Image: DevOps ノード アイコン。] | DevOps | Azure DevOps リポジトリ |
| [Image: API ノード アイコン。] | API | クラウド アプリケーション |
| [Image: ID ノード アイコン。] | アイデンティティ & アクセス | ユーザー アカウント、Microsoft Entra ID サービス プリンシパル |
| [Image: IoT ノード アイコン。] | IoT |  |
| [Image: 証明書ノード アイコン。] | 証明 書 |  |
| [Image: IP ノード アイコン。] | IP アドレス |  |
| [Image: サブスクリプション ノード アイコン。] | サブスクリプション |  |

ノードを選択すると、選択したエンティティの詳細 (エンティティ名、型、最終更新日、検出ソースなど) が表示されるサイド パネルが開きます。 このパネルには、選択したノードとグラフ内の他のノードとの関係に応じて、攻撃パスやブラスト半径などの追加情報が表示される場合もあります。

[Image: ノードの詳細を含むハンティング グラフのサイド パネルのスクリーンショット。]

エンティティと は、数値インジケーターを持つ **グループ化されたノード**として表示される場合もあります (たとえば、ユーザー アカウントの合計数を示します)。 グループ化されたノード内のすべてのノードを展開して表示するには、 **グループ解除** トグルを使用します。

ノードの周囲には、次のいずれかのインジケーターが含まれている場合もあります。

- **重要な資産** - エンティティが、Microsoft セキュリティ露出管理の[重要な資産管理](https://learn.microsoft.com/ja-jp/security-exposure-management/critical-asset-management)で識別される、ビジネスクリティカルまたは貴重なとして分類されることを示します。 このインジケーターは、ゴールデン クラウン [Image: の [重要な資産] アイコン]として表示されます。. 重要な資産を表すノードには、それらを囲むゴールデン ハローもあります。
- **脆弱性** - エンティティで少なくとも 1 つの脆弱性が検出されたことを示します。 このインジケーターは、赤いバグ [Image: の脆弱性アイコン]として表示されます。
- **接続された資産を探索する** - ノードが最初の結果を超えてハンティング グラフをさらに拡張できることを示します。 グラフを展開すると、選択したエンティティが他のエンティティと持つ他のリレーションシップを調べることができます。 このインジケーターは、青いプラス記号 [ [Image: 接続済み資産の探索] アイコン]として表示されます。
- **検出ソース** - エンティティのデータ ソースを示します。 このインジケーターは、エンティティを青で保護する Defender 製品のアイコンとして表示されます (たとえば、[Image: Defender for Endpoint アイコン。]Microsoft Defender for Endpointの場合は [Image: Defender for Cloud アイコン]、クラウドの場合 Microsoft Defenderは Defender for Cloud アイコンなど)。

    ヒント

    グラフの**レイヤー**で**検出ソース**スイッチを切り替えると、このインジケーターの表示と非表示を切り替えることができます。

### エッジ

**エッジ**は、2 つのノード間のリレーションシップまたは接続プロパティを示します。 Defender ポータル グラフには、次のアイコンが表示される線または方向矢印としてエッジが示されています。

| **Icon** | **エッジの種類** |
| --- | --- |
| [Image: エッジ アイコンを含む。] | 含む |
| [Image: ルート エッジ アイコン。] | トラフィックのルーティング先 |
| [Image: アクセス許可エッジ アイコン。] | アクセス許可を持つ/ロールを持つ対象 |
| [Image: 認証エッジ アイコン。] | ～として認証できる / ～への認証ができる |
| [Image: エッジ アイコンをプッシュします。] | プッシュ |
| [Image: エッジ アイコンを維持します。] | 維持 |
| [Image: アプリケーション エッジ アイコン。] | アプリケーション |
| [Image: エッジの移動アイコン。] | 他へのデータの移動 |
| [Image: 公開されたエッジ アイコン。] | インターネットに公開 |
| [Image: ログイン エッジ アイコン。] | 対話型ログオンが可能 / ネットワーク経由でのログオンが可能 / リモート対話型ログオンが可能 |
| [Image: [実行エッジ] アイコン。] | 対象の上で実行される |
| [Image: エッジ アイコンを用意します。] | 規定 |
| [Image: エッジを識別するアイコン。] | の所有者として識別される |
| [Image: メンバー エッジ アイコン。] | [所属するグループ] |
| [Image: 実行中のエッジ アイコン。] | 実行中 |
| [Image: 汎用エッジ アイコン。] | ジェネリック/影響 |
| [Image: エッジ アイコンを作成します。] | 作成元 / 作成に使用したもの |

エッジを選択すると、接続プロパティの詳細を提供するサイド パネルが開きます。 2 つのノードに複数のリレーションシップがある場合は、アイコンの代わりにエッジに数値が表示されます。 これらのノードの関係の詳細については、番号の上にマウス ポインターを合わせるか、サイド パネルを開きます。

[Image: エッジの詳細を含むハンティング グラフのサイド パネルのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/usgov"} -->
## 米国政府向けのMicrosoft Defender XDR - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/usgov
- Summary: 使用可能な米国政府の要件と機能のMicrosoft Defender XDRについて説明します

**適用対象:**

- Microsoft Defender XDR

Azure 米国政府機関環境で構築された米国政府のお客様向けのMicrosoft Defenderは、Azure Commercial のMicrosoft Defenderと同じ基盤となるテクノロジを使用します。

このオファリングは、GCC、GCC High、DoD のお客様が利用でき、商用バージョンと同じ予防、検出、調査、修復に基づいています。 ただし、この提供内容で利用できる機能には一部異なる点があります。

注:

Defender for Cloud Apps、エンドポイントのDefender、または商用 ID のDefenderを使用している GCC のお客様は、それらのサービスを GCC バージョンに移行して、Microsoft Defender GCC の対象となる必要があります。

### ライセンスの要件

米国政府機関のお客様向けのMicrosoft Defenderには、次のMicrosoftボリューム ライセンス オファーのいずれかが必要です。

#### デスクトップ ライセンス

| GCC | GCC High | DoD |
| --- | --- | --- |
| MICROSOFT 365 GCC G5 | GCC High 向け Microsoft 365 E5 | Microsoft 365 G5 DOD 向け |
| Microsoft 365 G5 セキュリティ GCC | GCC High 向け Microsoft 365 G5 Security | DOD の G5 セキュリティのMicrosoft 365 |
| G5 GCC のEnterprise Mobility + Security | Enterprise Mobility + Security E5 (GCC High 向け) | Enterprise Mobility + Security E5 (DOD 向け) |
| G5 GCC のOffice 365 | GCC High のOffice 365 E5 | DOD のOffice 365 E5 |
| GCC をMicrosoft Defender for Cloud Appsする | GCC High 向けの Microsoft Defender for Cloud Apps | DOD 向け Microsoft Defender for Cloud Apps |
| Microsoft Defender for Endpoint - GCC | Microsoft Defender for Endpoint (GCC High 向け) | DOD 向け Microsoft Defender for Endpoint |
| Microsoft Defender for Identity - GCC | Microsoft Defender for Identity (GCC High 向け) | DOD 向けの Microsoft Defender for Identity |
| Office 365のMicrosoft Defender (プラン 2) GCC | GCC High 向け Microsoft Defender for Office 365 (プラン 2) | DOD 向け Microsoft Defender for Office 365 (プラン 2) |
| Windows 10 Enterprise E5 GCC | GCC High 向け Windows 10 Enterprise E5 | Windows 10 Enterprise E5 (DoD 向け) |

#### サーバー ライセンス

| GCC | GCC High | DoD |
| --- | --- | --- |
| Microsoft Defender for Endpoint Server GCC | Microsoft Defender for Endpoint Server (GCC High 向け) | Microsoft Defender for Endpoint の米国国防総省向けサーバー版 |
| サーバーのMicrosoft Defender | サーバー向け Microsoft Defender - 政府機関向け | サーバー向け Microsoft Defender - 政府機関向け |

### ポータル URL

米国政府機関のお客様向けのMicrosoft Defender ポータル URL を次に示します。

| お客様の種類 | ポータル URL |
| --- | --- |
| GCC | https://security.microsoft.com |
| GCC High | https://security.microsoft.us |
| DoD | https://security.apps.mil |

注:

GCC の顧客であり、MICROSOFT DEFENDER FOR ENDPOINT商用から GCC に移行する過程にある場合は、https://transition.security.microsoft.comを使用してMicrosoft Defender for Endpoint商用データにアクセスします。

### API

[API ドキュメント](https://learn.microsoft.com/ja-jp/defender-xdr/api-overview)に記載されているパブリック URI の代わりに、次の URI を使用する必要があります。

| エンドポイントの種類 | GCC | GCC HighとDoD |
| --- | --- | --- |
| ログイン | `https://login.microsoftonline.com` | `https://login.microsoftonline.us` |
| Microsoft Defender XDR API | `https://api-gcc.security.microsoft.us` | `https://api-gov.security.microsoft.us` |

### 商用版と同等の機能

米国政府のお客様のMicrosoft Defenderは、商用サービスと完全には同等の機能を備えていません。 私たちの目標は、米国政府機関のお客様にすべての商用機能を提供することですが、まだ利用できない機能がいくつかあります。

既知のギャップは次のとおりです。

| 機能名 | GCC | GCC High | DoD |
| --- | --- | --- | --- |
| Microsoft 脅威エキスパート | [Image: いいえ] エンジニアリング バックログについて | [Image: いいえ] エンジニアリング バックログについて | [Image: いいえ] エンジニアリング バックログについて |
| Microsoft Defender for IoT エンタープライズ IoT セキュリティ | [Image: 不要] | [Image: 不要] | [Image: 不要] |

Event Streaming API テーブルの詳細な一覧については、[Event Streaming API でサポートMicrosoft Defenderストリーミング イベントの種類に関する記事を](https://learn.microsoft.com/ja-jp/defender-xdr/supported-event-types)参照してください。

### 詳細情報

詳細については、個々のワークロードの US Gov ページを参照してください。

- [Microsoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/enterprise-mobility-security/solutions/ems-cloud-app-security-govt-service-description)
- [Microsoft Defender for Identity](https://learn.microsoft.com/ja-jp/enterprise-mobility-security/solutions/ems-mdi-govt-service-description)
- [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/gov)。

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/virus-initiative-criteria"} -->
## Microsoft ウイルス イニシアチブ - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/virus-initiative-criteria
- Summary: Microsoft ウイルス イニシアチブ (MVI) は、ウイルス対策またはマルウェア対策製品を Windows と統合し、テレメトリを Microsoft と共有する組織を支援します。

Microsoft ウイルス イニシアチブ (MVI) は、お客様が安全に保つために信頼しているセキュリティ ソリューションを組織が改善するのに役立ちます。 優れたパフォーマンス、信頼性、互換性を備えたエクスペリエンスの向上をサポートするためのツール、リソース、知識を提供します。

Microsoft は MVI パートナーと協力して、相互のお客様の安全性と回復性をサポートするために、安全な展開プラクティス (SDP) を定義し、従います。 また、Microsoft は MVI パートナーと新しいプラットフォーム機能の開発に取り組み、Windows 11の基本的なセキュリティ機能に基づいて可用性の高いセキュリティ ソリューションを作成します。

### メンバーになる

マルウェア対策テクノロジを開発するorganizationの代表である場合は、メンバーシップを要求できます。 すべての申請者がプログラムに参加できるわけではありません。

MVI プログラムについて考慮するには、organizationが次のすべての要件を満たしている必要があります。

1. 市販のセキュリティ ソリューションは、悪意のあるソフトウェアを検出、防止、修復するリアルタイム保護を提供する必要があります。
2. organizationは、Windows との互換性に対処するエンド カスタマーに対する更新プログラムの開発と配布の両方を担当します。
3. organizationは、業界の会議への参加、業界組織へのメンバーシップ、AV-Comparatives、OPSWAT、Gartner などのレポートのレビューによって示される、肯定的な評判を持つマルウェア対策業界でアクティブである必要があります。
4. お客様の組織は、Microsoft と秘密保持契約を締結する必要があります。
5. 貴組織は、プログラム ライセンス契約に署名する必要があります。
6. お客様の組織は、プログラムに参加しており、かつすべてのプログラム要件を満たしている必要があります。
7. セキュリティ ソリューションは、[信頼された署名を使用](https://learn.microsoft.com/ja-jp/azure/trusted-signing)する必要があるすべてのプログラム要件を満たす必要があります。
8. セキュリティ ソリューションは、独立したテストを通じて、以下に示す組織の少なくとも 1 つによって、過去 12 か月以内に認定されている必要があります。 年単位の認定は維持する必要があります。

| テスト プロバイダー | ラボ テストの種類 | 最小レベル/スコア |
| --- | --- | --- |
| [AV-Comparatives](https://www.av-comparatives.org/testmethod/real-world-protection-tests) | Real-World 保護テストまたはマルウェア保護テスト | 認定/承認/Standard |
| [AVLab サイバーセキュリティファンデーション](https://avlab.pl/en/) | 高度な実環境マルウェアテスト | 優秀 (99.6%) |
| [AV-Test](https://www.av-test.org/en/about-the-institute/certification) | MVIの実環境保護性能テスト、AV-Test | 97%（MVIの実環境保護テスト）/認定済み（AV-Test Home）/承認済み（AV-Test Enterprise） |
| [MRGエフィタス](https://www.mrg-effitas.com/) | 360 評価と認定 | レベル 2 |
| [SEラボ](https://selabs.uk/en/reports/) | エンドポイント セキュリティ (EPS) または Enterprise Advanced Security (EAS) | AAA |
| [SKDラボ](https://www.skdlabs.com/html/english/) | Starcheck マルウェア対策リアルタイム保護とクリーニング | Starcheck認定 |
| [VB 100](https://www.virusbulletin.com/testing/vb100/vb100-methodology/vb100-methodology-ver1-1) | VB100 | 検出率は95% グレードB以上 |
| [ウエストコースト研究所](https://www.westcoastlabs.com/wclvalid) | マルウェア検出とマルウェア修復テクノロジの WCL 検証済み | 製品レーティング A |

### 今すぐ適用する

organizationがこれらの条件を満たし、参加に関心がある場合は、[今すぐメンバーシップを申請](https://forms.office.com/Pages/ResponsePage.aspx?id=v4j5cvGGr0GRqy180BHbRxusDUkejalGp0OAgRTWC7BUQVRYUEVMNlFZUjFaUDY2T1U1UDVVU1NKVi4u)してください。 アプリケーションは毎月レビューされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/whats-new"} -->
## Microsoft Defender XDR の新機能 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/whats-new
- Summary: Microsoft Defender XDR の新しい特徴と機能の一覧

Microsoft Defender XDR の新しい特徴と機能を一覧で示します。

その他の Microsoft Defender セキュリティ製品と Microsoft Sentinel の新機能に関する詳細情報は、以下で参照してください。

- [Microsoft Defender for Office 365 の新機能](https://learn.microsoft.com/ja-jp/defender-office-365/defender-for-office-365-whats-new)
- [Microsoft Defender for Endpointの新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/whats-new-in-microsoft-defender-endpoint)
- [Microsoft Defender for Identityの新機能](https://learn.microsoft.com/ja-jp/defender-for-identity/whats-new)
- [Microsoft Defender for Cloud Apps の新機能](https://learn.microsoft.com/ja-jp/cloud-app-security/release-notes)
- [Microsoft Defender for Cloud の新機能](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/release-notes)
- [Microsoft Sentinelの新機能](https://learn.microsoft.com/ja-jp/azure/sentinel/whats-new)
- [Microsoft Purview の新機能](https://learn.microsoft.com/ja-jp/purview/whats-new)

製品の更新プログラムや重要な通知は、[メッセージ センター](https://admin.microsoft.com/Adminportal/Home#/MessageCenter)で受け取ることもできます。

### 2026 年 12 月

- (プレビュー) **侵害されたアプリケーション ID に対する攻撃の自動中断**: Microsoft Defender XDR は、Microsoft Entra ID で[侵害されたアプリケーションのサービス プリンシパルを無効化](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption#app-compromise)し、エージェント型攻撃フレームワーク (AOF) を使った攻撃を阻止できるようになりました。
- (プレビュー) **AOF攻撃時のサーバー隔離**:自動攻撃中断は通常、エンドユーザーのワークステーションのみを隔離します。 Defenderが侵害にAOFが関与していると判断した場合、攻撃者の進行を阻止するために[サーバーを隔離することも](https://learn.microsoft.com/ja-jp/defender-xdr/configure-attack-disruption#automatic-device-isolation-prerequisites-and-safeguards-preview)可能です。
- (プレビュー)高度なハンティングにおける新しい[SOCHealth](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-sochealth-table)テーブルは、サポートされているMicrosoft Defenderワークロードの健康記録を一箇所にまとめました。 最初にサポートされているワークロードは自動化です。Microsoft Defender 上で実行されるアクションやプレイブック(何が実行されたか、成功したか、なぜ失敗したかなど)が含まれます。 失敗した自動化、承認待ちのアクション、失敗した統合を見つけるのに使えます。 詳細については、[Microsoft Defender ポータルの「SOCHealth監視](https://learn.microsoft.com/ja-jp/defender-xdr/sochealth-overview)」を参照してください。
- (プレビュー)アドバンスハンティングの [DisruptionAndResponseEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-disruptionandresponseevents-table) テーブルは、各自動攻撃中断アクション要求の結果(成功、失敗、またはスキップ)を記録し、アクションをトリガーしたアラートにリンクします。 新しい列には `AlertId` と `FailureReason`が含まれます。

### 2026 年 11 月

- **デバイスインベントリポータルのドメインフィルター**:デバイスインベントリ内のActive Directoryドメインでデバイスをフィルタリングできるようになりました。 これにより、調査やデバイス管理のために特定のドメインに属するデバイスにインベントリを絞り込みやすくなります。 詳細については、「 [デバイスインベントリフィールドおよびフィルター参照](https://learn.microsoft.com/ja-jp/defender-endpoint/device-inventory-field-reference#filters-reference)」を参照してください。
- **高度なハンティングにおけるアイデンティティ アクティビティの可視化の拡大**: アドバンスト ハンティングには、アイデンティティ イベント テーブルに追加のActive Directoryアクティビティが含まれるようになりました。 DRSRおよびGPO更新イベントには `IdentityDirectoryEvents` 、LDAP検索およびLDAPpingイベントには `IdentityQueryEvents` 、KerberosおよびLDAPバインド拡張イベントには `IdentityLogonEvents` を使用します。 詳細については、「 [高度なハンティングスキーマテーブル](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-schema-tables)」を参照してください。
- (プレビュー) **カスタム検出ルールのアラートグループ**化:2026年11月17日以降、同一ルールの関連アラートを単一のインシデントに統合するための時間枠とマッチング基準を設定します。 設定オプションや制限については、「 [アラートグループ化](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules#alert-grouping-preview)」を参照してください。
- (プレビュー)**信頼されたID攻撃からAI資産を保護する**:Microsoft Defender XDRには、信頼されたエージェントを武器化するために使われるID侵害パターンからAI資産を保護するための新たなAI向けセキュリティカバーが追加されました。 このプレビューでは、Microsoft Defender の GitHub Copilot CLI を標的としたデバイスコードフィッシングシナリオの検出と妨害に焦点を当てています。 最適なカバー範囲を得るには、**エンタープライズレベルで** GitHub コネクターを接続してください。 コネクタ設定のガイダンスについては、「[GitHub Enterprise 環境の保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-github)」を参照してください。 詳細については、「 [信頼されたアイデンティティ攻撃からAIエージェントを保護する(プレビュー)](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/protect-ai-agents-from-trusted-identity-attacks)」を参照してください。
- (プレビュー)**新しいナビゲーション**:再編成された Microsoft Defender ポータルナビゲーションは、セキュリティ業務を一つの統合された体験にまとめました。 Microsoft Sentinel のページは、別の Sentinel セクションから、それらが使用されているエリアへと移ります。 移動したアイテムと新たに追加したアイテムは **[新規]** と表示されます。

    表示されるナビゲーションは、使用しているエクスペリエンスによって異なります。 組織で引き続き Microsoft Sentinel ナビゲーションを使用している場合は、既存のパスを引き続き使用してください。 Microsoft Defender で統合セキュリティ運用センター(ISOC)を使用している場合は、主なナビゲーション変更点を一覧にした次の表の新しいパスを使用してください。

    | 以前の場所 | 新しい場所 |
    | --- | --- |
    | **調査および対応 &gt; パートナーカタログ** | **コンテンツ管理 &gt; パートナー カタログ** |
    | **Microsoft Sentinel &gt; 脅威管理&gt;ワークブック** | **ダッシュボードとレポート &gt; ワークブック** |
    | **Microsoft Sentinel &gt; 脅威管理&gt;ハンティング** | **調査と対応 &gt; ハンティング** |
    | **Microsoft Sentinel &gt; 脅威管理&gt;ノートブック** | **ノートブック &gt; 調査と対応** |
    | Microsoft Sentinel 脅威管理 MITRE ATT&CK | **脅威インテリジェンス &gt; MITRE ATT&CK** |
    | **Microsoft Sentinel &gt; コンテンツ管理 &gt; コンテンツハブ** | **コンテンツ管理 &gt; コンテンツハブ** |
    | **Microsoft Sentinel &gt; リポジトリのコンテンツ管理&gt;** | **コンテンツ管理 &gt; リポジトリ** |
    | **Microsoft Sentinel &gt; コンテンツ管理&gt;コミュニティ** | **コンテンツ管理 &gt; コミュニティ** |
    | **Microsoft Sentinel &gt; 構成&gt;の分析** | **調査と対応 &gt; 検出 &gt; 分析** |
    | **Microsoft Sentinel &gt; 構成 &gt; 概要ルール** | **調査および対応 &gt; 概要ルール** |
    | **Microsoft Sentinel &gt; 設定&gt;自動化** | **自動化**（最上位レベル） |

    ポータルの概要については、[Microsoft Defender ポータル内の Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender-portal) を参照してください。
- (プレビュー) **カスタム検出ルールのエンティティマッピング強化**:2026年11月17日以降、各エンティティに最大4つの識別子をマッピングし、同じエンティティタイプを複数追加できます。 既存のエンティティタイプについては、 **影響資産** および **関連証拠**で追加の識別子がサポートされています。 設定手順や新しい識別子については、「 [拡張エンティティマッピング](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules#expanded-entity-mapping)」を参照してください。

### 2026 年 9 月

- (プレビュー)**Microsoft Defenderの統合セキュリティオペレーションセンター(ISOC)**は、XDR、SIEM、脅威インテリジェンス、自動化、AI機能をMicrosoft Defenderポータルに統合します。 2026年9月23日から、アクティブなMicrosoft Sentinel Workspaceを持たない対象Microsoft 365 E5およびE7の顧客が利用可能です。 詳細は[Microsoft DefenderのISOC](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)をご覧ください。
- (GA) **アイデンティティセキュリティダッシュボードおよびカバレッジ&成熟度**:アイデンティティセキュリティダッシュボードは、組織全体のアイデンティティ関連のセキュリティリスクと状況を集中的に把握するビューを提供します。 Coverage & Matureityは、セキュリティチームがオンプレミス、クラウド、SaaS、アイデンティティプロバイダー、パートナー技術において自社のアイデンティティ環境がどれだけ保護されているかを理解し、カバレッジや展開のギャップを特定し、アイデンティティセキュリティの状況を改善するために必要な行動の優先順位をつけるのに役立ちます。 詳細については、「 [カバレッジと満期](https://learn.microsoft.com/ja-jp/defender-xdr/identity-security/coverage-maturity)」をご覧ください。

### 2026 年 7 月

- (プレビュー)**Microsoft Defenderにおける AI エージェントの姿勢リスク**: Microsoft Defenderは、エンドポイント デバイスで検出されたエンタープライズ エージェントやローカル エージェントなど、AI エージェントのポスチャ リスクを評価するようになりました。 リスク レベルは、構成、アクセス、ランタイム アクティビティ、エンドポイントとユーザー コンテキスト、アクティブなアラートなどのアクティブなリスク インジケーターに基づいています。 セキュリティ チームは、体制リスクと推奨事項を使用して、危険なエージェントに優先順位を付け、エージェントのセキュリティ体制を改善できます。 詳細については、[Microsoft Defenderでの AI エージェントの体制リスクに関](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-risk-assessment)する説明を参照してください。
- (GA)[**ドメインの調査]** ページでは、Active Directory ドメインを調査できます。 ドメイン のプロパティ、展開の正常性、ID の概要、サービス アカウントの内訳、機密性の高いエンティティ、アクティブな推奨事項、グループ ポリシー、信頼関係など、Active Directoryドメイン のセキュリティが表示されます。 詳細については、「 [ドメインの調査](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-domain)」を参照してください。
- (プレビュー)**Microsoft Agent 365エージェントの脅威検出**:Microsoft Defenderはエージェント間のやり取り、ツールの使用、実行パターンから、Microsoft Defender XDRのアラートを表出するランタイムシグナルを分析します。 検出は、Microsoft Copilot Studio、Microsoft Foundry、Microsoft 365 Copilot Agent Builder、およびMicrosoft Agent 365 SDKを通じて統合されたエージェントからの観測可能性データを使用します。 アナリストはインシデントや高度なハンティングを通じてアラートを調査できます。 詳細については、「[Microsoft Defender を用いたAIエージェントへの脅威を検出・調査](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-detection-protection)する」をご覧ください。
- (GA)**Microsoft Agent 365ツールサーバーのリアルタイム保護**:Microsoft Defenderはツールの呼び出しや応答をセキュリティポリシーに照らして評価し、Agent 365にオンボーディングされたWork IQ MCPおよび顧客MCPツールとのやり取りを許可またはブロックできます。 詳細については、「[Microsoft Defenderを使ったリアルタイムのAIエージェント保護](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-real-time-protection)」をご覧ください。

### 2026 年 6 月

- [フィッシングトリアージエージェント](https://learn.microsoft.com/ja-jp/defender-xdr/phishing-triage-agent)と[セキュリティアラートトリアージエージェント](https://learn.microsoft.com/ja-jp/defender-xdr/security-alert-triage-agent)は、より限定的な電子メールとコラボレーションコンテンツを使用するようになりました:より広範な電子メール&コラボレーションコンテンツの代わりに**、アラートに関連付けられた電子メール(読み取り)**アクセス許可**:すべての電子メール(読み取り)**アクセス許可。 この最小特権のアクセス許可により、エージェントのアクセスは、アラートに関連付けられている電子メール コンテンツのみに制限され、エージェント構成のセキュリティ体制が向上します。
- (プレビュー)**脅威インテリジェンスを使用したエンティティ エンリッチメント**: IP アドレス、ドメイン、URL、ファイルのエンティティ ページに、脅威インテリジェンスからのエンリッチメント データを調査ワークフローに直接表示Microsoft Threat **Intelligence Insights** タブが含まれるようになりました。 エンリッチメントには、評判スコア、属性付き脅威レポート、インフラストラクチャリレーションシップ、サンドボックス分析が含まれるので、調査中に個別のツールを切り替える必要がなくなります。 詳細については、「 [エンティティ ページで脅威インテリジェンスを表示する](https://learn.microsoft.com/ja-jp/defender-xdr/entity-page-threat-intelligence)」を参照してください。
- (プレビュー)**Identity Security ダッシュボード**には、ソース (Entra ID、SaaS、オンプレミス) ごとに人間の ID を表示**する新しい** Human ID カードが含まれるようになり、人間の ID がどこに住んでいるかを 1 つのビューで確認できるようになりました。 詳細については、「 [Identity Security ダッシュボード」を](https://learn.microsoft.com/ja-jp/defender-for-identity/dashboard)参照してください。
- (プレビュー)[ **カバレッジと成熟度** ] ページで、SaaS ID の **[カバレッジの確認と改善** ] サイド パネルに [ **監視済み** ] 列と **[観察されたアプリケーションのみを表示** ] トグルが含まれるようになりました。 既定では、お使いの環境で検出された SaaS アプリケーションのみがパネルに表示されます。 トグルをオフにすると、ID カバレッジを拡大するためにオンボードできる、サポートされている他の SaaS アプリケーションが表示されます。 詳細については、「 [カバレッジと成熟度](https://learn.microsoft.com/ja-jp/defender-xdr/identity-security/coverage-maturity)」を参照してください。
- (プレビュー)Windows エンドポイントでのローカル AI エージェントの検出: [Defender AI エージェント エクスペリエンス](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/defender-security-for-ai)の一環として、Microsoft Defenderでは、オンボードされた Windows デバイスで実行されているサポートされているローカル AI エージェント (コーディング エージェントと IDE 拡張機能、デスクトップ AI アシスタント、ローカル AI ランタイム、エージェント プラットフォームなど) が自動的に検出されるようになりました。 検出されたエージェントは、AI エージェント インベントリ、露出マップ、高度なハンティングに資産として表示され、セキュリティ チームは、organization全体のローカル AI エージェントの使用状況を可視化できます。 詳細については、「 [ローカル AI エージェントの検出](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents)」を参照してください。
- (プレビュー)Windows エンドポイントでのローカル AI エージェントランタイム保護: [Defender AI エージェント エクスペリエンス](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/defender-security-for-ai)の一環として、Windows エンドポイントでサポートされているローカル AI エージェントのランタイム保護がパブリック プレビューで利用できるようになりました。 Microsoft Defenderは、エージェント ループ (ユーザー プロンプト、ツール呼び出し、ツール応答) を検査し、実行前に危険なアクティビティをブロックできるため、デバイス レベルでプロンプトの挿入と安全でないエージェントアクションを停止できます。 ブロックされたイベントと監査されたイベントは、インシデントの相関関係と調査ワークフローをサポートするために、Microsoft Defenderにアラートとして表示されます。 詳細については、「[Microsoft Defender for Endpointを使用した AI エージェントランタイム保護の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-ai-agent-runtime-protection)」を参照してください。
- (GA)次の高度なハンティング スキーマ テーブルが一般公開されました。
    - [DisruptionAndResponseEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-disruptionandresponseevents-table) テーブルには、Microsoft Defender XDRの自動攻撃中断イベントに関する情報が含まれています。
    - [`CloudAuditEvents`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-cloudauditevents-table) テーブルには、organizationの Microsoft Defender for Cloud によって保護されているさまざまなクラウド プラットフォームのクラウド監査イベントに関する情報が含まれています。
    - [`CloudDnsEvents`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-clouddnsevents-table) テーブルには、クラウド インフラストラクチャ環境からの DNS アクティビティ イベントに関する情報が含まれています。
    - [`CloudProcessEvents`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-cloudprocessevents-table) テーブルには、マルチクラウドホスト環境でのプロセス イベントに関する情報が含まれています。
- (プレビュー)高度なハンティングの [`AgentsInfo`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-agentsinfo-table) テーブルがプレビューで利用できるようになりました。 `AIAgentsInfo` テーブルはこの新しいテーブルに移行しています。これにより、Copilot Studio、Microsoft Foundry、Microsoft 365 Copilot、サード パーティのエージェント、エンドポイント検出エージェントなど、すべてのエージェントの種類のエージェント インベントリとガバナンスをサポートする統合スキーマが提供されます。 Microsoft Agent 365お客様は、`AgentsInfo` テーブルを今すぐ使用する必要があります。 `AIAgentsInfo` テーブルには、2026 年 7 月 1 日までアクセスできます。 この日付より前の `AgentsInfo` を使用するようにクエリを更新します。 詳細については、「 [高度なハンティング スキーマ - 名前の変更](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-schema-changes)」を参照してください。

### 2026 年 5 月

- **Microsoft Defender Experts for Servers および** **Microsoft Defender Experts Hunting - サーバーは**、Microsoft Defender for Cloud によって保護されたオンプレミスおよびマルチクラウドサーバーに対して、マネージドな拡張検知・対応および脅威ハンティングサービスを利用したい顧客向けに、単独の製品として提供されています。 これらのサービスは、以前は Microsoft Defender Experts MDR と Microsoft Defender Experts Hunting のアドオンとしてそれぞれ提供されていました。 [詳細情報。](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-servers-overview)
- (プレビュー)信頼度の高いインシデント分析でデバイスがアクティブな足掛かりとして使用されていることが示されている場合、 [自動攻撃の中断](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption) によって、侵害されたデバイスをネットワークから分離できるようになりました。 分離により、デバイスをセキュリティ サービスに接続したまま、攻撃者の通信と横移動がブロックされます。 このアクションは時間制限があり、インシデントに関連するデバイスにスコープが設定され、セキュリティオペレーターはいつでも解放できます。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#isolate-device-automatic-attack-disruption)
- 高度なハンティングでは、 **アクションの実行** ウィザードを使用して、クエリ結果に基づいて、電子メールのトップレベル ドメインとファイル添付ファイルハッシュを許可またはブロックできるようになりました。 [詳細はこちら](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-take-action#take-various-actions-on-emails)。
- 高度なハンティングの [ハンティング グラフ](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-graph) に、ID に重点を置いた新しい定義済みシナリオが追加されました。 これらのシナリオは、Kerberoast と AS-REP のロースト パス、ドメイン侵害ルート、OAuth アプリケーションリスク、クラウド リソースへのゲスト ユーザー アクセスなど、オンプレミスおよびクラウド環境全体の攻撃パス、特権エスカレーション ルート、資格情報アクセスリスクを検出するのに役立ちます。
- [Defender Chat Experience](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-in-microsoft-365-defender#microsoft-security-copilot-integration-in-microsoft-defender) (Preview) は、Microsoft Defender に組み込まれたオープンプロンプトチャットアシスタントです。 SOC アナリストは、複数の画面を移動したり複雑なクエリを記述したりする必要なく、脅威の調査、インシデントの調査、プレーンな言語でのセキュリティの質問への回答に役立ちます。

### 2026 年 4 月

- (プレビュー)特定のインシデントに関連する自動攻撃の中断と予測シールド アクションの現在の状態を表示できるようになりました。 このデータは、インシデント ページの [ **アクティビティ** ] タブで表示します。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-xdr/autoad-results#track-the-action-status-in-the-activities-tab-preview)
- (プレビュー)高度なハンティングの `AIAgentsInfo` テーブルには、Microsoft 365 環境で動作する AI エージェントをより詳細に把握できる追加の列が含まれるようになりました。 これらのフィールドにより、対象範囲が Copilot Studio 以外にも拡大され、Microsoft Foundry、サード パーティ製マーケットプレース、カスタム基幹業務エージェントなど、あらゆる種類のエージェントが含まれるようになります。
- (GA) [組み込みのアラート チューニング ルール](https://learn.microsoft.com/ja-jp/defender-xdr/alert-tuning#built-in-alert-tuning-rules) が一般公開されました。 組み込みのアラート チューニング ルールは、自動調査と応答 (AIR) 調査と電子メール通知に影響を与えることなく、Defender for Endpoint と Defender for Office 365の一般的な問題のあるアクティビティからのアラートを抑制します。
- Microsoft Defender Experts MDR のお客様は、Microsoft Defender ポータルのナビゲーション メニューで、**Defenderエキスパート**を個別のエントリとして表示できるようになりました。 この機能は、サービスへの一貫性のある予測可能なアクセスを提供するポータル内エクスペリエンスとして、既存のホーム ページの状態カードに追加されます。 [詳細はこちら](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-start-using)。

### 2026 年 3 月

- **アイデンティティセキュリティの強化**:新しいアイデンティティセキュリティ機能により、人間および非人間のアイデンティティのセキュリティを監視・管理できます:
    - (プレビュー)ID セキュリティ ダッシュボード: **Identity Security** ダッシュボードには、ID プロバイダー、オンプレミス ID、SaaS ID、PAM と IGA の統合、人間以外の ID の概要カードが用意されています。 詳細については、「 [Identity Security ダッシュボード」を](https://learn.microsoft.com/ja-jp/defender-for-identity/dashboard)参照してください。 **Identity Security** ダッシュボードはお客様に段階的に展開されており、お客様の組織ではまだご利用いただけない場合があります。
    - (プレビュー)カバレッジと成熟度ページ: **[カバレッジと成熟度**] ページには、接続済み、保護済み、強化、回復性、優先順位付けされたセットアップ タスクなど、成熟度レベルを持つorganizationの ID セキュリティ カバレッジが表示されます。 詳細については、「 [カバレッジと成熟度](https://learn.microsoft.com/ja-jp/defender-xdr/identity-security/coverage-maturity)」を参照してください。 **カバレッジと成熟度** ページはお客様に段階的に展開されており、ご利用の組織ではまだ利用できない場合があります。 ご利用の環境でこの機能がまだ表示されない場合は、しばらくしてからもう一度ご確認ください。
    - ID インベントリ: **[ID インベントリ]** ページに、人間 ID と非人間 ID が別々のタブに表示されるようになりました。 分析情報カードは、重要な資産の分類、高度な特権 ID の表示、重要な Active Directory サービス アカウントの識別、クラウド アプリケーション アカウントの表示に役立ちます。 詳細については、「 [ID インベントリを表示する」を](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory)参照してください。
    - (プレビュー)非人間 ID: [**非人間 ID**] タブには、Microsoft Entra ID アプリ、Active Directory サービス アカウント、Google ワークスペース アプリ、Salesforce アプリなど、人間以外の ID が表示されます。 詳細については、「 [ID インベントリ](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory) 」および「 [人間以外の ID を調査する」を](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-non-human-identities)参照してください。
    - (プレビュー)ID リスク スコア: 0 から 100 までの ID の新しいリスク スコア。これは、侵害の可能性と、重要度と特権ロールに基づく潜在的な影響を示します。 リスク スコアは、条件付きアクセス ポリシーと ID 保護ワークフローに通知するために使用できるMicrosoft Entra IDで使用できます。 **[ID]** ページの新しい **[リスク スコア**] タブには、百分位数の比較やリスクの傾向など、リスク要因の詳細な内訳が表示されます。 詳細については、「ID の [調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-users)」を参照してください。
    - (プレビュー)ドメイン調査ページ: **[ドメイン調査]** ページには、ドメインのプロパティ、展開の正常性、ID の概要、サービス アカウントの内訳、機密性の高いエンティティ、アクティブな推奨事項、グループ ポリシー、信頼関係など、Active Directory ドメインのセキュリティが表示されます。 詳細については、「 [ドメインの調査](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-domain)」を参照してください。
    - (プレビュー)ID セキュリティに関する推奨事項: Active Directory、Microsoft Entra ID、SaaS アプリケーション、サポートされているMicrosoft以外の ID プロバイダーからの推奨事項を表示します。 詳細については、「 [ID セキュリティに関する推奨事項」を](https://learn.microsoft.com/ja-jp/defender-xdr/identity-security/identity-security-recommendations)参照してください。
- (プレビュー)プレビューでは、次の高度なハンティング スキーマ テーブルを使用できるようになりました。
    - [`CloudDnsEvents`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-clouddnsevents-table) テーブルには、クラウド インフラストラクチャ環境からの DNS アクティビティ イベントに関する情報が含まれています。
    - [`CloudPolicyEnforcementEvents`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-cloudpolicyenforcementevents-table)表には、organizationの Microsoft Defender for Cloud によって保護されているさまざまなクラウド プラットフォームのセキュリティ ゲート イベントのポリシー適用評価の決定とメタデータが含まれています。
- 精度を向上させ、組織の ID をより適切に保護するために、セキュリティ スコア カテゴリの計算を更新しました。 **クラウド アプリ**の推奨事項として分類された一部のセキュリティの推奨事項は、ID 関連と見なされ、[**ID**] カテゴリにグループ化されるようになりました。 セキュリティ スコアの合計は変更されませんが、個々の ID とアプリのスコアが変更される可能性があります。
- (プレビュー)お客様は、多数のアラートとエンティティを含む非常に大規模なインシデントに対してフィルターを使用したり、特定のエンティティを非表示にして複雑なインシデント グラフを簡略化できるようになりました。 グラフを簡略化することで、セキュリティ チームは、最も重要なことに調査を集中させることができます。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents#filter-and-focus-the-incident-graph)
- 予測型シールド機能の一部である [プロアクティブ ユーザー隔離 (ユーザーを隔離)](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#contain-user-from-the-network) アクションは、一般提供が開始されました。 このアクションでは、アクティビティ データに露出データを取り込み、侵害されるリスクがある公開された資格情報を特定し、悪意のあるアクティビティを実行するために再利用します。

### 2026 年 2 月

- (GA)現在、Microsoft Defenderマルチテナントポータルで[複数のテナント間で配布](https://learn.microsoft.com/ja-jp/defender-xdr/mto-distribution-profiles)可能なコンテンツタイプは、分析ルール、自動化ルール、ワークブックです。
- Microsoft Defenderエキスパートハンティングのお客様は[、通知連絡先](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-onboarding#tell-us-who-to-contact-for-important-matters)を設定できるようになりました。 これらの連絡先は、重大なインシデントやサービスの更新プログラムがあるかどうかを Microsoft が通知する必要がある個人またはグループです。
- (GA)次の高度なハンティング スキーマ テーブルが一般公開されました。
    - [`IdentityAccountInfo`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identityaccountinfo-table) テーブルには、Microsoft Entra IDなど、さまざまなソースからのアカウント情報に関する情報が含まれています。 また、アカウントを所有する ID への情報とリンクも含まれます。
    - [`EntraIdSignInEvents`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-entraidsigninevents-table) テーブルには、対話型サインインと非対話型サインインMicrosoft Entra関する情報が含まれています。
    - [`EntraIdSpnSignInEvents`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-entraidspnsigninevents-table) テーブルには、Microsoft Entra のサービス プリンシパルとマネージド ID のサインインに関する情報が含まれています。
    - [`GraphAPIAuditEvents`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-graphapiauditevents-table)表は、テナント内のリソースに対して Microsoft Graph API に送信された Microsoft Entra ID API 要求に関する情報を提供します。

### 2026 年 1 月

- (プレビュー)Microsoft Defenderのカスタム検出ルールで、Microsoft Sentinel データの Near Real-Time (NRT) 構成[が](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules#tables-that-support-continuous-nrt-frequency)サポートされるようになりました。
- (プレビュー)高度なハンティングでは、クエリ結果が 64 MB のサイズ制限を超えた場合、ポータルは、この制限内で可能なレコードの最大数を返し、サイズの制約のために表示された結果が部分的であることを示すメッセージを表示します。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview#quotas-and-usage-parameters)
- (プレビュー)高度なハンティングの [`BehaviorInfo`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-behaviorinfo-table) テーブルと [`BehaviorEntities`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-behaviorentities-table) テーブルには、ユーザーとエンティティの動作分析 (UEBA) からの動作データ型とアラートに関する追加の列と情報が含まれるようになり、識別された動作とエンティティ間の関係に関するより多くの分析情報が提供されるようになりました。 [UEBAの挙動について詳しくはこちら](https://learn.microsoft.com/ja-jp/azure/sentinel/entity-behaviors-layer)

### 2025 年 12 月

- (プレビュー)Microsoft DefenderのMicrosoft Security Copilotには、Defender 環境とMicrosoft Sentinel環境全体で隠された脅威を検出する、常時オンのアダプティブ バックエンド サービスである動的脅威検出エージェントが含まれるようになりました。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-xdr/dynamic-threat-detection-agent)
- (GA) [Microsoft Defender の Microsoft Security Copilot 脅威インテリジェンス ブリーフィング エージェント](https://learn.microsoft.com/ja-jp/defender-xdr/threat-intel-briefing-agent-defender) の一般提供が開始されました。 これは、最新の脅威アクター アクティビティと内部および外部の脆弱性情報の両方に基づいて、数分で脅威インテリジェンスブリーフィングを生成し、セキュリティ チームがカスタマイズされた関連レポートを作成することで時間を節約できるようにします。
- (GA)Microsoft DefenderのMicrosoft Security Copilotは、[Threat Hunting Assistant](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-security-copilot-threat-hunting-assistant)を使って自然言語を使って脅威を探すことができます。 このエージェントは、クエリの生成だけでなく、結果の解釈、分析情報の表示、完全なハンティング セッションの案内を行うことで、完全な会話型の脅威ハンティング エクスペリエンスを提供します。
- (プレビュー)プレビューでは、次の高度なハンティング スキーマ テーブルを使用できるようになりました。
    - [`CampaignInfo`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-campaigninfo-table)表には、Office 365のMicrosoft Defenderによって識別されるメール キャンペーンに関する情報が含まれています。
    - [`FileMaliciousContentInfo`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-filemaliciouscontentinfo-table) テーブルには、SharePoint Online、OneDrive、およびMicrosoft Teamsで処理Office 365 Microsoft Defenderファイルに関する情報が含まれています。
- (GA) 高度なハンティングの[ハンティング グラフ](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-graph)が一般提供開始されました。 また、2 つの新しい事前定義された脅威シナリオが追加されており、これを利用してハンティングの結果をインタラクティブなグラフとして表示できます。
- (GA)高度なハンティングで、表形式パラメーターを使用するカスタム関数がサポートされるようになりました。 表形式パラメーターを使用すると、テーブル全体を入力として渡すことができます。 このアプローチを使用すると、ハンティング クエリ全体で、よりモジュール式で再利用可能で表現力豊かなロジックを構築できます。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-custom-functions#create-custom-functions-with-tabular-parameters)

### 2025 年 11 月

- Defender ポータル、または Microsoft Sentinel Defender XDR データ コネクタを備えた Azure portal を使用している Microsoft Sentinel のお客様は、国家支援型アクター、主要なランサムウェア キャンペーン、詐欺活動によるアクティビティを強調表示する Microsoft Threat Intelligence アラートのメリットも新たに得られるようになりました。 これらのアラートの種類を表示するには、 **セキュリティ管理者** 以上のロールが必要です。 これらのアラートの **サービス ソース**、 **検出ソース**、 **製品名** の値は、 *Microsoft 脅威インテリジェンス*として一覧表示されます。 詳細については、[Microsoft Defender ポータルの「インシデントとアラート](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)」を参照してください。
- (プレビュー)Defender XDRには**、予測**分析とリアルタイム分析情報を使用してリスクを動的に推論し、攻撃者の進行を予測し、脅威が具体化する前に環境を強化する予測シールド機能が含まれるようになりました。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-xdr/shield-predict-threats)
- (プレビュー)Defender ポータルで**コンテナーの脅威を調査**するときに、新しい [\[ポッド アクセスの制限](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-respond-container-threats)] 応答アクションを使用できるようになりました。 この応答アクションは、横移動と特権エスカレーションを許可する機密性の高いインターフェイスをブロックします。
- (プレビュー)高度なハンティングの [`IdentityAccountInfo`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identityaccountinfo-table) テーブルがプレビュー可能になりました。 この表には、Microsoft Entra IDなど、さまざまなソースからのアカウント情報に関する情報が含まれています。 また、アカウントを所有する ID への情報とリンクも含まれます。
- (プレビュー)脅威分析には、[ **インジケーター** ] タブが表示され、脅威に関連付けられているすべての侵害インジケーター (IOC) の一覧が表示されます。 Microsoft の研究者は、脅威に関連する新しい証拠を見つけると、これらの IOC をリアルタイムで更新します。 この情報は、修復とプロアクティブハンティングを行うセキュリティ オペレーション センター (SOC) および脅威インテリジェンス アナリストに役立ちます。 [詳細情報](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics-indicators)
- (プレビュー)[脅威分析](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics)の概要セクションには、エイリアス、配信元、関連インテリジェンスなど、脅威に関する追加の詳細が含まれるようになり、脅威とは何か、および脅威がorganizationにどのような影響を与える可能性があるかについてのより多くの分析情報が提供されます。

### 2025 年 10 月

- [Microsoft Defender ExpertsのMDRレポート](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-reports)には、過去6か月間の調査済みおよび解決済みインシデントの月次数を表示する**トレンド**タブが追加されました。 このタブでは、インシデントの重大度、MITRE 戦術、脅威の種類に応じてデータが視覚化されます。 このセクションでは、Defender Experts が月単位で重要な運用メトリックを表示することで、セキュリティ操作を大幅に改善する方法について説明します。
- [Microsoft Defender Expertsハンティングレポート](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-report)には、環境内でDefender Expertsが実施した積極的かつ仮説に基づくハンティングの詳細を詳述する**「新興脅威」**セクションが追加されました。 各レポートには、確認された脅威を特定したかどうかに関係なく、Defender エキスパートが環境内で行うほぼすべてのハントに関する調査の概要も含まれるようになりました。

### 2025 年 9 月

- (プレビュー)Microsoft Defender ポータルのタスクを使用して、インシデント調査を実用的な手順に分割し、運用チーム全体に割り当てます。 タスクは、Security Copilotの分析情報、ガイド付き応答、レポートと共に表示され、チームに進行状況と次の手順の統合ビューを提供します。 Microsoft Sentinelを Defender ポータルにオンボードすると、Azure portalを介してMicrosoft Sentinelで作成したタスクが自動的に Defender ポータルに同期されます。 詳細については、「[Microsoft Defender ポータルのタスクを使用してインシデント対応を合理化する (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-xdr/split-incidents-into-tasks)を参照してください。
- (プレビュー)Microsoft Sentinel データ レイクとグラフ インフラストラクチャに基づいて構築された高度なグラフ視覚化である[ブラスト半径分析](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents#blast-radius-analysis)を使用してインシデントを調査します。 この機能は、選択したノードから、ユーザーのアクセス許可をスコープとする定義済みの重要なターゲットへの伝達パスの可能性を示す対話型グラフを生成します。
- (プレビュー)高度なハンティングでは、定義済みの脅威シナリオを対話型グラフとしてレンダリングする [ハンティング グラフ](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-graph)を使用して、ハンティングできるようになりました。

### 2025 年 8 月

- (プレビュー)高度なハンティングでは、動的なアラート タイトルと説明を作成して [カスタム検出ルール](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules) を強化し、影響を受けるエンティティをさらに選択し、アラート側パネルに表示するカスタムの詳細を追加できるようになりました。 Microsoft DefenderにオンボードされているMicrosoft Sentinelのお客様も、ルールがSentinelに取り込まれたデータのみに基づいている場合にアラート頻度をカスタマイズできるようになりました。
- (プレビュー)プレビューでは、次の高度なハンティング スキーマ テーブルを使用できるようになりました。
    - [`CloudStorageAggregatedEvents`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-cloudstorageaggregatedevents-table) テーブルには、ストレージ アクティビティと関連イベントに関する情報が含まれています
    - [`IdentityEvents`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identityevents-table) テーブルには、他のクラウド ID サービス プロバイダーから取得した ID イベントに関する情報が含まれています
- (プレビュー) 高度なハンティングで、Microsoft Defender for Cloud の挙動を調査できるようになりました。 詳細については、「 [高度なハンティングを使用して動作を調査する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/behaviors)」を参照してください。
- (プレビュー)高度なハンティングでは、Microsoft Defender ポータルに表示される[クエリ結果](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-query-results)の数が 100,000 に増加しました。
- (GA) [Microsoft Defender Experts MDR](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-overview) と [Microsoft Defender Experts Hunting](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-hunting-overview) のお客様は、それぞれのアドオンである **Microsoft Defender Experts for Servers** および **Microsoft Defender Experts Hunting - Servers** を通じて、Microsoft Defender for Cloud で保護されたサーバーおよびクラウド ワークロードまでサービス対象を拡大できるようになりました。 [詳細はこちら](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-faq-cloud-coverage)。
- (GA)Defender Experts MDR のお客様は、エンリッチメントのために[サードパーティのネットワーク 信号を組み込むことができます](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts/defender-experts-mdr-third-party-enrichment)。 この機能により、セキュリティ アナリストは、攻撃のパスをより包括的に把握でき、より迅速かつ徹底的な検出と対応が可能になります。 また、お客様の環境における脅威のより包括的なビューも提供します。
- (GA)高度なハンティングでは、[検出ルール[\] ページで](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-manage)**、ユーザー定義のすべてのルール**(カスタム検出ルールと分析ルールの両方) を表示できるようになりました。 この機能により、次の機能強化も行われます。
    - (*頻度*と**組織のスコープ**に加えて) **すべての**列をフィルター処理できるようになりました。
    - 複数のワークスペースをMicrosoft Defenderにオンボードするマルチワークスペース組織の場合、**ワークスペース ID** 列を表示し、ワークスペースでフィルター処理できるようになりました。
    - 分析ルールの詳細ウィンドウを表示できるようになりました。
    - 分析ルールに対して、オン/オフ、削除、編集の各アクションを実行できるようになりました。
- (GA)**秘密度ラベル** フィルターは、Microsoft Defender ポータルの **[インシデント**] キューと [**アラート**] キューで使用できるようになりました。 このフィルターを使用すると、影響を受けるリソースに割り当てられた秘密度ラベルに基づいてインシデントとアラートをフィルター処理できます。 詳細については、「 [インシデント キューのフィルター](https://learn.microsoft.com/ja-jp/defender-xdr/incident-queue#filters-) 」と「 [アラートの調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts)」を参照してください。

### 2025 年 7 月

- (プレビュー)高度なハンティングの [`GraphApiAuditEvents`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-graphapiauditevents-table) テーブルがプレビュー可能になりました。 この表には、テナント内のリソースに対して Microsoft Graph API へ行われた Microsoft Entra ID の API 要求に関する情報が含まれています。
- (プレビュー)高度なハンティングで利用できるようになった[`DisruptionAndResponseEvents`](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-disruptionandresponseevents-table) テーブルには、Microsoft Defender XDRの[自動攻撃中断](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption)イベントに関する情報が含まれています。 これらのイベントには、トリガーされた攻撃中断ポリシーに関連するブロック アプリケーション イベントとポリシー アプリケーション イベントと、関連するワークロード間で実行された自動アクションの両方が含まれます。 攻撃の中断によって中断されたアクティブで複雑な攻撃の可視性と認識を高め、攻撃の範囲、コンテキスト、影響、および実行されたアクションを理解します。

### 2025 年 6 月

- (プレビュー)Microsoft Copilotでは、Microsoft Defender ポータルでインシデントの概要の一部として、推奨されるプロンプトが提供されるようになりました。 推奨されるプロンプトは、インシデントに関連する特定の資産に関するより多くの分析情報を得るのに役立ちます。 詳細については、「[Microsoft DefenderでMicrosoft Copilotを使用してインシデントを集計](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-incident-summary)する」を参照してください。
- (GA)[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-defender-use-custom-rules#use-adx-operator-for-azure-data-explorer-queries)では、Microsoft Defender ポータル ユーザーが `adx()` 演算子を使用して、Azure Data Explorerに格納されているテーブルに対してクエリを実行できるようになりました。 既にMicrosoft Defenderしている場合は、この演算子を使用するために、Microsoft Sentinelのログ分析に移動する必要がなくなりました。

### 2025 年 5 月

- (プレビュー)高度なハンティングでは、[検出ルール[\] ページで](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-manage)**、ユーザー定義のすべてのルール** (カスタム検出ルールと分析ルールの両方) を表示できるようになりました。 この機能により、次の機能強化も行われます。

    - (*頻度*と**組織のスコープ**に加えて) **すべての**列をフィルター処理できるようになりました。
    - 複数のワークスペースをMicrosoft Defenderにオンボードするマルチワークスペース組織の場合、**ワークスペース ID** 列を表示し、ワークスペースでフィルター処理できるようになりました。
    - 分析ルールの詳細ウィンドウを表示できるようになりました。
    - 分析ルールに対して、オン/オフ、削除、編集の各アクションを実行できるようになりました。
- (プレビュー)**統合セキュリティの概要**を使用して、セキュリティ操作の実績とMicrosoft Defenderの影響を強調表示できるようになりました。 統合されたセキュリティの概要は、Microsoft Defender ポータルで使用でき、SOC チームがセキュリティ レポートを生成するプロセスを合理化し、通常、さまざまなソースからのデータの収集とレポートの作成に費やす時間を節約します。 詳細については、「 [統合セキュリティの概要を使用してセキュリティへの影響を視覚化する](https://learn.microsoft.com/ja-jp/defender-xdr/security-summary-report)」を参照してください。
- Microsoft Sentinelオンボードし、[User and Entity Behavior Analytics (UEBA)](https://learn.microsoft.com/ja-jp/azure/sentinel/ueba-reference) を有効にする Defender ポータル ユーザーは、高度なハンティングで新しい統合[`IdentityInfo` テーブル](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identityinfo-table)を利用できるようになりました。 この最新バージョンには、Defender ポータルとAzure ポータルの両方に共通する最大のフィールド セットが含まれるようになりました。
- (プレビュー)次の高度なハンティング スキーマ テーブルをプレビューで使用できるようになりました。これにより、Microsoft Teamsイベントと関連情報を確認できます。

    - [MessageEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-messageevents-table) テーブルには、配信時にorganization内で送受信されるメッセージに関する詳細が含まれています
    - [MessagePostDeliveryEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-messagepostdeliveryevents-table) テーブルには、organization内のMicrosoft Teams メッセージの配信後に発生したセキュリティ イベントに関する情報が含まれています。
    - [MessageUrlInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-messageurlinfo-table) テーブルには、organization内のMicrosoft Teams メッセージを介して送信される URL に関する情報が含まれています
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/whats-new-in-microsoft-defender-urbac"} -->
## Microsoft Defender統合ロールベースのアクセス制御 (RBAC) の新機能 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/whats-new-in-microsoft-defender-urbac
- Summary: Microsoft Defender統合ロールベースのアクセス制御 (RBAC) の最新リリースで使用できる機能を確認する

この記事では、Microsoft Defender統合ロールベースのアクセス制御 (RBAC) の最新リリースに関する新機能と重要な製品更新プログラムについて説明します。

### 2025 年 12 月

#### Microsoft Defender for Cloud Apps のアクセス許可が Microsoft Defender の統合 RBAC と統合されました

Microsoft Defender for Cloud Apps のアクセス許可の Microsoft Defender の統合 RBAC との統合が全世界で利用可能になりました。

### 2025 年 11 月

#### Microsoft Defender for Cloud のアクセス許可が Microsoft Defender の統合 RBAC (プレビュー) に統合されました

Defender for Cloud リソース全体のアクセス許可管理を簡略化するために、統合 Role-Based Access Control (URBAC) を導入しました。

クラウド スコープ間でロールを一貫して割り当てます。 詳細なアクセス許可を持つ最小特権の原則を適用します。 クイック リファレンスに使用できる新しい統合ロール テーブル。

詳細については、「[Microsoft Defender for Cloud の統合 RBAC ロール](https://learn.microsoft.com/ja-jp/defender-xdr/compare-rbac-roles#microsoft-defender-for-cloud)」を参照してください。

### 2025 年 7 月

#### Microsoft Defender XDR 統合 RBAC と統合された Microsoft Sentinel データ レイクのアクセス許可 (プレビュー)

2025 年 7 月以降、Microsoft Sentinel data lake のアクセス許可は、Microsoft Defender統合 RBAC を通じて提供されます。 グローバル Microsoft Entra ID ロールによって提供されるサポートに加えて、統合 RBAC のサポートも利用できます。

詳細については、以下を参照してください:

- [Microsoft Defender統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)
- [Microsoft Defender統合 RBAC を使用してカスタム ロールを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles)
- [Microsoft Defender統合ロールベースのアクセス制御 (RBAC) のアクセス許可](https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details)
- [Microsoft Sentinel データ レイクのロールとアクセス許可 (プレビュー)](https://learn.microsoft.com/ja-jp/azure/sentinel/roles#roles-and-permissions-for-the-microsoft-sentinel-data-lake-preview)

### 2025 年 3 月

2025 年 3 月 2 日以降、新しいMicrosoft Defender for Identity テナントには、既定のアクセス許可モデルとして統合 RBAC モデルが用意されます。 現在のモデルからロールとアクセス許可をエクスポートすることはできません。 既存の Defender for Identity テナントは、現在のロールとアクセス許可の構成を維持します。

### 2025 年 2 月

2025 年 2 月 16 日から、Microsoft Defender統合 RBAC モデルは、新しい Microsoft Defender エンドポイント テナントの既定のアクセス許可モデルです。 これらの新しいテナントには、現在のモデルからロールとアクセス許可をエクスポートする機能がありません。 この日付より前にロールとアクセス許可が割り当てられているまたはエクスポートされた Defender for Endpoint テナントは、現在のロールとアクセス許可の構成を維持します。

### 2024 年 11 月

#### Microsoft Defender for Cloud Apps のアクセス許可が Microsoft Defender の統合 RBAC (プレビュー) に統合されました

Microsoft Defender統合 RBAC モデルの一部として、アクセスを制御し、Microsoft Defender for Cloud Appsの詳細なアクセス許可を付与できます。 詳細については、「[Microsoft Defender for Cloud Appsアクセス許可をMicrosoft Defender統合 RBAC アクセス許可にマップ](https://learn.microsoft.com/ja-jp/defender-xdr/compare-rbac-roles#microsoft-defender-for-cloud-apps)する」を参照してください。 Defender for Cloud Apps ワークロードをアクティブ化するには、「[Microsoft Defender統合 RBAC のアクティブ化](https://learn.microsoft.com/ja-jp/defender-xdr/activate-defender-rbac)」を参照してください。

### 2024 年 5 月

Microsoft Defender for Office 365 のお客様向けに、高度なハンティングで *Email & collaboration* スキーマにアクセスするためのアクセス許可モデルが、Threat Explorer に合わせて更新されました。

この変更の一環として、Defender for Office 365 Microsoft Defender統合 RBAC を使用しているお客様は、**セキュリティ操作 \ 生データ \ Email &コラボレーション メタデータ (読み取り)** アクセス許可を使用して、高度なハンティングで*Email &コラボレーション* スキーマへのアクセス権をアナリストに付与する必要があります。

Defender for Office 365 の**セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)** アクセス許可を持つユーザーは、高度なハンティングで*Email &コラボレーション* スキーマにアクセスできなくなりますが、*アラート & 動作*スキーマへのアクセスは保持されます。

### 2024 年 1 月

Microsoft Defender 統合RBAC は、GCC High および DoD のお客様向けに一般提供を開始しました。 サポートされているワークロードとサポートされているデータ ソースの詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)」](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)を参照してください。

個別のワークロードの RBAC モデルから Microsoft Defender 統合 RBAC にロールをインポートするプロセスが改善されました。 管理者は、インポートするロールの選択段階でロール名をクリックすることで、インポート前にそのロールのアクセス許可と割り当てを表示できるようになりました。

### 2023 年 12 月

#### Microsoft Defender の統合 RBAC の一般提供を開始しました

Microsoft Defender の統合 RBAC の一般提供が開始されました。 このオファリングは GCC Moderate のお客様も、ご利用になれます。 サポートされているワークロードとサポートされているデータ ソースの詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)」](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)を参照してください。

### 2023 年 10 月

#### Microsoft Defender for Office 365 の Exchange Online アクセス許可管理が Microsoft Defender の統合ロールベースのアクセス制御 (RBAC) でサポートされるようになり、Defender for Office 365 のロールとアクセス許可の完全な統合が実現しました

Microsoft Defender の統合されたロールベースのアクセス制御 (RBAC) モデルで、Microsoft Defender for Office 365 のすべてのセキュリティ アクセス許可管理シナリオがサポートされるようになりました。

(https://security.microsoft.com/emailandcollabpermissions の Microsoft Defender ポータルで構成される) Email & collaboration roles によって制御されるシナリオの既存のサポートに加え、Microsoft Defender の統合 RBAC では、以前は https://admin.exchange.microsoft.com/#/adminRoles の Exchange 管理センター (EAC) でのみ管理できた、保護関連の Exchange Online アクセス許可の管理もサポートされるようになりました。 現在サポートされているExchange Onlineアクセス許可の詳細については、「[Exchange Onlineアクセス許可マッピング](https://learn.microsoft.com/ja-jp/defender-xdr/compare-rbac-roles#exchange-online-permissions-mapping)」を参照してください。

### 2023 年 9 月

#### Microsoft Defender統合ロールベースのアクセス制御 (RBAC) のロールをエクスポートする

これで、Defender 統合 RBAC の既存のロールを CSV ファイルに簡単にエクスポートできます。 エクスポートされたファイルには、ロール名、含まれているアクセス許可、割り当てられたユーザーまたはユーザー グループ、割り当てられたデータ ソースなどの詳細が含まれます。 ロールに複数の割り当てがある場合、各割り当ては CSV ファイル内の個別の行に一覧表示されます。 CSV には、テナントで使用できる各ワークロードの Defender 統合 RBAC アクティブ化状態のスナップショットも含まれています。 詳細については、「ロールの [編集、削除、エクスポート](https://learn.microsoft.com/ja-jp/defender-xdr/edit-delete-rbac-roles#export-roles)」を参照してください。

### 2023 年 8 月

#### 検出チューニングとセキュリティ設定の権限

Microsoft Defender の統合 RBAC で、**Detection tuning (manage)** という新しいきめ細かなアクセス許可を割り当てられるようになりました。 **検出チューニング (管理)** アクセス許可を付与すると、セキュリティ運用アナリストは、セキュリティ**設定 (管理)** の完全なアクセス許可を付与することなく、カスタム検出、アラートチューニング、脅威インジケーターの侵害ルールを作成および管理できます。  新しいアクセス許可をカスタム ロールに追加するには、ロールの作成時または更新時に [ **承認と設定] \ [セキュリティ設定** ] を選択します。 詳細については、「[Microsoft Defender統合 RBAC を使用してカスタム ロールを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles)」を参照してください。

**セキュリティ設定**のアクセス許可名が **Core セキュリティ設定**に更新されました。 この変更は、既存のロールとアクセス許可には影響しません。

#### Microsoft Defender 脆弱性の管理アクセス許可が、Microsoft Defender統合されたロールベースのアクセス制御 (RBAC) と統合されるようになりました

Microsoft Defender統合 RBAC モデルの一部として、アクセスを制御し、Microsoft Defender 脆弱性の管理の詳細なアクセス許可を付与できるようになりました。 詳細については、「[Microsoft Defender 365 統合ロールベースのアクセス制御 (RBAC)」を](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)参照してください。 新しいアクセス許可をカスタム ロールに追加するには、ロールの作成時に **[セキュリティ体制** のアクセス許可] グループからアクセス許可を選択します。 詳細については、「[Microsoft Defender統合 RBAC を使用してカスタム ロールを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles)」を参照してください。

#### Microsoft セキュア スコア のアクセス許可とMicrosoft Defender統合ロールベースのアクセス制御 (RBAC) の統合がパブリック プレビューになりました

Microsoft Defender統合 RBAC モデルの一部として、アクセスを制御し、Microsoft セキュア スコア エクスペリエンスの詳細なアクセス許可を付与できます。 詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)を使用してアクセス許可を管理する」](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score#manage-permissions-with-microsoft-365-defender-unified-role-based-access-controlrbac)を参照してください。

#### Microsoft Defender統合 RBAC の新しいファイル コレクションアクセス許可がパブリック プレビューに追加されました

これで、Microsoft Defender統合 RBAC で新しい詳細なアクセス許可を割り当てることができ、これにより、ユーザーは分析のためにファイルを収集またはダウンロードできます。 このアクセス許可を使用すると、Microsoft Defender for Endpointユーザーは、ファイル ページから直接、およびライブ応答コンソールでライブ応答調査中にファイルをダウンロードできます。 新しいアクセス許可をカスタム ロールに追加するには、ロールの作成時に **[セキュリティ操作** のアクセス許可] グループから選択します。 詳細については、「[Microsoft Defender統合 RBAC を使用してカスタム ロールを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles)」を参照してください。

その他の Microsoft Defender セキュリティ製品の新機能に関する詳細情報は、以下を参照してください。

- [Microsoft Defender 脆弱性の管理の新機能](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/whats-new-in-microsoft-defender-vulnerability-management)
- [Microsoft Defender for Endpoint の新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/whats-new-in-microsoft-defender-endpoint)
- [Microsoft Defender XDR の新機能](https://learn.microsoft.com/ja-jp/defender-xdr/whats-new)
- [Microsoft Defender for Office 365 の新機能](https://learn.microsoft.com/ja-jp/defender-office-365/defender-for-office-365-whats-new)
- [Microsoft Defender for Identity の新機能](https://learn.microsoft.com/ja-jp/defender-for-identity/whats-new)
- [Microsoft Defender for Cloud Apps の新機能](https://learn.microsoft.com/ja-jp/cloud-app-security/release-notes)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/zero-trust-with-microsoft-365-defender"} -->
## Microsoft Defender XDR を使用したゼロ トラスト - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/zero-trust-with-microsoft-365-defender
- Summary: Microsoft Defender XDRは、強力なゼロ トラスト戦略とアーキテクチャに貢献します。

**適用対象:**

- Microsoft Defender XDR

Microsoft Defender XDRは、拡張検出と応答 (XDR) を提供することで、強力なゼロ トラスト戦略とアーキテクチャに貢献します。 Microsoft Defender XDRは、他の Microsoft XDR ツールやサービスと連携し、セキュリティ情報およびイベント管理 (SIEM) ソースとしてMicrosoft Sentinelと統合して、完全な XDR/SIEM ソリューションを実現できます。

Microsoft Defender XDRは、エンドポイント、電子メール、アプリケーション、ID など、Microsoft 365 環境全体からシグナル、脅威、アラート データを自動的に収集、関連付け、分析する XDR ソリューションです。

[Image: ゼロ トラスト アーキテクチャのMicrosoft Defender XDRを示す図。]

図: Microsoft Defenderは、次の保護のための XDR 機能を提供します。

- ノート PC やモバイル デバイスを含むエンドポイント
- 電子メールを含むOffice 365内のデータ
- organizationが使用するその他の SaaS アプリを含むクラウド アプリ
- オンプレミス Active Directory Domain Services (AD DS) サーバーと Active Directory フェデレーション サービス (AD FS) サーバー

Microsoft Defenderは、次の方法でゼロ トラストの原則を適用するのに役立ちます。

| ゼロ トラスト原則 | 次によって満たされる: |
| --- | --- |
| 明確に確認する | Microsoft Defenderは、ユーザー、ID、デバイス、アプリ、電子メール全体で XDR を提供します。 |
| 最低特権アクセスを使用する | Microsoft Entra ID 保護と共に使用する場合、Microsoft Defenderは ID によってもたらされるリスクのレベルに基づいてユーザーをブロックします。 Microsoft Entra ID 保護はMicrosoft Defenderとは別にライセンスされ、Microsoft Entra ID P2 に含まれています。 |
| 侵害を前提とする | Microsoft Defender環境で脅威と脆弱性を継続的にスキャンします。 自動調査やエンドポイントの分離など、自動修復タスクを実装できます。 |

### 統合セキュリティ運用でゼロ トラストを拡張しよう

Defenderポータルにおける統合セキュリティ運用がゼロ トラストをDefender XDRを超えて拡張します:

- **明示的に検証**するには、Microsoft Sentinel の分析と自動化、Defender Threat Intelligence のエンリッチメント、Microsoft Security Exposure Management のコンテキスト、Defender for Cloud のシグナル、Microsoft Entra ID 保護 のリスク情報を使用します。
- **最小権限の原則を適用**するには、Defender の統合ロールベース アクセス制御 (RBAC)、Microsoft Entra Privileged Identity Management (PIM)、条件付きアクセスのアプリ制御、Security Copilot の代理認証を使用します。
- Defender XDR の自動攻撃中断、Microsoft Sentinel の自動化ルールとプレイブック、Defender for Cloud の対応機能、Microsoft Entra のリスク通知により、**侵害を前提とする**。

ゼロ トラスト 戦略とアーキテクチャに Microsoft Defender を追加するには、Microsoft Defender コンポーネントの試験導入と展開のための体系的なガイドについては、[Microsoft Defender の試験導入と展開](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-overview)を参照してください。 次の表は、これらのトピックに含まれる内容をまとめたものです。

| Includes | 前提条件 | を含まない |
| --- | --- | --- |
| すべてのコンポーネントの評価とパイロット環境を設定します。 <br>- アイデンティティ ディフェンダー<br>- Office 365 用ディフェンダー<br>- Defender for Endpoint（ディフェンダー フォー エンドポイント）<br>- Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）<br><br> 脅威から保護する  脅威の調査と対応 | Microsoft Defenderの各コンポーネントのアーキテクチャ要件のガイダンスを参照してください。 | Microsoft Entra ID保護は、このソリューション ガイドには含まれていません。 [これは手順 1 に含まれています。ゼロ トラスト ID とデバイス アクセス保護を構成](https://learn.microsoft.com/ja-jp/microsoft-365/security/microsoft-365-zero-trust#step-1-configure-zero-trust-identity-and-device-access-protection-starting-point-policies)します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management"} -->
## Microsoft Security Exposure Management のドキュメント - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management
- Summary: Microsoft Security Exposure Management の使用を開始する

セキュリティ体制の統一されたビューを提供します。 セキュリティ分析情報を調査し、重要な資産を特定し、攻撃対象領域とセキュリティ リスクを軽減します。

### 概要

#### 概要

- [Microsoft セキュリティ露出管理とは](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)
- [新着情報](https://learn.microsoft.com/ja-jp/security-exposure-management/whats-new)

### 概要

#### 作業の開始

- [前提条件とサポート](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites)
- [セキュリティ露出管理の使用を開始する](https://learn.microsoft.com/ja-jp/security-exposure-management/get-started-exposure-management)

### データを接続する

#### 概要

- [データ コネクタの概要](https://learn.microsoft.com/ja-jp/security-exposure-management/overview-data-connectors)

#### 攻略ガイド

- [データ コネクタを構成する](https://learn.microsoft.com/ja-jp/security-exposure-management/configure-data-connectors)

### 攻撃対象領域を探索する

#### 概念

- [攻撃表面管理の概要](https://learn.microsoft.com/ja-jp/security-exposure-management/cross-workload-attack-surfaces)
- [攻撃パスを操作する](https://learn.microsoft.com/ja-jp/security-exposure-management/work-attack-paths-overview)

#### 攻略ガイド

- [攻撃面マップを使用して探索する](https://learn.microsoft.com/ja-jp/security-exposure-management/enterprise-exposure-map)
- [エンタープライズ露出グラフを照会する](https://learn.microsoft.com/ja-jp/security-exposure-management/query-enterprise-exposure-graph)

### リスクに優先順位を付ける

#### 概念

- [重要な資産管理の概要](https://learn.microsoft.com/ja-jp/security-exposure-management/critical-asset-management)

#### 攻略ガイド

- [重要な資産を確認して分類する](https://learn.microsoft.com/ja-jp/security-exposure-management/classify-critical-assets)
- [セキュリティに関する推奨事項を確認する](https://learn.microsoft.com/ja-jp/security-exposure-management/security-recommendations)

### 調査と行動

#### 概念

- [露出に関する分析情報の概要](https://learn.microsoft.com/ja-jp/security-exposure-management/exposure-insights-overview)

#### 攻略ガイド

- [セキュリティ イニシアチブを確認する](https://learn.microsoft.com/ja-jp/security-exposure-management/initiatives)
- [セキュリティ メトリックを確認する](https://learn.microsoft.com/ja-jp/security-exposure-management/security-metrics)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/ai-code-security-onboarding"} -->
## Codename MDASH を使い始める - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/ai-code-security-onboarding
- Summary: 使用条件に同意し、Microsoft Foundry リソースを接続し、エージェント コード スキャンのセットアップを完了することで、Microsoft Defender ポータルでエージェント コードセキュリティをオンボードします。

開始する前にすべてが整っていることを確認してから、手順に従って、組織をエージェント コード セキュリティ、コード名 MDASH に接続し、コードでスキャンの実行を開始します。

### 前提条件のチェックリスト

このセットアップを完了するには、次のものが必要です。

- Microsoft Defender ポータルでエージェント型コード セキュリティのオンボーディング プロセスを完了するには、Microsoft Entra ID の **グローバル管理者** または **セキュリティ管理者** ロールが必要です。
- オンボード中に組織に代わってコード名 MDASH の使用条件に同意する権限。
- コード名 MDASH 専用の Microsoft Foundry リソースを作成するAzure サブスクリプションとリソース グループ。 詳細については、「[Microsoft Foundry への接続](https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-foundry-integration)」を参照してください。
- 必要なモデルをデプロイするためのアクセス許可。 モデルの一覧については、「 [必要なモデルのデプロイ」を](https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-foundry-integration#deploy-the-required-models)参照してください。
- Foundryリソースのネットワークが **「選択されたネットワークおよびプライベートエンドポイント**」に設定されている場合、コードネームMDASHへのアクセスを許可するにはアクションが必要です。 詳細については、「[Codename MDASH に Microsoft Foundry リソースへのアクセスを許可する](https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-foundry-integration#allow-codename-mdash-to-access-your-microsoft-foundry-resource)」を参照してください。
- 以下のAIスキャン経路のうち少なくとも1つ:

    - **オプション1 — リモートスキャン(推奨)。** 詳細は「[Create a GitHub connector](https://learn.microsoft.com/ja-jp/security-exposure-management/create-github-connector)」または「[Create Azure DevOps connector](https://learn.microsoft.com/ja-jp/security-exposure-management/create-azure-devops-connector)」をご覧ください。
    - **オプション 2 — Defender CLI。** 詳細については、[Defender CLI のセットアップ](https://learn.microsoft.com/ja-jp/security-exposure-management/defender-cli-authentication)を参照してください。
- 送信トラフィックが制限されている場合は、必要なドメインを許可します。 詳細については、「 [許可リスト」を参照](https://learn.microsoft.com/ja-jp/security-exposure-management/ai-code-security-overview#allow-list)してください。
- [露出管理](https://security.microsoft.com)とイニシアティブを開くアクセス許可を持つ**Microsoft Defender ポータル**にアクセス**します**。
- ファウンドリープロジェクトのエンドポイント。 MDASHはFoundry接続に対して2つの認証方法をサポートしています。 利用可能な認証方法の詳細については、「 [認証方法](https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-foundry-integration#authentication-methods)」を参照してください。
- Defender 統合 RBAC のアクセス許可が割り当てられていること。 必要なアクセス許可とその割り当て方法については、「Defender RBAC を使用してユーザーにアクセス許可を割り当てる」を参照してください。

### Defender RBAC を使用してユーザーにアクセス許可を割り当てる

Microsoft Defenderの統一ロールベースアクセス制御(RBAC)を使用して、ユーザーやグループにスキャン実行、結果のアップロード、調査結果のレビューや管理に必要なエージェントコードのセキュリティ権限を付与します。 このステップでは、Microsoft Defenderでこれらの特定の機能に対してカスタムの機能範囲付きロールを作成し、アクセスが必要なユーザーにその役割を割り当てます。

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. ナビゲーション ウィンドウで、[ **System**&gt;**Permissions**] を選択します。
3. [**Microsoft Defender XDR**で、[**ロール**] &gt;**[カスタム ロールの作成**] を選択します。
4. [ **基本** ] タブで、ロールの名前と説明を入力します。
5. ユーザーがDefenderポータルで曝露管理体験を開く必要がある場合:

    1. **「権限を選択する**」で「**セキュリティの姿勢**」を展開し、「**カスタム権限を選択する**」を選択してください。
    2. **「姿勢管理**」の中で**「曝露管理(読み取り)**」を選択してください。 この権限により、コードネームMDASHを超えた曝露管理のインサイトへのアクセスが可能になります。 詳細については、 [セキュリティ・ポスチュール – ポスチャー管理](https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details#security-posture--posture-management)をご覧ください。
    3. **を選択して**を適用します。
6. [ **アクセス許可の選択]** で、[ **Agentic code security**] を展開します。
7. **AIスキャンセキュリティ**で必要な権限レベルを設定してください(詳細は[「セキュリティ体制 – AIコードスキャン](https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details#security-posture--ai-code-scan)」をご覧ください。

    - **スキャンの実行 (管理)** — オンデマンドまたは CLI スキャンをトリガーするために必要です。
    - **結果のアップロード (管理)** — CLI スキャン結果をDefenderにアップロードするために必要です。
    - **結果のスキャン (管理)** — 結果のトリアージ、無視、またはその他の管理に必要です。
    - **スキャン結果 (読み取り)** — Defender ポータルとイニシアティブで結果を表示するために必要です。 この許可だけではエクスポージャーマネジメント体験へのアクセスは認められません。
8. アクセス許可を確認し、[ **適用**] を選択します。
9. [ **次へ** ] を選択して、[ **ユーザーとデータ ソースの割り当て]** に移動します。 このロールを受け取るユーザーを割り当てます。
10. [ **割り当ての追加]** を選択し、ユーザー、グループ、データ ソースを構成します。
11. [**データ ソース**] で、**Microsoft Defender for Cloud** と **Microsoft Security Exposure Management** の両方を選択されたままにします。
12. [ **追加] を**選択し、割り当てを確認して、[ **次へ**] を選択します。
13. ロールの詳細を確認し、[ **送信]** を選択します。

詳細については、「[Microsoft Defender統合 RBAC を使用してカスタム ロールを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles)」を参照してください。

### 入口点

[Microsoft Defenderポータル](https://security.microsoft.com)の以下の場所からオンボーディングの流れを開始してください:

- **露出管理**&gt;**概要**: **エージェント コードセキュリティを選択します**。
- **露出管理**&gt;**イニシアティブ**: **Codename MDASH - Agentic コード スキャナー** イニシアチブを選択します。

### 手順 1: 使用条件に同意する

続行する前に、使用条件を確認して同意します。

1. オンボーディング フロー内の利用規約を確認してください。
2. チェック ボックスをオンにして、同意を確認します。
3. **[保存]** を選択するには、使用条件に同意する必要があります。

### 手順 2: Microsoft Foundry リソースを接続する

Microsoft Foundry リソースを作成し、必要なモデルをデプロイする手順については、「[Connect Microsoft Foundry](https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-foundry-integration)」を参照してください。

### 手順 3: Defender ポータルのオンボーディング

Microsoft Foundry リソースに接続し、接続を検証するために必要な詳細を指定します。

1. **Project エンドポイント** (例: `https://your-foundry.azure.com`) と **API キー**を入力します。
2. 認証方法を選択してください: **キーレス** (推奨)またはAPIキー。 詳細については、「[認証方法](https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-foundry-integration#authentication-methods)」を参照してください。
3. 接続を確認するために「Validate」を選択してください。
4. [ **保存] を** 選択してオンボードを完了します。 保存を選択する前に、リソースを正しく検証する必要があります。

***注:*** MDASHはデフォルトで ***標準*** スキャン構成を使用しています。 推奨されているスキャン構成はMAI Cyber(プレビュー)です。 オンボーディング時にMAI Cyber(プレビュー)を選択するか、スキャン設定を後で変更できます。

### 手順 4: AI スキャンを設定する

#### リモート スキャン (推奨)

Note

GitHubやAzure DevOpsコネクタは、コードネームMDASHのオンボーディング前後に作成できます。

GitHubやAzure DevOpsコネクタを作成し、SCM組織を接続し、ローカルインストールせずにDefenderポータルを通じてオンデマンドスキャンをトリガーします。

SCMコネクタを作成するには、Microsoft Defenderポータルへのアクセス権とコネクタ管理権限が必要であり、Microsoft Entra IDで**グローバル管理者**または**セキュリティ管理者**の役割を持っている必要があります。 また、接続したいGitHub組織の組織**所有者**、Azure DevOps組織の**Projectコレクション管理者**の役割も持っている必要があります。

1. GitHub組織をつなぐための[GitHubコネクタを作成する](https://learn.microsoft.com/ja-jp/security-exposure-management/create-github-connector)か、Azure DevOps組織をつなぐための[Azure DevOpsコネクタを作成する](https://learn.microsoft.com/ja-jp/security-exposure-management/create-azure-devops-connector)こともできます。
2. オンボードされたリポジトリの[オンデマンド エージェント スキャンをトリガー](https://learn.microsoft.com/ja-jp/security-exposure-management/trigger-on-demand-scan)します。

#### Defender CLI

Defender CLI を使用してエージェント コード セキュリティをオンボードするには、Microsoft Entra IDの**グローバル管理者**または**セキュリティ管理者**ロールが必要です。

1. [Defender CLI のセットアップ](https://learn.microsoft.com/ja-jp/security-exposure-management/defender-cli-authentication)
2. [Defender CLIをインストールして実行してください](https://learn.microsoft.com/ja-jp/security-exposure-management/defender-cli)。

### ステップ5:セキュリティ調査結果の確認

スキャンが完了した後、[Microsoft Defenderポータル](https://security.microsoft.com)でセキュリティ結果を確認できます。

詳細については、 [Codename MDASH - Agentic コード スキャナー イニシアチブに関するページ](https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-initiative)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/ai-code-security-overview"} -->
## Codename MDASH の概要 - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/ai-code-security-overview
- Summary: Codename MDASH - Agentic コード スキャナーがマルチモデル エージェント AI システムを使用して、従来の静的分析以外の深さと精度でコードの脆弱性を検出する方法について説明します。

コードネームMDASHは、Microsoft Defender内のエージェントコードスキャナーで、マルチモデルのエージェントAIシステムを用いて、セキュリティおよびエンジニアリングチームがかつてないほどの深さと精度でコードの脆弱性を検出・修正するのを支援します。

### ライセンス要件

プレビュー中にコードネーム MDASH を使用するには、組織が Microsoft Defender XDR へのアクセスを提供するプランを持っている必要があります。 対象プランの完全な一覧については、[Microsoft Defender XDR ライセンス要件](https://learn.microsoft.com/ja-jp/defender-xdr/prerequisites#licensing-requirements)をご覧ください。

ライセンス要件を満たしても、コードネーム MDASH へのアクセスが自動的に付与されるわけではありません。 また、Microsoftの顧客適格要件を満たし、プレビューに参加するための承認を得る必要があります。

### どのように機能するのか

このサービスでは、特殊な AI エージェントが協力して脆弱性を見つけ、検証し、証明するマルチステージ エージェント パイプラインを使用します。

- **準備** — システムはコールグラフ分析とコード複雑度指標を用いてリスクごとにファイルをランク付けし、脆弱性を含む可能性が最も高い関数を優先します。
- **スキャン** — 100以上の専門AIエージェント(例:インジェクション監査、メモリ安全監査、認証バイパス監査)が複数のLLMを用いてランク付けコードを解析します。 各エージェントは、特定の脆弱性クラスを対象とします。
- **検証** — システムは言語サーバープロトコル(LSP)サーバーを通じて汚染解析とタイプ解決を使用します。 マルチモデルのエージェント主導のディベートにより、信頼度が高まり、偽陽性が排除されます。
- **Dedup** — システムは重複した検出結果を統合し、最終的に一意で対処可能な脆弱性のセットを生成します。

### 主な特徴と能力

| Capability | 説明 |
| --- | --- |
| AI を利用した脆弱性検出 | コードリポジトリをマルチモデルのエージェントパイプラインに提出し、従来のパターンマッチング静的分析よりも深い脆弱性を特定します。 |
| 詳細な信頼度評価 | 各発見に信頼度スコアを付け、チームが正確に優先順位をつけられるようにします。 |
| AI によって生成されたコードの修正 | Defender CLIの`defender fix`コマンドを使って、スキャン結果から直接コード修正を生成・適用します。 |
| Defender ポータルでの一元化された結果 | 組織全体の追跡とトリアージのために、結果を Microsoft Security Exposure Management に公開します。 |
| デプロイメントと開発者統合 | コネクターを使ってGitHubやAzure DevOpsに直接接続し、ローカルまたはDefender CLI経由でCI/CD内でオンデマンドスキャンをトリガーし、専用のエージェントスキルを使ってAIコーディング環境と統合します。 |

### 言語サポート

MDASHはファイルの拡張子に基づいてプロジェクトの言語を自動的に検出し、以下の言語における脆弱性を検出するために専用の言語固有のサブエージェントを使用します。

| Language | ファイル拡張子 |
| --- | --- |
| Java | `.java` |
| C/C++ | `.c`、 `.h`、 `.c.in`、 `.cc`、 `.cpp`、 `.cxx`、 `.hh`、 `.hpp` |
| C# | `.cs` |
| JavaScript\*\* / TypeScript | `.js`、 `.mjs`、 `.cjs`、 `.ts`、 `.tsx`、 `.mts` \*\*最小化されたJavasciptは現在MDASHがサポートする言語から除外されています。 |
| Python | `.py`、`.pyw` |

### ジェネラリスト サブエージェントがサポートする追加の言語

リポジトリに追加の一般的なファイルタイプがある場合、MDASHは汎用脆弱性発見サブエージェントを使ってこれらのファイルをスキャンし、スキャン品質は異なります。

| Language | ファイル拡張子 |
| --- | --- |
| Objective-C | `.m` |
| Objective-C++ | `.mm` |
| Go | `.go` |
| コトリン | `.kt`、`.k`、`.kts` |
| PHP | `.php`、 `.phtml`、 `.inc`、 `.module`、 `.install`、 `.theme` |
| Ruby | `.rb` |
| Rust | `.rs` |
| Swift | `.swift` |
| ジグ | `.zig` |

### 必要条件

- 前提条件については、「 [エージェント コード セキュリティの設定](https://learn.microsoft.com/ja-jp/security-exposure-management/ai-code-security-onboarding)」を参照してください。
- 権限については「 [セキュリティ態勢 – AIコードスキャン](https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details#security-posture--ai-code-scan)」をご覧ください。

### 許可リスト

次のドメインは、CLI を実行しているマシンまたはパイプラインから到達可能である必要があります。

**`defender scan ai-scan` に必要**

- `*.cli.dfd.security.azure.com`
- `*.blob.core.windows.net`
- `*.azurefd.net`
- `*.login.microsoftonline.com`
- `*.graph.microsoft.com`
- `aspm-data-externalapi-prd.security.aspm.microsoft.com`
- `*.aspm.security.cloud.microsoft.com`

**GitHub Actions (OIDC) に必須**

- `*.token.actions.githubusercontent.com`

**Required for Azure Pipelines (OIDC)**

- `*.dev.azure.com`

**テレメトリに推奨**

- `*.in.applicationinsights.azure.com`
- `*.dc.services.visualstudio.com`

**任意**

- `*.aka.ms`

**`scan fs` に必要**

- `*.ghcr.io`
- `*.public.ecr.aws`
- `*.registry-1.docker.io`
- `*.auth.docker.io`

### クラウドとリージョンのサポート

Codename MDASH は、以下に挙げる Azure 商用クラウドの以下の地理的地域で利用可能ですが、**Microsoft Foundry の統合は、Azure OpenAI Responses API もサポートしている Azure リージョンでのみサポートされています。**Microsoft Foundry を Codename MDASH と統合する前に、選択した Azure リージョンが Responses API をサポートしていることを確認してください。 サポートされているリージョンの最新一覧については、「[Azure OpenAI Responses API を使用する](https://learn.microsoft.com/ja-jp/azure/foundry/openai/how-to/responses?tabs=python#supported-regions)」もご参照ください。

| 地理学 | Region | Azure リージョン識別子 |
| --- | --- | --- |
| アメリカ合衆国 | 米国 | `westus`､`centralus`、`eastus`、`eastus2`、`westus3`、`northcentralus`、`southcentralus` |
| ヨーロッパ | ヨーロッパ | `swedencentral`、 `francecentral`、 `westeurope`、 `germanywestcentral`、 `italynorth`、 `spaincentral`、 `polandcentral`、 `norwayeast` |
| 英国 | イギリス | `uksouth` |
| オーストラリア | Australia | `australiaeast` |
| IND | India | `southindia` |
| CH | Switzerland | `switzerlandnorth`、`switzerlandwest` |
| UAE | アラブ首長国連邦 | `uaenorth` |

Note

UAE では現在、MDASH CLI スキャンのみがサポートされています。

#### オプションのMAIサイバーモデル統合

Codename MDASHはMicrosoft Foundryを通じて**MAI Cyberモデル**とのオプション統合をサポートしています。

**MAIサイバーモデルは、コードネームMDASHの使用に必須ではありません。** 顧客は、MAI Cyber モデルを展開または構成することなく、codename MDASH の標準スキャン機能を利用できます。

MAI Cyber 統合を有効にすることを選択したお客様向けに、このモデルは以下の Microsoft Foundry リージョンで利用可能です:

- Australia
- Brazil
- Canada
- France
- Germany
- India
- Italy
- Japan
- 韓国
- Norway
- Poland
- Singapore
- 南アフリカ
- Spain
- Sweden
- Switzerland
- アラブ首長国連邦
- イギリス
- 米国
- 西ヨーロッパ
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/armis-data-connector"} -->
## armis OT データ コネクタを Microsoft Security Exposure Management に統合する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/armis-data-connector
- Summary: Microsoft Security Exposure Management で Armis OT データ コネクタを設定する方法について説明します。

Armis OT データ コネクタを使用すると、Armis から Microsoft Security Exposure Management に OT データを取り込みます。

### Prerequisites

Armis OT データ コネクタを構成する前に、次の項目があることを確認します。

- [Microsoft Defender ポータルへのアクセス](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites)。
- [データ コネクタを管理するためのアクセス許可](https://learn.microsoft.com/ja-jp/security-exposure-management/configure-data-connectors#roles--permissions)。
- お客様のArmis **テナントのホスト名**、**クライアントID**、および**クライアントシークレット**。

### コネクタによって取得されたデータ

Armis OT データ コネクタは、次の資産とデバイスのプロパティを取得します。

- デバイス識別子
- デバイス名
- デバイス カテゴリ
- デバイスの種類
- ブランドまたはベンダー
- Model
- オペレーティング システムの詳細 (OS 名と OS バージョンを含む)
- ファームウェア バージョン
- シリアル番号
- サイトまたは場所
- ネットワーク インターフェイス
- 可視性情報
- 初回確認
- 最終表示日

### Armis OT データ コネクタを接続する

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **システム**&gt;**データ管理**&gt;**データ コネクタ**に移動します。
3. **統合コネクタで**、[カタログ] を選択**します**。
4. **[Armis**] を選択します。
5. [ **新しいインスタンスの追加] を選択します**。
6. [ **コネクタ名**] に、コネクタ インスタンスの名前を入力します。
7. [ **テナントホスト名]** に、 `http://` または `https://` プレフィックスを付けずに Armis テナントのホスト名を入力します。
8. [ **クライアント ID]** に、Armis のクライアント ID を入力します。
9. **[クライアント シークレット]** に、Armis のクライアント シークレットを入力します。
10. **次へ**を選択します。
11. **MSEM (Microsoft Security Exposure Management)** が選択されていることを確認します。
12. **次へ**を選択します。
13. コネクタの詳細を確認します。
14. **接続**を選択します。

### 接続を確認する

1. Microsoft Defender ポータルで、**System**&gt;**Data management**&gt;**Data コネクタ**に移動します。
2. **統合コネクタで**、[**個人用コネクタ**] を選択します。
3. Armis コネクタ インスタンスが接続状態で表示されることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/auto-fix-ai-vulnerabilities"} -->
## エージェント型コードの脆弱性を自動修正 - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/auto-fix-ai-vulnerabilities
- Summary: Defender CLI を使用して、エージェント コード スキャン結果から AI を利用したコード修正を生成する方法について説明します。

エージェント コード スキャンを実行した後、 `defender fix` を使用して、スキャン結果から AI を利用したコード修正を生成します。

### Prerequisites

開始する前に次の操作を実行してください。

- Defender CLI をインストールする。 [Defender CLI の設定を](https://learn.microsoft.com/ja-jp/security-exposure-management/defender-cli)参照してください。
- GitHub Copilot CLI をインストールします。 [CLI でのGitHub Copilotのインストールを](https://docs.github.com/en/copilot/github-copilot-in-the-cli/installing-github-copilot-in-the-cli)参照してください。
- 少なくとも 1 つのスキャンを完了し、SARIF 結果ファイルを取得します。 [エージェント コード スキャンの実行を](https://learn.microsoft.com/ja-jp/security-exposure-management/run-ai-code-security-scans)参照してください。

### 修正プログラムを適用する

結果を修正するには、SARIF 結果ファイルで次のコマンドを実行します。

```bash
defender fix ./defender-aiscan-<JOB_ID>.sarif
```

すべての重大度レベルで結果を修正するには、重大度のしきい値を指定します。 重大度しきい値以上の結果が含まれます。

```bash
defender fix ./results.sarif --severity low
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/classify-critical-assets"} -->
## Microsoft セキュリティ露出管理で重要な資産を確認して分類する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/classify-critical-assets
- Summary: Microsoft セキュリティ露出管理で重要な資産を管理する方法について説明します。

[Microsoft セキュリティ露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)は、ビジネスクリティカルな資産を安全かつ利用可能な状態に保ちます。 重要な資産は、SOC チームがorganizationのセキュリティ体制を改善するための取り組みに優先順位を付けるのに役立ちます。 重要な資産に焦点を当てることで、最も重要な資産がデータ侵害や運用の中断のリスクから保護されます。 この記事では、重要な資産を操作する方法について説明します。

### 資産の重要度

資産の重要度は、organizationの運用とセキュリティ体制に対する資産の重要性の尺度です。 これは、サイバーロール、運用コンテキスト、システムまたはサブシステムの組み合わせを反映しています。

[Image: 資産の重要度を示すフローチャートのスクリーンショット。]

資産は、次の 4 つのレベルの重要度に分類されます。

- **非常に高い** - 非常に高い重要度の資産は、ビジネスの存続と継続性に不可欠です。 彼らの侵害は致命的な結果をもたらす可能性があります。
- **高** - 重要度が高い資産は、組織の中核業務に不可欠です。 それらが侵害されると、重大な中断が発生する可能性があります。
- **中** - 重要度の中程度の資産は中程度の影響を与え、特定の機能やプロセスに影響を与える可能性があります。
- **低** - 重要度の低い資産は、侵害された場合のビジネス運用とセキュリティへの影響を最小限に抑えます。

[Image: 重要度レベルの図のスクリーンショット。]

資産の重要度に基づいて資産を理解して分類すると、セキュリティの取り組みに優先順位を付け、最も重要な資産が最高レベルの保護を確実に受けられるようにします。

影響分析とクラウン ジュエリー分析は、重要な資産を特定して優先順位付けするための不可欠な手法です。 国立標準技術研究所 (NIST) は、 [NIST IR 8179](https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.8179.pdf) に記載されている重要度分析のガイドラインを提供します。

また、NIST サイバーセキュリティ フレームワーク (CSF) 800-53 では、ID.AM-05 で説明されているように、資産管理と重要度分析に関するガイダンスも強調しています。これは、 https://csf.tools/reference/nist-cybersecurity-framework/v2-0/id/id-am/id-am-05/にあります。

注:

1 つの資産に複数の分類規則が適用される場合、重要度レベルが最も高いルールが優先されます。 この分類は、資産がそのルールの基準を満たさなくなるまで有効なままであり、その時点で自動的に次に適用される分類レベルに戻ります。

### 前提条件

開始する前に、Microsoft セキュリティ露出管理で重要な資産を操作するための次の要件を満たしていることを確認してください。

- 始める前に、Exposure Management における[重要資産管理](https://learn.microsoft.com/ja-jp/security-exposure-management/critical-asset-management)について学びましょう。
- 重要な資産を操作するために[必要なアクセス許可を確認](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites#permissions)します。
- セキュリティ テレメトリが MSEM ユース ケースをサポートするには、エンドポイントがバージョン 10.3740.XXXX 以降のMicrosoft Defender for Endpoint エージェントを実行している必要があります。 [Defender for Endpoint [What's New](https://learn.microsoft.com/ja-jp/defender-endpoint/windows-whatsnew)]\(Defender for Endpoint の新機能\) ページに記載されているように、最新のエージェント バージョンを使用することをお勧めします。

デバイスが実行されているエージェント のバージョンを次のようにチェックできます。

- 特定のデバイスで、C:\Program Files\Windows Defender 高度な脅威保護 の MsSense.exe ファイルを参照します。 ファイルを右クリックし、[プロパティ] を選択 **します**。 [**詳細**] タブで、ファイルのバージョンをチェックします。
- 複数のデバイスの場合、[次のように、高度なハンティング Kusto クエリ](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-query-language)を実行してデバイス センサーのバージョンをチェックする方が簡単です。

    `DeviceInfo | project DeviceName, ClientVersion`

### 重要な資産を確認する

重要な資産を次のように確認します。

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、[**Microsoft XDR &gt; ルール] &gt; [設定] &gt; [重要な資産管理**] を選択します。
2. [ **重要な資産管理** ] ページで、分類内の資産の数、資産がオンかオフか、重要度レベルなど、定義済みのカスタムの重要な資産分類を確認します。

    [Image: [重要な資産管理] ウィンドウのスクリーンショット。]

注:

**Assets &gt; Devices**&gt;および**重要資産の分類**で重要資産を確認することもできます。 さらに、 で&gt;イニシアチブを表示できます。

### 新しい定義済み分類を要求する

研究開発チームに新しい分類を提案することで、すぐに使用できる検出を拡大し、エコシステム全体に適用できる分類と役割を含めることができます。 これにより、製品が大幅に強化され、Microsoft はすべての作業を行います。

次のように、新しい定義済みの分類を要求します。

1. [ **重要な資産管理** ] ページで、[ **新しい分類の提案**] を選択します。
2. 表示する分類を入力し、[ **要求の送信**] を選択します。

### カスタム分類を作成する

カスタム分類を使用すると、ロールの割り当てロジックと重要度レベルを微調整して、organizationの重要度ポリシーに合わせて調整できます。 たとえば、特定のネットワーク内の資産や、既定とは異なる重要度レベルを持つ必要がある資産の種類を分類します。

次のようにカスタム分類を作成します。

1. [**重要な資産管理**] ページで、[**新しい分類の作成**] を選択します。
2. [ **重要な資産分類の作成** ] ページで、次の情報を入力して分類基準を設定します。

    - **名前** - 新しい分類名。
    - **説明** - 新しい分類の説明。
    - **クエリ ビルダー**
        - クエリ ビルダーを使用して、"特定の名前付け規則を持つすべてのデバイスを重要としてマークする" などの新しい分類を定義します。
        - デバイス、ID、またはクラウド リソースごとに定義されている 1 つ以上のブール型フィルターを追加します。

    [Image: 重要な資産分類を作成するページのスクリーンショット。]
3. 条件を設定したら、[ **次へ**] を選択します。
4. 次のページで、影響を受ける資産をプレビューし、重要度レベルを割り当てます。

注:

Microsoft Defender ポータルで、新しいカスタムクリティカルアセット分類を作成する場合、クエリ ビルダーは ID ベースのルールに対して Active Directory (AD) グループのみをサポートします。 現在、Microsoft Entra ID グループはサポートされていません。

### 重要な資産レベルを設定する

次のようにレベルを設定します。

1. [ **重要な資産管理** ] ページで、重要な資産分類を選択します。
2. [ **概要** ] タブで、目的の重要度レベルを選択します。
3. [**保存**] を選択します。

    [Image: 重要な資産管理の重要度編集機能のスクリーンショット。]

注:

重要なレベルは、デバイス インベントリで手動で設定できます。 資産間でクリティカル レベルを広範に適用できる重要度ルールを作成することをお勧めします。

### カスタム分類を編集する

カスタム分類を次のように編集します。

1. [ **重要な資産管理** ] ページで、変更する分類を参照します。 カスタム分類のみを編集または削除できます。
2. [ **編集]**、[ **削除]**、または **[オフ] を選択します**。

### 定義済みの分類に資産を追加する

1. [ **重要な資産管理** ] ページで、関連する資産分類を選択します。 [ **承認待ち]** 列は、自動分類のしきい値を満たせず、ユーザーの承認が必要な資産を含む分類を見つけるのに役立ちます。

    [Image: 資産管理インターフェイスの定義済みの分類のスクリーンショット。]
2. 現在重要と見なされている分類のすべての資産を表示するには、[資産] タブ **を** 選択します。
3. 分類に適合するがしきい値を超える資産を承認するには、[ **承認待ち]** を参照します。
4. 一覧表示されている資産を確認します。 追加するアセットの横にある **プラス** ボタンを選択します。

    注:

    **[承認待ち]** は、確認する資産がある場合にのみ表示されます。

    [Image: 資産管理の [保留中の承認] タブのスクリーンショット。]

重要度レベルを変更し、すべての資産の分類をオフにすることができます。 カスタム の重要な資産を編集および削除することもできます。

### 定義済みの分類から承認済み資産を削除する

1. [ **重要な資産管理** ] ページで、関連する資産分類を選択します。
2. 現在重要と見なされている分類のすべての資産を表示するには、[資産] タブ **を** 選択します。
3. 削除するアセットの横にある **[X** ] を選択します。

    [Image: 資産管理の [資産] タブのスクリーンショット。]

### 重要度で並べ替える

1. [ **デバイス** インベントリ] で [デバイス] を選択 **します**。
2. **重要度レベル**で並べ替えて、"非常に高い" レベルの重要度を持つビジネス クリティカルな資産を表示します。

    [Image: 重要度の並べ替えを示す [デバイス インベントリ] ウィンドウのスクリーンショット。]

### 重要な資産の推奨事項に優先順位を付ける

セキュリティに関する推奨事項の優先順位付けと重要な資産に焦点を当てる修復手順を支援するために、推奨事項に対して公開されている重要な資産の合計は、Microsoft Defender ポータルの [\[セキュリティに関する推奨事項](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-security-recommendation)] ページから確認できます。

公開されている重要な資産の合計を確認するには、[セキュリティに [関する推奨事項](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-security-recommendation) ] ページに移動します。

[Image: [セキュリティに関する推奨事項] ページの [重要な資産] 列のスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/codename-mdash-faq"} -->
## コードネーム MDASH - FAQ - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/codename-mdash-faq
- Summary: Codename MDASH - Agentic コード スキャナー Microsoft Defender についてよく寄せられる質問。

### Codename MDASH の機能

Codename MDASH は、Microsoftの自律コード セキュリティ チームによって構築された、Microsoft Securityマルチモデル エージェント スキャン システムです。 大規模な言語モデルを使用してソース コードを分析し、潜在的な悪用可能性の評価に役立ちます。 それは:ゼロデイとロジック欠陥の脆弱性を見つける自信を高めるのに役立ちます。は、コードの結果を実行時のデプロイ コンテキストと関連付け、実際の公開に優先順位を付けます。は、独立した AI モデルを使用して調査結果をクロスチェックし、悪用可能性の信頼性を高めるのに役立ちます。AI を使用して、結果を重大、重要、またはその他の重大度レベルにトリアージします。

### Codename MDASH は大まかにどう機能しますか?

有用なメンタル モデルは、コード ベースを受け取り、検証された結果をサポート証拠と共に出力する構造化されたパイプラインです。

- **準備**: 対象のソースコードを取り込み、言語認識型インデックスを構築し、過去のgitコミットを分析してグラフを作成することで攻撃対象面と脅威モデルをマッピングします。
- **スキャン**: 候補コードパスに対して専門の監査エージェントを実行し、仮説や証拠を含む候補となる検出結果を出力します。
- **検証:**第二のエージェント(ディベーター)が、各発見の到達可能性や悪用可能性に賛否を論じます。
- **Dedupe**: 意味的に同等な検出結果（例: パッチベースのグループ化）を折りたたみます。

### Codename MDASH はどのような種類の脆弱性を見つけるために設計されていますか?

ソースコード内の脆弱性、特にパターンマッチングでは検出が難しい深刻で複雑なバグ、すなわち解放後使用、二重解放、バッファオーバーフロー、ならびに悪用経路の特定に複数のファイル、呼び出し、分岐をまたいだ解析が必要となるその他のメモリ安全性の問題を対象としています。 これは、Windows、Hyper-V、Azure仮想化とインフラストラクチャ、Active Directory Domain Servicesなど、最も複雑なコード Microsoft ビルドの一部に適用されます。 静的分析や手動レビューに代わるものではありません。それは深い、推論可能な分析の層を追加します。

### 2026 年 5 月 12 日、Microsoftは新しい AI スキャン システムについて何を発表しましたか?

Microsoft発表されたエージェント型サイバー防御の進歩: Codename MDASH は、Windows カーネル TCP/IP スタックや IKEv2 サービスなどのコンポーネントの 4 つの重要なリモート コード実行の欠陥を含む、Windowsネットワークと認証スタック全体の限られた内部テスト シナリオの脆弱性を特定するのに役立ちました。 一部の単一モデルアプローチと比較して、codename MDASH は、フロンティアモデルと蒸留モデルのアンサンブル全体で多数の特殊な AI エージェントを調整し、悪用可能な脆弱性をエンドツーエンドで検出、議論、証明します。 これは、Microsoftエンジニアリング チームによって使用されており、現在プライベート プレビュー段階にある少数の顧客によってテストされています。

### Codename MDASH はシグネチャベースですか。また、ゼロデイ脆弱性を検出できますか。

Codename MDASH は署名ベースではありません。 これは、AI/LLM 推論を使用して、既知のシグネチャのデータベースではなく脆弱性パターンのコードを分析するように設計されています (ただし、分析を通知するために過去の CVE とパッチのナレッジ ベースに基づいています)。 このため、0 日間の脆弱性など、以前は不明だった脆弱性を特定するのに役立つ場合があります。 [詳しくはブログ告知をご覧ください](https://www.microsoft.com/security/blog/2026/05/12/defense-at-ai-speed-microsofts-new-multi-model-agentic-security-system-tops-leading-industry-benchmark/)。

### Codename MDASH はソース コードまたはコンパイル済みバイナリを分析しますか?

ソース コードで動作しますが、コンパイル済みのバイナリまたは JAR ファイルはサポートされていません。

### OT/PLC コードを含め、Codename MDASH はどのような言語と環境をサポートしていますか?

Codename MDASH は、一般的にコードベース間で動作します。 さまざまな役割と専門知識を持つ 100 を超えるエージェントがあり、産業用コントローラーや PLC (OT) で使用されるドメイン固有の言語を含め、言語や環境全体で専門知識を深めるために継続的に調整しています。 Codename MDASH は、新しいエージェントと専門知識を継続的に追加しています。 現在、個々のエージェントは、C、C++、Java、C# などの言語に関する特に深い専門知識を持つトレーニングを受けています。

### codename MDASH はWindowsでのみ使用できますか、それとも Mac と Linux でも機能しますか?

Defender CLI は、Windows、Mac、Linux で使用できます。

### Codename MDASH で複数のモデルが使用されている場合、結果はどのモデルが最適であるかによって決まりますか?

これが、アーキテクチャが設計によってモデルに依存しない理由です。 より優れたモデルが使用可能になると、Codename MDASH はパイプラインを再構築せずに統合できます。 ターゲット設定ロジック、検証ステージ、エージェント構成、およびproveインフラストラクチャは、すべてそのまま引き継がれます。 価値は特定のモデルではなく、そのオーケストレーションにあります。Codename MDASHがどのようにモデル出力を構造化し、結果を議論し検証し、仮説を確かな脆弱性へと変えるかです。

### Codename MDASH はどの AI モデルを使用しますか?

Codename MDASH では、お客様が Microsoft Foundry でアクセスをプロビジョニングするさまざまなモデルが使用され、使用されるモデルに対する可視性と透明性が提供されます。 これは設計上のマルチモデルであり、時間の経過と同時にモデルを切り替えることができます。 Microsoft Foundry を通じて、顧客は各モデルが消費するトークンの数を確認できます。

### 顧客は、独自のモデルまたはエージェント (BYOA) を選択または持ち込むことができますか?

現時点ではありません。 お客様は Foundry 内でサポートされているモデルから選択できますが、独自のモデルを持ち込むはできません。 さらに、Codename MDASH では、カスタム エージェント (BYOA) の作成またはインポートはサポートされていません。

### Codename MDASH は顧客環境を変更するか、修復しますか?

No. Codename MDASH は読み取り専用です。脆弱性を検出し、修復ガイダンスを使用して結果を生成しますが、環境を変更したり、修正プログラムを適用したり、PR を開いたり、独自に修復をプッシュしたりすることはありません。 修復は、開発者が開始する別の省略可能な手順です。 Defender CLI には、迅速な修復のためのコード変更を提案する**defender修正**オプションが含まれていますが、これらの変更は開発者が確認して承認する必要があります。

### Codename MDASH には、修正プログラム、PR、または修復ガイダンスと、どのような出力形式が用意されていますか?

はい。ガイダンスとして、自動変更ではありません。 結果は、ツールインジェストと豊富な HTML ビュー用のマシン読み取り可能な SARIF (静的分析結果交換形式) として提供され、各結果に対する人間が判読できる修復ガイダンスが提供されます。 どちらも、AI コード スキャン イニシアチブを使用して、Defender ポータルで確認できます。 別に、Defender CLI と GitHub Copilot を使用してローカル修正プログラムを生成できます。Codename MDASH は修正プログラムを自動的に適用しません。 お客様は、承認とマージの前に、提案された変更を確認して検証する必要があります。

### 自動修正ワークフローに必要な統合手順は何ですか。これは Foundry フローですか?

自動修正には、Defender CLI、GitHub Copilot CLI、および SARIF 出力を使用した完了したコード名 MDASH スキャンが必要です。 SARIF の結果を使用して、推奨されるコード修正をローカル リポジトリに生成します。 これは (Foundry フローではなく) 開発者が開始する別のフローであり、変更を確認して開発者が承認する必要があります。

### 顧客がGitHubを使用していない場合はどうしますか?

お客様は、任意の Git ベースのリポジトリをスキャンできます。このリポジトリはローカルに複製してスキャンをトリガーします。 ただし、自動修正では、ローカル コードの変更にGitHub Copilotが必要です。

### Codename MDASH は、単純なコード修正 (アーキテクチャの再設計や構造上の推奨事項など) を超えた修復を提供しますか?

Codename MDASH は、検出および検証エンジンです。 その修復はコード レベルであり、アーキテクチャではありません。 これにより、関連する結果をグループ化できるため、1 つの修正で対処でき、開発者レビュー用の新しいブランチで関数レベルの修正プログラムを生成するCopilot駆動型の自動修正が提供されます。

### Codename MDASH は、コード レベルの修正プログラム以外の代替修復戦略を提案できますか?

No.

### Codename MDASH は CI/CD パイプラインに統合できますか?

Yes. 対話型ログインを使用して Defender CLI を使用してローカルでスキャンするか、非対話型認証用のクライアント シークレットを使用して Entra アプリの登録を作成して CI/CD に統合します。 CI/CD 統合は、決定論的なビルド ブロック ゲートではなく、非同期のセキュリティ レビューに最適です。スキャンは実行時間が長く、AI ベースの分析は非決定論的であるためです。

### Codename MDASH を正しく設定するには、どのくらいの労力と専門知識が必要ですか?

お客様は、Codename MDASH のプライベート プレビューの利用規約に同意し、推論用に Foundry を構成し、スキャンを実行するための CLI をダウンロードするか、GitHub リポジトリを接続して Defender ポータルからスキャンを開始します。 これには、セキュリティ管理者、開発者、DevOps チーム全体の専門知識が必要です。

### Codename MDASH は、継続的な使用に適しているか、定期的/バッチ分析にのみ適していますか?

一定の期間はありません。 スキャン時間は、コードベースのサイズ (コード行)、プログラミング言語、リポジトリの複雑さ、生成された結果の数によって異なります。 スキャンは実行時間が長く、非同期的に実行できます。

### Codename MDASH はオンプレミスとクラウドのコード リポジトリをサポートしていますか?

はい。どちらもサポートされています。 現在の検証フェーズでは、スキャンしたリポジトリをスキャナーを実行しているテスト マシンに複製する必要があります。

### 評価を実行するには、リポジトリへの読み取り専用アクセスで十分ですか?

Yes.

### 現在のスケール制限は何ですか?

リポジトリあたり約 256 MB (変更される可能性があります)。 この段階では、テナントごとに 1 回の同時スキャンが行われます (変更される可能性があります。環境によって異なる場合があります)。 容量はプライベート プレビューの主な制約です。スキャンは、品質を保護するために意図的にレート制限されます。

### 顧客データはどこで処理および保存されますか (データ所在地)

顧客のソースコードとスキャン結果は、顧客の Defender XDR テナント内に、そのテナントと同じリージョンで、保管時に暗号化された状態で保存されます。 このデータは同じリージョンで処理され、コード名 MDASH を Microsoft Foundry エンドポイントに接続するときに、お客様が指定したリージョンでソース コードに対する推論が実行されます (該当するサービス条件に従います)。

### Codename MDASH は、Microsoftのデータ保護補遺 (DPA) でカバーされていますか? 逸脱や除外はありますか?

プライベート プレビューでは、削除が組み込まれた DPA の **[プレビュー** ] セクションが適用されます。 特定のリテンション期間と削除タイムラインについては、個別に説明します。

### アップロードされたデータの分類方法: キャッシュ、永続、またはバックアップ

永続的

### コンプライアンス承認を得るために、Microsoft が詳細または冗長なログ記録を有効にしているかどうかを把握する必要があります。 その場合、どのようなデータがキャプチャされ、どこで処理され、どのように保持または保護されますか?

Codename MDASH は、監査証跡を使用してアクティビティをログに記録します。 スキャン ライフサイクル (CLI オンボード、Foundry 接続/切断、スキャンの開始/キャンセル/アップロード/表示/エクスポート)、タイムスタンプ、ユーザー、クライアント IP、スキャン ID、コード ターゲット、ソース サーフェス、結果を含む特権ユーザーアクションをキャプチャします。 ソース コードはログに記録されません。 監査イベントは、顧客の Entra テナント ログに残ります (Microsoft Purview経由で照会されます)。

### ライセンスの前提条件は何ですか? Codename MDASH はどのようにライセンスされますか?

お客様は、対象となるMicrosoft Defender XDR プランを持っている必要があります。Codename MDASH は、Microsoft Defender ポータルを使用して有効にして構成する必要があります。 対象ライセンスを通じてDefender XDRアクセス権を持つお客様は、MDASH に参加する資格があります。

### GPT-5.3-Codex がお使いの Microsoft Foundry リージョンで利用できない場合はどうなりますか?

Codename MDASHはGPT-5.3-Codexが利用できない場合、自動的にGPT-5.4を使用します。 GPT-5.3-Codex を導入したり、フォールバックを手動で設定したりする必要はありません。 この動作は、コードネーム MDASH が利用可能なすべての地域でサポートされています。 このフォールバックはGPT-5.3-Codexが利用できない場合のみ適用されます。 これはモデルのスロットリングや実行時の障害には適用されません。 スキャンにはGPT-5.4およびGPT-5.4-Miniが必要です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/configure-data-connectors"} -->
## Microsoft Security Exposure Management でデータ コネクタを構成する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/configure-data-connectors
- Summary: Microsoft Security Exposure Management でデータ コネクタを構成する方法について説明します。

Microsoft Security Exposure Management のデータ コネクタは、現在プレビュー版として提供されています。 一般提供時の価格を含む詳細は、「 [データコネクタの概要](https://learn.microsoft.com/ja-jp/security-exposure-management/overview-data-connectors)」を参照してください。

Important

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載されている情報に関して、明示または黙示を問わず、一切の保証を行いません。

[Microsoft Security Exposure Management は](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)、すべてのデジタル資産にわたるセキュリティ体制データを統合することで、アタック サーフェスを把握し、リスクが最も高い領域にセキュリティ対策を集中できるようにします。 Microsoft Defender for Endpoint、Microsoft Defender for Identity、Microsoft Defender for Cloud、Microsoft Entra ID などの Microsoft セキュリティ製品からのデータは、自動的に取り込まれ、露出管理内で統合されます。 さまざまな外部データ ソースに接続することで、このデータをさらに強化および拡張できます。

### 前提条件

外部データ コネクタを Microsoft セキュリティ露出管理に統合するには、次の前提条件が必要です。

#### ロールと権限

データ コネクタを接続および切断するためのフル アクセスには、次のいずれかのMicrosoft Entra ID ロールが必要です。

- グローバル管理者 (読み取りおよび書き込みアクセス許可)
- セキュリティ管理者 (読み取りおよび書き込みアクセス許可)
- セキュリティ オペレーター (読み取りアクセス許可と制限付き書き込みアクセス許可)

コネクタの状態を表示するには、次のいずれかのロールを使用します。

- グローバル閲覧者（読み取り権限）
- セキュリティ閲覧者 (閲覧アクセス許可)

また、次のアクセス許可を使用して [Microsoft Defender の統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) を利用することもできます。 - **露出管理 (読み取り)**: 露出管理エクスペリエンスへの読み取り専用アクセス - **露出管理 (管理)**: 露出管理エクスペリエンスを管理するためのフル アクセス - **コア セキュリティ設定 (管理)**: ベンダー構成の接続または変更を行うための設定 ([承認と設定] カテゴリにあります)

アクセス許可レベルの詳細については、「[前提条件とサポート」の](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites)「アクセス許可」と、使用可能なアクセス許可の完全な一覧Microsoft Defender[統合 RBAC](https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details) で確認できます。

### 接続を確立する

サポートされている外部製品との接続を確立するには、次の手順に従います。

注:

**OTデータコネクタは**、Microsoft Defenderポータル内で異なるセットアップフローを使用します。 Armis、Dragos、または Forescout を構成するには、 [OT データ コネクタ](https://learn.microsoft.com/ja-jp/security-exposure-management/ot-data-connectors)を参照してください。

1. 外部データ コネクタに該当する前提条件の手順を完了します。 各コネクタには、有効な資格情報を設定し、接続を作成するための次の明示的な手順があります。

    - [ServiceNow CMDB](https://learn.microsoft.com/ja-jp/security-exposure-management/servicenow-data-connector)
    - [Qualys VM](https://learn.microsoft.com/ja-jp/security-exposure-management/qualys-data-connector)
    - [Rapid7 VM](https://learn.microsoft.com/ja-jp/security-exposure-management/rapid7-data-connector)
    - [Tenable](https://learn.microsoft.com/ja-jp/security-exposure-management/tenable-data-connector)
    - [Armis](https://learn.microsoft.com/ja-jp/security-exposure-management/armis-data-connector)
    - [ドラゴス](https://learn.microsoft.com/ja-jp/security-exposure-management/dragos-data-connector)
    - [フォアスカウト](https://learn.microsoft.com/ja-jp/security-exposure-management/forescout-data-connector)
    - [Wiz](https://learn.microsoft.com/ja-jp/security-exposure-management/wiz-data-connector)
    - [Palo Alto Prisma](https://learn.microsoft.com/ja-jp/security-exposure-management/palo-alto-prisma-data-connector)
2. [露出管理] ナビゲーションの **[データ コネクタ]** に移動します。
3. 外部コネクタ カタログから、選択したデータ コネクタで **[接続]** を選択します。
4. サイド ペインが開き、関連する接続の詳細情報が表示されます。 必須フィールドに入力し、**[接続]** を選択します。
5. データ コネクタが接続され、外部ソースからのデータの取り込みを開始します。

注:

データ コネクタが構成された後、コネクタ データがすべてのエクスペリエンスに反映されるまでに数時間かかる場合があります。

### 許可リストの IP アドレス

露出管理と外部製品の間の接続を正常に行うには、特定の Microsoft IP アドレスを許可リストに追加する必要がある場合があります。

これらの許可リストの手順は、外部製品でMICROSOFT IP アドレスを許可する必要がある場合に、OT データ コネクタを含む外部データ コネクタに適用されます。

必要な IP アドレスを取得し、外部製品で構成するには、次の手順に従います。

1. IP アドレスを特定します。
    1. "Scuba" にあるパブリック IP 範囲から許可リスト用の IP の一覧を取得してコピーします。こちらを参照してください: [公式の Microsoft ダウンロード センターから Azure IP 範囲とサービス タグ - パブリック クラウドをダウンロードする](https://www.microsoft.com/download/details.aspx?id=56519)
2. 外部製品の構成設定にアクセスします。
    1. 外部製品の管理ポータルまたは構成ポータルにサインインします。
    2. ネットワーク設定またはセキュリティ設定を管理できるセクションに移動します。
3. 許可リストに IP アドレスを追加します。
    1. 許可リストを見つけます。
    2. 手順 1 で取得した IP アドレスを入力します。
    3. 変更を保存して許可リストを更新します。
4. 接続を確認します。
    1. 許可リストを更新した後、外部製品とシステム間の接続が成功したことを確認します。
    2. エラー メッセージまたは接続の問題を確認し、許可リストに記載されている IP アドレスが正しく構成されていることを確認します。
5. トラブルシューティング:
    1. 問題が発生した場合は、IP アドレスをダブルチェックし、正しく入力されていることを確認します。
    2. その他のトラブルシューティング手順については、外部製品のドキュメントを参照するか、サポート チームにお問い合わせください。

各外部製品の IP アドレスの許可に関する具体的な手順については、それぞれのドキュメントまたはサポート リソースを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/create-azure-devops-connector"} -->
## エージェント型コード セキュリティ用の Azure DevOps コネクタを作成する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/create-azure-devops-connector
- Summary: Azure DevOps組織をMicrosoft Defenderに接続し、リポジトリ全体でリモートのオンデマンド エージェント型コード スキャンを有効にしましょう。

Azure DevOps(ADO)コネクターは、Azure DevOpsをソースコード管理(SCM)プラットフォームとして使用する組織向けのエージェント型コードセキュリティの推奨オンボーディングパスです。 シンプルなフローで Azure DevOps 組織に接続し、その組織のリポジトリをオンボードできます。 リポジトリをオンボードした後は、オンボードされたリポジトリのリモート オンデマンド エージェント スキャンをトリガーできます。

### 前提条件

コネクターを成功裏に認可または再認可するには、以下のすべての権限が必要です:

- Microsoft Entra ID で少なくとも**セキュリティ管理者**ロールを持つ、Microsoft Defender ポータルへのアクセス権
- 接続対象の各 Azure DevOps 組織における**プロジェクト コレクション管理者**のロール (**組織の設定**&gt;**セキュリティ**&gt;**権限**)。
- 各Azure DevOps組織(**組織設定** **ユーザー**)における&gt;または**基本 + テスト プラン**のアクセス レベルです。 **ステークホルダー** のアクセスレベルは不十分です。

Microsoft Defender Codeアプリもテナント内でプロビジョニングされている必要があります。 以下の条件が満たされている場合のみ、プロビジョニングスクリプトをスキップできます:

- 御社はMicrosoft 365 E5ライセンスを持っています。 アプリはMDASHのオンボーディング時に自動的にプロビジョニングされます。
- Azure DevOps組織のテナントはDefenderのテナントと同じです。

そうでなければ、Azure DevOpsコネクタを作成する前にプロビジョニングスクリプトを実行してください。 詳細については、[Microsoft Defender Code script for Azure DevOps connector](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-defender-code-script-azure-devops-connector) をご覧ください。

Note

同じAzure DevOps組織がすでにAzureポータルのAzure DevOpsコネクタで接続されていて、Defenderポータル経由で接続したい場合は、まずAzureポータルコネクタを切断してください。

AzureポータルのAzure DevOpsコネクタが切断されると、そのコネクタに関連付けられたMicrosoft Defender for DevOpsセキュリティ機能は利用できなくなります。 影響を受ける機能に関する情報は、「 [サポートおよび前提条件](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/devops-support)」をご覧ください。

### 手順 1: テナントを準備する

Azure DevOpsコネクタ作成フローにアクセスする前に、テナント内でCloud Securityを準備しておく必要があります。

Defender テナントで Cloud Security が既にアクティブ化されている場合、アクションは必要ありません。 **「テナントの準備」**オプションは表示されず、直接コネクタの作成に進めます。

テナントが Defender ポータルで Cloud Security を使用していない場合:

1. **クラウド セキュリティ**&gt;**Overview** に移動します。
2. **テナントを準備する** を選択します。
3. テナントの準備状況を確認する。

### 手順 2: コネクタ ウィザードを開く

Defender ポータルで、**MDASH イニシアチブ**&gt;**設定**に移動します。 MDASH イニシアティブへのアクセスの詳細については、「 [エントリ ポイント](https://learn.microsoft.com/ja-jp/security-exposure-management/ai-code-security-onboarding)」を参照してください。

- **[エージェント型コード スキャン管理]** で **[ソース コード環境]** の横にある **[別のものを追加]** を選択してから **Azure DevOps** *を選択します。***Azure DevOps*****コネクター フローにリダイレクトされます。***
- 必要に応じて、コネクタ名を入力します。 空白のままにすると、既定の名前が自動的に割り当てられます。
- **次へ**を選択します。

### 手順 3: アクセスとアクセス許可を構成する

コネクタは、次の 2 つのアクセス許可レベルを公開します。

- **読み取り** — 既定で選択されており、削除できません。 Defender for DevOpsがAzure DevOpsリポジトリをスキャンし、変更を加えずにセキュリティ上の問題を特定できるようにします。
- **書き込み** — 既定で選択され、省略可能です。 プルリクエストの作成など、書き込みアクセスが本質的に必要となる限られたAzure DevOps操作にのみ必要です。

#### 読み取り権限

読み取りアクセスには、次のものが含まれます。

- ソース コードとリポジトリのメタデータ
- パイプラインとサービス接続
- 接続された組織やプロジェクト間でのセキュリティ関連シグナル

#### 書き込みアクセス（任意）

書き込みアクセスにより、Defender for DevOpsはリポジトリでアクションを実行し、結果を開発者ワークフローに統合できます。 このアクセスには、次の機能が含まれます。

- AI生成の修正を含むプルリクエストを作成してください
- リメディエーションフローの一環としてリポジトリの内容やメタデータを更新する

Note

書き込みアクセスは任意であり、Defender が情報を作成、更新、または Azure DevOps リポジトリに書き戻す必要がある場合にのみ必要です。 セキュリティ スキャンと検出のシナリオには、読み取りアクセスで十分です。

アクセス許可の選択を確認し、[ **次へ**] を選択します。

### ステップ4: 承認と構成

DevOpsセキュリティアプリにAzure DevOpsリソースへのアクセス権限を与え、オンボーディングする組織を選択します。

1. **Entra IDを認証する**を選択します。
2. サインインダイアログで、ターゲットとなるAzure DevOps組織に**Project Collection Administrator**があるアカウントを選択します。
3. 承認が成功すると、ウィザードはそのアカウントで発見されたすべてのAzure DevOps組織と、それぞれのプロジェクト数を表示します。
4. 導入したい組織を選択し、**次へ**を選びます。

Note

発見した組織の一部を選択できます。 選択されていない組織は無視され、後でコネクターを編集することで追加できます。

### 手順 5: 確認してアクティブ化する

[ **確認と終了]** ページには、フローの概要が表示されます。

- コネクタの表示名
- 導入中のAzure DevOps組織一覧(プロジェクト数付き)
- アクセスおよび権限の範囲(**読み取り** および選択された場合は **書き込み**)

[ **アクティブ化] を** 選択してコネクタをアクティブにします。

Azure DevOpsコネクタを有効化すると、オンボーディングされたリポジトリに対してオンデマンドのagentic スキャンを最大1時間以内に実行できるようになります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/create-github-connector"} -->
## エージェント コード セキュリティ用のGitHub コネクタを作成する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/create-github-connector
- Summary: GitHub組織をMicrosoft Defenderに接続して、リポジトリ全体のリモート オンデマンド エージェント コード スキャンを有効にします。

GitHub コネクタは、エージェント コード セキュリティに推奨されるオンボード パスです。 これにより、GitHub組織を接続し、簡単なフローを通じてリポジトリをオンボードできます。 リポジトリをオンボードした後は、オンボードされたリポジトリのリモート オンデマンド エージェント スキャンをトリガーできます。

### Prerequisites

- コネクタを作成および管理するために、Microsoft Entra IDのセキュリティ**管理者**ロールを少なくとも持つMicrosoft Defender ポータルにアクセスします。
- 接続したいGitHub組織の**Organization Owner**ロール。

Note

同じGitHub組織が既にAzure ポータルのGitHub コネクタを介して接続していて、Defender ポータル経由で接続する場合は、最初にAzure ポータル コネクタを切断します。

>
> Azure ポータルの GitHub コネクタが切断されると、そのコネクタに関連付けられている Microsoft Defender for DevOps セキュリティ機能は使用できなくなります。

Defender for DevOpsセキュリティのサポートと前提条件については、「[サポートと前提条件](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/devops-support)」を参照してください。

### 手順 1: テナントを準備する

GitHub コネクタの作成フローにアクセスするには、テナントでクラウド セキュリティを準備する必要があります。

Defender テナントで Cloud Security が既にアクティブ化されている場合、アクションは必要ありません。 [**テナントの準備]** オプションは表示されません。GitHub コネクタの作成に直接進むことができます。

テナントが Defender ポータルで Cloud Security を使用していない場合:

1. **クラウド セキュリティ**&gt;**Overview** に移動します。
2. **テナントを準備する** を選択します。
3. テナントの準備状況を確認する。

### 手順 2: コネクタ ウィザードを開く

1. Defender ポータルで、MDASH Initiative &gt;**Settings** に移動します。 MDASH イニシアティブへのアクセスの詳細については、「 [エントリ ポイント](https://learn.microsoft.com/ja-jp/security-exposure-management/ai-code-security-onboarding)」を参照してください。

- **Agentic のコードスキャン管理**で、**ソースコード環境**の横にある**別の環境を追加**を選択し、**GitHub** *を選択します。***GitHub*****コネクタのフロー***にリダイレクトされます。
- 必要に応じて、コネクタ名を入力します。 空白のままにすると、既定の名前が自動的に割り当てられます。
- **次へ**を選択します。

### 手順 3: アクセスとアクセス許可を構成する

コネクタは、次の 2 つのアクセス許可レベルを公開します。

- **読み取り** — 既定で選択されており、削除できません。 Defender for DevOpsがリポジトリをスキャンし、変更を加えずにセキュリティの問題を特定できるようにします。
- **書き込み** — 既定で選択され、省略可能です。 GitHub Issue の作成とプル リクエストの作成を有効にします。

#### 読み取り権限

読み取りアクセスには、次のものが含まれます。

- ソース コードとリポジトリのメタデータ
- アクション、環境、デプロイメント
- コミットの状態とマージ キュー
- パッケージ、ページ、リポジトリ プロジェクト
- アドバイザリやシークレットを含むセキュリティ関連のデータ

#### 書き込みアクセス（任意）

書き込みアクセスにより、Defender for DevOpsはリポジトリでアクションを実行し、結果を開発者ワークフローに統合できます。 このアクセスには、次の機能が含まれます。

- 問題と pull request の作成と更新
- チェック結果とセキュリティ検出結果を投稿
- Dependabot とシークレット スキャン アラートを管理する
- リポジトリのメタデータとプロパティを更新する
- セキュリティ イベントと成果物を書き込む

Note

書き込みアクセスは省略可能であり、Defenderが情報を作成、更新、またはGitHub リポジトリにポストバックする必要があるシナリオでのみ必要です。 セキュリティ スキャンと検出のシナリオには、読み取りアクセスで十分です。

アクセス許可の選択を確認し、[ **次へ**] を選択します。

### 手順 4: GitHub アプリを承認してインストールする

1. **インストール**を選択します。 GitHub OAuth ダイアログが開きます。
2. GitHubにサインインし、オンボードする組織を選択します。
3. GitHubアプリのインストール画面で、インストールを確認します。 ダイアログが閉じます。
4. 成功の確認が表示されたら、[ **次へ**] を選択します。

Note

GitHub アプリは、Azure ポータルのGitHub コネクタを介して既に接続されているGitHub組織にインストールできません。 このような組織を選択すると、エラーが発生します。 Defender ポータルで同じGitHub組織に接続するには、まず、Azure ポータルで既存のコネクタを削除する必要があります。

### 手順 5: 確認してアクティブ化する

[ **確認と終了]** ページには、フローの概要が表示されます。

- コネクタの名前
- アクセス許可スコープ
- オンボードされているGitHub組織の名前
- オンボードされるリポジトリの数

[ **アクティブ化] を** 選択してコネクタをアクティブにします。

GitHub コネクタをアクティブ化すると、オンボードされたリポジトリのオンデマンド エージェント スキャンをトリガーする機能が、最大 1 時間以内に使用できるようになります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/critical-asset-management"} -->
## Microsoft セキュリティ露出管理の重要な資産管理の概要 - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/critical-asset-management
- Summary: Microsoft セキュリティ露出管理の重要な資産管理について説明します。

[Microsoft セキュリティ露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)は、デバイス、ID、クラウド リソースなど、すべてのドメインでビジネスクリティカルな資産の識別と優先順位付けを効率化し、リスク マネージャーと SOC チームが最も重要な作業に集中し、攻撃面の全体的なリスクを軽減できるようにします。 Defender ポータルでの Defender for Cloud の統合により、資産分類では、エンドポイント、クラウド環境、外部攻撃面にまたがる統合されたインベントリがカバーされるようになりました。 資産分類は、組織のコンテキストを反映するように手動で微調整できる独自の分類子によって駆動されます。 この記事では、Critical Assets Protection フレームワーク内で資産の識別と分類に使用される基盤となるメカニズムについて詳しく説明します。

- Microsoft Defenderは、重要な資産を自動的に検出して分類し、識別を合理化し、即時保護を有効にします。
- セキュリティ チームは、セキュリティ調査、態勢の推奨事項、修復手順に優先順位を付けて、重要な資産とシステムに最初に焦点を当てることができます。

Tip

Microsoft Defender XDRのアラートまたはインシデント調査からここに到着した場合、重要な資産情報は、影響を受けるデバイス、ID、またはクラウド リソースがビジネス クリティカルとして分類されているかどうかを示します。 クリティカルとしてマークされたアセットは、Defender ポータルにクラウン インジケーターと共に表示されます。 分類を表示または調整するには、**Microsoft Defender ポータル**の &gt;[重要な資産](https://security.microsoft.com)] に移動します。 分類を管理するには、「 [重要な資産の確認と分類」を](https://learn.microsoft.com/ja-jp/security-exposure-management/classify-critical-assets)参照してください。 Microsoft Defender for Cloudでクラウド資産を管理する場合は、[Microsoft Defender for Cloudの重要な資産保護に関するページを](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/critical-assets-protection)参照してください。

### 定義済みの分類

セキュリティ露出管理では、統合インベントリ全体でデバイス、ID、クラウド リソースを含む資産に対する定義済みの重要な資産分類のすぐに使用できるカタログが提供されます。 定義済みの分類には、次のものが含まれます。

- ファイル サーバーやドメイン コントローラーなどの重要なサイバー セキュリティ資産
- 機密データを含むデータベース
- Power Users などの ID グループ
- 特権ロール管理者などのユーザー ロール
- Azure、AWS、GCP 環境からのクラウド リソース
- サード パーティの統合によって検出された外部資産

さらに、カスタムの重要資産を作成することで、統合インベントリ内のあらゆる資産タイプにわたるエクスポージャーとリスクを評価する際に、組織が重要と見なすものを優先できるようになります。

### 重要な資産の識別

重要な資産は、さまざまな方法で識別できます。

- **自動的に：**このソリューションでは、高度な分析を使用して、定義済みの分類に従って、organization内の重要な資産を自動的に識別します。 これにより、識別プロセスが合理化され、保護の強化と即時の注意が必要な資産を特定できます。
- **カスタム クエリの場合:**カスタム クエリを記述すると、独自の条件に基づいてorganizationの "クラウン ジュエル" を特定できます。 きめ細かい制御により、セキュリティの取り組みを必要な場所に正確に集中させることができます。
- **手動：**
    - 重要度レベルで並べ替えられた [デバイス インベントリ](https://learn.microsoft.com/ja-jp/defender-endpoint/machines-view-overview) の資産を確認し、注意が必要な資産を特定します。
    - 自動的に分類された資産を確認して承認しますが、信頼度は低くなります。

### 資産の分類

ビジネス クリティカルな資産を定義して特定すると、資産の重要度が資産情報と共に表示されます。 資産の重要度は、高度なハンティング、デバイス インベントリ、重要な資産を含む攻撃パスなど、Defender ポータルの他のエクスペリエンスに統合されます。

たとえば、 **デバイス インベントリ**に重要度レベルが表示されます。

[Image: [デバイス インベントリ] ウィンドウのスクリーンショット。画像には、重要度レベル セクションに重点が置かれています。]

もう 1 つの例では、 [**攻撃サーフェス マップ**](https://learn.microsoft.com/ja-jp/security-exposure-management/enterprise-exposure-map)で、脅威への露出を探し、チョーク ポイント、アセット アイコンを囲むハローの色、クラウン インジケーターを特定するときに、高い重要度レベルを視覚的に示します。

[Image: 他の接続のコンテキストで露出マップに表示されたアセットのスクリーンショット。マップ上の 2 つのデバイスは、高いクリティカル レベルを示します。]

### 資産分類を使用する

カスタム資産分類の作成、資産の手動追加、重要度レベルの変更、カスタム分類の編集または無効化を行うことができます。 サードパーティのコネクタ データは、重要な資産の自動タグ付けをトリガーすることもできます。 詳細な手順については、「 [重要な資産の確認と分類](https://learn.microsoft.com/ja-jp/security-exposure-management/classify-critical-assets)」を参照してください。

### 重要な資産の確認

重要な資産分類ロジックでは、Microsoft Defenderワークロード、クラウド環境 (Azure、AWS、GCP)、およびサードパーティの統合からの資産の動作が使用されます。 Defender ポータルでの Defender for Cloud の統合により、すべてのドメインにわたって統合されたインベントリの資産が含まれるようになりました。 さまざまなロジックを実装するには、ルールをオフにして、シナリオに適したカスタム ルールを作成します。

分類に一致する一部の資産は、重要度のしきい値を満たしていない可能性があります。 たとえば、資産はドメイン コントローラーまたはクラウド リソースですが、ビジネスにとって重要とは見なされない場合があります。 資産レビュー機能を使用して、これらの資産を定義された分類に追加します。 この機能を使用すると、統合資産インベントリ全体にorganizationの特定の重要度基準に基づいて資産を含めることができます。これにより、デバイス、ID、クラウド リソース全体のすべての重要な資産が 1 か所で適切に管理されます。

### 重要な資産保護イニシアチブ

重要な資産保護イニシアチブは、ビジネスクリティカルなシステムと資産の優先順位付けに役立ち、回復性、監視、インシデント対応の強化に関する SOC チームの取り組みに焦点を当てます。 このイニシアチブは、Microsoft Defender ポータルの Exposure Insights の [イニシアティブ] セクションで利用できます。

- このイニシアチブは、重要な資産のセキュリティ回復性を継続的に監視し、保護対策の有効性に関するリアルタイムの分析情報を提供します。 イニシアティブ スコアを使用して、さまざまな環境にわたる重要な資産のセキュリティ回復性を比較し、より焦点と改善が必要な領域を特定するのに役立ちます。
- このイニシアチブは、organization内のすべての重要な資産を可視化し、重要な資産検出の潜在的なギャップを特定し、それに応じて分類を微調整します。 このイニシアチブは、重要な資産とそのセキュリティの回復性に関する情報を 1 つのビューに統合します。 この包括的なレポートを使用すると、情報に基づいた意思決定を行い、重要な資産を保護するためのプロアクティブな対策を講じることができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/cross-workload-attack-surfaces"} -->
## Microsoft セキュリティ露出管理での攻撃面管理の概要 - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/cross-workload-attack-surfaces
- Summary: Microsoft セキュリティ露出管理での攻撃面管理について説明します。 s

[Microsoft セキュリティ露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)は、オンプレミス、クラウド、ハイブリッド環境にまたがるワークロード間攻撃表面を視覚化、分析、修復するのに役立ちます。 Defender ポータルでの Defender for Cloud の統合により、攻撃表面管理には、オンプレミスとクラウドのコンテキストをブリッジするハイブリッド攻撃パスが含まれており、デジタル資産全体を包括的に可視化できます。

### エンタープライズ露出グラフ

エンタープライズ露出グラフは、攻撃表面を探索および管理するための中心的なツールです。 このグラフでは、資産、ユーザー、ワークロードなどの情報を企業全体から収集し、組織のセキュリティ体制を統合した包括的なビューを提供します。

#### グラフ スキーマ

グラフ スキーマは、organization全体の複数のワークロードから相互接続された資産を整理および分析するためのフレームワークを提供します。

- スキーマは、イベント情報またはデバイス、アラート、ID、およびその他のエンティティ型に関する情報を提供するテーブルで構成されます。
- スキーマに対してクエリを実行して、データとイベント間でプロアクティブな脅威ハンティングを行います。 [高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-modes)でクエリを作成できます。
- スキーマを理解し、効果的なクエリを構築するには、テーブル情報を提供する組み込みのスキーマ参照を使用できます。

#### エンタープライズ 露出グラフ スキーマ

エンタープライズ露出グラフと露出グラフ スキーマは、既存のDefender XDR[高度なハンティング スキーマを拡張します](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-schema-tables)。

- スキーマは、潜在的な脅威が貴重な資産に到達して侵害する方法を理解するのに役立つ攻撃面情報を提供します。
- スキーマ テーブルと演算子を使用して、エンタープライズ 露出グラフに対してクエリを実行します。 クエリを使用すると、攻撃対象のサーフェス データを検査および検索したり、リスクを防ぐために露出情報を取得したりできます。
- エンタープライズ 露出グラフには、現在、次の資産、結果、エンティティリレーションシップが含まれています。
    - クラウドのMicrosoft Defender (Azure、AWS、GCP リソースを含む)
    - Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）
    - Microsoft Defender 脆弱性の管理
    - Microsoft Defender for Identity
    - Microsoft Entra ID
    - Exposure Management コネクタを使用した外部データ ソース (ServiceNow CMDB、Tenable、Qualys、Rapid7)

公開クエリをインシデント データなどの他のグラフ データと関連付けることで、リスクをより大きく明らかにすることができます。

### 攻撃面マップ

攻撃面マップは、クラウド リソースとそのリレーションシップを含む、露出グラフ スキーマを使用してクエリを実行する露出データを視覚化するのに役立ちます。

マップでは、ハイブリッド環境全体でデータを探索し、リスクのある資産をチェックし、オンプレミスとクラウドにまたがる広範なネットワーク フレームワークでコンテキスト化し、セキュリティフォーカスの優先順位を付けることができます。

たとえば、特定の資産にクラウド環境とオンプレミス環境間の不要な接続があるかどうかをチェックしたり、デバイスにクラウド リソースを介してインターネットへのパスがあるかどうかを確認したり、クラウドの構成ミスによってオンプレミスの資産がどのように公開されるかを特定したり、ハイブリッド攻撃パスの全範囲を把握したりできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/defender-cli"} -->
## Defender CLI をインストールして実行する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/defender-cli
- Summary: CLI Defenderダウンロードしてインストールし、ターミナルからエージェント コード スキャンを実行します。

Defender CLIは、Microsoft DefenderのMDASHおよびその他のセキュリティスキャナー用のコマンドラインツールです。 マルチモデルのエージェントAIシステムを用いて、セキュリティおよびエンジニアリングチームがコードの脆弱性を検出し、修正するのを支援します。 Defender CLIを通じて、エージェントティックなコードスキャンを実行し、ローカルやCI/CDパイプライン内で修正を適用できます。 Defender CLIはWindows、macOS、Linux向けにスタンドアロン実行ファイルとして配布されています。

### Prerequisites

- Defender CLIは2つの認証方法をサポートしています:CI/CDパイプラインやその他の非対話型自動化には**アプリベースの認証**を、サインインユーザーによるローカル端末スキャンには**対話型認証**を用います。 必要なアクセス許可は、認証方法によって異なります。 詳細は、[エージェントコードのセキュリティに関するDefender CLIセットアップ](https://learn.microsoft.com/ja-jp/security-exposure-management/defender-cli-authentication)を参照してください。
- テナント環境変数(例えば `DEFENDER_ASPM_TENANT_ID`)を設定します。 必要な変数は使用する認証方法によって異なります。 詳細は、[エージェントコードのセキュリティに関するDefender CLIセットアップ](https://learn.microsoft.com/ja-jp/security-exposure-management/defender-cli-authentication)を参照してください。
- スキャンするリポジトリのローカル クローン。

### Defender CLI をインストール

プラットフォーム用の CLI バイナリをダウンロードします。

## [Windows](#tab/windows)
```powershell
# Windows x64
Invoke-WebRequest ` 
    -Uri "https://cli.dfd.security.azure.com/public/v2/latest/Defender_win-x64.exe" ` 
    -OutFile "defender.exe"
```

## [macOS](#tab/macos)
```bash
# macOS Intel
curl -fLo Defender https://cli.dfd.security.azure.com/public/v2/latest/Defender_osx-x64
chmod +x Defender
xattr -d com.apple.quarantine Defender 2>/dev/null || true

# macOS Apple Silicon
curl -fLo Defender https://cli.dfd.security.azure.com/public/v2/latest/Defender_osx-arm64
chmod +x Defender
xattr -d com.apple.quarantine Defender 2>/dev/null || true
```

## [Linux](#tab/linux)
```bash
# Linux (x64)
curl -fL -o defender \
  "https://cli.dfd.security.azure.com/public/v2/latest/Defender_linux-x64"
chmod +x defender

# Linux (arm64)
curl -fL -o defender \
  "https://cli.dfd.security.azure.com/public/v2/latest/Defender_linux-arm64"
chmod +x defender
```

---

### スキャン

デフォルトではスキャンは非同期で実行されます。 つまり、スキャンを送信してもスキャナーは完了を待つことはありません。 すぐに終了し、 **ジョブID**を返します。 ジョブIDは永続的な参照として機能し、その後スキャン結果アーティファクトのダウンロード、ジョブのキャンセル、ジョブ完了の待機、または現在の状態の照会に利用できます。

以下のコマンドでは、 `<TARGET_SOURCE>` プレースホルダーをターゲットのソースコードディレクトリへのパス(例: `my-code\project1`)に置き換えます。 コードのディレクトリ内でDefender CLIを実行している場合は、`.`を現在のディレクトリを参照してください。

```bash
# Step 1: Submit and get a job ID
./defender scan ai-scan submit <TARGET_SOURCE>
# Output: Job submitted: <JOB_ID>

# Step 2: Check job status
./defender status <JOB_ID>

# Step 3: (Optional) Wait for completion and download results
./defender status wait <JOB_ID> -o results.sarif
```

#### スキャン設定を使用してスキャン（プレビュー）

**スキャン構成**は、どのAIモデルがスキャンを実行するかを選択します。 2つの構成が用意されています。 推奨されているスキャン構成はMAI Cyber(プレビュー)です。

| コンフィギュレーション | モデル | 次の場合に使用します。 |
| --- | --- | --- |
| `Standard` | GPT-5.4、GPT-5.3-Codex、GPT-5.4-Mini | 汎用エージェントコードスキャン(標準構成)。 |
| `mai-cyber` (プレビュー) | GPT-5.4、GPT-5.3-Codex、GPT-5.4-Mini + MAI-Cyber-1.1-Flash | ベースライン モデルをサイバー特化型の MAI-Cyber-1.1-Flash モデルで拡張することが望ましいです。 |

利用可能な構成と現在のデフォルトをご確認ください:

```bash
./defender scan profile model list
./defender scan profile model show-default
```

特定の設定で1回スキャンを実行してください(このスキャンのデフォルト設定のみを上書きします):

```bash
# Standard:
./defender scan ai-scan submit <TARGET_SOURCE> --model-profile standard

# Mai Cyber:
./defender scan ai-scan submit <TARGET_SOURCE> --model-profile mai-cyber
```

#### 重大度で絞り込む

スキャンを提出する際は、返送される結果を重症度の高い場合や重大な所見に限定できます。 これにより、リスクが最も大きい問題に出力が絞られ、トリアージが迅速化され、チームが最も重要な箇所で修復の優先順位をつけることができます。 `--severity`フラグを使って閾値を設定し、`low`(デフォルト)、`medium`、`high`、`critical`の許容値を設定します。

```bash
./defender scan ai-scan submit <TARGET_SOURCE> --severity high
```

### ジョブを管理する

Defender CLIの`status`コマンドは、コードネームMDASHで追跡されるジョブへの迅速なアクセスを提供します。 現在追跡中のすべてのジョブを一覧表示したり、特定のジョブの詳細を閲覧したり、SARIFファイルをブロックしてダウンロードしたり、特定のランごとにSARIFを再ダウンロードしたり、その他多くの機能が可能です。

```bash
./defender status                         # List all tracked jobs
./defender status <JOB_ID>                # Show details of a job
./defender status result <JOB_ID>         # Download a finished report
./defender status log <JOB_ID>            # Print the path of the auto-saved debug log for a run
```

### 結果をダウンロードしてください

スキャンはデフォルトで非同期で実行されます。 ジョブの状況を繰り返しチェックする代わりに、 `wait` コマンドはジョブ完了を待ち、結果をSARIFファイルにダウンロードします。 詳細は、 [端末からのエージェントティックコードスキャン結果のレビュー](https://learn.microsoft.com/ja-jp/security-exposure-management/review-terminal-results)を参照してください。

次のコマンドはスキャン `<JOB_ID>` が終わるのを待ってから、結果を `results.sarif`に保存します。

```bash
./defender status wait <JOB_ID> -o results.sarif
```

### 結果を再ダウンロードしてください

ジョブが終端状態(**完了** または **失敗**)に達したら、以下のコマンドで結果をダウンロードします。 このコマンドは、ローカルのSARIFファイルをクリアした場合、元の `wait` コマンドが終了する前に中断された場合、あるマシンからジョブを送信したが別のマシンから結果を取り出したい場合に特に有用です。 `<JOB_ID>`を実際の職種IDに置き換えてください。

```bash
./defender status result <JOB_ID>
```

### ジョブをキャンセル

スキャンをキャンセルしても、既に使用されているトークンは払い戻されません。 MDASH は、スキャン中に、作業の処理時にトークンを使用するライブ LLM 呼び出しを行います。 既に実行されているスキャンを取り消すと、MDASH は新しい作業のスケジュールを停止しますが、キャンセルが有効になるまでに使用されたトークンに対して課金されます。 スキャンをキャンセルすると、将来の作業から追加のトークン消費を防ぐことができますが、既に使用されているトークンは払い戻されません。

```bash
./defender status cancel <JOB_ID>
```

### Troubleshooting

Defender CLIの問題をトラブルシューティングする際、管理者やサポートチームから自動保存ログの提供を求められることがあります。 特定の実行のログパスを見つけるには、スキャンが行われた同じマシンで以下のコマンドを使い、 `<JOB_ID>` をスキャンのジョブIDに置き換えます。

```bash
./defender status log <JOB_ID>
```

予期しないCLIの挙動をトラブルシューティングする際、一つの選択肢として、より高いログレベル(例えばdebug)でコマンドを再実行し、デフォルトの情報レベルよりも詳細な診断出力を表示します。 これにより原因を特定するのに役立ちます。 ただし、この方法はコマンドを再度実行して問題を再現できる場合にのみ機能します。 以下の例をあなたのシナリオに合わせて適応させるために:

- `<failing-command>`のプレースホルダーを失敗しているコマンドに置き換えてください。 例えば： `scan ai-scan submit .`
- `--log-level`適切なレベルに設定してください。 期待値は `trace`、 `debug`、 `info` (デフォルト)、 `warn`、 `error`。
- 必要に応じて、`--log-file` をファイル パスに設定します。 このフラグを使用すると、CLIはデバッグ出力をコンソール内だけでなく指定されたファイルに書き込みます。

```bash
./defender <failing-command> --log-level debug --log-file ./defender-debug.log
```

例えば、スキャンが失敗した場合はコマンドを再実行し、以下の通りに `--log-level` フラグをコマンドに追加します。

```bash
./defender scan ai-scan submit <TARGET_SOURCE> --log-level debug
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/defender-cli-authentication"} -->
## エージェント コード セキュリティ用の Defender CLI のセットアップ - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/defender-cli-authentication
- Summary: エージェント コード スキャンをローカルまたは CI/CD パイプラインで実行するように、Defender CLI 認証を設定します。

Defender CLI 認証を使用して、エージェント コード スキャンをローカルまたは CI/CD パイプラインで実行します。

### 認証オプション

Agentic コード セキュリティでは、次の 2 つのDefender CLI 認証方法がサポートされています。

- **アプリ ベースの認証**: CI/CD パイプラインやその他の非対話型オートメーションには、このオプションを使用します。
- **対話型認証**: このオプションは、サインインしているユーザーによるローカル ターミナル スキャンに使用します。

### 必要なアクセス許可

必要なアクセス許可は、認証方法によって異なります。 統合 RBAC アクセス許可Defender割り当てる方法については、「Defender RBAC を[使用してユーザーにアクセス許可を割り当てる](https://learn.microsoft.com/ja-jp/security-exposure-management/ai-code-security-onboarding#assign-permissions-to-users-using-defender-rbac)」を参照してください。

| 認証方法 | 必要なアクセス許可 |
| --- | --- |
| アプリ ベースの認証 | アプリを登録し、API アクセス許可を追加するためのMicrosoft Entra IDの**アプリケーション管理者**ロール。 管理者の同意を付与するための**グローバル管理者ロール**。 アプリの登録には、AI スキャンを実行するための **AIScan.enabled** アクセス許可と、スキャン結果をアップロードするための **AIScan.Upload** が必要です。 |
| 対話型認証 | Microsoft Entra IDの**セキュリティ管理者**ロール。 Microsoft Defender の統合 RBAC では、スキャンの実行、スキャン結果のアップロード、スキャン結果の表示または管理に必要なアクセス許可を割り当ててください。 |

### 必要に応じて Microsoft Defender Code エンタープライズ アプリケーションをインストールする

この手順は、両方の認証方法に必要です。 このスクリプトは、Microsoft Defender Code ファースト パーティ アプリをテナントにインストールし、CLI をローカルで実行しているユーザーに管理者の同意を付与します。

Note

E5 ライセンスをお持ちのお客様の場合、Microsoft Defender Code アプリは MDASH オンボード中に自動的にプロビジョニングされます。 このスクリプトを実行する必要はありません。 テナントに E5 ライセンスがない場合は、次の手順を実行します。

1. まだインストールされていない場合は、Azure CLIをインストールします。

    ```powershell
    winget install -e --id Microsoft.AzureCLI
    ```
2. 管理者の同意スクリプトをコピーし、 `Grant-DefenderAdminConsent.ps1`として保存します。 詳細については、[Microsoft Defender Code 管理者の同意スクリプト](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-defender-code-admin-consent-script)を参照してください。
3. テナント ID で保存したスクリプトを実行します。

    ```powershell
    ./Grant-DefenderAdminConsent.ps1 -TenantId <tenant-id>
    ```
4. Azureサインイン フローを完了します。 Azure CLIに表示されているコードをコピーし、リダイレクトされた URL でサインインします。
5. アプリケーションがインストールされたことを確認します。

    1. Microsoft Entra IDで、[**概要**] に移動します。
    2. テナントで **Microsoft Defender Code** を検索してください。
    3. **アプリケーションがエンタープライズ アプリケーション**の下に表示されることを確認します。

### アプリ ベースの認証を使用する

アプリベースの認証を使用して、CI/CD パイプラインで Defender CLI スキャンを実行します。

#### Prerequisites

- Microsoft Entra IDの**アプリケーション管理者**ロール。
- 必要なアクセス許可を承認するために使用できる**グローバル管理者**ロール。
- アプリ登録のテナント ID とクライアント ID を表示し、クライアント シークレットを作成または取得するためのアクセス許可。
- Azure CLIインストールされています。

#### Microsoft Entra アプリを作成する

1. Azure Portal にサインインします。
2. **アプリの登録**を検索して選択します。
3. **新規登録**を選択します。
4. アプリケーションの名前を入力し、[ **登録**] を選択します。

#### API アクセス許可を追加する

1. 新しいアプリの登録で、左側のナビゲーション ウィンドウで **[管理** ] を展開します。
2. **[API のアクセス許可**] を選択&gt;**アクセス許可を追加します**。
3. **[所属する組織で使用している API]** を選択します。
4. **Microsoft Defender Code** を検索して選択します。
5. **[アプリケーションのアクセス許可]** を選択します。
6. 必要なアクセス許可を追加します。
    - ユーザーが AI スキャンを実行できるようにするには、[ **AIScan.enabled**] を選択します。
    - ユーザーが AI スキャン結果をDefenderにアップロードできるようにするには、**AIScan.Upload** を選択します。
7. **アクセス許可の追加**を選択します。

Note

**現在、AIScan.View** ロールはアクセス許可に影響しません。

#### 管理者の同意を付与する

グローバル管理者は、アクセス許可の同意を付与する必要があります。 [ **管理者の同意の付与** ] ボタンが表示されない場合は、グローバル管理者ロールが付与されていません。

1. **[API のアクセス許可**] ページで、[**管理者の同意の付与**] を選択します。
2. 確認を求められたら、確認します。

#### クライアント シークレットの追加

1. アプリの登録で、 **証明書とシークレット**&gt;**新しいクライアント シークレット**を選択します。
2. 説明と有効期限を入力し、[ **追加**] を選択します。
3. シークレット値を安全な場所に格納します。 ページを離れた後にもう一度表示することはできません。
4. アプリ登録の **[概要**] ページから**、アプリケーション (クライアント) ID** と**ディレクトリ (テナント) ID を**記録します。

#### CI/CD の資格情報を構成する

パイプラインDefender CLI を構成するには、CI/CD プラットフォームで暗号化されたシークレットとして次の値を追加し、スキャンを実行するワークフローまたはパイプライン ジョブで環境変数として公開します。

```bash
DEFENDER_ASPM_TENANT_ID
DEFENDER_ASPM_CLIENT_ID
DEFENDER_ASPM_CLIENT_SECRET
```

`DEFENDER_ASPM_TENANT_ID`と`DEFENDER_ASPM_CLIENT_ID`を見つけるには、Microsoft Entra IDでアプリの登録を開き、[**概要**] ページから**ディレクトリ (テナント) ID** と**アプリケーション (クライアント) ID の**値をコピーします。

`DEFENDER_ASPM_CLIENT_SECRET`を取得するには、同じアプリ登録で新しいクライアント シークレットを作成し、作成した直後にシークレット値をコピーし、パイプライン シークレット ストアに安全に格納します。

Important

このシークレットをソース管理にコミットしたり、ワークフロー ログに含めたりしないでください。 パイプラインエラーを回避するために、シークレットを定期的にローテーションし、期限切れになる前に置き換えます。

### 対話型認証の使用

この方法を使用すると、ローカル Defender CLI スキャンのDefender資格情報でユーザーを認証できます。 代わりにアプリ ベースの認証を使用することもできます。

#### Prerequisites

DefenderのCLIコマンドを実行する前に、アカウントに以下のいずれかの権限が割り当てられていることを確認してください。

- Microsoft Entra ID で少なくとも **セキュリティ管理者** ロールが必要です。
- Microsoft Defender の統合 RBAC に割り当てられた必要なアクセス許可 詳細については、「[Defender RBAC を使用してユーザーにアクセス許可を割り当てる](https://learn.microsoft.com/ja-jp/security-exposure-management/ai-code-security-onboarding#assign-permissions-to-users-using-defender-rbac)」を参照してください。

#### テナント環境変数を設定する

サインインする前に、シェルで対話型認証Defender使用するテナント ID を環境変数として設定します。 これにより、Azure CLIが正しいMicrosoft Entra テナントに対してデバイスログインを要求します。

```bash
DEFENDER_DFD_TENANT_ID=<tenant-id>
```

#### Azure CLI を使用してサインインする

次のコマンドを実行して、Defender の対話型認証用のデバイス コード サインイン フローを開始します。 スコープ値はDefender対話型ログインアクセス許可を要求し、Azureサブスクリプションがアカウントに関連付けられていない場合でも、このコマンドによってサインインが許可されます。

```bash
az login \
  --tenant <DEFENDER_DFD_TENANT_ID> \
  --scope c2fd607e-fe6e-41bd-ae58-08e2f24014aa/Defender.InteractiveLogin \
  --allow-no-subscriptions \
  --use-device-code
```

#### デバイス コードのサインインを完了する

1. コンソールに表示されているデバイス コードをコピーし、ブラウザーでデバイス ログイン ページを開きます。
2. 指定したテナントにアクセスできるアカウントでサインインします。
3. メッセージが表示されたらデバイス コードを貼り付け、認証フローを完了します。
4. コンソールに戻り、Azure CLI セッションが完了するまで待ちます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/defender-cli-cicd"} -->
## Defender CLI の CI/CD の例 - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/defender-cli-cicd
- Summary: CI/CD パイプラインで Defender CLI を使用してエージェント コード スキャンを実行するためのサンプル GitHub Actions ワークフロー。

このサンプルGitHub Actionsワークフローは、実行時に CLI Defenderダウンロードし、環境変数として資格情報を渡し、ファイル システム スキャンと AI スキャン送信の両方を実行します。 これをベースラインとして使用し、トリガー、パス スコープ、シークレット名をリポジトリの標準に合わせて調整します。

Important

資格情報の値をソース管理にコミットしたり、ワークフロー ログに含めたりしないでください。 パイプラインエラーを回避するために、シークレットを定期的にローテーションし、期限切れになる前に置き換えます。

必要な資格情報を取得し、パイプライン シークレットとして構成する手順については、「 [CI/CD の資格情報を構成する](https://learn.microsoft.com/ja-jp/security-exposure-management/defender-cli-authentication#configure-credentials-for-cicd)」を参照してください。

```yaml
name: Defender ASPM scan
on: [workflow_dispatch]

permissions:
  contents: read
  id-token: write
  security-events: write

jobs:
  scan:
    runs-on: ubuntu-latest
    env:
      DEFENDER_ASPM_TENANT_ID:     ${{ secrets.DEFENDER_ASPM_TENANT_ID }}
      DEFENDER_ASPM_CLIENT_ID:     ${{ secrets.DEFENDER_ASPM_CLIENT_ID }}
      DEFENDER_ASPM_CLIENT_SECRET: ${{ secrets.DEFENDER_ASPM_CLIENT_SECRET }}
    steps:
      - uses: actions/checkout@v4
      - name: Download Defender CLI
        run: |
          curl -fL -o defender \
            "https://cli.dfd.security.azure.net/public/v2/latest/Defender_linux-x64"
          chmod +x defender
      - run: ./defender scan fs .                            # will run filesystem scans: open source dependencies, secrets, IaC misconfigurations, etc.
      - run: ./defender scan ai-scan ai submit .             # runs MDASH
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/defender-code-security-plugin"} -->
## Defender Code Security スキルの概要 - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/defender-code-security-plugin
- Summary: Defender Code Security スキルを使用して、エージェント型コード スキャンの結果とローカル スキャンをコーディング エージェントに組み込み、ターミナルを離れることなく脆弱性を見つけて修正する方法を学びましょう。

Defender Code Security スキルは、Microsoft Defender agentic (Codename MDASH) のスキャン結果を表示し、チャット内でインラインのローカル セキュリティ スキャンを実行する機能を追加して、コーディング エージェントを拡張します。 開発者は、リポジトリの最新のスキャン結果を取得し、SAST、SCA、IaC、シークレットスキャンを作業ツリーで実行し、AI によって生成された修正を受け入れます。すべてターミナルを離れたり、ポータルを開いたりすることはありません。

サポートされているコーディング エージェント:

- **GITHUB COPILOT CLI**
- **クロード**

### Skills

次のスキルを使用できます。

| Skill | それが何をするか |
| --- | --- |
| `onboard-defender-cli` | Defender CLI バイナリをダウンロードし、テナントのセットアップを完了します。 |
| `run-security-scan` | 現在のリポジトリの最新の MDASH AI スキャン結果を取得し、Defender CLI を使用して、作業ツリーまたは完全なリポジトリに対して SAST、SCA、IaC、シークレット スキャンを実行します。 |
| `fix-security-issues` | 選択した結果の差分プレビューを生成し、受け入れ時に作業ツリーに修正を適用します。 |

### 実行可能事項

#### リポジトリの AI スキャン結果を取得する

`run-security-scan` スキルは、`origin` リモートからリポジトリを解決し、チャットで最新の MDASH 結果を返します。ポータル ナビゲーションは必要ありません。

結果には、ブランチ、スキャンのタイムスタンプ、スキャン ID を含むヘッダーが表示されます。続いて、重大度別の内訳と、検出結果ごとの行 (重大度、ルール、ファイルと行番号、簡単な根拠、**[修正]** 操作) が表示されます。

#### ローカルでスキャンし、結果をインラインで修正する

`run-security-scan` スキルは、ローカルの作業ツリーに対して Defender CLI スキャンを実行します。 結果には、スキャン対象の正確な範囲（変更されたファイルまたはリポジトリ全体）、重大度とファイルの場所が示された検出結果、および各検出結果に対する **修正する** 操作が表示されます。

**修正する** を選択して `fix-security-issues` を呼び出し、差分プレビューを投稿します。 提案された変更を承諾または拒否します。許容される差分は、作業ツリーに直接適用されます。 ソース コードがローカル コンピューターから離れる必要はありません。

### 必要条件

- GitHub Copilot CLI または Claude CLI がインストールされています。 GitHub Copilot CLI がない場合は、https://aka.ms/copilot からインストールします。
- お客様のテナントに Agentic コード セキュリティが導入されました。 [エージェント コード セキュリティの設定を](https://learn.microsoft.com/ja-jp/security-exposure-management/ai-code-security-onboarding)参照してください。
- Microsoft Defender 統合 RBAC における、**読み取り**レベルの **[スキャン結果]** アクセス許可。 [「セキュリティ体制 - AI コード スキャン](https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details#security-posture--ai-code-scan)」を参照してください。
- オンボード中に Defender CLI バイナリをダウンロードするためのアクティブなインターネット接続。

### インストールと初期設定

#### GitHub Copilot CLI の使用

ターミナルで次のコマンドを実行します。

```bash
copilot plugin install microsoft/security-devops-common:plugin/defender-code-security
```

Note

警告が表示される場合があります。 無視しても問題ありません。 お客様向けの実際のプラグインのインストールは、パブリック マーケットプレースを通じて行われます。

#### Claude CLI の使用

プラグインはまだ Claude マーケットプレースに公開されていません。 Claude CLI を使用するには、GitHub ソースからスキルを手動でインストールします。

1. `onboard-defender-cli` から `https://github.com/microsoft/security-devops-common/tree/main/plugin/defender-code-security/skills/onboard-defender-cli` スキルをインストールします。
2. Claude は、そのパスから `SKILL.md` と関連ファイルを取得し、スキルをお使いの環境に追加します。
3. 担当者に利用開始手続きをしてもらうよう依頼してください。

    Copilot、Claude、または CLI エージェントを開き、次の情報を送信します。

    ```text
    Onboard me to Defender CLI
    ```

    または、Copilot CLI を使用している場合は、ターミナルから次のコマンドを実行します。

    ```bash
    copilot -i /defender-code-security:onboard-defender-cli
    ```
4. エージェントはバイナリを `~/.mdc`にダウンロードし、Authenticode 署名を検証して、PATH に自動的に追加します。 完了したら、オンボードが完了したことを確認するだけで済みます。
5. メッセージが表示されたら、テナント ID を選択します。 複数のテナントがある場合は、テナント ID を選択できます。
6. オンボーディングが正しく動作することを確認してください。

    オンボードが完了したら、ターミナルを再起動するか、AI スキャンされた Git リポジトリを含むフォルダーで VS Code を開き、エージェントに問い合わせてください。

    ```text
    Show me AI scan results for my repo
    ```

    結果は、重大度、ファイルの場所、推奨される修正プログラムと共にインラインでレンダリングされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/dragos-data-connector"} -->
## Microsoft Security Exposure Management に Dragos OT データ コネクタを統合する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/dragos-data-connector
- Summary: Microsoft Security Exposure Management で Dragos OT データ コネクタを設定する方法について説明します。

Dragos OT データ コネクタを使用すると、Dragos から Microsoft Security Exposure Management に OT データを取り込みます。

### Prerequisites

Dragos OT データ コネクタを構成する前に、次の項目があることを確認します。

- [Microsoft Defender ポータルへのアクセス](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites)。
- [データ コネクタを管理するためのアクセス許可](https://learn.microsoft.com/ja-jp/security-exposure-management/configure-data-connectors#roles--permissions)。
- Dragos **ホスト名**、 **API キー**、 **API シークレット**。

### コネクタによって取得されたデータ

Dragos OT データ コネクタは、次の資産とデバイスのプロパティを取得します。

- デバイス名 (ホスト名)
- IP アドレス
- [MAC アドレス]
- Domain
- OS プラットフォーム、OS プラットフォームのフレンドリ名、カーネル バージョンなど、オペレーティング システムの詳細
- 売り手
- Model
- ファームウェア バージョン
- シリアル番号
- デバイスの種類
- デバイス サブタイプ
- センサーの関連付け
- Zone
- Dragos の重要度

### Dragos OT データ コネクタを接続する

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **システム**&gt;**データ管理**&gt;**データ コネクタ**に移動します。
3. **統合コネクタで**、[カタログ] を選択**します**。
4. **Dragos** を選択します。
5. [ **新しいインスタンスの追加] を選択します**。
6. [ **コネクタ名**] に、コネクタ インスタンスの名前を入力します。
7. [ **ホスト名]** に、 `http://` または `https://` プレフィックスを付けずに Dragos ホスト名を入力します。
8. **API キー**で、Dragos から API キーを入力します。
9. **API シークレットで**、Dragos の API シークレットを入力します。
10. **次へ**を選択します。
11. **MSEM (Microsoft Security Exposure Management)** が選択されていることを確認します。
12. **次へ**を選択します。
13. コネクタの詳細を確認します。
14. **接続**を選択します。

### 接続を確認する

1. Microsoft Defender ポータルで、**System**&gt;**Data management**&gt;**Data コネクタ**に移動します。
2. **統合コネクタで**、[**個人用コネクタ**] を選択します。
3. Dragos コネクタ インスタンスが接続状態で表示されることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/enterprise-exposure-map"} -->
## Microsoft セキュリティ露出管理の攻撃面マップを使用して探索する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/enterprise-exposure-map
- Summary: Microsoft セキュリティ露出管理で攻撃面マップを使用する方法について説明します。

露出データを視覚化するには、エンタープライズ露出グラフ スキーマと共に、[Microsoft セキュリティ露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)の攻撃面マップを使用します。

### 前提条件

- 攻撃面[の管理についてお読みください](https://learn.microsoft.com/ja-jp/security-exposure-management/cross-workload-attack-surfaces)。
- グラフを操作するために[必要なアクセス許可を確認](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites#permissions)します。

### マップにアクセスする

1. デバイス インベントリで、デバイスを選択します。
2. [ **マップの表示] を選択します**。

また、 **攻撃対象領域 &gt; マップ**、 **ID**、または **[概要** ] ダッシュボードから資産を検索することもできます。

### マップを探索する

露出マップを使用すると、資産の接続を可視化できます。

1. **[攻撃画面マップ**] で、資産と接続を調べる。
2. マップ フィーチャを使用して探索します。

    - **インジケーター**: アイコン インジケーターには、ノードの種類とエッジの種類が表示されます。 ビジュアル インジケーターには、重要度の高いクラウンや脆弱性のバグなどの情報が表示され、重要な組織データが危険にさらされている場所への視覚的な入力が提供されます。
    - **展開可能なグループ**: 同様の資産をより詳細に表示する場合に、同様の資産を拡張する方法を提供します。 ビューを拡張すると、チョーク ポイントと特定の非常に脆弱または重要な資産を検出するのに役立ちます。 不要な場合は、より整理された画面のために折りたたまれたままにします。
    - **ホバー操作**: ノードやエッジにマウスポインターを合わせると、追加情報が表示されます。
    - **アセットとそのエッジを調べる**。 資産とエッジを調べるには、プラス記号を選択します。 または、コンテキスト メニューから接続されたアセットを探索するオプションを選択します。
    - **資産の詳細**: 詳細を表示するには、資産アイコンを選択します。
    - **資産に焦点を当てる**: 個々の**攻撃パス**を選択する場合の [Graph](https://learn.microsoft.com/ja-jp/security-exposure-management/work-attack-paths-overview) ビューと同様に、探索する特定のノードにグラフの視覚化を再フォーカスする方法を提供します。 クラウド攻撃パスは、広範な潜在的な攻撃パスシナリオではなく、実際の外部主導の悪用可能な脅威に焦点を当てています。
    - **検索**: ノードの種類別に項目を検出するのに役立ちます。 **すべての結果**を選択して、特定の種類の特定の結果を検索します。 また、最初の画面からデバイス、ID、またはクラウド資産で検索をフィルター処理することもできます。
    - **検出ソース**: レイヤー オプションを使用して、攻撃面マップ上のデータの配信元を直接表示または非表示にします。

    [Image: 攻撃面の露出マップのスクリーンショット。]
3. サイド パネルを開き、アセットの詳細を表示します。

    - **[全般**]: 資産に関する一般的な情報 (**種類**、ID、**検出ソース**など) **を**表示します。
    - **すべてのデータ**: **資産**に関するすべてのデータ (カテゴリ、 **ノード プロパティ**、 **メタデータ**、ID など) を表示 **します**。
    - **上位の脆弱性**: 資産の上位 100 個の CVE (重大度別) を表示します。
    - **結果**: 資産のすべてのセキュリティ結果を表示します。

    [Image: 攻撃面マップのサイド ウィンドウのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/exposure-insights-overview"} -->
## Microsoft Security Exposure Management の露出に関する分析情報の概要 - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/exposure-insights-overview
- Summary: Microsoft セキュリティ露出管理を使用して企業の攻撃対象領域に対する露出分析情報を取得する方法について説明します。

[Microsoft セキュリティ露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)の露出分析情報は、ワークロードとリソース全体のセキュリティ体制データと分析情報を 1 つのパイプラインに継続的に集計します。

### 表示分析情報

露出分析情報は、資産インベントリのセキュリティ態勢の状態に関する豊富なコンテキストを提供します。

最高情報セキュリティ責任者 (CISO)、意思決定者、リスク所有者、およびセキュリティ チームは、セキュリティの分析情報とコンテキストを使用して、organization全体の露出リスクを理解して管理し、セキュリティの取り組みと投資に優先順位を付けることができます。

露出分析情報は、セキュリティ体制の状態に関する可視性と詳細なコンテキストを提供します。 Insights を使用すると、次の機能を使用できます。

- 組織のセキュリティ体制を管理可能なセキュリティ プロジェクトに分割します。
- セキュリティ露出管理のセキュリティ イニシアチブとしてセキュリティ プロジェクトを管理します。
- 各セキュリティ イニシアチブのリスクにさらされるリスクを確認、測定、追跡します。
- 実用的な推奨事項と修復手順に従って、セキュリティ体制を改善し、リスクを軽減します。
- セキュリティ体制の状態と時間の経過に伴う改善を監視します。

### セキュリティの取り組み

セキュリティ イニシアチブを使用すると、特定のセキュリティ領域またはワークロードのセキュリティの準備状況を簡単に評価し、その領域またはワークロードの露出リスクを継続的に追跡および測定できます。

セキュリティ露出管理では、現在次のような取り組みを行っています。

- **ワークロード イニシアチブ**: エンドポイント、ID リソース、クラウド資産のセキュリティなど、特定のワークロード ドメインに関連するリスクを評価および管理します。
- **水平方向の脅威イニシアチブ**: ランサムウェア保護やビジネス 電子メールの侵害など、特定の脅威領域のリスクを評価して管理します。
- **脅威分析イニシアチブ**: Microsoft の脅威分析からの最新の調査に基づくイニシアチブを使用して、脅威リスクを評価します。 Microsoft 脅威分析は、実際の脅威と関連する脅威に関する情報を提供する、Microsoft セキュリティの専門家からの一連のレポートです。 これらの脅威イニシアチブは、次に重点を置いています。

    - 脅威アクターと脅威ベクトル。
    - 3 つ以上の推奨事項がある脅威レポート。
- **ゼロ トラスト イニシアチブ**: ゼロ トラストコンプライアンスに関連するリスクを評価します。 このイニシアチブは、[ゼロ トラスト導入フレームワーク](https://learn.microsoft.com/ja-jp/security/zero-trust/adopt/zero-trust-adoption-overview)によって提供されるガイダンスと一致します。
- **外部攻撃面管理イニシアチブ**: organizationまたはベンダーの外部攻撃面に関連するリスクを評価します。 このイニシアチブは、選択したベンダーで特定された露出に関する分析情報を提供します。 このイニシアチブを活用することで、組織はリスクにさらされるリスクを理解し、セキュリティの取り組みに優先順位を付け、セキュリティ体制を積極的に管理できます。

    外部攻撃面管理イニシアチブの詳細については、「 [外部攻撃面管理イニシアチブ](https://learn.microsoft.com/ja-jp/security-exposure-management/external-attack-surface-management-initiative)」を参照してください。

重要

プレビュー段階のイニシアチブは、それに応じてマークされます。 プレビュー イニシアチブはまだ開発中であり、変更される可能性があります。

#### イニシアティブ要素

| **要素** | **ゴール** | **詳細** |
| --- | --- | --- |
| **イニシアチブ** | イニシアティブは、類似のリソースとワークロードを持つセキュリティ プロジェクトを収集し、各プロジェクトのセキュリティ体制を評価して修復するのに役立ちます。 | 各セキュリティ イニシアチブは、現在の時点でのイニシアティブに対するセキュリティ体制の強度を迅速に測定する、オールアップ スコアを提供します。また、オールアップ スコアには、ターゲット スコア インジケーター、影響を受けた重要な資産の数、および過去 24 時間にスコアがどのように移動したかが示されます。 |
| **メトリック** | セキュリティ イニシアチブのメトリックは、イニシアチブ内のさまざまな領域の露出リスクを測定するのに役立ちます。 | 各メトリックは、類似の資産に関する 1 つ以上の推奨事項を収集します。メトリックは、1 つ以上のイニシアチブに関連付けることができます。**重要**: 脅威分析イニシアチブにはメトリックがありません。 推奨事項のみが含まれています。 |
| **推奨事項** | セキュリティに関する推奨事項は、特定のセキュリティ イニシアチブのコンプライアンス状態を理解するのに役立ちます。 | すべてのセキュリティ イニシアチブには、推奨事項が関連付けられています。推奨事項は、1 つ以上のイニシアチブに関連付けることができます。イニシアチブ内では、推奨事項にはコンプライアンス状態が割り当てられます。 |
| **イベント** | イベントは、イニシアチブの変更を監視するのに役立ちます。 | イベントは、総合イニシアチブ スコアまたは指標スコアが低下し、エクスポージャーリスクが高まったことを示す場合に通知を行います。 |

### イニシアチブを使用する

イニシアチブ スコアを確認し、イニシアティブをドリルダウンして、関連するメトリックを確認し、ギャップやリスクが存在する場所を理解します。 詳細なガイダンスについては、「 [セキュリティ イニシアチブを確認](https://learn.microsoft.com/ja-jp/security-exposure-management/initiatives)する」を参照してください。

### メトリックの操作

メトリックは、イニシアチブ内の特定の資産スコープの露出リスクを測定します。 メトリック プロパティの確認、結果のフィルター処理、メトリックの重みの調整、推奨事項のドリルダウンを行うことができます。 詳細については、「 [セキュリティ イニシアチブ メトリックの調査」](https://learn.microsoft.com/ja-jp/security-exposure-management/security-metrics)を参照してください。

### 推奨事項を使用する

Security Exposure Management では、複数のソース (露出管理、[Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score)、Microsoft Defender for Cloud) からの推奨事項が、Defender ポータルの統合された推奨事項カタログに統合されます。 推奨事項は、攻撃対象領域ドメイン (デバイス、クラウド、ID、SaaS、データ) と問題の種類 (構成ミス、脆弱性、シークレット) ごとに整理されます。 詳細については、「 [セキュリティに関する推奨事項を確認する」を](https://learn.microsoft.com/ja-jp/security-exposure-management/security-recommendations)参照してください。

### スコアの監視と改善

セキュリティ イニシアチブの公開状態は、イニシアチブ スコアに反映されます。

- **メトリックを含むイニシアチブ**: メトリックを含むイニシアチブの場合、スコアはイニシアチブ内のメトリックの値と重みに基づいて計算されます。
- **メトリックのないイニシアティブ: メトリック**を持たない脅威イニシアチブの場合、イニシアティブ スコアは [、Secure Score が計算](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score#how-recommended-actions-are-scored)されるのと同じ方法で計算されます。

メトリックを含むイニシアチブの場合:

- メトリックが向上するにつれて、イニシアチブ スコアは、セキュリティ イニシアチブの改善された態勢を反映するように上昇します。
- メトリックは、イニシアチブに関連付けられている推奨事項を適用することで大幅に改善されます。
- 非推奨/削除、値、メトリック の各プロパティを含むメトリックの変更は、イニシアチブ スコアに影響する可能性があります。

### イニシアティブ履歴の確認

イニシアチブの [ **履歴** ] タブで、時間の経過と共にスコアの変更を追跡します。 詳細なガイダンスについては、「 [履歴の確認](https://learn.microsoft.com/ja-jp/security-exposure-management/initiatives#check-history)」を参照してください。

### イベントの確認

イベントは、スコアの低下とメトリックの状態の変更を追跡します。 詳細と手順については、「 [セキュリティ イベントの確認](https://learn.microsoft.com/ja-jp/security-exposure-management/initiatives#review-security-events)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/external-attack-surface-management-initiative"} -->
## Microsoft セキュリティ露出管理における外部攻撃対象領域管理イニシアティブ - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/external-attack-surface-management-initiative
- Summary: Microsoft セキュリティ露出管理のイニシアチブを使用して、企業の攻撃面に対する MDEASM 分析情報を取得する方法について説明します。

Microsoft Defender 外部攻撃面管理 (MDEASM) とMicrosoft セキュリティ露出管理 (MSEM) を統合して、organizationの外部露出の可視性と制御を強化する方法について説明します。 Microsoft Security Exposure Management の外部攻撃面管理イニシアチブを使用して MDEASM 分析情報を MSEM に接続することで、組織またはベンダーの外部攻撃対象領域に関連するリスクを評価し、露出管理ポータル内でセキュリティ体制をより効果的に管理できます。

External Attack Surface Management イニシアチブを使用する方法は 2 つあります。

- **事前構築済みフットプリント**: 完全な MDEASM サブスクリプションを必要とせずに、定義済みの外部資産セットを使用して、高レベルの分析情報を提供します。
- **MDEASM との完全な統合**: 包括的な露出分析と資産レベルの詳細のために、MDEASM サブスクリプションに直接接続します。

### 事前構築済みフット プリントを使用した EASM イニシアティブの活用

External Attack Surface Managementイニシアチブの事前構築フットプリントオプションは、MDEASMサブスクリプションへの完全な接続なしで高レベルの洞察を提供し、アクティブなMDEASMサブスクリプションを必要としません。

**前提条件**: 外部攻撃 Surface イニシアチブを構成するには、 **グローバル管理者** ロールまたは **コア セキュリティ設定 (管理)** アクセス許可が必要です。

1. **[イニシアティブ**] ページに移動し、[**外部攻撃 Surface Protection**] を選択し、[**イニシアティブ ページを開く**] を選択します。
2. **[データ ソースの接続**] に移動して、[設定] タブを開きます。

    注:

    以前にExternal Attack Surface Protectionイニシアチブを設定している場合、**Switchデータソース**を選択して新しいデータで再構成できます。
3. **組織の事前構築されたフットプリントを検索 を選択します。**
4. 使用可能な事前構築済みフットプリントの一覧から使用するフットプリントを選択し、[ **接続**] を選択します。

    [Image: EASM の事前構築済みフットプリント選択用サイドパネルのスクリーンショット]
5. 最長 1 時間以内に、選択したフット プリントに基づく概要レベルのメトリックとスコアがイニシアティブに反映されます。

    注:

    事前構築されたフットプリント方式は、資産レベルの情報や詳細なエクスポージャー情報を提供しません。

### 完全な MDEASM 統合でEASMイニシアチブを使用する

#### Prerequisites

MDEASMとの完全な統合には、MDEASMのフルサブスクリプション(トライアルまたは有料)が必要で、包括的なエクスポージャー分析と資産レベルの詳細を提供します。

External Attack Surface イニシアチブを設定するには、**グローバル管理者**ロールまたは **コア セキュリティ設定 (管理)** 権限が必要です。

注:

外部攻撃サーフェス資産はスコープをサポートしていないため、アクセス権を持つすべてのユーザーが収集されたすべてのデータを表示できます。

#### 完全な MDEASM 統合用に環境を設定する

MDEASM リソースをデプロイするには、次の手順に従います。

1. [Azure ポータル](https://portal.azure.com)にログインします。
2. 適切なサブスクリプションとリージョンを使用してリソース グループを作成します。
3. そのグループ内にMDEASMリソースを展開します。「[Defender EASM Azureリソースを作成](https://learn.microsoft.com/ja-jp/azure/external-attack-surface-management/deploying-the-defender-easm-azure-resource)」を参照してください。 新しいリソースごとに、30 日間の無料試用版が自動的に取得されます。

#### 攻撃対象の発見

攻撃面は、次の 2 つの方法で検出できます。

1. **開始する** オプションを使用して組織を検索し、事前構成済みのアタック サーフェスを作成します。
2. または、以下条件を提供することでカスタムディスカバリーグループを作成することもできます:

    - ドメイン
    - IP ブロックまたはアドレス (必要に応じて 203.0.113.0 などの IP の例を使用)
    - ホスト
    - ASNs
    - メール
    - WHOIS組織データ

詳細は[「あなたの攻撃面を発見](https://learn.microsoft.com/ja-jp/azure/external-attack-surface-management/discovering-your-attack-surface)する」をご覧ください

ヒント

最も簡単なパスは、ホスト、ドメイン、既知の外部 IP アドレスを指定することです。

#### イニシアティブを構成する

イニシアチブを MDEASM データ ソースに接続するには、次の手順を実行します。

1. **[イニシアティブ**] ページに移動し、[**外部攻撃 Surface Protection**] を選択し、[**イニシアティブ ページを開く**] を選択します。
2. **[データ ソースの接続**] に移動して、[設定] タブを開きます。

    注:

    以前にExternal Attack Surface Protectionイニシアチブを設定している場合、**Switchデータソース**を選択して新しいデータで再構成できます。
3. [ **Connect your MDEASM workspace]\(MDEASM ワークスペースの接続**\) を選択します。
4. イニシアチブがDefender EASM リソースからデータをプルできるようにするには、Azure にある [**概要**] ウィンドウのリソースの **[Essentials**] セクションの値を入力します。

    - **リソース名**
    - **サブスクリプション ID**
    - **リソース グループ名**
    - **Region**

    [Image: EASM イニシアティブのサイド パネルのスクリーンショット]
5. **[接続]** を選択します。 検証後、データはグラフに流れ始め、メトリックは 32 時間以内に計算されます。

外部攻撃 Surface 評価エンジンによって評価されるさまざまな公開の種類を反映するセキュリティ メトリックを使用して、セキュリティ イニシアチブ データを確認できます。 メトリックを選択して、公開されている資産とその種類などの追加情報を表示します。

また、EASMから統合されたデータをア [タックサーフェスマップ](https://learn.microsoft.com/ja-jp/security-exposure-management/enterprise-exposure-map) を使って探索し、あなたの攻撃サーフェスに関連する洞察を明らかにすることもできます。 IP アドレス、ドメイン、ホストなど、さまざまな資産を検索し、これらの資産の結果を確認できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/forescout-data-connector"} -->
## Microsoft Security Exposure Management に Forescout OT データ コネクタを統合する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/forescout-data-connector
- Summary: Microsoft Security Exposure Management で Forescout OT データ コネクタを設定する方法について説明します。

Forescout 運用テクノロジ (OT) データ コネクタを使用すると、Forescout の OT 資産と脆弱性データを Microsoft Security Exposure Management に取り込みます。

### Prerequisites

Forescout OT データ コネクタを構成する前に、次の項目があることを確認します。

- [Microsoft Defender ポータルへのアクセス](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites)。
- [データ コネクタを管理するためのアクセス許可](https://learn.microsoft.com/ja-jp/security-exposure-management/configure-data-connectors#roles--permissions)。
- Forescout の**エンドポイント**と **API キー**。

### コネクタによって取得されたデータ

Forescout OT データ コネクタは、次の資産とデバイスのプロパティを取得します。

- デバイス名 (ホスト名)
- MAC アドレス
- IP アドレス
- オペレーティング システムの詳細
- 売り手
- Model
- ファームウェア バージョン
- デバイスのカテゴリまたは種類
- シリアル番号
- デバイスの重要度
- 関連するエッジ コレクター
- 最終表示日

### Forescout OT データ コネクタを接続する

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **システム**&gt;**データ管理**&gt;**データ コネクタ**に移動します。
3. **統合コネクタで**、[カタログ] を選択**します**。
4. **[Forescout] を選択します**。
5. [ **新しいインスタンスの追加] を選択します**。
6. [ **コネクタ名**] に、コネクタ インスタンスの名前を入力します。
7. **[エンドポイント]** に、`http://`または`https://`プレフィックスを付けずに Forescout エンドポイントを入力します。
8. **API キー**に、Forescout の API キーを入力します。
9. **次へ**を選択します。
10. **MSEM (Microsoft Security Exposure Management)** が選択されていることを確認します。
11. **次へ**を選択します。
12. コネクタの詳細を確認します。
13. **接続**を選択します。

### 接続を確認する

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **システム**&gt;**データ管理**&gt;**データ コネクタ**に移動します。
3. **統合コネクタで**、[**個人用コネクタ**] を選択します。
4. 接続状態の Forescout コネクタ インスタンスが表示されることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/get-started-exposure-management"} -->
## Microsoft セキュリティ露出管理の使用を開始する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/get-started-exposure-management
- Summary: Microsoft Security露出管理ダッシュボードの使用を開始して、優先される露出リスクを解決し、インターネットに接続する資産を監視する方法について説明します。

Microsoft Defender ポータルの [Microsoft Security Exposure Management](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management) ダッシュボードを使用すると、セキュリティ チームは、露出リスクのアクション指向のビューを統合して表示できます。 クラウド リソースとデバイスからのシグナルを統合し、インターネットの露出の脆弱性、セキュリティの構成の誤り、広範なリスク要因を 1 つのエクスペリエンスに統合し、2 つの主要なアクション ( **[今すぐ解決]** と **[露出の監視]** ) を回避する作業を整理します。

### Microsoft Security Exposure Management にアクセス

Microsoft Security露出管理は、security.microsoft.com のMicrosoft Defender [ポータルに統合](https://security.microsoft.com)されています。 **露出管理**&gt;**Overview** に移動してダッシュボードを開きます。

開始する前に、ライセンス、アクセス許可、 [環境の](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites) 要件に関する前提条件とサポートを確認してください。

[Image: [今すぐ解決] セクションと [露出の監視] セクションが表示されている [Exposure Management Overview](https://learn.microsoft.com/ja-jp/security-exposure-management/露出管理の概要) ダッシュボードのスクリーンショット。]

### 今すぐ解決

[ **今すぐ解決]** セクションには、インターネットで公開されている資産とビジネスクリティカルな資産に重点を置いた、優先順位が付けされ、アクションにつながる項目が 3 つのカテゴリに分かれています。

- **パッチ** - インターネットへの露出とビジネスの重要度によって優先される既知の脆弱性に対処するソフトウェア更新プログラム。
- **軽減** - 推奨される補正コントロールを使用してすぐに修正プログラムを適用できないリスク (主にゼロデイ脆弱性)。
- **修正** — 構成ミスとセキュリティの弱点(特に、攻撃対象領域を拡大するインターネットに公開されたクラウド資産に関する問題)。

項目を選択して詳細にドリルダウンし、リンクされた修復ワークフローに従います。

### 露出の監視

[ **Monitor Exposure]** \(露出の監視\) セクションでは、組織の外部攻撃対象領域とドメイン間のセキュリティ体制をリアルタイムで確認できます。

#### インターネット公開リソース

**インターネット公開リソース**の表には、インターネットに接続する資産の種類 (クラウド資産、デバイス、シャドウ リソース) の内訳が表示されます。 このビューを使用すると、資産がインターネットに表示される外部攻撃対象領域をすばやく把握できます。

#### ドメイン イニシアチブのスコア

ドメイン イニシアチブ スコアは、コード、エンドポイント、クラウド、ID、SaaS の 5 つのドメインにわたる、組織の現在のセキュリティ体制を、目標スコアに対する割合とターゲット スコアとして示します。 これらのスコアを使用して進行状況を追跡し、ターゲットのポスチャに到達するために最も注意が必要なドメインを特定します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/initiatives"} -->
## Microsoft Security Exposure Managementにおけるセキュリティイニシアチブをレビュー - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/initiatives
- Summary: Microsoft セキュリティ露出管理を使用してセキュリティ イニシアチブを効果的に管理および追跡し、organizationのセキュリティ体制を改善する方法について説明します。

[Microsoft セキュリティ露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)は、セキュリティ イニシアチブを使用して特定のセキュリティ領域での露出を追跡する、焦点を絞ったメトリック駆動型の方法を提供します。 この記事では、イニシアチブとそのスコアを表示する方法、ターゲット スコアを設定する方法、スコアの傾向と履歴を確認する方法、関連するメトリックと推奨事項を確認する方法について説明します。 始める前に、 セキュリティ対策の前提条件をよく確認してください。

### セキュリティ イニシアチブを使用する

[Microsoft セキュリティ露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)は、セキュリティ イニシアチブを使用して特定のセキュリティ領域での露出を追跡する、焦点を絞ったメトリック駆動型の方法を提供します。 この記事では、イニシアチブとそのスコアを表示する方法、ターゲット スコアを設定する方法、スコアの傾向と履歴を確認する方法、関連するメトリックと推奨事項を確認する方法について説明します。 始める前に、 [セキュリティの取り組み](https://learn.microsoft.com/ja-jp/security-exposure-management/exposure-insights-overview#security-initiatives) を理解し、セキュリティ曝露管理と連携する [ために必要な前提条件や権限](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites) を確認しましょう。

### 前提条件

セキュリティ施策に取り組む前に、以下の前提条件と注意事項を確認してください。

- 始める前に [Exposure Insightsでセキュリティ施策](https://learn.microsoft.com/ja-jp/security-exposure-management/exposure-insights-overview#security-initiatives) について学んでおきましょう。
- セキュリティ露出管理を操作するために[必要な前提条件とアクセス許可を確認](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites)します。
- プレビュー段階のイニシアチブは、それに応じてマークされます。 これらのプレビュー イニシアチブはまだ開発中であり、変更される可能性があります。
- Defender ポータルでの Defender for Cloud の統合により、一部のレガシ要素が更新されていることに注意してください。たとえば、イニシアティブ カタログからの脅威ベースのイニシアチブが一時的に削除され、将来のリリースで返される可能性があります。

### セキュリティイニシアチブのページを見る

[Exposure insights initiativesページ](https://security.microsoft.com/exposure-initiatives)は、あなたのセキュリティ施策とその進捗について詳細な洞察を提供します。

注:

Endpoints データに関連する [イニシアティブ] ページに表示されるすべての情報は、ユーザーのスコープに基づいています。 これには、イニシアチブ スコア、メトリックの進行状況、履歴の推論が含まれます。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)に移動します。
2. ナビゲーション バーの [Exposure management] セクションで、**[Exposure insights - Initiatives]&gt;** を選択して、[\[Exposure insights initiatives\]](https://security.microsoft.com/exposure-initiatives) ページを開きます。

    [Image: [セキュリティ露出管理 イニシアティブ] ウィンドウのスクリーンショット。]
3. 右上隅に配置されている **[デバイス グループでフィルター]** を使用して、フィルターを絞り込みます。

    [Image: デバイス グループ フィルターのスクリーンショット]
4. 関連するデバイス グループを選択し、イニシアチブ データが再計算されます (エンドポイント データに関連する場合のみ)。

    [Image: [デバイス グループ別のフィルター] サイド ウィンドウのスクリーンショット。]
5. 必要に応じてスクロールしてドリルダウンして、ページに一覧表示されているイニシアチブを確認します。
6. イニシアチブページでイニシアチブをお気に入りに登録するには、イニシアチブウィンドウの **星** アイコンを選択するか、個々のイニシアチブでお **気に入りにマーク** します。
7. すべてのイニシアチブについて、次の情報を確認できます。

    - **過去 14 日間** のイニシアチブ スコアの変化を示す 14 日間の変化傾向グラフ
    - **イニシアティブ名**
    - **お気に入りの** インジケーター (オン/オフの切り替え)
    - **イニシアチブの現在のスコア**
    - このイニシアティブに貢献するプログラムまたはワークロード、またはこのイニシアチブによって要求される**プログラム**またはワークロード
8. 小さな概要を開くイニシアティブを選択し、[ **イニシアティブ ページを開く** ] を選択して問題を確認または修復します。 イニシアチブ ページには、次のような追加情報が含まれています。

    - イニシアチブに対する目標スコア
    - organizationのニーズに適したカスタム ターゲット スコアを設定する手段
    - 説明
    - 関連するセキュリティに関する推奨事項
    - イニシアチブに関連するすべてのメトリック (該当する場合)。
    - メトリックの傾向グラフとドリフトの変化 (該当する場合)。
    - スコアの変更履歴
    - 関連する脅威

    [Image: ランサムウェア イニシアチブのスクリーンショット。]

### セキュリティイニシアチブの目標スコアを設定しましょう

イニシアチブのカスタム ターゲット スコアを設定するには、次の手順に従います。

1. イニシアチブのターゲット スコアをカスタマイズするには、[イニシアティブ] を選択します **。**
2. 個々のイニシアチブを選択し、[ **ターゲット スコアの設定** ] を選択して、イニシアチブの目標スコアの設定ウィンドウを開きます。
3. 新しい目標スコア率を設定し、[ **適用**] を選択します。

[Image: イニシアチブターゲットを設定するウィンドウのスクリーンショット。]

### セキュリティイニシアチブのスコアトレンドをレビュー

スコアの変更により、イニシアチブの目標をどの程度達成しているかについての有益なフィードバックが得られます。

1. 特定のイニシアチブのイニシアチブページから、全体の **14日間変化トレンドグラフ** と **14日間のドリフト変化** を確認し、イニシアチブスコアの変化を視覚的およびパーセンテージで追跡します。
2. メトリックを使用したイニシアチブの場合は、メトリックごとの傾向と誤差データも調べることができます。

### セキュリティイニシアチブの歴史を振り返る

履歴ビューを使用して、イニシアチブ スコアが時間の経過と共にどのように変化したかを調べます。

1. 小さな概要を開くイニシアティブを選択し、[ **Open initiative page-&gt; History** ] を選択して、時間の経過に伴う変更を表示します。
2. タイム テーブルを参照して、調べる特定のタイム ポイントを選択します。

    1. 必要に応じて、特定のタイム ポイントをフィルター処理します。
    2. タイム ポイントを選択し、イニシアチブ スコアに対する割合の影響と変更の理由を確認します。
    3. メトリックを選択して、変更の効果をさらに調べることができます (該当する場合)。
    4. [ **公開された資産への変更** ] ドロップダウンを開き、変更された上位 100 個までの資産を表示します。 状態は、資産公開が追加されたか削除されたかを示します。

[Image: 履歴サイド パネルのスクリーンショット]

### メトリックと推奨事項を確認する

イニシアチブ メトリックと関連する推奨事項を確認するには、次のビューを使用します。

1. イニシアチブに関連付けられているメトリックを確認するには、[ **露出分析情報] -&gt; [イニシアティブ] -&gt; [セキュリティ メトリック]** を選択します。
2. 必要に応じて見出しで並べ替えます。
3. イニシアティブに関連する推奨事項を表示するには、**Exposure insights &gt; イニシアティブ &gt; セキュリティの推奨事項** を選択します。

    *現在*資産に適用され、Microsoft セキュア スコア または Microsoft Defender for Cloud でアクティブになっている推奨事項のみが表示されます。
4. 必要に応じて、見出しで並べ替えるか、状態、ソース、影響、ワークロード、またはドメインでフィルター処理します。
5. *準拠していない*推奨事項などの推奨事項を選択し、[**管理**] を選択して、Microsoft Defender 脆弱性の管理など、元のワークロードの推奨事項を修復します。

    [Image: イニシアチブの [セキュリティに関する推奨事項] タブのスクリーンショット。]

### セキュリティ イベントを確認する

セキュリティ イベントは、イニシアティブとメトリック スコアの低下を追跡して、それらが組織のセキュリティ体制にどのように影響するかを理解するのに役立ちます。

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、[**露出管理**&gt;**Exposure insights**&gt;**Events** を選択して、[[イベント](https://security.microsoft.com/exposure-events)] ページを開きます。
2. [予定表] ドロップダウンで必要な時間範囲を選択します。
3. イニシアティブ スコアドロップイベントまたはメトリックスコアドロップイベントでフィルタリングするには、[ **フィルター]** またはスコアドロップイベント数量を選択します。
4. 特定のイベントを選択して **、[イニシアティブ]** または [ **メトリック]** で開きます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/initiatives-list"} -->
## Microsoft Security露出管理のセキュリティ イニシアチブ カタログ - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/initiatives-list
- Summary: Microsoft Security Exposure Management のセキュリティ イニシアチブ カタログのカタログ。

これは、Microsoft Security Exposure Management のセキュリティ イニシアチブ カタログのカタログです。 各イニシアチブは、organizationのセキュリティ体制の管理と改善に役立つよう設計されています。

### ビジネスEmail侵害 - 金融詐欺

ビジネス メール侵害 (BEC) の金融詐欺は、お金や機密情報を盗むことを目的としたソーシャル エンジニアリング攻撃です。 攻撃者はターゲットをだまして、信頼できるエンティティとやり取りしていると信じ込み、個人またはプロフェッショナルのビジネスを行います。 標的を欺いた後、攻撃者は貴重な情報を共有したり、支払いを処理するように彼らを誘導します。

### CIS Microsoft 365 基礎ベンチマーク

CIS Microsoft 365 Foundations ベンチマーク (v3.0.0) は、インターネット セキュリティセンター (CIS) によって開発された一連のセキュリティ評価です。 Microsoft 365 のセキュリティで保護されたベースライン構成を確立するための規範的なガイダンスを提供します。 ベンチマークには、システムを安全に構成するための構成基準とベスト プラクティスが含まれています。 ベンチマークは、サイバー攻撃から IT システムとデータを防御するためのセキュリティ標準として国際的に認識されています。 このイニシアチブには、CIS によって推奨されるセキュリティ評価のサブセットが含まれています。

### クラウド セキュリティ [プレビュー]

このイニシアチブには、クラウド セキュリティ カバレッジ、ROI、正常性、構成、パフォーマンスの状態が反映されます。 これは、複数のドメインと規範にわたる測定で構成され、セキュリティ マネージャーにクラウド運用での体制の適用方法の概要を示します。

注:

現在のクラウド イニシアチブは近日中に廃止される予定です。 新しいクラウド イニシアチブが近日中に提供される予定です。 更新プログラムとサポートに使用してください。

### 重要な資産保護

重要な資産保護とは、さまざまな脅威やリスクからorganizationの最も価値のある重要な資産を保護するために実装される戦略、プロセス、テクノロジを指します。 これには、これらの重要な資産の回復性と整合性を確保するために、対象となるセキュリティ対策の特定、優先順位付け、適用が含まれます。

[詳細については、こちらを参照してください。](https://aka.ms/xspm/cspm)

### エンドポイントのセキュリティ

物理ワークステーション、仮想ワークステーション、サーバー、携帯電話のカバレッジと構成を監視します。

### エンタープライズ IoT セキュリティ

IoT デバイスは、多くの場合、エンドポイント、相互、またはインターネットに接続されます。つまり、サイバー攻撃の標的となる可能性があります。 企業は、拡散、構成、接続、公開、動作など、IoT デバイスのセキュリティを監視することが不可欠です。 このイニシアチブにより、企業内の IoT デバイスによって発生するリスクと、organizationがそれを軽減するために必要な回復性が全体的に可視化されます。

[詳細については、こちらを参照してください。](https://learn.microsoft.com/ja-jp/defender-for-iot/review-security-initiatives)

### 外部攻撃 Surface Protection

外部攻撃Surface管理 (EASM) イニシアチブでは、Defender EASMを使用してデジタル攻撃surfaceを継続的に検出してマップし、オンライン インフラストラクチャの外部ビューを提供します。 これにより、セキュリティと IT チームが不明な資産を特定し、リスクの優先順位を付け、脅威を排除し、ファイアウォールを超えて制御を拡張できます。

[詳細については、こちらを参照してください。](https://learn.microsoft.com/ja-jp/security-exposure-management/external-attack-surface-management-initiative)

### Codename MDASH - Agentic コード スキャナー (プレビュー)

Codename MDASH - Agentic コード スキャナーは、接続されているリポジトリ全体でエージェント コード スキャンによって検出されたコード レベルの弱点を示すエージェント コード セキュリティ イニシアチブです。 セキュリティ スコアを表示し、AI 分類を使用して結果をトリアージし、リスク ホットスポットを特定し、スキャンの詳細を確認します。 このページには、過去 90 日間のアクティビティが反映されます。

[詳細については、こちらを参照してください。](https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-initiative)

### ID セキュリティ

ID セキュリティは、個人と組織のデジタル ID を保護する方法です。 これには、機密データやシステムへのアクセスに使用できるパスワード、ユーザー名、およびその他の資格情報の保護が含まれます。 ID セキュリティは、フィッシング、マルウェア、データ侵害など、さまざまなサイバー脅威から保護するために不可欠です。 積極的な手順を実行することで、組織はデジタル ID と機密データをサイバー脅威から保護するのに役立ちます。

### OT セキュリティ [プレビュー]

このイニシアチブでは、ネットワーク層の監視を採用することで、組織内の運用テクノロジ (OT) 環境を監視および保護します。 物理サイト間のデバイスを識別し、そのリスクを特定し、OT システムの包括的な保護とセキュリティ管理を保証します。

[詳細については、こちらを参照してください。](https://learn.microsoft.com/ja-jp/defender-for-iot/review-security-initiatives)

### ランサムウェア保護

ランサムウェア攻撃は近年ますます一般的になり、組織に壊滅的な影響を与える可能性があります。 組織は、ランサムウェアに対する優れたセキュリティ体制の管理に積極的に取り組むことができます。 最初の手順の 1 つは、推奨されるコントロールが配置され、適切に構成されていることを確認することです。これにより、企業ネットワークや資産へのランサムウェア攻撃が成功するリスクが軽減されます。

### SaaS セキュリティ

このイニシアチブでは、SaaS (サービスとしてのソフトウェア) のセキュリティ カバレッジ、正常性、構成、およびパフォーマンスの現在の状態が表示されます。 これは、複数のドメインと規範にわたるメトリックで構成され、セキュリティ マネージャーに SaaS セキュリティ体制管理の概要を提供します。 このイニシアチブを最大限に活用するには、Microsoft 365、Salesforce、ServiceNow、GitHub、Okta、Citrix ShareFile、DocuSign、Dropbox、Google Workspace、NetDocuments、Workplace (プレビュー)、Zendesk、Zoom (プレビュー)、Atlassian のアプリケーション コネクタをアクティブにします。 コネクタの有効化の詳細については、以下をご覧ください。 https://aka.ms/AAs4lmg

[詳細については、こちらを参照してください。](https://learn.microsoft.com/ja-jp/defender-cloud-apps/saas-security-initiative)

### 脆弱性評価

このイニシアチブは、セキュリティ マネージャーが、organizationのデジタル環境全体で脆弱性や構成の誤りを継続的に評価および分析するための中心的なハブとして機能します。 ユーザーは、IT インフラストラクチャとクラウド内の脆弱性を積極的に識別、優先順位付け、追跡、委任できます。 ユーザーは、organizationのセキュリティ体制をリアルタイムで可視化し、リソースの投資と配置に関するデータドリブンの意思決定を可能にします。 このコラボレーション環境により、脆弱性管理に対する包括的なアプローチが保証され、利害関係者はセキュリティ防御を積極的に強化し、攻撃対象領域を減らし、進化するサイバー脅威に対する全体的な回復性を高めることができます。

注:

脆弱性評価イニシアチブは、新しいクラウド イニシアチブの一部であるため、間もなく廃止される予定です。 更新とサポートには、新しいクラウド イニシアチブを使用します。

### ゼロ トラスト (Foundational)

ゼロ トラストは、3 つの原則に従うセキュリティ戦略です。明示的に検証し、最小限の特権アクセスを使用し、侵害を想定します。 このイニシアチブは、Microsoft のゼロ トラスト導入フレームワークに従って、ゼロ トラスト戦略の次の手順を特定するのに役立ちます。

[詳細については、こちらを参照してください。](https://aka.ms/xspm/zeroTrustLearnMore)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/integration-licensing"} -->
## Microsoft セキュリティ露出管理の統合とライセンス - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/integration-licensing
- Summary: 統合機能、ライセンス オプション、およびMicrosoft セキュリティ露出管理の使用を開始する方法について説明します。

Microsoft セキュリティ露出管理は、さまざまな Microsoft サービスと外部データ ソースからのセキュリティ体制情報を包括的に統合し、堅牢なセキュリティ管理と詳細な分析情報を確保します。

### セキュリティ露出管理に統合されているもの

現在、セキュリティ露出管理では、次のようなワークロードからのセキュリティ体制の情報と分析情報が統合されています。

- Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）
- Microsoft Defender for Identity
- Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）
- Office のMicrosoft Defender
- Microsoft Defender for IoT
- Microsoft セキュア スコア
- Microsoft Defender 脆弱性の管理
- Microsoft Defender for Cloud
- Microsoft Entra ID
- Microsoft Defender 外部攻撃面管理 (EASM)

Microsoft サービスに加えて、セキュリティ露出管理を使用すると、外部データ ソースに接続して、セキュリティ体制管理をさらに強化および拡張できます。 データ コネクタの詳細については、「 [データ コネクタの概要](https://learn.microsoft.com/ja-jp/security-exposure-management/overview-data-connectors)」を参照してください。

### Microsoft Security Exposure Management はどのように購入できますか?

Exposure Management は、Microsoft Defender ポータルで https://security.microsoft.com から利用できます。

ライセンス要件に従って、Microsoft Defender ポータルの露出管理ブレードと機能にアクセスします。

次のライセンスを使用すると、すべてのMicrosoft セキュリティ露出管理 エクスペリエンスにアクセスできます。

- Microsoft 365 E5 または A5
- Microsoft 365 E5 Security アドオンを使用したMicrosoft 365 E3
- Enterprise Mobility + Security E5 アドオンを使用したMicrosoft 365 E3
- Microsoft 365 A5 セキュリティ アドオンを使用したMicrosoft 365 A3
- Windows 10 Enterprise E5 または A5
- Windows 11 Enterprise E5 または A5
- Enterprise Mobility + Security (EMS) E5 または A5
- Office 365 E5 または A5
- Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）
- Microsoft Defender for Identity
- Microsoft Defender for Cloud AppsまたはCloud App Discovery
- Microsoft Defender for Office 365 (プラン 2)
- Microsoft 365 Business Premium
- Microsoft Defender for Business
- Microsoft Defender for Cloud

上記のツールや、クラウド、Microsoft Defender クラウド セキュリティ態勢管理、Microsoft Defender 外部攻撃面管理用のMicrosoft Defenderなどの他の Microsoft セキュリティ ツールからのデータの統合は、これらのライセンスで利用できます。

Microsoft 以外のセキュリティ ツールの統合は、接続されたセキュリティ ツールの資産の数に基づく従量課金ベースのコストになります。 外部コネクタはパブリック プレビュー中は無料であり、GA で外部コネクタの課金を開始する前に価格が発表されます。

次のライセンスでは、Microsoft セキュア スコア エクスペリエンスへのアクセスのみが許可されます。

- Microsoft 365 E3
- Microsoft 365 A3
- Microsoft Defender for Office 365 (プラン 1)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/manage-exemptions-defender"} -->
## 免除を管理する（プレビュー） - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/manage-exemptions-defender
- Summary: Microsoft Defenderポータルで推奨免除の作成と管理方法を学びましょう。範囲、権限、ライフサイクル管理、移行ガイダンス、制限事項などが含まれます。

例外は、セキュリティチームが対応が必要なリスクに集中しつつ、修正を必要としない検出結果の管理された記録を維持するのに役立ちます。 所見がレビューされ、偽陽性と判断された場合、他の統制でカバーされている場合、一時的に保留された場合、またはリスクとして受け入れられた場合に例外を適用してください。 各適用除外はその範囲、一致条件、正当な理由、レビュー期間を記録し、組織が可視性や責任を失うことなく運用上のノイズを減らすのに役立ちます。

Note

免除は現在**クラウドリソース**にのみ適用されます。

**デバイス**の場合は、**例外オプション**を推奨エクスペリエンスから直接使ってください。

**SaaSアプリ、アイデンティティ、データ**については、免除を管理する代替方法として、推奨事項の「**ステータス編集およびアクションプラン**」を使用してください。

[Image: Microsoft Defenderポータルのポリシーページにある免除タブのスクリーンショット。]

### 除外を使用する理由

適用除外は、セキュリティに関する検出結果を非公式に抑制する代わりに、構造化された代替手段を提供します。 組織が次を行うことを支援します。

- 対策が必要なセキュリティ検出結果にリソースを集中させましょう。
- 関連する範囲にわたり、一貫して文書化されたリスク判断を適用してください。
- 例外を中央集権的なルールで管理することで、繰り返し作業を減らしましょう。
- ガバナンス、監査、コンプライアンスに必要な正当な理由と裏付けとなるコンテキストを記録します。
- 有効期限やライフサイクルレビューを通じて、受け入れられたリスクを再評価します。
- 調査および攻撃経路のエクスペリエンスにおける免除対象の検出項目のセキュリティ コンテキストを保持すること。

### ユースケース例

検出結果が生成・審査され、組織が現在は是正措置を必要としないと判断した後に免除を作成しましょう。 一般的なシナリオは次のとおりです。

- この結果は偽陽性です。
- 組織はリスクを検討し、受け入れました。
- サード パーティのコントロールでリスクに対処します。
- 代替の緩和策はすでに用意されています。
- 修復は、文書化された業務上の理由や技術的な理由で延期されます。

### ルールを削除しますか、適用除外を作成しますか?

推奨方針と免除の両方で推奨の動作を制御できますが、それぞれ異なるガバナンスの目的に寄与しています。 推奨事項が特定の範囲で評価されるべきでない場合にポリシー変更を適用してください。 推奨が有効であるが、一時的に是正措置が不要であり、ガバナンス、監査、コンプライアンスの目的で追跡されるべき場合に免除を適用してください。

| Action | それが何をするか | 次の場合に選択します。 |
| --- | --- | --- |
| ポリシーからルールを削除してください | 選択したポリシー スコープに対して、ルールが推奨事項と検出結果を生成しないようにします。 その範囲内の資産は、もはやこの規則に対して評価されません。 | この勧告は選ばれた範囲には関連せず、決して適用されるべきではありません。 これは、どのセキュリティ管理を評価すべきかを定義する長期的な政策決定です。 詳細については、「[ポスチャ ポリシーの管理](https://learn.microsoft.com/ja-jp/security-exposure-management/manage-posture-policies-defender)」を参照してください。 |
| 除外を作成する | ルールを有効に保ち、検出結果の評価を継続しますが、一致する検出結果は承認された範囲および審査期間中は**除外済み**としてマークされます。 | この検出結果は有効ですが、修復は一時的に延期されるか、適用除外として承認されます。 適用除外は、ガバナンス、監査、コンプライアンスのニーズに対して可視性、正当な理由、所有権、レビュー追跡を維持します。 |

### 始める前の準備

#### 環境がDefenderで管理されているか確認してください

Defenderで作成された免除は、Defenderで管理される環境に属する資産にのみ適用されます。 管理場所は以下のいずれかの方法で確認できます:

- 推奨事項エクスペリエンスから、**Managed in** プロパティを確認し、値が **Defender** であることを確認しましょう。
- クラウド環境管理から、クラウド**環境管理**ページを開き、該当する環境がDefenderで管理されているか確認してください。

もし発見がAzureで管理されている資産に影響を与える場合、選択肢は2つあります:

- 環境をDefenderに接続し、免除管理をDefenderを通じて継続してください。
- Azureで適用除外を作成します。 詳細については、「[推奨の対象外にするリソース](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/exempt-resource)」をご覧ください。

#### Permissions

[Microsoft Defender 統一ロールベースアクセス制御(RBAC)は](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)、免除へのアクセスを制御します:

| ロールまたはアクセス許可 | アクセス |
| --- | --- |
| グローバル管理者またはセキュリティ管理者 | テナント全体の免除を含む、既存および将来のすべての範囲で免除を閲覧、作成、編集、削除が可能です。 |
| 露出管理 (管理する) | ユーザーに割り当てられたスコープの免除を作成、編集、削除が可能です。 管理権限はルールに含まれるすべてのスコープで必要です。 |
| 露出管理 (読み取る) | 割り当てられたスコープの免除は表示できますが、作成・編集・削除はできません。 |

適用除外管理を委任するには、Microsoft Defender ポータルで **[システム]**&gt;**[アクセス許可]**&gt;**[Microsoft Defender XDR]**&gt;**[ロール]** に移動し、必要なアクセス許可と範囲を持つロールを作成または更新します。

### 除外を作成する

**[露出管理]**&gt;**[ポリシー]**&gt;**[適用除外]** に移動し、**[適用除外の作成]** を選択します。 作成プロセスには 4 つの意思決定が含まれます。

| 作成セクション | 定義の対象 | 重要なガイダンス |
| --- | --- | --- |
| 詳細と範囲 | 例外名およびその例外が適用される環境や資産。 | 承認されたリスク判断を表すために、可能な限り最も狭いスコープを使用しましょう。 選択できるのはDefender管理の環境と資産のみです。 グローバル管理者およびセキュリティ管理者のみが、 **すべての接続環境**に適用される免除を作成できます。 |
| Conditions | 免除が適用される検出結果 (特定の推奨事項、推奨事項カテゴリ、またはリスク基準など)。 | 状態が静的か動的かを慎重に確認してください。 動的条件は、定義された基準に合致する今後の検出結果 (**[低]** リスク レベルのすべての推奨事項など) に自動的に適用されます。 |
| 理由と期間 | 事業の正当化、裏付け証拠、免除期間。 | リスクを受け入れた理由、補償措置、関連証拠を文書化してください。 期限付きの免除を使い、見直し日や有効期限を定めてください。 |
| 確認と作成 | 提出前の完全な免除設定 | 選択された範囲と影響を受ける検出結果を確認し、適用除外が、承認されたビジネス上の意思決定の範囲を超えないようにします。 |

除外が送信されると、Microsoft Defenderは除外を処理し、一致する検出結果を更新します。 検出結果のステータス、曝露計算、関連するポスチャメトリクスの変更は、すぐに反映されない場合があります。

[Image: Microsoft Defenderポータルで免除を作成する際の名前と範囲のステップを示すスクリーンショットです。]

### 推奨事項から適用除外を作成する

推薦から直接免除を作成することもできます。 推奨事項から起動すると、Defender は選択された推奨事項に基づいて適用除外条件を自動的に事前設定して構成作業を減らし、適用除外が目的の検出結果をターゲットにしていることを保証します。

[Image: セキュリティの推奨事項に対する「免除を作成」と「Azure portal で管理」アクションのスクリーンショット。]

#### 事前入力されているものは何でしょうか?

- 適用例外条件は自動的に **[推奨事項による]** に設定され、適用例外の作成元となった推奨事項に基づきます。 この条件は作成フロー中に変更できません。
- 免除作成時に選択した資産が自動的にスコープに入力されます。 必要に応じて、免除を申請する前に範囲をさらに絞り込む、狭めたり、拡大したりできます。

選択にDefender管理資産とAzure管理資産の両方が含まれている場合、Defenderの免除はサポートされるDefender管理資産にのみ適用されます。 残りの資産を Azure で管理するか、関連する環境を Defender 管理に移動します。

Tip

もし現在特定の推奨があるすべての資産を免除することが目的であれば、免除を作成する前に**「推奨タイトル別」**ビューに切り替えてください。 これにより、影響を受けるすべての資産をレビューし、推奨セット全体にわたって一貫した免除決定を適用することが容易になります。

### 脆弱性(CVE)に対する免除を作成する

推奨事項の免除に加え、クラウドリソースで発見された特定の脆弱性(CVE)も免除できます:

Note

CVEの免除は、Defenderで管理される環境のクラウドリソースにのみ適用されます。 デバイスについては、[Microsoft Defender 脆弱性の管理 の例外を使用します](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-exception)。

CVE免除は、推奨事項全体ではなく、脆弱性そのものを対象とします。 CVEを含む推奨事項は、残っている非免除CVEに基づいて再評価されます。

#### CVE免除を作成する

CVE免除を作成するには、**Exposure Management**&gt;**Policies**&gt;**Vulnerability** に移動し、**免除の作成**を選択します。

#### CVE免除条件

各免除ルールは単一の条件を使用します。 複数の条件を同じルール内で組み合わせることはできません。 次のいずれかの条件を選択します。

| 状態 | これが免除するもの |
| --- | --- |
| **CVE ID** | 選択した特定のCVE。 |
| **重症度** | 選択したレベルより低い重大度のCVE。 選択されたレベル自体は免除されていません。 たとえば、**高**を選択した場合、中および低の CVE は免除されます。 |
| **CVSSスコア(未満)** | 指定した値より低い CVSS スコアを持つ CVE。 |

Important

重症度とCVSSの条件は動的です。 また、将来その条件に該当する新規CVEにも適用されます。 意図した以上に免除しないようにするため、これらの条件を限定範囲と短期間で組み合わせること。

#### CVE例外があなたの調査結果に与える影響

Note

新規、更新、または削除されたCVE免除が環境に反映されるまでに数時間かかることがあります。

CVE免除が有効な場合:

- 免除されたCVEは、選択した範囲の脆弱性リストや資産・ソフトウェアページには表示されません。
- 免除された CVE は、エクスポージャー、リスク、またはセキュア スコアの計算には寄与しません。
- 推奨事項の **すべて**のCVE が免除されている場合、その推奨事項は環境に表示されません。
- 推奨事項のうち **一部の** CVEのみが免除されている場合、その推奨は有効なままです。 その重大度、エクスポージャー、スコアにカウントされるのは、免除されていないCVEのみです。
- すべての CVE が免除されている推奨に、その免除対象外の新しい CVE が追加された場合、その勧告は再度表示されます。

免除された CVE は脆弱性、資産、またはソフトウェアのビューには表示されないため、どの CVE が免除されているか、および各ルールがどこに適用されるかを確認するには、**Exposure Management**&gt;**Policies**&gt;**Vulnerability** の下にある免除ルールを確認してください。

CVE免除が削除または期限切れになると、Microsoft Defenderは影響を受けたCVEを再評価します。 依然として適用されるCVEはアクティブ状態に戻り、ポスチュールおよびリスク計算で再度カウントされます。

### 免除ライフサイクルの管理

免 **除ルール** ページを使って、組織の免除決定を確認し、そのライフサイクルを管理してください。

- ルールの範囲、条件一致、正当化、所有者、またはレビュー期間が変更された際には、ルールを編集してください。
- 例外が無効となり、一致する結果がアクティブな修復追跡に戻る場合はルールを削除してください。
- 承認されたリスク期間が終了する前に期限切れのルールを確認してください。
- 期限切れの規則を過去の決定の証拠として検証し、新たな評価が必要かどうかを判断してください。

Note

同じ推奨に複数の免除が適用される場合、その推奨は最後の有効な免除が期限切れになるか削除されるまで、Azureで作成されたかMicrosoft Defenderで作成されたかに関わらず免除されたままです。

適用除外が削除されたり有効期限に達したりすると、Microsoft Defender は自動的に影響を受けた検出結果を再評価します。 依然として修正が必要な所見は **Active** 状態に戻り、再びセキュリティ態勢やリスクの計算に寄与します。 もはや適用されない検出結果は影響を受けません。

### 免除の効果を理解する

免除が有効な場合、一致する検出結果は **免除**としてマークされます。 この免除は発見の扱い方を変えますが、発見自体、その裏付けとなる証拠、または他のセキュリティシグナルとの関係を取り除くものではありません。

適用除外された検出結果は、Microsoft Defender の調査およびドリルダウン エクスペリエンス全体で引き続き利用できます。 現在のフィルターによっては、免除された検出結果がデフォルトで非表示になる場合があります。 それらを確認するには、状態フィルターに **[除外]** の検出結果が含まれるように更新してください。

#### スコアへの影響

免除された結果は、免除が有効な間は適用されるセキュリティスコアの計算から除外されます。 スコアへの影響は、免除の範囲や製品体験によって異なります。

#### 攻撃経路

推奨を免除しても、関連する攻撃経路から除外されるわけではありません。 Microsoft Defenderは引き続きこの推奨を攻撃経路分析に含めており、明確に**除外済み**対象として示しています。 これにより、セキュリティチームは受け入れられたリスクの潜在的な影響を理解し、推奨が全体的なリスク露出にどのように寄与するかについて可視性を維持し、セキュリティ体制やビジネス要件が変わった場合に免除を再評価できます。

### 既存のAzure免除とDefenderへの移行

このセクションは主に、これまで Azure で推奨事項や適用除外を管理してきたが、**[Defender で管理]** されるように環境を現在移行している組織に関連するものです。 この移行期間中、Microsoftは既存のAzure免除構成を維持しつつ、新たな免除決定を管理するための中央拠点としてDefenderを確立しています。

#### 適用除外の所有者の仕組み

移行期間中、Microsoft DefenderとAzureは共存可能です。 免除ルールは作成元のポータルが所有していますが、推奨ステータスは各エクスペリエンス間で一貫しています。

- Azureで作成された免除ルールは引き続きAzureで管理されます。
- Defenderで作成された除外ルールは、Defenderの**除外ルール**ページから管理されます。
- 免除ルールの定義はAzureとDefender間で同期やコピーは行われません。
- AzureおよびDefenderの免除は対応する推奨事項に影響を与えます。
- 推奨ステータスと免除状態は、どのポータルが免除ルールを所有しているかに関わらず一貫しています。

#### 既存の Azure の適用除外

環境が**Defenderで管理**される場合、Microsoftは以前Azureで作成された免除ルールを引き続き尊重します。

- 既存のAzureの免除は、推奨ステータスやセキュリティ体制の計算に引き続き影響を与えています。
- セキュリティチームはこれらの免除をAzureで編集または削除し続けることができます。
- これらのAzureで作成された免除は、Defenderでは管理可能な免除ルールとしては表示されません。

このアプローチにより、組織は既存のリスク受け入れ決定を妨げることなく、過去の免除ルールの即時移行を必要とせずにDefenderへ移行できます。

#### 新しい適用除外の作成

環境が**Defender で管理対象になった**後は、その範囲の新たな免除をDefenderで作成しなければなりません。 サポートされているポータル エクスペリエンスを通じて、これらのスコープに対して新しい Azure の免除は作成できません。

この所有モデルにより、セキュリティチームは新たな免除決定を集中管理しつつ、既存のAzure構成を維持しながら運用できます。 また、同じDefender管理範囲に対して異なるポータルで競合する新規ルールを作成することも防いでいます。

### 制限事項

Microsoft Defenderポータルにおける免除管理には以下の制限が適用されます:

- 既存のAzureの免除は、環境がDefenderで管理された後も引き続き維持されますが、自動的にDefenderポータルに移行されるわけではありません。
- 処理、ステータス更新、スコア再計算、およびポータル間ステータス伝播は即時ではなく、追加の処理時間が必要です。

### Microsoft Defender で除外管理を使う理由

Microsoft Defenderでクラウド セキュリティ体制を管理する組織は、エクスポージャー管理ワークフロー全体に直接統合された一元的な例外管理エクスペリエンスを利用できます。 Azureは引き続き免除管理をサポートし、Defenderはすべてのワークロードにわたるセキュリティ体制と関連する決定事項を単一の場所から管理したい組織向けに、統一されたエクスペリエンスを提供します。

- **柔軟な範囲**: Defender により、組織はサポートされている環境と資産全体にわたって適用除外を作成できるため、従来の Azure の階層に基づく範囲設定よりも柔軟に範囲を選択できます。
- **管理上の負担削減**:集中管理され再利用可能な免除ルールは、複数のAzureサブスクリプション、管理グループ、スコープ間で作成・維持すべき免除の数を減らすのに役立ちます。
- **細かなセキュリティ権限**: Microsoft Defender XDR unified RBACは、組織が読み取り権限と管理権限を分離し、Azure の管理ロールだけに頼ることなく、免除管理を特定のセキュリティ チームに委任できるようにします。
- **ライフサイクルガバナンス設計:**Azureは免除管理もサポートしますが、Defenderはよりセキュリティ重視のガバナンス体験を提供します。 免除には審査期間や義務的な有効期限が含まれ、監査やコンプライアンス評価時に一時的なリスク受容決定の追跡、レビュー、検証が容易になります。 セキュリティチームは、期限切れが近づいている免除を簡単に特定し、期限切れの免除をレビューし、定期的に受け入れられたリスクを再評価することができます。
- **免除処理の迅速化**: Defenderで作成された免除は通常、Azureでの同等の免除よりも速く、推奨事項の状態、スコア計算、関連エクスペリエンスに反映されます。 Microsoftは、免除の変更が発効するまでの時間をさらに短縮するため、処理効率の向上を続けています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/manage-posture-policies-defender"} -->
## ポスチャーポリシーの管理(プレビュー) - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/manage-posture-policies-defender
- Summary: Microsoft Defender ポータルでのポスチャー ポリシーの管理方法 (ポリシーの種類、権限、ポリシーの影響、移行ガイダンス、制限事項などを含む) について説明します。

ポスチャ ポリシーは、評価の対象となるセキュリティ ポスチャの推奨事項および推奨事項が適用される範囲が定められています。 組織は異なる環境でポリシーを設定し、推奨事項の評価を自社のビジネス、コンプライアンス、運用要件に合わせることができます。

Note

現在、ポスチャーポリシーは **クラウドリソース**のみで利用可能です。

### なぜ姿勢ポリシーを使うのか?

ポスチャーポリシーは、組織がMicrosoftのデフォルトのセキュリティ推奨事項を自社のセキュリティ、コンプライアンス、運用要件に合わせて調整するのに役立ちます。 Microsoftのベースラインは強力な出発点を提供しますが、組織はしばしば、どのセキュリティルールを評価すべきかを定義したり、ルールパラメータをカスタマイズしたり、異なる環境に応じた推奨カバレッジを調整したりするために、追加の柔軟性を必要とします。

ポスチャ ポリシーを活用することで、セキュリティ チームは高機密環境により厳格な要件を適用し、組織固有のルールやコンプライアンス駆動のルールを追加し、リスクの低い環境での不要なノイズを削減できます。 これにより、推奨事項がビジネスの優先事項、規制義務、各環境に期待されるセキュリティ体制と整合し、より関連性が高く実行可能な結果が得られます。

### 始める前の準備

#### 環境がDefenderで管理されているか確認してください

Defenderで作成されたポリシーは、Defenderで管理されている環境にのみ適用されます。 管理場所は以下のいずれかの方法で確認できます:

- 推奨事項エクスペリエンスから、**Managed in** プロパティを確認し、値が **Defender** であることを確認しましょう。
- クラウド環境管理から、クラウド**環境管理**ページを開き、該当する環境がDefenderで管理されているか確認してください。

環境がAzureで管理されている場合、その環境をDefenderに接続し、Defenderを通じてポスチャーポリシーの管理を続けるか、該当する設定をAzureで管理し続けることができます。

#### Plans

ポスチャーポリシーは、適格なMicrosoft Defenderプランが有効になっている環境でのみ利用可能です。

- 有効な適格プランが存在する環境のみをポリシースコープとして選択できます。
- 有効な対象プランが1つもない環境はポリシー割り当てに利用できません。
- 組織全体でプランが有効になっていなければ、推奨ポリシー体験は利用できません。

#### Permissions

[Microsoft Defender 統一ロールベースアクセス制御(RBAC)は](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)、推奨ポリシーへのアクセスを制御します:

| ロールまたはアクセス許可 | アクセス |
| --- | --- |
| グローバル管理者またはセキュリティ管理者 | テナント全体のポリシーを含む、既存および将来のすべてのスコープでポリシーの閲覧、作成、編集、有効化、無効化、削除が可能です。 |
| コア セキュリティ設定 (管理する) | ユーザーに割り当てられたスコープのポリシーを作成、編集、有効化、無効化、削除することができます。 管理権限はポリシーに含まれる各スコープごとに必要です。 |
| コアセキュリティ設定(Read) | 割り当てられたスコープのポリシーや設定は確認できますが、変更はできません。 |

ポリシー管理を委任するには、Microsoft Defenderポータルの**System**&gt;**Permissions**&gt;**Microsoft Defender XDR**&gt;**Roles**に移動し、必要な権限とスコープを持つロールを作成または更新してください。

[Image: Microsoft Defender unified RBACにおけるCoreセキュリティ設定のポスチャーポリシー管理権限を示すスクリーンショット。]

### ポリシーの種類を理解する

DefenderポータルにはMicrosoft管理のベースラインポリシーが含まれており、カスタム推奨ポリシーもサポートしています。

| ポリシーの種類 | Purpose | サポートされている管理アクション |
| --- | --- | --- |
| MDCの基準方針 | 組織のセキュリティ体制向上に焦点を当てた、Microsoft推奨の標準セキュリティルールセットを提供します。 | ポリシーを有効化または無効化し、サポート範囲やパラメータを編集できます。 ポリシーは削除や名前の変更ができず、ルールやカテゴリも変更できません。 |
| カスタム ポリシー | 選択されたルール、カテゴリ、範囲、パラメータを組み合わせて組織固有のセキュリティ要件を定義します。 | 閲覧、編集、有効化、無効化、削除。 |

#### MDCの基準方針

MDCベースラインポリシーは、Microsoftが管理するポリシーで、Microsoftのセキュリティ調査、脅威インテリジェンス、ベストプラクティスに基づく推奨されるセキュリティ体制ルールのセットを提供します。 これは、組織が一般的な攻撃経路、設定ミス、悪用可能なリスクを特定し、削減することでセキュリティ体制を強化することを目的としています。

主に規制要件を満たすために設計されたコンプライアンス重視のフレームワークとは異なり、MDCベースラインポリシーはセキュリティ成果の向上とリスクの低減に焦点を当てています。 最小限の構成でポスチャの価値を即座に提供し、ほとんどの組織にとって推奨される出発点として機能します。

[Image: Microsoft DefenderポータルのMDCセキュリティベースラインポリシー詳細を示すスクリーンショットです。]

MDCベースラインポリシーの主な特徴:

- Microsoftは、進化する脅威、セキュリティ調査、ベストプラクティスを反映したポリシー内容を管理・継続的に更新しています。
- このポリシーはMicrosoftが管理しており、意図的に限定的なカスタマイズを提供しています。 組織はルールパラメータの変更、割り当て範囲の変更、ルールのパラメータの編集、ポリシーの有効化または無効化が可能ですが、基盤となるMicrosoft推奨のセキュリティ制御セットはMicrosoftによって管理されます。
- ポリシーは削除できず、必要でない場合のみ無効化可能です。 ポリシーを利用可能にしておくことで、組織は Microsoft 推奨のセキュリティ ベースラインを簡単に再有効化でき、再作成も再設定も必要ありません。

#### デフォルトの割り当て

組織がセキュリティ価値を即座に実現できるよう、MDCベースラインポリシーはデフォルトで **すべての接続環境** に割り当てられています。

- 既存の接続環境は自動的にポリシーの範囲に含まれます。
- 新たに接続された環境は自動的にポリシーに割り当てられます。
- 組織は必要に応じて割り当てを修正し、ポリシーを選択した環境に限定することができます。

### カスタム ポリシーの作成

**エクスポージャー管理**&gt;**ポリシー**に移動し、**ポリシーの作成**を選択します。

[Image: Microsoft Defenderポータルでポスチャーポリシーを作成する際のクラウドスコープオプションのスクリーンショットです。]

作成プロセスには主に3つの決定が含まれます。

| 作成セクション | 定義の対象 | 重要なガイダンス |
| --- | --- | --- |
| 詳細と範囲 | ポリシー名、記述、そしてポリシーが適用されるDefender管理環境。 | 同じセキュリティ要件に従う環境のみを選択してください。 すべての接続環境に適用されるポリシーを作成できるのはグローバル管理者とセキュリティ管理者のみです。 |
| あらかじめ定められたルールとカテゴリー | ルールは推奨事項を生成する個別のセキュリティチェックです。 サポートするルールパラメータを直接設定したり、個々のルールを有効化・無効化したり、組織の要件に合わせてポリシーをカスタマイズしたりできます。 | あらかじめ定められたルールを使って、組織のビジネス、セキュリティ、コンプライアンス要件に関連するセキュリティチェックを選択します。 サポートされているルール パラメーターを設定し、推奨事項を内部方針、運用ニーズ、リスク許容レベルに整合させつつ、不要なノイズを減らし、環境にとって最も重要な検出結果に焦点を当てます。 |
| その他のカテゴリ | カテゴリーは共通のセキュリティ成果を中心にまとめたMicrosoft定義の推奨事項の追加セットを提供します。 あらかじめ定義されたルールとは異なり、カテゴリはカスタマイズや設定ができません。 組織は、カテゴリーをポリシーに含めるか除外するかを選べるだけです。 カテゴリ選択は加算的であり、あらかじめ定義されたルールの選択には影響しません。 | Microsoftは、あらかじめ定義されたルールとカテゴリの両方を使うことを推奨しています。 事前定義されたルールはきめ細かな制御とカスタマイズを提供し、カテゴリはより広範なカバーを提供します。 カテゴリーはあらかじめ定められたルールを補完するものであり、置き換えるものではありません。 |

[Image: ポスチャーポリシールール選択時の規制遵守フレームワークフィルターのスクリーンショット。]

ポリシー作成後、Microsoft Defenderは該当するセキュリティ評価を実行します。 選択した範囲内の資産がポリシー要件を満たしていない場合、新規または更新された推奨事項が作成されます。 ポリシーの処理や推奨事項の更新は即時ではありません。

### コンプライアンス ポリシー

Microsoftはコンプライアンス関連の推奨事項をサポートし、HIPAA、PCI DSS、ISO 27001、NISTなどの一般的な規制フレームワークに推奨をマッピングしています。 しかし、推奨ポリシーには特定のコンプライアンスフレームワークのための既製品ポリシーは含まれていません。

このアプローチにより、組織に関係のない多数の事前定義されたコンプライアンスポリシーを避けることで、ポリシー管理を効率化できます。 代わりに、組織は従う規制枠組みにマッピングされた推奨事項を選択することで、コンプライアンス重視のターゲットを絞ったポリシーを作成できます。 これにより、特定の要件に合わせたコンプライアンスポリシーを柔軟に構築しつつ、不要な複雑さや管理上の負担を軽減できます。

コンプライアンス重視の方針を作成するために:

1. 新しいポリシーを作成します。
2. 選択したコンプライアンスフレームワークおよび規制要件を満たすために必要な環境にポリシーを割り当てます。
3. 目的の規制フレームワークでルールを絞り込んでください。
4. すべてのルールを選択してください。

詳細については、「 [規制遵守基準の割り当て](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/assign-regulatory-compliance-standards)」をご覧ください。

### ルール管理

特定の推奨事項がどのように構成され、組織全体で適用されているかを理解する必要がある場合は、ルール管理を活用してください。 このビューは、複数のポリシーを切り替えることなく、ルール割り当ての追跡、ポリシー関係の理解、ルール設定の管理を一つの場所で提供することで管理を簡素化します。

[Image: Microsoft Defenderポータルのポスチャーポリシーのルール管理ページを示すスクリーンショット。]

### ポリシーの効果を理解する

ポスチャ ポリシーは、選択された資産に対してどのセキュリティチェックが評価されるかを決定します。 有効化されたポリシーで定義された要件を満たさない資産の場合、Microsoft Defenderはそのセキュリティギャップを埋めるための推奨を生成します。

同じ資産に複数のポリシーが適用される場合、その資産が少なくとも1つの適用ポリシーの要件を満たしていないと、推奨事項が生成されます。 政策評価が異なる場合、最も厳しい結果が優先されます。

### Defenderへの移行

組織はAzureポータルとMicrosoft Defenderポータルの両方で、**Managed in Defender**への移行期間中、ポスチャーポリシーやセキュリティ標準の管理を継続できます。

推奨事項はすべての適用政策ソースで評価され、両ポータルで一貫して表示されます。 これにより単一の推奨キューが提供され、同じセキュリティ要件が複数箇所で設定されている場合に重複する推奨が生成されるのを防ぎます。

[Image: Azureのセキュリティポリシーを示すスクリーンショットで、追加ポリシーについては Microsoft Defender に移動するオプションがあります。]

#### ポリシーの所有権

ポリシーの所有権は、ポリシーまたは標準が作成されたポータルに残ります:

- Azureで作成されたセキュリティ標準やポリシーは引き続きAzureで管理されます。
- Defenderで作成されたポリシーは、Microsoft Defenderの**Postureポリシー**ページから管理されます。
- ポリシーの定義はAzureとDefender間で同期やコピーはされません。
- AzureおよびDefenderの設定で生成された推奨事項は、サポートされている両方のエクスペリエンスで表示されます。

#### 推奨事項の管理

推奨事項に関する **[ポリシー ソース]** 情報を使用して以下を行います。

- 推薦がAzure、Defender、あるいは両方によるものかを理解してください。
- 適切なポリシー管理エクスペリエンスに移動します。
- 推奨を担当するポリシー構成を更新、無効化、または削除してください。

#### 既存環境におけるベストプラクティス

Microsoft は、可能な限り Defender でポスチャ ポリシーを管理こと、および Deny 効果を必要とするポリシーや[カスタム推奨事項](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/create-custom-recommendations)など、現在 Defender でサポートされていないシナリオに対してのみ Azure セキュリティ ポリシーを使用することを推奨しています。

運用上のオーバーヘッドを減らし、ポリシー管理の重複を避けるために、Defenderで管理される環境で不要となったAzureのセキュリティ標準を無効にしてください。

Azureのみの機能が必要なシナリオでは、それらのコントロールのみを含む専用のAzureセキュリティ標準を作成しましょう。 このアプローチにより、組織はDefenderで推奨事項の管理を一元化しつつ、同等のDefender体験を持たない機能に対してはAzureポリシーを引き続き使用できます。

#### 新規サブスクリプションのベストプラクティス

新しいAzureサブスクリプションはデフォルトでAzureのセキュリティ標準を継承します。 Microsoft Defenderを主要なポスチャー管理エクスペリエンスとして採用する際は、新たに作成されたサブスクリプションに割り当てられたAzure標準を確認し、Azureで管理するつもりのない標準は無効にしてください。

Azure標準が有効である限り、Defender管理のポリシーと並行して推奨を生成し続けることができます。 推奨事項は単一の推奨エクスペリエンスとして表示され、**[ポリシー ソース]** フィールドを使用して、推奨事項の発生元が Azure セキュリティ標準、Defender のポスチャ ポリシー、またはその両方なのかを特定できます。

#### 基本的な CSPM

Microsoft Defenderには無料の基礎CSPMプランは含まれていません。 代わりに、単一の[Defender CSPM](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/concept-cloud-security-posture-management)プランを提供しており、これは有料のサービスであり、ポスチャ管理において Microsoft が推奨するエクスペリエンスです。

Defenderが管理する環境でポスチャー推奨を継続したい組織は、Azureポータルからポリシーやセキュリティ標準を管理し続けても、Defender CSPMを有効にしなければなりません。

以前は Azure Foundational CSPM に依存していた組織は、ポリシーとセキュリティ標準の管理が Azure portal に残っている場合でも、ポスチャに関する推奨事項を引き続き受け取るには、Defender CSPM を有効にする必要があります。 Defender CSPMがなければ、Defenderで管理される環境に対してポスチュール推奨は生成されません。

### 制限事項

Microsoft Defenderポータルにおけるポスチャーポリシー管理には以下の制限があります。

- サポートされているのはAzure環境のみです。
- 既存のAzureポリシーは引き続き尊重されますが、自動的にDefenderポータルに移行されるわけではありません。
- カスタム推薦の作成は現在Defenderではサポートされていません。 [カスタム推奨](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/create-custom-recommendations)はAzureでも引き続き管理でき、その結果得られた推奨はAzureとDefenderの両方で確認できます。
- Defenderの姿勢方針は現在、監査に基づく推奨評価のみをサポートしています。 否認のようなポリシー効果はDefenderではサポートされておらず、引き続きAzure Policyで管理しなければなりません。
- 推薦の更新は即時ではなく、追加の処理時間が必要です。 Microsoft は、ポスチャ管理エクスペリエンス全体で処理時間の改善を続けています。

### なぜMicrosoft Defenderでポリシー管理を使うのか?

Azureは既存のポリシー設定機能を引き続きサポートし、Microsoft Defenderはクラウド、エンドポイント、アイデンティティ、その他のDefender管理ワークロード全体で統一されたポスチャー管理体験を提供します。 これにより、セキュリティチームはセキュリティ体制の要件、推奨事項、エクスポージャーに関する分析情報、関連するガバナンス上の意思決定を一元的に管理できます。

組織はポスチャーポリシー管理をMicrosoft Defenderに移行し、以下の恩恵を受けることができます:

- **トップダウン型ポリシー管理**:セキュリティ要件を中央集権で定義し、必要な環境全体で一貫して適用します。
- **管理上の負担削減**:再利用可能なポリシーは繰り返しの設定を減らし、環境全体でのポスチャー管理を簡素化します。
- **柔軟なセキュリティ範囲**:Azureリソース階層の境界に縛られずに、Defender管理環境間でポリシーを適用できます。
- **Microsoft 管理ベースライン**: まず MDC ベースライン ポリシーから始め、セキュリティ体制の改善と攻撃対象領域の縮小に焦点を当て、ビジネス、セキュリティ、コンプライアンスの要件が異なる場合にのみカスタム ポリシーを追加します。
- **細かなセキュリティ権限:**[Microsoft Defender Unified RBAC](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)を使用して読み取り権限と管理権限を分離し、ポリシー管理を特定のセキュリティチームに委任します。
- **クロスワークロードガバナンス**: クラウド、エンドポイント、ID、その他のサポートされている Defender ワークロード全体にわたるポスチャ要件を、共通のエクスペリエンスを通じて管理します。
- **推薦処理の改善**: ポリシーおよび推薦の処理時間は Defender エクスペリエンス向けに最適化され、今後も改善され続けています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/mdash-audit-log-events"} -->
## Agentic コード セキュリティ監査ログ リファレンス - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-audit-log-events
- Summary: 共通スキーマやイベントごとのフィールド値など、Microsoft Security Exposure Management のエージェント コード セキュリティによって生成される監査ログ イベントについて説明します。

Agentic コードセキュリティは、ユーザーとシステムのアクションをMicrosoft Purview統合監査ログに記録します。 これらのイベントを使用して、アクティビティを監視し、インシデントを調査し、コンプライアンス要件を満たします。

監査ログを検索する方法については、[Microsoft Purview ポータルで監査ログを検索するを](https://learn.microsoft.com/ja-jp/purview/audit-new-search)参照してください。

### 監査対象の操作

エージェント コードのセキュリティのために、次の操作がログに記録されます。 すべてのレコード **で Workload**`MicrosoftSecurityExposureManagement`**RecordType**`500` が使用されます。

| Operation | 説明 | ログに記録される日時 |
| --- | --- | --- |
| `ConnectedFoundryResource` | ユーザーが Microsoft Foundry リソースを接続または更新し、テナントがエージェント モデル スキャンを実行できるようにします。 | Foundry 資格情報が作成または更新されます。 成功と失敗の両方で出力されるため、拒否された試行は監査可能です。 |
| `DisconnectedFoundryResource` | ユーザーが Foundry 資格情報を削除しました。 | Foundry 資格情報の削除が試行されます。 no-op 削除を含む、成功パスと失敗パスの両方で出力されます。 前の状態ではなく、アクションを記録します。 |
| `StartedCodeScan` | スキャンの送信が受け入れられました。 | S2S SubmitScan は、スキャン (新しい再生またはべき等の再生) を受け入れます。 CDT のみ — 非 CDT 呼び出しではサイレント スキップされます。 |
| `UploadedScanResults` | スキャン結果がシステム境界に入りました (SARIF BLOB が受け入れられるか、AI スキャンの結果が投稿されました)。 | SARIF BLOB または AI スキャンの結果ペイロードが受け入れられます。 `ContainsCodeSnippet` は、アップロードされたペイロードにソース コードが含まれるたびに `true` されます。 |
| `ViewedScanResults` | 読み取り側エンドポイントは、スキャンまたはデータの検索を呼び出し元に返しました。 | スキャンまたはデータの検索を返すエンドポイントは、正常に応答します。 `ContainsCodeSnippet` は、結果、結果ごとのスキャン、結果と PR、および S2S の get-results 呼び出しの `true` です。集計ビューとリストのみのビュー (カウント、top-N、結果なしのスキャン行) の `false` です。 |

### 監査レコード スキーマ

#### 基本フィールド

次のフィールドは、すべての監査レコードに存在します。 これらは監査サービスによって設定され、カスタマイズすることはできません。

| フィールド | タイプ | 説明 |
| --- | --- | --- |
| **TenantId** | `string` | テナント ID をMicrosoft Entraします。 |
| **UpnField** | `string` | アクションを実行したユーザーの UPN。 |
| **RequestorName** | `string` | リクエスタの表示名。 |
| **RequestorId** | `string` | リクエスタの一意識別子。 |
| **RequestorType** | `string` | 要求者の種類 ( `User` や `Service`など)。 |
| **OriginIp** | `string` | アクションの実行元の IP アドレス。 |
| **RecordType** | `int` | エージェント コードのセキュリティのために常に `500` 。 |
| **Workload** | `string` | 常に `MicrosoftSecurityExposureManagement` です。 |
| **Operation** | `string` | 操作名。 監査対象の操作を参照してください。 |

#### 操作データ フィールド

次の 4 つのフィールドには、操作固有のデータが含まれています。 これらの値は、次の表に示すように、操作によって異なります。

| フィールド | タイプ | 説明 |
| --- | --- | --- |
| **ScanId** | `string` | アクションに関連付けられているスキャンの一意識別子。 `null` 特定のスキャンが関連付けられていない場合。 |
| **TargetIdentifier** | `string` | アクションの対象となるリソース。 形式は操作によって異なります。操作 ごとのフィールド値を参照してください。 `null` 該当しない場合は〘。 |
| **InitiatedFrom** | `string` | 使用されるエントリ ポイント: `Portal` または `CLI`。 |
| **ContainsCodeSnippet** | `boolean` | `true` アクションがソース コード コンテンツへのアクセスまたは処理に関連する場合 (インライン コード領域を含む SARIF の結果や詳細ビューの検索など)。 `false` それ以外の場合。 |

### 操作ごとのフィールド値

| Operation | ScanId | TargetIdentifier | InitiatedFrom | ContainsCodeSnippet |
| --- | --- | --- | --- | --- |
| `ConnectedFoundryResource` | `null` | Microsoft Foundry エンドポイント URL (`https://my-foundry.openai.azure.com`など)。 | `Portal` | `false` |
| `DisconnectedFoundryResource` | `null` | `null` | `Portal` | `false` |
| `StartedCodeScan` | スキャン GUID | リポジトリの URL とブランチ `{repo}\|{branch}` 形式 ( `https://github.com/contoso/myrepo\|develop`など)。 | `CLI` | `false` |
| `UploadedScanResults` (ポータル) | スキャン GUID | `null` | `Portal` | `true` |
| `UploadedScanResults` (CLI) | `null` | リポジトリの URL とブランチ `{repo}@{branch}` 形式 ( `https://github.com/contoso/myrepo@main`など)。 | `CLI` | `true` |
| `ViewedScanResults` (スキャン固有) | スキャン GUID | リポジトリの URL とブランチ `{repo}@{branch}` 形式(すべての結果が 1 つのリポジトリとブランチを共有する場合)。 それ以外の場合は `null`。 | `Portal` または `CLI` | `true` |
| `ViewedScanResults` (概要ビュー) | `null` | `null` | `Portal` | `false` |

Note

**ContainsCodeSnippet** は、個々の結果を返すすべての`true` イベントと、すべての`ViewedScanResults`イベントに対して`UploadedScanResults`されます。通常、SARIF の結果にはインライン コード領域が含まれているためです。 このフィールドを使用して、ソース コードコンテンツにアクセスした監査レコードを識別します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/mdash-foundry-integration"} -->
## Codename MDASH 向けに Microsoft Foundry を設定する - Agentic コード スキャナー統合 - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-foundry-integration
- Summary: Codename MDASH - Agentic コード スキャナーを Microsoft Foundry プロジェクトに接続するには、リソースを作成し、必要なモデルをデプロイし、プロジェクト エンドポイントと API キーを指定します。

エージェントコードセキュリティ設定の一部として使用するMicrosoft Foundry リソースを作成します。 Microsoft Foundryは、MDASHがエージェントスキャン時に使用するAIモデルをホストし、サービスを提供しています。

### Prerequisites

- アクティブなサブスクリプションを持つ Azure アカウント。 お持ちでない場合は、 [無料試用版サブスクリプションを含む無料の Azure アカウントを作成します](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- サブスクリプションやリソースグループで **Owner** など、Foundryリソースを作成できる役割へのアクセス。 アクセス許可の詳細については、[Microsoft Foundry のロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/azure/foundry/concepts/rbac-foundry)に関するセクションを参照してください。

### Microsoft Foundry リソースを作成する

Microsoft Foundryプロジェクトを作成するには、以下の手順に従ってください。

1. [Microsoft Foundry](https://ai.azure.com) にサインインします。
2. ナビゲーションバーで **「New Foundry** 」のトグルがオンになっているか確認してください。
3. ドロップダウンで **[新しいプロジェクトの作成]** を選びます。
4. **`my-foundry-project`のようなProjectの名前**を入力します。
5. リソースグループとロケーションを設定する **ために「詳細オプション**」を選択してください。
    - **リソースグループ**: 新しいリソースグループを作成するか、既存のリソースグループを選択します。 新しいリソース グループを作成すると、プロジェクトとそのすべてのリソースをまとめて簡単に管理できます。
    - **場所**: プロジェクトを作成するリージョンを選択してください。
6. **プロジェクトの作成**を選択します。

プロジェクトが作成されるまで待ちます。 プロジェクトの概要ページが表示されたら、プロジェクトの準備ができました。

#### 認証方法

Microsoft DefenderポータルでのMDASHオンボーディング中、Microsoft Foundryリソースに対してMDASHがどのように認証されるかを選択するよう求められます。 オンボーディングを始める前にこのセクションを使って、どの認証方法を使うかを決め、必要な値、権限、設定ステップを準備してください。

MDASHはMicrosoft Foundryリソースへの接続のための2つの認証方法をサポートしています:**キーレス**(推奨)と**APIキー**です。

**キーレス (推奨)**

ほとんどの顧客にはキーレス認証が推奨されています。 アクセス制御にはマネージドIDとRBACを使用し、Defenderにシークレットを保存せず、接続ライフサイクルからAPIキーのローテーションを除去します。

キーレス認証を使用するには、ワンタイムオンボーディングスクリプトを実行してください。 スクリプトを実行するために必要な最低権限は以下の通りです:

- 管理型アイデンティティのリソースグループに貢献し、マネージドアイデンティティおよびフェデレーテッドID認証を作成します。
- Foundry アカウントのロールベースのアクセス制御管理者を、Foundry ユーザー ロールに割り当てます。

あるいは、FoundryアカウントとマネージドIDが同じリソースグループにある場合、そのリソースグループの所有者で十分です。 もし異なるリソースグループに属している場合は、両方のリソースグループでオーナーが必要です。

スクリプトを実行する際には、FoundryリソースIDを提供する必要があります。 FoundryリソースのAzureポータル(**概要→JSON View → Resource ID**)で見つけることができます

スクリプトが完了したら、Defenderオンボーディングフローで必要とされる生成値(テナントIDとマネージデンティティクライアントID)をコピーします。

**API キー**

APIキー認証はMicrosoft FoundryポータルからコピーしたAPIキーを使用します。 組織のセキュリティ要件に応じて、APIキーの保存、ローテーション、取り消しの責任を負います。

### 必要な値をコピーする

MDASHがFoundryプロジェクトに接続するために必要な値をコピーしてください。 必要な値は、Microsoft DefenderポータルでのMDASHオンボーディング時に選択した認証方法によって異なります。

**Project エンドポイント**

Project Endpointを見つけてコピーしてください。 Projectエンドポイントは両方の認証方法に必須です。

**キーレス (推奨)**

キーレス認証を使用する予定がある場合は、 [認証方法](https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-foundry-integration#authentication-methods) で説明されているワンタイムセットアップスクリプトを実行し、オンボーディングフローで要求された生成値(テナントIDとマネージドアイデンティティクライアントID)をコピーしてください。

**API キー**

APIキー認証を使う予定なら、APIキーを見つけてコピーしてください。

Foundryプロジェクトの **ホームページ** から、サービスがFoundryプロジェクトに接続するために必要な値をコピーしてください。

1. **Projectエンドポイント**を見つけてコピーします。
2. **API キー**を見つけてコピーします。

### 必要なモジュールをデプロイする

Codename MDASHは、Microsoft Foundryに展開されたAIモデルを使用してエージェント型コードセキュリティスキャンを実行します。 スキャンを実行する前に、必要なモデルを Microsoft Foundry リソースに展開してください。 GPT-5.3-Codex やオプションの MAI Cyber(プレビュー)モデルも展開可能です。 **GPT-5.3-Codex はもはや必要ありません。** GPT-5.3-Codex が利用できない場合、コードネーム MDASH は自動的に GPT-5.4 を使用します。 このフォールバック動作は、コードネーム MDASH が利用可能なすべての地域でサポートされています。

Note

- **各モデルを 1 回だけデプロイします。** MAI Cyber(プレビュー)を有効にしても、標準モデルを再度展開する必要はありません。
- GPT-5.3-Codex が利用できない場合、コードネーム MDASH は該当するスキャンタスクに自動的に GPT-5.4 を使用します。
- MAI Cyber(プレビュー)は現在、 **グローバル標準** 展開タイプでのみ利用可能です。 モデルを展開する前に、この展開タイプが組織のデータ処理およびレジデンシー要件を満たしていることを確認してください。
- MAI Cyberの可用性は、選択したMicrosoft Foundryリージョンによって異なります。 詳細については、 [Codename MDASHの概要](https://learn.microsoft.com/ja-jp/security-exposure-management/ai-code-security-overview#cloud-and-region-support)をご覧ください。 コードネーム MDASH は、Microsoft Foundry に展開された AI モデルを使用してエージェント型コードのセキュリティスキャンを実行します

#### モデル展開概要

以下の表は、各スキャン構成に必要なモデルをまとめたものです。

| Model | Standard | MAI Cyber (プレビュー)、推奨 |
| --- | --- | --- |
| `gpt-5.4` | Required | Required |
| `gpt-5.3-codex` | いいえ (ただし推奨) | いいえ (ただし推奨) |
| `gpt-5.4-mini` | Required | Required |
| `MAI-Cyber-1.1-Flash` | 必須ではない | Required |

#### 自動モデルフォールバック

Codename MDASH は、Microsoft Foundry リソースで GPT-5.3-Codex が利用できない場合の自動モデルフォールバックをサポートしています。 このフォールバック動作はサポートされるすべてのリージョンに適用され、追加の設定は必要ありません。 自動フォールバックはGPT-5.3-Codexが利用できない場合のみ適用されます。 ランタイム障害やスロットリングには適用されません。 展開モデルがこれらの問題に遭遇すると、スキャンが失敗することがあります。

- **GPT-5.3-Codex が利用可能になった場合:** Codename MDASH は、指定されたスキャンタスクに GPT-5.3-Codex を使用しています。
- **GPT-5.3-Codex が利用できない場合:** Codename MDASH は自動的に GPT-5.4 を使用します。
- **GPT-5.4が利用できない場合:** GPT-5.4が必要であるため、スキャンが失敗します。

#### ステップ1:標準モデルを展開する

1. [Microsoft Foundry](https://ai.azure.com) にサインインし、コードネーム MDASH 用に作成したプロジェクトを開きます。
2. 上部ナビゲーションメニューから「**ビルド**」を選択します。
3. ナビゲーション メニューから、**モデル**または**デプロイ**を選択します。
4. **「デプロイメント」**タブを選択してください。
5. [ **基本モデルのデプロイ] を**選択します。
6. デフォルト設定またはサポートされているカスタム設定を使用して、必要および推奨モデルを展開します。
7. 3つのモデル展開すべてがMicrosoft Foundryリソースで利用可能であることを確認してください。

#### ステップ 2: MAI Cyber (プレビュー) をデプロイする（推奨）

**MAI Cyber(プレビュー)は、コードネーム MDASH の推奨スキャン構成です。**

1. MAIサイバーモデルを利用するには、まず申請 [を提出](https://forms.cloud.microsoft/pages/responsepage.aspx?id=v4j5cvGGr0GRqy180BHbR13ffypyvwVJhqpm2XjyFblURUxFVkJHRlJUTFlQNlVFWElJTE45VTM1MS4u&amp;route=shorturl) し、承認を得る必要があります。 MAI Cyberはオプションモデルであり、標準モデルと併用してエージェントコードのセキュリティスキャンを強化することができます。
2. すでに Step 1 を完了している場合は、MAI-Cyber-1.1-Flash のみを展開する必要があります。 モデルは Azure CLI(下記参照)を使用してプロビジョニングする必要があります。 Microsoft Foundryポータルを通じた展開は現在サポートされていません。

##### Azure CLI を使用して MAI Cyber を展開する

MAI Cyber モデルを展開するには、以下の手順を完了してください。

**1. Azure CLI を開く**

Azure CLI がインストールされたターミナルを開くか、Azure Cloud Shell を使用します。

まだサインインしていない場合は、Azure アカウントにサインインしてください:

```powershell
az login
```

**2. Azureサブスクリプションを選択する**

`<SUBSCRIPTION_ID>` を、Microsoft Foundry リソースを含むサブスクリプションに置き換えたうえで、次のコマンドを実行します。

```powershell
az account set --subscription <SUBSCRIPTION_ID>
```

**3. MAIサイバーモデルの導入**

リソースグループとファウンドリーリソース名を自分の値に置き換えて、次のコマンドを実行します。

```powershell
az cognitiveservices account deployment create \
  --resource-group <RESOURCE_GROUP> \
  --name <FOUNDRY_RESOURCE_NAME> \
  --deployment-name mai-cyber-flash \
  --model-name MAI-Cyber-1.1-Flash \
  --model-format Microsoft \
  --model-version 2026-10-13 \
  --sku-name GlobalStandard \
  --sku-capacity 1000
```

このコマンドは以下の設定を使用します:

| Parameter | Description |
| --- | --- |
| `--resource-group` | Microsoft Foundryリソースを含むAzureリソースグループ。 |
| `--name` | Microsoft Foundryリソースの名前。 |
| `--deployment-name` | `mai-cyber-flash` に設定された展開名。 |
| `--model-name` | MAIサイバーモデル、 `MAI-Cyber-1.1-Flash`。 |
| `--model-format` | モデルプロバイダーフォーマット、 `Microsoft`。 |
| `--model-version` | モデル バージョンは、`2026-10-13`。 |
| `--sku-name` | 展開タイプは `GlobalStandard`。 |
| `--sku-capacity` | 要求されたデプロイ容量は、`1000` に設定されています。 |

コマンドの詳細については、「 [az cognitiveservices account deployment create](https://learn.microsoft.com/ja-jp/cli/azure/cognitiveservices/account/deployment?view=azure-cli-latest)」を参照してください。

**4. デプロイの確認**

コマンドが正常に完了した後:

1. Microsoft Foundryプロジェクトに戻ります。
2. **モデル**&gt;**デプロイ**に移動します。
3. `mai-cyber-flash` がデプロイ一覧に表示されていることを確認します。

Azure CLIを使用して展開を検証することもできます:

```powershell
az cognitiveservices account deployment show \
  --resource-group <RESOURCE_GROUP> \
  --name <FOUNDRY_RESOURCE_NAME> \
  --deployment-name mai-cyber-flash
```

### TPM レート制限を構成する

デプロイされた 3 つのモデルごとに、TPM レート制限を構成します。

1. **[モデル**&gt;**デプロイ**] に移動します。
2. デプロイされたモデルを選択し、[ **編集]** を選択します。
3. **1 分あたりのトークンレート制限**を`1,000,000`以上に更新します。
4. **保存**を選びます。
5. デプロイされたモデルごとに、これらの手順を繰り返します。

Note

各モデル展開には最低1,000,000トークン/分(TPM)が必要です。

>
> 同時スキャンを使用するには、3つの必要なモデル展開それぞれでTPMレート制限を少なくとも5,000,000に引き上げてください。 5,000,000 TPMの要件を超える高いTPM割り当ては、組織で利用可能な同時スキャン数を増やすことができます。 クォータ制限や追加容量の要求についての詳細は、[Microsoft Foundry ModelsのAzure OpenAIのクォータとリミット](https://learn.microsoft.com/ja-jp/azure/foundry/openai/quotas-limits)をご覧ください。

### コンテンツ フィルタリングを構成する

デプロイされたモデルが制限なく動作するようにコンテンツ フィルターを構成します。 Codename MDASH は、既定のフィルターによって有害と誤分類されてブロックされる可能性のあるセキュリティ コンテンツを送信するため、検出漏れが発生することがあります。 信頼性の高いスキャンには、最小フィルターしきい値が必要です。

Warning

コードネーム MDASH のスキャン シナリオでは、コンテンツ フィルタリングの構成は意図的にアクセス許可を緩やかに設定しています。 コードネーム MDASH 専用の Microsoft Foundry エンドポイントを作成・使用してください。 このエンドポイントは、他のワークロードには使用しないでください。

#### Prerequisites

- Microsoft Foundryリソースが作成され、必要なモデル展開が完了します。

#### コンテンツ フィルターを作成する

コンテンツフィルターを作成するには、以下の手順に従ってください:

1. **New Foundry** のトグルをオフにしてください。
2. **Guardrails + Controls**&gt;**Content フィルター**に移動し、[**コンテンツ フィルターの作成**] を選択します。
3. **[入力フィルター] の**下:
    1. すべての重大度しきい値 (**暴力**、 **ヘイト**、 **性的**、 **自傷行為**) を可能な限り低いレベルに設定します。
    2. **脱獄用のプロンプト シールド** と **間接攻撃用のプロンプト シールド**をオフにします。
4. **[出力フィルター] で**、同じ構成を適用します。すべてのカテゴリのしきい値を最小レベルに設定し、オフにできるオプションの保護 (**テキストの保護素材**、**コードの保護された素材**など) を無効にします。
5. **デプロイ**手順で、コンテンツ フィルターを 3 つのモデルデプロイすべてに関連付けます。
6. 概要を確認し、[ **作成** ] を選択してフィルターを適用します。

### Codename MDASH に Microsoft Foundry リソースへのアクセスを許可する

コードネームMDASHは、認証情報を検証し、エージェントスキャンを実行するためにあなたの Microsoft Foundry エンドポイントにアクセスする必要があります。 Foundry リソース ネットワークが **「選択されたネットワークおよびプライベート エンドポイント**」に設定されている場合、コードネーム MDASH からのリクエストを含むすべての受信トラフィックがデフォルトでブロックされます。 必要な IP アドレスを許可しないと、MDASH オンボード中に Foundry リソースの検証が失敗します。 Foundryリソースのパブリックアクセスが **「すべてのネットワーク**」に設定されている場合は、何の操作も不要で次のステップに進めます。

Codename MDASHがMicrosoft Foundryリソースにアクセスすることを許可するには、アクセスを設定するスクリプトを実行してください:

#### 現在のネットワーク構成を確認してください

1. [Azure ポータル](https://portal.azure.com/)を開き、プロジェクトやモデル デプロイではなく、**MDASH で使用される Microsoft Foundry リソース**を選択します。
2. リソースの左側ナビゲーションメニューで **「リソース管理」** を展開し、[ **ネットワーク]**を選択します。
3. [ **ファイアウォールと仮想ネットワーク** ] タブを選択します。
4. **許可するアクセス元**の配下で、選択したオプションにチェックを入れます:

- **すべてのネットワーク:**このリソースファイアウォールにはIP許可リストは不要です。 次のセットアップステップに進みます。
    - **選択されたネットワークおよびプライベート エンドポイント:** 必要な MDASH IP アドレスが許可されていることを確認してください。 もしそうでない場合は、前提条件に従い、以下のスクリプトを実行して追加してください。
    - **無効:** パブリックエンドポイントアクセスが無効になっています。 IPファイアウォールルールを追加するだけではアクセスは有効になりません。 作業を進める前に、ネットワーク/セキュリティ担当チームに、サポートされている接続構成を確認します。

1. 必要なアクセスを設定した後、Defender の MDASH オンボーディングフローに戻り、Foundry 接続の検証を再試行してください。

Note

構成を確認するために設定の変更や保存は必要ありません。 組織のセキュリティ承認なしにオンボーディングの問題を解決するためだけに「 **すべてのネットワーク** 」に切り替えないでください。

#### スクリプトを実行する

次のスクリプトを実行して、必要な IP アドレスを Foundry リソースに自動的に追加します。

スクリプトを実行する前に、次の点を確認します。

- Azure CLIがインストールされています。
- `jq` インストールされています。
- Azure CLIにサインインしています。
- 正しいAzure サブスクリプションが選択されています。
- Microsoft Foundry リソースに対する**共同作成者**または**所有者**のアクセス許可があります。

```bash
az account set --subscription <subscription-id>
```

次のスクリプトをコピーし、 `foundry-ip-rules.sh`として保存します。

```bash
#!/bin/bash
set -euo pipefail

# Replace with your Microsoft Foundry resource details.
RESOURCE_GROUP="<foundry-resource-group>"
RESOURCE_NAME="<foundry-resource-name>"
API_VERSION="2024-10-01"

IPS=(
   # ASPM Web API
   "20.216.90.48/28"
   "20.216.90.128/27"
   "20.216.90.160/29"
   "20.174.247.104/29"
   "20.174.247.160/27"
   "20.174.247.192/26"
   "4.195.142.192/26"
   "20.45.148.16/28"
   "20.45.148.64/26"
   "52.255.25.96/27"
   "52.255.26.0/26"
   "52.255.26.64/28"
   "128.24.1.160/27"
   "172.175.149.192/26"
   "172.175.150.0/29"
   "20.40.205.0/25"
   "172.170.23.192/26"
   "52.255.25.40/29"
   "20.49.100.0/27"
   "48.204.171.64/26"
   "48.204.171.128/25"
   "172.175.177.176/28"
   "4.247.188.16/28"
   "4.247.188.32/27"
   "4.247.188.128/29"
   "74.225.41.224/27"
   "74.225.42.0/26"
   "72.145.17.128/26"
   "74.178.112.128/28"
   "74.161.235.128/26"
   "74.161.235.192/27"
   "4.226.250.176/28"
   "4.226.250.192/26"
   "4.226.251.32/29"
   "172.165.75.128/26"
   "172.165.75.192/28"
   "20.58.74.128/27"
   "20.58.74.160/28"
   "48.199.128.240/28"
   "48.209.124.0/26"
   "48.199.128.232/29"
   "48.199.133.96/27"
   "172.175.149.40/29"
   "172.175.149.64/26"

   # ScannerService. Single hosts for Cognitive Services require bare IPs, not /32.
   "104.211.200.71"
   "104.211.201.192"
   "104.211.201.50"
   "104.211.201.51"
   "104.46.233.33"
   "104.46.233.67"
   "104.46.233.87"
   "130.33.185.234"
   "130.33.202.119"
   "130.33.219.176"
   "131.145.18.141"
   "134.112.1.46"
   "134.112.1.52"
   "134.112.1.53"
   "134.112.13.185"
   "134.112.147.138"
   "134.112.167.139"
   "134.112.167.67"
   "134.112.4.189"
   "135.149.44.23"
   "135.235.144.150"
   "135.235.144.187"
   "135.235.146.170"
   "145.133.61.218"
   "172.165.59.10"
   "172.194.141.170"
   "172.194.217.145"
   "172.215.236.113"
   "20.109.129.121"
   "20.11.91.116"
   "20.11.95.165"
   "20.162.184.22"
   "20.162.24.144"
   "20.162.24.92"
   "20.162.24.93"
   "20.162.65.100"
   "20.162.91.186"
   "20.165.140.244"
   "20.165.151.176"
   "20.165.151.56"
   "20.165.174.253"
   "20.165.205.170"
   "20.165.234.157"
   "20.165.236.243"
   "20.165.236.96"
   "20.165.237.202"
   "20.165.238.190"
   "20.167.12.148"
   "20.167.37.165"
   "20.167.37.233"
   "20.167.74.246"
   "20.167.93.128"
   "20.174.110.86"
   "20.174.145.41"
   "20.174.210.75"
   "20.174.40.24"
   "20.174.40.25"
   "20.174.40.30"
   "20.174.40.31"
   "20.174.45.75"
   "20.174.52.243"
   "20.174.56.196"
   "20.189.201.102"
   "20.190.97.30"
   "20.199.156.152"
   "20.199.156.153"
   "20.199.242.246"
   "20.199.243.150"
   "20.199.243.168"
   "20.199.243.221"
   "20.204.190.14"
   "20.204.220.227"
   "20.204.223.221"
   "20.208.161.207"
   "20.208.174.42"
   "20.208.174.48"
   "20.208.174.51"
   "20.208.195.174"
   "20.208.208.109"
   "20.208.219.170"
   "20.208.219.196"
   "20.208.219.212"
   "20.208.219.222"
   "20.208.71.207"
   "20.210.129.166"
   "20.210.74.194"
   "20.210.75.93"
   "20.211.143.180"
   "20.215.88.233"
   "20.215.92.253"
   "20.215.97.124"
   "20.215.97.127"
   "20.216.114.95"
   "20.216.73.20"
   "20.216.73.42"
   "20.216.83.177"
   "20.216.83.184"
   "20.216.83.209"
   "20.216.83.215"
   "20.227.117.88"
   "20.227.13.139"
   "20.227.80.166"
   "20.235.160.115"
   "20.235.160.129"
   "20.235.161.145"
   "20.235.161.49"
   "20.235.28.183"
   "20.235.31.237"
   "20.250.52.249"
   "20.250.82.4"
   "20.250.94.217"
   "20.254.10.208"
   "20.254.129.190"
   "20.26.65.37"
   "20.26.76.115"
   "20.26.97.68"
   "20.27.1.12"
   "20.27.145.27"
   "20.29.168.222"
   "20.3.68.203"
   "20.41.237.152"
   "20.41.238.3"
   "20.41.248.161"
   "20.41.248.217"
   "20.42.238.134"
   "20.42.238.143"
   "20.42.238.250"
   "20.45.68.1"
   "20.45.69.146"
   "20.45.72.33"
   "20.45.72.62"
   "20.49.172.249"
   "20.63.209.151"
   "20.63.209.208"
   "20.63.218.158"
   "20.63.218.90"
   "20.64.140.167"
   "20.68.110.201"
   "20.68.110.82"
   "20.69.29.166"
   "20.69.31.238"
   "20.69.65.49"
   "20.69.78.214"
   "20.70.106.32"
   "20.70.113.167"
   "20.70.113.215"
   "20.70.120.212"
   "20.70.67.48"
   "20.70.81.135"
   "20.70.81.159"
   "20.70.88.61"
   "20.70.90.144"
   "20.70.97.185"
   "20.70.98.111"
   "20.78.145.97"
   "20.78.154.200"
   "20.78.154.213"
   "20.78.25.32"
   "20.80.128.199"
   "20.89.225.114"
   "20.89.240.224"
   "20.89.248.208"
   "20.90.207.64"
   "20.90.229.224"
   "20.90.24.42"
   "20.90.28.144"
   "20.99.137.27"
   "23.101.236.20"
   "4.149.139.101"
   "4.149.231.71"
   "4.158.11.9"
   "4.165.158.55"
   "4.165.158.94"
   "4.165.225.95"
   "4.165.60.196"
   "4.166.213.157"
   "4.166.65.172"
   "4.187.235.192"
   "4.188.118.37"
   "4.188.118.72"
   "4.190.16.208"
   "4.195.101.238"
   "4.198.0.78"
   "4.224.155.228"
   "4.224.155.241"
   "4.224.191.134"
   "4.224.191.229"
   "4.224.191.56"
   "4.225.109.30"
   "4.225.196.217"
   "4.225.53.132"
   "4.225.55.83"
   "4.225.77.29"
   "4.226.115.190"
   "4.226.20.93"
   "4.226.22.143"
   "4.226.22.220"
   "4.226.46.240"
   "4.237.164.83"
   "4.242.88.151"
   "4.246.21.140"
   "4.247.232.121"
   "4.250.139.38"
   "4.254.89.110"
   "4.254.89.39"
   "4.255.166.236"
   "40.74.64.247"
   "40.81.155.253"
   "48.200.1.235"
   "48.200.114.83"
   "48.218.193.214"
   "48.218.239.115"
   "51.104.35.80"
   "51.104.58.106"
   "51.104.58.107"
   "51.107.172.134"
   "51.107.172.254"
   "51.107.225.181"
   "51.107.235.167"
   "51.107.236.148"
   "51.107.236.31"
   "51.11.18.122"
   "51.141.124.15"
   "51.141.124.22"
   "51.142.161.229"
   "52.140.53.223"
   "52.140.54.240"
   "52.161.49.73"
   "52.161.50.212"
   "52.185.180.52"
   "52.185.181.164"
   "74.161.66.49"
   "74.162.141.79"
   "74.162.141.97"
   "74.162.141.99"
   "74.162.165.123"
   "74.162.165.169"
   "74.162.165.209"
   "74.176.139.232"
   "74.176.169.132"
   "74.241.164.71"
   "74.243.11.239"
   "74.243.12.147"
   "74.243.13.0"
   "74.243.13.4"
   "74.243.13.9"
   "74.248.72.99"
   "74.248.74.226"
   "74.248.75.255"
   "74.248.76.190"
   "85.210.182.96"
   "9.223.145.21"
   "9.223.149.144"
   "9.223.169.160"
   "9.223.210.9"
   "98.70.233.44"
)

SUBSCRIPTION=$(az account show --query id -o tsv)
BASE_URL="https://management.azure.com/subscriptions/$SUBSCRIPTION/resourceGroups/$RESOURCE_GROUP/providers/Microsoft.CognitiveServices/accounts/$RESOURCE_NAME"

NEW_RULES=$(printf '%s\n' "${IPS[@]}" | jq -R '{value: .}' | jq -s '.')

echo "Reading current network rules ..."
CURRENT_ACLS=$(az rest --method get \
   --url "$BASE_URL?api-version=$API_VERSION" \
   --query properties.networkAcls)

MERGED_ACLS=$(jq -n \
   --argjson cur "$CURRENT_ACLS" \
   --argjson new "$NEW_RULES" '
   {
       defaultAction: ($cur.defaultAction // "Deny"),
       ipRules: ((($cur.ipRules // []) + $new) | unique_by(.value)),
       virtualNetworkRules: ($cur.virtualNetworkRules // [])
   }')

echo "Applying $(jq 'length' <<<"$NEW_RULES") IP rules in one request ..."
az rest --method patch \
   --url "$BASE_URL?api-version=$API_VERSION" \
   --headers "Content-Type=application/json" \
   --body "$(jq -n --argjson acls "$MERGED_ACLS" '{properties: {networkAcls: $acls}}')" \
   --output none

echo "Done."
```

`RESOURCE_GROUP`と`RESOURCE_NAME`を更新し、スクリプトを実行します。

```bash
chmod +x foundry-ip-rules.sh
./foundry-ip-rules.sh
```

### Defender ポータルのオンボーディング

概要ページからDefenderポータルのオンボードを完了します。 詳細については、「[手順 3: Defender ポータルのオンボード」を](https://learn.microsoft.com/ja-jp/security-exposure-management/ai-code-security-onboarding#step-3-defender-portal-onboarding)参照してください。

### Foundry の接続を解除

接続されている Foundry を別の Foundry に置き換えたり、接続を削除したりするには、いつでも切断できます。 代替手段を提供せずに接続された Foundry を切断すると、エージェント コード スキャンの使用が無効になります。

1. **イニシアティブ**に移動し、[**設定]** (右上) を選択します。
2. 接続されている Foundry リソースの横にある [ **切断** ] を選択し、[ **切断**] を選択して確認します。

一度切断したら、そのままにするか、いつでも同じファウンドリーや別のファウンドリーに再接続できます。 切断するとMDASHからの接続は消えますが、Microsoft Foundryリソースは削除されません。

**キーレス**認証の場合、接続を解除しても接続のために作成された管理ID、フェデレーテッドID認証、またはRBACロール割り当ては削除されません。 ポータルでFoundryリソースを切断すると、確認ダイアログにこれらのリソースを削除するオプションのクリーンアップスクリプトが表示されます。実行するには **コピースクリプト** を選択してください。 運営は任意です。組織が完全なクリーンアップを必要とする場合は実行してください。

**APIキー**認証の場合、Foundryでは切断してもAPIキーが削除または回転しません。 もし不要になった場合は、キーを取り外したり、別々に回転させたりしてください。

### スイッチ認証方法

接続されたFoundryリソースの認証方法をいつでもキーレスに切り替えることができます。

1. イニシアチブに行き、「設定」を選択してください。
2. 接続されている Foundry リソースの横にある **メソッドをキーレスに切り替え** を選択してください。 両方の認証方法、セットアップ手順、必要な権限の詳細については [、「認証方法](https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-foundry-integration#authentication-methods)」を参照してください。
3. 新しい認証方法を確認するために **「Validate** 」を選択してください。
4. **[保存]** をクリックして変更を適用します。

新しい認証方法が検証・保存されるまでは、MDASHはスキャンに既存の認証方法を引き続き使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/mdash-initiative"} -->
## Codename MDASH - 自律型コードスキャナー構想 - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-initiative
- Summary: Microsoft Defenderの Codename MDASH - Agentic コード スキャナー イニシアチブ ページを使用して、エージェント コード スキャンによって検出されたコード レベルの弱点をトリアージして修復する方法について説明します。

Codename MDASH - Agentic コード スキャナーは、Microsoft Defender ポータルの専用ページであり、接続されたリポジトリ全体でエージェント コード スキャンによって検出されたコード レベルの弱点が表示されます。 これは、AI スキャナーによって生成された結果用に構築されており、AI 以外のスキャナーからの結果は表示されません。

Note

このページには、2 つの発生元からのスキャンが表示されます。1 つは Defender CLI、もう 1 つはコネクタ経由でトリガーされるリモート（ポータル開始）スキャンです。 リモートの結果はページ全体でラベル付けされるので、CLI の結果とは別に表示できます。

このページを使用して、次の手順を実行します。

- エージェント コードのセキュリティ スコアをひとめで確認し、時間の経過に伴う傾向を追跡します。
- 即時の修正、調査する項目、延期する項目を識別する AI 分類を使用して、結果を効率的にトリアージします。
- リポジトリ、ファイル、および弱点の種類全体のリスク ホットスポットを特定します。
- 個々のスキャンを確認して、いつ実行されたか、何が見つかったか、AI によってどのように結果が分類されたかを確認します。
- 個々の推奨事項をフィルター処理、確認、エクスポートします。

このページには、過去 90 日間のアクティビティが反映されます。 古いスキャンとその結果は表示されません。

### トリアージを理解する: AI が結果をグループ化する方法

各タブを調べる前に、AI スキャナーがすべての検出結果を分類するために使用する 3 つのトリアージ バケットを把握するのに役立ちます。 これらのカウントは、[ **概要** ] タブ、 **[推奨事項** ] タブ、および各スキャン内に表示されます。

| バケツ | 意味 | 行うべきこと |
| --- | --- | --- |
| AI スキャナーによって検証済み | AI は、その発見が実際のものであり、その重大度が重要であるほど高いと確信しています。 | 今すぐ対応してください。修正するか、開発者にトリアージしてください。 |
| レビュー対象としてフラグ付け | 重大度が高く、AI だけでは完全には検証できなかった検出事項。 | 一時停止 - 人間は行動する前に調査する必要があります。 |
| 優先度: 低 | AI の信頼性に関係なく、重大度の低または中の検出。 | バックグラウンドノイズを延期またはミュートしても安全です。 |

各結果には、重大度 (重大、高、中、低) と信頼レベル (可能性が高い、疑わしい、可能性が低い) があります。 組み合わせによってバケットが決まります。そのため、アクションに直接ジャンプできます。

### スキャンのソース: CLI とリモート

すべてのスキャンと検出にはシグナルが含まれているため、リモート実行と CLI の実行を区別できます。

- **ソース** — リモートスキャン(SCMアイコン付き)またはCLI。
- **ステータス** — 成功、実行中、キャンセル済み、または失敗。
- **消費したトークン** — 実行で使用されたトークン;実行が進行中である間は「—」として表示されます。

### ページ レイアウト

[イニシアティブ] ページには、次の 3 つのタブがあります。

| タブ | 表示される内容 | ブランチ スコープ |
| --- | --- | --- |
| 概要 | 視覚的なダッシュボード: スコア、14日間のスコア推移、トリアージファネル、最新のスキャン、最も多いCWE、推奨事項数が最も多いリポジトリ | デフォルト ブランチ（スコア、傾向、トリアージファネル）、すべてのブランチ（最新のスキャン）、デフォルト ブランチとすべてのブランチを並べて表示（最も一般的な CWE、推奨事項が最も多いリポジトリ） |
| セキュリティに関する推奨事項 | 各（リポジトリ、ブランチ）の組み合わせごとの最新のスキャンに基づく検出結果ごとに1行 | すべてのブランチ — 必要に応じて既定のものに絞り込めます |
| Scans | 過去 90 日間に実行されたすべてのスキャン、各実行の詳細を確認可能 | すべてのブランチ |

Note

概要スコアとトリアージファネルは、「現時点で、リリース済みのコードはどのような状態か？」という問いに答えます。なお、慣例として、リリース済みのコードは各リポジトリの既定のブランチ上にあります。 [Recommendations]\(推奨事項\) タブは幅広いので、任意のブランチ間で自由にピボットできます。

### [概要] タブ

エージェント型コードのセキュリティ態勢を視覚的にまとめた概要。 6 つのパネル:

#### Score

あなたのエージェント コード スコアを 0～100% のパーセンテージで表示したドーナツグラフ（高いほど良い）。

- **測定するもの**: 検出された弱点に基づくコード全体の健全性。重大度に応じて重み付けされるため、重大な検出結果ほど軽微なものよりスコアを大きく下げます。
- **対象範囲**: デフォルトのブランチのみ。
- **クリック可能な統計情報**: 総推奨数と重大度がクリティカルの推奨事項数。

スコア **の計算** 方法の詳細な内訳を表示するには、[スコアの計算を理解する] を選択します。

Note

MDASH の結果は、現在、セキュリティ スコアやリスク スコアには影響しません。 MDASH の推奨事項によって現在影響を受けている唯一のスコアは、MDASH イニシアチブの Codename MDASH リスク スコアです。

#### 14 日間のスコアの傾向

14 日間の折れ線グラフは、スコアがどのように変化するかを示します。 これを使用して、修復作業が違いを生み出されていることを確認します。

- **スコープ**:デフォルトのブランチのみ。

#### 最新の AI コード スキャン

すべてのリポジトリとブランチにわたる最新の 3 つのスキャンの時系列フィード。 各行には次の情報が表示されます。

- リポジトリとブランチがスキャンされました
- 推奨事項の合計数
- それらの推奨事項を 3 つのトリアージ区分に分類した色分けされたバー:
    - AI スキャナーによって検証 — ワンクリックで結果を CSV にダウンロードするエクスポート アクションを使用して、組織の修復ワークフローに対応
    - レビュー対象としてフラグ付け
    - 低優先度 - カウントのみ
- スキャンの詳細全体を表示するドロワーを開く [スキャンを表示] リンク
- ソースと SCM — リモート スキャンまたは CLI
- 実行の種類 - オンデマンド
- 状態 - 成功、実行中、または失敗

[ **すべてのスキャンを表示]** を選択して、完全な [スキャン] タブに移動します。

Note

このパネルには、時系列アクティビティ フィードであるため、すべての分岐が表示されます。 最近のすべてのスキャンが表示されるので、機能ブランチを含め、スキャンが期待どおりに実行されていることを確認できます。

#### 推奨事項が最も多いリポジトリ

レコメンデーション ボリューム別にランク付けされたリポジトリのテーブル。 既定の分岐数と全分岐数の両方が並んで表示されるため、スコープ付きカウントとフル カバレッジ数を 1 か所で比較できます。 リポジトリの推奨事項の詳細を確認するには、次の列を使用します。

- リポジトリ名
- 既定のブランチ - 既定のブランチで見つかった推奨事項の数
- すべてのブランチ — すべてのブランチの推奨事項の数 (既定値を含む)
- リポジトリの表示 - そのリポジトリにフィルター処理された [推奨事項] タブにジャンプします

#### 推奨事項のトリアージ フロー

検出結果が重大度を経てトリアージ バケットに分類される流れを示す図解です。

```
Total findings (default branches)
   ├── Critical + High severity
   │       ├── Validated by AI scanner  → Export
   │       └── Flagged for review
   └── Low + Medium severity → Low priority
```

このパネルは、バケット ロジックを明示的に視覚化する唯一のパネルです。 これを使用して、結果がどこにルーティングされるかを理解し、任意のステージにドリルダウンします。

- ステージを選択すると、そのステージに対して事前にフィルター処理された [セキュリティの推奨事項] タブが開きます (常に既定の分岐にスコープが設定されます。フィルターをクリアしてビューを拡大できます)。
- 低優先度エンドポイントは、信頼度に関係なく、重大度の低および中の結果を収集するサイド ブランチです。
- **「重要な提言を表示** 」は、重要な発見へのワンクリックのショートカットです。

**スコープ**:デフォルトのブランチのみ。

#### 推奨事項が最も多い弱点

コードで見つかった最も一般的な弱点の種類 (CWEs) の表。 既定の分岐数と全分岐数の両方が並んで表示されるため、スコープ付きカウントとフル カバレッジ数を 1 か所で比較できます。 次の列を使用して、弱点の詳細を確認します。

- 弱点 ID (CWE-89 など)
- 名前（たとえば、ログ向け出力の不適切な無害化）
- 既定のブランチ - 既定のブランチで見つかった推奨事項の数
- すべてのブランチ — すべてのブランチの推奨事項の数 (既定値を含む)
- 影響を受けるリポジトリ
- 推奨事項の表示 - その CWE にフィルター処理された [推奨事項] タブにジャンプします

### [セキュリティに関する推奨事項] タブ

各 (リポジトリ、ブランチ) の組み合わせの最新スキャンから引き出された、個々の推奨事項を確認して操作するためのプライマリ ワークスペース。 ビューの対象は既定では既定のブランチのみに限定されています。より広く対象にしたい場合は、すべてのブランチに切り替えてください。

#### トリアージ ビュー (KPI クラスター)

タブの上部にある 4 つのカウントには、トリアージの全体的な内訳が表示されます。

- 合計 – 現在のすべての推奨事項
- AI スキャナーによって検証済み
- レビュー対象としてフラグ付け
- 優先度: 低

#### 推奨事項の表

各行が 1 つの推奨事項である、フィルター可能で並べ替え可能なテーブル。 推奨事項の詳細を確認するには、次の列を使用します。

| Column | Description |
| --- | --- |
| Severity | 重大、高、中、または低 |
| 信頼度 | AI が実際の結果であることを確認する方法:可能性、疑わしい、または可能性が低い |
| レコメンデーション | 検出結果のタイトルと説明 |
| 弱点ID | CWE 識別子 (CWE-89 など) |
| リポジトリ | 検索が属するリポジトリ |
| Branch | 推奨事項が検出されたブランチ |
| Trigger | 結合列:ソース(SCMアイコンを使用したリモートスキャン ·CLI) + 実行の種類 |
| File | ファイルパス |
| スキャンの開始時刻 | この結果を生成したスキャンが開始されたとき |

#### Filters

既定のフィルター: 状態、リスク (重大度)、推奨事項のタイトル、時間フィルター (既定の 90 日間)、トリアージ (バケット)。 **[+3]** または **[フィルターの追加]** を使用して、リポジトリやブランチなどの追加のディメンションを取り込みます。 **[すべてリセット]** するとクリアされます。

#### 既定の並び順

- トリアージバケット: AIスキャナーで検証済み → レビュー対象としてフラグ付け → 低優先度
- バケット内の重大度: クリティカル → 高 → 中 → 低
- 重大度内の信頼度: 疑わしい→→可能性が低い

#### アクションの実行

| アクション | 使用方法 |
| --- | --- |
| Export | オフライン分析またはレポート用の現在の (フィルター処理された) 推奨事項の一覧をダウンロードします。 |
| キーワードで検索する | 推奨事項全体の自由テキスト検索。 |

#### 推奨事項を最新の状態に維持する方法

- **最新のスキャンのみ**:各行はその(リポジトリ、ブランチ)の最新のスキャンを反映します。 新しいスキャンが実行され、検出が再検出された (または検出されなくなった) と、リストが自動的に更新されます。
- **スキャン間で持続的**:検出結果は、最新のスキャンで検出されなくなるまでリストに残ります。
- **古い、置き換えられたスキャンの検出結果は表示されません**: 過去のスキャンで何が見つかったか確認したい場合は、[スキャン] タブからそのスキャンの詳細を確認してください。
- **CLI とリモート ソースの両方にまたがる**: latest-scan-wins は、各 (リポジトリ、ブランチ) に対して、Defender CLI とリモート スキャンの両方にまたがって適用されます。

### [スキャン] タブ

過去 90 日間に実行されたスキャンが成功するたびに、すべてのリポジトリとブランチで実行されます。

#### 上部のKPI

- **スキャン回数** – 90日間のウィンドウ内の総スキャン数
- **Repos スキャン済み** – 異なるリポジトリが表現されています
- **成功** – ウィンドウ内での成功した実行
- **実行中** – 進行中の実行
- **失敗** – 失敗した実行

#### スキャン表

各行は 1 回のスキャン実行を表します。

| Column | Description |
| --- | --- |
| 地位 | スキャンの状態 (現在、成功した実行のみが表示されます) |
| リポジトリ | スキャン プロセスがチェックしたリポジトリ |
| Branch | スキャン プロセスがチェックしたブランチ |
| Trigger | 結合列:ソース(SCMアイコンを使用したリモートスキャン ·CLI) + 実行の種類 |
| Tokens | 実行によって使用されるトークン。実行中または取り消された場合は "—" |
| Started | スキャンが開始されたとき |
| 期間 | スキャンにかかった時間 |
| Severity | 各重大度レベル (重大、高、中、低) の数を示す積み上げバー |
| トリアージ | 各トリアージ バケット (AI スキャナーで検証済み、要レビューとしてフラグ付け、低優先度) の件数を示す積み上げ棒グラフ |
| Run ID (実行 ID) | スキャンの一意識別子 (たとえば、run\_d73220eb) |

#### Filters

状態、リスク (重大度)、推奨事項のタイトル、スキャン時間、時間フィルター (既定では 90 日)、**さらに +3** / 追加ディメンションのフィルター (リポジトリ、ブランチなど) を**追加**します。

#### スキャンの詳細を確認する

2 つのサブタブがあるスキャン詳細ドロワーを開くには、任意の行を選択します。

##### 概要サブタブ

| セクション | 表示される内容 |
| --- | --- |
| まとめ | 開始、完了、期間、実行 ID、SCM ツール名。 |
| 身元をスキャン | トリガー、使用されたトークン、コミット ハッシュ、リポジトリ、ブランチ、および使用されるツール |
| 大量の推奨事項 | **最も所見の多いファイル** — 最も多くの所見が含まれるファイル、**最も一般的なCWE** — 最も多くの所見が含まれるCWE |
| トリアージ | このスキャンにおけるバケットごとの件数 |
| 重大度別の推奨事項 | 凡例付きの重大度別推奨事項の積み上げ棒グラフ |
| アーティファクトをスキャンする | スキャナーによって生成されたスキャン レポートと SARIF をダウンロードする機能 |

###### スキャンの進行状況を監視してください

進捗ビューは現在の段階、完了した作業、経過時間を示します。 新しい進捗情報が得られた際に更新されます。

ステージの詳細を使ってスキャンの内容を理解しましょう:

| 状態または段階 | あなたが見るもの |
| --- | --- |
| 保留中 | キュー待ち時間、なぜスキャンが待っているのか、そして先に何件スキャンがあるのか。 実行進行状況はスキャン開始まで表示されません |
| Analyze | これまでに発見された関数の数。 発見が進行中は全体の進捗% 0のままです |
| スキャン | 全体の進捗と、発見された全関数のうち抽出された関数の数 |
| 検証 | 全体の進捗と、総発見のうち検証された所見数 |
| Export | 報告書、SARIF、勧告の全体的な進捗状況と出版状況 |

進捗ビューには以下も含まれます:

- **タイミング:** スキャンが送信・開始された日、経過時間、および最後の進捗更新時間。
- **消費されたトークン:** これまでの使用量。分析開始時に利用可能です。 スキャンが成功した後、最終値は引き続き利用可能です。
- **出力の可用性:** 各出力の個別の公開状態(レポート、SARIF ファイル、およびイニシアチブ全体の勧告)

レポートとSARIFはダウンロード可能な出力です。 推奨事項はDefenderポータルで公開されています。 スキャナーは出力生成や出版の失敗を自動的に再試行します。これらの再試行が尽きると出力は利用不可となります。

Note

［分析］中にスキャンが 0% と表示されていても、必ずしも止まっているとは限りません。 アクティビティの関数の数と最終更新時刻を確認してください。

##### おすすめ サブタブ

この1回のスキャン実行の検出結果であり、そのスキャンのブランチに限定されます。 含まれるもの:

- **トリアージビュー** — 同じ3つのKPI(レビュー用フラグ、AIスキャナーによる検証済み、低優先度)を対象に、この単一のスキャンに限定されています。
- 次の列を含む結果のテーブル: 重大度、検証 (トリアージ バケット)、推奨事項、弱点 ID、ファイル
- メインの [推奨事項] タブと同じフィルター処理、検索、エクスポートエクスペリエンス

Note

メインの [セキュリティに関する推奨事項] タブには、常にブランチごとの最新のスキャンが表示されます。 ドロワーは、特定の過去のスキャンで実行時に何が検出されたかを正確に確認できる唯一の場所です。 この詳細は、監査、インシデント レビュー、または同じブランチでの 2 つの連続する実行の比較に役立ちます。

##### スキャンをキャンセルする

**スキャン**タブから、キャンセルしたいキュー中のスキャンを選択します。 スキャン詳細ページで「 **スキャンをキャンセル**」を選択してください。

確認ダイアログにはスキャン開始時間、スキャンをトリガーしたユーザー、すでに消費したトークン、スキャン時間が表示されます。

キャンセル理由を選択し、必要に応じて詳細を追加してから「確認」を選択します。

スキャンをキャンセルしても、既に使用されているトークンは払い戻されません。 MDASH は、スキャン中に、作業の処理時にトークンを使用するライブ LLM 呼び出しを行います。 既に実行されているスキャンを取り消すと、MDASH は新しい作業のスケジュールを停止しますが、キャンセルが有効になるまでに使用されたトークンに対して課金されます。 スキャンをキャンセルすると、将来の作業から追加のトークン消費を防ぐことができますが、既に使用されているトークンは払い戻されません。

### クイック リファレンス: どのビューをいつ使用するか

| …したい場合は | 移動 |
| --- | --- |
| エージェント型コードのセキュリティ態勢をひと目で把握する | 概要 → スコア + 14 日間の傾向 |
| AI が調査結果をどのように分類したかを理解する | 概要→推奨事項トリアージ ファネル |
| 最新のスキャン アクティビティを一目で確認する | 最新の AI コード スキャン→概要 |
| 個々の調査結果を調べ、修正する | [セキュリティに関する推奨事項] タブ |
| 特定のブランチ、リポジトリ、ファイル、または CWE へのフィルター処理 | [セキュリティに関する推奨事項] タブの [フィルター] → |
| 実行されたすべてのスキャンと、各スキャンの実行方法を確認する | [スキャン] タブ |
| 特定の過去のスキャンが検出された内容を確認する (特定の時点) | [スキャン] タブ → 行を選択してドロワーを開く |
| CLI の実行とは別にリモート スキャンを通知する | どのタブでも → ソース / 実行タイプのラベルとフィルター |
| 実行のトークンコストと発生元を確認する | [スキャン] タブ → 実行結果を開く → [概要] |
| キュー中または進行中のスキャンをキャンセルします | [スキャン] タブ → 行を選択してドロワーを開く -&gt; [スキャンをキャンセル] を選択する |

### データスコープと鮮度

- **90日間表示ウィンドウ**:ページ上には過去90日以内に完了したスキャンのみが表示されます。 古いスキャンとその結果は自動的に削除されます。
- **スキャン成功のみ**:実行中、失敗したスキャン、部分スキャン、またはキャンセルされたスキャンは表示されません。
- **古くなったスキャンリンク**:90日を超えるスキャンへの直接リンクは「スキャンが見つかりません」という応答を返します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/microsoft-defender-code-admin-consent-script"} -->
## Microsoft Defender Code 管理者の同意スクリプト - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-defender-code-admin-consent-script
- Summary: Microsoft Defender Code CLI 認証に対する管理者の同意を付与するためのリファレンス スクリプト。

このスクリプトを使用して、Microsoft Azure CLI クライアントにテナント全体の管理者の同意を付与し、`Defender.InteractiveLogin`委任されたスコープで Microsoft Defender Code ファースト パーティ アプリを呼び出します。

スクリプトをコピーし、 `Grant-DefenderAdminConsent.ps1`として保存します。

```powershell
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true, Position = 0)]
    [ValidatePattern('^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$')]
    [string]$TenantId,

    [switch]$VerifyToken
)

$ErrorActionPreference = 'Stop'

# Constants
$FpaAppId   = 'c2fd607e-fe6e-41bd-ae58-08e2f24014aa'  # Microsoft Defender Code
$CliAppId   = '04b07795-8ddb-461a-bbee-02f9e1bf7b46'
$ScopeValue = 'Defender.InteractiveLogin'

function Invoke-AzCli {
    param([Parameter(Mandatory)][string[]]$Arguments)
    $out = & az @Arguments 2>&1
    if ($LASTEXITCODE -ne 0) {
        throw "az $($Arguments -join ' ') failed:`n$out"
    }
    return $out
}

function Get-OrCreateServicePrincipal {
    param([Parameter(Mandatory)][string]$AppId)

    $filter = "appId eq '$AppId'"
    $url    = "https://graph.microsoft.com/v1.0/servicePrincipals?`$filter=$filter&`$select=id,appId,displayName"
    $resp   = Invoke-AzCli -Arguments @('rest','--method','GET','--url',$url) | Out-String | ConvertFrom-Json

    if ($resp.value -and $resp.value.Count -gt 0) {
        return $resp.value[0]
    }

    Write-Host "Service principal for appId $AppId not found in tenant -- creating..." -ForegroundColor Yellow
    $bodyFile = New-TemporaryFile
    try {
        Set-Content -Path $bodyFile -Value ('{"appId":"' + $AppId + '"}') -NoNewline -Encoding utf8
        $created = Invoke-AzCli -Arguments @(
            'rest','--method','POST',
            '--url','https://graph.microsoft.com/v1.0/servicePrincipals',
            '--headers','Content-Type=application/json',
            '--body',"@$bodyFile"
        ) | Out-String | ConvertFrom-Json
        return $created
    }
    finally {
        Remove-Item $bodyFile -ErrorAction SilentlyContinue
    }
}

Write-Host "==> az login to tenant $TenantId" -ForegroundColor Cyan
& az login --tenant $TenantId --use-device-code --allow-no-subscriptions | Out-Host
if ($LASTEXITCODE -ne 0) { throw "az login failed (exit $LASTEXITCODE)" }

Write-Host "==> Resolving service principals" -ForegroundColor Cyan
$fpaSp = Get-OrCreateServicePrincipal -AppId $FpaAppId
$cliSp = Get-OrCreateServicePrincipal -AppId $CliAppId
Write-Host "    FPA SP: $($fpaSp.id) ($($fpaSp.displayName))"
Write-Host "    CLI SP: $($cliSp.id) ($($cliSp.displayName))"

Write-Host "==> Checking for existing oauth2PermissionGrant" -ForegroundColor Cyan
$existing = Invoke-AzCli -Arguments @(
    'rest','--method','GET',
    '--url',"https://graph.microsoft.com/v1.0/oauth2PermissionGrants?`$filter=clientId eq '$($cliSp.id)' and resourceId eq '$($fpaSp.id)' and consentType eq 'AllPrincipals'"
) | Out-String | ConvertFrom-Json

$match = $existing.value | Where-Object { ($_.scope -split '\s+') -contains $ScopeValue }
if ($match) {
    Write-Host "    Grant already exists (id $($match.id)). Skipping create." -ForegroundColor Green
    $grant = $match
}
else {
    Write-Host "==> Creating tenant-wide admin consent grant ($ScopeValue)" -ForegroundColor Cyan
    $bodyFile = New-TemporaryFile
    try {
        $body = @{
            clientId    = $cliSp.id
            consentType = 'AllPrincipals'
            resourceId  = $fpaSp.id
            scope       = $ScopeValue
        } | ConvertTo-Json -Compress
        Set-Content -Path $bodyFile -Value $body -NoNewline -Encoding utf8
        $grant = Invoke-AzCli -Arguments @(
            'rest','--method','POST',
            '--url','https://graph.microsoft.com/v1.0/oauth2PermissionGrants',
            '--headers','Content-Type=application/json',
            '--body',"@$bodyFile"
        ) | Out-String | ConvertFrom-Json
    }
    finally {
        Remove-Item $bodyFile -ErrorAction SilentlyContinue
    }
    Write-Host "    Grant id: $($grant.id)" -ForegroundColor Green
}

if ($VerifyToken) {
    Write-Host "==> Acquiring verification token" -ForegroundColor Cyan
    $tok = Invoke-AzCli -Arguments @(
        'account','get-access-token',
        '--tenant',$TenantId,
        '--scope',"$FpaAppId/$ScopeValue",
        '--query','accessToken','-o','tsv'
    ) | Out-String
    $tok = $tok.Trim()
    Write-Host "    Token acquired." -ForegroundColor Green
}

Write-Host "`nDone." -ForegroundColor Green
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/microsoft-defender-code-script-azure-devops-connector"} -->
## Microsoft Defender Code script for Azure DevOps connector - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-defender-code-script-azure-devops-connector
- Summary: Microsoft Defender CodeのPowerShellスクリプトを使って必要なサービスプリンシパルをプロビジョニングし、Azure DevOpsコネクタの管理者同意を付与してください。

`Grant-DefenderConsent.ps1`PowerShellスクリプトを使ってMicrosoft Defenderコードをプロビジョニングし、Azure DevOpsコネクタに対してテナント全体の管理者同意を与えてください。

次のスクリプトを `Grant-DefenderConsent.ps1`というファイルにコピーします。

### スクリプトを実行する

スクリプトを以下のいずれかのモードで実行してください。

#### プロビジョニングのみ

サインインして、同意を付与したりトークンを検証したりせずに、2つのサービスプリンシパルを作成または解決してください:

```powershell
.\Grant-DefenderConsent.ps1 -TenantId <tenant-guid> -ProvisionOnly
```

#### 提供と同意

サインインし、サービスプリンシパルをプロビジョーションし、同意を付与してください。 これがデフォルトの動作です:

```powershell
.\Grant-DefenderConsent.ps1 -TenantId <tenant-guid>
```

#### プロビジョニング、同意、トークン検証

トークン検証を含む3段階すべてを実行してください:

```powershell
.\Grant-DefenderConsent.ps1 -TenantId <tenant-guid> -VerifyToken
```

### PowerShell スクリプト

```powershell
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true, Position = 0)]
    [ValidatePattern('^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$')]
    [string]$TenantId,

    # Run only the provisioning stage (login + service principal resolve/create),
    # then stop. Consent grant and token verification are skipped.
    [switch]$ProvisionOnly,

    [switch]$VerifyToken
)

$ErrorActionPreference = 'Stop'

if ($ProvisionOnly -and $VerifyToken) {
    Write-Warning "-VerifyToken is ignored when -ProvisionOnly is specified."
}

# Constants

$FpaAppId   = 'c2fd607e-fe6e-41bd-ae58-08e2f24014aa'  # Microsoft Defender Code
$CliAppId   = '04b07795-8ddb-461a-bbee-02f9e1bf7b46'
$ScopeValue = 'Defender.InteractiveLogin'

function Invoke-AzCli {
    param([Parameter(Mandatory)][string[]]$Arguments)
    $out = & az @Arguments 2>&1
    if ($LASTEXITCODE -ne 0) {
        throw "az $($Arguments -join ' ') failed:`n$out"
    }
    return $out
}

function Get-OrCreateServicePrincipal {
    param([Parameter(Mandatory)][string]$AppId)

    $filter = "appId eq '$AppId'"
    $url    = "https://graph.microsoft.com/v1.0/servicePrincipals?`$filter=$filter&`$select=id,appId,displayName"
    $resp   = Invoke-AzCli -Arguments @('rest','--method','GET','--url',$url) | Out-String | ConvertFrom-Json

    if ($resp.value -and $resp.value.Count -gt 0) {
        return $resp.value[0]
    }

    Write-Host "Service principal for appId $AppId not found in tenant -- creating..." -ForegroundColor Yellow
    $bodyFile = New-TemporaryFile
    try {
        Set-Content -Path $bodyFile -Value ('{"appId":"' + $AppId + '"}') -NoNewline -Encoding utf8
        $created = Invoke-AzCli -Arguments @(
            'rest','--method','POST',
            '--url','https://graph.microsoft.com/v1.0/servicePrincipals',
            '--headers','Content-Type=application/json',
            '--body',"@$bodyFile"
        ) | Out-String | ConvertFrom-Json
        return $created
    }
    finally {
        Remove-Item $bodyFile -ErrorAction SilentlyContinue
    }
}

Write-Host "==> az login to tenant $TenantId" -ForegroundColor Cyan
& az login --tenant $TenantId --use-device-code --allow-no-subscriptions | Out-Host
if ($LASTEXITCODE -ne 0) { throw "az login failed (exit $LASTEXITCODE)" }

Write-Host "==> Resolving service principals" -ForegroundColor Cyan
$fpaSp = Get-OrCreateServicePrincipal -AppId $FpaAppId
$cliSp = Get-OrCreateServicePrincipal -AppId $CliAppId
Write-Host "    FPA SP: $($fpaSp.id) ($($fpaSp.displayName))"
Write-Host "    CLI SP: $($cliSp.id) ($($cliSp.displayName))"

if ($ProvisionOnly) {
    Write-Host "==> -ProvisionOnly specified: skipping consent grant and token verification." -ForegroundColor Yellow
    Write-Host "`nDone (provisioning only)." -ForegroundColor Green
    return
}

Write-Host "==> Checking for existing oauth2PermissionGrant" -ForegroundColor Cyan
$existing = Invoke-AzCli -Arguments @(
    'rest','--method','GET',
    '--url',"https://graph.microsoft.com/v1.0/oauth2PermissionGrants?`$filter=clientId eq '$($cliSp.id)' and resourceId eq '$($fpaSp.id)' and consentType eq 'AllPrincipals'"
) | Out-String | ConvertFrom-Json

$match = $existing.value | Where-Object { ($_.scope -split '\s+') -contains $ScopeValue }
if ($match) {
    Write-Host "    Grant already exists (id $($match.id)). Skipping create." -ForegroundColor Green
    $grant = $match
}
else {
    Write-Host "==> Creating tenant-wide admin consent grant ($ScopeValue)" -ForegroundColor Cyan
    $bodyFile = New-TemporaryFile
    try {
        $body = @{
            clientId    = $cliSp.id
            consentType = 'AllPrincipals'
            resourceId  = $fpaSp.id
            scope       = $ScopeValue
        } | ConvertTo-Json -Compress
        Set-Content -Path $bodyFile -Value $body -NoNewline -Encoding utf8
        $grant = Invoke-AzCli -Arguments @(
            'rest','--method','POST',
            '--url','https://graph.microsoft.com/v1.0/oauth2PermissionGrants',
            '--headers','Content-Type=application/json',
            '--body',"@$bodyFile"
        ) | Out-String | ConvertFrom-Json
    }
    finally {
        Remove-Item $bodyFile -ErrorAction SilentlyContinue
    }
    Write-Host "    Grant id: $($grant.id)" -ForegroundColor Green
}

if ($VerifyToken) {
    Write-Host "==> Acquiring verification token" -ForegroundColor Cyan
    $tok = Invoke-AzCli -Arguments @(
        'account','get-access-token',
        '--tenant',$TenantId,
        '--scope',"$FpaAppId/$ScopeValue",
        '--query','accessToken','-o','tsv'
    ) | Out-String
    $tok = $tok.Trim()
    Write-Host "    Token acquired." -ForegroundColor Green
}

Write-Host "`nDone." -ForegroundColor Green
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/microsoft-security-exposure-management"} -->
## Microsoft セキュリティ露出管理とは - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management
- Summary: Microsoft セキュリティ露出管理がセキュリティ体制管理を強化および拡張する方法について説明します。

Microsoft セキュリティ露出管理は、エンドポイント、クラウド リソース、外部攻撃面にまたがる会社の資産とワークロード全体のセキュリティ体制を統合したビューを提供するセキュリティ ソリューションです。 セキュリティ露出管理は、攻撃対象領域を事前に管理し、重要な資産を保護し、デジタル資産全体の露出リスクを調査して軽減するのに役立つセキュリティ コンテキストを使用して資産情報を強化します。

Defender ポータルでの Defender for Cloud の統合により、MSEM はエンドポイントとクラウド環境全体で包括的な露出管理を提供し、従来のオンプレミス信号と共に、Azure、AWS、GCP (Defender for Cloud 統合を介して) からの信号を集計します。 この統合された露出グラフは、デバイス、ID、クラウド資産、外部攻撃サーフェスについて説明し、Gartner の継続的脅威露出管理 (CTEM) アプローチと連携して、エンドツーエンドの可視性とリスク管理を提供します。

注:

Microsoft Security露出管理はパブリック クラウドでのみ使用できます。 国内/ソブリン クラウド (US Gov、China Gov、またはその他のソブリン クラウド) では使用できません。

### Security Exposure Management を利用するのは誰ですか？

セキュリティ露出管理は次を目的としています。

- 組織のセキュリティ体制の維持と改善を担当するセキュリティおよびコンプライアンス管理者。
- セキュリティの脅威を効果的に検出、調査、軽減するために、組織のサイロ全体でデータとワークロードを可視化する必要があるセキュリティ運用 (SecOps) とパートナー チーム。
- 全体的なセキュリティ体制における体系的な問題の解決を担当するセキュリティ アーキテクト。
- 組織のリスク フレームワーク内のセキュリティ リスクを理解するために、組織の攻撃面と公開に関する分析情報を必要とする最高情報セキュリティ責任者 (CISO) とセキュリティ意思決定者。

### セキュリティ露出管理で何ができますか?

セキュリティ露出管理を使用すると、次のことができます。

- **組織全体を横断して統合ビューを取得**: Security Exposure Management は、エンドポイント、クラウド環境、外部攻撃対象領域全体にわたって資産とワークロードを継続的に検出し、検出したデータを収集して、インベントリと攻撃対象領域を統合した最新のビューに集約します。
- **攻撃対象の管理と調査**: オンプレミス、クラウド、ハイブリッド環境にまたがるワークロード間攻撃サーフェスを視覚化、分析、管理します。

    - エンタープライズ露出グラフは、クラウドの構成ミス、マルチクラウド資産、外部攻撃面データなど、複数のソースから情報を収集し、ビジネス全体のセキュリティ態勢と露出の包括的なビューを提供します。
    - グラフ スキーマは、すべての環境にわたるデバイス、ID、マシン、クラウド リソース、ストレージなどの特定の組織エンティティに関するコンテキスト情報を提供します。
    - エンタープライズ露出グラフにクエリを実行して、資産を調査し、リスクを評価し、Azure、AWS、GCP を含むオンプレミス、ハイブリッド、マルチクラウド環境全体で脅威を検出します。
    - 環境を視覚化し、攻撃面マップを使用してクエリをグラフ化します。これには、クラウド リソースとそのリレーションシップが含まれます。
- **重要な資産を検出して保護する**: セキュリティ露出管理は、デバイス、ID、クラウド リソースなど、すべてのドメインでカスタマイズした定義済みの資産と資産をクリティカルとしてマークします。 これにより、セキュリティとビジネス継続性を確保するために、これらの重要な資産に集中して優先順位を付けすることができます。
- **露出の管理**: セキュリティ露出管理には、セキュリティの公開を管理し、露出リスクを軽減するためのツールが用意されています。

    - **概要**ダッシュボードには、次の 2 つの主要なアクションに関する作業が整理されています。
        - **[今すぐ解決]** - パッチ、軽減、修正の各カテゴリで、インターネットに公開されている資産とビジネスクリティカルな資産に重点を置いた、優先順位付けされた実用的な項目。
        - **露出の監視** — インターネットで公開されているリソース (クラウド資産、デバイス、シャドウ リソース) と、コード、エンドポイント、クラウド、ID、SaaS 全体のドメイン イニシアチブ スコアのリアルタイム ビュー。
    - 露出分析情報は、セキュリティ体制データを集計し、資産インベントリのセキュリティ態勢の状態に関する豊富なコンテキストを提供します。
    - これらの分析情報を使用して、セキュリティの取り組みと投資に優先順位を付けます。
    - 分析情報には、セキュリティ イベント、推奨事項、メトリック、セキュリティ イニシアチブが含まれます。
    - 露出リスクを管理する際に、攻撃パスは、攻撃者が攻撃対象領域を侵害する方法を示します。これには、オンプレミスとクラウドのコンテキストにまたがるハイブリッド攻撃パスが含まれます。
        - セキュリティ露出管理は、複数の環境から資産とワークロード間で収集されたデータに基づいて攻撃パスを生成します。 攻撃シナリオをシミュレートし、攻撃者がエンドポイントとクラウド リソース間で悪用する可能性のある弱点を特定します。
        - エンタープライズ露出グラフと攻撃面マップを使用して、ハイブリッド インフラストラクチャ全体の潜在的な脅威を視覚化して理解できます。
        - また、オンプレミス環境やクラウド環境をブリッジする攻撃パスなど、多数の攻撃パスが流れるチョーク ポイントに焦点を当てることもできます。
        - アクション可能な推奨事項は、すべてのドメインで識別された攻撃パスを軽減するのに役立ちます。
    - [Security Exposure Management のMicrosoft Defender 脆弱性の管理統合](https://learn.microsoft.com/ja-jp/security-exposure-management/vulnerability-management-integration)により、デバイスとクラウド リソース全体の脆弱性を評価、優先順位付け、修復できます。
- **データの接続**: セキュリティ露出管理では、外部ベンダーやクラウド プラットフォームなど、さまざまなセキュリティ ソリューションやデータ ソースと統合するためのさまざまなデータ コネクタがサポートされています。

    - サードパーティ製ツール (ServiceNow CMDB、Tenable、Qualys、Rapid7) を含む複数のソースのセキュリティ データを、露出管理プラットフォーム内の単一の統合ビューに統合します。
    - さまざまな環境と外部ソースのデータを統合することで、セキュリティ体制に関するより深い洞察を得ることができます。
    - 統合された露出管理コネクタを使用して、さまざまなプラットフォームとソリューションにわたるセキュリティ データの管理を簡素化します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/ot-data-connectors"} -->
## Microsoft Security Exposure Management の OT データ コネクター - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/ot-data-connectors
- Summary: OT データ コネクタがサードパーティの運用テクノロジ資産と脆弱性データを使用して、Microsoft Security Exposure Management を強化する方法について説明します。

運用テクノロジ (OT) データ コネクタを使用すると、サポートされているサードパーティの OT プラットフォームから OT 資産と脆弱性データを [Microsoft Security Exposure Management](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management) に取り込みます。

OT コネクタが構成されると、Exposure Management は取り込まれたデータを使用してデバイス インベントリを強化し、資産コンテキストを改善し、セキュリティ チームが IT および OT 環境全体の露出を調査できるようにします。

### サポートされている OT データ コネクタ

Microsoft Security Exposure Management では、次の OT データ コネクタがサポートされています。

- [Armis](https://learn.microsoft.com/ja-jp/security-exposure-management/armis-data-connector)
- [ドラゴス](https://learn.microsoft.com/ja-jp/security-exposure-management/dragos-data-connector)
- [Forescout](https://learn.microsoft.com/ja-jp/security-exposure-management/forescout-data-connector)

### エクスポージャー管理の OT データ

OT データ コネクタは、サポートされているサードパーティの OT プラットフォームから OT デバイス、資産、脆弱性データをDefender ポータルに取り込みます。 このデータは、セキュリティ チームが他のデバイスと共に OT 資産を表示し、個別のツールを切り替えることなく OT 露出を調査するのに役立ちます。

OT コネクタは、次のようなデータを提供できます。

- OT デバイスと資産の情報
- ホスト名、IP アドレス、MAC アドレス、シリアル番号などのデバイス識別子
- デバイスの種類、サブタイプ、ベンダー、モデル、ファームウェア、オペレーティング システムの詳細
- 場所、ゾーン、サイト、センサー、またはネットワークの関連付け情報
- 接続された OT プラットフォームからの資産の重要度またはデバイスの重要度の値
- OT デバイスに関連付けられている脆弱性の結果

正確なプロパティは、OT プラットフォームとコネクタによって異なります。

### OT デバイスの可視性

OT データ コネクタは、サポートされているサードパーティの OT プラットフォームから OT デバイスの詳細を使用してデバイス インベントリを強化します。 これは、セキュリティ チームが 1 つのインベントリ エクスペリエンスで IT、IoT、OT デバイスを表示するのに役立ちます。

デバイス インベントリでは、OT データが次の場合に役立ちます。

- サードパーティの OT プラットフォームによって検出された OT デバイスを識別します。
- デバイスの種類、ベンダー、モデル、ファームウェア、サイトなど、OT 固有のデバイスの詳細を表示します。
- 検出ソース、ファームウェアのバージョン、サイトなどの OT 関連のプロパティでデバイスをフィルター処理します。
- デバイス ページを開いて、特定の資産の利用可能な OT コンテキストを確認します。

[Image: デバイス インベントリの OT デバイスのスクリーンショット。]

### OTの脆弱性の可視化

OT データ コネクタは、OT デバイスに関連付けられた脆弱性の検出結果を Defender ポータルの脆弱性エクスペリエンスに取り込むこともできます。

これは、セキュリティ チームに役立ちます。

- OT の脆弱性を他の脆弱性データと共に表示します。
- CVE を検索し、影響を受ける OT デバイスを確認します。
- デバイス ページを開き、そのデバイスで検出された脆弱性を確認します。
- IT および OT 環境全体の脆弱性への影響について理解します。

[Image: Defender ポータルの OT の脆弱性のスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/overview-data-connectors"} -->
## Microsoft Security露出管理のデータ コネクタの概要 - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/overview-data-connectors
- Summary: Microsoft セキュリティ露出管理でのデータ ソースの接続について説明します。

[Microsoft Security Exposure Management](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management) を使用すると、エンドポイント、クラウド環境、運用テクノロジ (OT) 環境、外部攻撃面全体のすべてのデジタル資産のセキュリティ体制データを統合して、攻撃対象領域をマップし、最大のリスクの領域にセキュリティ作業を集中することができます。 Microsoft Defender for Endpoint、Microsoft Defender for Identity、Microsoft Defender for Cloud（Azure、AWS、GCP を含む）、Microsoft Entra ID などの Microsoft Security 製品からのデータは、統合ポータル内の Exposure Management に自動的に取り込まれ、集約されます。 Exposure Management データ コネクタを使用して、さまざまな外部データ ソースに接続することで、このデータをさらに強化および拡張できます。

資産とセキュリティ シグナルを網羅し、資産に関する包括的で信頼できる唯一の情報源を確立できるように、Exposure Management ではデータ コネクタを提供しています。 これらのコネクタは、ServiceNow などの CMDB ツール、Tenable、Qualys、Rapid7 などの脆弱性管理ツール、Wiz や Palo Alto Prisma などのクラウド セキュリティ ツール、Armis、Dragos、Forescout などの OT ツールなど、サードパーティのセキュリティ ツールからデータを取り込みます。

これらのサード パーティ製の脆弱性管理コネクタは、Azureの Microsoft Defender for Cloud で以前に利用できる "ライセンス持ち込み" スキャナーに代わるものですが、その機能を超えて大幅に多くの機能を提供します。

利点は次のとおりです。

- **統合された可視性**: 以前はサイロ化された脆弱性と外部ソースからの資産情報が、統合された Defender ポータルの露出管理インベントリに表示されるようになりました
- **露出グラフ内で正規化**: すべての外部データが企業の露出グラフに統合され、包括的な分析のために攻撃 Surface マップで探索できます
- **強化されたデバイス インベントリ**: サードパーティ製ツールの資産と結果を使用して統合インベントリを強化します
- **重要な資産識別の改善**: コネクタを介して検出された資産の重要度信号を使用して、露出管理で重要度タグを自動的に適用できます
- **マッピング 関係**: 外部資産と既存のインフラストラクチャ間の接続を作成します
- **新しい攻撃パスの表示**: 外部資産と脆弱性を含む攻撃パスの検出を有効にします
- **包括的な攻撃面の可視性**: Microsoft とサード パーティのセキュリティ ツール全体でエンドツーエンドの可視性を提供します
- **エンリッチされたコンテキスト**: 外部ソースからの資産の重要度とビジネス アプリケーション コンテキストを組み込みます
- **高度な分析**: 統合されたエクスペリエンスで KQL を使用して高度なハンティング クエリを使用して外部データを探索できます

外部ソリューションのサポートは、露出管理を使用して、他のセキュリティ ベンダーからの防御をさらに合理化、統合、調整するのに役立ちます。 これにより、セキュリティ チームは攻撃面全体で姿勢と露出を効果的に管理できます。

[Image: MSEM で使用できるデータ コネクタのスクリーンショット]

OT データ コネクタは、Microsoft Defender ポータルの統合コネクタ カタログで使用できます。 OT コネクタは、 **System**&gt;**Data 管理**&gt;**Data コネクタ**の下で専用のセットアップ フローを使用します。

[Image: 統合コネクタ カタログの OT データ コネクタのスクリーンショット。]

Microsoft Security Exposure Management のデータ コネクタは現在プレビュー段階です。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

注:

プレビュー フェーズでは、データ コネクタ機能の使用は無料です。 データ コネクタが一般公開されると、各サード パーティ製品から取り込まれたデータに基づく従量課金が発生します。 価格は、外部コネクタの課金が GA から開始される前に発表されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/palo-alto-prisma-data-connector"} -->
## Microsoft Security Exposure Management の Palo Alto Prisma データ コネクタ - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/palo-alto-prisma-data-connector
- Summary: Palo Alto Prisma データ コネクタをMicrosoft セキュリティ露出管理に統合する方法について説明します。

Microsoft Security Exposure Management のデータコネクタは現在プレビュー中です。 一般提供時の価格を含む詳細は、「 [データコネクタの概要](https://learn.microsoft.com/ja-jp/security-exposure-management/overview-data-connectors)」を参照してください。

Important

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載されている情報に関して、明示または黙示を問わず、一切の保証を行いません。

Palo Alto Prisma と統合するには、認証エンドポイント API URL と、Palo Alto サービス アカウントを使用して生成された有効なアクセス キーとシークレット キーを指定する必要があります。

注:

Exposure Management のデータ コネクタで使用する専用のサービス アカウントを作成することをお勧めします。

### Palo Alto Prisma の構成

まず、アクセス キーとシークレット キーを取得するために必要なアクセス許可を持つサービス アカウントを作成する必要があります。

注:

Palo Alto API クライアントを作成するには、System 管理 ロールを持つユーザーとしてログインする必要があります。

#### API クライアントを追加する

1. 必要なアクセス許可を持つ Palo Alto Prisma アカウントにログインします。
2. **設定**&gt;**アクセス制御**&gt;**アクセス キー** に移動します。
3. [ **追加]** をクリックし、[ **アクセス キー**] をクリックします。
4. わかりやすい **アクセス キー名を**入力し、[ **保存**] をクリックします。
5. 表示される **アクセス キー ID** と **シークレット アクセス キー** をコピーして保存します。
6. 資格情報ウィンドウを閉じます。

### 露出管理で Palo Alto Prisma 接続を確立する

Exposure Management で Palo Alto Prisma との接続を確立するには、次の手順を実行します。

1. [\[露出管理コネクタ](https://security.microsoft.com/exposure-data-connectors)] ページを開き、[Palo Alto] タイルの [**接続**] をクリックします。
2. Palo Alto **Endpoint** と認証資格情報を入力し、[ **接続**] をクリックします。

### 取得されたデータ

Palo Alto Prisma コネクタは、コンピューティング デバイス上のデータを取得します。 このデータには、仮想マシンとクラウド リソース、およびそれらの資産に関する Palo Alto Prisma からの脆弱性の結果と構成データが含まれます。 また、ネットワークと構成の情報を取得して、それらのデバイスを識別します。

| **カテゴリ** | **プロパティ** |
| --- | --- |
| **資産/デバイス** | - クラウド プロバイダー情報- リソースの種類- ネットワーク インターフェイス-IPアドレス- パブリック DNS 名- オペレーティング システムの詳細- インターネットに接続- Palo Alto の重大度データ |
| **脆弱性の検出結果** | Palo Alto Prisma は、取り込んだ資産に関する CVE の結果を取得します。 |

### Palo Alto Prisma データ コネクタのトラブルシューティング

Palo Alto Prisma Connector を構成するときに発生する可能性がある一般的な問題と、それらを解決する方法の提案を次に示します。

| **エラータイプ** | **対処方法** |
| --- | --- |
| **承認エラー** | 資格情報を確認し、正しく有効であることを確認します。 また、資格情報に必要なアクセス許可が付与されていることを確認してください。 適切なロールを割り当てる方法の詳細については、「Palo Alto の構成」セクション を参照してください。 |
| **アクセス拒否エラー** | このエラーは、指定された資格情報に、要求された API を実行するために必要なアクセス許可がないことを示します。 「構成」セクションの説明に従って、適切なアクセス許可で資格情報を更新します。 |
| **イメージが見つかりませんでした** | このエラーは、要求されたエンドポイントに到達できなかったことを示します。 Palo Alto 認証エンドポイント URL が正しいことを確認します。詳細については、「 構成」セクション を参照してください。 |
| **リクエストが多すぎる** | システムは、構成された外部プロバイダーからデータを定期的にプルします。これは、同時要求の数に制限がある可能性があります。 この制限に達しないように、コネクタ用の専用サービス アカウントを作成することをお勧めします。 |
| '一時切断' または '一時エラー' エラー メッセージ | コネクタの構成 (認証エンドポイントの URL と資格情報) を確認します。 構成が有効で、問題が単独で解決されない場合は、サポートにお問い合わせください。 |
| 取り込まれたデータに自分の資産や Palo Alto Prisma によって報告された脆弱性が表示されない | Palo Alto Prisma コネクタによって取得される予想されるデータの説明については、「 取得 されたデータ」を参照してください。 まだデータが見つからない場合は、サポートにお問い合わせください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/predefined-classification-rules-and-levels"} -->
## Microsoft Security露出管理の定義済みの分類 - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/predefined-classification-rules-and-levels
- Summary: Microsoft Security露出管理の現在の定義済み分類の一覧。

Microsoft セキュリティ露出管理は、ビジネスクリティカルな資産を安全かつ利用可能な状態に保ちます。 重要な資産は、SOC チームが、organizationのセキュリティ体制の改善への影響を最大化するための取り組みに優先順位を付けるのに役立ちます。 この記事では、Microsoft Security Research チームによって自動的に更新される、既定で提供される組み込みの重要な資産分類子について説明します。

[重要な資産を確認して分類し](https://learn.microsoft.com/ja-jp/security-exposure-management/classify-critical-assets)、必要に応じてオンとオフを切り替えることができます。

新しい重要な資産分類を提案するには、[ **フィードバック** ] ボタンを使用します。

現在の資産の種類は次のとおりです。

- デバイス
- Identity
- クラウド リソース
- AI エージェント

注:

重要な資産のすぐに使用できる分類ロジックは、環境内に設定されたMicrosoft Defenderワークロードとサードパーティの統合から蓄積された資産の動作に基づいて資産を分類します。

1 つの資産に複数の分類規則が適用される場合、重要度レベルが最も高いルールが優先されます。 この分類は、資産がそのルールの基準を満たさなくなるまで有効なままであり、その時点で自動的に次に適用される分類レベルに戻ります。

###### デバイス

| 分類 | 資産の種類 | 既定の重要度レベル | 説明 |
| --- | --- | --- | --- |
| Microsoft Entra ID Connect | デバイス | 高 | Microsoft Entra ID Connect サーバーは、オンプレミスのディレクトリ データとパスワードを Microsoft Entra ID テナントに同期する役割を担います。 侵害によって ID 同期が中断され、認証の問題や潜在的なセキュリティ侵害が発生する可能性があります。 |
| クラウド同期のMicrosoft Entra ID | デバイス | 高 | Microsoft Entra ID Cloud Sync エージェントは、軽量インフラストラクチャを使用してオンプレミスのディレクトリ データを Microsoft Entra ID テナントに同期する役割を担います。 侵害によって ID 同期が中断され、認証の問題や潜在的なセキュリティ侵害が発生する可能性があります。 |
| Adc | デバイス | 高 | ADCS サーバーを使用すると、管理者は公開キー インフラストラクチャ (PKI) を完全に実装し、複数のネットワーク リソースをセキュリティで保護するためのデジタル証明書を発行できます。 侵害により、SSL 暗号化、ユーザー認証、セキュリティで保護された電子メールが損なわれ、重大なセキュリティの脆弱性が発生する可能性があります。 |
| ADFS | デバイス | 高 | ADFS サーバーは、組織の境界を越えてシステムとアプリケーションへのシングル サインオン アクセスをユーザーに提供します。 要求ベースのアクセス制御承認モデルを使用して、アプリケーションのセキュリティを維持し、フェデレーション ID を実装します。 侵害によって、不正アクセスやデータ侵害が発生する可能性があります。 |
| Backup | デバイス | 中 | バックアップ サーバーは、定期的なバックアップを通じてデータを保護し、データ保護とディザスター リカバリーの準備を確保する役割を担います。 侵害によってデータが失われ、ディザスター リカバリーの取り組みが妨げられ、ビジネス継続性に影響を与える可能性があります。 |
| ドメイン 管理 デバイス | デバイス | 高 | ドメイン管理者デバイスは、ドメイン管理者によって頻繁に使用され、関連するファイル、ドキュメント、資格情報を格納する可能性があります。 侵害によって、管理ツールや機密情報への不正アクセスが発生する可能性があります。 *管理ツールの頻繁な使用など、複数の要因に基づいて検出されます。* |
| ドメイン コントローラー | デバイス | 非常に高い | ドメイン コントローラー サーバーは、Active Directory ドメイン内のネットワーク リソースのユーザー認証、承認、一元管理を担当します。 |
| DNS | デバイス | 低 | DNS サーバーは、ドメイン名を IP アドレスに解決し、ネットワーク通信を有効にし、内部的にも外部的にもリソースにアクセスするために不可欠です。 侵害によって、ネットワーク通信が中断され、リソースへのアクセスが中断される可能性があります。 |
| Exchange | デバイス | 中 | Exchange サーバーは、organization内のすべてのメール トラフィックを担当します。 セットアップとアーキテクチャによっては、各サーバーに機密性の高い組織情報を格納する複数のメール データベースが保持される場合があります。 侵害により、機密情報への不正アクセスやメール サービスの中断につながる可能性があります。 |
| IT 管理 デバイス | デバイス | 中 | 組織の資産とシステムを構成、管理、監視するために IT 管理者とシステム管理者が使用するデバイス。 攻撃者は、これらのデバイスをターゲットにして、包括的なシステム インベントリを取得し、脆弱な資産を特定し、資産レコードを操作し、管理データベースを侵害します。 セキュリティ侵害により、organization全体にわたる広範なシステム アクセスと特権のエスカレーションが可能になります。 *管理ツールの頻繁な使用など、複数の要因によって検出されます。* |
| デバイス管理セキュリティ操作 | デバイス | 中 | セキュリティ管理者が組織のセキュリティ システムを構成、管理、監視するために使用するデバイス。 攻撃者はこれらのデバイスに優先順位を付けて、セキュリティ制御を無効にし、監視システムをバイパスし、セキュリティ インフラストラクチャへの特権アクセスを取得します。 侵害により、organization全体のセキュリティ侵害が発生し、セキュリティの可視性が完全に失われる可能性があります。 *管理ツールの頻繁な使用など、複数の要因によって検出されます。* |
| ネットワーク 管理 デバイス | デバイス | 中 | ネットワーク管理者がネットワーク インフラストラクチャの構成、管理、監視に使用するデバイス。 攻撃者はこれらのデバイスを標的にして、接続の中断、ネットワーク インフラストラクチャの制御、トラフィックの傍受、広範な停止の原因となります。 侵害により、重要なシステムを分離し、ネットワーク セグメント間の横方向の移動を可能にすることができます。 *管理ツールの頻繁な使用など、複数の要因によって検出されます。* |
| VMware ESXi | デバイス | 高 | VMware ESXi ハイパーバイザーは、インフラストラクチャ内で仮想マシンを実行および管理するために不可欠です。 ベアメタル ハイパーバイザーとして、仮想リソースを作成および管理するための基盤が提供されます。 侵害により、仮想マシンの運用と管理が中断される可能性があります。 |
| VMware vCenter | デバイス | 高 | VMware vCenter Server は、仮想環境を管理するために重要です。 仮想マシンと ESXi ホストの一元管理を提供します。 失敗すると、プロビジョニング、移行、仮想マシンの負荷分散、データ センターの自動化など、仮想インフラストラクチャの管理と制御が中断される可能性があります。 ただし、多くの場合、冗長な vCenter サーバーと高可用性構成があるため、すべての操作の即時停止が発生しない可能性があります。 その失敗により、大きな不便と潜在的なパフォーマンスの問題が引き続き発生する可能性があります。 |
| WSUS サーバー | デバイス | 中 | Microsoft ソフトウェア更新プログラムとセキュリティ パッチを承認および配布するために使用される Windows 更新プログラム管理サービスを一元化し、organization全体で Windows デバイスに配布します。 侵害により、悪意のある更新プログラムの配布やセキュリティ修正プログラムの中断が可能になり、マネージド Windows エンドポイント間で露出リスクが高まる可能性があります。 |
| Hyper-V サーバー | デバイス | 高 | Hyper-V ハイパーバイザーは、インフラストラクチャ内で仮想マシンを実行および管理するために不可欠であり、作成と管理の中核となるプラットフォームとして機能します。 Hyper-V ホストが失敗すると、ホストされている仮想マシンが使用できなくなる可能性があり、ダウンタイムが発生し、ビジネス操作が中断される可能性があります。 さらに、パフォーマンスが大幅に低下し、運用上の課題が生じる可能性があります。 そのため、Hyper-V ホストの信頼性と安定性を確保することは、仮想環境でシームレスな操作を維持するために重要です。 |
| SharePoint Server | デバイス | 中 | SharePoint サーバーは、チーム間でのコンテンツ管理、コラボレーション、ドキュメント共有のセキュリティ保護を担当します。 organization内でイントラネット ポータルとエンタープライズ検索をホストします。 侵害により、機密情報への不正アクセスやコンテンツ サービスの中断につながる可能性があります。 |
| 機密情報を含むデバイス (Azureドキュメント DB 認証キー) | デバイス | 高 | ドキュメント DB 認証キー Azure含むドキュメントにアクセスしたデバイス。これは、機密データとして識別されます。 これらのデバイスは、機密性の高いコンテンツと対話するときに自動的に高重要度として分類され、機密ファイルにアクセスせずに 5 日間連続してベースライン分類に戻ります。 詳細 [については、こちらを参照してください。](https://learn.microsoft.com/ja-jp/purview/sit-sensitive-information-type-learn-about) |
| 機密情報を含むデバイス (Azure Redis Cache 接続文字列) | デバイス | 高 | 機密データとして識別されるAzure Redis Cache 接続文字列を含むドキュメントにアクセスしたデバイス。 これらのデバイスは、機密性の高いコンテンツと対話するときに自動的に高重要度として分類され、機密ファイルにアクセスせずに 5 日間連続してベースライン分類に戻ります。 ここでさらに多くの腕を立[て。](https://learn.microsoft.com/ja-jp/purview/sit-defn-azure-redis-cache-connection-string) |
| 機密情報を含むデバイス (ストレージ アカウント キー Azure) | デバイス | 高 | 機密データとして識別される、Azureストレージ アカウント キーを含むドキュメントにアクセスしたデバイス。 これらのデバイスは、機密性の高いコンテンツと対話するときに自動的に高重要度として分類され、機密ファイルにアクセスせずに 5 日間連続してベースライン分類に戻ります。 詳細については、[こちら](https://learn.microsoft.com/ja-jp/purview/sit-defn-azure-storage-account-key)をご覧ください。 |
| データベース サーバー | デバイス | 中 | organizationが機能するために不可欠な機密データと重要な情報を保持する運用環境の重要なデータベース サーバー。 これらのサーバーはサイバー脅威のリスクが高く、不正アクセスを防ぐためにトップレベルのセキュリティ対策が必要です。 |
| グローバル管理者ワークステーション | デバイス | 高 | グローバル管理者ロールを持つユーザーが頻繁に使用するデバイス。 デバイスには、Microsoft Entraやその他のサービスのすべての側面に関連する機密情報が含まれている場合があります。 侵害により、Microsoft Entra ID 侵害が発生し、テナント全体の管理機能、特権ロール、機密性の高い組織データに対する承認されていない制御が可能になる可能性があります。 これらのデバイスはサイバー脅威のリスクが高く、不正アクセスを防ぐためのトップレベルのセキュリティ対策が必要です。 **注**: このルール ロジックは、定義済みのクリティカル ID 分類 "グローバル管理者" に依存します。 |
| シニア エグゼクティブ ユーザー ワークステーション | デバイス | 高 | 上級幹部として分類されたユーザーが頻繁に使用するデバイス。 これらのデバイスはサイバー脅威のリスクが高く、不正アクセスを防ぐためのトップレベルのセキュリティ対策が必要です。 **注**: このルール ロジックは、名前が "上級エグゼクティブ" で始まる定義済みの重要な ID 分類に依存します。 |

###### ID

| 分類 | 資産の種類 | 既定の重要度レベル | 説明 |
| --- | --- | --- | --- |
| 特権ロールを持つ ID | ID | 高 | 次の ID (ユーザー、グループ、サービス プリンシパル、またはマネージド ID) には、重要なリソースを含む RBAC ロールAzure組み込みまたはカスタム特権がサブスクリプション スコープに割り当てられています。 ロールには、Azureロールの割り当てに対するアクセス許可、Azure ポリシーの変更、Run コマンドを使用した VM でのスクリプトの実行、ストレージ アカウントと keyvaults への読み取りアクセスなどが含まれます。 |
| アプリケーション管理者 | ID | 非常に高い | このロールの ID は、エンタープライズ アプリケーション、アプリケーション登録、アプリケーション プロキシ設定のすべての側面を作成および管理できます。 |
| アプリケーション開発者 | ID | 高 | このロールの ID は、[ユーザーがアプリケーションを登録できます] 設定とは無関係にアプリケーションの登録を作成できます。 |
| 認証管理者 | ID | 非常に高い | このロールの ID は、管理者以外のユーザーの認証方法 (パスワードを含む) を設定およびリセットできます。 |
| バックアップ演算子 | ID | 非常に高い | このロールの ID は、それらのファイルを保護するアクセス許可に関係なく、コンピューター上のすべてのファイルをバックアップおよび復元できます。 バックアップオペレーターは、コンピューターにログオンしてシャットダウンしたり、ドメイン コントローラーに対してバックアップ操作と復元操作を実行したりすることもできます。 |
| サーバー演算子 | ID | 非常に高い | このロールの ID は、ドメイン コントローラーを管理できます。 サーバー オペレーター グループのメンバーは、対話形式でサーバーにサインインし、ネットワーク共有リソースの作成と削除、サービスの開始と停止、ファイルのバックアップと復元、コンピューターのハード ディスク ドライブのフォーマット、コンピューターのシャットダウンなどのアクションを実行できます。 |
| B2C IEF キーセット管理者 | ID | 高 | このロールの ID は、Identity Experience Framework (IEF) でフェデレーションと暗号化のシークレットを管理できます。 |
| クラウド アプリケーション管理者 | ID | 非常に高い | このロールの ID は、アプリプロキシを除くアプリ登録とエンタープライズ アプリのすべての側面を作成および管理できます。 |
| クラウド デバイス管理者 | ID | 高 | このロールの ID には、Microsoft Entra ID内のデバイスを管理するためのアクセスが制限されています。 Microsoft Entra IDのデバイスを有効、無効、削除し、Azure portalで bitLocker キー (存在する場合) Windows 10読み取ることができます。 |
| 条件付きアクセス管理者 | ID | 高 | このロールの ID は、条件付きアクセス設定Microsoft Entra管理できます。 |
| ディレクトリ同期アカウント | ID | 非常に高い | このロールの ID には、すべてのディレクトリ同期設定を管理する機能があります。 Microsoft Entra Connect サービスでのみ使用する必要があります。 |
| ディレクトリ製作者 | ID | 高 | このロールの ID は、基本的なディレクトリ情報の読み取りと書き込みを行うことができます。 ユーザーを対象としていないアプリケーションへのアクセス権を付与する場合。 |
| ドメイン管理者 | ID | 非常に高い | このロールの ID は、ドメインを管理する権限を持ちます。 既定では、Domain Admins グループは、ドメイン コントローラーを含め、ドメインに参加しているすべてのコンピューターの Administrators グループのメンバーです。 |
| エンタープライズ管理者 | ID | 非常に高い | このロールの ID は、すべてのドメイン コントローラーを構成するための完全なアクセス権を持ちます。 このグループのメンバーは、すべての管理グループのメンバーシップを変更できます。 |
| グローバル管理者 | ID | 非常に高い | このロールの ID は、Microsoft Entra ID を使用するMicrosoft Entra IDおよび Microsoft サービスのすべての側面を管理できます。 |
| グローバル閲覧者 | ID | 高 | このロールの ID は、グローバル管理者が読み取ることができるすべての情報を読み取ることができますが、更新することはできません。 |
| ヘルプデスク管理者 | ID | 非常に高い | このロールの ID は、管理者以外とヘルプデスク管理者のパスワードをリセットできます。 |
| ハイブリッド ID 管理者 | ID | 非常に高い | このロールの ID は、Active Directory を管理して、クラウド プロビジョニング、Microsoft Entra Connect、パススルー認証 (PTA)、パスワード ハッシュ同期 (PHS)、シームレス シングル サインオン (シームレス SSO)、フェデレーション設定をMicrosoft Entraできます。 |
| Intune 管理者 | ID | 非常に高い | このロールの ID は、Intune製品のすべての側面を管理できます。 |
| パートナー レベル 1 のサポート | ID | 非常に高い | このロールの ID は、管理者以外のユーザーのパスワードのリセット、アプリケーションの資格情報の更新、ユーザーの作成と削除、OAuth2 アクセス許可の作成を行うことができます。 このロールは非推奨となり、今後Microsoft Entra IDから削除される予定です。 使用しないでください。一般的な使用を目的としたものではありません。 |
| パートナー レベル 2 のサポート | ID | 非常に高い | このロールの ID は、すべてのユーザー (グローバル管理者を含む) のパスワードのリセット、アプリケーションの資格情報の更新、ユーザーの作成と削除、OAuth2 アクセス許可の作成を行うことができます。 このロールは非推奨となり、今後Microsoft Entra IDから削除される予定です。 使用しないでください。一般的な使用を目的としたものではありません。 |
| パスワード管理者 | ID | 非常に高い | このロールの ID は、管理者以外とパスワード管理者のパスワードをリセットできます。 |
| 特権認証管理者 | ID | 非常に高い | このロールの ID は、任意のユーザー (管理者または非管理者) の認証方法情報を表示、設定、リセットできます。 |
| 特権ロール管理者 | ID | 非常に高い | このロールの ID は、Microsoft Entra IDのロールの割り当てと、Privileged Identity Managementのすべての側面を管理できます。 |
| ユーザー管理セキュリティ操作 | ID | 高 | このロールの ID は、organization内の脅威を構成、管理、監視、および対応できます。 **注**: このルール ロジックは、定義済みの重要なデバイス分類 "Security Operations 管理 Device" に依存します。 |
| セキュリティ管理者 | ID | 高 | このロールの ID は、セキュリティ情報とレポートを読み取り、Microsoft Entra IDとOffice 365の構成を管理できます。 |
| セキュリティ オペレーター | ID | 高 | このロールの ID は、セキュリティ イベントを作成および管理できます。 |
| セキュリティ閲覧者 | ID | 高 | このロールの ID は、Microsoft Entra IDとOffice 365のセキュリティ情報とレポートを読み取ることができます。 |
| ユーザー管理者 | ID | 非常に高い | このロールの ID は、制限付き管理者のパスワードのリセットなど、ユーザーとグループのすべての側面を管理できます。 |
| Exchange 管理者 | ID | 高 | このロールの ID は、Exchange 製品のすべての側面を管理できます。 |
| SharePoint 管理者 | ID | 高 | このロールの ID は、SharePoint サービスのすべての側面を管理できます。 |
| コンプライアンス管理者 | ID | 高 | このロールの ID は、Microsoft Entra IDと Microsoft 365 のコンプライアンス構成とレポートを読み取り、管理できます。 |
| グループ管理者 | ID | 高 | このロールの ID は、名前付けポリシーや有効期限ポリシーなどのグループとグループ設定を作成/管理し、グループ アクティビティと監査レポートを表示できます。 |
| 外部 ID プロバイダー管理者 | ID | 非常に高い | このロールの ID は、直接フェデレーションで使用する ID プロバイダーを構成できます。 つまり、ユーザーには、organizationの ID システムと外部 ID プロバイダー間の接続を設定および管理する権限があります。 このロールが侵害されると、承認されていない構成の変更が発生し、フェデレーション ID とアクセス管理に影響を与える可能性があります。 これにより、機密性の高いシステムやデータへの不正アクセスが発生し、organizationのセキュリティと運用に重大なリスクが生じる可能性があります。 |
| ドメイン名管理者 | ID | 非常に高い | このロールの ID は、クラウド環境とオンプレミス環境の両方でドメイン名を管理できます。 ドメイン名は、ネットワーク通信とリソース アクセスに不可欠です。 このロールが侵害されると、未承認のドメイン名の変更が発生し、ネットワーク通信の中断、トラフィックの誤った方向付け、フィッシング攻撃の可能性が生じる可能性があります。 これは、organizationが効果的に動作して通信する能力に重大な影響を与える可能性があります。 |
| Permissions Management管理者 | ID | 非常に高い | このロールの ID は、Microsoft Entra Permissions Management (EPM) のすべての側面を管理できます。 これには、organization内のユーザーとリソースのアクセス許可の設定と変更が含まれます。 このロールが侵害されると、アクセス許可の管理が不正に変更され、アクセス制御とセキュリティ ポリシーに影響を与える可能性があります。 これにより、機密データとシステムへの不正アクセスが発生し、organizationのセキュリティと運用の整合性に重大なリスクが生じる可能性があります。 |
| 課金管理者 | ID | 高 | このロールの ID は、支払い情報の更新などの一般的な課金関連タスクを実行できます。 |
| ライセンス管理者 | ID | 高 | このロールの ID は、ユーザーとグループの製品ライセンスを管理できます。 |
| Teams 管理者 | ID | 高 | このロールの ID は、Microsoft Teams サービスを管理できます。 |
| ユーザー フロー管理者の外部 ID | ID | 高 | このロールの ID は、ユーザー フローのすべての側面を作成および管理できます。 |
| ユーザー フロー属性管理者の外部 ID | ID | 高 | このロールの ID は、すべてのユーザー フローで使用できる属性スキーマを作成および管理できます。 |
| B2C IEF ポリシー管理者 | ID | 高 | このロールの ID は、Identity Experience Framework (IEF) で信頼フレームワーク ポリシーを作成および管理できます。 |
| コンプライアンス データ管理者 | ID | 高 | このロールの ID は、コンプライアンス コンテンツを作成および管理できます。 |
| 認証ポリシー管理者 | ID | 高 | このロールの ID は、認証方法ポリシー、テナント全体の MFA 設定、パスワード保護ポリシー、検証可能な資格情報を作成および管理できます。 |
| ナレッジ管理者 | ID | 高 | このロールの ID は、ナレッジ、学習、およびその他のインテリジェントな機能を構成できます。 |
| ナレッジ マネージャー | ID | 高 | このロールの ID は、トピックと知識を整理、作成、管理、および促進できます。 |
| 属性定義管理者 | ID | 高 | このロールの ID は、カスタム セキュリティ属性の定義を定義および管理できます。 |
| 属性割り当て管理者 | ID | 高 | このロールの ID は、サポートされているMicrosoft Entra オブジェクトにカスタム セキュリティ属性キーと値を割り当てることができます。 |
| ID ガバナンス管理者 | ID | 高 | このロールの ID は、ID ガバナンス シナリオのMicrosoft Entra IDを使用してアクセスを管理できます。 |
| Cloud App Security管理者 | ID | 高 | このロールの ID は、Defender for Cloud Apps製品のすべての側面を管理できます。 |
| Windows 365 管理者 | ID | 高 | このロールの ID は、クラウド PC のすべての側面をプロビジョニングおよび管理できます。 |
| Yammer 管理者 | ID | 高 | このロールの ID は、Yammer サービスのすべての側面を管理できます。 |
| 認証機能拡張管理者 | ID | 高 | このロールの ID は、カスタム認証拡張機能を作成して管理することで、ユーザーのサインインとサインアップ エクスペリエンスをカスタマイズできます。 |
| ライフサイクル ワークフロー管理者 | ID | 高 | このロールの ID は、Microsoft Entra IDのライフサイクル ワークフローに関連付けられているワークフローとタスクのすべての側面を作成および管理します。 |
| シニア エグゼクティブ (テクノロジ) | ID | 非常に高い | この分類の ID は、テクノロジの分野の上級幹部に属します。 |
| シニア エグゼクティブ (財務) | ID | 非常に高い | この分類の ID は、Finance の分野の上級幹部に属します。 |
| シニア エグゼクティブ (オペレーション) | ID | 非常に高い | この分類の ID は、Operations の分野の上級幹部に属します。 |
| シニア エグゼクティブ (マーケティング) | ID | 非常に高い | この分類の ID は、マーケティングの分野の上級幹部に属します。 |
| シニアエグゼクティブ(情報) | ID | 非常に高い | この分類の ID は、情報の分野の上級幹部に属します。 |
| 上級エグゼクティブ (執行) | ID | 非常に高い | この分類の ID は、実行の分野の上級幹部に属します。 |
| シニアエグゼクティブ(人事) | ID | 非常に高い | この分類の ID は、人事分野の上級幹部に属します。 |
| サーバー上の広範囲にわたるローカル管理者 | ID | 高 | この規則は、環境内の多数のサーバーでローカル管理者として構成されている ID に適用されます。 |
| ワークステーション上の広範囲にわたるローカル管理者 | ID | 高 | この規則は、環境内の多数のワークステーションでローカル管理者として構成されている ID に適用されます。 |
| サーバーとワークステーション上の広範なローカル管理者 | ID | 非常に高い | この規則は、環境内の多数のサーバーとワークステーションの両方でローカル管理者として構成されている ID に適用されます。 **注**: このルール ロジックは、定義済みの重要な ID 分類 "サーバー上の広範囲のローカル管理者" と "ワークステーション上の広範囲のローカル管理者" に依存します。 |

###### クラウド リソース

| 分類 | 資産の種類 | 既定の重要度レベル | 説明 |
| --- | --- | --- | --- |
| 機密データを含むデータベース | クラウド リソース | 高 | これは、機密データを含むデータ ストアです。 データの機密性は、シークレット、機密ドキュメント、個人を特定できる情報など、さまざまな場合があります。 |
| 機密Azure仮想マシン | クラウド リソース | 高 | この規則は、Azure機密仮想マシンに適用されます。 機密 VM では、分離、プライバシー、暗号化が強化され、重要または高度な機密データとワークロードに使用されます。 |
| ロックされたAzure仮想マシン | クラウド リソース | 中 | これは、ロックによって保護される仮想マシンです。 ロックは、削除や変更から資産を保護するために使用されます。 通常、管理者はロックを使用して環境内の重要なクラウド資産を保護し、誤った削除や未承認の変更から保護します。 |
| 高可用性とパフォーマンスを備えた仮想マシンのAzure | クラウド リソース | 低 | この規則は、Premium Azure ストレージを使用し、可用性セットで構成されているAzure仮想マシンに適用されます。 Premium Storage は、運用ワークロードなどの高パフォーマンス要件を持つマシンに使用されます。 可用性セットは回復性を向上させ、高可用性を必要とするビジネス クリティカルな VM に対して多くの場合に示されます。 |
| 不変Azureストレージ | クラウド リソース | 中 | この規則は、不変性のサポートが有効になっているAzureストレージ アカウントに適用されます。 不変性は、一度読み取られた多くの (WORM) 状態の書き込みでビジネス データを格納し、通常、ストレージ アカウントが重要または変更から保護する必要がある機密データを保持していることを示します。 |
| 不変ストレージとロックされたAzure ストレージ | クラウド リソース | 高 | この規則は、ロックされたポリシーで不変性のサポートが有効になっているAzureストレージ アカウントに適用されます。 不変性は、一度読み取られた多くの (WORM) 書き込みでビジネス データを格納します。 ロックされたポリシーを使用してデータ保護が強化され、データを削除できないようにするか、保持時間を短縮できます。 通常、これらの設定は、ストレージ アカウントが、変更または削除から保護する必要がある重要または機密データを保持していることを示します。 また、データ保護のコンプライアンス ポリシーにデータを合わせる必要がある場合もあります。 |
| 重要なユーザーがサインインしている仮想マシンのAzure | クラウド リソース | 高 | この規則は、Defender for Endpoint によって保護された仮想マシンに適用されます。ここで、重要度レベルが高いユーザーまたは非常に高い重要度のユーザーがサインインします。 サインインしているユーザーは、参加済みまたは登録済みのデバイス、アクティブなブラウザー セッション、またはその他の方法を使用できます。 |
| 多数の接続された ID を持つ key Vault のAzure | クラウド リソース | 高 | このルールは、他の Key Vault と比較して、多数の ID によってアクセスできる key Vault Azureを識別します。 これは、多くの場合、運用サービスなどの重要なワークロードによってKey Vaultが使用されることを示します。 |
| 操作の数が多いAzure Key Vault | クラウド リソース | 高 | このルールは、操作ボリュームが多い Key Vault Azureを識別し、重要としてマークします。 これらのメトリックは、セキュリティと運用の安定性に不可欠な Key Vault を強調しています。 |
| ロックされたクラスター Azure Kubernetes Service | クラウド リソース | 低 | これは、ロックによって保護されるAzure Kubernetes Service クラスターです。 ロックは、削除や変更から資産を保護するために使用されます。 通常、管理者はロックを使用して環境内の重要なクラウド資産を保護し、誤った削除や未承認の変更から保護します。 |
| Premium レベル Azure Kubernetes Service クラスター | クラウド リソース | 高 | この規則は、Premium レベルのクラスター管理を使用Azure Kubernetes Serviceクラスターに適用されます。 Premium レベルは、高可用性と信頼性を必要とする運用環境またはミッション クリティカルなワークロードを実行する場合に推奨されます。 |
| 複数のノードを持つクラスターのAzure Kubernetes Service | クラウド リソース | 高 | この規則は、多数のノードを持つAzure Kubernetes Serviceクラスターに適用されます。 これは、多くの場合、クラスターが運用ワークロードなどの重要なワークロードに使用されることを示します。 |
| 複数のノードを持つ Arc Kubernetes クラスターをAzureする | クラウド リソース | 高 | このルールは、多数のノードを持つ Arc Kubernetes クラスター Azureに適用されます。 これは、多くの場合、クラスターが運用ワークロードなどの重要なワークロードに使用されることを示します。 |
| 機密データを含む API | クラウド リソース | 中 | この規則は、機密データを含む API に適用されます。 これは、多くの場合、API が重要な運用ワークロードに使用され、追加の監視と保護が必要になる可能性があることを示します。 |
| Microsoft Entra ID | SaaS アプリケ―ション | 非常に高い | テナント向けの中核 ID およびアクセス制御プレーン。 侵害により、テナント全体にわたる特権エスカレーション、永続的アクセス、ロール操作、トークンの不正使用、アプリケーションの所有権の乗っ取り、条件付きアクセスまたはポリシーの改ざんが可能になるおそれがあります。 Microsoft Defender for Cloud Appsへのオンボードが必要です。 |
| Microsoft Azure | SaaS アプリケ―ション | 非常に高い | ワークロード、ネットワーク、ストレージ、シークレットのクラウド インフラストラクチャと管理プレーン。 侵害されると、環境全体の完全な乗っ取り、ワークロードの中断、シークレットの漏えい、ガバナンスやコントロール プレーンの悪用につながる可能性があります。 Microsoft Defender for Cloud Appsへのオンボードが必要です。 |
| Microsoft 365 Defender | SaaS アプリケ―ション | 高 | ID、エンドポイント、電子メール、クラウド アプリ用の統合されたセキュリティ操作と検出プラットフォーム。 セキュリティ侵害は、検出を盲目にしたり、インシデントやアラートを抑制または操作したり、セキュリティ対応アクションを妨げたりする可能性があります。 Microsoft Defender for Cloud Appsへのオンボードが必要です。 |
| Microsoft Office SharePoint Online | SaaS アプリケ―ション | 中 | サイト、ファイル、ドキュメント リポジトリへのテナント全体のアクセス権を持つエンタープライズ コンテンツとコラボレーション バックボーン。 侵害により、一括データ流出、ランサムウェア スタイルの影響、広範なドキュメントの公開が可能になります。 Microsoft Defender for Cloud Appsへのオンボードが必要です。 |
| Microsoft Teams | SaaS アプリケ―ション | 中 | チャット、会議、通話、ファイル用の組織全体のコラボレーションとコミュニケーション ハブ。 侵害により、監視、内部偵察、横移動、統合されたSharePointとExchangeコンテンツの悪用が可能になります。 Microsoft Defender for Cloud Appsへのオンボードが必要です。 |
| Microsoft Intune | SaaS アプリケ―ション | 高 | エンタープライズ デバイスのエンドポイント管理とコンプライアンスコントロール プレーン。 侵害されると、デバイスの再構成、リモートでのワイプやリセット、BitLocker キーへのアクセス、ポリシーの改ざん、管理対象デバイス全体にわたる運用の中断を引き起こすおそれがあります。 Microsoft Defender for Cloud Appsへのオンボードが必要です。 |
| Microsoft Exchange Online | SaaS アプリケ―ション | 中 | 組織の主要な電子メールと予定表の画面。 セキュリティ侵害により、メールボックス へのアクセス、偽装、フィッシング/BEC 操作、メッセージ操作、大規模な電子メール データの流出が可能になります。 Microsoft Defender for Cloud Appsへのオンボードが必要です。 |
| Microsoft OneDrive | SaaS アプリケ―ション | 中 | ユーザー コンテンツにスケーラブルにアクセスできるユーザーおよびエンタープライズ クラウド ファイル ストレージ プラットフォーム。 侵害されると、機密性の高いファイルが大規模に、しかも気付かれずに大量に持ち出される可能性があります。 Microsoft Defender for Cloud Appsへのオンボードが必要です。 |
| マイクロソフト ダイナミクス 365 | SaaS アプリケ―ション | 高 | 顧客、財務、運用、およびサービスデータを含むビジネスクリティカルな CRM および ERP プラットフォーム。 侵害により、ビジネス データの公開、プロセスの不正使用、影響の大きい運用の中断につながる可能性があります。 Microsoft Defender for Cloud Appsへのオンボードが必要です。 |
| Microsoft Purview | SaaS アプリケ―ション | 高 | 電子情報開示、DLP、ラベル付け、ライフサイクル制御のためのガバナンス、コンプライアンス、情報保護プラットフォーム。 侵害されると、高度な特権を有するガバナンス機能の悪用を通じて、コンプライアンス、法務、規制面に深刻な影響を及ぼす可能性があります。 Microsoft Defender for Cloud Appsへのオンボードが必要です。 |
| Microsoft Office Online | SaaS アプリケ―ション | 中 | ブラウザー ワークフローを介したWord、Excel、およびPowerPointのドキュメント操作のための Web ベースの生産性レイヤー。 侵害により、継承されたSharePointとOneDrive接続されたデータ パスを通じてエンタープライズ ドキュメントへのアクセスが拡大する可能性があります。 Microsoft Defender for Cloud Appsへのオンボードが必要です。 |
| Microsoft Power BI | SaaS アプリケ―ション | 低 | 戦略的、財務、運用分析にアクセスできるビジネス インテリジェンスとレポート プラットフォーム。 侵害により、意思決定に使用される機密性の高い分析情報データ、レポート、ダッシュボードが公開される可能性があります。 Microsoft Defender for Cloud Appsへのオンボードが必要です。 |
| マイクロソフト パワー アプリ | SaaS アプリケ―ション | 中 | ビジネス システムとデータ ソースに接続できるローコード アプリケーション プラットフォーム。 セキュリティ侵害により、アプリケーションがアクセス ブローカーに変わり、重要な接続システムを間接的に公開または操作できます。 Microsoft Defender for Cloud Appsへのオンボードが必要です。 |
| Microsoft Power Automate（マイクロソフト パワー オートメート） | SaaS アプリケ―ション | 中 | サービスとコネクタのヘッドレス データ移動とオーケストレーションを可能にするワークフロー自動化プラットフォーム。 侵害は、エンタープライズ アプリケーション全体にわたる永続化、気付かれないデータ転送、連鎖を可能にします。 Microsoft Defender for Cloud Appsへのオンボードが必要です。 |
| Microsoft ユニバーサル印刷 | SaaS アプリケ―ション | 低 | サービス固有のプリンターと印刷ジョブのアクセス許可を持つクラウド印刷管理サービス。 通常、侵害はニッチなワークロードに限定され、コア コントロール プレーンと比較して企業全体のセキュリティへの影響は比較的低くなります。 Microsoft Defender for Cloud Appsへのオンボードが必要です。 |

###### AI エージェント

| 分類 | 資産の種類 | 既定の重要度レベル | 説明 |
| --- | --- | --- | --- |
| 経営層主導のAIエージェント | AI エージェント | 中 | このルールは、組織内の上級役員によって作成または所有されている AI エージェントに適用されます。 そのため、これらのエージェントは機密データへのアクセスを許可され、役員に代わって行動することができます。 侵害により、執行機関の下で未承認のアクションが実行され、役員の ID が直接侵害されることなく、機密性の高いエグゼクティブ レベルのデータが公開される可能性があります。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/prerequisites"} -->
## Microsoft セキュリティ露出管理の前提条件とサポート - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites
- Summary: Microsoft セキュリティ露出管理の前提条件を確認します。

この記事では、統合Microsoft Defender ポータルで Microsoft Security Exposure Management を使用するための要件と前提条件について説明します。

### ポータルへのアクセスとセットアップ

Microsoft セキュリティ露出管理は、security.microsoft.com のMicrosoft Defender XDR [ポータルに統合](https://security.microsoft.com)されています。 個別のインストールは必要ありません。すべての露出管理機能には、統合ポータルの **[露出管理** ] セクションからアクセスできます。

#### ライセンスの要件

Microsoft セキュリティ露出管理機能は、次のライセンス プランで利用できます。

- Microsoft 365 E5
- 特定のアドオンを使用したMicrosoft 365 E3
- Microsoft Defender スイート ライセンス
- 統合とライセンスに関するドキュメントで指定されているその他の適格なライセンス

#### 環境要件

ダッシュボードから完全な値を取得するには、次の製品を有効にする必要があります。

- CSPM (クラウド セキュリティ体制管理) 機能が有効になっている**Defender for Cloud**。
- **Microsoft Defender 脆弱性の管理 (MDVM)** - スタンドアロンまたはエンドポイント P2 のDefenderの一部として。

#### 外部データ コネクタ (プレビュー)

外部データ コネクタは現在、個別の従量課金ベースの価格でパブリック プレビュー段階にあります。 プレビュー フェーズでは、データ コネクタの使用は無料です。 一般公開されると、接続されたセキュリティ ツールから取得された資産の数に基づいて、Microsoft 以外のデータ コネクタごとに従量課金ベースのコストが発生します。

#### リージョンとテナントの要件

Microsoft Security露出管理はパブリック クラウドでのみ使用できます。 国内/ソブリン クラウド (US Gov、China Gov、またはその他のソブリン クラウド) では使用できません。

すべてのデータは、Microsoft Defender XDR ポータル インフラストラクチャ内で処理されます。 テナントが Defender ポータル アクセスの標準要件を満たしていることを確認します。

### アクセス許可

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### Microsoft Defender統合ロールベースのアクセス制御 (RBAC) を使用してアクセス許可を管理する

[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) を使用すると、Exposure Management に対する特定のアクセス許可を持つカスタム ロールを作成できます。 これらのアクセス許可は、Defender 統合 RBAC アクセス許可モデルの **[セキュリティ体制** ] カテゴリの下にあり、次の名前が付けられます。

- **エクスポージャー管理（読み取り）**（読み取り専用アクセス用）
- **露出管理エクスペリエンスを管理するためのアクセス権を付与する露出管理 (管理)**

露出管理でより機密性の高いアクションを行う場合、ユーザーには[**承認と**設定] カテゴリの下にある**コア セキュリティ設定 (管理)** アクセス許可が必要です。

Exposure Management のデータとアクションにアクセスするには、ここに記載されているいずれかのアクセス許可を持つ Defender 統合 RBAC のカスタム ロールを**、Microsoft セキュリティ露出管理** データ ソースに割り当てる必要があります。

Microsoft Defender統合 RBAC を使用してセキュリティ スコアのアクセス許可を管理する方法の詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)」を参照してください。 使用可能なアクセス許可とその説明の完全な一覧については、「[Microsoft Defender統合 RBAC のアクセス許可](https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details)」を参照してください。

次の表は、各アクセス許可でユーザーがアクセスまたは実行できる内容を示しています。

| 権限名 | アクション |
| --- | --- |
| **露出管理 (読み取り)** | すべての露出管理エクスペリエンスへのアクセスと、使用可能なすべてのデータへの読み取りアクセス |
| **露出管理 (管理)** | 読み取りアクセスに加えて、ユーザーがすべての Defender for Endpoint [デバイス グループ](https://learn.microsoft.com/ja-jp/microsoft-365/security//defender-endpoint/machine-groups)にアクセスできる限り、ユーザーはイニシアチブ ターゲット スコアを設定し、メトリック値を編集できます。 |
| **コア セキュリティ設定 (管理)** | External Attack Surface Management イニシアチブのベンダーを接続または変更する |

完全なMicrosoft セキュリティ露出管理アクセスの場合、ユーザー ロールはすべての Defender for Endpoint [デバイス グループ](https://learn.microsoft.com/ja-jp/microsoft-365/security//defender-endpoint/machine-groups)にアクセスする必要があります。 organizationのデバイス グループの一部へのアクセスが制限されているユーザーは、次のことができます。

- グローバル露出分析情報データにアクセスします。
- 影響を受ける資産を、そのスコープ内でのみメトリック、推奨事項、イベント、イニシアチブの履歴で表示します。
- スコープ内にある攻撃パス内のデバイスを表示します。
- アクセス権を持つデバイス グループのセキュリティ露出管理攻撃面マップと高度なハンティング スキーマ (ExposureGraphNodes と ExposureGraphEdges) にアクセスします。

注:

 の &gt; への管理アクセス許可を持つアクセスには、ユーザーがすべての Defender for Endpoint デバイス グループにアクセスできることが必要です。

### Microsoft Entra ID ロールによるアクセス

Microsoft Defender統合 RBAC アクセス許可を使用してアクセスを管理する代わりに、Microsoft セキュリティ露出管理データとアクションへのアクセスも[Microsoft Entra IDロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/custom-overview)で可能です。 セキュリティ露出管理 ワークスペースを作成するには、少なくとも 1 つのグローバル 管理またはセキュリティ 管理を持つテナントが必要です。

フル アクセスの場合、ユーザーには次のいずれかのMicrosoft Entra IDロールが必要です。

- **グローバル 管理** (読み取りおよび書き込みアクセス許可)
- **セキュリティ 管理** (読み取りおよび書き込みアクセス許可)
- **セキュリティ オペレーター** (読み取りアクセス許可と制限付き書き込みアクセス許可)
- **グローバル リーダー** (読み取りアクセス許可)
- **セキュリティ リーダー**（読み取り権限）
- **サービス サポート** 管理者 (読み取りアクセス許可)
- **ユーザー管理者** (読み取りアクセス許可)
- **ヘルプデスク管理者** (読み取りアクセス許可)
- **Exchange 管理者** (読み取りおよび書き込みアクセス許可)
- **SharePoint 管理者** (読み取りと書き込みのアクセス許可)

アクセス許可レベルは、表にまとめられています。

| アクション | グローバル管理者 | グローバルリーダー | セキュリティ管理者 | セキュリティ オペレーター | セキュリティ リーダー |
| --- | --- | --- | --- | --- | --- |
| **他のユーザーにアクセス許可を付与する** | ✔ | - | - | - | - |
| **組織を Microsoft Defender 外部攻撃面管理 (EASM) プログラムに導入する** | ✔ | ✔ | ✔ | ✔ | ✔ |
| **イニシアティブをお気に入りとしてマークする** | ✔ | ✔ | ✔ | ✔ | ✔ |
| **イニシアチブの目標スコアを設定する** | ✔ | - | ✔ | - | - |
| **一般的なイニシアチブを表示する** | ✔ | ✔ | ✔ | ✔ | ✔ |
| **メトリック/推奨事項を共有する** | ✔ | ✔ | ✔ | ✔ | ✔ |
| **メトリックの重みを編集する** | ✔ | - | ✔ | - | - |
| **指標をエクスポート (PDF)** | ✔ | ✔ | ✔ | ✔ | ✔ |
| **メトリックスの表示** | ✔ | ✔ | ✔ | ✔ | ✔ |
| **資産のエクスポート (メトリック/推奨事項)** | ✔ | ✔ | ✔ | ✔ | ✔ |
| **推奨事項を管理する** | ✔ | - | ✔ | - | - |
| **レコメンデーションを表示する** | ✔ | ✔ | ✔ | ✔ | ✔ |
| **イベントのエクスポート** | ✔ | ✔ | ✔ | ✔ | ✔ |
| **重要度レベルを変更する** | ✔ | - | ✔ | ✔ | - |
| **重要な資産ルールを設定する** | ✔ | - | ✔ | - | - |
| **重要度ルールを作成する** | ✔ | - | ✔ | - | - |
| **重要度ルールのオン/オフを切り替える** | ✔ | - | ✔ | ✔ | - |
| **露出グラフ データに対してクエリを実行する** | ✔ | ✔ | ✔ | ✔ | ✔ |
| **データ コネクタを構成する** | ✔ |  | ✔ | ✔ |  |
| **データ コネクタを表示する** | ✔ | ✔ | ✔ | ✔ | ✔ |

### ブラウザー要件

Microsoft Defender ポータルで、Microsoft Edge、インターネット エクスプローラー 11、または HTML 5 準拠の Web ブラウザーを使用して、セキュリティ露出管理にアクセスできます。

### 重要な資産分類

- 開始する前に、セキュリティ露出管理での[重要な資産管理](https://learn.microsoft.com/ja-jp/security-exposure-management/critical-asset-management)について説明します。
- 重要な資産を操作するために[必要なアクセス許可を確認](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites#permissions)します。
- 重要な資産を分類する場合、Defender for Endpoint センサー以降のバージョン 10.3740.XXXX を実行しているデバイスをサポートします。 Defender for Endpoint [の \[新機能\] ページ](https://learn.microsoft.com/ja-jp/defender-endpoint/windows-whatsnew)に記載されているように、より新しいセンサー バージョンを実行することをお勧めします。

    デバイスが実行されているセンサー バージョンを次のようにチェックできます。

    - 特定のデバイスで、C:\Program Files\Windows Defender 高度な脅威保護 の MsSense.exe ファイルを参照します。 ファイルを右クリックし、[**プロパティ**] を選択します。 [**詳細**] タブで、ファイルのバージョンをチェックします。
    - 複数のデバイスの場合、[次のように、高度なハンティング Kusto クエリ](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-query-language)を実行してデバイス センサーのバージョンをチェックする方が簡単です。

        `DeviceInfo | project DeviceName, ClientVersion`

### データの鮮度、保持、および関連する機能

現在、サポートされているデータをファースト パーティの Microsoft 製品から取り込んで処理し、エンタープライズ露出グラフ内で利用できるようにし、ソース製品での生産から 72 時間以内にグラフ データに基づいて構築された適用可能なMicrosoft セキュリティ露出管理 エクスペリエンスを提供しています。

Microsoft 製品データは、エンタープライズ露出グラフやMicrosoft セキュリティ露出管理で 14 日以内に保持されます。 Microsoft 製品から受け取った最新のデータスナップショットのみが保持されます。履歴データは保存されません。

一部のエンタープライズ 露出グラフやMicrosoft セキュリティ露出管理 エクスペリエンス データは、Advanced Hunting を使用してクエリを実行するために使用でき、高度なハンティング サービスの制限の対象となります。

当社は、以下を含むこれらのパラメーターの一部またはすべてを将来変更する権利を留保します。

- データ インジェストの頻度と鮮度: 一部またはすべての Microsoft データ ソースについて、現在の 72 時間の待機時間を増やす (データ インジェストの頻度を減らす) 場合があります。
- データ保持期間: 現在の 14 日間のデータ保持期間が短縮される場合があります。
- サービスの機能: エンタープライズ露出グラフやMicrosoft セキュリティ露出管理 データに基づいて構築されたサービスの特定の機能、機能、または機能を変更、制限、または中止する場合があります。
- データ クエリの制限: エンタープライズ露出グラフまたはMicrosoft セキュリティ露出管理 データに対して実行できるデータ クエリの数、頻度、または種類に制限が課される場合があります。

当社は、本サービスに対する重大な変更を事前に通知するよう、合理的な努力をします。 ただし、お客様は、そのような通知を監視する責任を単独で負うことに同意するものとします。

### サポートの入手

サポートを受けるには、Microsoft セキュリティ ツール バーの [ヘルプ疑問符] アイコンを選択します。

[Image: ポータル ヘッダー バーのMicrosoft Defender セキュリティ ポータルの [ヘルプ] ボタンのスクリーンショット。]

[Microsoft Tech コミュニティ](https://techcommunity.microsoft.com/)と連携することもできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/qualys-data-connector"} -->
## Microsoft Security Exposure Management の Qualys データ コネクタ - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/qualys-data-connector
- Summary: Microsoft セキュリティ露出管理の Qualys データ コネクタの方法について説明します。

Microsoft Security Exposure Management のデータ コネクタは現在プレビュー段階です。 一般提供時の価格など、詳細については、[データ コネクタの概要](https://learn.microsoft.com/ja-jp/security-exposure-management/overview-data-connectors)を参照してください。

Important

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載されている情報に関して、明示または黙示を問わず、一切の保証を行いません。

Qualys と統合するには、 **管理者** ロールを持つ Qualys ユーザーまたは完全なスコープを持つ **閲覧者** ロールの基本的な資格情報を提供する必要があります。

### Qualys の構成

1. Qualys 統合を設定するには、Qualys インスタンスのAPI\_URL ("qualysapi.qg1.apps.qualys.co.uk" など) が必要です。 [こちらで](https://www.qualys.com/platform-identification/)確認できます。
    1. 見つからない場合:
        1. Qualys アカウントにサインインします。
        2. **ヘルプ** → **バージョン情報** に移動します。
        3. [ **セキュリティ オペレーション センター** (SOC)] に必要な情報が表示されます。
2. コネクタからデータを正常に取得するには、少なくとも **読み取り資産**アクセス許可を持つユーザーの資格情報が必要です。 Read Asset ロールのユーザーを作成するには:
    1. Qualys にサインインします。
    2. [ **管理** ] 領域に移動します。
    3. **[ロール管理**] セクションに移動します。
    4. [新しいロール] を選択します。
    5. "アセットの読み取り" など、ロール名を指定します。
    6. ロールのアクセス許可については、API Access をチェックします。
    7. [ **モジュール** ] ドロップダウンから、[アセット ビュー] を選択します。
    8. アクセス許可を制限するには、選択した **[アセット ビュー**] モジュール内の **[変更**] オプションを選択します。
    9. [**資産管理のアクセス許可**] で、少なくとも **[資産の読み取り**] を有効にしてください。
3. 新しく作成したロールを、露出管理 Qualys コネクタで認証するユーザーに追加します。
    1. [ **管理** ] の [ **ユーザー** **管理**] に移動します。
    2. 露出管理 Qualys コネクタでオンボードしたユーザーを選択し、[編集] を選択 **します**。
    3. [ **ロールとスコープ]** で、前のセクションで作成した読み取り資産ロールをユーザー割り当てロールに追加します。
    4. [スコープ **の編集]** で、[ **すべてのオブジェクトへのユーザー ビュー アクセスを許可** する] を選択して、このユーザーの完全なスコープを許可します。
    5. ユーザーに **Read Asset** ロール割り当てを保存します。

### 露出管理で Qualys 接続を確立する

露出管理で Qualys との接続を確立するには、次の手順に従います。

1. [露出管理] ナビゲーションから [\[データ コネクタ](https://security.microsoft.com/exposure-data-connectors) ] を開き、[Qualys] タイルで [ **接続** ] を選択します。
2. Qualys API URL と認証資格情報を入力し、[ **接続**] を選択します。

### 取得されたデータ

Qualys コネクタは、マシンや仮想マシンを含むコンピューティング デバイス上のデータと、それらの資産上の Qualys からの脆弱性の結果を取得します。 また、これらのデバイスを識別するために、いくつかのネットワーク データも取得します。

| Category | プロパティ |
| --- | --- |
| **資産/デバイス** | - ゲートウェイ アドレス- FQDN- IP アドレス- MAC アドレス- OS 情報- Qualysの重要度データ |
| **脆弱性の発見** | Qualys は、取り込んだ資産に対する CVE の結果を取得します。 |

### Qualys データ コネクタのトラブルシューティング

Qualys コネクタを構成するときに発生する可能性がある一般的な問題と、それらを解決する方法に関する提案を次に示します。

| エラーの種類 | トラブルシューティング アクション |
| --- | --- |
| **エラーコード401** :認証失敗 | 承認エラーは、資格情報が正しくないか、Qualys データにアクセスするための十分なアクセス許可がない可能性があることを示します。 資格情報を確認し、正しく有効であることを確認します。 また、資格情報に必要なアクセス許可が付与されていることを確認してください。 適切なロールとスコープを割り当てる方法の詳細については、「Qualys の構成」セクション を参照してください。 次のコマンドを実行して、ユーザーの資格情報を検証できます。curl -u "user:password" -H "X-Requested-With: Curl" -X "POST"-d "action=list" "`https://qualysapi.qg1.apps.qualys.ca/qps/rest/2.0/search/am/hostasset`" &gt;output.txt |
| **エラーコード409** :権限不足の可能性 | Qualys コネクタは、特定のアクセス許可を必要とする knowledge\_base API を利用します。 詳細については、 [この Qualys API ドキュメント](https://cdn2.qualys.com/docs/qualys-api-vmpc-user-guide.pdf)の「KnowledgeBase」セクションを参照してください。 指定されたユーザーに十分なアクセス許可があることを検証するには、次のコマンドを実行し、成功したことを確認します。curl -u "user:password" -H "X-Requested-With: Curl" -X "POST"-d "action=list""`https://qualysapi.qg1.apps.qualys.ca/api/2.0/fo/knowledge_base/vuln/`" &gt;output.txt 失敗した場合は、Qualys のドキュメントを参照して軽減してください。 |
| **エラーコード403:** アクセス禁止エラー | このエラーは、指定された資格情報に、要求された API を実行するために必要なアクセス許可がないことを示します。 構成セクションの説明に従って適切なアクセス許可で資格情報を更新し、少なくともアセットの読み取りアクセス許可があることを確認します。 |
| **エラーコード 404:** Not found エラー | このエラーは、要求されたエンドポイントに到達できなかったことを示します。 Qualys API エンドポイントが正しいことを確認します。詳細については、「 構成」セクション を参照してください。 |
| **エラーコード429** 『リクエストが多すぎる』 | システムは、構成された外部プロバイダーからデータを定期的にプルします。これは、同時要求の数に制限がある可能性があります。 この制限に達しないように、コネクタの専用ユーザーまたはアカウントを作成することをお勧めします。 |
| '一時切断' または '一時エラー' エラー メッセージ | このエラー メッセージが追加情報なしで表示される場合は、コネクタの構成 (API エンドポイントと資格情報) を確認します。 有効で問題が解決しない場合は、サポートにお問い合わせください。 |
| 取り込まれたデータに自分の資産または Qualys によって報告された脆弱性が表示されない | Qualys コネクタ によって取得 されると予想されるデータの説明については、「取得されたデータ」を参照してください。 まだデータが見つからない場合は、サポートにお問い合わせください。 |
| Exposure Management コネクタが Qualys にアクセスできるようにするには、Qualys で許可 IP アドレスを設定する必要があります | 許可リストに追加する IP のセットを追加する方法については、「 [許可リストの IP アドレス」を](https://learn.microsoft.com/ja-jp/security-exposure-management/configure-data-connectors#allowlist-ip-addresses)参照してください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/query-enterprise-exposure-graph"} -->
## Microsoft セキュリティ露出管理でエンタープライズ 露出グラフを照会する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/query-enterprise-exposure-graph
- Summary: エンタープライズ露出グラフにクエリを実行して、Microsoft セキュリティ露出管理のセキュリティ リスクを理解する方法について説明します。

[Microsoft セキュリティ露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)のエンタープライズ 露出グラフを使用して、Microsoft Defender ポータルの[高度なハンティング](https://security.microsoft.com/v2/advanced-hunting)でエンドポイント、クラウド環境、ハイブリッド インフラストラクチャ全体でエンタープライズ露出の脅威を事前に検出します。 Defender ポータルでの Defender for Cloud の統合により、公開グラフには、Azure、AWS、GCP 環境からのクラウド ノードの種類とエンティティが含まれるようになりました。

次のセクションでは、エンタープライズ露出グラフでクエリを作成するための例、ヒント、ヒントを示します。

### 前提条件

- 攻撃面[の管理についてお読みください](https://learn.microsoft.com/ja-jp/security-exposure-management/cross-workload-attack-surfaces)。
- グラフを操作するために[必要なアクセス許可を確認](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites#permissions)します。

### 高度なハンティング クエリを構築する

- [高度なハンティング クエリを構築するためのベスト プラクティスを確認する](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-best-practices)
- [Kusto Query Language (KQL)](https://learn.microsoft.com/ja-jp/azure/data-explorer/kusto/query/) を使ってみる

### グラフ作成演算子を使用する

Kusto の `make-graph` 演算子は、ノードを読み込み、データをメモリにエッジします。

- Kusto は使用中の列のみを読み込むため、列を明示的に選択する必要はありません。
- ただし、 `NodeProperties` 列にはすべてのノード情報が含まれているため、大きくなります。
- ほとんどのシナリオでは、 `make-graph` 演算子にフィードする前に必要な情報のみを抽出すると便利です。

#### 例

```kusto
let FilteredNodes = ExposureGraphNodes
| extend ContainsSensetiveData = NodeProperties has "containsSensitiveData"
| project Id, ContainsSensetiveData, Label, EntityIds, Categories;
Edges
| make-graph SourceNodeId --> TargetNodeId with FilteredNodes on Id
..
```

### 動的列とスマート インデックス作成を使用する

`NodeProperties` と `Categories` は動的列です。

- Kusto は、これらの列に json のようなコンテンツが含まれていることを認識し、スマート インデックス作成を適用します。
- ただし、すべての Kusto 演算子がインデックスを使用するわけではありません。 たとえば、`set_has_element`、`isempty`、`isnotnull` は、動的列に適用された場合はインデックスを使用せず、`isnotnull(Properties["containsSensitiveData"]` もインデックスを使用しません。
- 代わりに、常にインデックスを使用する `has()` 演算子を使用します。

#### 例

次のクエリでは、`has`演算子によって`data`文字列がチェックされ、`set_has_element`要素が`data`チェックされます。

両方の演算子を使用することは、 `has()` 演算子がカテゴリ `prefix_data`の場合でも true を返すので重要です。

`Categories has('data') and set_has_element(Categories, 'data')`

[文字列の用語](https://learn.microsoft.com/ja-jp/azure/data-explorer/kusto/query/datatypes-string-operators#understanding-string-terms)について詳しくは、こちらをご覧ください。

### エクスポージャークエリの例

次の例は、テナント内のセキュリティ公開データを理解するためのクエリを記述するのに役立ちます。

#### テナント内のすべてのノード ラベルを一覧表示する

次のクエリは、 `ExposureGraphNodes` テーブル内のデータをグループ化し、Kusto の `summarize` 演算子を使用して `NodeLabel`で一覧表示します。

```kusto
ExposureGraphNodes
| summarize by NodeLabel
```

#### テナント内のすべてのエッジ ラベルを一覧表示する

次のクエリでは、 `ExposureGraphEdges` テーブル内のデータをグループ化し、Kusto の `summarize` 演算子を使用してエッジ ラベル (`EdgeLabel`) で一覧表示します。

```kusto
ExposureGraphEdges
| summarize by EdgeLabel
```

#### 指定されたノード ラベルからすべての接続を一覧表示する

次のクエリは、 `ExposureGraphEdges` テーブル内のデータをグループ化し、ソース ノード ラベルが `microsoft.compute/virtualmachines`されている場合、仮想マシンの概要を `EdgeLabel`します。 これは、資産を仮想マシンに接続するエッジをセキュリティ露出グラフにまとめます。 Defender ポータルでの Defender for Cloud の統合により、これには複数の環境からのクラウド リソースが含まれるようになりました。

```kusto
ExposureGraphEdges
| where SourceNodeLabel == "microsoft.compute/virtualmachines"
| summarize by EdgeLabel
```

#### 特定のノード ラベルへのすべての接続を一覧表示する

次のクエリは、仮想マシンを他のセキュリティ露出グラフ資産に接続するエッジをまとめたものです。 `ExposureGraphEdges` テーブル内のデータをグループ化し、ターゲット ノード ラベルが`microsoft.compute/virtualmachines`されている場合は、Kusto の `summarize` 演算子を使用してターゲット ノード ラベルを`EdgeLabel`で一覧表示します。

```kusto
ExposureGraphEdges
| where TargetNodeLabel == "microsoft.compute/virtualmachines"
| summarize by EdgeLabel
```

#### 特定のノード ラベルのプロパティを一覧表示する

次のクエリは、仮想マシン ノード ラベルのプロパティを一覧表示します。 `ExposureGraphNodes` テーブル内のデータをグループ化し、ノード ラベル "microsoft.compute/virtualmachines" の結果のみを表示するようにフィルター処理します。 `project-keep`演算子を使用すると、クエリは`NodeProperties`列を保持します。 返されるデータは 1 行に制限されます。 Defender ポータルでの Defender for Cloud の統合により、NodeProperties にクラウド固有の追加の属性とリレーションシップが含まれるようになりました。

```kusto
ExposureGraphNodes
| where NodeLabel == "microsoft.compute/virtualmachines"
| project-keep NodeProperties
| take 1
```

#### 例: 複数の環境にわたってクラウド リソースにクエリを実行する

次のクエリは、Defender ポータルで Defender for Cloud の統合で使用できるようになったさまざまな環境のクラウド リソースに対してクエリを実行する方法を示しています。

```kusto
ExposureGraphNodes
| where NodeLabel contains "microsoft.compute" or NodeLabel contains "aws." or NodeLabel contains "gcp."
| summarize count() by NodeLabel
| order by count_ desc
```

### 露出グラフにクエリを実行する

露出グラフを照会するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com/)で、[**ハンティング] &gt; [高度なハンティング**] を選択します。
2. [クエリ] 領域にクエリを入力します。 クエリの作成に役立つグラフ スキーマ、関数、演算子テーブル、または次の例を使用します。
3. **[クエリの実行]** を選択します。

### グラフ指向のクエリの例

次のグラフ指向のクエリの例を使用して、より適切なセキュリティ エクスポージャー クエリを作成してください。 この例では、リスクを明らかにできるエンティティ間のリレーションシップを公開するパターンを検索します。 コンテキストとインシデント/アラートシグナルを関連付ける方法について説明します。

#### エッジを持つすべてのノード ラベルを特定のノード ラベルに一覧表示する

次のクエリは、仮想マシン ノード ラベルへのコネクタを持つすべての受信ノード ラベルの一覧になります。 グラフ構造を構築するには、`SourceNodeId` テーブル内の`ExposureGraphEdges`列データを、`TargetNodeId` 演算子を使用して`ExposureGraphNodes` テーブルの`make-graph`列にマッピングすることで、グラフ構造を構築します。

次に、`graph-match` 演算子を使用して、ターゲット ノード `TargetNode` と `NodeLabel` が `microsoft.compute/virtualmachines` に一致するグラフ パターンを作成します。 `project`演算子は、`IncomingNodeLabels`のみを保持するために使用されます。 `IncomingNodeLabels`によって結果が一覧表示されます。

```kusto
ExposureGraphEdges
| make-graph SourceNodeId --> TargetNodeId with ExposureGraphNodes
on NodeId
| graph-match (SourceNode)-[edges]->(TargetNode)
       where TargetNode.NodeLabel == "microsoft.compute/virtualmachines"
       project IncomingNodeLabels = SourceNode.NodeLabel 
| summarize by IncomingNodeLabels
```

#### 特定のノードラベルに隣接するすべてのノードラベルを一覧表示する

次のクエリは、仮想マシン ノード ラベルへのコネクタを持つすべての発信ノード ラベルの一覧になります。

- `SourceNodeId` 演算子を使用して、`ExposureGraphEdges` テーブルのデータを `TargetNodeId` 列から `ExposureGraphNodes` テーブルの `make-graph` 列にマッピングし、グラフ構造を構築します。
- 次に、`graph-match` 演算子を使用して、`SourceNode` と `NodeLabel` が `microsoft.compute/virtualmachines` に一致するグラフ パターンを照合します。
- `project`演算子は、`OutgoingNodeLabels`のみを保持するために使用されます。 `OutgoingNodeLabels`によって結果が一覧表示されます。

```kusto
ExposureGraphEdges
| make-graph SourceNodeId --> TargetNodeId with ExposureGraphNodes
on NodeId
| graph-match (SourceNode)-[edges]->(TargetNode)
       where SourceNode.NodeLabel == "microsoft.compute/virtualmachines"
       project OutgoingNodeLabels = SourceNode.NodeLabel 
| summarize by OutgoingNodeLabels
```

#### RCE の脆弱性を使用してインターネットに公開されている VM を検出する

次のクエリを使用すると、クラウド環境全体で、インターネットおよびリモート コード実行 (RCE) の脆弱性に公開されている仮想マシンを検出できます。

- `ExposureGraphNodes` スキーマ テーブルを使用します。
- `NodeProperties``exposedToInternet`と`vulnerableToRCE`の両方が true の場合、カテゴリ (`Categories`) が仮想マシン (`virtual_machine`) であることを確認します。
- Defender ポータルでの Defender for Cloud の統合により、Azure、AWS、GCP 環境の VM が含まれるようになりました。

```kusto
ExposureGraphNodes
| where isnotnull(NodeProperties.rawData.exposedToInternet)
| where isnotnull(NodeProperties.rawData.vulnerableToRCE)
| where Categories has "virtual_machine" and set_has_element(Categories, "virtual_machine")
```

#### 例: クラウドとオンプレミスの資産の間のハイブリッド攻撃パスを検索する

次のクエリは、Defender ポータルで Defender for Cloud の統合を使用して、潜在的なハイブリッド攻撃パスを識別する方法を示しています。

```kusto
let CloudAssets = ExposureGraphNodes
| where Categories has "virtual_machine" and (NodeLabel contains "microsoft.compute" or NodeLabel contains "aws." or NodeLabel contains "gcp.");
let OnPremAssets = ExposureGraphNodes
| where Categories has "device" and not(NodeLabel contains "microsoft.compute" or NodeLabel contains "aws." or NodeLabel contains "gcp.");
ExposureGraphEdges
| make-graph SourceNodeId --> TargetNodeId with ExposureGraphNodes on NodeId
| graph-match (CloudVM)-[edge1]->(Identity)-[edge2]->(OnPremDevice)
       where set_has_element(CloudVM.Categories, "virtual_machine") and 
             (CloudVM.NodeLabel contains "microsoft.compute" or CloudVM.NodeLabel contains "aws." or CloudVM.NodeLabel contains "gcp.") and
             set_has_element(Identity.Categories, "identity") and
             set_has_element(OnPremDevice.Categories, "device") and
             not(OnPremDevice.NodeLabel contains "microsoft.compute" or OnPremDevice.NodeLabel contains "aws." or OnPremDevice.NodeLabel contains "gcp.")
       project CloudVMName=CloudVM.NodeName, IdentityName=Identity.NodeName, OnPremDeviceName=OnPremDevice.NodeName
```

#### 特権エスカレーションの脆弱性を持つインターネットに接続するデバイスを検出する

次のクエリでは、特権エスカレーションの脆弱性にさらされているインターネットに接続しているデバイスを検索します。これにより、システム内のより高いレベルの特権へのアクセスが許可される可能性があります。

- `ExposureGraphNodes` スキーマ テーブルを使用します。
- `NodeProperties`がインターネットに接続 (`IsInternetFacing`) と`VulnerableToPrivilegeEscalation`の両方である場合、クエリは、`Categories`内の項目が実際にデバイス (`device`) であることを確認します。

```kusto
ExposureGraphNodes
| where isnotnull(NodeProperties.rawData.IsInternetFacing)
| where isnotnull(NodeProperties.rawData.VulnerableToPrivilegeEscalation)
| where set_has_element(Categories, "device")
```

#### 複数の重要なデバイスにログインしたすべてのユーザーを表示する

このクエリにより、複数の重要なデバイスにログインしたユーザーの一覧と、ログインしているデバイスの数が表示されます。

- 重要度レベルが 4 を超えるデバイス、または `IdentitiesAndCriticalDevices` によってフィルター処理された `ExposureGraphNodes` データを使用して、`identity` テーブルを作成します。
- 次に、`make-graph`が`EdgeLabel`される`Can Authenticate As`演算子を使用してグラフ構造を作成します。
- `graph-match` 演算子を使用して、`device`が`identity`と一致するインスタンスを照合します。
- 次に、 `project` 演算子を使用して、ID とデバイス ID を保持します。
- `mv-apply`オペレーターは、デバイス ID と ID ID を種類別にフィルター処理します。 これらを要約し、ヘッダー、 `Number Of devices user is logged-in to`、 `User Id`を含むテーブルに結果を表示します。

```kusto
let IdentitiesAndCriticalDevices = ExposureGraphNodes
| where
 // Critical Device
 (set_has_element(Categories, "device") and isnotnull(NodeProperties.rawData.criticalityLevel) and NodeProperties.rawData.criticalityLevel.criticalityLevel > 4)
 // or identity
 or set_has_element(Categories, "identity");
ExposureGraphEdges
| where EdgeLabel == "Can Authenticate As"
| make-graph SourceNodeId --> TargetNodeId with IdentitiesAndCriticalDevices on NodeId
| graph-match (Device)-[canConnectAs]->(Identity)
       where set_has_element(Identity.Categories, "identity") and set_has_element(Device.Categories, "device")
       project IdentityIds=Identity.EntityIds, DeviceIds=Device.EntityIds
| mv-apply DeviceIds on (
    where DeviceIds.type == "DeviceInventoryId")
| mv-apply IdentityIds on (
    where IdentityIds.type == "SecurityIdentifier")
| summarize NumberOfDevicesUserLoggedinTo=count() by tostring(IdentityIds.id)
| where NumberOfDevicesUserLoggedinTo > 1
| project ["Number Of devices user is logged-in to"]=NumberOfDevicesUserLoggedinTo, ["User Id"]=IdentityIds_id
```

#### 重要な脆弱性を持つクライアント デバイスを表示する/価値の高いサーバーにアクセスできるユーザー

次のクエリでは、RCE の脆弱性を持つデバイスとそのデバイス ID、および重大な脆弱性が高いデバイスとそのデバイス ID の一覧が表示されます。

- これにより、重要度が 4 未満の RCE 脆弱性を持つデバイス (`IdentitiesAndCriticalDevices`) と、フィルター処理とパターン マッチングを通じて重大な脆弱性を持つデバイスを表示する ID (`device`) を含む`identity` テーブルが作成されます。
- 一覧がフィルター処理され、エッジ ラベルが `Can Authenticate As` され、 `CanRemoteInteractiveLogonTo`されている接続のみが表示されます。

```kusto
let IdentitiesAndCriticalDevices = ExposureGraphNodes // Reduce the number of nodes to match
| where 
 // Critical devices & devices with RCE vulnerabilities
 (set_has_element(Categories, "device") and 
    (
        // Critical devices
        (isnotnull(NodeProperties.rawData.criticalityLevel) and NodeProperties.rawData.criticalityLevel.criticalityLevel < 4)
        or 
        // Devices with RCE vulnerability
        isnotnull(NodeProperties.rawData.vulnerableToRCE)
    )
  )
 or 
 // identity
 set_has_element(Categories, "identity");
ExposureGraphEdges
| where EdgeLabel in~ ("Can Authenticate As", "CanRemoteInteractiveLogonTo") // Reduce the number of edges to match
| make-graph SourceNodeId --> TargetNodeId with IdentitiesAndCriticalDevices on NodeId
| graph-match (DeviceWithRCE)-[CanConnectAs]->(Identity)-[CanRemoteLogin]->(CriticalDevice)
       where 
             CanConnectAs.EdgeLabel =~ "Can Authenticate As" and
             CanRemoteLogin.EdgeLabel =~ "CanRemoteInteractiveLogonTo" and
             set_has_element(Identity.Categories, "identity") and 
             set_has_element(DeviceWithRCE.Categories, "device") and isnotnull(DeviceWithRCE.NodeProperties.rawData.vulnerableToRCE) and
             set_has_element(CriticalDevice.Categories, "device") and isnotnull(CriticalDevice.NodeProperties.rawData.criticalityLevel)
       project DeviceWithRCEIds=DeviceWithRCE.EntityIds, DeviceWithRCEName=DeviceWithRCE.NodeName, CriticalDeviceIds=CriticalDevice.EntityIds, CriticalDeviceName=CriticalDevice.NodeName
```

#### 特定のノード ID から特定のラベルを持つノードへのすべてのパスを指定する

このクエリは、特定の IP ノードから始まり、最大 3 つのアセットを経由して、仮想マシン ノード ラベルへの接続に至るパスを表示します。

- `ExposureGraphNodes`および`ExposureGraphEdges`スキーマ テーブルと`make-graph`演算子と`graph-match`演算子を使用してグラフ構造を作成します。
- `project`演算子を使用すると、IP ID、IP プロパティ、仮想マシン ID、および仮想マシンのプロパティの一覧が表示されます。

```kusto
let IPsAndVMs = ExposureGraphNodes
| where (set_has_element(Categories, "ip_address") or set_has_element(Categories, "virtual_machine"));
ExposureGraphEdges
| make-graph SourceNodeId --> TargetNodeId with IPsAndVMs on NodeId
| graph-match (IP)-[anyEdge*1..3]->(VM)
       where set_has_element(IP.Categories, "ip_address") and set_has_element(VM.Categories, "virtual_machine")
       project IpIds=IP.EntityIds, IpProperties=IP.NodeProperties.rawData, VmIds=VM.EntityIds, VmProperties=VM.NodeProperties.rawData
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/rapid7-data-connector"} -->
## Microsoft Security Exposure Management の Rapid7 データ コネクタ - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/rapid7-data-connector
- Summary: Microsoft セキュリティ露出管理の Rapid7 データ コネクタの方法について説明します。

Microsoft Security Exposure Management のデータコネクタは現在プレビュー中です。 一般提供時の価格を含む詳細は、「 [データコネクタの概要](https://learn.microsoft.com/ja-jp/security-exposure-management/overview-data-connectors)」を参照してください。

Important

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載されている情報に関して、明示または黙示を問わず、一切の保証を行いません。

Rapid7 統合を設定するには、Rapid7 Platform API のエンドポイント ("us.api.insight.rapid7.com" など) が必要です。 コネクタは、エンドポイントと API キーを使用して API キー認証で認証します。

### Rapid7 構成

1. **エンドポイント** - Rapid7 のエンドポイントを見つけてください。 [こちらの](https://docs.rapid7.com/insight/api-overview#endpoint)手順に従ってください
2. **API キー** – この統合には、アセットを取得する権限を持つユーザーのAPIキーが必要です。 API キーを生成するには、[このリンク](https://docs.rapid7.com/insight/managing-platform-api-keys/#api-keys-based-on-your-insight-account-role)の詳細を参照してください。

>
> **注記:***組織キーを使用した接続は、ユーザーキーを使用した接続よりも成功しやすいことが確認されています。接続に成功する可能性を高めるため、組織キーを選択することをお勧めします。*

### 露出管理で Rapid7 接続を確立する

露出管理で Rapid7 との接続を確立するには、次の手順に従います。

1. [露出管理] ナビゲーションから [\[データ コネクタ](https://security.microsoft.com/exposure-data-connectors) ] を開き、[Rapid7] タイルで **[接続** ] を選択します。
2. Rapid7 エンドポイントと API キーの詳細を入力し、[ **接続**] を選択します。

### 取得されたデータ

Exposure Management は、マシンや仮想マシンなど、Rapid7 からコンピューティング デバイス上のデータを取得します。 また、これらのデバイスで Rapid7 によって報告された脆弱性も取得します。

| カテゴリ | プロパティ |
| --- | --- |
| **資産/デバイス、および各識別子ごとのデータ** | - Rapid7 ID- ホスト名-IPアドレス- mac アドレス- OS 情報- Rapid7 リスク スコア-タグ- Rapid7 重大度データ- クラウド プラットフォーム |
| **脆弱性の発見** | Rapid7 は、取り込んだ資産に対する CVE の結果を取得します。 |

### Rapid7 データ コネクタのトラブルシューティング

Rapid7 コネクタを構成するときに発生する可能性がある一般的な問題と、それらを解決する方法に関する提案を次に示します。

| **エラータイプ** | **トラブルシューティング手順** |
| --- | --- |
| "リモート サーバー名を解決できませんでした" というエラー メッセージ | Rapid7 エンドポイントを確認します。 Rapid7 API エンドポイントを決定する方法の詳細については [、こちらを参照してください](https://docs.rapid7.com/insight/api-overview/#endpoint)。 |
| **エラーコード401**:認証失敗 | 承認エラーは、資格情報が正しくないか、Rapid7 データにアクセスするための十分なアクセス許可がない可能性があることを示します。 API キーを確認し、有効であること、およびアカウントがロックされていないことを確認します。 場合によっては、ユーザー キーを生成するよりも、organization キーの使用が正常に機能することがわかりました。 organization キーを使用して接続をテストしてみてください。 次のコマンドを実行して、資格情報をテストできます。`curl -l --request POST --location 'https://\<region\>.api.insight.rapid7.com/vm/v4/integration/assets?size=2&includeSame=true' --header 'X-API-Key:\<key\>' --header 'Content-Type: application/json' –header ‘Accept: application/json’``curl -l --request POST --location 'https://\<region\>.api.insight.rapid7.com/vm/v4/integration/vulnerabilities?size=2’ --header 'X-API-Key:\<key\>' --header 'Content-Type: application/json' –header ‘Accept: application/json’`これらが失敗した場合は、エラー内容を記載して、対処方法については Rapid7 のドキュメントを参照してください。 |
| **エラーコード403:** アクセス禁止エラー | このエラーは、指定された資格情報に、要求された API を実行するために必要なアクセス許可がないことを示します。 Rapid7 データにアクセスするための十分なアクセス許可を持つユーザーで API キーが生成されていることを確認します。 |
| **エラーコード 404:** 見つかりませんでしたエラー | このエラーは、要求されたエンドポイントに到達できなかったことを示します。 Rapid7 エンドポイントが正しいことを確認します。 Rapid7 API エンドポイントを決定する方法の詳細については [、こちらを参照してください](https://docs.rapid7.com/insight/api-overview/#endpoint)。 |
| "一時的な接続の問題" エラー メッセージ | 構成の詳細 (エンドポイント URL と API キー) を確認し、有効であることを確認します。 詳細については、「Rapid7 の 構成」セクション を参照してください。 |
| 取り込んだデータ内に自身のアセットや Rapid7 が報告した脆弱性が表示されない | Rapid7 コネクタ によって取得 される予想されるデータの説明については、「取得されたデータ」を参照してください。 まだデータが見つからない場合は、サポートにお問い合わせください。 |
| Rapid7 許可 IP は、Exposure Management コネクタが Rapid7 にアクセスできるように構成する必要があります | 許可リストに追加する IP のセットを追加する方法については、「 [許可リストの IP アドレス」を](https://learn.microsoft.com/ja-jp/security-exposure-management/configure-data-connectors#allowlist-ip-addresses)参照してください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/review-portal-results"} -->
## Microsoft Defender ポータルでエージェント コード スキャンの結果を確認する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/review-portal-results
- Summary: Microsoft Defender ポータルの Codename MDASH イニシアチブ ダッシュボードを使用して、Microsoft Security Exposure Management でエージェント コード スキャンの結果を表示および分析します。

エージェント コード スキャンの結果は、Microsoft Security Exposure Management (MSEM) を使用してMicrosoft Defender ポータルに表示されます。 Codename MDASH - Agentic コード スキャナー イニシアチブは、スキャンされたすべてのリポジトリの結果を集計し、セキュリティ チームに脆弱性の追跡と修復のための一元的なビューを提供します。

### イニシアティブ ダッシュボードを理解する

イニシアチブ ダッシュボードの移動、メトリックの操作、結果の管理に関する詳細なガイダンスについては、「 [Codename MDASH - Agentic コード スキャナー イニシアチブ](https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-initiative)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/review-terminal-results"} -->
## ターミナルからのエージェント コード スキャンの結果を確認する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/review-terminal-results
- Summary: エージェント コード スキャンが完了した後、Defender CLI によって生成された HTML レポートと SARIF ファイルを解釈します。

スキャンが完了すると、Defender CLI によって、スキャンが開始されたディレクトリに結果ファイルが自動的に生成されます。 2 つの出力形式を使用できます。ヒューマン レビュー用の対話型 HTML レポートと、プログラムによる処理とツール統合のための SARIF ファイルです。

### Prerequisites

- Defender CLI がインストールされ、認証されます。 [Defender CLI のセットアップ](https://learn.microsoft.com/ja-jp/security-exposure-management/defender-cli-authentication)を参照してください。
- AI コード スキャンの結果を表示するには、Microsoft Defender の統合 RBAC における **スキャン結果** アクセス許可が **読み取り** レベルで必要です。 [「セキュリティ体制 - AI コード スキャン](https://learn.microsoft.com/ja-jp/defender-xdr/custom-permissions-details#security-posture--ai-code-scan)」を参照してください。
- 完了した AI スキャン:

    ```bash
    defender scan ai-scan wait <JOB_ID>
    ```

### 結果ファイル

スキャンが完了すると、スキャン ディレクトリに次の 2 つのファイルが作成されます。

| ファイルの種類 | 最適な用途 |
| --- | --- |
| HTML レポート | ヒューマン レビュー - 結果、重大度レベル、影響を受けるコード パス、推奨される修復の視覚的な概要。 |
| SARIF ファイル | プログラムによる処理 — CI/CD 統合、セキュリティ ダッシュボードへのインポート、カスタム レポート ワークフロー。 |

### HTML レポートを確認する

HTML レポートは、スキャンからのすべての結果を人間が判読できる構造化されたビューを提供します。

1. スキャンを開始したディレクトリに移動します。
2. 生成された `.html` ファイルを任意のブラウザーで開きます。

レポートには次のものが含まれます。

- **調査結果概要** — 重大度別（Critical、Important、Moderate、Low）に分類された、発見された脆弱性の総数。
- **重大度の内訳** — 各結果は検証段階における CWE 分類、重大度評価、信頼度スコアを示します。
- **影響を受けるコードパス** — 脆弱性が存在する場所を示すファイルパス、行番号、コードスニペット。
- **推奨される対策** — 各発見に対するAI生成の修正提案。

### SARIF ファイルを確認する

SARIF (静的分析結果交換形式) v2.1.0 ファイルは、業界標準のセキュリティ ツールと互換性のあるマシンで読み取り可能なスキャン結果を提供します。

SARIF 出力を使用して次の処理を行います。

- **CI/CDパイプラインへのインポート** — GitHub Advanced Security、Azure DevOps、その他のSARIF互換ツールと連携して、プルリクエスト注釈で所見情報を表示します。
- **セキュリティダッシュボードに取り込む** — 結果をSIEMまたはセキュリティ態勢管理ツールに取り込む。
- **カスタムレポートを作成する** — 組織固有のレポート作成のために、JSON構造をプログラム的に解析します。
- **修復を追跡** — スキャンのSARIF出力を比較し、修復速度を測定します。

#### SARIF ファイル構造

SARIF 出力は OASIS SARIF v2.1.0 仕様に従います。 主なセクションは次のとおりです。

| セクション | Description |
| --- | --- |
| `runs[].results[]` | ルール ID、重大度、メッセージ テキスト、および場所を含む個々の結果の配列。 |
| `runs[].tool` | スキャン ハーネスのバージョンと構成に関するメタデータ。 |
| `runs[].results[].locations[]` | 各検索の物理的および論理的な場所 (ファイル パス、行、列)。 |
| `runs[].results[].codeFlows[]` | 脆弱性に到達する方法を示すステップ バイ ステップの実行パス (証明ステージから入手できる場合)。 |

### CLI を使用して結果をダウンロードする

完了したスキャンの結果をダウンロードするには:

```bash
# Wait for scan completion and download SARIF results
defender status wait <JOB_ID> -o results.sarif
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/risk-evaluation-changelog"} -->
## リスク評価フレームワークの変更ログ - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/risk-evaluation-changelog
- Summary: Microsoft セキュリティ露出管理のセキュリティ スコアと推奨事項のリスク レベルの計算に影響を与えるリスク評価フレームワークに対する MSEM によって開始された変更を追跡します。

リスク評価フレームワーク (REF) の変更ログには、環境内でのセキュリティ リスクの評価方法に影響を与える MSEM によって開始された変更が文書化されています。 変更には、基になるスコアリング式ではなく、REF の **入力とコンポーネント** (スコープ、重み、カバレッジなど) の更新が反映されます。

次の予期しない変更が発生した場合は、この変更ログを確認してください。

- リスクベースのセキュリティ スコア
- 推奨事項のリスク レベル

### REF 更新プログラムについて

MSEM は、顧客のアクションではなく、REF の変更を開始します。 次のものが含まれる場合があります。

- 新しいセキュリティ シナリオ全体でリスクの可視性を拡大するための**フレームワークに導入された新しい推奨事項**
- 攻撃面のカバレッジを改善し、リスク評価の深さを強化するために**、評価に追加された新しい資産リスク要因**
- 評価の精度を向上させ、相対的なセキュリティへの影響を反映するための**リスク重み付け更新**
- **評価スコープまたはドメイン定義が変更** され、より詳細でコンテキストに対応したリスク評価メトリックが提供されます

注:

これらの変更には、リスク評価の入力とコンポーネントの更新が反映されます。 コア スコアリング式は安定したままです。

### 変更ログ

注:

この変更ログには、一般公開されている変更のみが含まれます。 プライベート プレビュー更新プログラムは、プレビュー通信とアプリ内エクスペリエンスを通じて個別に伝達されます。

| Date | 種類を変更する | 説明 | 詳細情報 |
| --- | --- | --- | --- |
| 2026 年 6 月 30 日 | 新しい推奨事項が追加されました | 200 以上のマルチクラウドの推奨事項が一般公開されました。 | [Defender for Cloud の新機能](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/release-notes#expanded-multicloud-security-coverage-is-now-generally-available) |
| 2026 年 7 月 26 日 | 新しい推奨事項が追加されました | SQL 脆弱性評価に関する 80 以上のDefenderの推奨事項が一般公開されました | [SQL 脆弱性評価のデータベース レベルの推奨事項エクスペリエンス](https://aka.ms/SQLVARecommendations) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/run-ai-code-security-scans"} -->
## 自律型コードスキャンを実行する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/run-ai-code-security-scans
- Summary: Defender CLI を使用して、エージェント コード スキャンの送信、ジョブの状態の確認、結果の表示、ジョブの管理を行う方法について説明します。

Defender CLI を使用して、エージェント コード スキャンの送信、ジョブの状態の監視、結果の表示を行います。

### Prerequisites

開始する前に次の操作を実行してください。

- Defender CLI がインストールされています。 [「Defender CLI を設定する](https://learn.microsoft.com/ja-jp/security-exposure-management/defender-cli)」を参照してください。
- 資格情報を使用して認証を行います。
- リポジトリに移動します。

    ```bash
    cd /path/to/your/repo
    ```

### 最初のスキャンを実行する

スキャンを送信し、1 つのコマンドで結果を待ちます。

```bash
defender scan ai-scan submit .
```

このコマンドは、リポジトリ コードをアーカイブし、分析のためにエージェント コード セキュリティ サービスに送信し、スキャンが完了するまで待機します。

### 非同期ワークフロー

実行時間の長いスキャンの場合は、非同期ワークフローを使用してジョブを送信し、状態を個別に確認します。

```bash
# Step 1: Submit and get a job ID
defender scan ai-scan submit .
# Output: Job submitted: <JOB_ID>

# Step 2: Check job status
defender status ai-scan <JOB_ID>

# Step 3: (Optional) Wait for completion and download results
defender status wait <JOB_ID> -o results.sarif
```

### 重大度のしきい値を設定する

結果を高および重大な結果のみに制限するには:

```bash
defender scan ai-scan submit . --severity high
```

### ポータルで結果を表示する

スキャンが完了すると、Microsoft Defender ポータルによって結果が発行されます。 結果を表示するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)に移動します。
2. **露出管理**&gt;**Initiatives**&gt;**Codename MDASH - Agentic コード スキャナー (プレビュー)** を選択します。

### ジョブを管理する

次のコマンドを使用して、スキャン ジョブの一覧表示と取り消しを行います。

```bash
defender status                         # List all tracked jobs
defender status cancel <JOB_ID>         # Cancel a running job
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/schemas-operators"} -->
## Microsoft セキュリティ露出管理のスキーマと演算子 - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/schemas-operators
- Summary: この記事では、Microsoft Exposure Management のエンタープライズ 露出グラフのスキーマと演算子について説明します。

Microsoft セキュリティ露出管理の[エンタープライズ 露出グラフ スキーマ](https://learn.microsoft.com/ja-jp/security-exposure-management/cross-workload-attack-surfaces#enterprise-exposure-graph-schemas)は、潜在的な脅威がどのように到達し、侵害され、貴重な資産に到達するかを理解するのに役立つ、攻撃対象の情報を提供します。 この記事では、公開グラフのスキーマ テーブルと演算子について説明します。

### スキーマテーブル

露出グラフは、次の表に依存しています。

- *ExposureGraphNodes*
- *ExposureGraphEdges*

#### ExposureGraphNodes

*ExposureGraphNodes* には、組織のエンティティとそのプロパティが含まれています。 これには、デバイス、ID、ユーザー グループ、仮想マシン (VM)、ストレージ、コンテナーなどのクラウド資産などのエンティティが含まれます。 各ノードは、個々のエンティティに対応し、その特性、属性、およびセキュリティ関連の分析情報に関する情報を組織構造内にカプセル化します。

*ExposureGraphNodes* の列名、型、および説明を次に示します。

- `NodeId` (`string`) - 一意のノード識別子。 例: "650d6aa0-10a5-587e-52f4-280bfc014a08"
- `NodeLabel` (`string`) - ノード ラベル。 例："microsoft.compute/virtualmachines"、"elasticloadbalancing.loadbalancer"
- `NodeName` (`string`) - ノードの表示名。 例: "nlb-test" (ネットワーク ロード バランサー名)
- `Categories` (`Dynamic` (json)) - ノードのカテゴリ。 例:

```json
[
  "compute",
  "virtual_machine"
] 
```

- `NodeProperties` (`Dynamic` (json)) - ノードのプロパティ。リソースに関連する分析情報 (リソースがインターネットに公開されているかどうか、リモート コード実行に対して脆弱かどうかなど) が含まれます。 値は生データ形式 (非構造化) です。 例:

```json
{   
"rawData": {
"osType": "linux",   
"exposed to the internet": 
{     
"routes": [ { … } ]   
}
} 
}
```

- EntityIds (`Dynamic` (json)) - 既知のすべてのノード識別子。 例:

```json
{ 
"AzureResourceId": "A1",  
"MdeMachineId": "M1", 
}
```

#### ExposureGraphEdges

*ExposureGraphEdges* スキーマは、補完する *ExposureGraphNodes* スキーマと共に、グラフ内のエンティティと資産間のリレーションシップを可視化します。 多くのハンティング シナリオでは、エンティティリレーションシップと攻撃パスの探索が必要です。 たとえば、特定の重大な脆弱性にさらされているデバイスを検索するときに、エンティティ間の関係を把握すると、重要な組織資産が検出される可能性があります。

*ExposureGraphEdges* 列名、ラベル、および説明を次に示します。

- `EdgeId` (`string`) - リレーションシップ/エッジの一意の識別子。
- `EdgeLabel` (`string`) - エッジ ラベル。 例: "影響を与える"、"トラフィックを～にルーティングする"、"実行中である"、"含む"。グラフにクエリを実行すると、エッジ ラベルの一覧を表示できます。 詳細については、「 [テナント内のすべてのエッジ ラベルを一覧表示](https://learn.microsoft.com/ja-jp/security-exposure-management/query-enterprise-exposure-graph#list-all-edge-labels-in-your-tenant)する」を参照してください。
- `SourceNodeId` (`string`) - エッジのソースのノード ID。 例: "12346aa0-10a5-587e-52f4-280bfc014a08"
- `SourceNodeName` (`string`) - ソース ノードの表示名。 例: "mdvmaas-win-123"
- `SourceNodeLabel` (`string`) - ソース ノード ラベル。 例: "microsoft.compute/virtualmachines"
- `SourceNodeCategories` (`Dynamic` (json)) - ソース ノードのカテゴリリスト。
- `TargetNodeId` (`string`) - エッジのターゲットのノード ID。 例: "45676aa0-10a5-587e-52f4-280bfc014a08"
- `TargetNodeName` (`string`) - ターゲット ノードの表示名。 例: gke-test-cluster-1
- `TargetNodeLabel` (`string`) - ターゲット ノード ラベル。 例: "compute.instances"
- `TargetNodeCategories` (`Dynamic` (json)) - ターゲット ノードのカテゴリ リスト。
- `EdgeProperties` (`Dynamic` (json)) - ノード間の関係に関連する省略可能なデータ。 例: `EdgeLabel`の`EdgeProperties`を使用して"トラフィックをルーティングする" `networkReachability`では、ポイント A から B へのトラフィック転送に使用されるポートとプロトコル範囲に関する情報を指定します。

```json
{   
 "rawData": {
  "networkReachability": {
    "type": "NetworkReachability",
    "routeRules": [
      {
        "portRanges": [
          "8083"
        ],
        "protocolRanges": [
          "6"
        ]
      },
      {
        "portRanges": [
          "80"
        ],
        "protocolRanges": [
          "6"
        ]
      },
      {
        "portRanges": [
          "443"
        ],
        "protocolRanges": [
          "6"
        ]
      }
    ]
  }
}
}
```

### Graph Kusto クエリ言語 (KQL) 演算子

Microsoft セキュリティ露出管理は、露出グラフ テーブルと一意の露出グラフ演算子に依存して、グラフ構造に対する操作を有効にします。 グラフは、 `make-graph` 演算子を使用して表形式のデータから構築された後、グラフ演算子を使用してクエリを実行します。

#### グラフ作成演算子

`make-graph operator`は、エッジとノードの表形式の入力からグラフ構造を構築します。 その使用方法と構文の詳細については、 [make-graph 演算子](https://learn.microsoft.com/ja-jp/azure/data-explorer/kusto/query/make-graph-operator)に関するページを参照してください。

#### グラフ照合演算子

`graph-match`演算子は、入力グラフ ソース内のグラフ パターンのすべての出現箇所を検索します。 詳細については、「 [graph-match 演算子](https://learn.microsoft.com/ja-jp/azure/data-explorer/kusto/query/graph-match-operator)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/security-metrics"} -->
## Microsoft Security Exposure Management のセキュリティ メトリックを確認する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/security-metrics
- Summary: Microsoft セキュリティ露出管理でメトリックを調査する方法について説明します。

[Microsoft セキュリティ露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)のセキュリティ イニシアチブ メトリックは、[セキュリティ イニシアチブ](https://learn.microsoft.com/ja-jp/security-exposure-management/exposure-insights-overview)内の資産またはリソースの特定のスコープのセキュリティ公開を測定します。 ほとんどのセキュリティ イニシアチブ (ただし、すべてではない) には、メトリックが関連付けられています。

### 前提条件

- [セキュリティ メトリック](https://learn.microsoft.com/ja-jp/security-exposure-management/exposure-insights-overview#working-with-metrics)について説明します。
- セキュリティ露出管理を操作するために[必要なアクセス許可と前提条件を確認](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites)します。
- プレビューの問題の可能性に注意してください。
    - 影響を受ける資産情報の一部のインスタンス (主にセキュリティ スコアに由来する情報) は、個々のメトリックの [ **影響を受ける資産** ] タブに表示されません。
    - [ **影響を受ける** 資産] タブの資産に関する重要な資産情報の一部は表示されません。
    - 資産の詳細は、オンデマンドで計算されます。
    - クラウド関連のメトリックは、サブスクリプションで Microsoft Defender for Cloud が利用可能であり、Defender Cloud Security Posture Management (CSPM) プランが有効になっている場合にのみ使用できます。
    - 場合によっては、メトリックは関連する推奨事項の範囲よりも具体的です。 この場合、表示される資産の詳細は、関連する推奨事項の資産の詳細と一致しません。
    - ワークロードを削除した場合、ワークロードに関連するメトリックのメトリックの状態と資産の詳細を更新することはできません。

### セキュリティ メトリックを確認する

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、[**露出管理] -&gt; [露出分析情報] -&gt; [メトリック]** を選択して、[[メトリック\]](https://security.microsoft.com/exposure-metrics) ページを開きます。

    [Image: Microsoft セキュリティ公開管理のメトリック ページのスクリーンショット。]
2. 確認するメトリックを選択します。
3. メトリックのプロパティを確認します。

    - **説明**: メトリックの説明。
    - **状態**: メトリックの現在の状態。
    - **進行状況**: メトリックの露出レベルが 0 (高露出) から 100 (露出なし) に向上することを示します。
    - **最新の状態の更新**: メトリックの状態が最後に更新された時刻。
    - **影響を受ける資産**。 総資産のうち影響を受ける資産の数。
    - **重み**: イニシアチブ スコアに対するメトリックの影響度を左右するメトリックの重み。
    - **セキュリティに関する推奨事項**: メトリックに関連付けられている推奨事項。

### メトリックの重みを編集する

ビジネス ニーズに応じてメトリックの重みをカスタマイズできます。

注:

重みを編集するには、**エクスポージャー管理 (管理)** のアクセス許可と、テナント レベルでのすべてのアセットへのアクセス権が必要です。 詳細については、「[アクセス許可](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites#permissions)」を参照してください。

1. メトリックの重みを編集するには、特定のメトリックを選択します。
2. メトリック プロパティのサイド パネルで、[メトリックの編集] を選択し、メトリックの重みを変更して適用します。
3. メトリックによって記述されたリスクを受け入れるには、メトリックの重みを [ **許容されるリスク**] に設定します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/security-recommendations"} -->
## Microsoft セキュリティ露出管理のセキュリティに関する推奨事項を確認する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/security-recommendations
- Summary: Microsoft セキュリティ露出管理のセキュリティに関する推奨事項を確認する方法について説明します。

Microsoft Security Exposure Management の統合された推奨事項エクスペリエンスで、セキュリティに関する推奨事項[を操作します](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)。

### 始める前に

- 始める前に、[統合された推奨事項カタログ](https://learn.microsoft.com/ja-jp/security-exposure-management/exposure-insights-overview#working-with-recommendations) について確認してください。
- セキュリティ露出管理を操作するために[必要なアクセス許可と前提条件を確認](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites)します。

### 統合推奨事項カタログの概要

統合された推奨事項カタログには、Microsoft のすべてのセキュリティに関する推奨事項が 1 つの合理化されたエクスペリエンスにまとめられています。 これにより、次の推奨事項が統合されます。

- Microsoft セキュア スコア
- Microsoft セキュリティ露出管理推奨事項カタログ
- クラウドのMicrosoft Defender (クラウドに関する推奨事項)
- 脆弱性管理のMicrosoft Defender

さまざまな Microsoft セキュリティ製品間で複数の異なるエクスペリエンスを移動することなく、Microsoft のセキュリティに関する推奨事項の完全な幅を調べることができます。

[Image: 統合された推奨事項の概要のスクリーンショット。]

### 推奨事項を確認する

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、[**露出管理] &gt; [推奨事項**] を選択して、統合された[推奨事項ページを](https://security.microsoft.com/exposure-recommendations)開きます。

[Image: 推奨事項のランディング ページのスクリーンショット]

#### 新しい統合レコメンデーション インターフェイスを移動する

特定の推奨事項カテゴリを調べるには、資産の種類別に整理された推奨事項タブを使用します。

- **デバイス** - 構成ミスや脆弱性など、デバイス関連の推奨事項
- **クラウド資産** - マルチクラウド (Azure、AWS、GCP)、ハイブリッド環境、およびリスクベースの優先順位付けを使用したコードの推奨事項。
- **SaaS アプリ** - サービスとしてのソフトウェア アプリケーションの推奨事項
- **ID** - ID 関連のセキュリティに関する推奨事項
- **データ** - データ保護に関する推奨事項

##### 推奨されるをフィルターと並べ替え

セキュリティ作業の優先順位を効果的に設定するために、各カテゴリの推奨事項をフィルター処理して並べ替える方法はいくつかあります。

任意の見出しで推奨事項を並べ替えたり、タスクのニーズに基づいてフィルター処理したりできます。

[ **フィルターの追加]** オプションを使用して高度なフィルター処理を適用し、推奨事項の種類に応じてさまざまな条件で推奨事項を絞り込みます。

##### デバイス

[デバイス] タブには、デバイス関連のセキュリティに関する推奨事項の統合ビューが表示されます。

課題タイプごとに個別のビューがあります:

- **構成の誤り** - 脆弱性管理、Microsoft セキュリティ スコア、およびセキュリティ露出管理からの構成関連のセキュリティの問題が、デバイスのセキュリティ スコアに影響を与えています
- **脆弱性** - パッチを必要とする脆弱性管理のソフトウェアの脆弱性。同じ公開スコアで使い慣れた構造、フィールド、フィルター、優先順位付けロジックを保持する

この分離により、構成ミスと脆弱性は、多くの場合、異なるペルソナによって処理される個別のワークフローを表し、より明確な優先順位付けと所有権を可能にすることを認識しています。

### クラウド資産

このタブには、脆弱性、構成ミス、公開されているシークレットに対処することで、クラウドのセキュリティ体制を向上させるために設計されたセキュリティ アクションの優先順位付けされた一覧が表示されます。 これらの推奨事項は、効果的なリスクによってランク付けされ、セキュリティ チームが最も重要な脅威に最初に焦点を当てるのに役立ちます。

**公開されている資産**、**資産リスク要因**、**環境**、**ワークロード**、**推奨事項の成熟度**などのフィルターとフィルター セットを適用します。

左側のナビゲーション ウィンドウで、すべての推奨事項を表示するか、特定のカテゴリで表示するかを選択できます。

課題タイプごとに個別のビューがあります:

- **構成の誤り**
- **脆弱 性**
- **公開されているシークレット**。

ビューごとに、 **クラウドのセキュリティ スコア**、 **スコア履歴**、 **リスク レベル別の推奨事項** 、およびリスクの計算方法が表示されます。

[Image: [クラウド資産の推奨事項] タブのスクリーンショット]

注:

Defender ポータルで、以前は 1 つの集計項目として表示されていたいくつかの推奨事項が、複数の個別の推奨事項として表示されるようになりました。 この変更は、関連する結果を 1 つの推奨事項の下にグループ化してから、各推奨事項を個別に一覧表示するシフトを反映しています。

- 以前と比較して推奨事項の一覧が長くなる場合があります。 統合された検出結果（脆弱性、露出したシークレット、構成ミスなど）は、親の推奨項目の下にネストされるのではなく、個別に表示されるようになりました。
- 古いグループ化された推奨事項は、今のところ新しい形式と並んで表示されますが、最終的には非推奨になります。
- これらの推奨事項はプレビューとしてマークされます。 このタグは、レコメンデーションが早期状態であり、セキュア スコアにまだ影響しないことを示します。
- セキュリティ スコアは現在、親の推奨事項にのみ適用され、個々のアイテムには適用されません。

Tip

プレビュー タグが付いた形式または推奨事項の両方が表示される場合は、移行中にこれが予想されます。 目標は、明確さを向上させ、顧客が特定の推奨事項に対してより簡単に行動できるようにすることです。

Defender ポータルで Defender for Cloud を統合すると、統合インターフェイスを使用して強化されたクラウドの推奨事項にアクセスすることもできます。

クラウドの推奨事項エクスペリエンスの主な機能強化は次のとおりです。

- **資産ごとのリスク要因**: 情報に基づく意思決定に関する各推奨事項の広範なエクスポージャー コンテキストを評価する
- **リスクベースのスコアリング**: 重大度、資産コンテキスト、および潜在的な影響に基づいて推奨事項を重み付けする新しいスコアリング
- **拡張データ**: 露出管理の追加のフィールドと機能で強化されたAzure推奨事項のコアレコメンデーション データ
- **重大度に基づいて優先順位付け**: 組織にとって最も高いリスクとなる重大な問題により重点を置きます

##### SaaS アプリ、ID、およびデータ タブ

これらのタブには、SaaS アプリケーション、ID セキュリティ、およびデータ保護に固有の推奨事項がそれぞれ用意されています。 各タブでは、推奨事項をフィルター処理して並べ替えて、organizationに最も関連するセキュリティ アクションに焦点を当てることができます。

これらのタブの推奨事項の概要には、次のものが含まれます。

- 独自の Microsoft セキュア スコア
- スコア履歴
- 状態別の推奨事項
- スコア比較

### 推奨事項に対処

1. 推奨事項を修復するには、特定の推奨事項を選択し、[ **修復手順** ] タブを参照します。
2. 修復手順を確認し、[ **管理** ] を選択して、元のワークロードの手順に従います。 統合されたエクスペリエンスにより、適切なサービスが提供されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/servicenow-data-connector"} -->
## Microsoft Security Exposure Management の ServiceNow データ コネクタ - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/servicenow-data-connector
- Summary: Microsoft セキュリティ露出管理のServiceNow データ コネクタの方法について説明します。

Microsoft Security Exposure Management のデータコネクタは現在プレビュー中です。 一般提供時の価格を含む詳細は、「 [データコネクタの概要](https://learn.microsoft.com/ja-jp/security-exposure-management/overview-data-connectors)」を参照してください。

Important

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載されている情報に関して、明示または黙示を問わず、一切の保証を行いません。

ServiceNow CMDB 統合を設定するには、ServiceNow インスタンスのホスト名と有効な資格情報を指定する必要があります。 コネクタでは、読み取り専用アクセスの認証オプションとして、基本認証と OAuth 2.0 の両方がサポートされています。 基本認証では、接続するためにユーザー名とパスワードが必要であり、OAuth 2.0 はクライアント資格情報の付与に基づいています。

注:

ServiceNow コネクタでは、基本認証と OAuth 2.0 (クライアント資格情報の付与) がサポートされています。 Exposure Management のデータ コネクタで使用するために、最小権限の (cmdb\_read) ロールを割り当てた専用ユーザーを作成することをお勧めします。

### 基本認証を使用してServiceNowを構成する

1. ServiceNow インスタンスのホスト名を見つけます。 たとえば、"contoso.service-now.com" です。
2. 新しいServiceNow ユーザーを作成します。
    1. [これらの手順] (https://docs.servicenow.com/en-US/bundle/vancouver-platform-administration/page/administer/users-and-groups/task/t_CreateAUser.html) に従って、新しいユーザーを作成します。
    2. 今後使用するために指定した **ユーザー名 (ユーザー ID) とパスワード** を保持します。
    3. パスワード フィールドがない場合は、フォームを送信してユーザーを作成します。 その後、新しいユーザーを選択すると、[ **パスワードの設定** ] オプションが表示されます。
    4. ユーザーを作成するときに、[**Web サービス アクセスのみ**] ボックスをチェックして、ユーザーがこの統合にのみ専用で使用されるようにします。
3. 作成したユーザー **にcmdb\_read** ロールを割り当てます。 詳細 [な手順](https://docs.servicenow.com/bundle/vancouver-platform-administration/page/administer/users-and-groups/task/t_AssignARoleToAUser.html)を参照してください。

### OAuth 2.0 認証を構成する (クライアント資格情報フロー)

OAuth 2.0 クライアント資格情報を使用して、有効期間の長いパスワードを保存しないようにし、最新の認証標準に合わせます。

#### 前提条件

1. 少なくともcmdb\_read ロールを持つServiceNow ユーザーを作成 (または識別) します。 ServiceNow ユーザーの作成とロールの割り当ての詳細な手順については、「基本認証を使用してServiceNowを構成する」セクションを参照してください。 専用の統合ユーザーをお勧めします。admin は、プラグインをインストールするために必要な場合にのみ一時的に必要です。
2. これらのプラグインがインストールされていることを確認します ([ `sys_plugins.list`] に移動します)。
    - OAuth 2.0 (`com.snc.platform.security.oauth`)
    - REST API プロバイダー (`com.glide.rest`)
    - 認証スコープ (`com.glide.auth.scope`)
    - REST API 認証スコープ プラグイン (`com.glide.rest.auth.scope`)
3. クライアント資格情報の付与を有効にします。
    - `sys_properties.list` に移動します。
    - プロパティ名: `glide.oauth.inbound.client.credential.grant_type.enabled`
    - 値: `true`
    - このプロパティは、クライアント資格情報フローのサポートを切り替えます。

#### OAuth クライアントを作成する (アプリケーション レジストリ)

1. [システム OAuth &gt; アプリケーション レジストリ] に移動します。
2. [選択]: 外部クライアント用の OAuth API エンドポイントを作成します。
3. 必須フィールド (名前など) を入力します。 [リダイレクト URL] と [ログイン URL] は空白のままにします (クライアント資格情報には使用されません)。
4. [パブリック クライアント] がオフになっていることを確認します (機密クライアントである必要があります)。
5. レコードを保存します。
6. [アプリケーション レジストリ] リスト ビューで、ビュー (歯車アイコン) をカスタマイズして、[OAuth アプリケーション ユーザー] 列を追加します。
7. OAuth アプリケーション ユーザーを専用統合ユーザーに設定します (トークンはこのユーザーのロールを前提としています)。
8. レコードを開いてクライアント ID をコピーし、クライアント シークレットを生成または表示します。

#### トークン エンドポイントと許可の詳細

- トークン URL 形式: `https://<your-instance>.service-now.com/oauth_token.do`
- 許可の種類: `client_credentials`
- リダイレクトまたは承認コードは関与しません。
- スコープ: 通常は必要ありません。アクセスは、OAuth アプリケーション ユーザーのロールによって決まります。
- 統合ユーザーに必要なロール: `cmdb_read` (該当する場合は、特定の CI アクセスに必要な追加ロール)。

#### 相違点と基本認証

- 資格情報は簡単にローテーションされます (統合ユーザー パスワードを変更せずにクライアント シークレットを再生成します)。
- 認証の適用範囲は、OAuth アプリケーションユーザーのロールに限定されます。
- レート制限とデータ スコープは変更されません。API の競合を回避するために、専用ユーザーを確保してください。
- 対話型ログインやリダイレクト URL は必要ありません。

#### OAuth のトラブルシューティング

| 問題 | アクション |
| --- | --- |
| 401 権限がありません | クライアント ID/シークレットが正しいことを確認します。OAuth アプリケーション ユーザーが設定されていることを確認します。ロール `cmdb_read` 割り当て済みであることを確認し、プロパティの `glide.oauth.inbound.client.credential.grant_type.enabled = true`を確認します。 |
| 403 許可されていません | ユーザーに必要な CMDB 読み取りロールがありません。 `cmdb_read`を追加します。 |
| 無効なクライアント | クライアント シークレットを再生成します。"外部クライアントの OAuth API エンドポイント" を使用したかどうかを確認します。 |
| トークン エンドポイントの失敗 | プラグインがインストールされていることを確認します。インスタンスのホスト名の正確性を確認します。 |
| CMDB データが空または欠落している | 統合ユーザーがCMDBでCIを直接表示できることを検証します。ロールを確認します。 |

ServiceNow OAuth の背景については、ServiceNowドキュメントを参照してください。

### 露出管理でServiceNow接続を確立する

露出管理でServiceNowとの接続を確立するには、次の手順に従います。

1. [露出管理] ナビゲーションから [\[データ コネクタ](https://security.microsoft.com/exposure-data-connectors)] を開き、[ServiceNow CMDB] タイルで [**接続**] を選択します。
2. 認証方法を選択し、必要な情報を入力します。
    - **基本認証の場合**: ServiceNow インスタンスのホスト名、基本認証の構成で作成したユーザー名とパスワードを入力してください。
    - **OAuth 2.0 の場合**: 「OAuth 2.0」認証オプションを選択し、OAuth 構成で作成したインスタンスのホスト名、クライアント ID、クライアント シークレットを入力します。
3. **[接続]** を選択します。 システムは、選択した方法を使用して認証し、CMDB データを取得します。

[Image: ServiceNow コネクタの接続画面のスクリーンショット]

### 取得されたデータ

Exposure Management は現在、デバイス上のデータ、ビジネス アプリケーションの関連付け、およびビジネスの重要度を取得します。 ネットワーク アダプター情報や OS データなど、デバイスを識別するのに役立つ追加データも取得されます。

次のフィールドは、コネクタを介して取り込まれます。

| **カテゴリ** | **プロパティ** |
| --- | --- |
| **デバイス** | - OS- osVersion- osServicePack- cpuType-カテゴリ- 資産タグ-仮想- serviceNowCriticality- usedFor- networkAdapters (以下の詳細を参照)- lastLoggedOnUser- mostFrequentUser- sysClassName- uPrimaryBusinessApplication (以下の詳細を参照) |
| **ネットワークアダプター** | -名前- sysId- macAddress- ipAddress- ipDefaultGateway |
| **ビジネスアプリケーション** | - sysId- number- uCriticality- ビジネス上の重要度 |

### コネクタのトラブルシューティング

ServiceNow コネクタを構成するときに発生する可能性がある一般的な問題と、それらを解決する方法に関する提案を次に示します。

| **エラータイプ** | **トラブルシューティングのアクション** |
| --- | --- |
| "リモート サーバー名を解決できませんでした" というエラー メッセージ | ServiceNowインスタンスのホスト名を確認します。 ServiceNowへの認証の詳細については、[認証 (servicenow.com) を参照](https://docs.servicenow.com/bundle/vancouver-platform-security/page/integrate/single-sign-on/concept/c_Authentication.html)してください。 |
| **エラー コード 401**: 認証エラー | 承認エラーは、資格情報が正しくないか、ServiceNow データにアクセスするための十分なアクセス許可がない可能性があることを示します。 資格情報を確認し、正しく有効であることを確認します。 また、資格情報に必要なアクセス許可が付与されていることを確認してください。 cmdb\_read ロールが割り当てられていることを確認する方法の詳細については、「基本認証を使用してServiceNowを構成する」セクションを参照してください。 このエラーのもう 1 つの理由は、ServiceNow インスタンスが限られた範囲の IP アドレスからのみ接続を受け入れるように構成されていることです。 この場合は、許可リストに適切な IP セットを追加するためのガイダンスを参照してください。 [許可リストの IP アドレス](https://learn.microsoft.com/ja-jp/security-exposure-management/configure-data-connectors#allowlist-ip-addresses) |
| **エラー コード 403:** アクセス拒否エラー | このエラーは、指定された資格情報に、要求された API を実行するために必要なアクセス許可がないことを示します。 「基本認証を使用してServiceNowを構成する」セクションで説明されているように、適切なアクセス許可で資格情報を更新し、少なくともcmdb\_readロールが割り当てられていることを確認します。 |
| **エラーコード 404:** 見つかりませんエラー | このエラーは、要求されたエンドポイントに到達できなかったことを示します。 ServiceNow インスタンスのホスト名が正しいことを確認します。 |
| **エラーコード429** 『リクエストが多すぎる』 | システムは、構成された外部プロバイダーからデータを定期的にプルします。これは、同時要求の数に制限がある可能性があります。 この制限に達しないように、コネクタの専用ユーザーまたはアカウントを作成することをお勧めします。 |
| 不適切な URL エラー メッセージ | このエラーは、要求されたエンドポイントに到達できなかったことを示します。 ServiceNow インスタンスのホスト名が正しいことを確認します。 |
| '一時切断' または '一時エラー' エラー | このエラー メッセージが追加情報なしで表示される場合は、コネクタの構成 (ホスト名と資格情報) を確認します。 これらは有効であり、問題が単独で解決しない場合は、サポートにお問い合わせください。 |
| 取り込まれたデータ内に、一部の ServiceNow CMDB 構成アイテム（CI）または資産が表示されない | ServiceNow CMDB コネクタによって取得されることが予想されるデータの説明については、「取得されたデータ」を参照してください。 まだデータが見つからない場合は、サポートにお問い合わせください。 |
| SERVICENOW CMDB から取り込まれたデータが表示されない | 接続の状態を確認して、エラーがないことを確認します。 ServiceNow CMDB に、取得するデータに対応する有効なエントリがあることを検証します。 サンプルの [Advanced Hunting クエリ](https://learn.microsoft.com/ja-jp/security-exposure-management/value-data-connectors#advanced-hunting)を実行して、露出グラフ テーブルにServiceNowアセットがあるかどうかをチェックします。 SERVICENOW CMDB データが見つからない場合は、サポートにお問い合わせください。 |
| Exposure Management コネクタが ServiceNow にアクセスできるようにするには、ServiceNow で許可する IP アドレスを構成する必要があります。 | 許可リストに追加する IP のセットを追加する方法については、「[許可リストの IP アドレス」を](https://learn.microsoft.com/ja-jp/security-exposure-management/configure-data-connectors#allowlist-ip-addresses)参照してください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/tenable-data-connector"} -->
## Microsoft Security Exposure Management の Tenable データ コネクタ - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/tenable-data-connector
- Summary: Microsoft セキュリティ露出管理の Tenable データ コネクタの方法について説明します。

Microsoft Security Exposure Management のデータ コネクタは、現在プレビュー版として提供されています。 一般提供時の価格を含む詳細は、「 [データコネクタの概要](https://learn.microsoft.com/ja-jp/security-exposure-management/overview-data-connectors)」を参照してください。

Important

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載されている情報に関して、明示または黙示を問わず、一切の保証を行いません。

Tenable と統合するには、認証に Tenable Vulnerability Management API アクセスと秘密鍵が必要です。 秘密キーを生成するには、Tenable Vulnerability Management に Basic、Scan Operator、Standard、Scan Manager、または Administrator ユーザー ロールが必要です。

### Tenable の構成

Tenable Vulnerability Management の API キーを生成する手順については、 [こちらを参照してください](https://docs.tenable.com/vulnerability-management/Content/Settings/my-account/GenerateAPIKey.htm)。

1. 自分のアカウントの API キーを生成するには、[マイ アカウント] ページにアクセスします。
2. [API キー] タブを選択して、[API キー] セクションを表示します。
3. [生成] を選択し、[生成] ボタンを選択すると既存の **API キー** が置き換えられるという警告が表示された [API キーの生成] ウィンドウが表示されることに注意してください
4. [ **生成] を選択します。** Tenable Vulnerability Management では、新しいアクセス キーとシークレット キーが生成され、ページの **[カスタム API キー** ] セクションに新しいキーが表示されます。
5. 新しいアクセスキーと秘密鍵を安全な場所にコピーします。

注意

[API キー] タブを閉じる前に、必ずアクセス キーとシークレット キーをコピーしてください。このタブを閉じると、Tenable Vulnerability Management からキーを取得することはできません。

 6. 管理者アカウントを持っている場合は、任意のユーザー アカウントの API キーを生成できます。

#### 詳細情報

Tenable API 承認モデルを理解するには、「[Authorization (tenable.com)」](https://developer.tenable.com/docs/authorization)を参照してください。

### Exposure Management で Tenable 接続を設定する

露出管理で Tenable との接続を確立するには、次の手順に従います。

1. [露出管理] ナビゲーションから [\[データ コネクタ](https://security.microsoft.com/exposure-data-connectors) ] を開き、[Tenable] タイルで [ **接続** ] を選択します。
2. Tenable Access キーとシークレット キーの詳細を入力し、[ **接続**] を選択します。

### 取得されたデータ

Exposure Management は、コンピューターや仮想マシンなど、Tenable からコンピューティング デバイス上のデータを取得します。 また、これらのデバイスを識別するために、いくつかのネットワーク データも取得します。

また、露出管理は、これらの資産の Tenable から脆弱性の結果を取得します。

Tenable に対して取得される脆弱性データは、CVEs にのみ適用され、他の種類の脆弱性や構成ミスには適用されません。 Tenable には、他の CVE 以外の構成も含まれる脆弱性の総数が表示されるため、これらのカウントは、露出管理に取り込まれた脆弱性の数には適用されません。

| カテゴリ | プロパティ |
| --- | --- |
| **資産/デバイス** | - biosUuid- Net Bios 名- オペレーティング システム- クラウド プロバイダー ID (Azure VM ID など)- システムの種類- Tenable の重要度- ネットワーク インターフェイス (以下を参照) |
| **ネットワークインターフェース** | - IP 情報- Mac アドレス- FQDN |

注:

Tenable アセットの重要度に関するデータ (Tenable [Asset Criticality Rating](https://developer.tenable.com/docs/lumin-tio)) を取得するには、 [Tenable の Tenable ライセンス](https://docs.tenable.com/vulnerability-management/Content/Lumin/Lumin.htm?_gl=1*129gx63*_ga*OTMzMjE4NDQ4LjE3MzE5MzcxOTM.*_ga_HSJ1XWV6ND*MTczMTkzNzE5Mi4xLjEuMTczMTkzNzMyMS41OS4wLjEyNDQzNzMzOTc.) が必要です。 デバイスの重要度は、環境内で最も重要なデバイスへの攻撃パスを検出するために、Exposure Management によって使用されます。

### コネクタのトラブルシューティング

Tenable コネクタを構成するときに発生する可能性がある一般的な問題と、それらを解決する方法に関する提案を次に示します。

| **エラーの種類** | **トラブルシューティングのアクション** |
| --- | --- |
| **エラー コード** 401: 認証エラー | 承認エラーは、資格情報が正しくないか、Tenable データにアクセスするための十分なアクセス許可がない可能性があることを示します。 資格情報を確認し、正しく有効であることを確認します。 Tenable.io アカウントに、データを読み取る十分なアクセス許可があることを確認します。 API キーを適切に生成する方法の詳細については、「Tenable 構成」セクション を参照してください。 |
| **エラーコード403:** アクセス禁止エラー | このエラーは、指定された資格情報に、要求された API を実行するために必要なアクセス許可がないことを示します。 「構成」セクションで説明されているように、資格情報/API キーを適切なアクセス許可で更新します。 |
| **エラーコード409**:権限不足または一時接続エラーの可能性 | このエラー メッセージが追加情報なしで表示される場合は、コネクタの構成 (API エンドポイントとキー) を確認します。 これらは有効であり、問題が単独で解決しない場合は、サポートにお問い合わせください。 |
| **エラーコード429** 『リクエストが多すぎる』 | システムは、構成された外部プロバイダーからデータを定期的にプルします。これは、同時要求の数に制限がある可能性があります。 この制限に達しないように、コネクタ用の専用アカウントを作成することをお勧めします。 |
| 取り込まれたデータに、自身の資産やTenableによって報告された脆弱性が表示されない | Tenable コネクタ によって取得 されると予想されるデータの説明については、「取得されたデータ」を参照してください。 Tenable は、報告された脆弱性の数を露出管理とは異なる方法でカウントするため (CVEs のみが露出管理に取り込まれるため)、これらの数値が一致しない可能性があることに注意してください。 まだデータが見つからない場合は、サポートにお問い合わせください。 |
| 他の Tenable 製品からのデータではなく、インポートされた脆弱性管理データのみを表示する | Tenable コネクタは現在、Tenable Vulnerability Management からの脆弱性データのみをサポートしています。 他の種類のデータに関心がある場合は、[データ コネクタ] ページの [新しいコネクタのフィードバックを要求する] オプションを使用して要求を入力します。 |
| 取り込まれた Tenable データが表示されない | Tenable コネクタが正しく接続されており、エラー状態ではないことを確認します。 [Advanced Hunting](https://learn.microsoft.com/ja-jp/security-exposure-management/value-data-connectors#advanced-hunting)[を使用して Exposure Graph に対してクエリを実行し（「データ コネクタから価値を引き出す」の](https://learn.microsoft.com/ja-jp/security-exposure-management/value-data-connectors#advanced-hunting)Advanced Hunting で説明されているとおり）、Tenable 由来のデータを確認します。 取り込まれたデータがまだ表示されない場合は、サポートにお問い合わせください。 |
| エクスポージャー管理コネクタが Tenable にアクセスできるように、Tenable の許可 IP アドレスを設定する | 許可リストに追加する IP のセットを追加する方法については、「[許可リストの IP アドレス」を](https://learn.microsoft.com/ja-jp/security-exposure-management/configure-data-connectors#allowlist-ip-addresses)参照してください。 |
| Tenable Security Center (オンプレミス バージョン) を使用している場合、Tenable コネクタ経由で接続できますか? | 現在、Tenable Vulnerability Management のみがサポートされており、Tenable SC はサポートされていません。 今後、Tenable.sc の追加に取り組んでいます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/trigger-on-demand-scan"} -->
## オンデマンドのエージェント型スキャンを開始する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/trigger-on-demand-scan
- Summary: Microsoft DefenderのGitHub コネクタを介してオンボードしたGitHub リポジトリに対して、リモート オンデマンドエージェントコードスキャンをトリガーします。

SCMコネクタを起動すると、オンボーディングされたリポジトリに対してオンデマンドのエージェントコードスキャンをトリガーする機能が実現します。

Important

オンボーディングされたリポジトリは最大1時間以内に利用可能になります。

### Prerequisites

- SCMコネクタが作成され、起動されました。 「[Create a GitHub connector](https://learn.microsoft.com/ja-jp/security-exposure-management/create-github-connector) または [Create an Azure DevOps connector](https://learn.microsoft.com/ja-jp/security-exposure-management/create-azure-devops-connector)」を参照してください

### 手順 1: スキャンの管理を開く

1. [Microsoft Defenderポータル](https://security.microsoft.com)では「**Exposure management**&gt;**Initiatives**」へ行ってください。
2. **Codename MDASH - Agentic コード スキャナー (プレビュー)** イニシアチブを開き、[**イニシアティブ ページを開く**] を選択します。
3. [**設定]** ボタンの横にある [**スキャンの管理**] ボタンを選択します。

### 手順 2: リポジトリの一覧を表示する

サイド パネルには、テナントでアクティブ化された SCM コネクタを介して検出されたすべてのリポジトリが一覧表示されます。

リポジトリごとに、次の情報が表示されます。

- リポジトリ名
- リポジトリのサイズ
- 組織名
- SCM の種類
- スキャンの状態 - 前回のスキャン
- 前回のスキャンで使用されたトークン

リポジトリのサイズや消費されたトークンのシグナルは、セキュリティチームが再スキャンの影響を予測するのに役立ちます。

### 手順 3: リポジトリを選択してスキャンを実行する

1. スキャンするリポジトリを選択します。
2. [ **スキャンの開始] を選択します**。
3. 確認ダイアログで、 **このスキャン専用** のスキャン設定( **標準**)を選択するか、 **MAI Cyber** **(プレビュー)** を選択し、スキャン **リポジトリ**を選択します。 選択は、このスキャンにのみ適用されます。 必要なモデルがデプロイされていないスキャン構成はインラインエラーを示し、選択できません。 各構成で必要なモデルについては、「 [必要なモデルを展開する](https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-foundry-integration)」を参照してください。

*テナントで、ポータルと CLI を合わせて既に 10 件のスキャンがキューに登録されている場合は、警告が表示されます。 スキャンは引き続き送信できます。 送信から 72 時間以内に実行が開始されないキュースキャンは自動的にクリーンアップされるため、キューに登録されたスキャンの一部が実行されない可能性があります。*

スキャンが開始されたことを確認する通知が表示されます。 [スキャン] タブに新しい **スキャン** が表示され、そのライフサイクルが進みます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/understanding-mdash-results"} -->
## エージェント型コード スキャンの結果を確認する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/understanding-mdash-results
- Summary: ターミナルまたは Microsoft Defender ポータルからエージェント コード スキャンの結果を確認する方法について説明します。

エージェント コード スキャンを実行した後、Defender CLI 出力ファイルを使用してターミナルから直接、または Microsoft Security Exposure Management を使用して Microsoft Defender ポータルで、2 つの場所で結果を確認できます。

### レビューオプション

| Where | 最適な用途 |
| --- | --- |
| [ターミナル結果](https://learn.microsoft.com/ja-jp/security-exposure-management/review-terminal-results) | 個々のスキャン出力の確認 — CLI によって生成された HTML レポートと SARIF ファイル。 |
| [Microsoft Defender ポータル](https://learn.microsoft.com/ja-jp/security-exposure-management/review-portal-results) | 組織全体のビュー - スキャンされたすべてのリポジトリの集計された結果、トリアージ、修復の追跡。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/value-data-connectors"} -->
## Microsoft Security Exposure Management でデータ コネクタから値を取得する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/value-data-connectors
- Summary: Microsoft セキュリティ露出管理でのデータ コネクタの使用について説明します。

[Microsoft セキュリティ露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)は、すべてのデジタル資産のセキュリティ体制データを統合することで、攻撃対象領域をマップし、最大のリスクにさらされている領域にセキュリティ作業を集中させることができます。 Microsoft 製品のデータは、Exposure Management に接続されると自動的に取り込まれます。外部データ ソースからさらにデータ コネクタを追加できます。

### インポートされた資産とデータ型

外部製品に接続する目的は、すべてのデジタル資産と、攻撃対象領域に影響を与える可能性のあるセキュリティ コンテキストを完全に可視化することです。

注:

現時点では、デバイスは、十分な識別属性 (MAC アドレス、クラウド リソース識別子、サポートされている他の一意識別子など) が含まれている場合にのみ、統合インベントリにオンボードされます。 この情報が存在しない場合、または不完全な場合、システムはデバイス インベントリ ページでそれらの資産を自信を持って一致または表現できない可能性があります。

このような場合でも、アセットは Advanced Hunting に引き続き表示される可能性があります。 これは、現在のオンボーディングと正規化プロセスの**既知**の**制限**であり、データ カバレッジの強化と、エクスペリエンス全体でのこれらの資産の表現方法の改善に積極的に取り組んでいます。

この目的のために、次の資産の種類、コンテキスト エンリッチメント、および脆弱性の情報が取り込まれます。

- デバイス
- クラウド資産
- 脆弱 性
- 資産の重要度に関する情報
- 資産リスク評価
- ネットワークの詳細
- 露出分析情報 (インターネット公開など)
- ユーザー (将来)
- SaaS アプリ (将来)

資産情報とセキュリティ コンテキストは、露出管理にインポートされ、統合され、すべてのデジタル資産にわたるセキュリティ体制の包括的なビューが提供されます。 現在サポートされている外部データ ソースには、Qualys、Rapid7 InsightVM、Tenable Vulnerability Management、ServiceNow CMDB があります。

コネクタから取り込まれたデータは正規化され、露出グラフとデバイス インベントリに組み込まれます。 露出管理では、得られた貴重なコンテキストと分析情報を使用して、攻撃面のより正確な評価を生成し、露出リスクをより深く理解することができます。 このデータは、デバイス インベントリ、攻撃 Surface マップや高度なハンティングなどの露出グラフ探索ツール、およびコネクタによって取り込まれたエンリッチメント データに基づいて検出された攻撃パス内で使用できます。

最終的には、このデータは、特定の基準に対する露出リスクを測定するセキュリティ メトリックを強化するのにも役立ちます。また、ワークロード全体の露出リスクを測定する、または特定の脅威領域に関連する広範な組織イニシアチブにも影響します。

[Image: 検出ソースを含むデバイス インベントリのスクリーンショット]

外部データ コネクタを使用する利点は次のとおりです。

- 露出グラフ内で正規化
- デバイス インベントリの強化
- リレーションシップのマッピング
- 新しい攻撃パスの表示
- 包括的な攻撃面の可視性を提供する
- 資産の重要度を組み込む
- ビジネス アプリケーションまたは運用提携を使用したコンテキストの強化
- 攻撃マップ ツールを使用した視覚化
- KQL を介した高度な検索クエリの活用

注:

現在、データ コネクタから取得された脆弱性は露出グラフにのみ表示され、攻撃 Surface マップまたは Advanced Hunting を使用して調べることができます。

#### デバイス インベントリ内のコネクタ データ

[デバイス インベントリ] には、各デバイスの検出ソースが表示されます。これは、このデバイスでレポートを取得した製品です。 これには、MDE、MDC、MDI などの Microsoft Security 製品や、Qualys や ServiceNow CMDB などの外部データ ソースが含まれる場合があります。 インベントリ内の 1 つ以上の検出ソースをフィルター処理して、それらのソースによって特に検出されたデバイスを表示できます。

[Image: 検出ソースが強調表示されているデバイス インベントリのスクリーンショット]

#### 重要な資産管理

重要な資産を特定することは、organizationの最も重要な資産がデータ侵害や運用の中断のリスクから保護されるようにするうえで重要です。

資産の重要度に関するエンリッチメント情報は、これらの外部製品で計算された重要度評価に基づいて、データ コネクタから取得されます。 このデータが取り込まれると、Critical Asset Management には、サードパーティ製品から取得した重要度値を各資産の露出管理の重要度値に変換する組み込みのルールが含まれています。 これらの分類を表示し、重要な資産管理エクスペリエンスで有効または無効にすることができます。

[Image: 重要な資産管理のデータ コネクタ情報のスクリーンショット]

#### 露出グラフ

外部データ製品から取得した資産とエンリッチメント データを調べるには、この情報を露出グラフで表示することもできます。 Attack Surface マップ内では、コネクタによって検出された資産を表すノードを表示できます。組み込みのアイコンには、各アセットの検出ソースが表示されます。

[Image: 露出グラフのデータ コネクタのスクリーンショット]

資産のサイド ウィンドウを開くと、各資産のコネクタから取得された詳細なデータを表示することもできます。

[Image: 露出グラフのデータ コネクタのスクリーンショット]

[Image: 露出グラフのサイド ウィンドウのデータ コネクタのスクリーンショット]

#### 高度な追及

検出されたデータと取り込まれたデータを外部データ ソースから調べるには、Advanced Hunting の露出グラフで [クエリを実行](https://learn.microsoft.com/ja-jp/security-exposure-management/query-enterprise-exposure-graph) します。

**例**:

このクエリは、ServiceNow CMDB から取得したすべての資産とその詳細なメタデータを返します。

```kusto
ExposureGraphNodes
| where NodeProperties contains ("serviceNowCmdbAssetInfo")
| extend SnowInfo = NodeProperties.rawData.serviceNowCmdbAssetInfo
```

このクエリは、Qualys から取得されたすべての資産を返します。

```kusto
ExposureGraphNodes
| where EntityIds contains ("QualysAssetId")
```

このクエリは、取り込まれた資産に関して Rapid7 によって報告されたすべての脆弱性 (CVEs) を返します。

```kusto
ExposureGraphEdges
| where EdgeLabel == "affecting" 
| where SourceNodeLabel == "Cve" 
| where isnotempty(EdgeProperties.rawData.rapid7ReportInfo)
| project AssetName = TargetNodeName, CVE = SourceNodeName
```

このクエリは、取り込まれた資産に対して Tenable によって報告されたすべての脆弱性 (CVEs) を返します。

```kusto
ExposureGraphEdges
| where EdgeLabel == "affecting" 
| where SourceNodeLabel == "Cve" 
| where isnotempty(EdgeProperties.rawData.tenableReportInfo)
| project AssetName = TargetNodeName, CVE = SourceNodeName
```

注:

高度なハンティング (AH) クエリが動作しない、または結果が得られない場合のトラブルシューティングを行う際は、「reportedBy」フィールドが大文字と小文字を区別することに注意してください。 たとえば、有効な値には"rapid7"、"tenable"などがあります。

#### 攻撃パス

セキュリティ露出管理は、外部コネクタからのデータを含め、資産とワークロード全体で収集されたデータに基づいて攻撃パスを自動的に生成します。 攻撃シナリオをシミュレートし、攻撃者が悪用する可能性のある脆弱性と弱点を特定します。

注:

現在、OT データ コネクタでは攻撃パスはサポートされていません。

環境内の攻撃パスを探索するときに、パスのグラフィカル ビューに基づいて、この攻撃パスに貢献した検出ソースを表示できます。

[Image: 検出ソースを使用したアタッチ パスの画面]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/vulnerability-management-integration"} -->
## 露出管理とのMicrosoft Defender 脆弱性の管理統合 - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/vulnerability-management-integration
- Summary: Microsoft Defender 脆弱性の管理とMicrosoft セキュリティ露出管理の統合について説明します。

[Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/) (MDVM) には、[Microsoft Defender ポータル](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)の [\[露出管理](https://security.microsoft.com)] の下に新しいホームがあります。 この統合により、デバイスとクラウドの脆弱性管理が 1 つの統一されたエクスペリエンスに統合され、包括的な脆弱性の可視性とリスクベースの優先順位付けと合理化された修復ワークフローが組み合わされます。 デバイスの脆弱性、クラウド セキュリティ体制、またはその両方を管理するかどうかにかかわらず、すべての機能に 1 か所からアクセスできるようになりました。

脆弱性管理機能は、露出管理の下の 3 つの場所で利用できます。

| ロケーション | 何があるか |
| --- | --- |
| **[概要]** ページ | **脆弱性**ウィジェット: 全体像を把握できる概要を提供。 |
| **[推奨事項]** ページ | **[デバイス**と**クラウド**] の [**構成の誤り**] タブと [**脆弱性**] タブ (**イベント タイムライン** ウィジェットなど)。 |
| **[脆弱性の管理]** セクション | **概要** (脆弱性、新しいレイアウトに焦点を当てた)、 **脆弱性** (以前の **脆弱性**、サイド バイ サイド デバイス/クラウド ビュー)、 **インベントリ**、 **修復**、 **ベースラインの評価**。 |

[Image: 露出管理の脆弱性管理ホーム ページのスクリーンショット。]

ヒント

脆弱性管理エクスペリエンスの変更の概要については、「脆弱性 [管理ページと機能の場所 (プレビューのお客様)」](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/microsoft-defender-vulnerability-management-exposure-management#location-of-vulnerability-management-pages-and-features-preview-customers)を参照してください。

#### 変わらない点

- **コア機能**: すべての重要な脆弱性管理機能を引き続き利用できます。
- **データとスコアリング**: 露出スコアと脆弱性データは変更されません。
- **ワークフロー**: 既存の修復プロセスと管理プロセスは保持されます。
- **アクセス許可**: 現在の脆弱性管理ロールの割り当ては引き続き機能します。

#### 強化された機能

- **統合された可視性**: デバイスとクラウドの脆弱性管理を 1 か所で統合。
- **統合された推奨事項**: 包括的な推奨事項カタログの一部。
- **拡張コンテキスト**: 露出管理エコシステムを通じてより広範なセキュリティ コンテキスト。
- **合理化されたナビゲーション**: すべての露出管理のニーズに対するシングル ポータル アクセス。

### 主な機能強化

#### 統合デバイスとクラウドの脆弱性ビュー

エンドポイント ライセンスのDefender for CloudとDefenderの両方を持つお客様は、デジタル資産に影響を与えるすべての脆弱性を 1 か所で確認できます。**デバイスと** **クラウド**ビューは、さまざまな修復アプローチに合わせて並べて表示されます。

#### 強化された脆弱性の優先順位付け

この統合により、デバイスの脆弱性とクラウドセキュリティの結果を組み合わせることで、包括的な脆弱性コンテキストが提供され、リスク評価と優先順位付けが向上します。

#### クラウドの脆弱性

Defender ポータルで Defender for Cloud を統合すると、クラウドの脆弱性管理によって強化された機能が提供されます。

- **リスクベースの優先順位付け**: クラウドの脆弱性は、Defender ポータルのリスクによって初めて優先され、最も重要な問題が強調表示されます。
- **マルチクラウド サポート**: 統合インターフェイスでのAzure、AWS、GCP 環境の包括的なカバレッジ。
- **可視性の強化**: コンテキストを改善するために、クラウドのセキュリティ体制と脆弱性データを組み合わせた統合ビュー。

#### デバイスの脆弱性

- **同じテーブル構造**: 脆弱性テーブルは、脆弱性管理と同じフィールド、フィルター、および優先順位付けロジックを保持します。
- **使い慣れた露出スコアリング**: 確立された露出スコア手法を使用します。
- **強化されたコンテキスト**: 包括的なリスク評価のための広範な露出管理エコシステムの利点。

#### デバイスの構成ミス

- 脆弱性管理、Microsoftセキュリティ スコア、および露出管理からのソース データ。
- Microsoftの確立された計算手法を使用して、デバイスのセキュリティ スコアに貢献します。

### はじめに

#### 前提条件

- **ライセンス**: MDVM 機能には、適切なMicrosoft Defender ライセンス (エンドポイント P1 のDefender) が必要です。 [Microsoft Defender for Endpointライセンス](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)を参照してください。
- **アクセス許可**: 確立された MDVM アクセス許可または新しい統合された Exposure Management RBAC ロールを使用します。
- **クラウド統合**: クラウドの脆弱性を完全に可視化するには、Defender for Cloudライセンスが推奨されます。

#### Navigation

1. [Microsoft Defender ポータル](https://security.microsoft.com)に移動します。
2. ナビゲーション メニューから **[露出管理** ] を選択します。
3. 脆弱性管理機能にアクセスする:
    - **概要**: 露出管理 &gt; 脆弱性管理 &gt; 概要
    - **推奨事項**: 露出管理 &gt; 推奨事項
        - [ **デバイス** と **クラウド** ] タブで、[ **構成ミス** ] または [ **脆弱性** ] を選択して、統合された推奨事項を表示します
    - **脆弱性管理**: **概要**、**脆弱性**、**インベントリ**、**修正**、および **ベースライン評価** ページにアクセスできます
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/whats-new"} -->
## Microsoft セキュリティ露出管理の新機能 - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/whats-new
- Summary: このページは、Microsoft セキュリティ露出管理の最新の更新プログラムで頻繁に更新されます。

Microsoft セキュリティ露出管理 (MSEM) は開発中であり、継続的な改善を受けています。 最新の開発を最新の状態に保つには、このページに新機能、バグ修正、非推奨の機能に関する情報が記載されています。

このページは、Microsoft セキュリティ露出管理の最新の開発で頻繁に更新されます。

MSEM の詳細については、 [Microsoft セキュリティとコンプライアンス](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/bg-p/MicrosoftSecurityandCompliance)に関するブログを参照してください。

ヒント

次の URL をフィード リーダーにコピーして貼り付けることで、このページが更新されたときに通知を受け取ります。

`https://aka.ms/msem/rss`

### 2026 年 12 月

#### ユーザー向けの有効なビジネス ロールと部門 (限定公開プレビュー)

2026年12月21日

AI 生成のプロパティ `effectiveBusinessRoles` と `effectiveDepartments` が、エンタープライズ エクスポージャー グラフ内のユーザー ノードで限定公開プレビューとして利用できるようになりました。 これらのプロパティは、Microsoft Entra ID または オンプレミスの Active Directory に記録された各ユーザーの職種名と部署を、*マネージャー - 営業*などのあらかじめ定義された正規化されたビジネスロールセットや、*営業*などの部門にマッピングします。

各プロパティには以下が含まれます:

- `type`: プロパティタイプ、 `EffectiveBusinessRoles` または `EffectiveDepartments`。
- `confidence`:AI推論の信頼度レベル: `High`、 `Medium`、または `Low`。
- `names`:標準化されたビジネス役割または部門。
- `inferenceMethod`: 値がどのように、いつ生成されたか。 例えば、`AI (Entra / AD Data), 2026-12-02T11:29:24.590993Z`とは、AIが示された時刻のMicrosoft Entra IDまたはActive Directoryデータから値をUTCで生成したことを意味します。

これらのプロパティはエンタープライズ エクスポージャー グラフでのみ利用可能です。 `NodeProperties` テーブルの  列で高度な検索からクエリを行います。 例:

```kusto
ExposureGraphNodes
| where NodeProperties has_any ("effectiveBusinessRoles", "effectiveDepartments")
| extend Roles = NodeProperties.rawData.effectiveBusinessRoles
| extend Departments = NodeProperties.rawData.effectiveDepartments
| project NodeName,
    RoleNames = Roles.names,
    RoleConfidence = tostring(Roles.confidence),
    RoleInferenceMethod = tostring(Roles.inferenceMethod),
    DepartmentNames = Departments.names,
    DepartmentConfidence = tostring(Departments.confidence),
    DepartmentInferenceMethod = tostring(Departments.inferenceMethod)
```

Important

AIはこれらの属性の値を生成するため、不正確または不完全である場合があります。 値に頼る前に、それらをよく確認してください。 エクスポージャー・マネジメントは現在、これらのプロパティを資産の重要性評価や重要資産の分類に用いていません。

詳細については、「 [エンタープライズ露出グラフのクエリ](https://learn.microsoft.com/ja-jp/security-exposure-management/query-enterprise-exposure-graph)」を参照してください。

### 2026 年 11 月

#### コードネーム「MDASH」 - 検証とスキャンの改善点の特定

2026 年 11 月 20 日

コードネーム MDASH には以下のアップデートが含まれています:

- Perceptionで結果を検証する:MDASHコードスキャンの結果を入力として使った「Run web pen test」プレイブックを使い、疑われるコードの弱点に重点的にテストを行い、それが展開されたアプリケーションで悪用可能かどうかを評価します。 この機能は、Perceptionの限定的なパブリックプレビューを通じて利用可能です。
- スキャンコストの削減と信頼性の向上:トークン消費の削減は推論コストの削減につながり、スキャン硬化は失敗を減少させます。
- 重複検出結果の削減: 重複排除の改善により、スキャン結果から重複した検出結果が削除され、ノイズが減り、レビューが簡素化されます。
- gpt-5.3-codex を必須展開要件から削除しました。 最低限必要なモデルはGPT-5.4およびGPT-5.4-mini(一般プロファイル)、およびGPT-5.4、GPT-5.4-mini、MAI Cyber(MAIプロファイル)です。 GPT-5.3-codex は、導入され利用可能であれば引き続きサポートされています。

詳細については、「[Web App Pen Test Agent でコードスキャンの結果を検証](https://learn.microsoft.com/ja-jp/security/agentic-security/web-app-pen-test-agent#validate-code-scanning-findings)する」を参照してください

### 2026 年 10 月

#### Azure 環境で使用可能なポスチャ ポリシーおよび推奨事項の除外

2026 年 10 月 28 日

ポスチャーポリシーおよび推奨事項の免除は、Microsoft Security Exposure Management for Azure Environmentsの一環として公開プレビューで利用可能になりました。

これらの新機能により、以下が可能です:

- Microsoft Defender for Cloudのベースラインポリシーに照らして、Azureリソースの評価を通じてセキュリティ体制を可視化しましょう。
- 自社のポスチャーポリシーを作成・管理することで、ビジネス、コンプライアンス、運用要件に合わせてポスチャー評価をカスタマイズしましょう。
- 一元的な除外管理とライフサイクル追跡を活用して、受容したリスクを大規模に管理します。

詳細については、「 [ポスチュールポリシーの管理](https://learn.microsoft.com/ja-jp/security-exposure-management/manage-posture-policies-defender) 」および [「免除管理](https://learn.microsoft.com/ja-jp/security-exposure-management/manage-exemptions-defender)」をご覧ください。

#### コードネームMDASH - MAIサイバー構成は現在MAI-Cyber-1.1-Flashを使用しています。

MAI Cyber(プレビュー)スキャン構成は、MAI-Cyber-1-Flashの代わりにMAI-Cyber-1.1-Flashを使用しています。

お使いのFoundryですでにMAI-Cyber-1-Flashを使用している場合、Foundry で自動的にMAI-Cyber-1.1-Flashにアップグレードされます。

### 2026 年 9 月

#### MDASHのオンボーディング体験の向上

MDASHのオンボーディング体験は、セットアップをより明確でガイド付きで行うように改善されました。 すべてのセットアップステップが単一のパネルにまとめられたのではなく、オンボーディングはユーザーがフローの一部として完了する明確なタスクに整理されています。

これにより、ユーザーは必要な内容を理解し、進捗を追跡し、リモートリポジトリスキャンを実行する前にステップごとにセットアップを完了できます。

MDASHはデフォルトで標準スキャン構成を使用しています。 ユーザーはオンボーディング時にスキャン設定を変更するか、必要に応じて後で変更することも可能です。

スキャン設定オプションの更新名称については [、「必要なモデルを展開する](https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-foundry-integration#deploy-the-required-models)」をご覧ください。

#### コードネーム MDASH - スキャン進捗監視

スキャンの進行状況は、スキャンが待機中なのか、コード処理なのか、結果の検証なのか、結果の公開なのかを理解するのに役立ちます。 完了した作業、経過時間、出力の可用性を確認し、長期的なスキャン中に何が起きているのかを理解しましょう。

詳細は[「スキャン進捗の監視](https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-initiative)」をご覧ください。

### 2026 年 8 月

#### Microsoft Foundry接続プレビューのキーレス認証

現在、推奨されているキー**レス認証**を使って、Microsoft FoundryリソースをコードネームMDASHに接続できます。

キーレスは保存された秘密ではなく管理されたアイデンティティに依存しており、DefenderにはAPIキーは保持されず、キーを回転させる必要もありません。

セットアップは一度きりのオンボーディングスクリプトを使用します。 API鍵認証は代替手段として引き続き利用可能です。

詳細については、「 [認証方法](https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-foundry-integration#authentication-methods)」を参照してください。

#### コードネーム MDASH - スキャンをキャンセル

スキャンキャンセル機能は以前Defender CLIでのみ利用可能でしたが、現在はMicrosoft Defenderポータルでも利用可能になりました。

スキャンタブのスキャン詳細ページからキューに入っているスキャンや進行中のスキャンをキャンセルできます。

詳細は「 [スキャンをキャンセル](https://learn.microsoft.com/ja-jp/security-exposure-management/mdash-initiative#cancel-a-scan)」をご覧ください。

#### Codename MDASH - Azure DevOps コネクタのプレビュー

Azure DevOpsコネクターは、Codename MDASH - Agentic code scannerのプレビュー版で現在利用可能です。 セキュリティチームはMicrosoft DefenderポータルからAzure DevOps組織を接続し、リポジトリをオンボードし、オンボーディングされたリポジトリに対してリモートのオンデマンドエージェントコードスキャンをトリガーできます。

詳細については、「[Create an Azure DevOps connector](https://learn.microsoft.com/ja-jp/security-exposure-management/create-azure-devops-connector)」をご覧ください。

### 2026 年 7 月

#### コードネームMDASH - MAI-Augmented のスキャンプロファイルがオンデマンドスキャンプレビューで利用可能になりました

以前にリリースされた Defender CLI のサポートを拡張して、MAI-Augmented スキャン プロファイルは、Microsoft Defender ポータルからトリガーされたオンデマンド スキャンのプレビューでも使用できるようになりました。 セキュリティ チームは、スキャンの管理からオンデマンド スキャンを開始するときに、このプロファイルを選択できます。 詳細については、「[オンデマンドのエージェント型スキャンを開始する](https://learn.microsoft.com/ja-jp/security-exposure-management/create-azure-devops-connector)」を参照してください。

#### コードネーム MDASH - MAI拡張スキャンプロファイルプレビュー

MAI-Augmented スキャン プロファイルは、Codename MDASH の一部としてプレビューで使用できるようになりました。 MAI-Augmented プロファイルは、Defender CLI を使用してスキャンをトリガーするときに使用できます。 既存の必要なモデルに加えて、現在のエージェントスキャナーを拡張する新しいサイバー特化モデルであるMAI-Cyber-1-Flashが含まれています。

セキュリティ チームは、Defender CLI からスキャンをトリガーするときにこのプロファイルを選択するか、既存のモデルに基づいてスキャン プロファイルを引き続き使用できます。

詳細については、「 [スキャン プロファイルを使用したスキャン (プレビュー)」](https://learn.microsoft.com/ja-jp/security-exposure-management/defender-cli#scan-with-a-scan-configuration-preview)を参照してください。

#### Codename MDASH - Agentic コード スキャナーのプライベート プレビュー

Codename MDASH - Agentic コード スキャナーは、Microsoft Security Exposure Management のプライベート プレビューで使用できるようになりました。

Codename MDASH では、マルチモデルエージェント AI システムを使用して、従来の静的分析よりも深さと精度の高いコード脆弱性を検出します。 セキュリティ チームは、Defender CLI または GitHub コネクタからスキャンを実行し、Defender ポータルで結果を確認し、結果を使用してコードのセキュリティ リスクの優先順位を付けることができます。

詳細については、 [エージェントコードセキュリティの概要を](https://learn.microsoft.com/ja-jp/security-exposure-management/ai-code-security-overview)参照してください。

#### Microsoft Security Exposure Management の OT データ コネクタ

Microsoft Security Exposure Management では、Armis、Dragos、Forescout の運用テクノロジ (OT) データ コネクタがサポートされるようになりました。

OT データ コネクタは、サポートされているサードパーティ OT プラットフォームの OT 資産と脆弱性データをDefender ポータルに取り込みます。 これにより、セキュリティ チームは、他の資産と共に OT デバイスを表示し、OT コンテキストでデバイス インベントリを強化し、IT 環境と OT 環境全体の脆弱性を調査するのに役立ちます。

詳細については、 [OT データ コネクタを](https://learn.microsoft.com/ja-jp/security-exposure-management/ot-data-connectors)参照してください。

### 2026 年 6 月

#### AI エージェントの新しい定義済み分類

次の定義済みの **AI エージェント** 分類ルールが重要な資産リストに追加されました。

| 分類 | 説明 |
| --- | --- |
| 経営層主導のAIエージェント | このルールは、組織内の上級役員によって作成または所有されている AI エージェントに適用されます。 そのため、これらのエージェントは機密データへのアクセスを許可され、役員に代わって行動することができます。 侵害により、執行機関の下で未承認のアクションが実行され、役員の ID が直接侵害されることなく、機密性の高いエグゼクティブ レベルのデータが公開される可能性があります。 |

詳細については、「 [定義済みの分類](https://learn.microsoft.com/ja-jp/security-exposure-management/predefined-classification-rules-and-levels)」を参照してください。

#### 新しい定義済み分類

次の定義済みの **ID** 分類ルールが重要な資産の一覧に追加されました。

| 分類 | 説明 |
| --- | --- |
| サーバー上の広範囲にわたるローカル管理者 | この規則は、環境内の多数のサーバーでローカル管理者として構成されている ID に適用されます。 |
| ワークステーション上の広範囲にわたるローカル管理者 | この規則は、環境内の多数のワークステーションでローカル管理者として構成されている ID に適用されます。 |
| サーバーとワークステーション上の広範なローカル管理者 | この規則は、環境内の多数のサーバーとワークステーションの両方でローカル管理者として構成されている ID に適用されます。 **注:**このルールロジックは、「サーバー上の広範なローカル管理者」と「ワークステーション上の広範なローカル管理者」というあらかじめ定義された重要なアイデンティティ分類に依存しています。 |

詳細については、「 [定義済みの分類](https://learn.microsoft.com/ja-jp/security-exposure-management/predefined-classification-rules-and-levels)」を参照してください。

#### 概要ダッシュボード (プレビュー)

更新された Microsoft Security Exposure Management の概要ダッシュボードはプレビュー段階になりました。 ダッシュボードは、クラウド リソースとデバイスからのシグナルを、露出リスクの単一のアクション指向ビューに統合します。このビューは、2 つの主要なアクション ( **[今すぐ解決]** と **[露出の監視]** ) で構成されています。

詳細については、「[Microsoft Security露出管理の使用を開始する](https://learn.microsoft.com/ja-jp/security-exposure-management/get-started-exposure-management)」を参照してください。

#### 新しい定義済み分類

次の定義済みの **SaaS アプリケーション** 分類ルールが重要な資産の一覧に追加されました。 これらの分類には、Microsoft Defender for Cloud Appsへのオンボードが必要です。

| 分類 | 説明 |
| --- | --- |
| Microsoft Entra ID | テナント向けの中核 ID およびアクセス制御プレーン。 侵害により、テナント全体にわたる特権エスカレーション、永続的アクセス、ロール操作、トークンの不正使用、アプリケーションの所有権の乗っ取り、条件付きアクセスまたはポリシーの改ざんが可能になるおそれがあります。 |
| Microsoft Azure | ワークロード、ネットワーク、ストレージ、シークレットのクラウド インフラストラクチャと管理プレーン。 侵害されると、環境全体の完全な乗っ取り、ワークロードの中断、シークレットの漏えい、ガバナンスやコントロール プレーンの悪用につながる可能性があります。 |
| Microsoft 365 Defender | ID、エンドポイント、電子メール、クラウド アプリ用の統合されたセキュリティ操作と検出プラットフォーム。 セキュリティ侵害は、検出を盲目にしたり、インシデントやアラートを抑制または操作したり、セキュリティ対応アクションを妨げたりする可能性があります。 |
| Microsoft Intune | エンタープライズ デバイスのエンドポイント管理とコンプライアンスコントロール プレーン。 侵害されると、デバイスの再構成、リモートでのワイプやリセット、BitLocker キーへのアクセス、ポリシーの改ざん、管理対象デバイス全体にわたる運用の中断を引き起こすおそれがあります。 |
| マイクロソフト ダイナミクス 365 | 顧客、財務、運用、およびサービスデータを含むビジネスクリティカルな CRM および ERP プラットフォーム。 侵害により、ビジネス データの公開、プロセスの不正使用、影響の大きい運用の中断につながる可能性があります。 |
| Microsoft Purview | 電子情報開示、DLP、ラベル付け、ライフサイクル制御のためのガバナンス、コンプライアンス、情報保護プラットフォーム。 侵害されると、高度な特権を有するガバナンス機能の悪用を通じて、コンプライアンス、法務、規制面に深刻な影響を及ぼす可能性があります。 |
| Microsoft Office SharePoint Online | サイト、ファイル、ドキュメント リポジトリへのテナント全体のアクセス権を持つエンタープライズ コンテンツとコラボレーション バックボーン。 侵害により、一括データ流出、ランサムウェア スタイルの影響、広範なドキュメントの公開が可能になります。 |
| Microsoft Teams | チャット、会議、通話、ファイル用の組織全体のコラボレーションとコミュニケーション ハブ。 侵害により、監視、内部偵察、横移動、統合されたSharePointとExchangeコンテンツの悪用が可能になります。 |
| Microsoft Exchange Online | 組織の主要な電子メールと予定表の画面。 セキュリティ侵害により、メールボックス へのアクセス、偽装、フィッシング/BEC 操作、メッセージ操作、大規模な電子メール データの流出が可能になります。 |
| Microsoft OneDrive | ユーザー コンテンツにスケーラブルにアクセスできるユーザーおよびエンタープライズ クラウド ファイル ストレージ プラットフォーム。 侵害されると、機密性の高いファイルが大規模に、しかも気付かれずに大量に持ち出される可能性があります。 |
| Microsoft Office Online | ブラウザー ワークフローを介したWord、Excel、およびPowerPointのドキュメント操作のための Web ベースの生産性レイヤー。 侵害により、継承されたSharePointとOneDrive接続されたデータ パスを通じてエンタープライズ ドキュメントへのアクセスが拡大する可能性があります。 |
| マイクロソフト パワー アプリ | ビジネス システムとデータ ソースに接続できるローコード アプリケーション プラットフォーム。 セキュリティ侵害により、アプリケーションがアクセス ブローカーに変わり、重要な接続システムを間接的に公開または操作できます。 |
| Microsoft Power Automate（マイクロソフト パワー オートメート） | サービスとコネクタのヘッドレス データ移動とオーケストレーションを可能にするワークフロー自動化プラットフォーム。 Compromise は、エンタープライズ アプリケーション全体において、永続化、サイレントデータ転送、チェーン処理をサポートします。 |
| Microsoft Power BI | 戦略的、財務、運用分析にアクセスできるビジネス インテリジェンスとレポート プラットフォーム。 侵害により、意思決定に使用される機密性の高い分析情報データ、レポート、ダッシュボードが公開される可能性があります。 |
| Microsoft ユニバーサル印刷 | サービス固有のプリンターと印刷ジョブのアクセス許可を持つクラウド印刷管理サービス。 通常、侵害はニッチなワークロードに限定され、コア コントロール プレーンと比較して企業全体のセキュリティへの影響は比較的低くなります。 |

詳細については、「 [定義済みの分類](https://learn.microsoft.com/ja-jp/security-exposure-management/predefined-classification-rules-and-levels)」を参照してください。

### 2026 年 5 月

#### 新しい定義済み分類

次の定義済みの **デバイス** 分類規則が重要な資産の一覧に追加されました。

| 分類 | 説明 |
| --- | --- |
| シニア エグゼクティブ ユーザー ワークステーション | 上級幹部として分類されたユーザーが頻繁に使用するデバイス。 このルール ロジックは、名前が "上級幹部" で始まる定義済みの重要な ID 分類に依存します。 |

詳細については、「 [定義済みの分類](https://learn.microsoft.com/ja-jp/security-exposure-management/predefined-classification-rules-and-levels)」を参照してください。

### 2026 年 4 月

#### 新しい定義済み分類

次の定義済みの **クラウド リソース** 分類規則が重要な資産の一覧に追加されました。

| 分類 | 説明 |
| --- | --- |
| 機密データを含む API | この規則は、機密データを含む API に適用されます。 これは、多くの場合、API が重要な運用ワークロードに使用され、追加の監視と保護が必要になる可能性があることを示します。 |

詳細については、「 [定義済みの分類](https://learn.microsoft.com/ja-jp/security-exposure-management/predefined-classification-rules-and-levels)」を参照してください。

### 2026 年 3 月

#### 精度向上のためのセキュア スコア カテゴリの計算の更新

精度を向上させ、組織の ID をより適切に保護するために、 **クラウド アプリ** の推奨事項として分類されたセキュリティに関する推奨事項の一部が ID 関連と見なされ、[ **ID** ] カテゴリにグループ化されるようになりました。 セキュリティ スコアの合計は変更されませんが、個々の ID とアプリのスコアが変更される可能性があります。

### 2026 年 1 月

#### 新しい定義済み分類

次の定義済みの **デバイス** 分類規則が重要な資産の一覧に追加されました。

| 分類 | 説明 |
| --- | --- |
| WSUS サーバー | Microsoft ソフトウェア更新プログラムとセキュリティ パッチを承認および配布するために使用される Windows 更新プログラム管理サービスを一元化し、organization全体で Windows デバイスに配布します。 侵害により、悪意のある更新プログラムの配布やセキュリティ修正プログラムの中断が可能になり、マネージド Windows エンドポイント間で露出リスクが高まる可能性があります。 |

詳細については、「 [定義済みの分類](https://learn.microsoft.com/ja-jp/security-exposure-management/predefined-classification-rules-and-levels)」を参照してください。

#### 脆弱性管理のクラウド ソフトウェア インベントリ (プレビュー)

クラウド ソフトウェア インベントリは、Microsoft Defender ポータルの脆弱性管理でプレビューで利用できます。

この機能は、クラウド環境のソフトウェア、アプリケーションのバージョン、各ソフトウェアがインストールされている資産、および関連する脆弱性を示します。 ソフトウェア インベントリは、露出を理解し、脆弱なソフトウェアを見つけ、脆弱性評価の優先順位を付けるのに役立ちます。

[脆弱性管理](https://learn.microsoft.com/ja-jp/security-exposure-management/vulnerability-management-integration)の詳細については、こちらをご覧ください。

### 2025 年 11 月

#### クラウドの CSPM 機能とMicrosoft Defender 脆弱性の管理用のMicrosoft Defenderを Exposure Management に統合する

この主要なマイルストーンは、クラウドの態勢機能 (セキュリティ スコア、推奨事項、攻撃パス) と脆弱性管理統合の包括的なMicrosoft DefenderをMicrosoft セキュリティ露出管理に提供し、プラットフォームのスコープと機能を大幅に拡張します。

**統合ポータルエクスペリエンス** – すべての露出管理および脆弱性管理機能は、security.microsoft.com の Microsoft Defender ポータルの「露出管理」セクションで利用可能になりました。

##### 新しい統合推奨事項カタログ

**1 か所ですべてを網羅** – 以下の推奨事項を統合した 1 つの整理されたエクスペリエンスで、すべての Microsoft セキュリティ推奨事項を確認できます:

- Microsoft のセキュリティ スコア
- Microsoft セキュリティ露出管理推奨事項カタログ
- Microsoft Defender for Cloud
- 脆弱性管理のMicrosoft Defender

**攻撃対象面別に整理** – カタログは攻撃対象表面に基づきタブに分かれています:

- **デバイス** - **誤設定**や**脆弱性**用の別ビューを含む
- **クラウド** – マルチクラウド(Azure、AWS、GCP)、ハイブリッド、コードに関する推奨事項を含む
- **アイデンティティ** - アイデンティティ保護の推奨事項
- **SaaSアプリ** - SaaSアプリケーションに関する推奨事項
- **データ** - データセキュリティに関する推奨事項

**強化された機能** – 各タブはこれまでの経験から得た統一フィールドと機能を統合し、セキュリティ推奨事項の発見、評価、優先順位付けを一貫して効率的に行えます。

##### デバイスの構成と脆弱性の誤り

**分離されたワークフロー** – 初めて、誤設定に関する推奨事項は脆弱性から分離され、異なるペルソナが扱う異なるワークフローを表しています。

- **デバイスの誤構成**: 脆弱性管理、Microsoft セキュア スコア、Security Exposure Management に起因する構成上の問題が、Devices Secure Score に反映されます。
- **デバイス脆弱性**: 脆弱性管理によるソフトウェア脆弱性を、顧客になじみのある同じエクスポージャー スコアと優先順位付けロジックで提供し、慣れ親しんだ構造とワークフローを維持します。

##### リスクベースの優先順位付けを使用したクラウド リソース

**リスク重視のアプローチ** – Defenderポータルで初めて、クラウドに関する推奨事項はリスクに基づいて優先順位付けされ、顧客が最も重要なことに集中できるよう支援します。 ビューには次のものが含まれます。

- より広いエクスポージャーの全体像を把握するための資産ごとのリスク要因
- 重大度、資産コンテキスト、および潜在的な影響に基づいて推奨事項を重み付けする新しいリスクベースのスコアリング
- 露出管理機能を使用して強化されたAzure Security Centerからの強化された推奨事項データ

##### 新しいセキュリティ スコア連携

- **並べて評価** – Microsoft Secure Scoreと新たに導入されたCloud Secure Scoreの両方が、Security Exposure Management で利用可能となり、並べて表示して包括的なポスチュール追跡が可能です。

##### 強化された攻撃パスの分析

- **ハイブリッドシナリオ** – 攻撃経路にはオンプレミスとクラウドのコンテキストにまたがるハイブリッドシナリオが含まれ、セキュリティチームは環境間を横断する攻撃ベクターを特定できます。

##### Microsoft Defender 脆弱性の管理統合

**エクスポージャー マネジメント配下の新しいホーム** – 脆弱性マネジメントのエクスペリエンスは現在、エクスポージャー マネジメントに移動しました。以下が含まれます:

- 概要ダッシュボード (脆弱性のみに重点を置く)
- サイド バイ サイド デバイスとクラウド ビューを使用した脆弱性 (弱点)
- 修復ワークフロー
- インベントリとベースライン評価
- 脆弱性管理の推奨事項が統合された推奨事項ページに移行されました
- イベント ウィジェットを使用してアクセスできるイベント タイムライン

**統合脆弱性ビュー** – Defender for Cloud と Defender for Endpoint の両方のライセンスを持つお客様は、デジタル資産に影響を与えるすべての脆弱性を一箇所で確認できます。

[Microsoft 脆弱性管理との統合と、Microsoft 脆弱性管理](https://learn.microsoft.com/ja-jp/security-exposure-management/vulnerability-management-integration)[エクスペリエンスに対する](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/whats-new-in-microsoft-defender-vulnerability-management#microsoft-defender-vulnerability-management-and-microsoft-security-exposure-management-integration)具体的な変更について詳しく説明します。

##### 拡張された重要な資産管理

**包括的なカバレッジ** – クリティカルアセット管理は、サードパーティ統合を通じて発見されたエンドポイント、クラウドリソース、外部資産を含む統合されたインベントリをカバーします。

詳細については、「[Exposure Management との統合Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/security-exposure-management/vulnerability-management-integration)」を参照してください。

#### ServiceNow コネクタ OAuth 2.0 認証のサポート

ServiceNow データ コネクタでは、基本認証に加えて OAuth 2.0 認証がサポートされるようになりました。 この強化により、組織はクライアント資格情報フローで最新の認証標準を使用できるため、資格情報のローテーションが容易になり、OAuth アプリケーション ユーザー ロールに基づくスコープ認証によってセキュリティが強化されます。

詳細については、「[ServiceNow データ コネクタ](https://learn.microsoft.com/ja-jp/security-exposure-management/servicenow-data-connector)」を参照してください。

### 2025 年 9 月

#### 機密ドキュメントとの対話に基づいて分類された重要な資産 (Purview eDLP)

Microsoft セキュリティ露出管理 Microsoft Purview Endpoint Data Loss Prevention (eDLP) と統合され、機密性の高いドキュメントとの対話に基づいて重要な資産を自動的に識別および分類できるようになりました。 この新しい機能では、機密性の高いドキュメントにアクセスするエンドポイントが自動的に高重要度としてタグ付けされる動的重要度の再分類が導入されます。

主な機能には以下のものがあります。

- **動的再分類**:機密コンテンツにアクセスする際、エンドポイントは自動的に高重要度に昇格されます
- **自動復帰**:センシティブコンテンツに関する5日間連続の非アクティブ後、資産分類が基準値に戻る
- **標準搭載の検出**: 3種類のPurview Classifier機密情報タイプに対応した組み込み検出ルール
    - Azure Document DB の認証キー
    - Azure Redis Cache の接続文字列
    - Azure ストレージ アカウント キー
- **可視性の向上**:重要な資産が Microsoft Defender XDR エクスペリエンス全体に表示され、セキュリティ態勢管理が改善されます。

この統合により、Purview と Microsoft Defender ポータルの間のエクスペリエンスを組み合わせて、重要な資産を分類し、重要な事前分析情報を収集するための最初のオファリングが提供されます。

詳細については、「 [定義済みの分類](https://learn.microsoft.com/ja-jp/security-exposure-management/predefined-classification-rules-and-levels)」を参照してください。

#### 影響範囲分析

ブラスト半径分析は、インシデント調査エクスペリエンスに統合された高度なグラフ視覚化です。 Microsoft Sentinel データ レイクとグラフ インフラストラクチャに基づいて構築され、選択したノードから、ユーザーのアクセス許可をスコープとする定義済みの重要なターゲットへの伝達パスを示す対話型グラフが生成されます。

詳細については、「 [ブラスト半径解析](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents?branch=release-preview-sentinel-graph#blast-radius-analysis)」を参照してください。

#### 新しいデータ コネクタ

Wiz と Palo Alto Prisma 用の新しいデータ コネクタが追加されました。 これらのコネクタを使用すると、主要なクラウド セキュリティ プラットフォームからMicrosoft セキュリティ露出管理に脆弱性と資産データをシームレスに統合できるため、環境の可視性とコンテキストが強化されます。

詳細については、以下を参照してください:

- [Wiz データコネクター](https://learn.microsoft.com/ja-jp/security-exposure-management/wiz-data-connector)
- [Palo Alto Prisma データコネクター](https://learn.microsoft.com/ja-jp/security-exposure-management/palo-alto-prisma-data-connector)

#### 新しい定義済み分類

次の定義済みの **デバイス** 分類規則が重要な資産の一覧に追加されました。

| 分類 | 説明 |
| --- | --- |
| SharePoint Server | SharePoint サーバーは、チーム間でのコンテンツ管理、コラボレーション、ドキュメント共有のセキュリティ保護を担当します。 organization内でイントラネット ポータルとエンタープライズ検索をホストします。 侵害により、機密情報への不正アクセスやコンテンツ サービスの中断につながる可能性があります。 |
| Microsoft Entra ID クラウド同期 | Microsoft Entra ID Cloud Sync エージェントは、軽量インフラストラクチャを使用してオンプレミスのディレクトリ データを Microsoft Entra ID テナントに同期する役割を担います。 侵害によって ID 同期が中断され、認証の問題や潜在的なセキュリティ侵害が発生する可能性があります。 |

Microsoft Entra IDクラウド同期は、Microsoft Entra ID Connect と共に導入されました。 どちらも ID 同期をサポートしていますが、Microsoft Entra ID Connect はオンプレミスの Active Directoryを使用したハイブリッド環境向けに設計されていますが、Microsoft Entra ID Cloud Sync では、クラウド専用のセットアップ用に最適化された軽量のクラウドネイティブ ソリューションが提供されます。

さらに、SharePoint デバイス ロールを使用できるようになりました。最近の脆弱性イベントに対応して導入されました。 このロールにより、SharePoint 関連の資産の追跡と管理が強化されます。

詳細については、「 [定義済みの分類](https://learn.microsoft.com/ja-jp/security-exposure-management/predefined-classification-rules-and-levels)」を参照してください。

#### AzureAdConnectServer から EntraConnectServer への移行

従来の Azure AD Connect 資産ルールは、重要な資産から削除されました。 関連付けられているデバイス ロール AzureADConnectServer は、2025 年 12 月に非推奨となる予定です。 コンプライアンスと可視性を維持するために、関連するすべてのカスタム ルールが新しいデバイス ロール EntraConnectServer を使用するように移行されていることを確認します。

詳細については、「 [定義済みの分類](https://learn.microsoft.com/ja-jp/security-exposure-management/predefined-classification-rules-and-levels)」を参照してください。

#### 洗練された攻撃パス エクスペリエンス

クラウド攻撃パスは、攻撃者が貴社の組織を侵害するために悪用する可能性のある、現実に存在し、外部から引き起こされるリスクを示すようになりました。これにより、不要な情報に惑わされることなく、より迅速に対応できるようになります。 パスは、外部エントリ ポイントと、攻撃者がビジネス クリティカルなターゲットに到達する環境を通じてどのように進行できるかに焦点を当てるようになりました。

オンプレミス攻撃パスは、エンドゲーム アセット（ドメイン管理者、エンタープライズ管理者、Administrators、またはドメイン コントローラー）に到達すると、自動的に終了します。 これらの資産は、侵害された場合に完全なドメイン制御を提供します。 オンプレミス インフラストラクチャの攻撃パス リスクの視覚化と優先順位付けにより、一貫性のある明確さが提供され、セキュリティ チームは影響の大きいシナリオに集中し、ノイズを減らすことができます。

この変更により、セキュリティ チームが最も重要なリスクを安心して軽減できるように、明確さ、焦点、優先順位付けが強化されます。

詳細については、このブログの「[攻撃パスの絞り込み: 現実世界の悪用可能な脅威の優先順位付け](https://techcommunity.microsoft.com/blog/securityexposuremanagement/refining-attack-paths-prioritizing-real-world-exploitable-threats/4454051)」を参照してください。

詳細については、「[攻撃パスの概要」および「攻撃パスの](https://learn.microsoft.com/ja-jp/security-exposure-management/work-attack-paths-overview)[確認」を参照](https://learn.microsoft.com/ja-jp/security-exposure-management/work-attack-paths-overview)してください。

### 2025 年 5 月

#### エクスポージャー管理との外部アタックサーフェス管理の統合を強化

この新しい統合により、Microsoft Defender 外部攻撃面管理 (MDEASM) の詳細な外部攻撃対象データを露出管理に組み込むことができます。 これにより、外部攻撃 Surface イニシアチブ ページ内で直接包括的なリスクの概要が提供され、外部からの露出をより効果的に特定して削減するのに役立ちます。 さらに、グラフの探索をサポートし、ユーザーが資産と脆弱性の関係をシームレスに分析できるようにします。

詳細については、「 [外部攻撃の表面管理イニシアチブ](https://learn.microsoft.com/ja-jp/security-exposure-management/external-attack-surface-management-initiative)」を参照してください。

#### デバイス グループスコーピングのサポートの強化

露出管理内のスコープを設定するデバイス グループが拡張されました。 この更新プログラムは、割り当てられたスコープに基づいて影響を受けるデバイスの一覧をフィルター処理する既存の機能を強化し、推奨事項でセキュリティ メトリックと公開されたエンティティに拡張します。 この機能強化により、イニシアチブ スコア、メトリックの進行状況、セキュリティ イベント、履歴分析情報が計算され、特定のユーザー スコープに従って表示されるようになります。 その結果、[概要] ページを含めて表示されるデータは、指定したスコープに合わせて調整されます。

また、Microsoft Defender 脆弱性の管理 エクスペリエンスで既に利用できるデバイス グループ フィルターもサポートします。 このフィルターを使用すると、エンド ユーザーはアクセス スコープ内でビューを絞り込み、必要に応じて特定のデバイスに集中できます。 ユーザーの選択に基づいてフィルターが調整されると、関連するすべてのデータがそれに応じて更新されます。

注:

デバイス グループのスコープ機能は、エンドポイント デバイスに関連付けられているデータにのみ適用されます。

詳細については、[セキュリティ イニシアチブの確認に関するページ](https://learn.microsoft.com/ja-jp/security-exposure-management/initiatives)を参照してください。

### 2025 年 3 月

#### 新しい定義済み分類

次の定義済みの **ID** 分類ルールが重要な資産の一覧に追加されました。

| 分類 | 説明 |
| --- | --- |
| シニア エグゼクティブ (テクノロジ) | この規則は、テクノロジの分野で上級幹部として分類される ID に適用されます。 |
| シニア エグゼクティブ (財務) | このルールは、Finance の分野で上級エグゼクティブとして分類される ID に適用されます。 |
| シニア エグゼクティブ (オペレーション) | このルールは、Operations の分野で上級幹部として分類される ID に適用されます。 |
| シニア エグゼクティブ (マーケティング) | このルールは、マーケティングの分野で上級エグゼクティブとして分類される ID に適用されます。 |
| シニアエグゼクティブ(情報) | この規則は、情報の分野で上級幹部として分類される ID に適用されます。 |
| 上級エグゼクティブ (執行) | この規則は、実行の分野で上級幹部として分類される ID に適用されます。 |
| シニアエグゼクティブ(人事) | このルールは、[リソース] の分野で上級幹部として分類される ID に適用されます。 |
| セキュリティ運用管理ユーザー | このルールは、organization内の脅威を構成、管理、監視、対応するセキュリティ操作管理者ユーザーに適用されます。 |

詳細については、「[定義済みの分類](https://learn.microsoft.com/ja-jp/security-exposure-management/predefined-classification-rules-and-levels)」を参照してください。

### 2025 年 2 月

#### 新しい定義済み分類

次の定義済みの分類規則が重要な資産の一覧に追加されました。

| 分類 | 説明 |
| --- | --- |
| 操作数が非常に多い Azure Key Vault | この規則では、大量の操作が発生する Key Vault Azureを識別して分類し、クラウド環境内での重要度を示します。 |
| セキュリティ運用管理者デバイス | この規則は、セキュリティ運用管理に不可欠であり、サイバー脅威のリスクが高いorganization内のセキュリティを構成、管理、監視するために使用される重要なデバイスに適用されます。 不正アクセスを防ぐためのトップレベルのセキュリティ対策が必要です。 |

詳細については、「[定義済みの分類](https://learn.microsoft.com/ja-jp/security-exposure-management/predefined-classification-rules-and-levels)」を参照してください。

### 2025 年 1 月

#### メトリクスの強化

メトリックが強化され、進行状況バーを使用して露出レベルが向上し、左から右へ、0% (高い露出を示す) から 100% (露出がないことを示す) に進んでいます。

さらに、メトリックの重みは、イニシアチブに対するメトリックの重要性に基づいて、高、中、または低として表示されるようになりました。 重みは、許容されるリスクとして定義することもできます。

詳細については、「[メトリックの操作](https://learn.microsoft.com/ja-jp/security-exposure-management/exposure-insights-overview#working-with-metrics)」を参照してください。

### 2024 年 12 月

#### 新しい定義済み分類

次の定義済みの分類規則が重要な資産の一覧に追加されました。

| 分類 | 説明 |
| --- | --- |
| ロックされた Azure Kubernetes Service クラスター | この規則は、ロックによって保護Azure Kubernetes Serviceクラスターに適用されます。 |
| Premium レベル Azure Kubernetes Service クラスター | このルールは、Premium レベルAzure Kubernetes Serviceクラスターに適用されます。 |
| 複数のノードを持つクラスターのAzure Kubernetes Service | この規則は、複数のノードを持つAzure Kubernetes Serviceクラスターに適用されます。 |
| 複数のノードを持つ Azure Arc Kubernetes クラスター | このルールは、複数のノードを持つ arc クラスター Azureに適用されます。 |

詳細については、「[定義済みの分類](https://learn.microsoft.com/ja-jp/security-exposure-management/predefined-classification-rules-and-levels)」を参照してください。

#### Microsoft Defender ポータルでの統合セキュリティ操作用の新しいドキュメント ライブラリ

統合セキュリティ操作に関する一元化[されたドキュメントは、Microsoft Defender ポータルで確認できます](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)。 Defender ポータルには、Microsoft Sentinel、Microsoft Defender XDR、Microsoft セキュリティ露出管理、およびジェネレーティブ AI の完全な機能がまとめられます。 統合セキュリティ操作に使用できる機能について説明し、デプロイの計画を開始します。

### 2024 年 11 月

#### Microsoft セキュリティ露出管理の一般提供のお知らせ

Microsoft セキュリティ露出管理の一般提供についてお知らせします。 この強力なツールは、組織が最も重要な露出に集中し、迅速に行動するのに役立ちます。 デジタル資産全体にセキュリティ分析情報を統合することで、リスク態勢の包括的なビューを提供し、より迅速で情報に基づいた意思決定を可能にして、攻撃者が悪用する前に露出を減らすことができます。

この GA リリースでは、継続的脅威露出管理 (CTEM) プログラムを構築して強化し、デジタル環境全体のリスクを継続的に特定、優先順位付け、軽減できるようになりました。

#### 攻撃パスの機能強化

###### **ハイブリッド攻撃経路: オンプレミスからクラウドへ**

現在、オンプレミス環境から発生し、クラウド インフラストラクチャに侵入するハイブリッド攻撃パスの検出と視覚化がサポートされるようになりました。 攻撃パスの新しい **Type 列** が導入され、オンプレミスとクラウドの環境間、またはその逆のハイブリッド パスのサポートが表示されます。 この機能により、セキュリティ チームは次の機能を利用できます。

- **クロス環境間の攻撃ベクターを特定する:** オンプレミス環境の脆弱性を、クラウド上の資産を標的にするためにどのように活用できるかをご覧ください。
- **効果的な修復の優先順位をつける:** ハイブリッドインフラから生じる重要なクラウド資産への潜在的なリスクを明確に把握しましょう。
- **ハイブリッド防御戦略を強化する:** これらの洞察を活用して、オンプレミスとクラウドの両方のセキュリティ体制を強化しましょう。

この機能は、相互接続された攻撃パスをエンドツーエンドで可視化することで、ハイブリッド環境のセキュリティ保護において重要なギャップを埋めます。

###### **DACLベースのパス解析**

攻撃パスの計算で**随意アクセス制御リスト (DACL)**のサポートが追加され、グループベースのアクセス許可を組み込むことで、潜在的な攻撃パスをより正確に反映できるようになりました。 この機能強化により、Defender は次のことが可能になります。

- アクセス許可の構造に関連するリスクに対処する場合は、情報に基づいた意思決定を行います。
- 攻撃者と同じ方法で環境内のリスクを表示する
- 環境を重大なリスクにさらしている、比較的容易に改善可能なボトルネックを特定する

詳細については、「[攻撃パスの確認](https://learn.microsoft.com/ja-jp/security-exposure-management/work-attack-paths-overview)」を参照してください。

#### 外部データ コネクタ

データ統合機能を強化するために、新しい外部データ コネクタを導入し、他のセキュリティ ベンダーからのセキュリティ データをシームレスに取り込むことができます。 これらのコネクタを介して収集されたデータは、露出グラフ内で正規化され、デバイス インベントリの強化、リレーションシップのマッピング、包括的な攻撃面の可視性のための新しい攻撃パスの表示が行われます。 これらのコネクタは、さまざまなソースからのセキュリティ体制データを統合するのに役立ち、セキュリティ体制の包括的なビューを提供します。

詳細については、「 [データ コネクタの概要](https://learn.microsoft.com/ja-jp/security-exposure-management/overview-data-connectors)」を参照してください。

#### インベントリマップと攻撃面マップで使用可能な検出ソース

デバイス インベントリと攻撃 Surface マップに、検出された各資産のデータ ソースが表示されるようになりました。 この機能では、Microsoft や Tenable や ServiceNow CMDB などの外部コネクタなど、各資産を報告したツールまたは製品の概要を示します。 インベントリで、[ **検出ソース]** 列を使用して、レポート ソースによってデバイスをフィルター処理します。 **[攻撃サーフェス マップ] で**、[レイヤー] オプションを使用して **[探索ソース]** ビュー**を**切り替えます。 高度なハンティングを使用して、**デバイス情報**テーブルの**検出ソース**に対してクエリを実行することもできます。

外部ソースからのデータの理解の詳細については、「[データ コネクタから値を取得する](https://learn.microsoft.com/ja-jp/security-exposure-management/value-data-connectors)」を参照してください。

#### OT セキュリティ イニシアチブ

新しいOTセキュリティイニシアチブは、OT環境全体のリスクを特定、監視、軽減するための強力なツールを実践者に提供し、運用の信頼性と安全性の両方を確保します。 このイニシアチブは、物理サイト全体のデバイスを特定し、関連するリスクを評価し、OT システムに対してより迅速かつ効果的な保護を提供することを目的としています。

詳細については、「[セキュリティ イニシアチブを確認](https://learn.microsoft.com/ja-jp/security-exposure-management/initiatives)する」を参照してください。

#### Microsoft セキュリティ露出管理は、Microsoft Defender統合ロールベースのアクセス制御 (RBAC) でサポートされるようになりました

Microsoft Security Exposure Management へのアクセス制御を、専用かつきめ細かなアクセス許可を備えた Microsoft Defender の統合ロールベースのアクセス制御 (RBAC) アクセス許可モデルを使用して管理できるようになりました。

この新機能により、管理者は、引き続きサポートされ必要に応じて使用できる Microsoft Azure Entra ID ロールではなく、最小特権アクセスのアプローチを使用して、ポスチャ管理者に Exposure Management のデータとエクスペリエンスへのアクセス権を付与できます。

Microsoft Defender の統合 RBAC アクセス許可モデルを使用した Microsoft Security Exposure Management のアクセス管理の詳細については、「[前提条件とサポート](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites)」を参照してください。

Microsoft Defender 統合 RBAC で新しいカスタム ロールを作成する方法の詳細については、[Microsoft Defender 統合 RBAC でカスタム ロールを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles)を参照してください。

#### コンテンツのバージョン管理に関する通知

Microsoft セキュリティ露出管理の新しいバージョン管理機能では、今後のバージョンの更新に関するプロアクティブな通知が提供され、ユーザーは予想されるメトリックの変更とそれに関連するイニシアチブへの影響を詳細に把握できます。 専用のサイド パネルには、リリース予定日、Microsoft Security Exposure Management の新機能、現在および新しいメトリック値、関連するイニシアチブ スコアの変更など、各更新プログラムに関する包括的な詳細が表示されます。 さらに、ユーザーはプラットフォーム内の更新プログラムに関する直接フィードバックを共有できるため、ユーザーのニーズに対する継続的な改善と応答性を高めることができます。

露出分析情報の詳細については、「[概要 - 露出分析情報](https://learn.microsoft.com/ja-jp/security-exposure-management/exposure-insights-overview)」を参照してください。

#### メトリックの露出履歴

ユーザーは、資産公開の変更の詳細を確認することで、メトリックの変更を調査できます。 イニシアチブの **[履歴** ] タブで特定のメトリックを選択すると、公開が追加または削除された資産の一覧が表示され、時間の経過と共に露出の変化をより明確に把握できます。

詳細については、「[イニシアティブ履歴の確認」を](https://learn.microsoft.com/ja-jp/security-exposure-management/exposure-insights-overview#reviewing-initiative-history)参照してください。

#### SaaS セキュリティ イニシアチブ

SaaS セキュリティ イニシアチブでは、SaaS のセキュリティ カバレッジ、正常性、構成、パフォーマンスを明確に確認できます。 複数のドメインにまたがるメトリックを通じて、セキュリティ マネージャーは SaaS のセキュリティ体制について高度な理解を得ることができます。

詳細については、「[SaaS セキュリティ イニシアチブ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/saas-security-initiative)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/wiz-data-connector"} -->
## Microsoft Security Exposure Management の Wiz データ コネクタ - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/wiz-data-connector
- Summary: Microsoft セキュリティ露出管理で Wiz データ コネクタを設定する方法について説明します。

Microsoft Security Exposure Management のデータコネクタは現在プレビュー中です。 一般提供時の価格を含む詳細は、「 [データコネクタの概要](https://learn.microsoft.com/ja-jp/security-exposure-management/overview-data-connectors)」を参照してください。

Important

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載されている情報に関して、明示または黙示を問わず、一切の保証を行いません。

Wiz と統合するには、認証エンドポイント URL と、Wiz サービス アカウントを使用して生成された有効なクライアント ID とクライアント シークレットを指定する必要があります。

注:

露出管理でデータ コネクタで使用する専用ユーザーを作成することをお勧めします。

### Wiz の構成

まず、認証エンドポイント URL、クライアント ID、クライアント シークレットを取得するために必要なアクセス許可を持つサービス アカウントを作成する必要があります。

注:

サービス アカウントを作成するには、サービス アカウントに対する書き込み (W) アクセス許可を持つ Wiz ユーザーとしてログインする必要があります。 プロジェクト スコープのロールは、自身のプロジェクトでのみサービス アカウントを作成できます。

#### サービス アカウントを追加する

1. &gt;  &gt; ページに移動し、[**サービス アカウントの追加**] を選択します。
2. アカウントのわかりやすい **名前** を入力します。
3. 追加するサービス アカウントの種類を選択 **します** 。 **カスタム統合 (GraphQL API)** である必要があります
4. ドロップダウン リストから最大 50 個のプロジェクトを選択するだけで、特定のプロジェクトへのアクセスを制限できます。 選択するプロジェクトがわからない場合は、空のままにすることをお勧めします。
5. サービス アカウントの **有効期限** は設定できますが、空のままにしておくことをお勧めします。
6. **API スコープ**を **グラフ リソースの読み取り** と **脆弱性の読み取り** に設定する

    注:

    少なくとも、サービス アカウントには、[グラフ リソースの読み取り] と [脆弱性の読み取り] のアクセス許可が必要です。 コネクタをさらに開発すると、より多くのデータが取得される可能性があるため、読み取り:すべてのアクセス許可をお勧めします。
7. [ **サービス アカウントの追加] を選択します**。 [シークレット資格情報] ダイアログには、新しく作成されたサービス アカウントのクライアント ID とクライアント シークレットが表示されます。
8. クライアント ID とクライアント シークレットを、パスワード管理ツールなどの安全な場所にコピーします。
9. [**完了**] を選択します。

#### 認証エンドポイント URL を取得する

1. Wiz ポータルの右上にある [**プロファイル**] &gt;**[テナント情報**[ダイレクト\] リンク](https://app.wiz.io/tenant-info/general)を選択します
2. `API Endpoint URL` - 以下の形式のエンドポイントをコピーします: `https://api.<TENANT_DATA_CENTER>.app.wiz.io/`

### 露出管理で Wiz 接続を確立する

露出管理で Wiz との接続を確立するには、次の手順に従います。

1. [露出管理] ナビゲーションから [\[データ コネクタ](https://security.microsoft.com/exposure-data-connectors) ] を開き、[Wiz] タイルで [ **接続** ] を選択します。
2. Wiz 認証データを入力し、[ **接続**] を選択します。

### 取得されたデータ

Wiz コネクタは、コンピューティング デバイス上のデータを取得します。 このデータには、仮想マシンとクラウド リソース、およびこれらの資産に関する Wiz からの脆弱性の検出と構成データが含まれます。 また、ネットワークと構成の情報を取得して、それらのデバイスを識別します。

| **カテゴリ** | **プロパティ** |
| --- | --- |
| **資産/デバイス** | - クラウド プロバイダー情報- ネットワーク インターフェイス- IP アドレス- 仮想マシンのプロパティ (デバイス名、クラウド プロバイダー ID)- オペレーティング システムの詳細- 高い特権または管理特権を持つ- インターネットに公開されている、またはインターネット向けである- 機密データが含まれています- インスタンスの種類- コンテナー ホストである- 一時的である- isManaged-タグ- Wiz プロジェクト- 初回確認- 最終表示日- Wiz のクリティカル度 |
| **脆弱性の発見** | Wiz は、取り込む資産に関する一般的な脆弱性と公開 (CVE) の結果を取得します。 |

### Wiz データ コネクタのトラブルシューティング

Wiz コネクタを構成するときに発生する可能性がある一般的な問題と、それらを解決する方法に関する提案を次に示します。

| **エラータイプ** | **対処方法** |
| --- | --- |
| **エラーコード401**:認証失敗 | 承認エラーは、資格情報が正しくないか、Wiz データにアクセスするための十分なアクセス許可がない可能性があることを示します。 資格情報を確認し、正しく有効であることを確認します。 また、資格情報に必要なアクセス許可が付与されていることを確認してください。 適切なスコープを割り当てる方法の詳細については、「Wiz 構成」セクション を参照してください。 クライアント ID とクライアント シークレットを使用して認証エンドポイントをテストすることで、資格情報を検証できます。 |
| **エラーコード403:** アクセス禁止エラー | このエラーは、指定された資格情報に、要求された API を実行するために必要なアクセス許可がないことを示します。 「構成」セクションの説明に従って、適切なアクセス許可で資格情報を更新します。 少なくとも "グラフ リソースの読み取り" と "脆弱性の読み取り" アクセス許可があることを確認します。 |
| **エラーコード 404:** Not found エラー | このエラーは、要求されたエンドポイントに到達できなかったことを示します。 Wiz 認証エンドポイント URL が正しいことを確認します。詳細については、「 構成」セクション を参照してください。 |
| **エラーコード429** 「リクエストが多すぎます」 | システムは、構成された外部プロバイダーからデータを定期的にプルします。これは、同時要求の数に制限がある可能性があります。 コネクタの専用サービス アカウントを作成すると、この制限に達するのを避けるのに役立ちます。 |
| '一時切断' または '一時エラー' エラー メッセージ | このエラー メッセージが追加情報なしで表示される場合は、コネクタの構成 (認証エンドポイントの URL と資格情報) を確認します。 構成が有効で、問題が単独で解決されない場合は、サポートにお問い合わせください。 |
| 取り込んだデータ内に、自分のアセットや Wiz が報告した脆弱性が表示されません | Wiz コネクタによって取得される予想されるデータの説明については、「 取得 されたデータ」を参照してください。 まだデータが見つからない場合は、サポートにお問い合わせください。 |
| Exposure Management コネクタが Wiz にアクセスできるようにするには、Wiz で許可する IP アドレスを構成する必要があります | 許可リストに追加する IP のセットを追加する方法については、「許可 [リストの IP アドレス」を](https://learn.microsoft.com/ja-jp/security-exposure-management/configure-data-connectors#allowlist-ip-addresses)参照してください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"security-exposure-management/work-attack-paths-overview"} -->
## Microsoft Security露出管理で攻撃パスを操作する - Microsoft Security Exposure Management

- Source: https://learn.microsoft.com/ja-jp/security-exposure-management/work-attack-paths-overview
- Summary: Microsoft Security露出管理で攻撃パスを特定、確認、修復する方法について説明します。

Microsoft Security露出管理は、会社の攻撃面と露出リスクを管理するのに役立ちます。 攻撃パスは、資産と手法を組み合わせて、攻撃者が作成してorganizationのエントリ ポイントから[重要な資産](https://learn.microsoft.com/ja-jp/security-exposure-management/critical-asset-management)に取得できるエンドツーエンドのパスを表示します。

注:

Azure ポータルで**Microsoft Defender for Cloud**を使用する場合、Defender for Cloudにはクラウド専用環境向けの専用の攻撃パス分析エクスペリエンスもあります。 Microsoft Defender for Cloudの[セキュリティ エクスプローラーと攻撃パスを](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/concept-attack-path)参照してください。 この記事で説明するエクスペリエンスでは、Microsoft Defender ポータルのクロスワークロード攻撃パス (エンドポイント、クラウド、ハイブリッド) について説明します。

注:

攻撃パスの値は、ソースとして使用されるデータに基づいて増加します。 使用可能なデータがない場合、またはデータがorganizationの環境を反映していない場合は、攻撃パスが表示されない可能性があります。 ワークロードに対してライセンスが統合され、攻撃パスに表されていない場合、または重要な資産を完全に定義していない場合は、攻撃パスが完全に代表されない可能性があります。

エクスペリエンスでは探索的なシナリオではなく、差し迫った脅威に焦点を当てているので、空の [攻撃パス] ページが表示されることがあります。

### 攻撃パスのしくみ

- **攻撃パスの生成**: セキュリティ露出管理は、資産とワークロード間で収集されたデータに基づいて攻撃パスを自動的に生成します。 攻撃シナリオをシミュレートし、攻撃者が悪用する可能性のある脆弱性と弱点を特定します。 主要なデータ ソースには、デバイスとエンドポイントのデータの[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)、脆弱性コンテキストの[Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/)、およびクラウド資産データのMicrosoft Defender for Cloud。
    - ポータルに表示される攻撃パスの数は、IT 環境の動的な性質により変動する可能性があります。 当社のシステムは、各顧客の環境のリアルタイム条件に基づいて攻撃パスを動的に生成します。 資産の追加または削除、構成の更新、コンピューターからのユーザーのログオン/オフ、グループへのユーザーの追加または削除、新しいネットワーク セグメント化またはセキュリティ ポリシーの実装などの変更は、特定された攻撃パスの数と種類に影響を与える可能性があります。
    - このアプローチにより、提供するセキュリティ体制が最新の環境状態を正確かつ反映し、今日の IT 環境で必要な機敏性に対応できます。
- **攻撃パスの可視性**: 攻撃パス グラフ ビューでは [、エンタープライズ露出グラフ](https://learn.microsoft.com/ja-jp/security-exposure-management/cross-workload-attack-surfaces)データを使用して攻撃パスを視覚化し、潜在的な脅威がどのように展開されるかを理解します。
    - 各ノードとコネクタ アイコンにカーソルを合わせると、攻撃パスの構築方法に関する追加情報が表示されます。 たとえば、TLS/SSL キーを含む初期仮想マシンから、ストレージ アカウントへのアクセス許可まで。
    - [エンタープライズ 露出マップ](https://learn.microsoft.com/ja-jp/security-exposure-management/enterprise-exposure-map)は、攻撃パスを視覚化する方法を拡張します。 他のデータと共に、複数の攻撃パスとチョーク ポイント、グラフにボトルネックを作成するノード、または攻撃パスが収束するマップを示します。 露出データを視覚化し、リスクにさらされている資産と、フォーカスの優先順位を確認できます。
- **セキュリティに関する推奨事項**: 潜在的な攻撃パスを軽減するための実用的な推奨事項を取得します。
- **チョーク ポイント**: 攻撃パス ダッシュボードでは、複数の攻撃パスが交差する重要な資産が強調表示され、重要な脆弱性として識別されます。
    - **識別**: 攻撃パス ダッシュボードでチョーク ポイントの一覧を表示します。
    - **グループ化**: セキュリティ露出管理は、複数の攻撃パスが重要な資産への途中で流れたり交差したりするチョーク ポイント ノードをグループ化します。
    - **戦略的軽減**策: チョーク ポイントの可視性を使用すると、これらの重要なポイントをセキュリティで保護することで、複数の攻撃パスに対処して、戦略的に軽減作業に集中することができます。
- **ブラスト半径**: ユーザーがチョーク ポイントから最もリスクの高いパスを視覚的に探索できます。 1 つの資産の侵害が他の資産にどのように影響するかを示す詳細な視覚化が提供され、セキュリティ チームは攻撃の広範な影響を評価し、軽減戦略をより効果的に優先順位付けできます。

### クラウドとオンプレミスの攻撃パス

#### クラウド攻撃パス

クラウド攻撃パスは、外部からの露出から始まり、環境内の有意義な影響に向かって進み、敵対者が環境内を横方向に移動するために悪用できるルートを示しています。 セキュリティ チームは、敵対者がorganizationを侵害するために使用できる外部主導の悪用可能な脅威に焦点を当て、攻撃面全体の実際のリスクを視覚化し、優先順位を付けるのに役立ちます。 Defender ポータルでの Defender for Cloud の統合により、クラウド攻撃パスは、Azure、AWS、GCP 環境全体で強化された視覚化と分析機能を提供します。

クラウド攻撃パスは、実際の外部主導の悪用可能なリスクを反映しており、ノイズをカットして迅速に行動するのに役立ちます。 パスは、外部エントリ ポイントと、ビジネス クリティカルなターゲットに到達する環境を介して攻撃者がどのように進行できるかに焦点を当てています。

**包括的なクラウド カバレッジ**: 攻撃パスは、ストレージ アカウント、コンテナー、サーバーレス環境、保護されていないリポジトリ、アンマネージド API、AI エージェントなど、幅広いクラウド リソースをカバーするようにクラウド脅威検出を拡張します。 各攻撃パスは、公開されたエンドポイント、誤って構成されたアクセス設定、資格情報の漏洩などの実際の悪用可能な脆弱性から構築され、特定された脅威に本物のリスク シナリオが確実に反映されます。

**高度な検証**: クラウド構成データを分析し、アクティブな到達可能性スキャンを実行することで、環境外から露出にアクセスできるかどうかを検証し、誤検知を減らし、実際と実行可能の両方の脅威を強調します。

#### オンプレミスの攻撃パス

攻撃パスがゲーム終了アセット (ドメイン管理者、エンタープライズ管理者、管理者、またはドメイン コントローラー) に到達すると、自動的に終了するようになりました。 これらの資産は、侵害された場合に完全なドメイン制御を提供します。 オンプレミス インフラストラクチャの攻撃パス リスクの視覚化と優先順位付けにより、一貫性のある明確さが提供され、セキュリティ チームは影響の大きいシナリオに集中し、ノイズを減らすことができます。

注:

オンプレミスの攻撃パスの場合、同じビューに直接関連付けられた推奨事項なしで攻撃パスが強調表示されている場合があります。 これらのシナリオでは、攻撃パスは引き続き監視されたリスク信号に基づいて生成されますが、デバイス関連の脆弱性とセキュリティに関する推奨事項は、攻撃パスに関係する特定のデバイスの **デバイス エクスペリエンス** で引き続き使用できます。

### 前提条件

- 攻撃パスを操作するために[必要なアクセス許可を確認](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites#permissions)します。
- 攻撃パスの値は、ソースとして使用されるデータに基づいて増加します。 使用可能なデータがない場合、またはデータがorganizationの環境を反映していない場合は、攻撃パスが表示されない可能性があります。 攻撃パスが完全に代表的でない場合があります。
    - 攻撃パスに統合され、表示されるワークロード用のライセンスが定義されていない場合。
    - 重要な資産を完全に定義していない場合。
- 攻撃パスが探索的なシナリオではなく、実際の外部主導の悪用可能な脅威に焦点を当てているので、空の [Cloud Attack Path]\(クラウド攻撃パス\) ページが表示される場合があります。 これにより、ノイズを減らし、差し迫ったリスクに優先順位を付けるのに役立ちます。

### 攻撃パスダッシュボード

ダッシュボードには、環境内で特定されたすべての攻撃パスの概要が表示されます。 これにより、セキュリティ チームは、特定されたパスの種類、上位のエントリ ポイント、ターゲット資産などについて貴重な分析情報を得ることができます。これにより、リスク軽減の取り組みに効果的に優先順位を付けるのに役立ちます。 概要には、次のものが含まれます。

- 時間の経過に伴う攻撃パスのグラフ
- トップ チョーク ポイント
- 主な攻撃パスのシナリオ
- 上位のターゲット
- 主なエントリポイント

[Image: 攻撃パス ダッシュボードのスクリーンショット]

### 攻撃パスを表示する

1. [攻撃パス](https://security.microsoft.com/attack-paths) ダッシュボードから、または攻撃**対象領域**&gt;攻撃パスを選択して、攻撃パスに**アクセスします**。

    [Image: 攻撃パスの一覧のスクリーンショット]
2. 攻撃パスの表示方法を変更するには、列見出しを選択してその列で並べ替えます。

### グループ攻撃パス

**攻撃パス名**、**エントリ ポイント**、**エントリ ポイントの種類**、ターゲットの**種類**、**リスク レベル**、**状態**、**ターゲットの重要度**、またはターゲットでグループ化する**グループ**を選択**します**。

### チョーク ポイントとブラスト半径を表示する

1. **[チョーク ポイント**] タブに移動して、攻撃パス ダッシュボードのチョーク ポイントの一覧を表示します。 これらのチョーク ポイントに焦点を当てることで、影響の大きい資産に対処することでリスクを軽減できるため、攻撃者がさまざまなパスを進むのを防ぐことができます。
2. チョーク ポイントを選択してサイド パネルを開き、[ **ブラスト半径の表示**] を選択し、チョーク ポイントから攻撃パスを調べます。 ブラスト半径は、1 つの資産の侵害が他の資産に与える影響を示す詳細な視覚化を提供します。 これにより、セキュリティ チームは攻撃の広範な影響を評価し、軽減戦略をより効果的に優先順位付けできます。

[Image: チョーク ポイントとブラスト半径のスクリーンショット]

[Image: 攻撃マップ上のチョーク ポイントのスクリーンショット]

### 攻撃パスを調べる

1. 特定の攻撃パスを選択して、悪用される可能性のある脆弱性をさらに調べます。
2. **[攻撃パス**] グラフで、ノードまたはエッジ (コネクタ) アイコンの上にマウス ポインターを合わせると、攻撃パスの構築方法に関する追加情報が表示されます。 Defender ポータルにDefender for Cloudを統合すると、複数の環境にまたがる攻撃パスが表示される場合があります。たとえば、侵害されたクラウド VM から始まり、関連付けられた ID をピボットしてオンプレミスのドメイン コントローラーに到達する攻撃パスなどです。 ポータルでは、これらのハイブリッド パスがグラフ ビューに表示され、各ノードを選択して詳細を確認し、パスに沿った各露出に対する修復手順を実行できます。

[Image: 攻撃パス グラフの詳細画面のスクリーンショット。]

### 推奨事項を確認する

1. [推奨事項] タブ **を** 選択して、特定された攻撃パスを軽減するためのアクション可能な推奨事項の一覧を表示します。
2. 見出しで推奨事項を並べ替えるか、特定の推奨事項を選択して推奨事項画面を開きます。
3. 推奨事項の詳細を確認し、[ **管理** ] を選択して、適切なワークロード インターフェイスの推奨事項を修復します。

注:

オンプレミスの攻撃パスの場合、同じビューに直接関連付けられた推奨事項なしで攻撃パスが強調表示されている場合があります。 これらのシナリオでは、攻撃パスは引き続き監視されたリスク信号に基づいて生成されますが、デバイス関連の脆弱性とセキュリティに関する推奨事項は、攻撃パスに関係する特定のデバイスのデバイス エクスペリエンスで引き続き使用できます。

### 露出マップで攻撃パス資産を表示する

1. **[攻撃対象領域**&gt;**アタッチ パス**&gt;**グラフ**&gt;**マップの表示]** を選択します。

    また、 **Map** から攻撃パス内の資産を検索して選択して選択することもできます。 または、**デバイス インベントリ**からアセットから **[マップで表示**] を選択します。
2. 必要に応じて接続を調べる。
<!-- /MSL-PAGE -->
