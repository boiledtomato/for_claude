# Microsoft Learn — Microsoft Entra / ID ガバナンス (PIM・アクセスレビュー等) (part 3)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 65

---

<!-- MSL-PAGE {"url":"entra/id-governance/identity-governance-applications-prepare"} -->
## 環境内のアプリケーションへのアクセスを制御する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-prepare
- Summary: Microsoft Entra ID ガバナンス を使うと、セキュリティや従業員の生産性に対する組織のニーズと、適切なプロセスや可視性とのバランスを取ることができます。 これらの機能は、既存のビジネス クリティカルなサード パーティのオンプレミスおよびクラウドベースのアプリケーション向けに使用できます。

Microsoft Entra ID ガバナンス を使うと、セキュリティや従業員の生産性に対する組織のニーズと、適切なプロセスや可視性とのバランスを取ることができます。 その機能により、ユーザーとエージェント ID は、適切なタイミングで組織内の適切なリソースに適切なアクセス権を持つことができます。

コンプライアンス要件またはリスク管理計画がある組織には、機密性の高いアプリケーションまたはビジネス クリティカルなアプリケーションがあります。 アプリケーションの機密性は、その目的やそれに含まれるデータ (組織の顧客の財務情報や個人情報など) に基づいている場合があります。 これらのアプリケーションでは、通常、組織内のすべてのユーザー ID とエージェント ID のサブセットのみがアクセスを許可され、アクセスは文書化されたビジネス要件に基づいてのみ許可される必要があります。

アクセスを管理するための組織のコントロールの一環として、Microsoft Entra の機能を使って、次のことを実行できます。

- 適切なアクセス権を設定する
- ユーザーをアプリケーションに割り当てる
- アクセス チェックを適用する
- コンプライアンスとリスク管理の目標を満たすためにこれらのコントロールがどのように使用されているかを示すレポートを生成する

アプリケーション アクセス ガバナンス シナリオに加えて、[他の組織のユーザーの確認と削除](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-external-users)や、[条件付きアクセス ポリシーから除外されたユーザーの管理](https://learn.microsoft.com/ja-jp/entra/id-governance/conditional-access-exclusion)などのその他のシナリオでも、Microsoft Entra ID ガバナンス機能とその他の Microsoft Entra 機能を使用できます。 組織に Microsoft Entra ID または Azure の複数の管理者がいて、B2B またはセルフサービス グループ管理を使用している場合は、これらのシナリオ用の[アクセス レビューのデプロイを計画](https://learn.microsoft.com/ja-jp/entra/id-governance/deploy-access-reviews)する必要があります。

### ライセンス要件

この機能を使用するには、Microsoft Entra ID ガバナンス または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。

### アプリケーションへのアクセス ガバナンスの概要

Microsoft Entra ID ガバナンスは、OpenID Connect、SAML、SCIM、SQL、LDAP などの[標準](https://learn.microsoft.com/ja-jp/entra/architecture/auth-sync-overview)を使用して、多くのアプリケーションと統合できます。 これらの標準を通して、Microsoft Entra ID を多くの一般的な SaaS アプリケーション、オンプレミス アプリケーション、および組織が開発したアプリケーションと共に使用できます。

以下のセクションで説明するように、Microsoft Entra 環境の準備が完了したら、3 ステップの計画でアプリケーションを Microsoft Entra ID に接続する方法をカバーし、そのアプリケーションで ID ガバナンス機能を使用できるようにします。

1. [アプリケーションへのアクセスを管理するための組織のポリシーを定義する](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-define)
2. [アプリケーションを Microsoft Entra ID と統合して](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-integrate)、承認されたユーザーのみがアプリケーションにアクセスできることを確認し、ユーザーのアプリケーションへの既存のアクセスをレビューして、レビューされたすべてのユーザーのベースラインを設定します これにより、認証とユーザー プロビジョニングが可能になります
3. [シングル](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-deploy) サインオン (SSO) を制御し、そのアプリケーションのアクセス割り当てを自動化するためのポリシーをデプロイする

### ID ガバナンスのために Microsoft Entra ID と Microsoft Entra ID ガバナンスを構成する前の前提条件

Microsoft Entra ID ガバナンスからのアプリケーション アクセスを管理するプロセスを開始する前に、Microsoft Entra 環境が適切に構成されていることを確認する必要があります。

- **適切なテナント展開アーキテクチャを選択します。** ビジネス パートナーと従業員ユーザーにアプリケーションへのアクセスを提供する場合は、テナントを選択してアプリケーションを統合し、ID ガバナンス機能を展開します。テナントは、ビジネス パートナー シナリオのコラボレーションまたは分離の要件に合わせて構成されます。 詳細については、Microsoft Entraを使用した Microsoft Entra 外部 ID 展開アーキテクチャの に関するページを参照してください。
- **アプリケーションを統合して適切にライセンスを取得するための[コンプライアンス要件](https://learn.microsoft.com/ja-jp/entra/standards/standards-overview)に対して、Microsoft Entra ID と Microsoft Online Services 環境の準備ができていることを確認します**。 コンプライアンスは、Microsoft、クラウド サービス プロバイダー (CSP)、および組織の間での共同責任です。 アプリケーションへのアクセスの管理に Microsoft Entra ID を使用するには、テナントに次のいずれかの[ライセンスの組み合わせ](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)が必要です。

    - **Microsoft Entra ID ガバナンス**とその前提条件である Microsoft Entra ID P1
    - **Microsoft Entra ID ガバナンス Step Up for Microsoft Entra ID P2** とその前提条件、Microsoft Entra ID P2 または Enterprise Mobility + Security (EMS) E5 のいずれか
    - **Microsoft Entra スイート**

    テナントには、アプリケーションへのアクセスを要求したり、アプリケーションへのアクセスを承認またはレビューしたりできるユーザーを含め、管理されているメンバー (ゲスト以外) ユーザーの数と同数以上のライセンスが必要です。 これらのユーザーに適切なライセンスがあれば、ユーザーごとに最大 1500 のアプリケーションへのアクセスを管理できます。 詳細については、[ライセンス シナリオ](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。
- **アプリケーションへのゲストのアクセスを管理する場合は、Microsoft Entra テナントを MAU 課金のためのサブスクリプションにリンクしてください**。 このステップは、ゲスト要求を行うか、アクセス権を確認する前に必要です。 詳細については、「[Microsoft Entra 外部 IDの課金モデル](https://learn.microsoft.com/ja-jp/entra/external-id/external-identities-pricing)」を参照してください。
- **Microsoft Entra ID が、監査ログおよび必要に応じて他のログを Azure Monitor に既に送信していることを確認します。** Microsoft Entra では監査イベントが監査ログに保存されるのは最大 30 日間だけであるため、Azure Monitor はオプションですが、アプリへのアクセスの管理に有用です。 監査データは、既定の保持期間よりも長く保持できます。詳細については、[Microsoft Entra ID にレポート データが保存される期間](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/reference-reports-data-retention)を参照してください。また、Azure Monitor ブックとカスタム クエリとレポートを監査履歴データに対して使用できます。 Microsoft Entra 管理センターの **[Microsoft Entra ID]** で **[Workbooks]** をクリックすることで、Microsoft Entra 構成をチェックしてこれが Azure Monitor を使用しているかどうかを確認できます。 この統合が構成されておらず、Azure サブスクリプションが手元にあり、自分が `Global Administrator` または `Security Administrator` ロールに含まれている場合は、[Azure Monitor を使用するように Microsoft Entra ID を構成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logs-and-reporting)できます。
- **オブジェクトの保持方法を選択します。** 過去 1 年間にアプリケーションにアクセスしたユーザーやエージェント ID (その後 Microsoft Entra から削除されたユーザーを含む) を一覧表示するレポートなど、過去の Microsoft Entra オブジェクトを報告できるようにする必要がある場合は、保持とレポートのために、Microsoft Entra から別のリポジトリにオブジェクトをアーカイブすることを計画する必要があります。 詳細については、「[Microsoft Entra ID のデータを使用して Azure Data Explorer (ADX) でレポートをカスタマイズする](https://learn.microsoft.com/ja-jp/entra/id-governance/custom-entitlement-report-with-adx-and-entra-id)」を参照してください。
- **許可されているユーザーのみが Microsoft Entra テナントの高い特権を持つ管理者ロールに含まれるようにします。***グローバル管理者*、*ID ガバナンス管理者*、*ユーザー管理者*、*アプリケーション管理者*、*クラウド アプリケーション管理者*、*特権ロール管理者*に含まれる管理者は、ユーザーとそのアプリケーション ロールの割り当てを変更できます。 これらのロールのメンバーシップが最近レビューされていない場合は、[これらのディレクトリ ロールのアクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review)が確実に開始されるようにするために、*グローバル管理者*または*特権ロール管理者*のユーザーが必要です。 また、Azure Monitor、Logic Apps、Microsoft Entra の構成の操作に必要なその他のリソースを保持するサブスクリプションの Azure ロールのユーザーがレビューされていることも確認する必要があります。
- **テナントが適切に分離されていることを確認します。** 組織がオンプレミスで Active Directory を使用していて、それらの AD ドメインが Microsoft Entra ID に接続されている場合は、クラウドでホストされるサービスに対する高度な特権を持つ管理操作が、オンプレミス アカウントから分離されていることを確認する必要があります。 [オンプレミスの侵害から Microsoft 365 のクラウド環境を保護するようにシステムを構成している](https://learn.microsoft.com/ja-jp/entra/architecture/protect-m365-from-on-premises-attacks)ことを確認します。

Microsoft Entra 環境の準備ができていることを確認したら、アプリケーションの[ガバナンス ポリシーの定義](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-define)に進みます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/identity-governance-automation"} -->
## Azure Automation を使用して Microsoft Entra ID ガバナンスのタスクを自動化する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-automation
- Summary: Microsoft Entra のエンタイトルメント管理などの機能を操作するために、Azure Automation で PowerShell スクリプトを記述する方法について説明します。

[Azure Automation](https://learn.microsoft.com/ja-jp/azure/automation/overview) は、一般的または反復的なシステム管理とプロセスを自動化できる Azure のクラウド サービスです。 Microsoft Graph は、ディレクトリ内のユーザー、グループ、アクセス パッケージ、アクセス レビューなどのリソースを管理する Microsoft Entra 機能のための Microsoft 統合 API エンドポイントです。

[Microsoft Graph PowerShell SDK](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/get-started) を使用して、PowerShell のコマンド ラインで Microsoft Entra ID を大規模に管理できます。 [Azure Automation で PowerShell ベースの Runbook](https://learn.microsoft.com/ja-jp/azure/automation/automation-intro) から Microsoft Graph PowerShell のコマンドレットを取り込み、簡単なスクリプトで Microsoft Entra のタスクを自動化することもできます。

Azure Automation と PowerShell Graph SDK では証明書ベースの認証とアプリケーションのアクセス許可がサポートされているため、ユーザー コンテキストを必要とせずに Azure Automation の Runbook を Microsoft Entra ID に対して認証できます。

この記事では、Microsoft Graph PowerShell でエンタイトルメント管理のクエリを実行する簡単な Runbook を作成することで、Microsoft Entra ID に対して Azure Automation の使用を開始する方法を示します。

### Azure Automation アカウントを作成する

Azure Automation は、[Runbook を実行する](https://learn.microsoft.com/ja-jp/azure/automation/automation-runbook-execution)クラウドでホストされる環境を提供します。 これらの Runbook は、スケジュールに基づいて、 Webhook によってトリガーされて、または Logic Apps によって自動的に開始できます。

この Azure Automation を使用するには、Azure サブスクリプションが必要です。

**前提条件ロール**: Azure サブスクリプションまたはリソース グループ所有者

1. [Azure portal](https://portal.azure.com) にサインインします。 サブスクリプション、または Azure Automation アカウントが配置されるリソース グループにアクセスができることを確認します。
2. サブスクリプションまたはリソース グループを選択し、**[作成]** を選択します。 **「Automation」**と入力し、Microsoft から Azure サービスの **[自動化]** を選択し、**[作成]** を選択します。
3. Azure Automation アカウントを作成後、**[アクセス制御 (IAM)]** を選択します。 次に、**[このリソースへのアクセス]** で**[表示]** を選択します。 これらのユーザーとサービス プリンシパルは、後から Azure Automation アカウント内で作成されるスクリプトを介して Microsoft サービスと対話できます。
4. そこに表示されているユーザーとサービス プリンシパルを確認し、これらが承認されていることを確認します。 未承認のユーザーを削除します。

### コンピューターで自己署名のキーの組および証明書を作成する

個人の資格情報がなくても動作が可能となるように、作成した Azure Automation アカウントの Microsoft Entra ID への認証を証明書を使って行う必要があります。

Microsoft Entra ID へのサービスを認証するキーの組と、認証局から発行を受けた証明書が既にある場合は、ここを飛ばして次のセクションにスキップしてください。

自己署名証明書を生成する

1. [自己署名証明書を作成する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-create-self-signed-certificate)のオプション 2 の手順に従って、そのプライベート キーを使用して証明書を作成およびエクスポートします。
2. 証明書のサムプリントを表示します。

    ```powershell
     $cert | ft Thumbprint
    ```
3. ファイルをエクスポートした後、ローカル ユーザー証明書ストアから証明書とキーの組を削除できます。 証明書と秘密キーが Azure Automation および Microsoft Entra サービスにアップロードされたら、以降の手順で `.pfx` および `.crt` のファイルも削除します。

### Azure Automation へキーの組をアップロードする

Azure Automation の Runbook は、`.pfx` ファイルから秘密キーを取得し、Microsoft Graph に対する認証のために使用します。

1. Azure Automation アカウントの Azure portal で、**[証明書]**、**[証明書の追加]** の順に選択します。
2. 先ほど作成した `.pfx` ファイルをアップロードし、ファイルの作成時に指定したパスワードを入力します。
3. 秘密キーがアップロードされた後、証明書の有効期限を記録します。
4. これで、ローカル コンピューターからファイル `.pfx` を削除できます。 ただし、後の手順でこのファイルが必要なので、まだ `.crt` ファイルを削除しないでください。

### Microsoft Graph のモジュールを自分の Azure Automation に追加する

既定では、Azure Automation には事前に読み込まれた Microsoft Graph 用の PowerShell モジュールはありません。 まずは **Microsoft.Graph.Authentication** を、その後に追加のモジュールをギャラリーから Automation アカウントへ追加する必要があります。

1. Azure Automation アカウントの Azure portal で、**[モジュール]**、**[ギャラリーの参照]** の順に選択します。
2. [検索] バーで、 **「Microsoft.Graph.Authentication」**とタイプします。 対象のモジュールを選択して、**[インポート]**、**[OK]** の順に選択し、Microsoft Entra ID でモジュールのインポートを開始します。 [OK] を選択した後、モジュールのインポートに数分かかる場合があります。 Microsoft.Graph.Authentication モジュールのインポートが完了するまで、Microsoft Graph をこれ以上追加しないようにしてください。これらの他のモジュールには Microsoft.Graph.Authentication が前提条件としての含まれています。
3. **[モジュール]** の一覧に戻り、**[更新]** を選択します。 **Microsoft.Graph.Authentication** の状態が **[使用可能]** に変更されると、次のモジュールをインポートできます。
4. エンタイトルメント管理などの Microsoft Entra ID ガバナンス機能にコマンドレットを使用している場合は、さらにモジュール **Microsoft.Graph.Identity.Governance** に対するインポート プロセスを繰り返します。
5. スクリプトで必要となる可能性がある他のモジュール (**Microsoft.Graph.Users** など) をインポートします。 たとえば、Microsoft Entra ID 保護を使用している場合は、**Microsoft.Graph.Identity.SignIns** モジュールをインポートするとよいでしょう。

### アプリの登録を作成してアクセス許可を割り当てる

次に、Microsoft Entra ID が認証用の Azure Automation Runbook の証明書を認識できるように、Microsoft Entra ID にアプリの登録を作成します。

1. [アプリケーション管理者](https://entra.microsoft.com)以上の権限で [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator)にサインインします。
2. **Entra ID**&gt;**アプリ登録**に移動します。
3. **[新規登録]** を選択します。
4. アプリケーションの名前を入力し、**[登録]**を選択します。
    1. アプリケーションの登録が作成されたら、**アプリケーション (クライアント) ID** と**ディレクトリ (テナント) ID** をメモします。後でこれらの項目が必要になります。
5. **[証明書とシークレット]**&gt;**[証明書]**&gt;**[証明書のアップロード]**の順に選択します。
    1. 先に作成したファイル `.crt` をアップロードします。
6. **[API のアクセス許可]**&gt;**[アクセス許可の追加]** の順に選択します。
7. **[Microsoft Graph]**&gt;**[アプリケーションのアクセス許可]**を選択します。
    1. Azure Automation アカウントに必要なアクセス許可をそれぞれ選択してから、**[アクセス許可の追加]** を選択します。

        - Runbook がクエリまたは更新を 1 つのカタログ内でだけ実行している場合は、テナント全体のアプリケーション アクセス許可を割り当てる必要はありません。代わりに、サービス プリンシパルをカタログの**カタログ所有者**または**カタログ閲覧者**ロールに割り当てることができます。
        - Runbook がエンタイトルメント管理のクエリのみを実行している場合は、 **EntitlementManagement.Read.All** のアクセス許可を使用できます。
        - Runbook が (たとえば、複数のカタログにまたがる割り当てを作成するために) エンタイトルメント管理を変更している場合は、**EntitlementManagement.ReadWrite.All** のアクセス許可を使用します。
        - その他の API については、必要なアクセス許可が追加されていることを確認します。 たとえば、Microsoft Entra ID 保護の場合、**IdentityRiskyUser.Read.All** アクセス許可が必要な場合があります。

#### 管理者の同意を与える

前のセクションで作成したアプリケーションには、意図したとおりに動作する前に、少なくとも特権ロール管理者ロールを持つユーザーが承認する必要があるアクセス許可があります。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)以上としてサインインします。
2. **Entra ID**&gt;**アプリケーションの登録**&gt;**すべてのアプリケーション**に移動します。
3. 前のセクションで作成したアプリを選択します。
4. **[API のアクセス許可]** を選択し、必要なアクセス許可を確認します。
5. 必要に応じて、**[”テナント名" に管理者の同意を与えます]** を選択して、アプリケーションにこれらのアクセス許可を付与します。

### Azure Automation 変数を作成する

この手順では、Runbook が Microsoft Entra ID への認証方法を決定するために使用する 3 つの変数を Azure Automation アカウントに作成します。

1. Azure portal で、Azure Automation アカウントに戻ります。
2. **[変数]**、**[変数の追加]** の順に選択します。
3. **Thumbprint** という名前の変数を作成します。 変数の値として、前に生成された証明書のサムプリントを入力します。
4. **ClientId** という名前の変数を作成します。 変数の値として、 Microsoft Entra ID に登録されているアプリケーションのクライアント ID を入力します。
5. **TenantId** という名前の変数を作成します。 変数の値として、アプリケーションが登録されたディレクトリのテナント ID を入力します。

### Graph を使用できる Azure Automation PowerShell Runbook を作成する

この手順では、初期状態の Runbook を作成します。 この Runbook をトリガーして、以前に作成した証明書を使用して認証が成功した場合に確認できます。

1. **[Runbook]** と **[Runbook の作成]** を選択します。
2. Runbook の名前を入力し、作成する Runbook の種類として **[PowerShell]** を選択し、**[作成]** を選択します。
3. Runbook が作成されると、Runbook の PowerShell ソース コードを入力するためのテキスト編集ペインが表示されます。
4. テキスト エディターに次の PowerShell を入力します。

```powershell
Import-Module Microsoft.Graph.Authentication
$ClientId = Get-AutomationVariable -Name 'ClientId'
$TenantId = Get-AutomationVariable -Name 'TenantId'
$Thumbprint = Get-AutomationVariable -Name 'Thumbprint'
Connect-MgGraph -clientId $ClientId -tenantId $TenantId -certificatethumbprint $Thumbprint
```

1. **[テスト] ウィンドウ**、**[開始]** の順に選択します。 Runbook スクリプトの処理を Azure Automation が完了するまで数秒間待ちます。
2. Runbook の実行が成功した場合は、メッセージ **「Welcome to Microsoft Graph!」** が表示されます。

これで、Runbook が Microsoft Graph に対して認証可能なことを確認できました。次に、Microsoft Entra の機能を操作するためのコマンドレットを追加して、Runbook を拡張します。

### エンタイトルメント管理を使用するために Runbook を拡張する

Runbook のアプリ登録に **EntitlementManagement.Read.All** または **EntitlementManagement.ReadWrite.All** のアクセス許可がある場合は、エンタイトルメント管理 API を使用できます。

1. たとえば、Microsoft Entra エンタイトルメント管理のアクセス パッケージの一覧を取得するには、上記で作成した Runbook を更新して、テキストを次の PowerShell に置き換えます。

```powershell
Import-Module Microsoft.Graph.Authentication
$ClientId = Get-AutomationVariable -Name 'ClientId'
$TenantId = Get-AutomationVariable -Name 'TenantId'
$Thumbprint = Get-AutomationVariable -Name 'Thumbprint'
$auth = Connect-MgGraph -clientId $ClientId -tenantid $TenantId -certificatethumbprint $Thumbprint
Import-Module Microsoft.Graph.Identity.Governance
$ap = @(Get-MgEntitlementManagementAccessPackage -All -ErrorAction Stop)
if ($null -eq $ap -or $ap.Count -eq 0) {
   ConvertTo-Json @()
} else {
   $ap | Select-Object -Property Id,DisplayName | ConvertTo-Json -AsArray
}
```

1. **[テスト] ウィンドウ**、**[開始]** の順に選択します。 Runbook スクリプトの処理を Azure Automation が完了するまで数秒間待ちます。
2. 実行が成功した場合、ウェルカム メッセージではなく出力が JSON 配列になります。 JSON 配列には、クエリから返される各アクセス パッケージの ID と表示名が含まれます。

### Runbook にパラメーターを指定する (省略可能)

PowerShell スクリプトの上部に `Param` セクションを追加することで、Runbook に入力パラメーターを追加することもできます。 たとえば、

```powershell
Param
(
    [String] $AccessPackageAssignmentId
)
```

許可されるパラメーターの形式は、呼び出し元のサービスによって異なります。 Runbook が呼び出し元からパラメーターを受け取る場合は、Runbook に検証ロジックを追加して、指定されたパラメーター値が Runbook の開始方法に適していることを確認する必要があります。 たとえば、Runbook が [Webhook](https://learn.microsoft.com/ja-jp/azure/automation/automation-webhooks) によって開始される場合、Webhook 要求が正しい URL に対して行われている限り、Azure Automation は Webhook 要求の認証を何も実行しないため、要求を検証するための代替手段が必要となります。

[Runbook 入力パラメーターを構成](https://learn.microsoft.com/ja-jp/azure/automation/runbook-input-parameters)すると、Runbook をテストするときに、[テスト] ページで値を指定できます。 後で Runbook が発行されると、PowerShell、REST API、またはロジック アプリから Runbook を開始するときにパラメーターを指定できます。

### Logic Apps の Azure Automation アカウント内の出力を解析する (オプション)

Runbook が発行されると、Azure Automation でスケジュールを作成し、Runbook をそのスケジュールにリンクして自動的に実行できます。 Azure Automation からの Runbook のスケジュール設定は、PowerShell インターフェイスを持たない他の Azure サービスや Office 365 サービスとやり取りする必要がない Runbook に適しています。

Runbook の出力を別のサービスに送信する場合は、Logic Apps でも結果を解析できるため、[Azure Logic Apps](https://learn.microsoft.com/ja-jp/azure/logic-apps/logic-apps-overview) を使用して Azure Automation Runbook を開始することができます。

1. [Azure Logic Apps] で、**[繰り返し]** から始まる Logic Apps Designer で Logic App を作成します。
2. **[Azure Automation]** から **[ジョブの作成]** 操作を追加します。 Microsoft Entra ID への認証を行って、前に作成したサブスクリプション、リソース グループ、Automation アカウントを選択します。 **[ジョブの待機]** を選択します。
3. パラメーター **Runbook 名**を追加し、開始する Runbook の名前を入力します。 Runbook に入力パラメーターがある場合は、その値を指定できます。
4. **[新しいステップ]** を選択し、**[ジョブ出力の取得]** 操作を追加します。 前の手順と同様に、サブスクリプション、リソース グループ、Automation アカウントを選択し、前の手順の **[ジョブ ID]** の [動的] 値を選択します。
5. Runbook の完了時に返される[コンテンツ**を使用する**](https://learn.microsoft.com/ja-jp/azure/logic-apps/logic-apps-perform-data-operations#parse-json-action)JSON の解析**アクション**などのロジック アプリに、さらに操作を追加できます。 (サンプル ペイロードから **JSON の解析**スキーマを自動生成する場合は、null 値を返す可能性がある PowerShell スクリプトを必ず考慮してください。スキーマ内で、`"type": ​"string"` の一部に `"type": [​"string",​ "null"​]` への変更が必要となることがあります。)

Azure Automation では、一度に大量のデータを出力ストリームに書き込もうとすると、PowerShell Runbook の完了に失敗する可能性があります。 この問題を回避するには、通常、 不要なプロパティを除外する `Select-Object -Property` コマンドレットの使用など、ロジック アプリで必要な情報のみを Runbook に出力します。

### 証明書を最新の状態に保つためのプラン

認証のために上記の手順に従って自己署名証明書を作成した場合、証明書には期限が切れるまでの限られた有効期間しかないことに注意してください。 有効期限日より前に証明書を再生成し、その新しい証明書をアップロードする必要があります。

Azure portal で有効期限は、2 つの場所で確認できます。

- [Azure Automation] で、**[証明書]** の画面に証明書の有効期限が表示されます。
- Microsoft Entra ID のアプリの登録で、**[証明書とシークレット]** 画面に、Azure Automation アカウントに使用された証明書の有効期限が表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/identity-governance-organizational-roles"} -->
## 組織のロール モデルを使用してアクセスを管理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-organizational-roles
- Summary: Microsoft Entra ID Governance を使用すると、アクセス パッケージを使用して組織のロールをモデル化できるため、既存のロールの定義をエンタイトルメント管理に移行できます。

ロールベースのアクセス制御 (RBAC) により、ユーザーと IT リソースを分類するためのフレームワークが提供されます。 このフレームワークにより、それらの間の関係と、その分類に応じた適切なアクセス権を明示できます。 たとえば、ユーザーの役職とプロジェクトの割り当てを指定する属性をユーザーに割り当てることで、ユーザーのジョブに必要なツールと、特定のプロジェクトの作業に必要なデータへのアクセスを、ユーザーに許可することができます。 ユーザーが別のジョブとプロジェクト割り当てを担当する場合は、ユーザーの役職とプロジェクトを指定する属性を変更すると、前の役職だけに必要だったリソースへのアクセスが自動的にブロックされます。

Microsoft Entra ID では、ロール モデルをいくつかの方法で使用して、ID ガバナンスを通じて大規模にアクセスを管理できます。

- アクセス パッケージを使用して、"営業担当者" のような組織内のロールを表すことができます。 組織のロールを表すアクセス パッケージには、複数のリソースにわたって営業担当者が一般的に必要とする可能性があるすべてのアクセス権が含まれます。
- アプリケーションでは[独自のロールを定義できます](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps)。 たとえば、営業アプリケーションがあり、そのアプリケーションではマニフェストにアプリ ロール "salesperson" が含まれていた場合、[アプリ マニフェストのそのロールをアクセス パッケージに含める](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources)ことができます。 アプリケーションでは、ID に複数のアプリケーション固有のロールが同時に含まれる可能性があるシナリオでも、セキュリティ グループを使用できます。
- ロールを使用して[管理アクセスを委任](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate)できます。 営業に必要なすべてのアクセス パッケージのカタログがある場合、カタログ固有のロールを割り当てることによって、任意のユーザーをそのカタログの責任者に任命することができます。

この記事では、エンタイトルメント管理アクセス パッケージを使用して組織のロールをモデル化し、ロールの定義を Microsoft Entra ID に移行してアクセスを強制する方法について説明します。

### 組織のロール モデルの移行

次の表は、他の製品でよく知られている組織のロール定義の概念が、エンタイトルメント管理の機能にどのように対応しているかを示しています。

| 組織のロール モデリングの概念 | エンタイトルメント管理での表現 |
| --- | --- |
| 委任されたロールの管理 | [カタログ作成者への委任](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate-catalog) |
| 1 つ以上のアプリケーションにわたるアクセス許可のコレクション | [リソース ロールを使用してアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create) |
| ロールが提供するアクセス期間を制限する | [アクセス パッケージのポリシー ライフサイクル設定に有効期限を設定する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-lifecycle-policy) |
| ロールへの個別の割り当て | [アクセス パッケージへの直接割り当てを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#directly-assign-an-identity) |
| プロパティ (部署など) に基づくユーザーへのロールの割り当て | [アクセス パッケージへの自動割り当てを確立する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy) |
| ユーザーはロールを要求して承認を受けることができる | [アクセス パッケージを要求できるユーザーのポリシー設定を構成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy) |
| ロール メンバーのアクセスの再認定 | [アクセス パッケージ ポリシーで定期的なアクセス レビュー設定を設定する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-create) |
| ロール間の職務の分離 | [2 つ以上のアクセス パッケージを互換性なしとして定義する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible) |

たとえば、組織に次の表のような既存の組織のロール モデルがあるとします。

| ロール名 | ロールが与えるアクセス許可 | ロールへの自動割り当て | 要求に基づくロールの割り当て | 職務の分離チェック |
| --- | --- | --- | --- | --- |
| *店員* | **Sales** チームのメンバー | はい | いいえ | なし |
| *Sales Solution Manager* | *Salesperson* のアクセス許可、および Sales アプリケーションでの **Solution manager** アプリのロール | なし | salesperson は要求でき、その際にはマネージャーの承認が必要で、四半期ごとにレビューを受ける必要があります。 | 要求者を *Sales Account Manager* にすることはできない |
| *営業アカウントマネージャー* | *Salesperson* のアクセス許可、および Sales アプリケーションでの **Account manager** アプリのロール | なし | salesperson は要求でき、その際にはマネージャーの承認が必要で、四半期ごとにレビューを受ける必要があります。 | 要求を *Sales Solution Manager* にすることはできない |
| *販売サポート* | *Salesperson* と同じアクセス許可 | なし | 営業担当者以外の者が要求でき、マネージャーの承認と四半期ごとのレビューが必要です。 | 要求者は *Salesperson* になれない |

これは、Microsoft Entra ID Governance では、4 つのアクセス パッケージを含むアクセス パッケージ カタログとして表すことができます。

| アクセスパッケージ | リソース ロール | ポリシー | 互換性のないアクセス パッケージ |
| --- | --- | --- | --- |
| *店員* | **Sales** チームのメンバー | 自動割り当て |  |
| *Sales Solution Manager* | Sales アプリケーションでの**Solution manager** アプリのロール | 要請に基づく | *営業アカウントマネージャー* |
| *営業アカウントマネージャー* | Sales アプリケーションでの**Account manager** アプリのロール | リクエストベース | *Sales Solution Manager* |
| *販売サポート* | **Sales** チームのメンバー | リクエストベース | *店員* |

以降のセクションでは、Microsoft Entra ID および Microsoft Entra ID Governance 成果物を作成して、組織のロール モデルと同等のアクセスを実装する移行プロセスの概要を説明します。

#### アクセス許可が組織のロールで参照されているアプリを Microsoft Entra ID に接続する

組織のロールを使用して、Microsoft 以外の SaaS アプリ、オンプレミス アプリ、または独自のクラウド アプリへのアクセスを制御するアクセス許可を割り当てる場合は、アプリケーションを Microsoft Entra ID に接続する必要があります。

複数のロールを持ち、SCIM などの最新の標準をサポートするアプリケーションの場合、組織のロールを表すアクセス パッケージがアプリケーションのロールをロールに含めるアクセス許可として参照できるようにするには、[そのアプリケーションを Microsoft Entra ID と統合](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-integrate)し、アプリケーションのロールがアプリケーション マニフェストに一覧表示されるようにする必要があります。

アプリケーションに 1 つのロールしかない場合でも、[アプリケーションを Microsoft Entra ID と統合する](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-integrate)必要があります。 SCIM をサポートしていないアプリケーションの場合、Microsoft Entra ID では、アプリケーションの既存のディレクトリまたは SQL データベースにユーザーを書き込むか、AD ユーザーを AD グループに追加することができます。

#### アプリや組織のロールでのユーザースコープルールに使用する Microsoft Entra スキーマを入力する

ロールの定義に "これらの属性値を持つすべてのユーザーがロールに自動的に割り当てられる" または "これらの属性値を持つユーザーが要求を許可される" という形式のステートメントが含まれている場合は、それらの属性が Microsoft Entra ID に存在することを確認する必要があります。

[Microsoft Entra スキーマを拡張](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning-sync-attributes-for-mapping)し、オンプレミス AD、Microsoft Entra ID Connect 経由、または Workday や SuccessFactors などの人事システムからこれらの属性を設定できます。

#### 委任用のカタログを作成する

ロールの継続的なメンテナンスが委任されている場合は、委任先の組織の各部分の[カタログを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create)して、アクセス パッケージの管理を委任できます。

作成するカタログが複数ある場合は、PowerShell スクリプトを使用して[各カタログを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#create-a-catalog-with-powershell)できます。

アクセス パッケージの管理を委任する予定がない場合は、アクセス パッケージを 1 つのカタログに保持できます。

#### カタログにリソースを追加する

カタログを特定したら、組織のロールを表すアクセス パッケージに含まれる[アプリケーション、グループ、またはサイト](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-resources-to-a-catalog)をカタログに追加します。

リソースが多い場合は、PowerShell スクリプトを使用して[各リソースをカタログに追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-a-resource-to-a-catalog-with-powershell)できます。 詳細については、「[PowerShell を使用して 1 つのロールを持つアプリケーションのエンタイトルメント管理でアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create-app)」を参照してください。

#### 組織のロールの定義に対応するアクセス パッケージを作成する

各組織のロールの定義は、そのカタログ内の[アクセス パッケージ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)で表すことができます。

PowerShell スクリプトを使用して、[カタログにアクセス パッケージを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#create-an-access-package-by-using-microsoft-powershell)できます。

アクセス パッケージを作成したら、カタログ内のリソースの 1 つ以上のロールをアクセス パッケージにリンクします。 これは、組織の役割の権限を表します。

さらに、 [直接割り当てのポリシーを、](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#none-administrator-direct-assignments-only)そのアクセス パッケージの一部として作成します。このポリシーを使用して、個々の組織のロールが既に割り当てられている ID を追跡できます。

#### 既存の個々の組織ロールの割り当てに対するアクセス パッケージの割り当てを作成する

一部の ID に既に組織のロール メンバーシップがあり、自動割り当てでは受け取らない場合は、対応するアクセス パッケージに対してそれらの ID の [直接割り当てを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#directly-assign-an-identity) する必要があります。

割り当てが必要な ID が多数ある場合は、PowerShell スクリプトを使用して [各ユーザーをアクセス パッケージに割り当てることができます](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#assign-a-user-to-an-access-package-with-powershell)。 これにより、ユーザーが直接割り当てポリシーにリンクされます。

#### 自動割り当て用にこれらのアクセス パッケージにポリシーを追加する

組織のロール定義に、それらの属性に基づいて自動的にアクセスを割り当てたり削除したりするための ID 属性に基づくルールが含まれている場合は、 [自動割り当てポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy)を使用してこれを表すことができます。 アクセス パッケージには、最大 1 つの自動割り当てポリシーを含めることができます。

それぞれがロールの定義を持つロールの定義が多数ある場合は、PowerShell スクリプトを使用して、各アクセス パッケージに [それぞれの自動割り当てポリシーを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy#create-an-access-package-assignment-policy-through-powershell)できます。

#### 職務の分離用にアクセス パッケージを互換性なしとして設定する

ID が既に別の組織の役割を担うのを妨げる職務の制約を分離している場合は、 [それらのアクセス パッケージの組み合わせを互換性のないものとしてマーク](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible)することで、ID がエンタイトルメント管理でアクセスを要求できないようにすることができます。

別のアクセス パッケージと互換性なしとしてマークされるアクセス パッケージごとに、PowerShell スクリプトを使用して[アクセス パッケージを互換性なしとして構成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible#configure-incompatible-access-packages-through-microsoft-powershell)できます。

#### リクエストを許可するための ID がアクセスするパッケージにポリシーを追加する

まだ組織のロールを持っていない ID がロールを要求して承認される場合は、ID がアクセス パッケージを要求できるようにエンタイトルメント管理を構成することもできます。 [アクセス パッケージに追加のポリシーを追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#choose-between-one-or-multiple-policies)し、各ポリシーで、要求できる ID と承認する必要があるユーザーを指定できます。

#### アクセス パッケージの割り当てポリシーでアクセス レビューを構成する

組織のロールでメンバーシップの定期的なレビューを必要な場合は、要求ベースの直接割り当てポリシーで[定期的なアクセス レビューを構成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-create)できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/identity-governance-overview"} -->
## Microsoft Entra ID ガバナンス - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-overview
- Summary: Microsoft Entra ID ガバナンスを使用すると、セキュリティとエンド ユーザーの生産性に対する組織のニーズと、適切なプロセスと可視性のバランスを取ります。

[Microsoft Entra ID ガバナンス](https://www.microsoft.com/security/business/identity-access/microsoft-entra-id-governance)は、組織が生産性を向上させ、セキュリティを強化し、コンプライアンスと規制の要件をより簡単に満たすことを可能にする ID ガバナンス ソリューションです。 Microsoft Entra ID ガバナンスは、AI 主導の分析情報を活用して、組織が適切なユーザーが適切なリソースに適切なアクセス権を持っていることを自動的に確保するのに役立ちます。 これは、ID とアクセス プロセスの自動化、ビジネス グループへの委任、可視性の向上によって実現されます。 Microsoft Entra ID ガバナンスおよび関連するMicrosoft製品の機能を使用すると、重要な資産へのアクセスを保護、監視、監査することで、ID とアクセスのリスクを軽減できます。

具体的には、Microsoft Entra ID ガバナンスは、オンプレミスとクラウドの両方のサービスとアプリケーション間のアクセスに関して、次の 4 つの重要な質問に対処するのに役立ちます。

- どの ID がどのリソースにアクセスできる必要がありますか?
- これらの ID は、そのアクセスで何を行っていますか?
- アクセスを管理するための適切な組織的管理は存在しているか。
- 監査者は管理が効果的に機能していることを確認できるか。

Microsoft Entra ID ガバナンスを使用すると、従業員、ビジネス パートナー、ベンダーに対して次のシナリオを実装できます。

- ID ライフサイクルの管理
- アクセスのライフサイクルの管理
- 管理に使用される特権アクセスのセキュリティ保護

さらに、AI エージェントには追加のシナリオがあります。 詳細については、「 [エージェント ID の管理」を](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview)参照してください。

### ID ライフサイクル

Identity Governance により、組織は、*生産性* (従業員が組織に加わったときなどに、必要なリソースへのアクセスできるようになるまでの時間) と *セキュリティ* (従業員の雇用形態の変更などによって、時間の経過に伴いアクセス権をどのように変更すべきか) とのバランスを取ることができます。 ID ライフサイクル管理は ID 管理の基盤であり、大規模な効果的な管理には、アプリケーションの ID ライフサイクル管理インフラストラクチャの近代化が必要です。

[Image: ID ライフサイクル]

多くの組織では、従業員および他の作業者の ID ライフサイクルは、HCM (ヒューマン キャピタル マネジメント) または HR システムでのその人の表示に関連付けられています。 組織は、1 日目に従業員の生産性を高めるために、そのシステムからのシグナルに基づいて新しい従業員の ID を作成するプロセスを自動化する必要があります。 また、組織は、従業員が組織を退職するときにそれらの ID およびアクセス管理が削除されるようにする必要があります。

Microsoft Entra ID ガバナンスでは、以下を使用して、アイデンティティ ライフサイクルを自動化できます。

- 組織[の人事ソースからの受信プロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-cloud-hr-provision) (Workday と SuccessFactors からの取得を含む) は、Active DirectoryとMicrosoft Entra IDの両方でユーザー ID を自動的に維持します。
- [ライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/what-are-lifecycle-workflows) を使用して、組織での勤務開始前、組織での在職中にステータスが変わる際、組織を離れる際などの特定の重要なイベントで実行されるワークフロー タスクを自動化します。 たとえば、新しいユーザーのマネージャーに一時アクセス パスを記載した Email を送信したり、そのユーザーの初日にウェルカム メールを送信するようなワークフローを構成することができます。 ID 検証用のオンボーディング テンプレート (プレビュー) では、[採用前の ID 検証や新入社員の資格情報の登録](https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-onboard-users-with-identity-verification)にも対応しています。
- ユーザーの属性の変更に基づいて、ユーザーのグループ メンバーシップ、アプリケーション ロール、および SharePoint サイト ロールを追加および削除するための[エンタイトルメント管理の自動割り当てポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy)。
- SCIM、LDAP、SQL を介して[数百のクラウドおよびオンプレミス アプリケーション](https://learn.microsoft.com/ja-jp/entra/id-governance/apps)へのコネクタを使用して、他のアプリケーションのユーザー アカウントを作成、更新、および削除するための[ユーザー プロビジョニング](https://learn.microsoft.com/ja-jp/entra/id-governance/what-is-provisioning)。

また、組織は、パートナー、サプライヤー、その他のゲストが共同作業を行ったり、リソースにアクセスしたりできるようにするために、追加の ID を必要とします。

Microsoft Entra ID ガバナンスでは、ビジネスグループがどのゲストをどのくらいの期間アクセスさせるかを決定するために使用できます。

- [エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)では、その ID を持つユーザーによる組織のリソースへのアクセス要求を許可する他の組織を指定できます。 いずれかの ID 要求が承認されると、エンタイトルメント管理によって、組織のディレクトリに [B2B](https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b) ゲストとして自動的に追加されます。 その後、適切なアクセス権が割り当てられます。 エンタイトルメント管理では、アクセス権の有効期限が切れたり取り消されたりすると、B2B ゲスト ユーザーが組織のディレクトリから自動的に削除されます。
- [アクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview)は、組織のディレクトリに既に存在する既存のゲストの定期的なレビューを自動化し、アクセスが不要になったときにそれらの ID を組織のディレクトリから削除します。 AI を活用した提案は、レビュー担当者がより適切な情報に基づいて意思決定を行うのに役立ちます。

詳しくは、[従業員とゲストのライフサイクルの管理](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/govern-the-employee-lifecycle)に関する記事をご覧ください。

### アクセスのライフサイクル

組織では、ユーザーの ID の作成時にそのユーザー用に最初にプロビジョニングしたアクセス権を上回るアクセス権を管理するプロセスが必要です。 さらに、企業組織では、アクセス ポリシーと管理を継続的に開発し適用できるように、効率的なスケールが可能でなければなりません。

[Image: アクセスライフサイクル]

Microsoft Entra ID ガバナンスを使用すると、IT 部門は、さまざまなリソースで必要なアクセス権 ID を確立できます。 また、職務の分離やジョブの変更に対するアクセスの削除が必要な場合など、必要な強制チェックを決定することもできます。 Microsoft Entra IDには、クラウドおよびオンプレミスのアプリケーション数百に対するコネクタがあります。 AD グループに依存する組織の他のアプリ、他のオンプレミス ディレクトリ または データベース、SOAP または REST API (SAPを含む )、または SCIM、SAML、OpenID Connect などの標準 実装するアプリを統合できます。 ユーザーがこれらのアプリケーションのいずれかにサインインしようとすると、Microsoft Entra IDは [Conditional Access](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/) ポリシーを適用します。 条件付きアクセス ポリシーには、たとえば、[使用条件](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/terms-of-use)を表示することと、[ユーザーがそれらの条件に確実に同意した](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-all-users-require-terms-of-use)後でアプリケーションにアクセスできるようになることを含めることができます。 詳細については、環境内のアプリケーションへのアクセス 管理、アプリケーションへのアクセスを管理するための組織ポリシーの定義、アプリケーションの統合 、ポリシーの展開 方法を参照してください。

アプリとグループ間のアクセス変更は、属性の変更に基づいて自動化できます。 [Microsoft Entraライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/create-lifecycle-workflow)と[Microsoft Entraエンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)により、ID がグループまたはアクセス パッケージに自動的に追加および削除されるため、アプリケーションとリソースへのアクセスが更新されます。 ID は、組織内の条件が異なるグループに変更されたときに移動することもでき、すべてのグループまたはアクセス パッケージから完全に削除することもできます。

以前にオンプレミスの ID ガバナンス製品を使用していた組織は、組織のロールモデルを Microsoft Entra ID ガバナンスに移行できます。

さらに、IT 部門は、ビジネスの意思決定者にアクセス管理の判断を委任できます。 たとえば、ヨーロッパの会社のマーケティング アプリケーションで機密の顧客データにアクセスする従業員は、マネージャー、部門リーダーまたはリソース所有者、およびセキュリティ リスク責任者からの承認が必要になる場合があります。 [エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)を使用すると、グループおよびチーム メンバーシップ、アプリ ロール、および SharePoint Online ロールのパッケージ間で ID がアクセスを要求する方法を定義し、アクセス要求に対する職務チェックの分離を適用できます。 アクセス パッケージでは、定期的なアクセス レビューが必要になる場合があり、グループ メンバーシップなどのその他のアクセス権は、定期的な [Microsoft Entra アクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview) を使用して定期的に確認できます。これには、より詳細な調査が必要になる可能性がある AI で識別されたピア外れ値など、アクセスの再認定が必要です。

また、組織は、 [オンプレミス のアプリケーション](https://learn.microsoft.com/ja-jp/entra/external-id/hybrid-cloud-to-on-premises)を含め、アクセス権を持つゲスト ID を制御することもできます。

### 特権アクセスのライフサイクル

特に、管理者権限に関連した誤用が組織にもらたす可能性のある潜在的な問題を考慮した場合、特権アクセスの管理は最新の ID ガバナンスの重要な部分であると考えています。 管理者権限を引き受ける従業員、ベンダー、および契約社員は、自分のアカウントと特権アクセスを管理する必要があります。

[Image: 特権アクセスのライフサイクル]

[Microsoft Entra Privileged Identity Management (PIM)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure) は、Microsoft Entra、Azure、およびその他のアプリケーション全体のリソースへのアクセスをセキュリティで保護するのに役立ちます。 PIM は、Just-In-Time アクセスとロール変更アラートを、多要素認証、条件付きアクセス、およびその他の制御と組み合わせます。 これらの機能は、ディレクトリ ロール、Microsoft 365 ロール、Azure リソース ロール、グループ メンバーシップをセキュリティで保護するのに役立ちます。 組織では、アクセス レビューを使用して、特権管理者ロールを持つ ID のアクセスを定期的に再認定することもできます。

PIM は [ユーザー、グループ、エージェント (プレビュー)、およびエージェント ID (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure#assign) の特権アクセスを制御します。 ユーザーは、マイ アクセス ポータルを使用して、対象となるロールをアクティブ化し、Azure仮想マシンまたはサポートされている Azure Arc 対応 Linux サーバーに接続できます。 詳細については、[「マイ アクセス (プレビュー)」の「仮想マシン接続」](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-connect-virtual-machine-my-access)を参照してください。

管理者の場合、セッション分析ではロールのライフサイクルとAzure Bastion接続アクティビティが表示されます。 セッション記録を使用すると、Azure Bastion記録が構成されている場合に、サポートされている記録された接続を確認できます。 セッション管理では、選択したアクティブな Bastion セッションを切断できます。 詳細については、「 [プレビューの特権アクセス機能](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure#privileged-access-capabilities-in-preview)」を参照してください。

### ライセンス要件

この機能を使用するには、Microsoft Entra ID ガバナンスまたはMicrosoft Entra スイートライセンスが必要です。 要件に適したライセンスを見つけるには、[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

### 作業の開始

Microsoft Entra ID の ID ガバナンスを構成する前に、[前提条件](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-prepare) を確認してください。 次に、Microsoft Entra 管理センターの [Governance ダッシュボード](https://entra.microsoft.com/#view/Microsoft_Azure_IdentityGovernance/Dashboard.ReactView) にアクセスして、エンタイトルメント管理、アクセス レビュー、ライフサイクル ワークフロー、Privileged Identity Managementの使用を開始します。

[エンタイトルメント管理のリソースへのアクセスを管理するためのチュートリアルもあります](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-first)、[承認プロセスを経て外部ユーザーをMicrosoft Entra IDにオンボーディングする方法](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-onboard-external-user)、[アプリケーションとその既存のユーザーへのアクセスを管理するためのガイド](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-prepare)があります。

各組織には独自の要件がある場合もありますが、次の構成ガイドでは、より安全で生産性の高い従業員を確保するために従うことをお勧めMicrosoftベースライン ポリシーも提供しています。

- [リソース アクセス ライフサイクルを管理するためのアクセス レビューのデプロイを計画する](https://learn.microsoft.com/ja-jp/entra/id-governance/deploy-access-reviews)
- [ゼロトラストに基づく ID とデバイスへのアクセスの構成](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/microsoft-365-policies-configurations)
- [特権アクセスの保護](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/security-planning)

また、Microsoftの [サービスおよび統合パートナー](https://learn.microsoft.com/ja-jp/entra/id-governance/services-and-integration-partners)と連携して、デプロイを計画したり、環境内のアプリケーションやその他のシステムと統合したりすることもできます。

Identity Governance 機能に関するフィードバックがある場合は、Microsoft Entra 管理センターで **Got feedback?** を選択してフィードバックを送信します。 お客様からのフィードバックは、チームにて定期的に検討しております。

### 自動化による ID ガバナンス・タスクの簡素化

これらの ID ガバナンス機能の使用を開始すると、一般的な ID ガバナンス シナリオを簡単に自動化できます。 次の表に、各シナリオの自動化を始める方法を示します。

| 自動化するためのシナリオ | オートメーションガイド |
| --- | --- |
| 従業員の AD および Microsoft Entra ユーザー アカウントの自動作成、更新、削除 | [クラウド HR から Microsoft Entra へのユーザー プロビジョニングを計画する](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-cloud-hr-provision) |
| メンバー ユーザーの属性の変更に基づくグループのメンバーシップの更新 | [動的グループを作成する](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-create-rule) |
| ライセンスの割り当て | [グループベースのライセンス](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/manage-group-licenses?view=o365-worldwide&preserve-view=true) |
| ユーザーの属性の変更に基づいて、ユーザーのグループ メンバーシップ、アプリケーション ロール、SharePoint サイト ロールを追加および削除する | [エンタイトルメント管理でアクセス パッケージの自動割り当てポリシーを構成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy) |
| 特定の日付にユーザーのグループ メンバーシップ、アプリケーション ロール、SharePoint サイトの役割を追加および削除する | [エンタイトルメント管理でアクセス パッケージのライフサイクル設定を構成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-lifecycle-policy) |
| ユーザーがアクセスを要求または受信したとき、またはアクセスが削除されたときにカスタム ワークフローを実行する | [エンタイトルメント管理で Logic Apps をトリガーする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration) |
| Microsoft グループと Teams のゲストのメンバーシップを定期的に確認し、拒否されたゲスト メンバーシップを削除する | [アクセス レビューを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review) |
| レビュー担当者によって拒否されたゲストアカウントを削除する | [リソースアクセス権をもはや持っていない外部ユーザーを確認して削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-external-users) |
| アクセス パッケージが割り当てられていないゲスト アカウントを削除する | [外部ユーザーのライフサイクルを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users#manage-the-lifecycle-of-external-users) |
| 独自のディレクトリまたはデータベースを持つオンプレミスおよびクラウドアプリケーションへのユーザーのプロビジョニング | [ユーザー割り当て](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)または[スコープ フィルター](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/define-conditional-rules-for-provisioning-user-accounts)を使用して自動ユーザー プロビジョニングを構成する |
| その他のスケジュール済みタスク | [Azure Automation](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-automation) と Microsoft Graph を使用して、[Microsoft.Graph.Identity.Governance](https://www.powershellgallery.com/packages/Microsoft.Graph.Identity.Governance/) PowerShell モジュール経由で ID ガバナンス タスクを自動化します |
| アプリケーションで孤立したアカウントまたはローカル アカウントを検出する | アプリケーション内の[既存のユーザーを検出](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/how-to-account-discovery)します。 |
| エージェントのアクセス許可の割り当て | [エージェント ID へのアクセス権の割り当て](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview#assigning-access-to-agent-identities) |
| エージェントの ID のライフサイクル | [Entra エージェント IDライフサイクル ポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-lifecycle-policies) |
| アプリケーション内で、権限が過剰に付与されたエージェント (非人間) の ID を特定する | [過剰な特権を持つエージェント ID の検出と修復 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/dynamic-permissions-overview) |

### エージェントIDのアイデンティティ ガバナンス

Microsoft エージェント ID プラットフォームを追加することで、エージェントの ID とアクセスをユーザーと同じ方法で管理することは、組織のガバナンス ライフサイクルでも同様に重要になります。 Microsoft Entra エージェント IDでは、AI エージェント用の専用の ID コンストラクトである[エージェント ID](https://learn.microsoft.com/ja-jp/entra/agent-id/what-is-microsoft-entra-agent-id) と、エンタープライズ規模で動作するすべての形式のエージェントの固有の課題に対処するガバナンス 制御が導入されています。 エージェント ID は、一元化されたテンプレートとして機能する [エージェント ID ブループリント](https://learn.microsoft.com/ja-jp/entra/agent-id/identity-platform/agent-blueprint) にリンクされます。このテンプレートを使用すると、組織は条件付きアクセス規則、アクセス許可、ガバナンス制御を 1 回適用でき、現在および将来のすべてのエージェント インスタンスが自動的に継承されます。 このブループリント モデルを使用すると、管理者は、1 回の操作でエージェントのクラス全体のアクセス許可を管理、無効化、または取り消すことができます。

すべてのエージェント ID には、エージェントの目的とライフサイクルの決定について責任を負う人間の [スポンサー](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-owners-sponsors-managers) が必要です。 [ライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-sponsor-tasks) はスポンサー移行通知を自動化するため、スポンサーの担当者が組織を移動または退職した場合、これらのワークフローによってスポンサーシップが自動的に転送され、継続的な人間の監視が保証されます。

エージェント ID へのアクセスの割り当ては、人間の ID で使用できるのと同じ [エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview) アクセス パッケージを通じて管理でき、承認ワークフローを使用して時間制限付きの監査可能なアクセスを提供します。 スポンサーは有効期限の通知を受け取り、拡張機能を要求したり、アクセスを期限切れにしたりすることができます。

Microsoft Entraは、アプリケーション内で過剰な特権を持つエージェントの非人間 ID を検出することもできます。 詳細については、「[過剰な特権を持つエージェント ID の検出と修復 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/dynamic-permissions-overview)」を参照してください。

詳細については、[エージェントの ID とアクセス権限の管理](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/licensing-fundamentals"} -->
## Microsoft Entra ID ガバナンス ライセンスの基礎 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals
- Summary: Microsoft Entra ID ガバナンスライセンスの種類、前提条件、機能要件、試用版、および従業員、ゲスト、エージェントのライセンスについて説明します。

この記事では、従業員のMicrosoft Entra ID ガバナンスライセンスについて説明します。 IT の意思決定者、IT 管理者、および組織のMicrosoft Entra ID ガバナンス サービスを検討している IT プロフェッショナルを対象としています。

ゲスト ユーザーのガバナンス ライセンスについては、「ゲスト ユーザーの[Microsoft Entra ID ガバナンスライセンス](https://learn.microsoft.com/ja-jp/entra/id-governance/microsoft-entra-id-governance-licensing-for-guest-users)」を参照してください。 エージェント ID のライセンス要件については、「[エージェント ID の管理](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview#license-requirements)」を参照してください。 テナント ガバナンス管理者と機能に適用されるライセンスについては、「[Microsoft Entra テナント ガバナンスのライセンス](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/licensing)」を参照してください。

### ライセンスの種類

次のライセンスは、商用クラウドおよび政府機関向けクラウドのMicrosoft Entra ID ガバナンスで使用できます。 テナントで必要なライセンスのラインアップは、テナントで使用している機能によって異なります。

- **無料** - Microsoft Azure、Microsoft 365などのMicrosoftクラウド サブスクリプションに含まれます。
- **Microsoft Entra ID P1** - Microsoft Entra ID P1 はスタンドアロン製品として利用できます。または、エンタープライズのお客様向けの Microsoft 365 E3、E5、E7、および中小企業向けのMicrosoft 365 Business Premiumに含まれています。
- **Microsoft Entra ID P2** - Microsoft Entra ID P2 はスタンドアロン製品として使用できます。また、企業のお客様向けに Microsoft 365 E5 または E7 に含まれています。
- **Microsoft Entra ID ガバナンス** - Microsoft Entra ID ガバナンスは、Microsoft Entra ID P1 および P2 のお客様が利用できる高度な ID ガバナンス機能のセットです。 Microsoft Entra ID ガバナンス は、6 つの製品として利用可能です: **Microsoft Entra ID ガバナンス**、**Microsoft Entra ID ガバナンス Step Up for Microsoft Entra ID P2**、**Entra ID ガバナンス フロントライン ワーカー**、**Microsoft Entra ID ガバナンス Step Up for Microsoft Entra ID F2**、**Microsoft Entra ID ガバナンス for Government**、および**Microsoft Entra ID ガバナンス Add-on for Microsoft Entra ID P2 for Government**。 これら 6 つの製品は、前提条件のみが異なります。エンタイトルメント管理、特権 ID 管理とアクセス レビューの両方の機能 (Microsoft Entra ID P2) と、追加の高度な ID ガバナンス機能が含まれています。 次のセクションでは、これらの製品のさまざまな前提条件について詳しく説明します。
- **Microsoft Entra スイート** - Microsoft Entra スイートは、Microsoft Entra ID P1 および P2 のお客様が利用できる、従業員アクセスのための完全なクラウドベースのソリューションです。 Microsoft Entra スイートは、Microsoft Entra Private Access、Microsoft Entra Internet Access、Microsoft Entra ID ガバナンス、Microsoft Entra ID 保護、および Microsoft Entra Verified ID。 Microsoft Entra ID ガバナンス部分は、**Microsoft Entra ID ガバナンス** 製品と同じ ID ガバナンス機能を提供します。 違いは、前提条件が異なっていることです。
- **Microsoft Agent 365** - Microsoft Agent 365 は、エージェント ID の ID ガバナンス機能を提供し、Entra のエンタイトルメント管理によるエージェントとサービス プリンシパルのアクセス ガバナンス、ライフサイクル ワークフローによる追加の自動化、およびスポンサーがエージェント ID とアクセス ライフサイクルを管理するためのエンド ユーザー エクスペリエンスを提供します。 次のセクションでは、前提条件と機能について詳しく説明します。 Microsoft エージェント 365 の詳細については、「[Microsoft Agent 365](https://www.microsoft.com/licensing/faqs/122)を参照してください。

注

一部のMicrosoft Entra ID ガバナンスシナリオは、Microsoft Entra ID ガバナンスでカバーされていない他の機能に依存するように構成できます。 これらの機能には、追加のライセンス要件がある場合があります。 他の機能を使用したガバナンス シナリオの詳細については、 [ID ガバナンスの概要](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-overview) ページを参照してください。

Government 向けのMicrosoft Entra ID ガバナンスと、Microsoft Entra ID P2 for Government 製品のMicrosoft Entra ID ガバナンス アドオンは、米国政府機関向けコミュニティ クラウド (GCC)、GCC-High、および国防総省のクラウド環境で利用できます。

#### ガバナンス製品と前提条件

従業員向けのMicrosoft Entra ID ガバナンス機能は、現在、6 つのスタンドアロン製品で利用できます。 これら 6 つの製品は、同じ ID ガバナンス機能を提供します。 6 つの製品の違いは、前提条件が異なっていることです。

- Microsoft Entra ID ガバナンス または Microsoft Entra ID ガバナンス for Government のサブスクリプションは、製品条項で Microsoft Entra ID ガバナンス(ユーザー SL) 製品として記載されていますが、そのテナントには  または  サービスプランを含む別の製品へのアクティブなサブスクリプションも必要です。 この前提条件を満たす製品の例としては、**Microsoft Entra ID P1**、**Microsoft 365 E3/E5/A3/G3/G5**、または **Enterprise Mobility + Security E3/E5** があります。
- **Microsoft Entra ID ガバナンス Step Up for Microsoft Entra ID P2** または **Microsoft Entra ID ガバナンス Add-on for Microsoft Entra ID P2 for Government** は、製品条項に **Microsoft Entra ID ガバナンス P2** 製品として記載されていますが、テナントに `AAD_PREMIUM_P2` サービス プランを含む別の製品のアクティブなサブスクリプションも必要です。 この前提条件を満たす製品の例としては、**Microsoft Entra ID P2**、**Microsoft 365 E5/A5/G5**、**Enterprise Mobility + Security E5**、**Microsoft 365 E5/F5 Security** または **Microsoft 365 F5 Security + Compliance** などがあります。
- **Entra ID Governance Frontline Worker (User SL)** 製品のサブスクリプションでは、テナントにも、`AAD_PREMIUM` または `AAD_PREMIUM_P2` サービス プランを含む別の製品へのアクティブなサブスクリプションが必要です。 この前提条件を満たす製品の例としては、Microsoft Entra ID P1、Microsoft 365 E3/E5/A3/G3/G5、Enterprise Mobility + Security E3/E5、Microsoft 365 F1/F3。
- **Microsoft Entra ID ガバナンス Step-Up for Microsoft Entra ID F2** のサブスクリプションは、製品の用語において **Microsoft Entra ID ガバナンス F2** または **Microsoft Entra ID ガバナンス Step-Up for Microsoft Entra ID F2 for Frontline Worker (User SL)** として記載されています。テナントは、`AAD_PREMIUM_P2` サービス プランを含む別の製品へのアクティブなサブスクリプションも保持している必要があります。 この前提条件を満たす製品の例としては、**Microsoft Entra ID F2**があります。
- **Microsoft Agent 365** のサブスクリプションでは、テナントにも、`AAD_PREMIUM` サービス プランを含む別の製品へのアクティブなサブスクリプションが必要です。 この前提条件を満たす製品の例としては、**Microsoft Entra ID P1** または **Microsoft 365 E3** があります。

Microsoft Entra ID ガバナンス機能は、Microsoft Entra スイートおよび Microsoft 365 E7 にも含まれています。 使用可能なMicrosoft Entra スイート製品には、**Microsoft Entra スイート (User SL)**、**Microsoft Entra スイート アドオン for Microsoft Entra ID F2 for FLW (User SL)**、**Microsoft Entra スイート アドオン for Microsoft Entra ID P2 (User SL)**、**Microsoft Entra スイート アドオン for Microsoft Entra ID P2 EDU (User SL)**、**Microsoft Entra スイート FLW (User SL)**、および**Microsoft Entra スイート for EDU (User SL)**が含まれます。

[ライセンスの製品名とサービス プラン識別子には、前提条件となるサービス プラン](https://learn.microsoft.com/ja-jp/entra/identity/users/licensing-service-plan-reference)を含む追加の製品が一覧表示されます。

注

Microsoft Entra ID ガバナンス製品の前提条件のサブスクリプションがテナントでアクティブになっている必要があります。 前提条件がない場合、またはサブスクリプションの有効期限が切れた場合、Microsoft Entra ID ガバナンスシナリオが想定どおりに機能しない可能性があります。

Microsoft Entra ID ガバナンス製品の前提条件製品がテナントに存在するかどうかを確認するには、Microsoft Entra 管理センターまたはMicrosoft 365 管理センターを使用して製品の一覧を表示できます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com) に [License Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#license-administrator) としてサインインします。
2. **[請求]**&gt;**[ライセンス]** に移動します。
3. [ **管理** ] メニューで、[ **ライセンスされた機能**] を選択します。 情報バーは、現在のMicrosoft Entra IDライセンス プランを示します。
4. テナント内の既存の製品を表示するには、[ **管理** ] メニューで [ **すべての製品**] を選択します。

ゲスト ユーザーのガバナンスでは、ゲスト課金用に Azure サブスクリプションを選択する必要があります。 詳細については、「ゲスト ユーザーの[Microsoft Entra ID ガバナンスライセンス](https://learn.microsoft.com/ja-jp/entra/id-governance/microsoft-entra-id-governance-licensing-for-guest-users)を参照してください。

### 試用版の開始

Microsoft Entra ID P1 など、適切な前提条件製品を既に購入しており、Microsoft Entra ID ガバナンスをまだ使用していない、または以前に試用していない商用テナントのグローバル管理者は、テナント内でMicrosoft Entra ID ガバナンスの試用版を要求できます。

1. [Microsoft 365 管理センター](https://admin.microsoft.com/AdminPortal/Home)に[グローバル管理者としてサインインします](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)
2. [ **課金** ] メニューで、[ **サービスの購入**] を選択します。
3. [**すべての製品カテゴリを検索** ボックスに「`"Microsoft Entra ID ガバナンス"`」と入力します。
4. **Details** **Microsoft Entra ID ガバナンス** を選択して、製品の試用版と購入情報を表示します。 テナントが Microsoft Entra ID P2 を利用している場合は、以下の **Microsoft Entra ID P2 用 Microsoft Entra ID ガバナンスの強化**の下にある **詳細** を選択してください。
5. 製品の詳細ページで、[ **無料試用版の開始**] を選択します。

### Microsoft Entra ID ガバナンス 機能

次の表に、メンバー ユーザーのMicrosoft Entra ID ガバナンス機能のライセンス要件を示します。 Microsoft Entra スイートには、Microsoft Entra ID ガバナンスのすべての機能が含まれています。 Microsoft 365 E7 には、Entra スイートおよび Agent 365 を通じてのすべての ID ガバナンス機能も含まれています。 エンタイトルメント管理、アクセス レビュー、ライフサイクル ワークフローのライセンス情報は、表の後に記載されています。

#### ライセンス別の機能

次の表に、各ライセンスで使用できる ID ガバナンスに関連付けられている機能を示します。 その他の機能の詳細については、「[Microsoft Entra プランと価格](https://www.microsoft.com/security/business/microsoft-entra-pricing)を参照してください。 すべての機能がすべてのクラウドで利用できるわけではありません。Azure Governmentについては、[Microsoft Entra機能の可用性](https://learn.microsoft.com/ja-jp/entra/identity/authentication/feature-availability)に関する記事を参照してください。

| 特徴 | Free | Microsoft Entra ID P1 | Microsoft Entra ID P2 | Microsoft Entra ID ガバナンス | Microsoft Entra スイート | Microsoft エージェント 365 | Microsoft 365 E7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **プロビジョニング** |  |  |  |  |  |  |  |
| [API 駆動型のプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/inbound-provisioning-api-concepts) |  | ✅ | ✅ | ✅ | ✅ |  | ✅ |
| [人事主導のプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/what-is-hr-driven-provisioning) |  | ✅ | ✅ | ✅ | ✅ |  | ✅ |
| [アカウントの検出](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/how-to-account-discovery) |  |  |  | ✅ | ✅ |  | ✅ |
| [SaaS アプリへの自動ユーザー プロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tutorial-list) | ✅ | ✅ | ✅ | ✅ | ✅ |  | ✅ |
| [SaaS アプリへの自動グループ プロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tutorial-list) |  | ✅ | ✅ | ✅ | ✅ |  | ✅ |
| [オンプレミス アプリへの自動プロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-application-provisioning-architecture) |  | ✅ | ✅ | ✅ | ✅ |  | ✅ |
| [ユーザーのテナント間同期 (同じクラウド)](https://learn.microsoft.com/ja-jp/entra/identity/multi-tenant-organizations/cross-tenant-synchronization-configure?pivots=cross-cloud-synchronization) |  | ✅ | ✅ | ✅ | ✅ |  | ✅ |
| [グループのテナント間同期 (同じクラウド)](https://learn.microsoft.com/ja-jp/entra/identity/multi-tenant-organizations/cross-tenant-synchronization-configure?pivots=cross-cloud-synchronization) |  |  |  | ✅ | ✅ |  | ✅ |
| [クラウド間同期](https://learn.microsoft.com/ja-jp/entra/identity/multi-tenant-organizations/cross-tenant-synchronization-configure?pivots=cross-cloud-synchronization) |  |  |  | ✅ | ✅ |  | ✅ |
| **ライフサイクル ワークフロー (LCW)** | **無料** | **Microsoft Entra ID P1** | **Microsoft Entra ID P2** | **Microsoft Entra ID ガバナンス** | **Microsoft Entra スイート** | **Microsoft エージェント 365** | **Microsoft 365 E7** |
| [ライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/what-are-lifecycle-workflows) |  |  |  | ✅ | ✅ |  | ✅ |
| [LCW + カスタム拡張機能 (Logic Apps)](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-extensibility) |  |  |  | ✅ | ✅ |  | ✅ |
| [LCW + エージェント ID スポンサーシップ タスク](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-sponsor-tasks) |  |  |  |  |  | ✅ | ✅ |
| **アクセスレビュー (AR)** | **無料** | **Microsoft Entra ID P1** | **Microsoft Entra ID P2** | **Microsoft Entra ID ガバナンス** | **Microsoft Entra スイート** | **Microsoft エージェント 365** | **Microsoft 365 E7** |
| [AR - 以前は Microsoft Entra ID P2 で一般公開されていた機能](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [AR - グループの PIM (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review-pim-for-groups) |  |  |  | ✅ | ✅ |  | ✅ |
| [AR - レビューでアクティブなユーザーがいない非アクティブなユーザーを対象にしたレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review#scope) |  |  |  | ✅ | ✅ |  | ✅ |
| [AR - レビュー担当者の非アクティブユーザーのレビュー意思決定ヘルパーを使用して、アクティブユーザーと非アクティブユーザーを対象にしたレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/review-recommendations-access-reviews#inactive-user-recommendations) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [AR - Machine Learning 支援アクセス認定とレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/review-recommendations-access-reviews#user-to-group-affiliation) |  |  |  | ✅ | ✅ |  | ✅ |
| [AR - カタログ アクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/catalog-access-reviews) |  |  |  | ✅ | ✅ |  | ✅ |
| [AR - カスタム データを提供するリソース](https://learn.microsoft.com/ja-jp/entra/id-governance/custom-data-resource-access-reviews) |  |  |  | ✅ | ✅ |  | ✅ |
| **エンタイトルメント管理 (EM)** | **無料** | **Microsoft Entra ID P1** | **Microsoft Entra ID P2** | **Microsoft Entra ID ガバナンス** | **Microsoft Entra スイート** | **Microsoft エージェント 365** | **Microsoft 365 E7** |
| [EM - Microsoft Entra ID P2 で従来から一般提供されていた機能](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [EM - アクセス パッケージに割り当てられたユーザー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#allow-users-service-principals-and-agent-identities-in-your-directory-to-request-the-access-package) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [EM - アクセス パッケージに割り当てられたエージェント ID とサービス プリンシパル](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#allow-users-service-principals-and-agent-identities-in-your-directory-to-request-the-access-package) |  |  |  |  |  | ✅ | ✅ |
| [EM - ユーザーが自分でアクセスを要求する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [EM - 管理者がユーザー (ゲストを含む) に割り当てを直接割り当てます](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#directly-assign-an-identity) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [EM - 管理者は、エージェント ID とサービス プリンシパルを直接割り当てます](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#directly-assign-any-identity) |  |  |  |  |  | ✅ | ✅ |
| [EM - 管理者は任意のユーザーを直接割り当てることができます。まだディレクトリに登録されていないユーザーについては、メールアドレスを使用します](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#directly-assign-any-identity) |  |  |  | ✅ | ✅ |  | ✅ |
| [EM - 従業員に代わって要求を行う管理者](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-behalf) |  |  |  | ✅ | ✅ |  | ✅ |
| [EM - 所有者やスポンサーは、自身のエージェント ID またはサービス プリンシパルを代表してアクセス権を要求します](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-behalf#scenarios-for-requesting-on-behalf-of-agent-identities) |  |  |  |  |  | ✅ | ✅ |
| **EM - サポートされているリソース** | **無料** | **Microsoft Entra ID P1** | **Microsoft Entra ID P2** | **Microsoft Entra ID ガバナンス** | **Microsoft Entra スイート** | **Microsoft Agent 365** | **Microsoft 365 E7** |
| [EM - アクセス パッケージに含まれるグループとチーム](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources#add-a-group-or-team-resource-role) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [EM - アクセス パッケージにおけるグループ所有権およびメンバーシップの適格性 (グループ用 PIM)](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-eligible) |  |  |  | ✅ | ✅ |  | ✅ |
| [EM - アクセス パッケージ内のアプリケーション](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources#add-an-application-resource-role) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [EM - アクセス パッケージ内の SharePoint サイト](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources#add-a-sharepoint-site-resource-role) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [EM - Microsoft Entra ロール (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-roles) |  |  |  | ✅ | ✅ |  | ✅ |
| [EM - SAP Identity Access Governance (IAG) ビジネス ロール (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-sap-integration) |  |  |  | ✅ | ✅ |  | ✅ |
| [EM - アクセス パッケージの API アクセス許可](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources#add-an-api-permission) |  |  |  |  |  | ✅ | ✅ |
| **EM - 承認オプション** | **無料** | **Microsoft Entra ID P1** | **Microsoft Entra ID P2** | **Microsoft Entra ID ガバナンス** | **Microsoft Entra スイート** | **Microsoft エージェント 365** | **Microsoft 365 E7** |
| [EM - アクションが実行されない場合は、代替承認者による複数段階の承認](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy) |  |  | ✅ | ✅ | ✅ | ✅ | ✅ |
| [EM - 特定の承認者](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy) |  |  | ✅ | ✅ | ✅ | ✅ | ✅ |
| [EM - 承認者としてのマネージャー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [EM - 承認者として内部スポンサー (担当者の所属組織)](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [EM - 承認者としての外部スポンサー (担当者の接続された組織から)](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [EM - 承認者としてのスポンサー (担当者のユーザー プロファイルから)](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy) |  |  |  | ✅ | ✅ |  | ✅ |
| [EM - 承認者としての Agent ID スポンサー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy) |  |  |  |  |  | ✅ | ✅ |
| [EM - カスタム拡張機能を使用して承認要件を外部で決定する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-dynamic-approval) |  |  |  | ✅ | ✅ |  | ✅ |
| [EM - 承認のために追加の要求者情報を収集する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy#collect-additional-requestor-information-for-approval) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| **EM - ライフサイクル** | **無料** | **Microsoft Entra ID P1** | **Microsoft Entra ID P2** | **Microsoft Entra ID ガバナンス** | **Microsoft Entra スイート** | **Microsoft Agent 365** | **Microsoft 365 E7** |
| [EM - アクセス パッケージの割り当ての有効期限](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-lifecycle-policy) |  |  | ✅ | ✅ | ✅ | ✅ | ✅ |
| [EM - 外部ユーザーのライフサイクルを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users#manage-the-lifecycle-of-external-users) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [EM - ゲストを管理対象としてマークする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-manage-lifecycle) |  |  |  | ✅ | ✅ |  | ✅ |
| **EM - その他の機能** | **Free** | **Microsoft Entra ID P1** | **Microsoft Entra ID P2** | **Microsoft Entra ID ガバナンス** | **Microsoft Entra スイート** | **Microsoft エージェント 365** | **Microsoft 365 E7** |
| [EM - 職務の分離](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [EM - カスタム拡張機能 (Logic Apps)](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration) |  |  |  | ✅ | ✅ |  | ✅ |
| [EM - 自動割り当てポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy) |  |  |  | ✅ | ✅ |  | ✅ |
| [EM - 検証済み ID の統合](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-verified-id-settings) |  |  |  | ✅ | ✅ |  | ✅ |
| [EM - Microsoft Entra ID 保護統合](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-configure-id-protection-approvals) |  |  |  | ✅ | ✅ |  | ✅ |
| [EM - Microsoft Purview インサイダー リスク管理統合](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-configure-insider-risk-management-approvals) |  |  |  | ✅ | ✅ |  | ✅ |
| [EM - 条件付きアクセススコープ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users#review-your-conditional-access-policies) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| **マイ アクセス** | **無料** | **Microsoft Entra ID P1** | **Microsoft Entra ID P2** | **Microsoft Entra ID ガバナンス** | **Microsoft Entra スイート** | **Microsoft エージェント 365** | **Microsoft 365 E7** |
| [マイ アクセス ポータル](https://learn.microsoft.com/ja-jp/entra/id-governance/my-access-portal-overview) |  |  | ✅ | ✅ | ✅ | ✅ | ✅ |
| [EM - マイ アクセス検索](https://learn.microsoft.com/ja-jp/entra/id-governance/my-access-portal-overview) |  |  | ✅ | ✅ | ✅ | ✅ | ✅ |
| [EM - マイ アクセスで推奨されるアクセス パッケージ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-suggested-access-packages) |  |  |  | ✅ | ✅ |  | ✅ |
| [EM - 申請者が、マイ アクセス (プレビュー) で承認者の詳細を確認できるようにするかどうかを構成します](https://learn.microsoft.com/ja-jp/entra/id-governance/my-access-approver-details) |  |  |  | ✅ | ✅ |  | ✅ |
| [EM - マイ アクセスで承認を委任する (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/my-access-portal-overview) |  |  |  | ✅ | ✅ |  | ✅ |
| **Privileged Identity Management (PIM)** | **無料** | **Microsoft Entra ID P1** | **Microsoft Entra ID P2** | **Microsoft Entra ID ガバナンス** | **Microsoft Entra スイート** | **Microsoft エージェント 365** | **Microsoft 365 E7** |
| [Privileged Identity Management (PIM)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [グループの PIM](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/concept-pim-for-groups) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [PIM 条件付きアクセス制御](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings#on-activation-require-microsoft-entra-conditional-access-authentication-context) |  |  | ✅ | ✅ | ✅ |  | ✅ |
| [PIM - ロールアクティブ化のカスタム拡張機能 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/privileged-identity-management-custom-extensions) |  |  |  | ✅ | ✅ |  | ✅ |
| **その他** | **無料** | **Microsoft Entra ID P1** | **Microsoft Entra ID P2** | **Microsoft Entra ID ガバナンス** | **Microsoft Entra スイート** | **Microsoft エージェント 365** | **Microsoft 365 E7** |
| [ID ガバナンス ダッシュボード](https://learn.microsoft.com/ja-jp/entra/id-governance/governance-dashboard) |  | ✅ | ✅ | ✅ | ✅ |  | ✅ |
| [分析情報とレポート - 非アクティブなゲスト アカウント](https://learn.microsoft.com/ja-jp/entra/identity/users/clean-up-stale-guest-accounts) |  |  |  | ✅ | ✅ |  | ✅ |
| [条件付きアクセス - 利用規約への同意確認](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/terms-of-use) |  | ✅ | ✅ | ✅ | ✅ |  | ✅ |
| [エージェント ID の既定の非アクティブ ポリシー (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-default-inactivity-policy) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [エージェント ID ライフサイクル ポリシー (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-lifecycle-policies) |  |  |  |  |  | ✅ | ✅ |

#### エンタイトルメント管理

この機能を使用するには、組織のメンバー ユーザーのMicrosoft Entra ID ガバナンス サブスクリプションが必要です。 この機能内の一部の機能は、Microsoft Entra ID P2 サブスクリプションで動作できます。 この機能内の一部の機能には、ゲスト課金が必要です。

#### アクセス レビュー

この機能を使用するには、組織のメンバー ユーザーのMicrosoft Entra ID ガバナンス サブスクリプションが必要です。これには、アクセス権を確認している従業員やアクセス権をレビューしているすべての従業員が含まれます。 この機能内の一部の機能は、Microsoft Entra ID P2 サブスクリプションで動作する場合があります。 この機能内の一部の機能には、ゲスト課金が必要です。

#### ライフサイクル ワークフロー

ライフサイクル ワークフローのMicrosoft Entra ID ガバナンス ライセンスを使用すると、次のことができます。

- 合計 50 ワークフローまで作成、管理、削除できます。
- オンデマンドおよびスケジュールされたワークフロー実行をトリガーします。
- 既存のタスクを管理および構成して、ニーズに固有のワークフローを作成します。
- ワークフローで使用するカスタム タスク拡張機能を最大 100 個作成します。

エージェント ID スポンサーの再割り当て以外のタスクでこの機能を使用するには、組織のメンバー ユーザーにMicrosoft Entra ID ガバナンス サブスクリプションが必要です。 この機能内の一部の機能には、ゲスト課金が必要です。

### Privileged Identity Management

Microsoft Entra Privileged Identity Managementを使用するには、テナントに有効なライセンスが必要です。 この記事では、Privileged Identity Managementを使用するためのライセンス要件について説明します。 Privileged Identity Managementを使用するには、次のいずれかのライセンスが必要です。

#### PIM の有効なライセンス

PIM とそのすべての設定を使用するには、Microsoft Entra ID ガバナンス ライセンスまたは Microsoft Entra ID P2 ライセンスが必要です。 現在、アクセス レビューは、Microsoft Entra ID を持つサービス プリンシパル、Microsoft Entra ID P2 に関連付けられたリソース ロール、またはテナント内で Microsoft Entra ID ガバナンス エディションがアクティブなユーザーに対して範囲を設定することができます。

#### PIM に必要なライセンス

ディレクトリに、次のカテゴリのユーザーに対して Microsoft Entra ID P2 または Microsoft Entra ID ガバナンス ライセンスがあることを確認します。

- PIM を使用して管理されるMicrosoft Entra IDロールまたはAzure ロールに対する有資格割り当てまたは期限付き割り当てがあるユーザー
- グループの PIM のメンバーまたは所有者として、資格のある割り当てまたは期限付きの割り当てを持つユーザー
- PIM でアクティブ化要求を承認または却下できるユーザー
- アクセス レビューに割り当てられたユーザー
- アクセス レビューを実行するユーザー

#### PIM のライセンスの有効期限が切れた場合

Microsoft Entra ID P2、Microsoft Entra ID ガバナンス、または試用版ライセンスの有効期限が切れると、Privileged Identity Management機能はディレクトリで使用できなくなります。

- Microsoft Entra ロールへの永続的なロールの割り当ては影響を受けません。
- Microsoft Entra 管理センターのPrivileged Identity Management サービス、および Privileged Identity Management のGraph API コマンドレットと PowerShell インターフェイスは、ユーザーが特権ロールをアクティブ化したり、特権アクセスを管理したり、特権ロールのアクセス レビューを実行したりできなくなります。
- ユーザーは特権ロールをアクティブ化できなくなるので、Microsoft Entra ロールの有資格ロールの割り当ては削除されます。
- Microsoft Entraロールに対する進行中のアクセス レビューはすべて終了し、Privileged Identity Managementの構成設定が削除されます。
- Privileged Identity Managementは、ロールの割り当ての変更に関する電子メールを送信しなくなりました。

### API 駆動型のプロビジョニング

この機能は、Microsoft Entra ID P1、P2、および Microsoft Entra ID ガバナンス サブスクリプションで使用できます。 サブスクリプション ライセンスには、[/bulkUpload](https://learn.microsoft.com/ja-jp/graph/api/synchronization-synchronizationjob-post-bulkupload) API を使用して取得され、オンプレミスの Active DirectoryまたはMicrosoft Entra IDにプロビジョニングされるすべてのIDに対して十分なライセンス数が必要です。

#### ライセンス シナリオ

| カスタマー ライセンス | API 駆動型のプロビジョニングのテナント レベルで適用される使用制限 |
| --- | --- |
| Microsoft Entra ID P1 または P2 | 1 日の使用量クォータ (24 時間にわたってアップロードできるユーザー レコードの数): **100,000 個のユーザー レコード (最大 50 レコードを含む各要求で 2000 /bulkUpload API 呼び出し**)。各フローの API 駆動型プロビジョニング ジョブの最大数: 2o オンプレミスの Active Directoryへの API 駆動型プロビジョニング用の最大 2 つのアプリ。o Microsoft Entra IDへの API 駆動型プロビジョニング用の最大 2 つのアプリ。 |
| Microsoft Entra ID ガバナンス と Microsoft Entra ID P1 または P2 | 1 日の使用量クォータ (24 時間にわたってアップロードできるユーザー レコードの数): **300,000 ユーザー レコード (最大 50 レコードを含む各要求で 6000 /bulkUpload API 呼び出し**)。各フローの API 駆動型プロビジョニング ジョブの最大数: 20o オンプレミスの Active Directoryへの API 駆動型プロビジョニング用の最大 20 個のアプリ。o Microsoft Entra IDへの API 駆動型プロビジョニング用の最大 20 個のアプリ。 |

### アカウントの検出

アカウントの検出には、Microsoft Entra ID ガバナンス アドオンまたはMicrosoft Entra スイートが必要です。 この機能を使用すると、管理者はターゲット アプリケーション内の既存のユーザー アカウントを検出し、一致する Entra アカウントを持っているユーザーまたは孤立したアカウントを特定できます。 詳細については、「 [アカウント検出を使用してターゲット アプリケーションの ID を検出する」を](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/how-to-account-discovery)参照してください。

### ライセンスに関する FAQ

#### ID ガバナンス機能を使用するには、ライセンスをユーザーに割り当てる必要がありますか?

ユーザーに Microsoft Entra ID ガバナンス ライセンスを割り当てる必要はありませんが、ID ガバナンス機能のスコープまたは構成者にすべてのメンバー ユーザーを含めるには、ライセンスの数が必要です。 さらに、次の回答で説明するように、管理するゲスト ユーザーがある場合は、ゲスト課金モデルを有効にする必要があります。

#### ビジネスゲスト向けのMicrosoft Entra ID ガバナンス機能の使用ライセンスを取得するにはどうすればよいですか?

Microsoft Entra ID ガバナンスでは、従業員のライセンスとは異なり、Azure サブスクリプションが必要なゲスト ユーザーの月間アクティブ ユーザー (MAU) ライセンスを利用します。

ゲスト課金モデルでは、ユーザーの認証場所に関係なく、ゲストは *userType* of Guest によって識別されます。 *userType* of Guest は、すべての B2B 招待メソッドの既定の userType であり、ID 管理者が設定することもできます。 毎月の請求には、その月に 1 つ以上のガバナンス アクションを持つ各ゲスト ユーザーのレコードが含まれます。 価格の詳細については、Azure価格のページを参照してください。

詳細については、「ゲスト ユーザーの[Microsoft Entra ID ガバナンスライセンス](https://learn.microsoft.com/ja-jp/entra/id-governance/microsoft-entra-id-governance-licensing-for-guest-users)を参照してください。

#### ライセンスの有効期限が切れたら PIM はどうなりますか?

Microsoft Entra ID P2 または Microsoft Entra ID ガバナンス ライセンスの有効期限が切れたり、試用が終了したりすると、Privileged Identity Management機能はディレクトリで使用できなくなります。 次に示す変更は、Microsoft Entra ロールの PIM、Azure リソースの PIM、グループの PIM に適用されます。

- 有効な永続割り当てには影響がありません。
- 期限付きのアクティブな割り当ては、永続的なアクティブ状態へと変更されます。つまり、指定された時間に有効期限が切れることがなくなります。
- ユーザーが今後特権ロールをアクティブ化できなくなるため、候補ロールの割り当ては削除されます。
- Microsoft Entra 管理センターや Azure ポータルの Privileged Identity Management ブレード、API、PowerShell インターフェイスでは、ユーザーはロールのアクティベーションや割り当て管理、特権ロールのアクセスレビューを行うことができなくなります。
- 進行中のMicrosoft Entraロールのアクセス レビューは終了し、Privileged Identity Management（PIM）の構成設定は削除されます。
- Privileged Identity Managementは、ロールの割り当ての変更と PIM アラートに関する電子メールを送信しなくなります。

#### Microsoft Entra ID P2 ライセンスに IGA の機能は追加されますか?

Microsoft Entra ID P2 で現在一般公開されているすべての機能は残りますが、新しい ID ガバナンスと管理 (IGA) の機能は Microsoft Entra ID P2 SKU に追加されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/lifecycle-workflow-audits"} -->
## ライフサイクル ワークフローの監査 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-audits
- Summary: ライフサイクル ワークフローを含む監査ログに関する情報

ライフサイクル ワークフローを使用して作成されたワークフローを使用すると、組織内の ID ライフサイクルの Joiner-Mover-Leaver (JML) モデルに分類される場所に関係なく、ユーザーのライフサイクル タスクを自動化できます。 ワークフローが正しく処理されるようにすることは、組織のライフサイクル管理プロセスの重要な部分です。 ワークフローが正しく処理されないと、セキュリティとコンプライアンスに関する多くの問題が発生するおそれがあります。 監査ログを使用すると、ライフサイクル ワークフローが最大 30 日以内に完了するすべてのアクションが記録されます。

### 監査ログ

ワークフローが処理されるたびに、イベントがログに記録されます。 これらのイベントは **監査ログ** セクションに格納され、履歴および監査の目的でワークフローに関する情報を取得するために使用できます。 監査ログ サービス、カテゴリ、およびアクティビティは頻繁に変更される可能性があります。

[Image: ワークフロー監査ログのスクリーンショット。]

[ **監査ログ** ] ページには、ライフサイクル ワークフローが実行したすべてのアクションの順次一覧が日付別に表示されます。 この情報から、次のパラメーターに基づいてフィルター処理できます。

| フィルター | 説明 |
| --- | --- |
| 日付 | 監査ログの特定の範囲を 24 時間から 30 日間までフィルター処理できます。 |
| 日付オプション | テナントの現地時刻または UTC でフィルター処理できます。 |
| Service | ライフサイクル ワークフロー サービス。 |
| カテゴリ | ログに記録されるイベントのカテゴリ。 次の内容に分かれています。 **その他**- カスタム タスクに関連するイベント。**TaskManagement** - ライフサイクル ワークフローによってログに記録されるタスク関連のイベント。 **WorkflowManagement** - ワークフロー自体を処理するイベント。 |
| 活動 | カテゴリに基づく特定のアクティビティに基づいてフィルター処理できます。 |

この情報をフィルター処理すると、次のような他の情報をログに表示することもできます。

- **状態**: ログに記録されたイベントが成功したかどうか。
- **状態の理由**: イベントが失敗した場合は、理由が示されます。
- **ターゲット**: ログに記録されたイベントが実行された相手。 Microsoft Entra オブジェクト ID として指定された情報。
- **開始者 (アクター):** ログに記録されるイベントの実行者。 ユーザー名として指定された情報。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/lifecycle-workflow-execution-conditions"} -->
## ライフサイクル ワークフローの実行条件とスケジュール設定 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-execution-conditions
- Summary: ライフサイクル ワークフローの実行条件に関する概念記事。

ライフサイクル ワークフローを使用して作成されたワークフローを使用すると、組織内のユーザーのライフサイクルの結合者、ムーバー、および脱退者モデルのどこに分類されているかに基づいて、ユーザーの一般的なタスクを自動化できます。 これらのワークフローは、特定のユーザーに対して手動で (オンデマンドで) 実行することも、ユーザーがワークフローの定義された実行条件を満たしている場合はスケジュールに基づいて実行することもできます。 これらの実行条件は、トリガーとスコープの 2 つの部分で定義されます。 この記事では、実行条件、ワークフロー トリガーとスコープの違い、およびスケジュールされたワークフローがユーザーに対して実行される条件について説明します。

### ワークフローの実行条件

ユーザーがスケジュールに基づいてワークフローを実行するには、まず実行条件を満たす必要があります。 実行条件は次で構成されます。

- トリガー: ワークフローがユーザーに対して実行される条件を定義します。
- スコープ: ワークフローを実行するユーザーを定義します。

選択するトリガーは、ユーザーに対して実行するワークフローの種類によって異なり、選択したスコープは選択したトリガーに基づいています。

[Image: ワークフローの実行条件の [トリガーの詳細] セクションのスクリーンショット。]

サポートされているトリガーは多数ありますが、一部は特定のワークフロー テンプレートでのみ使用できます。

- **時間ベースの属性**: ワークフローは、ユーザーの日付属性が正確なオフセットまたは相対時間範囲を満たす場合にスケジュールに従ってトリガーされます。
- **属性の変更**: ワークフローは、属性の変更が発生したときにスケジュールに従ってトリガーされます。
- **グループ メンバーシップの変更**: ワークフローは、グループ メンバーシップの変更が発生したときにスケジュールに従ってトリガーされます。
- **サインイン アクティビティ**: ユーザーが最後にサインインしてから最小日数が経過すると、ワークフローがスケジュールに従ってトリガーされます。
- **オンデマンドのみ**: ワークフローは手動でのみトリガーされます。

注

**オンデマンドのみの**トリガーは、オンデマンド専用としてマークされているワークフロー テンプレートで使用できる唯一のトリガーです。 ワークフロー テンプレートとその互換性のあるトリガーの完全な一覧については、「 [ライフサイクル ワークフローのテンプレートとカテゴリ](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates)」を参照してください。

### 時間ベースの属性トリガー

**時間ベースの属性**トリガーは、各ユーザーの日付型の属性に基づいてワークフローを実行します。 日付の前または後の正確な日数、日数の範囲、または最大日数を一致させることができます。 たとえば、ユーザーの採用日の 7 日前に実行されるようにワークフローを構成したり、過去 7 日以内に採用日を持つユーザーと一致させたりすることができます。

このトリガーでは、イベント属性は時刻ではなく日付を指定します。 トリガーは、協定世界時 (UTC) の日付と一致します。 一致する日は UTC の 00:00 から始まり、スコープ ルールも満たすユーザーは、その日の最初のスケジュールされた評価でスコープに分類されます。

Important

組織が複数のタイム ゾーンにわたって運用している場合は、UTC 日の開始が各ユーザーのローカル タイム ゾーンにどのようにマップされるかを確認します。 一致する日付は、一部のローカル タイム ゾーンで前のカレンダーの日に開始できます。 日付属性とワークフロー スケジュールを構成するときに、これらの違いを考慮します。

ワークフローを作成または編集するときに、**[トリガーの詳細]** で **[時間ベースの属性]** を選択し、次のフィールドを構成します。

| トリガーの詳細 | 説明 |
| --- | --- |
| Operator | 1 日のオフセットに一致する場合は **[等しい]** を選択し、オフセットの範囲に一致する場合は **[次の間]** を選択し、指定した日数までのオフセットに一致する場合は **[以内]** を選択します。 |
| イベントからの日数 | イベント属性の日付を基準とした日数 (0 ~ 365) を入力します。 |
| イベントまでの日数 | **[範囲]** を選択した場合は、範囲のもう一方の端 (0 ～ 365 日) を入力します。 |
| イベントのタイミング | イベント属性の日付の前後にオフセットまたは範囲を適用するには、[ **前** ] または [ **後** ] を選択します。 日付の比較はすべて UTC を使用します。 イベントの日付自体と一致するには、**[等しい]** を選択し、**[イベントからの日数]** に「0」と入力して、**[指定日]** を選択します。 |
| イベント属性 | 評価するユーザー日付属性を選択します。 `employeeHireDate`、 `employeeLeaveDateTime`、 `createdDateTime` は常にオプションとして表示されます。 テナントにディレクトリ拡張機能属性が含まれている場合 (DateTime 型として指定する必要があります)、これらはドロップダウンにも表示されます。 |

注

ユーザーがトリガー条件を満たす前に、Microsoft Entra IDの各ユーザーのイベント属性を設定します。 詳細については、「[ライフサイクル ワークフローの属性を同期する方法](https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-lifecycle-workflow-sync-attributes)」を参照してください。

時間ベースの属性ルールは、特に **Between** 演算子を使用する場合に複雑になる場合があります。 [**ルール構文の表示**] を選択すると、ライフサイクル ワークフロー サービスが実行してルールを評価するMicrosoft Graphフィルター クエリが表示されます。

[Image: 時間ベースの属性トリガーの詳細のスクリーンショット。[ルール構文の表示] ボタンが強調表示されています。]

#### 時間ベースの比較の例

次の例では、イベント属性として `employeeHireDate` を使用します。 すべての日付と日のオフセットは、ユーザーのローカル タイム ゾーンではなく UTC で評価されます。 ユーザーが処理されるには、ワークフローのスコープ ルールも満たす必要があります。

| Scenario | Operator | イベントからの日数 | イベントまでの日数 | イベントのタイミング | 規則の構文 |
| --- | --- | --- | --- | --- | --- |
| ユーザーの入社日の 7 日前に実行します。 | **等しい** | 7 | N/A | **変更前** | employeeHireDate eq (system.now plus P7D) |
| ユーザーの採用日に実行します。 | **等しい** | 0 | N/A | **オン** | employeeHireDate eq system.now |
| 採用日が 1 日前から 7 日前のユーザーに一致します。 | **間 (あいだ)** | 1 | 7 | **変更後** | employeeHireDate ge (system.now マイナス P7D) and employeeHireDate le (system.now マイナス P1D) |
| 採用日が 7 日以内のユーザーと一致します。 | **以内** | 7 | N/A | **変更後** | employeeHireDate ge (system.now マイナス P7D) and employeeHireDate le system.now |

トリガーを評価するには、ワークフローとそのスケジュールの両方を有効にする必要があります。 スケジュールされた各評価で、ワークフローは、ユーザーが設定された比較条件とスコープを満たしているかどうかを確認します。 詳細については、「 ワークフローのスケジュール設定」を参照してください。

#### 時間ベースの属性スコープ

時間ベースの属性スコープを使用すると、タイム トリガーが満たされたときにワークフローを実行するユーザーを定義できます。

[Image: 時間ベースの属性トリガーのスコープ画面のスクリーンショット。]

時間ベースの属性トリガーのスコープを設定する場合、次の詳細が定義されます。

| スコープの詳細 | 説明 |
| --- | --- |
| スコープの種類 | ルールに基づく |
| ルール | 時間ベースの属性トリガーの範囲を満たす条件を定義します。 |

注

ルールの評価では、大文字と小文字を区別します。

### 属性変更トリガー

**属性変更**トリガーを使用すると、ユーザーの属性が変更されたタイミングに基づいてトリガーを設定できます。

[Image: ワークフローの属性変更トリガーのスクリーンショット。]

トリガーの種類が **属性の変更**であるワークフローを設定すると、次の詳細が定義されます。

| トリガーの詳細 | 説明 |
| --- | --- |
| トリガー属性 | トリガー属性は、ワークフローの実行をトリガーするために変更される属性を定義します。 カスタム属性トリガーを設定することもできます。 詳細については、「 [ライフサイクル ワークフローでカスタム属性トリガーを使用する (プレビュー)」](https://learn.microsoft.com/ja-jp/entra/id-governance/workflow-custom-triggers)を参照してください。 |
| アクション/演算子 | ワークフローの実行をトリガーする属性の変更を定義します。 |
| 価値 | トリガー属性の値。 |

#### 属性の変更が作用範囲を起動する

属性変更トリガー スコープを使用すると、属性変更トリガーが満たされたときにワークフローを実行するユーザーを定義できます。

属性変更トリガーのスコープを設定すると、次の詳細が定義されます。

| スコープの詳細 | 説明 |
| --- | --- |
| スコープの種類 | ルールに基づく |
| ルール | 属性変更トリガーの範囲を満たす条件を定義します。 |

注

ルールの評価では、大文字と小文字を区別します。

### グループ メンバーシップ変更トリガー

グループ メンバーシップの変更に基づいてトリガーされるワークフローの場合、ユーザーがグループに追加またはグループから削除されると、ワークフローはスケジュールに従って実行されます。

[Image: グループ メンバーシップの変更トリガーのスクリーンショット。]

トリガーの種類が **グループ メンバーシップの変更**であるワークフローを設定する場合は、次の詳細が定義されます。

| トリガーの詳細 | 説明 |
| --- | --- |
| アクション | 実行条件をトリガーするグループ メンバーシップの変更について説明します。 **グループに追加することも、グループ** **から削除することもできます**。 |

#### グループ メンバーシップの変更スコープ

グループ メンバーシップ変更スコープを使用すると、グループ メンバーシップ変更トリガーが満たされたときにワークフローを実行するユーザーを定義できます。

[Image: グループ メンバーシップの変更のスコープの設定のスクリーンショット。]

グループ メンバーシップ変更トリガーのスコープを設定する場合、次の詳細が定義されます。

| トリガーの詳細 | 説明 |
| --- | --- |
| スコープの種類 | グループ ベース。 |
| 選択したグループ | トリガー アクションの基になっているグループを定義します。 |

### サインイン非アクティブ トリガー

**サインイン非アクティブ** トリガーを使用すると、ユーザーが最後にサインインしてから一定の日数が経過した日時に基づいてトリガーを設定できます。

[Image: サインイン非アクティブ トリガーのスクリーンショット。]

サインイン非アクティブ トリガーのスコープを設定する場合、次の詳細が定義されます。

| スコープの詳細 | 説明 |
| --- | --- |
| 非アクティブな日数 | ユーザーが最後にサインインしてからの日数。 |

#### サインインの非アクティブ状態の範囲

サインイン非アクティブ スコープを使用すると、サインイン非アクティブ トリガーが満たされたときにワークフローを実行するユーザーを定義できます。

| スコープの詳細 | 説明 |
| --- | --- |
| スコープの種類 | ルールに基づく |
| ルール | 属性変更トリガーの範囲を満たす条件を定義します。 |

### オンデマンドのみのトリガー

**オンデマンドのみの**トリガーは、手動で選択したユーザーに対してワークフローを実行するように設定されます。 これらのトリガーを含むワークフローは、スケジュールに従って実行されません。 ユーザーは、ワークフローのスコープの詳細セクション内で選択されます。

[Image: 手動でワークフローを実行するためのユーザーの選択のスクリーンショット。]

トリガーの種類が **オンデマンドのみの**ワークフローを設定する場合は、次の詳細が定義されます。

| トリガーの詳細 | 説明 |
| --- | --- |
| スコープの種類 | スコープの種類によって、ワークフローのスコープを実行するように定義する方法が決まります。 この既定値は *ユーザー選択です*。 |
| 選択の種類 | ワークフローの選択の種類は、ワークフローの作成時に、ワークフローが作成されたらすぐに実行するユーザーを選択するか、後でワークフローを実行するユーザーを選択できるように設定できます。 |

ユーザーに対してワークフローをオンデマンドで実行する方法の詳細なガイドについては、「ワークフロー [をオンデマンドで実行する](https://learn.microsoft.com/ja-jp/entra/id-governance/on-demand-workflow)」を参照してください。

### 実行ユーザーのスコープ

有効なワークフローの実行条件が設定されると、現在その実行条件を満たしているユーザーの一覧を表示できます。 このユーザー リストは、ワークフローが次回実行されるときに実行されるユーザーで構成され、ワークフロー エンジンがテナント内のユーザーを最後に評価した時刻に基づいています。

[Image: ワークフローの実行条件のスコープ内のユーザーの一覧のスクリーンショット。]

ワークフローの実行条件が最近変更された場合、実行ユーザー スコープ リストが最新ではない可能性があります。 実行条件が最近変更されると、ワークフロー エンジンによってユーザーが再評価された後、最新の実行条件を満たすユーザーがリストに更新されます。 ユーザーに対してワークフローを実行する前に、ユーザーの一覧が現在の実行条件を満たしていることを確認します。

特定のワークフローの実行ユーザー スコープの表示に関する詳細なガイドについては、「ワークフローの [実行ユーザー スコープを確認](https://learn.microsoft.com/ja-jp/entra/id-governance/check-workflow-execution-scope)する」を参照してください。

### ライフサイクル ワークフローのキャッチアップ ウィンドウ

更新された **時間ベースの属性** トリガーを使用する新しいワークフローには、自動 3 日間のキャッチアップ ウィンドウはありません。 既存のワークフローはこの変更の影響を受けず、現在のキャッチアップ動作を維持します。

**[等しい] を**使用する新しいワークフローの場合、ユーザーは、構成されたオフセットと一致する UTC カレンダー日にのみ対象となります。 この一致する日は、追加のキャッチアップ ウィンドウではありません。 ユーザーは、ワークフローで評価されるときに、時間ベースの比較ルールとスコープ ルールの両方を満たす必要があります。 ユーザーのデータがそのUTC日の終了後に利用可能になった場合、ワークフローはその逃したオフセットについてそのユーザーを処理しません。

ユーザー データの更新の遅延を許容するには、要件を満たす期間に合わせて **Between** または **Within** を構成します。 たとえば、**期間内**、7 日、**期間後**を `employeeHireDate` と組み合わせて使用すると、入社日が過去 7 日以内のユーザーを照合できます。 この期間はトリガー構成の一部であり、追加のキャッチアップ ウィンドウではありません。

### ワークフローのスケジュール設定

新規作成されたワークフローは既定で有効になりますが、スケジュールは手動で有効にする必要があるオプションです。 ワークフローがスケジュールされているかどうかを確認するには、ワークフローの概要ページで **[スケジュール済み]** 列を表示できます。

スケジュールが有効になると、ワークフローは 3 時間ごと (既定) または **ワークフロー設定**で選択した間隔で評価され、実行する必要があるかどうかを判断します。

注

ユーザーが実行条件を満たし、ワークフローのスコープ内に入ると、ライフサイクル ワークフロー エンジンは、ワークフローがユーザーの処理を開始する前に、もう一度ユーザーを評価します。 ユーザーがワークフローの実行条件を満たさなくなった場合、ユーザーは処理されません。

ワークフローの実行条件の設定に関する詳細なガイドについては、「 [ライフサイクル ワークフローの作成」を](https://learn.microsoft.com/ja-jp/entra/id-governance/create-lifecycle-workflow)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/lifecycle-workflow-execution-limits"} -->
## ライフサイクル ワークフローの実行制限を構成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-execution-limits
- Summary: テナント全体およびワークフロー固有の実行制限を設定し、ライフサイクル ワークフローで検疫されたワークフローを管理して大規模な影響を防ぐ方法について説明します。

ライフサイクル ワークフローを使用すると、組み込みのガードレールを使用して、自信を持ってワークフローを実行できます。 テナント全体またはワークフローごとの実行制限を設定でき、制限に達した後に実行を再開するには管理者の承認が必要です。 これらの制限により、構成ミスによる大規模な影響から組織が保護されます。

スケジュールされた実行が構成された制限を超えると、ライフサイクル ワークフローはワークフローを検疫に配置し、管理者に通知します。 検疫されたワークフローは、管理者が実行を承認するまで再実行されません。

この記事では、テナント全体の実行制限の設定、ワークフロー固有の実行制限の設定、Microsoft Entra 管理センターの検疫済みワークフローの確認とクリアを行う方法について説明します。

実行制限は、スケジュールされたワークフロー実行にのみ適用されます。 制限は、スケジュールされた時刻にワークフローが実行される前に自動的にチェックされます。 オンデマンド実行は、実行制限の対象になりません。

### 前提条件

この機能を使用するには、Microsoft Entra ID ガバナンス または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

### テナント全体の実行制限を設定する

テナント全体の制限は、独自のワークフロー固有の制限がないすべてのワークフローに適用されます。 テナント全体の制限を、ユーザー人口の割合、固定数のユーザー、またはその両方として設定します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフ サイクル ワークフロー**&gt;**Workflow 設定**に移動します。
3. [ **実行しきい値を有効にする] を選択します**。

    [Image: このページには、「テナント実行しきい値」セクションと、「実行しきい値を有効にする」トグルボタンが表示された、ライフサイクル ワークフローのワークフロー設定ページのスクリーンショット。]
4. 次の制限オプションのいずれかまたは両方を選択します。

    - **ユーザー全体に対する割合に制限**: 許可するユーザーの割合を入力します。
    - **特定のユーザー数に制限**する: 許可するユーザーの固定数を入力します。
5. **保存**を選びます。

両方の制限オプションを設定すると、ライフサイクル ワークフローは OR ロジックを使用してそれらを評価します。 いずれかの制限を超えた場合、ワークフローは検疫されます。

### ワークフロー固有の実行制限を設定する

ワークフロー固有の制限は、1 つのワークフローに適用され、そのワークフローのテナント全体の制限をオーバーライドします。 そのワークフローには、ワークフロー固有の制限のみが適用されます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフ サイクル ワークフロー**&gt;**Workflows** に移動し、更新するワークフローを選択します。
3. ワークフロー ページで、[ **設定]** を選択します。
4. [ **実行しきい値を有効にする] を選択します**。

    [Image: [ワークフロー実行のしきい値] セクションと、ユーザーの割合と数の制限オプションを含むワークフロー設定ページのスクリーンショット。]
5. 次の制限オプションのいずれかまたは両方を選択します。

    - **ユーザー全体に占める割合を制限**: 許可するユーザーの割合を入力します。
    - **特定のユーザー数に制限**する: 許可するユーザーの固定数を入力します。
6. **保存**を選びます。

Note

ワークフローの実行制限を更新すると、新しいワークフロー バージョンが作成されます。 新しいバージョンはMicrosoft Entra 管理センターに表示されますが、現在 API には反映されていません。

### 検疫済みワークフローの表示とクリア

ワークフローが実行制限を超えると、ライフサイクル ワークフローはワークフローを検疫し、ライフサイクル ワークフロー管理者に電子メール通知を自動的に送信します。 これらの通知を受信するように電子メール タスクを構成する必要はありません。 検疫されたワークフローを確認し、もう一度実行する準備ができたら、その実行を承認します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. 検疫されたワークフローを表示するには、次のいずれかの操作を行います。

    - **ID Governance**&gt;**ライフサイクル ワークフロー**&gt;**隔離されたワークフロー** に移動します。
    - [ **ライフサイクル ワークフロー** **の概要** ] ページの [ **アラート** ] セクションで、[ **検疫されたワークフローの表示**] を選択します。

    [Image: [ライフサイクル ワークフローの概要] ページの [アラート] セクションのスクリーンショット。[検疫中の数] と [検疫されたワークフローの表示] リンクが表示されています。]
3. 検疫されたワークフローの一覧から 1 つ以上のワークフローを選択します。

    [Image: 検疫済みワークフローの一覧の [検疫済みワークフロー] ページのスクリーンショット。しきい値、理由、検疫日を超えています。]
4. [ **実行の承認] を選択します**。

Note

ワークフローが不要になった場合は、実行を承認する代わりに、テナントからワークフローを削除できます。

実行を承認しても、即時実行はトリガーされません。 ワークフローは、既存のスケジュールに従います。

- 次回のスケジュールされた実行時間の前に実行を承認しても、ワークフローがその実行条件を満たしている場合は、スケジュールされた時刻に実行されます。
- スケジュールされた実行時間の後に実行を承認すると、次にスケジュールされた実行でワークフローが評価されます。

また、実行制限をバイパスする検疫済みワークフローをオンデマンドで実行することもできます。 ワークフロー履歴から、ワークフローが隔離されたままの状態で、特定の実行分のすべてのユーザーを再処理できます。 個々のユーザーの再処理はサポートされていません。

### よく寄せられる質問

**実行制限はオンデマンド ワークフローの実行に適用されますか?**

No. 実行制限は、スケジュールされたワークフロー実行にのみ適用されます。 制限は、スケジュールされた時刻にワークフローが実行される前に自動的にチェックされます。

**パーセンテージ制限とユーザー数制限の両方を設定するとどうなりますか?**

ライフサイクル ワークフローは、OR ロジックを使用して制限を評価します。 いずれかの制限を超えた場合、ワークフローは検疫されます。

**テナント全体の制限とワークフロー固有の制限の両方を設定するとどうなりますか?**

ワークフロー固有の制限は、そのワークフローのテナント全体の制限をオーバーライドします。 ワークフロー固有の制限のみが適用されます。

**検疫は承認なしで自動的にクリアできますか?**

No. 検疫をクリアするには承認が必要です。 検疫されたワークフローは、クリアされるまで実行されません。

**ワークフローを検疫に手動で配置できますか?**

No. 検疫は自動であり、実行制限を超えた場合にのみトリガーされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/lifecycle-workflow-extensibility"} -->
## ワークフローの拡張性 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-extensibility
- Summary: ライフサイクル ワークフローを使用したワークフローの拡張性について説明する概念記事

ライフサイクル ワークフローを使うと、就職者、異動者、または退職者のシナリオに基づいてトリガーできるワークフローを作成できます。 ライフサイクル ワークフローには、ユーザーのライフサイクル全体の一般的なシナリオを自動化する組み込みタスクがいくつか用意されていますが、最終的にはこれらの組み込みタスクの制限に達する可能性があります。 機能拡張機能を使用すると、カスタム タスク拡張機能の概念を利用して、ワークフローの一部として外部システムを呼び出すことができるようになります。 たとえば、ユーザーが組織に参加するときに、Teams 番号を割り当てるカスタム タスク拡張機能を含むワークフローを作成したり、ユーザーが退職したときにマネージャーの電子メール アカウントへのアクセスを許可する別のワークフローを作成したりできます。 機能拡張機能により、ライフサイクル ワークフローでは現在、 [Azure Logic Apps](https://learn.microsoft.com/ja-jp/azure/logic-apps/logic-apps-overview) を呼び出すカスタム タスク拡張機能の作成がサポートされています。

### Logic Apps の前提条件

Azure Logic App とカスタム タスク拡張機能をリンクするには、次の前提条件を満たす必要があります。

- Azure サブスクリプション
- リソース グループ
- 新しい従量課金ベースのロジック アプリを作成するためのアクセス許可、または既存の従量課金ベースのロジック アプリへのアクセス許可

ロジック アプリ自体またはリソース グループ、サブスクリプション、管理グループなどの上位のスコープで、次のいずれかの Azure ロールの割り当てが必要です。

- **ロジック アプリの共同作成者**
- **投稿者**
- **所有者**

注

**ロジック アプリ オペレーター** ロールでは不十分です。

### カスタム タスク拡張機能の展開シナリオ

カスタム タスク拡張機能を作成する場合、ライフサイクル ワークフローと対話する方法のシナリオは、次の 2 つの方法のいずれかになります。

[Image: カスタム タスク展開シナリオのスクリーンショット。]

- **起動して続行** する - Azure ロジック アプリが開始され、次のタスクの実行はすぐに続行され、Azure Logic App からの応答は期待されません。 このシナリオは、ライフサイクル ワークフローが Azure Logic App からのフィードバック (状態を含む) を必要としない場合に最適です。 ロジック アプリが正常に開始された場合、ライフサイクル ワークフロー タスクは成功と見なされます。
- **起動と待機** - Azure ロジック アプリが開始され、次のタスクの実行はロジック アプリからの応答を待機します。 カスタム タスク拡張機能が Azure Logic App からの応答を待機する期間を入力します。 定義された期間期間内に応答が受信されない場合、タスクは失敗したと見なされます。 [Image: カスタム タスクの起動と待機タスクの選択のスクリーンショット。]

注

応答は必ずしもロジック アプリによって提供される必要はありません。ロジック アプリが仲介者としてのみ機能する場合は、サード パーティシステムが応答できます。 詳細については、「 [taskProcessingResult: resume」を](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-taskprocessingresult-resume)参照してください。

### 応答の承認

ロジック アプリからの応答を待機するカスタム タスク拡張機能を作成すると、応答を送信できるアプリケーションを定義できます。

[Image: カスタム タスク拡張機能の起動と待機オプションのスクリーンショット。]

応答は、次のいずれかの方法で承認できます。

- **システム割り当てマネージド ID (既定)** - この選択により、Logic Apps のシステム割り当てマネージド ID を有効にして利用できます。 詳細については、「Azure [Logic Apps でマネージド ID を使用して Azure リソースへのアクセスを認証する」を](https://learn.microsoft.com/ja-jp/azure/logic-apps/create-managed-service-identity)参照してください。
- **承認なし** - この選択では承認は付与されません。アプリケーションのアクセス許可 (LifecycleWorkflows.ReadWrite.All) またはロールの割り当て (ライフサイクル ワークフロー管理者) を個別に割り当てる必要があります。 アプリケーションが応答している場合、最小特権の原則に従っていないため、このオプションは推奨されません。 このオプションは、応答がユーザーに代わってのみ提供される場合にも使用できます (LifecycleWorkflows.ReadWrite.All の委任されたアクセス許可とライフサイクル ワークフロー管理者ロールの割り当て)。
- **既存のアプリケーション** - この選択により、応答する既存のアプリケーションを選択できます。 通常のアプリケーションと、システムまたはユーザー割り当てマネージド ID を指定できます。 マネージド ID の種類の詳細については、「 [マネージド ID の種類」を](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview#managed-identity-types)参照してください。

### カスタム タスク拡張機能と Azure Logic Apps の高度な手順の統合

Azure Logic Apps 統合の手順の概要は次のとおりです。

注

Microsoft Entra 管理センターを使用してカスタム タスク拡張機能とロジック アプリを作成すると、これらの手順の大部分が自動化されます。 この方法でカスタム タスク拡張機能を作成する方法のガイドについては、「 [カスタム タスク拡張機能に基づいて Logic Apps をトリガー](https://learn.microsoft.com/ja-jp/entra/id-governance/trigger-custom-task)する」を参照してください。

- **従量課金ベースの Azure ロジック アプリを作成**する: カスタム タスク拡張機能から呼び出される従量課金ベースの Azure ロジック アプリ。
- **ライフサイクル ワークフローと互換性のあるように Azure Logic App を構成**する: カスタム タスク拡張機能で使用できるように従量課金ベースの Azure ロジック アプリを構成します。 詳細については、「[ライフサイクル ワークフローを使用するためのロジック アプリの構成](https://learn.microsoft.com/ja-jp/entra/id-governance/configure-logic-app-lifecycle-workflows)」を参照してください。
- **Azure ロジック アプリ内でカスタム ビジネス ロジックを構築する: ロジック アプリ** デザイナーを使用して、Azure Logic App 内でビジネス ロジックを設定します。
- **Azure Logic App に関する必要な情報を保持するライフサイクル ワークフロー customTaskExtension を作成**します。構成された Azure Logic App を参照するカスタム タスク拡張機能を作成します。
- **"カスタム タスク拡張機能の実行" タスクを使用してライフサイクル ワークフローを更新または作成し、作成した customTaskExtension を参照**します。新しく作成したカスタム タスク拡張機能を新しいワークフローに追加するか、既存のワークフローに情報を更新します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/lifecycle-workflow-history"} -->
## ライフサイクル ワークフローの履歴 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-history
- Summary: ライフサイクル ワークフローのレポートおよび履歴の機能の概念に関する記事

ライフサイクル ワークフローを使用して作成されたワークフローを使用すると、組織内の ID ライフサイクルの Joiner-Mover-Leaver (JML) モデルに分類される場所に関係なく、ユーザーのライフサイクル タスクを自動化できます。 ワークフローが正しく処理されるようにすることは、組織のライフサイクル管理プロセスの重要な部分です。 ワークフローが正しく処理されないと、セキュリティとコンプライアンスに関する多くの問題が発生するおそれがあります。 ライフサイクル ワークフローの履歴機能を使用すると、ユーザー、実行、またはタスクの概要に基づいて、履歴を表示するワークフロー イベントを指定できます。 このレポート機能を使用すると、どのユーザーに対して何が実行されたか、そしてそれが正常に成功したかどうかをすばやく確認できます。 これらの特定の領域の概要と共に、記録された各特定イベントに関する詳細情報をそれぞれのセクションで表示することもできます。 また、[これらのレポートを CSV ファイルとしてダウンロードする](https://learn.microsoft.com/ja-jp/entra/id-governance/download-workflow-history)こともできます。 この記事では、組織内のユーザーにワークフローがどのように利用されたかについての詳細を取得する際、どのようなときにこれらの各機能を使うかについて説明します。 テナント全体の集約ワークフローについては、[ライフサイクル ワークフロー分析情報](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-insights)に関する記事をご覧ください。 ライフサイクル ワークフローで実行するすべてのアクションの詳細については、「[ライフサイクル ワークフローの監査](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-audits)」を参照してください。

### ライフサイクル ワークフローの履歴の概要

ライフサイクル ワークフローでは、概要と詳細に基づく履歴機能が導入されています。 これらの履歴の概要を使用すると、ワークフローが実行されたユーザーと、この実行が成功したかどうかに関する情報をすばやく取得できます。 これが重要なのは、監査ログによって提供される大量の情報セットが多くなりすぎて、効率的に使用できなくなる可能性があるためです。 この大量に処理される情報セットを読みやすくするため、ライフサイクル ワークフローには手軽に利用できる概要が用意されています。 これらの履歴の概要は、3 つの方法で表示できます。

- **ユーザーの概要**: ワークフローによって処理されたユーザーの概要を表示します。 特定のユーザーごとの成功、失敗、および合計実行情報が表示されます。
- **実行の概要**: ワークフローの実行の概要をワークフローの観点から表示します。 ワークフローの実行時に、成功した、失敗した、完全に実行されたタスクの情報が記録されます。
- **タスクの概要**: 成功、失敗、実行されたタスクの合計数など、ワークフローによって処理されたタスクの概要が表示されます。

概要を利用すると、ログの詳細に進まずに、ワークフローがそれ自体またはユーザーに関してどのように実行されたかに関する詳細をすばやく取得できます。 この情報を取得するための詳細なガイドについては、「 [ワークフローの状態を確認する」を](https://learn.microsoft.com/ja-jp/entra/id-governance/check-status-workflow)参照してください。

### ユーザーの概要情報

ユーザーの概要を利用すると、処理されたユーザーの観点でワークフローの情報を表示できます。

[Image: ワークフローのユーザーの概要のスクリーンショット。]

ユーザーの概要内では、次の情報を見つけることができます。

| パラメーター | 説明 |
| --- | --- |
| Total Processed (処理された合計) | 選択した期間中にワークフローによって処理されたユーザーの合計数。 |
| 成功 | 選択した期間中にワークフローによって処理された、成功したユーザーの合計数。 |
| 失敗 | 選択した期間中にワークフローによって処理された、失敗したユーザーの合計数。 |
| 合計タスク数 | 選択した期間中にワークフローでユーザーに対して処理されたタスクの合計数。 |
| 失敗したタスク | 選択した期間中にワークフローでユーザーに対して処理された、失敗したタスクの合計数。 |

#### ユーザー履歴の詳細

ユーザーの詳細な履歴情報を使用すると、以下に基づいて特定の情報をフィルター処理できます。

- **日付**: ワークフローが実行されたときの特定の範囲 (最短で 24 時間から最長で 30 日間まで) をフィルター処理できます。
- **状態**: 処理されたユーザーの特定の状態をフィルター処理できます。 サポートされている状態は、**[完了]**、**[進行中]**、**[キューに挿入済み]**、**[キャンセル済み]**、**[完了済み (エラーあり)]**、**[失敗]** です。
- **ワークフローの実行タイプ**: **[スケジュール設定]** や **[要求時]** など、ワークフローの実行の種類でフィルター処理できます
- **完了日**: ユーザーがワークフローで処理されたときの特定の範囲 (最短 24 時間から最長で 30 日まで)をフィルター処理できます。

#### ユーザー履歴の状態の詳細

ユーザー処理履歴の状態を表示する場合、状態の値は次の情報に対応します。

| ステータス | 詳細 |
| --- | --- |
| 完了 | この状態は、ワークフローのすべてのタスクがユーザーに対して正常に処理された場合に報告されます。 |
| 進行中 | この状態は、ワークフローがユーザーのタスクの実行を開始したときに報告されます。 ワークフローのすべてのタスクがユーザー用に処理されるか、失敗するまで、ステータスはこの状態を維持します。 |
| キュー登録済み | この状態は、ワークフローの実行条件を満たすライフサイクル ワークフロー エンジンによってユーザーが識別されたときに報告されます。 ここから、ユーザーは、ワークフローがユーザーのために実行を開始した場合、*進行中*の状態に入ります。管理者がワークフローを手動でキャンセルした場合は、キャンセルの状態になります。 |
| 取り消し済み | この状態は、次の理由で報告されます。**1.**ワークフローが削除された場合、実行するように設定されているすべてのスケジュールされたユーザーが取り消されます。**2.**ワークフローが無効になっている場合、実行するように設定されているすべてのスケジュールされたユーザーが取り消されます。**3**.ワークフローのスケジュールが無効になっている場合、実行するように設定されているすべてのスケジュールされたユーザーが取り消されます。**4.**ワークフローに新しいバージョンが作成され、すべてのタスクが無効になっている場合、実行するように設定されているすべてのスケジュールされたユーザーが取り消されます。**5.**ユーザーがワークフローの新しいバージョンの現在の実行条件を満たしていない場合、スケジュールされた実行が取り消されます。**6.**ユーザーがワークフローを実行するためにキューに登録されていたが、実行直前にプロファイルが変更され、ワークフローの現在の実行条件を満たさなくなった場合、処理は取り消されます。 |
| 完了 (エラーあり) | この状態は、ワークフローは完了したが、**ContinueOnError** が *true* に設定されている 1 つ以上のタスクが失敗した場合に報告されます。 |
| 失敗 | この状態は、**continueOnError** が *false* に設定されているタスクが失敗した場合に報告されます。 |

処理されたユーザーの概要情報の取得に関する詳細なガイドについては、「[Microsoft Entra 管理センターを使用したユーザー ワークフローの履歴](https://learn.microsoft.com/ja-jp/entra/id-governance/check-status-workflow#user-workflow-history-using-the-microsoft-entra-admin-center)」を参照してください。

### 実行の概要

実行の概要を利用すると、その実行履歴の観点でワークフローの情報を表示できます。

[Image: ワークフローの実行の概要のスクリーンショット。]

実行の概要内では、次の情報を見つけることができます。

| パラメーター | 説明 |
| --- | --- |
| Total Processed (処理された合計) | 実行されたワークフローの合計数。 |
| 成功 | 正常に実行されたワークフロー。 |
| 失敗 | 実行に失敗したワークフロー。 |
| 失敗したタスク | タスクが失敗した状態で実行されたワークフロー。 |

#### 実行履歴の詳細

実行履歴の詳細情報を使用すると、特定の情報を以下の基準でフィルターできます。

- **日付**: ワークフローが実行されたときの特定の範囲 (最短で 24 時間から最長で 30 日間まで) をフィルター処理できます。
- **状態**: 実行されたワークフローの特定の状態をフィルター処理できます。 サポートされている状態は、**[完了]**、**[進行中]**、**[キューに挿入済み]**、**[キャンセル済み]**、**[完了済み (エラーあり)]**、**[失敗]** です。
- **ワークフローの実行タイプ**: **[スケジュール設定]** や **[要求時]** など、ワークフローの実行の種類でフィルター処理できます。
- **完了日**: ワークフローが実行されたときの特定の範囲 (最短で 24 時間から最長で 30 日間まで) をフィルター処理できます。

#### 実行履歴の状態の詳細

実行履歴の状態を表示する場合、状態の値は次の情報に対応します。

| ステータス | 詳細 |
| --- | --- |
| キュー登録済み | この状態は、ワークフローが初めて実行するように設定されたときに報告されます。 |
| 進行中 | この状態は、ワークフローが最初のタスクの処理を開始するとすぐに報告されます。 |
| 取り消し済み | この状態は、ある時点で "進行中" だったが、現在はその状態で凍結されている場合に報告されます。 |
| 完了 (エラーあり) | この状態は、ワークフローが一部に対して正常に実行されたが、その他に対しては正常に実行されなかった場合に報告されます。 ワークフローがキューに入った状態に入っても、そのインスタンスがすべて実行前に取り消された場合は、 *進行中の状態*に入る前にこの状態も表示されます。 |
| 完了 | この状態は、ワークフローがすべてのユーザーに対して正常に実行された場合に報告されます。 |
| 失敗 | この状態は、ワークフローの実行対象であるすべてのユーザーに対してすべてのタスクが失敗した場合に報告されます。 レポートでは、取り消されたユーザーはエラーとしてカウントされません。 |

実行に関する情報を取得する方法の詳細なガイドについては、「[Microsoft Entra 管理センターを使用したワークフロー実行履歴](https://learn.microsoft.com/ja-jp/entra/id-governance/check-status-workflow#run-workflow-history-using-the-microsoft-entra-admin-center)」を参照してください。

### タスクの概要

タスクの概要を利用すると、そのタスクの観点でワークフローの情報を表示できます。

[Image: ワークフロー タスクの概要のスクリーンショット。]

タスクの概要内では、次の情報を見つけることができます。

| パラメーター | 説明 |
| --- | --- |
| Total Processed (処理された合計) | ワークフローによって処理されたタスクの合計数。 |
| 成功 | ワークフローによって正常に処理されたタスクの数。 |
| 失敗 | ワークフローによって処理され、失敗したタスクの数。 |
| 未処理 | ワークフローによって処理されなかったタスクの数。 |

#### タスク履歴の詳細

タスクの詳細な履歴情報を使用すると、以下に基づいて特定の情報をフィルター処理できます。

- **日付**: ワークフローが実行されたときの特定の範囲 (最短で 24 時間から最長で 30 日間まで) をフィルター処理できます。
- **状態**: 実行されたワークフローの特定の状態をフィルター処理できます。 サポートされている状態は、**[完了]**、**[進行中]**、**[キューに挿入済み]**、**[キャンセル済み]**、**[完了済み (エラーあり)]**、**[失敗]** です。
- **完了日**: ワークフローが実行されたときの特定の範囲 (最短で 24 時間から最長で 30 日間まで) をフィルター処理できます。
- **タスク**: 特定のタスク名に基づいてフィルター処理できます。

#### タスク履歴の状態の詳細

タスク履歴の状態を表示する場合、状態の値は次の情報に対応します。

| ステータス | 詳細 |
| --- | --- |
| キュー登録済み | この状態は、ワークフロー インスタンスの実行がスケジュールされると報告されます。ワークフロー内のすべてのタスクのタスク レポートも、この状態で実行レコードと共に作成されます。 各タスク レポートにはすべてのユーザーが含まれますが、特定のタスクを表します。 |
| 進行中 | この状態は、最初のタスクの処理が開始されるとすぐに報告されます。 |
| 取り消し済み | この状態は、ワークフローが取り消される前に処理されたタスクがない場合に報告されます。 タスクを含むワークフローが削除されると、状態も取り消し済みと表示されます。 |
| 完了 (エラーあり) | この状態は、ユーザーに対してタスクが処理されたが、必ずしもすべてのタスクが成功していない場合に報告されます。 |
| 完了 | この状態は、すべてのユーザーに対してすべてのタスクが正常に実行された場合に報告されます。 |
| 失敗 | この状態は、すべてのタスクが失敗した場合に報告されます。 |

ワークフローの処理とタスクを分離することが重要です。1 つのワークフロー内で、ユーザーの処理時に特定のタスクが成功し、他のものが失敗する場合があるためです。 ワークフローで失敗したタスクの後にタスクを実行するかどうかは、[エラー時に続行する] を有効にするといったパラメーターと、ワークフロー内でのそれらの配置によって決まります。 詳細については、[タスクの共通パラメーター](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#common-task-parameters)に関するページを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/lifecycle-workflow-inactive-users"} -->
## ライフサイクル ワークフローを使用して非アクティブなユーザーを管理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-inactive-users
- Summary: この記事では、ライフサイクル ワークフローを使用して非アクティブなユーザーを管理する手順について説明します。

ライフサイクル ワークフローでは、組織内のライフサイクルの Joiner-Mover-Leaver (JML) モデルのどこにあってもユーザーをサポートする一環として、ユーザーが一定の期間非アクティブになると、ユーザーの無効化と削除の自動化がサポートされます。 この [サインイン非アクティブ](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-execution-conditions#sign-in-inactivity-trigger) では、ユーザーが一定の日数非アクティブな場合に実行するワークフローを設定できます。 この機能を使用すると、組織に設定した条件に基づいて非アクティブなユーザーの削除を自動化することで、セキュリティで保護された環境をシームレスに維持できます。

### [前提条件]

この機能を使用するには、Microsoft Entra ID ガバナンスまたは Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、 [Microsoft Entra ID ガバナンス のライセンスの基礎を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### Microsoft Entra 管理センターを使用して非アクティブなユーザーを管理する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**のワークフローを参照してください**。
3. ワークフロー画面で、非アクティブなユーザー タスクを追加する特定のワークフローを選択するか、テンプレートに基づいて新しいワークフローを作成します。

    注

    いずれかの leaver タスクを使用するには、leaver ワークフロー テンプレートを選択する必要があります。
4. [ **基本** ] タブで、ワークフローの一意の表示名と説明を入力した後、 **サインイン非アクティブ** トリガーを選択します。
5. 目的のワークフロー テンプレートを選択したら、基本的な詳細を入力し、[ **サインイン非アクティブ]** トリガーを選択します。
6. [ **非アクティブな日数] で**、超過した場合にトリガーを実行する日数を入力し、[ **次へ**] を選択します。 [Image: 非アクティブな日数のスクリーンショット。]

    注

    サインイン非アクティブは、 `lastSuccessfulSignInDateTime` 属性によって決まります。
7. [ **スコープ** ] ページで、トリガーに必要なスコープを入力し、[ **次へ**] を選択します。
8. [ **タスクの確認]** ページで、非アクティブと見なすユーザーに対して実行するタスクを選択し、[ **確認と作成**] を選択します。

    注

    ライフサイクル ワークフローには、非アクティブなユーザーの管理に直接関連する、 [ユーザーの非アクティブに関するメールの送信](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#send-email-about-user-inactivity)という組み込みのタスクが付属しています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/lifecycle-workflow-insights"} -->
## ライフサイクル ワークフローの分析情報 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-insights
- Summary: ライフサイクル ワークフローのレポートと履歴の機能の概念に関する記事。

ライフサイクル ワークフローを使用して作成されたワークフローを使用すると、組織内の ID ライフサイクルの Joiner-Mover-Leaver (JML) モデルに分類される場所に関係なく、ユーザーのライフサイクル タスクを自動化できます。 ワークフローが正しく処理されるようにすることは、組織のライフサイクル管理プロセスの重要な部分です。 ライフサイクル ワークフロー ワークフロー分析情報機能を使用すると、テナント全体のすべてのワークフローに関する集計情報を表示できます。

[Image: Workflow Insights ページのスクリーンショット。]

Workflow Insights を使うと、テナント全体について集計されたワークフローの情報を見ることもできます。 Workflow Insights を使うと、次の情報をすばやく表示できます。

- まとめ
- 上位のワークフロー
- 上位のタスク
- カテゴリ別のワークフロー

これらのセクションで見つかる分析情報については、この記事の以降のセクションで詳しく説明します。 テナント内のワークフローに関する分析情報の確認についてのステップ バイ ステップ ガイドについては、「[Workflow Insights を確認する](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-workflow-insights)」をご覧ください。

### ワークフロー分析情報の概要

ワークフロー分析情報の概要には、テナント内で処理されて成功したワークフロー、ユーザー、タスクの数値ビューが表示されます。

[Image: ワークフロー分析情報の概要のスクリーンショット。]

この概要をフィルター処理して、過去 7 日、14 日、または 30 日間の情報を表示できます。

### 上位のワークフロー分析情報の概要

上位のワークフロー分析情報の概要には、テナントで実行された上位のワークフローの一覧が、7 日、14 日、または 30 日間の期間で表示されます。 上位のワークフローは、合計処理数、実行成功数、または実行失敗数の順番でフィルター処理することもできます。

[Image: 上位のワークフロー処理インサイト概要のスクリーンショット。]

上位のワークフロー分析情報の概要を表示すると、次の情報が示されます。

| 詳細 | 情報 |
| --- | --- |
| Workflow | ワークフローの名前です。 |
| Total Processed (処理された合計) | ワークフローの合計実行数。 |
| 成功 | ワークフローの正常な実行。 |
| 失敗しました | ワークフローの実行失敗。 |
| カテゴリ | ワークフローのカテゴリ。 |
| ユーザー合計 | ワークフローで処理されたユーザーの合計数。 |
| 成功したユーザー | ワークフローで処理されて成功したユーザーの数。 |
| 失敗したユーザー | ワークフローで処理されて失敗したユーザーの数。 |

注

ワークフローの実行は成功したがエラーがあったユーザーは、処理されたユーザーの数に影響する可能性があります。

### 主要タスクのインサイト概要

上位のタスク分析情報の概要には、テナントで実行された上位のタスクの一覧が、7 日、14 日、または 30 日間の期間で表示されます。 上位のタスクは、合計処理数、実行成功数、または実行失敗数の順番でフィルター処理することもできます。

[Image: ワークフロー分析情報の上位のタスクの概要のスクリーンショット。]

上位のタスク分析情報の概要を表示すると、次の情報が示されます。

| 詳細 | 情報 |
| --- | --- |
| タスク | タスクの名前。 |
| Total Processed (処理された合計) | タスクの合計実行数。 |
| 成功 | タスクの正常な実行。 |
| 失敗しました | タスクの実行失敗数 |
| ユーザー合計 | タスクで処理されたユーザーの合計数。 |
| 成功したユーザー | タスクで処理されて成功したユーザーの数。 |
| 失敗したユーザー | タスクで処理されて失敗したユーザーの数。 |

### ワークフロー カテゴリ分析情報の概要

ワークフロー カテゴリ分析情報の概要には、実行された上位のワークフローの一覧が、パーセンテージを使ってカテゴリ別に、7 日、14 日、または 30 日間の期間で表示されます。 カテゴリは、合計処理数、ワークフロー成功数、またはワークフロー失敗数でフィルター処理することもできます。

[Image: カテゴリ別ワークフロー分析情報の概要のスクリーンショット。]

カテゴリ別ワークフロー実行分析情報の概要を表示すると、次の情報が示されます。

| 詳細 | 情報 |
| --- | --- |
| 就職者 | *ジョイナー*カテゴリーを持つワークフローの割合。 フィルターが成功として設定されている場合、ジョイナーの成功率は、フィルターされた期間におけるジョイナー ワークフローの成功した割合 (%) です。 |
| ムーバー | "異動者" のカテゴリを持つワークフロー割合。 フィルターが合計として設定されている場合、Mover の割合は、フィルター処理された期間に処理された割合別のムーバー ワークフローの数です。 |
| 退職者 | "退職者" のカテゴリを持つワークフロー割合。 フィルターが失敗として設定されている場合、退職者の割合は、フィルター処理された期間に失敗した退職者ワークフローの数 (%) です。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/lifecycle-workflow-on-premises"} -->
## ライフサイクル ワークフローを使用して Active Directory Domain Services から Microsoft Entra ID に同期されたユーザーの管理 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-on-premises
- Summary: ライフサイクル ワークフローを使用して、Active Directory Domain Services (AD DS) から Microsoft Entra に同期されるユーザーの管理について説明する概念的な記事。

ライフサイクル ワークフローは、Active Directory Domain Services (AD-DS) から Microsoft Entra ID に同期されるユーザー アカウントの ID ライフサイクルの管理を支援します。 ライフサイクル ワークフローでは、Microsoft Entra ID にユーザー アカウントが存在することが不可欠ですが、ユーザー アカウントのワークフローと関連タスクの処理に関しては、アカウントがどのように作成されたか、またはライフサイクルに関連する変更がアカウントに対してどのように行われたかは重要ではありません。 [人事主導のプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/what-is-hr-driven-provisioning)、Microsoft Graph API、Microsoft Entra 管理ポータルなどのオプションを介して行われたアカウントや変更、および Microsoft Entra Connect や Microsoft Cloud Sync で同期された変更がサポートされます。

次の表に、Microsoft Entra ID ガバナンスを使用して AD DS から同期されたユーザーの一般的な自動化シナリオを示します。

| シナリオを自動化する | Microsoft Entra ID ガバナンス ソリューション |
| --- | --- |
| Active Directory Domain Services におけるユーザー アカウントの作成 | [人事主導のプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/what-is-hr-driven-provisioning) |
| ユーザー アカウントの初回資格情報またはパスワードの提供 | "[一時アクセス パスを生成してユーザーのマネージャーにメールで送信する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#generate-temporary-access-pass-and-send-via-email-to-users-manager)" タスクを使用して、パスワードレスの資格情報を設定できます。 通常の Active Directory パスワードを設定する場合は、[Microsoft Entra のセルフサービス パスワード リセット](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-howitworks)を使用できます。 |
| ライセンスの割り当て | [\[ユーザーにライセンスを割り当てる\]](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#assign-licenses-to-user) ライフサイクル ワークフロー タスクを使用してライセンスを割り当てることができます。 また、[グループ](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing)を介してユーザーにライセンスを割り当てることもできます。 |
| Active Directory グループ ベースのアプリケーションへのアクセス権をユーザーに付与する | [オンプレミスの Active Directory (Kerberos) アプリケーション アクセスを管理する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/govern-on-premises-groups) |
| 組織の移動時に Active Directory のユーザー属性を更新する | [スコープ フィルターと属性マッピングの計画](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-cloud-hr-provision#plan-scoping-filters-and-attribute-mapping) |
| 組織の移動時にユーザーを別の OU に移動する | [Active Directory OU コンテナーの割り当てを構成する](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/plan-cloud-hr-provision#configure-active-directory-ou-container-assignment) |
| 最終日にユーザーを無効にする | [\[ユーザー アカウントを無効にする\]](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#disable-user-account) ライフサイクル ワークフロー タスクを使用して、ユーザー アカウントをその最終日に無効にすることができます。 |
| 終了後、一定の日数が経過したユーザーを削除する | [\[ユーザーの削除\]](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#delete-user) ライフサイクル ワークフロー タスクをワークフロー テンプレート内で使用して、ユーザーの終了から設定日数経過後にそのユーザーを削除できます。 |

この記事では、AD-DS から Microsoft Entra ID に同期されたユーザー アカウントにライフサイクル ワークフローを使用する場合に考慮すべき点について説明します。

### Active Directory Domain Services (AD DS) から Microsoft Entra ID に同期されたユーザーでのワークフロー実行条件

ライフサイクル ワークフローは、ワークフロー実行条件を満たしたときにユーザー アカウントに対して処理されます。 実行条件は、トリガーとスコープで構成されます。 トリガーは、ユーザー アカウントで発生するイベントを記述します。 スコープを使用すると、イベントが発生したときにワークフローを実行するユーザーをさらに定義できます。

#### ワークフロー トリガー

次の表は、AD DS から同期されたユーザーで使用される場合に、各ワークフロー トリガーで考慮すべき点を示しています。

| ワークフロー トリガー | 要件 |
| --- | --- |
| 属性の変更 | 属性が同期されている限り、それ以上の構成は必要ありません。 同期された属性については、「[Microsoft Entra クラウド同期での属性のマッピング](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-attribute-mapping)」および「[Microsoft Entra Connect Sync: ディレクトリ拡張機能](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-feature-directory-extensions)」を参照してください。 Active Directory に変更が行われた場合、ライフサイクル ワークフローから変更を取り込む前に、Microsoft Entra クラウド同期または Microsoft Entra Connect 同期による同期を行う必要があります。 |
| グループのメンバーシップに基づく | あらゆる種類のグループをサポートするため、それ以上の構成は必要ありません。 グループが Active Directory に由来する場合は、Microsoft Entra に同期する必要があります。 Microsoft Entra Cloud Sync または Microsoft Entra Connect Sync は、ライフサイクル ワークフローから変更を取り込む前に同期を行う必要があります。 |
| オンデマンド | それ以上の構成は必要ありません。 |
| 時間ベース | **employeeHireDate**、**employeeLeaveDateTime**: これらの属性は使用する前に同期する必要があります。 このプロセスの詳細については、「[ライフサイクル ワークフローの属性を同期する方法](https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-lifecycle-workflow-sync-attributes)」を参照してください。**createdDateTime**: それ以上の構成は必要ありません。 この日付は、ユーザー アカウントが Active Directory 内で作成された日ではなく、Microsoft Entra ID に同期された日です。 |

#### ワークフローのスコーピング

ワークフローのスコーピング機能内で使用されるユーザー属性については、選択された属性が既に同期されている場合、それ以上の構成は必要ありません。 同期された属性については、「[Microsoft Entra クラウド同期での属性のマッピング](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-attribute-mapping)」および「[Microsoft Entra Connect Sync: ディレクトリ拡張機能](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-feature-directory-extensions)」を参照してください。 Active Directory に変更が行われた場合、ライフサイクル ワークフローから変更を取り込む前に、Microsoft Entra クラウド同期または Microsoft Entra Connect 同期による同期を行う必要があります。

### Active Directory Domain Services から Microsoft Entra ID に同期されたユーザーのワークフロー タスク

すべてのライフサイクル ワークフロー タスクは、クラウド ユーザーと Active Directory から同期されたユーザーの両方に対して、この記事の以降で特定のタスクについて記載されている制限を除き、直ちに機能します。 すべてのライフサイクル ワークフロー タスクについて詳しくは、[ライフサイクル ワークフローの組み込みタスク](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks)に関する記事をご覧ください。

#### グループのメンバーシップを管理するためのタスク

**シナリオ:** AD DS から Microsoft Entra ID にユーザーを同期すると、ライフサイクル ワークフローのグループ タスクを使用して、クラウドベースのセキュリティ グループに対しユーザーを追加または削除できます。 その結果、クラウド内の同期されたユーザーのグループ メンバーシップを管理でき、また [Microsoft Entra Cloud 同期グループ書き戻し](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)を使用してこのグループを Active Directory に追加することもできます。

AD DS から Microsoft Entra ID に同期されるグループでは、シナリオにあるようにライフサイクル ワークフロー グループ タスクを使用することはできません。 ただし、Microsoft Entra ID Governance は、ライフサイクル ワークフロー内でサポートされているクラウドからのグループを使用して、[オンプレミスの Active Directory (Kerberos) アプリケーション アクセスを管理する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/govern-on-premises-groups)ために使用できます。

### ユーザー アカウント タスク

AD DS から同期されたユーザーと連携するために、ユーザー アカウントを有効、無効、削除するライフサイクル ワークフロー タスクには、追加の構成が必要です。 Active Directory でアクションを実行するタスクを構成する前に、次の前提条件を達成する必要があります。

- [Microsoft Entra プロビジョニング エージェント](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/what-is-provisioning-agent)が環境にインストールされている必要があります。 Microsoft Entra プロビジョニング エージェントのインストールに関する前提条件については、「[クラウド プロビジョニング エージェントの要件](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-prerequisites#cloud-provisioning-agent-requirements)」を参照してください。 Microsoft Entra プロビジョニング エージェントをインストールする段階的な手順については、「[Microsoft Entra プロビジョニング エージェントをインストールする](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-install)」を参照してください。 インストール中、“**HR ドリブン プロビジョニング/Microsoft Entra Connect Sync**” を “**拡張機能の構成**” として選択します。 クラウド同期構成など、プロビジョニング エージェントのその他の構成を追加する必要はありません。また、現時点で Microsoft Entra Connect Sync をユーザー同期に使用している場合でも、プロビジョニング エージェントをインストールできます。

注

インストールされるプロビジョニング エージェントは、バージョン 1.1.1586.0 (2024 年 5 月 13 日リリース) 以上である必要があります。

- プロビジョニング エージェントによって使用されるグループ管理サービス アカウント (gMSA) に、ユーザー アカウントに対する操作を実行するための [適切なアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-prerequisites#custom-gmsa-account) があることを確認します。
- ユーザー アカウントを削除するには、Active Directory のごみ箱を有効にする必要があります。 ごみ箱を有効にするための段階的な手順については、「[Active Directory の段階的なごみ箱](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/get-started/adac/introduction-to-active-directory-administrative-center-enhancements--level-100-#active-directory-recycle-bin-step-by-step)」を参照してください。

Active Directory Domain Services から同期されたユーザーに対してユーザー アカウント タスクが実行されるようにフラグを設定するステップ バイ ステップ ガイドについては、「[ワークフローを使用して Active Directory Domain Services (AD DS) から同期されたユーザーを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-workflow-on-premises)」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/lifecycle-workflow-tasks"} -->
## ライフサイクル ワークフローのタスクと定義 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks
- Summary: ライフサイクル ワークフロー タスクの定義、前提条件、Microsoft Graph パラメーター (プレビュー中の ID 検証オンボーディング タスクを含む) を確認します。

ライフサイクル ワークフローには、一般的なライフサイクル管理シナリオを自動化するように設計された多くの事前構成済みタスクが付属しています。 これらの組み込みタスクは、組織のニーズに合わせてカスタマイズされたワークフローを作成するために利用できます。 これらのタスクを数秒で構成して、新しいワークフローを作成できます。 これらのタスクには、就職者 - 異動者 - 退職者モデルに基づくカテゴリもあり、ニーズに基づいてワークフローに簡単に配置できます。 この記事では、タスクの完全な一覧、各タスクに共通するパラメーターの情報、特定のタスクごとに必要な固有のパラメーターの一覧を示します。

### サポートされているタスク

ライフサイクル ワークフローの各組み込みタスクは、**taskDefinitionID** という名前の識別子を含んでおり、新しいワークフローを最初から作成するために使ったり、組織のニーズに合うようにワークフロー テンプレートに挿入したりできます。 ライフサイクル ワークフローで使用できるテンプレートについて詳しくは、「[ライフサイクル ワークフロー テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates)」をご覧ください。

注

ライフサイクル ワークフローは、日常的なプロセスを自動化することで、Microsoft Entra ID ガバナンスの[人事主導のプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/what-is-hr-driven-provisioning)を強化します。 人事のプロビジョニングがユーザー アカウントの作成と属性の更新を管理する一方で、ライフサイクル ワークフローはタスクのさらなる自動化を実現します。

現在、ライフサイクル ワークフローでは次のタスクがサポートされています。

| タスク | taskdefinitionID | カテゴリ | Active Directory の互換性 |
| --- | --- | --- | --- |
| [新規採用者にウェルカム メールを送信する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#send-welcome-email-to-new-hire) | 70b29d51-b59a-4773-9280-8841dfd3f2ea | 就職者 |  |
| [オンボーディングのリマインダーメールを送信する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#send-onboarding-reminder-email) | 3C860712-2D37-42A4-928F-5C93935D26A1 | 就職者 |  |
| [ID 検証用の検証プロファイルを選択する (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#select-verification-profile-for-identity-verification-preview) | `9ed82537-8442-467a-8eef-9351fb7a1f9c` | 就職者 |  |
| [マネージャーへの確認状態のメールを送信する (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#send-manager-verification-status-email-preview) | `c7a1f3e5-4b2d-4e8a-9f6c-3d5a7b1e2c4f` | 就職者 |  |
| [検証済み ID の提示に対する検証方法を選択する (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#select-verification-for-verified-id-presentation-preview) | `8314685b-de26-4c90-b086-bfa0e7a263f3` | 就職者 |  |
| [一時的なアクセス パスを生成し、ユーザーのマネージャーに電子メールで送信する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#generate-temporary-access-pass-and-send-via-email-to-users-manager) | 1b555e50-7f65-41d5-b514-5894a026d10d | 就職者 |  |
| [ユーザーの移動をマネージャーに通知するメールを送信する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#send-email-to-notify-manager-of-user-move) | aab41899-9972-422a-9d97-f626014578b7 | Mover |  |
| [ユーザー アクセス パッケージの割り当てを要求する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#request-user-access-package-assignment) | c1ec1e76-f374-4375-aaa6-0bb6bd4c60be | Joiner、Mover |  |
| [ユーザーへのライセンスの割り当て](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#assign-licenses-to-user) | 683c87a4-2ad4-420b-97d4-220d90afcd24 | Joiner、Mover |  |
| [グループにユーザーを追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#add-user-to-groups) | 22085229-5809-45e8-97fd-270d28d66910 | 就職者、退職者、異動者 |  |
| [チームにユーザーを追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#add-user-to-teams) | e440ed8d-25a1-4618-84ce-091ed5be5594 | 就職者、退職者、異動者 |  |
| [ユーザー属性を更新する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#update-user-attributes) | 2c8f4a1b-7d3e-4f9c-8a5b-6e1d2c3f4a5b | 就職者、退職者、異動者 |  |
| [ユーザー アカウントを有効にする](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#enable-user-account) | 6fc52c9d-398b-4305-9763-15f42c1676fc | 就職者、退職者 |  |
| [カスタム タスク拡張機能を実行する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#run-a-custom-task-extension) | 4262b724-8dba-4fad-afc3-43fcbb497a0e | 就職者、退職者、異動者 |  |
| [ユーザーアカウントを無効にする](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#disable-user-account) | 1dfdfcc7-52fa-4c2e-bf3a-e3919cc12950 | 退職者 |  |
| [選択したグループからユーザーを削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#remove-user-from-selected-groups) | 1953a66c-751c-45e5-8bfe-01462c70da3c | 就職者、退職者、異動者 |  |
| [すべてのグループからユーザーを削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#remove-users-from-all-groups) | b3a31406-2a15-4c9a-b25b-a658fa5f07fc | 退職者 |  |
| [選択したチームからユーザーを削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#remove-user-from-selected-teams) | 06aa7acb-01af-4824-8899-b14e5ed788d6 | 退職者 |  |
| [すべてのチームからユーザーを削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#remove-users-from-all-teams) | 81f7b200-2816-4b3b-8c5d-dc556f07b024 | 退職者 |  |
| [ユーザーのアクセス パッケージの割り当てを削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#remove-access-package-assignment-for-user) | 4a0b64f2-c7ec-46ba-b117-18f262946c50 | 退職者、異動者 |  |
| [ユーザーのすべてのアクセス パッケージの割り当てを削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#remove-all-access-package-assignments-for-user) | 42ae2956-193d-4f39-be06-691b8ac4fa1d | 退職者、異動者 |  |
| [ユーザーに対するすべての保留中のアクセス パッケージ割り当て要求を取り消す](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#cancel-all-pending-access-package-assignment-requests-for-user) | 498770d9-bab7-4e4c-b73d-5ded82a1d0b3 | 退職者 |  |
| [選択したライセンスの割り当てをユーザーから削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#remove-selected-license-assignments-from-user) | 5fc402a8-daaf-4b7b-9203-da868b05fc5f | 退職者、異動者 |  |
| [ユーザーのすべてのリフレッシュ トークンを取り消す](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#revoke-all-refresh-tokens-for-user) | 509589a4-0466-4471-829e-49c5e502bdee | 退職者、異動者 |  |
| [マネージャーにスポンサーシップの変更についてメールを送信する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#send-email-to-manager-about-sponsorship-changes) | b8c4e1f9-3a7d-4b2e-9c5f-8d6a9b1c2e3f | 退職者、異動者 |  |
| [スポンサーの変更に関するメールを共同スポンサーに送信する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#send-email-to-co-sponsors-about-sponsor-changes) | ad3b85cd-75b1-43e7-b4b9-0e52faba3944 | 退職者、異動者 |  |
| [エージェント ID のスポンサーシップをマネージャーに移管する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#transfer-agent-identity-sponsorships-to-manager) | b8f4c3d5-9e7a-4b1c-8f2d-6a5e8b9c7f4a | 退職者、異動者 |  |
| [ユーザーからすべてのライセンス割り当てを削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#remove-all-license-assignments-from-user) | 8fa97d28-3e52-4985-b3a9-a1126f9b8b4e | 退職者 |  |
| [ユーザーを削除](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#delete-user) | 8d18588d-9ad3-4c0f-99d0-ec215f0e3dff | 退職者 |  |
| [ユーザーの最終日の前にマネージャーにメールを送信する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#send-email-to-manager-before-users-last-day) | 52853a3e-f4e5-4eb8-bb24-1ac09a1da935 | 退職者 |  |
| [ユーザーの最終日にメールを送信する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#send-email-on-users-last-day) | 9c0a1eaf-5bda-4392-9d9e-6e155bb57411 | 退職者 |  |
| [最終日の後にユーザーの上司にメールを送信する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#send-email-to-users-manager-after-their-last-day) | 6f22ddd4-b3a5-47a4-a846-0d7c201a49ce | 退職者 |  |
| [ユーザーの非アクティブ状態に関するメールを送信する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#send-email-about-user-inactivity) | 92f74cb4-f1b6-4ec0-b766-96210f56edc2 | 退職者 |  |
| [スポンサー不在のゲストの削除に関するメールを送信する (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#send-email-about-unsponsored-guest-removal-preview) | a8e4c7f2-9d1b-4a3e-b5c6-8f2e7a9d4c1b | 退職者 |  |

### タスクの共通パラメーター

タスクの共通パラメーターは、すべてのタスクに含まれる固有ではないパラメーターです。 新しいワークフローまたはワークフロー テンプレートにタスクを追加するときに、要件に合わせてこれらのパラメーターをカスタマイズして構成できます。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | タスクの 1 つまたは複数のカテゴリを示す読み取り専用の文字列。 taskDefinitionID が選ばれると自動的に決定されます。 |
| taskDefinitionId | 実行するタスクを決定する taskDefinition を参照する文字列。 |
| 有効化されている | タスクが実行するように設定されているかどうかを示すブール値。 "*true"* に設定すると、タスクが実行されます。 既定値は true です。 |
| displayName | タスクを識別する一意の文字列。 |
| 説明 | 管理で使用するタスクの目的を説明する文字列。 (省略可能) |
| executionSequence | ワークフローでのタスクの実行順序を示す読み取り専用の整数。 |
| continueOnError | このタスクでエラーが発生したら後続のワークフローの実行を停止するかどうかを決定するブール値。 |
| 引数 | 特定のタスクに関連する固有のパラメーターが含まれています。 |

### メール タスクの共通パラメーター

すべての基本的なタスク パラメーターと共に、[ **基本** メール タスク] には、電子メールの受信者を構成する機能も含まれます。

[Image: ［基本］のメールタスクのカスタマイズ画面のスクリーンショット。]

メールの受信者には以下が挙げられます。

- **マネージャー メール属性 (プレビュー)**: ワークフローを実行するユーザーのマネージャーの電子メール。
- **ユーザー メール属性 (既定値)**: ワークフローが実行されるユーザーの電子メール。
- **スポンサーのメール属性 (プレビュー)**: ワークフローが実行されるユーザーのスポンサーのメール アドレス。
- **選択したユーザー (プレビュー)**: 手動で指定したメール ユーザー。

注

追加の CC 受信者は、受信者がユーザー自身またはそのマネージャーである場合にのみ使用できます。 複数の CC 受信者が存在する場合は、1 つの個々のメールにコピーされます。

[ **電子メールのカスタマイズ** ] で、タスクによって送信される特定の電子メール メッセージをカスタマイズできます。 メールをカスタマイズする場合は、次の引数を設定できます。

- **件名**: メールの件名をカスタマイズします。
- **メッセージ本文**: 送信されるメールの本文をカスタマイズし、 [HTML 要素](https://learn.microsoft.com/ja-jp/entra/id-governance/customize-workflow-email#customize-email-text)を使用してさらにカスタマイズできます。
- **メール言語翻訳**: メール受信者の言語設定をオーバーライドします。 カスタム テキストはカスタマイズされないため、この言語をカスタム テキストと同じ言語に設定することをお勧めします。

[Image: カスタマイズ電子メール オプションのスクリーンショット。]

このプロセスに関するステップ バイ ステップ ガイドについては、「[ワークフロー タスクによって送信されるメールをカスタマイズする](https://learn.microsoft.com/ja-jp/entra/id-governance/customize-workflow-email)」を参照してください。

#### メール内の動的属性

カスタマイズされたメールを使用すると、件名と本文に動的属性を含めて、これらのメールを個人用に設定することができます。 組み込みのユーザー属性、カスタム セキュリティ属性、ディレクトリ拡張機能、およびオンプレミス拡張機能属性を含めることができます。 次の表は、使用可能な動的属性の例を示しています。

**ユーザー属性**

| 属性 | Definition |
| --- | --- |
| `{{user.displayName}}` | ユーザーの表示名。 |
| `{{user.givenName}}` | ユーザーの名。 |
| `{{user.userPrincipalName}}` | そのユーザーのユーザー プリンシパル名。 |
| `{{user.employeeHireDate}}` | ユーザーの従業員の雇用日。 |
| `{{user.employeeLeaveDateTime}}` | ユーザーの従業員の休暇の日付と時刻。 |
| `{{user.createdDateTime}}` | ユーザーが作成された日時。 |
| `{{user.employeeType}}` | ユーザーの従業員の種類。 |
| `{{user.department}}` | ユーザーの部署。 |
| `{{user.companyName}}` | ユーザーの会社名。 |
| `{{user.jobTitle}}` | ユーザーの役職。 |
| `{{temporaryAccessPass}}` | 生成された一時アクセス パス。 **Generate TAP And Send Email** (TAP を生成してメールを送信する) タスクでのみ使用できます。 |

**マネージャー属性**

| 属性 | Definition |
| --- | --- |
| `{{managerDisplayName}}` | ユーザーのマネージャーの表示名。 |
| `{{managerEmail}}` | 上司の電子メール。 |

**拡張とカスタム属性**

| 属性 | Definition |
| --- | --- |
| `{{user.employeeOrgData/costCenter}}` | 従業員の組織データに基づくユーザーのコストセンター。 |
| `{{user.employeeOrgData/division}}` | 従業員組織データによる、そのユーザーの部門。 |
| `{{user.customSecurityAttributes/attributeSet/attributeName}}` | カスタム セキュリティ属性値。 `attributeSet`と`attributeName` を自分の属性セットと属性名で置き換えます。 |
| `{{user.onPremisesExtensionAttributes/extensionAttribute1}}` | オンプレミスの拡張機能属性。 `extensionAttribute1`を目的の属性番号 (1 から 15) に置き換えます。 |

注

これらの属性をカスタマイズした電子メールまたは件名に追加する場合は、 `{{user.graphPropertyName}}` 構文を使用して適切に書式設定する必要があります。 これを行うためのステップ バイ ステップ ガイドについては、「[カスタマイズされたメール内の属性を書式設定する](https://learn.microsoft.com/ja-jp/entra/id-governance/customize-workflow-email)」を参照してください。

重要

新しい `{{user.graphPropertyName}}` 属性の形式は、新しいカスタム 電子メール タスクに適用されます。 この変更の前に構成されたワークフローに対する既存のカスタマイズされた電子メール タスクは影響を受けず、既存の属性の書式設定を引き続き使用できます。

### タスクの詳細

このセクションでは、特定のタスクごとに、それが正常に実行するために必要な、パラメーターや前提条件などの詳細情報について説明します。 パラメーターは、Microsoft Entra 管理センターと Microsoft Graph の両方に表示されるとおりに記載示されています。 ライフサイクル ワークフローのタスクの編集に関する一般的な情報については、「[ワークフローのバージョンを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-workflow-tasks)」をご覧ください。

#### 新規採用者にウェルカム メールを送信する

ライフサイクル ワークフローでは、組織の新規採用者へのウェルカム メールの送信を自動化できます。 このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: ワークフロー タスクのスクリーンショット: ウェルカム メール タスク。]

[**新規採用者にウェルカム メールを送信する**] タスクを実行するための Microsoft Entra の前提条件:

- ユーザーに関する設定済みのメール属性。

Microsoft Graph の場合、"**新規採用者にウェルカム メールを送信する**" タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | joiner |
| displayName | Send Welcome Email (ウェルカム メールを送信する) (ユーザーがカスタマイズ可能) |
| 説明 | Send welcome email to new hire (新規採用者にウェルカム メールを送信する) (ユーザーがカスタマイズ可能) |
| taskDefinitionId | 70b29d51-b59a-4773-9280-8841dfd3f2ea |
| 引数 | オプションの 一般的な電子メール タスク パラメーター を指定できます。含まれていない場合は、既定の動作が有効になります。 |

ワークフロー内での使用例:

```json
{
    "category": "joiner",
    "continueOnError": false,
    "description": "Send welcome email to new hire",
    "displayName": "Send Welcome Email",
    "isEnabled": true,
    "taskDefinitionId": "70b29d51-b59a-4773-9280-8841dfd3f2ea",
    "arguments": [
        {
            "name": "cc",
            "value": "e94ad2cd-d590-4b39-8e46-bb4f8e293f85,ac17d108-60cd-4eb2-a4b4-084cacda33f2"
        },
        {
            "name": "customSubject",
            "value": "Welcome to the organization {{userDisplayName}}!"
        },
        {
            "name": "customBody",
            "value": "Welcome to our organization {{userGivenName}} {{userSurname}}.\n\nFor more information, reach out to your manager {{managerDisplayName}} at {{managerEmail}}."
        },
        {
            "name": "locale",
            "value": "en-us"
        }
    ]
}
```

#### オンボード リマインダーのメールを送信する

ライフサイクル ワークフローを使用すると、組織内の新入社員のマネージャーにオンボーディング リマインダー メールを自動送信できます。 このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: ワークフロー タスクのスクリーンショット: オンボーディング リマインダー メールの送信タスク。]

[**オンボード リマインダーのメールを送信する**] タスクを実行するための Microsoft Entra の前提条件:

- ユーザーに関する設定済みのマネージャー属性。
- ユーザーに関する設定済みのマネージャーのメール属性。

Microsoft Graph の場合、"**オンボード リマインダーのメールを送信する**" タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | joiner |
| displayName | オンボード リマインダーのメールを送信する (ユーザーがカスタマイズ可能) |
| 説明 | オンボード リマインダーのメールをユーザーのマネージャーに送信する (ユーザーがカスタマイズ可能) |
| taskDefinitionId | 3C860712-2D37-42A4-928F-5C93935D26A1 |
| 引数 | オプションの 一般的な電子メール タスク パラメーター を指定できます。含まれていない場合は、既定の動作が有効になります。 |

ワークフロー内での使用例:

```json
{
    "category": "joiner",
    "continueOnError": false,
    "description": "Send onboarding reminder email to user\u2019s manager",
    "displayName": "Send onboarding reminder email",
    "isEnabled": true,
    "taskDefinitionId": "3C860712-2D37-42A4-928F-5C93935D26A1",
    "arguments": [
        {
            "name": "cc",
            "value": "e94ad2cd-d590-4b39-8e46-bb4f8e293f85,068fa0c1-fa00-4f4f-8411-e968d921c3e7"
        },
        {
            "name": "customSubject",
            "value": "Reminder: {{userDisplayName}} is starting soon"
        },
        {
            "name": "customBody",
            "value": "Hello {{managerDisplayName}}\n\nthis is a reminder that {{userDisplayName}} is starting soon.\n\nRegards\nYour IT department"
        },
        {
            "name": "locale",
            "value": "en-us"
        }
    ]
}
```

#### 本人確認用の確認プロファイルを選択する (プレビュー)

このタスクでは、採用前オンボーディング時に本人確認プロファイルを選択し、ユーザーに本人確認メールを送信します。 これは、 [事前雇用 ID 検証の開始 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#pre-hire-identity-verification-initiation-preview) テンプレートに含まれています。

タスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 タスクには、ワークフローに対して選択 **された検証済み ID プロファイル** が表示されます。 そのプロファイルを選択または変更するには、ワークフローの **ID 検証プロファイルの選択**ページを使用してください。

[Image: ユーザーが受信者、otherMails が受信者のメール アドレス プロパティである、採用前の ID 確認タスクの設定のスクリーンショット。]

**ID 検証用の検証プロファイルの選択 (プレビュー)** タスクを実行するための前提条件は、次のとおりです。

- ワークフローで選択された、目的が `all` または `onboarding` に設定された ID 検証プロファイル。 プロファイルの構成については、[ID 検証プロファイルの作成](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile)を参照してください。
- ユーザーがアクセスできる電子メール アドレスを含む、ユーザーに設定された `otherMails` 属性。

デフォルトのメール設定では、**宛先**には**ユーザー (デフォルト)**が、**宛先のメールアドレス プロパティ**には **otherMails** が設定されています。 **CC 受信者**を選択することもできます。

重要

ユーザーの `otherMails` アドレスに送信された事前雇用 ID 検証リンクへのアクセスは、電子メール ワンタイム パスコード (OTP) で保護されます。 現在のリリースでは、このタスクでサポートされている、推奨される受信者の電子メール アドレス プロパティは、 `otherMails` だけです。 その他のカスタム拡張属性は宛先 **の電子メール アドレス プロパティ**に表示できますが、これらの属性では電子メール OTP 保護はサポートされていません。 カスタム拡張機能属性ではなく、 `otherMails` を使用します。

注

**メールのカスタマイズ**では、メールの件名、本文、言語をカスタマイズできます。 詳細については、「 一般的なメール タスク パラメーター 」および [「ワークフロー タスクから送信される電子メールをカスタマイズする](https://learn.microsoft.com/ja-jp/entra/id-governance/customize-workflow-email)」を参照してください。

このタスクは、`/v1.0`ではなく、Microsoft Graph `/beta`でのみ使用できます。 [ライフサイクル ワークフローの概要 (ベータ版)](https://learn.microsoft.com/ja-jp/graph/api/resources/identitygovernance-lifecycleworkflows-overview?view=graph-rest-beta&preserve-view=true) を参照してください。

Microsoft Graphの場合、**ID 検証用の検証プロファイルの選択 (プレビュー) タスクの**パラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| **カテゴリー** | `joiner` |
| **displayName** | 本人確認用の検証プロファイルを選択する (プレビュー) (ユーザーがカスタマイズ可能) |
| **description** | ID 検証プロファイルを選択し、確認メールをユーザーに送信する (ユーザーがカスタマイズ可能) |
| **taskDefinitionId** | `9ed82537-8442-467a-8eef-9351fb7a1f9c` |
| **arguments** | `verifiedIdProfileId`、 `to`、および一般的な電子メール パラメーター `cc`、 `customSubject`、 `customBody`、および `locale`。 以下の引数の説明と一般的な電子メール タスクのパラメーターを参照してください。 |

すべての引数値は文字列です。

| 引数 | Definition |
| --- | --- |
| **verifiedIdProfileId** | ワークフロー用に選択された ID 検証プロファイルの ID。 |
| **to** | `User/otherMails`。 ユーザーの `otherMails` アドレスに確認用リンクを送信します。 |
| **cc** | メールにコピーするユーザー ID またはユーザー ID のコンマ区切りのリスト。 |
| **customSubject** | カスタム メールの件名。 |
| **customBody** | カスタム電子メール メッセージの本文。 |
| **locale** | 受信者の言語設定を上書きする言語値。 |

ワークフロータスク用の JSON テンプレート:

`<id-verification-profile-id>`を選択したプロファイルの ID に置き換えます。 たとえば、この例では、`User/otherMails` を宛先としてユーザーを選択し、`otherMails` をメールアドレスのプロパティ、`en-us` をメールの言語として指定しています。

```json
{
    "category": "joiner",
    "continueOnError": false,
    "description": "Select an identity verification profile and send the verification email to the user",
    "displayName": "Select verification profile for identity verification (Preview)",
    "isEnabled": true,
    "taskDefinitionId": "9ed82537-8442-467a-8eef-9351fb7a1f9c",
    "arguments": [
        {
            "name": "verifiedIdProfileId",
            "value": "<id-verification-profile-id>"
        },
        {
            "name": "to",
            "value": "User/otherMails"
        },
        {
            "name": "locale",
            "value": "en-us"
        }
    ]
}
```

#### マネージャーへの確認状態のメールを送信する (プレビュー)

このタスクは、従業員の認証状態に関するメールを、その従業員のマネージャーに送信します。 これは、[事前雇用 ID 検証の開始 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#pre-hire-identity-verification-initiation-preview) と [ID 検証を伴う新入社員のオンボーディング (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#new-hire-employee-onboarding-with-identity-verification-preview) の両方のテンプレートに含まれています。

タスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 タスクには、ワークフローに対して選択された **Verified ID Profile** が表示されます。 そのプロファイルを選択または変更するには、ワークフローの **[ID 検証プロファイルの選択]** ページを使用します。

[Image: 「マネージャー」を受信者として設定し、受信者メール アドレス プロパティに「mail」を指定した、マネージャーの確認状態通知メールのタスク設定画面のスクリーンショット。]

**マネージャーへの確認状態のメールを送信する (プレビュー)**タスクを実行するための前提条件は、次のとおりです。

- ワークフローで選択された、目的が `all` または `onboarding` に設定された ID 検証プロファイル。
- デフォルトのマネージャー受信者については、ユーザーに対して値が設定された `manager` 属性と、そのマネージャーに対して値が設定された `mail` 属性が必要です。

既定の電子メール設定では、**宛先受信者**には**マネージャー (既定)**が、**宛先受信者のメール アドレス プロパティ**には**mail**が設定されています。 **CC 受信者**を選択することもできます。

注

**メールのカスタマイズ**では、メールの件名、本文、言語をカスタマイズできます。 詳細については、一般的なメールタスクのパラメーターと[ワークフロー タスクから送信されるメールのカスタマイズ](https://learn.microsoft.com/ja-jp/entra/id-governance/customize-workflow-email)を参照してください。

このタスクは、Microsoft Graph `/beta`でのみ利用可能であり、`/v1.0` では利用できません。 [ライフサイクル ワークフローの概要 (ベータ版)](https://learn.microsoft.com/ja-jp/graph/api/resources/identitygovernance-lifecycleworkflows-overview?view=graph-rest-beta&preserve-view=true) を参照してください。

Microsoft Graphの場合、**マネージャー確認状態メールの送信 (プレビュー)** タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| **カテゴリー** | `joiner` |
| **displayName** | マネージャーの確認状態の電子メールを送信する (プレビュー) (ユーザーがカスタマイズ可能) |
| **description** | 従業員の本人確認ステータスに関するマネージャー通知メールを送信する (ユーザーがカスタマイズ可能) |
| **taskDefinitionId** | `c7a1f3e5-4b2d-4e8a-9f6c-3d5a7b1e2c4f` |
| **arguments** | `verifiedIdProfileId`、 `to`、および一般的な電子メール パラメーター `cc`、 `customSubject`、 `customBody`、および `locale`。 以下の引数の説明および一般的な電子メール タスクのパラメーターを参照してください。 |

すべての引数の値は文字列です。

| 引数 | Definition |
| --- | --- |
| **verifiedIdProfileId** | ワークフロー用に選択された ID 検証プロファイルの ID。 |
| **to** | `User`、 `Manager`、 `Sponsors`、または特定のユーザーの ID (タスク定義の`{UserId}` )。 この例では、管理センターの既定の受信者と一致する `Manager`を使用します。 |
| **cc** | メールにコピーするユーザー ID、またはカンマ区切りのユーザー ID のリスト。 |
| **customSubject** | カスタム メールの件名。 |
| **customBody** | カスタム電子メール メッセージの本文。 |
| **locale** | 受信者の言語設定を上書きする言語値。 |

ワークフロー タスクの JSON テンプレート:

`<id-verification-profile-id>`を選択したプロファイルの ID に置き換えます。 この例では、受信者として `Manager` を使用し、電子メール言語として `en-us` を使用します。

```json
{
    "category": "joiner",
    "continueOnError": false,
    "description": "Send manager notification email about employee verification status",
    "displayName": "Send manager verification status email (Preview)",
    "isEnabled": true,
    "taskDefinitionId": "c7a1f3e5-4b2d-4e8a-9f6c-3d5a7b1e2c4f",
    "arguments": [
        {
            "name": "verifiedIdProfileId",
            "value": "<id-verification-profile-id>"
        },
        {
            "name": "to",
            "value": "Manager"
        },
        {
            "name": "locale",
            "value": "en-us"
        }
    ]
}
```

#### 検証済み ID の提示に対する検証方法を選択する (プレビュー)

このタスクは、セキュリティ パートナーを通じて完了した政府機関 ID 検証に基づいて検証済み ID を提示するリンクをユーザーに送信します。 これは、[本人確認付き新入社員オンボーディング (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#new-hire-employee-onboarding-with-identity-verification-preview) テンプレートに含まれています。

このタスクを介したインライン パスキー登録は、該当するパスキー プロファイルで構成 **証明の強制** が有効になっている場合、または Android 仕事用プロファイルのパスキー登録の場合、iOS ではサポートされません。 Android では、インライン フローは、Microsoft Authenticatorの個人用プロファイルで検証済み ID を使用し、仕事用プロファイルではなく、そのプロファイルにパスキーを登録します。 対象となるアカウントについては、代わりに既存の TAP タスクを使用し、登録には推奨される条件付きアクセス保護を適用します。 「 [1 日目の登録パスを選択する](https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-onboard-users-with-identity-verification#choose-a-day-1-registration-path)」を参照してください。

インライン パスキーの登録は、内部または外部のゲスト アカウントではサポートされていません。 現在のプレビューでは、この [パスキー ゲスト制限](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2#guest-users)は変更されません。

タスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 このタスクには、ワークフローで選択された**ID 検証済みプロファイル**が表示されます。 そのプロファイルを選択または変更するには、ワークフローの **[ID 検証プロファイルの選択] ページを** 使用します。

[Image: [確認済み ID] プレゼンテーション タスクの設定のスクリーンショット。受信者は User、受信者のメール アドレス プロパティは otherMails です。]

**Verified ID プレゼンテーション (プレビュー) の検証の選択**タスクを実行するための前提条件は次のとおりです。

- 目的が `all` または `onboarding` に設定され、ワークフロー用に選択されている ID 検証プロファイル。 プロファイルの構成については、[ID 検証プロファイルの作成](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile)を参照してください。
- ユーザーに対して設定された `otherMails` 属性で、ユーザーがアクセス可能なメールアドレスが含まれているコンテナー。

デフォルトのメール設定では、**宛先**には**ユーザー (デフォルト)**が、**宛先のメールアドレス プロパティ**には **otherMails** が設定されています。 **CC の宛先**も選択できます。

重要

ユーザーの `otherMails` アドレスに送信された検証済み ID プレゼンテーション リンクへのアクセスは、電子メール ワンタイム パスコード (OTP) で保護されます。 現在のリリースでは、このタスクでサポートされている、推奨される受信者の電子メール アドレス プロパティは、 `otherMails` だけです。 **受信者のメールアドレス** プロパティには、その他のカスタム拡張属性が表示される場合がありますが、それらの属性については、メールによる OTP 保護はサポートされていません。 カスタム拡張属性ではなく、`otherMails` を使用します。

注

**メールのカスタマイズ**では、メールの件名、本文、言語をカスタマイズできます。 詳細については、「 一般的なメール タスク パラメーター 」および [「ワークフロー タスクから送信される電子メールをカスタマイズする](https://learn.microsoft.com/ja-jp/entra/id-governance/customize-workflow-email)」を参照してください。

このタスクは、`/v1.0`ではなく、Microsoft Graph `/beta`でのみ使用できます。 [ライフサイクル ワークフローの概要 (ベータ版)](https://learn.microsoft.com/ja-jp/graph/api/resources/identitygovernance-lifecycleworkflows-overview?view=graph-rest-beta&preserve-view=true) を参照してください。

Microsoft Graph において、**確認済み ID の提示に対する検証の選択 (プレビュー)**タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| **カテゴリー** | `joiner` |
| **displayName** | 検証済み ID プレゼンテーション (プレビュー) の検証を選択する (ユーザーがカスタマイズ可能) |
| **説明** | セキュリティ パートナーを通じて行われた Government ID の確認に基づき、確認された ID の提示を要求するリンクを送信する (ユーザーごとにカスタマイズ可能) |
| **taskDefinitionId** | `8314685b-de26-4c90-b086-bfa0e7a263f3` |
| **arguments** | `verifiedIdProfileId`、 `to`、および一般的な電子メール パラメーター `cc`、 `customSubject`、 `customBody`、および `locale`。 以下の引数の説明と一般的なメール タスクのパラメーターを参照してください。 |

すべての引数値は文字列です。

| 引数 | Definition |
| --- | --- |
| **verifiedIdProfileId** | ワークフロー用に選択された ID 検証プロファイルの ID。 |
| **to** | `User/otherMails`。 確認リンクをユーザーの `otherMails` アドレスに送信します。 |
| **cc** | メールのCCに追加するユーザー ID またはユーザー ID のカンマ区切りのリスト。 |
| **customSubject** | カスタム メールの件名。 |
| **customBody** | カスタム電子メール メッセージの本文。 |
| **locale** | 受信者の言語設定を上書きする言語値。 |

ワークフロー タスクの JSON テンプレート:

`<id-verification-profile-id>`を選択したプロファイルの ID に置き換えます。 この例では、 `User/otherMails` を使用して、受信者としてユーザーを選択し、電子メール アドレス プロパティとして `otherMails` し、電子メール言語として `en-us` します。

```json
{
    "category": "joiner",
    "continueOnError": false,
    "description": "Send link to prompt a Verified ID presentation request based on Government ID verification done via the Security Partner",
    "displayName": "Select verification for Verified ID presentation (Preview)",
    "isEnabled": true,
    "taskDefinitionId": "8314685b-de26-4c90-b086-bfa0e7a263f3",
    "arguments": [
        {
            "name": "verifiedIdProfileId",
            "value": "<id-verification-profile-id>"
        },
        {
            "name": "to",
            "value": "User/otherMails"
        },
        {
            "name": "locale",
            "value": "en-us"
        }
    ]
}
```

#### 一時アクセス パスを生成し、ユーザーのマネージャーにメールで送信します

Microsoft Entra では、[一時アクセス パス (TAP)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass) を使用して、パスワードレスの資格情報をユーザーに設定することができます。 また、[Microsoft Entra セルフサービス パスワード リセット](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-howitworks)を使用して、通常のパスワードを設定することもできます。 このタスクを使用すると、ライフサイクル ワークフローは TAP を自動的に生成し、選択した受信者に電子メールで送信できます。 タスク カタログ名はマネージャーの配信を指しますが、受信者としてユーザーを選択することもできます。

TAP をユーザーに送信するには、**基本**で、**受信者**を**ユーザー**に、**受信者のメールアドレス** プロパティを **otherMails** に設定します。 ユーザーの `otherMails` 属性には、ユーザーがアクセスできる電子メール アドレスが含まれている必要があります。 ユーザーへの提供内容を反映するように、**タスクの説明**を更新します。たとえば: 「一時アクセスパスを生成し、ユーザーにメールで送信する」などです。メールの内容は、**メールのカスタマイズ**で変更できます。

インライン パスキー登録に代わる「従業員 Day 1」の代替方法については、[本人確認保護付き登録による TAP の構成](https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-onboard-users-with-identity-verification#configure-tap-with-identity-verification-protected-registration)を参照してください。 推奨される構成では、**ID 検証を必須とする**設定の**セキュリティ情報の登録**の条件付きアクセスのポリシーを使用します。 このポリシーは、TAP の代替手段を使用するために必須ではありません。TAP を送信するだけでは、ID 検証は成立しません。

注

ユーザーの従業員の入社日は、一時アクセス パスの開始時刻として使用されます。 TAP の有効期間タスクの設定と [ユーザーの雇用日の時刻部分](https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-lifecycle-workflow-sync-attributes#importance-of-time) が適切に設定されていることを確認して、ユーザーが最初の日を開始したときに TAP が有効であることを確認します。 ワークフロー実行時の採用日が既に過去のものである場合、現在の時刻が開始時刻として使用されます。

Microsoft Entra 管理センターでこのタスクを使用すると、タスクに名前を付け説明を入力でます。 以下も設定する必要があります。

- **アクティブ化期間** - パスコードがアクティブな期間。
- **1 回限りの使用** - パスコードを 1 回だけ使用できる場合。 [Image: ワークフロー タスクのスクリーンショット: TAP タスク。]

[**一時アクセス パスを生成してユーザーのマネージャーにメールで送信する**] タスクを実行するための Microsoft Entra の前提条件:

- マネージャーに配信する場合は、ユーザーの `manager` リレーションシップが設定され、マネージャーの `mail` 属性が設定されます。
- `User/otherMails` への配信には、デフォルトのメール本文と、そのユーザーに対して設定済みの `manager` リレーションシップが必要です。 マネージャーの `mail` 属性は必要ありません。
- `User/otherMails` への配信において、メール本文をカスタマイズする場合、値が設定済みの `manager` リレーションシップに対する「デフォルト本文」の要件は適用されません。
- TAP テナント ポリシーが有効になっており、[アクティブ化期間] と [1 回のみ使用] で選択した値がポリシーの許容範囲内である必要があります。 詳しくは、「[一時アクセス パス ポリシーを有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass#enable-the-temporary-access-pass-policy)」をご覧ください

重要

ワークフローでこのタスクが自分のために実行されるようになっているユーザーは、他の認証方法、サインイン、Microsoft Entra ロールの割り当でもこのタスクが自分に対して機能するようにはしないでください。

TAP アカウントの種類による制限は、メール配信とは関係なく適用されます。 内部ゲストアカウントには TAP を発行できますが、外部ゲスト アカウントにはリソース テナント内で TAP を発行することはできません。 アカウントの種類とホーム テナントのサインイン要件については、 [TAP ゲスト アクセス](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass#guest-access) に関するページを参照してください。

対象となる内部ゲストの場合は、従業員のパスキー登録パスとは別に既存の TAP フローを使用します。 [Passkey (FIDO2) の登録は、内部ゲストまたは外部ゲストではサポートされていません](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2#guest-users)。TAP サポートでは、この制限は削除されません。また、現在のプレビューでは例外は追加されません。

Microsoft Graph の場合、"**一時アクセス パスを生成してユーザーのマネージャーにメールで送信する**" タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | joiner |
| displayName | GenerateTAPAndSendEmail (ユーザーがカスタマイズ可能) |
| 説明 | Generate Temporary Access Password and send via email to user's manager (ユーザーがカスタマイズ可能) |
| taskDefinitionId | 1b555e50-7f65-41d5-b514-5894a026d10d |
| 引数 | 引数には、name パラメーター "tapLifetimeInMinutes" が含まれています。これは、startDateTime から始まる temporaryAccessPass の有効期間 (分単位) です。 最小 10、最大 43200 (30 日に相当)。 引数には tapIsUsableOnce パラメーターも含まれていて、パスコードが 1 回の使用に制限されるかどうかを決定します。 true の場合、パスは 1 回だけ使用できます。false の場合、パスは temporaryAccessPass の有効期間内で複数回使用できます。 さらに、オプションの 一般的な電子メール タスク パラメーター を指定できます。含まれていない場合は、既定の動作が有効になります。 |

ワークフロー内での使用例:

```json
{
    "category": "joiner",
    "continueOnError": false,
    "description": "Generate Temporary Access Pass and send via email to user's manager",
    "displayName": "Generate TAP and Send Email",
    "isEnabled": true,
    "taskDefinitionId": "1b555e50-7f65-41d5-b514-5894a026d10d",
    "arguments": [
        {
            "name": "tapLifetimeMinutes",
            "value": "480"
        },
        {
            "name": "tapIsUsableOnce",
            "value": "false"
        },
        {
            "name": "cc",
            "value": "068fa0c1-fa00-4f4f-8411-e968d921c3e7,9d208c40-7eb6-46ff-bebd-f30148c39b47"
        },
        {
            "name": "customSubject",
            "value": "Temporary access pass for your new employee {{userDisplayName}}"
        },
        {
            "name": "customBody",
            "value": "Hello {{managerDisplayName}}\n\nPlease find the temporary access pass for your new employee {{userDisplayName}} below:\n\n{{temporaryAccessPass}}\n\nRegards\nYour IT department"
        },
        {
            "name": "locale",
            "value": "en-us"
        }
    ]
}
```

#### ユーザーの移動をマネージャーに通知するメールを送信する

ユーザーが組織内で異動する場合、ライフサイクル ワークフローを使用すると、ユーザーのマネージャーにメールを送信して異動を通知することができます。 また、ユーザーのマネージャーに送信されるメールをカスタマイズすることもできます。

[Image: マネージャーにユーザーの異動を通知するタスクのスクリーンショット。]

[**マネージャーにユーザーの異動を通知するメールを送信する**] タスクを実行するための Microsoft Entra の前提条件:

- ユーザーに関する設定済みのマネージャー属性。
- ユーザーに関する設定済みのマネージャーのメール属性。

Microsoft Graph の場合、**[マネージャーにユーザーの異動を通知するメールを送信する]** タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | Mover |
| displayName | マネージャーにユーザーの異動を通知するメールを送信する (ユーザーによるカスタマイズ可能) |
| 説明 | ユーザーのマネージャーにユーザーの異動を通知するメールを送信する (ユーザーによるカスタマイズ可能) |
| taskDefinitionId | aab41899-9972-422a-9d97-f626014578b7 |
| 引数 | オプションの 一般的な電子メール タスク パラメーター を指定できます。含まれていない場合は、既定の動作が有効になります。 |

ワークフロー内での使用例:

```json
{
    "category": "mover",
    "continueOnError": false,
    "description": "Send email to notify user\u2019s manager of user move",
    "displayName": "Send email to notify manager of user move",
    "isEnabled": true,
    "taskDefinitionId": "aab41899-9972-422a-9d97-f626014578b7",
    "arguments": [
        {
            "name": "cc",
            "value": "ac17d108-60cd-4eb2-a4b4-084cacda33f2,7d3ee937-edcc-46b0-9e2c-f832e01231ea"
        },
        {
            "name": "customSubject",
            "value": "{{userDisplayName}} has moved"
        },
        {
            "name": "customBody",
            "value": "Hello {{managerDisplayName}}\n\nwe are reaching out to let you know {{userDisplayName}} has moved in the organization.\n\nRegards\nYour IT department"
        },
        {
            "name": "locale",
            "value": "en-us"
        }
    ]
}
```

#### ユーザーにアクセス パッケージの割り当てを要求する

ユーザーのアクセス パッケージの割り当てを要求できるようにします。 アクセス パッケージ用に承認プロセスが構成されていて、そのプロセスを実行する必要がある場合は、`Enforce policy approval setting for admin direct assignments` エンタイトルメント管理設定をオプトインする必要があります。 アクセス パッケージの詳細については、「[アクセス パッケージの概要とそれを使用して管理できるリソースについて](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview#what-are-access-packages-and-what-resources-can-i-manage-with-them)」を参照してください。

このタスクのタスク名と説明はカスタマイズできます。 ユーザーに対して要求されているアクセス パッケージとポリシーも選択する必要があります。 [Image: 要求ユーザー アクセス パッケージの割り当てタスクのスクリーンショット。]

Microsoft Graph の場合、**[ユーザー アクセス パッケージの割り当てを要求する]** タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | 就職者、異動者 |
| displayName | ユーザー アクセス パッケージの割り当てを要求する (ユーザーによるカスタマイズ可能) |
| 説明 | 選択したアクセス パッケージへのユーザー割り当てを要求する (ユーザーによるカスタマイズ可能) |
| taskDefinitionId | c1ec1e76-f374-4375-aaa6-0bb6bd4c60be |
| 引数 | 引数には、"assignmentPolicyId" と "accessPackageId" という 2 つの名前パラメーターが含まれています。 |

ワークフロー内での使用例:

```json
{
    "category": "joiner,mover",
    "continueOnError": false,
    "description": "Request user assignment to selected access package",
    "displayName": "Request user access package assignment",
    "isEnabled": true,
    "taskDefinitionId": "c1ec1e76-f374-4375-aaa6-0bb6bd4c60be",
    "arguments": [
        {
            "name": "assignmentPolicyId",
            "value": "00d6fd25-6695-4f4a-8186-e4c6f901d2c1"
        },
        {
            "name": "accessPackageId",
            "value": "2ae5d6e5-6cbe-4710-82f2-09ef6ffff0d0"
        }
    ]
}
```

#### ユーザーへのライセンスの割り当て

ユーザーへのライセンスの割り当てを許可します。 ライセンスをユーザーに割り当てるには、「*usageLocation*」属性セットが設定されている必要があります。

[Image: ユーザーへのライセンスの割り当てタスクのスクリーンショット。]

| パラメーター | Definition |
| --- | --- |
| カテゴリ | 就職者、異動者 |
| displayName | ユーザーへのライセンスの割り当て (ユーザーによるカスタマイズ可能) |
| 説明 | 選択したライセンスをユーザーに割り当てます (ユーザーによるカスタマイズ可能) |
| taskDefinitionId | 683c87a4-2ad4-420b-97d4-220d90afcd24 |
| 引数 | 引数には、"*SKU ID*" 値を受け取る "*licenses*" という名前のパラメーターが 1 つ含まれています。 これらの値の全一覧については、「[ライセンスのための製品名とサービス プラン識別子](https://learn.microsoft.com/ja-jp/entra/identity/users/licensing-service-plan-reference)」を参照してください。 |

ワークフロー内での使用例:

```json
{
            "category": "joiner,mover",
            "continueOnError": false,
            "description": "Assign selected licenses to the user",
            "displayName": "Assign licenses to user",
            "isEnabled": true,
            "taskDefinitionId": "683c87a4-2ad4-420b-97d4-220d90afcd24",
            "arguments": [
                {
                    "name": "licenses",
                    "value": "a403ebcc-fae0-4ca2-8c8c-7a907fd6c235"
                }
            ]
        }
```

#### ユーザーをグループに追加する

ユーザーを Microsoft 365 およびクラウド専用のセキュリティ グループに追加できるようにします。 メール対応、配布、動的およびロール割り当て可能のグループはサポートされていません。 オンプレミスの AD グループベースのアプリケーションとリソースへのアクセスを制御するには、グループの書き戻しを有効にする必要があります。 詳細については、[Microsoft Entra Cloud Sync グループの書き戻し](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)と[エンタイトルメント管理でのグループ ライトバックの使用](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-group-writeback)に関する記事を参照してください。

このタスクのタスク名と説明はカスタマイズできます。 [Image: ワークフロー タスクのスクリーンショット: グループへのユーザーの追加タスク。]

Microsoft Graph の場合、"**ユーザーをグループに追加する**" タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | 就職者、退職者 |
| displayName | AddUserToGroup (ユーザーがカスタマイズ可能) |
| 説明 | Add user to group (ユーザーがカスタマイズ可能) |
| taskDefinitionId | 22085229-5809-45e8-97fd-270d28d66910 |
| 引数 | 引数には、"groupID" である name パラメーターと、ユーザーを追加するグループのグループ ID である value パラメーターが含まれます。 |

ワークフロー内での使用例:

```json
{
            "category": "joiner,leaver",
            "description": "Add user to groups",
            "displayName": "AddUserToGroup",
            "isEnabled": true,
            "continueOnError": true,
            "taskDefinitionId": "22085229-5809-45e8-97fd-270d28d66910",
            "arguments": [
                {
                    "name": "groupID",
                    "value": "0732f92d-6eb5-4560-80a4-4bf242a7d501"
                }
            ]
}

```

#### ユーザーをチームに追加する

既存の静的チームにユーザーを追加できます。 このタスクのタスク名と説明はカスタマイズできます。 [Image: [ワークフロー] タスクのスクリーンショット: チームにユーザーを追加します。]

Microsoft Graph の場合、"**ユーザーをチームに追加する**" タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | 就職者、退職者 |
| displayName | AddUserToTeam (ユーザーがカスタマイズ可能) |
| 説明 | Add user to team (ユーザーがカスタマイズ可能) |
| taskDefinitionId | e440ed8d-25a1-4618-84ce-091ed5be5594 |
| 引数 | 引数には、"teamID" である名前パラメーターと、ユーザーを追加する既存のチームのチーム ID である値パラメーターが含まれます。 |

ワークフロー内での使用例:

```json
{
            "category": "joiner,leaver",
            "description": "Add user to team",
            "displayName": "AddUserToTeam",
            "isEnabled": true,
            "continueOnError": true,
            "taskDefinitionId": "e440ed8d-25a1-4618-84ce-091ed5be5594",
            "arguments": [
                {
                    "name": "teamID",
                    "value": "e3cc382a-c4b6-4a8c-b26d-a9a3855421bd"
                }
            ]
}

```

#### ユーザー属性を更新する

ライフサイクル ワークフローを使用すると、組織内のユーザーのユーザー属性の更新を自動化できます。 このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。

注

オンプレミス AD から同期されたユーザーの場合、このタスクはディレクトリ拡張機能の属性のみをサポートします。 詳細については、「 [ライフサイクル ワークフローを使用してユーザー属性を更新する](https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-lifecycle-workflow-update-user-attributes)」を参照してください。

[Image: ユーザー属性の更新タスクのスクリーンショット。]

Microsoft Graphの場合、**ユーザー属性の更新タスクの**パラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | 参加者、離脱者、異動者 |
| displayName | ユーザー属性を更新する |
| 説明 | ユーザー属性値を更新またはクリアします。 |
| taskDefinitionId | 2c8f4a1b-7d3e-4f9c-8a5b-6e1d2c3f4a5b |
| 引数 | 引数には name パラメーター "attributeUpdates" が含まれています。これは、更新またはクリアする最大 10 個のユーザー属性を指定する JSON 文字列です。 属性には、組み込みのオンプレミス拡張機能、ディレクトリ拡張機能、従業員の組織データを含めることができます。 |

ワークフロー内での使用例:

```json
{
    "category": "joiner",
    "continueOnError": false,
    "description": "Update or clear user attribute values including custom attributes",
    "displayName": "Update user attributes",
    "isEnabled": true,
    "taskDefinitionId": "2c8f4a1b-7d3e-4f9c-8a5b-6e1d2c3f4a5b",
    "arguments": [
        {
            "name": "attributeUpdates",
            "value": "[{\"attribute\":\"department\",\"value\":\"Sales\"},{\"attribute\":\"jobTitle\",\"value\":\"Account Executive\"}]"
        }
    ]
}
```

#### ユーザー アカウントの有効化

ユーザー アカウントの有効化を許可します。 同期されたオンプレミス ユーザーに対してこのタスクを実行するための前提条件については、「[ユーザー アカウントのタスク](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-on-premises#user-account-tasks)」を参照してください。 Microsoft Entra ロールの割り当てを持つユーザーはサポートされていません。また、ロール割り当て可能なグループのメンバーシップまたは所有権を持つユーザーもサポートされていません。 Microsoft Entra ID のオンプレミスの Active Directory への人事主導のプロビジョニングを利用し、HR ソースからのデータに基づいて、`accountDisabled` への属性マッピングを使用して同期されたアカウントを無効および有効にすることもできます。 詳細については、[Workday の属性マッピングの構成](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-inbound-tutorial#part-4-configure-attribute-mappings)に関するページおよび [SuccessFactors の属性マッピングの構成](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-inbound-provisioning-tutorial#part-4-configure-attribute-mappings)に関するページを参照してください。 このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。

[Image: [ワークフロー] タスクのスクリーンショット: ユーザー アカウントを有効にします。]

Microsoft Graph の場合、"**ユーザー アカウントを有効にする**" タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | 就職者、退職者 |
| displayName | EnableUserAccount (ユーザーがカスタマイズ可能) |
| 説明 | Enable user account (ユーザー アカウントを有効にする) (ユーザーがカスタマイズ可能) |
| taskDefinitionId | 6fc52c9d-398b-4305-9763-15f42c1676fc |
| 引数 | 省略可能な *enableOnPremisesAccount* 引数を含めることができます。 この値は、同期されたオンプレミス ユーザーに対してタスクを実行する場合は *true*、同期されたオンプレミス ユーザーに対してタスクを実行しない場合は *false* のいずれかのブール値です。 |

ワークフロー内での使用例:

```json
 {
            "category": "joiner,leaver",
            "description": "Enable user account",
            "displayName": "EnableUserAccount",
            "isEnabled": true,
            "continueOnError": true,
            "taskDefinitionId": "6fc52c9d-398b-4305-9763-15f42c1676fc",
           "arguments": [
                {
                    "name": "enableOnPremisesAccount",
                    "value": "true"
                }
            ]
}

```

#### カスタム タスク拡張機能を実行する

カスタム タスク拡張機能を起動するようにワークフローを構成できます。 このタスクのタスク名と説明は、Microsoft Entra 管理センターを使用してカスタマイズできます。

[Image: ワークフロー タスクのスクリーンショット: カスタム拡張機能タスク。]

[**カスタム タスク拡張機能を実行する**] タスクを実行するための Microsoft Entra の前提条件:

- カスタム タスク拡張機能と互換性のあるロジック アプリ。 詳しくは、[ライフサイクル ワークフローの拡張性](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-extensibility)に関する記事をご覧ください。

Microsoft Graph の場合、"**カスタム タスク拡張機能を実行する**" タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | 就職者、退職者 |
| displayName | Run a Custom Task Extension (カスタム タスク拡張機能を実行する) (ユーザーがカスタマイズ可能) |
| 説明 | カスタム タスク拡張機能を実行し、外部システムにコールアウトします。 (ユーザーがカスタマイズできる) |
| taskDefinitionId | d79d1fcc-16be-490c-a865-f4533b1639ee |
| 引数 | 引数には、"customTaskExtensionID" である名前パラメーターと、ロジック アプリに関する情報を含む以前に作成された拡張機能の ID である値パラメーターが含まれます。 |

ワークフロー内での使用例:

```json
{
            "category": "joiner,leaver",
            "description": "Run a Custom Task Extension to call-out to an external system.",
            "displayName": "Run a Custom Task Extension",
            "isEnabled": true,
            "continueOnError": true,
            "taskDefinitionId": "d79d1fcc-16be-490c-a865-f4533b1639ee",
            "arguments": [
                {
                    "name": "customTaskExtensionID",
                    "value": "<ID of your Custom Task Extension>"
                }
            ]
}

```

ライフサイクル ワークフローで実行するためのロジック アプリの設定について詳しくは、[カスタム ライフサイクル ワークフロー タスクでの Logic Apps のトリガー](https://learn.microsoft.com/ja-jp/entra/id-governance/trigger-custom-task)に関する記事をご覧ください。

#### ユーザー アカウントを無効にする

ユーザー アカウントの無効化を許可します。 同期されたオンプレミス ユーザーに対してこのタスクを実行するための前提条件については、「[ユーザー アカウントのタスク](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-on-premises#user-account-tasks)」を参照してください。 Microsoft Entra ロールの割り当てを持つユーザーはサポートされていません。また、ロール割り当て可能なグループのメンバーシップまたは所有権を持つユーザーもサポートされていません。 Microsoft Entra ID のオンプレミスの Active Directory への人事主導のプロビジョニングを利用し、HR ソースからのデータに基づいて、`accountDisabled` への属性マッピングを使用して同期されたアカウントを無効および有効にすることができます。 詳細については、[Workday の属性マッピングの構成](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-inbound-tutorial#part-4-configure-attribute-mappings)に関するページおよび [SuccessFactors の属性マッピングの構成](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-inbound-provisioning-tutorial#part-4-configure-attribute-mappings)に関するページを参照してください。 このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。

[Image: [ワークフロー] タスクのスクリーンショット: ユーザー アカウントを無効にします。]

Microsoft Graph の場合、"**ユーザー アカウントを無効にする**" タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | 就職者、退職者 |
| displayName | DisableUserAccount (ユーザーがカスタマイズ可能) |
| 説明 | Disable user account (ユーザー アカウントを無効にする) (ユーザーがカスタマイズ可能) |
| taskDefinitionId | 1dfdfcc7-52fa-4c2e-bf3a-e3919cc12950 |
| 引数 | 省略可能な *disableOnPremisesAccount* 引数を含めることができます。 この値は、同期されたオンプレミス ユーザーに対してタスクを実行する場合は *true*、同期されたオンプレミス ユーザーに対してタスクを実行しない場合は *false* のいずれかのブール値です。 |

ワークフロー内での使用例:

```json
{
            "category": "joiner,leaver",
            "description": "Disable user account",
            "displayName": "DisableUserAccount",
            "isEnabled": true,
            "continueOnError": true,
            "taskDefinitionId": "1dfdfcc7-52fa-4c2e-bf3a-e3919cc12950",
            "arguments": [
                {
                    "name": "disableOnPremisesAccount",
                    "value": "true"
                }
            ]
}

```

#### 選択したグループからユーザーを削除する

Microsoft 365 とクラウド専用のセキュリティ グループからユーザーを削除できるようにします。 メール対応、配布、動的およびロール割り当て可能のグループはサポートされていません。 オンプレミスの AD グループベースのアプリケーションとリソースへのアクセスを制御するには、グループの書き戻しを有効にする必要があります。 詳細については、[Microsoft Entra Cloud Sync グループの書き戻し](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)と[エンタイトルメント管理でのグループ ライトバックの使用](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-group-writeback)に関する記事を参照してください。

このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: ワークフロー タスクのスクリーンショット: ユーザーを選択したグループから削除する。]

Microsoft Graph の場合、"**ユーザーを選択したグループから削除する**" タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | leaver |
| displayName | Remove user from selected groups (ユーザーを選択したグループから削除する) (ユーザーがカスタマイズ可能) |
| 説明 | 選択した Microsoft Entra グループのメンバーシップからユーザーを削除する (ユーザーによるカスタマイズ可能) |
| taskDefinitionId | 1953a66c-751c-45e5-8bfe-01462c70da3c |
| 引数 | 引数には、"groupID" である名前パラメーターと、ユーザーを削除するグループのグループ ID である値パラメーターが含まれます。 |

ワークフロー内での使用例:

```json
{
            "category": "leaver",
            "displayName": "Remove user from selected groups",
            "description": "Remove user from membership of selected Azure AD groups",
            "isEnabled": true,
            "continueOnError": true,
            "taskDefinitionId": "1953a66c-751c-45e5-8bfe-01462c70da3c",
            "arguments": [
                {
                    "name": "groupID",
                    "value": "GroupId1, GroupId2, GroupId3, ..."
                }
            ]
}

```

#### ユーザーをすべてのグループから削除する

メンバーであるすべての Microsoft 365 およびクラウド専用セキュリティ グループからユーザーを削除できるようにします。 メール対応、配布、動的およびロール割り当て可能のグループはサポートされていません。 オンプレミスの AD グループベースのアプリケーションとリソースへのアクセスを制御するには、グループの書き戻しを有効にする必要があります。 詳しくは、[Microsoft Entra Cloud Sync グループの書き戻し](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)に関する記事を参照してください。

このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。

[Image: ワークフロー タスクのスクリーンショット: すべてのグループからユーザーを削除します。]

Microsoft Graph の場合、"**ユーザーをすべてのグループから削除する**" タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | leaver |
| displayName | Remove user from all groups (ユーザーをすべてのグループから削除する) (ユーザーがカスタマイズ可能) |
| 説明 | すべての Microsoft Entra グループのメンバーシップからユーザーを削除する) (ユーザーによるカスタマイズ可能) |
| taskDefinitionId | b3a31406-2a15-4c9a-b25b-a658fa5f07fc |

ワークフロー内での使用例:

```json
{
            "category": "leaver",
            "continueOnError": true,
            "displayName": "Remove user from all groups",
            "description": "Remove user from all Azure AD groups memberships",
            "isEnabled": true,
            "taskDefinitionId": "b3a31406-2a15-4c9a-b25b-a658fa5f07fc",
            "arguments": []
}

```

#### 選択した Teams からユーザーを削除する

ユーザーを 1 つまたは複数の静的チームから削除できます。 このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: ワークフロー タスクのスクリーンショット: チームからのユーザー削除。]

Microsoft Graph の場合、"**ユーザーを Teams から削除する**" タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | 就職者、退職者 |
| displayName | Remove user from selected Teams (ユーザーを選択した Teams から削除する) (ユーザーがカスタマイズ可能) |
| 説明 | Remove user from membership of selected Teams (選択した Teams のメンバーシップからユーザーを削除する) (ユーザーがカスタマイズ可能) |
| taskDefinitionId | 06aa7acb-01af-4824-8899-b14e5ed788d6 |
| 引数 | 引数には、"teamID" である name パラメーターと、ユーザーを削除する Teams の Teams ID である value パラメーターが含まれます。 |

ワークフロー内での使用例:

```json
{
            "category": "joiner,leaver",
            "continueOnError": true,
            "displayName": "Remove user from selected Teams",
            "description": "Remove user from membership of selected Teams",
            "isEnabled": true,
            "taskDefinitionId": "06aa7acb-01af-4824-8899-b14e5ed788d6",
            "arguments": [
                {
                    "name": "teamID",
                    "value": "TeamId1, TeamId2, TeamId3, ..."
                }
            ]
}

```

#### すべての Teams からユーザーを削除する

ユーザーをメンバーになっているすべての静的チームから削除できます。 このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: ワークフロー タスクのスクリーンショット: すべてのチームからユーザーを削除します。]

Microsoft Graph の場合、"**すべての Teams からユーザーを削除する**" タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | leaver |
| displayName | Remove user from all Teams memberships (すべての Teams メンバーシップからユーザーを削除する) (ユーザーがカスタマイズ可能) |
| 説明 | Remove user from all Teams (すべての Teams からユーザーを削除する) (ユーザーがカスタマイズ可能) |
| taskDefinitionId | 81f7b200-2816-4b3b-8c5d-dc556f07b024 |

ワークフロー内での使用例:

```json
{
            "category": "leaver",
            "continueOnError": true,
            "description": "Remove user from all Teams",
            "displayName": "Remove user from all Teams memberships",
            "isEnabled": true,
            "taskDefinitionId": "81f7b200-2816-4b3b-8c5d-dc556f07b024",
            "arguments": []
}

```

#### ユーザーのアクセス パッケージの割り当てを削除する

ユーザーのアクセス パッケージの割り当てを削除できるようにします。 アクセス パッケージの詳細については、「[アクセス パッケージの概要とそれを使用して管理できるリソースについて](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview#what-are-access-packages-and-what-resources-can-i-manage-with-them)」を参照してください。

このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 また、割り当てを削除するアクセス パッケージを選択する必要もあります。 [Image: ユーザーのアクセス パッケージの割り当てを削除するタスクのスクリーンショット。]

Microsoft Graph の場合、[**ユーザーのアクセス パッケージの割り当てを削除する**] タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | 退職者、異動者 |
| displayName | ユーザーのアクセス パッケージの割り当てを削除する (ユーザーによるカスタマイズ可能) |
| 説明 | 選択したアクセス パッケージのユーザー割り当てを削除する (ユーザーによるカスタマイズ可能) |
| taskDefinitionId | 4a0b64f2-c7ec-46ba-b117-18f262946c50 |
| 引数 | 引数には、「accessPackageId」という name パラメーターが含まれています。 |

ワークフロー内での使用例:

```json
{
    "category": "leaver, mover",
    "continueOnError": false,
    "description": "Remove user assignment of selected access package",
    "displayName": "Remove access package assignment for user",
    "isEnabled": true,
    "taskDefinitionId": "4a0b64f2-c7ec-46ba-b117-18f262946c50",
    "arguments": [
        {
            "name": "accessPackageId",
            "value": "2ae5d6e5-6cbe-4710-82f2-09ef6ffff0d0"
        }
    ]
}
```

#### ユーザーのすべてのアクセス パッケージ割り当てを削除する

ユーザーのすべてのアクセス パッケージの割り当てを削除できるようにします。 アクセス パッケージの詳細については、「[アクセス パッケージの概要とそれを使用して管理できるリソースについて](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview#what-are-access-packages-and-what-resources-can-i-manage-with-them)」を参照してください。

タスク名、説明、およびアクセス パッケージの割り当てを、Microsoft Entra 管理センターでこのタスクの直ちに削除するか、または一定の日数後に削除するかをカスタマイズできます。 Mover ワークフロー テンプレートで使用する場合、既定では、15 日後に削除するようスケジュールされています。 [Image: [すべてのユーザー アクセス パッケージの割り当ての削除] タスクのスクリーンショット。]

Microsoft Graph の場合、[**ユーザーのすべてのアクセス パッケージ割り当てを削除する**] タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | 退職者、異動者 |
| displayName | ユーザーのすべてのアクセス パッケージ割り当てを削除する (ユーザーによるカスタマイズ可能) |
| 説明 | ユーザーのすべてのアクセス パッケージの割り当てを削除します。 daysUntilExpiration が設定されている場合、削除は即時ではなくスケジュールされます。 (ユーザーがカスタマイズできる) |
| taskDefinitionId | 42ae2956-193d-4f39-be06-691b8ac4fa1d |
| 引数 | 引数には、"daysUntilExpiration" である必須の名前パラメーターと、ユーザーのすべてのアクセス パッケージ割り当ての有効期限が切れるまでの日数を示す値パラメーターが含まれます。 ムーバー テンプレートの場合、既定値は 15 日です。 |

ワークフロー内での使用例:

```json
{
    "category": "leaver",
    "continueOnError": false,
    "description": "Remove all access package assignments for the user. When daysUntilExpiration is set, removal is scheduled rather than immediate.",
    "displayName": "Remove all access package assignments for user",
    "isEnabled": true,
    "taskDefinitionId": "42ae2956-193d-4f39-be06-691b8ac4fa1d",
    "arguments": [
        {
             "description": "Remove all access package assignments for the user. When daysUntilExpiration is set, removal is scheduled rather than immediate.",
            "displayName": "Remove all access package assignments for user",
            "id": "42ae2956-193d-4f39-be06-691b8ac4fa1d",
            "version": 1,
            "parameters": [
                {
                    "name": "daysUntilExpiration",
                    "values": [],
                    "valueType": "string"
                }
            ]
        }
    ]
```

#### ユーザーに対するすべての保留中のアクセス パッケージ割り当て要求を取り消す

ユーザーのすべての保留中のアクセス パッケージ割り当て要求を取り消すことができます。 アクセス パッケージの詳細については、「[アクセス パッケージの概要とそれを使用して管理できるリソースについて](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview#what-are-access-packages-and-what-resources-can-i-manage-with-them)」を参照してください。

このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: ユーザーのすべての保留中のアクセス パッケージ割り当て要求を取り消すタスクのスクリーンショット。]

Microsoft Graph の場合、[**ユーザーに対するすべての保留中のアクセス パッケージ割り当て要求を取り消す**] タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | leaver |
| displayName | ユーザーの保留中のアクセス パッケージ割り当て要求を取り消す (ユーザーによるカスタマイズ可能) |
| 説明 | ユーザーのすべての保留中のアクセス パッケージ割り当て要求を取り消す (ユーザーによるカスタマイズ可能) |
| taskDefinitionId | 498770d9-bab7-4e4c-b73d-5ded82a1d0b3 |

ワークフロー内での使用例:

```json
{
    "category": "leaver",
    "continueOnError": false,
    "description": "Cancel all access package assignment requests pending for the user",
    "displayName": "Cancel all pending access package assignment requests for user",
    "isEnabled": true,
    "taskDefinitionId": "498770d9-bab7-4e4c-b73d-5ded82a1d0b3",
    "arguments": []
}
```

#### 選択したライセンス割り当てをユーザーから削除する

選択したライセンス割り当てをユーザーから削除します。

このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: [選択したライセンスの割り当てをユーザーから削除する] タスクのスクリーンショット。]

Microsoft Graph の場合、[**選択したライセンス割り当てをユーザーから削除する**] タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | 退職者、異動者 |
| displayName | ユーザーのすべてのライセンスを削除する (ユーザーによるカスタマイズ可能) |
| 説明 | ユーザーに割り当てられている選択されたライセンスを削除する (ユーザーによるカスタマイズ可能) |
| taskDefinitionId | 5fc402a8-daaf-4b7b-9203-da868b05fc5f |
| 引数 | 引数には、"*SKU ID*" 値を受け取る "*licenses*" という名前のパラメーターが 1 つ含まれています。 これらの値の全一覧については、「[ライセンスのための製品名とサービス プラン識別子](https://learn.microsoft.com/ja-jp/entra/identity/users/licensing-service-plan-reference)」を参照してください。 |

ワークフロー内での使用例:

```json
{
            "category": "leaver, mover",
            "description": "Remove selected licenses assigned to the user",
            "displayName": "Remove licenses from user",
            "id": "5fc402a8-daaf-4b7b-9203-da868b05fc5f",
            "version": 1,
            "parameters": [
                {
                    "name": "licenses",
                    "values": [],
                    "valueType": "string"
                }
            ]
        }
```

#### ユーザーのすべての更新トークンを取り消す

ユーザーのすべての更新トークンとブラウザー セッション トークンを取り消すことができます。 これにより、外部ユーザーのサインイン セッションを除き (外部ユーザーはホーム テナントを通じてサインインするため)、ユーザーのアプリケーションに発行されたすべての更新トークンとブラウザー セッション トークンが無効になります。

このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: 更新トークンの取り消しタスクのスクリーンショット。]

Microsoft Graph の場合、[**ユーザーのすべての更新トークンを取り消す**] タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | 退職者、異動者 |
| displayName | ユーザーのすべての更新トークンを取り消す |
| 説明 | ユーザーのすべての更新トークンを取り消す |
| taskDefinitionId | 509589a4-0466-4471-829e-49c5e502bdee |

ワークフロー内での使用例:

```json
{
    "category": "leaver, mover",
    "continueOnError": false,
    "description": "Revoke all refresh tokens for user",
    "displayName": "Revoke all refresh tokens for user",
    "isEnabled": true,
    "taskDefinitionId": "509589a4-0466-4471-829e-49c5e502bdee",
    "arguments": []
}
```

#### スポンサー プランの変更に関するメールをマネージャーに送信する

移動または退出した従業員の上司に電子メールを送信できるようにします。 この電子メールは、移動または退職した従業員が 1 つ以上のエージェント ID のスポンサーであることをマネージャーに通知します。 これにより、マネージャーは、エージェント ID がスポンサーとして別の従業員を持つ必要があるかどうかを判断できます。

このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: スポンサーシップの移管に関するタスクについて、マネージャーにメールを送信する画面のスクリーンショット。]

Microsoft Graph の場合、 **スポンサー プランの変更に関するマネージャーに電子メールを送信する** タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | 退職者、異動者 |
| displayName | スポンサー プランの変更に関するメールをマネージャーに送信する |
| 説明 | エージェント ID スポンサー プランの譲渡について、スポンサーのマネージャーに通知します。 |
| taskDefinitionId | b8c4e1f9-3a7d-4b2e-9c5f-8d6a9b1c2e3f |
| 引数 | オプションの 一般的な電子メール タスク パラメーター を指定できます。含まれていない場合は、既定の動作が有効になります。 |

ワークフロー内での使用例:

```json
{
    "category": "mover",
    "continueOnError": false,
    "description": "Notify sponsor's manager about agent identity sponsorship transfer.",
    "displayName": "Send email to manager about sponsorship transfer",
    "isEnabled": true,
    "taskDefinitionId": "b8c4e1f9-3a7d-4b2e-9c5f-8d6a9b1c2e3f  ",
    "arguments": [
        {
            "name": "cc",
            "value": "ac17d108-60cd-4eb2-a4b4-084cacda33f2,7d3ee937-edcc-46b0-9e2c-f832e01231ea"
        },
        {
            "name": "customSubject",
            "value": "{{userDisplayName}} has moved"
        },
        {
            "name": "customBody",
            "value": "Hello {{managerDisplayName}}\n\nwe are reaching out to let you know {{userDisplayName}} has moved in the organization and you have taken over their agent ID sponsorships.\n\nRegards\nYour IT department"
        },
        {
            "name": "locale",
            "value": "en-us"
        }
    ]
}
```

#### スポンサーの変更に関するメールを共同スポンサーに送信する

エージェント ID のスポンサーでもあるユーザーが移動または退出したときに、エージェント ID の共同スポンサーに電子メールを送信できるようにします。 これにより、エージェント ID のスポンサーシップに対する変更が共同スポンサーに通知されます。

このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: 変更に関するメールを共同スポンサーに送信します。]

Microsoft Graph の場合、 **スポンサーの変更に関する共同スポンサーへの電子メールの送信タスクの** パラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | 退職者、異動者 |
| displayName | スポンサーの変更に関するメールを共同スポンサーに送信する |
| 説明 | エージェントのアイデンティティスポンサーシップの変更について共同スポンサーに通知します。 |
| taskDefinitionId | ad3b85cd-75b1-43e7-b4b9-0e52faba3944 |

ワークフロー内での使用例:

```json
{
    "category": "mover",
    "continueOnError": false,
    "description": "Notify co-sponsors about agent identity sponsorship changes.",
    "displayName": "Send email to co-sponsors about sponsor changes",
    "isEnabled": true,
    "taskDefinitionId": "ad3b85cd-75b1-43e7-b4b9-0e52faba3944",
    "arguments": [
        {
            "name": "cc",
            "value": "ac17d108-60cd-4eb2-a4b4-084cacda33f2,7d3ee937-edcc-46b0-9e2c-f832e01231ea"
        },
        {
            "name": "customSubject",
            "value": "{{userDisplayName}} has moved"
        },
        {
            "name": "customBody",
            "value": "Hello \n\nwe are reaching out to let you know {{userDisplayName}} has moved in the organization and will no longer have sponsorship authority over agent IDs they previously sponsored with you.\n\nRegards\nYour IT department"
        },
        {
            "name": "locale",
            "value": "en-us"
        }
    ]
}
```

#### エージェントのアイデンティティ・スポンサーシップをマネージャーに譲渡する

すべてのエージェント ID スポンサーシップをユーザーからマネージャーに転送できるようにします。 ユーザーのマネージャーを取得し、スポンサーの各エージェント ID を決定し、マネージャーをスポンサーとして追加し、スポンサーとしてユーザーを削除することで、タスクを実行します。

このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: [ワークフロー] タスクのスクリーンショット: エージェント ID スポンサープランをマネージャーに転送します。]**マネージャーへのエージェント ID スポンサーシップの転送**タスクを実行するためのMicrosoft Entraの前提条件は次のとおりです。

- ユーザーに関する設定済みのマネージャー属性。

Microsoft Graphの場合、**マネージャーへのエージェント ID スポンサーシップの転送** タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | 退職者、異動者 |
| displayName | エージェントのアイデンティティ・スポンサーシップをマネージャーに譲渡する |
| 説明 | ユーザーがスポンサーするすべてのエージェント ID をマネージャーに転送します。 |
| taskDefinitionId | b8f4c3d5-9e7a-4b1c-8f2d-6a5e8b9c7f4a |

```Example
{
    "category": "mover",
    "continueOnError": false,
    "description": "Transfer all agent identities sponsored by user to manager.",
    "displayName": "Transfer agent identity sponsorships to manager",
    "isEnabled": true,
    "taskDefinitionId": "b8f4c3d5-9e7a-4b1c-8f2d-6a5e8b9c7f4a",
    "arguments": []
}
```

#### ユーザーからすべてのライセンス割り当てを削除する

ユーザーからすべての直接ライセンス割り当てを削除できます。 グループ ベースのライセンス割り当ての場合、タスクを実行して、ライセンスの割り当てが含まれるグループからユーザーを削除します。

このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: ワークフロー タスクのスクリーンショット: ユーザーからすべてのライセンスを削除します。]

Microsoft Graph の場合、"**ユーザーからすべてのライセンス割り当てを削除する**" タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | leaver |
| displayName | Remove all licenses for user (ユーザーのすべてのライセンスを削除する) (ユーザーがカスタマイズ可能) |
| 説明 | Remove all licenses assigned to the user (ユーザーに割り当てられているすべてのライセンスを削除する) (ユーザーがカスタマイズ可能) |
| taskDefinitionId | 8fa97d28-3e52-4985-b3a9-a1126f9b8b4e |

ワークフロー内での使用例:

```json
{
            "category": "leaver",
            "continueOnError": true,
            "displayName": "Remove all licenses for user",
            "description": "Remove all licenses assigned to the user",
            "isEnabled": true,
            "taskDefinitionId": "8fa97d28-3e52-4985-b3a9-a1126f9b8b4e",
            "arguments": []
}

```

#### ユーザーの削除

ユーザー アカウントを削除できます。 同期されたオンプレミス ユーザーに対してこのタスクを実行するための前提条件については、「[ユーザー アカウントのタスク](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-on-premises#user-account-tasks)」を参照してください。 Microsoft Entra ロールの割り当てを持つユーザーはサポートされていません。また、ロール割り当て可能なグループのメンバーシップまたは所有権を持つユーザーもサポートされていません。 このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: ワークフロー タスクのスクリーンショット: ユーザー アカウントを削除します。]

Microsoft Graph の場合、"**ユーザーを削除する**" タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | leaver |
| displayName | Delete user account (ユーザー アカウントを削除する) (ユーザーがカスタマイズ可能) |
| 説明 | Microsoft Entra ID でユーザー アカウントを削除する (ユーザーによるカスタマイズ可能) |
| taskDefinitionId | 8d18588d-9ad3-4c0f-99d0-ec215f0e3dff |
| 引数 | 省略可能な *deleteOnPremisesAccount* 引数を含めることができます。 この値は、同期されたオンプレミス ユーザーに対してタスクを実行する場合は *true*、オンプレミス ユーザーに対してタスクを実行しない場合は *false* のいずれかのブール値です。 |

ワークフロー内での使用例:

```json
{
            "category": "leaver",
            "continueOnError": true,
            "displayName": "Delete user account",
            "description": "Delete user account in Azure AD",
            "isEnabled": true,
            "taskDefinitionId": "8d18588d-9ad3-4c0f-99d0-ec215f0e3dff",
            "arguments": [
                {
                    "name": "deleteOnPremisesAccount",
                    "value": "true"
                }
            ]
}

```

#### ユーザーの最終在籍日の前にマネージャーにメールを送信する

最終在籍日の前にユーザーのマネージャーにメールを送信できます。 このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: ワークフロー タスクのスクリーンショット: ユーザーの最終在籍日の前にメールを送信するタスク。]

[**ユーザーの最終在籍日の前にメールを送信する**] タスクを実行するための Microsoft Entra の前提条件:

- ユーザーに関する設定済みのマネージャー属性。
- ユーザーに関する設定済みのマネージャーのメール属性。

Microsoft Graph の場合、**Send email before user's last day** (ユーザーの最終在籍日の前にメールを送信する) タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | leaver |
| displayName | Send email before user’s last day (ユーザーの最終在籍日の前にメールを送信する) (ユーザーがカスタマイズ可能) |
| 説明 | Send offboarding email to user’s manager before the last day of work (最終在籍日の前にユーザーのマネージャーにオフボーディング メールを送信する) (ユーザーがカスタマイズ可能) |
| taskDefinitionId | 52853a3e-f4e5-4eb8-bb24-1ac09a1da935 |
| 引数 | オプションの 一般的な電子メール タスク パラメーター を指定できます。含まれていない場合は、既定の動作が有効になります。 |

ワークフロー内での使用例:

```
{
    "category": "leaver",
    "continueOnError": false,
    "description": "Send offboarding email to user’s manager before the last day of work",
    "displayName": "Send email before user’s last day",
    "isEnabled": true,
    "taskDefinitionId": "52853a3e-f4e5-4eb8-bb24-1ac09a1da935",
    "arguments": [
        {
            "name": "cc",
            "value": "068fa0c1-fa00-4f4f-8411-e968d921c3e7,e94ad2cd-d590-4b39-8e46-bb4f8e293f85"
        },
        {
            "name": "customSubject",
            "value": "Reminder that {{userDisplayName}}'s last day is coming up"
        },
        {
            "name": "customBody",
            "value": "Hello {{managerDisplayName}}\n\nthis is a reminder that {{userDisplayName}}'s last day is coming up.\n\nRegards\nYour IT department"
        },
        {
            "name": "locale",
            "value": "en-us"
        }
    ]
}
```

#### ユーザーの最終日にメールを送信する

最終在籍日にユーザーのマネージャーにメールを送信できます。 このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: ワークフロー タスク: 最終日にメールを送信するタスクのスクリーンショット。]

[**ユーザーの最終在籍日にメールを送信する**] タスクを実行するための Microsoft Entra の前提条件:

- ユーザーに関する設定済みのマネージャー属性。
- ユーザーに関する設定済みのマネージャーのメール属性。

Microsoft Graph の場合、"**ユーザーの最終在籍日にメールを送信する**" タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | leaver |
| displayName | Send email on user’s last day (ユーザーの最終在籍日にメールを送信する) (ユーザーがカスタマイズ可能) |
| 説明 | Send offboarding email to user’s manager on the last day of work (最終在籍日にユーザーのマネージャーにオフボーディング メールを送信する) (ユーザーがカスタマイズ可能) |
| taskDefinitionId | 9c0a1eaf-5bda-4392-9d9e-6e155bb57411 |
| 引数 | オプションの 一般的な電子メール タスク パラメーター を指定できます。含まれていない場合は、既定の動作が有効になります。 |

ワークフロー内での使用例:

```json
{
    "category": "leaver",
    "continueOnError": false,
    "description": "Send offboarding email to user’s manager on the last day of work",
    "displayName": "Send email on user’s last day",
    "isEnabled": true,
    "taskDefinitionId": "9c0a1eaf-5bda-4392-9d9e-6e155bb57411",
    "arguments": [
        {
            "name": "cc",
            "value": "068fa0c1-fa00-4f4f-8411-e968d921c3e7,e94ad2cd-d590-4b39-8e46-bb4f8e293f85"
        },
        {
            "name": "customSubject",
            "value": "{{userDisplayName}}'s last day"
        },
        {
            "name": "customBody",
            "value": "Hello {{managerDisplayName}}\n\nthis is a reminder that {{userDisplayName}}'s last day is today and their access will be revoked.\n\nRegards\nYour IT department"
        },
        {
            "name": "locale",
            "value": "en-us"
        }
    ]
}
```

#### ユーザーの最終在籍日の後でユーザーのマネージャーにメールを送信する

ユーザーの最終在籍日の後でユーザーのマネージャーにオフボーディング情報を含むメールを送信できます。 このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: ワークフロー タスク: [ユーザーの最終在籍日の後でユーザーのマネージャーにオフボーディング メールを送信する] のスクリーンショット。]

[**ユーザーの最終在籍日の後でユーザーのマネージャーにメールを送信する**] タスクを実行するための Microsoft Entra の前提条件:

- ユーザーに関する設定済みのマネージャー属性。
- ユーザーに関する設定済みのマネージャーのメール属性。

Microsoft Graph の場合、[**ユーザーの最終在籍日の後でユーザーのマネージャーにメールを送信する**] タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | leaver |
| displayName | ユーザーの最終在籍日の後でユーザーのマネージャーにメールを送信する |
| 説明 | Send offboarding email to user’s manager after the last day of work (最終在籍日の後でユーザーのマネージャーにオフボーディング メールを送信する) (ユーザーがカスタマイズ可能) |
| taskDefinitionId | 6f22ddd4-b3a5-47a4-a846-0d7c201a49ce |
| 引数 | オプションの 一般的な電子メール タスク パラメーター を指定できます。含まれていない場合は、既定の動作が有効になります。 |

ワークフロー内での使用例:

```json
{
    "category": "leaver",
    "continueOnError": false,
    "description": "Send offboarding email to user’s manager after the last day of work",
    "displayName": "Send email after user’s last day",
    "isEnabled": true,
    "taskDefinitionId": "6f22ddd4-b3a5-47a4-a846-0d7c201a49ce",
    "arguments": [
        {
            "name": "cc",
            "value": "ac17d108-60cd-4eb2-a4b4-084cacda33f2,7d3ee937-edcc-46b0-9e2c-f832e01231ea"
        },
        {
            "name": "customSubject",
            "value": "{{userDisplayName}}'s accounts will be deleted today"
        },
        {
            "name": "customBody",
            "value": "Hello {{managerDisplayName}}\n\nthis is a reminder that {{userDisplayName}} left the organization a while ago and today their disabled accounts will be deleted.\n\nRegards\nYour IT department"
        },
        {
            "name": "locale",
            "value": "en-us"
        }
    ]
}
```

#### ユーザーの非アクティブに関する電子メールを送信する

非アクティブなユーザーに関する情報を含む電子メールを、最後のサインインとして指定した日数後にユーザーのマネージャーに送信できるようにします。 このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。 [Image: ワークフロー タスクのスクリーンショット: 非アクティブ状態に関するメールを送信します。]

**ユーザーの非アクティブ状態に関する電子メールの送信**タスクを実行するための Microsoft Entra の前提条件は次のとおりです。

- ユーザーに関する設定済みのマネージャー属性。
- ユーザーに関する設定済みのマネージャーのメール属性。

Microsoft Graph の場合、[ **ユーザーの非アクティブに関する電子メールの送信** ] タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | leaver |
| displayName | ユーザーの非アクティブに関する電子メールを送信する |
| 説明 | ユーザーが非アクティブであることをマネージャーに通知する (ユーザーによってカスタマイズ可能) |
| taskDefinitionId | 92f74cb4-f1b6-4ec0-b766-96210f56edc2 |
| 引数 | オプションの 一般的な電子メール タスク パラメーター を指定できます。含まれていない場合は、既定の動作が有効になります。 |

ワークフロー内での使用例:

```json
{
    "category": "leaver",
    "continueOnError": false,
    "description": " Notify manager that user has been inactive",
    "displayName": "Send email about user inactivity",
    "isEnabled": true,
    "taskDefinitionId": "92f74cb4-f1b6-4ec0-b766-96210f56edc2",
    "arguments": [
        {
            "name": "cc",
            "value": "1bda0458-cb4b-473d-baf5-61125c86a6d3,7f552c25-e0f6-40b6-b4e0-36bb40ba7fb6"
        },
        {
            "name": "customSubject",
            "value": "[UserDisplayName]’s account has been inactive for [NumberofDays] days."
        },
        {
            "name": "customBody",
            "value": "We’re notifying you that a recent sign-in for [UserDisplayName]’s user account has not been detected, and the account is considered inactive. The last sign in was [LastSigninDate]. To maintain a secure environment, your organization may have already started the process to disable or delete this user account.\n\nPlease check your organization’s policies and take appropriate action if this user account is still needed.\n\nRegards\nYour IT department"
        },
        {
            "name": "locale",
            "value": "en-us"
        }
    ]
}
```

#### 応答されていないゲストの削除に関する電子メールを送信する (プレビュー)

応答していないゲストが組織から削除されるときに、指定した受信者に電子メール通知を送信できます。 このタスクは、Microsoft Entra IDでスポンサーレス ゲストを検出してクリーンアップするための自動化の一部です。 このタスクのタスク名と説明は、Microsoft Entra 管理センターでカスタマイズできます。

[Image: ワークフロー タスクのスクリーンショット: スポンサーなしゲストの削除タスクに関する電子メールを送信します。]

注

このタスクは現在プレビュー段階であり、leaver ワークフローでのみ使用できます。

**応答されていないゲストの削除 (プレビュー) タスクに関する電子メールの送信タスクを**実行するためのMicrosoft Entraの前提条件は次のとおりです。

- ゲスト ユーザー アカウントは、スポンサーなし（有効なスポンサーがない）として識別されている必要があります。

Microsoft Graphの場合、**応答していないゲストの削除 (プレビュー) タスクに関する電子メールの送信**タスクのパラメーターは次のとおりです。

| パラメーター | Definition |
| --- | --- |
| カテゴリ | leaver |
| displayName | 応答されていないゲストの削除に関する電子メールを送信する (プレビュー) |
| 説明 | 応答されていないゲストの削除について指定された受信者に通知する (ユーザーがカスタマイズ可能) |
| taskDefinitionId | a8e4c7f2-9d1b-4a3e-b5c6-8f2e7a9d4c1b |
| 引数 | オプションの 一般的な電子メール タスク パラメーター を指定できます。含まれていない場合は、既定の動作が有効になります。 受信者には、ライフサイクル ワークフロー管理者、グローバル管理者、選択したユーザー、マネージャー、またはユーザーを含めることができます。 |

ワークフロー内での使用例:

```json
{
    "category": "leaver",
    "continueOnError": false,
    "description": "Notify specified recipients about unsponsored guest removal",
    "displayName": "Send email about unsponsored guest removal (Preview)",
    "isEnabled": true,
    "taskDefinitionId": "a8e4c7f2-9d1b-4a3e-b5c6-8f2e7a9d4c1b",
    "arguments": [
        {
            "name": "cc",
            "value": "ac17d108-60cd-4eb2-a4b4-084cacda33f2"
        },
        {
            "name": "customSubject",
            "value": "Guest user {{userDisplayName}} removal notification"
        },
        {
            "name": "customBody",
            "value": "Hello,\n\nThis is a notification that guest user {{userDisplayName}} is being removed from your organization due to no valid sponsor.\n\nIf you believe this action is incorrect, please contact your IT department immediately.\n\nRegards\nYour IT department"
        },
        {
            "name": "locale",
            "value": "en-us"
        }
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/lifecycle-workflow-templates"} -->
## ライフサイクル ワークフローのテンプレートとカテゴリ - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates
- Summary: 入社、異動、退職に対応したライフサイクルワークフローのテンプレートを確認してみましょう。これには、本人確認を含むオンボーディング用テンプレート、トリガー、および既定のタスクが含まれます。

ライフサイクル ワークフローを使って、組み込みタスクとカスタム タスクの拡張機能の両方を含むワークフローを作成することで、組織のライフサイクル管理プロセスを自動化することができます。 これらのワークフローとその中のタスクは、いずれもライフサイクル管理のジョイナー (就職者) - ムーバー (異動者) - リーバー (退職者) (JML) モデルに基づくカテゴリに分類されます。 このプロセスをさらに効率化するために、ライフサイクル ワークフローにはテンプレートが用意されており、これを使って一般的なライフサイクル管理プロセスの設定、作成、構成を迅速に行うことができます。 これらのテンプレートに基づいて、変更を加えずにワークフローを作成することや、組織内のユーザーの要件に合わせてさらにカスタマイズすることができます。 この記事では、ワークフロー テンプレートの詳細な一覧、一般的なテンプレート パラメーター、特定のテンプレート向けの既定のテンプレート パラメーター、各テンプレートに対応したタスクの一覧を紹介します。 詳細なタスク定義については、[ライフサイクル ワークフローのタスクと定義](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks)に関する記事を参照してください。

### ライフサイクル ワークフローの組み込みテンプレート

ライフサイクル ワークフローには、現在、使用またはカスタマイズできる 16 個の組み込みテンプレートがあります。

[Image: 本人確認用テンプレート 2 種を含む、計 16 種類のテンプレートが表示されているワークフロー テンプレート ギャラリーのスクリーンショット。]

テンプレートの一覧は次のとおりです。

- [採用前の本人確認の開始 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#pre-hire-identity-verification-initiation-preview)
- [本人確認を使用した新入社員のオンボーディング (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#new-hire-employee-onboarding-with-identity-verification-preview)
- [雇用前の従業員をオンボードする](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#onboard-pre-hire-employee)
- [新入社員をオンボードする](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#onboard-new-hire-employee)
- [従業員のオンボーディング後](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#post-onboarding-of-an-employee)
- [リアルタイム従業員異動](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#real-time-employee-change)
- [リアルタイムの従業員の退職](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#real-time-employee-termination)
- [従業員の事前オフボード](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#pre-offboarding-of-an-employee)
- [従業員をオフボードする](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#offboard-an-employee)
- [従業員のオフボーディング後](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#post-offboarding-of-an-employee)
- [従業員グループの所属変更](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#employee-group-membership-changes)
- [従業員のジョブ プロファイルの変更](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#employee-job-profile-change)
- [オフボード前の非アクティブユーザー](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#pre-offboard-inactive-users)
- [非アクティブユーザーをオフボードする](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#offboard-inactive-users)
- [スポンサーが退任する場合にエージェントのスポンサーシップを移行する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#transition-agent-sponsorships-when-a-sponsor-leaves)
- [スポンサーがロールを変更した場合の移行エージェントのスポンサーシップ](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#transition-agent-sponsorships-when-a-sponsor-changes-roles)

テンプレートから新しいワークフローを作成する場合の詳細なガイドについては、[Microsoft Entra 管理センターでライフサイクル ワークフローを使ってユーザーを組織にオンボードする方法のチュートリアル](https://learn.microsoft.com/ja-jp/entra/id-governance/tutorial-onboard-custom-workflow-portal)を参照してください。

注

ライフサイクル ワークフローは、ルーチン プロセスを自動化することで、Microsoft Entra ID ガバナンスの[人事主導のプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/what-is-hr-driven-provisioning)を強化します。 HR プロビジョニングは、ユーザー アカウントの作成と属性の更新を管理しますが、ライフサイクル ワークフローによってタスクの追加の自動化が提供されます。

#### 採用前の本人確認の開始 (プレビュー)

**事前採用 ID 検証開始 (プレビュー)** テンプレートは、新入社員の勤務初日前に、初期の本人確認作業を完了します。 この採用前フェーズは 0 日目です。

[Image: employeeHireDate の 7 日前のトリガーと 2 つの有効なタスクを含む、事前雇用 ID 検証テンプレートの概要のスクリーンショット。]

**事前雇用 ID 検証開始 (プレビュー)** テンプレートの既定のパラメーターとタスクは次のとおりです。

| パラメーター | 説明 | カスタマイズ可能 |
| --- | --- | --- |
| **カテゴリ** | 結合器 | ❌ |
| **トリガーの種類** | 時間ベースの属性 | ✔️ |
| **トリガーの詳細** | イベントからの日数、イベントのタイミング、イベント ユーザー属性 | ✔️ |
| **イベントからの日数** | 7 | ✔️ |
| **イベントのタイミング** | 変更前 | ❌ |
| **イベントユーザー属性** | `employeeHireDate` | ❌ |
| **Scope** | ルールに基づく スクリーンショット内のマーケティング部門のルールは一例です。 | ✔️ |
| **ID 検証プロファイル** | 目的が `all` または `onboarding`に設定されたプロファイル。 | ✔️ |
| **タスク** | **本人確認用の検証プロファイルの選択 (プレビュー)** **マネージャーへの確認状態のメールを送信する (プレビュー)** | ✔️ |

**[ID 検証プロファイルの選択]** ページの [**検証済み ID プロファイル**] ドロップダウンでプロファイルを選択します。 プロファイルの構成については、「[ID 検証プロファイルの作成](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile)」を参照してください。

#### 本人確認による新入社員のオンボーディング (プレビュー)

**本人確認を伴う新入社員のオンボーディング (プレビュー)** テンプレートを使用すると、新入社員は仕事の初日に本人確認を使用してオンボーディングを行うことができます。 この新規採用フェーズは 1 日目です。

[Image: employeeHireDate のトリガーと 3 つの有効なタスクを含む、新規採用の ID 検証テンプレートの概要のスクリーンショット。]

**ID 検証 (プレビュー) テンプレートを使用した新入社員オンボーディング**の既定のパラメーターとタスクは次のとおりです。

| パラメーター | 説明 | カスタマイズ可能 |
| --- | --- | --- |
| **カテゴリ** | 結合器 | ❌ |
| **トリガーの種類** | 時間ベースの属性 | ✔️ |
| **トリガーの詳細** | イベントからの日数、イベントのタイミング、イベント ユーザー属性 | ✔️ |
| **イベントからの日数** | 0 | ❌ |
| **イベント発生タイミング** | オン | ❌ |
| **イベントユーザー属性** | `employeeHireDate` | ✔️ |
| **Scope** | ルールに基づく スクリーンショット内の「Marketing department」ルールは一例です。 | ✔️ |
| **ID 検証プロファイル** | 目的が `all` または `onboarding` に設定されたプロファイル。 | ✔️ |
| **タスク** | **ユーザー アカウントを有効にする** **検証済み ID の提示に対する検証方法を選択する (プレビュー)** **マネージャーへの確認状態のメールを送信する (プレビュー)** | ✔️ |

**[ID 確認プロファイルの選択]** ページの **[検証済み ID プロファイル]** ドロップダウンでプロファイルを選択します。 プロファイルの構成については、[「ID 検証プロファイルの作成」](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile)を参照してください。

#### 採用前の従業員を導入する

**"Onboard pre-hire employee" (雇用前の従業員をオンボードする)** テンプレートは、従業員の入社日前に完了する必要があるタスクを構成できるように設計されています。

[Image: ライフサイクル ワークフローの採用前テンプレートのスクリーンショット。]

**"Onboard pre-hire employee" (雇用前の従業員をオンボードする)** テンプレートの既定の固有パラメーターとプロパティは次のとおりです。

| パラメーター | 説明 | カスタマイズ可能 |
| --- | --- | --- |
| カテゴリ | 結合器 | ❌ |
| トリガーの種類 | 時間ベースの属性、属性の変更、グループ メンバーシップの変更 | ✔️ |
| トリガーの詳細 | トリガーの種類の選択によって異なります。  • **時間ベース**: イベントからの日数、イベントのタイミング、イベントのユーザー属性 • **属性の変更**: トリガー属性 • **グループ メンバーシップの変更**: グループに追加/グループから削除 | ✔️ |
| イベントからの日数 | -7 | ✔️ |
| イベントのタイミング | 変更前 | ❌ |
| イベント ユーザー属性 | 従業員採用日 | ❌ |
| Scope | トリガーによって異なります。 **ルールベース**: 時間ベースの属性、属性変更**グループ メンバーシップの変更**: グループ ベース。 | ✔️ |
| タスク | **TAP を生成して電子メールを送信する** | ✔️ |

**Onboard pre-hire employee (雇用前の従業員をオンボードする)** テンプレートを使ったワークフローの設定に関するチュートリアルについては、「[初出勤日前に従業員のオンボーディング タスクを Microsoft Entra 管理センターを使って自動化する](https://learn.microsoft.com/ja-jp/entra/id-governance/tutorial-onboard-custom-workflow-portal)」を参照してください。

#### Onboard new hire employee (新入社員をオンボードする)

**"Onboard new-hire employee" (新入社員をオンボードする)** テンプレートは、従業員の入社日に完了するタスクを構成できるように設計されています。

[Image: 新入社員のオンボーディング用ライフサイクル ワークフロー テンプレートのスクリーンショット。]

**"Onboard new hire employee" (新入社員をオンボードする)** テンプレートの既定の固有パラメーターは次のとおりです。

| パラメーター | 説明 | カスタマイズ可能 |
| --- | --- | --- |
| カテゴリ | 結合器 | ❌ |
| トリガーの種類 | 時間ベースの属性、属性の変更、グループ メンバーシップの変更 | ✔️ |
| トリガーの詳細 | トリガーの種類の選択によって異なります。  • **時間ベース**: イベントからの日数、イベントのタイミング、イベントのユーザー属性 • **属性の変更**: トリガー属性 • **グループ メンバーシップの変更**: グループに追加/グループから削除 | ✔️ |
| イベントからの日数 | 0 | ❌ |
| イベントのタイミング | オン | ❌ |
| イベント ユーザー属性 | EmployeeHireDate、createdDateTime | ✔️ |
| Scope | トリガーによって異なります。 **ルールベース**: 時間ベースの属性、属性変更**グループ メンバーシップの変更**: グループ ベース。 | ✔️ |
| タスク | **グループへのユーザーの追加**、 **ユーザー アカウントの有効化**、 **ウェルカム メールの送信** | ✔️ |

#### 従業員のオンボーディング完了後

**従業員のオンボーディング後の**テンプレートは、従業員の開始日または作成日の後に完了するタスクを構成するように設計されています。

[Image: ライフサイクル ワークフローの新入社員のポストオンボーディング テンプレートのスクリーンショット。]

**"Post-Onboarding of an employee" (従業員のオンボーディング後)** テンプレートの既定の固有パラメーターは次のとおりです。

| パラメーター | 説明 | カスタマイズ可能 |
| --- | --- | --- |
| カテゴリ | 結合器 | ❌ |
| トリガーの種類 | 時間ベースの属性、属性の変更、グループ メンバーシップの変更 | ✔️ |
| トリガーの詳細 | トリガーの種類の選択によって異なります。  • **時間ベース**: イベントからの日数、イベントのタイミング、イベントのユーザー属性 • **属性の変更**: トリガー属性 • **グループ メンバーシップの変更**: グループに追加/グループから削除 | ✔️ |
| イベントからの日数 | 7 | ✔️ |
| イベントのタイミング | クリック後 | ❌ |
| イベント ユーザー属性 | EmployeeHireDate、createdDateTime | ✔️ |
| Scope | トリガーによって異なります。 **ルール ベース**: 時間ベースの属性、属性の変更。**グループメンバーシップの変更**：グループベース。 | ✔️ |
| タスク | **ユーザーをグループに追加する**、 **選択したチームにユーザーを追加する** | ✔️ |

#### リアルタイムの従業員の変更

**"Real-time employee change" (リアルタイムの従業員の変更)** テンプレートは、従業員が役割を変更したときにすぐに完了するタスクを構成できるように設計されています。

[Image: ライフサイクル ワークフローのリアルタイム従業員変更テンプレートのスクリーンショット。]

**リアルタイムの従業員の退職**テンプレート既定の固有パラメータは次のとおりです。

| パラメーター | 説明 | カスタマイズ可能 |
| --- | --- | --- |
| カテゴリ | ムーバー | ❌ |
| トリガーの種類 | オンデマンド | ❌ |
| タスク | **カスタム タスク拡張機能を実行**、**ユーザーのすべてのアクセス パッケージの割り当てを削除** (既定では 15 日後に削除がスケジュールされます) | ✔️ |

注

このテンプレートはオンデマンドで実行されるように設計されているので、実行条件は存在しません。

#### リアルタイムの従業員解雇

**"Real-time employee termination" (リアルタイムの従業員の退職)** テンプレートは、従業員が退職したときにすぐに完了するタスクを構成できるように設計されています。

[Image: ライフサイクル ワークフローのリアルタイム従業員の解雇テンプレートのスクリーンショット。]

**"Real-time employee termination" (リアルタイムの従業員の退職)** テンプレートの既定の固有パラメーターは次のとおりです。

| パラメーター | 説明 | カスタマイズ可能 |
| --- | --- | --- |
| カテゴリ | 退職者 | ❌ |
| トリガーの種類 | オンデマンド | ❌ |
| タスク | **すべてのグループからユーザーを削除**する、**ユーザー アカウントを削除**する、**すべての Teams からユーザーを削除**する | ✔️ |

注

このテンプレートはオンデマンドで実行されるように設計されているので、実行条件は存在しません。

#### 従業員のオフボーディング前の準備

**"Pre-Offboarding of an employee" (従業員のオフボーディング前)** テンプレートは、従業員の最終勤務日前に完了するタスクを構成できるように設計されています。

[Image: 事前オフボード従業員テンプレートのスクリーンショット。]

**従業員のオフボーディング前** テンプレートの既定の固有パラメーターは次の通りです。

| パラメーター | 説明 | カスタマイズ可能 |
| --- | --- | --- |
| カテゴリ | 退職者 | ❌ |
| トリガーの種類 | 時間ベースの属性、属性の変更、グループ メンバーシップの変更 | ✔️ |
| トリガーの詳細 | トリガーの種類の選択によって異なります。  • **時間ベース**: イベントからの日数、イベントのタイミング、イベントのユーザー属性 • **属性の変更**: トリガー属性 • **グループ メンバーシップの変更**: グループに追加/グループから削除 | ✔️ |
| イベントからの日数 | 7 | ✔️ |
| イベントのタイミング | 変更前 | ❌ |
| イベント ユーザー属性 | 従業員退勤日時 | ❌ |
| Scope | トリガーによって異なります。 **ルール ベース**: 時間ベースの属性、属性の変更。**グループ メンバーシップの変更**: グループ ベース。 | ✔️ |
| タスク | **選択したグループからユーザーを削除する**、**選択した Teams からユーザーを削除する** | ✔️ |

#### Offboard an employee (従業員をオフボードする)

**"Offboard an employee" (従業員をオフボードする)** テンプレートは、従業員の最終勤務日に完了するタスクを構成できるように設計されています。

[Image: オフボード従業員テンプレートのライフサイクル ワークフローのスクリーンショット。]

**"Offboard an employee" (従業員をオフボードする)** テンプレートの既定の固有パラメーターは次のとおりです。

| パラメーター | 説明 | カスタマイズ可能 |
| --- | --- | --- |
| カテゴリ | 退職者 | ❌ |
| トリガーの種類 | 時間ベースの属性、属性の変更、グループ メンバーシップの変更 | ✔️ |
| トリガーの詳細 | トリガーの種類の選択によって異なります。  • **時間ベース**: イベントからの日数、イベントのタイミング、イベントのユーザー属性 • **属性の変更**: トリガー属性 • **グループ メンバーシップの変更**: グループに追加/グループから削除 | ✔️ |
| イベントからの日数 | 0 | ✔️ |
| イベントのタイミング | オン | ❌ |
| イベント ユーザー属性 | 従業員退勤日時 | ❌ |
| Scope | トリガーによって異なります。 **ルール ベース**: 時間ベースの属性、属性の変更。**グループ メンバーシップの変更**: グループ ベース。 | ✔️ |
| タスク | **ユーザー アカウントを無効にする**、**すべてのグループからユーザーを削除**、**すべての Teams からユーザーを削除** | ✔️ |

#### Post-Offboarding of an employee (従業員のオフボーディング後)

**従業員オフボード後のテンプレート**は、従業員の最終勤務日の後に完了するタスクを構成するように設計されています。

[Image: 最終勤務日後の従業員のオフボーディング テンプレートを示すスクリーンショット。]

**"従業員退職後の手続き"** テンプレートの既定の固有パラメーターは次のとおりです。

| パラメーター | 説明 | カスタマイズ可能 |
| --- | --- | --- |
| カテゴリ | 退職者 | ❌ |
| トリガーの種類 | 時間ベースの属性、属性の変更、グループ メンバーシップの変更 | ✔️ |
| トリガーの詳細 | トリガーの種類の選択によって異なります。  • **時間ベース**: イベントからの日数、イベントのタイミング、イベントのユーザー属性 • **属性の変更**: トリガー属性 • **グループ メンバーシップの変更**: グループに追加/グループから削除 | ✔️ |
| イベント ユーザー属性 | 従業員退勤日時 | ❌ |
| Scope | トリガーによって異なります。 **ルールベース**: 時間ベースの属性、属性変更。**グループメンバーシップの変更**：グループベース。 | ✔️ |
| タスク | **ユーザーのすべてのライセンスを削除する**、**すべての Teams からユーザーを削除する**、**ユーザー アカウントを削除する** | ✔️ |

**Post-Offboarding of an employee (従業員のオフボーディング後)** テンプレートを使ったワークフローの設定に関するチュートリアルについては、「[従業員の在籍最終日の後のオフボーディング タスクを Microsoft Entra 管理センターで自動化する](https://learn.microsoft.com/ja-jp/entra/id-governance/tutorial-scheduled-leaver-portal)」を参照してください。

#### Employee group membership changes (従業員グループ メンバーシップの変更)

**Employee group membership changes (従業員グループ メンバーシップの変更)** テンプレートは、従業員のグループ メンバーシップに変更があるときに実行するタスクを構成するために設計されています。

[Image: Employee グループ メンバーシップ変更テンプレートのスクリーンショット。]

**Employee group membership changes (従業員グループ メンバーシップの変更)** テンプレートの既定の固有パラメーターは次のとおりです。

| パラメーター | 説明 | カスタマイズ可能 |
| --- | --- | --- |
| カテゴリ | 移動者 | ❌ |
| トリガーの種類 | 属性の変更、グループ メンバーシップの変更 | ✔️ |
| トリガーの詳細 | トリガーの種類の選択によって異なります。  • **属性の変更**: トリガー属性 • **グループ メンバーシップの変更**: グループに追加/グループから削除 | ✔️ |
| Scope | トリガーによって異なります。 **ルール ベース**: 属性の変更。**グループ メンバーシップの変更**: グループ ベース。 | ✔️ |
| タスク | **ユーザーのすべてのアクセス パッケージの割り当てを削除する** (既定で 15 日にスケジュールされた削除)、 **選択した Teams からユーザーを削除**する、 **メールを送信してユーザーの移動をマネージャーに通知する** | ✔️ |

#### Employee job profile change (従業員ジョブ プロファイルの変更)

**Employee job profile change (従業員ジョブ プロファイルの変更)** テンプレートは、従業員の役職に変更があるときに実行するタスクを構成するために設計されています。

[Image: 従業員のジョブ プロファイル変更テンプレートのスクリーンショット。]

**Employee job profile change (従業員ジョブ プロファイルの変更)** テンプレートの既定の固有パラメーターは次のとおりです。

| パラメーター | 説明 | カスタマイズ可能 |
| --- | --- | --- |
| カテゴリ | 移動者 | ❌ |
| トリガーの種類 | 属性の変更、グループ メンバーシップの変更 | ✔️ |
| トリガーの詳細 | トリガーの種類の選択によって異なります。  • **属性の変更**: トリガー属性 • **グループ メンバーシップの変更**: グループに追加/グループから削除 | ✔️ |
| Scope | トリガーによって異なります。 **ルール ベース**: 属性の変更。**グループ メンバーシップの変更**: グループ ベース。 | ✔️ |
| タスク | **メールを送信して、ユーザーの移動をマネージャーに通知する**、**ユーザーのすべてのアクセス パッケージの割り当てを削除**する (既定では 15 日にスケジュールされた削除)、**選択したグループからユーザーを削除**する、**選択した Teams からユーザーを削除**する、**ユーザー アクセス パッケージの割り当てを要求**する | ✔️ |

**従業員プロファイル変更**テンプレートを使用するワークフローの設定に関するチュートリアルについては、「[Microsoft Entra 管理センターを使用してジョブを変更するときに従業員の移動タスクを自動化](https://learn.microsoft.com/ja-jp/entra/id-governance/tutorial-mover-custom-workflow-portal)する」を参照してください。

#### オフボード前の非アクティブユーザー

**オフボード前の非アクティブなユーザー テンプレートは、非アクティブなユーザー**をオフボードする前に完了する必要があるタスクを構成するように設計されています。

[Image: オフボード前の非アクティブなユーザー テンプレートのスクリーンショット。]

**オフボード前非アクティブユーザー** テンプレートの既定の特定のパラメーターは次のとおりです。

| パラメーター | 説明 | カスタマイズ可能 |
| --- | --- | --- |
| カテゴリ | 退職者 | ❌ |
| トリガーの種類 | サインイン非アクティブ、属性の変更、グループ メンバーシップの変更 | ✔️ |
| トリガーの詳細 | トリガーの種類の選択によって異なります。  • **サインイン非アクティビティ**: 非アクティビティの日数 • **属性の変更**: トリガー属性 • **グループ メンバーシップの変更**: グループに追加/グループから削除 | ✔️ |
| 非アクティブな日数 | 90 | ✔️ |
| イベントのタイミング | 変更前 | ❌ |
| イベント ユーザー属性 | 最後に正常にサインインした日時 | ❌ |
| Scope | トリガーによって異なります。 **ルールベース**: 時間ベースの属性、属性の変更**グループ メンバーシップの変更**: グループ ベース。 | ✔️ |
| タスク | **[ユーザー アカウントを無効にする]**、**[非アクティブな通知メールを送信する]** | ✔️ |

#### 非アクティブユーザーをオフボードする

**非アクティブユーザーのオフボーディング** テンプレートは、非アクティブなユーザーに対して完了する必要があるタスクを構成するように設計されています。

[Image: オフボードの非アクティブなユーザー テンプレートのスクリーンショット。]

**Offboard 非アクティブユーザー** テンプレートの既定の特定のパラメーターは次のとおりです。

| パラメーター | 説明 | カスタマイズ可能 |
| --- | --- | --- |
| カテゴリ | 退職者 | ❌ |
| トリガーの種類 | サインイン非アクティブ、属性の変更、グループ メンバーシップの変更 | ✔️ |
| トリガーの詳細 | トリガーの種類の選択によって異なります。  • **サインイン非アクティブ**: 非アクティブな日数  • **属性の変更**: トリガー属性 • **グループ メンバーシップの変更**: グループに追加/グループから削除 | ✔️ |
| イベントからの日数 | 120 | ✔️ |
| イベントのタイミング | クリック後 | ❌ |
| イベント ユーザー属性 | 最後に正常にサインインした日時 | ❌ |
| Scope | トリガーによって異なります。 **ルール ベース**: 時間ベースの属性、属性の変更**グループ メンバーシップの種類の変更**: グループ ベース。 | ✔️ |
| タスク | **ユーザーアカウントを無効にする**、**非アクティブ状態の通知メールを送信する** | ✔️ |

#### スポンサーが退出した場合の移行エージェントのスポンサー シップ

**スポンサーが退職したときの移行エージェントのスポンサーシップ** テンプレートは、スポンサーが組織を離れたときにエージェント のスポンサーシップを移行するタスクを構成するように設計されています。 このテンプレートは、Microsoft Agent 365 ライセンスを持つテナントで使用できます。 詳細については、「[Microsoft Agent 365 のドキュメント](https://aka.ms/entraagent365)を参照してください。

**スポンサーが離脱する際の代理スポンサーシップの移行テンプレートの**既定の特定パラメーターは次のとおりです。

| パラメーター | 説明 | カスタマイズ可能 |
| --- | --- | --- |
| カテゴリ | 退職者 | ❌ |
| トリガーの種類 | 時間ベースの属性、属性の変更、グループ メンバーシップの変更 | ✔️ |
| トリガーの詳細 | トリガーの種類の選択によって異なります。  • **時間ベース**: イベントからの日数、イベントのタイミング、イベントのユーザー属性 • **属性の変更**: トリガー属性 • **グループ メンバーシップの変更**: グループに追加/グループから削除 | ✔️ |
| イベントからの日数 | 0 | ✔️ |
| イベントのタイミング | オン | ❌ |
| イベント ユーザー属性 | 従業員退勤日時 | ❌ |
| Scope | トリガーによって異なります。 **ルール ベース**: 時間ベースの属性、属性の変更。**グループ メンバーシップの変更**: グループ ベース。 | ✔️ |
| タスク | **[スポンサーシップの変更に関するメールをマネージャーに送信する]**、**[スポンサーの変更に関する共同スポンサーにメールを送信する]**、**[エージェントのスポンサーシップをマネージャーに譲渡する]** | ✔️ |

#### スポンサーがロールを変更した場合の移行エージェントのスポンサーシップ

**スポンサーが役割を変更した際のスポンサーエージェント移行**テンプレートは、組織内でスポンサーが役割を変更する際にエージェントスポンサーシップを移行するためのタスクを設定するように設計されています。 このテンプレートは、Microsoft Agent 365 ライセンスを持つテナントで使用できます。 詳細については、「[Microsoft Agent 365 のドキュメント](https://aka.ms/entraagent365)を参照してください。

スポンサーがロール テンプレートを **変更する場合の、Transition エージェント スポンサープランの** 既定の特定のパラメーターは次のとおりです。

| パラメーター | 説明 | カスタマイズ可能 |
| --- | --- | --- |
| カテゴリ | ムーバー | ❌ |
| トリガーの種類 | 属性の変更、グループ メンバーシップの変更 | ✔️ |
| トリガーの詳細 | トリガーの種類の選択によって異なります。  • **属性の変更**: トリガー属性 • **グループ メンバーシップの変更**: グループに追加/グループから削除 | ✔️ |
| Scope | トリガーによって異なります。 **ルールベース**: 属性の変更**グループ メンバーシップの変更**: グループ ベース。 | ✔️ |
| タスク | **[スポンサーシップの変更に関するメールをマネージャーに送信する]**、**[スポンサーの変更に関する共同スポンサーにメールを送信する]**、**[エージェントのスポンサーシップをマネージャーに譲渡する]** | ✔️ |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/lifecycle-workflow-versioning"} -->
## ワークフローのバージョン管理 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-versioning
- Summary: ライフサイクル ワークフローのバージョン管理と履歴について説明する記事

ライフサイクル ワークフローを使用して作成されたワークフローは、組織内のユーザーのライフサイクルを監査するという観点から、組織の要件を満たすために必要に応じて更新できます。 ワークフローの更新を管理するために、ライフサイクル ワークフローではワークフローのバージョン管理の概念が導入されています。 ワークフロー バージョンは、実行条件またはそのタスクを更新することによってトリガーされる、既存のワークフローの新しいバージョンです。 ワークフローのバージョンでは、既存のワークフローのアクションやスコープを変更できます。 ワークフローの更新プロセス中にワークフローのバージョン管理がどのように処理されるかを理解すると、ワークフロータスクと条件がワークフローによって処理されるユーザーに常に関連するようにワークフローを戦略的に設定できます。

### バージョン管理の利点

ライフサイクル ワークフローを使用したバージョン管理では、ユース ケースごとに新しいワークフローを作成する代わりに多くの利点があります。 これらの利点は、次の方法で、トラブルシューティングと記録保持の両方の機能のレポート プロセスを改善する機能に表示されます。

- **長期的なリテンション期間** - バージョン管理を使用すると、監査ログのみを使用する場合よりも、ワークフロー情報の保持期間を長くすることができます。 監査ログには過去 30 日間の情報のみが格納されますが、バージョン管理ではワークフローの詳細を作成から追跡できます。
- **追跡可能性** - ワークフローのどの特定のバージョンがユーザーを処理したかを追跡できます。

### ワークフローのプロパティとバージョン

ワークフローの更新によって新しいバージョンの作成がトリガーされる可能性がある一方で、必ずしもそうであるわけではありません。 ワークフローの新しいバージョンを作成せずに変更できる、基本プロパティと呼ばれるワークフローのパラメーターがあります。 これらのパラメーターの一覧は次のとおりです。

- displayName
- 説明
- 有効化されている
- IsSchedulingEnabled
- タスク名
- タスクの説明

これらの対応するパラメーターは、Microsoft Entra 管理センターの更新するワークフローの **[プロパティ** ] セクションにあります。 [Image: 更新された基本プロパティ LCW のスクリーンショット]

Microsoft Entra 管理センターと Microsoft Graph 経由の API の両方を使用してこれらのプロパティを更新する手順ガイドについては、「 [ワークフロー プロパティの管理](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-workflow-properties)」を参照してください。

新しいバージョンの作成をトリガーするプロパティは次のとおりです。

- タスク
- 実行条件

これらのワークフローの新しいバージョンは、Microsoft Entra 管理センターで更新を行うとすぐに行われますが、Microsoft Graph で API を使用してワークフローの新しいバージョンを作成するには、createNewVersion メソッドを実行する必要があります。 タスクまたは実行条件を更新するためのステップ バイ ステップ ガイドについては、「 [ワークフロー バージョンの管理](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-workflow-tasks)」を参照してください。

注

ワークフローがオンデマンドの場合、実行条件に関連付けられている構成情報は存在しません。

### ワークフロー バージョン履歴に含まれる詳細

ワークフローの基本プロパティの変更とは異なり、新しく作成されたワークフロー バージョンは以前のバージョンとは大きく異なる場合があります。 タスクは追加または削除でき、ワークフローの実行者は異なる場合があります。 バージョン間のワークフローに発生する可能性のある大幅な変更により、バージョンの詳細も存在し、ワークフローの現在のバージョンだけでなく、以前のイテレーションに関する詳細情報も提供されます。

Microsoft Entra 管理センターに示されているように、バージョン情報に含まれる詳細:

[Image: ワークフローのバージョン管理情報のスクリーンショット。]

詳細な **バージョン情報** は次のとおりです。

| パラメータ | 説明 |
| --- | --- |
| バージョン番号 | 情報の対象となるワークフローのバージョンを示す整数。 新しいワークフロー バージョンが追加されるたびに、順次増加します。 |
| 最終更新日 | ワークフローが最後に更新された時刻。 以前のバージョンのワークフローでは、最後に変更された日付は常に次のバージョンが作成された時刻になります。 |
| 最終更新元 | このワークフロー バージョンを最後に変更したユーザー。 |
| 作成日 | ワークフロー バージョンが作成された日時。 |
| 作成者 | この特定のバージョンのワークフローを作成したユーザー。 |
| 名前 | このバージョンのワークフローの名前。 |
| 説明 | このバージョンのワークフローの説明。 |
| カテゴリ | ワークフローのカテゴリ。 |
| 実行条件 | このバージョンでワークフローを実行するユーザーとタイミングを定義します。 |
| タスク | このワークフロー バージョンに存在するタスク。 API を使用して表示する場合は、タスクの引数も表示できます。 特定のタスク定義については、「[ライフサイクル ワークフローのタスクと定義](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks)」を参照してください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/lifecycle-workflows-deployment"} -->
## ライフサイクル ワークフローのデプロイを計画する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflows-deployment
- Summary: ライフサイクル ワークフローのデプロイを成功させるための計画ガイド。

[ライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/what-are-lifecycle-workflows)は、自動化を増やすことにより、組織が Microsoft Entra ユーザーを管理するのに役立ちます。 ライフサイクル ワークフローを使うと、次のことができます。

- タスクを簡素化および自動化する他のワークフローにより、人事主導のプロビジョニング プロセスを**拡張**します。
- ワークフロー プロセスを**一元化**して、ワークフローのすべての作成と管理を 1 か所で簡単に行うことができるようにします。
- ワークフローの履歴と監査ログを使って、最小限の労力でワークフローのシナリオの**トラブルシューティング**を行います。
- 大規模なユーザー ライフサイクルを**管理**します。 組織が成長しても、ユーザー のライフサイクルの管理に必要な他のリソースは少なく済みます。
- 自動化されたライフサイクル ワークフローを使用して、過去に行われた手動タスクを**減らす**か削除します。
- ロジック アプリを**適用**して、既存のロジック アプリを使用して、より複雑なシナリオに合わせてワークフローを拡張します。

ライフサイクル ワークフローは [Microsoft Entra ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-overview) の機能です。 他に、[エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)、[アクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview)、[Privileged Identity Management (PIM)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure)、[使用条件](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/terms-of-use)などの機能があります。 これらの機能によって、次の疑問を解決できます。

- どのユーザーがどのリソースへのアクセス権を持つ必要があるか。
- それらのユーザーはそのアクセス権によって何を実行するか。
- アクセスを管理するための効果的な組織的管理は存在しているか。
- 監査者は管理が機能していることを確認できるか。
- ユーザーは、入社初日の準備ができているか、またはタイムリーにアクセス権が削除されているか。

ライフサイクル ワークフローのデプロイを計画することは、組織内のユーザーに対する望ましいガバナンス戦略を確実に実現するために不可欠です。

デプロイ計画について詳しくは、「[Microsoft Entra のデプロイ計画](https://learn.microsoft.com/ja-jp/entra/architecture/deployment-plans)」をご覧ください。

### ライセンス要件

この機能を使用するには、Microsoft Entra ID ガバナンス または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。

#### ライフサイクル ワークフローのデプロイ プロジェクトを計画する

組織のニーズを考慮して、環境にライフサイクル ワークフローをデプロイするための戦略を決定します。

#### 適切な関係者を関わらせる

テクノロジ プロジェクトが失敗した場合、その原因は通常、影響、結果、および責任に対する想定の不一致です。 これらの落とし穴を回避するには、[適切な関係者が担当していることを確認](https://learn.microsoft.com/ja-jp/entra/architecture/deployment-plans)し、またそのプロジェクトの役割が明確になっていることを確認します。

ライフサイクル ワークフローの場合は、組織内の次のチームの代表者を含めることが考えられます。

- **IT 管理**は、IT インフラストラクチャ、クラウドへの投資、サービスとしてのソフトウェア (SaaS) アプリを管理します。 このチームは次のことを行います。

    - Microsoft 365 や Microsoft Entra ID など、インフラストラクチャとアプリのライフサイクル ワークフローを確認します。
    - ユーザーに対してライフサイクル ワークフローをスケジュールして実行します。
    - GRAPH または拡張性を使って、プログラムによるライフサイクル ワークフローが管理およびレビューされるようにします。
- **セキュリティ所有者**は、プランが組織のセキュリティ要件を満たすことを確認します。 このチームは次のことを行います。

    - ライフサイクル ワークフローが組織のセキュリティ ポリシーを満たしていることを確認する
- **コンプライアンス マネージャー**は、組織が内部ポリシーに従い、規制を遵守していることを確認します。 このチームは次のことを行います。

    - 新しいライフサイクル ワークフローのレビューを要求またはスケジュールします。
    - コンプライアンスのための文書と記録の保存など、ライフサイクル ワークフローのレビューに関するプロセスと手順を評価します。
    - 最も重要なリソースについて、過去のレビューの結果をレビューします。
- **人事担当者** - 人事シナリオにおける属性のマッピングと割り当てを支援します。 このチームは次のことを行います。

    - employeeHireDate と employeeLeaveDateTime の設定に使われる属性の決定を手伝います。
    - ソース属性が設定され、値を持っていることを確認します
    - employeeHireDate と employeeLeaveDateTime にマップできる代替属性を特定して提案します
- **開発チーム**は、組織のアプリケーションを構築および管理します。 このチームは次のことを行います。

    - GRAPH を使ってカスタム ワークフローを開発します
    - 拡張性を使って、ライフサイクル ワークフローと Logic Apps を統合します。

#### 連絡を計画する

コミュニケーションは、新しいビジネス プロセスの成功に必要不可欠です。 エクスペリエンスがいつ、どのように変わるのかについて、ユーザーに事前に連絡します。 問題が発生した場合にサポートを受ける方法を伝えます。

#### アカウンタビリティの変更の連絡

ライフサイクル ワークフローは、手動プロセスの責任のビジネス所有者への移行をサポートします。 各チームの責任の明確なプロセスと理解を確立します。 IT 部門からこれらのプロセスを切り離すことで、正確さと自動化が向上します。 このシフトによって、リソース所有者の説明責任と責務の文化が変わります。 この変更を事前に伝えて、リソース所有者がトレーニングを受けられるよう、また、分析情報を用いて適切な決定を行えるようにします。

### ライフサイクル ワークフローの概要

このセクションでは、デプロイを計画する前に知っておく必要があるライフサイクル ワークフローの概念について説明します。

### ライフサイクル ワークフローをデプロイするための前提条件

ライフサイクル ワークフローを展開する前に配置する必要がある組織とテクノロジに関する重要な情報を次に示します。 ライフサイクル ワークフローのデプロイを試みる前に、各項目に対して "はい" と答えられることを確認します。

| 項目 | 説明 | ドキュメント |
| --- | --- | --- |
| インバウンドのプロビジョニング | Workday や SuccessFactors からの HR インバウンド、MIM など、Microsoft Entra で従業員のユーザー アカウントを作成するためのプロセスがあります。 または、Active Directory でユーザー アカウントを作成するプロセスがあり、それらのアカウントが Microsoft Entra ID に対してプロビジョニングされます。 | [Workday から Active Directory](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-inbound-tutorial)[Workday から Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-inbound-tutorial)[SuccessFactors から Active Directory](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-inbound-provisioning-tutorial)[SuccessFactors から Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-inbound-provisioning-cloud-only-tutorial)[Microsoft Entra Connect](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/whatis-azure-ad-connect-v2)[Microsoft Entra Connect クラウド同期](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/what-is-cloud-sync)[API 駆動型インバウンド プロビジョニング (パブリック プレビュー)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/inbound-provisioning-api-configure-app) |
| 属性の同期 | Microsoft Entra ID のアカウントに、employeeHireDate と employeeLeaveDateTime 属性が設定されています。 これらの値は、アカウントが HR システムから作成されるとき、または Microsoft Entra Connect やクラウド同期を使って AD から同期されるときに、設定される場合があります。部署などのスコープを決定するために使われ、データが設定される、またはデータを設定できる、追加の属性があります。 | [ライフサイクル ワークフローの属性を同期する方法](https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-lifecycle-workflow-sync-attributes) |

### ワークフローの各部分について

ライフサイクル ワークフローのデプロイの計画を始める前に、ワークフローの各部分とライフサイクル ワークフローに関する用語について、理解しておく必要があります。

ドキュメント「[ライフサイクル ワークフローについて](https://learn.microsoft.com/ja-jp/entra/id-governance/understanding-lifecycle-workflows)」では、ポータルを使ってワークフローの各部分が説明されています。 ドキュメント「[ライフサイクル ワークフローの開発者向け API リファレンス](https://learn.microsoft.com/ja-jp/graph/api/resources/identitygovernance-workflow)」では、Graph の例を使ってワークフローの各部分が説明されています。

このドキュメントを使って、デプロイする前にワークフローの各部分を理解できます。

### 制限と制約

次の表は、ライフサイクル ワークフローを作成してデプロイするときに注意する必要がある情報です。

| 項目 | 説明 |
| --- | --- |
| ワークフロー | テナントあたり 100 ワークフローの制限 |
| カスタム タスクの数 | ワークフローあたり 25 個に制限 |
| offsetInDays の値の範囲 | -180 日から 180 日の間 |
| ワークフローの実行スケジュール | 既定は 3 時間ごと - 1 から 24 時間の範囲で実行するように設定できます |
| カスタム タスク拡張機能 | 100 個に制限 |
| オンデマンド ユーザーの制限 | 最大 10 ユーザーに対してオンデマンド ワークフローを実行できます |
| 拡張性コールバック タイムアウトの制限 | 最小 3 分 - 最大 5 時間 |

次の追加情報に注意する必要があります。

- リアルタイムの**退職者**と**異動者**のシナリオでスケジュールを有効にすることはできません。 これは仕様です。

### ライフサイクル ワークフロー作成チェックリスト

次の表は、ワークフローを設計および計画するときに使用できる手順の簡単なチェックリストです。

| 手順 | 説明 |
| --- | --- |
| シナリオを決定する | ワークフローで対処するシナリオを決定します |
| 実行条件を決定する | ワークフローを実行するユーザーとタイミングを決定します |
| タスクを確認する | タスクを確認し、追加タスクをワークフローに追加します |
| ワークフローを作成する | 計画して設計した後、ワークフローを作成します。 |
| パイロットを計画する | ワークフローのパイロット、実行、テストを計画します。 |

### シナリオを決定する

ポータルでライフサイクル ワークフローを作成前に、デプロイするシナリオを決定する必要があります。 現在、使用可能なシナリオの一覧については、次の表をご覧ください。 これらはポータルで使用できるテンプレートに基づいており、それぞれに関連付けられているタスクの一覧が示されています。

| シナリオ | 定義済みタスク |
| --- | --- |
| 雇用前の従業員をオンボードする | TAP を生成してメールを送信する |
| 新入社員を受け入れる | ユーザー アカウントを有効にするウェルカム メールを送信するユーザーをグループに追加する |
| 従業員のリアルタイム退職 | ユーザーをすべてのグループから削除するユーザーをすべての Teams から削除するユーザー アカウントを削除する |
| 従業員のオフボーディング準備 | ユーザーを選択したグループから削除するユーザーを選択した Teams から削除する |
| Offboard an employee (従業員をオフボードする) | ユーザー アカウントを無効にするユーザーをすべてのグループから削除するユーザーをすべての Teams から削除する |
| Post-Offboarding of an employee (従業員のオフボーディング後) | ユーザーのすべてのライセンスを削除するユーザーをすべての Teams から削除するユーザー アカウントを削除する |
| リアルタイムの従業員の変更 | カスタム タスク拡張機能を実行する |
| Employee group membership changes (従業員グループ メンバーシップの変更) | ユーザーのアクセス パッケージ割り当ての削除 選択した Teams からユーザーを削除する マネージャーにユーザーの移動を通知するメールを送信する |
| Employee job profile change (従業員ジョブ プロファイルの変更) | マネージャーにユーザーの移動を通知するメールを送信する 選択したグループからユーザーを削除する 選択した Teams からユーザーを削除する ユーザー アクセス パッケージの割り当てを要求する |

[Employee group membership changes (従業員グループ メンバーシップの変更)](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#employee-group-membership-changes)

- [Employee job profile change (従業員ジョブ プロファイルの変更)](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates#employee-job-profile-change)

組み込みテンプレートについて詳しくは、「[ライフサイクル ワークフロー テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates)」をご覧ください。

### 実行条件を決定する

シナリオを決定したので、シナリオを適用する組織内のユーザーを確認する必要があります。

実行条件は、ワークフローが実行される**ユーザーとトリガー**のスコープを定義するワークフローの一部です。

スコープは、ワークフローの実行対象を決定します。 これは、条件に基づいてユーザーをフィルター処理するルールによって定義されます。 たとえば、ルール `"rule": "(department eq 'sales')"` は、営業部門のメンバーであるユーザーに対してのみタスクを実行します。

トリガーは、ワークフローが実行されるタイミングを決定します。 これは、オンデマンド (即時) に設定するか、スケジュールに従って実行することができます。 ポータルであらかじめ定義されているテンプレートのほとんどは、トリガー条件が満たされた場合スケジュールに従って実行されます。

#### 属性情報

ワークフローのスコープのルール セクションでは属性が使われます。 次の条件を追加して、タスクを適用する**ユーザー**をさらに絞り込むことができます。

- および
- かつ次の値ではない
- または
- それとも

また、多数のユーザー属性から選ぶこともできます。

[Image: ライフサイクル ワークフロー ルールのスクリーンショット]

ただし、実行条件で使う属性を選ぶ前に、属性にデータが設定されていること、または必要なデータの設定を開始できることを確認する必要があります。

これらの属性のすべてが既定で設定されるわけではないため、HR インバンド クラウド専用プロビジョニング、Microsoft Entra Connect、またはクラウド同期を使うときに、HR 管理者または IT 管理者に確認する必要があります。

#### 時間情報

次に示すのは、ワークフローの設計時に注意する必要があるタイム ゾーンに関する重要な情報です。

- Workday と SAP SF は、常に協定世界時 (UTC) で時刻を送信します。
- 1 つのタイム ゾーンにいる場合は、時間部分を自分に合ったものにハードコーディングすることをお勧めします。 たとえば、新規採用シナリオの場合は午前 5 時、在職最終日シナリオの場合は午後 10 時にします。
- 一時的なアクセス パス (TAP) を使用している場合は、最大有効期間を 24 時間に設定することをお勧めします。 このようにすると、異なるタイムゾーンにいる可能性のある従業員に送信された後で TAP の有効期限が切れないようにすることができます。 詳しくは、「[パスワードレスの認証方法を登録するように Microsoft Entra ID で一時アクセス パスを構成する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass#enable-the-temporary-access-pass-policy)」をご覧ください。

詳しくは、「[ライフサイクル ワークフローの属性を同期する方法](https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-lifecycle-workflow-sync-attributes)」をご覧ください。

### タスクを確認する

これで、シナリオと、いつ誰が決定したかを決定したので、定義済みのタスクで十分か、または追加のタスクが必要なのかを検討する必要があります。 次の表は、現在ポータルで利用できる定義済みのタスクの一覧です。 次の表を使って、タスクをさらに追加する必要があるかどうかを判断してください。

| タスク | 説明 | 関連するシナリオ |
| --- | --- | --- |
| ユーザーをグループに追加する | ユーザーを選択したグループに追加します | 就職者 - 退職者 - 異動者 |
| ユーザーを選択した Teams に追加する | ユーザーを Teams に追加します | 就職者 - 退職者 - 異動者 |
| ユーザーにライセンスを割り当てる | ユーザーにライセンスを割り当てる | 就職者、異動者 |
| ユーザー アカウントを削除する | Microsoft Entra ID でユーザー アカウントを削除する | 退職者 |
| ユーザー アカウントを無効にする | ディレクトリでユーザー アカウントを無効にします | 就職者 - 退職者 |
| ユーザー アカウントを有効にする | ディレクトリでユーザー アカウントを有効にします | 就職者 - 退職者 |
| TAP を生成してメールを送信する | 一時アクセス パスを生成し、ユーザーのマネージャーにメールで送信します | 就職者 |
| ユーザーのすべてのライセンスを削除する | ユーザーに割り当てられているすべてのライセンスを削除します | 退職者 |
| ユーザーをすべてのグループから削除する | すべての Microsoft Entra グループのメンバーシップからユーザーを削除する | 退職者 |
| すべての Teams からユーザーを削除する | すべての Teams メンバーシップからユーザーを削除します | 退職者 |
| 選択したグループからユーザーを削除する | 選択した Microsoft Entra グループのメンバーシップからユーザーを削除する | 就職者 - 退職者 - 異動者 |
| 選択した Teams からユーザーを削除する | 選択した Teams のメンバーシップからユーザーを削除します | 就職者 - 退職者 - 異動者 |
| カスタム タスク拡張機能を実行する | カスタム タスク拡張機能を実行して、外部システムにコールアウトします | 就職者 - 退職者 - 異動者 |
| ユーザーの最終日後にメールを送信する | 最終在籍日の後でユーザーのマネージャーにオフボーディング メールを送信します | 退職者 |
| ユーザーの最終日より前にメールを送信する | 最終在籍日の前にユーザーのマネージャーにオフボーディング メールを送信します | 退職者 |
| ユーザーの最終日にメールを送信する | 最終在籍日にユーザーのマネージャーにオフボーディング メールを送信します | 退職者 |
| ウェルカム メールを送信する | 新規採用者にウェルカム メールを送信します | 就職者 |
| オンボード リマインダーのメールを送信する | オンボード リマインダー メールをユーザーの上司に送信する | 就職者 |
| ユーザー アクセス パッケージの割り当てを要求する | 選択したアクセス パッケージへのユーザー割り当てを要求する | 就職者、異動者 |
| ユーザーのアクセス パッケージの割り当てを削除する | 選択したアクセス パッケージからユーザー割り当てを削除する | 退職者 - 異動者 |
| ユーザーのすべてのアクセス パッケージの割り当てを削除する | ユーザーのすべてのアクセス パッケージの割り当てを削除します。 daysUntilExpiration が設定されている場合、削除は即時ではなくスケジュールされます。 | 退職者 - 異動者 |
| 選択したライセンスの割り当てをユーザーから削除する | 選択したライセンスの割り当てをユーザーから削除します | 退職者 - 異動者 |
| ユーザーのすべての保留中のアクセス パッケージ割り当て要求をキャンセルする | ユーザーのすべての保留中のアクセス パッケージ割り当て要求をキャンセルする | 退職者 |

タスクについて詳しくは、[ライフサイクル ワークフローのタスク](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks)に関する記事をご覧ください。

#### グループとチームのタスク

グループまたはチームのタスクを使用している場合は、ワークフローで 1 つまたは複数のグループを指定する必要があります。 次のスクリーンショットで、タスクの黄色の三角形は情報が不足していることを示します。

[Image: 新規採用者の入社プロセスのスクリーンショット。]

タスクを選択すると、グループを追加または削除するためのナビゲーション バーが表示されます。 グループを追加するには、[x 個のグループが選択されました] リンクを選びます。

[Image: グループの追加のスクリーンショット。]

#### カスタム タスク拡張機能

ライフサイクル ワークフローを使うと、就職者、異動者、または退職者のシナリオに基づいてトリガーできるワークフローを作成できます。 ライフサイクル ワークフローには、ユーザーのライフサイクル全体にわたって一般的なシナリオを自動化する組み込みタスクがいくつか用意されていますが、これらの組み込みタスクではいつかは限界に達する可能性があります。 拡張性機能を使うと、カスタム タスク拡張機能の概念を利用して、ライフサイクル ワークフローの一部として外部システムを呼び出すことができます。

カスタム タスク拡張機能とライフサイクル ワークフローとの対話方法に関するシナリオとして、次の 3 つの方法のいずれかが考えられます。

- **ファイア アンド フォーゲット シナリオ** - ロジック アプリを開始したら、ロジック アプリからの想定される応答を待たずに、直ちに次のタスクの実行を続けます。
- **ロジック アプリからの応答を待機するシーケンシャル タスク実行** - ロジック アプリを開始すると、シーケンシャル タスク実行はロジック アプリからの応答を待機します。
- **サード パーティ システムの応答を待機するシーケンシャル タスク実行** - ロジック アプリを開始すると、シーケンシャル タスク実行は、ロジック アプリをトリガーして正常に実行されたかどうかをカスタム タスク拡張機能に通知するサード パーティ システムからの応答を待機します。
- カスタム拡張機能について詳しくは、[ライフサイクル ワークフローの拡張性](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-extensibility)に関する記事をご覧ください

### ワークフローを作成する

ワークフローを設計して計画したので、ポータルでそれを作成できます。 ワークフローの作成について詳しくは、「[ライフサイクル ワークフローを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/create-lifecycle-workflow)」をご覧ください。

### パイロットを計画する

お客様には、最初は小規模なユーザー グループまたは 1 人のテスト ユーザーでライフサイクル ワークフローのパイロットを行うことをお勧めします。 試行を通じて、必要に応じてプロセスやコミュニケーションを調整することができます。 これは、セキュリティとコンプライアンスの要件を満たすためのユーザーとレビュー担当者の能力を高めるのに役立ちます。

パイロットでは次のようにすることをお勧めします。

- ユーザーの小さなサブセットに結果が適用されるライフサイクル ワークフローから始めます。
- 監査ログを監視し、すべてのイベントが適切に監査されていることを確認します。

詳しくは、「[パイロットのベスト プラクティス](https://learn.microsoft.com/ja-jp/entra/architecture/deployment-plans)」をご覧ください。

##### ワークフローをテストして実行する

ワークフローを作成したら、ワークフローを[オンデマンド](https://learn.microsoft.com/ja-jp/entra/id-governance/on-demand-workflow)で実行してテストする必要があります。

オンデマンド機能を使うと、ライフサイクル ワークフローが意図したとおりに動作しているかどうかをテストして評価できます。

テストが完了したら、ライフサイクル ワークフローを修正するか、さらに広範な配布を準備することができます。

#### 監査ログ

監査ログからさらに情報を取得することもできます。 これらのログには、ポータルの Microsoft Entra ID の [監視] でアクセスできます。 詳しくは、[Microsoft Entra IDでの監査ログ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-audit-logs)に関する記事と「[ライフサイクル ワークフローの履歴](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-history)」をご覧ください。

##### ライフサイクル ワークフローの計画の例

| 段階 | 説明 |
| --- | --- |
| シナリオを決定する | 新しいマネージャーにメールを送信する採用前ワークフロー。 |
| 実行条件を決定する | 営業部門の新入社員に対して、employeeHireDate の 2 日前に、ワークフローが実行されます。 |
| タスクを確認する。 | ワークフローでは定義済みのタスクを使います。 追加するその他のタスクはありません。 |
| ポータルでワークフローを作成する | ポータルで新規採用者向けの定義済みテンプレートを使います。 |
| ワークフローを有効にしてテストする | オンデマンド機能を使って、1 人のユーザーでワークフローをテストします。 |
| テスト結果の確認 | テスト結果をレビューし、ライフサイクル ワークフローが意図したとおりに動作していることを確認します。 |
| ワークフローを幅広いユーザーにロールアウトする | 関係者とコミュニケーションを取り、それが稼働中であり、人事担当者が採用マネージャーにメールを送信する必要がなくなったことを知らせます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/manage-access-review"} -->
## アクセス権の管理にレビューを用いる - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/manage-access-review
- Summary: Microsoft Entra のアクセス レビューを使用して、グループのメンバーシップやアプリケーションへの割り当てとしてのユーザーとゲストのアクセスを管理する方法について説明します。

アクセス レビューを使うと、簡単かつ確実にユーザーまたはゲストに適切なアクセス権を付与できます。 ユーザー自身または意思決定者に対し、アクセス レビューに参加してユーザーのアクセス権を再確認 (証明) するよう求めることができます。 レビュー担当者は、Microsoft Entra ID からの提案に基づいて、各ユーザーの継続的なアクセスのニーズを評価できます。 アクセス レビューが完了したら、変更を加え、不要になったアクセス権をユーザーから削除できます。

注意

この記事では、ユーザーとアプリケーションのアクセス レビューを実施する方法について説明します。 アクセス パッケージ内の複数のリソースに対するアクセス レビューを実施する方法については、「[Microsoft Entra エンタイトルメント管理でのアクセス パッケージのアクセスのレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-review-access)」を参照してください。 Microsoft Entra ID または Azure リソース ロールへのユーザーまたはサービス プリンシパルのアクセス権を確認する場合は、「[Microsoft Entra Privileged Identity Management でアクセス レビューを開始する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review)」を参照してください。

### 前提条件

この機能を使用するには、Microsoft Entra ID ガバナンスまたは Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。

### ユーザーのアクセスレビューを作成し実施する

まず、次の役割のうち少なくとも1つに割り当てられる必要があります。

- ユーザー管理者
- アイデンティティ ガバナンス管理者
- 特権ロール管理者 (ロール割り当て可能グループのレビューのみ)
- (プレビュー) レビュー対象グループの Microsoft 365 または Microsoft Entra セキュリティ グループ所有者

次に、[ [ID ガバナンス\] ページ](https://portal.azure.com/#blade/Microsoft_AAD_ERM/DashboardBlade/) に移動して、組織のアクセス レビューの準備ができていることを確認します。

1 人または複数のユーザーをアクセス レビューのレビュー担当者として設定できます。

1. Microsoft Entra ID でメンバーがいるグループを選択します。 または、Microsoft Entra ID に接続され、1 人以上のユーザーが割り当てられているアプリケーションを選択します。
2. 各ユーザーが自分自身のアクセスを確認するか、1 人以上のユーザーがすべてのユーザーのアクセスを確認するかを決定します。
3. 前述のロールの 1 つで、[\[Identity Governance\] ページ](https://portal.azure.com/#blade/Microsoft_AAD_ERM/DashboardBlade/)に移動します。
4. アクセス レビューを作成します。 詳細については、[グループまたはアプリケーションのアクセス レビューの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)に関するページをご覧ください。
5. アクセス レビューの開始時には、レビュー担当者に入力するよう依頼してください。 既定では、それぞれが、アクセス パネルへのリンクが記載されたメールを Microsoft Entra ID から受け取り、そこで[グループまたはアプリケーションへのアクセスをレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/self-access-review)します。
6. レビュー担当者がまだ入力していない場合は、そのレビュー担当者に通知を送信するよう Microsoft Entra ID を設定できます。 既定では、終了日まであと半分になった時点で、Microsoft Entra ID はすべてのレビュー担当者に自動的に通知が送信されます。
7. レビュー担当者が入力したら、アクセス レビューを停止し、変更を適用します。 詳細については、[グループまたはアプリケーションのアクセス レビューの完了](https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review)に関するページをご覧ください。

### Microsoft Entra アクセス レビューを使ってゲスト アクセスを管理する

Microsoft Entra ID を使うと、組織の境界を越えたコラボレーションを [Microsoft Entra B2B 機能](https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b)で簡単に実現できます。 [管理者](https://learn.microsoft.com/ja-jp/entra/external-id/add-users-administrator)または[それ以外のユーザー](https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b)が他のテナントからゲスト ユーザーを招待できます。 Microsoft アカウントなどのソーシャル ID も、この機能の対象となります。

### ゲストのアクセス権レビューを作成して実行します。

ユーザーのアクセス レビューを作成するために必要なのと同じロールも、ゲストのアクセス レビューを作成する必要があります。 詳細については、「[ユーザー アクセス レビューを作成して実行する](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-access-review#create-and-perform-an-access-review-for-users)」をご覧ください。

ゲスト ユーザーのレビューに関して、Microsoft Entra ID はいくつかのシナリオに対応しています。

いずれかを確認できます。

- Microsoft Entra ID 内のグループのメンバーとして 1 人以上のゲストが存在する。
- Microsoft Entra ID に接続済みのアプリケーションに対して 1 人以上のゲスト ユーザーが割り当てられている。

Microsoft 365 グループへのゲスト ユーザー アクセスを確認する場合は、各グループのレビューを個別に作成するか、すべての Microsoft 365 グループでゲスト ユーザーの自動定期的なアクセス レビューを有効にすることができます。 次のビデオでは、ゲストユーザーの連続アクセス レビューの詳細について説明しています。

そのうえで、各ゲストに自分自身のアクセスをレビューしてもらうか、各ゲストのアクセスを 1 人以上のユーザーにレビューしてもらうかを決めてください。

これらの各シナリオについて以降の各セクションで説明します。

#### ゲストに自身のグループ メンバーシップをレビューするよう依頼する

アクセス レビューを使用すると、グループに招待されて追加されていたユーザーが今もアクセス権を必要としていることを確かめることができます。 ゲストに自身のグループ メンバーシップをレビューしてもらうのは簡単です。

1. グループのアクセス レビューを作成するには、ゲスト ユーザーのメンバーだけをレビュー対象とし、メンバーに自身でレビューしてもらうよう選択します。 詳細については、[グループまたはアプリケーションのアクセス レビューの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)に関するページをご覧ください。
2. 各ゲストに自身のメンバーシップをレビューするよう依頼します。 既定では、招待状を受け取った各ゲストには、アクセス レビューへのリンクが記載されたメールが Microsoft Entra ID から届きます。 Microsoft Entra ID のゲスト向けの手順については、[グループまたはアプリケーションに対するアクセスのレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/self-access-review)に関するページを参照してください。
3. レビュー担当者が入力したら、アクセス レビューを停止し、変更を適用します。 詳細については、[グループまたはアプリケーションのアクセス レビューの完了](https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review)に関するページをご覧ください。
4. アクセス権の継続が不要であると自分で判断したユーザーに加え、回答が得られなかったユーザーも削除した方がよいでしょう。
5. グループがアクセス管理に使用されていない場合も、招待状が届かなかったことが理由でレビューの対象外となったユーザーを削除した方がよいでしょう。 招待状が届かなかった場合は、招待されたユーザーのメール アドレスに誤りがあった可能性があります。 グループが配布リストとして使用されている場合、ゲストユーザーが連絡先オブジェクトであるため、参加するために選ばれなかった可能性があります。

#### スポンサーにゲストのグループメンバーシップをレビューするよう依頼する

ゲストのグループ メンバーシップが引き続き必要であるかどうかをレビューするよう責任者 (グループの所有者など) に依頼することができます。

1. グループのアクセス レビューを作成するには、ゲスト ユーザー メンバーだけをレビュー対象として選択します。 そのうえで、レビュー担当者を 1 人以上指定します。 詳細については、[グループまたはアプリケーションのアクセス レビューの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)に関するページをご覧ください。
2. レビュー担当者に確認を依頼します。 既定では、それぞれが、アクセス パネルへのリンクが記載されたメールを Microsoft Entra ID から受け取り、そこで[グループまたはアプリケーションへのアクセスをレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/self-access-review)します。
3. レビュー担当者が入力したら、アクセス レビューを停止し、変更を適用します。 詳細については、[グループまたはアプリケーションのアクセス レビューの完了](https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review)に関するページをご覧ください。

注意

外部 ID がテナントにサインインするのをブロックし、30 日後にテナントから外部 ID を削除することができます。 この期間中は、現在のレビューの下にある設定、結果、レビュー担当者または監査ログを表示したり、構成したりすることはできません。 詳細については、「[Microsoft Entra アクセス レビューを使用して外部 ID を無効にして削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-external-users#disable-and-delete-external-identities-with-azure-ad-access-reviews)」を参照してください。

#### ゲストに自身のアプリケーション アクセスをレビューするよう依頼する

アクセス レビューを使用すると、特定のアプリケーションに招待されていたユーザーが今もアクセス権を必要としていることを確かめることができます。 アクセスの必要性をゲスト自身にレビューしてもらうのは簡単です。

1. アプリケーションのアクセス レビューを作成するには、ゲストだけをレビュー対象とし、ユーザーに自身のアクセス権をレビューしてもらうよう選択します。 詳細については、[グループまたはアプリケーションのアクセス レビューの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)に関するページをご覧ください。
2. 各ゲストに自身のアプリケーション アクセスをレビューするよう依頼します。 既定では、招待状を受け取った各ゲストには Microsoft Entra ID からメールが届きます。 そのメールには、組織のアクセス パネル内のアクセス レビューへのリンクが記載されています。 Microsoft Entra ID のゲスト向けの手順については、[グループまたはアプリケーションに対するアクセスのレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/self-access-review)に関するページを参照してください。
3. レビュー担当者が入力したら、アクセス レビューを停止し、変更を適用します。 詳細については、[グループまたはアプリケーションのアクセス レビューの完了](https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review)に関するページをご覧ください。
4. 継続的なアクセスの必要性を自分で拒否したユーザーに加えて、特に最近招待されなかった場合は、応答しなかったゲスト ユーザーまたは参加を選択していないゲスト ユーザーを削除することもできます。 招待状を受け取っていないようであれば、そのようなユーザーにアプリケーションへのアクセス権はありません。

#### スポンサーにアプリケーションへのゲストのアクセスを確認してもらうように依頼する

アプリケーションの所有者などのスポンサーに、アプリケーションへの継続的なアクセスに対するゲストのニーズを確認するように依頼できます。

1. アプリケーションのアクセス レビューを作成するには、ゲストだけをレビュー対象として選択します。 そのうえで、レビュー担当者としてユーザーを 1 人以上指定します。 詳細については、[グループまたはアプリケーションのアクセス レビューの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)に関するページをご覧ください。
2. レビュー担当者に確認を依頼します。 既定では、それぞれが、アクセス パネルへのリンクが記載されたメールを Microsoft Entra ID から受け取り、そこで[グループまたはアプリケーションへのアクセスをレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/self-access-review)します。
3. レビュー担当者が入力したら、アクセス レビューを停止し、変更を適用します。 詳細については、[グループまたはアプリケーションのアクセス レビューの完了](https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review)に関するページをご覧ください。

#### ゲストに全般的なアクセスの必要性をレビューするよう依頼する

組織によっては、ゲストが自分のグループ メンバーシップを把握していないこともあります。

1. ゲストをメンバーとするセキュリティ グループを Microsoft Entra ID に作成します (適切なグループがまだ存在しない場合)。 たとえば、手動で管理されたゲストのメンバーシップを基にグループを作成します。 または、UserType 属性の値が Guest である Contoso テナントのユーザー用に "Guests of Contoso" などの名前の動的グループを作成してもよいでしょう。 グループのメンバーであるゲスト ユーザーがグループの他のメンバーを表示できる点に注意してください。
2. そのグループのアクセス レビューを作成するには、メンバー自身をレビュー担当者として選択します。 詳細については、[グループまたはアプリケーションのアクセス レビューの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)に関するページをご覧ください。
3. 各ゲストに自身のメンバーシップをレビューするよう依頼します。 既定では、招待状を受け取った各ゲストには、組織のアクセス パネル内のアクセス レビューへのリンクが記載されたメールが Microsoft Entra ID から届きます。 Microsoft Entra ID のゲスト向けの手順については、[グループまたはアプリケーションに対するアクセスのレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review)に関するページを参照してください。
4. レビュー担当者が結果を入力したら、アクセス レビューを停止します。 詳細については、[グループまたはアプリケーションのアクセス レビューの完了](https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review)に関するページをご覧ください。
5. 拒否されたゲスト、レビューが完了していないゲスト、招待状を受け取っていないゲストについては、ゲスト アクセスを削除します。 レビューの対象として選ばれた連絡先がゲストの中に存在する場合や、ゲストが過去に招待状を受け取っていない場合は、そのアカウントは、Microsoft Entra 管理センターまたは PowerShell を使って無効にしてかまいません。 そのゲストがアクセス権をもう必要としておらず、連絡先でもない場合は、ゲスト ユーザー オブジェクトを削除するために、該当するユーザー オブジェクトを Microsoft Entra 管理センターまたは PowerShell を使ってディレクトリから削除してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/manage-delegate-workflow"} -->
## 委任されたワークフロー管理 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/manage-delegate-workflow
- Summary: この記事では、ライフサイクル ワークフローを使用してワークフローの管理を委任する方法についてユーザーに通知します。

ワークフローは、作成時に指定されていない限り、既定でライフサイクル ワークフローまたはグローバル管理者ロールを持つユーザーによって管理されます。 ワークフローが成長し、組織のメンバーのニーズを満たすように変化するにつれて、それらを管理できるユーザーを制限する必要もあります。 委任されたワークフロー管理を使用すると、 [管理単位](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/administrative-units)を使用してワークフローの管理のスコープを設定できます。 スコープが設定されている場合、特定の管理者には、特定のワークフローを管理するためのアクセス権のみが付与されます。 スコープを使用すると、Microsoft の最小限の特権アクセス ガイドラインに従って、特に必要なものにのみアクセスを許可することで、環境内のセキュリティを強化できます。

次の表は、ライフサイクル ワークフロー管理者ロールと、ライフサイクル ワークフロー機能の観点からスコープ付きワークフロー管理者ロールの違いを示しています。

| 能力 | ライフサイクル ワークフロー管理者 | ワークフロー管理者 |
| --- | --- | --- |
| [ワークフローの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-lifecycle-workflow) | イエス | いいえ |
| [ワークフローの編集](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-workflow-properties) | イエス | はい (割り当てられたワークフローのみ) |
| [カスタム タスク拡張機能](https://learn.microsoft.com/ja-jp/entra/id-governance/trigger-custom-task) | イエス | いいえ |
| [ワークフローの削除](https://learn.microsoft.com/ja-jp/entra/id-governance/delete-lifecycle-workflow#delete-a-workflow-by-using-the-microsoft-entra-admin-center) | イエス | はい (割り当てられたワークフローのみ) |
| [復元ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/delete-lifecycle-workflow#view-deleted-workflows-in-the-microsoft-entra-admin-center) | イエス | はい (割り当てられたワークフローのみ) |
| [ワークフロー履歴を表示する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-history) | イエス | はい (割り当てられたワークフローのみ) |
| [ワークフローをオンデマンドで実行する](https://learn.microsoft.com/ja-jp/entra/id-governance/on-demand-workflow) | イエス | はい (割り当てられたワークフローのみ) |
| [スコープ ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-delegate-workflow#edit-the-administrative-scopes-of-an-existing-workflow-using-the-microsoft-entra-admin-center) | イエス | いいえ |

### [前提条件]

この機能を使用するには、Microsoft Entra ID ガバナンスまたは Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、 [Microsoft Entra ID ガバナンス のライセンスの基礎を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。 また、テナント内に少なくとも 1 つの管理単位が必要です。 管理単位を作成する手順については、管理 [単位の作成を](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/admin-units-manage#create-an-administrative-unit)参照してください。

### ライフサイクル ワークフロー管理者ロールを管理単位に割り当てる

管理スコープを使用してワークフロー管理を委任するには、まずライフサイクル ワークフロー管理者ロールを管理単位に割り当てる必要があります。 これを行うには、次の手順に従います。

ヒント

次の手順では、特定のユーザーのロールを設定する手順を説明しますが、管理単位内のグループにロールを設定して、スコープ内の管理を複数のユーザーに委任できます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)としてサインインします。
2. **Entra ID**&gt;**Users** に移動します。
3. [ユーザー] ページで、管理者スコープを割り当てるユーザーを選択します。
4. ユーザーの概要ページで、[ **割り当てられたロール**] を選択します。
5. [割り当てられたロール] ページで、[ **割り当ての追加]** を選択します。
6. [割り当ての追加] ページで、次を選択します。**ロールの選択**: ライフサイクル ワークフロー管理者**スコープの種類**: 管理単位管理単位 [Image: の追加のスクリーンショット。]
7. [ **選択したスコープ** ] ウィンドウで、ワークフローのスコープを設定する管理単位を選択し、[ **次へ**] を選択します。
8. [ **設定** ] タブでは、割り当てを **有資格** または **アクティブ**として設定できます。

    注

    管理単位のユーザーに対して実行するには、割り当てをアクティブにする必要があります。
9. **保存** を選択します。

### 新しいワークフローに管理スコープを追加する

新しいワークフローに管理スコープを追加するには、次の手順を実行して、ワークフローの作成時に管理スコープを設定します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフ サイクル ワークフロー**&gt;**ワークフローの作成**に移動します。
3. [ **ワークフローの選択** ] ページで、使用するワークフロー テンプレートを選択します。
4. [ **基本** ] タブで、ワークフローの一意の表示名、説明、および管理スコープを入力し、[ **次へ**] を選択します。 [Image: 新しいワークフローの管理者スコープの設定のスクリーンショット。]
5. 実行条件、タスクの設定を完了し、ワークフローを作成します。

注

ワークフローごとに最大 5 つの管理スコープを割り当てることができます。

### Microsoft Entra 管理センターを使用して既存のワークフローの管理スコープを編集する

管理単位に対して管理者のロールが設定されている場合は、その管理単位のスコープ内で割り当てられるワークフローを編集する必要があります。 Microsoft Entra 管理センターを使用して、管理単位のスコープに含まれるワークフローのプロパティを編集するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**のワークフローを参照してください**。
3. [ワークフローの一覧] ページで、管理スコープを編集するワークフローを選択します。
4. ワークフローの概要ページで、[ **管理スコープ**] を選択します。

    ヒント

    [概要] ページで **[管理スコープ** ] カードを選択して、[管理スコープ] ページに移動することもできます。
5. [管理スコープ] ページで、[ **管理スコープの割り当て**] を選択します。
6. [管理スコープ] ウィンドウで、テナント内のすべての管理単位の一覧を表示できます。
7. ワークフローのスコープを設定する管理単位を選択します。
8. **保存** を選択します。

### ライフサイクル ワークフロー管理者ロールをプログラムで管理単位に割り当てる

API を使用してライフサイクル ワークフロー管理者を管理単位スコープに割り当てるには、次の情報が必要です。

- ライフサイクル ワークフロー管理者ロール ID: 59d46f88-662b-457b-bceb-5c3809e5908f
- スコープを割り当てるユーザーのユーザー ID
- 割り当てる管理単位の ID

この情報を使用して、次の API 呼び出しを行うことができます。

投稿 `https://graph.microsoft.com/v1.0/roleManagement/directory/roleAssignments`

```
{
    "@odata.type": "#microsoft.graph.unifiedRoleAssignment",
    "principalId": "<Object ID of user>",
    "roleDefinitionId": "59d46f88-662b-457b-bceb-5c3809e5908f",
    "directoryScopeId": "/administrativeUnits/<Object ID of administrative unit>"
}
```

### Microsoft Entra 管理センターを使用してワークフローの管理スコープを表示する

ワークフローを管理する場合は、どの管理スコープに該当するかを確認することが重要です。 これにより、特定の各ワークフローを管理できるユーザーをすばやく確認できます。 ワークフローの管理スコープを表示するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**のワークフローを参照してください**。
3. ワークフロー一覧画面で、[管理スコープ割り当て済み] 列で、ワークフローに **割り当てられているスコープ** の数を確認できます。
4. 列の番号を選択すると、そのワークフローに割り当てられているスコープの一覧が表示されます。

### Microsoft Entra 管理センターを使用してワークフローの管理スコープを削除する

管理スコープはいつでもワークフローから削除できます。 ワークフローから管理単位スコープを削除するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**のワークフローを参照してください**。
3. [ワークフロー] ページの一覧で、管理スコープを削除するワークフローを選択します。
4. ワークフローの概要ページで、[プロパティ] を選択 **します**。
5. [プロパティ] で、[ **管理スコープ**] を選択します。
6. [管理スコープ] ウィンドウでは、ワークフローのすべての管理スコープの一覧を表示できます。
7. ワークフローを削除する管理スコープを選択します。
8. **保存** を選択します。

### Microsoft Graph を使用してワークフローの管理スコープを編集する

Microsoft Graph を使用して API を使用してワークフローの管理スコープを編集するには、「 [ワークフローの更新](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-workflow-createnewversion)」を参照してください。

### Microsoft Graph を使用してワークフローの管理スコープを表示する

Microsoft Graph を使用して API 経由でワークフローの管理スコープを表示するには、「 [ワークフローの取得](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-workflow-get)」を参照してください。

### Microsoft Graph を使用してワークフローの管理スコープを削除する

Microsoft Graph を使用して API を使用してワークフローの管理スコープを削除するには、「 [ワークフローの更新](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-workflow-createnewversion)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/manage-guest-access-with-access-reviews"} -->
## アクセス レビューを使用してゲスト アクセスを管理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/manage-guest-access-with-access-reviews
- Summary: Microsoft Entra アクセス レビューを使用し、ゲスト ユーザーをグループのメンバーとして、またはアプリケーションに割り当てられたユーザーとして管理します。

アクセス レビューを利用すると、[Microsoft Entra B2B 機能](https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b)を使用して、組織の境界を越えたコラボレーションを簡単に実現できます。 [管理者](https://learn.microsoft.com/ja-jp/entra/external-id/add-users-administrator)または[それ以外のユーザー](https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b)が他のテナントからゲスト ユーザーを招待できます。 Microsoft アカウントなどのソーシャル ID も、この機能の対象となります。

ゲスト ユーザーに適切なアクセス権を確保することも簡単にできます。 ゲスト自身または意思決定者に対し、アクセス レビューに参加してゲストのアクセス権を再確認 (証明) するよう求めることができます。 レビュー担当者は、Microsoft Entra ID からの提案に基づいて、各ユーザーの継続的なアクセスのニーズを評価できます。 アクセス レビューが完了したら、変更を加え、不要になったアクセス権をゲストから削除することができます。

注

このドキュメントでは、ゲスト ユーザーのアクセス レビューについて重点的に説明します。 ゲストに限らず全ユーザーのアクセス権をレビューする必要がある場合は、[アクセス レビューでユーザー アクセスを管理する方法](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-user-access-with-access-reviews)に関するページを参照してください。 グローバル管理者などの管理者ロールのユーザーのメンバーシップを確認する場合は、[Microsoft Entra Privileged Identity Management でアクセス レビューを開始する方法](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review)に関するページを参照してください。

### 前提条件

- Microsoft Entra ID P2 または Microsoft Entra ID Governance

詳細については、「 [ライセンス要件](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview#license-requirements)」を参照してください。

### ゲストのアクセス権レビューを作成して実行します。

まず、次の役割のうち少なくとも1つに割り当てられる必要があります。

- ユーザー管理者
- (プレビュー) レビュー対象グループの Microsoft 365 または Microsoft Entra セキュリティ グループ所有者

次に、[\[Identity Governance\] ページ](https://portal.azure.com/#blade/Microsoft_AAD_ERM/DashboardBlade/)に移動し、組織がアクセス レビューを使用できる状態であることを確認します。

ゲスト ユーザーのレビューに関して、Microsoft Entra ID はいくつかのシナリオに対応しています。

いずれかを確認できます。

- Microsoft Entra ID 内のグループのメンバーとして 1 人以上のゲストが存在する。
- Microsoft Entra ID に接続済みのアプリケーションに対して 1 人以上のゲスト ユーザーが割り当てられている。

Microsoft 365 グループへのゲストユーザーのアクセスを確認する場合は、各グループに対して個別にレビューを作成するか、すべての Microsoft 365 グループのゲスト ユーザーに対する連続アクセス レビューを自動で有効にすることができます。 次のビデオでは、ゲストユーザーの連続アクセス レビューの詳細について説明しています。

そのうえで、各ゲストに自分自身のアクセスをレビューしてもらうか、各ゲストのアクセスを 1 人以上のユーザーにレビューしてもらうかを決めてください。

これらの各シナリオについて以降の各セクションで説明します。

#### ゲストに自身のグループ メンバーシップをレビューするよう依頼する

アクセス レビューを使用すると、グループに招待されて追加されていたユーザーが今もアクセス権を必要としていることを確かめることができます。 ゲストに自身のグループ メンバーシップをレビューしてもらうのは簡単です。

1. グループのアクセス レビューを作成するには、ゲスト ユーザーのメンバーだけをレビュー対象とし、メンバーに自身でレビューしてもらうよう選択します。 詳細については、[グループまたはアプリケーションのアクセス レビューの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)に関するページをご覧ください。
2. 各ゲストに自身のメンバーシップをレビューするよう依頼します。 既定では、招待状を受け取った各ゲストには、アクセス レビューへのリンクが記載されたメールが Microsoft Entra ID から届きます。 Microsoft Entra ID のゲスト向けの手順については、[グループまたはアプリケーションに対するアクセスのレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review)に関するページを参照してください。
3. レビュー担当者が入力したら、アクセス レビューを停止し、変更を適用します。 詳細については、[グループまたはアプリケーションのアクセス レビューの完了](https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review)に関するページをご覧ください。
4. アクセス権の継続が不要であると自分で判断したユーザーに加え、回答が得られなかったユーザーも削除した方がよいでしょう。 回答がないユーザーはもうメールを受け取っていないと考えられます。
5. グループがアクセス管理に使用されていない場合も、招待状が届かなかったことが理由でレビューの対象外となったユーザーを削除した方がよいでしょう。 招待状が届かなかった場合は、招待されたユーザーのメール アドレスに誤りがあった可能性があります。 グループが配布リストとして使用されている場合、ゲストユーザーが連絡先オブジェクトであるため、参加するために選ばれなかった可能性があります。

#### 承認されているユーザーにゲストのグループ メンバーシップをレビューするよう依頼する

ゲストのグループ メンバーシップが引き続き必要であるかどうかをレビューするよう、承認されているユーザー (グループの所有者など) に依頼できます。

1. グループのアクセス レビューを作成するには、ゲスト ユーザー メンバーだけをレビュー対象として選択します。 そのうえで、レビュー担当者を 1 人以上指定します。 詳細については、[グループまたはアプリケーションのアクセス レビューの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)に関するページをご覧ください。
2. レビュー担当者に確認を依頼します。 既定では、それぞれが、アクセス パネルへのリンクが記載されたメールを Microsoft Entra ID から受け取り、そこで[グループまたはアプリケーションへのアクセスをレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review)します。
3. レビュー担当者が入力したら、アクセス レビューを停止し、変更を適用します。 詳細については、[グループまたはアプリケーションのアクセス レビューの完了](https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review)に関するページをご覧ください。

#### ゲストに自身のアプリケーション アクセスをレビューするよう依頼する

アクセス レビューを使用すると、特定のアプリケーションに招待されていたユーザーが今もアクセス権を必要としていることを確かめることができます。 アクセスの必要性をゲスト自身にレビューしてもらうのは簡単です。

1. アプリケーションのアクセス レビューを作成するには、ゲストだけをレビュー対象とし、ユーザーに自身のアクセス権をレビューしてもらうよう選択します。 詳細については、[グループまたはアプリケーションのアクセス レビューの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)に関するページをご覧ください。
2. 各ゲストに自身のアプリケーション アクセスをレビューするよう依頼します。 既定では、招待状を受け取った各ゲストには Microsoft Entra ID からメールが届きます。 そのメールには、組織のアクセス パネル内のアクセス レビューへのリンクが記載されています。 Microsoft Entra ID のゲスト向けの手順については、[グループまたはアプリケーションに対するアクセスのレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review)に関するページを参照してください。
3. レビュー担当者が入力したら、アクセス レビューを停止し、変更を適用します。 詳細については、[グループまたはアプリケーションのアクセス レビューの完了](https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review)に関するページをご覧ください。
4. アクセス権の継続が不要であると自分で判断したユーザーに加え、回答が得られなかったゲスト ユーザーも削除した方がよいでしょう。 回答がないユーザーはもうメールを受け取っていないと考えられます。 参加するよう選ばれなかったゲストユーザーも、特に最近招待されていない場合、削除することをお勧めします。 招待状を受け取っていないようであれば、そのようなユーザーにアプリケーションへのアクセス権はありません。

#### 承認されているユーザーにアプリケーションへのゲスト アクセスをレビューするよう依頼する

承認されたユーザー (アプリケーションの所有者など) に、アプリケーションへの継続的なアクセスに対するゲストの必要性を確認するように依頼できます。

1. アプリケーションのアクセス レビューを作成するには、ゲストだけをレビュー対象として選択します。 そのうえで、レビュー担当者としてユーザーを 1 人以上指定します。 詳細については、[グループまたはアプリケーションのアクセス レビューの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)に関するページをご覧ください。
2. レビュー担当者に確認を依頼します。 既定では、それぞれが、アクセス パネルへのリンクが記載されたメールを Microsoft Entra ID から受け取り、そこで[グループまたはアプリケーションへのアクセスをレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review)します。
3. レビュー担当者が入力したら、アクセス レビューを停止し、変更を適用します。 詳細については、[グループまたはアプリケーションのアクセス レビューの完了](https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review)に関するページをご覧ください。

#### ゲストに全般的なアクセスの必要性をレビューするよう依頼する

組織によっては、ゲストが自分のグループ メンバーシップを把握していないこともあります。

注

以前のバージョンのポータルでは、UserType が Guest であるユーザーの管理アクセスが認められていませんでした。 ディレクトリの管理者が PowerShell を使ってゲストの UserType の値を Member に変更している場合があります。 過去にそのような変更がご利用のディレクトリで行われていた場合、前述したクエリでは、以前管理アクセス権を持っていたゲスト ユーザーが対象から漏れる場合があります。 その場合は、ゲストの UserType を変更するか、該当するゲストをグループ メンバーシップに手動で追加する必要があります。

1. ゲストをメンバーとするセキュリティ グループを Microsoft Entra ID に作成します (適切なグループがまだ存在しない場合)。 たとえば、手動で管理されたゲストのメンバーシップを基にグループを作成します。 または、UserType 属性の値が Guest である Contoso テナントのユーザー用に "Guests of Contoso" などの名前の動的グループを作成してもよいでしょう。 効率を高めるために、そのグループが主にゲストで構成されるようにしてください。メンバー ユーザーはレビューが不要なので、メンバー ユーザーを含むグループを選択しないようにしてください。 また、グループのメンバーであるゲスト ユーザーがグループの他のメンバーを表示できる点に注意してください。

注

Microsoft Entra グループのメンバーであるゲスト ユーザーは、自分のプロファイル&gt;グループを表示するときに、同じ**グループの他の**メンバーを表示できます。 この動作は、アクセス レビューとは無関係です。 組織でゲスト ユーザーが他のゲスト アカウントを表示できないようにする場合は、Microsoft Entra ID で **ゲスト ユーザーのアクセス制限を** 更新できます。 たとえば、ゲストが自分のプロファイル情報のみを表示するように制限できます。 この設定を構成するには、 **Entra ID &gt; 外部 ID &gt; 外部コラボレーション設定**に移動し、それに応じて **ゲスト ユーザーのアクセス制限を** 調整します。

1. そのグループのアクセス レビューを作成するには、メンバー自身をレビュー担当者として選択します。 詳細については、[グループまたはアプリケーションのアクセス レビューの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)に関するページをご覧ください。
2. 各ゲストに自身のメンバーシップをレビューするよう依頼します。 既定では、招待状を受け取った各ゲストには、組織のアクセス パネル内のアクセス レビューへのリンクが記載されたメールが Microsoft Entra ID から届きます。 Microsoft Entra ID のゲスト向けの手順については、[グループまたはアプリケーションに対するアクセスのレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review)に関するページを参照してください。 招待を承諾しなかったゲストは、レビュー結果に "通知されていません" と表示されます。
3. レビュー担当者が結果を入力したら、アクセス レビューを停止します。 詳細については、[グループまたはアプリケーションのアクセス レビューの完了](https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review)に関するページをご覧ください。
4. **[Select Team + Groups] (チームとグループの選択)** のアクセス レビューを構成する際に、アクセス レビューの一環としてゲスト ユーザーの Microsoft Entra B2B アカウントを自動的に削除できます。 このオプションは、**ゲスト ユーザーを有するすべての Microsoft 365 グループ**で使用できません。

[Image: アクセス レビューを作成するページを示すスクリーンショット。]

これを行うには、**[リソースへの結果の自動適用]** を選択します。これにより、リソースからユーザーが自動的に削除されます。 **レビュー担当者が応答しない場合** は 、[ **アクセスの削除**] に設定し、 **拒否されたゲスト ユーザーに適用するアクション** も **[30 日間サインインをブロックする] に設定し、テナントからユーザーを削除する**必要があります。

これにより、ゲスト ユーザー アカウントへのサインインがすぐにブロックされ、30 日後に Microsoft Entra B2B アカウントが自動的に削除されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/manage-sponsored-guests-my-access"} -->
## My Accountでスポンサードゲストを管理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/manage-sponsored-guests-my-access
- Summary: スポンサーがマイ アカウントでMicrosoft Entraゲスト ユーザーのスポンサーシップを確認、延長、終了、確立する方法について説明します。

スポンサーは、Microsoft Entraゲスト ユーザーのライフサイクルと組織リソースへの継続的なアクセスを管理するのに役立ちます。 スポンサーは通常、ゲストが組織と連携している理由と、そのアクセスがまだ必要かどうかについてよく理解しています。

マイ アカウントでは、スポンサーしているゲストを確認したり、アクティビティとアクセス情報を使用して継続的なニーズを評価したり、スポンサーシップを延長したり、スポンサーシップを終了したり、スポンサーのいない対象条件を満たすゲストをスポンサーしたりすることができます。 テナントのゲスト ライフサイクル ポリシーによって、スポンサーシップを延長する必要がある頻度、適用される通知と猶予期間、およびポリシー要件が満たされない場合にどのような強制措置が行われるかが決まります。

### 主な機能

- 現在スポンサーになっているすべてのゲストを確認します。
- 継続的なアクセスのために延長が必要なゲストに優先順位を付けます。
- ゲストの詳細、アクティビティ シグナル、スポンサーを表示します。
- お客様がスポンサーとなっているゲストのアクセスを延長します。
- ビジネス関係で必要がなくなったら、スポンサーシップを終了します。
- 対象となるスポンサー未設定のゲストを検索してスポンサーします。

### 始める前の準備

#### Requirements

- 組織は、Microsoft Entra ID ガバナンス内のライフサイクル ワークフローでゲスト ライフサイクル ポリシーを構成する必要があります。
- ゲスト スポンサーとして機能することが許可されている職場または学校アカウントでサインインしている必要があります。

#### ポリシー駆動型の動作を理解する

My Accountはスポンサー向けのエクスペリエンスです。 管理者は、ゲスト アクセスを拡張する必要がある頻度、アクティビティ要件、最小スポンサー数、通知、猶予期間、強制アクションなど、ゲスト ライフサイクル ポリシーを構成します。 マイ アカウントでこれらのゲスト ポリシー設定を変更することはできません。

スポンサープランを延長すると、そのゲストが引き続きビジネス上のアクセスを必要としているという証明が記録されます。 継続的なアクセスを保証したり、ゲストが他のすべてのライフサイクル ポリシー規則を満たしていることを確認したりすることはありません。

### スポンサー ゲストを表示する

1. [マイ アカウント](https://myaccount.microsoft.com)にサインインします。
2. 左側のナビゲーションで、**[スポンサーゲスト]** を選択します。
3. 表示名またはメール アドレスでゲストを検索するには、使用可能なビューと検索を使用します。

このページには、スポンサー対象となっているゲストが表示されます。 情報には、ゲストの名前、メール アドレス、認証状態、最終サインイン日時などが含まれます。

目的に合ったアクションを選択してください。 決定を下す前にゲストをレビューし、ゲストがまだアクセスが必要な場合はスポンサーシップを延長し、その必要性を確認できなくなった場合はスポンサーシップを終了するか、現在スポンサーがいない対象ゲストをスポンサーします。

#### ゲストを評価する

1. ゲストのその他メニューを開き、**詳細を表示** を選択します。
2. 利用可能なプロフィール情報とライフサイクル情報 (勤務地、招待日、最終サインイン日時、現在のスポンサー、最終証明日など) を確認します。
3. 割り当てられたアクセス パッケージと、それに含まれるリソースを確認します（利用可能な場合）。
4. ゲストのアクセスを延長するか、スポンサーシップを終了するかを決めてください。

### ゲストのスポンサーシップを延長する

ゲストが継続中の業務関係のために引き続きアクセス権を必要としていることを確認した場合は、このアクションを使用します。

1. **[スポンサー ゲスト]** ページで、ゲストを探します。
2. ゲストのオーバーフローメニューまたはゲストの詳細ページを開きます。
3. **スポンサー期間を延長** を選択します。
4. [マイ アカウント] に更新されたアテステーションの状態または日付が表示されていることを確認します。

**スポンサーシップを延長**が利用できない場合、ゲストがまだ延長を必要としていない、テナント ポリシーでその操作が許可されていない、またはゲストの現在の状態によって利用可能なオプションが制限されている可能性があります。 ステータス情報については、ゲストの詳細を確認します。 理由が不明な場合は、組織の Microsoft Entra 管理者または ID ガバナンス サポート チームにお問い合わせください。

### スポンサーシップを終了する

ゲストとの業務上の関係について責任を負わなくなった場合、またはそのゲストに引き続きアクセスが必要かどうかを確認できない場合は、スポンサー設定を終了してください。

1. **[スポンサー ゲスト]** ページで、ゲストを探します。
2. ゲストのオーバーフローメニューまたはゲストの詳細ページを開きます。
3. **[スポンサープランの終了]** を選択します。
4. 確認ダイアログに表示された影響を確認してから、確定してください。

スポンサープランを終了すると、お客様とのスポンサー関係のみが削除されます。 ゲストまたはそのアクセス権はすぐには削除されません。 他のスポンサーが残っている場合は、それらの関係は継続します。 この操作により、ゲストのスポンサー数が必要最小数を下回る場合、組織のゲスト ライフサイクル ポリシーが、その設定内容に応じて、アカウントの無効化または削除を開始する可能性があります。 個々のアクセス パッケージの割り当ては、該当するポリシーまたは別のガバナンス プロセスによって削除されない限り残ります。

### スポンサー未登録のゲストをスポンサー対象にする

1. **[スポンサー ゲスト]** ページで、**[ゲストをスポンサー登録]** を選択します。
2. 名前または電子メール アドレスでゲストを検索します。
3. 結果から適切なゲストを選択します。
4. **[スポンサー登録]** を選択します。
5. スポンサー付きゲスト リストにゲストが表示されることを確認します。

検索結果には、組織によって検索とスポンサー登録が許可されているゲストのみが表示されます。 ゲストが表示されない場合は、不適格であるか、既に必要なスポンサーシップを持っているか、許可された検索範囲を外れる可能性があります。

アクションが完了したら、[ **スポンサー付きゲスト** ] ページを更新し、予想される変更を確認します。

- 延長を行う場合は、証明の状態や日付を確認します。
- スポンサープランを終了したら、スポンサーとして一覧に表示されなくなったことを確認します。
- ゲストをスポンサーした後、スポンサー付きゲスト リストにゲストが表示されることを確認します。

変更が表示されない場合は、少し待ってからページをもう一度更新してから、組織のサポート チームに問い合わせてください。

### ゲスト ライフサイクル ポリシーが操作に与える影響

| スポンサーのアクションまたは状態 | 考えられるポリシーの動作 |
| --- | --- |
| **スポンサーシップの延長が完了しました** | 最終証明日が更新されます。 アクティビティやアクセス パッケージの要件など、その他のポリシー ルールは個別に評価されます。 |
| **スポンサー期間を延長する** | ポリシーは、スポンサーまたはゲストに通知し、ゲスト アカウントを無効または削除する前に構成された猶予期間を開始できます。 |
| **スポンサーシップは終了しましたが、他のスポンサーは残っています** | ご自身のスポンサー関係は削除されます。 割り当てられた他のスポンサーによるスポンサープランについては、ゲストは引き続き維持します。 |
| **ゲストのスポンサー数が必要数を下回っています** | ゲストは、最低限のスポンサー要件に準拠しなくなり、組織のポリシーに従って無効または削除される可能性があります。 |

### 推奨プラクティス

- マイ アカウントまたは組織から延長通知が届いたら、速やかにゲストの確認を行ってください。
- 最後のサインイン日時、アクセス パッケージの割り当て、ビジネス関係に関する知識を総合的に活用してください。 1 つの指標だけを頼りに判断しないようにしてください。
- 継続的なニーズを証明するのに十分なコンテキストがなくなった場合は、スポンサープランを終了します。
- 別の従業員がその関係を所有している場合は、スポンサープランの対象範囲の調整を行ってから、終了してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/manage-user-access-with-access-reviews"} -->
## アクセス レビューを使用してユーザー アクセスを管理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/manage-user-access-with-access-reviews
- Summary: Microsoft Entra のアクセス レビューを使用して、グループのメンバーシップやアプリケーションへの割り当てとしてのユーザーのアクセスを管理する方法について説明します

Microsoft Entra を使うと、簡単かつ確実にユーザーに適切なアクセス権を付与できます。 ユーザー自身または意思決定者にアクセス レビューへの参加を依頼し、ユーザーのアクセスを再認定または証明することができます。 レビュー担当者は、Microsoft Entra からの提案に基づいて、各ユーザーの継続的なアクセスのニーズを評価できます。 アクセス レビューが完了したら、変更を加え、不要になったアクセス権をユーザーから削除できます。

注意

すべての種類のユーザーのアクセス権を確認する必要はなく、ゲスト ユーザーのアクセス権のみを確認する場合は、[アクセス レビューによるゲスト ユーザー アクセスの管理](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-guest-access-with-access-reviews)に関するページをご覧ください。 グローバル管理者などの管理者ロールのユーザーのメンバーシップを確認する場合は、[Microsoft Entra Privileged Identity Management でのアクセス レビューの開始](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review)に関するページを参照してください。

### 前提条件

- Microsoft Entra ID P2 または Microsoft Entra ID Governance

詳細については、「[License requirements ライセンスの要件](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview#license-requirements)」を参照してください。

アプリケーションへのアクセスを確認する場合は、レビューを作成する前に、[アプリケーションへのユーザーアクセスのアクセス レビューを準備](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-application-preparation)して、アプリケーションが Microsoft Entra ID と確実に統合されるようにする方法に関する記事を参照してください。

### アクセス レビューの作成と実行

1 人または複数のユーザーをアクセス レビューのレビュー担当者として設定できます。

1. Microsoft Entra ID でメンバーがいるグループを選択します。 または、Microsoft Entra ID に接続され、1 人以上のユーザーが割り当てられているアプリケーションを選択します。
2. 各ユーザーに自分のアクセス権をレビューしてもらうか、1 人以上のユーザーにそのグループまたはアプリケーションのすべてのユーザーのアクセス権をレビューさせるかを決定します。
3. 少なくともユーザー管理者、または (プレビュー) レビュー対象の Microsoft 365 グループまたは Microsoft Entra セキュリティ グループの所有者として、[\[Identity Governance\] ページ](https://portal.azure.com/#blade/Microsoft_AAD_ERM/DashboardBlade/)に移動します。
4. アクセス レビューを作成します。 詳細については、[グループまたはアプリケーションのアクセス レビューの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)に関するページをご覧ください。
5. アクセス レビューの開始時には、レビュー担当者に入力するよう依頼してください。 既定では、それぞれが、アクセス パネルへのリンクが記載されたメールを Microsoft Entra ID から受け取り、そこで[グループまたはアプリケーションへのアクセスをレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review)します。
6. 校閲者が入力を行っていない場合は、Microsoft Entra ID を構成してリマインダーを送信できます。 既定では、終了日まであと半分になった時点で、Microsoft Entra ID はまだ応答していないレビュー担当者に自動的に通知が送信されます。
7. レビュー担当者が入力したら、アクセス レビューを停止し、変更を適用します。 詳細については、[グループまたはアプリケーションのアクセス レビューの完了](https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review)に関するページをご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/manage-workflow-custom-security-attribute"} -->
## カスタム セキュリティ属性を使用してワークフローを範囲設定する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/manage-workflow-custom-security-attribute
- Summary: カスタム セキュリティ属性を使用して、ライフサイクル ワークフローを使用してワークフローのスコープを構成する方法について説明します。

ライフサイクル ワークフローを使用して作成されたワークフローは、ユーザー用に構成されたカスタム セキュリティ属性を含む属性に基づいて範囲設定できます。 ユーザーの機密データを含むテナント用に構成された既存のカスタム セキュリティ属性を使用して、ワークフローを実行するユーザーのセットをさらに制御できます。 カスタム セキュリティ属性とそのユース ケースの詳細については、「[Microsoft Entra ID のカスタム セキュリティ属性とは](https://learn.microsoft.com/ja-jp/entra/fundamentals/custom-security-attributes-overview)」を参照してください。

### 前提条件

この機能を使用するには、Microsoft Entra ID Governance または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。

カスタム セキュリティ属性を使用してワークフローを範囲設定するには、テナントでカスタム セキュリティ属性が設定され、その定義が作成されている必要があります。 一連のカスタム セキュリティ属性を追加し、その定義を設定する方法については、「[Microsoft Entra ID でカスタム セキュリティ属性の定義を追加または非アクティブ化する](https://learn.microsoft.com/ja-jp/entra/fundamentals/custom-security-attributes-add)」を参照してください。 カスタム セット属性を作成し、その定義を設定したら、この属性をユーザーにも割り当てる必要があります。 カスタム セキュリティ属性をユーザーに割り当てるためのガイドについては、「[カスタム セキュリティ属性のユーザーへの割り当て](https://learn.microsoft.com/ja-jp/entra/identity/users/users-custom-security-attributes#assign-custom-security-attributes-to-a-user)」を参照してください。

注記

[属性割り当て管理者](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-workflow-custom-security-attribute#prerequisites)ロールを使って、カスタム セキュリティ属性の作成、定義、割り当ての[前提条件](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#attribute-assignment-administrator)となる手順を実行する必要があります。 ライフサイクル ワークフロー管理者ロールだけでは、カスタム セキュリティ属性を作成、更新、または割り当てることはできません。

### Microsoft Entra 管理センターを使用して、ワークフローのスコープにカスタム セキュリティ属性を追加します。

ワークフローは、カスタム セキュリティ属性をスコープとして使用して作成または編集して含めることができます。 次の手順では、既存のワークフローを編集して、カスタム セキュリティ属性をスコープとして使用する方法を説明します。 ワークフローを最初から作成し、カスタム セキュリティ属性を使用してワークフローを範囲設定する方法については、「[ライフサイクル ワークフローを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/create-lifecycle-workflow)」を参照してください。 ワークフローを編集してカスタム セキュリティ属性をそのスコープに含めるには、次の手順を実行します。

1. 少なくとも[ライフサイクル ワークフロー管理者](https://entra.microsoft.com)と[属性割り当て管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)として、[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#attribute-assignment-administrator)にサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**Workflows** に移動します。
3. [ワークフロー] ページで、カスタム セキュリティ属性をスコープの一部として使用するワークフローを選択します。
4. 特定のワークフロー ページで、**[実行条件]** を選択します。
5. [実行条件] ページで、**[スコープの詳細]** を選択します。
6. スコープの詳細ページで **[式の追加]** を選択し、ドロップダウン リストからカスタム セキュリティ属性を検索し、その値を設定します。 [Image: スコープ画面のカスタム セキュリティ属性一覧のスクリーンショット。]

    注記

    非アクティブ化されたカスタム セキュリティ属性は、この一覧には表示されません。
7. カスタム セキュリティ属性の値を設定したら、**[保存]** を選択します。

### Microsoft Graph を使用して、ワークフローのスコープにカスタム セキュリティ属性を追加します。

ワークフローのスコープにカスタム セキュリティ属性を追加すると、実行条件が更新されるため、ワークフローの新しいバージョンを作成していることになります。 Microsoft Graph を使用して API でワークフローの新しいバージョンを作成するには、「[ワークフロー: createNewVersion](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-workflow-createnewversion)」を参照してください。

### ワークフローのスコープとして使用されるカスタム セキュリティ属性を表示する

カスタム セキュリティ属性を使用してワークフローのスコープを設定すると、ワークフロー監査ログ内でこの情報を表示できます。 これらの詳細を表示するには、次の手順を実行します。

1. 少なくとも[ライフサイクル ワークフロー管理者](https://entra.microsoft.com)と[属性割り当て管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)として、[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#attribute-assignment-administrator)にサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**Workflows** に移動します。
3. ワークフロー ページで **[監査ログ]** を選択します。

    ヒント

    ワークフローのカスタム セキュリティ属性情報は、特定のワークフローのバージョン ページからも、適切なアクセス許可で表示できます。
4. 作成時にワークフローのスコープ設定にカスタム セキュリティ属性が使用されたイベントを選択するか、更新されたワークフローに追加してから、[ **変更されたプロパティ**] を選択します。
5. バージョン情報ページの **[構成]** の下に、カスタム セキュリティ属性がルールとして表示されます。 [Image: スコープとしてのカスタム セキュリティ属性のスクリーンショット。]
6. 割り当てられたロールによって、使用されているカスタム セキュリティ属性の詳細を確認できるかどうかが決まります。 [属性割り当て管理者ロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#attribute-assignment-administrator)または[属性割り当て閲覧者ロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#attribute-assignment-reader)なしでカスタムセキュリティ属性情報を表示しようとすると、情報は非表示になります。 [Image: 非表示の属性情報のスクリーンショット。]

注記

カスタム セキュリティ属性が非表示になることの詳細については、「[プロパティ一覧にカスタム セキュリティ属性が表示されない理由](https://learn.microsoft.com/ja-jp/entra/id-governance/workflows-faqs#why-cant-i-see-any-custom-security-attributes-in-the-property-list)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/manage-workflow-insights"} -->
## Workflow Insights を確認する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/manage-workflow-insights
- Summary: Microsoft Entra テナント内の Workflow Insights を確認する方法について説明します。

Workflow Insights を使うと、環境内のワークフローの実行をすばやく表示できます。 Workflow Insights を使うと、次のような情報を表示できます。

- 環境内で実行された、成功したすべてのワークフロー、処理されたユーザー、成功したタスクに関する数値の概要。
- 7 日、14 日、または 30 日のいずれかで定義した過去の期間の上位のワークフロー。
- 7 日、14 日、または 30 日のいずれかで定義した過去の期間の上位のタスク。
- 7 日、14 日、または 30 日のいずれかで定義した過去の期間のカテゴリ別ワークフロー数。

詳細については、「 [Workflow Insights](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-insights)」を参照してください。

### 前提条件

この機能を使用するには、Microsoft Entra ID Governance または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、 [Microsoft Entra ID ガバナンス のライセンスの基礎を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### Microsoft Entra 管理センターを使って Workflow Insights を確認する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**Overview** に移動します。
3. 概要ページで、[ **Workflow Insights**] を選択します。
4. [Workflow Insights] ページでは、環境全体のワークフロー情報を表示できます。
5. さらに詳しく調べる情報が見つかると、 **フィルター** オプションを選択し、情報を表示する期間を選択できます。
6. 上位のワークフローとタスクについて、期間でフィルター処理できるだけでなく、アクティビティに基づいてフィルター処理することもできます。

    [Image: ワークフロー分析情報で時間を選択するスクリーンショット。]
7. アクティビティ フィルターを使用すると、[合計処理済み]、[**成功**したワークフローのみ]、または [**失敗**したワークフローのみ] を選択して、上位の**処理**済みワークフローまたはタスクを表示できます。
8. [ **カテゴリ別のワークフロー実行** ] で、カテゴリ別にワークフローをフィルター処理できます。 フィルター処理すると、 **ワークフローの合計処理**率、 **カテゴリ別の成功した** ワークフロー、またはカテゴリ別 **の失敗したワークフローの割合を** 確認できます。

    [Image: カテゴリ分析情報別のワークフローのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/manage-workflow-on-premises"} -->
## ワークフローを使用して Active Directory Domain Services から同期されたユーザーを管理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/manage-workflow-on-premises
- Summary: ライフサイクル ワークフローを使用して Active Directory Domain Services (AD DS) から同期されたユーザーに対して実行されるユーザー アカウント関連のタスクを編集する方法についてのハウツー記事。

ライフサイクル ワークフローによって作成されたワークフローを使用して、Active Directory Domain Services (AD DS) から同期されたユーザーのライフサイクルを管理できます。 同期された AD DS のサポートにより、ワークフロー タスクを使用して、同期されたユーザーを有効化、無効化、削除することができます。 この記事では、AD DS から同期されたユーザーに対してユーザー アカウント タスクを実行できるようにする手順について説明します。

### 前提条件

この機能を使用するには、Microsoft Entra ID Governance または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。

ほとんどのライフサイクル ワークフロー タスクでは、追加構成なしで Active Directory Domain Services から同期されたユーザーを管理できますが、有効化、無効化、削除などの特定のタスクにはいくらかの追加の構成が必要です。 これらの前提条件の設定方法の詳細については、「[ユーザー アカウントのタスク](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-on-premises#user-account-tasks)」をご覧ください。

### Microsoft Entra 管理センターを使用して Active Directory Domain Services から同期されたユーザーを管理するための、ユーザー アカウント タスクを構成します。

ワークフロー内のアカウント関連タスクは、すばやく編集して、Active Directory Domain Services から同期されたユーザーに適用できます。 Microsoft Entra 管理センターを使用してタスクを編集するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**Workflows** に移動します。
3. 内部でタスクの編集を行いたいワークフローを選択します。
4. ワークフローの画面で、**[タスク]** を選びます。
5. [タスク] 画面で、Active Directory Domain Services から同期されたユーザーに対して実行する既存のタスクを選択するか、**[タスクの追加]** を選択して新しいタスクを作成します。
6. 個々のタスクの画面で、同期された Active Directory Domain Services ユーザーに対する実行に対応するチェック ボックスをオンにします。 次の図は、ユーザー アカウントの削除タスクに対して有効になっている状態を示しています。 [Image: アカウントを削除するためのオンプレミス フラグの設定のスクリーンショット。]
7. **[保存]** を選択します。

### Microsoft Graph を使用して Active Directory Domain Services から同期されたユーザーと互換性のあるユーザー アカウント タスクを編集する

Microsoft Graph を使用して API 経由で Active Directory Domain Services から同期されたユーザーと互換性のあるユーザー タスクを管理するには、「[組み込みのライフサイクル ワークフロー タスクの引数を構成する](https://learn.microsoft.com/ja-jp/graph/identitygovernance-lifecycleworkflows-task-arguments)」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/manage-workflow-properties"} -->
## ワークフローのプロパティを管理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/manage-workflow-properties
- Summary: この記事では、ライフサイクル ワークフローを使用してワークフローのプロパティを編集する方法について説明します。

ワークフローの管理は、次の 2 つの方法のいずれかで実行できます。

- ワークフローの新しいバージョンを作成せずにワークフローの基本プロパティを更新する
- 更新されたワークフローの新しいバージョンの作成

新しいワークフローを作成せずに、次の基本情報を更新できます。

- 表示名
- 説明
- [管理単位のスコープ](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-delegate-workflow)
- 有効かどうか
- ワークフロー スケジュールが有効かどうか
- タスク名
- タスクの説明

他のパラメーターを変更する場合は、ワークフロー バージョンの管理に関する記事で説明されているように、新しい [バージョンを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-workflow-tasks) 必要があります。

Microsoft Entra 管理センターを使用して実行すると、新しいバージョンが自動的に作成されます。 Microsoft Graph を使用して完了した場合は、ワークフローの新しいバージョンを手動で作成する必要があります。 詳細については、「 Microsoft Graph を使用してワークフローのプロパティを編集する」を参照してください。

### Microsoft Entra 管理センターを使用してワークフローのプロパティを編集する

Microsoft Entra 管理センターを使用してワークフローのプロパティを編集するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**ワークフローにアクセスする**。
3. 現在のすべてのワークフローの一覧が表示されます。 編集するワークフローを選択します。

    [Image: ワークフローリストのスクリーンショット。]
4. 表示名、説明、または管理単位のスコープを変更するには、[プロパティ] を選択 **します**。

    [Image: 基本プロパティ画面のスクリーンショット。]
5. 必要なプロパティを更新します。

注

表示名を他の既存のワークフローと同じにすることはできません。 独自の一意の名前を持っている必要があります。

1. **[保存]** を選択します。

### Microsoft Graph を使用してワークフローのプロパティを編集する

Microsoft Graph を使用して API を使用してワークフローを更新するには、「[ワークフローの更新](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-workflow-update)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/manage-workflow-tasks"} -->
## ワークフローのバージョンを管理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/manage-workflow-tasks
- Summary: この記事では、ライフサイクル ワークフローを使用してワークフロー バージョンを管理する方法について説明します。

ライフサイクル ワークフローで作成されたワークフローは、組織のニーズに合わせて拡張および変更できます。 ワークフローは、作成からのバージョンとして存在します。 基本情報以外に変更を加えた場合は、ワークフローの新しいバージョンを作成します。 詳細については、「 [ワークフローのプロパティを管理する」を](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-workflow-properties)参照してください。

ワークフローのタスクまたは実行条件を変更するには、そのワークフローの新しいバージョンを作成する必要があります。 ワークフロー内のタスクは、必要に応じて追加、並べ替え、削除できます。 Microsoft Entra 管理センター内でワークフローのタスクまたは実行条件を更新すると、ワークフローの新しいバージョンが自動的に作成されます。 Microsoft Graph でこれらの更新を行うには、新しいワークフロー バージョンを手動で作成する必要があります。

### Microsoft Entra 管理センターを使用してワークフローのタスクを編集する

ワークフロー内のタスクは、必要に応じて追加、編集、並べ替え、削除できます。 Microsoft Entra 管理センターを使用してワークフローのタスクを編集するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **[ID ガバナンス]**&gt;**[ライフサイクル ワークフロー]**&gt;**[ワークフロー]** に移動します。
3. タスクを編集するワークフローを選択し、画面の左側で [タスク] を選択 **します**。
4. タスクをワークフローに追加するには、[タスクの **追加** ] ボタンを選択します。

    [Image: ワークフローにタスクを追加するスクリーンショット。]
5. [有効化] ボタンと [無効] ボタンを使用して、必要に応じてタスクを **有効** または **無効にすることができます** 。
6. [並べ替え] ボタンを選択すると、ワークフローでタスクが実行される順序を **並べ替** えることができます。 [削除] ボタンを使用して、ワークフローからタスクを **削除** することもできます。

    [Image: ワークフロー内のタスクの並べ替えのスクリーンショット。]
7. 変更を行った後、[ **保存]** を選択してタスクへの変更をキャプチャします。

### Microsoft Entra 管理センターを使用してワークフローの実行条件を編集する

Microsoft Entra 管理センターを使用してワークフローの実行条件を編集するには、次の手順を実行します。

1. ライフサイクル ワークフローの左側のメニューで、[ワークフロー] を選択 **します**。
2. 画面の左側で、[ **実行条件**] を選択します。 [Image: ワークフローの実行条件の詳細のスクリーンショット。]
3. この画面には、 **トリガーの詳細**が表示されます。 トリガーの種類と属性の詳細が表示されます。 テンプレートでは、属性の詳細を編集して、ワークフローの実行時を定義できます。
4. [ **スコープの詳細** ] タブを選択します。 [Image: ワークフローの実行スコープ ページのスクリーンショット。]
5. この画面では、ワークフローを実行するユーザーのルールを定義できます。 トリガースコープの **種類** がルールベースとして設定されている場合は、ユーザープロパティの式を使用してルールを定義できます。 サポートされているユーザー プロパティの詳細については、ユーザー プロパティに [対するサポートされているクエリを](https://learn.microsoft.com/ja-jp/graph/aad-advanced-queries#user-properties)参照してください。 トリガー スコープの種類がグループベースの場合は、ワークフローのスコープであるグループを選択できます。
6. 変更を行った後、[ **保存]** を選択して、実行条件の変更をキャプチャします。

### Microsoft Entra 管理センターを使用してワークフローのバージョンを表示する

1. ライフサイクル ワークフローの左側のメニューで、[ワークフロー] を選択 **します**。
2. このページには、現在のすべてのワークフローの一覧が表示されます。 バージョンを表示するワークフローを選択します。
3. 画面の左側で、[バージョン] を選択 **します**。

    [Image: ワークフローのバージョンのスクリーンショット。]
4. このページには、ワークフロー バージョンの一覧が表示されます。

    [Image: ライフサイクル ワークフローのバージョン一覧の管理のスクリーンショット。]

### Microsoft Graph を使用して既存のワークフローの新しいバージョンを作成する

Microsoft Graph を使用して API を使用してワークフローの新しいバージョンを作成するには、「[workflow: createNewVersion](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-workflow-createnewversion)」を参照してください。

#### Microsoft Graph を使用してワークフローのバージョンを一覧表示する

Microsoft Graph を使用して API を使用してワークフローのバージョンを一覧表示するには、次を参照してください。 [バージョンの一覧表示 (ライフサイクル ワークフローの)](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-workflow-list-versions)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/microsoft-entra-id-governance-licensing-for-guest-users"} -->
## ゲスト ユーザーのMicrosoft Entra ID ガバナンス ライセンス - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/microsoft-entra-id-governance-licensing-for-guest-users
- Summary: ゲスト ユーザー Microsoft Entra IDライセンスを取得する方法について説明します。

この記事では、ゲスト アドオンのMicrosoft Entra ID ガバナンスの価格構造の概要と、テナントをAzure サブスクリプションにリンクして、正しい課金と機能へのアクセスを確保する方法について説明します。

### 月間アクティブ ユーザー (MAU) の課金モデル

Microsoft Entra ID ガバナンスでは、従業員のライセンスとは異なるゲスト ユーザーの月間アクティブ ユーザー (MAU) ライセンスを利用します。 従業員のライセンスの詳細については、[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

ゲスト課金モデルでは、ユーザーの認証場所に関係なく **、ゲストは userType of Guest** によって識別されます。 userType of **Guest** は、すべての B2B 招待メソッドの既定の userType であり、ID 管理者が設定することもできます。 毎月の請求には、その月に 1 つ以上のガバナンス アクションを持つ各ゲスト ユーザーのレコードが含まれます。 価格の詳細については、Azure価格のページを参照してください。

### 課金対象のガバナンス機能

ゲスト ユーザーは、Microsoft Entra ID ガバナンス専用の機能をアクティブに使用している場合にのみ課金されます。 Microsoft Entra P2 の機能は課金されず、P2 アクションに対してAzure サブスクリプションのリンクは必要ありません。 さらに、前の月にアクセスが自動割り当てされた場合など、ゲストが 1 か月間にアクティブなガバナンス関連のアクションを実行しない場合、その月の課金は行われません。

監査ログを調べることで、ゲスト アドオンのMicrosoft Entra ID ガバナンスに課金されるアクションを特定できます。 具体的には、課金対象の各アクションには、次のプロパティが含まれています。

- TargetId: ターゲット ユーザーのオブジェクト ID
- ターゲットユーザータイプ:ゲスト
- GovernanceLicenseFeature使用:真

次の表に、 **ゲスト ユーザー**に対して現在課金されるアクションの一覧を示します。 この一覧は、Microsoft Entra ID ガバナンスに追加される機能が増えるにつれて変更される可能性があります。

| Service | Action | 課金対象イベントと API | TargetUserType が Guest で GovernanceLicenseFeatureUsed が True の監査ログ |
| --- | --- | --- | --- |
| エンタイトルメント管理 | [他のユーザーに代わってアクセス パッケージを要求する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-behalf) | 要求の作成が成功した場合に課金されます。 ユーザーは、別のユーザーに代わってアクセス パッケージの割り当てを要求または更新します。**API**`https://graph.microsoft.com/v1.0/identityGovernance/entitlementManagement/assignmentRequests` 要求元 (マネージャー) がトークンから抽出され、ターゲット オブジェクトがアクセスを受け取っている直接従業員の ID によって決定される場合。 | ユーザーがアクセス パッケージの割り当てを要求する、アクセス パッケージの割り当てを作成するユーザーの更新要求、管理者がアクセス パッケージにユーザーを直接割り当てる |
| エンタイトルメント管理 | [Guest は、Microsoft Entra ロールの割り当てに割り当てられます](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-roles) | Microsoft Entra ロールがアクセス パッケージに含まれている場合、要求の作成が成功した場合に課金されます。**API** アクセス パッケージにMicrosoft Entraロールが含まれている場合は、`https://graph.microsoft.com/v1.0/identityGovernance/entitlementManagement/assignmentRequests`。 | ユーザーがアクセス パッケージの割り当てを要求する、アクセス パッケージの割り当てを作成するユーザーの更新要求、管理者がアクセス パッケージにユーザーを直接割り当てる |
| エンタイトルメント管理 | [スポンサー ポリシーが割り当てに適用される](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create) | スポンサーがアクセス パッケージ ポリシーに承認者として含まれている場合、要求の作成が成功した場合に課金されます。**API**`https://graph.microsoft.com/v1.0/identityGovernance/entitlementManagement/assignmentRequests` スポンサーがアクセス パッケージ ポリシーの承認者として含まれている場合。 | ユーザーがアクセス パッケージの割り当てを要求する、アクセス パッケージの割り当てを作成するユーザーの更新要求、管理者がアクセス パッケージにユーザーを直接割り当てる |
| エンタイトルメント管理 | [EM – グループの PIM](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review-pim-for-groups) | PIM グループがアクセス パッケージに含まれている場合、要求の作成が成功した場合に課金されます。**API**`https://graph.microsoft.com/v1.0/identityGovernance/entitlementManagement/assignmentRequests` アクセス パッケージに PIM グループが含まれている場合。 | ユーザーがアクセス パッケージの割り当てを要求する、アクセス パッケージの割り当てを作成するユーザーの更新要求、管理者がアクセス パッケージにユーザーを直接割り当てる |
| エンタイトルメント管理 | [ゲストが要求に検証済み ID を使用する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-verified-id-settings) | ポリシーで検証済み ID が必要な場合、要求の作成が成功した場合に課金されます。**API**`https://graph.microsoft.com/v1.0/identityGovernance/entitlementManagement/assignmentRequests` アクセス パッケージ ポリシーで検証済み ID が必要な場合。 | ユーザーがアクセス パッケージの割り当てを要求する、アクセス パッケージの割り当てを作成するユーザーの更新要求、管理者がアクセス パッケージにユーザーを直接割り当てる |
| エンタイトルメント管理 | [カスタム拡張機能で割り当てられたゲスト ポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration) | カスタム拡張機能が割り当てポリシーに含まれている場合、要求の作成が成功した場合に課金されます。**API**`https://graph.microsoft.com/v1.0/identityGovernance/entitlementManagement/assignmentRequests` カスタム拡張機能が割り当てポリシーに含まれている場合。 | ユーザーがアクセス パッケージの割り当てを要求する、アクセス パッケージの割り当てを作成するユーザーの更新要求、管理者がアクセス パッケージにユーザーを直接割り当てる |
| エンタイトルメント管理 | [ゲストに自動割り当てポリシーが付与される](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy) | 自動割り当てポリシーを使用して要求の作成が成功した場合に課金されます。 | エンタイトルメント管理では、ユーザーに対するアクセス パッケージの割り当て要求が作成されます。 |
| エンタイトルメント管理 | [任意の恒等式を直接割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#directly-assign-an-identity) | ディレクトリにまだ含まれていないユーザーにアクセス パッケージを直接割り当てるときに、要求の作成が成功した場合に課金されます。**API**`https://graph.microsoft.com/v1.0/identityGovernance/entitlementManagement/assignmentRequests` ディレクトリに存在しないユーザーに対して requestType "*AdminAdd*" を使用する場合。 | エンタイトルメント管理は外部ユーザーを招待します。 |
| エンタイトルメント管理 | [ゲストを管理対象としてマークする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-manage-lifecycle) | 管理ユーザーへの変換に関する課金。**API**`https://graph.microsoft.com/beta/identityGovernance/entitlementManagement/subjects` ここで *、"subjectLifecycle"* は "governed" に設定されます。 | アクセス パッケージのユーザー ライフサイクルを更新します。 |
| ライフサイクル ワークフロー | [ワークフローがゲストに対して実行される](https://learn.microsoft.com/ja-jp/entra/id-governance/what-are-lifecycle-workflows) | ワークフローの実行に関する課金。**API**`https://graph.microsoft.com/v1.0/identityGovernance/lifecycleWorkflows/workflows/{workflowId}/activate` | ユーザーのワークフロー実行が開始されました。 |
| ライフサイクル ワークフロー | ゲストがゲスト ライフサイクル ポリシーによって無効になっている | N/A | ライフサイクル ポリシーによって無効になっているゲスト ユーザー |
| ライフサイクル ワークフロー | ゲストがゲスト ライフサイクル ポリシーによって削除される | N/A | ライフサイクル ポリシーによって削除されたゲスト ユーザー |
| ライフサイクル ワークフロー | ゲスト ユーザーに対するスポンサー構成証明 (スポンサー プランを拡張) | POST /beta/users/{guestUserId}/microsoft.graph.identityGovernance.attest | ゲスト ユーザーの構成証明 |
| ライフサイクル ワークフロー | ユーザーが新しいゲスト ユーザーをスポンサーする | POST /beta/users/{guestUserId}/microsoft.graph.identityGovernance.addSelfAsSponsor | ゲスト ユーザーのスポンサー |
| アクセス レビュー | [アクセス レビュー – 機械学習によるアクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/review-recommendations-access-reviews#user-to-group-affiliation) | ゲスト ユーザーがレビューに含まれている場合に課金されます。 **API**`https://graph.microsoft.com/v1.0/identityGovernance/accessReviews/definitions` グループ レビューで推奨設定が有効になっている場所。 | 決定項目の概要。 |
| アクセス レビュー | [アクセス レビュー - 非アクティブなユーザー](https://learn.microsoft.com/ja-jp/entra/identity/users/clean-up-stale-guest-accounts#monitor-guest-accounts-at-scale-with-inactive-guest-insights) | ゲスト ユーザーがレビューに含まれている場合に課金されます。**API**`https://graph.microsoft.com/v1.0/identityGovernance/accessReviews/definitions` 非アクティブなゲスト レビューがグループ リソースのポリシーに含まれている場合。 | 決定項目の概要。 |
| アクセス レビュー | [アクセス レビュー – カタログ アクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/catalog-access-reviews) | ゲスト ユーザーがレビューに含まれている場合に課金されます。**API**`https://graph.microsoft.com/v1.0/identityGovernance/accessReviews/unified/definitions/` | 決定項目の概要。 |

### マルチテナント組織でのゲスト課金

ガバナンス ゲストの課金は、userType が **guest** のユーザーにのみ適用されるため、Microsoft Entra ID ガバナンスライセンスを持つメンバー ユーザーが userType が **member** の他の組織テナントに取り込まれた場合、課金メーターには課金されません。

これらのユーザーがメーターに対して発生する **ゲスト** の userType を使用して取り込まれた場合は、マルチテナント組織を設定または参加することで課金されないようにすることができます。 ゲスト ユーザーが参加している組織のテナントからの場合、ゲストは課金メーターに計上されません。 「 Microsoft 365を参照してください。

### 課金の例

#### シナリオ 1: アクセス パッケージの割り当ての自動化

**March**:

- Contoso は、アクセス パッケージを 500 人のゲスト ユーザーに割り当てる自動割り当てポリシーを作成します。
- Contoso IT は、500 人のゲスト ユーザーの別のセットに対してゲスト変換 API を実行します。
- 課金: 3 月の場合、Contoso は合計 1,000 人のゲスト ユーザーに対して課金されます。自動割り当てポリシーのユーザーは 500 人、ゲスト変換 API の場合は 500 ユーザーです。

**April**:

- 3 月にアクセス パッケージが自動的に割り当てられた 500 人のゲスト ユーザーは、割り当てを保持しますが、4 月にこれらのユーザーに対して明示的なアクションが行われなかったため、課金されません。
- さらに、Contoso IT は、100 人のゲストに対して非アクティブなアクセス レビューを実行します。
- 課金: 4 月の場合、Contoso は非アクティブなアクセス レビューに対して 100 人のユーザーに対して課金されます。

#### シナリオ 2: 非アクティブなユーザーのライフサイクル ワークフローとアクセス レビュー

**March**:

- Fabrikam は、300 人のゲスト ユーザーに対してライフサイクル ワークフローを実行します。
- また、非アクティブなユーザーに対してアクセス レビューを実行し、以前と同じゲストの 100 人に加えて、異なる 200 人のゲストセットを対象とします。
- 課金: 3 月の Fabrikam は、ライフサイクル ワークフローに対して 300 ユーザー、非アクティブなアクセス レビューに対して 200 ユーザーに対して課金されます。 ゲスト ユーザーのうち 100 人が既にライフサイクル ワークフローの料金を負担しているため、非アクティブなユーザー レビューに対する追加料金は発生しませんでした。各ゲスト ユーザーは、1 か月に 1 つ以上のガバナンス アクションに対して 1 回だけ課金されるためです。

**April**:

- 3 月に 200 人のゲスト ユーザーの 2 番目のグループから、200 人のゲスト全員が、アプリへのアクセスを許可し、4 月に繰り返し 3 月に実行されたのと同じ非アクティブなユーザー アクセス レビューを持つ自動割り当てアクセス パッケージを受け取ります。
- 課金: 4 月の場合、Fabrikam は 200 ユーザーに対して課金されます。 これらのユーザーには、4 月に非アクティブなアクセス レビューとアクセス パッケージの自動割り当ての両方がありましたが、各ゲストは月に 1 回だけ課金されます。

#### シナリオ 3: 非アクティブなユーザーとユーザーからグループへの所属に関するアクセス レビュー

**May**:

- Tailspin Toys は、200 人のユーザーに対して非アクティブなゲスト アクセス レビューを作成します。
- Tailspin は、ユーザーからグループへの所属機能が有効になっている 300 人のゲスト ユーザーの異なるセットを持つセキュリティ グループの 2 つ目のアクセス レビューを作成します。
- 課金: 5 月の場合、Tailspin は非アクティブなゲスト アクセス レビューに対して 500 ユーザーから 200 人、ユーザーからグループへの所属を持つレビューに対して 300 ユーザーに対して課金されます。

**6 月**:

- Contoso はテナントに 10,000 のゲスト アカウントを持っており、非アクティブなゲストに対してアクセス レビューを実行したいと考えています。
- Contoso は、ゲストのみを対象とし、非アクティブなユーザーのみを対象にしたアクセス レビューを作成します。 アクセス レビューは、10,000 人のゲスト ユーザーをすべてスキャンし、非アクティブと見なされる 240 人を識別します。 キャンペーンには、これらの 240 人のゲスト ユーザーのみが含まれます。
- 10,000 人のゲスト ユーザーに対して発生するガバナンス関連のイベントは他にありません。
- 課金: 6 月の場合、Contoso は 240 人のユーザーに対して課金されます。アクセス レビューを実行した非アクティブなゲストに対してのみ課金されます。

#### テナントをサブスクリプションにリンクする

適切な課金と機能へのアクセスを行うには、テナントを Azure サブスクリプションにリンクする必要があります。 テナントをサブスクリプションにリンクするには、次の手順に従います。

1. 少なくともサブスクリプション内の所有者ロールまたはサブスクリプション内のリソース グループを持つアカウントで[Microsoft Entra 管理センター](https://entra.microsoft.com/)にサインインします。
2. リンクするディレクトリを選択します。Microsoft Entra 管理センター ツール バーで、ポータル ツール バーの **Settings** アイコンを選択します。 次に、 **ポータルの設定 |[ディレクトリとサブスクリプション** ] ページで、ディレクトリ **名** の一覧で従業員テナントを見つけて、[ **切り替え**] を選択します。
3. **Entra ID**&gt;**ID Governance**&gt;**Dashboard** に移動します。
4. ガバナンス ダッシュボードで、ゲスト ガバナンス パネルを見つけて、[ **作業の開始**] を選択します。
5. [ **サブスクリプションのリンク** ] ウィンドウで、 **サブスクリプション** と **リソース グループ**を選択します。 次 **に、[オンにする**] を選択します。

これらの手順を完了すると、Azure サブスクリプションは、該当する場合、Azure Direct または Enterprise Agreement の詳細に基づいて課金されます。

### サブスクリプションが見つからない場合はどうすればよいですか?

[サブスクリプションのリンク] ウィンドウで使用できる **サブスクリプション** がない場合は、次のような理由が考えられます。

- 適切なアクセス許可がありません。 少なくともサブスクリプション内の所有者ロールまたはサブスクリプション内のリソース グループを持つAzure アカウントでサインインしてください。
- サブスクリプションは存在しますが、まだディレクトリに関連付けられません。 [既存のサブスクリプションをテナントに関連付け、テナント](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-subscriptions-associated-directory)に[リンクする手順を](https://learn.microsoft.com/ja-jp/entra/external-id/external-identities-pricing#link-your-azure-ad-tenant-to-a-subscription)繰り返すことができます。
- サブスクリプションが存在しません。 [ **サブスクリプションのリンク** ] ウィンドウで、サブスクリプションを **まだ持っていない場合は、ここで作成できるサブスクリプションを選択して、サブスクリプションを作成**できます。 新しいサブスクリプションを作成したら、新しいサブスクリプションに [リソース グループを作成](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/management/manage-resource-groups-portal) し、 [テナントにリンクするための手順を](https://learn.microsoft.com/ja-jp/entra/external-id/external-identities-pricing#link-your-azure-ad-tenant-to-a-subscription)繰り返す必要があります。

### ゲストの課金をオフにする

ガバナンス ゲストの課金をオフにするには、ガバナンス ダッシュボードに戻り、ゲスト ガバナンス パネルで **[編集]** を選択します。 [ゲスト アクセスの編集] パネルで、[無効にする] を選択して、ゲスト ユーザーの課金機能とMicrosoft Entra ID ガバナンス機能を無効にします。

### ゲスト ユーザー ライセンスに関する FAQ

**ゲストのみを管理する場合は、Microsoft Entra ID ガバナンスまたはMicrosoft Entra スイートのサブスクリプションを持っている必要がありますか?**

Yes. ゲスト ユーザーのサブスクリプションは必要ありませんが、テナントの管理者には少なくとも 1 つのMicrosoft Entra ID ガバナンスまたはMicrosoft Entra スイートライセンスが必要です。

**ゲスト ユーザーに対して、Microsoft Entra P2 に含まれるアクセス レビューとエンタイトルメント管理機能を使用しています。 この使用量に対して課金を開始しますか?**

基本的なアクセス レビューやエンタイトルメント管理機能など、Microsoft Entra P2 に含まれるガバナンス機能は、ガバナンス ゲスト アドオンには課金されません。 Microsoft Entra スイートまたはスタンドアロンのMicrosoft Entra ID ガバナンス専用のガバナンス機能のみがメーターに課金されます。 詳細については、このページの課金対象テーブルのアクションを参照してください。

**ガバナンス ゲストの課金は、最初の 50,000 人の月間アクティブ ユーザー (MAU) 内のゲスト ユーザーを含むすべてのゲスト ユーザーに適用されますか?**

はい。ガバナンスの課金には無料レベルはありません。 ガバナンス ゲストの課金は、最初の 50,000 MAU 内のゲスト ユーザーであっても、すべてのゲスト ユーザーに適用されます。

**Microsoft Entra ID ガバナンス課金のゲスト使用量を見積もったり理解したりするにはどうすればよいですか?**

EIG ゲスト使用状況監視ブックを使用して、テナント内のゲストの使用状況の傾向を把握できます。 このレポートには、請求された過去の使用状況が表示されますが、今後の使用状況は異なる場合があります。 EIG ゲスト使用状況監視ブックに関するフィードバックを提供するには、このフォームを参照 [してください](https://forms.office.com/r/N4dYnQcXTN)。

### ゲスト アドオンのMicrosoft Entra ID ガバナンスなしで使用できないゲスト ガバナンス機能

ゲスト ユーザー Microsoft Entra ID ガバナンス機能を使用するには、ゲスト アドオンのMicrosoft Entra ID ガバナンスを使用して、テナントを Azure サブスクリプションにリンクする必要があります。 ゲスト課金メーターが有効になっていない場合は、次の動作が適用されます。

注

ゲスト用Microsoft Entra ID ガバナンスアドオンの接続は、2026 年 1 月から適用されます。 この一覧は、Microsoft Entra ID ガバナンスに追加される機能が増えるにつれて変更される可能性があります。

#### アクセス レビュー

- 次のいずれかの機能が選択されている場合、ゲスト ユーザーを対象にした新しいアクセス レビューを作成することはできません。
    - 非アクティブなユーザー アクセス レビュー
    - ユーザーからグループへの所属の推奨ヘルパー

#### エンタイトルメント管理

- スコープ内のゲスト ("*ゲストを含むディレクトリ内のすべてのユーザー*" または "*ディレクトリにないユーザー*") と、このドキュメントに記載されているMicrosoft Entra ID ガバナンス機能 (スポンサー承認者、カスタム拡張機能、検証 ID など) を使用してポリシーを作成することはできません。
- 構成済みの規則に含まれる新しい自動割り当てポリシーを作成することはできません。 `userType=Guest`
- これらの機能を追加する既存のエンタイトルメント管理ポリシーを更新することはできません。
- 次の操作を実行することはできません。
    - ゲストを管理対象としてマークする
    - ゲスト ユーザーを直接割り当てる

#### ライフサイクル ワークフロー

- ワークフロー スコープにゲスト ユーザーが含まれている場合、新しいワークフローを作成することはできません。
    - 構成されたルールには、次のものが含まれます。 `userType=Guest`
- 実行条件に `userType=Guest`のスコープが含まれる既存のワークフローを更新することはできません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/my-access-approver-details"} -->
## 申請者に対する承認者詳細の表示設定 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/my-access-approver-details
- Summary: 要求者が、マイ アクセス ポータルの保留中のアクセス パッケージ要求の承認者の詳細をテナントレベルまたはパッケージ レベルで表示できるかどうかを構成する方法について説明します。

注

この機能は、2025 年 9 月から広く利用可能になります。

管理者は、要求元が [マイ アクセス](https://myaccess.microsoft.com) ポータルで保留中のアクセス パッケージ要求の承認者の詳細を表示するかどうかを制御できます。 このオプションは、アクセス パッケージ レベルまたはテナント レベル (すべてのパッケージの既定) で設定できます。 アクセス パッケージの設定は、明示的に [はい] または [いいえ] に設定されている場合にテナント設定をオーバーライドします。

### テナント レベルの設定 (既定では、すべてのアクセス パッケージに適用されます)

この設定を使用して、テナント内のすべてのアクセス パッケージの既定の動作を定義します。 この設定は **メンバーにのみ** 適用され、アクセス パッケージ レベルの設定でオーバーライドできます。

1. Microsoft Entra 管理センターで、**ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**コントロール構成** に移動します。
2. **エンド ユーザーの [マイ アクセス設定**] で、**保留中のアクセス パッケージ要求のメンバーに承認者の詳細を表示するを見つけます。**
3. 目的の動作を選択します。

    - **オン** – すべてのメンバー (ゲストを除く) には、マイ アクセスの保留中のアクセス パッケージ要求に対する承認者の名前と電子メール アドレスが表示されます。
    - **オフ** – メンバーには既定で承認者の詳細は表示されません。
4. **保存** を選択します。

注

- テナント設定は既定ですべてのアクセス パッケージに適用されますが、高度な要求設定を使用してパッケージごとにオーバーライドできます。
- 承認者の詳細をゲストと接続された組織のユーザーに表示するには、アクセス パッケージ レベルの設定を [はい] に設定します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/my-access-portal-overview"} -->
## マイ Access ポータルとは - Microsoft Entra - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/my-access-portal-overview
- Summary: マイ アクセス ポータルを使用して、アクセスの要求と確認、対象となるロールのアクティブ化、Microsoft Entraでサポートされているリソースへの接続を行う方法について説明します。

マイ アクセスは、ユーザーがMicrosoft Entra内のリソースへのアクセスを確認または要求するために使用し、管理者がこのアクセスを構成するために使用する Web ベースのポータルです。 マイ Access ポータルを使用しているユーザーに応じて、異なる一連のアクションを実行できます。

ユーザーはMy Accessポータルにアクセスして、次のステップを実行します。

- 自分でアクセスをリクエストする
- 自分自身または直属の部下のaccessを承認または拒否する
- 自分でアクセスを確認する
- ユーザーのアクセスを確認する
- 管理されているエージェントのアクセス権を管理および確認
- Microsoft Entra Privileged Identity Management (PIM) を使用して、対象となるロールの割り当てを有効化します。
- アクティブなロールと対象となるロールの割り当てを表示し、必要に応じ有資格ロールをアクティブ化し、Azure 仮想マシンおよびサポートされているAzure Arc対応 Linux サーバーに接続します。

管理者は、Microsoft Entra 管理センターを使用して、次の構成を行うことができます。

- ユーザーが要求するか、エージェントに割り当てられるパッケージにアクセスする
- アクセス パッケージのアクセス レビュー
- グループとアプリケーションのAccess レビュー
- 概要ページ

### ライセンス要件

この機能には、組織のユーザーのMicrosoft Entra ID ガバナンスまたはMicrosoft Entra スイートサブスクリプションが必要です。 この機能内の一部の機能は、Microsoft Entra ID P2 サブスクリプションで動作する場合があります。 詳細については、各機能の記事を参照してください。 要件に適したライセンスを見つけるには、[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

エージェント ID [にMicrosoft Entra ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を使用するには、次のいずれかのライセンス プランが必要です。

- **Microsoft 365 E7** (エージェント 365 とMicrosoft Entra スイートを含む) は、ユーザー ID とエージェント ID のガバナンスを提供します。
- **Microsoftエージェント 365** ライセンスは、少なくとも Microsoft Entra P1 または Microsoft 365 E3 とペアリングされています。

詳細については、「[Microsoft Agent 365 および Microsoft 365 E7 のプランと価格](https://www.microsoft.com/microsoft-agent-365#plans-and-pricing)」を参照してください。 一般公開されているエージェント固有の ID ガバナンス機能の一覧については、[Microsoft Entra ID ガバナンスライセンスの表を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### [概要] ページ

[概要] ページには、保留中の要求やレビューなど、注意を必要とする主要なタスクが表示されます。 マイ Access ポータルのランディング ページです。

### アクセス パッケージを見つける

マイ Access ポータルでは、左側のメニューの **Access packages** と **Available** タブを選択して、要求できるaccess パッケージを表示できます。accessを要求するaccess パッケージを一覧で見つけます。 検索バーを使用して、access パッケージを名前、説明、またはリソースで検索できます。 accessパッケージを見つけたら、その行を選択してください。 質問に回答し、要求を正当化するビジネス上の理由を提供することが必要な場合があります。

左側のメニューで [要求の履歴] を選択して、要求と状態の一覧を表示します。

詳細については、「[access パッケージの要求 - エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-access)を参照してください。

### 要求を承認または拒否する

マイ Access ポータルでは、左側のメニューで **Approvals** を選択すると、保留中の要求を表示できます。 保留中の要求を選択し、詳細を確認します。 提示された情報に基づいて、要求を承認または拒否します。

詳細については、「[access要求の承認または拒否 - エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-approve)を参照してください。

### アクセスを確認する

マイ Access ポータルでは、左側のメニューで **Access reviews** を選択すると、保留中のaccess レビューを表示できます。 このページで、特定のレビューを選択し、提示された情報に基づいて決定を行います。

Microsoft Entra IDは、レビューの開始直後に手順を記載した電子メールも送信します。 メールに示された手順に従ってレビューを完了します。

自己レビューの詳細については、[アクセスレビューでリソースへのアクセスを確認する方法](https://learn.microsoft.com/ja-jp/entra/id-governance/self-access-review)を参照してください。

他のユーザーのレビューの詳細については、＜c0＞アクセス レビューでのグループおよびアプリケーションへのアクセス確認＜/c0＞を参照してください。

### 対象となるロールの割り当てをアクティブ化する (プレビュー)

マイ アクセス ポータルで[**ロール**](https://aka.ms/pim/roles)を使用して、Microsoft Entra Privileged Identity Management (PIM) で対象となるロールの割り当てをアクティブ化します。 アクセスが必要な場合は、Microsoft Entraロール、Azureリソース ロール、グループ メンバーシップまたは所有権をアクティブ化できます。

**ロール**によるロールのアクティブ化はプレビュー段階です。

アクティブ化の手順については、次を参照してください。

- [対象のMicrosoft Entra ロールをアクティブ化](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-activate-role?pivots=my-access#activate-a-microsoft-entra-role-in-my-access)。
- [対象となるAzure リソース ロールをアクティブ化します](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-activate-your-roles?pivots=my-access#activate-an-azure-resource-role-in-my-access)。
- [グループのメンバーシップまたは所有権をアクティブ化する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-activate-roles?pivots=my-access#activate-group-membership-or-ownership-in-my-access)。

### リソースへの接続 (プレビュー)

マイ アクセス ポータルで[**リソース接続**](https://aka.ms/pim/resource-connections)を使用して、Azure 仮想マシンおよびサポートされている Azure Arc 対応 Linux サーバーのアクティブなロールの割り当てを表示し、必要に応じて適格なロールをアクティブ化し、使用可能な接続方法を使用して接続します。

セットアップ要件と接続手順については、「[Azure仮想マシンへの接続](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-connect-virtual-machine-my-access)」を参照してください。

### エージェントを管理する

マイ Access ポータルでは、自分が所有し、スポンサーしているエージェント ID の一覧を表示できます。 エージェント ID の管理とスポンサーの詳細については、「エージェント ID の [管理関係 (所有者、スポンサー、およびマネージャー)」](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-owners-sponsors-managers)を参照してください。

エージェント ID を管理、承認、確認、有効化することができます。 所有またはスポンサーであるすべてのエージェント ID について、accessのレベルやエージェント ID アクティビティなどの一般的な情報を確認することもできます。 マイ アクセス ポータルを使用したエージェント ID の管理の詳細については、「 [エージェントの管理](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-identities-end-user)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/on-demand-workflow"} -->
## オンデマンドでワークフローを実行する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/on-demand-workflow
- Summary: この記事では、ユーザーがライフサイクル ワークフローを使用してワークフローをオンデマンドで実行するようにガイドします。

スケジュールされたワークフローは、既定では 3 時間ごとに実行されますが、必要に応じて実行して、必要に応じて特定のユーザーに適用することもできます。 ワークフローは任意のユーザーに対してオンデマンドで実行でき、ユーザーがワークフローの実行条件を満たしているかどうかは考慮されません。 ワークフローをオンデマンドで実行すると、スケジュールされた実行前にワークフローをテストできます。 このテストでは、一度に最大 10 人のユーザーのセットで、より大きなユーザー セットを処理する前にワークフローがどのように実行されるかを確認できます。 スケジュールされた実行前にワークフローをテストすると、潜在的なライフサイクルの問題をより迅速に事前に解決できます。

### Microsoft Entra 管理センターでワークフローをオンデマンドで実行する

ワークフローをオンデマンドで実行するには、次の手順に従います。

注

オンデマンドで実行するには、ワークフローを有効にする必要があります。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**を参照します**。
3. ワークフロー画面で、実行する特定のワークフローを選択します。

    [Image: オンデマンドで実行するライフサイクル ワークフローワークフローの一覧のスクリーンショット。]
4. [ **オンデマンドで実行**] を選択します。
5. [ **ユーザーの選択** ] タブで、[ **ユーザーの追加**] を選択します。
6. [ユーザーの追加] 画面で、オンデマンド ワークフローを実行するユーザーを選択します。

    [Image: オンデマンド ワークフローのユーザーの追加のスクリーンショット。]
7. [**] を選択し、[**] を追加します。
8. 選択内容を確認し、[ **ワークフローの実行**] を選択します。

    [Image: オンデマンドで実行されているワークフローのスクリーンショット。]

### Microsoft Graph を使用してオンデマンドでワークフローを実行する

Microsoft Graph 経由で API を使用してワークフローをオンデマンドで実行するには、「 [ワークフロー: アクティブ化 (ワークフローをオンデマンドで実行する)」](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-workflow-activate)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/perform-access-review"} -->
## アクセス レビューでグループおよびアプリケーションに対するアクセスを確認する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review
- Summary: Microsoft Entra アクセス レビューでグループ メンバーまたはアプリケーション アクセスのアクセスを確認する方法について説明します。

Microsoft Entra IDでは、企業がアクセス レビューと呼ばれる機能を使用して、Microsoft Entra IDやその他のMicrosoft Web サービス内のグループやアプリケーションへのアクセスを管理する方法が簡略化されます。 この記事では、指定されたレビュー担当者が、アプリケーションへのアクセス権を持つグループのメンバーやユーザーに対してアクセス レビューを実行する方法について説明します。 アクセス パッケージへのアクセスをレビューする場合は、「[エンタイトルメント管理でのアクセス パッケージのアクセスをレビューする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-review-access)」を参照してください。

注意

**アクセス パッケージの承認要求**を他のユーザーに委任する場合は、「[マイ アクセスで承認を委任する](https://learn.microsoft.com/ja-jp/entra/id-governance/delegate-approvals-my-access)」を参照してください。

### マイ アクセス ポータルを使用してアクセス レビューを実行する

[マイ アクセス ポータル](https://myaccess.microsoft.com/)は、アクセスのニーズを付与、承認、および確認するためのわかりやすいポータルです。

#### 電子メールを使用してマイ アクセスに移動する

重要

メールの受信に遅延が発生する可能性があります。 場合によっては、最大 24 時間かかることがあります。 すべてのメールを確実に受信するため、MSSecurity-noreply@microsoft.com を信頼できる宛先のリストに追加してください。

1. Microsoftからアクセスの確認を求めるメールを探します。 メールのメッセージの例を次に示します。

    [Image: Microsoftからの、グループへのアクセスを確認するための電子メールの例のスクリーンショット]
2. **[Start review](https://learn.microsoft.com/ja-jp/entra/id-governance/レビューの開始)** リンクを選んで、アクセス レビューを開きます。

#### マイ アクセスに直接移動する

お使いのブラウザーを使用してマイ アクセスを開くと、保留中のご自分のアクセス レビューを表示することもできます。

1. https://myaccess.microsoft.com/ からマイ アクセス にサインインします。
2. 左のメニューから **[アクセス レビュー]** を選択すると、割り当てられている保留中のアクセス レビューの一覧が表示されます。

### 1名以上のユーザーのアクセスを確認する

**[グループとアプリ]** で [マイ アクセス] を開くと、次のように表示されます。

- **名前**: アクセス レビューの名前。
- **期限**: レビューの期限。 この日付を過ぎると、拒否されたユーザーはレビュー対象のグループまたはアプリから削除される場合があります。
- **リソース**: レビュー中のリソースの名前。
- **[進行状況]**: このアクセス レビューに関わるユーザーの合計数に対する、レビューされたユーザー数。

開始するには、アクセス レビューの名前を選びます。

[Image: アプリとグループについての保留中のアクセス レビューの一覧のスクリーンショット。]

これが開くと、アクセス レビューの対象となるユーザーの一覧が表示されます。

注意

独自のアクセス権を確認する要求の場合、ページの外観は異なります。 詳細については、「[グループまたはアプリケーションへの自分のアクセス権のレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/review-your-access)」を参照してください。

2 つの方法でアクセスを承認または拒否できます。

- 1 名以上のユーザーのアクセスを手動で承認または拒否できます。
- システムの推奨事項を承認することができます。

#### 1名以上のユーザーのアクセスを手動で確認する

1. ユーザーのリストをレビューして、ユーザーに継続してアクセスを承認するか拒否するかを決定します。
2. 1 名以上のユーザーを選択するには、彼らの名前の横にある円を選択します。
3. バーで **[承認]** または **[拒否]** を選択します。

    ユーザーを引き続きアクセスさせる必要があるかわからない場合は、**[不明]** を選択します。 ユーザーは自分のアクセスを維持することができ、お客様の選択した内容は監査ログに記録されます。 提供された情報は、他のレビュー担当者も利用できるということに留意してください。 彼らはお客様のコメントを読んで、要求のレビュー時にそれを考慮に入れることができます。

    [Image: レビューが必要なユーザーの一覧を示す、開かれたアクセス レビューのスクリーンショット。]
4. アクセス レビューの管理者は、理由が不要な場合でも、**[理由]** ボックスに理由を指定することを求める場合があります。 その場合でも、決定の理由を提示できます。 提供された情報は、他の承認者もレビューに利用できます。
5. **送信**を選択します。

    アクセス レビューが終了するまで、いつでも応答を変更できます。 応答内容を変更する場合は、その行を選択して、応答内容を更新します。 たとえば、一度拒否したユーザーを承認したり、一度承認したユーザーを拒否したりできます。

重要

- ユーザーは、アクセスを拒否されても、すぐに削除されるわけではありません。 レビュー期間が終了したとき、または管理者がレビューを停止すると、ユーザーは削除されます。
- レビュー担当者が複数いる場合、最後に送信された応答内容が記録されます。 管理者が Alice と Bob という 2 人のレビュー担当者を指名した場合を考えてみましょう。 最初に Alice がアクセス レビューを開いて、ユーザーのアクセス要求を承認します。 レビュー期間が終了する前に、Bob はアクセス レビューを開き、Alice が以前に承認したのと同じ要求についてアクセスを拒否します。 アクセスを拒否するという最後の決定が、応答として記録されます。

#### 推奨事項に基づいてアクセスを確認する

アクセス レビューを簡単かつ迅速に行うために、1 つの選択で受け入れることができる推奨事項もあります。 システムによってレビュー担当者の推奨事項が生成される方法は 2 つあります。 1 つの方法は、ユーザーのサインイン アクティビティによります。 ユーザーが 30 日以上非アクティブになっている場合、システムでは、レビュー担当者がアクセスを拒否することを推奨します。

もう 1 つの方法は、ユーザーのピアメンバーが持つアクセス権に基づいています。 ユーザーがそのピアと同じアクセス権を持っていない場合、システムでは、レビュー担当者がそのユーザーのアクセスを拒否することを推奨します。

**[30 日間サインインなし]** または **[ピア外れ値]** が有効になっている場合は、手順に従って推奨事項を受け入れます。

1. 1 名以上のユーザーを選択して、**[推奨事項を承認する]** を選択します。

    [Image: [推奨事項を承認する] ボタンを示す開かれたアクセス レビュー一覧のスクリーンショット。]

    すべての未承認ユーザーに対する推奨事項を受け入れるには、いずれも選択されていないことを確認してから、上部のバーにある **[推奨事項を承認する]** ボタンを選択します。
2. **[送信]** を選択して、推奨事項を承認します。

注意

推奨事項に同意しても、以前の決定は変更されません。

#### 複数段階のアクセスレビューで1名以上のユーザーのアクセスをレビューする (プレビュー)

管理者が複数ステージのアクセス レビューを有効にしている場合、レビューの合計ステージは 2 から 3 段階あります。 レビューの各ステージには、指定されたレビュー担当者がいます。

レビュー担当者として割り当てられたステージのサインインアクティビティに基づいて、アクセスを手動で確認するか、推奨事項を承認することになります。

アクセスレビューの作成時に管理者がこの設定を有効にした場合、第 2 段階または第 3 段階のレビュー担当者は、前の段階のレビュー担当者によって行われた決定も見ることができます。 第 2 段階または第 3 段階のレビュー担当者によって行われた決定は、前のステージを上書きすることになります。 そのため、第 2 段階のレビュー担当者が行う決定は、第 1 段階を上書きします。 第 3 段階のレビュー担当者の決定は、第 2 段階を上書きします。

[Image: ユーザーの選択を示すスクリーンショットにより、複数ステージのアクセスレビュー結果が表示されます。]

「 1 名以上のユーザーのアクセスをレビューする」の説明に従って、アクセスを承認、または拒否します。

注意

レビューの次の段階は、アクセスレビューのセットアップ中に指定された期間が経過するまでアクティブになりません。 管理者がステージが完了したと思われるが、このステージのレビュー期間がまだ切れていない場合は、Microsoft Entra 管理センターのアクセス レビューの概要にある **Stop current stage** ボタンを使用できます。 このアクションにより、アクティブなステージが終了し、次のステージが開始されます。

#### Teams 共有チャネルとMicrosoft 365 グループの B2B 直接接続ユーザーのアクセスを確認する (プレビュー)

B2B 直接接続ユーザーのアクセスをレビューするには、次の手順に従います。

1. レビュー担当者は、チームまたはグループのアクセス権のレビューを要求する電子メールを受け取る必要があります。 電子メール内のリンクを選択するか、直接 https://myaccess.microsoft.com/ に移動します。
2. 「1 名以上のユーザーのアクセスをレビューする」の手順に従って、チームへのユーザーのアクセスを承認するか拒否するかを決めます。

注意

内部ユーザーや B2B コラボレーション ユーザーとは異なり、B2B 直接接続ユーザーとチームには、レビューの実行時の最後のサインイン アクティビティに基づく推奨事項 *はありません* 。

レビューするチームに共有チャネルがある場合、それらの共有チャネルにアクセスするすべての B2B 直接接続ユーザーとチームがすべてレビューの一部です。 これには、B2B コラボレーション ユーザーと内部ユーザーが含まれます。 B2B 直接接続ユーザーまたはチームがアクセス レビューでアクセスを拒否されると、ユーザーはチーム内のすべての共有チャネルへのアクセス権を失います。 B2B 直接接続ユーザーの詳細については、「[B2B 直接接続](https://learn.microsoft.com/ja-jp/entra/external-id/b2b-direct-connect-overview)」に関する記事をお読みください。

### アクセス レビューでアクションが実行されない場合の動作を設定する

アクセスのレビューがセットアップされている場合、管理者は詳細設定を使用して、レビュー担当者がアクセス レビュー要求に応答しない場合に発生する処理を決定できます。

管理者はレビューを設定することで、レビュー担当者がレビュー期間の終了時に応答しなかった場合、未レビューのユーザー全員のアクセスについて自動決定を行うことができます。 これには、レビュー対象のグループまたはアプリケーションへのアクセスの喪失が含まれます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management"} -->
## Privileged Identity Management のドキュメント - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management
- Summary: 継続的な管理者アクセスを特権ロールに限定したり、アクセス許可を持つユーザーを検出したり、特権アクセスの状況を確認したりできる Microsoft Entra Privileged Identity Management (PIM) について学習します。

Microsoft Entra ID で Privileged Identity Management (PIM) を使用すると、常時の管理者アクセスを特権ロールに限定できるほか、だれがアクセス権を持っているかを確認したり、特権アクセスの状況を確認したりできます。

### Privileged Identity Management について

#### 概要

- [Microsoft Entra Privileged Identity Management とは](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure)

#### 概念

- [ライセンス要件](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)

#### video

- [お客様の領域でキーを保護する](https://www.youtube.com/embed/w7wTpZYJJeQ)

### 概要

#### 攻略ガイド

- [Privileged Identity Management をデプロイする](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-deployment-plan)
- [Privileged Identity Management の使用開始](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-getting-started)

### ロールをアクティブにする (適格でアクティブなロールのユーザー)

#### 攻略ガイド

- [Microsoft Entra のロールをアクティブ化する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-activate-role)
- [自分の Azure リソース ロールをアクティブにする](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-activate-your-roles)
- [マイ アクセス ポータルから Azure 仮想マシンに接続する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-connect-virtual-machine-my-access)
- [マイ アクセス ポータル (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/my-access-portal-overview#activate-eligible-role-assignments)

### ロールを割り当てる

#### 攻略ガイド

- [Microsoft Entra ロールを割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-add-role-to-user)
- [Azure リソース ロールの割り当て](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-assign-roles)
- [グループの適格性を割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-assign-member-owner)
- [アプリのロールの割り当て (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-assign)

### 要求の承認

#### 攻略ガイド

- [Microsoft Entra ロールの要求を承認する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-approval-workflow)
- [Azure リソース ロールの要求を承認する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-approval-workflow)

### ロール設定を構成する

#### 攻略ガイド

- [Microsoft Entra ロールの設定を構成する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings)
- [Azure リソース ロールの設定を構成する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-configure-role-settings)
- [グループの PIM 設定を構成する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-role-settings)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/app-roles-activate"} -->
## PIM でアプリ ロールをアクティブ化する (プレビュー) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-activate
- Summary: Microsoft Entra Privileged Identity Management で、アプリ ロールをアクティブ化および非アクティブ化し、要求の状態を確認し、保留中の要求を取り消す方法について説明します。

Microsoft Entra Privileged Identity Management (PIM) のアプリ ロール向け機能はプレビュー段階にあります。 この記事の手順に従って、対象となるアプリ ロールのアクティブ化、保留中の要求の表示または取り消し、作業の完了時にロールの非アクティブ化を行います。

### Prerequisites

- Microsoft Entra ID ガバナンス ライセンス。
- 対象となるアプリ ロールの割り当て (直接またはグループを通じて割り当てられます)。 割り当ての詳細については、「 [PIM でのアプリ ロールの割り当て](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-assign)」を参照してください。

### ロールを有効化する

アプリ ロールを引き受ける必要がある場合は、PIM の **[自分のロール]** ナビゲーション オプションを使用してアクティブ化を要求できます。 [アプリ ロールの設定によって](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-settings)、アクティブ化の要件が決まります。

資格がグループの対象となるアプリ ロールの割り当てから取得される場合は、自分でロールをアクティブ化します。 アクティブ化では、グループ全体またはその他のメンバーのロールはアクティブ化されません。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;&gt;**App Roles (Preview)** に移動し、アプリケーションを選択します。
3. [ **自分のロール**&gt;**適格な割り当て**] を選択し、アクティブ化する資格があるアプリ ロールの一覧を確認します。
4. 有効にしたい対象の割り当てで、**アクティブ化**を選択してください。
5. アプリケーションのロール設定によっては、多要素認証または別の形式の資格情報の提供を求められる場合があります。 指示に従って、必要な検証を完了します。
6. アクティブ化をスケジュールする必要がある場合は、[ **アクティブ化** ] タブで [ **カスタム アクティブ化の開始時刻** ] を選択します。 **開始時刻**を入力し、タイム ゾーンを選択します。
7. スライダーまたは数値フィールドを使用して、ロールに対して構成された最大値内で **期間 (時間)** を設定します。
8. アプリケーションのロール設定によっては、アクティブ化の正当な理由が必要になる場合があります。 必要に応じて、 **理由 (最大 500 文字)** の理由を指定します。
9. **[アクティブ化]** を選択して要求を送信します。
10. 要求のステータスを確認します。

    **状態** タブには、要求処理、検証、完了の進行状況が表示されます。 ステージが完了するまで待ちます。 状態パネルは、完了後に PIM ページが自動的に更新されることを示します。

ロールでアクティブ化に [承認が必要な](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-approval-workflow) 場合は、**保留中のリクエスト** を使用して、レビュー待ちの間、リクエストの状態を確認できます。 要求の一覧には、決定を待っている要求の **承認待ち** が表示されます。

アクティブ化した後、 **自分のロール**&gt;**アクティブな割り当てを** 選択して、アクティブなアプリ ロールを確認します。 アクティブ化された割り当てでは、**[状態]** 列に **[アクティブ化済み]** と表示され、その **[終了時刻]** も示されます。

アプリケーションでアクティブ化されたロールを使用する前に、アプリケーションが新しいトークンを取得する必要があります。 別のサインインが必要な場合は、アプリケーションのサインイン手順に従い、ロールを必要とするタスクを実行します。 PIM ページの自動更新は、アプリケーションによるトークンの取得に代わるものではありません。

### 要求の状態を表示する

保留中のアクティブ化要求の状態を表示できます。 要求に別のユーザーの承認が必要な場合は、状態を確認します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;&gt;**App Roles (Preview)** に移動し、アプリケーションを選択します。
3. **保留中の要求** を選択します。
4. 各要求の理由と状態など、要求の一覧を確認します。

保留中の要求ではなく割り当てを確認するには、[自分の **ロール**] を選択します。 [ **対象の割り当て]**、[ **アクティブな割り当て**]、および [ **期限切れの割り当て** ] タブを使用して、アプリケーションの対応する割り当てを表示します。

### 保留中の要求をキャンセルする

承認が必要なロールをアクティブ化する必要がなくなった場合は、保留中の要求を取り消すことができます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;&gt;**App Roles (Preview)** に移動し、アプリケーションを選択します。
3. **[保留中の要求]** を選択します。
4. 取り消す要求については、[キャンセル] を選択 **します**。

保留中の要求を取り消した後でロールをアクティブ化するには、新しいアクティブ化要求を送信してください。

### ロールを非アクティブ化する

アクティブ化されたアプリ ロールの割り当てが不要になった場合は、アクティブ化の有効期限が切れる前に非アクティブ化できます。

Important

無効化または有効期限切れでは、既に発行されているトークンまたは既存のアプリケーション セッションは自動的に無効になりません。 アプリケーション アクセスは、トークンの有効期間と、アプリケーションのセッションおよび承認の動作に応じて、継続する可能性があります。 PIM でアクティブ化を終了しても、アプリケーションでのアクセスがすぐに削除されるとは限りません。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;&gt;**App Roles (Preview)** に移動し、アプリケーションを選択します。
3. **自分のロール**&gt;**アクティブな割り当て** を選択します。
4. 非アクティブ化する **状態** が **アクティブ化済み** に設定されている割り当てを見つけて、**非アクティブ化** を選択します。
5. [ **非アクティブ化** ] パネルで、**リソース名**、**ロール**、**スコープ**、**メンバー**、**開始時刻**、**終了時刻** を確認して、非アクティブ化を確認します。
6. [**非アクティブ化**] を選択して要求を送信するか、[**キャンセル**] を選択して送信せずにパネルを閉じます。

    Note

    アクティブな期間が短すぎて必要な最小時間が 5 分であるために PIM で **ロールの非アクティブ化に失敗しました** と表示される場合は、アクティブ化が少なくとも 5 分間アクティブになるまで待ってから再試行してください。 非アクティブ化に失敗しても、アクティブ化は終了しません。
7. 結果を確認し、 **アクティブな割り当てを** 確認して、アクティブ化が終了したことを確認します。 PIM によって失敗が報告された場合、その要求を非アクティブ化の完了として扱わないでください。

非アクティブ化によって終了するのはアクティブ化であり、資格のある割り当てではありません。 対象の割り当てが有効な間は、再びアクティブ化を要求できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/app-roles-approval-workflow"} -->
## PIM でアプリ ロール要求を承認または拒否する (プレビュー) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-approval-workflow
- Summary: Microsoft Entra Privileged Identity Managementでアプリ ロールのアクティブ化と割り当ての更新または延長の要求を表示、承認、拒否する方法について説明します。

アプリ ロールのMicrosoft Entra Privileged Identity Management (PIM) はプレビュー段階です。 この記事の手順に従って、アプリ ロールのアクティブ化と割り当ての更新または拡張機能の要求を承認または拒否します。

### Overview

Microsoft Entra Privileged Identity Management (PIM) を使用すると、アクティブ化の承認が必要になるようにアプリ ロールを構成し、委任された承認者としてMicrosoft Entra組織のユーザーまたはグループを選択できます。 アプリケーションの[ロール設定](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-settings)で委任された承認者を構成します。

アクティブ化要求の場合、アプリ ロールの設定で承認者として指定されていれば、要求を承認または拒否できます。 追加の管理ロールは必要ありません。

割り当ての延長要求と更新要求の場合は、要求を承認または拒否するには、ターゲット サービス プリンシパルを所有しているか、[アプリ ロール割り当てのアクセス許可](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-assign#permissions) に記載されている管理ロールのいずれかを持っている必要があります。

要求者のワークフローについては、「 [PIM でアプリ ロールをアクティブ化](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-activate) する」および「PIM で [アプリ ロールの割り当てを延長または更新する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-renew-extend)」を参照してください。

### 保留中の要求を表示する

Privileged Identity Management では、承認待ちの要求を確認できます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;&gt;**App Roles (Preview)** に移動し、アプリケーションを選択します。
3. [ **要求の承認] を選択します**。

    [ **ロールのアクティブ化の要求**] に、承認待ちのアクティブ化要求が表示されます。 **ロール割り当ての更新または延長の要求** には、割り当ての延長要求と更新要求が一覧表示されます。
4. 要求セクションで**更新**を選択すると、そのリストが更新されます。

要求が見つからない場合は、適切なアプリケーションが選択されていることを確認し、両方の要求セクションを再読み込みします。

### 要求の承認

保留中のアクティブ化要求を承認するには、次の手順に従います。

1. [ **ロールのアクティブ化の要求**] で、承認する要求のチェック ボックスを見つけて選択します。 [**承認**] を選択して、承認パネルを開きます。

    ロール、リクエスタ、リソース、理由、開始時刻と終了時刻など、**要求の詳細**を確認します。
2. **理由を入力**と表示された必須ボックスに、業務上の正当な理由を入力します。

    ボックスが空の場合、パネルに **必須項目が不足しているか無効です** と表示され、**送信** は使用できません。
3. **送信** を選択して要求を承認します。

    PIM には、決定の処理中は **Approving** が表示され、承認が成功すると **Request(s) approved successfully.** が表示されます。
4. 決定を送信した後、[**更新**] を [**ロールのアクティブ化の要求**] で選択して、承認された要求が一覧に表示されなくなったことを確認します。
5. 結果の PIM 割り当て状態を確認するには、[**割り当て**&gt;][**アクティブな割り当て**] を開き、ユーザーのアプリ ロールの **状態** 列で **アクティブ化済み** を確認します。

承認の決定は、アプリケーションがアクセス権の付与を開始したことを確認するわけではありません。 アクティブ化の状態とアプリケーション アクセスに関する考慮事項については、[PIM でアプリ ロールをアクティブ化する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-activate)を参照してください。

### 要求を拒否する

要求が組織のアクセス要件を満たしていない場合は、それを拒否し、業務上の正当な理由を提供します。

**ロールのアクティブ化の要求**では、以下の手順でアクティブ化の要求について説明しています。

1. アプリケーションの**要求の承認**ページで、**ロールのアクティブ化の要求**にある該当する要求のチェックボックスを選択し、**拒否**を選択します。
2. **[要求の拒否]** で、要求を確認するために **[要求の詳細]** を確認します。
3. **理由を入力**と表示されている必須ボックスに、業務上の正当な理由を入力します。
4. 要求を拒否するには、**送信**を選択します。
5. 決定後に一覧を確認するには、要求セクションで **更新** を選択します。

### ワークフロー通知

ワークフロー通知に関するいくつかの情報を次に示します。

- 役割に関する要求のレビューが保留中の場合、承認者にはメールで通知が送られます。 電子メール通知には、承認者が承認または拒否できる、要求への直接リンクが含まれています。
- 要求は、承認または拒否した最初の承認者によって解決されます。
- 承認者が要求に応答すると、すべての承認者にその動作が通知されます。
- リソース管理者には、承認されたユーザーがそのロール内でアクティブになると通知されます。

Note

承認されたユーザーをアクティブにしてはならないと考えるリソース管理者は、Privileged Identity Management でアクティブなロールの割り当てを削除できます。 リソース管理者は、承認者でない限り保留中の要求の通知を受け取りませんが、Privileged Identity Management で保留中の要求を表示することで、すべてのユーザーの保留中の要求を表示および取り消すことができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/app-roles-assign"} -->
## PIM でアプリ ロールを割り当てる (プレビュー) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-assign
- Summary: 対象およびアクティブなアプリ ロールを割り当て、Microsoft Entra Privileged Identity Management で割り当てを更新または削除する方法について説明します。

Microsoft Entra Privileged Identity Management (PIM) を使用すると、条件を満たし、有効なアプリロールの割り当てを作成できます。 アプリロール向けの PIM はプレビュー段階です。 この記事では、アプリ ロールの割り当てを作成、更新、削除する方法について説明します。

### ロールの割り当て条件

Microsoft Entra PIM では、割り当てを受けたユーザーは、対象となるアプリロールの割り当てをアクティブ化してからでないと、そのロールを使用できません。 アプリ ロールの設定は、アクティブ化の要件と割り当ての期間を制御します。

アプリのロールの割り当てでは、以下の割り当て先がサポートされています:

- **対象となる**割り当てでは、ユーザー、グループ、エージェント、エージェントの ID がサポートされています。
- **アクティブな**割り当ての対象は、ユーザー、グループ、およびワークロード ID です。

アプリ ロールの設定に従って、永続的または期限付きの割り当てを作成できます。

Note

アプリ ロール向けの PIM (プレビュー) をプレビューするには、**Microsoft 365 E7** のライセンス プランが必要です。 エージェントとエージェント ID は、プレビュー段階で対象となるアプリ ロールの割り当てを受け取ることができます。 機能は変更される可能性があり、ライセンス要件はまだ発表されていません。 既存の割り当て管理のアクセス許可は変更されません。

MICROSOFT ENTRA PIM でアプリ ロールの割り当てを作成、更新、または削除するには、ターゲット サービス プリンシパルの所有者であるか、次のいずれかのロールを持っている必要があります。

- **ディレクトリ ライター**。
- **ハイブリッド ID 管理者**。
- **ID ガバナンス管理者**。
- **特権ロール管理者**。
- **ユーザー管理者**。
- **アプリケーション管理者**。
- **クラウド アプリケーション管理者**。
- **CSP パートナー管理エージェント**。

### ロールを割り当てる

資格のあるアプリ ロールまたはアクティブなアプリ ロールの割り当てを作成するには、次の手順に従います。 割り当てを追加する前に、ロールの [アクティブ化と割り当ての設定](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-settings)を確認します。

アプリケーションでは、割り当てるアプリ ロールが既に定義されている必要があります。 Microsoftやサード パーティ製アプリケーションなど、アプリ ロールを使用して任意のエンタープライズ アプリケーションを管理できます。 アプリケーションの登録は、お客様のテナントによって所有されている必要はありません。 背景については、 [アプリ ロール (プレビュー) の PIM を](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/concept-pim-for-app-roles)参照してください。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;&gt;**App Roles (プレビュー)** に移動します。
3. 管理するアプリケーションを選択します。 アプリケーション一覧のアプリケーション ID とオブジェクト ID を使用して、目的のアプリケーションを識別します。
4. [ **管理**] で [ **ロール** ] を選択すると、アプリ ロールとそのアクティブな割り当て数と有効な割り当て数の一覧が表示されます。
5. **[割り当ての追加]** を選択します。

    アプリケーションの **[割り当て]** ページから開始することもできます。
6. **メンバーシップ** タブで、**リソース**を確認し、アプリケーションを確認します。 [ **ロールの選択**] で、割り当てるアプリ ロールを選択します。

    **リソースの種類** は、アプリケーションをサービス プリンシパルとして識別します。 割り当て先の種類は識別されません。
7. [**メンバーの選択**] で [**メンバーが選択されていません**] を選択して、[**メンバーまたはグループの選択**] を開きます。
8. **検索**を使用して、対象の ID を検索します。 ID のチェックボックスをオンにしてから、**選択**をクリックします。
9. [ **次へ** ] を選択して、[ **設定** ] タブに進みます。[ **割り当ての種類** ] で、[ **適格** ] または [ **アクティブ** ] を選択します。 Privileged Identity Management には、割り当ての種類が 2 つあります。

    - *対象となる*割り当てでは、割り当てを受けたユーザーがロールを使用する前に、そのロールをアクティブ化する必要があります。 ロールの設定によっては、多要素認証 (MFA)、業務上の正当な理由、指定された承認者からの承認など、追加のアクションがアクティブ化に必要になる場合があります。
    - *Active* 割り当てでは、割り当て対象者がロールを使用する前にアクティブ化する必要はありません。
10. 割り当て期間を設定します:

    - 恒久的な適格の割り当ての場合は、**恒久的に適格**を選択してください。
    - 恒久的な割り当ての場合は、**恒久的な割り当て**を選択してください。
    - 期限付き割り当ての場合は、対応する永続的なオプションをオフにし、**割り当ての開始** と **割り当ての終了** を設定します。
11. アクティブな課題を作成する際、ロールの設定で理由の入力が必要な場合は、**理由を入力する**にその理由を入力してください。
12. ロール、割り当て先、割り当ての種類、スケジュールを確認し、[ **割り当て**] を選択します。
13. ロールの **[有資格割り当て]** タブまたは **[アクティブな割り当て]** タブに戻り、新しい割り当てを確認します。

適格な割り当てのアクティブ化の詳細については、「 [PIM でのアプリ ロールのアクティブ化 (プレビュー)」](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-activate)を参照してください。

### 既存のロールの割り当てを更新または削除する

既存のロールの割り当てを更新または削除するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;&gt;**App Roles (プレビュー)** に移動します。
3. 管理するアプリケーションを選択します。
4. **[管理]** で、 **[割り当て]** を選択します。
5. **対象となる割り当て**と**アクティブな割り当て**を使用して、選択したアプリケーションの既存の割り当てを確認します。 **期限切れの割り当てを**使用して、期限切れの割り当てを確認します。

    代わりに 1 つのロールの割り当てを確認するには、[ **ロール**] を選択し、ロールを選択します。
6. 更新または削除する適格な直接ユーザー割り当てを見つけます。
7. 課題に対するアクションを選択します。

    - 割り当てを変更するには、[ **更新** ] を選択して **メンバーシップ設定**を開きます。 **割り当ての詳細**を確認して、アプリケーション、ロール、およびメンバーを確認します。 **永続的に対象** または **割り当ての終了** を必要に応じて更新し、**保存** を選択します。

        パネルには、[ **割り当ての種類]** ドロップダウンも表示されます。

        PIM では、更新の処理中に **ロール付与を更新しています** 通知が表示され、その後に **ロール割り当て更新要求がキューに登録されました**。 キューに登録された通知は要求を受け付けたことを示します。割り当ての更新が完了したことを確認するものではありません。
    - 割り当てを削除するには、**[削除]** を選択します。 **削除**の確認で、メンバーとロールを確認し、[**はい**] を選択して続行するか、[**いいえ**] を選択してキャンセルします。
8. 割り当て一覧に戻り、変更の結果を確認します。 更新プログラムの場合は、キューに置かれた通知のみに依存するのではなく、要求された値が割り当てに反映されていることを確認します。

対象となる直接ユーザー割り当ての一覧には、**延長**アクションも用意されています。 割り当てを延長または更新する方法について詳しくは、[「PIM でのアプリ ロールの割り当ての延長または更新 (プレビュー)」](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-renew-extend)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/app-roles-renew-extend"} -->
## PIM でアプリ ロールの割り当てを延長または更新する (プレビュー) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-renew-extend
- Summary: プレビュー期間中に、Microsoft Entra Privileged Identity Management (PIM) で期限付きアプリ ロールの割り当てを延長または更新する方法について説明します。

アプリ ロールのMicrosoft Entra Privileged Identity Management (PIM) はプレビュー段階です。 この記事では、期限付きアプリ ロールの割り当ての延長または更新を要求、承認、または管理する方法について説明します。

### Prerequisites

アプリ ロール (プレビュー) の PIM には、Microsoft Entra ID ガバナンス ライセンスが必要です。

### 目的のアプリケーションの PIM セクションに移動します

この記事の手順には、次のエントリ ポイントを使用します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;&gt;**App Roles (プレビュー)** に移動します。
3. ロールの割り当てを延長または更新するアプリケーションを選択します。

### 誰が延長および更新できますか？

担当者は、有効期限が近づいているロールの割り当てを延長し、既に期限切れになっているロールの割り当ての更新を要求できます。 これらの割り当てを管理するアクセス許可を持つユーザーのみが、担当者に代わって拡張機能または更新を完了できます。

担当者に代わって延長または更新を開始するには、[アプリ ロールの割り当てのアクセス許可](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-assign#permissions)に記載されている管理ロールのいずれかが必要です。または、ターゲット サービス プリンシパルを所有している必要があります。

### 通知はいつ送信されますか?

一般的な PIM ワークフローでは、電子メール通知は、割り当ての有効期限が近づくにつれて、影響を受けるユーザーと管理者が適切なアクセスを維持するのに役立ちます。 管理者は、割り当て先が期限切れ間近または期限切れのロールの延長または更新を要求すると、通知を受け取ります。 管理者が要求を処理すると、通知によって承認または拒否が報告されます。

アプリ ロール通知の受信者、スケジュール、メッセージの内容が検証されていません。 メール通知に頼るのではなく、**保留中の要求**で要求の状態を確認するか、**要求の承認**で要求を確認してください。

### ロールの割り当てを延長する

期限切れになる前に割り当てを延長します。 次の手順では、ロール割り当ての延長を要求、解決、または管理するプロセスについて説明します。

対象となる割り当てを延長すると、割り当て期間が変更されます。これは [ロールのアクティブ化](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-activate)に置き換わるものではありません。 対象となるアプリ ロールとアクティブなアプリ ロールの割り当ての背景については、 [アプリ ロールの PIM (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/concept-pim-for-app-roles) を参照してください。

#### 有効期限が切れた割り当ての自動延長

期限付きの対象となるアプリ ロールの割り当てを持つユーザーは、**延長**が利用可能な場合、**自分のロール**&gt;**対象となる割り当て** から延長を要求できます。 次の手順では、適格な割り当てワークフローについて説明します。

1. アプリケーションの [**自分のロール**] ページで、[**対象となる割り当て**] を選択します。
2. 拡張するロールの割り当てを見つけます。
3. ［**拡張**］を選択して、［**ロール割り当ての延長**］を開きます。
4. アプリケーション、ロール、担当者の種類、メンバー、開始時刻と終了時刻など、 **割り当ての詳細**を確認します。
5. 必要な **理由** ボックスに業務上の理由を入力します。
6. **延長**を選択して要求を送信します。

送信後、PIM には **ロール割り当ての延長要求が送信されました** と表示されます。 この通知は、提出が確認されたことを示すものであり、承認や課題の提出期限の変更を示すものではありません。

**保留中のリクエスト** に移動して、リクエストのステータスを表示するか、キャンセルします。 保留中の要求を取り消すには、要求を見つけて **[キャンセル**] を選択します。

#### 拡張機能の承認

管理者は、Privileged Identity Management 管理エクスペリエンスに移動し、**[要求の承認]** を選択することで、要求を承認または拒否できます。 アプリ ロールの場合、このページでは、**ロールの割り当てを更新または拡張する要求**と**ロールのアクティブ化の要求**を分離します。

延長要求を承認すると、承認者は割り当ての開始日時、終了日時、割り当ての種類を変更できます。

1. アプリケーションの**要求の承認**ページで、**ロールの割り当てを更新または延長する要求**を探してください。
2. 拡張機能の要求を探してください。 **再読み込み** を選択して、必要に応じて一覧を更新します。
3. 要求に対して**承認**または**拒否**を選択します。
4. 元の割り当てと要求の理由を確認します。 承認する場合は、必要に応じて開始日と終了日の日付と時刻、割り当ての種類を調整します。
5. 判定に必要なフィールドに入力し、承認または拒否を送信します。

関連する承認ワークフローについては、 [PIM でのアプリ ロール要求の承認または拒否 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-approval-workflow) に関する記事を参照してください。

#### 管理者が開始した拡張機能

ロールに割り当てられたユーザーがロールの割り当ての拡張機能を要求しない場合、必要なアプリ ロールのアクセス許可を持つ管理者は、ユーザーに代わって割り当てを延長できます。

ロールの割り当てを拡張するには、Privileged Identity Managementでアプリケーションの割り当てビューを参照します。 期限の延長が必要な割り当てを見つけ、アクション列の**延長**を選択します。

次の手順では、期限付きの適格な割り当てを拡張する方法について説明します。

1. アプリの**割り当て**ページで、**対象となる割り当て**を選択します。
2. 期限の延長が必要な割り当てを見つけ、**延長**を選択します。
3. **メンバーシップ設定**で、**割り当ての詳細**を確認し、申請内容、ロール、メンバーに誤りがないか確認してください。
4. **割り当ての終了日**を新しい終了日時を設定します。 ロール設定で許可され、永続的な資格が適切な場合は、代わりに **[永続的に適格]** を選択します。
5. **保存** を選択します。
6. 通知を確認します。 PIM には、**ロールの付与を拡張中**と表示され、その後に**ロール割り当ての拡張要求がキューに入れられました**と表示されます。
7. **割り当て**に戻り、**終了時刻**を確認して結果を確認してください。 キューに登録された通知では、拡張機能の処理が完了したことが確認されません。

### ロールの割り当てを更新する

期限が切れた後に割り当てを更新します。 次の手順では、セルフサービスによる更新、承認、管理者が開始した更新について説明します。

#### 自己更新

**マイ ロール**&gt;**期限切れの割り当て**を使用して、期限切れとなったロールの割り当てを確認し、更新を要求します。

1. アプリの**マイ ロール**ページで、**期限切れの割り当て**を選択します。
2. **割り当ての種類**フィルターを確認して、一覧に表示される割り当てを確認します。
3. 更新する期限切れの割り当てを見つけます。
4. **更新** を選択して申請フォームを開きます。
5. そのロールに更新理由の入力が必要な場合は、要求の理由を入力してください。 それ以外の場合、この手順はスキップしてください。
6. [ **更新** ] を選択して、承認のために更新要求を送信します。

理由が必要な場合は、承認者が要求を承認または拒否するかどうかを決定するのに役立つコンテキストを含めます。

要求を送信した後、**保留中の要求**を開いて状態を確認します。 保留中の要求をキャンセルするには、その要求を探して**キャンセル**を選択してください。

#### 管理者が承認する

管理者は、アプリケーションの**要求の承認**を開き、**ロールの割り当ての更新または延長を要求する**を選択して、更新リクエストにアクセスできます。

更新要求を承認すると、承認者は割り当ての開始日時、終了日時、割り当ての種類を変更できます。

1. アプリケーションの **要求を承認** ページで、**ロールの割り当てを更新または延長する要求** を見つけます。
2. 更新の要求を見つけます。 必要に応じて一覧を更新するには、**Refresh** を選択します。
3. 要求で**承認**または**拒否**を選択します。
4. 元の割り当てと要求の理由を確認します。 承認する場合は、必要に応じて開始日と終了日の日付と時刻、割り当ての種類を調整します。
5. 必要な決定フィールドをすべて入力し、承認または却下を送信します。

#### 管理者による更新

管理者は、アプリケーションの **割り当て**&gt;**期限切れの割り当て** ビューを使用して、期限切れのロールの割り当てを見つけることができます。 必要なアクセス許可を持つ管理者は、担当者に代わって割り当てを更新できます。 以下の手順では、有効期限が切れた適格な割り当てについて説明します。

1. アプリケーションの **[割り当て]** ページで、**[期限切れの割り当て]** を選択します。
2. **[割り当ての種類]** フィルターを確認して、一覧にどの割り当てが表示されるかを確認します。
3. 更新する期限切れの割り当てを見つけます。
4. **更新** を選択して **メンバーシップ設定**を開きます。
5. **割り当ての詳細**を確認して、アプリケーション、ロール、およびメンバーを確認します。
6. **割り当ての開始**を新しい開始日と時刻に設定します。 期限付きの割り当てについては**割り当ての終了**を設定するか、ロール設定で許可されており、かつ恒久的な適格性が適切である場合は**恒久的に適格**を選択します。
7. **保存** を選択します。
8. 通知を確認します。 PIM には、**ロールの付与を更新中**と表示され、その後に**ロール割り当ての更新がキューに入れられました**と表示されます。
9. **割り当て**に戻り、割り当てが更新を反映していることを確認します。 キューに登録された通知は、要求を受領したことを通知します。更新の処理が完了したことを確認するものではありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/app-roles-settings"} -->
## PIM でアプリ ロール設定を構成する (プレビュー) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-settings
- Summary: Microsoft Entra Privileged Identity Managementでアプリ ロールのアクティブ化、割り当て、承認、通知の設定を構成する方法について説明します。

Microsoft Entra の一部である Microsoft Entra ID の Privileged Identity Management (PIM) では、ロール設定によりロールの割り当てプロパティが定義されます。 これらのプロパティには、多要素認証とアクティブ化の承認要件、割り当ての最大期間、通知設定が含まれます。 この記事では、ロール設定を構成し、承認ワークフローを設定して、特権を昇格させる要求を承認または拒否できるユーザーを指定する方法を説明します。

### Prerequisites

アプリ ロールの設定を変更するには、PIM AdminReadWrite アクセス許可が必要です。 `microsoft.directory/servicePrincipals/appRoleAssignedTo/update` のアクセス許可により、このアクセスが許可されます。 [ロールの割り当て条件](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-assign#permissions)に記載されている各管理ロールには、必要なアクセス許可が付与されています。

PIM ロールの設定は、PIM ポリシーとも呼ばれます。

### ロールの設定を開く

アプリ ロールの設定を開くには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**アプリのロール (プレビュー)** に移動します。
3. ロール設定を構成する対象のアプリケーションを選択します。 アプリケーション一覧のアプリケーション ID とオブジェクト ID を使用して、目的のアプリケーションを識別します。
4. **管理**の**設定**を選択します。 ロールの一覧と、**更新済み**、**最終更新**、**最終更新者** の各列を表示します。
5. ロール **設定の詳細**を開くために構成するロールを選択します。
6. 現在のロール設定を確認します。
7. **[編集]** を選んでロール設定を更新します。
8. ロールの設定で説明されているように、**アクティブ化**、**割り当て**、および **通知** タブを設定します。 タブ名または**[次へ: 割り当て]**、**[次へ: 通知]**、**[前へ: アクティブ化]**、**[前へ: 割り当て]**ボタンを使用して、セクション間を移動します。
9. **[更新]** を選択して変更を保存します。
10. 通知を確認してください。 PIM は、変更の処理中に **ロール設定を更新しています** と表示し、成功すると **ロール設定の更新が成功しました** と表示します。
11. **[設定]** に戻り、ロールをもう一度開いて、**ロール設定の詳細**に変更が反映されていることを確認します。 **設定**のリストには、 **変更日時**、**最終更新日**、**最終更新者**も表示されます。

### ロールの設定

対象となるアプリ ロールとアクティブなアプリ ロールの割り当ての背景については、 [アプリ ロールの PIM (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/concept-pim-for-app-roles) を参照してください。

#### アクティブ化の最大期間

[ **アクティブ化** ] タブで、[ **アクティブ化の最大期間 (時間)** ] スライダーまたは数値フィールドを使用して、最大アクティブ化期間を設定します。 この期間は、対象となる割り当て自体の有効期間ではなく、適格な割り当てのアクティブ化に関します。

#### アクティブ化の際に多要素認証を要求する

アクティブ化する前に、ロールの対象となるユーザーに多要素認証 (MFA) を使用して自分が誰であるかを証明するよう要求できます。 [**アクティブ化**] タブの **[アクティブ化時に必須]** では、**None**、**Azure MFA**、**Microsoft Entra 条件付きアクセス 認証コンテキスト** を選択できます。

**Azure MFA** を選択して MFA 要件を構成します。 認証コンテキスト オプションも存在しますが、追加の構成は、指定されたエディター ビューには表示されません。

#### アクティブ化の正当な理由を要求する

[ **アクティブ化** ] タブで、[**アクティブ化時に正当な理由を要求**] を選択して、ユーザーが有資格の割り当てをアクティブ化するときに業務上の正当な理由を入力するように要求します。

#### アクティブ化時にチケット情報を要求する

[ **アクティブ化** ] タブで、[ **アクティブ化に関するチケット情報を要求** する] を選択して、ユーザーが対象の割り当てをアクティブ化するときにチケット情報の入力を要求します。

#### アクティブ化の承認を必須にする

適格な割り当てのアクティブ化には承認を要求できます。 **アクション** タブで:

1. [ **承認を要求してアクティブ化する**] を選択します。
2. **承認者の選択**を開きます。
3. [ **メンバーの選択**] で、[ **検索** ] タブまたは [ **すべて**]、[ **ユーザー**]、[ **グループ]** タブを使用して、目的の承認者を検索します。
4. 目的のエントリのチェック ボックスをオンにし、次に**選択**を選択します。
5. **選択した承認者**を確認します。 **[削除]** を使用して、不要なエントリを削除します。

**アクティブ化**タブには、**アクティブ化に事前承認を必要とするカスタム拡張機能 (プレビュー)**および**アクティブ化に事後承認を必要とするカスタム拡張機能 (プレビュー)** も含まれています。

承認の詳細については、 [PIM でのアプリ ロール要求の承認または拒否 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-approval-workflow) に関するページを参照してください。

#### 割り当て期間

ロールの設定を構成するときに、割り当ての種類 ( *有資格* と *アクティブ*) ごとに割り当て期間オプションを選択できます。

[ **割り当て** ] タブで、永続的な割り当て用のチェック ボックスと、対応する有効期限のドロップダウンを設定します。 提供された設定では、有効期限のドロップダウン メニューは無効化されていますが、恒久的な割り当ては許可されています。

これらの適格な割り当て期間の設定から選択できます。

| Setting | Description |
| --- | --- |
| **永続的に適格な割り当てを許可** | 終了日なしで適格な割り当てを許可します。 |
| **対象となる割り当てを次の期間後に期限切れにする** | 対象となる割り当ての有効期限を設定します。 |

これらのアクティブな割り当て期間の設定から選択することもできます。

| Setting | Description |
| --- | --- |
| **永続するアクティブな割り当てを許可する** | 終了日なしでアクティブな割り当てを許可します。 |
| **アクティブな割り当てを次の期間後に期限切れにする** | アクティブな割り当ての有効期限を設定します。 |

永続的な資格でも、使用する前にロールをアクティブ化する必要がなくなるわけではありません。 アクティブ化設定は、割り当て期間設定とは別に確認してください。

割り当ての作成の詳細については、「 [PIM でのアプリ ロールの割り当て (プレビュー)」](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-assign)を参照してください。 割り当ての終了日を変更する方法については、「 [PIM でのアプリ ロールの割り当ての延長または更新 (プレビュー)」](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-renew-extend)を参照してください。

#### アクティブな割り当てに多要素認証を要求する

ロールの資格を持つユーザーに対して、アクティブにする前に Microsoft Entra ID の多要素認証機能を使うことで、自分が誰であるかを証明するように要求することができます。 多要素認証は、データやアプリケーションへのアクセスを保護するのに役立ちます。 第 2 の形式の認証を使用して、別のセキュリティのレイヤーが提供されます。

ユーザーは、強力な資格情報で認証を行った場合、またはこのセッションで以前に多要素認証を提供した場合には、多要素認証を求められないことがあります。

アクティブ化の際にユーザーが認証を提供することを必須にすることが目的である場合は、[\[On activation, require Microsoft Entra 条件付きアクセス authentication context\] (アクティブ化の際に、Microsoft Entra 条件付きアクセス認証コンテキストを要求する)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings#on-activation-require-azure-ad-conditional-access-authentication-context) を [\[認証強度\]](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-strengths) と一緒に使用できます。 これらのオプションでは、ユーザーはアクティブ化の際に、マシンへのサインインに使用した方法とは異なる方法を使用して認証する必要があります。

たとえば、ユーザーが Windows Hello for Business を使ってマシンにサインインする場合は、**[On activation, require Microsoft Entra 条件付きアクセス authentication context] (アクティブ化の際に、Microsoft Entra 条件付きアクセス認証コンテキストを要求する)** と **[認証強度]** を使って、ロールのアクティブ化時に Microsoft Authenticator を使ってパスワードレス サインインを行うように、ユーザーに要求できます。

この例では、ユーザーは Microsoft Authenticator によるパスワードレス サインインを 1 回提供した後は、このセッションでの次のアクティブ化は別の認証なしで行うことができます。 Microsoft Authenticator でのパスワードレス サインインは、既にトークンの一部になっています。

すべてのユーザーに対して Microsoft Entra ID の多要素認証機能を有効にします。 詳細については、「[Microsoft Entra 多要素認証の展開を計画する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-getstarted)」を参照してください。

#### 現在の割り当ての正当化を求める

(有資格ではなく) アクティブな割り当てを作成しているユーザーに、業務上の正当な理由を入力するように要求できます。

理由が必要な場合、割り当ての作成者は、割り当てウィザードの **[設定**] タブの **[理由の入力**] に入力します。理由が見つからない場合は、フォームに必須フィールドの検証が表示されます。

**割り当て** タブで、**アクティブな割り当てで正当性を必須にする**を使用して、この要件を構成します。

#### Notifications

Privileged Identity Managementにより、通知を受け取るユーザーと受け取る通知をきめ細かく制御できます。 アプリ ロール通知の概要には、対象となる割り当て、アクティブな割り当て、アクティブ化の行が含まれており、既定の受信者、追加の受信者、および重要な電子メール専用オプションが含まれます。

**通知**タブで、各通知の**既定の受信者**、**追加の受信者**、**重要メールのみ**の各設定を構成します。 通知は、「対象となる割り当て」、「アクティブな割り当て」、「対象メンバーのアクティブ化」グループ化されます。

追加の受信者を受け入れる行の場合は、セミコロンで区切ってメール アドレスを入力します。

エディターには、以下の受信者カテゴリが表示されます:

| 通知グループ | 通知 | 表示される受信者カテゴリ |
| --- | --- | --- |
| 対象となる、または進行中の割り当て | ロールの割り当てアラート | 管理者。 |
| 対象の割り当てまたはアクティブな割り当て | 割り当てられたユーザー (担当者) への通知 | 担当者。 |
| 対象となる割り当てまたはアクティブな割り当て | ロールの割り当ての更新/延長の承認要求 | 承認者。 |
| 適格なメンバーのアクティブ化 | ロールのアクティブ化アラート | 管理者。 |
| 適格なメンバーのアクティブ化 | アクティブ化されたユーザー (リクエスタ) への通知 | リクエスタ。 |
| 対象メンバーのアクティブ化 | アクティブ化の承認を要求する | 承認者。 |

次のようにコントロールを使用します。

- **メールをオフにする**: 既定の受信者のチェックボックスをオフにし、編集可能な追加の受信者を削除します。
- **指定したメール アドレスにメールを制限する**: 追加の受信者を受け入れる行の場合は、既定の受信者のチェック ボックスをオフにして、目的のアドレスを入力します。
- **既定の受信者と追加の受信者の両方にメールを送信する**: 既定の受信者のチェックボックスをオンのままにして、目的のアドレスを追加します。
- **重要なメールのみ**: このチェック ボックスをオンにすると、通知が重要なメールに制限されます。

**アクティベーション承認のリクエスト**の場合、追加の受信者フィールドは無効になり、**指定された承認者のみがこの電子メールを受信できます**と表示されます。 受信者は、**承認者の選択**から構成してください。**アクティブ化**タブにある「承認者の選択」を使用して、任意のメールアドレスを追加しないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/azure-pim-resource-rbac"} -->
## Privileged Identity Management (PIM) で Azure リソース ロールの監査レポートを表示する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/azure-pim-resource-rbac
- Summary: Privileged Identity Management (PIM) で Azure リソース ロールのアクティビティと監査履歴を表示します。

### 概要

Microsoft Entra ID の Privileged Identity Management (PIM) を使用すると、組織内の Azure リソース ロールのアクティビティ、アクティブ化、監査履歴を表示できます。 対象には、サブスクリプション、リソース グループ、さらに仮想マシンも含まれます。 Azure ロールベースのアクセス制御機能を使用する Microsoft Entra 管理センター内のリソースは、Privileged Identity Management のセキュリティおよびライフサイクル管理機能を利用できます。 監査データを既定の保持期間よりも長く保持する場合は、Azure Monitor を使用して Azure ストレージ アカウントにルーティングできます。 詳細については、「[Microsoft Entra のログを Azure ストレージ アカウントにアーカイブする](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-archive-logs-to-storage-account)」を参照してください。

注

組織で、[Azure Lighthouse](https://learn.microsoft.com/ja-jp/azure/lighthouse/overview) を使用するサービス プロバイダーに管理機能を外部委託している場合、そのサービス プロバイダーによって承認されているロールの割り当てはここに表示されません。

### アクティビティとアクティブ化を表示する

特定のユーザーがさまざまなリソースで実行したアクションを確認するには、アクティブ化期間に関連付けられている Azure リソース アクティビティを表示します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**Azure リソース**を参照します。
3. アクティビティとアクティブ化を表示するリソースを選択します。
4. **[ロール]** または **[メンバー]** をクリックします。
5. ユーザーを選択します。

    日付ごとの Azure リソースに対するユーザー操作の概要が表示されます。 その同じ期間での最近のロールのアクティブ化も表示されます。

    [Image: リソース アクティビティの概要とロールのアクティブ化を含むユーザーの詳細を示すスクリーンショット。]
6. 特定のロールのアクティブ化を選択すると、そのユーザーがアクティブだったときに発生した詳細と対応する Azure リソース アクティビティが表示されます。

    [Image: 選択されたロールのアクティブ化とアクティビティの詳細情報を示すスクリーンショット。]

### 子を含むロールの割り当てをエクスポートする

監査者にロールの割り当ての完全な一覧を提供する必要があるコンプライアンス要件がある場合があります。 Privileged Identity Management を使用すると、特定のリソースでロールの割り当て (すべての子リソースのロールの割り当てを含む) のクエリを実行できます。 以前は、管理者がサブスクリプションに対するロールの割り当ての完全な一覧を取得するのは困難で、特定のリソースごとにロールの割り当てをエクスポートする必要がありました。 Privileged Identity Management を使用すると、サブスクリプション内のアクティブかつ資格のあるすべてのロールの割り当て (すべてのリソース グループとリソースに対するロールの割り当てを含む) についてクエリを実行できます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**Azure リソース**を参照します。
3. サブスクリプションなど、ロールの割り当てをエクスポートするリソースを選択します。
4. **[割り当て]** を選択します。
5. **[エクスポート]** を選択して [メンバーシップのエクスポート] ウィンドウを開きます。

    [Image: すべてのメンバーをエクスポートする [メンバーシップのエクスポート] ウィンドウを示すスクリーンショット。]
6. **[すべてのメンバー エクスポート]** を選択して、CSV ファイル内のすべてのロールの割り当てをエクスポートします。

    [Image: Excel に表示された CSV ファイルでエクスポートされたロールの割り当てを示すスクリーンショット。]

### リソースの監査履歴を表示する

リソースの監査では、リソースのすべてのロール アクティビティのビューが提供されます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**Azure リソース**を参照します。
3. 監査履歴を表示するリソースを選択します。
4. **[リソースの監査]** を選択します。
5. 定義済みの日付またはカスタム範囲を使用して履歴をフィルター処理します。

    [Image: フィルターが表示されたリソース監査リストのスクリーンショット。]
6. **[監査の種類]** で **[アクティブ化 (割り当て済み + アクティブ化済み)]** を選択します。

    [Image: [監査の種類のアクティブ化] でフィルター処理されたリソース監査リストを示すスクリーンショット。]
7. **アクション** で**(アクティビティ)** を選択して、ユーザーのアクティビティの詳細を Azure リソースに表示します。

    [Image: 特定のアクションのユーザー アクティビティの詳細を示すスクリーンショット。]

### 自分の監査を表示する

私の監査を使用すると、個人の役割アクティビティを表示できます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**Azure リソース**を参照します。
3. 監査履歴を表示するリソースを選択します。
4. **[自分の監査]** を選択します。
5. 定義済みの日付またはカスタム範囲を使用して履歴をフィルター処理します。

    [Image: 現在のユーザーの監査リストを示すスクリーンショット。]

注

監査履歴へのアクセスには、少なくとも特権ロールを持つ管理者ロールが必要です。

### 承認イベントの理由、承認者、およびチケット番号を取得する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)以上としてサインインします。
2. **Entra ID**&gt;**監視と健康**&gt;**監査ログ**に移動します。
3. **Privileged** Identity Management サービスの監査イベントのみを表示するには、サービス フィルターを使用します。 **[監査ログ]** ページでは、次のことを実行できます。

    - **[状態の理由]** 列で監査イベントの理由を確認します。
    - 「ロールへのメンバーの追加要求が承認されました」イベントの **[開始者 (アクター)]** 列で承認者を確認します。

    [Image: PIM サービスの監査ログのフィルター処理を示すスクリーンショット。]
4. 監査ログ イベントを選択すると、 **[詳細]** ウィンドウの **[アクティビティ]** タブにチケット番号が表示されます。

    [Image: 監査イベントのチケット番号を示すスクリーンショット。]
5. 監査イベントの **[詳細]** ウィンドウの **[ターゲット]** タブに、要求者 (ロールをアクティブにしているユーザー) を表示できます。 Azure リソース ロールには、次の 3 種類のターゲットがあります。

    - ロール (**Type** = Role)
    - 要求者 (**タイプ** = その他)
    - 承認者 (**Type** = User)

    [Image: ターゲットの種類を確認する方法を示すスクリーンショット。]

通常、承認イベントのすぐ上のログ イベントは、完了した **ロールにメンバーを追加するための** イベントです。ここで **、開始者 (アクター)** は要求元です。 ほとんどの場合、監査の観点から承認要求で要求者を検索する必要はありません。

### 同じアクティブ化サイクルに関連するイベントを関連付ける

`CorrelationId` は、通常、1 つの要求に関連する監査ログ イベントを関連付けるために使用されます。 PIM を使用すると、複数の非同期処理操作を 1 つのアクティブ化/非アクティブ化サイクルに含めることができます。 その結果、同じアクティブ化/非アクティブ化サイクルに関連するいくつかのイベントの `CorrelationId`が異なります。

#### アクティブ化イベントの相関付け

ロールのアクティブ化中に、次の操作が非同期的に処理され、結果として複数の `CorrelationId`が生成される場合があります。

- **スケジュールされたアクティブ化**: 対象ユーザーは、将来のロールのアクティブ化をスケジュールできます。 PIM は要求を追跡し、追加のユーザー入力なしでスケジュールされた時刻にロールの割り当てを自動的に作成します。 この非同期操作では、アクティブ化時に新しい `CorrelationId` が生成されます。これは、元の要求の `CorrelationId`とは異なる場合があります。 これにより、要求とアクティブ化を `CorrelationId` で関連付けることが困難になります。
- **承認によるアクティブ化**: PIM ポリシーで承認が必要な場合、資格のあるユーザーがアクティブ化要求を作成し、指定された承認者が承認します。 PIM は、ロールを直ちに、またはユーザーのスケジュールされた開始時刻に割り当てます。 このフローは非同期であるため、 `CorrelationId` はステージによって異なる場合があります。
- まれに、システム間での要求の処理方法により、ロールのアクティブ化フロー中に `CorrelationId` が変更されることがあります。

`roleAssignmentRequestId`を使用して、これらのシナリオの 1 つのアクティブ化要求に関連するイベントを関連付けます。 `roleAssignmentRequestId` は、スケジュールされたアクティブ化や承認などの操作の非同期処理中も変わりません。

次の例Log Analyticsクエリを使用して、ロールのアクティブ化に関連する監査ログ エントリを取得します。

```Kusto
AuditLogs
| where OperationName has "Add member to role"
```

このクエリの出力を使用して、分析する必要があるイベントの `roleAssignmentRequestId` を取得します。

次の例Log Analyticsクエリを使用して、同じロールのアクティブ化に関連する監査ログ エントリを取得します。

```Kusto
let roleAssignmentRequestId = "{roleAssignmentRequestId}";
AuditLogs
| where AdditionalDetails has roleAssignmentRequestId
```

#### 非アクティブ化イベントを関連付ける

 非アクティブ化プロセス中に `CorrelationId` に記録される内容は、非アクティブ化がトリガーされた方法によって異なります。

- アクティブ化されたロールの割り当ての有効期限に基づいて非アクティブ化が自動的にトリガーされると、非アクティブ化イベントの `CorrelationId` は、アクティブ化中に使用された最新の `CorrelationId` と一致します。
- 非アクティブ化が担当者によってトリガーされた場合 (ポータルでユーザーが **非アクティブ化** を選択した場合)、 `CorrelationId` はアクティブ化フローで使用されたものとは異なります。

どちらの場合も、元のアクティブ化要求の `roleAssignmentRequestId` は、非アクティブ化の監査ログ イベントの **詳細** の下に記録されます。

次の例Log Analyticsクエリを使用して、完全なアクティブ化/非アクティブ化サイクルに関連する監査ログ エントリを取得します。

```Kusto
let roleAssignmentRequestId = "{roleAssignmentRequestId}";
let relatedCorrelationIds = AuditLogs
   | where AdditionalDetails has roleAssignmentRequestId
   | summarize makeset(CorrelationId);
AuditLogs
| where AdditionalDetails has roleAssignmentRequestId
  or CorrelationId in (relatedCorrelationIds)
```

### セッション アクティビティの表示 (プレビュー)

Session Analytics を使用して、選択したAzureサブスクリプションまたはリソース グループの ID の PIM ロールライフサイクルとAzure Bastion接続アクティビティを表示します。 ビューには、ロールのアクティブ化、Azure仮想マシンへの Bastion アクセス、ロールの非アクティブ化または有効期限が含まれます。 リソース グループの作成など、Azureリソース操作や、仮想マシン内で実行されるコマンドは表示されません。

グラフィカルな記録の場合は、[セッションの記録] を使用します。 録画には、個別のセットアップ要件と閲覧要件があります。

#### Session Analytics の前提条件

プレビュー段階の Session Analytics には、Microsoft Entra ID ガバナンス ライセンスが必要です。 [Microsoft Entra ID ガバナンス licensing fundamentals](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

監視する各Azure Bastion ホストで診断設定を構成して、Log Analytics ワークスペースに`BastionAuditLogs`を送信します。 同じテナント内のワークスペースを使用します。 Session Analytics のためにこのルーティングが必要なのは、Azure Bastion の監査ログだけです。 追加の PIM ログ ソースをワークスペースにルーティングする必要はありません。

必要な設定用ロールを使用して、Azure Bastion 監査ログ収集のセットアップを完了し、その後、Bastion のログ収集が正しく行われていることを確認します。 [セッション分析の表示] に一覧表示されている各ロールを使用して、結果を確認します。

#### Azure Bastion の監査ログ収集を設定する

Bastion 接続アクティビティを表示する前に、各ホストの宛先を構成します。 ログ収集が既に構成されている場合は、 Bastion ログ収集の検証に進みます。

既存の Log Analytics ワークスペースを使用してセットアップする場合は、次の推奨ロールを使用します。

| Resource | 推奨されるロール | ロールの割り当てスコープ |
| --- | --- | --- |
| Azure Bastion ホスト | **Monitoring Contributor** | Azure Bastion リソース。 |
| 既存のLog Analytics ワークスペース | **Monitoring Contributor** | Log Analytics ワークスペース。 |

これらは、最小限のアクセス許可ではなく、組み込みのセットアップに関する十分な推奨事項です。 カスタム ロールでは、より限定的なアクセス許可を付与できます。 [Monitoring Contributor のアクセス許可](https://learn.microsoft.com/ja-jp/azure/azure-monitor/fundamentals/roles-permissions-security#monitoring-contributor)と[Log Analytics ワークスペースのアクセス許可](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/manage-access#azure-rbac)を参照してください。

1. 同じテナント内にLog Analytics ワークスペースを作成または再利用します。 作成手順とアクセス許可については、[「Log Analytics ワークスペースを作成する」](https://learn.microsoft.com/ja-jp/azure/azure-monitor/logs/quick-create-workspace)を参照してください。
2. 監視するAzure Bastionホストごとに、[Azure Monitorの診断設定](https://learn.microsoft.com/ja-jp/azure/azure-monitor/data-collection/diagnostic-settings)に従って、ワークスペースに`BastionAuditLogs`を送信する設定 (`SendToLogAnalytics` など) を構成します。 ログ カテゴリと`MicrosoftAzureBastionAuditLogs`テーブルについては、[リソース ログAzure Bastion](https://learn.microsoft.com/ja-jp/azure/bastion/monitor-bastion-reference#resource-logs)参照してください。
3. PIM で Bastion アクティビティを表示する前に、ターゲット ワークスペース内 のホストの接続レコードを確認 します。

#### Bastion ログの収集を確認する

PIM で Bastion アクティビティを表示する前に、移行先の Log Analytics ワークスペースで **Log Analytics Reader** ロールを使用して Bastion 接続レコードを確認します。

1. [Azure portal](https://portal.azure.com) にサインインする
2. 監視対象の Bastion ホスト経由でユーザーが接続した後、ワークスペースの `MicrosoftAzureBastionAuditLogs` テーブルでその接続のレコードを確認します。 `_ResourceId`を使用して Bastion ホストを識別し、`TargetResourceId`を使用して仮想マシンを識別し、`SessionStartTime`を使用して接続時間を確認します。 列の詳細については、 [MicrosoftAzureBastionAuditLogs](https://learn.microsoft.com/ja-jp/azure/azure-monitor/reference/tables/microsoftazurebastionauditlogs) を参照してください。

    予想されるレコードが存在しない場合は、PIM で Bastion アクティビティを表示する前に、ホストの 診断設定、宛先ワークスペース、および確認する時間範囲を確認します。

ログ収集を確認したら、 セッション分析の表示に進みます。

#### セッション分析の表示

Session Analytics を表示するには、次の両方が必要です。

- 少なくとも、Microsoft Entra IDの**レポート閲覧者**ロール。
- **Azure リソースおよび Log Analytics ワークスペースの閲覧用ロール**。

ディレクトリ ロールの割り当てに資格がある場合は、Session Analytics を表示する前にアクティブ化します。 「[Microsoft Entra のアクティビティ ログの前提条件](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-access-activity-logs#prerequisites)」を参照してください。

次のAzureリソースとワークスペースの表示ロールは、一覧に示されているリソース スコープで適用されます。 これらは セットアップ ロールとは別です。

| Resource | Role | ロールの割り当てスコープ |
| --- | --- | --- |
| Log Analytics ワークスペース | **Log Analytics 閲覧者** | Log Analytics ワークスペース。 |
| Azure Bastion ホスト | **Reader** | Azure Bastion リソース。 |
| Azure 仮想マシン | **Reader** | Azure仮想マシン リソース。 |
| ネットワーク インターフェイス | **Reader** | Azure仮想マシンのネットワーク インターフェイス。 |
| 仮想ネットワーク | **Reader** | 該当する場合は、ピアリングされた仮想ネットワークを含む、関連する仮想ネットワーク。 |

1. [Azure portal](https://portal.azure.com) にサインインする
2. **[Privileged Identity Management]** を開き、**[Azure リソース]** を選択し、アクティビティを表示する Azure サブスクリプションまたはリソース グループを選択します。
3. [ **アクティビティ**] で、[ **Session Analytics (プレビュー)**] を選択します。
4. **日付範囲**を使用するか、ID、ロール、またはスコープで検索して、表示するアクティビティを見つけます。

    [Image: スコープ、開始時刻と終了時刻、およびフィルター処理コントロールを使用したロールのアクティブ化を示す Session Analytics のスクリーンショット。]
5. ID 情報、アクティブ化されたロール、スコープ、スコープの種類、開始時刻と終了時刻を表示します。 **[更新]** を選択して結果を再読み込みします。

### Azure Bastionセッションの記録を表示する (プレビュー)

セッション記録を使用して、選択したスコープ内の記録が有効なAzure Bastionホストを検索し、そのグラフィカル記録を開きます。

#### セッション記録の前提条件

- プレビューの PIM セッション記録ビューには、Microsoft Entra ID ガバナンス ライセンスが必要です。 [Microsoft Entra ID ガバナンス licensing fundamentals](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。
- Azure Bastionは、セッション記録とストレージが構成された **Premium** SKU を使用する必要があります。 セットアップとストレージの要件については、「[Bastion セッションを記録する](https://learn.microsoft.com/ja-jp/azure/bastion/session-recording)」の内容に従ってください。
- Azure Bastionで記録を表示または一覧表示するには、**ストレージ BLOB データ閲覧者**ロールが必要です。 表示要件については、 [Bastion 記録ガイド](https://learn.microsoft.com/ja-jp/azure/bastion/session-recording#prerequisites) に従ってください。

#### Azure Bastion記録のサポート

記録が有効なAzure Bastion Premium ホストは、そのホスト経由の RDP 接続と SSH 接続を記録します。 マイ アクセスから開始された接続だけでなく、ホスト経由のすべての接続を記録します。 次の表は、グラフィカル記録でサポートされている接続とサポートされていない接続の組み合わせをまとめたものです。

| プロトコル | Authentication | Client | グラフィカルな記録 |
| --- | --- | --- | --- |
| **SSH** | Microsoft Entra IDまたはその他のサポートされている SSH 認証。 | Azure ポータル (ブラウザー)。 | Supported. |
| **RDP** | Microsoft Entra ID以外の認証がサポートされています。 | Azure ポータル (ブラウザー)。 | Supported. |
| **RDP** | Microsoft Entra ID。 | Azure ポータル (ブラウザー)。 | Microsoft Entra ID RDP と同時にはサポートされていません。 |
| **RDP または SSH** | 任意の認証方法。 | ネイティブ クライアント。 | サポートされていません。 |

記録要件の接続方法を選択する場合は、次の表を使用します。 記録のセットアップと考慮事項については、「 [Bastion セッションを記録する](https://learn.microsoft.com/ja-jp/azure/bastion/session-recording)」を参照してください。 Microsoft Entra接続の要件については、「[Azure BastionのMicrosoft Entra ID認証を構成する」](https://learn.microsoft.com/ja-jp/azure/bastion/bastion-entra-id-authentication)を参照してください。

#### セッション記録 (プレビュー)

記録のセットアップが完了したら、PIM ビューを使用してホストを特定し、その記録を開きます。

1. [Azure portal](https://portal.azure.com) にサインインする
2. **[Privileged Identity Management]** を開き、**[Azure リソース]** を選択します。 スコープ セレクターを使用して、記録を表示**するAzure Bastion ホストを含むサブスクリプションまたはリソース グループ**を選択します。
3. [ **アクティビティ**] で、[ **セッション記録 (プレビュー)**] を選択します。

    [Image: 記録が有効になっている Azure Bastion ホストを一覧表示したセッション記録のスクリーンショット。]
4. Bastion ホストを選択して、Bastion エクスペリエンスでそのレコーディングを開きます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/concept-pim-for-app-roles"} -->
## アプリ ロールのPrivileged Identity Management (プレビュー) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/concept-pim-for-app-roles
- Summary: アプリ ロールの Microsoft Entra Privileged Identity Management (PIM) が、適格な割り当てと Just-In-Time アクティブ化を提供する方法について説明します。

アプリ ロールのMicrosoft Entra Privileged Identity Management (PIM) を使用すると、アプリケーション定義ロールへの適格な割り当てとアクティブな割り当てを管理できます。 アプリ ロールの PIM はプレビュー段階です。

### Overview

アプリ ロールを使用すると、アプリケーション所有者は、認可の決定を行うためにアプリケーションが使用するロールを定義することができます。 アプリ ロールの PIM を使用すると、管理者はアクティブな割り当てではなく、適格なアプリ ロールの割り当てを作成できます。 割り当て担当者は、ロールを使用する必要がある場合に適格な割り当てをアクティブ化し、完了したら非アクティブ化します。

アプリ ロール用 PIM では、Microsoft Entra ロール用 PIM や Azure リソース用 PIM と同様のポリシーを使用できます。 アプリ ロールのアクティブ化の承認を要求したり、多要素認証 (MFA) を適用したり、正当な理由を要求したり、最大アクティブ化時間を制限したりできます。

Note

アプリ ロールの PIM (プレビュー) をプレビューするには、**Microsoft 365 E7** ライセンス プランが必要です。 エージェントとエージェント ID は、プレビュー段階で対象となるアプリ ロールの割り当てを受け取ることができます。 機能は変更される可能性があり、ライセンス要件はまだ発表されていません。 既存の割り当て管理のアクセス許可は変更されません。

### アプリ ロールの PIM とは

アプリ ロールの PIM は、Microsoft Entra ロールの PIM、Azure リソースの PIM、グループの PIM と共に、Microsoft Entra Privileged Identity Managementの一部です。 PIM の割り当てポリシーとアクティブ化ポリシーは、アプリケーションによって定義されたロールに適用されます。

アプリ ロールに PIM を使用すると、他の PIM プロバイダーで使用するポリシーと同様のポリシーを使用できます。アクティブ化の承認を要求し、認証を要求し、正当な理由を要求し、最大アクティブ化時間を制限します。 また、各アプリ ロールの割り当て期間と通知を構成することもできます。

PIM は、既存のアプリ ロールへのアクセスを管理します。 アプリケーションは、各ロールが割り当てられた人に許可する操作を引き続き定義します。

ロールの定義の詳細については、[「アプリケーションにアプリ ロールを追加し、トークンで受け取る」](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps)を参照してください。

### 適格なアプリ ロールとアクティブなアプリ ロールの割り当て

割り当ての種類は、割り当て先がアプリ ロールを使用する前にアクティブ化する必要があるかどうかを決定します。

- **適格**: ロールを割り当てられたユーザーが、ロールを使用するために、1 つまたは複数のアクションを実行する必要があるロールの割り当て。 割り当て先にロールの利用資格がある場合は、必要なときにロールをアクティブ化できます。
- **アクティブ**: ロールを使用する前に、担当者が PIM を通じてロールをアクティブ化する必要がないロールの割り当て。

資格のある担当者は、ロールの設定に従って、限られた期間、アプリ ロールをアクティブ化します。 これらの設定に応じて、ライセンス認証には、認証、業務上の正当な理由、チケット情報、または指定された承認者からの承認が必要な場合があります。

割り当て設定では、適格な割り当てとアクティブな割り当てを永続的にするか、期限切れにする必要があるかを制御します。 割り当てを延長または更新すると、割り当ての期間が変更されます。ロールをアクティブにすると、適格な割り当て先がそれを使用できます。

プレビュー中、ユーザー、グループ、エージェント、およびエージェント ID は、適格なアプリ ロールの割り当てを受けることができます。

ユーザー、グループ、およびワークロード ID は、PIM を介してアクティブなアプリ ロールの割り当てを受け取ることができます。

グループに対象となるアプリ ロールの割り当てがある場合、対象となる各グループ メンバーは自分でアプリ ロールをアクティブ化します。 アクティブ化は、グループ全体またはその他のメンバーではなく、要求するユーザーに適用されます。

### アプリ ロールとロール クレーム

アプリ ロールは、サービス、アプリ、または API を表すアプリケーションの登録で定義します。 アプリケーションでは、トークン内の `roles` クレームを使用して、認可の決定を行うことができます。

シナリオに応じて、アプリ ロールは、アプリケーションに対して発行されたさまざまなトークンに表示されます。 ユーザーをサインインさせるアプリケーションの場合、ロール クレームは ID トークンに含まれます。 アプリケーションが API を呼び出すと、その API のアクセス トークンにロール クレームが含まれます。

PIM は、割り当てとアクティブ化のライフサイクルを提供します。 アプリケーションはロール クレームを使用して、その機能へのアクセスを認可します。

アクティブ化が完了した後、アプリケーションで、アクティブ化されたアプリ ロールを反映した新しいトークンを取得する必要があります。 もう一度サインインする必要があるかどうかは、アプリケーションによって異なります。

非アクティブ化または期限切れの場合、既に発行されているトークンまたは既存のアプリケーション セッションが自動的に無効化されません。 アプリケーション アクセスは、トークンの有効期間とアプリケーションのセッションと承認の動作に応じて継続する可能性があります。

### アプリ ロールのライフサイクルを管理する

アプリ ロール タスク ガイドを使用して、ライフサイクルの各部分を管理します。

- [PIM (プレビュー) でアプリ ロールを割り当てます](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-assign)。
- [PIM (プレビュー) でアプリ ロールをアクティブ化および非アクティブ化](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-activate)します。
- [PIM (プレビュー) でアプリ ロール要求を承認または拒否](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-approval-workflow)します。
- [PIM (プレビュー) でアプリ ロールの割り当てを延長または更新します](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-renew-extend)。
- [PIM (プレビュー) でアプリ ロール設定を構成します](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-settings)。
- [PIM (プレビュー) でアプリ ロールの監査履歴を表示](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-audit)します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/concept-pim-for-groups"} -->
## グループ向けの特権アイデンティティ管理 (PIM) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/concept-pim-for-groups
- Summary: グループ向けの Microsoft Entra Privileged Identity Management (PIM) を管理する方法。

### 概要

Microsoft Entra ID では、グループ向けの Privileged Identity Management (PIM) を使用して、グループの Just-In-Time メンバーシップと所有権をユーザーに付与できます。 グループを使用すると、Microsoft Entra ロール、Azure ロール、Azure SQL、Azure Key Vault、Intune、その他のアプリケーション ロール、サードパーティ アプリケーションなど、さまざまなシナリオへのアクセスを制御できます。

### グループ向けの PIM とは

PIM for Groups は Microsoft Entra Privileged Identity Management の一部であり、Microsoft Entra ロール用の PIM と Azure リソース用の PIM と共に、PIM for Groups を使用すると、ユーザーは Microsoft Entra セキュリティ グループまたは Microsoft 365 グループの所有権またはメンバーシップをアクティブ化できます。 グループを使用して、Microsoft Entra ロール、Azure ロール、Azure SQL、Azure Key Vault、Intune、その他のアプリケーション ロール、サードパーティアプリケーションなどのさまざまなシナリオへのアクセスを管理できます。

グループ用の PIM では、Microsoft Entra ロール用の PIM や Azure リソース用の PIM で使うものと同様のポリシーを使用できます。メンバーシップまたは所有権のアクティブ化に対する承認の要求、多要素認証 (MFA) の適用、正当な理由の要求、最大アクティブ化時間の制限などを行うことができます。 グループ向けの PIM の各グループには、メンバーシップのアクティブ化用とグループ内の所有権のアクティブ化用の 2 つのポリシーがあります。 2023 年 1 月まで、グループの PIM 機能は "特権アクセス グループ" と呼ばれていました。

注

Microsoft Entra ロールへの昇格に使われるグループの場合、資格のあるメンバーの割り当てに対して承認プロセスを要求することをお勧めします。 承認なしでアクティブ化できる割り当ては、ユーザーの資格情報をリセットし、そのユーザーに代わって割り当てをアクティブ化できる可能性がある、特権の低い管理者からのセキュリティ リスクに対して脆弱になる可能性があります。

ロールの昇格に使用されるグループが [ロール割り当て可能](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/groups-concept)として作成されていることを確認します。 ロールを割り当て可能なグループのメンバーと所有者の資格情報を変更するには、少なくとも特権認証管理者ロールを割り当てる必要があります。

### グループと所有権無効化のためのPIM

Microsoft Entra ID では、グループの最後の (アクティブな) 所有者を削除することはできません。 たとえば、アクティブな所有者 A と資格のある所有者 B を持つグループがあるとします。ユーザー B が PIM で所有権をアクティブ化した後、後でユーザー A がグループまたはテナントから削除された場合、ユーザー B の所有権の非アクティブ化は成功しません。

PIM は、ユーザー B の所有権を最大 30 日間非アクティブ化しようとします。 別のアクティブな所有者 C がグループに追加されると、非アクティブ化は成功します。 非アクティブ化が 30 日後に失敗した場合、PIM はユーザー B の所有権の非アクティブ化の試行を停止し、ユーザー B は引き続きアクティブな所有者になります。

### Microsoft Entra のロール割り当て可能なグループとは

Microsoft Entra ID を使用すると、Microsoft Entra セキュリティ グループまたは Microsoft 365 グループを Microsoft Entra ロールに割り当てることができます。 これは、ロール割り当て可能として作成されたグループでのみ可能です。

Microsoft Entra ロール割り当て可能グループの詳細については、「[Microsoft Entra ID でロールを割り当て可能なグループを作成する](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/groups-create-eligible)」を参照してください。

ロール割り当て可能なグループは、ロール割り当て不可能なグループと比較して、追加の保護の恩恵を受けます。

- **ロール割り当て可能なグループ** - このグループは、全体管理者、特権ロール管理者、またはグループ所有者のみが管理できます。 また、他のユーザーは、資格のあるメンバーやアクティブ化していない所有者を含め、グループのメンバーと所有者の資格情報を変更することはできません。 この機能を利用することで、管理者が要求と承認の手順を行わずに高い特権ロールに昇格するのを防ぎます。
- 役割**を割り当てできないグループ** (さまざまな Microsoft Entra ロール) は、Exchange 管理者、グループ管理者、ユーザー管理者など、これらのグループを管理できます。 また、さまざまな Microsoft Entra ロールによって、認証管理者、ヘルプデスク管理者、ユーザー管理者など、グループの (アクティブな) メンバーであるユーザーの資格情報を変更できます。

Microsoft Entra の組み込みロールとそのアクセス許可の詳細については、「[Microsoft Entra の組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)」を参照してください。

Microsoft Entra ロール割り当て可能なグループ機能は、Microsoft Entra Privileged Identity Management (Microsoft Entra PIM) の一部ではありません。 ライセンスの詳細については、「 [Microsoft Entra ID ガバナンス licensing fundamentals」を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### ロール割り当て可能なグループとグループ向けの PIM の関係

Microsoft Entra ID のグループは、ロール割り当て可能またはロール割り当て不可として分類できます。 さらに、グループ向けの Microsoft Entra Privileged Identity Management (PIM) で使用するために、どのグループも有効または無効にすることができます。 これらは、グループの独立したプロパティです。 グループの PIM では、任意の Microsoft Entra セキュリティ グループと任意の Microsoft 365 グループ (動的メンバーシップ グループとオンプレミス環境から同期されたグループを除く) を有効にすることができます。 グループは、グループ向けの PIM で有効にするためにロール割り当て可能なグループである必要はありません。

グループに Microsoft Entra のロールを割り当てるには、そのグループがロール割り当て可能である必要があります。 Microsoft Entra ロールをグループに割り当てるつもりはなく、グループが機密性の高いリソースにアクセスできる場合でも、グループをロール割り当て可能として作成することを検討することをお勧めします。 ロール割り当て可能なグループにすると、保護が強化されるためです。上記のセクション「Microsoft Entra ロール割り当て可能グループとは」を参照してください。

重要

2023 年 1 月までは、すべての特権アクセス グループ (このグループ向け PIM 機能の旧称) をロール割り当て可能なグループにする必要がありました。 この制限は現在削除されています。 そのため、PIM でテナントごとに 500 を超えるグループを有効にできるようになりましたが、ロール割り当て可能なグループは最大 500 個までです。

### ユーザーのグループを Microsoft Entra ロールの対象にする

ユーザーのグループを Microsoft Entra ロールの対象にするには、次の 2 つの方法があります。

1. グループに対してユーザーのアクティブな割り当てを行ってから、そのグループをアクティブ化の対象としてロールに割り当てます。
2. グループに対してロールのアクティブな割り当てを行い、グループ メンバーシップの対象となるユーザーを割り当てます。

SharePoint、Exchange、または Microsoft Purview ポータルのアクセス許可を持つ Microsoft Entra ロールへの Just-In-Time アクセス権を持つユーザーのグループ (Exchange 管理者ロールなど) を提供するには、グループに対するユーザーのアクティブな割り当てを行い、アクティブ化の対象としてグループをロールに割り当てる必要があります (上記のオプション 1)。 ロールへのグループのアクティブな割り当てを行い、代わりにグループ メンバーシップの対象となるユーザーを割り当てる場合は、ロールのすべてのアクセス許可がアクティブ化され、使用できる状態になるまでにかなりの時間がかかる場合があります。

言い換えると、アクティブ化の遅延を回避するには、PIM for Groups ではなく [Microsoft Entra ロールに PIM](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-add-role-to-user) を使用して、SharePoint、Exchange、または Microsoft Purview ポータルへの Just-In-Time アクセスを提供します。 詳細については、「 [PIM でのロールのアクティブ化後に SharePoint または OneDrive にアクセスするときのエラー」](https://learn.microsoft.com/ja-jp/sharepoint/troubleshoot/administration/access-denied-to-pim-user-accounts)を参照してください。

### 特権的なアイデンティティ管理とグループのネスト

Microsoft Entra ID では、役割が割り当てられるグループの中に他のグループを入れ子にすることはできません。 詳細については、「[Microsoft Entra グループを使用してロールの割り当てを管理する](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/groups-concept)」をご覧ください。 これはアクティブなメンバーシップに適用されます。1 つのグループを、ロール割り当て可能な別のグループのアクティブなメンバーにすることはできません。

いずれかのグループがロール割り当て可能な場合でも、1 つのグループを別のグループの適格なメンバーにすることができます。

ユーザーがグループ A のアクティブなメンバーであり、グループ A がグループ B の対象メンバーである場合、このユーザーはグループ B のメンバーシップをアクティブにできます。このアクティブ化は、アクティブ化を要求したユーザーに対してのみ行われます。グループ A 全体がグループ B のアクティブ メンバーになるという意味ではありません。

### Privileged Identity Management とアプリのプロビジョニング

グループが [アプリ のプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/)用に構成されている場合、グループ メンバーシップのアクティブ化により、SCIM プロトコルを使用してアプリケーションへのグループ メンバーシップ (および以前にプロビジョニングされていない場合はユーザー アカウント自体) のプロビジョニングがトリガーされます。

PIM でグループ メンバーシップがアクティブ化された直後にプロビジョニングをトリガーする機能があります。 プロビジョニングの構成は、アプリケーションによって異なります。 一般に、少なくとも 2 つのグループをアプリケーションに割り当てることをお勧めします。 アプリケーション内のロールの数に応じて、追加の "特権グループ" を定義することを選択できます。

| グループ | 目的 | メンバー | グループのメンバーシップ | アプリケーションで割り当てられたロール |
| --- | --- | --- | --- | --- |
| 全ユーザーグループ | アプリケーションへのアクセスを必要とするすべてのユーザーが、常にアプリケーションにプロビジョニングされるようにします。 | アプリケーションにアクセスする必要があるすべてのユーザー。 | アクティブ | 権限なし、または権限の低いロール |
| 特権グループ | アプリケーションの特権役割へのジャストインタイムアクセスを提供します。 | アプリケーション内の特権ロールに、ジャスト イン タイム アクセスする必要があるユーザー。 | 適格 | 特権ロール |

**重要な考慮事項**

- ユーザーがアプリケーションにプロビジョニングされるまでにかかる時間
    - Microsoft Entra ID において、Privileged Identity Management (PIM) を使用してグループ メンバーシップをアクティブ化することなく、ユーザーをグループに追加する場合:
        - グループ メンバーシップは、次の同期サイクルの間に、アプリケーションでプロビジョニングされます。 同期サイクルは 40 分ごとに実行されます。
    - ユーザーが Microsoft Entra PIM でグループ メンバーシップをアクティブにするとき:
        - グループ メンバーシップは 2 から 10 分で設定されます。 一度に行われる要求の数が多い場合、10 秒あたり 5 要求に調整されます。
        - 特定のアプリケーションのグループ メンバーシップをアクティブにしようとするユーザーのうち、10 秒の期間内の最初の 5 人については、2 から 10 分以内にアプリケーションでグループ メンバーシップがプロビジョニングされます。
        - 特定のアプリケーションのグループ メンバーシップをアクティブにしようとするユーザーのうち、10 秒の期間内の 6 人目以降については、次の同期サイクルの間にアプリケーションでグループ メンバーシップがプロビジョニングされます。 同期サイクルは 40 分ごとに実行されます。 エンタープライズアプリケーションごとにスロットリングの制限が設けられています。
- ユーザーがターゲット アプリケーションで必要なグループにアクセスできない場合は、PIM ログとプロビジョニング ログを確認して、グループ メンバーシップが正常に更新されたことを確認します。 ターゲット アプリケーションの設計方法によっては、グループ メンバーシップがアプリケーションで有効になるには、追加の時間がかかる場合があります。
- [Azure Monitor を](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-log-analytics)使用すると、エラーのアラートを作成できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/groups-activate-roles"} -->
## Privileged Identity Management でグループのメンバーシップまたは所有権をアクティブにする - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-activate-roles
- Summary: Microsoft Entra Privileged Identity Management (PIM) を使用して、対象となるグループのメンバーシップまたは所有権をアクティブ化する方法について説明します。

Microsoft Entra ID で Privileged Identity Management (PIM) を使用して、グループの Just-In-Time メンバーシップまたは Just-In-Time 所有権を持つことができます。

この記事は、PIM でグループ メンバーシップまたは所有権をアクティブにする資格のあるメンバーまたは所有者を対象としています。

グループのメンバーシップまたは所有権をアクティブ化に使用するポータルを選択します。

### アクティブ化と非アクティブ化について理解する

重要

グループのメンバーシップまたは所有権がアクティブ化されると、アクティブな割り当てが、Microsoft Entra PIM によって一時的に追加されます。 Microsoft Entra PIM は、アクティブな割り当て (グループのメンバーまたは所有者としてのユーザーの追加) を数秒で作成します。 非アクティブ化 (手動またはアクティブ化時間の有効期限) が発生すると、Microsoft Entra PIM はユーザーのグループ メンバーシップまたは所有権も数秒以内に削除します。

アプリケーションは、グループ メンバーシップに基づいてユーザーにアクセスを提供する場合があります。 状況によっては、ユーザーがグループに追加されたか、グループから削除されたという事実がアプリケーション アクセスにすぐに反映されない場合があります。 アプリケーションが以前にユーザーがグループのメンバーではないという事実をキャッシュした場合、ユーザーがアプリケーションに再度アクセスしようとすると、アクセスが提供されない可能性があります。 同様に、アプリケーションが以前にユーザーがグループのメンバーであるという事実をキャッシュした場合、グループ メンバーシップが非アクティブ化されても、ユーザーは引き続きアクセスできる可能性があります。 特定の状況は、アプリケーションのアーキテクチャによって異なります。 一部のアプリケーションでは、サインアウトしてサインインし直すのが、アクセスの追加または削除に役立つ場合があります。

### グループと所有権無効化のためのPIM

Microsoft Entra ID では、グループの最後の (アクティブな) 所有者を削除することはできません。 たとえば、アクティブな所有者 A と資格のある所有者 B を持つグループがあるとします。ユーザー B が PIM で所有権をアクティブ化した後、後でユーザー A がグループまたはテナントから削除された場合、ユーザー B の所有権の非アクティブ化は成功しません。

PIM は、ユーザー B の所有権を最大 30 日間非アクティブ化しようとします。 別のアクティブな所有者 C がグループに追加されると、非アクティブ化は成功します。 非アクティブ化が 30 日後に失敗した場合、PIM はユーザー B の所有権の非アクティブ化の試行を停止し、ユーザー B は引き続きアクティブな所有者になります。

::: zone pivot="my-access"

### 「マイ アクセス」ポータルでグループのメンバーシップまたは所有権をアクティブ化する

[マイ アクセス](https://learn.microsoft.com/ja-jp/entra/id-governance/my-access-portal-overview) ポータルの**マイ アクセス**にある [**ロール**](https://aka.ms/pim/roles)を使用して、対象となるグループのメンバーシップまたは所有権をアクティブ化します。

マイ アクセス ポータルを使用したグループ メンバーシップと所有権のアクティブ化はプレビュー段階です。 既存の適格な割り当てをアクティブ化して、サインインしている ID の一時的なメンバーシップまたは所有権を取得します。

1. 対象となるグループの割り当てがあるテナントの[マイ アクセス ポータル](https://myaccess.microsoft.com)にサインインしてください。
2. **マイ アクセス**で、[**ロール**](https://aka.ms/pim/roles)を選択し、**グループ**を選択します。
3. 該当するグループを見つけ、タスクに必要な適格なメンバーシップまたは所有権の割り当てを選択します。

    [Image: 対象となるグループ メンバーシップの割り当てとそのアクティブ化アクションを示す [マイ アクセス グループ] のスクリーンショット。]
4. メンバーシップまたは所有権の割り当てについて表示されているアクティブ化の詳細を確認し、アクティブ化に必要な要件をすべて満たしてください。
5. **[アクティブ化]** を選択して、アクティブ化要求を送信します。 承認が必要な場合は、承認を待ってからグループ アクセスを使用します。

所有権の非アクティブ化に関する制限は、[マイ アクセス ポータル](https://learn.microsoft.com/ja-jp/entra/id-governance/my-access-portal-overview)を通じて所有権をアクティブ化する場合にも適用されます。

### マイ アクセスで保留中の要求を表示および取り消す

保留中のメンバーシップまたは所有権のアクティブ化が不要になった場合は、マイ アクセス ポータルで要求をキャンセルします。

1. [ **マイ アクセス**] で 、[ [**ロール**](https://aka.ms/pim/roles)] を選択し、[ **グループ**] を選択します。
2. [ **割り当ての状態** ] ドロップダウンで、[ **保留中**] を選択します。
3. 不要になったメンバーシップ、または所有権の要求を見つけ、**キャンセル**を選択します。

::: zone-end

::: zone pivot="entra-admin-center"

### ロールを有効化する

グループ メンバーシップまたは所有権を取得する必要がある場合は、PIM の **[自分のロール** ] ナビゲーション オプションを使用してアクティブ化を要求できます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**自分の役割**&gt;**グループ**の順に選択します。

    注

    この [短いリンク](https://aka.ms/pim) を使用して、[自分の **ロール** ] ページを直接開くこともできます。
3. **的確な割り当て**ブレードで、適格なメンバーシップまたは所有権を持つグループのリストを確認します。

    [Image: 対象となるメンバーシップまたは所有権を持つグループの一覧のスクリーンショット。]
4. 有効にしたい対象の割り当てで、**アクティブ化**を選択してください。
5. グループの設定によっては、多要素認証または別の形式の資格情報の入力を求められる場合があります。
6. 必要に応じて、カスタムのアクティブ化開始時刻を指定します。 メンバーシップまたは所有権は、選択した時間が経過した後にのみアクティブになります。
7. グループの設定によっては、アクティブ化の正当な理由が必要になる場合があります。 必要に応じて、[ **理由** ] ボックスに理由を入力します。

    [Image: [理由] ボックスに理由を入力する場所のスクリーンショット。]
8. **[アクティブ化] を選択します**。

ロールでアクティブ化に [承認が必要な](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-approval-workflow) 場合は、要求が承認待ちであることを通知する Azure 通知がブラウザーの右上隅に表示されます。

### 要求の状態を表示する

保留中のアクティブ化要求の状態を表示することができます。 要求が他のユーザーの承認を受ける場合に重要です。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**マイ リクエスト**&gt;**不ループ**の順に選択します。
3. 要求の一覧を確認します。

    [Image: 要求の一覧を確認する場所のスクリーンショット。]

### 保留中の要求をキャンセルする

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**マイ リクエスト**&gt;**不ループ**の順に選択します。

    [Image: キャンセルする要求を選択する場所のスクリーンショット。]
3. 取り消す要求については、[キャンセル] を選択 **します**。

**[キャンセル**] を選択すると、要求は取り消されます。 ロールをもう一度アクティブにするには、新しいアクティブ化要求を送信する必要があります。

::: zone-end
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/groups-approval-workflow"} -->
## グループのメンバーと所有者のアクティブ化要求を承認する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-approval-workflow
- Summary: Microsoft Entra Privileged Identity Management (PIM) で、グループ メンバーと所有者のアクティブ化要求を承認する方法について説明します。

### 概要

Privileged Identity Management (PIM) と Microsoft Entra ID を使うと、グループのメンバーシップと所有権のアクティブ化には承認を必須とするように構成できます。 Microsoft Entra 組織のユーザーまたはグループを、代理承認者として選ぶこともできます。

グループごとに 2 人以上の承認者を選択します。 代理承認者は、要求を承認するまでに 24 時間あります。 要求が 24 時間以内に承認されない場合、有資格ユーザーは新しい要求を再送信する必要があります。 24 時間の承認時間枠は構成できません。

この記事の手順に従って、グループのメンバーシップまたは所有権の申請を承認または拒否してください。

### 保留中の要求を表示する

Azure リソース ロール要求が、代理承認者であるあなたの承認を待っている状態になると、あなたに電子メール通知が届きます。 保留中の要求は、Privileged Identity Management で表示できます。

1. 承認者として設定されているユーザーとして [Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。
2. **ID ガバナンス**&gt;**特権 ID 管理**&gt;**要求を承認**&gt;**グループ**を参照します。
3. **[ロールのアクティブ化に関する要求]** セクションに、承認が保留中の要求の一覧が表示されます。

    [Image: ロールのアクティブ化に関する要求を示すスクリーンショット。]

### 要求の承認

注意

承認者は、自分のロールのアクティブ化要求を承認できません。 さらに、サービス プリンシパルは要求の承認を許可されません。

1. 承認する要求を見つけて選択し、 **[承認]** を選択します。
2. **[理由]** ボックスに、業務上の正当な理由を入力します。
3. **[確認]** を選択します。 この承認によって、Azure 通知が生成されます。

    [Image: 承認によって生成される Azure 通知のスクリーンショット。]

### 要求を拒否する

1. 拒否する要求を見つけて選択し、 **[拒否]** を選択します。
2. **[理由]** ボックスに、業務上の正当な理由を入力します。
3. **[確認]** を選択します。 この拒否によって、Azure 通知が生成されます。

### ワークフロー通知

ワークフロー通知に関するいくつかの情報を次に示します。

- 承認者は、グループ割り当ての要求のレビューが保留中とき、メールで通知を受け取ります。 電子メール通知には、承認者が承認または拒否できる、要求への直接リンクが含まれています。
- 要求は、承認または拒否した最初の承認者によって解決されます。
- 承認者が要求に応答すると、すべての承認者にその動作が通知されます。

注意

管理者は、承認されたユーザーをアクティブにしないほうがよいと考えた場合、Privileged Identity Management でアクティブなグループ割り当てを削除できます。 リソース管理者は、承認者でない限り、保留中の要求の通知を受け取りません。 ただし、Privileged Identity Management で保留中の要求を表示することにより、すべてのユーザーの保留中の要求を表示およびキャンセルできます。

### トラブルシューティング

トラブルシューティングのヒントをこちらに示します。

#### ロールをアクティブにした後、アクセス許可が付与されない

Privileged Identity Management でロールをアクティブ化しても、アクティブ化が、特権ロールを必要とするすべてのポータルに直ちには伝播されない可能性があります。 場合によっては、変更が伝達されても、ポータルにおける Web キャッシュが原因で、変更がすぐに有効にならないことがあります。

アクティブ化が遅れている場合:

1. Microsoft Entra 管理センターからサインアウトし、再度サインインします。
2. Privileged Identity Management で、自分がそのロールのメンバーとして一覧表示されていることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/groups-assign-member-owner"} -->
## Privileged Identity Management でグループの資格を割り当てる - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-assign-member-owner
- Summary: Privileged Identity Management でグループの資格を割り当てる方法について説明します。

### 概要

Microsoft Entra ID では、Privileged Identity Management (PIM) を使って、グループ内の Just-In-Time メンバーシップまたはグループの Just-In-Time 所有権を管理できます。

メンバーシップまたは所有権を割り当てると、割り当ては次のようになります。

- 5 分未満の期間は割り当てることができません。
- 割り当てられてから 5 分以内に削除することはできません。

注

グループの PIM のメンバーシップまたは所有権の対象となるすべてのユーザーは、Microsoft Entra ID P2 または Microsoft Entra ID ガバナンス ライセンスを持っている必要があります。 詳細については、「 [Privileged Identity Management を使用するためのライセンス要件」を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### Permissions

MICROSOFT ENTRA PIM でグループ メンバーシップまたは所有権を管理するには、適切なアクセス許可が必要です。

- ロール割り当て可能なグループの所有権を管理するには、特権ロール管理者やグローバル管理者などの`microsoft.directory/groupsAssignableToRoles/owners/update`アクセス許可を持つMicrosoft Entra ロールが必要です。または、グループのアクティブな所有者である必要があります。
- ロール割り当て可能なグループのメンバーシップを管理するには、特権ロール管理者やグローバル管理者などの`microsoft.directory/groupsAssignableToRoles/members/update`アクセス許可を持つMicrosoft Entra ロールが必要です。または、グループのアクティブな所有者である必要があります。
- ロールが割り当てできないグループの所有権を管理するには、グループ管理者や ID ガバナンス管理者などの`microsoft.directory/groups/owners/update`アクセス許可を持つMicrosoft Entra ロールが必要です。または、グループのアクティブな所有者である必要があります。
- ロールが割り当てできないグループのメンバーシップを管理するには、グループ管理者や ID ガバナンス管理者などの`microsoft.directory/groups/members/update`アクセス許可を持つMicrosoft Entra ロールが必要です。または、グループのアクティブな所有者である必要があります。

管理者のロールの割り当ては、ディレクトリ レベルまたは管理単位レベルでスコープを設定できます。 組み込みロールとカスタム Microsoft Entra ロールがサポートされています。

Privileged Identity Managementでは、`microsoft.directory/groups.security/`または`microsoft.directory/groups.unified/`で始まるアクセス許可はサポートされていません。 代わりに、 `microsoft.directory/groups/` で始まるアクセス許可を使用してください。

Privileged Identity Managementは、制限付き管理管理単位 (RMAU) のグループをサポートしていません。

### グループの所有者またはメンバーを割り当てる

ユーザーをグループの資格のあるメンバーまたは所有者にするには、次の手順に従います。

注

管理者とグループ所有者は、グループ エクスペリエンスやその他のインターフェイスを使用してグループを管理し、MICROSOFT ENTRA PIM で行われた変更をオーバーライドできます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**Groups** を参照します。
3. ここでは、グループの PIM で既に有効になっているグループを表示できます。

    [Image: PIM for Groups が既に有効になっているグループを表示する場所のスクリーンショット。]
4. 管理する必要があるグループを選びます。
5. **割り当て**を選択します。
6. **[対象の割り当て**] ブレードと **[アクティブな割り当て**] ブレードを使用して、選択したグループの既存のメンバーシップまたは所有権の割り当てを確認します。

    [Image: 選択したグループの既存のメンバーシップまたは所有権の割り当てを確認する場所のスクリーンショット。]
7. [ **割り当ての追加] を選択します**。
8. [ **ロールの選択**] で、[ **メンバー** ] と **[所有者** ] を選択してメンバーシップまたは所有権を割り当てます。
9. グループに対する資格を与えるメンバーまたは所有者を選びます。

    [Image: グループの対象にするメンバーまたは所有者を選択する場所のスクリーンショット。]
10. [ **次へ**] を選択します。
11. [ **割り当ての種類** ] ボックスの一覧で、[ **対象]** または **[アクティブ**] を選択します。 Privileged Identity Management には、割り当ての種類が 2 つあります。

    - 資格のある割り当てでは、メンバーまたは所有者はロールを使用するためにアクティベーションを行う必要があります。 アクティブ化では、多要素認証 (MFA) の提供、業務上の正当な理由の提供、または指定された承認者への承認の要求が必要になる場合もあります。

    重要

    Microsoft Entra ロールへの昇格に使われるグループの場合、資格のあるメンバーの割り当てに対して承認プロセスを要求することをお勧めします。 承認せずにアクティブ化できる割り当てでは、アクセス許可を持つ別の管理者が対象ユーザーのパスワードをリセットしてしまうというセキュリティリスクに対して脆弱なままである可能性があります。

    - アクティブな割り当てでは、メンバーはロールを使うためにアクティブ化を実行する必要はありません。 アクティブとして割り当てられたメンバーや所有者は、常にロールに関連付けられた特権を持ちます。
12. 割り当てが永続的である (永続的に適格または永続的に割り当てられる) 場合は、[ **永続的** ] チェック ボックスをオンにします。 グループの設定によっては、チェック ボックスが表示されない場合や編集できない場合があります。 詳細については、「 [Privileged Identity Management」の「グループの PIM 設定の構成」を](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-role-settings#assignment-duration) 参照してください。

    [Image: 割り当ての追加の設定を構成する場所のスクリーンショット。]
13. **割り当て**を選択します。

### アクティブなメンバーシップまたは所有権の割り当てを適格な割り当てに変換する (プレビュー)

強化された **割り当て** エクスペリエンスを使用して、選択したアクティブなグループ メンバーシップまたは所有権の割り当てを適格な割り当てに変更します。 このエクスペリエンスはプレビュー段階であり、ロールアウト中です。

[必要なアクセス許可](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals#privileged-identity-management)とGroups 向け PIM のライセンス要件は引き続き適用されます。

1. Microsoft Entra 管理センター に [必要なアクセス許可](https://entra.microsoft.com) でサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**Groups** を参照します。
3. 管理するグループを選択します。
4. **[割り当て]** を開き、**[アクティブな割り当て]** を選択します。
5. 変換するメンバーシップまたは所有権の割り当てを選択し、[ **割り当ての管理]** を選択します。
6. 割り当ての種類を **対象** に変更し、変更を保存します。
7. **適格な割り当て**を確認して、選択したメンバーシップまたは所有権の割り当てが適格であることを確認します。

ユーザーは、使用する必要がある場合、[対象のグループ メンバーシップまたは所有権をアクティブ化](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-activate-roles)する必要があります。

### 既存のロールの割り当てを更新または削除する

既存のロールの割り当てを更新または削除するには、次の手順を実行します。

注

管理者とグループ所有者は、グループ エクスペリエンスやその他のインターフェイスを使用してグループを管理し、MICROSOFT ENTRA PIM で行われた変更をオーバーライドできます。

1. [必要なアクセス許可](https://entra.microsoft.com)を持つロールでMicrosoft Entra 管理センターにサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**Groups** を参照します。
3. ここでは、グループの PIM で既に有効になっているグループを表示できます。

    [Image: PIM for Groups が既に有効になっているグループを表示する場所のスクリーンショット。]
4. 管理する必要があるグループを選びます。
5. **割り当て**を選択します。
6. **[対象の割り当て**] ブレードと **[アクティブな割り当て**] ブレードを使用して、選択したグループの既存のメンバーシップまたは所有権の割り当てを確認します。

    [Image: 選択したグループの既存のメンバーシップまたは所有権の割り当てを確認する場所のスクリーンショット。]
7. [ **更新** ] または **[削除] を** 選択して、メンバーシップまたは所有権の割り当てを更新または削除します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/groups-audit"} -->
## Privileged Identity Management でのグループ割り当ての監査アクティビティ履歴 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-audit
- Summary: Privileged Identity Management (PIM) でグループ割り当てのアクティビティと監査アクティビティ履歴を表示します。

### 概要

Privileged Identity Management (PIM) で組織のグループを操作する場合は、Microsoft Entra グループ メンバーシップまたは所有権の変更に関するアクティビティ、アクティブ化、監査履歴を表示できます。

注

組織で、[Azure Lighthouse](https://learn.microsoft.com/ja-jp/azure/lighthouse/overview) を使用するサービス プロバイダーに管理機能を外部委託している場合、そのサービス プロバイダーによって承認されているロールの割り当てはここに表示されません。

Privileged Identity Management でグループの監査履歴を表示するには、以下の手順を実行します。

### リソースの監査履歴を表示する

**リソース監査** を使用すると、PIM のグループに関連付けられているすべてのアクティビティを表示できます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**Groups** を参照します。
3. 監査履歴を表示するグループを選びます。
4. **[リソースの監査]** を選択します。

    [Image: リソース監査を選択する場所のスクリーンショット。]
5. 定義済みの日付またはカスタムの範囲を使用して履歴をフィルターします。

### 自分の監査を表示する

**[自分の監査]** には、PIM のグループに対する個人のロール アクティビティが表示されます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**Groups** を参照します。
3. 監査履歴を表示するグループを選びます。
4. **[自分の監査]** を選択します。

    [Image: [My audit] を選択する場所のスクリーンショット。]
5. 定義済みの日付またはカスタムの範囲を使用して履歴をフィルターします。

### 同じアクティブ化サイクルに関連するイベントを関連付ける

`CorrelationId` は、通常、1 つの要求に関連する監査ログ イベントを関連付けるために使用されます。 PIM を使用すると、複数の非同期処理操作を 1 つのアクティブ化/非アクティブ化サイクルに含めることができます。 その結果、同じアクティブ化/非アクティブ化サイクルに関連するいくつかのイベントの `CorrelationId`が異なります。

#### アクティブ化イベントを相関付ける

グループ メンバーシップ/所有権のアクティブ化中に、次の操作が非同期的に処理され、結果として複数の `CorrelationId`が生成される場合があります。

- **アクティブ化のスケジュール**: 対象ユーザーは、将来の時点でグループ メンバーシップ/所有権をアクティブ化するようにスケジュールできます。 PIM は要求を追跡し、追加のユーザー入力なしで、スケジュールされた時刻にグループ メンバーシップまたは所有権の割り当てを自動的に作成します。 この非同期操作では、アクティブ化時に新しい `CorrelationId` が生成されます。これは、元の要求の `CorrelationId`とは異なる場合があります。 これにより、`CorrelationId` による要求とアクティブ化の関連付けが困難になります。
- **承認によるアクティブ化**: PIM ポリシーで承認が必要な場合、資格のあるユーザーがアクティブ化要求を作成し、指定された承認者が承認します。 その後、PIM は、グループ メンバーシップまたは所有権を直ちに、またはユーザーのスケジュールされた開始時刻に割り当てます。 このフローは非同期であるため、 `CorrelationId` はステージによって異なる場合があります。
- まれに、システム間での要求の処理方法により、グループ メンバーシップ/所有権のアクティブ化フロー中に `CorrelationId` が変更されることがあります。

`roleAssignmentRequestId`を使用して、これらのシナリオの 1 つのアクティブ化要求に関連するイベントを関連付けます。 `roleAssignmentRequestId` は、スケジュールされたアクティブ化や承認などの操作の非同期処理中も変わりません。

次の例Log Analyticsクエリを使用して、グループ メンバーシップ/所有権のアクティブ化に関連する監査ログ エントリを取得します。

```Kusto
AuditLogs
| where OperationName has "Add member to role"
```

このクエリの出力を使用して、分析する必要があるイベントの `roleAssignmentRequestId` を取得します。

次の例Log Analyticsクエリを使用して、同じグループ メンバーシップ/所有権のアクティブ化に関連する監査ログ エントリを取得します。

```Kusto
let roleAssignmentRequestId = "{roleAssignmentRequestId}";
AuditLogs
| where AdditionalDetails has roleAssignmentRequestId
```

#### 非アクティブ化イベントを関連付ける

`CorrelationId` 非アクティブ化プロセス中にログに記録される内容は、非アクティブ化がトリガーされた方法によって異なります。

- アクティブ化されたグループ メンバーシップまたは所有権の割り当ての有効期限に基づいて非アクティブ化が自動的にトリガーされると、非アクティブ化イベントの `CorrelationId` は、アクティブ化中に使用された最新の `CorrelationId` と一致します。
- 非アクティブ化が担当者によってトリガーされた場合 (ポータルでユーザーが **非アクティブ化** を選択した場合)、 `CorrelationId` はアクティブ化フローで使用されたものとは異なります。

どちらの場合も、元のアクティブ化要求の `roleAssignmentRequestId` は、非アクティブ化の監査ログ イベントの **詳細** の下に記録されます。

次の例Log Analyticsクエリを使用して、完全なアクティブ化/非アクティブ化サイクルに関連する監査ログ エントリを取得します。

```Kusto
let roleAssignmentRequestId = "{roleAssignmentRequestId}";
let relatedCorrelationIds = AuditLogs
   | where AdditionalDetails has roleAssignmentRequestId
   | summarize makeset(CorrelationId);
AuditLogs
| where AdditionalDetails has roleAssignmentRequestId
  or CorrelationId in (relatedCorrelationIds)
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/groups-discover-groups"} -->
## グループ向けの特権アイデンティティ管理 (PIM) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-discover-groups
- Summary: グループ向けの Microsoft Entra Privileged Identity Management (PIM) を管理する方法。

### 概要

Microsoft Entra ID では、グループ向けの Privileged Identity Management (PIM) を使用して、グループの Just-In-Time メンバーシップと所有権をユーザーに付与できます。 グループを使用すると、Microsoft Entra ロール、Azure ロール、Azure SQL、Azure Key Vault、Intune、その他のアプリケーション ロール、サードパーティ アプリケーションなど、さまざまなシナリオへのアクセスを制御できます。

### グループ向けの PIM とは

PIM for Groups は Microsoft Entra Privileged Identity Management の一部であり、Microsoft Entra ロール用の PIM と Azure リソース用の PIM と共に、PIM for Groups を使用すると、ユーザーは Microsoft Entra セキュリティ グループまたは Microsoft 365 グループの所有権またはメンバーシップをアクティブ化できます。 グループを使用して、Microsoft Entra ロール、Azure ロール、Azure SQL、Azure Key Vault、Intune、その他のアプリケーション ロール、サードパーティアプリケーションなどのさまざまなシナリオへのアクセスを管理できます。

グループ用の PIM では、Microsoft Entra ロール用の PIM や Azure リソース用の PIM で使うものと同様のポリシーを使用できます。メンバーシップまたは所有権のアクティブ化に対する承認の要求、多要素認証 (MFA) の適用、正当な理由の要求、最大アクティブ化時間の制限などを行うことができます。 グループ向けの PIM の各グループには、メンバーシップのアクティブ化用とグループ内の所有権のアクティブ化用の 2 つのポリシーがあります。 2023 年 1 月まで、グループの PIM 機能は "特権アクセス グループ" と呼ばれていました。

注

Microsoft Entra ロールへの昇格に使われるグループの場合、資格のあるメンバーの割り当てに対して承認プロセスを要求することをお勧めします。 承認なしでアクティブ化できる割り当ては、ユーザーの資格情報をリセットし、そのユーザーに代わって割り当てをアクティブ化できる可能性がある、特権の低い管理者からのセキュリティ リスクに対して脆弱になる可能性があります。

ロールの昇格に使用されるグループが [ロール割り当て可能](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/groups-concept)として作成されていることを確認します。 ロールを割り当て可能なグループのメンバーと所有者の資格情報を変更するには、少なくとも特権認証管理者ロールを割り当てる必要があります。

### グループと所有権無効化のためのPIM

Microsoft Entra ID では、グループの最後の (アクティブな) 所有者を削除することはできません。 たとえば、アクティブな所有者 A と資格のある所有者 B を持つグループがあるとします。ユーザー B が PIM で所有権をアクティブ化した後、後でユーザー A がグループまたはテナントから削除された場合、ユーザー B の所有権の非アクティブ化は成功しません。

PIM は、ユーザー B の所有権を最大 30 日間非アクティブ化しようとします。 別のアクティブな所有者 C がグループに追加されると、非アクティブ化は成功します。 非アクティブ化が 30 日後に失敗した場合、PIM はユーザー B の所有権の非アクティブ化の試行を停止し、ユーザー B は引き続きアクティブな所有者になります。

### Microsoft Entra のロール割り当て可能なグループとは

Microsoft Entra ID を使用すると、Microsoft Entra セキュリティ グループまたは Microsoft 365 グループを Microsoft Entra ロールに割り当てることができます。 これは、ロール割り当て可能として作成されたグループでのみ可能です。

Microsoft Entra ロール割り当て可能グループの詳細については、「[Microsoft Entra ID でロールを割り当て可能なグループを作成する](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/groups-create-eligible)」を参照してください。

ロール割り当て可能なグループは、ロール割り当て不可能なグループと比較して、追加の保護の恩恵を受けます。

- **ロール割り当て可能なグループ** - このグループは、全体管理者、特権ロール管理者、またはグループ所有者のみが管理できます。 また、他のユーザーは、資格のあるメンバーやアクティブ化していない所有者を含め、グループのメンバーと所有者の資格情報を変更することはできません。 この機能を利用することで、管理者が要求と承認の手順を行わずに高い特権ロールに昇格するのを防ぎます。
- 役割**を割り当てできないグループ** (さまざまな Microsoft Entra ロール) は、Exchange 管理者、グループ管理者、ユーザー管理者など、これらのグループを管理できます。 また、さまざまな Microsoft Entra ロールによって、認証管理者、ヘルプデスク管理者、ユーザー管理者など、グループの (アクティブな) メンバーであるユーザーの資格情報を変更できます。

Microsoft Entra の組み込みロールとそのアクセス許可の詳細については、「[Microsoft Entra の組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)」を参照してください。

Microsoft Entra ロール割り当て可能なグループ機能は、Microsoft Entra Privileged Identity Management (Microsoft Entra PIM) の一部ではありません。 ライセンスの詳細については、「 [Microsoft Entra ID ガバナンス licensing fundamentals」を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### ロール割り当て可能なグループとグループ向けの PIM の関係

Microsoft Entra ID のグループは、ロール割り当て可能またはロール割り当て不可として分類できます。 さらに、グループ向けの Microsoft Entra Privileged Identity Management (PIM) で使用するために、どのグループも有効または無効にすることができます。 これらは、グループの独立したプロパティです。 グループの PIM では、任意の Microsoft Entra セキュリティ グループと任意の Microsoft 365 グループ (動的メンバーシップ グループとオンプレミス環境から同期されたグループを除く) を有効にすることができます。 グループは、グループ向けの PIM で有効にするためにロール割り当て可能なグループである必要はありません。

グループに Microsoft Entra のロールを割り当てるには、そのグループがロール割り当て可能である必要があります。 Microsoft Entra ロールをグループに割り当てるつもりはなく、グループが機密性の高いリソースにアクセスできる場合でも、グループをロール割り当て可能として作成することを検討することをお勧めします。 ロール割り当て可能なグループにすると、保護が強化されるためです。上記のセクション「Microsoft Entra ロール割り当て可能グループとは」を参照してください。

重要

2023 年 1 月までは、すべての特権アクセス グループ (このグループ向け PIM 機能の旧称) をロール割り当て可能なグループにする必要がありました。 この制限は現在削除されています。 そのため、PIM でテナントごとに 500 を超えるグループを有効にできるようになりましたが、ロール割り当て可能なグループは最大 500 個までです。

### ユーザーのグループを Microsoft Entra ロールの対象にする

ユーザーのグループを Microsoft Entra ロールの対象にするには、次の 2 つの方法があります。

1. グループに対してユーザーのアクティブな割り当てを行ってから、そのグループをアクティブ化の対象としてロールに割り当てます。
2. グループに対してロールのアクティブな割り当てを行い、グループ メンバーシップの対象となるユーザーを割り当てます。

SharePoint、Exchange、または Microsoft Purview ポータルのアクセス許可を持つ Microsoft Entra ロールへの Just-In-Time アクセス権を持つユーザーのグループ (Exchange 管理者ロールなど) を提供するには、グループに対するユーザーのアクティブな割り当てを行い、アクティブ化の対象としてグループをロールに割り当てる必要があります (上記のオプション 1)。 ロールへのグループのアクティブな割り当てを行い、代わりにグループ メンバーシップの対象となるユーザーを割り当てる場合は、ロールのすべてのアクセス許可がアクティブ化され、使用できる状態になるまでにかなりの時間がかかる場合があります。

言い換えると、アクティブ化の遅延を回避するには、PIM for Groups ではなく [Microsoft Entra ロールに PIM](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-add-role-to-user) を使用して、SharePoint、Exchange、または Microsoft Purview ポータルへの Just-In-Time アクセスを提供します。 詳細については、「 [PIM でのロールのアクティブ化後に SharePoint または OneDrive にアクセスするときのエラー」](https://learn.microsoft.com/ja-jp/sharepoint/troubleshoot/administration/access-denied-to-pim-user-accounts)を参照してください。

### 特権的なアイデンティティ管理とグループのネスト

Microsoft Entra ID では、役割が割り当てられるグループの中に他のグループを入れ子にすることはできません。 詳細については、「[Microsoft Entra グループを使用してロールの割り当てを管理する](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/groups-concept)」をご覧ください。 これはアクティブなメンバーシップに適用されます。1 つのグループを、ロール割り当て可能な別のグループのアクティブなメンバーにすることはできません。

いずれかのグループがロール割り当て可能な場合でも、1 つのグループを別のグループの適格なメンバーにすることができます。

ユーザーがグループ A のアクティブなメンバーであり、グループ A がグループ B の対象メンバーである場合、このユーザーはグループ B のメンバーシップをアクティブにできます。このアクティブ化は、アクティブ化を要求したユーザーに対してのみ行われます。グループ A 全体がグループ B のアクティブ メンバーになるという意味ではありません。

### Privileged Identity Management とアプリのプロビジョニング

グループが [アプリ のプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/)用に構成されている場合、グループ メンバーシップのアクティブ化により、SCIM プロトコルを使用してアプリケーションへのグループ メンバーシップ (および以前にプロビジョニングされていない場合はユーザー アカウント自体) のプロビジョニングがトリガーされます。

PIM でグループ メンバーシップがアクティブ化された直後にプロビジョニングをトリガーする機能があります。 プロビジョニングの構成は、アプリケーションによって異なります。 一般に、少なくとも 2 つのグループをアプリケーションに割り当てることをお勧めします。 アプリケーション内のロールの数に応じて、追加の "特権グループ" を定義することを選択できます。

| グループ | 目的 | メンバー | グループのメンバーシップ | アプリケーションで割り当てられたロール |
| --- | --- | --- | --- | --- |
| 全ユーザーグループ | アプリケーションへのアクセスを必要とするすべてのユーザーが、常にアプリケーションにプロビジョニングされるようにします。 | アプリケーションにアクセスする必要があるすべてのユーザー。 | アクティブ | 権限なし、または権限の低いロール |
| 特権グループ | アプリケーションの特権役割へのジャストインタイムアクセスを提供します。 | アプリケーション内の特権ロールに、ジャスト イン タイム アクセスする必要があるユーザー。 | 適格 | 特権ロール |

**重要な考慮事項**

- ユーザーがアプリケーションにプロビジョニングされるまでにかかる時間
    - Microsoft Entra ID において、Privileged Identity Management (PIM) を使用してグループ メンバーシップをアクティブ化することなく、ユーザーをグループに追加する場合:
        - グループ メンバーシップは、次の同期サイクルの間に、アプリケーションでプロビジョニングされます。 同期サイクルは 40 分ごとに実行されます。
    - ユーザーが Microsoft Entra PIM でグループ メンバーシップをアクティブにするとき:
        - グループ メンバーシップは 2 から 10 分で設定されます。 一度に行われる要求の数が多い場合、10 秒あたり 5 要求に調整されます。
        - 特定のアプリケーションのグループ メンバーシップをアクティブにしようとするユーザーのうち、10 秒の期間内の最初の 5 人については、2 から 10 分以内にアプリケーションでグループ メンバーシップがプロビジョニングされます。
        - 特定のアプリケーションのグループ メンバーシップをアクティブにしようとするユーザーのうち、10 秒の期間内の 6 人目以降については、次の同期サイクルの間にアプリケーションでグループ メンバーシップがプロビジョニングされます。 同期サイクルは 40 分ごとに実行されます。 エンタープライズアプリケーションごとにスロットリングの制限が設けられています。
- ユーザーがターゲット アプリケーションで必要なグループにアクセスできない場合は、PIM ログとプロビジョニング ログを確認して、グループ メンバーシップが正常に更新されたことを確認します。 ターゲット アプリケーションの設計方法によっては、グループ メンバーシップがアプリケーションで有効になるには、追加の時間がかかる場合があります。
- [Azure Monitor を](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-log-analytics)使用すると、エラーのアラートを作成できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/groups-renew-extend"} -->
## グループ割り当ての PIM を延長または更新する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-renew-extend
- Summary: グループ割り当ての PIM を延長または更新する方法について説明します。

### 概要

Microsoft Entra ID の Privileged Identity Management (PIM) には、グループのメンバーシップと所有権へのアクセスと割り当てのライフサイクルを管理するためのコントロールが用意されています。 管理者は、グループのメンバーシップと所有権の開始と終了の日時プロパティを割り当てることができます。 割り当ての終了日時が近づくと、Privileged Identity Management は、影響を受けるユーザーまたはグループに電子メール通知を送信します。 適切なアクセスが維持されることを保証するためにリソースの管理者にも電子メール通知を送信します。 アクセスが延長されなかった場合でも、割り当てを更新して、最大 30 日間、期限切れの状態のままで表示できます。

### 延長および更新できるのは誰ですか

グループを管理するアクセス許可を持つユーザーのみが、期限付きのグループ メンバーシップまたは所有権の割り当てを延長または更新できます。 担当者は、有効期限が近づいている割り当ての延長を要求し、既に期限切れの割り当てを更新するよう要求できます。

- ロール割り当て可能なグループの所有権を管理するには、特権ロール管理者やグローバル管理者などの`microsoft.directory/groupsAssignableToRoles/owners/update`アクセス許可を持つMicrosoft Entra ロールが必要です。または、グループのアクティブな所有者である必要があります。
- ロール割り当て可能なグループのメンバーシップを管理するには、特権ロール管理者やグローバル管理者などの`microsoft.directory/groupsAssignableToRoles/members/update`アクセス許可を持つMicrosoft Entra ロールが必要です。または、グループのアクティブな所有者である必要があります。
- ロールが割り当てできないグループの所有権を管理するには、グループ管理者や ID ガバナンス管理者などの`microsoft.directory/groups/owners/update`アクセス許可を持つMicrosoft Entra ロールが必要です。または、グループのアクティブな所有者である必要があります。
- ロールが割り当てできないグループのメンバーシップを管理するには、グループ管理者や ID ガバナンス管理者などの`microsoft.directory/groups/members/update`アクセス許可を持つMicrosoft Entra ロールが必要です。または、グループのアクティブな所有者である必要があります。

管理者のロールの割り当ては、ディレクトリ レベルまたは管理単位レベルでスコープを設定できます。 組み込みロールとカスタム Microsoft Entra ロールがサポートされています。

Privileged Identity Managementでは、`microsoft.directory/groups.security/`または`microsoft.directory/groups.unified/`で始まるアクセス許可はサポートされていません。 代わりに、 `microsoft.directory/groups/` で始まるアクセス許可を使用してください。

Privileged Identity Managementは、制限付き管理管理単位 (RMAU) のグループをサポートしていません。

注

管理者とグループ所有者は、グループ エクスペリエンスやその他のインターフェイスを使用してグループを管理し、MICROSOFT ENTRA PIM で行われた変更をオーバーライドできます。

### 通知の送信タイミング

Privileged Identity Management から、期限切れになるグループの PIM の割り当ての管理者および影響を受けるユーザーに電子メール通知が送信されます。

- 有効期限切れ前の 14 日以内
- 有効期限の切れる前日
- 割り当ての有効期限が切れたとき

管理者は、ユーザーまたはグループが期限が迫っているか期限切れになっている割り当ての延長または更新を要求したときに通知を受信します。 1 人の管理者が要求を解決すると、すべての管理者と要求元のユーザーにその承認または拒否が通知されます。

### グループの割り当てを延長する

次の手順で、グループのメンバーシップまたは所有権の割り当ての延長または更新の要求、解決、または管理のプロセスの概要を示します。

#### 有効期限が切れた割り当ての自動延長

グループのメンバーシップまたは所有権が割り当てられているユーザーは、グループの **[割り当て]** ページにある **[対象]** または **[アクティブ]** タブから直接、有効期限が迫っているグループの割り当てを延長できます。 ユーザーまたはグループは、14 日以内に期限切れになる対象およびアクティブの割り当ての延長を要求できます。

[Image: 有効期限が迫っている割り当てを自動延長する場所を示すスクリーンショット。]

割り当て終了日時が 14 日以内になると、 **[延長]** コマンドが使用できるようになります。 グループ割り当ての延長を要求するには、 **[延長]** を選択して、要求フォームを開きます。

[Image: [理由] ボックスと詳細を含む、グループの割り当てを延長するペインの場所を示すスクリーンショット。]

注

拡張機能が必要な理由と、拡張機能を付与する必要がある期間 (この情報がある場合) の詳細を含めます。

管理者は、延長要求の確認を求めるメール通知を受信します。 延長の要求が既に送信されている場合は、Azure の通知がポータルに表示されます。

要求の状態の表示またはキャンセルを行うには、グループの割り当ての **[保留中の要求]** ページを開きます。

[Image: キャンセルするためのリンクを表示する [保留中のリクエスト] ページのスクリーンショット。]

#### 管理者が承認した拡張機能

ユーザーまたはグループがグループの割り当ての延長を求める要求を送信すると、管理者は、元の割り当ての詳細と要求の理由を含む電子メール通知を受信します。 通知には、管理者が要求を承認または拒否するための直接リンクが含まれています。

管理者は、電子メールからのリンクに従うだけでなく、Privileged Identity Management 管理ポータルに移動し、左側のウィンドウで [要求の承認] を選択することで **、要求を承認** または拒否できます。

[Image: 承認または拒否する要求とリンクを一覧表示する [要求の承認] ページのスクリーンショット。]

管理者が **[承認** ] または **[拒否**] を選択すると、要求の詳細と、監査ログの業務上の正当な理由を提供するフィールドが表示されます。

[Image: [要求元の理由]、[割り当ての種類]、[開始時刻]、[終了時刻]、[理由] を含むグループの割り当て要求を承認する場所を示すスクリーンショット。]

リソース管理者は、グループの割り当ての延長を求める要求を承認するとき、新しい開始日、終了日、および割り当ての種類を選択できます。 管理者が特定のタスク を完了するためのアクセス制限 を指定する (たとえば 1 日だけ延長する) 場合は、割り当ての種類の変更が必要になることがあります。 この例では、管理者は、割り当ての種類を**有資格**から**アクティブ**に変更できます。 つまり、アクティブ化の必要がないアクセスを要求者に提供できます。

#### 管理者による延長

グループに割り当てられているユーザーがグループの割り当ての延長を要求しない場合、管理者がユーザーの代わりに割り当てを延長できます。 グループ割り当ての管理拡張機能では承認は必要ありませんが、割り当てが延長された後、他のすべての管理者に通知が送信されます。

グループの割り当てを延長するには、Privileged Identity Management の割り当てビューを参照します。 延長する必要がある割り当てを探します。 そして、[アクション] 列の**延長**をクリックします。

[Image: 延長するためのリンクが付いた対象グループ割り当てが一覧表示されている [割り当て] ページのスクリーンショット。]

### グループの割り当てを更新する

有効期限が切れたグループの割り当てを更新するプロセスは、延長の要求のプロセスと概念上は似ていますが、異なります。 割り当てと管理者は、次の手順を使用して、必要な場合に有効期限が切れた割り当てへのアクセスを更新できます。

#### 自己更新

リソースにアクセスできなくなったユーザーは、最大 30 日間分の有効期限が切れた割り当て履歴にアクセスできます。 これを行うには、左側のペインで **[自分のロール]** を参照し、 **[Expired assignments](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/期限切れの割り当て)** タブを選択します。

割り当ての一覧には、**対象の割り当て**が既定で表示されます。 [対象] と [アクティブ] の割り当てを切り替えるには、ドロップダウン メニューを使用します。

一覧のいずれかのグループの割り当ての更新を要求するには、 **[更新]** アクションを選択します。 そして、要求の理由を入力します。 リソース管理者が承認または拒否を決定するのに役立つ他のコンテキストや業務上の正当な理由に加えて、期間を提供すると便利です。

要求が送信されると、リソース管理者に、グループの割り当てを更新するための保留中の要求が通知されます。

#### 管理者による承認

リソース管理者は、メール通知内のリンクから更新要求にアクセスできます。または Microsoft Entra 管理センター から Privileged Identity Management にアクセスし、左側のペインの **[申請の承認]** を選んでアクセスできます。

管理者が **[承認]** または **[拒否]** を選択すると、要求の詳細が、監査ログ用の業務上の正当な理由を入力するフィールドと共に表示されます。

リソース管理者は、グループの割り当てを更新を求める要求を承認するとき、新しい開始日、終了日、および割り当ての種類を入力する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/groups-role-settings"} -->
## グループの PIM 設定を構成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-role-settings
- Summary: グループの PIM の設定を構成する方法について説明します 。

### 概要

Microsoft Entra ID のグループ向け Privileged Identity Management (PIM) では、ロール設定によりメンバーシップまたは所有権の割り当てプロパティが定義されます。 これらのプロパティには、多要素認証とアクティブ化の承認要件、割り当ての最大期間、通知設定が含まれます。 この記事では、ロール設定を構成し、承認ワークフローを設定して、特権を昇格させる要求を承認または拒否できるユーザーを指定する方法を説明します。

PIM ポリシーを管理するには、次のアクセス許可が必要です。 ロール割り当て可能なグループの場合は、特権ロール管理者やグローバル管理者など、`microsoft.directory/groupsAssignableToRoles/owners/update`と`microsoft.directory/groupsAssignableToRoles/members/update`のアクセス許可を持つMicrosoft Entra ロールが必要です。または、グループのアクティブな所有者である必要があります。 ロールを割り当てできないグループの場合は、グループ管理者や ID ガバナンス管理者などの`microsoft.directory/groups/owners/update`と`microsoft.directory/groups/members/update`のアクセス許可を持つMicrosoft Entra ロールが必要です。または、グループのアクティブな所有者である必要があります。 管理者のロールの割り当ては、ディレクトリ レベルまたは管理単位レベルでスコープを設定できます。 組み込みロールとカスタム Microsoft Entra ロールがサポートされています。

PIM ポリシーを読み取るために、次のアクセス許可が必要です。 ロール割り当て可能なグループの場合は、特権ロール管理者やグローバル管理者などの`microsoft.directory/groupsAssignableToRoles/owners/update`または`microsoft.directory/groupsAssignableToRoles/members/update`のアクセス許可を持つMicrosoft Entraロールが必要です。または、グループのアクティブまたは有資格の所有者であるか、グループのアクティブまたは有資格のメンバーである必要があります。 ロールを割り当てできないグループの場合は、グループ管理者や ID ガバナンス管理者などの`microsoft.directory/groups/owners/update`と`microsoft.directory/groups/members/update`のアクセス許可を持つMicrosoft Entra ロールが必要です。または、グループのアクティブまたは有資格の所有者であるか、グループのアクティブまたは適格なメンバーである必要があります。 管理者のロールの割り当ては、ディレクトリ レベルまたは管理単位レベルでスコープを設定できます。 組み込みロールとカスタム Microsoft Entra ロールがサポートされています。

Privileged Identity Managementでは、`microsoft.directory/groups.security/`または`microsoft.directory/groups.unified/`で始まるアクセス許可はサポートされていません。 代わりに、 `microsoft.directory/groups/` で始まるアクセス許可を使用してください。

Privileged Identity Managementは、制限付き管理管理単位 (RMAU) のグループをサポートしていません。

注

管理者とグループ所有者は、グループ エクスペリエンスやその他のインターフェイスを使用してグループを管理し、MICROSOFT ENTRA PIM で行われた変更をオーバーライドできます。

ロール設定は、ロールとグループごとに定義されます。 同じグループの同じロール (メンバーまたは所有者) に対するすべての割り当ては、同じロール設定に従います。 あるグループのロール設定は、別のグループのロール設定とは独立しています。 あるロール (メンバー) のロール設定は、別のロール (メンバー) のロール設定とは独立しています。

### ロール設定を更新する

グループ ロールの設定を開くには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**Groups** を参照します。
3. ロール設定を構成するグループを選択します。
4. [ **設定] を選択します**。
5. ロール設定を構成する必要があるロールを選択します。 オプションは **[メンバー]** または **[所有者] です**。

    [Image: ロール設定を構成する必要があるロールを選択する場所を示すスクリーンショット。]
6. 現在のロール設定を確認します。
7. [ **編集] を** 選択してロール設定を更新します。

    [Image: [編集] を選択してロール設定を更新する場所を示すスクリーンショット。]
8. [ **更新] を**選択します。

### ロールの設定

このセクションでは、ロール設定のオプションについて説明します。

#### アクティブ化の最大期間

**[アクティブ化の最大期間**] スライダーを使用して、ロールの割り当てのアクティブ化要求が期限切れになる前にアクティブなままになる最大時間 (時間単位) を設定します。 1 から 24 時間の範囲の値を指定できます。

#### アクティブ化の際に多要素認証を要求する

ロールの資格を持つユーザーに対して、アクティブにする前に Microsoft Entra ID の多要素認証機能を使うことで、自分が誰であるかを証明するように要求することができます。 多要素認証は、データやアプリケーションへのアクセスを保護するのに役立ちます。 第 2 の形式の認証を使用して、別のセキュリティのレイヤーが提供されます。

ユーザーは、強力な資格情報で認証を行った場合、またはこのセッションで以前に多要素認証を提供した場合には、多要素認証を求められないことがあります。 目的がユーザーにアクティブ化時に認証を提供させることである場合は、Microsoft Entra 条件付きアクセス認証コンテキストを「アクティブ化時に要求」し、[認証強度](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings#on-activation-require-azure-ad-conditional-access-authentication-context)と共に使用することができます。

ユーザーはアクティブ化の際に、マシンへのサインインに使用した方法とは異なる方法を使用して認証する必要があります。 たとえば、ユーザーが Windows Hello for Business を使用してマシンにサインインする場合は、[ **アクティブ化時] を使用し、Microsoft Entra 条件付きアクセス認証コンテキスト** と **認証強度** を要求して、ユーザーがロールをアクティブ化するときに Microsoft Authenticator でパスワードなしのサインインを行うことを要求できます。

この例では、ユーザーは Microsoft Authenticator によるパスワードレス サインインを 1 回提供した後は、このセッションでの次のアクティブ化は別の認証なしで行うことができます。 Microsoft Authenticator でのパスワードレス サインインは、既にトークンの一部になっています。

すべてのユーザーに対して Microsoft Entra ID で多要素認証機能を有効にします。 詳細については、「 [Microsoft Entra 多要素認証の展開を計画](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-getstarted)する」を参照してください。

#### アクティブ化の際に、Microsoft Entra 条件付きアクセス認証コンテキストを要求する

ロールの資格を持つユーザーに条件付きアクセス ポリシーの要件を満たすことを要求できます。 たとえば、認証強度を通じて適用される特定の認証方法を使用すること、Intune 準拠デバイスからロールを昇格させること、使用条件に準拠することなどをユーザーに要求できます。

この要件を適用するには、条件付きアクセス認証コンテキストを作成します。

1. この認証コンテキストの要件を適用する条件付きアクセス ポリシーを構成します。

    条件付きアクセス ポリシーのスコープには、すべてのユーザーまたはグループ メンバーシップ/所有権の対象ユーザーを含める必要があります。 認証コンテキストとグループを対象とする条件付きアクセス ポリシーを同時に作成しないでください。 アクティブ化中は、ユーザーにはまだグループ メンバーシップがないため、条件付きアクセス ポリシーは適用されません。
2. ロールの PIM 設定で認証コンテキストを構成します。

    [Image: [ロールの編集] 設定 - [メンバー] ページを示すスクリーンショット。]

PIM 設定で **[アクティブ化時に Microsoft Entra 条件付きアクセス認証コンテキストの要求]** が構成されている場合、条件付きアクセス ポリシーは、ユーザーがアクセス要件を満たすために必要な条件を定義します。

つまり、条件付きアクセス管理者やセキュリティ管理者など、条件付きアクセス ポリシーを管理する権限を持つセキュリティ プリンシパルは、要件の変更や削除を行ったり、資格のあるユーザーがグループのメンバーシップ/所有権をアクティブ化するのをブロックしたりすることができます。 条件付きアクセス ポリシーを管理できるセキュリティ プリンシパルは、高度な特権を持つと見なし、それに応じて保護する必要があります。

PIM 設定で認証コンテキストを構成する前に、認証コンテキストの条件付きアクセス ポリシーを作成して有効にします。 バックアップ保護メカニズムとして、PIM 設定で構成された認証コンテキストを対象とする条件付きアクセス ポリシーがテナント内に存在しない場合、グループ メンバーシップ/所有権のアクティブ化時に、Microsoft Entra ID の多要素認証機能が [\[アクティブ化時に多要素認証を必要とする](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-role-settings#on-activation-require-multifactor-authentication) ] 設定が設定されている必要があります。

このバックアップ保護メカニズムは、構成ミスによって、条件付きアクセス ポリシーの作成前に PIM 設定が更新された場合にのみ、保護するように設計されています。 条件付きアクセス ポリシーがオフになっている、レポート専用モードになっている、または資格を持つユーザーがポリシーから除外されている場合、このバックアップ保護メカニズムはトリガーされません。

すべてのグループ メンバーシップまたは所有権のアクティブ化に対して再認証を適用するには、**セッション制御**の下でサインイン頻度を **[毎回**] に設定して、認証コンテキストを対象とする条件付きアクセス ポリシーを構成します。 これにより、ユーザーがアクティブなセッションを持っていても、グループ メンバーシップまたは所有権をアクティブ化するたびに再認証する必要があります。

[Image: Microsoft Entra 条件付きアクセス認証コンテキスト オプションが選択されている [ロール設定の編集] ページを示すスクリーンショット。]

ユーザーが 1 回のアクティブ化を再認証すると、10 分のウィンドウが適用されます。 ユーザーがこのウィンドウ内で別の資格のあるメンバーシップまたは所有権をアクティブ化した場合、再認証を求めるメッセージは表示されません。 10 分間の期間は、Microsoft Entra ロール、Azure リソース ロール、グループの PIM に適用されます。

ユーザーが認証コンテキストで構成された対象のグループ メンバーシップまたは所有権をアクティブ化すると、"条件付きアクセス ポリシーが有効になっており、追加の検証が必要になる場合があります。 クリックして続行します。"その後、ユーザーは、条件付きアクセス ポリシーで定義されている再認証を完了するようにリダイレクトされます。

[Image: 追加の検証を必要とする条件付きアクセス ポリシー バナーが表示された [ロールのアクティブ化] ページを示すスクリーンショット。]

**アクティブ化時には、Microsoft Entra 条件付きアクセス認証コンテキスト**の設定で、ユーザーがグループ メンバーシップ/所有権をアクティブ化するときに満たす必要がある認証コンテキスト要件を定義します。 グループのメンバーシップ/所有権がアクティブ化された後、ユーザーが別のブラウザ セッション、デバイス、または場所を使用して、グループのメンバーシップ/所有権を使用することは妨げられません。

たとえば、ユーザーは Intune 準拠デバイスを使用してグループのメンバーシップ/所有権をアクティブ化できます。 ロールがアクティブ化された後、Intune 非準拠の別のデバイスから同じユーザー アカウントにサインインし、そこから以前にアクティブ化されたグループのメンバーシップ/所有権を使用できます。

このような状況を防ぐために、条件付きアクセス ポリシーのスコープを設定して、資格を持つユーザーに特定の要件を直接適用できます。 たとえば、特定のグループのメンバーシップ/所有権の資格を持つユーザーに対して、常に Intune 準拠のデバイスを使用するように要求できます。

条件付きアクセス認証コンテキストの詳細については、「 [条件付きアクセス: クラウド アプリ、アクション、認証コンテキスト](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-cloud-apps#authentication-context)」を参照してください。

#### アクティブ化の正当な理由を要求する

ユーザーが資格のある割り当てをアクティブにするときに、業務上の正当な理由を入力するように要求できます。

#### アクティブ化時にチケット情報を要求する

ユーザーが資格のある割り当てをアクティブにするときに、サポート チケットを入力するように要求できます。 このオプションは情報のみのフィールドです。 チケット システムの情報との相関関係は適用されません。

#### アクティブ化の承認を必須にする

適格な割り当てのアクティブ化には承認を要求できます。 承認者は、グループのメンバーまたは所有者である必要はありません。 このオプションを使用する場合は、1 人以上の承認者を選択する必要があります。 冗長性を確保するために、少なくとも 2 人の承認者を選択します。 既定の承認者はいません。

承認の詳細については、「 [グループのメンバーと所有者に対する PIM のアクティブ化要求を承認する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-approval-workflow)」を参照してください。

#### 割り当て期間

ロールの設定を構成するときに、割り当ての種類 ("対象" と "アクティブ") ごとに 2 つの割り当て期間オプションから選択できます。 これらのオプションは、Privileged Identity Management でユーザーがロールに割り当てられるときの既定の最大期間になります。

これらの資格のある割り当て期間オプションからいずれかを選択できます。

| 設定 | 説明 |
| --- | --- |
| 永続的な有資格割り当てを許可する | リソース管理者は、永続的に有効な割り当てを指定することができます。 |
| 資格のある割り当てが次の期間後に期限切れになる | リソース管理者は、すべての資格のある割り当てに、開始日と終了日の指定を必須にすることができます。 |

また、これらのアクティブな割り当て期間オプションからいずれかを選択できます。

| 設定 | 説明 |
| --- | --- |
| 永続的なアクティブ割り当てを許可する | リソース管理者は、永続的にアクティブな割り当てを行うことができます。 |
| アクティブな割り当てが次の期間後に期限切れになる | リソース管理者は、すべてのアクティブな割り当てに、開始日と終了日の指定を必須にすることができます。 |

リソース管理者は､終了日時が指定されている割り当てのどれでも更新することができます｡ また、ユーザーはセルフサービス要求を開始して [、ロールの割り当てを延長または更新することもできます](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-renew-extend)。

#### アクティブな割り当てに多要素認証を要求する

管理者またはグループ所有者が (資格のある割り当てではなく) アクティブな割り当てを作成するときに、多要素認証を行うように要求できます。 ユーザーがロールの割り当てを使うときは、ロールが割り当てられた時点からロール内で既にアクティブになっているため、Privileged Identity Management で多要素認証を強制することはできません。

管理者またはグループ所有者は、強力な資格情報で認証を行った場合、またはこのセッションで以前に多要素認証を提供した場合には、多要素認証を求められないことがあります。

#### 現在の割り当ての正当化を求める

ユーザーが (資格のある割り当てではなく) アクティブな割り当てを作成するときに、業務上の正当な理由を入力するように要求できます。

[**ロールの設定**] ページの [**通知**] タブで、Privileged Identity Management を使用して、通知を受け取るユーザーと受け取る通知をきめ細かく制御できます。 次のようなオプションがあります。

- **メールをオフにする**: 既定の受信者チェックボックスをオフにして他の受信者を削除することで、特定のメールをオフにすることができます。
- **メールを指定したメール アドレスに制限する**: 既定の受信者に送信されるメールをオフにするには、既定の受信者のチェック ボックスをオフにします。 その後で、受信者として他のメール アドレスを追加できます。 複数のメール アドレスを追加する場合は、セミコロン (;) で区切ります。
- **既定の受信者と他の受信者の両方にメールを送信する**: 既定の受信者と別の受信者の両方にメールを送信できます。 既定の受信者のチェック ボックスをオンにし、他の受信者のメール アドレスを追加します。
- **重要なメールのみ**: メールの種類ごとに、重要なメールのみを受信するチェック ボックスをオンにできます。 メールで即時のアクションが求められている場合にのみ、指定された受信者に、Privileged Identity Management によって引き続きメールが送信されます。 たとえば、ユーザーにロールの割り当てを延長するよう求めるメールはトリガーされません。 管理者に延長要求の承認を要求するメールはトリガーされます。

注

Privileged Identity Managementの 1 つのイベントでは、複数の受信者 (担当者、承認者、管理者) に電子メール通知を生成できます。 1 つのイベントごとに送信できる通知の最大数は 1000 です。 受信者の数が 1000 を超える場合、最初の 1000 人の受信者のみが電子メール通知を受信します。 これにより、他の担当者、管理者、または承認者が Microsoft Entra ID と Privileged Identity Management でアクセス許可を使用できなくなります。

### Microsoft Graph を使用してロール設定を管理する

Microsoft Graph で PIM API を使用してグループのロール設定を管理するには、 [unifiedRoleManagementPolicy リソースの種類とその関連メソッドを使用します](https://learn.microsoft.com/ja-jp/graph/api/resources/unifiedrolemanagementpolicy)。

Microsoft Graph では、ロール設定はルールと呼ばれます。 これらは、コンテナー ポリシーを通じてグループに割り当てられます。 グループと各ポリシーを対象とするすべてのポリシーを取得できます。 `$expand` クエリ パラメーターを使用して、関連付けられているルールのコレクションを取得します。 要求の構文は次のとおりです。

```http
GET https://graph.microsoft.com/beta/policies/roleManagementPolicies?$filter=scopeId eq '{groupId}' and scopeType eq 'Group'&$expand=rules
```

Microsoft Graph の PIM API を使用してロール設定を管理する方法の詳細については、「 [ロールの設定と PIM」](https://learn.microsoft.com/ja-jp/graph/api/resources/privilegedidentitymanagement-for-groups-api-overview#policy-settings-in-pim-for-groups)を参照してください。 ルールを更新する方法の例については、「 [Microsoft Graph を使用して PIM のルールを更新](https://learn.microsoft.com/ja-jp/graph/how-to-pim-update-rules)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-apis"} -->
## Privileged Identity Management の API の概念 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-apis
- Summary: Microsoft Entra Privileged Identity Management (PIM) の API について理解するための情報。

### 概要

Microsoft Entra の一部である Privileged Identity Management (PIM) には、3 つのプロバイダーが含まれます。

- Microsoft Entra のロールに対する PIM。
- Azure リソースの PIM。
- グループ向けの PIM。

Microsoft Entra ロール用 PIM とグループ用 PIM での割り当ては、Microsoft Graph を使って管理できます。 Azure リソース用 PIM での割り当ては、Azure Resource Manager API を使って管理できます。 この記事では、Privileged Identity Management の API を使用するための重要な概念について説明します。

割り当てを管理できる API の詳細については、ドキュメントを参照してください。

- [Microsoft Entra ロール用 PIM の API リファレンス](https://learn.microsoft.com/ja-jp/graph/api/resources/privilegedidentitymanagementv3-overview)
- [Azure リソース ロール用の PIM の API レファレンス](https://learn.microsoft.com/ja-jp/rest/api/authorization/privileged-role-eligibility-rest-sample)
- [グループ用 PIM の API リファレンス](https://learn.microsoft.com/ja-jp/graph/api/resources/privilegedidentitymanagement-for-groups-api-overview)
- [Microsoft Entra ロール用の PIM アラートの API リファレンス](https://learn.microsoft.com/ja-jp/graph/api/resources/privilegedidentitymanagementv3-overview?view=graph-rest-beta&preserve-view=true#building-blocks-of-the-pim-alerts-apis)
- [Azure リソース用 PIM アラートの API リファレンス](https://learn.microsoft.com/ja-jp/rest/api/authorization/role-management-alert-rest-sample)

### PIM API の歴史

PIM API は、過去数年に渡って何度か見直しが行われてきました。 機能に重複している部分はいくつかありますが、直線的にバージョンが上がっているわけではありません。

#### イテレーション 1 – 廃止

`/beta/privilegedRoles` エンドポイントでは、Microsoft には従来のバージョンの PIM API があり、Microsoft Entra ロールのみがサポートされていました。 この API は 2021 年 6 月に廃止されました。

#### イテレーション 2 – 非推奨

`/beta/privilegedAccess` エンドポイントでは、Microsoft は Microsoft Entra ロールと Azure リソース ロールをそれぞれ管理するために、`/aadRoles`セグメントと`/azureResources` セグメントの両方をサポートしました。 このエンドポイントは非推奨であり、2026 年 10 月 28 日にデータの返しを停止します。 Microsoft では、これらの API を使用して新しい開発を開始しないことをお勧めします。

さらに、現在、UI を Iteration 3 API に移行中です。

#### イテレーション 3 (現行) – Microsoft Entra のロール、Microsoft Graph API のグループ、および Azure Resource Manager API における Azure リソースのための PIM

これは、PIM API の最後の見直しです。 次の機能が含まれます。

- Microsoft Graph API における Microsoft Entra ロールの PIM - 一般公開されました。
- Azure Resource Manager API の Azure リソース用 PIM - 一般提供開始。
- Microsoft Graph API のグループに対する特権ID管理 (PIM) - 広く利用可能となりました。
- Microsoft Graph API での Microsoft Entra ロール用 PIM アラート - プレビュー。
- ARM API での Azure リソース用 PIM アラート - プレビュー。

注

roleAssignmentApprovals API は/beta でのみ使用できます。

Microsoft Graph API に Microsoft Entra ロール用の PIM を、ARM API の Azure リソース用 PIM を使用すると、次のようないくつかの利点があります。

- Microsoft Entra ロールと Azure Resource ロールの両方における役割の通常割り当てに対する PIM API の整合性。
- リソースのオンボード、リソースの取得、ロール定義の取得を行うために、他の PIM API を呼び出す必要が減ります。
- アプリ専用のアクセス許可のサポート。
- 承認やメール通知の構成などの新機能。

#### PIM API イテレーション 3 の概要

プロバイダー間の PIM API (Microsoft Graph API と Azure Resource Manager API の両方) は、同じ原則に従います。

##### 割り当ての管理

割り当てを作成するには (アクティブまたは有資格)、割り当てを更新、延長、または更新する (アクティブまたは適格)、適格な割り当てをアクティブ化する、対象となる割り当てを非アクティブ化する、リソース **\*AssignmentScheduleRequest** および **\*EligibilityScheduleRequest** を使用します。

- Microsoft Entra の役割の場合: [unifiedRoleAssignmentScheduleRequest](https://learn.microsoft.com/ja-jp/graph/api/resources/unifiedroleassignmentschedulerequest)、[unifiedRoleEligibilityScheduleRequest](https://learn.microsoft.com/ja-jp/graph/api/resources/unifiedroleeligibilityschedulerequest)。
- Azure リソースの場合: [ロール割り当てスケジュール要求](https://learn.microsoft.com/ja-jp/rest/api/authorization/role-assignment-schedule-requests)、[ロール適格性スケジュール要求](https://learn.microsoft.com/ja-jp/rest/api/authorization/role-eligibility-schedule-requests)。
- グループ用: [privilegedAccessGroupAssignmentScheduleRequest](https://learn.microsoft.com/ja-jp/graph/api/resources/privilegedaccessgroupassignmentschedulerequest)、[privilegedAccessGroupEligibilityScheduleRequest](https://learn.microsoft.com/ja-jp/graph/api/resources/privilegedaccessgroupeligibilityschedulerequest)。

**\*AssignmentScheduleRequest** または **\*EligibilityScheduleRequest** オブジェクトを作成すると、読み取り専用の **\*AssignmentSchedule**、**\*EligibilitySchedule**、**\*AssignmentScheduleInstance**、**\*EligibilityScheduleInstance** オブジェクトが作成される場合があります。

- **\*AssignmentSchedule** と **\*EligibilitySchedule** オブジェクトでは、現在の割り当てと、将来作成される割り当ての要求が示されます。
- **\*AssignmentScheduleInstance** と **\*EligibilityScheduleInstance** オブジェクトでは、現在の割り当てのみが示されます。

適格な割り当てがアクティブ化された (**Create** **\*AssignmentScheduleRequest** が呼び出された) とき、**\*EligibilityScheduleInstance** は存続し、そのアクティブ化された期間に対して新しい **\*AssignmentSchedule** オブジェクトと **\*AssignmentScheduleInstance** オブジェクトが作成されます。

割り当てとアクティブ化の API の詳細については、[ロールの割り当てと適格性を管理するための PIM API](https://learn.microsoft.com/ja-jp/graph/api/resources/privilegedidentitymanagementv3-overview#pim-api-for-managing-role-assignment) に関する記事を参照してください。

##### PIM ポリシー (ロールの設定)

PIM ポリシーを管理するには、**\*roleManagementPolicy** と **\*roleManagementPolicyAssignment** エンティティを使います。

- Microsoft Entra ロール用 PIM とグループ用 PIM の場合: [unifiedroleManagementPolicy](https://learn.microsoft.com/ja-jp/graph/api/resources/unifiedrolemanagementpolicy)、[unifiedroleManagementPolicyAssignment](https://learn.microsoft.com/ja-jp/graph/api/resources/unifiedrolemanagementpolicyassignment)
- Azure リソース用 PIM の場合: [ロール管理ポリシー](https://learn.microsoft.com/ja-jp/rest/api/authorization/role-management-policies)、[ロール管理ポリシーの割り当て](https://learn.microsoft.com/ja-jp/rest/api/authorization/role-management-policy-assignments)

**\*roleManagementPolicy** リソースには、PIM ポリシーを構成するルール (承認要件、最大アクティブ化期間、通知設定) が含まれています。

**\*roleManagementPolicyAssignment** オブジェクトにより、ポリシーが特定のロールにアタッチされます。

ポリシー設定 API の詳細については、「[ロール設定と PIM](https://learn.microsoft.com/ja-jp/graph/api/resources/privilegedidentitymanagementv3-overview#role-settings-and-pim)」を参照してください。

### 権限

#### Microsoft Entra ロール用の PIM

PIM for Microsoft Entra ロールに必要な Microsoft Graph のアクセス許可については、対応する REST API リファレンス ページを参照してください。

#### Azure リソース向けの PIM

Azure リソース ロールの PIM API は、Azure Resource Manager フレームワーク上で開発されています。 Azure Resource Management に同意する必要がありますが、Microsoft Graph のアクセス許可は必要ありません。 また、API を呼び出すユーザーまたはサービス プリンシパルに、管理予定のリソースに対する所有者またはユーザー アクセス管理者以上のロールが割り当てられていることを確認します。

#### グループの PIM（アクセス特権管理）

PIM for Groups に必要な Microsoft Graph のアクセス許可については、対応する REST API リファレンス ページを参照してください。

### PIM エンティティとロールの割り当てエンティティ間の関係

PIM エンティティと Microsoft Entra ロールまたは Azure ロールの永続的 (アクティブ) 割り当てのロール割り当てエンティティを結ぶ唯一のリンクは、`*AssignmentScheduleInstance`です。 2 つのエンティティ間には 1 対 1 のマッピングがあります。 そのマッピングは、 `roleAssignment` と `*AssignmentScheduleInstance` の両方が含まれることを意味します。

- PIM の外部で行われた永続的かつアクティブな割り当て。
- PIM 内でスケジュールを設定した永続的な（アクティブな）割り当て。
- アクティブ化された適格な割り当て。

PIM 固有のプロパティ (終了時刻など) は、**\*AssignmentScheduleInstance** オブジェクトを通じてのみ使用できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-approval-workflow"} -->
## PIM での Microsoft Entra ロールの要求を承認または拒否する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-approval-workflow
- Summary: Privileged Identity Management (PIM) で Microsoft Entra ロールに対する要求を承認または拒否する方法について説明します。

### 概要

Microsoft Entra ID の Privileged Identity Management (PIM) を使用すると、アクティブ化の承認を要求するようにロールを構成できるとともに、委任された承認者として 1 つまたは複数のユーザーまたはグループを選択できます。 代理承認者は、要求を承認するまでに 24 時間あります。 要求が 24 時間以内に承認されない場合、その資格のあるユーザーは新しい要求をもう一度送信する必要があります。 24 時間の承認時間枠は構成できません。

### 保留中の要求を表示する

代理承認者として、Microsoft Entra のロール要求があなたの承認待ちとなった際には、電子メールで通知が届きます。 これらの保留中の要求は、Privileged Identity Management で表示できます。

::: zone pivot="portal"

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;**特権 ID 管理**&gt;**要求を承認する**。

    [Image: [承認要求] ページを示すスクリーンショットで、Microsoft Entra ロールを確認する要求が表示されます。]

    [ **ロールのアクティブ化の要求** ] セクションには、承認待ちの要求の一覧が表示されます。

::: zone-end

::: zone pivot="api"

### Microsoft Graph API を使用して保留中の要求を表示する

#### HTTP 要求

```HTTP
GET https://graph.microsoft.com/v1.0/roleManagement/directory/roleAssignmentScheduleRequests/filterByCurrentUser(on='approver')?$filter=status eq 'PendingApproval' 
```

#### HTTP 応答

```HTTP
{ 
    "@odata.context": "https://graph.microsoft.com/v1.0/$metadata#Collection(unifiedRoleAssignmentScheduleRequest)", 
    "value": [ 
        { 
            "@odata.type": "#microsoft.graph.unifiedRoleAssignmentScheduleRequest", 
            "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee", 
            "status": "PendingApproval", 
            "createdDateTime": "2021-07-15T19:57:17.76Z", 
            "completedDateTime": "2021-07-15T19:57:17.537Z", 
            "approvalId": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee", 
            "customData": null, 
            "action": "SelfActivate", 
            "principalId": "aaaaaaaa-bbbb-cccc-1111-222222222222", 
            "roleDefinitionId": "88d8e3e3-8f55-4a1e-953a-9b9898b8876b", 
            "directoryScopeId": "/", 
            "appScopeId": null, 
            "isValidationOnly": false, 
            "targetScheduleId": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee", 
            "justification": "test", 
            "createdBy": { 
                "application": null, 
                "device": null, 
                "user": { 
                    "displayName": null, 
                    "id": "d96ea738-3b95-4ae7-9e19-78a083066d5b" 
                } 
            }, 
            "scheduleInfo": { 
                "startDateTime": null, 
                "recurrence": null, 
                "expiration": { 
                    "type": "afterDuration", 
                    "endDateTime": null, 
                    "duration": "PT5H30M" 
                } 
            }, 
            "ticketInfo": { 
                "ticketNumber": null, 
                "ticketSystem": null 
            } 
        } 
    ] 
} 
```

::: zone-end

### 要求の承認

注

承認者は、自分のロールのアクティブ化要求を承認できません。 さらに、サービス プリンシパルは要求の承認を許可されません。

::: zone pivot="portal"

1. 承認する要求を見つけて選択します。 承認または拒否のページが表示されます。
2. [ **理由** ] ボックスに、業務上の正当な理由を入力します。
3. [ **送信] を選択します**。 この時点で、システムによって、承認の Azure 通知が送信されます。

::: zone-end

::: zone pivot="api"

### Microsoft Graph API を使用して保留中の要求を承認する

注

**延長要求と更新**要求の承認は、現在、Microsoft Graph API ではサポートされていません。

#### 承認が必要なステップの ID を取得する

特定のアクティベーション要求に対しては、このコマンドによって、承認が必要な手順がすべて取得されます。 現在、複数段階の承認はサポートされていません。

##### HTTP 要求

```HTTP
GET https://graph.microsoft.com/beta/roleManagement/directory/roleAssignmentApprovals/<request-ID-GUID> 
```

##### HTTP 応答

```HTTP
{ 
    "@odata.context": "https://graph.microsoft.com/beta/$metadata#roleManagement/directory/roleAssignmentApprovals/$entity", 
    "id": "<request-ID-GUID>",
    "steps@odata.context": "https://graph.microsoft.com/beta/$metadata#roleManagement/directory/roleAssignmentApprovals('<request-ID-GUID>')/steps", 
    "steps": [ 
        { 
            "id": "<approval-step-ID-GUID>", 
            "displayName": null, 
            "reviewedDateTime": null, 
            "reviewResult": "NotReviewed", 
            "status": "InProgress", 
            "assignedToMe": true, 
            "justification": "", 
            "reviewedBy": null 
        } 
    ] 
} 
```

#### アクティブ化要求の手順を承認する

##### HTTP 要求

```HTTP
PATCH 
https://graph.microsoft.com/beta/roleManagement/directory/roleAssignmentApprovals/<request-ID-GUID>/steps/<approval-step-ID-GUID> 
{ 
    "reviewResult": "Approve", // or "Deny"
    "justification": "Trusted User" 
} 
```

##### HTTP 応答

PATCH の呼び出しに成功すると、空の応答が生成されます。

::: zone-end

::: zone pivot="portal"

### 要求を拒否する

1. 拒否する要求を見つけて選択します。 承認または拒否のページが表示されます。
2. [ **理由** ] ボックスに、業務上の正当な理由を入力します。
3. [ **拒否**] を選択します。 拒否すると同時に通知が表示されます。

::: zone-end

### ワークフロー通知

ワークフロー通知に関するいくつかの情報を次に示します。

- 役割に関する要求のレビューが保留中の場合、承認者にはメールで通知が送られます。 電子メール通知には、承認者が承認または拒否できる、要求への直接リンクが含まれています。
- 要求は、承認または拒否した最初の承認者によって解決されます。
- 承認者が承認要求に応答すると、すべての承認者に通知されます。
- 全体管理者と特権ロール管理者には、承認されたユーザーがそのロール内でアクティブになると通知されます。

注

承認されたユーザーをアクティブにしてはならないと考えるグローバル管理者または特権ロール管理者は、Privileged Identity Management でアクティブなロールの割り当てを削除できます。 管理者は、承認者でない限り保留中の要求の通知を受け取りませんが、Privileged Identity Management で保留中の要求を表示することで、すべてのユーザーの保留中の要求を表示および取り消すことができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-complete-roles-and-resource-roles-review"} -->
## PIM で Azure リソースと Microsoft Entra ロールのアクセス レビューを完了する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-complete-roles-and-resource-roles-review
- Summary: Privileged Identity Management で Azure リソースと Microsoft Entra ロールのアクセス レビューを完了する方法について説明します。

### 概要

特権ロール管理者は、[アクセス レビューが開始すると](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review)特権アクセスをレビューできます。 Microsoft Entra ID の Privileged Identity Management (PIM) は、ユーザーにアクセス権の確認を求める電子メールを自動的に送信します。 電子メールが届かなかったユーザーがいる場合は、[アクセス レビューを実行する方法](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-perform-roles-and-resource-roles-review)に関する手順を送信できます。

レビューが作成されたら、この記事の手順に従ってレビューを完了し、結果を確認します。

### アクセス レビューを完了する

1. 1 つ以上の前提条件ロールに割り当てられているユーザーとして、[Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。
2. **ID ガバナンス**&gt;**特権 ID 管理**を参照します。
3. **Microsoft Entra ロール**の場合は、**Microsoft Entra ロール** を選びます。 **Azure リソース**の場合は、[**Azure リソース**] を選択します。
4. 管理するアクセス レビューを選択します。 Azure **リソース**と **Microsoft Entra ロール**の両方の**レビュー アクセス**の概要のサンプルスクリーンショットを次に示します。

    [Image: ロール、所有者、開始日、終了日、状態を示すアクセス レビューの一覧のスクリーンショット。]

詳細ページでは、**Azure リソース**と **Microsoft Entra ロール**のレビューを管理するために、次のオプションを使用できます。

[Image: Azure リソースでレビューを管理するオプション - 停止、リセット、適用、削除のスクリーンショット。]

#### アクセス レビューを停止する

すべてのアクセス レビューには終了日が設定されていますが、 **[停止]** ボタンを使用するとレビューを早期に終了することができます。 **[停止]** ボタンは、レビュー インスタンスがアクティブになっている場合にのみ選択できます。 レビューを停止した後に再開することはできません。

#### アクセス レビューをリセットする

レビュー インスタンスがアクティブになっていて、レビュー担当者によって少なくとも 1 つの決定が行われた場合は、 **[リセット]** ボタンを選択してアクセス レビューをリセットすることで、それに対して行われたすべての決定を削除できます。 アクセス レビューをリセットすると、すべてのユーザーは、再度レビューを行っていないユーザーとしてマークされます。

#### アクセス レビューを適用する

終了日に達するか手動で停止されたかのいずれかの理由でアクセス レビューが完了した後で、 **[適用]** ボタンをクリックすると、拒否されたユーザーのロールへのアクセスが削除されます。 レビュー中にユーザーのアクセスが拒否された場合は、この手順により、そのユーザーのロール割り当てが削除されます。 レビューの作成時に **[自動適用** ] 設定が構成されている場合、レビューは手動ではなく自動的に適用されるため、このボタンは常に無効になります。

#### アクセス レビューを削除する

そのレビューが今後も必要なければ、削除します。 アクセス レビューを Privileged Identity Management サービスから削除するには、 **[削除]** ボタンを選択します。

重要

この破壊的変更を確認する必要はないため、そのレビューを削除することを確認してください。

### 結果

[ **結果** ] ページでは、レビュー結果の一覧を表示およびダウンロードできます。

[Image: Microsoft Entra ロールのユーザー、結果、理由、レビュー担当者、適用元、適用結果を一覧表示する [結果] ページのスクリーンショット。]

注

**Microsoft Entra ロール**には、ロールを割り当て可能なグループの概念があり、グループをロールに割り当てることができます。 この場合、グループのメンバーを展開するのではなく、レビューにグループが表示され、レビュー担当者はグループ全体を承認または拒否します。

[Image: Azure リソース ロールのユーザー、結果、理由、レビュー担当者、適用元、適用結果を一覧する [結果] ページのスクリーンショット。]

注

グループが **Azure リソース ロール**に割り当てられている場合、Azure リソース ロールのレビュー担当者には、入れ子になったグループ内のユーザーの展開された一覧が表示されます。 レビュー担当者が入れ子になったグループのメンバーを拒否した場合、ユーザーが入れ子になったグループから削除されないため、その拒否結果は正常に適用されません。

### レビュー担当者

[ **校閲者** ] ページでは、既存のアクセス レビューにレビュー担当者を表示および追加できます。 ここでレビューを完了するようにレビュー担当者に通知することもできます。

注

選択したレビュー担当者の種類がユーザーまたはグループの場合は、任意の時点でプライマリ レビュー担当者としてさらに多くのユーザーまたはグループを追加できます。 また、いつでもプライマリ レビュー担当者を削除できます。 校閲者の種類がマネージャーの場合は、フォールバック レビュー担当者としてユーザーまたはグループを追加して、マネージャーを持たないユーザーのレビューを完了できます。 フォールバック レビュー担当者は削除できません。

[Image: Azure リソース ロールの名前とユーザー プリンシパル名の一覧を示すレビュー担当者ページのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-configure"} -->
## Privileged Identity Management とは? - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure
- Summary: Microsoft Entra Privileged Identity Management (PIM) の概要について説明します。

### 概要

Privileged Identity Management (PIM) は Microsoft Entra ID のサービスで、これにより、お客様の組織内の重要なリソースへのアクセスを管理、制御、監視できるようになります。 これらのリソースには、Microsoft Entra ID、Azure、および Microsoft 365 や Microsoft Intune などのその他の Microsoft Online Services 内のリソースが含まれます。 次のビデオでは、PIM の重要な概念と機能を紹介しています。

PIM では、[PIM for app roles (preview)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/concept-pim-for-app-roles) を通じて、アプリケーション定義ロールの有資格割り当てとアクティブな割り当てもサポートされます。 ユーザーは、必要なときに対象となるアプリ ロールをアクティブ化し、完了したら非アクティブ化できます。

### 使用する理由

組織では、セキュリティで保護された情報やリソースへのアクセス権を持つユーザーの数を最小限に抑える必要があります。そうすることにより、次の可能性を軽減できます。

- 悪意のあるアクターによるアクセス権の取得
- 許可されているユーザーによる機密リソースの誤操作

ただし、ユーザーは、Microsoft Entra ID、Azure、Microsoft 365、または SaaS アプリで特権操作を実行する必要があります。 組織は、Azure および Microsoft Entra リソースに対する Just-In-Time 特権アクセスをユーザーに付与することができ、それらのユーザーが与えられた特権アクセスでどんな操作を実行しているかを監視することもできます。

### ライセンス要件

Privileged Identity Management を使用するにはライセンスが必要です。 ライセンスの詳細については、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」を参照してください。

### 内容

Privileged Identity Management では、時間ベースおよび承認ベースのロールのアクティブ化を提供して、対象リソースに対する過剰、不要、または誤用であるアクセス許可のリスクを軽減します。 以下に、Privileged Identity Management の主な機能をいくつか示します。

- Microsoft Entra ID と Azure のリソースに対する **Just-In-Time** の特権アクセスを提供する
- 開始日と終了日を使用した**期限付き**アクセス権をリソースに割り当てる
- 特権ロールをアクティブ化するために**承認**を要求する
- ロールをアクティブ化するために**多要素認証**を強制する
- なぜユーザーをアクティブ化するのかを把握するために**理由**を使用する
- 特権ロールがアクティブ化されたときに**通知**を受ける
- ユーザーにロールがまだ必要であることを確認するために**アクセス レビュー**を実施する
- 社内監査または外部監査に使用する**監査履歴**をダウンロードする
- **最後にアクティブだったグローバル管理者**と**特権ロール管理者**のロールの割り当てが削除されないようにする

使用可能な機能は、PIM プロバイダーによって異なります。

### プレビュー段階の特権アクセス機能

PIM には、ロールのアクティブ化、エージェント アクセス、特権セッションのプレビュー機能も含まれています。 ライセンスとセットアップの要件は機能によって異なります。前提条件については、リンクされたガイドを参照してください。

- **マイ アクセスでロールをアクティブ化します。** 1 つのポータルから、適格な Microsoft Entra ロール、Azure リソース ロール、グループ メンバーシップまたは所有権をアクティブ化します。 「[マイ アクセスでのロールのアクティブ化 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/my-access-portal-overview#activate-eligible-role-assignments)」を参照してください。
- **エージェントとエージェント ID のAzureリソース アクセスを管理します。** エージェントとエージェント ID に、対象となるAzure リソース ロールを割り当てて、必要な場合にのみアクセスをアクティブ化できるようにします。 PIM 割り当てのサポートを参照してください。
- **仮想マシンに接続します。** マイ アクセスを使用して、Azure仮想マシンまたはサポートされている Azure Arc 対応 Linux サーバーの既存の有資格アクセスをアクティブ化します。 次に、使用可能なパス (Azure Bastionを含む) を介して接続します。 [マイ アクセス (プレビュー) の仮想マシン接続](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-connect-virtual-machine-my-access)を参照してください。
- **セッション アクティビティと記録を確認します。** セッション分析では、仮想マシン内で実行されるコマンドではなく、PIM ロールのライフサイクルとAzure Bastion接続アクティビティが表示されます。 Azure Bastion Premium と録画が構成されている場合、サポートされている接続の録画を確認できます。 [セッション分析 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/azure-pim-resource-rbac#review-session-activity-preview) と[Azure Bastionセッション記録 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/azure-pim-resource-rbac#review-azure-bastion-session-recordings) を参照してください。
- **アクティブなセッションを管理します。** ユーザーのロールの割り当てを非アクティブ化せずに、選択したアクティブなAzure Bastion セッションを見つけて切断します。 [PIM でのセッション管理 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-manage-bastion-sessions) を参照してください。
- **低い特権ロールをアクティブ化します。** 対象となるロールのポリシーで許可されている場合は、使用可能なより低い権限のAzureリソース ロールを選択します。 必要に応じて、Copilotの前提条件が満たされたときに、正当な理由に基づいてMicrosoft Security Copilotの推奨事項を要求できます。 [最小特権ロールのアクティブ化 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-configure-role-settings#allow-least-privilege-role-activation) と [Microsoft Security Copilot を使用したロールの推奨事項](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-activate-your-roles?pivots=my-access#get-a-role-recommendation-with-microsoft-security-copilot) を参照してください。
- **常時アクセスを減らします。** 選択したアクティブな Azure リソース ロールの割り当てを、使用する前にアクティブ化を必要とする適格な割り当てに変換します。 [アクティブから適格への割り当ての変換 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-assign-roles?pivots=portal#convert-active-role-assignments-to-eligible-role-assignments) を参照してください。

### それで何ができるか

Privileged Identity Managementを設定したら、左側のナビゲーション メニューの **[タスク]**、**[管理]**、および **[アクティビティ]** オプションを使用します。 管理するプロバイダーを選択します。**Microsoft Entraロール**、**Azureリソース ロール**、**アプリ ロール (プレビュー)**、またはグループ向け PIM。 各プロバイダーには、独自の管理オプションがあります。

[Image: Azure ポータルのPrivileged Identity Managementのスクリーンショット。]

### 誰が何をできるか

Privileged Identity Management での Microsoft Entra ロールの場合、他の管理者の割り当てを管理できるのは、特権ロール管理者またはグローバル管理者ロールに属しているユーザーだけです。 グローバル管理者、セキュリティ管理者、グローバル閲覧者、およびセキュリティ閲覧者も、Privileged Identity Management における Microsoft Entra ロールへの割り当てを表示することができます。

Privileged Identity Management での Azure リソースのロールの場合、サブスクリプション管理者、リソース所有者、またはリソース ユーザー アクセス管理者だけが、他の管理者の割り当てを管理できます。 既定では、特権ロール管理者、セキュリティ管理者、またはセキュリティ閲覧者であるユーザーは、Privileged Identity Management での Azure リソースのロールへの割り当てを表示することはできません。

アプリ ロールの割り当ての場合、ターゲット サービス プリンシパルの所有者と、サポートされている管理ロールを持つユーザーは、割り当てを作成、更新、削除できます。 サポートされているロールについては、[アプリ ロールの割り当てのアクセス許可 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-assign#permissions)を参照してください。

### 用語

Privileged Identity Management とそのドキュメントについてより深く理解するために、次の用語を確認してください。

| 用語または概念 | ロールの割り当てのカテゴリ | 説明 |
| --- | --- | --- |
| 有資格 | タイプ | あるロールを使用するためには、ユーザーが1つまたは複数のアクションを実行する必要があるロール割り当て。 ユーザーがロールの対象である場合は、特権タスクを実行する必要があるときにロールをアクティブ化できます。 ロールへの永続的な割り当てと、ロールの候補としての割り当てに、アクセスの違いはありません。 常時のアクセスを必要としないユーザーがいる、というのが唯一の違いです。 |
| アクティブ | タイプ | ロールを使用するユーザーが、何のアクションを実行する必要がないロールの割り当て。 アクティブとして割り当てられたユーザーは、そのロールに割り当てられた特権を持ちます。 |
| アクティブにする |  | ユーザーに資格のあるロールを使用するために、1 つまたは複数のアクションを実行するプロセス。 アクションには、多要素認証 (MFA) チェックの実行、業務上の妥当性の指定、指定された承認者に対する承認要求などがあります。 |
| 割り当て済み | 都道府県 | アクティブなロールの割り当てを持つユーザー。 |
| アクティブ化済み | 都道府県 | ロールの割り当ての資格を持ち、ロールをアクティブ化するためのアクションを実行して、アクティブになったユーザー。 アクティブになったユーザーは、事前構成済みの期間、そのロールを使用でき、その期間の経過後は再度アクティブ化する必要があります。 |
| 永久的に資格がある | 期間 | ユーザーがロールをアクティブ化する資格を常に持っているロール割り当て。 |
| 永続的にアクティブ | 期間 | 何もアクションを実行しなくても、ユーザーがロールを常に使用できるロールの割り当て。 |
| 期限付き有資格 | 期間 | 開始日から終了日の間だけ、ユーザーにロールをアクティブ化する資格があるロールの割り当て。 |
| 期限付きアクティブ | 期間 | 開始日から終了日の間にのみ、ユーザーがロールを使用できるロールの割り当て。 |
| ジャストインタイム (JIT) アクセス |  | ユーザーが特権タスクを実行するための一時的なアクセス許可を受け取るモデル。これにより、アクセス許可の有効期限が切れた後に、悪意のあるユーザーまたは承認されていないユーザーがアクセスを取得できなくなります。 ユーザーが必要な場合にのみ、アクセスが許可されます。 |
| 最小特権アクセスの原則 |  | すべてのユーザーに、実行権限があるタスクを実行するのに必要な最小特権のみを与える、推奨されるセキュリティ プラクティス。 このプラクティスでは、グローバル管理者の数を最小限にする代わりに、特定のシナリオで特定の管理者ロールが使用されます。 |

### ロールの割り当ての概要

PIM ロールの割り当てにより、組織内のリソースへのアクセス権を安全な方法で付与できます。 ここでは、割り当てのプロセスについて説明します。 これには、メンバーへのロールの割り当て、割り当てのアクティブ化、要求の承認または拒否、割り当ての延長と更新が含まれます。

PIM では、自分や他の参加者に[電子メール通知](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-email-notifications)を送信して、最新情報を知らせることができます。 これらのメールには、要求のアクティブ化、承認、拒否など、関連するタスクへのリンクも含まれる場合があります。

次のスクリーンショットは、PIM によって送信された電子メール メッセージを示しています。 この電子メールでは、Alex が Emily のロールの割り当てを更新したことを Patti に通知しています。

[Image: Privileged Identity Managementによって送信された電子メール メッセージを示すスクリーンショット。]

#### 割り当て

割り当てのプロセスは、メンバーにロールを割り当てることから始まります。 リソースへのアクセスを付与するために、管理者はロールをユーザー、グループ、サービス プリンシパル、またはマネージド ID に割り当てます。 サポートされている割り当てのサブジェクトは、PIM プロバイダーによって異なります。 割り当てには、次のデータが含まれます。

- ロールを割り当てるメンバーまたは所有者。
- 割り当てのスコープ。 スコープによって、割り当てられたロールが特定のリソース セットに制限されます。
- 割り当ての種類。
    - **有資格** の割り当てでは、ロールのメンバーがロールを使用するためのアクションを実行する必要があります。 要求されるアクションには、アクティブ化、指定された承認者に対する承認要求などがあります。
    - **アクティブ**な割り当てでは、メンバーがロールを使用するために何らかの操作を行う必要はありません。 アクティブとして割り当てられたメンバーは、そのロールに割り当てられた特権を持ちます。
- 割り当ての期間は、開始日と終了日の設定または永続的なものです。 対象となる割り当ての場合、メンバーは開始日と終了日の間にアクティブ化または承認を要求できます。 アクティブな割り当ての場合、メンバーはこの期間中に割り当てられたロールを使用できます。

次のスクリーンショットは、管理者がメンバーにロールを割り当てる方法を示しています。

[Image: Privileged Identity Management ロールの割り当てのスクリーンショット。]

次の表では、PIM プロバイダーとライセンスごとにサポートされる ID の種類について説明します。

| PIM プロバイダー | ユーザー | Groups | エージェント (プレビュー、E7 ライセンス) | エージェント ID (プレビュー、E7 ライセンス) |
| --- | --- | --- | --- | --- |
| Microsoft Entra ロール | Supported | Supported | サポートしていません | サポートしていません |
| Azure のロール | Supported | Supported | Supported | Supported |
| Groups | Supported | Supported | Supported | Supported |
| アプリロール (プレビュー、E7 ライセンス) | Supported | Supported | Supported | Supported |

詳細については、[Microsoft Entra ロールの割り当て](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-add-role-to-user)、[Azure リソース ロールの割り当て](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-assign-roles)、[グループ用 PIM の適格性の割り当て](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-assign-member-owner)、[アプリ ロールの割り当て (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-assign)に関する以下の記事を参照してください。

#### 有効化

ユーザーがロールの対象である場合は、ロールを使用する前にロールの割り当てをアクティブにする必要があります。 ロールをアクティブにするには、ユーザーは最大範囲 (管理者が設定) 内で特定のアクティブ化期間と、アクティブ化要求の理由を選択します。

次のスクリーンショットは、メンバーが限られた期間のみロールをアクティブにする方法を示しています。

[Image: Privileged Identity Management のロールのアクティブ化のスクリーンショット。]

アクティブにするために[承認](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-approval-workflow)が必要なロールの場合は、要求が承認待ちになっていることを示す通知が、ユーザーのブラウザーの右上隅に表示されます。 承認が必要ない場合、メンバーはロールの使用を開始できます。

アプリ ロール (プレビュー) の場合、PIM のアクティブ化を完了するとアプリケーション アクセスが直ちに変更されるとは想定しないでください。 「[アプリ ロールのアクティブ化に関する考慮事項](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-activate#overview)」を参照してください。

詳細については、次の記事を参照してください: [Microsoft Entra ロールのアクティブ化](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-activate-role)、[自分の Azure リソース ロールのアクティブ化](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-activate-your-roles)、[自分の PIM for Groups ロールのアクティブ化](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-activate-roles)、[アプリ ロールのアクティブ化 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-activate)。

#### 承認または拒否

ロールの要求の承認が保留されていると、代理承認者には電子メール通知が届きます。 承認者は、PIM でこれらの保留中の要求を表示、承認、または拒否できます。 要求が承認されると、メンバーはロールの使用を開始できます。 たとえば、ユーザーまたはグループにリソース グループへの投稿ロールが割り当てられている場合、その特定のリソース グループを管理できます。

アプリ ロール (プレビュー) の場合、承認だけでは、アプリケーションによるアクセス許可の付与が開始されたことは確認されません。 「[アプリ ロールのアクティブ化に関する考慮事項](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-activate#overview)」を参照してください。

詳細については、[Microsoft Entra ロールの要求の承認または拒否](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-approval-workflow)、[Azure リソース ロールの要求の承認または拒否](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-approval-workflow)、[Groups 向け PIM のアクティブ化要求の承認](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-approval-workflow)、および [アプリ ロール要求の承認または拒否 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-approval-workflow) に関する次の記事を参照してください。

#### 割り当ての延長と更新

所有者またはメンバーの期限付き割り当てが管理者によって設定されたときにまず疑問に思うのは、割り当ての期限が切れるとどうなるかということです。 この新しいバージョンでは、このシナリオに対して 2 つの選択肢があります。

- **延長** – ロールの割り当ての有効期限が近づいた場合、ユーザーはPrivileged Identity Managementを使用してロールの割り当ての延長を要求できます
- **更新** – ロールの割り当てが期限切れになると、ユーザーはPrivileged Identity Managementを使用してロールの割り当ての更新を要求できます

Microsoft Entraロールの割り当てでは、両方のユーザー開始アクションにグローバル管理者または特権ロール管理者からの承認が必要です。 管理者は、割り当ての有効期限を管理する担当者である必要はありません。 ユーザーは、延長要求または更新要求が許可されるか拒否されるのをただ待つだけですみます。

詳細については、次の記事を参照してください: [Microsoft Entra ロールの割り当てを延長または更新する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-renew-extend)、[Azure リソース ロールの割り当てを延長または更新する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-renew-extend)、[グループ用 PIM の割り当てを延長または更新する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-renew-extend)、[アプリ ロールの割り当てを延長または更新する (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-renew-extend)。

### シナリオ

Privileged Identity Management では、次のシナリオがサポートされています。

#### 特権ロール管理者のアクセス許可

- 特定のロールの承認を有効化する
- 要求を承認するユーザーまたはグループを指定する
- すべての特権ロールの要求と承認の履歴を表示する

#### 承認者のアクセス許可

- 保留中の承認 (要求) を表示する
- ロールの昇格の要求を承認または拒否する (単独および一括)
- 自分の承認または却下の理由を説明する

#### 有資格のロール ユーザーのアクセス許可

- 承認が必要なロールのアクティブ化を要求する
- アクティブ化要求の状態を表示する
- アクティブ化が承認された場合に Microsoft Entra ID でタスクを完了する

### Microsoft Graph API

Privileged Identity Management は、次の Microsoft Graph API を使用してプログラムで使用できます。

- [Microsoft Entra ロール API の PIM](https://learn.microsoft.com/ja-jp/graph/api/resources/privilegedidentitymanagementv3-overview)
- [グループ API の PIM](https://learn.microsoft.com/ja-jp/graph/api/resources/privilegedidentitymanagement-for-groups-api-overview)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-connect-virtual-machine-my-access"} -->
## マイ アクセス ポータルから Azure 仮想マシンに接続する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-connect-virtual-machine-my-access
- Summary: マイ アクセス ポータルを使用して Azure 仮想マシンのアクセスを表示し、対象となるロールをアクティブ化して、Microsoft Entra ID 認証で接続します。

マイ アクセス ポータルを使用して、Azure仮想マシンへのアクセスを表示し、必要に応じて資格のあるロールの割り当てをアクティブ化し、Microsoft Entra ID認証を使用して仮想マシンに接続します。 対象となるロールの割り当てにより、サインインしている ID に対する一時的なロールへのアクセスを要求できます。

### Prerequisites

開始する前に、アクセス権を確認し、リソース管理者に接続のセットアップの確認を依頼します。

#### アクセス権

- **リソース接続**にはMicrosoft Entra ID ガバナンスライセンスが必要です。 [Microsoft Entra ID ガバナンスライセンスの基礎を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。
- 仮想マシンに Microsoft Entra サインインするには、アクティブまたは適格な**仮想マシン管理者ログイン**または**仮想マシン ユーザー ログイン**ロールの割り当てが必要があります。 所有者または共同作成者の**ロールの割り当て**だけでは、ユーザーはサインインできません。
- Azure Bastionの場合は、仮想マシン、そのネットワーク インターフェイス、Bastion リソースへの読み取りアクセス権が必要です。 また、Bastion がピアリングされた仮想ネットワークにデプロイされている場合は、ターゲット仮想マシンの仮想ネットワークへの読み取りアクセスも必要です。 既存のアクティブなロールの割り当てでは、スコープ内でこのアクセスの一部を提供できます。 必要なアクセス権が不足している場合は、それを付与するよう管理者に依頼してください。たとえば**閲覧者**ロールを割り当ててもらいます。 このアクセスがまだアクティブでない場合は、必要なリソースとアクセス許可をカバーする既存の有資格ロールの割り当てが必要です。
- [Windows](https://learn.microsoft.com/ja-jp/entra/identity/devices/howto-vm-sign-in-azure-ad-windows)または [Linux](https://learn.microsoft.com/ja-jp/entra/identity/devices/howto-vm-sign-in-azure-ad-linux) のサインイン要件を満たすクライアントを使用します。 Windows仮想マシンの接続では、ゲスト アカウントはサポートされません。

#### 管理者が管理する設定

- Azure仮想マシンは、Microsoft Entraサインイン用に構成する必要があります。 リソース管理者は、[Windows](https://learn.microsoft.com/ja-jp/entra/identity/devices/howto-vm-sign-in-azure-ad-windows)または [Linux](https://learn.microsoft.com/ja-jp/entra/identity/devices/howto-vm-sign-in-azure-ad-linux) 仮想マシンのセットアップ手順に従うことができます。 Azure Arc対応サーバーの場合、このプレビューでは Linux のみがサポートされます。
- Azure Bastion接続の場合、Bastion ホストは仮想マシンへのネットワーク接続を持っている必要があります。 デプロイについては [Azure Bastion のデプロイ](https://learn.microsoft.com/ja-jp/azure/bastion/quickstart-host-portal)に関する記事を、認証のセットアップと必要なリソース アクセスについては [Azure Bastion での Microsoft Entra ID 認証](https://learn.microsoft.com/ja-jp/azure/bastion/bastion-entra-id-authentication)に関する記事を参照してください。
- 管理者は、アクティブまたは適格なロールの割り当てを管理します。 ロールの割り当ての設定については、「[PIM で Azure リソース ロールを割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-assign-roles)」を参照してください。

### Azure仮想マシンを見つける

[マイ アクセス ポータル](https://learn.microsoft.com/ja-jp/entra/id-governance/my-access-portal-overview)で、接続する仮想マシンを見つけて、そのロールの割り当てを表示します。 対象となるロールの割り当ては、アクセス許可を使用する前にアクティブ化する必要があります。 必要なロールの割り当てが既にアクティブになっている場合は、再度アクティブにする必要はありません。

1. アクセス権があるテナントの [マイ アクセス ポータル](https://myaccess.microsoft.com) にサインインします。
2. [ **マイ アクセス**] で、[ [**リソース接続**](https://aka.ms/pim/resource-connections)] を選択します。
3. **仮想マシン** を選択して Azure 仮想マシン を表示するか、サポートされている Azure Arc 対応 Linux サーバーについては **Azure Arc VM** を選択します。
4. リソースを見つけて、アクティブなロールと資格のあるロールの割り当てを表示します。 リソース名を選択して詳細を表示します。 Azure ポータルで表示するには、リソースの詳細から **[Azureで開く]** を選択します。

[Image: 有効なロールの割り当てと仮想マシンのアクティブ化アクションを示す [マイ アクセス リソース接続] のスクリーンショット。]

### 必要なアクセス権をアクティブ化する

既にアクティブなアクセス権があり、**Connect** が使用可能な場合は、Azure仮想マシンへの接続に進んでください。 それ以外の場合は、必要なロールのアクティブ化を要求します。

依存リソースは、Azure Bastion ホストや仮想マシンのネットワーク インターフェイスなど、接続に使用されるリソースです。 既存の適格なロールの割り当てにより、それらのリソースを含むスコープで必要なアクセス許可が付与されている場合は、依存リソースにも対応できます。 すべての依存関係に対して個別の有資格ロールの割り当てが必要なわけではありません。 必要に応じて、対象となるロールのポリシーで許可されている場合は、低い特権のロールを選択できます。

たとえば、仮想マシン、ネットワーク インターフェイス、Bastion ホスト、および関連する仮想ネットワークが同じリソース グループ内にある場合、次の有効なロールの割り当てによって、アクティブ化後に必要なアクセスを提供できます。

| 既存の有資格ロールの割り当て | ロールの割り当てスコープ | アクティブ化後のアクセス |
| --- | --- | --- |
| **Reader** | リソースを含むリソース グループ。 | そのリソース グループ内の仮想マシン、ネットワーク インターフェイス、Bastion ホスト、および仮想ネットワークへのリーダー アクセス。 |
| **仮想マシン ユーザー ログイン** | 仮想マシン。 | Microsoft Entraで通常のユーザーとして仮想マシンにサインインします。 |

接続のロールのアクティブ化ダイアログで提供されるロールとスコープを確認します。

1. アクセスが必要なAzureサブスクリプション、リソース グループ、またはリソース スコープで **[アクティブ化] を**選択します。 選択するスコープはアクティブ化スコープです。
2. ロールの選択ダイアログで、必要な適格ロール割り当ての **[アクティブ化]** を選択します。

    [Image: 使用可能な仮想マシンのサインイン ロールの割り当てとそのアクティブ化アクションのスクリーンショット。]
3. **[接続パスの選択]** で、**[Azure Bastion]** などの使用可能なパスを選択します。 Azure Bastion ホストやネットワーク インターフェイスなどの依存リソースへのアクセスを含め、**アクティブ化するロールの割り当てを**確認します。

    表示されるロールは、既存の適格資格によって異なります。 要求を送信する前に、一覧表示されているロールとリソースを確認します。

    [Image: 接続パス、依存リソース ロールの割り当て、およびアクティブ化アクセス アクションのスクリーンショット。]
4. **期間**を確認し、タスクの**理由**を入力します。
5. 省略可能: 対象のロールのポリシーで **[最小特権ロールのアクティブ化を許可** する] が有効になっている場合は、アクティブ化ダイアログの **[設定の変更** ] を使用して、使用可能な低い特権ロールを選択します。 適格ロールのポリシーで、承認、認証、妥当性、アクティブ化の最大期間を管理します。
6. 表示されたロールのアクティブ化要件を完了し、[ **アクセスのアクティブ化**] を選択します。 要件は、対象となる各ロールのポリシーに依存し、承認または条件付きアクセスを含めることができます。
7. **[更新]** を選択して要求の状態を確認します。 要求が承認待ちの場合は、承認を待ちます。 アクセスが **アクティブ** で **Connect** が使用可能な場合は続行します。

[Image: アクティブなロールの割り当てと使用可能な接続アクションを持つ仮想マシンのスクリーンショット。]

### Azure仮想マシンに接続する

選択したリソースに対して提供される接続方法を使用します。 使用可能なオプションは、リソース構成によって異なります。

組織で記録が必要な場合は、方法を選択する前に[Azure Bastion の記録のサポートと制限事項](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/azure-pim-resource-rbac#azure-bastion-recording-support)を確認してください。 Azure ポータルでの Microsoft Entra ID RDP とネイティブ クライアント接続では、Bastion グラフィカル セッションの記録はサポートされていません。

1. Azure 仮想マシンまたはサポートされている Azure Arc 対応 Linux サーバーの **[接続]** を選択します。
2. 接続ダイアログで、使用可能な方法を選択します。

    - Azure Bastion を使用してブラウザー内でアクセスする場合は、**[接続パスの選択]** で **[Azure Bastion]** を選択します。 [接続の選択] オプション **で [ブラウザー]**を選択し、**[接続]** を選択します。
    - Azure Cloud Shellの場合は、提供されているCloud Shell接続オプションを選択します。
    - ネイティブ RDP または SSH 接続の場合は、接続ダイアログの指示に従います。 クライアント要件については、該当する[Windows](https://learn.microsoft.com/ja-jp/entra/identity/devices/howto-vm-sign-in-azure-ad-windows)または [Linux](https://learn.microsoft.com/ja-jp/entra/identity/devices/howto-vm-sign-in-azure-ad-linux) ガイドを使用してください。
3. 接続手順を完了し、Microsoft Entra ID資格情報でサインインします。

[Image: Azure Bastion接続パス、ブラウザー接続オプション、接続アクションのスクリーンショット。]

### アクセスと接続のトラブルシューティング

接続できない場合は、次の項目を確認してください。 管理者は、ロールの割り当てまたはアクティブ化の問題を処理します。 リソース管理者が仮想マシンと Bastion のセットアップを処理します。

| 現象 | 次のアクション |
| --- | --- |
| 仮想マシンが一覧に表示されません。 | アクセス権があるテナントにサインインしていることを確認します。 ロールの割り当てとそのスコープを確認するように管理者に依頼し、リソース管理者に接続のセットアップを確認してもらいます。 |
| 必要なロール割り当てが、アクティブ化対象として一覧に表示されません。 | 必要なアクセス許可とスコープを持つ資格のあるロールの割り当てがあるかどうかを管理者に確認してもらいます。 My Access のアクティブ化では、適格性は作成されません。 |
| アクティブ化は承認待ちです。 | ロールを使用する前に、承認を待ちます。 要求が不要になった場合は、[マイ アクセスでキャンセル](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-activate-your-roles?pivots=my-access#view-and-cancel-a-pending-request-in-my-access)します。 |
| アクティブ化後は、**[接続]** は使用できなくなります。 | **[更新]** を選択し、[**\[リソース接続\]**](https://aka.ms/pim/resource-connections) でアクティブ化のステータスを確認します。 要求が承認待ちの場合は、承認を待ちます。 状態が **[アクティブ]** であっても **Connect** がまだ使用できない場合は、管理者に 前提条件 でアクセス要件とセットアップ要件を確認するよう依頼してください。 |
| 接続を開始した後、サインインに失敗します。 | リソース管理者の支援を受けて構成を確認しながら、[Windows サインインのトラブルシューティング ガイド](https://learn.microsoft.com/ja-jp/entra/identity/devices/howto-vm-sign-in-azure-ad-windows#troubleshoot-sign-in-problems)または[Linux サインインのトラブルシューティング ガイド](https://learn.microsoft.com/ja-jp/entra/identity/devices/howto-vm-sign-in-azure-ad-linux#troubleshoot-sign-in-issues)を参照してください。 |

### 作業を終了する

完了したら、Azure 仮想マシンまたは Azure Arc 対応サーバーのセッションを終了し、不要になった一時的なアクセスを無効にします。

1. Azure仮想マシンまたはAzure Arcが有効なサーバー セッションからサインアウトします。
2. [\[マイ アクセス ポータル\]](https://learn.microsoft.com/ja-jp/entra/id-governance/my-access-portal-overview) で、アクティブなロールの割り当てを確認し、使用可能な場合は **[非アクティブ化]** を選択します。

ロールの非アクティブ化により、アクティブなロールの割り当てが削除されます。 これは、既存のAzure仮想マシンまたはAzure Arcが有効なサーバー セッションを切断するための手順ではありません。 PIM での管理者セッション管理については、「[Azure Bastion セッションの監視と切断](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-manage-bastion-sessions)」を参照してください。 Azure Bastion リソースのセッション管理については、[アクティブなセッションの監視](https://learn.microsoft.com/ja-jp/azure/bastion/session-monitoring)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review"} -->
## PIM で Azure リソース ロールと Microsoft Entra ロールのアクセス レビューを作成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review
- Summary: Privileged Identity Management (PIM) で Azure リソースと Microsoft Entra ロールのアクセス レビューを作成する方法を説明します。

### 概要

ユーザーによる特権 Azure リソース ロールと Microsoft Entra ロールへのアクセスの必要性は、時間の経過に伴って変化します。 古くなったロールの割り当てに関連するリスクを軽減するために、アクセスを定期的に確認する必要があります。 Microsoft Entra Privileged Identity Management (PIM) を使用して、Azure リソース ロールと Microsoft Entra ロールへの特権アクセスのアクセス レビューを作成できます。 自動的に実行される定期的なアクセス レビューを構成することもできます。 この記事では、1 つ以上のアクセス レビューを作成する方法について説明します。

### 前提条件

Privileged Identity Management を使用するにはライセンスが必要です。 ライセンスの詳細については、 [Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals) を参照してください。

PIM のライセンスの詳細は「[Privileged Identity Management を使用するためのライセンスの要件](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。

Azure リソースのアクセス レビューを作成するには、Azure リソースのロールの[所有者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#owner)または[ユーザー アクセス管理者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#user-access-administrator)に割り当てられている必要があります。 Microsoft Entra ロール用のアクセス レビューを作成するには、少なくとも [特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator) のロールが割り当てられている必要があります。

**サービス プリンシパル** のアクセス レビューを使用するには、Microsoft Entra ID P2 または Microsoft Entra ID Governance のライセンスに加えて、Microsoft Entra ワークロード ID Premium プランが必要です。

- ワークロード ID Premium ライセンス: Microsoft Entra 管理センターの [ワークロード ID ブレード](https://portal.azure.com/#view/Microsoft_Azure_ManagedServiceIdentity/WorkloadIdentitiesBlade) でライセンスを表示したり取得したりできます。

注

アクセス レビューは、各レビュー インスタンスの開始時点でのアクセスのスナップショットをキャプチャします。 レビュー プロセス中に行われたすべての変更は、後続のレビュー サイクルに反映されます。 基本的に、ユーザー、レビュー中のリソース、それぞれのレビュー担当者についての関連データは、新たに繰り返されるたびに取得されます。

### アクセス レビューを作成する

1. 前提条件ロールのいずれかに割り当てられているユーザーとして、[Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。
2. **ID ガバナンス**&gt;**特権 ID 管理**を参照します。
3. **Microsoft Entra ロール**の場合は、 **Microsoft Entra ロール** を選択します。 **Azure リソース**の場合は、[**Azure リソース**] を選択します。

    [Image: Microsoft Entra 管理センターで [ID ガバナンス] を選択するスクリーンショット。]
4. **Microsoft Entra ロール** の場合は、 **管理** で **Microsoft Entra ロール** をもう一度選択します。 **Azure リソース**の場合、管理するサブスクリプションを選択します。
5. [管理] の下で **[アクセス レビュー]** を選択し、次に **[新規]** を選択して新しいアクセス レビューを作成します。

    [Image: Microsoft Entra ロール - すべてのレビューの状態を示す [アクセス レビュー リスト] のスクリーンショット。]
6. アクセス レビューに名前を付けます。 必要に応じて、そのレビューに説明を加えます。 その名前と説明がレビュアーに示されます。

    [Image: アクセス レビューの作成 - レビューの名前と説明のスクリーンショット。]
7. **[開始日]** を設定します。 既定では、アクセス レビューは 1 回行われます。 作成時に開始され、1 か月で終了します。 この開始日と終了日を変更することで、アクセス レビューを後で開始し、必要な日数を好きなだけ確保することができます。

    [Image: 開始日、頻度、期間、終了、回数、および終了日のスクリーンショット。]
8. アクセス レビューを繰り返すには、 **[頻度]** 設定を **[1 回]** から **[毎週]** 、 **[毎月]** 、 **[四半期に 1 回]** 、 **[毎年]** 、 **[Semi-annually](半年に 1 回)** に変更します。 **期間** スライダーまたはテキスト ボックスを使用して、レビュー期間を指定します。 たとえば、レビューの重複を避けるために、月 1 回のレビューに設定できる最大期間は 27 日です。
9. **[終了]** の設定を使用して、アクセス レビューの繰り返し系列を終了する方法を指定します。 シリーズは、3 つの方法で終了できます。それは連続してレビューを無期限に開始する場合、特定の日付まで続ける場合、または指定された回数が完了した後に終了する場合です。 レビューを管理できる管理者は、 **[設定]** で日付を変更することによって作成後に系列を停止し、それがその日付に終了するようにできます。
10. **[ユーザーのスコープ]** セクションで、レビューのスコープを選択します。 **Microsoft Entra ロール**の場合、最初のスコープ オプションはユーザーとグループです。 この選択には、直接割り当てられたユーザーと [ロール割り当て可能なグループ](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/groups-concept) が含まれます。 Azure リソース ロール の場合、最初のスコープは [ユーザー] です。 Azure リソース ロールに割り当てられたグループは、この選択によってレビューで推移的なユーザーの割り当てを表示するように展開されます。 サービス **プリンシパル** を選択して、Azure リソースまたは Microsoft Entra ロールに直接アクセスできるマシン アカウントを確認することもできます。

    [Image: ロール メンバーシップをレビューするためのユーザー スコープのスクリーンショット。]
11. または、アクティブでないユーザーに対してのみアクセス レビューを作成できます。 *[ユーザー スコープ]* セクションで、**[非アクティブ ユーザー (テナント レベル) のみ]** を **[はい]** に設定します。 トグルが true 設定されている場合、レビューの範囲は非アクティブなユーザーのみに焦点を当てます。 次に、 **非アクティブな日数**を指定します。 最大 730 日 (2 年間) を指定できます。 指定した日数だけ非アクティブなユーザーは、レビューの唯一のユーザーです。
12. **ロール メンバーシップをレビューする** で、レビューする特権 Azure リソース ロールまたは Microsoft Entra ロールを選択します。

    注

    複数のロールを選択すると、複数のアクセス レビューが作成されます。 たとえば、5 つのロールを選択すると、5 つの別々のアクセス レビューが作成されます。

    [Image: ロール メンバーシップのレビューのスクリーン ショット。]
13. **[割り当ての種類]** で、プリンシパルがロールに割り当てられた方法によってレビューの範囲を指定します。 (レビューが作成されたときのアクティブ化の状態に関係なく) 対象の割り当てをレビューする場合は **[対象の割り当てのみ]** 、アクティブな割り当てをレビューする場合は **[アクティブな割り当てのみ]** を選択します。 種類に関係なくすべての割り当てをレビューするには、 **[アクティブおよび対象のすべての割り当て]** を選択します。

    [Image: 割り当ての種類のレビュー担当者の一覧のスクリーンショット。]
14. **[レビュー担当者]** セクションで、全ユーザーをレビューする担当者 (複数可) を選びます。 メンバー自身にそのアクセス権をレビューしてもらうことができます。

    [Image: 選択したユーザーまたはメンバー (セルフ) のレビュー担当者の一覧]

    - **選択したユーザー** - レビューを実行する特定のユーザーを指定するには、このオプションを使用します。 このオプションはレビューの範囲に関係なく使用でき、選択したレビュー担当者はユーザー、グループ、およびサービス プリンシパルをレビューできます。
    - **メンバー (セルフ)** - ユーザーに自分のロール割り当てを確認してもらう場合は、このオプションを使用します。 このオプションは、レビューのスコープが **[ユーザーとグループ]** または **[ユーザー]** に設定されている場合にのみ使用できます。 **Microsoft Entra ロール**の場合、このオプションを選択しても、ロール割り当て可能なグループはレビューの一部ではありません。
    - **マネージャー** – ユーザーにロールの割り当てをレビューしてもらうには、このオプションを使用します。 このオプションは、レビューのスコープが **[ユーザーとグループ]** または **[ユーザー]** に設定されている場合にのみ使用できます。 マネージャーを選択すると、フォールバック レビュー担当者を指定することもできます。 フォールバック レビュー担当者は、ディレクトリにマネージャーが指定されていない場合に、ユーザーをレビューするように求められます。 **Microsoft Entra ロール**の場合、ロールを割り当て可能なグループが選択されている場合、そのグループがフォールバック レビュー担当者によってレビューされます。

#### 完了時の設定

1. レビュー完了後の動作を指定するには、 **[設定完了時]** セクションを展開します。

    [Image: 適用を自動化するための設定完了時、およびレビュー担当者からの応答なしの選択を示すスクリーンショット。]
2. 拒否されたユーザーのアクセスを自動的に削除する場合は、 **[リソースへの結果の自動適用]** を **[有効]** に設定します。 レビューが完了したときに結果を手動で適用する場合は、スイッチを **[無効]** に設定します。
3. レビューの期間内にレビュー担当者によってレビューされなかったユーザーに対する処理を指定するには、**[レビュー担当者が応答しない場合]** リストを使用します。 この設定は、既にレビューされたユーザーには影響しません。

    - **変更なし** - ユーザーのアクセスをそのままの状態で、変更は行いません
    - **アクセスを削除する** - ユーザーのアクセスを削除します
    - **アクセスを承認する** - ユーザーのアクセスを承認します
    - **推奨事項を実行する** - ユーザーの継続的なアクセスの拒否または承認に関するシステムの推奨事項を実行します
4. **[拒否されたゲスト ユーザーに適用するアクション]** リストを使用して、ゲスト ユーザーが拒否された場合の動作を指定します。 この設定は、現時点では Microsoft Entra ID と Azure リソース ロール レビューでは編集できません。ゲスト ユーザーは、すべてのユーザーと同様に、拒否されると常にリソースへのアクセスを失います。

    [Image: 完了時の設定 - 拒否されたゲスト ユーザーに適用するアクションのスクリーンショット。]
5. 他のユーザーまたはグループに通知を送信して、レビュー完了の更新を受け取ることができます。 この機能により、レビュー作成者以外の利害関係者も、通知を受け取ってレビューの進行状況を把握できます。 この機能を使用するには、[ユーザーまたはグループの選択]  選択し、完了ステータス通知を受信するユーザーまたはグループを追加します。

    [Image: 完了設定時 - 通知を受信するユーザーを追加するスクリーンショット。]

#### 詳細設定

1. その他の設定を構成するには、 **詳細設定** セクションを展開します。

    [Image: 推奨事項の表示、承認理由の必須化、メール通知、およびリマインダーのための [詳細設定] のスクリーンショット。]
2. ユーザー **の** アクセス情報に基づいてシステムの推奨事項をレビュー担当者に表示するには、[推奨事項の表示 **] を [有効] に** 設定します。 推奨事項は、30 日間の間隔に基づいています。 過去 30 日間にログインしたユーザーは、アクセスの推奨承認を得て表示されますが、ログインしていないユーザーは、推奨されるアクセス拒否で表示されます。 これらのサインインは、対話型だったかどうかに関係ありません。 ユーザーの最終サインインも、推奨事項と共に表示されます。
3. レビュー担当者による承認理由の指定を必須にするには、 **[承認時に理由が必要]** を **[有効]** に設定します。
4. アクセス レビュー開始時に Microsoft Entra ID からレビュー担当者にメール通知を送信し、レビュー完了時に管理者にメール通知を送信するには、 **メール通知** を **有効** に設定します。
5. レビューを完了していないレビュー担当者に、進行中のアクセス レビューに関するリマインダーを Microsoft Entra ID から送信するには、 **リマインダー** を **有効** に設定します。
6. レビュー担当者に送信されたメールの内容は、レビュー名、リソース名、期限などのレビューの詳細に基づいて自動生成されます。 追加の手順や連絡先情報などの追加情報を伝える方法が必要な場合は、[ **校閲者の電子メールの追加コンテンツ** ] セクションでこれらの詳細を指定できます。 これらの詳細は、割り当てられた校閲者に送信された招待メールとリマインダーメールに含まれます。 強調表示されたセクションでは、この情報が表示されます。

    [Image: レビュー担当者に送信される電子メールの内容 (ハイライトを含む)]

### アクセスレビューを管理する

アクセス レビューの **[概要]** ページでは、レビュー担当者が完了したレビューの進捗状況を追跡できます。 ディレクトリのアクセス権は、レビューが完了するまで変更されません。 [Image: Microsoft Entra ロールのアクセス レビューの詳細を示すアクセス レビューの概要ページのスクリーンショット。]

アクセス レビューの後、「[Azure リソースおよび Microsoft Entra ロールのアクセス レビューを完了する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-complete-roles-and-resource-roles-review)」の手順に従い、結果を確認して適用します。

一連のアクセス レビューを管理している場合は、アクセス レビューに移動し、スケジュールされたレビューで今後発生する予定を見つけ、終了日を編集するか、それに応じてレビュー担当者を追加または削除します。

**[Upon completion](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/完了時)** 設定での選択に基づいて、レビューの終了日の後、またはレビューを手動で停止したときに自動適用が実行されます。 レビューの状態は、**完了** から、**適用中** などの中間状態を経て、最終的に **適用済み**状態に変わります。 拒否されたユーザーが存在する場合は、それらのユーザーが数分以内にロールから削除されることを確認できます。

### アクセス レビューで Microsoft Entra ロールと Azure リソース ロールに割り当てられたグループの影響

• **Microsoft Entra ロール**の場合、 [ロール割り当て可能なグループ](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/groups-concept)を使用し、ロール割り当て可能なグループにロールを割り当てることができます。 ロール割り当て可能なグループに割り当てられた Microsoft Entra ロールでレビューが作成されると、グループ メンバーシップを展開せずに、グループ名がレビューに表示されます。 レビュー担当者は、ロールへのグループ全体のアクセスを承認または拒否できます。 レビュー結果が適用されると、拒否されたグループはロールへの割り当てを失います。

• **Azure リソース ロール**の場合、任意のセキュリティ グループをロールに割り当てることができます。 セキュリティ グループが割り当てられた Azure リソース ロールでレビューが作成されると、ロールレビュー担当者はグループのメンバーシップの完全に拡張されたビューを表示できます。 レビュー担当者がセキュリティ グループを介してロールに割り当てられたユーザーを拒否した場合、そのユーザーはグループから削除されません。 これは、グループが他の Azure または Azure 以外のリソースと共有される可能性があるためです。 管理者は、アクセス拒否に起因する変更を実装する必要があります。

注

セキュリティ グループには他のグループを割り当てることができます。 この場合、ロールに割り当てられているセキュリティ グループに直接割り当てられたユーザーのみがロールのレビューに表示されます。

### アクセス レビューを更新する

1 つ以上のアクセス レビューが開始されたら、既存のアクセス レビューの設定を変更または更新できます。 考慮する必要があるいくつかの一般的なシナリオを次に示します。

- **レビュー担当者の追加と削除** - アクセス レビューを更新するときに、プライマリ レビュー担当者に加えてフォールバック レビュー担当者を追加することもできます。 プライマリ レビュー担当者は、アクセス レビューを更新するときに削除される可能性があります。 ただし、フォールバック レビュー担当者は、設計上、取り外し可能ではありません。

    注

    フォールバック レビュー担当者は、レビュー担当者の種類がマネージャーの場合にのみ追加できます。 レビュー担当者の種類が選択されたユーザーの場合は、プライマリ レビュー担当者を追加できます。
- **レビュー担当者に通知** する - アクセス レビューを更新するときに、[詳細設定] でアラーム オプションを有効にすることを選択できます。 有効にすると、ユーザーはレビュー期間の途中で電子メール通知を受け取ります。 レビュー担当者は、レビューが完了したかどうかに関係なく通知を受け取ります。

    [Image: アクセス レビュー設定のリマインダー オプションのスクリーンショット。]
- **設定の更新** - アクセス レビューが定期的な場合は、[現在] と [シリーズ] の下に別々の設定があります。 [現在] の設定を更新すると、現在のアクセス レビューに対する変更だけが適用され、[シリーズ] の設定を更新すると、今後のすべての定期的発生の設定が更新されます。

    [Image: アクセス レビューの設定ページのスクリーンショット。]

注

Azure プランの AOBO (代理管理者) を使用した Azure リソースのアクセス レビューの作成はサポートされていません。 AOBO 経由で顧客のサブスクリプションを管理している CSP パートナーの場合、独自の (パートナー) テナントからアクセス レビューを作成することはできません。**対処法:** CSP パートナーに必要なアクセス許可を持つ **ゲスト ユーザー** として顧客のテナントに追加し、 **顧客のテナント内から**アクセス レビューを作成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-deployment-plan"} -->
## Privileged Identity Management のデプロイを計画する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-deployment-plan
- Summary: Microsoft Entra 組織に Privileged Identity Management (PIM) をデプロイする方法について説明します。

### 概要

**Privileged Identity Management (PIM)** は、時間ベースおよび承認ベースのロールのアクティブ化を提供し、重要なリソースへの過剰なアクセス許可、不要なアクセス許可、または誤用されるアクセス許可のリスクを軽減します。 これらのリソースには、Microsoft Entra ID、Azure、および Microsoft 365 や Microsoft Intune などのその他の Microsoft Online Services 内のリソースが含まれます。

PIM を使用すると、特定のスコープで特定のアクション セットを許可することができます。 組み込まれている主な機能は次のとおりです。

- リソースに対する **Just-In-Time** の特権アクセスを提供する
- グループの PIM の**メンバーシップまたは所有権の資格**を割り当てる
- 開始日と終了日を使用した**期限付き**アクセス権をリソースに割り当てる
- 特権ロールをアクティブ化するために**承認**を要求する
- ロールをアクティブ化するために**多要素認証**を適用する
- ロールをアクティブ化するために**条件付きアクセス ポリシー**を適用する (パブリック プレビュー)
- なぜユーザーをアクティブ化するのかを把握するために**理由**を使用する
- 特権ロールがアクティブ化されたときに**通知**を受ける
- ユーザーにロールがまだ必要であることを確認するために**アクセス レビュー**を実施する
- 社内監査または外部監査に使用する**監査履歴**をダウンロードする

このデプロイ計画を最大限に活用するには、[Privileged Identity Management が何であるか](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure)についてのすべての概要を把握することが重要です。

### PIM を理解する

このセクションの PIM の概念は、組織の特権 ID 要件を理解するのに役立ちます。

#### PIM で管理できる内容

現在、PIM を使用できる対象は次のとおりです。

- **Microsoft Entra ロール** – ディレクトリ ロールと呼ばれることもあります。Microsoft Entra ロールには、組み込みロールや、Microsoft Entra IDやその他のMicrosoft 365 オンライン サービスを管理するためのカスタム ロールが含まれます。
- **Azure ロール** – 管理グループ、サブスクリプション、リソース グループ、およびリソースへのアクセスを許可する、Azureのロールベースのアクセス制御 (RBAC) ロール。
- **グループの PIM** - Microsoft Entra セキュリティ グループのメンバーロールと所有者ロールへの Just-In-Time アクセスを設定します。 グループの PIM を使用すると、Microsoft Entra ロールと Azure ロール用に PIM を設定する別の手段が得られるだけでなく、Intune、Azure Key Vault、Azure Information Protection などの Microsoft オンライン サービス全体で、他のアクセス許可用に PIM を設定することもできます。 グループがアプリのプロビジョニング用に構成されている場合、グループ メンバーシップをアクティブ化すると、クロスドメイン ID 管理システム (SCIM) プロトコルを使って、アプリケーションへのグループ メンバーシップ (プロビジョニングされていない場合はユーザー アカウントも) のプロビジョニングがトリガーされます。

これらのロールまたはグループには、以下を割り当てることができます。

- **ユーザー**- Microsoft Entra ロール、Azure ロール、グループの PIM にジャスト イン タイム アクセスを取得するため。
- **グループ** - グループ内のユーザーが、Microsoft EntraロールとAzureロールへの Just-In-Time アクセスを取得する。 Microsoft Entra ロールの場合、グループは、ロールに割り当て可能であると示されている、新しく作成されたクラウド グループでなければなりません。それに対し、Azure ロールの場合、グループは、任意の Microsoft Entra セキュリティ グループにすることができます。 グループの PIM にグループを割り当てたり入れ子にしたりすることは推奨されません。

注

Microsoft Entra ロール、Azure ロール、および PIM for Groups の対象としてサービス プリンシパルを割り当てることはできませんが、時間制限付きのアクティブな割り当てを 3 つすべてに付与することはできます。

#### 最小限の特権の原則

ユーザーには、[タスクの実行に必要な最小限の特権](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/delegate-by-task)を持つロールを割り当てます。 このプラクティスではグローバル管理者の数を最小限にし、代わりに特定のシナリオで特定の管理者ロールが使用されます。

注

Microsoft には、グローバル管理者はほとんどありません。 詳細については、[Microsoft での Privileged Identity Management の使用方法](https://www.microsoft.com/insidetrack/blog/improving-security-by-protecting-elevated-privilege-accounts-at-microsoft/)に関するページを参照してください。

#### 割り当ての種類

割り当てには、**資格**と**アクティブ**の 2 つの種類があります。 ユーザーがロールの対象である場合は、特権タスクを実行する必要があるときにロールをアクティブ化できます。

それぞれの割り当ての種類に、開始と終了の時間を設定することもできます。 この追加により、次の 4 種類の割り当てが可能になります。

- 永続資格保持者
- 永続的にアクティブ
- 期間限定で有資格 (割り当ての開始と終了の日付が指定されている)
- 期間限定でアクティブ (割り当ての開始と終了の日付が指定されている)

ロールが期限切れになった場合は、これらの割り当てを**延長**または**更新**することができます。

[緊急アクセスアカウント](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/security-emergency-access)以外のロールに対して、永続的にアクティブな割り当てをゼロのままにします。

Microsoft は、組織が[全体管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)ロールが永続的に割り当てられる 2 つのクラウド専用緊急アクセス アカウントを作成することを推奨しています。 このようなアカウントは高い特権を持っており、特定のユーザーには割り当てられません。 これらのアカウントは、通常のアカウントが使用できない、またはすべての管理者が誤ってロックアウトされたときに限定される緊急時あるいは「ブレイクグラス」という非常事態に使用されます。これらのアカウントの作成は、[緊急アクセスアカウントに関する推奨事項](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/security-emergency-access)に従う必要があります。

### プロジェクトを計画する

テクノロジ プロジェクトが失敗した場合、その原因は通常、影響、結果、および責任に対する想定の不一致です。 これらの落とし穴を回避するには、[適切な利害関係者が担当していることを確認](https://learn.microsoft.com/ja-jp/entra/architecture/deployment-plans)し、プロジェクトにおけるその利害関係者の役割がよく理解されていることを確認します。

#### パイロットを計画する

デプロイの各段階で、結果が期待どおりであることを評価していることを確認します。 「[パイロットのベスト プラクティス](https://learn.microsoft.com/ja-jp/entra/architecture/deployment-plans#best-practices-for-a-pilot)」を参照してください。

- 少数のユーザー (パイロット グループ) から開始し、PIM が期待どおりに動作することを確認します。
- ロールまたはグループの PIM に対して設定した構成がすべて正しく機能するかどうかを確認します。
- 十分にテストした後にのみ、運用環境に移行してください。

#### 連絡を計画する

コミュニケーションは、新しいサービスの成功に必要不可欠です。 ユーザー エクスペリエンスがどのように変わるのか、いつ変わるのか、および問題が発生したときにサポートを受ける方法について、ユーザーに事前に連絡します。

内部 IT サポートとの時間を設定し、PIM ワークフローについて説明します。 適切なドキュメントと連絡先情報を提供します。

### テストとロールバックを計画する

注

Microsoft Entra ロールでは、多くの場合、組織はまずグローバル管理者をテストおよびロールアウトします。それに対し、Azure リソースでは、通常、一度に 1 つの Azure サブスクリプションで PIM をテストします。

#### テストを計画する

テスト ユーザーを作成して、実際のユーザーに影響が及んでアプリやリソースへのアクセスが中断される前に、PIM の設定が想定どおりに機能するか確認します。 テスト計画を作成して、予想される結果と実際の結果を比較します。

次の表にテスト ケースの例を示します。

| 役割 | アクティブ化中の期待される動作 | 実際の結果 |
| --- | --- | --- |
| グローバル管理者 | - MFAを必須とする<br>- 承認を要求する<br>- 条件付きアクセス コンテキストが必須 (パブリック プレビュー)<br>- 承認者が通知を受け取り、承認できる<br>- ロールの有効期限が事前に設定された時間後に切れる |  |

Microsoft Entra IDと Azure リソースのどちらのロールについても、これらのロールを取得するユーザーが示されていることを確認します。 さらに、ステージング環境で PIM をテストするときは、次のロールを考慮してください。

| 役割 | Microsoft Entra ロール | Azure リソース ロール | グループ向け PIM |
| --- | --- | --- | --- |
| グループのメンバー |  |  | x |
| ロールのメンバー | x | x |  |
| IT サービス所有者 | x |  | x |
| サブスクリプションまたはリソース所有者 |  | x | x |
| グループの PIM 所有者 |  |  | x |

#### ロールバックを計画する

PIM が運用環境で必要とされているとおりに動作しない場合は、ロールの割り当てをもう一度資格からアクティブに変更することができます。 構成した各ロールについて、割り当ての種類が**対象**であるすべてのユーザーの省略記号 **(...)** を選択します。 それから、 **[Make active](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/アクティブにする)** オプションを選択し、ロールの割り当てを**アクティブ**にし直すことができます。

### Microsoft Entra ロールの PIM を計画および実装する

Microsoft Entra ロールを管理するように PIM を準備するには、これらのタスクに従います。

#### 特権ロールを検出し、軽減する

組織内の特権ロールを持つユーザーのリスト。 割り当て対象のユーザーを確認し、ロールが不要になった管理者を特定して、割り当てから削除します。

[Microsoft Entra ロールのアクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review)を使用して、割り当ての検出、レビュー、承認または削除を自動化することができます。

#### PIM によって管理されるロールを決定する

最も多くのアクセス許可を持つ Microsoft Entra ロールの保護を優先します。 組織でどのデータとアクセス許可を最も機密性の高いものと見なすかも重要です。

まず、すべての全体管理者およびセキュリティ管理者ロールが PIM を使用して管理されていることを確認します。これらは、侵害された場合に最も大きな損害を生じさせる可能性のあるユーザーであるためです。 次に、攻撃に対して脆弱であると考えられる、管理が必要なその他のロールについて検討します。

Privileged ラベルを使うと、PIM で管理可能な高い特権を持つロールを識別できます。 Privileged ラベルは Microsoft Entra 管理センターの[**\[ロールと管理者\]**](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/privileged-roles-permissions?tabs=admin-center)に存在します。 詳細については、記事「[Microsoft Entra の組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)」を参照してください。

#### Microsoft Entra ロールの PIM 設定を構成する

 組織が使用するすべての特権Microsoft Entraロールの [PIM 設定を下書きして構成](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings)します。

次の表は、設定の例を示しています。

| 役割 | MFA 必須 | 条件付きアクセスを要求 | 通知 | インシデントチケット | 承認を要求 | 承認者 | アクティブ化期間 | アクセス権限管理者 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| グローバル管理者 | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | その他のグローバル管理者 | 1 時間 | 緊急アクセス アカウント |
| Exchange 管理者 | ✔️ | ✔️ | ✔️ | ❌ | ❌ | なし | 2時間 | なし |
| ヘルプデスク管理者 | ❌ | ❌ | ❌ | ✔️ | ❌ | なし | 8 時間 | なし |

#### Microsoft Entra ロールを割り当ててアクティブ化する

PIM での Microsoft Entra ロールの場合、他の管理者の割り当てを管理できるのは、特権ロール管理者またはグローバル管理者ロールに属しているユーザーだけです。 グローバル管理者、セキュリティ管理者、グローバル閲覧者、セキュリティ閲覧者も、PIM における Microsoft Entra ロールへの割り当てを表示できます。

次の各手順の手順に従います。

1. [適格な割り当てを付与する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-add-role-to-user)。
2. [資格のあるユーザーが自分のMicrosoft Entra ロールを Just-In-Time でアクティブ化できるようにします](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-activate-role)。

ロールが有効期限に近づいたら、[PIM を使用してロールを延長または更新します](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-renew-extend)。 ユーザーが開始するどちらのアクションにも、グローバル管理者または特権ロール管理者からの承認が必要です。

これらの重要なイベントが Microsoft Entra ロールで発生すると、PIM から特権管理者に、ロール、イベント、通知の設定に応じて[メール通知と週次ダイジェスト メールが送信](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-email-notifications)されます。 これらのメールには、ロールのアクティブ化や更新など、関連するタスクへのリンクが含まれている場合もあります。

注

これらの PIM タスクは、[Microsoft Entra ロールの Microsoft Graph API を使用して](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-apis)実行することもできます。

#### PIM アクティブ化要求を承認または拒否する

代理承認者は、承認の要求が保留されると電子メール通知を受け取ります。 [Azure リソース ロールをアクティブ化する要求を承認または拒否](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-approval-workflow)するには、こちらの手順に従います。

#### Microsoft Entra ロールの監査履歴を表示する

 Microsoft Entra ロールの過去 30 日以内[のすべてのロールの割り当てとアクティブ化の監査履歴を表示](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-use-audit-log)します。 グローバル管理者または特権ロール管理者の場合は、監査ログにアクセスできます。

少なくとも 1 人の管理者がすべての監査イベントを週単位で精査し、監査イベントを毎月手動でエクスポートします。

#### Microsoft Entra ロールのセキュリティ アラート

 不審で安全でないアクティビティが発生した場合にアラートをトリガーするように、[Microsoft Entra ロールのセキュリティ アラート](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-configure-security-alerts)を構成します。

### Azure リソース ロール用の PIM を計画して実装する

Azure リソース ロールを管理するように PIM を準備するには、これらのタスクに従います。

#### 特権ロールを検出し、軽減する

各サブスクリプションまたはリソースにアタッチされている所有者およびユーザー アクセス管理者割り当てを最小限にし、不要な割り当てを削除します。

グローバル管理者は、[すべての Azure サブスクリプションを管理するようにアクセス権を昇格](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/elevate-access-global-admin)できます。 その後、各サブスクリプション所有者を見つけ、協力して、それらのサブスクリプション内の不要な割り当てを削除することができます。

[Azure リソースのアクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review)を使用して監査し、不要なロール割り当てを削除します。

#### PIM によって管理されるロールを決定する

Azure リソース用の PIM を使用して管理する必要があるロール割り当てを決定するときには、まず、組織で最も重要な[管理グループ](https://learn.microsoft.com/ja-jp/azure/governance/management-groups/overview)、サブスクリプション、リソース グループ、リソースを特定する必要があります。 管理グループを使用して、組織内のすべてのリソースを整理することを検討してください。

PIM を使用して、すべてのサブスクリプション所有者ロールとユーザー アクセス管理者ロールを管理します。

サブスクリプション所有者と協力して、各サブスクリプションによって管理されているリソースをドキュメント化し、侵害された場合の各リソースのリスク レベルを分類します。 リスク レベルに基づいて、PIM でのリソース管理に優先順位を付けます。 これには、サブスクリプションにアタッチされているカスタム リソースも含まれます。

重要なサービスのサブスクリプションまたはリソース所有者と協力して、機密性の高いサブスクリプションまたはリソース内のすべてのロールに対して PIM ワークフローを設定します。

重要でないサブスクリプションまたはリソースの場合は、すべてのロールに対して PIM を設定する必要はありません。 しかし、所有者ロールとユーザー アクセス管理者ロールについては、PIM で引き続き保護する必要があります。

#### Azure リソース ロールの PIM 設定を構成する

 PIM で保護する予定のAzure リソース ロールの[設定を下書きして構成](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-configure-role-settings)します。

次の表は、設定の例を示しています。

| 役割 | MFA 必須 | 通知 | 条件付きアクセスを要求 | 承認を要求 | 承認者 | アクティブ化期間 | アクティブな管理者 | アクティブな有効期限 | 有資格の有効期限 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 重要なサブスクリプションの所有者 | ✔️ | ✔️ | ✔️ | ✔️ | サブスクリプションのその他の所有者 | 1 時間 | なし | 該当なし | 3 か月 |
| それほど重要ではないサブスクリプションのユーザー アクセス管理者 | ✔️ | ✔️ | ✔️ | ❌ | なし | 1 時間 | なし | 該当なし | 3 か月 |

#### Azure リソース ロールを割り当ててアクティブ化する

PIM での Azure リソース ロールの場合、所有者またはユーザー アクセス管理者だけが、他の管理者の割り当てを管理することができます。 特権ロール管理者、セキュリティ管理者、またはセキュリティ閲覧者であるユーザーは、既定では、Azure リソース ロールへの割り当てを表示するアクセス権を持っていません。

以下のリンクの指示に従います。

1. [適格な割り当てを付与する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-assign-roles)。
2. [対象となるユーザーに対して、Azureロールのジャストインタイムのアクティブ化を許可](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-activate-your-roles)します。

特権ロールの割り当てが有効期限に近づいたら、[PIM を使用してロールを延長または更新します](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-renew-extend)。 どちらのユーザー開始アクションにも、リソース所有者またはユーザー アクセス管理者からの承認が必要です。

Azure リソース ロールでこれらの重要なイベントが発生すると、PIM から所有者とユーザー アクセス管理者に、[電子メール通知](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-email-notifications)が送信されます。 これらのメールには、ロールのアクティブ化や更新など、関連するタスクへのリンクが含まれている場合もあります。

注

これらの PIM タスクは、[Azure リソース ロールの Microsoft Azure Resource Manager API を使用して](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-apis)実行することもできます。

#### PIM アクティブ化要求を承認または拒否する

[Microsoft Entraロールのアクティブ化要求を承認または拒否](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-approval-workflow)する- 委任された承認者は、要求が承認待ちのときに電子メール通知を受け取ります。

#### Azure リソース ロールの監査履歴を表示する

 Azure リソース ロールの過去 30 日以内[のすべての割り当てとアクティブ化の監査履歴を表示](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/azure-pim-resource-rbac)します。

#### Azure リソース ロールに対するセキュリティ アラート

 不審で安全でないアクティビティがある場合にアラートをトリガーする、[Azure リソース ロール用のセキュリティ アラート](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-configure-alerts)を構成します。

### グループ用の PIM の計画と実装

グループの PIM を管理するように PIM を準備するには、これらのタスクに従います。

#### グループの PIM を検出する

一部のユーザーは、PIM を通じて Microsoft Entra ロールに対して資格のある割り当てを 5 つまたは 6 つ持っている可能性があります。 各ロールを個別にアクティブにする必要があるため、生産性が低下する可能性があります。 さらに悪いことに、多数の Azure リソースが割り当てられている場合もあり、問題が悪化します。

この場合は、グループの PIM を使用する必要があります。 グループの PIM を作成し、複数のロールに対して永続的にアクティブにアクセスできるようにします。 「[グループ向けの Privileged Identity Management (PIM) (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/concept-pim-for-groups)」を参照してください。

#### グループ用の PIM の設定を構成する

 PIM で保護する予定のグループの PIM の[設定を下書きして構成](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-role-settings)します。

次の表は、設定の例を示しています。

| 役割 | MFA 必須 | 通知 | 条件付きアクセスを要求 | 承認を要求 | 承認者 | アクティブ化期間 | アクティブな管理者 | アクティブな有効期限 | 有資格の有効期限 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 所有者 | ✔️ | ✔️ | ✔️ | ✔️ | リソースのその他の所有者 | 1 時間 | なし | 該当なし | 3 か月 |
| メンバー | ✔️ | ✔️ | ✔️ | ❌ | なし | 5 時間 | なし | 該当なし | 3 か月 |

#### グループの PIM の適格性を割り当てる

グループ [PIM のメンバーまたは所有者に資格を割り当てることができます。](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-assign-member-owner) 1 回のアクティブ化だけで、リンクされているすべてのリソースにアクセスできます。

注

ユーザーにロールを割り当てるのと同じ方法で、1 つまたは複数の Microsoft Entra および Azure リソースのロールにグループを割り当てることができます。 1 つの Microsoft Entra 組織 (テナント) には、最大 500 個のロール割り当て可能なグループを作成できます。

[Image: グループの PIM の適格性を割り当てる図。]

グループの割り当てが有効期限に近づいたら、[PIM を使用してグループの割り当てを延長または更新します](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-renew-extend)。 この操作には、グループ所有者の承認が必要です。

#### PIM アクティブ化要求を承認または拒否する

アクティブ化の承認を必要とするようにグループの PIM のメンバーと所有者を構成し、Microsoft Entra 組織からユーザーまたはグループを代理承認者として選択します。 特権ロール管理者の作業負荷を減らすには、グループごとに 2 人以上の承認者を選択することをお勧めします。

[グループの PIM のロールアクティブ化要求を承認または拒否します](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-approval-workflow)。 委任された承認者は、要求が承認を待っているときに電子メール通知を受け取ります。

#### グループの PIM の監査履歴を表示する

 グループの PIM について、[過去 30 日以内のすべての割り当てとアクティブ化の監査履歴を表示](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-audit)します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-email-notifications"} -->
## Privileged Identity Management (PIM) のメール通知 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-email-notifications
- Summary: Microsoft Entra Privileged Identity Management (PIM) でのメール通知について説明します。

### 概要

Privileged Identity Management (PIM) を使うと、Microsoft Entra 組織で、ロールが割り当てられたり、アクティブ化されたりした場合などの重要なイベントがいつ発生したかを知ることができます。 Privileged Identity Management では、自分やその他の参加者に電子メール通知が送信されるため、常に最新情報を取得できます。 これらのメールには、ロールのアクティブ化や更新など、関連するタスクへのリンクが含まれている場合もあります。 この記事では、これらの電子メールがどのように表示されるかや、それらがいつ誰に送信されるのかについて説明します。

注

Privileged Identity Management の 1 つのイベントで、複数の受信者 (担当者、承認者、管理者) 宛の電子メール通知を生成できます。 1 つのイベントごとに送信される通知の最大数は 1,000 です。 受信者の数が 1,000 人を超える場合は、最初の 1,000 人の受信者のみが電子メール通知を受信します。 これにより、他の担当者、管理者、または承認者が Microsoft Entra ID と Privileged Identity Management でアクセス許可を使用できなくなります。

### 送信者の電子メール アドレスと件名行

Microsoft Entra ID と Azure リソースの両方のロールに関して Privileged Identity Management から送信される電子メールには、次の送信者メール アドレスが含まれています。

- メール アドレス: `MSSecurity-noreply@microsoft.com`
- 表示名: **Microsoft Security**

重要

`azure-noreply@microsoft.com`は非推奨となり、PIM 電子メール通知を送信しなくなりました。

これらの電子メールの件名行には、**PIM** というプレフィックスが付けられます。 次に例を示します。

- PIM:Alain Charon にバックアップ リーダー ロールが永続的に割り当てられました

### アクティブ化承認の電子メールのタイミング

ユーザーが各自のロールをアクティブにし、ロールの設定で承認が必要な場合、承認者は承認ごとに次の 2 通の電子メールを受け取ります。

- ユーザーのアクティブ化要求を承認または拒否する要求 (要求承認エンジンによって送信されます)
- ユーザーの要求が承認された (要求承認エンジンによって送信されます)

また、グローバル管理者と特権ロール管理者は、各承認で次の電子メールを受信します。

- ユーザーのロールがアクティブ化された (Privileged Identity Management により送信されます)

要求承認エンジンによって送信される最初の 2 つの電子メールは、遅延する場合があります。 現在、90% のメールには 3 ~ 10 分かかりますが、顧客の 1% の場合、最大 15 分の長さになる可能性があります。

最初の電子メールが送信される前に Azure portal で承認要求が承認された場合、最初の電子メールはトリガーされず、他の承認者は承認要求の電子メール通知を受信しません。 他の承認者が電子メールを受け取っていないように見えるかもしれませんが、それは想定されている動作です。

### Microsoft Entra ロールの通知

Privileged Identity Management は、Microsoft Entra ロールに関して次のイベントが発生したときに電子メールを送信します。

- 特権ロールのアクティブ化が承認待ちのとき
- 特権ロールのアクティブ化要求が完了したとき
- Microsoft Entra Privileged Identity Management が有効になったとき

Microsoft Entra ロールに対するこれらの電子メールをどのユーザーが受信するかは、ロール、イベント、通知設定によって決まります。

| ユーザー | ロールのアクティブ化が承認待ち | ロールのアクティベーションリクエストが完了した | PIM が有効になった |
| --- | --- | --- | --- |
| 特権ロール管理者(アクティブ化) | はい (明示的な承認者が指定されていない場合のみ) | はい\* | はい |
| セキュリティ管理者(アクティブ化) | いいえ | はい\* | はい |
| グローバル管理者(アクティブ化) | いいえ | はい\* | はい |

\* [**通知**設定](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings)が**有効**に設定されている場合。

ユーザーが架空の Contoso 組織の Microsoft Entra ロールをアクティブ化したときに送信される電子メールの例を次に示します。

[Image: Microsoft Entra ロールに関する新しい Privileged Identity Management 電子メールを示すスクリーンショット。]

#### Microsoft Entra のロールに関する毎週の特権アイデンティティ管理ダイジェストメール

Microsoft Entra ロールに関する週間 Privileged Identity Management サマリー電子メールは、Privileged Identity Management が有効になっている特権ロール管理者、セキュリティ管理者、およびグローバル管理者に送信されます。 この毎週の電子メールには、その週の Privileged Identity Management アクティビティと特権ロールの割り当てのスナップショットが記載されています。 パブリック クラウド上の Microsoft Entra 組織でのみ使用できます。 電子メールの例を次に示します。

[Image: Microsoft Entra ロールに関する週間 Privileged Identity Management ダイジェスト電子メールを示すスクリーンショット。]

電子メールに含まれるもの:

| タイル | 説明 |
| --- | --- |
| **[Users activated](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/アクティブ化されたユーザー)** | 組織内でユーザーの有資格ロールがアクティブ化された回数です。 |
| **[Users made permanent](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/永続化されたユーザー)** | 有資格割り当てを持つユーザーが永続化された回数です。 |
| **Privileged Identity Management でのロールの割り当て** | Privileged Identity Management の内部でユーザーに資格のあるロールが割り当てられた回数。 |
| **[Role assignments outside of PIM](PIM の外部でのロール割り当て)** | Privileged Identity Management の外部 (Microsoft Entra ID の内部) でユーザーに永続的なロールが割り当てられた回数。 このアラートと付属する電子メールはアラート設定を開くことで有効にしたり、無効にしたりできます。 |

**[Overview of your top roles](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/上位ロールの概要)** セクションには、各ロールの永続管理者と有資格管理者の合計数に基づいて、組織内の上位 5 つのロールが一覧表示されます。 **[アクションの実行]** リンクをクリックすると、[\[検出と分析情報\]](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-security-wizard) が開き、そこから永続管理者を有資格管理者に一括変換することができます。

### Azure リソース ロール向けの通知

注

PIM では、*対象* 所有者は、必要に応じてアクティブ化できるグループを管理するための特定のタスクを実行するための Just-In-Time (JIT) 特権アクセス権を持つユーザーです。 これは、グループを管理するための継続的なアクセス権を持つ "永続的な" 所有者とは異なります。 グループの JIT 所有権の詳細については、「[Privileged Identity Management でグループの資格を割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-assign-member-owner)」を参照してください。

グループ所有者は、メンバーの追加または削除、有効期限が近づいているグループの更新、グループへの参加要求の承認など、グループを管理できます。 PIM では、Azure リソース ロールに関する次のイベントが発生した際、"永続的な" 所有者、"有資格" 所有者、ユーザー アクセス管理者にメールが送信されます。

- ロールの割り当てが承認待ちのとき
- ロールが割り当てられたとき
- ロールの期限切れが近づいているとき
- ロールが延長の資格を有する場合
- ロールがエンド ユーザーによって更新されたとき
- ロールのアクティブ化要求が完了したとき

Privileged Identity Management は、Azure リソース ロールに関して次のイベントが発生したときにエンド ユーザーに電子メールを送信します。

- ユーザーにロールが割り当てられたとき
- ユーザーのロールが期限切れになったとき
- ユーザーのロールが延長されたとき
- ユーザーのロールのアクティブ化要求が完了したとき

ユーザーに架空の Contoso 組織の Azure リソース ロールが割り当てられたときに送信される電子メールの例を次に示します。

[Image: Azure リソース ロールに関する新しい Privileged Identity Management 電子メールを示すスクリーンショット。]

### グループの PIM 通知

次のイベントがグループ割り当ての PIM において発生した場合にのみ、Privileged Identity Management は永続的な所有者にメールを送信します。

- 所有者ロールまたはメンバー ロールの割り当てが承認待ちのとき
- 所有者ロールまたはメンバー ロールが割り当てられたとき
- 所有者ロールまたはメンバーロールの期限が切れそうなとき
- 所有者ロールまたはメンバー ロールが延長資格を得たとき
- 所有者ロールまたはメンバー ロールがエンド ユーザーによって更新されたとき
- 所有者ロールまたはメンバー ロールのアクティブ化要求が完了したとき

グループの PIM のロールの割り当てで次のイベントが発生した場合、Privileged Identity Management によってエンド ユーザーにメールが送信されます。

- ユーザーに所有者ロールまたはメンバー ロールが割り当てられたとき
- ユーザーの所有者ロールまたはメンバー ロールの有効期限が切れている場合
- ユーザーの所有者ロールまたはメンバー ロールが拡張されたとき
- ユーザーの所有者またはメンバー ロールのアクティブ化要求が完了したとき
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-getting-started"} -->
## PIM の使用を開始する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-getting-started
- Summary: Microsoft Entra 管理センターで Privileged Identity Management (PIM) を有効にして使用を開始する方法を説明します。

### 概要

Privileged Identity Management (PIM) を使用すると、Azure Microsoft Entra 組織内のアクセス権を管理、制御、および監視できます。 PIM を使用すると、Azure リソースや Microsoft Entra リソースのほか、Microsoft 365 や Microsoft Intune などのその他の Microsoft オンライン サービスへのアクセスを、必要に応じて適切なタイミングで提供できます。

この記事では、Privileged Identity Management (PIM) を有効にしてその使用を開始する方法について説明します。

### 前提条件

Privileged Identity Management を使用するには、Microsoft Entra ID P2 または Microsoft Entra ID ガバナンス ライセンスが必要です。 ライセンスの詳細については、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。

アプリ ロール (プレビュー) の PIM には、Microsoft Entra ID ガバナンス ライセンスが必要です。

資格のあるアプリ ロールの割り当てまたは期限付きアプリ ロールの割り当てを持つユーザーと、要求承認者には、ライセンスの適用範囲を設定する必要があります。

プレビュー開始時に、ライセンスを保有するテナントは、アプリ ロール用 PIM に自動的にアクセスできるようになります。 テナントの登録または有効化の手順は必要ありません。

アプリ ロール向け PIM (プレビュー) は、すべてのクラウドで利用できます。 ライセンス要件を超える追加のテナントの前提条件や除外はありません。

### ロールの割り当てのアクティブ化

Microsoft Entra テナントに Microsoft Entra ID P2 または Microsoft Entra ID ガバナンス ライセンスがある場合、アクティブなロールの割り当てを持つユーザーは次の操作を実行できます。

- Microsoft Entra ID で **[ロールと管理者** ] ページを開き、ロールを選択します。
- **Privileged Identity Management ページを**開きます。
- [Microsoft Entra roles API](https://learn.microsoft.com/ja-jp/graph/identity-network-access-overview/) を使用して PIM を呼び出します。

Microsoft Entra では、次の方法でテナントの PIM が有効になります。

- すぐに開始して、Microsoft Entra ロールの有資格または期限付き割り当てを作成できます。
- グローバル管理者または特権ロール管理者は、PIM の週次ダイジェストなど、他のメールの受信を開始できます。
- PIM サービス プリンシパル名 (MS-PIM) は、ロールの割り当て管理に関連する監査ログ イベントに記載されている場合があります。

これらの動作は想定されており、ワークフローに影響を与えることはありません。

### Microsoft Entra ロール用に PIM を準備する

Microsoft Entra ロールを管理するために Privileged Identity Management を準備するために推奨されるタスクを次に示します。

1. [Microsoft Entraロールの設定を構成する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings)
2. [資格に応じて割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-add-role-to-user)
3. [対象ユーザーに対して、Microsoft Entra ロールの Just-In-Time のアクティブ化を許可する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-activate-role)

### Azure ロール用に PIM を準備する

サブスクリプションの Azure ロールを管理するために Privileged Identity Management を準備するために推奨されるタスクを次に示します。

1. [Azureロールの設定を構成する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-configure-role-settings)
2. [資格に応じて割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-assign-roles)
3. [資格のあるユーザーが just-in-time で自分のAzure ロールをアクティブ化できるようにする](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-activate-your-roles)

### アプリ ロール用に PIM を準備する (プレビュー)

アプリ ロールに PIM を使用して、アプリケーションによって定義されたロールに対する資格のある割り当てをユーザーに付与します。 ユーザーは、アクセスが必要な場合はそれらの割り当てをアクティブ化し、完了したら非アクティブ化します。 背景については、 [アプリ ロール (プレビュー) の PIM を](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/concept-pim-for-app-roles)参照してください。

既存のアプリ ロールを持つアプリケーションは、PIM で直接管理できます。 アプリケーションのオンボードや管理下に置く手順は必要ありません。

アプリロールを管理するためにPrivileged Identity Managementを準備するために推奨されるタスクを次に示します。

1. [アプリ ロール設定を構成する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-settings)。
2. [資格に応じて割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-assign)。
3. [対象ユーザーがアプリ ロールを Just-In-Time でアクティブ化できるようにします](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/app-roles-activate)。

アプリ ロール エクスペリエンスを開くには、[Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインし、**ID ガバナンス**&gt;&gt;**App Roles (プレビュー)** を参照します。

### タスクへの移動

Privileged Identity Management の設定が済んだら、使用してみることができます。

[Image: [タスク]、[管理]、[アクティビティ]、[トラブルシューティング + サポート] オプションを示すPrivileged Identity Managementのナビゲーション ウィンドウを示すスクリーンショット。]

| メニュー項目 | 説明 |
| --- | --- |
| **自分のロール** | 自分に割り当てられている適格でアクティブなロールの一覧が表示されます。 **[自分のロール]** では、割り当てられている適格なロールをアクティブにできます。 |
| **個人の要求** | 適格なロール割り当てのアクティブ化の保留中要求が表示されます。 |
| **申請の承認** | 承認できるディレクトリ内のユーザーが対象ロールをアクティブ化するための要求の一覧を表示します。 |
| **アクセスのレビュー** | 自分または他のユーザーのアクセスをレビューしているかどうかに関係なく、完了するように割り当てられているアクティブなアクセス レビューを一覧表示します。 |
| **Microsoft Entra のロール** | Microsoft Entra ロールの割り当てを管理するための特権ロール管理者のダッシュボードと設定を表示します。 このダッシュボードは、特権ロール管理者ではないすべてのユーザーに対して無効になります。 これらのユーザーは、[ **マイ ビュー**] というタイトルの特別なダッシュボードにアクセスできます。 **マイ ビュー** ダッシュボードには、組織全体ではなく、ダッシュボードにアクセスしているユーザーに関する情報のみが表示されます。 |
| **グループ** | グループの Just-In-Time メンバーシップまたはグループの Just-In-Time 所有権を管理します。 グループでは、Microsoft Entra ロール、Azure ロール、およびその他のさまざまなシナリオにアクセスできます。 |
| **Azure リソース** | Azure リソース ロールの割り当てを管理するための特権ロール管理者のダッシュボードと設定を表示します。 このダッシュボードは、特権ロール管理者ではないすべてのユーザーに対して無効になります。 これらのユーザーは、[ **マイ ビュー**] というタイトルの特別なダッシュボードにアクセスできます。 **マイ ビュー** ダッシュボードには、組織全体ではなく、ダッシュボードにアクセスしているユーザーに関する情報のみが表示されます。 |
| **アプリ ロール (プレビュー)** | アプリケーションの一覧を表示します。 アプリ ロールを操作するアプリケーションを選択します。 使用可能な管理タスクとセルフサービス タスクは、アクセス許可と割り当てによって異なります。 |
| **自分の監査履歴** | すべてのロールのアクティブ化と割り当てを含め、PIM 監査履歴を表示します。 |
| **トラブルシューティング** | PIM の一般的な問題の診断と解決に関するヘルプを表示します。 |
| **新しいサポート リクエスト** | PIM 関連の問題のサポート 要求を作成します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-how-to-add-role-to-user"} -->
## PIM で Microsoft Entra ロールを割り当てる - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-add-role-to-user
- Summary: Privileged Identity Management (PIM) で Microsoft Entra ロールを割り当てる方法について説明します。

### 概要

Microsoft Entra ID を使用すると、グローバル管理者は **永続的な** Microsoft Entra 管理者ロールの割り当てを行うことができます。 これらのロールの割り当ては、 [Microsoft Entra 管理センター](https://entra.microsoft.com) または [PowerShell コマンド](https://learn.microsoft.com/ja-jp/powershell/module/azuread/#directory_roles)を使用して作成できます。

永続的な管理ロールの割り当ては、特権ロール管理者が Microsoft Entra Privileged Identity Management (PIM) サービスを使用して行うこともできます。 さらに、特権ロール管理者は、ユーザーを Microsoft Entra 管理者ロールの **対象** にすることができます。 管理者候補は必要なときにロールをアクティブ化できます。作業が完了すると、そのアクセス許可は期限切れになります。

Privileged Identity Management では、組み込みロールとカスタム Microsoft Entra ロールの両方がサポートされます。 Microsoft Entra カスタム ロールの詳細については、「Microsoft [Entra ID でのロールベースのアクセス制御」を](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/custom-overview)参照してください。

注

ロールが割り当てられている場合、割り当ては次のようになります。

- 5 分未満の期間は割り当てることができません。
- 割り当てられてから 5 分以内に削除することはできません。

::: zone pivot="portal"

### ロールの割り当て

ユーザーを Microsoft Entra 管理者ロールの候補にするには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)としてサインインします。
2. **[ID ガバナンス]**&gt;、**[Privileged Identity Management]**&gt;、**[Microsoft Entra ロール]** を参照します。
3. [ **ロール]** を選択すると、Microsoft Entra アクセス許可のロールの一覧が表示されます。

    [Image: [割り当ての追加] アクションが選択されている [ロール] ページのスクリーンショット。]
4. [ **割り当ての追加]** を選択して、[ **割り当ての追加] ページを** 開きます。
5. [ **ロールの選択] を選択** して、[ **ロールの選択** ] ページを開きます。

    [Image: 新しい割り当てペインを示したスクリーンショット。]
6. 割り当てるロールを選択し、ロールに割り当てるメンバーを選択して、[ **次へ**] を選択します。

    ユーザー、グループ、またはエージェント ID を選択できます。 エージェント ID に割り当てることができるロールの一覧については、「 [Microsoft Entra エージェント ID での承認](https://learn.microsoft.com/ja-jp/entra/agent-id/authorization-agent-id)」を参照してください。

    注

    ゲスト ユーザーに Microsoft Entra 組み込みロールを割り当てると、ゲスト ユーザーはメンバー ユーザーと同じアクセス許可を持つよう昇格されます。 メンバーとゲスト ユーザーの既定のアクセス許可の詳細については、「[Microsoft Entra ID の既定のユーザーアクセス許可とは」を](https://learn.microsoft.com/ja-jp/entra/fundamentals/users-default-permissions)参照してください。
7. [**メンバーシップの設定**] ウィンドウの [**割り当ての種類**] の一覧で、[**対象]** または [**アクティブ**] を選択します。

    - **有資格** の割り当てでは、ロールのメンバーがロールを使用するためのアクションを実行する必要があります。 アクションには、多要素認証 (MFA) チェックの実行、業務上の妥当性の指定、指定された承認者に対する承認要求などがあります。
    - **アクティブ**な割り当ての場合、メンバーはロールを使用するために何らかの操作を行う必要はありません。 アクティブとして割り当てられたメンバーは、常にそのロールに割り当てられた特権を持ちます。
8. 特定の割り当て期間を指定するには、開始日時と終了日時のボックスを追加します。 完了したら、[ **割り当て** ] を選択して新しいロールの割り当てを作成します。

    - **永続的**な割り当てに有効期限はありません。 このオプションは、ロールのアクセス許可を頻繁に必要とする永続的なワーカーに対して使用します。
    - **期限付き** 割り当ては、指定した期間の終了時に期限切れになります。 このオプションは、たとえばプロジェクトの終了日時がわかっている、一時的なまたはコントラクト ワーカーで使用します。

    注

    グローバル管理者ロールのアクティブな期限付きロールの割り当ては、グローバル管理者に割り当てられた他のアクティブなロールの割り当てが存在しない場合、有効期限時には削除されません。 つまり、グローバル管理者ロールに対してアクティブなロールの割り当てが最後に割り当てられた場合、そのロールは残ります。 同様に、グローバル管理者ロールに割り当てられた他のロールの割り当てが存在しない場合、つまり最後のグローバル管理者ロールの割り当てである場合、グローバル管理者ロールの有資格の期限付きロールの割り当ては、有効期限時に削除されません。 これは、管理者が誤ってテナントからロックアウトするリスクを最小限に抑えるために行われます。

    [Image: メンバーシップの設定 -日付と時刻を示すスクリーンショット。]
9. ロールが割り当てられると、割り当て状態の通知が表示されます。

    [Image: 新しい割り当て通知を示すスクリーンショット。]

### アクティブなロール割り当てを対象となるロールの割り当てに変換する (プレビュー)

強化された**割り当て**機能を使用して、選択したアクティブな Microsoft Entra ロールの割り当てを、対象となるロールの割り当てに変更します。 このエクスペリエンスはプレビュー段階であり、ロールアウト中です。

既存の PIM ライセンス要件が適用されます。 詳細については、「 [Privileged Identity Management を使用するためのライセンス要件」を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals#privileged-identity-management)参照してください。

グローバル管理者の割り当てを変換する前に、 グローバル管理者のセーフガード と [緊急アクセスアカウントのガイダンス](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/security-emergency-access)を確認してください。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)としてサインインします。
2. **[ID ガバナンス]**&gt;、**[Privileged Identity Management]**&gt;、**[Microsoft Entra ロール]** を参照します。
3. **[割り当て]** を開き、**[アクティブな割り当て]** を選択します。
4. 変換するロール割り当てを選択し、[**割り当ての管理**] を選択します。
5. 割り当てタイプを**対象**に変更し、変更内容を保存してください。
6. **対象となる割り当てを**確認して、選択した割り当てが対象であることを確認します。

ユーザーは、ロールを使用する必要があるときに、[対象となるMicrosoft Entraロールの割り当てをアクティブにする](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-activate-role)必要があります。

::: zone-end

### 制限スコープがあるロールを割り当てる

特定のロールでは、付与されるアクセス許可の範囲を 1 つの管理単位、サービス プリンシパル、またはアプリケーションに制限することができます。 この手順は、管理単位のスコープを持つロールを割り当てる例です。 管理単位によるスコープをサポートするロールの一覧については、「管理単位スコープ [を持つロールの割り当て](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal)」を参照してください。 この機能は、現在 Microsoft Entra 組織に展開されています。

::: zone pivot="portal"

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)としてサインインします。
2. **Entra ID**&gt;**役割と管理者**に移動します。
3. **ユーザー管理者**を選択します。

    [Image: ポータルでロールを開くと、[割り当ての追加] コマンドが使用可能であることを示すスクリーンショット。]
4. **[割り当ての追加]** を選択します。

    [Image: ロールがスコープをサポートしている場合、スコープを選択できることを示すスクリーンショット。]
5. [ **割り当ての追加]** ページでは、次のことができます。

    - ロールに割り当てるユーザーまたはグループを選択します。
    - ロール スコープ (この場合は管理単位) を選択します。
    - スコープの管理単位を選択します。

管理単位と互換性のあるカスタム ロールを割り当てようとすると、[ロール **と管理者** ] ページから開始して、管理単位のスコープを持つロールを割り当てることはできません。 管理単位スコープを持つカスタム ロールを割り当てるには、まず管理単位を開き、次にロールを割り当てる必要があります。 詳細については、「 [管理単位スコープを持つロールの割り当て](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal)」を参照してください。 管理単位の作成については、管理単位の [作成または削除](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/admin-units-manage)を参照してください。

::: zone-end

::: zone pivot="api"

### Microsoft Graph API を使用してロールを割り当てる

PIM 用の Microsoft Graph API の詳細については、「 [特権 ID 管理 (PIM) API を使用したロール管理の概要」を](https://learn.microsoft.com/ja-jp/graph/api/resources/privilegedidentitymanagementv3-overview)参照してください。

PIM API を使用するために必要なアクセス許可については、「 [Privileged Identity Management API について」を](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-apis)参照してください。

#### 終了日なしの有資格

この例は、終了日のない、資格のある割り当てを作成するための HTTP 要求を示しています。 C# や JavaScript などの言語での要求サンプルを含む API コマンドの詳細については、「 [roleEligibilityScheduleRequests の作成](https://learn.microsoft.com/ja-jp/graph/api/rbacapplication-post-roleeligibilityschedulerequests)」を参照してください。

##### HTTP 要求

```HTTP
POST https://graph.microsoft.com/v1.0/roleManagement/directory/roleEligibilityScheduleRequests
Content-Type: application/json

{
    "action": "adminAssign",
    "justification": "Permanently assign the Global Reader to the auditor",
    "roleDefinitionId": "f2ef992c-3afb-46b9-b7cf-a126ee74c451",
    "directoryScopeId": "/",
    "principalId": "aaaaaaaa-bbbb-cccc-1111-222222222222",
    "scheduleInfo": {
        "startDateTime": "2022-04-10T00:00:00Z",
        "expiration": {
            "type": "noExpiration"
        }
    }
}
```

##### HTTP 応答

この例は応答を示しています。 ここに示されている応答オブジェクトは、読みやすくするために短縮されている可能性があります。

```HTTP
HTTP/1.1 201 Created
Content-Type: application/json

{
    "@odata.context": "https://graph.microsoft.com/v1.0/$metadata#roleManagement/directory/roleEligibilityScheduleRequests/$entity",
    "id": "42159c11-45a9-4631-97e4-b64abdd42c25",
    "status": "Provisioned",
    "createdDateTime": "2022-05-13T13:40:33.2364309Z",
    "completedDateTime": "2022-05-13T13:40:34.6270851Z",
    "approvalId": null,
    "customData": null,
    "action": "adminAssign",
    "principalId": "aaaaaaaa-bbbb-cccc-1111-222222222222",
    "roleDefinitionId": "f2ef992c-3afb-46b9-b7cf-a126ee74c451",
    "directoryScopeId": "/",
    "appScopeId": null,
    "isValidationOnly": false,
    "targetScheduleId": "42159c11-45a9-4631-97e4-b64abdd42c25",
    "justification": "Permanently assign the Global Reader to the auditor",
    "createdBy": {
        "application": null,
        "device": null,
        "user": {
            "displayName": null,
            "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee"
        }
    },
    "scheduleInfo": {
        "startDateTime": "2022-05-13T13:40:34.6270851Z",
        "recurrence": null,
        "expiration": {
            "type": "noExpiration",
            "endDateTime": null,
            "duration": null
        }
    },
    "ticketInfo": {
        "ticketNumber": null,
        "ticketSystem": null
    }
}
```

#### アクティブで期限付き

この例では、時間バインドされたアクティブな割り当てを作成するための HTTP 要求を示します。 C# や JavaScript などの言語での要求サンプルを含む API コマンドの詳細については、「 [roleAssignmentScheduleRequests の作成」](https://learn.microsoft.com/ja-jp/graph/api/rbacapplication-post-roleassignmentschedulerequests)を参照してください。

##### HTTP 要求

```HTTP
POST https://graph.microsoft.com/v1.0/roleManagement/directory/roleAssignmentScheduleRequests 

{
    "action": "adminAssign",
    "justification": "Assign the Exchange Recipient Administrator to the mail admin",
    "roleDefinitionId": "31392ffb-586c-42d1-9346-e59415a2cc4e",
    "directoryScopeId": "/",
    "principalId": "aaaaaaaa-bbbb-cccc-1111-222222222222",
    "scheduleInfo": {
        "startDateTime": "2022-04-10T00:00:00Z",
        "expiration": {
            "type": "afterDuration",
            "duration": "PT3H"
        }
    }
}
```

##### HTTP 応答

この例は応答を示しています。 ここに示されている応答オブジェクトは、読みやすくするために短縮されている可能性があります。

```HTTP
{
    "@odata.context": "https://graph.microsoft.com/v1.0/$metadata#roleManagement/directory/roleAssignmentScheduleRequests/$entity",
    "id": "ac643e37-e75c-4b42-960a-b0fc3fbdf4b3",
    "status": "Provisioned",
    "createdDateTime": "2022-05-13T14:01:48.0145711Z",
    "completedDateTime": "2022-05-13T14:01:49.8589701Z",
    "approvalId": null,
    "customData": null,
    "action": "adminAssign",
    "principalId": "aaaaaaaa-bbbb-cccc-1111-222222222222",
    "roleDefinitionId": "31392ffb-586c-42d1-9346-e59415a2cc4e",
    "directoryScopeId": "/",
    "appScopeId": null,
    "isValidationOnly": false,
    "targetScheduleId": "ac643e37-e75c-4b42-960a-b0fc3fbdf4b3",
    "justification": "Assign the Exchange Recipient Administrator to the mail admin",
    "createdBy": {
        "application": null,
        "device": null,
        "user": {
            "displayName": null,
            "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee"
        }
    },
    "scheduleInfo": {
        "startDateTime": "2022-05-13T14:01:49.8589701Z",
        "recurrence": null,
        "expiration": {
            "type": "afterDuration",
            "endDateTime": null,
            "duration": "PT3H"
        }
    },
    "ticketInfo": {
        "ticketNumber": null,
        "ticketSystem": null
    }
}
```

::: zone-end

### 既存のロールの割り当てを更新または削除する

::: zone pivot="portal"

既存のロールの割り当てを更新または削除するには、次の手順を実行します。

::: zone-end

グローバル管理者の最後のアクティブなロールの割り当てを削除することはできません。 グローバル管理者ロールに対してアクティブで永続的なロールの割り当てを持つ緊急アクセス アカウントを持つことを検討します。 詳細については、「 [緊急アクセスアカウント」を](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/security-emergency-access)参照してください。 全体管理者ロールの割り当てが1つも残らない場合、全体管理者の対象ロールの割り当てを削除することはできません。 これは、管理者が誤ってテナントから自分自身をロックアウトするリスクを最小限に抑えるために行われます。

::: zone pivot="portal"

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)としてサインインします。
2. **[ID ガバナンス]**&gt;、**[Privileged Identity Management]**&gt;、**[Microsoft Entra ロール]** を参照します。
3. [ **ロール** ] を選択すると、Microsoft Entra ID のロールの一覧が表示されます。
4. 更新または削除するロールを選択します。
5. [対象ロール] タブまたは [**アクティブな**ロール] タブで**ロール**の割り当てを見つけます。

    [Image: ロールの割り当てを更新または削除する方法を示すスクリーンショット。]
6. [ **更新]** または **[削除] を** 選択して、ロールの割り当てを更新または削除します。

::: zone-end

::: zone pivot="api"

### Microsoft Graph API を使用して資格のある割り当てを削除する

プリンシパルに対するロールの適格な割り当てを取り消すための HTTP 要求を示す例です。 C# や JavaScript などの言語での要求サンプルを含む API コマンドの詳細については、「 [roleEligibilityScheduleRequests の作成](https://learn.microsoft.com/ja-jp/graph/api/rbacapplication-post-roleeligibilityschedulerequests)」を参照してください。

#### リクエスト

```HTTP
POST https://graph.microsoft.com/v1.0/roleManagement/directory/roleEligibilityScheduleRequests 

{ 
    "action": "AdminRemove", 
    "justification": "abcde", 
    "directoryScopeId": "/", 
    "principalId": "aaaaaaaa-bbbb-cccc-1111-222222222222", 
    "roleDefinitionId": "88d8e3e3-8f55-4a1e-953a-9b9898b8876b" 
} 
```

#### [応答]

```HTTP
{ 
    "@odata.context": "https://graph.microsoft.com/v1.0/$metadata#roleManagement/directory/roleEligibilityScheduleRequests/$entity", 
    "id": "fc7bb2ca-b505-4ca7-ad2a-576d152633de", 
    "status": "Revoked", 
    "createdDateTime": "2021-07-15T20:23:23.85453Z", 
    "completedDateTime": null, 
    "approvalId": null, 
    "customData": null, 
    "action": "AdminRemove", 
    "principalId": "aaaaaaaa-bbbb-cccc-1111-222222222222", 
    "roleDefinitionId": "88d8e3e3-8f55-4a1e-953a-9b9898b8876b", 
    "directoryScopeId": "/", 
    "appScopeId": null, 
    "isValidationOnly": false, 
    "targetScheduleId": null, 
    "justification": "test", 
    "scheduleInfo": null, 
    "createdBy": { 
        "application": null, 
        "device": null, 
        "user": { 
            "displayName": null, 
            "id": "5d851eeb-b593-4d43-a78d-c8bd2f5144d2" 
        } 
    }, 
    "ticketInfo": { 
        "ticketNumber": null, 
        "ticketSystem": null 
    } 
} 
```

::: zone-end
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings"} -->
## PIM で Microsoft Entra ロール設定を構成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings
- Summary: Privileged Identity Management (PIM) で Microsoft Entra ロール設定を構成する方法について説明します。

### 概要

Microsoft Entra の一部である Microsoft Entra ID の Privileged Identity Management (PIM) では、ロール設定によってロールの割り当てプロパティが定義されます。 これらのプロパティには、アクティブ化の多要素認証と承認要件、割り当ての最大期間、通知設定が含まれます。 この記事では、ロール設定を構成し、承認ワークフローを設定して、特権を昇格させる要求を承認または拒否できるユーザーを指定する方法について説明します。

Microsoft Entra ロールの PIM ロール設定を管理するには、少なくとも特権ロール管理者ロールが必要です。 ロール設定はロールごとに定義されます。 同じロールに対するすべての割り当ては、同じロール設定に従います。 あるロールのロール設定は、別のロールのロール設定とは独立しています。

PIM ロールの設定は、PIM ポリシーとも呼ばれます。

### ロールの設定を開く

Microsoft Entra ロールの設定を開くには、次を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)としてサインインします。
2. **[ID ガバナンス]**&gt;**[特権 ID 管理]**&gt;**[Microsoft Entra ロール]**&gt;**[ロール]** を参照します。
3. このページには、組み込みロールやカスタム ロールなど、テナントで使用できる Microsoft Entra ロールの一覧が表示されます。 [Image: 組み込みロールやカスタム ロールなど、テナントで使用できる Microsoft Entra ロールの一覧を示すスクリーンショット。]
4. 設定を構成するロールを選択します。
5. **ロールの設定**を選択します。 [ **ロールの設定]** ページで、選択したロールの現在の PIM ロール設定を表示できます。

    [Image: 割り当てとアクティブ化の設定を更新するためのオプションを含む [ロールの設定] ページを示すスクリーンショット。]
6. [ **編集] を** 選択してロール設定を更新します。
7. [ **更新] を**選択します。

### ロールの設定

このセクションでは、ロール設定オプションについて説明します。

#### アクティブ化の最大期間

**[アクティブ化の最大期間**] スライダーを使用して、ロールの割り当てのアクティブ化要求が期限切れになる前にアクティブなままになる最大時間 (時間単位) を設定します。 1 から 24 時間の範囲の値を指定できます。

#### アクティブ化の際に多要素認証を要求する

ロールの資格を持つユーザーに対して、アクティブ化の前に Microsoft Entra ID の多要素認証機能を使用して本人であることを証明するよう要求できます。 多要素認証によりアプリケーションやデータへのアクセスを保護できます。 第 2 の形式の認証を使用すると、新たなセキュリティ レイヤーが追加されます。

ユーザーが強力な資格情報を使用して認証したり、セッションの早い段階で多要素認証を提供したりすると、多要素認証が求められないことがあります。

ユーザーがアクティブ化中に認証を必ず行う必要がある場合は、[アクティブ化時に Microsoft Entra 条件付きアクセス認証コンテキスト](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings#on-activation-require-azure-ad-conditional-access-authentication-context)を[認証強度](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-strengths)と一緒に使用することができます。 これらのオプションでは、ユーザーは、マシンへのサインインに使用した方法とは異なる方法を使用して、アクティブ化の間に認証を行う必要があります。

たとえば、ユーザーが Windows Hello for Business を使用してマシンにサインインした場合は、 **アクティブ化時に Microsoft Entra 条件付きアクセス認証コンテキスト** と **認証強度**を要求できます。 このオプションでは、ユーザーはロールをアクティブ化するときに、Microsoft Authenticator を使用してパスワードレス サインインを行う必要があります。

この例では、ユーザーが Microsoft Authenticator を使用してパスワードレス サインインを一度行うと、このセッションにおいては別の認証なしで次のアクティブ化を実行できます。 Microsoft Authenticator を使用したパスワードレス サインインは、既にトークンの一部になっています。

すべてのユーザーに対して Microsoft Entra ID の多要素認証機能を有効にします。 詳細については、「 [Microsoft Entra 多要素認証の展開を計画](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-getstarted)する」を参照してください。

#### アクティブ化の際に、Microsoft Entra Conditional Access 認証コンテキストを要求する

ロールの資格を持つユーザーに、条件付きアクセス ポリシーの要件を満たすことを要求できます。 たとえば、認証強度によって適用される特定の認証方法の使用、Intune に準拠したデバイスからのロールの昇格、利用規約の準拠などをユーザーに要求できます。

この要件を適用するには、条件付きアクセス認証コンテキストを作成します。

1. この認証コンテキストの要件を適用する条件付きアクセス ポリシーを構成します。

    条件付きアクセス ポリシーのスコープには、すべてのユーザーまたはロールの対象ユーザーを含める必要があります。 認証コンテキストとディレクトリ ロールにスコープ指定されている条件付きアクセス ポリシーを同時に作成しないでください。 アクティブ化の間は、ユーザーにはロールがまだないため、条件付きアクセス ポリシーは適用されません。

    2 つの条件付きアクセス ポリシーが必要になる可能性のある状況については、このセクションの最後にある手順を参照してください。 1 つは認証コンテキストにスコープ指定される必要があり、もう 1 つはロールにスコープ指定される必要があります。
2. ロールの PIM 設定で認証コンテキストを構成します。

    [Image: [ロールの編集] 設定の [属性定義管理者] ページを示すスクリーンショット。]

PIM 設定で **アクティブ化時に Microsoft Entra 条件付きアクセス認証コンテキストが必要** に構成されている場合、条件付きアクセス ポリシーはユーザーがアクセス要件を満たすために必要な条件を定義します。

つまり、条件付きアクセス管理者やセキュリティ管理者など、条件付きアクセス ポリシーを管理する権限を持つセキュリティ プリンシパルは、要件の変更や削除を行ったり、資格のあるユーザーがロールをアクティブ化するのをブロックしたりすることができます。 条件付きアクセス ポリシーを管理できるセキュリティ プリンシパルは、高度な特権を持つと見なし、それに応じて保護する必要があります。

PIM 設定で認証コンテキストを構成する前に、認証コンテキストの条件付きアクセス ポリシーを作成して有効にします。 バックアップ保護メカニズムとして、PIM 設定で構成された認証コンテキストを対象とする条件付きアクセス ポリシーがテナント内に存在しない場合、PIM ロールのアクティブ化中に、Microsoft Entra ID の多要素認証機能が [\[オン\] アクティブ化として必要であり、多要素認証](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings#on-activation-require-multifactor-authentication) 設定が設定されている必要があります。

このバックアップ保護メカニズムは、構成ミスのために条件付きアクセス ポリシーの作成前に PIM 設定が更新された場合にのみ、保護するように設計されています。 条件付きアクセス ポリシーがオフになっている、レポート専用モードになっている、または対象ユーザーがポリシーから除外されている場合、このバックアップ保護メカニズムはトリガーされません。

すべてのロールのアクティブ化に再認証を適用するには、**セッション制御**の下でサインイン頻度を **[毎回**] に設定して、認証コンテキストを対象とする条件付きアクセス ポリシーを構成します。 これにより、ユーザーは、アクティブなセッションを持っていても、特権ロールをアクティブ化するたびに再認証する必要があります。

[Image: Microsoft Entra 条件付きアクセス認証コンテキスト オプションが選択されている [ロール設定の編集] ページを示すスクリーンショット。]

ユーザーが 1 つのロールのアクティブ化を再認証すると、10 分のウィンドウが適用されます。 ユーザーがこのウィンドウ内で別の有資格ロールをアクティブ化した場合、再認証を求めるメッセージは表示されません。 10 分間の期間は、Microsoft Entra ロール、Azure リソース ロール、グループの PIM に適用されます。

ユーザーが認証コンテキストで構成された有資格ロールをアクティブ化すると、"条件付きアクセス ポリシーが有効になっており、追加の検証が必要になる場合があります。 クリックして続行します。"その後、ユーザーは、条件付きアクセス ポリシーで定義されている再認証を完了するようにリダイレクトされます。

[Image: 追加の検証を必要とする条件付きアクセス ポリシー バナーが表示された [ロールのアクティブ化] ページを示すスクリーンショット。]

**アクティブ化時には、Microsoft Entra 条件付きアクセス認証コンテキスト**の設定で、ユーザーがロールをアクティブ化するときに満たす必要がある認証コンテキスト要件を定義します。 ロールがアクティブ化されると、ユーザーは別のブラウズ セッション、デバイス、または場所を使用してアクセス許可を使用することができなくなります。

たとえば、ユーザーは Intune に準拠しているデバイスを使用してロールをアクティブ化する場合があります。 そして、ロールがアクティブ化された後で、ユーザーは Intune に準拠していない別のデバイスから同じユーザー アカウントにサインインし、そこから以前にアクティブ化されたロールを使用する可能性があります。

このような状況を防ぐために、次の 2 つの条件付きアクセス ポリシーを作成します。

1. 認証コンテキストをターゲットとする 1 つ目の条件付きアクセス ポリシー。 スコープにすべてのユーザーまたは対象ユーザーを含める必要があります。 このポリシーは、ロールをアクティブ化するためにユーザーが満たす必要のある要件を指定します。
2. ディレクトリ ロールをターゲットとする 2 つ目の条件付きアクセス ポリシー。 このポリシーは、ディレクトリ ロールを有効にしてサインインするためにユーザーが満たす必要のある要件を指定します。

どちらのポリシーでも、ニーズに応じて同じ要件または異なる要件を適用できます。

もう 1 つのオプションは、特定の要件を対象ユーザーに直接適用する条件付きアクセス ポリシーの範囲を設定することです。 たとえば、特定のロールの対象であるユーザーに、常に Intune に準拠しているデバイスを使用するように要求できます。

条件付きアクセス認証コンテキストの詳細については、「 [条件付きアクセス: クラウド アプリ、アクション、認証コンテキスト](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-cloud-apps#authentication-context)」を参照してください。

#### アクティブ化の正当な理由を要求する

ユーザーが資格のある割り当てをアクティブにするときに、業務上の正当な理由を入力するように要求できます。

#### アクティブ化時にチケット情報を要求する

ユーザーが資格のある割り当てをアクティブにするときに、サポート チケット番号を入力するように要求できます。 このオプションは情報のみのフィールドです。 チケット発行システム内の情報との相関関係は適用されません。

#### アクティブ化の承認を必須にする

適格な割り当てのアクティブ化に対する承認が必要です。 承認者はロールを持っている必要はありません。 このオプションを使用する場合は、少なくとも 1 人の承認者を選択します。 少なくとも 2 人の承認者を選択することをお勧めします。 特定の承認者が選択されていない場合、アクティブな特権ロール管理者/グローバル管理者が既定の承認者になります。

Important

次のすべての条件に該当する場合は、テナントからロックアウトされます。

- すべての特権ロール管理者/グローバル管理者は、有効な割り当てを持っていますが、現在アクティブなものはありません。
- アクティブ化には承認が必要です。
- 承認者が設定されていません。 **緊急アクセスアカウント**を構成し、特定の承認者を構成することで[、このような状況を回避](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/security-emergency-access)します。

承認に関する詳細については、[Privileged Identity Management での Microsoft Entra ロールへの要求を承認または拒否](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-approval-workflow) を参照してください。

#### 割り当て期間

ロールの設定を構成するときに、割り当ての種類 (*対象*と*アクティブ*) ごとに 2 つの割り当て期間オプションから選択できます。 これらのオプションは、Privileged Identity Management でユーザーがロールに割り当てられるときの既定の最大期間になります。

次の適格な割り当て期間から 1 つを選択できます。

| 設定 | 説明 |
| --- | --- |
| 永続的な有資格割り当てを許可する | リソース管理者は、永続的に適格な割り当てを行うことができます。 |
| 資格のある割り当てが次の期間後に期限切れになる | リソース管理者は、すべての資格のある割り当てに、開始日と終了日の指定を必須にすることができます。 |

また、次のアクティブな割り当て期間オプションから 1 つを選択できます。

| 設定 | 説明 |
| --- | --- |
| 永続的なアクティブ割り当てを許可する | リソース管理者は、永続的にアクティブな割り当てを行うことができます。 |
| アクティブな割り当てが次の期間後に期限切れになる | リソース管理者は、すべてのアクティブな割り当てに、開始日と終了日の指定を必須にすることができます。 |

グローバル管理者と特権ロール管理者は、指定された終了日を持つすべての割り当てを更新できます。 また、ユーザーはセルフサービス要求を開始して [、ロールの割り当てを延長または更新することもできます](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-renew-extend)。

#### アクティブな割り当てに多要素認証を要求する

管理者が (資格のある割り当てではなく) アクティブな割り当てを作成するときに、多要素認証を行うように管理者に要求できます。 ユーザーがロールの割り当てを使うときは、ロールが割り当てられた時点からロール内で既にアクティブになっているため、Privileged Identity Management で多要素認証を強制することはできません。

管理者は、強力な資格情報で認証を行った場合、またはこのセッションで既に多要素認証を行っている場合、多要素認証を求められないことがあります。

#### アクティブな割り当ての理由を要求する

ユーザーが (資格のある割り当てではなく) アクティブな割り当てを作成するときに、業務上の正当な理由を入力するように要求できます。

[**ロールの設定**] ページの [**通知**] タブで、Privileged Identity Management を使用して、通知を受け取るユーザーと受け取る通知をきめ細かく制御できます。 次のオプションがあります。

- **メールをオフにする**: 既定の受信者チェックボックスをオフにして他の受信者を削除することで、特定のメールをオフにすることができます。
- **メールを指定したメール アドレスに制限する**: 既定の受信者に送信されるメールをオフにするには、既定の受信者のチェック ボックスをオフにします。 その後で、受信者として他のメール アドレスを追加できます。 複数のメール アドレスを追加する場合は、セミコロン (;) を使って区切ります。
- **既定の受信者と他の受信者の両方にメールを送信する**: 既定の受信者と別の受信者の両方にメールを送信できます。 既定の受信者のチェックボックスをオンにして、他の受信者のメール アドレスを追加します。
- **重要なメールのみ**: メールの種類ごとに、重要なメールのみを受信するチェック ボックスをオンにできます。 このオプションにより、メールで即時のアクションが求められている場合にのみ、指定された受信者に、Privileged Identity Management から引き続きメールが送信されます。 たとえば、ユーザーにロールの割り当ての延長を求めるメールはトリガーされません。 管理者に延長要求を承認するよう求めるメールがトリガーされます。

注

Privileged Identity Management の 1 つのイベントで、複数の受信者 (担当者、承認者、管理者) へのメール通知を生成できます。 1 つのイベントごとに送信される通知の最大数は 1,000 です。 受信者の数が 1,000 を超える場合、最初の 1,000 人の受信者にのみメール通知が送信されます。 これにより、他の担当者、管理者、または承認者が Microsoft Entra ID と Privileged Identity Management でアクセス許可を使用できなくなります。

### Microsoft Graph を使用してロール設定を管理する

Microsoft Graph で PIM API を使用して Microsoft Entra ロールの設定を管理するには、 [unifiedRoleManagementPolicy リソースの種類と関連するメソッド](https://learn.microsoft.com/ja-jp/graph/api/resources/unifiedrolemanagementpolicy)を使用します。

Microsoft Graph では、ロール設定はルールと呼ばれます。 これらは、コンテナー ポリシーを通じて Microsoft Entra ロールに割り当てられます。 各 Microsoft Entra ロールには、特定のポリシー オブジェクトが割り当てられます。 Microsoft Entra ロールにスコープ指定されているすべてのポリシーを取得できます。 各ポリシーについて、`$expand` クエリ パラメータを使用して、関連付けられているルールのコレクションを取得できます。 要求の構文は次のとおりです。

```http
GET https://graph.microsoft.com/v1.0/policies/roleManagementPolicies?$filter=scopeId eq '/' and scopeType eq 'DirectoryRole'&$expand=rules
```

Microsoft Graph の PIM API を使用してロール設定を管理する方法の詳細については、「 [ロールの設定と PIM」](https://learn.microsoft.com/ja-jp/graph/api/resources/privilegedidentitymanagementv3-overview#role-settings-and-pim)を参照してください。 ルールを更新する方法の例については、「 [Microsoft Graph を使用して PIM のルールを更新](https://learn.microsoft.com/ja-jp/graph/how-to-pim-update-rules)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-how-to-configure-security-alerts"} -->
## PIM の Microsoft Entra ロールのセキュリティ アラート - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-configure-security-alerts
- Summary: Privileged Identity Management で Microsoft Entra ロールのセキュリティ アラートを構成します。

### 概要

Microsoft Entra ID の組織内で疑わしいアクティビティや危険なアクティビティが行われると、Privileged Identity Management (PIM) によりアラートが生成されます。 アラートは、トリガーされると Privileged Identity Management ダッシュボードに表示されます。 アラートを選択して、アラートをトリガーしたユーザーまたはロールが一覧表示されたレポートを表示します。

注

Privileged Identity Management の 1 つのイベントで、複数の受信者 (担当者、承認者、管理者) 宛の電子メール通知を生成できます。 1 つのイベントごとに送信できる通知の最大数は 1000 です。 受信者の数が 1000 を超える場合は、最初の 1000 人の受信者のみが電子メール通知を受け取ります。 これにより、他の担当者、管理者、または承認者が Microsoft Entra ID と Privileged Identity Management でアクセス許可を使用できなくなります。

[Image: アラートの一覧とその重大度を示す [アラート] ページを示すスクリーンショット。]

### ライセンス要件

Privileged Identity Management を使用するにはライセンスが必要です。 ライセンスの詳細については、「 [Microsoft Entra ID Governance licensing fundamentals 」を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals) 参照してください。

### セキュリティのアラート

このセクションでは、Microsoft Entra ロールのすべてのセキュリティ アラートと、それらを修正する方法と、それらを防ぐ方法を示します。 重大度には、次のような意味があります。

- **高**: ポリシー違反が原因で直ちに対処する必要があります。
- **中**: 即時のアクションは必要ありませんが、ポリシー違反の可能性を示します。
- **低**: 即時のアクションは必要ありませんが、望ましいポリシー変更を提案します。

注

Microsoft Entra ロールの PIM セキュリティ アラートを読み取ることができるのは、 **グローバル管理者**、 **特権ロール管理者**、 **グローバル閲覧者**、 **セキュリティ管理者**、 **セキュリティ閲覧者**のみです。

#### 管理者が特権ロールを使用してません

重大度: **低**

| - | 説明 |
| --- | --- |
| **このアラートを受け取る理由** | 必要のない特権ロールを割り当てたユーザーは、攻撃の可能性を高めます。 アクティブに使用されていないアカウントでは、攻撃者が気付かれずに居続けることも簡単です。 |
| **修正方法** | リスト内のユーザーを確認し、必要のない特権ロールから、これらのユーザーを削除します。 |
| **予防** | 業務上の正当な理由があるユーザーにのみ、特権ロールを割り当てます。 定期的な [アクセス レビューを](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review) スケジュールして、ユーザーが引き続きアクセス権を必要としていることを確認します。 |
| **ポータル内の軽減アクション** | その特権ロールからアカウントを削除します。 |
| **トリガー** | ユーザーがロールをアクティブ化しないで一定の日数が経過するとトリガーされます。 |
| **日数** | この設定では、ユーザーがロールをアクティブ化しないままでいられる最大日数を 0 から 100 で指定します。 |

#### ロールのアクティブ化に多要素認証は必要ありません

重大度: **低**

| - | 説明 |
| --- | --- |
| **このアラートを受け取る理由** | 多要素認証を使用しないと、侵害されたユーザーが特権ロールをアクティブ化できます。 |
| **修正方法** | ロールの一覧を確認し、すべてのロールに [多要素認証を要求](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings) します。 |
| **予防** | すべてのロールに [MFA を要求](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings)します。 |
| **ポータル内の軽減アクション** | 特権ロールのアクティブ化には、多要素認証が必須になるようにしてください。 |

#### 組織に Microsoft Entra ID P2 または Microsoft Entra ID ガバナンスがない

重大度: **低**

| - | 説明 |
| --- | --- |
| **このアラートを受け取る理由** | 現在の Microsoft Entra 組織には、Microsoft Entra ID P2 または Microsoft Entra ID ガバナンスがありません。 |
| **修正方法** | [Microsoft Entra エディション](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing)に関する情報を確認します。 Microsoft Entra ID P2 または Microsoft Entra ID ガバナンスにアップグレードします。 |

#### Potential stale accounts in a privileged role (特権ロール内のアカウントが古い可能性があります)

重大度: **中**

| - | 説明 |
| --- | --- |
| **このアラートを受け取る理由** | このアラートは、アカウントの最後のパスワード変更日に基づいてトリガーされなくなりました。 このアラートは、過去 *n* 日間サインインしていない特権ロールのアカウントに対して行われます。 *n は 1* から 365 までの構成可能な日数です。 このようなアカウントは、保守されておらず、攻撃者に対して脆弱なサービス アカウントまたは共有アカウントの可能性があります。 |
| **修正方法** | リスト内のアカウントを確認します。 もうアクセスが不要になっているアカウントは、特権ロールから削除します。 |
| **予防** | パスワードを知っているユーザーの変更がある場合、共有されているアカウントで強力なパスワードがローテーションされていることを確認します。 アクセス レビューを使用して特権ロールを持つアカウントを定期的に [確認](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review) し、不要になったロールの割り当てを削除します。 |
| **ポータル内の軽減アクション** | その特権ロールからアカウントを削除します。 |
| **ベスト プラクティス** | パスワードを使って認証を行い、全体管理者やセキュリティ管理者などの高い特権を持つ管理者ロールに割り当てられる共有、サービス、および緊急アクセス用のアカウントでは、次の場合にパスワードをローテーションする必要があります。<br>- 管理アクセス権の悪用や侵害が関係するセキュリティ インシデントの後<br>- 管理者ではなくなったユーザーの特権を変更した後 (たとえば、IT 管理者であった従業員が IT 部門から異動したり退職したりした後)<br>- IT スタッフの認識された侵害や変更がない場合でも、一定の間隔で (たとえば、毎四半期または毎年)<br><br>これらのアカウントの資格情報には複数のユーザーがアクセスできるので、資格情報をローテーションして、それらのロールから抜けたユーザーがアカウントにアクセスできないようにする必要があります。 [アカウントのセキュリティ保護の詳細](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/security-planning) |

#### ロールが Privileged Identity Management を介さずに割り当てられている

重大度: **高**

| - | 説明 |
| --- | --- |
| **このアラートを受け取る理由** | Privileged Identity Management の外部で行われた特権ロールの割り当ては適切に監視されず、アクティブな攻撃を示している可能性があります。 |
| **修正方法** | リスト内のユーザーを確認し、Privileged Identity Management の外部で割り当てられた特権ロールから、これらのユーザーを削除します。 アラート設定で、アラートとそれに付随する電子メール通知の両方を有効または無効にすることもできます。 |
| **予防** | ユーザーが特権ロールを割り当てられた Privileged Identity Management の外部の場所を調査し、そこからの今後の割り当てを禁止します。 |
| **ポータル内の軽減アクション** | 対象の特権ロールからユーザーを削除します。 |

注

PIMは、アラート設定からアラートが有効にされた場合、**PIMの外部で割り当てられたロール**に関する電子メール通知を送信します。 PIM の Microsoft Entra ロールの場合、Privileged Identity Management を有効に **した特権ロール管理者**、 **セキュリティ管理者**、 **グローバル管理者** に電子メールが送信されます。 PIM の Azure リソースの場合、電子メールは **所有者** と **ユーザー アクセス管理者**に送信されます。

#### グローバル管理者が多すぎます

重大度: **低**

| - | 説明 |
| --- | --- |
| **このアラートを受け取る理由** | グローバル管理者は、最上位の特権ロールです。 全体管理者が侵害された場合、攻撃者はこの管理者のすべてのアクセス許可を使用できるようになり、システム全体が危険にさらされます。 |
| **修正方法** | リストのユーザーを確認し、グローバル管理者ロールがどうしても必要ではないユーザーをすべて削除します。 代わりに、下位の特権ロールをこれらのユーザーに割り当てます。 |
| **予防** | ユーザーには最低限必要な特権ロールを割り当てます。 |
| **ポータル内の軽減アクション** | その特権ロールからアカウントを削除します。 |
| **トリガー** | 2 つの異なる条件が満たされるとトリガーされます。これらの両方の条件を構成できます。 1 つ目として、グローバル管理者ロールの割り当て数が特定のしきい値に達する必要があります。 2 つ目として、総ロール割り当て数のうち一定の割合がグローバル管理者である必要があります。 これらの測定値の一方のみが満たされている場合は、アラートは表示されません。 |
| **グローバル管理者の最小数** | この設定では、全体管理者のロールの割り当て数を、Microsoft Entra 組織には少なすぎると考えられる 2 から 100 の数で指定します。 |
| **全体管理者の割合** | この設定では、グローバル管理者である管理者の最小割合 (0% から 100%) を指定します。この割合を下回ると、Microsoft Entra 組織が急落しないようにします。 |

#### ロールをアクティブ化する頻度が高すぎます

重大度: **低**

| - | 説明 |
| --- | --- |
| **このアラートを受け取る理由** | 同じユーザーが同じ特権ロールに対してアクティブ化を複数行っているのは、攻撃の兆候です。 |
| **修正方法** | 一覧のユーザーを確認し、特権ロールの [アクティブ化期間](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings) が、タスクを実行するのに十分な長さに設定されていることを確認します。 |
| **予防** | ユーザーが自分のタスクを実行するのに十分な時間、特権ロールの[アクティブ化期間](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings)が設定されていることを確認します。複数の管理者によって共有されるアカウントを持つ特権ロールに対して[多要素認証が必要](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-change-default-settings)です。 |
| **ポータル内の軽減アクション** | 該当なし |
| **トリガー** | ユーザーが指定期間内に同じ特権ロールを複数回アクティブ化するとトリガーされます。 期間とアクティブ化の回数の両方を構成できます。 |
| **アクティブ化の更新期間** | この設定では、疑わしい更新の追跡に使用する期間を日、時間、分、秒で指定します。 |
| **アクティブ化の更新の数** | この設定では、選択した期間内に通知を受け取るアクティブ化の回数を 2 から 100 で指定します。 スライダーを動かすか、テキスト ボックスに数字を入力して設定を変更できます。 |

### セキュリティ アラート設定のカスタマイズ

次の手順に従って、Privileged Identity Management で Microsoft Entra ロールに対するセキュリティ アラートを構成します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**特権 ID 管理**&gt;**Microsoft Entra ロール**&gt;**アラート**&gt;**設定** に移動します。 ダッシュボードに Privileged Identity Management タイルを追加する方法については、「 [Privileged Identity Management の使用を開始](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-getting-started)する」を参照してください。

    [Image: 設定が強調表示されているアラート ページのスクリーンショット。]
3. さまざまなアラートの設定を環境に合わせてカスタマイズし、自社のセキュリティ目標に合致させます。

    [Image: アラート設定ページのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-how-to-enable-pim-only-mode"} -->
## Azure用に PIM 専用モードを構成する (プレビュー) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-enable-pim-only-mode
- Summary: PIM ロールの割り当て設定を適用するために、Azure サブスクリプションの PIM 専用モードを構成します。 監査イベントを確認し、適用前に例外を構成します。

Azure (プレビュー) の PIM 専用モードは、Azureロールの割り当てを管理するときに、組織の Microsoft Entra Privileged Identity Management (PIM) ロールの割り当て設定が確実に適用されるようにするのに役立ちます。 **Privileged Identity Management** と **アクセス制御 (IAM)** の両方のロール割り当てを管理できます。

このガイドを使用して、Azure サブスクリプションの PIM 専用モードを構成します。 **監査**モードで開始して、ブロックされるロールの割り当て操作を確認し、必要な例外を構成してから、**拒否**モードに切り替えます。

既存のロールの割り当ては引き続き機能します。

### Prerequisites

- Azure Policyを読み取って割り当て、ポリシーの除外を管理するには、サブスクリプション スコープで**リソース ポリシー共同作成者**ロールまたは**所有者**ロールAzure必要があります。
- Azure サブスクリプションの PIM ロール設定を管理するには、Azure サブスクリプション スコープで **所有者** または **ユーザー アクセス管理者** ロールが必要があります。

### 監査モードでポリシーを割り当てる

**監査**モードで開始し、**拒否**モードでブロックされるロールの割り当て操作を識別します。 これらの操作を確認して、PIM ロールの割り当て設定に従うことができるか、例外が必要かを判断します。 ポリシーの既定の効果は **Audit** です。 制限を適用する前に、最初のロールアウトで操作を確認するには、この設定を保持します。

**Privileged Identity Management**と**アクセス制御 (IAM)** の両方で、ロールの割り当て管理がサポートされます。 次の表は、**拒否**モードによって Azure サブスクリプション スコープでの特定の操作を制限する方法を示しています。 各アクションには適切なアクセス許可が必要です。

| 管理インターフェイスでのアクション | PIM 専用モードなしの場合 | PIM 専用モードの場合 (拒否) |
| --- | --- | --- |
| **Privileged Identity Management**で有資格またはアクティブな割り当てを管理します。 | 使用可能。 | 使用可能。 |
| **アクセス制御 (IAM)** で適格な割り当てを管理します。 | 使用可能。 | 使用可能。 |
| **アクセス制御 (IAM)** でアクティブな割り当てを管理します。 | 使用可能。 | ブロック。例外は適用されません。 |

Warning

PIM 専用モードを適用する前に、通常の管理アクセスが使用できなくなった場合は、緊急回復オプションがあることを確認してください。 Microsoft Entra IDでの緊急アクセス アカウントの管理の説明に従って、Microsoft Entra IDで**永続的にアクティブなグローバル管理者ロールの割り当てを**使用して[緊急アクセス アカウント](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/security-emergency-access)を構成します。

Microsoft Entra全体管理者は[、Elevate access](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/elevate-access-global-admin)を使用して、Azure リソースへのアクセスを管理するためのアクセス許可を取得できます。 緊急時には、必要なアクセス許可を持つ管理者は、[Azure Policyを使用してポリシーの割り当てを削除](https://learn.microsoft.com/ja-jp/azure/governance/policy/assign-policy-portal#clean-up-resources)することもできます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**Azure リソース**を参照します。 [**サブスクリプション**] ドロップダウンから、PIM 専用モードを構成するAzure サブスクリプションを選択します。

    [Image: Privileged Identity Managementで検出されたAzure リソースの一覧を示すスクリーンショット。]
3. [ **割り当てポリシー]** を選択し、[ **+ ポリシーの割り当て]** を選択します。
4. [ **基本** ] タブで、**スコープ** と **除外** を確認します。 **ポリシー定義**が**Azure のロール割り当て管理は Microsoft Entra Privileged Identity Management に制限する必要があります**であることを確認します。 **[ポリシーの適用]** を **[有効]** に設定したままにします。

    [Image: 左側のナビゲーションで [割り当てポリシー] が選択されている [ポリシーの割り当ての基本] タブのスクリーンショット。]
5. **[パラメーター]** タブで、**[入力またはレビューが必要なパラメーターのみを表示する]** をオフにし、**[効果]** が **[監査]** になっていることを確認します。

    [Image: 効果が [監査] に設定され、例外パラメーターが表示されている [ポリシー パラメーターの割り当て] タブのスクリーンショット。]
6. PIM 専用モードの例外を必要とする特定のシナリオがない限り、例外パラメーターは既定の空のリストのままにします。

    - **除外されたロール定義 ID:** PIM 専用モードの制限から、一覧表示されているロール定義 ID の割り当てを除外します。
    - **除外要求元の種類:** PIM 専用モード制限なしで割り当てを行うことが許可されている ID のドロップダウンからプリンシパルの種類を選択します。
    - **適用除外の被割り当て対象の種類:** PIM のみのモード制限なしでロールの割り当てを受け取れる ID のドロップダウンからプリンシパルの種類を選択します。
    - **除外された要求元:** 一覧表示されている要求元オブジェクト ID に、PIM 専用モードの制限なしでアクティブな割り当ての作成を許可します。 たとえば、アプリケーションでこれらの割り当てを作成できるようにするには、そのオブジェクト ID をこのリストに追加します。

    これらのパラメーターでは、関係するロールまたは ID に基づいて例外が許可されます。 代わりにスコープを除外するには、「アクティビティ ログの確認と除外の構成」の説明に従って、Azure Policy除外を使用します。 パラメーターベースの例外では、**アクセス制御 (IAM)** を通じた有効な割り当ての作成は許可されません。
7. [ **確認と作成**] で設定を確認し、[ **作成**] を選択します。

ポリシーの割り当てが [ **割り当てポリシー]** ページに表示されます。 **監査**モードでは、非準拠の割り当ての作成または更新の試行が許可され、Azure アクティビティ ログに監査イベントとして記録されます。

[Image: 作成されたポリシーの割り当てとその [アクティビティ ログの表示] リンクを示す [割り当てポリシー] ページのスクリーンショット。]

ポリシー割り当てオプションの詳細については、「[Azure ポータルでのポリシー割り当ての作成](https://learn.microsoft.com/ja-jp/azure/governance/policy/assign-policy-portal)」を参照してください。

### アクティビティ ログを確認し、除外を構成する

Azure アクティビティ ログを使用して、**拒否**に切り替える前にロールの割り当て操作を確認する。 PIM の **[割り当てポリシー]** ページから開始し、ポリシー割り当てのアクティビティ ログを開きます。

1. **[割り当てポリシー]** で、ポリシーの割り当ての横にある [**アクティビティ ログの表示**] を選択して、そのアクティビティ ログを開きます。
2. ロールの割り当てを作成または更新しようとする非準拠の試行の監査イベントを確認します。 各操作について、PIM ロールの割り当て設定に従うことができるか、例外が必要かを判断します。
3. スコープで Azure Policy の除外が必要な場合は、ポリシーの割り当てを選択し、[**除外の作成**] を選択します。
4. **スコープ**、**除外名**、**除外カテゴリ**、**有効期限**、**説明**を指定します。 説明に、業務上の正当な理由と担当者を記録します。

    [Image: スコープ、除外名、カテゴリ、有効期限、説明フィールドを示す [除外の作成] ページのスクリーンショット。]
5. **[確認と作成]** を選択し、詳細を確認して、除外を作成します。

Azure Policy除外では、有効期限と除外カテゴリがサポートされます。 少なくとも四半期ごとに除外を確認し、ニーズを満たす最も狭いスコープと最短の有効期限を使用します。

除外スコープ、カテゴリ、有効期限の詳細については、「[Azure Policy 適用除外の構造](https://learn.microsoft.com/ja-jp/azure/governance/policy/concepts/exemption-structure)」を参照してください。

### 拒否モードに切り替える

監査イベントを確認し、必要な例外を構成したら、 **拒否** 効果を使用して、例外が適用されない限り PIM ロールの割り当て設定を適用します。 影響を受けるスコープで作業する管理者に、**Deny** モードの制限に従って、**Privileged Identity Management** と **アクセス制御 (IAM)** の両方で割り当てを管理できることを伝えます。

1. **Privileged Identity Management**&gt;**Azure resources** に戻り、スコープを選択します。
2. [**管理**] で [**割り当てポリシー**] を選択し、ポリシーの割り当てを選択します。
3. [ **割り当ての表示]** を選択し、割り当てを編集します。
4. **[パラメーター]** タブで、**[入力またはレビューが必要なパラメーターのみを表示する]** をオフにし、**[効果]** を **[監査]** から **[拒否]** に変更します。
5. 割り当てを保存します。

**アクセス制御 (IAM)** によるアクティブな割り当ての作成は**拒否**モードでブロックされ、除外することはできません。 各ポリシー割り当ては独立しているため、あるスコープで **Deny** を使用しながら、別のスコープを監査し続けることができます。

### API とオートメーションの動作

Azure CLI、PowerShell、スクリプト、またはアプリケーションを使用して割り当てを管理する場合、それらの動作は、呼び出す API と適用可能なポリシー例外によって異なります。 これらのツールは一律にブロックされるわけではありません。

PIM 専用モードでは、Azure Policy を使用して、PIM API 以外の API を使用したロールの割り当て管理を監査またはブロックします。 **Privileged Identity Management**と**アクセス制御 (IAM) の**両方でロールの割り当て管理がサポートされます。制限は、インターフェイスだけでなく、操作に使用される API によって異なります。 **Privileged Identity Management** と **アクセス制御 (IAM)** を使用した適格な割り当ての作成では、PIM API が使用されます。 **アクセス制御 (IAM)** によるアクティブな割り当ての作成では、PIM API は使用されません。

| 割り当ての管理に使用される API | PIM 専用モードなしの場合 | PIM 専用モードの場合 (拒否) |
| --- | --- | --- |
| PIM APIs. | 適切なアクセス許可で使用できます。 | 適切なアクセス許可で使用できます。 |
| PIM 以外の API。 | 適切なアクセス許可で使用できます。 | 構成された例外がクライアントに適用される限り、ブロックされます。 |

### スコープとプレビューの制限事項

Azure の PIM 専用モードでは、Microsoft Entra ディレクトリ ロールまたは Groups リソース プロバイダーは制御されません。 アクティビティ ログを確認し、例外を計画するときは、次の制限事項を考慮してください。

- **サポートされるスコープ:** PIM 専用モードは、Azure サブスクリプション スコープで構成できます。 プレビューでは、管理グループのスコープはサポートされていません。
- **アクティビティ ログ:**Azure アクティビティ ログの監査イベントと拒否イベントを使用して、ロールの割り当てを作成または更新する非準拠の試行を特定します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-how-to-renew-extend"} -->
## PIM で Microsoft Entra ロールの割り当てを更新する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-renew-extend
- Summary: Microsoft Entra Privileged Identity Management (PIM) 内で、Microsoft Entra ロール割り当てを延長または更新する方法について説明します

### 概要

Microsoft Entra Privileged Identity Management (PIM) には、Microsoft Entra ID へのアクセスと割り当てのライフサイクルを管理するためのコントロールが用意されています。 管理者は、[開始日時] と [終了日時] プロパティを使用してメンバーシップを割り当てることができます。 割り当ての終了日時が近づくと、Privileged Identity Management は、影響を受けるユーザーまたはグループに電子メール通知を送信します。 適切なアクセスが確実に維持されるように、Microsoft Entra 管理者にもメール通知が送信されます。 アクセスが延長されていない場合でも、割り当てが更新され、有効期限が切れた状態で最大 30 日間表示される場合があります。

### 延長と更新を実行できるのは誰か

Microsoft Entra ロールの割り当てを拡張または更新できるのは、全体管理者または特権ロール管理者のみです。 影響を受けるユーザーまたはグループは、まもなく期限切れになるロールの延長と、既に期限切れになっているロールの更新を要求できます。

### 通知の送信時機

Privileged Identity Management は、14 日以内に期限切れになるロールの管理者と影響を受けるユーザーまたはグループに電子メール通知を送信します。電子メール通知は、有効期限の前日にも送信されます。 電子メールは、割り当てが正式に期限切れになったときにも送信されます。

管理者は、ユーザーまたはグループが期限が迫っているか期限切れになっているロールが期限の延長または更新を要求したときに通知を受信します。 管理者が承認または拒否として要求を解決すると、他のすべての管理者に決定が通知されます。 その後、要求したユーザーまたはグループに決定が通知されます。

### ロールの割り当てを延長する

ロール割り当ての延長または更新を要求、解決、または管理する手順を次に示します。

#### 有効期限が切れた割り当ての自動延長

ロールに割り当てられたユーザーは、**[自分のロール]** ページ (**[Microsoft Entra ロール]** か、Privileged Identity Management ポータルの最上位レベルの **[自分のロール]** ページのいずれか) の **[資格あり]** または **[アクティブ]** タブから、有効期限が切れるロールの割り当てを直接延長できます。 このポータルでは、ユーザーは 14 日後に期限切れになる有資格ロールと (割り当て済みの) アクティブ ロールの延長を要求できます。

[Image: [Microsoft Entra ロール] - [自分のロール] ページで、利用可能なロールと [アクション] 列が一覧表示されます。]

割り当ての終了日時が 14 日以内にある場合は、ユーザー インターフェイスの**延長**ボタンがアクティブ リンクになります。 次の例では、現在の日付が 3 月 27 日であると想定しています。

注意

ロールに割り当てられたグループの場合は、割り当てを継承している 1 人のユーザーがグループの割り当てを延長できないように、 **[延長]** リンクが利用できるようになることはありません。

[Image: アクティブ化または延長するためのリンクがあるアクション列を示すスクリーンショット。]

このロールの割り当ての延長を要求するには、**延長**をクリックして要求フォームを開きます。

[Image: [理由] ボックスがあるロール割り当て延長ペインを示すスクリーンショット。]

延長要求の理由を入力し、**延長**をクリックします。

注意

拡張機能が必要な理由と、拡張機能を付与する必要がある期間 (この情報がある場合) の詳細を含めます。

管理者は、延長要求を確認する電子メール通知を受け取ります。 延長の要求が既に送信されている場合は、Azure の通知がポータルに表示されます。

[Image: 保留になっている既存のロール割り当ての延長が既にあることを示す通知が表示されているスクリーンショット。]

**[保留中の要求]** ページに移動して、要求の状態を確認します。要求をキャンセルすることもできます。

[Image: [Microsoft Entra ロール] - [保留中の要求] ページのスクリーンショットには、保留中の要求の一覧とキャンセルのリンクが表示されています。]

#### 管理者によって承認された延長

ユーザーまたはグループがグループの割り当ての延長を求める要求を送信すると、管理者は、元の割り当ての詳細と要求の理由を含む電子メール通知を受信します。 通知には、管理者が要求を承認または拒否するための直接リンクが含まれています。

管理者は、電子メールからのリンクに従うだけでなく、Privileged Identity Management 管理ポータルに移動し、左側のウィンドウで [要求の承認] を選択することで **、要求を承認** または拒否できます。

[Image: 要求と承認または拒否するためのリンクが一覧表示されている [Microsoft Entra ロール] - [要求の承認] ページを示すスクリーンショット。]

管理者が **[承認** ] または **[拒否**] を選択すると、要求の詳細と、監査ログの業務上の正当な理由を提供するフィールドが表示されます。

[Image: 要求者の理由、割り当ての種類、開始時刻、終了時刻、理由を含む承認済みロールの割り当て要求を示すスクリーンショット。]

要求を承認してロールの割り当てを延長するとき、管理者は、新しい開始日時、終了日時、および割り当ての種類を選択できます。 管理者が特定のタスク を完了するためのアクセス制限 を指定する (たとえば 1 日だけ延長する) 場合は、割り当ての種類の変更が必要になることがあります。 この例では、管理者は、割り当ての種類を**有資格**から**アクティブ**に変更できます。 つまり、アクティブ化の必要がないアクセスを要求者に提供できます。

#### 管理者による延長

ロールに割り当てられたユーザーがロールの割り当ての延長を要求しない場合、管理者がユーザーの代わりに割り当てを延長できます。 ロールの割り当ての管理拡張機能では承認は必要ありませんが、通知はロールの延長後に他のすべての管理者に送信されます。

ロールの割り当てを延長するには、Privileged Identity Management のロールまたは割り当てビューを参照します。 延長する必要がある割り当てを探します。 そして、[アクション] 列の**延長**をクリックします。

[Image: [Microsoft Entra ロール] の [割り当て] ページでは、資格のあるロールとその延長リンクが一覧表示されています。これを示すスクリーンショットです。]

### Microsoft Graph API を使用してロールの割り当てを拡張する

次の要求では、管理者が Microsoft Graph API を使ってアクティブな割り当てを拡張します。

#### HTTP 要求

```HTTP
POST https://graph.microsoft.com/v1.0/roleManagement/directory/roleAssignmentScheduleRequests 
 
{
    "action": "adminExtend",
    "justification": "TEST",
    "roleDefinitionId": "31392ffb-586c-42d1-9346-e59415a2cc4e",
    "directoryScopeId": "/",
    "principalId": "aaaaaaaa-bbbb-cccc-1111-222222222222",
    "scheduleInfo": {
        "startDateTime": "2022-04-10T00:00:00Z",
        "expiration": {
            "type": "afterDuration",
            "duration": "PT3H"
        }
    }
}
```

#### HTTP 応答

```HTTP
{
    "@odata.context": "https://graph.microsoft.com/v1.0/$metadata#roleManagement/directory/roleAssignmentScheduleRequests/$entity",
    "id": "c3a3aa36-22e2-4240-8e4c-ea2a3af7c30f",
    "status": "Provisioned",
    "createdDateTime": "2022-05-13T16:18:36.3647674Z",
    "completedDateTime": "2022-05-13T16:18:40.0835993Z",
    "approvalId": null,
    "customData": null,
    "action": "adminExtend",
    "principalId": "aaaaaaaa-bbbb-cccc-1111-222222222222",
    "roleDefinitionId": "31392ffb-586c-42d1-9346-e59415a2cc4e",
    "directoryScopeId": "/",
    "appScopeId": null,
    "isValidationOnly": false,
    "targetScheduleId": "c3a3aa36-22e2-4240-8e4c-ea2a3af7c30f",
    "justification": "TEST",
    "createdBy": {
        "application": null,
        "device": null,
        "user": {
            "displayName": null,
            "id": "aaaaaaaa-bbbb-cccc-1111-222222222222"
        }
    },
    "scheduleInfo": {
        "startDateTime": "2022-05-13T16:18:40.0835993Z",
        "recurrence": null,
        "expiration": {
            "type": "afterDuration",
            "endDateTime": null,
            "duration": "PT3H"
        }
    },
    "ticketInfo": {
        "ticketNumber": null,
        "ticketSystem": null
    }
}
```

### ロールの割り当ての更新

概念上は延長の要求プロセスと似ていますが、有効期限が切れたロール割り当てを更新するプロセスは異なります。 割り当てと管理者は、次の手順を使用して、必要な場合に有効期限が切れたロールへのアクセスを更新できます。

#### 自己更新

リソースにアクセスできなくなったユーザーは、最大 30 日間分の有効期限が切れた割り当て履歴にアクセスできます。 これを行うには、左側のウィンドウで **[自分のロール** ] を参照し、[Microsoft Entra roles] セクションの [ **期限切れのロール** ] タブを選択します。

[Image: [自分のロール] ページ - [期限切れのロール] タブを示すスクリーンショット。]

ロールの一覧には、**有資格のロール**が既定で表示されます。 **[有資格]** または **[アクティブ]** の割り当て済みロールを選択します。

一覧のいずれかのロールの割り当ての更新を要求するには、**更新**アクションを選択します。 そして、要求の理由を入力します。 管理者が承認するか拒否するかを決定するのに役立つ、他のコンテキストや業務上の正当な理由に加えて、期間を提供すると便利です。

[Image: [理由] ボックスが表示されている [ロールの割り当ての更新] ペインを示すスクリーンショット。]

要求が送信された後、管理者はロール割り当ての更新を申請している保留中のリクエストがあることを通知されます。

#### 管理者による承認

Microsoft Entra 管理者は、メール通知内のリンクから更新要求にアクセスするか、Microsoft Entra 管理センターから Privileged Identity Management にアクセスし、PIM の **[申請の承認]** を選んで更新要求にアクセスできます。

[Image: 要求と承認または拒否するためのリンクが一覧表示されている [Microsoft Entra ロール] - [要求の承認] ページを示すスクリーンショット。]

管理者が **[承認]** または **[拒否]** を選択すると、要求の詳細が、監査ログ用の業務上の正当な理由を入力するフィールドと共に表示されます。

[Image: ロールの割り当て要求の承認ページを示すスクリーンショット。]

要求を承認してロールの割り当てを更新するとき、管理者は、新しい開始日時、終了日時、および割り当ての種類を入力する必要があります。

#### 管理者による更新

管理者は、Microsoft Entra ロールの [期限切れのロール] タブから **、期限切れの** ロールの割り当てを更新することもできます。 有効期限が切れたすべてのロールの割り当ての一覧を表示するには、 **[割り当て]** 画面で **[期限切れのロール]** を選択します。

[Image: 有効期限が切れたロールと更新のためのリンクが一覧表示されている [Microsoft Entra ロール] - [割り当て] ページのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-how-to-use-audit-log"} -->
## Microsoft Entra PIM で Microsoft Entra ロールの監査ログ レポートを表示する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-use-audit-log
- Summary: Microsoft Entra Privileged Identity Management (PIM) で Microsoft Entra ロールの監査ログ履歴を表示する方法について説明します。

### 概要

Microsoft Entra Privileged Identity Management (PIM) リソース監査ログを使用して、ロールの割り当ての変更、ロールのアクティブ化、PIM ポリシーの変更を確認できます。 データは過去 30 日間利用できます。

PIM リソース監査ログは、Microsoft Entra監査ログのサブセットです。 [Microsoft Entraセキュリティレポートとアクティビティレポート](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/overview-monitoring-health)を使用して、管理者、エンド ユーザー、同期アクティビティを含むMicrosoft Entra IDアクティビティの完全な監査履歴を表示します。

監査データを既定の保持期間よりも長く保持する場合は、Azure Monitorの診断設定を使用して、Azureストレージ アカウントまたはLog Analyticsにルーティングできます。 詳細については、「[Microsoft Entra logs with Azure Monitor logsの統合](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-integrate-activity-logs-with-azure-monitor-logs)」をご覧ください。

Microsoft Entra ロールの監査履歴を表示するには、次の手順に従います。

### リソース監査履歴の表示

**[リソース監査**] ブレードを使用して、PIM での Microsoft Entra ロールの割り当てと PIM ポリシー管理に関連付けられているすべてのアクティビティを表示します。

1. グローバル管理者、グローバル閲覧者、特権ロール管理者、セキュリティ管理者、またはセキュリティ閲覧者として [Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。
2. **[ID ガバナンス]**&gt;、**[Privileged Identity Management]**&gt;、**[Microsoft Entra ロール]** を参照します。
3. **[リソース監査] を選択します**。
4. 定義済みの日付またはカスタム範囲を使用して履歴をフィルター処理します。

    [Image: フィルターを含む Microsoft Entra ロール監査リストを示すスクリーンショット。]

### 自分の監査を表示する

**[マイ監査]** ブレードを使用して、Microsoft Entra のロール割り当てと PIM ポリシー管理におけるロール アクティビティを表示します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **[ID ガバナンス]**&gt;、**[Privileged Identity Management]**&gt;、**[Microsoft Entra ロール]** を参照します。
3. **自分の監査**を選択します。
4. 定義済みの日付またはカスタム範囲を使用して履歴をフィルター処理します。

    [Image: 現在のユーザーの [監査] リスト ページを示すスクリーンショット。]

### 同じアクティブ化サイクルに関連するイベントの関連付け

`CorrelationId` は、通常、1 つの要求に関連する監査ログ イベントを関連付けるために使用されます。 PIM を使用すると、複数の非同期処理操作を 1 つのアクティブ化/非アクティブ化サイクルに含めることができます。 その結果、同じアクティブ化/非アクティブ化サイクルに関連するいくつかのイベントの `CorrelationId`が異なります。

ロールのアクティブ化中に、次の操作が非同期的に処理され、結果として複数の `CorrelationId`が生成される場合があります。

- PIM で**スケジュールされたアクティブ化**を使用すると、対象となるユーザーは、指定した将来に開始するロールのアクティブ化を要求できます。 スケジュールが設定されると、システムはアクティブ化要求を追跡し、指定された開始時刻にロールの割り当てを自動的に作成します。追加のユーザー入力は必要ありません。 この操作は非同期であるため、実際のアクティブ化時に新しい `CorrelationId` が生成されます。これは、元の要求の `CorrelationId`とは異なる場合があります。 これにより、 `CorrelationId` を使用した直接的な相関関係は、要求とアクティブ化の各フェーズで困難になります。
- **承認ゲートによるアクティブ化**: PIM ポリシーでロールのアクティブ化の承認が必要な場合、アクティブ化要求は 2 段階のプロセスに従います。要求は適格なユーザーによって作成され、承認は指定された承認者によって提供されます。 承認されると、システムはロールの割り当てを続行します。これは、ユーザーがスケジュールされた開始を選択した場合、すぐにまたは後で行われる可能性があります。 このフローの非同期性により、 `CorrelationId` はステージによって異なる場合があります。
- まれに、システム間での要求の処理方法により、ロールのアクティブ化フロー中に `CorrelationId` が変更されることがあります。

`roleAssignmentRequestId`を使用して、上記のすべての例の 1 つのアクティブ化要求に関連するイベントを関連付けます。 `roleAssignmentRequestId` は、スケジュールされたアクティブ化や承認などの操作の非同期処理中も変わりません。

次の例Log Analyticsクエリを使用して、ロールのアクティブ化に関連する監査ログ エントリを取得します。

```Kusto
AuditLogs
| where OperationName has "Add member to role"
```

このクエリの出力を使用して、分析する必要があるイベントの `roleAssignmentRequestId` を取得します。

次の例Log Analyticsクエリを使用して、同じロールのアクティブ化に関連する監査ログ エントリを取得します。

```Kusto
let roleAssignmentRequestId = "{roleAssignmentRequestId}";
AuditLogs
| where AdditionalDetails has roleAssignmentRequestId
```

`CorrelationId` 非アクティブ化プロセス中にログに記録される内容は、非アクティブ化がトリガーされた方法によって異なります。

- アクティブ化されたロールの割り当ての有効期限に基づいて非アクティブ化が自動的にトリガーされると、非アクティブ化イベントの `CorrelationId` は、アクティブ化中に使用された最新の `CorrelationId` と一致します。
- 非アクティブ化が担当者によってトリガーされた場合 (ポータルでユーザーが **非アクティブ化** を選択した場合)、 `CorrelationId` はアクティブ化フローで使用されたものとは異なります。

どちらの場合も、元のアクティブ化要求の `roleAssignmentRequestId` は、非アクティブ化の監査ログ イベントの **詳細** の下に記録されます。

次の例Log Analyticsクエリを使用して、完全なアクティブ化/非アクティブ化サイクルに関連する監査ログ エントリを取得します。

```Kusto
let roleAssignmentRequestId = "{roleAssignmentRequestId}";
let relatedCorrelationIds = AuditLogs
   | where AdditionalDetails has roleAssignmentRequestId
   | summarize makeset(CorrelationId);
AuditLogs
| where AdditionalDetails has roleAssignmentRequestId
  or CorrelationId in (relatedCorrelationIds)
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-manage-bastion-sessions"} -->
## PIM でAzure Bastion セッションを監視および切断する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-manage-bastion-sessions
- Summary: Microsoft Entra Privileged Identity ManagementでアクティブなAzure Bastion セッションを検索し、選択したセッションを切断する方法について説明します。

Microsoft Entra Privileged Identity Management (PIM) を使用して、Azure サブスクリプションまたはリソース グループ内でアクティブな Azure Bastion セッションを見つけて、選択したセッションを切断します。

PIM でのセッション管理はプレビュー段階であり、RDP セッションと SSH セッションをサポートしています。

### Prerequisites

- セッション管理にはMicrosoft Entra ID ガバナンスライセンスが必要です。 [Microsoft Entra ID ガバナンス licensing fundamentals](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。
- デプロイされたAzure Bastion ホストと、管理するスコープ内のアクティブなセッション。 デプロイについては、「[Azure Bastionのデプロイ」](https://learn.microsoft.com/ja-jp/azure/bastion/quickstart-host-portal)を参照してください。
- セッションを表示および切断するための、Azure Bastion ホストを含むリソース グループに対する**ネットワーク共同作成者**ロール。

### セッションを検索して切断する

セッションを切断する前にそのセッションを見つけて、意図したユーザーと Azure 仮想マシンに対して操作が行われることを確認してください。

1. [Azure portal](https://portal.azure.com) にサインインする
2. **Privileged Identity Management**を開き、**Azure リソース**を選択し、管理するAzureサブスクリプションまたはリソース グループを選択します。
3. [ **アクティビティ**] で、[ **セッション管理 (プレビュー)**] を選択します。
4. ユーザー、Azure仮想マシン、Bastion ホスト、プロトコル、または IP アドレスを検索します。

    [Image: アクティブな SSH セッションが選択され、[切断] アクションが使用可能な [セッション管理] のスクリーンショット。]
5. セッションを選択し、[ **切断**] を選択します。

    確認ダイアログで、[**切断**] を選択して確認するか、[**キャンセル**] を選択してセッションを接続したままにします。

    切断が成功すると、セッションは自動的に一覧から消えます。
6. 任意: [ **最新の情報に更新** ] を選択してセッション一覧を再読み込みします。 追加のホストをスキャンするには、[ **さらに読み込む** ] を使用します。

[**切断**] を選択すると、選択した Azure Bastion 接続が終了し、ユーザーのロールの割り当ては非アクティブ化されません。 接続要件を満たしている場合、ユーザーは再接続できます。 詳細については、「[Azure Bastion セッションの監視と管理](https://learn.microsoft.com/ja-jp/azure/bastion/session-monitoring)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/privileged-identity-management/pim-perform-roles-and-resource-roles-review"} -->
## PIM で Azure リソース ロールと Microsoft Entra ロールのアクセス レビューを作成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-perform-roles-and-resource-roles-review
- Summary: Privileged Identity Management (PIM) で Azure リソースのアクセスおよび Microsoft Entra ロールをレビューする方法を説明します。

### 概要

Privileged Identity Management (PIM) を使用すると、企業が Microsoft Entra ID や他の Microsoft Online Services (Microsoft 365 や Microsoft Intune など) 内のリソースへの特権アクセスを管理する方法が簡略化されます。 この記事の手順に従って、ロールへのアクセスのレビューを実行します。

自分が管理者ロールに割り当てられている場合、組織の特権ロール管理者から、自分の仕事のためにそのロールがまだ必要であるかどうかを定期的に確認するよう求められることがあります。 リンクを含むメールを受け取る場合もあれば、直接 [Microsoft Entra 管理センター](https://entra.microsoft.com)にアクセスして開始することもできます。

特権ロール管理者以上としてアクセス レビューに関心がある場合は、詳細を「[アクセス レビューを開始する方法](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review)」で確認できます。

### アクセスの承認または拒否

ユーザーがまだロールへのアクセスを必要とするかどうかに基づいて、アクセスを承認または拒否することができます。 ユーザーのロールをそのままにしたい場合は **[承認]** を選び、ユーザーにアクセスが必要なくなった場合は **[拒否]** を選びます。 レビューが終了し、管理者が結果を適用するまで、ユーザーの割り当ての状態は変更されません。 拒否された特定のユーザーが結果を適用できない一般的なシナリオには、次のようなものがあります。

- **同期されたオンプレミスの Windows AD グループのメンバーのレビュー**: グループがオンプレミスの Windows AD から同期されている場合、グループを Microsoft Entra ID で管理することはできません。そのため、メンバーシップを変更することはできません。
- 割り当てられた入れ子になったグループを持つロールのレビュー: 入れ子になったグループを通じてメンバーシップを持つユーザーの場合、アクセス レビューは入れ子になったグループへのメンバーシップを削除しないため、レビュー対象のロールへのアクセスを保持します。
- **ユーザーが見つからない、またはその他のエラー**: これらは、適用結果がサポートされない可能性もあります。

アクセス レビューを検索して完了するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;**特権アイデンティティ管理**&gt;**アクセスを確認します**。
3. 保留中のアクセス レビューがある場合は、アクセス レビュー ページに表示されます。

    [Image: Privileged Identity Management アプリケーションのスクリーンショット。Microsoft Entra ロールの[アクセスのレビュー]ペインが選択されています。]
4. 完了するレビューを選択します。
5. **[承認]** または **[拒否]** を選択します。 **[理由の指定] ボックス**に、必要であれば、業務上の正当な理由を入力します。

    [Image: Microsoft Entra ロールのアクセス レビューが選択されている Privileged Identity Management アプリケーションのスクリーンショット。]
<!-- /MSL-PAGE -->
