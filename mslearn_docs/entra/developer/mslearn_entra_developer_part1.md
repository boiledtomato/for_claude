# Microsoft Learn — Microsoft Entra / 開発者向け (Identity Platform・MSAL・Microsoft.Identity.Web) (part 1)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 72

---

<!-- MSL-PAGE {"url":"entra/agent-id"} -->
## Microsoft Entra エージェント ID のドキュメント

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id
- Summary: Microsoft Entra エージェント ID を使用してエージェント ID を構築、セキュリティ保護、管理します。 AI エージェントをエンタープライズ ワークフローと統合し、ゼロ トラスト原則を適用し、大規模なエージェント アクセスを管理します。

エンタープライズ レベルのアクセス管理、保護、ガバナンスを使用して AI エージェントのアクセスをセキュリティで保護します。 AI エージェントをエンタープライズ ワークフローと統合し、ゼロ トラスト原則を適用し、Microsoft Entraの ID とネットワーク アクセス機能を使用して大規模なエージェント アクセスを管理します。

概要
[Microsoft Entra エージェント IDとは](https://learn.microsoft.com/ja-jp/entra/agent-id/what-is-microsoft-entra-agent-id)

Architecture
[エージェント ID アーキテクチャを計画する](https://learn.microsoft.com/ja-jp/entra/agent-id/how-to-plan-agent-identity-architecture)

概念
[AI のセキュリティの概要](https://learn.microsoft.com/ja-jp/entra/agent-id/security-for-ai-overview)

新機能
[エージェント ID の新機能](https://learn.microsoft.com/ja-jp/entra/agent-id/whats-new-agent-id)

### 管理、統制、保護

Microsoft Entra エージェント IDは、組織全体の AI エージェント ID を管理、管理、保護するのに役立ちます。

#### エージェント ID の管理

- [エージェント ブループリントを作成する](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint)
- [エージェント ID の作成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-delete-agent-identities)
- [所有者とスポンサーを管理する](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-owners-sponsors-agents)

#### エージェントのライフサイクルを管理する

- [エージェントの ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview)
- [エージェントのアクセス パッケージ](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-access-packages)
- [エージェントのスポンサーとライフサイクルを維持する](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-sponsor-tasks)
- [既定のエージェント非アクティブ ポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-default-inactivity-policy)

#### リソースへのエージェント アクセスを保護する

- [エージェントの条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/agent-id)
- [エージェントの ID 保護](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-risky-agents)
- [エージェントのネットワーク制御](https://learn.microsoft.com/ja-jp/entra/global-secure-access/concept-secure-web-ai-gateway-agents)

#### 主な概念

- [エージェントのアイデンティティ](https://learn.microsoft.com/ja-jp/entra/agent-id/what-are-agent-identities)
- [エージェント ID ブループリント](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint)
- [エージェントのユーザー アカウント](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-users)
- [エージェント サービス プリンシパル](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-service-principals)

#### 認証と承認

- [エージェント ID での承認](https://learn.microsoft.com/ja-jp/entra/agent-id/authorization-agent-id)
- [継承可能なアクセス許可](https://learn.microsoft.com/ja-jp/entra/agent-id/concept-inheritable-permissions)
- [エージェントの認証プロトコル](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-oauth-protocols)

#### 計画と意思決定

- [エージェント ID アーキテクチャを計画する](https://learn.microsoft.com/ja-jp/entra/agent-id/how-to-plan-agent-identity-architecture)
- [エージェント作成チャネル](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-id-creation-channels)
- [エージェント ID のベスト プラクティス](https://learn.microsoft.com/ja-jp/entra/agent-id/best-practices-agent-id)

### Microsoft Entra エージェント ID プラットフォーム上に構築する

エージェントの認証と承認を SDK、OAuth フロー、および開発者ツールと統合します。

[エージェント用 Microsoft Entra SDK](https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities)
エージェント認証を使い慣れた SDK や開発者ツールと統合します。

[AIガイド付きセットアップ](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-id-ai-guided-setup)
AI コーディング エージェントを使用して、エージェント ID のオンボード ワークフロー全体を自動化します。

[エージェントの OAuth プロトコル](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-oauth-protocols)
AI ワークロード用に最適化された OAuth 2.0 フローを使用してエージェントが認証する方法について説明します。

[統合パスを選択する](https://learn.microsoft.com/ja-jp/entra/agent-id/choose-agent-integration-path)
エージェントのプラットフォームとホスティング モデルに基づいて、Agent ID を使用してエージェントを統合する方法を選択します。

[Microsoft Graph API を呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-microsoft-graph)
エージェントからMicrosoft 365データとサービスにアクセスします。

### Microsoft エージェント 365

大規模な AI エージェントを管理および管理するためのエンタープライズ コントロール プレーン。 Microsoft Entraの ID 基盤上に構築されています。

[エージェント 365 for enterprise の理由](https://learn.microsoft.com/ja-jp/microsoft-agent-365/leadership/why-agent-365-for-enterprise)
Microsoft Agent 365 が企業の大規模な AI エージェントの管理と管理にどのように役立つかについて説明します。

[Microsoft Entraおよびエージェント 365](https://learn.microsoft.com/ja-jp/microsoft-agent-365/leadership/entra-agent-365)
Microsoft Entra エージェント IDがエージェント 365 の ID 基盤を提供する方法について説明します。

[エージェント 365 を使用して AI エージェントをセキュリティで保護する](https://learn.microsoft.com/ja-jp/security/security-for-ai/agent-365-security?context=%2Fmicrosoft-agent-365%2Fcontext&view=o365-worldwide)
エージェント 365 とエージェント ID が連携して AI エージェントをセキュリティで保護する方法について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-access-packages"} -->
## Microsoft Entraのエージェント ID のパッケージにアクセスする - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-access-packages
- Summary: この記事では、アクセス パッケージがリソースへのエージェント ID アクセスのガバナンスを提供する方法について説明します。

Microsoft Entra特権管理は、ガバナンスの手段としてアクセスパッケージを提供します。 アクセス パッケージでは、エージェントのアクセス割り当てが意図的、監査可能、および期限付きであることを確認します。 アクセス パッケージは、エージェント ID のアクセス許可を管理するための構造化されたアプローチを表します。適切なガバナンス制御がない可能性があるアドホックアクセス許可の割り当てとは対照的です。 アクセス パッケージを使用すると、同じアクセス ニーズを持つ多くの AI エージェント (たとえば、顧客サポート AI エージェントの群) に対して標準化されたアクセスが可能になります。 アクセス パッケージを通じて、組織は、エージェント ID、エージェントのユーザー アカウント、リソースへのサービス プリンシパル アクセスに関する一貫したガバナンス プラクティスを確立できます。 詳細については、「 [エージェント ID の管理」を](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview)参照してください。

### 前提条件

アクセス パッケージを作成する前に、組織で次の前提条件が満たされていることを確認します。

1. エージェントは、Microsoft Entraエージェント ID エージェント ID またはサービス プリンシパルを使用して、リソースにアクセスするための承認を行っています。
2. 承認は次のいずれかです。

    - エージェントは、ターゲット リソースの API にアクセスできるようにするために、ターゲット リソース (Microsoft Graph やアプリケーションなど) に対する OAuth *アプリケーションのアクセス許可* を自分の ID に割り当てる必要があります。
    - エージェントは、ターゲット リソースの API にアクセスするときにユーザーを支援できるようにするために、Microsoft Graph やアプリケーションなどのターゲット リソースに対する OAuth *委任されたアクセス許可*がその ID に割り当てられている必要があります。
    - エージェントは、グループのメンバーとして ID を割り当てる必要があります。
    - エージェントは、その ID をディレクトリ ロールに割り当てる必要があります。 許可されている役割は、エージェントのために許可されている[Microsoft Entra のロール](https://learn.microsoft.com/ja-jp/entra/agent-id/authorization-agent-id#microsoft-entra-roles-allowed-for-agents)に一覧表示されています。
3. これらのリソースを保持するのに適したエンタイトルメント管理カタログがある、または作成できます。 作成するアクセス パッケージと、それに含まれるすべてのリソースがカタログに追加されます。 詳細については、 [カタログの作成を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create)参照してください。

    注

    OAuth API のアクセス許可またはディレクトリ ロールをリソース ロールとしてアクセス パッケージに追加する場合、カタログはアクセス パッケージに追加されるときに [特権としてマーク](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#What-changes-for-privileged-catalogs) されます。

### エージェント ID のアクセス パッケージを作成する

エージェントにアクセス パッケージを使用するために、IT 管理者はまず、アプリケーション API に対する Entra ロール、グループ メンバーシップ、OAuth アクセス許可付与など、関連するリソースを使用して新しいアクセス パッケージを構成します。 その後、管理者はアクセス パッケージで必要なポリシー設定を構成します。 これらの設定では、アクセス権を取得できるユーザー、アクセスを要求できるユーザー、承認、アクセスの有効期限、拡張機能を定義します。

エージェント ID とサービス プリンシパルは、アプリケーション ロール、SAP ロール、または SharePoint Online サイト ロールへのアクセス パッケージを通じて追加できないため、これらのリソース ロールを含む既存のアクセス パッケージを再利用することはできません。 代わりに、新しいアクセス パッケージを作成します。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。

    ヒント

    OAuth API のアクセス許可またはディレクトリ ロールをリソース ロールとしてアクセス パッケージに追加する場合は、全体管理者である必要があります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセス パッケージ**を参照してください。
3. **[新しいアクセス パッケージ]** を選択します。
4. [ **基本** ] タブでは、アクセス パッケージに名前と説明を付け、アクセス パッケージを作成するカタログを指定します。 **[カタログ]** ドロップダウン リストで、アクセス パッケージを配置するカタログを選択します。
5. **[次へ: リソース ロール]** を選択します。 [ **リソース ロール** ] タブで、アクセス パッケージに含めるリソース ロールを選択します。 エージェント ID のアクセス パッケージには、リソース ロールとしてセキュリティ グループ メンバーシップ、ディレクトリ ロール、または API アクセス許可を持つことができます。 詳細については、「[グループの追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources#add-a-group-or-team-resource-role)、[Microsoft Entra ロールの追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources#add-a-microsoft-entra-role-assignment)、[API アクセス許可の追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources#add-an-api-permission-preview)を参照してください。 エージェント ID のアクセス パッケージには、アプリケーション ロール、SAP ロール、または SharePoint Online サイトの役割を追加しないでください。

    ヒント

    含めるリソース ロールが不確定の場合は、アクセス パッケージの作成時にはそれらの追加をスキップし、後で[追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources)できます。 API アクセス許可の場合、アクセス パッケージにアクセス許可をオンボードするときと、アクセス パッケージにアクセス許可を追加する場合の両方で、リソースの所有権の検証が行われます。 この検証は、承認されたリソース所有者のみがアクセス パッケージを通じて API アクセス許可へのアクセスを導入または拡張できるようにするために役立ちます。
6. **[Next: Requests](次へ: 要求)** を選択します。 **[Requests](https://learn.microsoft.com/ja-jp/entra/agent-id/要求)** タブで、最初のポリシーを作成して、アクセス パッケージを要求できるユーザーを指定します。 [ **アクセス権を取得できるユーザー** ] セクション **で、ディレクトリ内のユーザー、サービス プリンシパル、およびエージェント ID を選択します**。 [ **特定のスコープの選択**] で、[ **すべてのエージェント**] オプションを選択します。

    注

    エージェントがMicrosoft EntraのエージェントIDを使用する代わりにサービスプリンシパルを使用している場合は、ディレクトリ内のサービスプリンシパルがこのアクセスパッケージを要求できるように、**All Service principals**オプションを使用してアクセスパッケージ割り当てポリシーも作成してください。
7. 必要な承認ステージの数を決定します。 **[ステージの数]** トグルを、1 段階の承認の場合は **[1]** に設定し、2 段階の承認の場合は **[2]** に設定し、3 段階承認の場合は **[3]** に設定します。 次に、承認ステージと承認者を構成します。 詳細については、 [単一ステージの承認](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#single-stage-approval)を参照してください。
8. 各承認ステージを指定したら、[ **次へ: 要求者情報**] を選択します。
9. **[次へ: ライフサイクル]** を選択します。 アクセス パッケージの割り当てが期限切れになるまでの期間を指定します。
10. **[Next : Rules] (次へ: 規則)** を選択します。
11. **次のステップ: 確認 + 作成**を選択します。 **[Review + create](https://learn.microsoft.com/ja-jp/entra/agent-id/確認と作成)** タブでは、設定の確認と検証エラーのチェックを行うことができます。
12. **[作成]** を選択して、アクセス パッケージとその初期ポリシーを作成します。

Microsoft Entra管理センターを使用するだけでなく、プログラム、Microsoft Graph、および Microsoft Graph 用 PowerShell コマンドレットを使用してアクセス パッケージを作成することもできます。 詳細については、「 [プログラムによるアクセス パッケージの作成」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#create-an-access-package-programmatically)参照してください。

### アクセス要求と承認プロセス

エージェントは、3 つの異なる要求経路を介してアクセス パッケージを割り当てることができます。

- エージェント ID 自体は、 [accessPackageAssignmentRequest](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-assignmentrequests?tabs=http) を作成することで、操作に必要なときにプログラムでアクセス パッケージを要求できます。
- エージェントのスポンサーは、エージェント ID に代わってアクセスを要求し、アクセス要求プロセスで人間による監視を提供できます。 詳細については、「 [エージェント ID に代わってアクセス パッケージを要求する」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-behalf#request-an-access-package-on-behalf-of-an-agent-identity)参照してください。
- 管理者は、 [エージェント ID またはエージェントのユーザー アカウントをアクセス パッケージに直接割り当てることができます](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#directly-assign-an-identity)。

送信後、アクセス 要求は、アクセス パッケージ ポリシーの構成に基づいて、指定された承認者にルーティングされます。

### 別のユーザーに代わってアクセス パッケージを要求する

適切なアクセス許可を持つユーザーは、組織内の別のユーザーに代わってアクセス パッケージを要求できます。

1. [https://myaccess.microsoft.com](https://myaccess.microsoft.com/) でマイ アクセス ポータルにサインインします。 米国政府の場合は、マイ アクセス ポータル リンクのドメインは `myaccess.microsoft.us` です。
2. [マイ アクセス ポータル] ページで、**[アクセス パッケージ]** を選択します。
3. [アクセス パッケージ] ページで、直属の部下のために要求するアクセス パッケージを見つけて、**[要求]** を選択します。
4. [要求] ウィンドウの [ **要求の詳細**] で、[ **その他**の要求] を選択します。
5. **組織内のすべてのユーザーを**選択し、要求を送信するユーザーを検索します。

    [Image: 別のユーザーに代わってアクセス パッケージを要求するときに[組織内のすべてのユーザー]を選択するスクリーンショット。]
6. 残りの要求手順に進み、ユーザーに代わってアクセス パッケージ要求を完了します。

### アクセス割り当てのライフサイクル

承認者がアクセス パッケージの割り当て要求を受け入れると、エージェント ID は指定されたリソースへの期限付きアクセスを受け取ります。 アクセスは、アクセス パッケージで定義されているリソース ロールに従って付与されます。 これにより、エージェントが必要とする可能性があるアクセスの明確な開始日と終了日が確立されます。

エージェント ID に割り当てられていて、スポンサーがそのエージェント ID に設定されている場合、有効期限が近づくにつれて、スポンサーは保留中の有効期限に関する通知を受け取ります。 スポンサーには次の 2 つのオプションがあります。アクセス パッケージの延長を要求するか (ポリシーで許可されている場合)、アクセス パッケージの割り当ての期限切れを許可できます。

スポンサーが延長を要求した場合、この要求は新しい承認サイクルをトリガーできます。承認者は、継続的なアクセスが適切かどうかを再び確認します。 スポンサーがアクションを実行しない場合、アクセス パッケージの割り当ては終了日に自動的に期限切れになり、エージェント ID はターゲット リソースへのアクセスを失います。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-authorization-code-oauth-flow"} -->
## OAuth 2.0 承認コードの付与 - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-authorization-code-oauth-flow
- Summary: パブリック クライアントと機密クライアントがエージェント ID で承認コード付与を使用する方法について説明します。

OAuth 2.0 承認コード付与は、ユーザーをサインインさせ、委任されたアクセス許可を持つトークンを取得します。 ユーザーはブラウザーを介してサインインMicrosoft Entra ID、有効期間の短い承認コードが返され、クライアントはトークン エンドポイントでコードを引き換えます。

エージェント ID ソリューションでは、次の 2 つの方法で許可を使用できます。

| クライアントの種類 | 典型的な役割 | クライアント資格情報 | PKCE |
| --- | --- | --- | --- |
| パブリック クライアント | ローカル エージェントがユーザーを直接サインインさせます。 | No | Required |
| 機密クライアント | サーバー側 Web クライアントは、ホストされたエージェントを呼び出す前にユーザーをサインインさせます。 | Yes | 推奨 |

Microsoft Authentication Library (MSAL) またはMicrosoftを使用します。これらの要求を直接作成する代わりに Identity.Web。 この記事の要求は、参照用のプロトコル フィールドを示しています。

Warning

Microsoft は、これらのプロトコルを実装するには、Microsoft.Identity.Web や Microsoft Entra ID Auth SDK（サイドカー）ライブラリなどの承認済み SDK を使用することを推奨しています。 これらのプロトコルの手動実装は複雑でエラーが発生しやすく、SDK を使用すると、セキュリティとベスト プラクティスへの準拠が保証されます。

Important

パブリック クライアント エージェント ID のサポートはプレビュー段階です。 このプレビュー版はサービス レベル アグリーメントなしで提供されています。運用環境のワークロードに使用することはお勧めできません。 一部の機能はサポートされていないか、機能が制限されている可能性があります。 詳細については、「 [オンライン サービスのユニバーサル ライセンス条項](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all)」を参照してください。

### 承認要求

どちらのクライアントの種類も、ユーザーをテナントの承認エンドポイントに送信します。

```http
GET https://login.microsoftonline.com/{tenant-id}/oauth2/v2.0/authorize?
    client_id={client-id}
    &response_type=code
    &redirect_uri={encoded-redirect-uri}
    &response_mode=query
    &scope=openid%20profile%20offline_access%20api://{resource-client-id}/{scope}
    &state={random-state}
    &nonce={random-nonce}
    &code_challenge={pkce-challenge}
    &code_challenge_method=S256
```

- `client_id` は、パブリッククライアントまたは機密クライアントを識別します。 CIMD ベースのパブリック クライアントは、その HTTPS メタデータ ドキュメント URL をクライアント ID として使用します。
- `redirect_uri` は、クライアント用に構成されたリダイレクト URI と完全に一致する必要があります。
- `scope` には、クライアントが要求する委任されたアクセス許可が含まれています。 クライアントがユーザーのサインインのみを必要とする場合は、リソース スコープを省略します。
- `state` は、開始セッションに応答をバインドし、クロスサイト リクエスト フォージェリを防ぐのに役立ちます。
- `nonce` は、OpenID Connect ID トークンを開始セッションにバインドします。
- `code_challenge` は、SHA-256 を使用してエントロピ性の高い PKCE 検証ツールから派生します。

サインインと同意後、Microsoft Entra IDは登録済みのリダイレクト URI にブラウザーをリダイレクトします。

```http
GET {redirect-uri}?code={authorization-code}&state={state}
```

コードを使用する前に、 `state` 検証し、リダイレクト URI に返された OAuth エラーを処理します。

### パブリック クライアント トークン要求

パブリック クライアントは、クライアント資格情報を保護できません。 PKCE 検証ツールを使用してコードを引き換える。

```http
POST https://login.microsoftonline.com/{tenant-id}/oauth2/v2.0/token
Content-Type: application/x-www-form-urlencoded

client_id={agent-id-client-id-or-cimd-url}
&grant_type=authorization_code
&code={authorization-code}
&redirect_uri={redirect-uri}
&scope=openid profile offline_access api://{resource-client-id}/{scope}
&code_verifier={pkce-verifier}
```

この要求では、クライアント シークレット、証明書アサーション、またはフェデレーション資格情報を送信しないでください。

登録済みのパブリック クライアント エージェント ID は [、単一インスタンス モードを](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint#instance-modes-preview)使用する必要があります。 [クライアント ID メタデータ ドキュメント](https://learn.microsoft.com/ja-jp/entra/agent-id/client-id-metadata-documents)を使用するクライアントは、ドキュメントの HTTPS URL をクライアント ID として使用できます。 実装ガイダンスについては、「 [ローカル エージェントからユーザーをサインインする」を](https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-local-agent)参照してください。

### 機密クライアント トークン要求

機密クライアントは、資格情報を保護できるサーバー上で実行されます。 サーバーは、ブラウザー コードではなく、承認コードを引き換えます。 この要求には、承認要求で PKCE が使用されたときのクライアント資格情報と PKCE 検証ツールが含まれます。

```http
POST https://login.microsoftonline.com/{tenant-id}/oauth2/v2.0/token
Content-Type: application/x-www-form-urlencoded

client_id={confidential-client-id}
&grant_type=authorization_code
&code={authorization-code}
&redirect_uri={redirect-uri}
&scope=openid profile offline_access api://{agent-blueprint-client-id}/{scope}
&code_verifier={pkce-verifier}
&client_assertion_type=urn:ietf:params:oauth:client-assertion-type:jwt-bearer
&client_assertion={signed-client-assertion}
```

この例では、証明書ベースのクライアント アサーションを使用します。 クライアント シークレットもサポートされていますが、可能な場合は証明書またはワークロード ID フェデレーションを使用します。

ホストされるエージェント ID ソリューションでは、機密クライアントは通常、子エージェント ID ではなくアップストリーム Web アプリケーションです。 対象ユーザーがホストされるエージェントのブループリントであるアクセス トークンを要求し、そのアクセス トークンをエージェント API に送信し、 [On-Behalf-Of フロー](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-on-behalf-of-oauth-flow) を使用してダウンストリーム API を呼び出します。

単一インスタンス エージェント ID (プレビュー) の場合、 `<agent-blueprint-client-id>` はブループリントとエージェント ID によって共有されるクライアント ID を表します。 フリートの場合、個々の子エージェントの ID ではなく、ブループリントのクライアント ID を表します。 シングル インスタンス モードの場合は、サインイン前にアップストリーム クライアントのアクセス権を [付与してアップストリーム クライアント](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-authenticate-users#grant-the-upstream-client-access) の許可を構成します。ブラウザーの同意では、リソースとしてのエージェント ID はサポートされません。

ホストされるエージェント API に承認コードまたは ID トークンを送信しないでください。 機密クライアント パターンの子エージェント ID は、対話型の `/authorize` 要求を開始しません。

### トークンの応答

要求が成功した場合、Microsoft Entra IDは次のようなトークンを返します。

```json
{
  "token_type": "Bearer",
  "scope": "api://<resource-client-id>/<scope>",
  "expires_in": 3599,
  "access_token": "<access-token>",
  "refresh_token": "<refresh-token>",
  "id_token": "<id-token>"
}
```

正確な応答は、要求されたスコープによって異なります。

- アクセス トークンは、 `aud` 要求によって識別されるリソースでのみ使用します。
- ID トークンを使用して、API を呼び出すのではなく、ユーザーのサインイン セッションを確立します。
- 要求とポリシーがオフライン アクセスを許可すると、更新トークンが返されます。

### セキュリティ要件

- パブリック クライアントの `S256` チャレンジ方式で PKCE を使用します。 ライブラリでサポートされている場合は、機密クライアントにも PKCE を使用します。
- 承認要求とトークン要求でリダイレクト URI を正確に一致させます。
- 承認要求ごとに新しい `state`、 `nonce`、PKCE 検証ツールを生成します。
- 承認コードは、要求を開始したクライアントから 1 回だけ引き換えます。
- 承認コード、クライアント資格情報、アクセス トークン、更新トークン、または ID トークンをログに記録しないでください。
- API でアクセス トークンを検証します。 承認コードまたは ID トークンの所有を API 承認として扱わない。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-autonomous-app-oauth-flow"} -->
## エージェント自律アプリの OAuth フロー - アプリ専用プロトコル - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-autonomous-app-oauth-flow
- Summary: OAuth 2.0 クライアント資格情報フローでアプリ専用プロトコルを使用して、ユーザー コンテキストなしでエージェント ID が自律的に動作する方法について説明します。

アプリのみの操作により、エージェント ID は、クライアント資格情報フローを使用して、ユーザー コンテキストなしで自律的に動作できます。 エージェント ID は、アクターとサブジェクトの両方です。 管理者は、操作に必要なアプリケーションのアクセス許可を付与します。

次のプロトコルでは、ブループリントが子 ID を偽装する **マルチインスタンス** エージェント ID について説明します。 代わりに、単一インスタンスのエージェント ID は、共有クライアント ID とブループリントに構成された資格情報を使用して、トークンを直接要求します。 中間 T1 トークンや `fmi_path`は使用しません。 その要求については、「 [単一インスタンス エージェント ID のアプリ専用トークンを要求する」を](https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-single-instance-agent#request-an-app-only-token)参照してください。

エージェント ID ブループリントは、子エージェント ID のみを偽装できます。 エージェント ID を偽装できるのは、1 つのエージェント ID ブループリントだけです。 エージェント ID ブループリントは多数のエージェント ID を偽装できますが、複数のブループリントで所有できるエージェント ID はありません。 エージェント ID は、親エージェント ID ブループリントのテナント モデルに関係なく、常にシングルテナントです。 各エージェント ID は、1 つのテナントのセキュリティとポリシーの境界内で動作します。

Warnung

Microsoft は、これらのプロトコルを実装するには、Microsoft.Identity.Web や Microsoft Entra ID Auth SDK（サイドカー）ライブラリなどの承認済み SDK を使用することを推奨しています。 これらのプロトコルの手動実装は複雑でエラーが発生しやすく、SDK を使用すると、セキュリティとベスト プラクティスへの準拠が保証されます。

### マネージド ID の統合

Azure でホストされるエージェントの場合は、ホスティング サービスがマネージド ID を提供するときに、マネージド ID を優先します。 そのトークンは、構成されたフェデレーション ID 資格情報を使用して親ブループリントを認証します。マネージド ID のみを構成しても、エージェントへの API アクセスは許可されません。 ローカル開発者のAzure CLIサインインはマネージド ID ではありません。 ホスティング要件とローカル資格情報の代替方法については、「 [ブループリント資格情報の構成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#configure-credentials-for-the-agent-identity-blueprint)」を参照してください。

### プロトコルの手順

プロトコルの手順を次に示します。

[Image: エージェントの自律アプリ トークン取得フローの図を示す図。]

1. エージェント ID ブループリントは、交換トークン T1 を要求します。 エージェント ID ブループリントは、シークレット、証明書、またはマネージド ID トークンの可能性がある資格情報を提示します。 Microsoft Entra IDは、エージェント ID ブループリントに T1 を返します。 この例では、マネージド ID をフェデレーション ID 資格情報 (FIC) として使用します。

    Warnung

    セキュリティ リスクのために、エージェント ID ブループリントの運用環境では、クライアント シークレットをクライアント資格情報として使用しないでください。 代わりに、マネージド ID またはクライアント証明書を使用 [するフェデレーション ID 資格情報 (FIC)](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-config-app-trust-managed-identity) などのより安全な認証方法を使用してください。 これらの方法により、アプリケーション構成内に機密性の高いシークレットを直接格納する必要がなくなり、セキュリティが強化されます。

    ```
    POST /oauth2/v2.0/token
    Content-Type: application/x-www-form-urlencoded
    
    client_id=AgentBlueprint
    &scope=api://AzureADTokenExchange/.default
    &fmi_path=AgentIdentity
    &client_assertion_type=urn:ietf:params:oauth:client-assertion-type:jwt-bearer
    &client_assertion=TUAMI
    &grant_type=client_credentials
    ```

    - `fmi_path`: エージェント ID のクライアント ID (アプリ ID)。 このパラメーターは、トークン交換中にブループリントが偽装しているどの子エージェント ID であるかを Microsoft Entra ID に示します。

    TUAMI は、ユーザー割り当てマネージド ID (UAMI) のマネージド ID トークンです。 この手順では T1 が返されます。 ここで、T1 は FIC のトークン交換トークンです。
2. エージェント ID は、トークン交換要求をMicrosoft Entra IDに送信します。 要求にはトークン T1 が含まれます。

    ```
    POST /oauth2/v2.0/token
    Content-Type: application/x-www-form-urlencoded
    
    client_id=AgentIdentity
    &scope=https://resource.example.com/.default
    &client_assertion_type=urn:ietf:params:oauth:client-assertion-type:jwt-bearer
    &client_assertion={T1}
    &grant_type=client_credentials
    ```
3. Microsoft Entra ID T1 を検証した後、エージェント ID にアプリ専用リソース アクセス トークン (TR) を発行します。 T1 の audience は、ブループリントではなく、手順 1 で要求されたトークン交換リソースです。 Microsoft Entra IDは、T1 がブループリントにバインドされていること、およびそのサブジェクトが交換を実行する子エージェント ID に解決されることを検証します。 リソース トークンは、ブループリントではなくエージェント ID を表します。

### シーケンス図

アプリ専用フローのシーケンス図を次に示します。

[Image: エージェントの自律アプリ トークン取得フローのトークン シーケンスを示す図。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-blueprint"} -->
## Microsoft Entra エージェント IDのエージェント ID ブループリント - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint
- Summary: エージェント ID ブループリント、エージェントの定義方法、およびエージェント ID プラットフォーム内での認証のしくみについて説明します。

エージェント ID ブループリントは、Microsoft Entra ID内のオブジェクトであり、エージェント ID を作成するためのテンプレートとして機能します。 これは、組織内でエージェントを作成、認証、管理する方法の基礎を確立します。 エージェント ID ブループリントは、大規模な AI エージェントの安全な開発と管理を可能にする、Microsoft エージェント ID プラットフォームの重要なコンポーネントです。

[Image: エージェント ID とエージェント ID ブループリントの関係を示す図。]

エージェント ID ブループリントは、Microsoft Entra エージェント ID プラットフォームの強力なコンポーネントです。 エージェント ID の作成と認証方法に関する重要な情報が保持され、エージェント ID を大規模に管理するためのコンテナーとして機能します。

### エージェント ID ブループリント

エージェント ID ブループリントは、単なるエージェント ID のテンプレートではなく、建物のブループリントが単なる図面ではなく、単なるブループリントであるのと同じです。 アーキテクチャブループリントに配管、電気、構造の詳細が含まれる場合、エージェント ID ブループリントには認証、アクセス許可、アクティビティ ログに関する重要な情報が含まれます。

エージェント ID ブループリントを使用して、同じ種類の複数のエージェントをデプロイできます。 1 つのエージェント ID ブループリントから複数のエージェントが作成された場合、各エージェントは独自の ID、資格情報、アクセス許可を持ちますが、ブループリントで定義されている共通の特性を共有します。 これにより、組織は、必要に応じて個々のエージェントをカスタマイズする柔軟性を維持しながら、特定の種類のすべてのエージェントに対して一貫した構成を作成できます。

エージェント ID ブループリントには、すべてのエージェント ID で共有される次のプロパティがあります。

- **説明**: エージェントの目的と機能の簡単な概要。
- **アプリ ロール**: エージェントの使用時にユーザーやその他のプリンシパルに付与できるロールを定義します。
- **検証済み発行元**: エージェントを構築した組織。
- **認証プロトコルの設定**: エージェントに発行されたアクセス トークンに含まれる情報 ( **OptionalClaims** など) を構成します。

完全なスキーマは、[Microsoft Graph API リファレンス ドキュメント](https://learn.microsoft.com/ja-jp/graph/api/resources/agentidentityblueprint)で入手できます。

### エージェント ID ブループリントの主な特性

エージェント ID ブループリントには、標準プロパティに加えて、エージェント ID ブループリントからエージェント ID を作成する前に理解しておくことが重要な重要な特性が含まれています。

#### 資格情報

エージェント ID の認証に使用される資格情報は、エージェント ID ブループリントで構成されます。 AI エージェントが操作を実行する場合、エージェント ID ブループリントで構成された資格情報を使用して、Microsoft Entra IDからアクセス トークンを要求します。 エージェント ID ブループリントに付与された OAuth アクセス許可は、そのブループリントから作成されたすべてのエージェント ID に付与されます。 エージェント ID に使用できる資格情報の種類はいくつかあります。 これらの詳細については、 [エージェント ID の資格情報を](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-identities#authorizing-agent-identities)参照してください。 認証プロトコルについては、「[エージェント ID 認証プロトコル」を](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-oauth-protocols)参照してください。

#### セキュリティ

このブループリントは、さまざまな ID 管理操作を実行できるエージェント ID の論理コンテナーを提供します。 この機能は、管理者がセキュリティ作業を多数の AI エージェントにスケーリングするのに役立ちます。

ID 管理者は、ブループリントから作成されたすべてのエージェント ID に対して有効なエージェント ID ブループリントにポリシーと設定を適用できます。 条件付きアクセス ポリシーは、そのブループリントから作成されたすべてのエージェント ID を対象とするエージェント ID ブループリントを適用できます。 エージェント ID ブループリントを無効にすると、そのすべてのエージェント ID が認証されなくなります。

#### エージェント ID の作成に使用されます

ブループリントは情報を保持するだけではありません。 また、Microsoft Entra ID テナントの特殊な ID の種類でもあります。 ブループリントは、テナント内でエージェント ID のプロビジョニングまたはプロビジョニング解除の操作を 1 つだけ実行できます。 Microsoft Entra ID テナント内のすべてのエージェント ID は、エージェント ID ブループリントから作成されます。 エージェント ID を作成するために、ブループリントには次の内容があります。

- OAuth クライアント ID: Microsoft Entra IDからアクセス トークンを要求するために使用される一意の ID。
- 資格情報: Microsoft Entra IDからアクセス トークンを要求するために使用されます。
- `AgentIdentity.CreateAsManager`: ブループリントがテナントにエージェント ID を作成できるようにする特別な Microsoft Graph 権限。

サービスでは、ブループリントのクライアント ID、資格情報、およびアクセス許可を使用して、Microsoft Graph API 経由でエージェント ID 作成要求を送信します。 ブループリントによって作成されたエージェント ID は、共通の特性を共有します。

詳細については、「 [エージェント ID の作成」を](https://learn.microsoft.com/ja-jp/entra/agent-id/create-delete-agent-identities)参照してください。

### 継承可能なアクセス許可と必要なリソース アクセス

エージェント ID ブループリントには、エージェント ID がリソースにアクセスする方法を制御する 2 つの重要なアクセス許可関連の構成が含まれます。

- **必要なリソース アクセス** は、エージェントが機能するために必要な API とアクセス許可を宣言します。 この一覧は、同意レビュー中に管理者に表示され、エージェントを承認するかどうかを評価するのに役立ちます。
- **継承可能なアクセス許可** は、ブループリントから作成されたエージェント ID によってアクセス許可を自動的に継承できるリソース アプリを定義します。 管理者が継承可能なリソース アプリからブループリント プリンシパルに対するアクセス許可を付与すると、その組織内のすべてのエージェント ID がそれらのアクセス許可を自動的に受け取ります。

これらの構成は、単独で承認を付与しない宣言です。 管理者は、ブループリント プリンシパルまたは個々のエージェント ID に対するアクセス許可に同意する必要があります。

詳細については、「 [継承可能なアクセス許可](https://learn.microsoft.com/ja-jp/entra/agent-id/concept-inheritable-permissions)」を参照してください。

### エージェント ID ブループリント プリンシパル

エージェント ID ブループリント プリンシパルは、特定のテナント内でのエージェント ID ブループリントの存在を表すMicrosoft Entra エージェント ID内のオブジェクトです。 エージェント ID ブループリント アプリケーションがテナントに追加されると、Microsoft Entraは対応するプリンシパル オブジェクト (エージェント ID ブループリント プリンシパル) を作成します。

[Image: エージェントのブループリント プリンシパルを示す図。]

このプリンシパルは、いくつかの重要な役割を果たします。

- **トークンの発行**: エージェント ID ブループリントを使用してテナント内のトークンを取得する場合、結果のトークンの `oid` (オブジェクト ID) 要求はエージェント ID ブループリント プリンシパルを参照します。 これにより、エージェント ID ブループリントによって実行されるすべての認証または承認が、テナント内のプリンシパル オブジェクトに対してトレース可能になります。
- **監査ログ**: エージェント ID ブループリントによって実行されるアクション (エージェント ID の作成など) は、エージェント ID ブループリント プリンシパルによって実行されている監査ログに記録されます。 エージェント ID ブループリントによって開始される操作について、明確な説明責任と追跡可能性を提供します。

エージェント ID ブループリントは、常にMicrosoft Entra テナントに作成されます。 エージェント ID ブループリントは、多くの場合、その同じテナントにエージェント ID を作成するために使用されます。 これらのエージェント ID ブループリントは"シングルテナント" と呼ばれます。エージェント ID ブループリントは、"マルチテナント" として構成し、Microsoft カタログを介して潜在的な顧客に公開することもできます。 お客様は、これらのブループリントをテナントに追加して、エージェント ID の作成に使用できます。

どちらの場合も、ブループリントがテナントに追加されると、エージェント ID ブループリント プリンシパルが常に作成されます。 このプリンシパルの存在は、ブループリントがテナントに存在し、エージェント ID の作成に使用できることを示します。 顧客は、エージェント ID ブループリント プリンシパルを削除することで、テナントからそのブループリントを消去できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-id-ai-guided-setup"} -->
## Microsoft Entra エージェント ID用の AI ガイド付きセットアップ

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-id-ai-guided-setup
- Summary: AI コーディング アシスタントを使用して、フリートブループリントとエージェント ID のプロビジョニング、アクセス許可の確認、オブジェクトの検証、および個別のランタイム統合の計画を行います。

このワークフローは、複数インスタンスのブループリントの作成、資格情報とスコープの構成、ブループリント プリンシパルの作成、子 ID のプロビジョニングなど、個別に管理されたエージェントのフリートをプロビジョニングするのに役立ちます。 ホスティング プラットフォームではなくクラウドまたはローカル エージェントを構築する場合は、「 [統合パスの選択](https://learn.microsoft.com/ja-jp/entra/agent-id/choose-agent-integration-path)」から始めます。 ここで説明するスキルは、単一インスタンスまたはローカルのパブリック クライアントセットアップ手順ではありません。

VS Code のGitHub Copilotなどの AI コーディング アシスタントは、スキルを使用してプロビジョニング手順を実行できます。 提案された変更の確認、管理者の承認の手配、結果の確認については、引き続き責任を負います。 スキルの動作は、そのバージョンやアシスタントによって異なります。スキルの完了概要は、実行時の認証の証拠とはなりません。

### 特典

アシスタントは、プロビジョニング コマンドのアセンブル、名前の提案、エラー応答の説明に役立ちます。 変更を許可する前に:

- 目的のテナント、オペレーター、管理クライアント、および必要な同意を確認します。 セットアップに必要な操作のみを承認するように管理者に依頼します。
- スポンサー、所有者、資格情報の種類、ID の数を確認します。 シナリオで 1 つのクラウドまたはローカル エージェントが必要な場合にフリートを作成する既定値を受け入れないでください。
- 既存のオブジェクトと[シナリオの識別子](https://learn.microsoft.com/ja-jp/entra/agent-id/key-concepts#record-the-identifiers-for-your-scenario)を記録します。 中断されたセットアップを再実行する前に、既に存在するものを調べます。スキルがべき等であるとは想定しないでください。
- シークレット、秘密キー、アクセストークンをプロンプトやログに含めないでください。 リクエストの失敗をより広範なアクセス権を付与する理由として扱うのではなく、提案されたロールまたはアクセス許可の変更を確認します。

### 前提条件

開始する前に、次の前提条件を満たしていることを確認してください。

#### 必要なツール

AI ガイド付きセットアップには、ターミナル アクセスを備えた AI コーディング エージェントが必要です。

- [Visual Studio Code](https://code.visualstudio.com/) に [GitHub Copilot](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat) と [GitHub Copilot Chat](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot) の拡張機能がインストールされていること。
- VS Code で直接 Microsoft Entra エージェント ID スキルを提供する [GitHub Copilot for Azure](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-azure-github-copilot) 拡張機能。

このスキルでは、2 つのプロビジョニング パスがサポートされています。 設定に応じて、いずれかまたは両方をインストールします。

- **PowerShell のパス**: [PowerShell 7](https://learn.microsoft.com/ja-jp/powershell/scripting/install/installing-powershell) 以降および [Microsoft Graph PowerShell SDK](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation)。 `Install-Module Microsoft.Graph.Applications -Scope CurrentUser -Force` を使用してインストールします。
- **Python のパス**: [Python](https://www.python.org/downloads/) 3.8 以降 (`azure-identity` と `requests` を含む)。 `pip install azure-identity requests` を使用してインストールします。

#### 必要なアカウントとアクセス許可

- 次のいずれかのロールを持つ **Microsoft Entra テナント**へのアクセス。
    - [エージェント ID 開発者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-developer)は、エージェント ID のブループリントとエージェント ID を作成します。 エージェント ID ブループリントの所有者は、エージェント ID ロールなしで、そのブループリントのエージェント ID を作成できます。
    - [Agent ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-administrator)は、Agent ID リソースに対する完全な管理アクセス権を持ちます。

注

エージェント ID ブループリントまたはエージェント ID ブループリント プリンシパルの所有者は、Microsoft Entra エージェント IDロールなしで、そのブループリントのエージェント ID を作成できます。 マネージド フリートの作成時には、作成者がブループリントとそれに関連付けられたプリンシパルの所有者として割り当てられます。 プログラムによる作成を行う場合は、手順の所有者指定を厳密に従います。 単一インスタンスのブループリントにはブループリント プリンシパルがありません。

- **アクセス許可付与の追加ロール:**
    - [特権ロールの管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)は、Microsoft Graph アプリケーションのアクセス許可を付与します。
    - Microsoft Graph のアクセス許可を付与する[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)または[アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator)。

#### 必要なMicrosoft Graphアクセス許可

使用するクライアント (PowerShell またはカスタム アプリの登録) は、次の委任されたアクセス許可で承認されている必要があります。

| 許可 | Purpose |
| --- | --- |
| `AgentIdentityBlueprint.Create` | 新しいエージェント ID ブループリントを作成する |
| `AgentIdentityBlueprint.ReadWrite.All` | ブループリントのプロパティ (識別子 URI、スコープ、資格情報) の読み取りと更新 |
| `AgentIdentityBlueprintPrincipal.Create` | ブループリントのサービス プリンシパルを生成する |
| `AgentIdentity.Create.All` | ブループリントの下にエージェント ID を作成する |
| `AgentIdentity.ReadWrite.All` | エージェント ID の読み取りと更新 |
| `Application.ReadWrite.All` | アプリケーション オブジェクトのブループリント CRUD |
| `AppRoleAssignment.ReadWrite.All` | エージェント ID にアプリケーションのアクセス許可を付与する |
| `DelegatedPermissionGrant.ReadWrite.All` | エージェント ID に委任されたアクセス許可を付与する |
| `User.Read` | サインインしているユーザーのプロファイルを読み取る (スポンサー割り当て用) |

Important

**`DefaultAzureCredential`およびAzure CLIトークンは、エージェント ID API では機能しません。** Azure CLIトークンには、`Directory.AccessAsUser.All`が含まれます。エージェント ID API は 403 エラーで拒否します。 `Connect-MgGraph` を、明示的な委任スコープ (PowerShell) または `client_credentials` を使用する専用のアプリ登録 (Python) とともに使用します。 エージェント ID のプロビジョニングには `az login` トークンを使用しないでください。

#### 必要なエージェント コード (省略可能)

エージェント ID が必要な作業エージェント プロジェクト (Python、Node.js、または.NET) が既にある場合は、プロジェクト ディレクトリを使用できます。 まだお持ちでない場合でも、ブループリントのセットアップを個別に完了できます。

### 概要

AI ガイド付きセットアップでは、スキルが使用されます。これは、すべての手順と検証チェックを含む 1 つの命令ファイルです。 スキルには、次の 2 つの方法のいずれかでアクセスできます。

- **GitHub Copilot for Azure 拡張機能を使用して**（推奨）: [GitHub Copilot for Azure VS Code 拡張機能](https://learn.microsoft.com/ja-jp/azure/developer/github-copilot-azure/introduction)をインストールします。 Microsoft Entra エージェント ID スキルは、Copilot Chatでのエージェント ID の設定について質問すると自動的にアクティブになります。
- **GitHubから直接**: Copilot Chat プロンプトで参照して、スタンドアロンの[Microsoft Entra エージェント ID スキル](https://github.com/microsoft/GitHub-Copilot-for-Azure/blob/main/plugins/azure-skills/skills/entra-agent-id/SKILL.md)を使用します。

#### 手順 1: VS Code でプロジェクトを開く

Visual Studio Codeでエージェント プロジェクト ディレクトリ (または任意の作業ディレクトリ) を開きます。

#### 手順 2: エージェント モードで GitHub Copilot Chatを開く

GitHub Copilot Chat パネルを開き、**Agent モード**に切り替えます。 エージェント モードを使用すると、GitHub Copilotターミナル コマンドの実行、ファイルの読み取り、環境との対話を行うことができます。これは、AI ガイド付きセットアップで必要になります。

Important

**エージェント モード**を使用する必要があります ([要求] モードまたは [編集] モードではありません)。 AIガイドのセットアップは、端末コマンドを実行し、環境とやり取りする能力を必要とします。

#### 手順 3: ガイド付きセットアップを開始する

Azure拡張機能のGitHub Copilotがインストールされている場合は、エージェント ID を設定するようにCopilotに依頼してください。 例えば次が挙げられます。

```text
@azure Use the Agent ID Skill to set up an agent identity blueprint and create agent identities for my project using Microsoft Entra Agent ID.
```

拡張機能がない場合は、GitHubからスキルを直接参照します。

```text
Follow the steps in https://github.com/microsoft/GitHub-Copilot-for-Azure/blob/main/plugins/azure-skills/skills/entra-agent-id/SKILL.md
```

AI エージェントがスキルを読み取り、ガイド付きセットアップを開始します。 これは、次の手順を順番に実行します。

1. **前提条件の検証**: Microsoft Entraロールを確認し、必要なツール (Microsoft Graph モジュールを含む PowerShell、または `azure-identity` でPython) がインストールされていることを検証します。
2. **認証**: 必要なスコープを使用してMicrosoft Graphに接続します。 PowerShell の場合、スキルは明示的に委任されたスコープを持つ `Connect-MgGraph` を使用します。 Pythonでは、クライアント資格情報を使用した専用アプリの登録が使用されます。
3. **エージェント ID ブループリントの作成**: 表示名を収集し、スポンサー (ユーザー) を識別し、型指定されたエンドポイント (`/applications/microsoft.graph.agentIdentityBlueprint`) を使用してブループリントを作成し、 `appId`を記録します。
4. **資格情報の構成**: マネージド ID を持つフェデレーション ID 資格情報 (運用環境の場合) またはクライアント シークレット (ローカル開発/テスト用) をブループリントに追加します。
5. **識別子 URI とスコープの構成**: `identifierUris` を `api://{appId}` に設定し、エージェント間およびユーザー間通信用の OAuth2 アクセス許可スコープを作成します。
6. **ブループリント プリンシパルを作成**する: 型指定されたエンドポイントを使用してブループリントのサービス プリンシパルを作成します (プリンシパルは自動作成 **されないため** 、明示的に行う必要があります)。
7. **エージェント ID の作成**: ブループリントの下に 1 つ以上のエージェント ID サービス プリンシパルを作成します。

エージェントがスキルを読み取ると、拡張機能やその他のツールをインストールするように求められる場合があります。 プロンプトに従って、環境の準備ができていることを確認します。

#### ステップ4:プロンプトに応答する

AIエージェントは特定のポイントで一時停止し、あなたから入力を収集します:

- **表示名**: エージェント ID ブループリントの表示名 ("Contoso Budget Agent" など)。
- **スポンサー**: エージェントの責任を負うユーザーまたはグループ。 既定値は、現在サインインしているユーザーです。
- **所有者**: ブループリントに技術的な変更を加えることができるユーザーまたはサービス プリンシパル。 省略可能ですが推奨されます。
- **資格情報の種類**: マネージド ID (運用環境に推奨) を使用するか、証明書またはクライアント シークレット (ローカル開発用) を使用するか。
- **エージェント ID の数**: このブループリントの下に作成するエージェント ID の数。
- **派生値の確認**: リソースが作成される前に、自動生成された名前と URI を確認します。

ヒント

AI エージェントは、構成入力を要求するときに、Microsoft Entra テナントからの実際の値を例として示します。 提案を受け入れるか、自分の価値観を提示するかのどちらかです。

#### 手順 5: プロビジョニングとランタイムを個別に確認する

セットアップが完了すると、AI エージェントはリソースを確認する方法について説明します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com/)に少なくとも [Agent ID Developer](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-developer) としてサインインします。
2. **Entra ID**&gt;**エージェント**&gt;**エージェントのブループリント**に移動して該当するブループリントを見つけ、**エージェント ID**に移動してその子 ID を検索します。
3. ブループリントの認証情報、識別子 URI、およびスコープを確認します。 表示名だけでなく、返されるオブジェクトの種類と親リレーションシップを確認します。 フリート ブループリント プリンシパルが存在することを確認します。
4. ご使用の言語とアクセス シナリオ向けの [フリート ランタイム チュートリアル](https://learn.microsoft.com/ja-jp/entra/agent-id/plan-agent-fleet) に進みます。 目的のエージェントのトークンを取得し、ターゲット API に対して承認された呼び出しを行います。 プロビジョニングされたオブジェクト、コンパイル済みアプリケーション、または発行されたトークンだけでは、API 操作が機能することを保証するものではありません。

### AIガイド付きセットアップがカバーしていること

アシスタントの提案されたプロビジョニング手順を確認するには、次のソース手順を使用します。

| Stage | 何が起きるか | 関連ドキュメント |
| --- | --- | --- |
| 前提条件 | Microsoft Entraロール、PowerShell モジュール、および Graph のアクセス許可を検証します | [ブループリントの作成: 前提条件](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#prerequisites) |
| 環境のセットアップ | 正しいスコープでMicrosoft Graphに接続します | [ブループリントを作成する: 環境を準備する](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#prepare-your-environment) |
| ブループリントの作成 | スポンサーと所有者を使用してエージェント ID ブループリントを作成します | [ブループリントを作成する](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#create-an-agent-identity-blueprint-1) |
| 資格情報の構成 | マネージド ID FIC またはクライアント シークレットをブループリントに追加します | [資格情報を構成する](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#configure-credentials-for-the-agent-identity-blueprint) |
| スコープの構成 | 識別子 URI と OAuth2 アクセス許可スコープを設定します | [識別子 URI とスコープを構成する](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#configure-identifier-uri-and-scope) |
| プリンシパルの作成 | エージェント ID の設計原則（サービス プリンシパル）を作成します | [エージェント ブループリント プリンシパルを作成する](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#create-an-agent-blueprint-principal) |
| エージェントのアイデンティティ | ブループリントに基づいてエージェント ID サービス プリンシパルを作成します | [エージェント ID の作成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-delete-agent-identities) |

注

AI ガイド付きセットアップでは、エージェント ID をエージェントのコードに統合する必要性は置き換わりません。 エージェントが [トークンを取得](https://learn.microsoft.com/ja-jp/entra/agent-id/create-delete-agent-identities#get-an-access-token-using-agent-identity-blueprint) し、そのエージェント ID を使用して操作を実行する方法を理解する必要があります。 ガイド付きセットアップでは、エージェント コードで使用される ID インフラストラクチャが作成されます。

### 一般的なプロビジョニングの落とし穴

生成されたコマンドを確認するとき、または障害から回復するときに、これらの要件を確認します。 アシスタントがすべての前提条件を検出したり、承認拒否を解決したりするとは想定しないでください。

#### OData-Version ヘッダーが必要です

すべてのエージェント ID API 呼び出しには、 `OData-Version: 4.0` ヘッダーが必要です。 このヘッダーを省略すると、API によってエージェント ID ブループリントではなく標準アプリケーションが自動的に作成される可能性があります。 AI ガイド付きセットアップには、常にこのヘッダーが含まれます。 スキルでは、`/applications/microsoft.graph.agentIdentityBlueprint` プロパティを持つ生の`/applications`ではなく、型指定されたエンドポイント (`@odata.type` など) も使用して、この問題のリスクを軽減します。

#### ブループリントのプリンシパルは自動的に作成されません。

エージェント ID ブループリント (`POST /applications`) を作成しても、そのブループリント プリンシパル (サービス プリンシパル) は自動的には作成 **されません** 。 ブループリント プリンシパルがない場合、後続のすべてのエージェント ID の作成は次の場合に失敗します。

```
400: The Agent Blueprint Principal for the Agent Blueprint does not exist.
```

作成する前に、既存のプリンシパルを確認してください。 ブループリントの作成後に前回の実行が停止した場合は、記録されたブループリント `appId`を使用して、不足しているプリンシパルを作成します。 この要件は、単一インスタンスのブループリントではなく、このフリート ワークフローに適用されます。

#### スポンサーが必要です

スポンサーは必須であり、ユーザー、動的メンバーシップを持つグループ、または統合グループにすることができます。 ブループリントとエージェント ID の両方の作成には、 `sponsors@odata.bind` フィールドが必要です。 これを行わないと、次の情報が表示されます。

```
400: No sponsor specified. Please provide at least one sponsor.
```

AI ガイド付きセットアップでは、スポンサー割り当ての **ユーザー** オブジェクトのみを受け入れ、 `/users/{objectId}` URL 形式 ( `/directoryObjects/` や `/servicePrincipals/`ではなく) を使用します。 セットアップでは、現在のユーザーのオブジェクト ID が解決され、既定のスポンサーとして使用されます。 ブループリントのスポンサーとして [supported グループ](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-owners-sponsors-managers#sponsors)を割り当てるには、Microsoft Graph APIを直接使用します。

#### 再試行する前に認可を診断する

新しく取得したトークンに新しい同意が表示されるまでに時間がかかる場合がありますが、 `403 Forbidden` 応答だけでは伝達の遅延は証明されません。 まず、Graph のエラー コード、管理クライアント、テナント、付与されたスコープ、およびオペレーターの承認を調べます。 [エージェント ID のエラー コード](https://learn.microsoft.com/ja-jp/entra/agent-id/error-codes)を参照してください。

管理者が必要なアクセス許可を付与した場合は、少し待ってから、同じ明示的な管理クライアント ID、テナント、スコープで再接続し、 `Get-MgContext` 確認してから再試行してください。 有界再試行は、確認済みの一時的な条件に対してのみ使用します。 拒否が続く場合は、状態、エラー コード、および要求 ID を停止して保持します。再試行を自動的に使い果たしたり、アクセス許可を広げたりしないでください。

#### エージェント ID にパスワード資格情報を設定できない

エージェント ID は、アプリケーション オブジェクトをバッキングしないサービス プリンシパルです。 エージェント ID に `passwordCredential` を直接追加しようとすると、次の結果が得られます。

```
PropertyNotCompatibleWithAgentIdentity
```

資格情報は、個々のエージェント ID ではなく、 **ブループリント**で構成する必要があります。 マネージド ID フェデレーション (推奨) を使用するか、ブループリントにシークレット/証明書を追加し、エージェント ID は偽装によって資格情報を継承します。

#### 識別子 URI は明示的に設定する必要があります

ブループリントの `identifierUris` フィールドは、既定では設定されていません。 そうしないと、OAuth2 スコープ `api://{appId}/.default` は解決されず、エージェントのトークンの取得は失敗します。 AI ガイド付きセットアップでは、スコープのセットアップ手順の一部として常にこの値が構成されます。

#### ブループリントのフェデレーション ID 資格情報のパス

マネージド ID フェデレーション用のフェデレーション ID 資格情報 (FIC) を追加する場合は、エージェント固有の API パスを使用する必要があります。

```
POST /applications/{blueprint-obj-id}/microsoft.graph.agentIdentityBlueprint/federatedIdentityCredentials
```

[エージェント ID ブループリントの資格情報の構成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#configure-credentials-for-the-agent-identity-blueprint)で、サポートされている要求を使用します。 プレースホルダーはブループリントのオブジェクト ID であり、クライアント ID ではありません。 要求の OData ヘッダーを保持し、資格情報の発行者、対象者、受信者がホストの識別情報と一致していることを確認してください。

#### トークン発行者はエンドポイントのバージョンによって異なります

エージェント バックエンドでトークンを検証する場合は、次のバリエーションに注意してください。

- v1.0 トークンは発行者`https://sts.windows.net/{tenant-id}/`を使用します
- v2.0 トークンは発行者 `https://login.microsoftonline.com/{tenant-id}/v2.0` を使用する

リソース API でサポートされているトークン検証ライブラリと、そのリソース API が想定するトークン バージョンのメタデータ構成を使用します。 両方の発行者文字列を許可したり、発行者の検証を無効にして障害を乗り越えたりしないでください。 [ダウンストリーム API でエージェント トークンを検証する](https://learn.microsoft.com/ja-jp/entra/agent-id/how-to-validate-agent-tokens-downstream-api)を参照してください。

### Troubleshooting

#### AIエージェントはターミナルコマンドを実行しません

AI エージェントがコマンドを記述しても実行しない場合は、GitHub Copilot Chat で **Agent モード**を使用していることを確認します。 AskモードとEditモードには端末アクセスがありません。

#### AIエージェントは検証ステップをスキップします

スキルは、強制メカニズムではなく、指示を提供します。 アシスタントがステップをスキップした場合は、さらに変更する前に停止し、不足している根拠の提示を求めます。 例えば次が挙げられます。

```text
Please start from Step 1 in the setup instructions and work through each step in order.
```

#### Graph コマンドが 403-Forbidden で失敗する

403 エラーの最も一般的な原因:

- **Azure CLIまたは`DefaultAzureCredential` トークンの使用**: Azure CLI トークンには、エージェント ID API が完全に拒否する`Directory.AccessAsUser.All`が含まれます。 明示的に委任されたスコープで `Connect-MgGraph` を使用するか、 `client_credentials`での専用アプリの登録を使用します。 前提条件の 認証の警告 を参照してください。
- **最近のアクセス許可の変更**: 同意とオペレーターの承認を確認した後、しばらく待ってから、同じ管理クライアントとテナントを使用してトークンを再取得します。 すべての拒否を伝播として分類しないでください。
- **管理者の同意がない**: 必要なアクセス許可に対して、クライアント アプリの &gt; の [アプリの登録](https://entra.microsoft.com/)&gt;**API permissions** で管理者の同意が付与されていることを確認します。

#### ブループリントの作成は成功しますが、標準アプリケーションが返されます

この結果は、 `OData-Version: 4.0` ヘッダーが見つからない場合に発生します。 この問題を回避するには、`/applications/microsoft.graph.agentIdentityBlueprint`で生の`/applications`ではなく、型指定されたエンドポイント (`@odata.type`) を使用します。

#### エージェント ID の作成が "ブループリント プリンシパルが存在しない" で失敗する

ブループリントの後に、ブループリント プリンシパルは別の手順として作成する必要があります。 走れ

```http
POST https://graph.microsoft.com/v1.0/servicePrincipals/microsoft.graph.agentIdentityBlueprintPrincipal
OData-Version: 4.0
Content-Type: application/json

{
  "appId": "<your-blueprint-app-id>"
}
```

#### 資格情報の有効期間ポリシー エラー

テナントには、クライアント シークレットの最大有効期間を制限する資格情報ライフサイクル ポリシーがある場合があります。 パスワードを追加するときに資格情報の有効期間に関するエラーが発生した場合は、組織のポリシーに合わせて `endDateTime` の値を減らします。

#### 構成値を変更する必要がある

セットアップ後に構成値を変更する必要がある場合は、次のことができます。

- 既存のオブジェクトを検査し、必要な更新のみを要求します。 セットアップを再実行する前に、インストールされているスキルが再利用するリソースと作成するリソースを確認します。
- Microsoft Graph PowerShell を使用して、`PATCH` 要求で特定のプロパティを更新します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-id-creation-channels"} -->
## エージェント ID はどのように作成されますか?

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-id-creation-channels
- Summary: Microsoft Entra エージェント ID ブループリント、エージェント ID、エージェントのユーザー アカウントを作成する方法と、テナントへの導入を監視および制御する方法について説明します。

ID およびアクセス管理とセキュリティで作業する管理者は、AI エージェント ID をテナントに追加する方法、追加方法、およびそこにいるときに行う操作を明確に把握する必要があります。 この記事では、Microsoft Entra テナントでエージェント ID を作成できるさまざまなチャネル、各チャネルに必要なロールとアクセス許可、およびエージェント ID の作成を監視および制御するための戦略について説明します。

### 作成チャネルの概要

**エージェント ID ブループリント**は、複数のチャネルを介してテナントに入ることができます。 各チャネルは、異なる監視ポイントと制御ポイントを意味します。

| チャネル | 一般的なアクター | 制御は次の方法で行うことができます。 |
| --- | --- | --- |
| \*Microsoft Entra 管理センター/Azureポータル | 開発者、管理者 | ロールの割り当て |
| Microsoft Graph API | 自動化、DevOps パイプライン、統合サービス | Microsoft Graph のアクセス許可の付与 |
| CLI、PowerShell、コードとしてのインフラストラクチャ | DevOps、管理者 | ロールの割り当て |
| \*Microsoft製品の統合 | Microsoft エージェント プラットフォームのユーザー | 各製品の管理コントロール |
| \*Microsoft Entra ID同意エクスペリエンス | 従業員、組織のメンバー | アプリの同意ポリシー |

- マネージド エクスペリエンス チャネルを示します

フリート ブループリントの場合、マネージド作成エクスペリエンスでは、テナントに **エージェント ID ブループリント プリンシパル** も作成されます。 管理者は、このプリンシパルに、エージェント ID とエージェントのユーザー アカウントを作成するためのアクセス許可を付与できます。 Microsoft Graphまたはそのプリンシパルをプロビジョニングしないツールを使用してフリート ブループリントを直接作成する場合は、[そのプリンシパルを明示的に作成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#create-an-agent-blueprint-principal)します。 [クラウドとローカル エージェントのプロビジョニング手順](https://learn.microsoft.com/ja-jp/entra/agent-id/create-single-instance-agent)では、ブループリント プリンシパルは使用されません。

前の表に示したチャネルに加えて、テナント内にエージェント ID ブループリント プリンシパルを持つシステムは、エージェント ID とエージェントのユーザー アカウント作成のチャネルになります。

| チャネル | 一般的なアクター | 制御は次の方法で行うことができます。 |
| --- | --- | --- |
| エージェント ID ブループリント プリンシパル | テナントに追加されたMicrosoft構築済みエージェントと非Microsoft エージェント | Microsoft Entra アプリケーションのアクセス許可 |

以下のセクションでは、これらの各チャネルについて詳しく説明します。

### エージェント ID 作成ワークフロー

次の表では、前のセクションで説明したチャネルのいずれかを使用して、エージェント ID をテナントに追加する方法の 3 つの例を示します。

| - | コピロットスタジオに組み込まれています | 開発者によるビルド | Microsoft 以外で作成された |
| --- | --- | --- | --- |
| **エージェントのブループリントのソース** | Copilot Studio が有効になっているときに自動的に追加される | Microsoft Entra 管理センターを使用して開発者が作成する | 従業員がエージェントに同意したときに追加されました |
| **エージェントの作成者** | Copilot Studio の従業員 | コードを使ってエージェント ブループリントを利用する開発者 | Microsoft 以外のエージェント (購入/同意後) |
| **ID の作成** | Copilot Studio がテナントに ID を作成する | Microsoft Graph を使用して ID を作成するコード | エージェントが Microsoft Graph を使用して ID を作成する |

### Microsoft Entra 管理センター、Microsoft Graph、CLI ツール

開発者や組織の他のメンバーには、Microsoft Entra 管理センター、Azure portal、Microsoft Graph PowerShell/CLI、Bicep/ARM テンプレート、およびその他のツールを使用して、エージェント ID ブループリントを作成する権限を付与できます。 これらのツールはすべて、Microsoft Graph API を呼び出すことによってエージェント ID ブループリントを作成します。

これらのツールを使用してエージェント ID ブループリントを作成するには、次のいずれかのアクセス許可が必要です。

| シナリオ | 権限が必要です |
| --- | --- |
| ユーザーが Microsoft Entra 管理センター (CLI) を使用してブループリントを作成する | ユーザーには、 **エージェント ID の開発者** ロールまたは **エージェント ID 管理者ロールが** 割り当てられている必要があります。 |
| クライアントは、委任されたアクセス許可を使用して Microsoft Graph を使用してブループリントを作成します | ユーザーには、前の行で説明したロールが必要です。 クライアントには *、少なくとも***AgentIdentityBlueprint.Create** の委任されたアクセス許可が付与されている必要があります。 |
| クライアントは、アプリケーションのアクセス許可を使用して Microsoft Graph を使用してブループリントを作成します | クライアントには **AgentIdentityBlueprint.Create** アプリケーションのアクセス許可が付与されている必要があります。 |

これらのツールを使用してエージェント ID を作成するには、次のいずれかのアクセス許可が必要です。

| シナリオ | 権限が必要です |
| --- | --- |
| ユーザーは、Microsoft Entra 管理センター、Microsoft Graph、または PowerShell/CLI を使用してエージェント ID を作成します | ユーザーには、 **エージェント ID 開発者**、 **エージェント ID 管理者**、または **AI 管理者** ロールが割り当てられている必要があります。 |
| クライアントは、委任されたアクセス許可を使用して、Microsoft Graphを使用してエージェント ID を作成します | ユーザーには **エージェント ID 管理者** ロールが割り当てられている必要があります。 クライアントには **AgentIdentity.Create.All** または **AgentIdentity.ReadWrite.All** の委任されたアクセス許可が付与されている必要があります。 |
| クライアントは、委任されたアクセス許可を使用して、Microsoft Graphを使用してエージェント ID を作成します | ユーザーは、エージェント ID ブループリントまたはエージェント ID ブループリント プリンシパルの **所有者** である必要があります (いつでも追加された所有者には、このアクセス許可があります)。 クライアントには **、AgentIdentity.Create.All**、 **AgentIdentity.ReadWrite.All**、または **AgentIdentity.ReadWrite.ManagedBy** の委任されたアクセス許可が付与されている必要があります。 エージェント ID ロールは必要ありません。 |
| クライアントは、アプリケーションのアクセス許可を使用して、Microsoft Graphを使用してエージェント ID を作成します | クライアントには **AgentIdentity.Create.All** アプリケーションのアクセス許可が付与されている必要があります。 |

これらのツールを使用してエージェントのユーザー アカウントを作成するには、次のいずれかのアクセス許可が必要です。

| シナリオ | 権限が必要です |
| --- | --- |
| ユーザーは、Microsoft Entra 管理センター、Microsoft Graph、または PowerShell/CLI を使用してエージェントのユーザー アカウントを作成します | ユーザーには、 **エージェント ID 管理者** ロールまたは **ユーザー管理者ロールが** 割り当てられている必要があります。 |
| クライアントは、委任されたアクセス許可を使用して、Microsoft Graphを使用してエージェントのユーザー アカウントを作成します | ユーザーには、前の行で指定されたロールが必要です。 クライアントには **AgentIdUser.ReadWrite.All** の委任されたアクセス許可が付与されている必要があります。 |
| クライアントは、アプリケーションのアクセス許可を使用して、Microsoft Graphを使用してエージェントのユーザー アカウントを作成します | クライアントには **AgentIdUser.ReadWrite.All** アプリケーションのアクセス許可が付与されている必要があります。 |

管理者は、前の表のアクセス許可が割り当てられているユーザーとクライアントを制限することで、これらのチャネルを介してエージェント ID の作成を制御できます。 詳細については、「 [エージェント ID のアクセス許可のリファレンス」を参照してください](https://learn.microsoft.com/ja-jp/entra/agent-id/authorization-agent-id#microsoft-graph-permissions-for-agent-ids)。

### Microsoft 製品の統合

従業員は、多くの Microsoft 製品を介してエージェントを作成できます。 これらの製品は Microsoft Entra Agent ID プラットフォームと統合されており、テナントにエージェント ID ブループリント、エージェント ID、エージェントのユーザー アカウントを作成できます。 Microsoft Entra エージェント ID と統合された Microsoft 製品は次のとおりです。

| 製品 | ドキュメント |
| --- | --- |
| Microsoft Copilot Studio | [Copilot Studio ドキュメント](https://learn.microsoft.com/ja-jp/microsoft-copilot-studio/fundamentals-what-is-copilot-studio) |
| Microsoft Security Copilot | [Security Copilot ドキュメント](https://learn.microsoft.com/ja-jp/copilot/security/microsoft-security-copilot) |
| Azure AI Foundry | [Azure AI Foundryドキュメント](https://learn.microsoft.com/ja-jp/azure/ai-foundry/what-is-azure-ai-foundry) |

管理者は、それぞれの製品の管理ツールを使用して、これらのチャネルを介してエージェント ID の作成を制御できます。

### Microsoft Entra ID 同意エクスペリエンス

ユーザーがサード パーティのエージェントに初めてサインインすると、Microsoft Entra ID サインイン エクスペリエンスによってユーザーに "同意" ページが表示されます。 同意ページでは、従業員がテナントにエージェントを追加でき、その結果、エージェント ID テンプレートのプリンシパルが作成されます。

### エージェント ID ブループリント プリンシパル

エージェント ID ブループリント プリンシパルは、管理者が対応するアクセス許可を付与するまで、エージェント ID またはエージェントのユーザー アカウントを作成できません。 付与されると、プリンシパルは、作成した ID を更新および削除することもできます。 次の表では、これらのプリンシパルに付与できるアクセス許可について説明します。

| エンティティ | 許可 | コメント |
| --- | --- | --- |
| エージェント識別子 | `AgentIdentity.CreateAsManager` (アプリケーションのアクセス許可) | Microsoft Entra ID 管理者は、エージェント ID ブループリント プリンシパルにこのアクセス許可を付与する必要があります。 付与されると、プリンシパルはエージェント ID を作成し、作成したエージェント ID を更新および削除できます。 権限は取り消すことができます。 プリンシパルは、最大 250 個のエージェント ID の作成に制限されます。 |
| エージェントのユーザー アカウント | `AgentIdUser.ReadWrite.IdentityParentedBy` (アプリケーションのアクセス許可) | Microsoft Entra ID 管理者は、エージェント ID ブループリント プリンシパルにこのアクセス許可を付与する必要があります。 付与されると、プリンシパルはエージェントのユーザー アカウントを作成し、作成したすべてのユーザーを更新および削除できます。 権限は取り消すことができます。 |

管理者は、これらのアクセス許可を受け取るエージェント ID ブループリント プリンシパルを選択することで、このチャネルを介してエージェント ID の作成を制御します。 これらのアクセス許可の詳細については、「 [エージェント ID のアクセス許可のリファレンス」を参照してください](https://learn.microsoft.com/ja-jp/entra/agent-id/authorization-agent-id)。

### エージェント ID の作成の監査と監視

すべてのエージェント ID の作成は、Microsoft Entra 監査ログに記録されます。 監査ログを使用して、エージェント ID ブループリント、エージェント ID ブループリント プリンシパル、エージェント ID、またはエージェントのユーザー アカウントの作成に使用されたチャネルを特定できます。

| 目標 | 実装方法 | ツール/ソース |
| --- | --- | --- |
| 新しいエージェント ID の作成を検出する | エージェント ID オブジェクトの種類/作成操作に対する監査イベントのフィルター処理をサブスクライブする | [Microsoft Entra 監査ログ](https://learn.microsoft.com/ja-jp/entra/agent-id/sign-in-audit-logs-agents) |
| すべてのエージェント ID のインベントリ | Microsoft Graph API を使用して、オブジェクトの種類ごとにすべてのエージェント ID オブジェクトに対してクエリを実行します。 | Microsoft Graph のドキュメント |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-identities"} -->
## Microsoft Entraでのエージェント ID の概要

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-identities
- Summary: エンタープライズ環境での AI エージェントのセキュリティで保護された認証と承認を可能にする、Microsoft Entra IDの特殊な ID コンストラクトのエージェント ID について説明します。

エージェント アイデンティティは、Microsoft Entra IDの特殊なサービスプリンシパルです。 そのブループリントには、認証設定が定義されており、クライアントの資格情報が格納されています。 マルチ インスタンス モードでは、ブループリントはその子エージェントの ID を偽装します。 単一インスタンス モードでは、ブループリントとエージェント ID は OAuth クライアント ID を共有し、エージェント ID はトークンを直接要求します。

エージェントは、自律作業のアプリケーション トークンまたはサインインしているユーザーの委任されたトークンを要求できます。 パブリック クライアントは、資格情報を送信しません。 どちらの場合も、エージェントがリソースにアクセスする前にアクセス許可を付与する必要があります。

エージェント ID は、次の用途に使用できます。

- Microsoft Entra IDからエージェント トークンを要求します。 アクセス トークンのサブジェクトはエージェント ID です。
- Microsoft Entra IDによって発行された受信アクセス トークンを受信します。 アクセス トークンの対象ユーザーはエージェント ID です。
- 認証されたユーザーのMicrosoft Entra IDからユーザー トークンを要求します。 トークンのサブジェクトはユーザーですが、アクターはエージェント ID です。

### エージェント ID の構造

AI エージェントによって使用されるアカウントは、 **エージェント ID** と呼ばれます。 一般的なユーザー アカウントと同様に、エージェント ID にはいくつかの重要なコンポーネントがあります。

[Image: エージェント ID の図を示す図。]

- **識別子**。 各エージェント ID には、`id`などの`aaaaaaaa-1111-2222-3333-bbbbbbbbbb` (オブジェクト ID とも呼ばれます) があります。 Microsoft Entraは、`id`を生成し、Microsoft Entra テナント内のアカウントを一意に識別します。
- **資格情報**。 資格情報は、エージェント ID ではなくブループリントで設定されます。 マルチ インスタンスの IDで はブループリントによるなりすましが行われますが、単一インスタンスの機密クライアントでは、ブループリントの資格情報を直接使用します。
- **表示名**. エージェント ID の表示名は、Microsoft Entra 管理センター、Azure ポータル、Teams、Outlookなど、多くのエクスペリエンスで表示されます。 これはエージェントのわかりやすい名前であり、変更できます。
- **スポンサー**。 エージェント ID にはスポンサーを設定できます。このスポンサーは、エージェントの責任を負う人間のユーザーまたはグループを記録します。 このスポンサーは、セキュリティ インシデントが発生した場合に人間に連絡するなど、さまざまな目的で使用されます。
- **ブループリント**。 すべてのエージェント ID は、エージェント ID ブループリントと呼ばれる再利用可能なテンプレートから作成されます。 エージェント ID ブループリントは、エージェントの種類を確立し、共通の種類のすべてのエージェント ID で共有されるメタデータを記録します。
- **エージェントのユーザー アカウント (省略可能)。** 一部のエージェントは、認証にMicrosoft Entraユーザー アカウントを厳密に使用する必要があるシステムへのアクセスを必要とします。 このような場合、エージェントには、エージェントのユーザー アカウントと呼ばれる 2 つ目 **のアカウント**を指定できます。 この 2 つ目のアカウントは、AI エージェントとして装飾されたMicrosoft Entra テナント内のユーザー アカウントです。 エージェント ID とは異なる `id` がありますが、エージェント ID とそのエージェントのユーザー アカウントの間には常に 1 対 1 のリレーションシップが確立されます。

これらは、セキュリティで保護された認証と承認を有効にするエージェント ID の基本的なコンポーネントです。 エージェント ID の完全なオブジェクト スキーマについては、Microsoft Graphリファレンス ドキュメントを参照してください。

### エージェント ID の承認

エージェント ID は、AI エージェントがさまざまなシステムに対して認証するために使用するプライマリ アカウントです。 そのオブジェクト ID はディレクトリ オブジェクトを識別するものであり、そのアプリケーション (クライアント) ID は OAuth 要求においてそのオブジェクトを識別するものです。 単一インスタンスのエージェント ID はブループリントのクライアント ID を共有しますが、個別のオブジェクト ID を持ちます。 Microsoft Graph要求では、ある識別子を別の識別子に置き換えないでください。

人間のユーザーとは異なり、AI エージェントは認証にパスワード、ショート メッセージ サービス (SMS)、パスキー、または認証アプリを使用しません。 マルチインスタンスのエージェント ID の場合、ブループリントは認証を行い、エージェント ID がクライアント アサーションとして使用する偽装トークンを提供します。 資格情報は、エージェント ID ではなくブループリント上に存在します。 ブループリントに含まれる資格情報の種類は次のとおりです:

- フェデレーションアイデンティティ資格情報
- 証明書/暗号化キー
- クライアント シークレット

単一インスタンスの機密クライアントは、共有クライアント ID とブループリントで構成された資格情報を使用して直接認証します。 パブリック クライアントは、代わりに PKCE とクライアント資格情報を持たない承認コード フローを使用します。 要求と同意の要件については、「 [単一インスタンス エージェント ID の認証](https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-single-instance-agent)」を参照してください。

エージェントのアイデンティティは、作成されたMicrosoft Entra テナントでのみトークンを発行されます。 他のテナントのリソースや API にアクセスすることはできません。

Note

エージェント ID はシングルテナントですが、エージェント ID ブループリントはマルチテナントとして構成できます。 マルチテナント ブループリントを発行して他のテナントに追加し、そこでテナントローカル エージェント ID を作成できます。 エージェントのID自体は常にシングルテナントのままです。

### ブループリント: エージェント ID の一貫性のあるセキュリティ

エージェント ID の主な特徴は、すべてのエージェント ID が、エージェント ID ブループリントと呼ばれる再利用可能なテンプレートから作成されるということです。 ブループリントは、エージェントの "種類" を確立し、共通の種類のすべてのエージェント ID で共有されるメタデータを記録します。

[Image: エージェント ID とエージェント ID ブループリントの関係を示す図。]

ある組織が "Sales Assistant Agent" という AI エージェントを使用しているとします。エージェントが購入されているか、社内に組み込まれているかにかかわらず、エージェント ID ブループリントが組織の Microsoft Entra テナントに追加されます。 ブループリントは、次の情報をキャプチャします。

- ブループリントの名前 ("Sales Assistant Agent" など)
- ブループリントを発行した組織 ("Contoso" など)
- エージェントが提供する可能性があるロール ("営業マネージャー" や "営業担当者" など)
- エージェントに付与される Microsoft Graph アクセス許可 ("サインイン中のユーザーの予定表を読むこと" など)

組織内の多くの営業チームが AI エージェントをデプロイします。 北米販売用にエージェントがデプロイされます。 もう 1 つは南アメリカの販売に展開されています。 1 つはエンタープライズ販売用、1 つは中小企業用、もう 1 つはスタートアップ用です。 作成すると、これらの各エージェントにエージェント ID が付与されます。 各エージェントは、認証にエージェント ID を使用してタスクの実行と実行を開始します。

各エージェント ID は同じエージェント ID ブループリントを使用して作成されるため、すべてのエージェントがMicrosoft Entra 管理センターに "Sales Assistant Agents" として表示されます。 この機能を使用すると、Microsoft Entra管理者は次のようなアクションを実行できます。

- すべてのセールス アシスタント エージェントに条件付きアクセス ポリシーを適用します。
- すべての Sales Assistant エージェントを無効にします。
- すべての Sales Assistant エージェントのアクセス許可付与を取り消します。

エージェント ID ブループリントを使用すると、Microsoft Entra管理者は、ルールを設定し、エージェントの種類に基づいて操作を実行することで、エージェント ID を大規模にセキュリティで保護できます。 この機能により、組織内にデプロイされる各 AI エージェントの一貫したセキュリティが保証されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-lists"} -->
## テナント内のエージェント ID の表示とフィルター処理 - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-lists
- Summary: Microsoft Entra 管理センターにアクセスして、エージェント ID を表示およびフィルター処理します。 検索、フィルター、列のカスタマイズにより、テナントの監視を合理化します。

Microsoft Entra 管理センターでは、エージェント ID を表示およびフィルター処理するための一元化されたインターフェイスが提供されます。 これには、テナント内の特定のエージェントの識別情報を検索、フィルタリング、並べ替え、カスタマイズする機能が備わっています。

- エージェント ID ブループリント プリンシパルを表示および管理するには、[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-blueprint) を使用してエージェント ID ブループリントを表示および管理する方法に関するページを参照してください。
- ID なしでエージェント レジストリに登録されているエージェントを表示および管理するには、ID [なしでエージェント ID ブループリントを管理する](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agents-without-identity)方法に関するページを参照してください。

### 前提条件

Microsoft Entra テナント内のエージェント ID を表示するには、次のものが必要です。

- Microsoft Entraユーザー アカウント。 アカウントをまだお持ちでない場合は、 [無料でアカウントを作成](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)できます。 表示には管理者ロールは必要ありません。

Microsoft Entra テナントでエージェント ID を管理するには、次のものが必要です。

- エージェント ID 管理者またはクラウド アプリケーション管理者ロール。
- 上記のロールの有無にかかわらず、そのエージェント ID の所有者である場合は、エージェント ID を管理することもできます。

### エージェント ID の一覧を表示する

テナント内のエージェント ID を表示するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。
2. **Entra ID**&gt;**Agents**&gt;**Agent ids** に移動します。
3. 管理するエージェント ID を選択します。

このページには、組織内のすべてのエージェント ID の一覧が含まれています。 これには、 [サービス プリンシパルを使用するエージェント ID オブジェクト](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-identities) と [エージェントの両方が含まれます](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-service-principals)。

### エージェント ID を検索する

- エージェント ID を検索するには、検索ボックスに検索するエージェント ID の **名前** または **オブジェクト ID を** 入力します。
- **ブループリント アプリ ID** でエージェント ID を検索するには、**ブループリント アプリ ID** フィルターを追加します。 さまざまな条件に基づいてフィルターを使用して、一覧をさらに絞り込むことができます。

この一覧からエージェント ID を選択すると、次のような情報を表示できます。

- エージェント ID の概要を次に示します。
    - エージェント ID の名前、説明、ロゴ
    - そのエージェント ID の状態、および特定のエージェント ID を有効または無効にする機能
    - 親エージェント ID ブループリントへのリンク
- そのエージェント ID の所有者とスポンサーの一覧
- このエージェントの ID を通じて、エージェントがアクセスできるアクセス許可と Microsoft Entra のロール
- そのエージェント ID の監査ログとサインイン ログ

### 表示オプションを選択する

エージェント ID のビューをカスタマイズするには、フィルターを変更するか、エージェント ID ごとに表示する列を選択します。 既定では、すべての列が表示されるわけではありません。 使用可能なすべての列を表示し、表示されている列を編集するには、[ **列の選択** ] ボタンを選択します。 テーブル列とそのフィルター オプションは次のとおりです。

| 列名 | 説明 | 並べ替え可能 | フィルター可能 | 特記事項 |
| --- | --- | --- | --- | --- |
| **氏名** | エージェント ID の表示名 | ✓ | ✓ | プライマリ検索フィールド。クリックしてエージェント ID の詳細を表示する |
| **作成日** | エージェントが作成された日付 | ✓ | ✓ | "過去 N 日間" でフィルター処理する |
| **ステータス** | 現在の操作状態 (アクティブまたは無効) | ✓ | ✓ |  |
| **オブジェクト ID** | エージェント ID のユニーク識別子 | ✗ | ✓ |  |
| **アクセスの表示** | エージェント ID のアクセス許可への直接リンク | ✗ | ✗ | [アクセス許可] タブの [エージェントのアクセス] ウィンドウに移動します。 |
| **ブループリント アプリ ID** | このエージェント ID の「エージェント ID のブループリント」に対する一意の識別子 | ✗ | ✓ | [サービス プリンシパルを使用するエージェント](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-service-principals)の場合は空白になります |
| **所有者とスポンサー** | 特定のエージェント ID の所有者とスポンサーへの直接リンク | ✗ | ✗ |  |
| **エージェント ID を使用する** | このエージェントがエージェント ID オブジェクトを持っているか、サービス プリンシパルを利用しているかを表します。 | ✗ | ✗ | 答えが "はい" の場合は、エージェント ID オブジェクトが使用されます。 "いいえ" の場合、このエージェントはサービスプリンシパルを使用します |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-oauth-protocols"} -->
## エージェントの認証プロトコルを選択する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-oauth-protocols
- Summary: Microsoft Entra エージェント IDのローカル、ホステッド、委任、または自律エージェントの OAuth プロトコルを選択します。

適切な認証プロトコルは、エージェントが実行される場所と、リソースへのアクセスに使用される ID によって異なります。 次の質問から始めます。

1. エージェントは、ユーザーのデバイスまたはホストされているサービスで実行されますか?
2. エージェントは、サインインしているユーザーの代わりに機能しますか? それとも、それ自体または専用のエージェント ユーザー アカウントとして機能しますか?
3. サインインしているユーザーに対して機能する場合、エージェントはサインインを開始するか、別のアプリケーションからユーザー アクセス トークンを受け取りますか?

プロトコル要求を直接構築する代わりに、Microsoft Authentication Library (MSAL) またはサポートされている別の認証ライブラリを使用します。

Warnung

Microsoft は、これらのプロトコルを実装するには、Microsoft.Identity.Web や Microsoft Entra ID Auth SDK（サイドカー）ライブラリなどの承認済み SDK を使用することを推奨しています。 これらのプロトコルの手動実装は複雑でエラーが発生しやすく、SDK を使用すると、セキュリティとベスト プラクティスへの準拠が保証されます。

### プロトコルを選択する

| 利用シーン | 推奨プロトコル | アクセスの種類 | クライアントの種類 |
| --- | --- | --- | --- |
| ローカル エージェントがエンドポイント デバイス上で実行され、ユーザーのサインイン処理を行う | Code Exchange の証明キー (PKCE) を使用した認可コード フロー | 委任 | Public |
| ホストされるエージェントは、クライアント アプリケーションからユーザー アクセス トークンを受け取り、そのユーザーに対して別のサービスを呼び出します | On-Behalf-Of (OBO) フロー | 委任 | 機密 |
| ホストされたエージェントは、ユーザーなしで実行され、自身としてリソースにアクセスします | クライアント資格情報フロー。マルチインスタンス エージェント ID のブループリントによる偽装 | Application | 機密 |
| 自律エージェントには、ユーザーのみが使用できるメールボックスまたは別のリソースが必要です | エージェントのユーザー アカウントのなりすまし | エージェントのユーザー アカウントに割り当てられた委任されたアクセス許可 | 機密 |

複数の行が適用される場合は、動作モードごとに個別のトークン取得パスを使用します。 たとえば、ホストされるエージェントは、ユーザーによって開始された要求に OBO を使用し、ユーザー コンテキストのないスケジュールされた作業に対してアプリ専用アクセスを使用する場合があります。

ブループリントの [インスタンス モード](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint#instance-modes-preview) は、トークンの取得にも影響します。 単一インスタンスのエージェント ID (プレビュー) は、認証コード、更新、クライアント資格情報、OBO 要求に対して共有ブループリント クライアント ID を直接使用します。 ブループリント偽装の中間トークンは取得されません。 単一インスタンス モードは、ローカル クライアントまたはパブリック クライアントに限定されません。 概要と同意フローと SDK のチュートリアルへのリンクについては、[「単一インスタンス エージェント ID の認証」](https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-single-instance-agent)を参照してください。 プラットフォーム固有のチュートリアルから始める場合は、「[エージェントの統合パスの選択](https://learn.microsoft.com/ja-jp/entra/agent-id/choose-agent-integration-path)」を参照してください。

### ユーザーのサインイン処理を行うローカル エージェント

エージェントが次の場合に PKCE を使用して承認コード フローを選択します。

- デスクトップ、モバイル デバイス、またはその他のエンドポイントで実行されます。
- 対話型サインイン用のブラウザーを開くことができます。
- サインインしているユーザーで保護されたサービスにアクセスする。
- クライアント シークレット、証明書、またはフェデレーション ID 資格情報を安全に格納することはできません。

ローカル エージェントはパブリック クライアントです。 ユーザーを Microsoft ID プラットフォーム `/authorize` エンドポイントに送信し、登録されたリダイレクト URI で承認コードを受け取り、PKCE 検証ツールを使用してコードを引き換えます。 クライアント資格情報は表示されません。

登録済みのパブリック クライアント エージェント ID は、[単一インスタンス モード](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint#instance-modes-preview)を使用する必要があります。 すべてのインストールで同じクライアント ID が使用されます。デバイスごとにエージェント ID を作成しないでください。 ローカル エージェントは、クライアント ID の代わりに [クライアント ID のメタデータ ドキュメント (CIMD)](https://learn.microsoft.com/ja-jp/entra/agent-id/client-id-metadata-documents) URL を使用することもできます。

別のアプリケーションからユーザー アクセス トークンを受け取るホステッド エージェントには、このフローを使用しないでください。 代わりに OBO を使用してください。

実装とプロトコルの詳細については、次を参照してください。

- [Microsoft Entra IDを使用してローカル エージェントを認証する](https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-local-agent)
- [OAuth 2.0 承認コードの付与](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-authorization-code-oauth-flow)
- [Microsoft ID プラットフォームおよび OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)
- [パブリック クライアント アプリケーションと機密クライアント アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications)

### サインインしているユーザーの代理として動作するホステッド エージェント

次の場合に OBO フローを選択します。

- クライアント アプリケーションがユーザーをサインインさせます。
- クライアントは、ユーザー アクセス トークンを使用して、ホストされているエージェントまたはその API を呼び出します。
- エージェントは、ユーザーの ID と委任されたアクセス許可を使用してダウンストリーム API を呼び出す必要があります。

ホストされたエージェントは機密性の高いクライアントです。 別の対話型サインインは開始されません。 代わりに、受信ユーザー アクセス トークンをダウンストリーム リソースへのトークンと交換します。 受信トークンは、エージェントのブループリントを対象としている必要があります。別のリソースに対して発行されたトークンをそのまま転送しないでください。

マルチインスタンス エージェント ID の場合は、必要な委任されたアクセス許可をブループリントの継承可能なアクセス許可として構成し、管理者の同意を得ます。

サインインしているユーザーが操作を開始しなかった場合は、OBO を使用しないでください。 自律的な作業にはアプリ専用アクセスを使用します。

実装とプロトコルの詳細については、次を参照してください。

- [エージェント OAuth フロー: On-Behalf-Of フロー](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-on-behalf-of-oauth-flow)
- [Microsoft ID プラットフォームおよび OAuth 2.0 On-Behalf-Of フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow)
- [エージェント ID ブループリントの継承可能なアクセス許可を構成する](https://learn.microsoft.com/ja-jp/entra/agent-id/configure-inheritable-permissions-blueprints)

### 自身として機能するホステッド エージェント

エージェントが次に該当する場合に、エージェント ID の偽装を使用するクライアント資格情報フローを選択します。

- 資格情報を保護できるホステッド サービスで実行されます。
- スケジュールされた、イベントドリブン、またはその他の自律的な作業を実行します。
- ユーザーとしてではなく、エージェント ID としてリソースにアクセスします。

マルチインスタンス エージェント ID の場合、ブループリントは最初に認証を行い、その子エージェント ID のトークン交換トークンを取得します。 エージェント ID は、そのトークンをクライアント資格情報フローのクライアント アサーションとして使用します。 代わりに、単一インスタンスのエージェント ID が、ブループリント上の共有クライアント ID と資格情報を使用して直接認証されます。 リソース トークンには、管理者によって付与されたアプリケーションのアクセス許可が含まれており、エージェント ID がアクターとして識別されます。

ホスティング環境でサポートされている場合は、マネージド ID とフェデレーション ID 資格情報を使用します。 クライアント シークレットは使用しないでください。

### マネージド ID の統合

Azure でホストされるエージェントの場合は、ホスティング サービスがマネージド ID を提供するときに、マネージド ID を優先します。 そのトークンは、構成されたフェデレーション ID 資格情報を使用して親ブループリントを認証します。マネージド ID のみを構成しても、エージェントへの API アクセスは許可されません。 ローカル開発者のAzure CLIサインインはマネージド ID ではありません。 ホスティング要件とローカル資格情報の代替方法については、「 [ブループリント資格情報の構成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#configure-credentials-for-the-agent-identity-blueprint)」を参照してください。

Warnung

セキュリティ リスクのために、エージェント ID ブループリントの運用環境では、クライアント シークレットをクライアント資格情報として使用しないでください。 代わりに、マネージド ID またはクライアント証明書を使用 [するフェデレーション ID 資格情報 (FIC)](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-config-app-trust-managed-identity) などのより安全な認証方法を使用してください。 これらの方法により、アプリケーション構成内に機密性の高いシークレットを直接格納する必要がなくなり、セキュリティが強化されます。

リソースがサインインしているユーザーのアクセス許可または同意を適用する必要がある場合は、アプリケーションのアクセス許可を使用しないでください。 代わりに、PKCE を使用する認可コード フローまたは OBO を使用してください。

実装とプロトコルの詳細については、次を参照してください。

- [エージェント自律アプリの OAuth フロー](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-autonomous-app-oauth-flow)
- [Microsoft ID プラットフォームと OAuth 2.0 クライアント資格情報フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)
- [ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)

### 専用ユーザーとして機能する自律エージェント

自律エージェントが、アプリケーション ID ではなくユーザーが使用できる機能を必要とする場合にのみ、エージェントのユーザー アカウントの偽装を選択します。 たとえば、エージェントには独自のメールボックスが必要な場合があります。

[エージェントのユーザー アカウント](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-users)は、エージェントを使用しているユーザーのアカウントではなく、エージェントの専用ユーザー ID です。 エージェント ID は、エージェント固有のトークン交換を通じてこのアカウントを偽装します。 アクセスは、エージェント ID とエージェントのユーザー アカウントに割り当てられたアクセス許可によって制限されます。

エージェントのユーザー アカウントは、無人作業を実行するためだけに作成しないでください。 リソースがアプリケーションのアクセス許可をサポートしている場合は、ワークロードがユーザー ID に依存しないように、アプリ専用アクセスを優先します。

実装の詳細については、次を参照してください。

- [エージェントのユーザー アカウント偽装プロトコル](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-user-oauth-flow)
- [エージェントのユーザー アカウント](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-users)

### 関連する認証の概念

次の設定は認証に影響しますが、プロトコルの選択を置き換えることはありません。

- **公開クライアントまたは機密クライアント** は、エージェントが資格情報を安全に保持できるかどうかを記述します。 詳細については、「 [パブリック クライアント アプリケーションと機密クライアント アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications)」を参照してください。
- **マネージド ID、証明書、シークレット、またはフェデレーション ID 資格情報**は、機密クライアントがその ID を証明する方法を示します。 可能な場合は、マネージド ID とフェデレーション ID 資格情報を優先します。
- **CIMD または登録済みクライアント ID** は、パブリック クライアントを識別する方法を示します。 どちらのオプションでも、PKCE で承認コード フローを使用できます。
- **リフレッシュ トークン** を使用すると、クライアントは元の承認を繰り返さずに新しいアクセス トークンを取得できます。 既存の委任されたセッションを続行します。これは独立した運用モデルではありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-on-behalf-of-oauth-flow"} -->
## エージェント OAuth フロー - On-Behalf-Of フロー - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-on-behalf-of-oauth-flow
- Summary: エージェント ID ブループリントとエージェント ID を含む OAuth 2.0 On-Behalf-Of フローを使用して、サインインしているユーザーに代わってエージェント アプリケーションが動作する方法について説明します。

この記事では、通常のサインイン済みユーザーに代わって動作する、ホスト型の機密クライアント エージェントについて説明します。 以下のプロトコルは、**マルチ インスタンス**のエージェント ID に適用され、ブループリントによる偽装を使用します。 エージェント ID がダウンストリーム API にアクセスするには、委任されたアクセス許可とユーザーまたは管理者の同意が必要です。

単一インスタンスのエージェント ID は、共有クライアント ID とブループリントで構成された資格情報を使用して OBO を直接実行します。 ブループリント偽装トークンを使用したり、ブループリント プリンシパルからアクセス許可を継承したりすることはありません。 その要求とプレビューの同意の回避策については、 [単一インスタンスのエージェント ID を持つユーザーに代わってダウンストリーム API を呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-single-instance-agent#call-a-downstream-api-on-behalf-of-a-user)方法に関するページを参照してください。

この機密クライアント パターンでは、エージェント ID のブループリントは対話型認証 (`/authorize`) フローを開始しません。 クライアント アプリケーションからユーザー トークンを受信し、OBO トークン交換を実行します。 ローカルで実行され、ユーザーを直接サインインさせるエージェントについては、「[Microsoft Entra IDを使用してローカル エージェントを認証する](https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-local-agent)」を参照してください。

Important

この機密クライアント OBO パターンでは、子エージェント ID は対話型の `/authorize` フローを開始できません。 その結果、ユーザーはそれらに対して対話形式で同意を付与できません (子 ID に対してこれを試みると、エラー `AADSTS82014` が返されます)。 代わりに、親エージェント ID ブループリントで継承可能なアクセス許可を構成することで、必要な委任されたアクセス許可を事前承認する必要があります。 ブループリントに対して、管理者がこれらのアクセス許可を承認していることを確認してください。 その後、子エージェント ID は、対話型の同意プロンプトをトリガーせずに、これらのスコープを継承します。 詳細なガイダンスについては、「[エージェント ID ブループリントの継承可能なアクセス許可を構成する](https://learn.microsoft.com/ja-jp/entra/agent-id/configure-inheritable-permissions-blueprints)」を参照してください。

Warnung

Microsoft は、これらのプロトコルを実装するには、Microsoft.Identity.Web や Microsoft Entra ID Auth SDK（サイドカー）ライブラリなどの承認済み SDK を使用することを推奨しています。 これらのプロトコルの手動実装は複雑でエラーが発生しやすく、SDK を使用すると、セキュリティとベスト プラクティスへの準拠が保証されます。

### マネージド ID の統合

Azure でホストされるエージェントの場合は、ホスティング サービスがマネージド ID を提供するときに、マネージド ID を優先します。 そのトークンは、構成されたフェデレーション ID 資格情報を使用して親ブループリントを認証します。マネージド ID のみを構成しても、エージェントへの API アクセスは許可されません。 ローカル開発者のAzure CLIサインインはマネージド ID ではありません。 ホスティング要件とローカル資格情報の代替方法については、「 [ブループリント資格情報の構成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#configure-credentials-for-the-agent-identity-blueprint)」を参照してください。

### プロトコルの手順

この OBO フローでは、対話型 (`/authorize`) 要求は使用されません。 サポートされている許可の種類は、 `client_credentials`、 `jwt-bearer`、および `refresh_token`です。 このフローには、エージェント ID ブループリント、エージェント ID、およびクライアント資格情報が含まれます。 クライアント資格情報は、クライアント シークレット、クライアント証明書、またはフェデレーション ID 資格情報 (FIC) です。 可能であれば、マネージド ID を使用して FIC を取得します。

[Image: エージェントの On-Behalf-Of (OBO) トークン取得フローを示す図。]

1. ユーザーはクライアントで認証を行い、ユーザー アクセス トークン (クライアント トークン Tc) を取得します。
2. クライアントは、ユーザーの代わりに動作するように、ユーザー アクセス トークン (Tc) をエージェント ID ブループリントに送信します。 これは、エージェント ID ブループリントの OBO 交換に使用されるトークンです。
3. エージェント ID ブループリントは、クライアント資格情報 (シークレット、証明書、またはマネージド ID トークン (TUAMI)) を提示して、交換トークンを要求します。 この例では、マネージド ID を FIC として使用します。 Microsoft Entra IDはトークン T1 をエージェントに返します。

    Warnung

    セキュリティ リスクのために、エージェント ID ブループリントの運用環境では、クライアント シークレットをクライアント資格情報として使用しないでください。 代わりに、マネージド ID またはクライアント証明書を使用 [するフェデレーション ID 資格情報 (FIC)](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-config-app-trust-managed-identity) などのより安全な認証方法を使用してください。 これらの方法により、アプリケーション構成内に機密性の高いシークレットを直接格納する必要がなくなり、セキュリティが強化されます。

    ```
    POST /oauth2/v2.0/token
    Content-Type: application/x-www-form-urlencoded
    
    client_id=AgentBlueprint
    &scope=api://AzureADTokenExchange/.default
    &fmi_path=AgentIdentity
    &client_assertion_type=urn:ietf:params:oauth:client-assertion-type:jwt-bearer
    &client_assertion=TUAMI
    &grant_type=client_credentials
    ```

    - `fmi_path`: エージェント ID のクライアント ID (アプリ ID)。 このパラメーターは、トークン交換中にブループリントが偽装しているどの子エージェント ID であるかを Microsoft Entra ID に示します。

    TUAMI は、ユーザー割り当てマネージド ID (UAMI) のマネージド ID トークンです。 この手順では T1 が返されます。
4. エージェント ID (エージェント ID ブループリントの子) は、OBO トークン交換要求を送信します。 この要求には、T1 とユーザー アクセス トークン Tc の両方が含まれます。 `client_id`ブループリント (前の手順) からここで**エージェント ID** に切り替わるのは、エージェント ID が OBO 交換を実行するエンティティであるためです。

    ```
    POST /oauth2/v2.0/token
    Content-Type: application/x-www-form-urlencoded
    
    client_id=AgentIdentity
    &scope=https://resource.example.com/scope1
    &client_assertion_type=urn:ietf:params:oauth:client-assertion-type:jwt-bearer
    &client_assertion={T1}
    &grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer
    &assertion={Tc(aud=AgentIdentity Blueprint, oid=User)}
    &requested_token_use=on_behalf_of
    ```
5. Microsoft Entra IDは、T1 と Tc の両方を検証した後、リソース トークンを返します。 以下の対象者とリンクに関する要件が適用されます:

    - Tc (aud) == エージェント ID ブループリントのクライアント ID。 ユーザー アサーションはブループリントの対象にする必要があります。別のリソース (たとえば、Microsoft Graph) の対象トークンは、`AADSTS50013`で拒否されます。
    - T1 は `scope=api://AzureADTokenExchange/.default`で取得されるため、その `aud` はブループリントではなくトークン交換リソースです。 Microsoft Entra IDは、T1 がブループリントにバインドされていること (その`azp`がブループリント)、T1 の`sub` (FMI パス) が交換を実行する子エージェント ID に解決されることを検証します。

#### シーケンス図

次のシーケンス図は、OBO フローを示しています

[Image: エージェントの代理実行 (OBO) トークン取得フローのトークン シーケンスを示す図。]

#### 更新トークンのサポート

更新トークンは、非同期シナリオとバックグラウンド プロセスに使用できます。

```
POST /oauth2/v2.0/token
Content-Type: application/x-www-form-urlencoded

client_id=AgentIdentity
&scope=https://resource.example.com/scope1
&client_assertion_type=urn:ietf:params:oauth:client-assertion-type:jwt-bearer
&client_assertion={T1}
&grant_type=refresh_token
&refresh_token={AgentIdentityRefreshToken}
```

#### アクセス許可の継承

`InheritDelegatedPermissions` プロパティが有効になっている場合、エージェント ID は親エージェント ID ブループリントから委任されたアクセス許可を継承できます。 この継承メカニズムは、エージェント ID が親アプリケーションに既に付与されているアクセス許可を使用できるようにすることで、マルチインスタンス シナリオの同意の複雑さを軽減します。 継承機能は、FIC 偽装が使用されている場合に特に適用され、複数のインスタンス間で効率的なアクセス許可管理が可能になります。 ただし、継承はテナントの境界内でのみ機能し、権限の範囲が適切な組織の範囲内に制限されることを保証します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-owners-sponsors-managers"} -->
## Microsoft Entra エージェント IDの管理関係 (所有者、スポンサー、マネージャー) - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-owners-sponsors-managers
- Summary: Microsoft Entraのエージェントの管理モデルについて説明します。これには、セキュリティで保護された運用、ビジネスアカウンタビリティ、コンプライアンスの監視を維持するための所有者、スポンサー、マネージャーの役割が含まれます。

Microsoft Entra エージェント IDでは、技術的な管理とビジネスアカウンタビリティを分離し、過剰なアクセス許可なしで運用管理と監視を確保する管理モデルが導入されています。 このドキュメントでは、Microsoft Entra エージェント ID ID の種類の管理関係について説明します。 このガイダンスは、 [エージェント ID](https://learn.microsoft.com/ja-jp/graph/api/resources/agentidentity?view=graph-rest-beta&preserve-view=true)、 [エージェント ID ブループリント](https://learn.microsoft.com/ja-jp/graph/api/resources/agentidentityblueprint?view=graph-rest-beta&preserve-view=true)、 [エージェント ID ブループリント プリンシパル](https://learn.microsoft.com/ja-jp/graph/api/resources/agentidentityblueprintprincipal?view=graph-rest-beta&preserve-view=true)、エージェント [のユーザー アカウント](https://learn.microsoft.com/ja-jp/graph/api/resources/agentuser?view=graph-rest-beta&preserve-view=true)に適用されます。 この記事では、所有者、スポンサー、マネージャー、およびセキュリティで保護された運用を維持する上でのその重要性について説明します。

エージェント ID で使用できる管理リレーションシップは次のとおりです。

- **所有者**: エージェント ID ブループリントとエージェント ID の運用管理を担当する技術管理者 (セットアップ、構成、資格情報の管理など)。
- **スポンサー**: ビジネス担当者は、技術的な管理アクセスなしで、アクセス レビューやエージェントの保持など、エージェントの目的とライフサイクルの決定に責任を負います。 エージェント ID とエージェント ID ブループリントごとに少なくとも 1 つのスポンサーが必要です。
- **マネージャー**: 組織の階層内のエージェントを担当し、レポート エージェントのアクセス パッケージを要求できるユーザー。

これらの管理リレーションシップは、エージェント ID オブジェクトごとに構成する必要があり、Microsoft Entraのロール ベースのアクセス コントロール (RBAC) の役割、例えばエージェント ID 管理者によって付与される管理者権限とは別個です。

### 所有者

所有者は通常、エージェントの技術管理者として機能し、運用面と構成面を処理します。 個々のユーザー (ゲスト ユーザーを含む) とサービス プリンシパルを所有者として割り当てることができます。 グループは所有者としてサポートされていません。 所有者としてのサービス プリンシパルにより、エージェント ID の自動管理が可能になります。 所有者は、すべてのエージェント ID オブジェクトに対して省略可能です。

#### 所有者の責任

所有者は、認証プロパティのように、スポンサーができないプロパティを変更できます。 所有者は、エージェント ID の他の所有者とスポンサーを追加または更新することもできます。 スポンサーと同様に、不要になったエージェント ID を無効にしたり削除したりすることもできます。 スポンサーとは異なり、所有者は無効になっているエージェント ID を再度有効にしたり、論理的に削除された ID を復元したり、ID をハード削除したりすることができます。

#### 所有者のアクセスとアクセス許可

所有者は、割り当てられたエージェントIDの設計図またはエージェントIDに基づく管理特権を持っています。 設定の編集、資格情報の管理、構成の変更、さらに所有者の割り当てを行うことができます。

エージェント ID ブループリントまたはエージェント ID ブループリント プリンシパルの所有者は、エージェント ID 管理者またはエージェント ID 開発者ロールを必要とせずに、委任されたアクセス許可を使用してそのブループリントからエージェント ID を作成することもできます。 呼び出し元のアプリケーションには、 `AgentIdentity.Create.All`、 `AgentIdentity.ReadWrite.All`、または `AgentIdentity.ReadWrite.ManagedBy`のいずれかの委任されたアクセス許可が付与されている必要があります。

#### 所有者の一般的なペルソナ

所有者は、通常、アプリケーション ID を管理するための技術的な知識を持つ開発者または IT プロフェッショナルです。 エージェント作成者、技術アプリケーション所有者、または重要なエージェントの IT 管理者である可能性があります。 バックアップ 対象範囲には複数の所有者を割り当てることができます。

他の管理サービスで、ユーザーの介入なしに特定のエージェント ID を変更または削除する機能が必要な場合は、サービス プリンシパルを所有者として設定することもできます。

### スポンサー

スポンサーは、エージェントにビジネスアカウンタビリティを提供し、技術的な管理アクセスなしでライフサイクルの決定を行います。 エージェントのビジネス目的を理解し、エージェントがまだ必要かアクセスが必要かを判断できます。 スポンサーは、エージェント ID のブループリントとエージェント ID に必要であり、すべてのエージェントに指定されたビジネス所有者がいることを確認します。

スポンサーの従業員が移動または退職したときに、後継者を確保するために、スポンサープランを維持する必要があります。 ユーザー (ゲスト ユーザーを含む) とグループをスポンサーとして割り当てることができます。 グループが割り当てられると、グループのすべてのメンバーは、エージェント ID オブジェクトに対するスポンサー権限を持ちます。 すべてのグループの種類がスポンサーとしてサポートされているわけではありません。 次の種類のグループを使用できます。

- 動的メンバーシップ グループ (セキュリティまたはMicrosoft 365)
- 割り当てられたメンバーシップ グループ (Microsoft 365)

次のグループの種類はスポンサーとして許可されていません。

- ロール割り当て可能なグループ (セキュリティまたはMicrosoft 365)
- 割り当てられたメンバーシップ グループ (セキュリティ)

#### スポンサーの責任

スポンサーは、ビジネス ニーズに基づいて、更新、延長、削除など、エージェントのライフサイクルに関する決定を行います。 エージェントに代わってアクセス パッケージを要求し、アクセス要求の業務上の正当な理由を提供します。 セキュリティ インシデント中に、スポンサーはエージェントの動作が期待されるかどうかを判断し、中断やアクセス許可の調整を含む適切な対応を承認する場合があります。

#### スポンサーのアクセスとアクセス許可

スポンサーは、管理アクセス許可が制限された最小特権で動作します。 エージェント ブループリントまたはエージェント ID のアプリケーション設定を変更することはできません。 アクセスは、非破壊的ライフサイクル操作 (エージェント ID の無効化、ID のスポンサーの変更、論理的な削除) に制限されます。

スポンサーは、エージェントのブループリントまたは ID を再度有効にしたり、復元したりすることはできません。 スポンサーが誤ってリソースを無効または削除した場合は、リソース所有者または管理者に連絡して回復する必要があります。

#### 一般的なペルソナを支援する

スポンサーは、通常、ビジネスオーナー、製品マネージャー、チームリーダー、またはエージェントの目的を理解している利害関係者です。 非公開のエージェントの場合、作成者はスポンサーとして機能することが多いです。 公開されたエージェントの場合、スポンサーは通常、エージェントを使用するチームから来ます。

#### エージェント ID スポンサーとエージェントのユーザー アカウント スポンサー

Microsoft エージェント ID では、エージェントの ID、ブループリント、ブループリント プリンシパルのすべてにスポンサーが関連付けられている場合があります。 さらに、エージェントは、ユーザー指向サービスにアクセスするために [エージェントのユーザー アカウント](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-users) を作成できます。 Entra ユーザーにはスポンサー関係がありますが、ユーザー アカウントのスポンサーと、エージェント ID、ブループリント、またはブループリント プリンシパルのスポンサーとの間には違いがあります。

ユーザーのスポンサー関係は、主に [B2B ゲストのスポンサー](https://learn.microsoft.com/ja-jp/entra/external-id/b2b-sponsors)を対象としています。 スポンサー付きユーザーに変更を加える権限はありませんが、ユーザーに代わってアクセスを要求することができ、承認フローに関与する可能性があります。 これに対し、エージェント ID、ブループリント、ブループリント プリンシパルのスポンサーは、これらの ID を直接管理するためのアクセスが制限されており、ライフサイクル ワークフローでアクセスを要求したり、承認を与えたりすることもできます。

エージェント ID オブジェクトとエージェント ユーザー アカウントの両方によってエージェントが表される場合は、エージェント ID スポンサーをエージェントを担当するプライマリ ユーザーまたはグループとして維持することをお勧めします。

関連付けられているユーザー アカウントに対して、エージェント ID とは異なるアクセスまたは承認が必要な場合、各オブジェクトのスポンサーは、スポンサーの ID に代わって [アクセス パッケージを要求](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-access) できます。 エージェントのユーザー アカウントにスポンサーを設定する必要がある場合は、必要に応じてエージェント ID とエージェントのユーザー アカウントの両方に適切なアクセスを要求できるように、両方のオブジェクトで同じユーザーまたはグループをスポンサーとして設定する必要があります。

| - | エージェント ユーザー アカウントのスポンサー | エージェント ID、ブループリント、ブループリント プリンシパル スポンサー |
| --- | --- | --- |
| **許可される型** | ユーザー (ゲストを含む)、グループ (任意) | ユーザー (ゲストを含む)、グループ (動的メンバーシップ、Microsoft 365) を選択します。 ロール割り当て可能なグループはサポートされていません。 |
| **Limits** | 最大 5 人のスポンサー | 最大 100 人のスポンサー(5 グループ以下) |
| **認可** | スポンサー付きユーザーを変更するための直接承認なし | エージェント ID を削除または無効化し、そのスポンサーを変更する |
| **必須** | 必須ではない | エージェント ID とエージェント ブループリントの作成時に必要 |

### Managers

マネージャーは、組織階層内のエージェント ID を担当する個々のユーザーです。 ユーザー シナリオでアクティブなエージェントの場合は、エージェントのユーザー アカウントにマネージャーを設定することを検討してください。 マネージャーは、エージェントのユーザー アカウントに対するアクセス パッケージを要求でき、Microsoft Entra 管理センターでは、彼らに報告するエージェントが表示されます。 マネージャーは、エージェントを変更または削除する権限を持っていません。所有者、スポンサー、または管理者は、これらのアクションを実行する必要があります。

### 要件と制約

管理モデルでは、特定の要件と制約が適用され、効果的な監視とアカウンタビリティが確保されます。

#### 作成のための条件

エージェント ID またはエージェント ブループリントを作成する場合は、スポンサーが必要です。 作成時に、エージェント ID ブループリントの主要者はスポンサー要件が免除されます。 所有者とマネージャーは常に省略可能です。

#### 割り当てポリシー

アプリケーションとユーザー コンテキストの両方が存在する委任された作成要求の場合、スポンサーが明示的に指定されていない場合、呼び出し元ユーザーは自動的にスポンサーになります。 ただし、作成時に 1 つ以上の他のスポンサーが指定された場合、呼び出し元ユーザーは自動的に追加されません。 エージェント ID 管理者ロールを持つユーザーは、作成時に自動的にスポンサーになりません。 これにより、管理者が個々のエージェントに直接責任を負うという意図せずに過剰な負荷が発生することを回避できます。

アプリ専用の作成要求の場合、作成サービスでは、1 人以上のユーザーまたは サポートされているグループ をスポンサーとして設定する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-registry-convergence"} -->
## Microsoft Agent 365 とのエージェント レジストリの統合

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-registry-convergence
- Summary: Microsoft Agent 365 でのエージェント レジストリ エクスペリエンスの収束方法、Microsoft Entra エージェント IDの変更の意味、および組織内のすべてのエージェントを表示する方法について説明します。

組織は、Microsoft プラットフォーム、パートナー エコシステム、カスタム アプリケーション全体で AI エージェントを急速に導入しています。 エージェントの数と機能が増えるにつれて、組織はそれらを観察、管理、セキュリティで保護するための一元的な方法が必要です。

[Microsoft Agent 365](https://learn.microsoft.com/ja-jp/microsoft-agent-365/overview) は、Microsoft の AI エージェント向けコントロール プレーンです。 次のように組織を支援します:

- 企業全体のエージェントを観察します。
- エージェントがシステム、データ、ツールにアクセスする方法を管理します。
- Microsoft ID とセキュリティ機能を使用してエージェントをセキュリティで保護します。

Microsoft Agent 365 内の主要な機能は、[agent レジストリ](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/agent-registry)であり、Microsoftエージェントと非Microsoft エージェントの両方を含む、組織内で運用されているすべてのエージェントの統合インベントリを提供します。

### レジストリの収束

以前は、エージェントの可視性は、Microsoft EntraやMicrosoft 365 管理センターなど、複数のポータルに表示されました。 お客様からのフィードバックに基づいて、Microsoftはエージェント 365 の下でこれらのレジストリ エクスペリエンスを集約し、よりシンプルで一貫性のある管理エクスペリエンスを提供しています。

この変更により、次の操作が行われます。

- **エージェント 365** は、エージェントの統合レジストリおよびコントロール プレーンになります。
- **Microsoft Entra** は、Agent ID を通じて引き続き ID の基盤を提供しています。

このアプローチにより、エージェントを検出して管理しながら、エージェント ID とアクセス制御にMicrosoft Entraを引き続き使用できます。

### よく寄せられる質問

#### 現在どのレジストリを使用する必要がありますか?

Agent 365 を使用して、組織内のすべてのエージェントを検出して管理し、運用アクティビティを監視します。 Microsoft Entraを使用して、エージェント ID (エージェント ID) を管理し、ID ガバナンスと条件付きアクセス ポリシーを適用し、ID 関連のセキュリティシグナルを監視します。

#### Microsoft Entra エージェント レジストリの一部として発表された機能はどうなりますか?

Microsoft Entra エージェント レジストリで導入された機能は引き続き存在します。 具体的な内容は次のとおりです。

- エージェント ID 機能は、引き続きMicrosoft Entra エージェント IDの一部です。
- エージェント登録 API は引き続きサポートされます。
- エージェントの ID ガバナンスとセキュリティ制御は変更されません。

この変更により、お客様が組織内のすべてのエージェントを見て管理する場所が簡素化されますが、Microsoft Entraは ID とアクセスの管理を引き続き提供します。

#### Microsoft Entra 管理センターに同じエージェント インベントリが表示されますか?

Microsoft Entra 管理センターでは、エージェントの ID とアクセスの管理に重点を置いています。 ID 管理者は、エージェントを表示および管理するためのMicrosoft Entra エージェント IDを持つエージェントを表示できます。 エージェント ID がMicrosoft Entraされていないエージェントを含む包括的なエージェント インベントリは、エージェント 365 で使用できます。

#### Microsoft Entra 管理センターで何を管理できますか?

Microsoft Entra 管理センターでは、管理者は次のことができます。

- Microsoft Entra エージェント ID を持つエージェントを表示します。
- エージェント ID、ブループリント、およびアクセス許可を管理します。
- 条件付きアクセス、ID ガバナンス、およびネットワーク セキュリティ制御を適用します。
- ID 関連のセキュリティ シグナルを監視します。

#### ID 管理者の場合、Microsoft Agent 365 にアクセスする必要がある理由

ID 管理者は、必要に応じて、エージェント 365 をMicrosoft 365 管理センター経由して組織内のすべてのエージェントを表示しながら、エージェント ID、アクセス ポリシー、ID ガバナンス制御の管理に引き続きMicrosoft Entra 管理センターを使用できます。

#### エージェント 365 でエージェントを表示するには、別のロールが必要ですか?

エージェント 365 とMicrosoft Entra エージェント IDのすべてのエージェントを表示するには、ユーザーには [AI 閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#ai-reader) ロールが必要です。 このロールは、アクセスの監視またはレポートを表示する必要があるユーザーを対象としています。

[エージェント ID を](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-administrator)管理または変更するには、エージェント ID 管理者ロールが必要です。

#### ライセンスは必要ですか?

Microsoft 365 管理センター内のすべてのエージェントを表示するには、特定のライセンスは必要ありません。 管理者は、インベントリ ビューにアクセスするために、AI 閲覧者 (推奨される最小特権ロール) や AI 管理者などの適切なロールのみが必要です。

条件付きアクセスや ID ガバナンス ポリシーなどのエージェントにセキュリティとガバナンスの制御を適用するには、[Microsoft Entra エージェント ID](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing#microsoft-entra-agent-id) の適切なライセンスが必要です。

#### エージェント ID ブループリントをエージェント 365 レジストリに表示するにはどうすればよいですか?

エージェント ID ブループリントを作成したら、[Agent 365 レジストリ](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/agent-registry)に登録して、管理者がMicrosoft 365 管理センターからエージェントを検出、管理、管理できるようにします。 一部のシナリオでは、以前に作成したエージェント ID ブループリントがレジストリに表示されない場合があります。 すべてのエージェント ID ブループリントが確実に登録されるようにするには、「 [エージェント 365 レジストリにエージェントを登録](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#register-agents-in-the-agent-365-registry)する」を参照してください。

### エージェント インベントリ全体を表示する方法

組織内のエージェントの完全なインベントリを表示するには:

1. [Microsoft 365 管理センター](https://admin.microsoft.com)に少なくとも[AI リーダー](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#ai-reader)として移動します。
2. ナビゲーション メニューから **[エージェント]** を選択します。
3. テナント内のエージェントの包括的な一覧を表示するには、[ **すべての** エージェント] を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-service-principals"} -->
## エージェント ID、サービス プリンシパル、およびアプリケーション - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-service-principals
- Summary: Microsoft Entra エージェント IDのエージェント サービス プリンシパルと、認証、アクセス許可、ライフサイクル管理における従来のサービス プリンシパルとの違いについて説明します。

エージェント ID は、アプリケーションがMicrosoft Entra全体で使用するのと同じサービス プリンシパル インフラストラクチャ上に構築されますが、オブジェクトの種類は異なります。 Standard サービス プリンシパルは、静的で確定的なワークロード用に設計されており、独自の資格情報を直接使用して動作します。 エージェント IDは、1 対 1 および 1 対多のブループリント関係をサポートし、スポンサーの割り当てが必要であり、エージェント固有の監査エントリを生成します。 また、複数インスタンスのブループリントでは、エージェント ID に代わってブループリントがトークンを取得する委任モデルも追加されます。

この記事では、次の概念について説明します。

- エージェント アプリ モデルのサービス プリンシパルの種類
- エージェント ID ブループリントとそれらがどのように関連しているか
- 標準アプリケーション サービス プリンシパルとそれらの違い

### エージェント ID 設計図の主例

マルチ インスタンスのブループリントには、それが稼働する各テナントに、エージェント ID を持つブループリント プリンシパルが必要です。 管理された作成エクスペリエンスでは、これを自動的に作成できます。 Microsoft Graph を使用してブループリントを作成する際は、[エージェントのブループリント プリンシパルを作成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#create-an-agent-blueprint-principal)してください。 このサービス プリンシパルは、テナントのディレクトリ内のブループリントのランタイム *表現* を提供し、エージェント ID を作成し、そのライフサイクルを管理できるようにします。 単一インスタンスのブループリントには、このプリンシパルがありません。

作成プロセスには、 `AgentIdentity.Create` や `ServicePrincipal.Manage.OwnedBy`などのアクセス許可を必要とする同意操作が含まれます。 エージェント ID ブループリント プリンシパルを使用すると、エージェント ID ブループリントは、エージェント ID の作成と管理に必要なMicrosoft Graph呼び出しのアプリ専用トークンを取得できます。 エージェント ブループリント自体は、Microsoft Graph操作のトークンを直接取得できないため、このプロセスは不可欠です。

### サービス プリンシパルとしてのエージェント ID

エージェント ID は、新しい "エージェント" サブタイプ分類を使用してシングルテナント サービス プリンシパルとしてモデル化されます。 この設計では、エージェント固有の動作と制約を追加しながら、既存のMicrosoft Entra ID サービス プリンシパル インフラストラクチャを使用します。

エージェント ID は、ParentID リレーションシップを通じて、親エージェント ID ブループリントからプロトコル プロパティを継承します。 マルチインスタンス ブループリントから作成されたエージェント ID では、偽装とトークン交換操作を行うために、ブループリントが必要です。 一方、単一インスタンスの Agent ID はブループリントの OAuth クライアント ID を共有し、トークンを直接要求します。 ブループリント上の資格情報を持つ機密クライアントとして、またはクライアント資格情報なしでパブリック クライアントとして動作できます。

エージェントの操作に対してトークンが発行されたときに、エージェント ID に直接アクセス許可を付与し、サインイン ログに表示できます。 これらは、エージェントのアクセス許可とアクセスを管理するときに顧客が理由とする主要な ID として機能します。

複数インスタンスのブループリントの場合、エージェント ID ブループリント プリンシパルは、アプリ専用トークンと適切なロールでMicrosoft Graph呼び出しを使用してエージェント ID サービス プリンシパルを作成します。 作成プロセスでは、親子関係が確立され、なりすましに必要なフェデレーション資格証明の資格情報間の関係が構成されます。

### アプリケーション サービス プリンシパルを使用して構築されたエージェント

Microsoft エージェント ID プラットフォームが導入される前は、以前のバージョンのMicrosoft Copilot StudioやAzure AI Foundryを含む一部のMicrosoft アプリケーションが、エージェントをセキュリティで保護するために標準アプリケーション サービス プリンシパルを使用していました。 これらのサービス プリンシパルは、Microsoft Entra 管理センター内のエージェント ID オブジェクトと共に表示されます。

すべての **エージェント ID** の一覧をフィルター処理することで、それらを区別できます。 標準サービス プリンシパルを使用するエージェントは、他のアプリケーション サービス プリンシパルと同じように動作し、この記事で説明するエージェント固有の動作はありません。 フィルタリング オプションについては、「 [表示オプションの選択](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-lists#select-viewing-options)」を参照してください。

### 主な違い

次のセクションでは、エージェント アプリ モデルと標準アプリケーション サービス プリンシパルの違いについて説明します。

#### 偽装モデル

Standard サービス プリンシパルは、独自の資格情報と ID を使用して動作します。 複数インスタンスのエージェント ID は偽装モデルを使用します。エージェント ID ブループリントは、各子 ID に代わってトークンを取得するため、ブループリントが最初のトークン交換を実行した場合でも、エージェント ID は結果のトークンと監査ログにクライアントとして表示されます。

この分離は、エージェント ID がアクセス許可と監査 ID を保持している間、ブループリントが認証資格情報を保持します。 ブループリントの資格情報の侵害は、その下にあるすべてのエージェント ID に影響します。そのため、ブループリントの数はセキュリティ境界の決定です。

単一インスタンスのエージェント ID では、このなりすましの手順は行いません。 フローでクライアント認証が必要な場合は、ブループリント資格情報を使用して、共有クライアント ID を持つトークンを要求します。 要求の例については、「 [単一インスタンス エージェント ID の認証](https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-single-instance-agent)」を参照してください。

#### 複数インスタンスのリレーションシップ

マルチインスタンス モードでは、エージェント アプリ モデルは 1 対多です。1 つのエージェント ID ブループリントで、テナント内またはテナント間で複数のエージェント ID サービス プリンシパルを生成できます。 各エージェント ID は、ブループリントからプロトコル プロパティを提供しますが、ダウンストリーム リソースに対する独自のアクセス許可を保持できます。

[単一インスタンス モード](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint#instance-modes-preview)では、リレーションシップは各テナントで 1 対 1 です。 ブループリントとその Agent ID のサービス プリンシパルは 1 つの OAuth クライアント ID を共有し、ブループリント プリンシパルは作成されません。

#### 資格情報の管理

Standard サービス プリンシパルは、独自の資格情報 (証明書、シークレット、またはマネージド ID) を管理し、それらを使用してトークンを直接取得します。 機密エージェント ID の場合、ブループリントは資格情報を保持します。 複数インスタンスのブループリントでは、なりすましに使用されます。単一インスタンスのエージェント ID は、それらを直接使用します。 パブリック クライアント エージェント ID は、クライアント資格情報を送信しません。

マネージド ID はブループリントでサポートされている資格情報の種類 (Azure で実行されているエージェントの最も安全なオプション) ですが、これらは資格情報*ブループリント*であり、エージェント ID 自体の代わりではありません。

#### アクセス許可とロールの割り当て

エージェント サービス プリンシパルは、アプリケーションのアクセス許可 (自律操作用) と委任されたアクセス許可 (対話型の代理操作の場合) の両方をサポートします。 アクセス許可は、エージェント ID に直接割り当てることができます。 複数インスタンスのエージェント ID は、ブループリント プリンシパルからアクセス許可を継承することもできます。

`InheritDelegatedPermissions`が有効になっている場合、エージェント ID はブループリントから委任されたアクセス許可を継承します。これにより、多くのエージェント ID の同意管理が簡略化されます。 共有ベースラインには継承されたアクセス許可を使用し、ロール固有のアクセスには直接割り当てを使用します。

エージェント ID は、標準のサービス プリンシパルと同じように、Azure の RBAC ロールと Microsoft Entra の組み込みロールを割り当てることができます。 エージェント識別子ブループリントには、Azure の RBAC ロールを割り当てることはできません。

#### 監査とログ記録

エージェント サービス プリンシパルは、監査ログとサインイン レポートで個別の ID を保持します。 エージェント ID が操作を実行すると、ログにその操作が動作するクライアントとして表示され、ブループリントとの関係が示されます。 サインイン ログは、エージェント ID ブループリント、エージェント ID、エージェントのユーザー アカウントを区別し、資格情報ソース、動作 ID、各操作のサブジェクトを明確に識別できるようにします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-token-claims"} -->
## エージェントIDのトークン請求参照 - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-token-claims
- Summary: 認証および承認フロー中にエンティティの種類、リレーションシップ、ロールを識別するために、Microsoft Entraのエージェント アプリケーションによって使用される特殊なトークン要求について説明します。

エージェントは認証および認可フロー中に異なるエンティティタイプとその関係を特定するために、専門的なトークンクレームを使用します。 これらの請求により、代理店の運営における適切な帰属、保険証券評価、監査記録が可能になります。 本記事では、エージェントアプリケーションにおけるトークン請求について概説し、トークンがどのようにエージェントエンティティとその認証フローにおける役割を識別するかを詳述します。

エージェント ID を使用するクライアントは、リソース サーバーで使用するために発行されたアクセス トークンを不透明として扱い、解析を試みないことを期待されます。 ただし、エージェントに発行されたアクセス トークンを受け取るリソース サーバーは、トークンを解析して検証し、承認のために要求を抽出する必要があります。

リソース サーバーは、要求を使用する前に、署名、発行者、対象ユーザー、有効期間を検証する必要があります。 エージェント ID 要求は、呼び出し元とその関係を記述します。操作に必要な委任されたスコープまたはアプリケーション ロールは置き換えられません。 実装ガイダンスについては、 [ダウンストリーム API でのエージェント ID トークンの検証に関するトピックを](https://learn.microsoft.com/ja-jp/entra/agent-id/how-to-validate-agent-tokens-downstream-api)参照してください。

### コアトークンクレームタイプ

リソース アクセスに使用される ID に対して発行されるトークンには、通常、問題をMicrosoft Entraするアクセス トークンに表示される要求が含まれます。 詳細については、 [アクセストークン請求の参考文献](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-token-claims-reference)をご覧ください。 以下の例は、エージェントに発行されたサンプルアクセストークンが自律的に動作している様子を示しています。

```json
{
  "aud": "00001111-aaaa-2222-bbbb-3333cccc4444",
  "iss": "https://sts.windows.net/00000001-0000-0ff1-ce00-000000000000/",
  "iat": 1753392285,
  "nbf": 1753392285,
  "exp": 1753421385,
  "aio": "Y2JgYGhn1nzmErKqi0vc4Fr6H22/C5/4FP+xZbZYpik8nRkp+gEA",
  "appid": "11112222-bbbb-3333-cccc-4444dddd5555",
  "appidacr": "2",
  "idp": "https://sts.windows.net/00000001-0000-0ff1-ce00-000000000000/",
  "idtyp": "app",
  "oid": "aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb",
  "rh": "1.AAAAAQAAAAAA8Q_OAAAAAAAAADQNUfLKjbhKoLyq7E06PjYAAAAAAA.",
  "sub": "bbbbbbbb-1111-2222-3333-cccccccccccc",
  "tid": "aaaabbbb-0000-cccc-1111-dddd2222eeee",
  "uti": "m5RaaRnoFUyp2TbSCAAAAA",
  "ver": "1.0",
  "xms_act_fct": "3 9 11",
  "xms_ftd": "Z5DrW4HFOkR_Lz0M5qETa260d2-fO6seMZJ_tOwRNuc",
  "xms_idrel": "7 10",
  "xms_sub_fct": "9 3 11",
  "xms_tnt_fct": "3 9",
  "xms_par_app_azp": "30cf4c22-9985-4ef7-8756-91cc888176bd"
}
```

v2トークンでは`azp`ではなく`appid`が見えます。 どちらもエージェントIDのアプリケーションIDを指しています。

トークンには、これまでアクセストークンに発行されていないいくつかのクレームが含まれていることに気づくでしょう。 以下のオプション請求も、トークンがエージェントのアイデンティティ用であることを識別するために支持されています。 また、エージェントのアイデンティティがどのような状況で行動しているかをより明確に示します。

- `xms_tnt_fct`
- `xms_sub_fct`
- `xms_act_fct`
- `xms_par_app_azp`

| 要求名 | 説明 |
| --- | --- |
| `tid` | エージェントIDが登録されている顧客テナントのテナントID。 トークンが有効なのはテナントです。 |
| `sub` | 主体(認証対象のユーザー、サービスプリンシパル、またはエージェントの身元) |
| `oid` | 対象のオブジェクトID。 ユーザー委任シナリオのためのユーザーオブジェクトID。 アプリのみのシナリオ向けのエージェントIDサービスプリンシパルOID。 ユーザー偽装シナリオ用のエージェントのユーザー アカウント OID。 |
| `idtyp` | 対象となる法人の種類。 値は`user`,`app`です。 |
| `xms_idrel` | 主体とリソーステナントの関係。 詳細はこちら |
| `aud` | オーディエンス(エージェントがアクセスしようとしているAPI) |
| `azp` または `appid` | 認可された当事者/アクター。 エージェントIDのアプリケーションID。 監査ログにおける適切なクライアント帰属を可能にします。 |
| `scp` | 範囲。 ユーザーコンテキストトークンの権限を委譲します。 ユーザー委任とエージェントのユーザー アカウント シナリオにのみ存在します。 アプリのみのシナリオでは空または`/` |
| `xms_act_fct` | 俳優の側面が主張します。 詳細はこちら |
| `xms_sub_fct` | 主体の側面は主張しています。 詳しくはこちらをご覧ください。 |
| `xms_tnt_fct` | テナントの側面請求。 詳しくはこちらをご覧ください。 |
| `xms_par_app_azp` | 認可当事者の親申請。 詳しくはこちらをご覧ください。 |

### シナリオ別の idtyp 要求値

`idtyp`要求は、トークンサブジェクトが表すエンティティの種類を識別します。 値は、トークンを発行したエージェント フローによって異なります。

| エージェントのシナリオ | `idtyp`値 | 件名 (`sub`/`oid`) |
| --- | --- | --- |
| On-Behalf-of フロー (対話型エージェント) | `user` | エージェントが代理して行動する人間のユーザー |
| 自律アプリ フロー (アプリのみ) | `app` | エージェント ID サービス プリンシパル |
| エージェントのユーザー アカウント フロー | `user` | エージェントの独自のユーザー アカウント |

Note

`idtyp`値だけでは、人間のユーザーとエージェントのユーザー アカウントは区別されません。 これらのシナリオを区別するには、 `xms_sub_fct` 要求 (値 `13` = エージェントのユーザー アカウント) を使用します。

### xms\_idrel

`xms_idrel`請求は、トークンが発行されるエンティティとリソーステナントとのアイデンティティ関係を示します。

以下は `xms_idrel` 請求の可能な値を示します。 これは多値請求であり、複数の値を持つことができ、空間で区切られています。 値は整数で表されます。 有効な値は常に1から始まる奇数です。

| 請求額 | 説明 |
| --- | --- |
| `1` | 会員ユーザー |
| `3` | MSA会員ユーザー |
| `5` | ゲスト ユーザー |
| `7` | サービス プリンシパル |
| `9` | 装置の原理 |
| `11` | GDAPユーザー |
| `13` | SPLess アプリケーション |
| `15` | パススルー |
| `17` | プロファイルを持つネイティブアイデンティティユーザー |
| `19` | ネイティブアイデンティティユーザー |
| `21` | ネイティブアイデンティティチームの会議参加者 |
| `23` | パススルー認証済みTeams会議参加者 |
| `25` | ネイティブアイデンティティのコンテンツ共有ユーザー |
| `27` | 完全に同期したMTOメンバー |
| `29` | 弱いMTOユーザー |
| `31` | DAPユーザー |
| `33` | フェデレーテッド・マネージド・アイデンティティ |

### xms\_tnt\_fct、xms\_sub\_fct、xms\_act\_fct請求

`xms_tnt_fct`請求は、`tid`請求で識別される借主を記述します。 `xms_sub_fct`請求項と`xms_act_fct`請求項は、それぞれトークンの対象(`sub`)と行為者(`azp`または`appid`)に関する事実を記述するために用いられます。 これらの主張は、エージェントの身元やその行動についてより深い文脈を提供します。

以下はこれらの主張に関する関連する価値です。 これらの請求は多重価値を持ち、複数の値を持つことができ、間隔で区切られています。 有効な値は常に1から始まる奇数です。

| 請求額 | 説明 |
| --- | --- |
| `11` | エージェントアイデンティティ |
| `13` | AgentIDUser |

シナリオまたは検証ロジックに関連しない値は無視します。 これらの主張の価値の順序を決めないでください。

### xms\_par\_app\_azp

`xms_par_app_azp`要求は、承認されたパーティ (`azp`または`appid`) の親アプリケーションを識別します。 含まれている場合、その GUID は、作用するエージェント ID に関連付けられているエージェント ID ブループリントを識別します。

監査のために親アプリケーションIDを記録してください。 Microsoft Entra IDサインイン ログには常に親 ID (使用可能な場合) が含まれるため、リソース サーバーでも同じ操作を行う必要があります。 承認決定に親アプリケーションIDを使うことは推奨されません。多くのエージェントが広範囲にアクセスしてしまうためです。

### シナリオごとの例

以下のセクションでは、いくつかの認証シナリオとそれぞれの関連する主張について説明します。

#### 人間のユーザーを代表して行動するエージェントのアイデンティティ

この場合、エージェントのアイデンティティは人間のユーザーを代表して行動しています。 アクセストークンには以下の主張が含まれています。

| 要求名 | 説明 |
| --- | --- |
| `tid` | 顧客テナントのテナントID |
| `idtyp` | `user` (件名がユーザーであることを示す) |
| `xms_idrel` | `1` (メンバー ユーザーを示します。他のユーザーも可能) |
| `azp` / `appid` | エージェント識別のアプリケーションID |
| `scp` | エージェントのアイデンティティに付与された委任権限 |
| `oid` | ユーザーのオブジェクトID |
| `aud` | トークンのリソースオーディエンス |
| `xms_act_fct` | `11` (AgentIdentity) |

#### エージェントのアイデンティティが自律的に行動する

この場合、エージェントの同一性は自身の同一性を用いて行動します。 アクセストークンには以下の主張が含まれています。

| 要求名 | 説明 |
| --- | --- |
| `tid` | 顧客テナントのテナントID |
| `idtyp` | `app` (対象がアプリケーションであることを示す) |
| `xms_idrel` | `7` (サービス プリンシパルを示す) |
| `azp` / `appid` | エージェント識別のアプリケーションID |
| `roles` | エージェント識別に付与された権限 |
| `oid` | エージェント識別のオブジェクトID |
| `xms_act_fct` | `11` (AgentIdentity) |
| `xms_sub_fct` | `11` (AgentIdentity) |
| `aud` | トークンのリソースオーディエンス |
| `scp` | 空か `/` (スコープなし)。 |

#### エージェント ID は、エージェントのユーザー アカウントを介して自律的に動作します

このシナリオでは、エージェントは、エージェント ID に関連付けられているエージェントのユーザー アカウントを使用してトークンを取得します。 アクセストークンには以下の主張が含まれています。

| 要求名 | 説明 |
| --- | --- |
| `tid` | 顧客テナントのテナントID |
| `idtyp` | `user` (件名がユーザーであることを示す) |
| `xms_idrel` | `1` (メンバー ユーザーを示します。他のユーザーも可能) |
| `azp` / `appid` | エージェント識別のアプリケーションID |
| `scp` | エージェントのアイデンティティに付与された委任権限 |
| `oid` | エージェントのユーザー アカウントのオブジェクト ID |
| `xms_act_fct` | `11` (エージェント ID) |
| `xms_sub_fct` | `13` (エージェントのユーザー アカウント) |
| `aud` | トークンのリソースオーディエンス |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-tokens"} -->
## Microsoft エージェント ID プラットフォームのトークン - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-tokens
- Summary: トークンの種類、要求構造、認証フローなど、Microsoft エージェント ID プラットフォームのトークンについて説明し、トークンを使用してエージェント アプリケーションとリソース間のセキュリティで保護された通信を可能にする方法について説明します。

トークンは、Microsoft エージェント ID プラットフォームでセキュリティで保護された通信と承認を可能にする基本的なセキュリティ メカニズムです。 この記事では、エージェント アプリのシナリオでトークンがどのように機能するかについて説明します。

エージェント アプリのシナリオでは、トークンは一意の要件をサポートするために拡張要求を実行します。 エージェントによって使用されるトークンには、非エージェント アプリケーション トークンとは異なり、エンティティの種類、委任リレーションシップ、およびエージェント操作に固有の承認コンテキストを識別する特殊な要求が含まれます。

これらのトークンにより、次の間のセキュリティで保護された通信が可能になります。

- エージェント アイデンティティ設計図とそのエージェント アイデンティティ
- エージェント ID とリソース API
- エージェントのユーザー アカウントと連携するサービス
- 複数のエージェント エンティティを含む複雑な委任チェーン

### トークンクレームエンティティ識別子

エージェント トークンには、認証フローに参加しているエンティティの種類とロールを識別する特殊な要求が含まれます。

- アクター ファセット要求 (`xms_act_fct`): トークン フロー内でアクションを実行するエンティティを特定します。 これらの要求により、システムは、アクセスを実際に要求しているユーザーや操作を実行しているユーザーを把握できます。
- サブジェクト ファセット要求 (`xms_sub_fct`): 操作が実行されている最終的なサブジェクトを特定します。 複雑な委任シナリオでも適切な帰属を可能にします。
- ID の種類の要求 (`idtyp`): ユーザーとアプリケーションのコンテキストを区別し、適切なポリシー アプリケーションとセキュリティの適用を有効にします。
- ID 関係クレーム (`xms_idrel`): トークンのサブジェクトとリソース テナントの間の関係を説明し、マルチテナントとゲスト アクセスのシナリオをサポートします。

### トークン フロー パターン

エージェントは、それぞれ特定の運用シナリオ向けに設計された、いくつかの異なるトークン フロー パターンに参加します。 詳細については、Microsoft エージェント ID プラットフォームの [auth プロトコル](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-oauth-protocols)を参照してください。

#### ユーザー委任シナリオでのトークン

ユーザー委任シナリオを使用すると、エージェントはユーザーに代わって操作できます。 ダウンストリーム アクセス トークンは、ユーザーの ID をサブジェクトとして保持し、エージェント ID をアクターとして識別します。 マルチインスタンス エージェントの場合、受信したユーザー トークンはブループリントのクライアント ID を対象とします。 単一インスタンス エージェントの場合、ブループリントとエージェント アイデンティティによって共有されるクライアント ID を対象とします。 ダウンストリーム トークンは、エージェントではなく、呼び出される API を対象とします。 このシナリオでは、トークンには次の重要な特性があります。

- 操作全体でユーザー ID コンテキストを維持する
- エージェント ID に付与された委任されたアクセス許可を直接、またはサポートされているブループリントの継承を通じて含めます。
- ユーザー レベルとアプリケーション レベルの両方でポリシー評価を有効にする
- 対話型操作とバックグラウンド操作の両方をサポートする

エージェント ID は委任されたアクセス許可を受け取ります。委任されたアクセス許可は、権限借用の使用時に親エージェント ID ブループリントから直接割り当てまたは継承できます。

#### アプリケーションのみのシナリオでのトークン

アプリケーション専用シナリオとは、エージェント ID がユーザー コンテキストなしで、自身のために自律的に動作するシナリオを指します。

このシナリオでは、トークンには次の重要な特性があります。

- エージェント ID をアクターとサブジェクトの両方として表します。
- テナント管理者によって直接割り当てられたアプリケーション レベルのアクセス許可を含める
- 許可されたアクセス許可の境界内でスコープ外のアクセスを有効にします。 委任されたアクセス許可は適用されません。
- 完全に自律的なバックグラウンド操作をサポートする

#### ユーザーアカウント偽装シナリオにおけるエージェントのトークン

エージェントのユーザー アカウント偽装シナリオを使用すると、エージェントのユーザー アカウントを人間のユーザーのように動作できます。 これらのトークンは、エージェントがユーザーに似たコンテキストを必要とするが、制御された定義済みの ID を持つシナリオをサポートします。

このシナリオでは、トークンには次の重要な特性があります。

- 特殊化されたエージェントのユーザー アカウント ID を使用する
- ユーザー コンテキストの動作パターンを維持する
- スコープ付き委任されたアクセス許可を含める
- エージェント ID への明示的な割り当てを要求する

ブループリント交換パターンでは、エージェント ID ブループリントによってエージェント ID が偽装され、割り当てられたエージェントのユーザー アカウントが偽装されます。 アクセスのスコープは、エージェント ID に割り当てられた委任されたアクセス許可に設定されるため、ユーザー コンテキストを使用して操作する場合でも、エージェントが付与されたアクセス許可を超えないようにします。 エージェントのユーザー アカウントは、エージェント ID に割り当てられている場合にのみ使用でき、個別に認証することはできません。

### 非エージェント API の統合

エージェントと非エージェントのOBOクライアントの両方がサブジェクトの側面を引き継ぎます。 これにより、リソース サーバーはエージェントのサブジェクトに対して適切なポリシーとログを適用できます。 また、トークンが非エージェント中継局を通過する場合でも、適切な属性を有効にします。

### Builder アプリケーションクレーム

エージェントを作成し、Microsoft Entra エージェント IDと統合するプラットフォームは、特別なトークン要求を受け取りません。 これらのプラットフォームでは、認証方法に適した標準トークン要求が使用され、特殊なエージェント要求構造には参加しません。

### テナント モデルとトークンの動作

すべてのトークンには、組織のテナントを表すテナント ID (`tid`) が含まれています。 トークンは、エージェント ID のテナント内でバインドされます。 各エージェント ID は、運用テナントをスコープとするトークンを受け取ります。 エージェント ID は、割り当てられた顧客テナントの外部のリソースにアクセスできません。 サポートされているアクセス許可の継承は、マルチインスタンスのブループリントと子の間の交換に適用されます。単一インスタンス エージェントには直接許可があり、ブループリント プリンシパルはありません。

### トークンの検証

エージェント ID を使用するクライアントは、リソース サーバーで使用するために発行されたアクセス トークンを不透明として扱い、解析を試みないことを期待されます。 ただし、エージェントに発行されたアクセス トークンを受け取るリソース サーバーは、トークンを解析して検証し、承認のために要求を抽出する必要があります。

API の認証ミドルウェアを使用して、クレームを読み取る前にトークンを検証します。 フレームワークのセットアップとアクセス許可の適用については、[Microsoft Entra IDを使用した Web API のセキュリティ保護](https://learn.microsoft.com/ja-jp/entra/agent-id/how-to-validate-agent-tokens-downstream-api)に関するページを参照してください。

リソース サーバーは、次の方法でエージェント トークンを検証する必要があります。

- 標準の OAuth 要求 (aud、exp、iss) の検証
- エージェントの facet claim でエンティティが正しく識別されているか確認する
- トークンの種類に基づくアクセス許可の検証 (委任されたアクセス許可とアプリのみ)
- テナント境界のコンプライアンスの確保

トークン要求を使用すると、ポリシー エンジンは次の処理を行うことができます。

- エージェントと非エージェント クライアントの識別
- 異なるエージェント シナリオを区別する
- 適切な条件付きアクセス ポリシーを適用する
- 正確な監査ログを生成する

### エージェント ID からトークンを検証する

API でサポートされている認証ライブラリを使用して、エージェント ID またはその専用ユーザー アカウントに対して発行されたトークンを検証します。 署名、発行者、対象ユーザー、有効期間を検証し、必要な範囲またはロールを適用します。 [ダウンストリーム API でエージェント トークンを検証する](https://learn.microsoft.com/ja-jp/entra/agent-id/how-to-validate-agent-tokens-downstream-api)を参照してください。 次の ID メタデータ チェックは、トークンの検証や API 承認に取って代わるものではありません。

- エージェント ID とエージェント ブループリントに対してトークンが発行されたかどうかを確認します。

    ```csharp
    HttpContext.User.GetParentAgentBlueprint()
    ```
- エージェントのユーザー アカウント ID に対してトークンが発行されたかどうかを確認します。

    ```csharp
    HttpContext.User.IsAgentUserIdentity()
    ```

これら 2 つの拡張メソッドは、 `ClaimsIdentity` と `ClaimsPrincipal`の両方に適用されます。

### 監査とログの統合

トークン要求は、包括的な監査証跡の基盤を提供します。

- `azp` は、クライアント帰属のための要求エージェント ID を特定する
- `oid` は、リソース アクセス属性のサブジェクトを特定する
- `xms_act_fct` と `xms_sub_fct` は詳細なフロー分析を可能にする
- `tid` ログ内の適切なテナント コンテキストが保証されます
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-user-oauth-flow"} -->
## Microsoft 365でエージェントのユーザー アカウントを使用する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-user-oauth-flow
- Summary: Teams、Exchange、SharePoint、ユーザーベースの Microsoft 365 サービスにおいて、自律型エージェントがエージェントのユーザー アカウントを必要とする場合について説明します。

ほとんどの自律エージェントは、エージェント ID とアプリケーションのアクセス許可を使用して API を呼び出す必要があります。 Microsoft 365 ワークロードにユーザー オブジェクトが必要な場合にのみ、エージェントのユーザー [アカウント](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-users)を作成します。

エージェントのユーザー アカウントは、エージェントの専用ユーザー ID です。 対話型エージェントのサインイン ユーザーではありません。 各アカウントは、エージェント ID と 1 対 1 の関係にあります。

### エージェントにユーザー オブジェクトが必要かどうかを判断する

| Scenario | エージェントのユーザー アカウントは必要ですか? | Guidance |
| --- | --- | --- |
| アプリケーションのアクセス許可をサポートする API を呼び出す | No | エージェント ID とアプリ専用アクセスを使用します。 |
| エージェントを Microsoft Teams チームのメンバーとして追加する | Yes | チーム メンバーシップはディレクトリ ユーザーに割り当てられます。 詳細は、[チームにメンバーを追加する](https://learn.microsoft.com/ja-jp/graph/api/team-post-members)を参照してください。 |
| エージェントに独自のExchange Online メールボックスを付与する | Yes | メールボックスはユーザー オブジェクト用にプロビジョニングされます。 [Exchange Onlineでのユーザー メールボックスの作成を](https://learn.microsoft.com/ja-jp/exchange/recipients-in-exchange-online/create-user-mailboxes)参照してください。 |
| SharePoint または OneDrive の項目を、ユーザーとしてエージェントと直接共有する | Yes | 共有の受信者として、エージェントのユーザー アカウントを使用します。 [ファイルとフォルダーの共有を](https://learn.microsoft.com/ja-jp/sharepoint/modern-experience-sharing-permissions)参照してください。 |
| ユーザーごとにライセンスが付与されたMicrosoft 365 サービスを使用する | Yes | サービスに必要なライセンスのみを割り当てます。 [「ユーザーにライセンスを割り当てる」を](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/assign-licenses-to-users)参照してください。 |

エージェントが人の立ち会いなしに稼働するという理由だけで、エージェント用のユーザー アカウントを作成しないでください。 ターゲット サービスがアプリケーションのアクセス許可またはワークロード固有のアプリケーション アクセス制御をサポートしている場合は、代わりにエージェント ID を使用します。

### アクセスのプロビジョニング

1. [エージェントのユーザー アカウントを作成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-delete-agent-user-account) し、エージェント ID に関連付けます。
2. 必要なMicrosoft 365 ライセンスのみをアカウントに割り当てます。
3. 前の表のサービス ドキュメントに従って、必要なチームにアカウントを追加するか、メールボックスをプロビジョニングするか、必要なSharePointリソースを共有します。
4. ワークロードに必要な Microsoft 365 のスコープ (`Mail.ReadWrite` や `Files.ReadWrite`など) について、[エージェント ID に委任されたアクセス許可を付与](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-agent-access-microsoft-365)します。 エージェント ID は、エージェントのユーザー アカウントとして認証するときに、これらの委任されたアクセス許可を使用します。

ユーザー オブジェクトを作成しても、チーム、メールボックス、サイト、ファイル、または API へのアクセスは許可されません。 ワークロード固有の割り当てを個別に完了します。

### エージェントのユーザー アカウントとして認証する

エージェントのユーザー アカウント フローには、サインインしているユーザーは含まれません。 `WithAgentUserIdentity`を使用して、専用ユーザー アカウントを識別します。 *Microsoft.Identity.Web.AgentIdentities* は、エージェント ID トークンの交換を行います。

この例では、ブループリントから子へのトークンExchangeを使用します。 `Microsoft.Identity.Web.AgentIdentities`（`AddAgentIdentities()`、、トークン取得、HTTP クライアント、トークン キャッシュを含む）を再利用します。 ランタイムでブループリントのクライアント ID と資格情報を構成します。子エージェント ID のクライアント ID とそれに関連付けられているユーザー アカウントを `WithAgentUserIdentity`に渡します。 このエージェント ID Exchange の登録を省略する、単一インスタンスのアプリのみのセットアップに代わるものにしないでください。

次のコードは、完全なホストではなく、エンドポイント フラグメントです。 その`using` ディレクティブを`Program.cs`の先頭にマージし、そのマッピングを`app.Run()`の前に配置します。 メールボックス エンドポイントを公開する前に [、受信 `AgentUser` 承認ポリシー](https://learn.microsoft.com/ja-jp/entra/agent-id/control-user-access-agents#enforce-app-roles-in-the-agent-api) を構成します。 呼び出し元が指定した値ではなく、信頼されたアプリケーション構成からエージェントとアカウントを解決します。

UPN を使用してエージェントのユーザー アカウントを特定します:

```csharp
using System.Net.Http.Headers;
using System.Security.Claims;
using Microsoft.Identity.Abstractions;
using Microsoft.Identity.Web;

app.MapGet("/mailbox", async (
    IAuthorizationHeaderProvider authorizationHeaderProvider,
    IHttpClientFactory httpClientFactory) =>
{
    var options = new AuthorizationHeaderProviderOptions()
        .WithAgentUserIdentity("<agent-identity-client-id>", "<agent-user-upn>");

    string authorizationHeader = await authorizationHeaderProvider
        .CreateAuthorizationHeaderForUserAsync(
            ["https://graph.microsoft.com/.default"],
            options,
            new ClaimsPrincipal());

    HttpClient client = httpClientFactory.CreateClient();
    client.DefaultRequestHeaders.Authorization =
        AuthenticationHeaderValue.Parse(authorizationHeader);

    using HttpResponseMessage response =
        await client.GetAsync("https://graph.microsoft.com/v1.0/me/messages");
    response.EnsureSuccessStatusCode();

    return Results.Content(
        await response.Content.ReadAsStringAsync(),
        "application/json");
})
.RequireAuthorization("AgentUser");
```

または、オブジェクト ID でアカウントを識別します。

```csharp
var options = new AuthorizationHeaderProviderOptions()
    .WithAgentUserIdentity("<agent-identity-client-id>", Guid.Parse("<agent-user-object-id>"));
```

ユーザーがサインインしていないため、 `new ClaimsPrincipal()` を渡します。 ユーザー ID は、要求コンテキストではなく、`WithAgentUserIdentity` から取得されます。 エージェントのユーザー アカウントに、ワークロードに必要な委任されたアクセス許可のみを付与します。 トークン交換を直接実装しないでください。

プロトコル モデルとセキュリティの制約については、[Microsoft Entra エージェント ID 内の OAuth プロトコル](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-oauth-protocols#autonomous-agent-that-acts-as-a-dedicated-user)を参照してください。 完全な API リファレンスについては、[GitHub の Microsoft.Identity.Web](https://github.com/AzureAD/microsoft-identity-web)を参照してください。

承認された受信呼び出し元の場合、 `/mailbox` 呼び出しが成功すると、呼び出し元のメールボックスではなく、構成された **エージェント ユーザーの** メッセージが返されます。 空のメッセージ コレクションは有効な場合があります。 呼び出しが失敗した場合は、ID からアカウントへの関連付け、委任された許可、Exchangeメールボックスのプロビジョニングを個別に確認します。 このサンプルは、そのステータスを受信呼び出し元に転送するのではなく、ダウンストリームの非成功ステータスで例外をスローします。

テスト専用リソースの場合は、作成したワークロード固有のアクセスを削除した後、[エージェントのユーザー アカウントを削除する](https://learn.microsoft.com/ja-jp/entra/agent-id/create-delete-agent-user-account) に従ってください。 共有メールボックスまたはアカウントを削除しないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/agent-users"} -->
## Microsoft Entra エージェント IDでのエージェントのユーザー アカウントについて説明します - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/agent-users
- Summary: エージェントに独自のユーザー アカウントが必要となるタイミング、そのアカウントが親エージェント ID とどのように関連しているか、およびどのような認証およびアクセス制限が適用されるかについて説明します。

エージェントがリソースにアクセスするために独自のユーザー ID を必要とする場合にのみ、エージェントのユーザー アカウントを作成します。 このオプションのアカウントは親エージェント ID に属するものであり、エージェントにサインインする人間のユーザーではありません。 サインインしている人間に代わってエージェントが API を呼び出す場合は、[ユーザーが委任したアクセス](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-call-custom-api-as-user)を使用します。

### エージェントのユーザー アカウント シナリオの例

エージェントがユーザーに代わってタスクを実行したり、自律アプリケーションとして動作したりするには不十分な場合があります。 特定のシナリオでは、エージェントはユーザーとして機能し、基本的にデジタル ワーカーとして機能する必要があります。 エージェントのユーザー アカウントが適用されるシナリオの例を次に示します。

- 組織には、メールボックス、チャット アクセス、人事システムへの組み込みを持つチーム メンバーとして機能する長期的なデジタル従業員が必要です。
- エージェントは、ユーザー ID でのみ利用できる API やリソースにアクセスする必要があります。
- エージェントは、チーム メンバーとしてコラボレーション ワークフローに参加する必要があります。

このような理由から、エージェントのユーザー アカウントが作成されます。 エージェントのユーザー アカウントは省略可能であり、エージェントがユーザーとして機能するか、ユーザー アカウントに制限されたリソースにアクセスする必要がある対話のためにのみ作成する必要があります。

### エージェントのユーザー アカウント

エージェントのユーザー アカウントは、Microsoft Entra内のユーザー ID のサブタイプを表します。 これらの ID は、エージェント アプリケーションがユーザー ID が必要なコンテキストでアクションを実行できるように設計されています。 エージェントのユーザー アカウントは、非エージェント のサービス プリンシパルまたはアプリケーション ID とは異なり、要求 `idtyp=user`を持つトークンを受け取り、ユーザー ID を特に必要とする API とサービスにアクセスできるようにします。 また、非人間 ID に必要なセキュリティ制約も維持されます。

エージェントのユーザー アカウントは自動的に作成されません。 親エージェント ID に接続する明示的な作成プロセスが必要です。 この親子関係は、エージェントのユーザー アカウントがどのように機能し、Microsoft Entraで保護されているかを理解するための基礎となります。 確立されると、この関係は不変であり、エージェントのユーザー アカウントのセキュリティ モデルの基礎として機能します。 リレーションシップは 1 対 1 (1:1) のマッピングです。 各エージェント ID には、最大で 1 つのエージェントのユーザー アカウントを関連付けることができます。各エージェントのユーザー アカウントは、1 つの親エージェント ID にリンクされ、それ自体は 1 つのエージェント ID ブループリント アプリケーションにリンクされます。

エージェントのユーザー アカウント:

- また、エージェント ID ブループリントを使用して作成されます。
- 常に、作成時に指定された特定のエージェント ID に関連付けられます。
- エージェントの IDと は別に、固有の識別子を持ちます。
- 関連付けられているエージェント ID に発行されたトークンを提示することによってのみ認証できます。

[Image: エージェントのユーザー アカウントとエージェント ID の関係を示す図。]

### エージェントのユーザー アカウントとエージェント ID の関係

エージェント ID ブループリントには、エージェントのユーザー アカウントを作成するための既定のアクセス許可がありません。これは、この機能は省略可能であり、必ずしも必要とは限らないためです。 これは、エージェント ID ブループリントに明示的に付与する必要があるアクセス許可です。

エージェントのユーザー アカウントは、エージェント ID ブループリントを使用して作成されます。 適切なアクセス許可が付与されると、エージェント ID ブループリントはエージェントのユーザー アカウントを作成し、特定のエージェント ID との親関係を確立できます。 エージェント ID は、エージェントのユーザー アカウントの親と見なされます。

管理者は、エージェントのユーザー アカウントのライフサイクルを管理します。 管理者ユーザーは、その機能が不要になったら、エージェントのユーザー アカウントを削除できます。

### 認証とセキュリティ モデル

エージェントのユーザー アカウントの認証モデルは、人間のユーザー アカウントと大きく異なります。

- **ブループリント資格情報**: ブループリントは、構成された資格情報 (フェデレーション ID 資格情報など) を使用して認証します。 関連付けられたエージェント ID は、その親リレーションシップを通じて専用エージェント ユーザーのトークンを取得します。 フェデレーション資格情報、パスワード、または証明書をエージェント ユーザー アカウントに直接割り当てないでください。 交換については、「 [エージェント ユーザーの OAuth フロー](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-user-oauth-flow)」を参照してください。
- **制限付き資格情報モデル**: エージェントのユーザー アカウントには、パスワードなどの通常の資格情報がありません。 その代わり、親リレーションシップを通じて提供された資格情報の使用に限定されます。 資格情報に対するこの制限と対話型サインインの制限により、エージェントのユーザー アカウントを標準のユーザー アカウントのように使用できなくなります。
- **借用のメカニズム**: 関連付けられているエージェント ID は、その子エージェントのユーザー アカウントを借用できます。 これにより、親のビジネス ロジックはトークンを取得し、必要に応じてエージェントのユーザー アカウントとして機能できます。

### エージェントのユーザー アカウントの機能

エージェントのユーザー アカウントには、Microsoft 365やその他の環境内で効果的に機能できる機能があります。

- エージェントのユーザー アカウントは、動的グループを含むMicrosoft Entra グループに追加でき、それらのグループに付与されたアクセス許可を継承できます。 ただし、ロール割り当て可能なグループに追加することはできません。
- エージェントのユーザー アカウントは、リソースにアクセスし、通常は人間のユーザー用に予約されている他の共同作業機能を利用できます。
- エージェントのユーザー アカウントは、人間のユーザーと同様に、管理単位に追加できます。
- エージェントのユーザー アカウントにはライセンスを割り当てることができます。多くの場合、Microsoft 365リソースをプロビジョニングするために必要です。

### セキュリティの制約

エージェントのユーザー アカウントは、適切な使用を確保するために、特定のセキュリティ制約の下で動作します。

- 資格情報の制限: エージェントのユーザー アカウントは、パスワードやパスキーなどの資格情報を持つことができません。 サポートされている資格情報の種類は、親へのエージェント ID 参照のみです。 そのため、エージェントのユーザー アカウントがユーザーとして動作する場合でも、その資格情報は機密クライアント資格情報です。
- 管理ロールの制限: エージェントのユーザー アカウントに特権管理者ロールを割り当てることはできません。 この制限により、重要なセキュリティ境界が提供され、特権の昇格を防ぐことができます。 エージェントのユーザー アカウントは、カスタム ロールで割り当てることができます。
- アクセス許可モデル: 通常、エージェントのユーザー アカウントにはゲスト ユーザーに似たアクセス許可があり、ユーザーとグループを列挙するための機能が追加されています。

### Microsoft 365のエージェント ユーザー アカウントのプロビジョニング

メールボックス、Teams プレゼンス、人事システム統合などのデジタル ワーカー機能を使用してエージェントのユーザー アカウントを完全にプロビジョニングするには、Microsoft Teamsを使用してエージェントを作成します。 エージェント 365 とエージェント 365 SDK は、エージェント ユーザー アカウントがMicrosoft 365に完全に参加するための基盤を提供します。

Note

Microsoft Graph API を介してエージェントのユーザー アカウントを直接作成すると、Microsoft Entraで ID が確立されますが、Microsoft 365機能はプロビジョニングされません。 Graph APIアプローチは、Microsoft 365参加を必要としないシナリオにのみ使用します。

詳細については、[Microsoft 365 エージェント SDKドキュメント](https://learn.microsoft.com/ja-jp/microsoft-365/agents-sdk/)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/aspnet-core-authenticate-users"} -->
## ASP.NET Core エージェント API に対するユーザーの認証 - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-authenticate-users
- Summary: ASP.NET Core エージェント API を構成して、サインインしているユーザーのアップストリーム クライアントによって取得されたアクセス トークンを検証します。

アップストリーム クライアントがユーザーをサインインさせ、アクセス トークンをエージェント API に送信します。 この記事では、ASP.NET Core エージェント API を構成してそのトークンを検証し、ユーザーをサインインさせ、`/whoami`を呼び出すローカル テスト クライアントを示します。

認証により、呼び出し元の ID が確立されます。 [エージェントへのユーザー アクセスを制御](https://learn.microsoft.com/ja-jp/entra/agent-id/control-user-access-agents)することで、その ID がエージェントを呼び出せるかどうかが個別に決定されます。

### Prerequisites

- [エージェントの ID 作成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-single-instance-agent)を完了し、テナントの有効化と管理者への引き継ぎを含めます。 共有クライアント ID とエージェント ID のオブジェクト ID を記録します。
- [.NET 10 SDK](https://learn.microsoft.com/ja-jp/dotnet/core/install/)。 例では、Microsoft.Identity.Web 4.17.0 を使用します。
- ユーザーをサインインさせ、エージェント API のアクセス トークンを要求できるアップストリーム クライアント アプリケーション、または ローカル テスト クライアントを登録するためのアクセス許可。
- プレビューの同意手順については、追加の委任された Graph アクセス許可 `DelegatedPermissionGrant.ReadWrite.All` に対する管理者権限を持つ[管理クライアント](https://learn.microsoft.com/ja-jp/entra/agent-id/create-single-instance-agent#set-up-the-management-client)。 これらの委任されたアクセス許可に同意する権限を持つ管理者を使用します。 [テナント全体の管理者同意の付与](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/grant-admin-consent) から、サポート対象のロールの中で権限が最も低いものを選択し、追加のプレビュー同意要件については、Microsoft の担当者にご確認ください。
- ローカル テスト用の信頼されたローカル HTTPS 開発証明書。 `dotnet dev-certs https --trust`を実行し、開発用コンピューターで信頼プロンプトを承認します。 証明書の検証を無効にしないでください。

### ローカル テスト クライアントを登録する

すでに、ユーザーをサインインさせ、エージェントを呼び出すクライアントが既にある場合は、このセクションをスキップしてください。 このテスト クライアントは、別のエージェント ID ではなく、独立した通常のアプリ登録です。

1. エージェントのテナントに、**Agent API テスト クライアント**という名前の[シングル テナント アプリケーションを登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)します。
2. **認証**セクションで、リダイレクト URI (`http://localhost`) を指定して、**モバイルとデスクトップ アプリケーション**のプラットフォームを追加します。 クライアント シークレットは必要ありません。
3. その**アプリケーション (クライアント) ID**を記録します。 [**エンタープライズ アプリケーション**] で、対応するアプリケーションを見つけて、その **オブジェクト ID** を記録します。 トークン要求ではクライアント ID が使用されます。同意許可では、エンタープライズ アプリケーションのオブジェクト ID が使用されます。

クライアントはブラウザーと PKCE を使用します。 ループバック リダイレクトは、承認応答をローカルで受信します。API 呼び出しでは引き続き HTTPS が使用されます。

### 委任されたアクセス許可を構成する

アップストリーム クライアントには、サインインしているユーザーのエージェント API を呼び出すために委任されたアクセス許可が必要です。

1. ブループリントで、 [識別子 URI と委任されたスコープを公開します](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#configure-identifier-uri-and-scope)。 このチュートリアルのスコープ値として `access_agent` を使用します。 既存のスコープを保持し、 `api.requestedAccessTokenVersion` を `2`に設定します。
2. アップストリーム クライアントの `requiredResourceAccess`でそのスコープを宣言します。 共有エージェント クライアント ID を `resourceAppId` として使用し、公開されているスコープの GUID を `"type": "Scope"`と共に使用します。
3. 次のセクションで説明するように、テスト ユーザーに対してアップストリーム クライアントへのアクセス権を付与します。 プレビュー期間中、ブラウザーの同意では、リソースとしてのエージェント ID はサポートされません。

詳細については、[Web API にアクセスするためのクライアント アプリケーションの構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-access-web-apis)と [Microsoft ID プラットフォームにおけるアクセス許可と同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)を参照してください。

そのクライアントの種類の認証フローに従って、アップストリーム クライアントを構成します。 たとえば、 [OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)を参照してください。 完全修飾エージェント API スコープを要求します。

```text
api://<agent-client-id>/access_agent
```

アップストリーム クライアントで認証ライブラリを使用します。 ID トークンまたは認可コードをエージェント API に送信しないでください。

### アップストリーム クライアントにアクセスを許可する

エージェントの実行時の資格情報ではなく、これらのMicrosoft Graph要求には管理クライアントを使用します。 この許可は、アップストリーム クライアントがエージェントを呼び出す権限を与えます。ダウンストリーム API へのアクセス権はエージェントに付与されません。

要求を実行する前に、Microsoft Entra 管理センターで**管理アプリの**登録を開きます。 **API のアクセス許可**で、**アクセス許可の追加**&gt;**Microsoft Graph**&gt;**委任アクセス許可**の順に選択し、`DelegatedPermissionGrant.ReadWrite.All` を追加して、承認アクセス許可を持つ管理者に同意の付与を依頼してください。 プロビジョニングから 2 つの管理アクセス許可を除外してください。 エージェントまたはテスト クライアントにこれらのアクセス許可を追加しないでください。

次の3つの同意済みスコープすべてに再接続:

```powershell
Disconnect-MgGraph
Connect-MgGraph -ClientId "<management-app-client-id>" `
    -TenantId "<tenant-id>" `
    -Scopes "AgentIdentityBlueprint.ReadWrite.All", "AgentIdentity.ReadWrite.All", "DelegatedPermissionGrant.ReadWrite.All" `
    -ContextScope Process
```

[管理クライアントの設定](https://learn.microsoft.com/ja-jp/entra/agent-id/create-single-instance-agent#set-up-the-management-client)に記載されているとおり、`Invoke-MgGraphRequest` を使用します。

1. 既存の適用可能なグラントを確認します。

    ```http
    GET https://graph.microsoft.com/v1.0/oauth2PermissionGrants?$filter=clientId eq '<upstream-client-service-principal-object-id>' and resourceId eq '<agent-identity-object-id>'
    ```

    ページングに従ってください。 該当するテナント全体の許可、またはテスト ユーザー向けの許可には、既に `access_agent` が含まれている可能性があります。
2. 該当する許可が存在しない場合は、サインインする 1 人のユーザーにアクセス権を付与します。

    ```http
    POST https://graph.microsoft.com/v1.0/oauth2PermissionGrants
    Content-Type: application/json
    
    {
      "clientId": "<upstream-client-service-principal-object-id>",
      "resourceId": "<agent-identity-object-id>",
      "consentType": "Principal",
      "principalId": "<user-object-id>",
      "scope": "access_agent"
    }
    ```

    `clientId` と `resourceId` はサービス プリンシパル **オブジェクト ID** であり、OAuth クライアント ID ではありません。 そのユーザーの許可が既に存在するがスコープがない場合は、 [OAuth2 アクセス許可の許可スコープ](https://learn.microsoft.com/ja-jp/graph/api/oauth2permissiongrant-update) を既存のスコープと必要なスコープの和集合で更新します。 重複するスコープを作成したり、関連のないスコープを削除したりしないでください。
3. 後処理のために、付与の `id` を記録しておいてください。 テスト クライアントを実行する際は、そのユーザーとしてサインインしてください。 エージェント リソースに対して、新しい同意プロンプトを強制的に表示しないでください。

### トークンの検証を構成する

エージェント API プロジェクトがまだない場合は作成します。

```dotnetcli
dotnet new webapi --framework net10.0 --name AgentApi
cd AgentApi
```

プロジェクト ディレクトリから `Microsoft.Identity.Web` をインストールします。

```dotnetcli
dotnet add package Microsoft.Identity.Web --version 4.17.0
```

`appsettings.json` でエージェント API を構成します:

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "<tenant-id>",
    "ClientId": "<agent-client-id>"
  }
}
```

プロジェクトの `Program.cs` を次のコードに置き換えます。 呼び出し元の検証済み ID を返す前に、 `access_agent` スコープが必要です。

```csharp
using System.Security.Claims;
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.Resource;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddMicrosoftIdentityWebApiAuthentication(
    builder.Configuration);
builder.Services.AddAuthorization();

var app = builder.Build();

app.UseAuthentication();
app.UseAuthorization();

app.MapGet("/whoami", (HttpContext context) =>
{
    context.VerifyUserHasAnyAcceptedScope("access_agent");

    ClaimsPrincipal user = context.User;
    string? objectId = user.GetObjectId();
    string? tenantId = user.GetTenantId();

    return Results.Ok(new { objectId, tenantId });
})
.RequireAuthorization();

app.Run();
```

`AddMicrosoftIdentityWebApiAuthentication` は、トークンの署名、発行者、対象者、有効期間を検証します。 これにより、承認ポリシーはスコープ、アプリロール、その他のクレームを評価できるようになります。

`VerifyUserHasAnyAcceptedScope` は、`access_agent` のアクセス許可を含まない有効なトークンを拒否します。

`GetObjectId()`と`GetTenantId()`を使用して、安定した ID を読み取る。 これらのヘルパーは、元の JWT クレーム名と、認証ミドルウェアによってマップされたクレーム名の両方を処理します。

### リクエスト パスを理解する

1. アップストリーム クライアントがユーザーをサインインさせます。
2. クライアントは、`access_agent` のアクセス トークンを取得します。
3. クライアントは `Authorization: Bearer <token>` をエージェント API に送信します。
4. ASP.NET Core認証ミドルウェアは、トークンを検証します。
5. エージェント API は、その認可ポリシーを適用します。

### テスト クライアントを実行する

エージェント API を起動します。

```dotnetcli
dotnet run --urls https://localhost:5001
```

別のターミナルで、エージェント API ディレクトリの外部にコンソール プロジェクトを作成します。

```dotnetcli
dotnet new console --framework net10.0 --name AgentTestClient
cd AgentTestClient
dotnet add package Microsoft.Identity.Client
```

コンソール プロジェクトの `Program.cs` をこのコードに置き換えます。 テナント ID、テスト クライアントのクライアント ID、およびエージェントの共有クライアント ID を置き換えます:

```csharp
using System.Net.Http.Headers;
using Microsoft.Identity.Client;

var client = PublicClientApplicationBuilder.Create("<upstream-client-id>")
    .WithAuthority("https://login.microsoftonline.com/<tenant-id>")
    .WithRedirectUri("http://localhost")
    .Build();

var result = await client
    .AcquireTokenInteractive(["api://<agent-client-id>/access_agent"])
    .ExecuteAsync();

using var http = new HttpClient();
http.DefaultRequestHeaders.Authorization =
    new AuthenticationHeaderValue("Bearer", result.AccessToken);
using var response = await http.GetAsync("https://localhost:5001/whoami");
Console.WriteLine($"HTTP {(int)response.StatusCode}");
response.EnsureSuccessStatusCode();
Console.WriteLine(await response.Content.ReadAsStringAsync());
```

`dotnet run` を実行し、同意の付与で指定されたユーザーとしてサインインしてください。 `HTTP 200`、およびそのユーザーのオブジェクト ID とテナント ID が返されます。 トークンなしで `/whoami` へのリクエストは、`401` を返す必要があります。 トークンをログに記録したり、その代わりに ID トークンを使用したりしないでください。

API が別の委任されたスコープを公開しており、テスト クライアントがそのスコープへの同意を付与している場合は、そのスコープのみを対象とするトークンも要求し、`/whoami` を呼び出します。 トークンにエージェント API の対象ユーザーが存在するが、 `access_agent`がなく、要求が拒否されていることを確認します。 このオプションのスコープ否定テストには、2 番目のスコープが必要です。最小限のローカル セットアップでは、 `access_agent`のみが定義されます。 別の対象者向けのトークンは、対象者の検証を行うものであり、スコープの承認を行うものではありません。

サインインに失敗した場合は、エージェントの構成を変更する前に、テスト クライアントのリダイレクト URI とユーザーごとの許可を確認します。 HTTPS が失敗した場合は、検証をバイパスするのではなく、開発証明書の信頼設定を修正します。

### ローカル テストをクリーンアップする

完了したら、両方のプロジェクトを停止してください。 次のタスクに進む場合は、テスト クライアントとエージェントの登録を保持します。 テスト許可が不要になったら、クライアント アプリの登録を削除する前に、管理クライアントで `DELETE https://graph.microsoft.com/v1.0/oauth2PermissionGrants/<grant-id>` を使用して削除します。 他のユーザーが使用している共有クライアントや付与は削除しないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/aspnet-core-call-azure-api-as-user"} -->
## ASP.NET Coreを使用してユーザーとしてAzure サービスを呼び出す - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-call-azure-api-as-user
- Summary: エージェント ID とオンビハーフオブ フローを使用して、サインインしているユーザーのために Azure サービスを呼び出します。

アップストリーム クライアントがサインインしているユーザーのためにエージェント API を呼び出し、エージェントがそのユーザーのために Azure サービスを呼び出す場合は、OAuth On-Behalf-Of (OBO) フローを使用します。

エージェント API は、アップストリーム クライアントからのアクセス トークンを検証します。 Microsoft.Identity.Web はその後、通常の confidential-client OBO を使用して、サインインしているユーザーの Azure アクセス トークンを取得します。 ユーザーのAzure ロールの割り当てによって、ダウンストリーム呼び出しがアクセスできるリソースが決まります。

### Prerequisites

- [ASP.NET Core エージェント API に対するユーザーの認証](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-authenticate-users)を完了します。
- エージェント ID ブループリント上の資格情報。 ローカル テストの場合は、 [登録済みの証明書とローカル資格情報の構成](https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-custom#configure-a-local-development-credential)を使用します。 運用環境でマネージド ID フェデレーション認証情報を使用します。
- Azure サービスの委任されたスコープを使用するためのエージェント ID に対する[ユーザーまたは管理者の同意](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-agent-access-microsoft-365)。
- 必要なスコープでサインインしているユーザーに割り当てられたAzure RBAC ロール。

### パッケージをインストールする

```dotnetcli
dotnet add package Microsoft.Identity.Web
```

### ブループリント認証情報を設定する

受信トークンを検証する同じ `AzureAd` セクションを使用し、ブループリント資格情報を追加します。

マネージド ID の例では、その ID が割り当てられ、フェデレーションが構成されたAzure ホストが必要です。 ワークステーションでは、代わりに前提条件のローカル証明書構成を使用します。Azure CLIにサインインしても、マネージド ID 構成はローカルで動作しません。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "<tenant-id>",
    "ClientId": "<agent-client-id>",
    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity",
        "ManagedIdentityClientId": "<managed-identity-client-id>"
      }
    ]
  }
}
```

Warning

セキュリティ リスクのために、エージェント ID ブループリントの運用環境では、クライアント シークレットをクライアント資格情報として使用しないでください。 代わりに、マネージド ID またはクライアント証明書を使用 [するフェデレーション ID 資格情報 (FIC)](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-config-app-trust-managed-identity) などのより安全な認証方法を使用してください。 これらの方法により、アプリケーション構成内に機密性の高いシークレットを直接格納する必要がなくなり、セキュリティが強化されます。

### トークン検証と OBO の構成

認証チュートリアルのエージェント API の`Program.cs`を次のブロックに置き換え、その後に **Call Azure Resource Manager** のエンドポイントに置き換えます。 2 つ目のアプリケーション ビルダーまたは `app.Run()`を追加しないでください。 このサンプルでは、メモリ内トークン キャッシュを使用します。

```csharp
using System.Net.Http.Headers;
using Microsoft.Identity.Abstractions;
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.Resource;

var builder = WebApplication.CreateBuilder(args);

builder.Services
    .AddMicrosoftIdentityWebApiAuthentication(builder.Configuration)
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();

builder.Services.AddHttpClient();
builder.Services.AddAuthorization();

var app = builder.Build();

app.UseAuthentication();
app.UseAuthorization();
```

### Azure Resource Manager を呼び出す

認証された`CreateAuthorizationHeaderForUserAsync`で`HttpContext.User`を使用します。 プロバイダーは、エージェントの構成済みのクライアント ID とブループリント資格情報を使用します。

次のエンドポイントは、エージェント API の`access_agent` スコープを適用し、委任されたAzure Resource Manager トークンを要求し、ユーザーに表示されるサブスクリプションを一覧表示します。

```csharp
app.MapGet("/azure-subscriptions", async (
    HttpContext context,
    IAuthorizationHeaderProvider authorizationHeaderProvider,
    IHttpClientFactory httpClientFactory) =>
{
    context.VerifyUserHasAnyAcceptedScope("access_agent");

    string authorizationHeader = await authorizationHeaderProvider
        .CreateAuthorizationHeaderForUserAsync(
            ["https://management.azure.com/user_impersonation"],
            claimsPrincipal: context.User);

    HttpClient client = httpClientFactory.CreateClient();
    client.DefaultRequestHeaders.Authorization =
        AuthenticationHeaderValue.Parse(authorizationHeader);

    using HttpResponseMessage response = await client.GetAsync(
        "https://management.azure.com/subscriptions?api-version=2022-12-01");
    response.EnsureSuccessStatusCode();

    return Results.Content(
        await response.Content.ReadAsStringAsync(),
        "application/json");
})
.RequireAuthorization();

app.Run();
```

返される認可ヘッダーには、`Bearer` スキームが含まれます。 目的のAzure サービスにのみ送信し、返したりログに記録したりしないでください。

別のAzure サービスの場合は、そのサービスによって文書化された委任されたスコープ、エンドポイント、およびAzure RBAC ロールを使用します。

### Azure呼び出しを確認する

1. エージェント API を、構成された資格情報が利用可能な環境で `dotnet run --urls https://localhost:5001` を指定して起動します。
2. [ローカル テスト クライアント](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-authenticate-users#run-the-test-client)で、要求 URL を `https://localhost:5001/azure-subscriptions` に変更します。 要求されたスコープは、Azure Resource Managerスコープではなく、`api://<agent-client-id>/access_agent`のままにします。
3. クライアントを実行し、両方の同意付与の対象となるユーザーとしてサインインします。 `HTTP 200`と JSON サブスクリプションの一覧が表示されるはずです。 空のリストは、ユーザーに表示されるサブスクリプションがない場合に有効なことがあります。ユーザーに想定される Azure へのアクセス権と照らし合わせてください。
4. トークンなしでエージェント エンドポイントを呼び出し、`401 Unauthorized` を確認します。

トークンの取得時に同意が欠落していると報告された場合は、エージェント ID に委任されている Azure のアクセス許可を確認してください。 Azure呼び出しが拒否された場合、または予想されるサブスクリプションがない場合は、サインインしているユーザーのAzure RBAC の割り当てを個別に確認します。 サンプルの `EnsureSuccessStatusCode` は、ダウンストリーム障害で例外をスローします。そのステータスはクライアントに転送されません。 トークンではなく、相関 ID とリクエスト時刻を記録します。

作業が終わったら、API とテスト クライアントを停止してください。 手順に従って[ローカル エージェント認証テストをクリーンアップ](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-authenticate-users#clean-up-the-local-test)し、作成したテスト固有の許可またはAzureロールの割り当てのみを削除します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/aspnet-core-call-graph-as-user"} -->
## ASP.NET Coreを使用してユーザーとしてMicrosoft Graphを呼び出す - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-call-graph-as-user
- Summary: GraphServiceClient を構成し、エージェント ID を通じて、サインイン済みのユーザーに代わって Microsoft Graph を呼び出すようにします。

Microsoft Graph を使用して、エージェント API を通じてサインインしているユーザーのプロフィールを取得します。

この記事では、クライアントはエージェント API トークンを使用してエージェントを呼び出します。 Microsoft.Identity.Web は、別の対話型サインインを開始することなく、これを委任型 Graph トークンと交換します。

### Prerequisites

- ローカルのテスト クライアントを含め、[ASP.NET Core エージェント API に対するユーザーの認証](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-authenticate-users)を完了します。
- [ブループリントの資格情報と OBO サービス](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-call-custom-api-as-user#configure-the-blueprint-credential)を再利用します。 この Graph の例では、そのチュートリアルのカスタム ダウンストリーム API 登録、同意付与、またはローカル API プロジェクトは必要ありません。
- ブループリントに対して、Microsoft Graph の委任アクセス許可 `User.Read` を宣言し、テストユーザーの[エージェント ID に Microsoft Graph の委任アクセス許可を付与](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-agent-access-microsoft-365)します。 クライアントからエージェントへの同意は、エージェントに Graph へのアクセスを許可しません。

### Microsoft Graphの追加

統合パッケージをインストールします:

```dotnetcli
dotnet add package Microsoft.Identity.Web.GraphServiceClient
```

親記事で構成されたサービスに、`GraphServiceClient` を登録します。 たとえば、`options.BaseUrl` を `https://graph.microsoft.com/v1.0`、`options.Scopes` を `["User.Read"]` に設定して `builder.Services.AddMicrosoftGraph` を呼び出します。 これにより、着信エージェント API のアクセス許可ではなく、ダウンストリーム Graph アクセスが構成されます。

この登録を、エージェント API の `Program.cs` 内の `builder.Build()`の前に配置してください。

```csharp
builder.Services.AddMicrosoftGraph(options =>
{
    options.BaseUrl = "https://graph.microsoft.com/v1.0";
    options.Scopes = ["User.Read"];
});
```

### Microsoft Graph を呼び出す

`GraphServiceClient` は、要求に含まれる認証済みユーザーのアサーションと、構成された共有クライアント ID を使用します。 `RequestAppToken`またはエージェント ID のオーバーライドを設定しないでください。この呼び出しでは、通常の委任されたアクセスが使用されます。

`graphClient.Me.GetAsync()` を呼び出す前に、認証を要求し、受信側の `access_agent` スコープを確認します。 受信したトークンはエージェント API 用です。Microsoft.Identity.Web は、Microsoft Graph 用に別のトークンを取得します。

次の `using` ディレクティブを `Program.cs`の先頭にあるディレクティブとマージし、エンドポイントを単一の `app.Run()`の前に配置します。 親チュートリアルでは、カスタム API エンドポイントを省略できます。

```csharp
using Microsoft.Graph;
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.Resource;

app.MapGet("/graph-me", async (
    HttpContext context,
    GraphServiceClient graphClient) =>
{
    context.VerifyUserHasAnyAcceptedScope("access_agent");

    var user = await graphClient.Me.GetAsync();

    return Results.Ok(new
    {
        user?.Id,
        user?.DisplayName,
        user?.UserPrincipalName
    });
})
.RequireAuthorization();
```

この例では、 `User.Read`が必要です。 Graph 呼び出しに必要な委任されたアクセス許可のみを追加します。

### Graph 呼び出しを確認する

`dotnet run --urls https://localhost:5001`を使用してエージェント API を起動します。 [ローカル テスト クライアント](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-authenticate-users#run-the-test-client)で、要求 URL のみを `https://localhost:5001/graph-me` に変更し、エージェント API スコープを保持します。 両方の許可の対象となるユーザーとしてサインインします。 `HTTP 200` とそのユーザーのプロファイルが返されることが予想されます。ここで、`id` は `/whoami` によって返されたオブジェクト ID と一致します。

トークンのない呼び出しは、 `401`を返す必要があります。 トークン取得で同意が不足していると報告される場合は、エージェントから Graph への許可を、クライアントからエージェントへのアクセスとは別に確認します。 OBO は対話型の同意プロンプトを表示できません。 プロジェクトが完了したら、プロジェクトを停止し、手順に従って、テスト専用リソースに対する[ローカル エージェント認証テストをクリーンアップ](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-authenticate-users#clean-up-the-local-test)してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/aspnet-core-fleet-authenticate-users"} -->
## ユーザーを認証し、ASP.NET Coreを使用してフリート内のエージェントに要求をルーティングする - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-fleet-authenticate-users
- Summary: 共有 ASP.NET Core ランタイムに対してユーザー アクセス トークンを 1 回検証し、各要求をエージェントにルーティングし、エージェントごとのアクセスを強制します。

ユーザーは、ブループリントの `access_agent` スコープのアクセス トークンを使用してフリート エージェントを呼び出します。 フリート内のすべてのエージェントがそのオーディエンスを共有するため、トークン検証ではユーザーが誰であるかを証明できますが、使用が許可されているのがどのエージェントかを特定することはできません。 ランタイムは、各要求をエージェントにルーティングし、エージェントごとのアクセス制御を自ら実施します。

### Prerequisites

- [ASP.NET Core を使用して、フリート内のエージェントとしてコール API](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-fleet-call-apis-as-agent)を呼び出します。
- スコープ`access_agent`。
- ユーザーをサインインさせ、スコープ `api://<agent-identity-blueprint-client-id>/access_agent`を要求するアップストリーム クライアントです。

### トークンの検証を構成する

トークンの検証は、1 つのエージェントの場合と同じです。 ブループリントのクライアント ID を、想定される対象者として指定します。 アップストリーム クライアントのセットアップと検証の詳細については、「[ASP.NET Core エージェント API に対するユーザーの認証](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-authenticate-users)」を参照してください。

フリートを呼び出すことができるユーザーを制限するには、ブループリント プリンシパル [に対するアプリ ロールの割り当てが必要](https://learn.microsoft.com/ja-jp/entra/agent-id/control-user-access-agents) です。 これらのアプリ ロールは、フリート内のすべてのエージェントに適用されます。

### エージェントごとのアクセスを強制する

各エージェントを使用できるユーザーを決定し、その決定をランタイムに格納します。 たとえば、エージェントの所有者がそのエージェントを共有しているユーザーとグループを記録します。 ランタイムがすべての要求でチェックするアクセス ポリシーを定義します。

```csharp
using System.Security.Claims;

public interface IAgentAccessPolicy
{
    Task<bool> CanUseAgentAsync(ClaimsPrincipal user, string agentId);
}
```

`tid` と `oid` のクレームによってユーザーを識別します。 ユーザー プリンシパル名または電子メールを安定したキーとして使用しないでください。

共有レコードに対して `IAgentAccessPolicy` を実装し、依存関係の挿入に登録してから、エンドポイントをマッピングします。 インターフェースだけでは、アクセス制御は行われません。

### リクエストをエージェントにルーティングする

ランタイムのエージェント ID をルート設定に配置します。 トークンを検証し、エージェントが存在するかどうかを確認し、エージェントを実行する前にアクセス ポリシーを確認します。

```csharp
using Microsoft.Identity.Web.Resource;

app.MapPost("/agents/{agentId}/messages", async (
    string agentId,
    HttpContext context,
    IAgentDirectory directory,
    IAgentAccessPolicy accessPolicy) =>
{
    context.VerifyUserHasAnyAcceptedScope("access_agent");

    if (await directory.FindAsync(agentId) is null
        || !await accessPolicy.CanUseAgentAsync(context.User, agentId))
    {
        return Results.NotFound();
    }

    // Run the agent for this request.
    return Results.Accepted();
})
.RequireAuthorization();
```

エンドポイントは、不明なエージェントとユーザーが使用できないエージェントの両方に対して `404 Not Found` を返します。そのため、呼び出し元はフリート内の他のエージェントを検出できません。 これらのチェックに合格したら、要求の処理中に行われたすべてのトークン要求に対して `agentId` を使用します。

エージェント作業を追加する前に、あるエージェントにアクセスできるが、別のエージェントにはアクセスできないユーザーとテストします。 許可された要求は、プレースホルダー `202 Accepted` の応答が返されます。他のエージェントや未知のエージェントへの要求に対しては、`404 Not Found` が返されます。 拒否された要求がエージェントの動作を実行せず、ダウンストリーム トークンも要求しないことを確認します。 プレースホルダー応答は、ルーティングとアクセス チェックを検証するものであり、エージェントの実行を検証するものではありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/aspnet-core-fleet-call-apis-as-agent"} -->
## ASP.NET Core を使用して、フリート内のエージェントとして API を呼び出す - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-fleet-call-apis-as-agent
- Summary: 多数のエージェントをホストする共有 ASP.NET Coreランタイム内の各アプリ専用トークン要求のエージェント ID を選択します。

フリートでは、ランタイムは 1 つのブループリント資格情報で、多くのエージェント向けのアプリ専用トークンを取得します。 エージェント ディレクトリでエージェントの ID 情報を参照し、各トークン要求で `WithAgentIdentity` に渡します。 それ以外の場合、トークン要求は 1 つのエージェントの場合と同じです。

### Prerequisites

- 「[ASP.NET Core を使用してフリートのエージェント ID をプロビジョニングする](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-fleet-provision-agent-identities)」の手順を完了させておく。
- 対象 API に対するアプリケーション アクセス許可 ([エージェント ID に付与されているもの](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-application-permissions-agent-identity)、または[ブループリントから継承されたもの](https://learn.microsoft.com/ja-jp/entra/agent-id/set-up-blueprint-agent-fleet#optionally-configure-inheritable-permissions))。
- ランタイムから到達可能な Redis サービス。 接続資格情報に対してホスティング プラットフォームの保護された構成を使用して、ランタイムの構成に `Redis:ConnectionString` を設定します。

### パッケージをインストールする

```dotnetcli
dotnet add package Microsoft.Identity.Web
dotnet add package Microsoft.Identity.Web.AgentIdentities
dotnet add package Microsoft.Extensions.Caching.StackExchangeRedis
```

### ランタイムを構成する

プロビジョニング サービスと同じ `AzureAd` セクションとブループリント資格情報を使用します。 エージェント ID のサポートと分散トークン キャッシュを登録します。

ASP.NET Core ランタイムでは、`builder.Build()` の前にこれらの登録を適用します。 スニペットはそのプロジェクトを拡張します。これらは完全な `Program.cs`ではありません。 スタートアップ パイプラインを保持し、プロビジョニング手順から永続的な `IAgentDirectory` 実装を登録します。

```csharp
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

builder.Services
    .AddMicrosoftIdentityWebApiAuthentication(builder.Configuration)
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddDistributedTokenCaches();

builder.Services.AddStackExchangeRedisCache(options =>
    options.Configuration = builder.Configuration["Redis:ConnectionString"]);

builder.Services.AddAgentIdentities();
builder.Services.AddHttpClient();
builder.Services.AddAuthorization();
builder.Services.AddScoped<FleetTokenService>();
// Register your IAgentDirectory implementation.
```

ランタイムは、フリート内のすべてのエージェント ID のトークンをキャッシュします。 分散トークンキャッシュを使用して、キャッシュがランタイム インスタンス間で共有され、再起動後も保持されるようにします。 オプションについては、「 [トークン キャッシュのシリアル化」](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization)を参照してください。

### エージェントのトークンを取得する

エージェントの ID を解決し、そのトークンを取得するサービスを作成します。 ランタイムは独自のエージェント ID を渡します。リクエストまたはエージェントの出力から取得したエージェント ID クライアント ID を渡すことはありません。

```csharp
using Microsoft.Identity.Abstractions;
using Microsoft.Identity.Web;

public class FleetTokenService(
    IAgentDirectory directory,
    IAuthorizationHeaderProvider authorizationHeaderProvider)
{
    public async Task<string> CreateAuthorizationHeaderForAgentAsync(
        string agentId, string scope)
    {
        AgentRegistration registration = await GetRegistrationAsync(agentId);

        var options = new AuthorizationHeaderProviderOptions()
            .WithAgentIdentity(registration.AgentIdentityId);

        return await authorizationHeaderProvider
            .CreateAuthorizationHeaderForAppAsync(scope, options);
    }

    private async Task<AgentRegistration> GetRegistrationAsync(string agentId) =>
        await directory.FindAsync(agentId)
            ?? throw new InvalidOperationException($"Agent '{agentId}' isn't provisioned.");
}
```

スケジュールされたジョブやメッセージ ハンドラーなど、エージェントが実行する処理を実行するコードからサービスを呼び出します。

```csharp
using System.Net.Http.Headers;

string authorizationHeader = await fleetTokenService
    .CreateAuthorizationHeaderForAgentAsync(agentId, "api://<custom-api-client-id>/.default");

HttpClient client = httpClientFactory.CreateClient();
client.DefaultRequestHeaders.Authorization =
    AuthenticationHeaderValue.Parse(authorizationHeader);

using HttpResponseMessage response =
    await client.GetAsync("https://api.contoso.com/data");
response.EnsureSuccessStatusCode();
```

ランタイムが信頼しないエージェント コードに `FleetTokenService` を公開しないでください。 それを呼び出すことができるコードは、フリート内の任意のエージェントのトークンを要求できます。

### 特定のリソースを呼び出す

フリートのブループリント構成と `AddAgentIdentities` 登録を維持しながら、リンクされた記事のリソース スコープとアクセス許可の設定を使用します。 単一インスタンスのサンプルでは、構成済みのクライアント ID を直接使用し、ID オーバーライドを省略します。 フリート要求ごとに、 `FleetTokenService` を使用してディレクトリ エントリを選択します。 この記事のMicrosoft GraphとAzure SDKの例では、明示的な SDK オプションを示します。

| Resource | Scope | Guidance |
| --- | --- | --- |
| カスタム API | `api://<custom-api-client-id>/.default` | [カスタム API をエージェントとして呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-custom) |
| Azure サービス | サービスの `.default` スコープ (例: `https://storage.azure.com/.default`) | [エージェントとしてAzure サービスを呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-azure-services) |
| Microsoft Graph | `https://graph.microsoft.com/.default` | [エージェントとしてMicrosoft Graphを呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-microsoft-graph) |

#### Microsoft Graph SDK を使用する

`Microsoft.Identity.Web.GraphServiceClient`をインストールし、クライアントを登録します。

```dotnetcli
dotnet add package Microsoft.Identity.Web.GraphServiceClient
```

```csharp
builder.Services.AddMicrosoftGraph(options =>
{
    options.BaseUrl = "https://graph.microsoft.com/v1.0";
    options.Scopes = ["https://graph.microsoft.com/.default"];
});
```

信頼されたランタイム コードでディレクトリから `registration` を解決した後、各 Graph 要求でそのエージェントを選択します。

```csharp
using Microsoft.Graph;
using Microsoft.Identity.Web;

var users = await graphClient.Users.GetAsync(request =>
    request.Options.WithAuthenticationOptions(options =>
    {
        options.RequestAppToken = true;
        options.WithAgentIdentity(registration.AgentIdentityId);
    }));
```

この操作には、 `User.Read.All`などのアプリケーションのアクセス許可が必要です。 単一インスタンスの Graph サンプルを調整するときは、 `WithAgentIdentity` を削除しないでください。

#### Azure SDK クライアントを使用する

ID 統合機能とリソース SDK をインストールし、資格情報を登録します。

```dotnetcli
dotnet add package Microsoft.Identity.Web.Azure
dotnet add package Azure.Storage.Blobs
```

```csharp
builder.Services.AddMicrosoftIdentityAzureTokenCredential();
```

エージェント操作ごとに、個別の依存関係挿入スコープを作成します。 `MicrosoftIdentityTokenCredential.Options.RequestAppToken`をアプリ専用アクセスの`true`に設定し、解決された`registration.AgentIdentityId`を`credential.Options.WithAgentIdentity`に渡します。 これにより、Azure SDK クライアントが要求するトークンを持つフリート エージェントが選択されます。

```csharp
using Azure.Storage.Blobs;
using Microsoft.Identity.Web;

using IServiceScope agentScope = serviceScopeFactory.CreateScope();
var credential = agentScope.ServiceProvider
    .GetRequiredService<MicrosoftIdentityTokenCredential>();
credential.Options.RequestAppToken = true;
credential.Options.WithAgentIdentity(registration.AgentIdentityId);

var blobs = new BlobServiceClient(
    new Uri("https://<storage-account>.blob.core.windows.net"),
    credential);
var properties = await blobs.GetPropertiesAsync();
```

`serviceScopeFactory`として`IServiceScopeFactory`を挿入します。 資格情報には変更可能なオプションがあります。エージェント間で資格情報またはそのAzure SDK クライアントを共有しないでください。スコープを破棄する前に操作を完了してください。 ブループリントまたはランタイムのマネージド ID ではなく、必要な Azure ロールをエージェントの ID に割り当てます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/aspnet-core-fleet-call-apis-as-agent-user"} -->
## ASP.NET Core を使用して、フリート内のエージェントのユーザー アカウントとして API を呼び出す - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-fleet-call-apis-as-agent-user
- Summary: 多数のエージェントをホストする共有 ASP.NET Coreランタイムのトークン要求ごとに、エージェント ID とエージェントのユーザー アカウントを選択します。

フリート内の一部のエージェントには、メールボックスや Teams のメンバーシップなど、Microsoft 365 のワークロード用のユーザー オブジェクトが必要です。 それらのエージェントについては、エージェント ディレクトリでエージェント ID とそのエージェントのユーザー アカウントの両方を検索し、それらを `WithAgentUserIdentity` に渡します。

エージェントにユーザー アカウントが必要かどうかを判断するには、「[Microsoft 365 でエージェントのユーザー アカウントを使用する](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-user-oauth-flow#determine-whether-the-agent-needs-a-user-object)」を参照してください。

### Prerequisites

- [ASP.NET Core を使用して、フリート内のエージェントとしてコール API](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-fleet-call-apis-as-agent)を呼び出します。
- [エージェント用にプロビジョニングされた](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-fleet-provision-agent-identities#provision-an-agent)ユーザー アカウント。
- 対象 API に対する委任されたアクセス許可 (`Mail.ReadWrite` など) で、[エージェント ID に付与されている](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-agent-access-microsoft-365)もの、または[ブループリントから継承](https://learn.microsoft.com/ja-jp/entra/agent-id/set-up-blueprint-agent-fleet#optionally-configure-inheritable-permissions)されたもの。
- エージェントのユーザー アカウントに必要な Microsoft 365 ライセンスとリソースへのアクセス。 詳細については、「[アクセスをプロビジョニングする](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-user-oauth-flow#provision-access)」を参照してください。

### エージェントのユーザー アカウントのトークンを取得する

`FleetTokenService` にメソッドを追加します:

```csharp
using System.Security.Claims;

public async Task<string> CreateAuthorizationHeaderForAgentUserAsync(
    string agentId, string scope)
{
    AgentRegistration registration = await GetRegistrationAsync(agentId);

    if (registration.AgentUserId is null)
    {
        throw new InvalidOperationException(
            $"Agent '{agentId}' doesn't have an agent's user account.");
    }

    var options = new AuthorizationHeaderProviderOptions()
        .WithAgentUserIdentity(
            registration.AgentIdentityId,
            Guid.Parse(registration.AgentUserId));

    return await authorizationHeaderProvider
        .CreateAuthorizationHeaderForUserAsync([scope], options, new ClaimsPrincipal());
}
```

ユーザーがサインインしていないため、 `new ClaimsPrincipal()` を渡します。 ユーザーは、リクエスト コンテキストからではなく、エージェント ディレクトリから取得されます。

エージェントのワークからこのメソッドを呼び出し、ヘッダーを Microsoft Graph に送信します:

```csharp
using System.Net.Http.Headers;

string authorizationHeader = await fleetTokenService
    .CreateAuthorizationHeaderForAgentUserAsync(agentId, "https://graph.microsoft.com/.default");

HttpClient client = httpClientFactory.CreateClient();
client.DefaultRequestHeaders.Authorization =
    AuthenticationHeaderValue.Parse(authorizationHeader);

using HttpResponseMessage response =
    await client.GetAsync("https://graph.microsoft.com/v1.0/me/messages");
response.EnsureSuccessStatusCode();
```

トークンはエージェントのユーザー アカウントを表すので、 `/me` はそのアカウントのデータを返します。 各エージェントは、自身のアカウントに付与されたメールボックス、ファイル、およびチームにのみアクセスできます。

この例では、Microsoft Graphが選択したエージェントのメールボックスに対する正常なメッセージ応答を返していることを確認します。 空のメッセージ コレクションは認証エラーではありません。 呼び出しが失敗した場合は、アカウントのライセンス、メールボックスのプロビジョニング、リソース アクセスとは別に委任されたアクセス許可付与を確認します。トークンを取得してもメールボックスはプロビジョニングされません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/aspnet-core-fleet-provision-agent-identities"} -->
## ASP.NET Coreを使用してフリートのエージェント ID をプロビジョニングする - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-fleet-provision-agent-identities
- Summary: エージェントが共有 ASP.NET Core ランタイムにデプロイされるときに、エージェント ID とオプションのエージェントのユーザー アカウントを作成し、インベントリから削除します。

エージェントがフリートにデプロイされると、プロビジョニング サービスはエージェント ID ブループリントとして認証を行い、Microsoft Graphを呼び出します。 エージェント ID と、必要に応じてエージェントのユーザー アカウントを作成します。 両方をエージェント ディレクトリに記録し、ランタイムが後続のトークン要求でそれらを選択できるようにします。 エージェントが廃止されると、サービスは両方の ID を削除します。

### Prerequisites

- [フリートのエージェント ID ブループリントの設定](https://learn.microsoft.com/ja-jp/entra/agent-id/set-up-blueprint-agent-fleet)を完了しておく。
- .NET 8 SDK 以降。
- 各エージェントのスポンサーとして割り当てるユーザーまたはグループ。
- 必要に応じてエージェントのユーザー アカウントのユーザー プリンシパル名用の、テナント内の検証済みドメイン。
- データベース テーブルなどのエージェント ディレクトリの永続的なストア。

このスニペットは、ASP.NET Core プロビジョニング サービスを拡張します。スタンドアロン アプリケーションでも完全な`Program.cs`でもありません。 永続ストアを使用して `IAgentDirectory` を実装し、その実装を登録してから、`AgentProvisioner`を呼び出します。 サービスの既存のホスト スタートアップ コードを保持します。

### パッケージをインストールする

```dotnetcli
dotnet add package Microsoft.Identity.Web
dotnet add package Microsoft.Identity.Web.DownstreamApi
```

### ブループリントとMicrosoft Graphを構成する

ブループリント資格情報と 2 つのMicrosoft Graph プロファイルを *appsettings.json*に追加します。 `RequestAppToken` は、エージェント ID ではなく、ブループリント自体のトークンを要求します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "<tenant-id>",
    "ClientId": "<agent-identity-blueprint-client-id>",
    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity",
        "ManagedIdentityClientId": "<managed-identity-client-id>"
      }
    ]
  },
  "DownstreamApis": {
    "agent-identities": {
      "BaseUrl": "https://graph.microsoft.com/",
      "RelativePath": "beta/serviceprincipals/Microsoft.Graph.AgentIdentity",
      "Scopes": [ "https://graph.microsoft.com/.default" ],
      "RequestAppToken": true
    },
    "agent-users": {
      "BaseUrl": "https://graph.microsoft.com/",
      "RelativePath": "v1.0/users/microsoft.graph.agentUser",
      "Scopes": [ "https://graph.microsoft.com/.default" ],
      "RequestAppToken": true
    }
  }
}
```

Warning

セキュリティ リスクのために、エージェント ID ブループリントの運用環境では、クライアント シークレットをクライアント資格情報として使用しないでください。 代わりに、マネージド ID またはクライアント証明書を使用 [するフェデレーション ID 資格情報 (FIC)](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-config-app-trust-managed-identity) などのより安全な認証方法を使用してください。 これらの方法により、アプリケーション構成内に機密性の高いシークレットを直接格納する必要がなくなり、セキュリティが強化されます。

ダウンストリーム API を登録:

```csharp
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

builder.Services
    .AddMicrosoftIdentityWebApiAuthentication(builder.Configuration)
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();

builder.Services.AddDownstreamApis(
    builder.Configuration.GetSection("DownstreamApis"));
builder.Services.AddScoped<AgentProvisioner>();
// Register your IAgentDirectory implementation.
```

### エージェント ディレクトリを定義する

エージェント ディレクトリは、ランタイムのエージェント ID をエージェントの複数の ID にマップします。 このパスの後の記事では、それを使用して各トークン要求のアイデンティティを選択します。

```csharp
public record AgentRegistration(
    string AgentId,
    string AgentIdentityId,
    string? AgentUserId);

public interface IAgentDirectory
{
    Task<AgentRegistration?> FindAsync(string agentId);
    Task SaveAsync(AgentRegistration registration);
    Task DeleteAsync(string agentId);
}
```

| Field | Value | 使用者 |
| --- | --- | --- |
| `AgentId` | エージェントのランタイム独自の識別子。 | 検索 |
| `AgentIdentityId` | エージェント ID の ID。 エージェント ID については、オブジェクト ID (`id`) とクライアント ID (`appId`) は同じ値です。 | トークン要求、エージェントのユーザー アカウントの作成、およびエージェント ID の削除 |
| `AgentUserId` | エージェントのユーザー アカウント オブジェクト ID、または `null`。 | `WithAgentUserIdentity` と削除 |

### エージェントをプロビジョニングする

エージェントまたはユーザーが到達できるエンドポイントからではなく、エージェントをデプロイするコードからプロビジョニング サービスを呼び出します。

```csharp
using System.Text.Json.Serialization;
using Microsoft.Identity.Abstractions;

public class AgentProvisioner(
    IDownstreamApi graph,
    IAgentDirectory directory,
    IConfiguration configuration)
{
    public async Task<AgentRegistration> ProvisionAsync(
        string agentId,
        string displayName,
        string sponsorUserId,
        string? agentUserPrincipalName = null)
    {
        AgentRegistration registration = await directory.FindAsync(agentId)
            ?? await CreateAgentIdentityAsync(agentId, displayName, sponsorUserId);

        if (agentUserPrincipalName is not null && registration.AgentUserId is null)
        {
            registration = await CreateAgentUserAsync(
                registration, displayName, agentUserPrincipalName);
        }

        return registration;
    }

    private async Task<AgentRegistration> CreateAgentIdentityAsync(
        string agentId, string displayName, string sponsorUserId)
    {
        AgentIdentityResponse? identity = await graph
            .PostForAppAsync<AgentIdentityRequest, AgentIdentityResponse>(
                "agent-identities",
                new AgentIdentityRequest(
                    displayName,
                    configuration["AzureAd:ClientId"]!,
                    [$"https://graph.microsoft.com/v1.0/users/{sponsorUserId}"]));

        var registration = new AgentRegistration(
            agentId, identity!.Id, AgentUserId: null);
        await directory.SaveAsync(registration);
        return registration;
    }

    private async Task<AgentRegistration> CreateAgentUserAsync(
        AgentRegistration registration, string displayName, string userPrincipalName)
    {
        AgentUserResponse? agentUser = await graph
            .PostForAppAsync<AgentUserRequest, AgentUserResponse>(
                "agent-users",
                new AgentUserRequest(
                    AccountEnabled: true,
                    displayName,
                    MailNickname: userPrincipalName.Split('@')[0],
                    userPrincipalName,
                    IdentityParentId: registration.AgentIdentityId));

        registration = registration with { AgentUserId = agentUser!.Id };
        await directory.SaveAsync(registration);
        return registration;
    }
}

public record AgentIdentityRequest(
    [property: JsonPropertyName("displayName")] string DisplayName,
    [property: JsonPropertyName("agentIdentityBlueprintId")] string AgentIdentityBlueprintId,
    [property: JsonPropertyName("sponsors@odata.bind")] string[] Sponsors)
{
    [JsonPropertyName("@odata.type")]
    public string ODataType => "#Microsoft.Graph.AgentIdentity";
}

public record AgentIdentityResponse(
    [property: JsonPropertyName("id")] string Id);

public record AgentUserRequest(
    [property: JsonPropertyName("accountEnabled")] bool AccountEnabled,
    [property: JsonPropertyName("displayName")] string DisplayName,
    [property: JsonPropertyName("mailNickname")] string MailNickname,
    [property: JsonPropertyName("userPrincipalName")] string UserPrincipalName,
    [property: JsonPropertyName("identityParentId")] string IdentityParentId);

public record AgentUserResponse(
    [property: JsonPropertyName("id")] string Id);
```

サービスは、各Microsoft Graph呼び出しの後にエージェント ディレクトリ エントリを保存し、再試行時に保存された ID を再利用します。 これは、Microsoft Graphを使用したアトミック トランザクションではありません。 各エージェント ID のプロビジョニングをシリアル化し、応答またはディレクトリへの書き込みが失敗した場合は、成功した Graph 呼び出しを再試行する前に調整を行って、重複する ID を回避します。

`agentUserPrincipalName`は、エージェントのユーザー アカウントが必要なエージェントにのみ渡します。 各エージェントに対して、検証済みドメインと一意のエイリアスを使用します。 アカウントを作成しても、ライセンス、メールボックス、またはチーム メンバーシップは割り当てられません。 これらの手順については、「[Microsoft 365でエージェントのユーザー アカウントを使用する」](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-user-oauth-flow#provision-access)を参照してください。

新しいエージェント ID は、アクセス許可の割り当て、エージェント ユーザーの作成、トークン要求に使用できるようになるまで少し時間がかかる場合があります。 Microsoft Graphまたはトークン サービスが、新しく作成された ID またはエージェント ユーザーの親が見つからないことを報告する場合は、境界付きバックオフを使用して再試行し、保存された登録を再利用します。 新しいエージェント ユーザーは、同意付与のプリンシパルとして認識されるまでに時間がかかる場合もあります。 Microsoft Graph が新しいプリンシパルを見つけられないと明示的に報告する場合は、同じ制限付きの再試行方法を使用します。

アクセス許可を付与した後、それらの許可が新しく取得されたトークンに表示される時間を許可します。同じキャッシュされたトークンを使用して再試行しても、新しい許可は取得されません。 認可エラーをプロビジョニングの成功と見なさないでください。

続行する前に、ランタイムのエージェント ID を使用し、`IAgentDirectory.FindAsync` を介して保存済みの登録を読み取ります。 返されたエージェント ID と、要求された場合はエージェント ユーザー ID が含まれていることを確認します。 これはディレクトリのハンドオフを検証します。ダウンストリーム API アクセスはまだ証明されていません。

### エージェントにアクセス権を付与する

エージェント ID が存在したら、このエージェントに必要なアクセス権を付与します。 アプリケーションのアクセス許可、委任されたアクセス許可、Azureロールの割り当て、および他のリソースへのアクセス権をエージェント ID に直接付与します。 その後、各エージェントのアクセスは個別に分離され、それぞれ固有の ID で確認できる状態になります。

- [アプリケーションのアクセス許可を付与する](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-application-permissions-agent-identity)
- [委任されたアクセス許可を付与する](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-agent-access-microsoft-365)

[ブループリントから継承された](https://learn.microsoft.com/ja-jp/entra/agent-id/set-up-blueprint-agent-fleet#optionally-configure-inheritable-permissions)アクセス許可は、追加の付与なしで新しいエージェント ID に適用されます。

### エージェントをインベントリから削除する

エージェントへの新しいリクエストのルーティングと作業のスケジュール設定を停止し、ID 情報を削除する前に、進行中の操作を完了させます。 そのエージェントのリソースのみをインベントリから削除します。他のエージェントが引き続き使用している間は、共有ブループリントまたはランタイム資格情報を削除しないでください。

エージェント ID を削除する前にエージェントのユーザー アカウントを削除し、その後エージェント ディレクトリ エントリを削除します。

```csharp
public async Task RetireAsync(string agentId)
{
    AgentRegistration? registration = await directory.FindAsync(agentId);
    if (registration is null)
    {
        return;
    }

    if (registration.AgentUserId is not null)
    {
        await graph.DeleteForAppAsync<string>(
            "agent-users",
            null!,
            options => options.RelativePath += $"/{registration.AgentUserId}");
    }

    await graph.DeleteForAppAsync<string>(
        "agent-identities",
        null!,
        options => options.RelativePath =
            $"beta/serviceprincipals/{registration.AgentIdentityId}");

    await directory.DeleteAsync(agentId);
}
```

`AgentProvisioner` を `RetireAsync` クラスに追加します。 削除されたエージェント ID は、限られた期間復元できます。 詳細については、 [エージェント ID オブジェクトの削除と復元を](https://learn.microsoft.com/ja-jp/entra/agent-id/howto-delete-agent-identity)参照してください。

Microsoft Graph では `DeleteForAppAsync<TInput>` が返されるため、型が単一の `204 No Content` オーバーロードを使用してください。2 の型のオーバーロードは、応答本文の逆シリアル化を試みます。 運用環境では、`404 Not Found` を既に削除済みとして扱い、部分的な障害が発生した後にディレクトリを調整することで、退役の再試行を安全にします。

### 代わりにエージェント 365 プロビジョニングを使用する

エージェントが Agent 365 を使用して作成された場合は、Agent 365 によってエージェント ID が作成されます。 Microsoft Graphを呼び出す代わりに、Agent 365 のエージェント プロビジョニング イベントをリッスンし、各イベントからエージェントの識別 ID を読み取り、エージェント ディレクトリに`AgentRegistration`エントリを保存します。 イベントの詳細については、 [Agent 365 開発者向けドキュメントを参照してください](https://learn.microsoft.com/ja-jp/microsoft-agent-365/developer/)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/authenticate-local-agent"} -->
## ローカル エージェントからユーザーをサインインさせる - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-local-agent
- Summary: ローカル エージェントを OAuth パブリック クライアントとして構成し、承認コード フローと PKCE を使用してユーザーがサインインできるようにします。

ローカル エージェントはエンドポイント デバイス上で実行され、クライアント シークレットまたは証明書を安全に格納することはできません。 OAuth パブリック クライアントとして構成し、Proof Key for Code Exchange (PKCE) で承認コード フローを使用します。

ユーザーはブラウザーを使用してサインインします。 エージェントは、登録されたリダイレクト URI で承認コードを受け取り、クライアント資格情報なしでコードを交換します。

Important

ローカル エージェント認証はプレビュー段階です。 このプレビュー版はサービス レベル アグリーメントなしで提供されています。運用環境のワークロードに使用することはお勧めできません。 一部の機能はサポートされていないか、機能が制限されている可能性があります。 詳細については、「 [オンライン サービスのユニバーサル ライセンス条項](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all)」を参照してください。

### Prerequisites

エージェント ID を登録できるMicrosoft Entraテナント、またはクライアント ID メタデータ ドキュメント (CIMD) をサポートするテナントが必要です。

### クライアント ID を選択する

| Option | クライアント ID | 次の場合に使用します。 |
| --- | --- | --- |
| Microsoft Entraにエージェント ID を登録する | Microsoft Entraによって割り当てられたクライアント ID | エージェントがMicrosoft Entraに接続することがわかっている場合にお勧めします。 |
| CIMD を使用する | クライアントのメタデータ ドキュメントのパブリック HTTPS URL | 同じ分散クライアントが独立して運用されている承認サーバーに接続し、事前登録が実用的でない場合に使用します。 |

可能な場合は、登録済みのエージェント ID を優先します。 CIMD の詳細については、「[Microsoft Entra IDのクライアント ID メタデータ ドキュメント](https://learn.microsoft.com/ja-jp/entra/agent-id/client-id-metadata-documents#when-to-use-cimd)」を参照してください。

### エージェント ID を登録する

1. [単一インスタンスのブループリントを作成し、そのエージェント ID をプロビジョニングします](https://learn.microsoft.com/ja-jp/entra/agent-id/create-single-instance-agent)。 ブループリントの作成時にインスタンス モードを選択します。後で変更することはできません。
2. ブループリントの `publicClient` プラットフォームの下に、認証ライブラリで推奨されるリダイレクト URI を追加します。
3. エージェント ID のクライアント ID とテナント ID を記録します。

すべてのインストールで同じクライアント ID が使用されます。 デバイスごとに個別のエージェント ID を作成しないでください。また、このフローにクライアント シークレット、証明書、またはフェデレーション ID 資格情報を追加しないでください。

リダイレクト URI オプションについては、[「Web API を呼び出すデスクトップ アプリ: コード構成」](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-app-configuration)を参照してください。

### MSAL.NET でサインインする

MSAL.NET をインストールします。

```dotnetcli
dotnet add package Microsoft.Identity.Client
```

パブリック クライアント アプリケーションを作成します。

```csharp
using Microsoft.Identity.Client;

var app = PublicClientApplicationBuilder
    .Create("<agent-client-id>")
    .WithAuthority("https://login.microsoftonline.com/<tenant-id>")
    .WithDefaultRedirectUri()
    .Build();
```

API の委任されたアクセス許可を要求せずにユーザーをサインインさせます。

```csharp
var result = await app
    .AcquireTokenInteractive(Array.Empty<string>())
    .ExecuteAsync();

Console.WriteLine($"Signed in as {result.Account.Username}");
```

`AcquireTokenInteractive` にはパラメーターなしのオーバーロードがありません。 エージェントがユーザーのサインインのみを必要とする場合は、空のスコープ コレクションを渡します。 MSAL は、サインインに必要な予約済みの OpenID Connect スコープを追加しますが、API の委任されたスコープは要求しません。

MSAL はシステム ブラウザーを開き、PKCE を使用して応答を検証し、アカウントをキャッシュします。 登録済みの Agent ID には、テナント固有の authority を使用します。 API へのアクセスを認可するためにアカウント名または ID トークンを使用しないでください。 次の手順で API の委任されたスコープを要求します。

### 委任された API アクセスに CIMD クライアントを使用する (プレビュー)

URL 値クライアント ID をサポートする OAuth ライブラリのクライアント ID として CIMD URL を使用します。 ライブラリは PKCE で承認コード フローを使用する必要があり、コードを使用するときにクライアント資格情報を送信してはなりません。

CIMD では、ユーザー サインインの ID トークンはサポートされていません。 このブランチでは、ブラウザー認証を使用して委任された API アクセスを取得します。前に示したサインイン専用 MSAL.NET 結果ではありません。 CIMD 構成手順に従って、リソースの委任されたスコープを要求します。

メタデータとリダイレクト URI の要件については、「[クライアント ID メタデータ ドキュメントを使用するようにクライアントを構成する](https://learn.microsoft.com/ja-jp/entra/agent-id/configure-client-id-metadata-document)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/authenticate-local-agent-call-apis"} -->
## ローカル エージェントから API をユーザーとして呼び出す (プレビュー) - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-local-agent-call-apis
- Summary: ローカル エージェントを使用して、サインインしているユーザーの保護された API を呼び出します。

ローカル エージェントが [ユーザーをサインイン](https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-local-agent)させた後、保護された API に必要な委任されたスコープを要求します。 MSAL は、サインインしているユーザーのアクセス トークンを取得し、後の呼び出し用にキャッシュします。 API は、ユーザー、クライアント エージェント ID、およびトークン内のスコープに基づいて要求を承認します。

### Prerequisites

Important

ローカル エージェント認証はプレビュー段階です。 このプレビュー版はサービス レベル アグリーメントなしで提供されています。運用環境のワークロードに使用することはお勧めできません。 一部の機能はサポートされていないか、機能が制限されている可能性があります。 詳細については、「 [オンライン サービスのユニバーサル ライセンス条項](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all)」を参照してください。

- [ローカル エージェントからのユーザー サインイン](https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-local-agent)を完了します。 ここにある MSAL.NET のスニペットは、同じアプリケーション内で続き、そのパブリック クライアント アプリケーション変数 `app` を再利用しています。
- ターゲット API の委任されたスコープとエンドポイントを所有者から取得します。 `<resource-client-id>`、`<delegated-scope>`、`<resource-url>`をその API の値で置き換えます。
- 要求されたアクセス許可やテナント ポリシーで必要とされる場合は、テナント管理者と合意を得てください。

### API スコープを要求する

操作に必要な委任されたスコープのみを要求します。

```csharp
var scopes = new[] { "api://<resource-client-id>/<delegated-scope>" };
```

Microsoft Graphの場合は、`User.Read`や`Files.Read`などのMicrosoft Graphスコープを使用します。

リソース所有者は、使用できる委任されたアクセス許可を制御します。 ユーザーまたは管理者は、エージェントがそれらの委任されたアクセス許可を使用する前に同意する必要があります。

### トークンを取得する

ユーザーに再度プロンプトを表示する前に、MSAL キャッシュを試してください。

```csharp
AuthenticationResult result;
var account = (await app.GetAccountsAsync()).FirstOrDefault();

try
{
    result = await app.AcquireTokenSilent(scopes, account).ExecuteAsync();
}
catch (MsalUiRequiredException)
{
    result = await app.AcquireTokenInteractive(scopes).ExecuteAsync();
}
```

エージェント内のアクセス トークンを検査または変更しないでください。 対象のAPIに対しては、これを不透明な認証情報として扱います。

### API を呼び出す

HTTP `Authorization` ヘッダーにトークンを送信します。

このスニペットは、アプリケーションが `HttpClient` という名前の `httpClient` を提供することを前提としています。 呼び出しで結果の `result.AccessToken` が使用されるように、トークンの取得と API 呼び出しは同じ操作内で行います。

```csharp
using System.Net.Http.Headers;

using var request = new HttpRequestMessage(HttpMethod.Get, "<resource-url>");
request.Headers.Authorization =
    new AuthenticationHeaderValue("Bearer", result.AccessToken);

using var response = await httpClient.SendAsync(request);
response.EnsureSuccessStatusCode();
```

リソースごとにトークンを要求します。 Microsoft Graphなど、1 つの API に対して発行されたトークンは、別の API では使用できません。

ローカル パブリック クライアントでは、委任されたアクセスのみがサポートされます。 クライアント資格情報を使用してアプリ専用トークンを取得することはできません。

API がサインインしているユーザーに対して予想される応答を返していることを確認します。サインインの成功だけでは、API アクセスは証明されません。 `401 Unauthorized`の場合は、この API に対してトークンが要求されたこと、および API の検証設定がその登録と一致していることを確認します。 `403 Forbidden`については、委任された同意と、要求されたリソースへのユーザーのアクセス権を確認します。 同意に管理者の承認が必要な場合は、ユーザーに繰り返しプロンプトを表示するのではなく、クライアント ID、ターゲット リソース、および要求されたスコープを渡します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/authentication-with-auth-sdk-sidecar"} -->
## Microsoft Entra ID認証 SDK サイドカーを使用した認証 - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/authentication-with-auth-sdk-sidecar
- Summary: ASP.NET Core以外のフレームワークに組み込まれているエージェントで Microsoft Entra ID Auth SDK サイドカーを使用するタイミングと方法について説明します。

クラウド エージェントが ASP.NET Core と Microsoft.Identity.Web で構築されていない場合は、Microsoft Entra ID Auth SDK サイドカーを使用します。 サイドカーはエージェントの横で実行され、ブループリント資格情報を保持し、トークンを取得してキャッシュし、承認ヘッダーを返すか、ダウンストリーム API を呼び出します。

エージェントは、共有ネットワーク名前空間内で `localhost` を介してサイドカーと通信します。 サイドカー エンドポイントをパブリックに公開しないでください。

### この統合を選択

エージェントで次を行う必要がある場合は、サイドカーを使用します。

- その Agent ID を使用して API を呼び出します。
- On-Behalf-Of (OBO) を使用して、サインインしているユーザーとして API を呼び出します。
- 受信ユーザー トークンを検証し、そのクレームを読み取る。
- エージェント コードを変更せずに認証情報ソースを変更する。

ASP.NET Coreエージェントの場合は、代わりにこのドキュメントに記載されている統合された Microsoft.Identity.Web のガイダンスを使用してください。

### サイドカーのしくみ

| コンポーネント | 責任 |
| --- | --- |
| アップストリーム クライアント | ユーザー コンテキストが必要な場合は、ユーザーをサインインさせ、アクセス トークンをエージェントに送信します。 |
| Agent | ビジネス ロジックを適用し、Authorization ヘッダーまたはダウンストリーム呼び出しを要求します。 |
| Sidecar | 受信トークンを検証し、構成された共有クライアント ID とブループリント資格情報で認証し、トークンをキャッシュします。 |
| 保護された API | 結果として生じるアクセス トークンを検証し、要求を認可します。 |

クラウド エージェントの場合、サイドカーは次の 2 つのトークン取得パターンをサポートします。

- **アプリ専用エージェント ID:** エージェントは、受信ユーザー トークンなしでトークンを要求します。
- **サインインしているユーザーに対して動作するエージェント:** エージェントは受信ユーザー トークンを転送し、サイドカーは OBO を実行します。

チームまたは顧客用に個別のエージェントをホストするプラットフォームを構築している場合、またはシナリオにエージェントの専用ユーザー アカウントが必要な場合は、 [エージェントフリートのチュートリアル](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-fleet-provision-agent-identities)に従ってください。

次の図は、同じプライベート環境で実行されているエージェントとサイドカーを示しています。 エージェントはサイドカーに認可ヘッダーを要求します。サイドカーは Microsoft Entra からアクセス トークンを取得します。

[Image: サイドカーから承認ヘッダーを要求するエージェントを示す図。これは、Microsoft Entra IDからアクセス トークンを取得します。]

### セキュリティ境界

同じポッドやコンテナー アプリなど、エージェントと同じネットワーク名前空間でサイドカーを実行します。 運用環境のビルドでは、呼び出し元をループバックに制限します。プライベート ブリッジにある別個のコンテナーでは十分ではありません。 Docker Compose の場合は、[共有ネットワーク構成](https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities#add-the-sidecar-container) に従ってください。 それを呼び出せるのは信頼されたエージェント コードのみです。 ホストされたデプロイには、マネージド ID とフェデレーション ID 資格情報を使用します。 クライアント シークレットは、ローカル開発にのみ使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/authorization-agent-id"} -->
## Microsoft Entra エージェント ID での承認

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/authorization-agent-id
- Summary: Microsoft Entra エージェント ID での承認が AI エージェントに対してどのように機能するかについて説明します。

アクセスする必要があるリソースに応じてエージェントにアクセス権を付与します。Azure ロールは Azure リソースを対象とし、Microsoft Entra ロールはディレクトリ管理を対象とし、API アクセス許可は Microsoft Graph およびその他の API の呼び出しに適用されます。 Microsoft Entra エージェント IDは、高い特権の割り当てを制限して、自律エージェントが実行できる操作を制限します。

この記事では、これらのダウンストリームのアクセス許可コントロールについて説明します。 ダウンストリーム API を呼び出すアクセス許可は、エージェント自体を呼び出すことができるユーザーを決定しません。その別の境界については、「 [アプリ ロールを使用してエージェントへのアクセスを制御する](https://learn.microsoft.com/ja-jp/entra/agent-id/control-user-access-agents)」を参照してください。

### エージェント ID 承認が重要な理由

AI エージェントは、タスクを迅速かつ大規模に実行できます。 Microsoft Entra ID の多くの高い特権機能 (ユーザーやロールを管理する機能など) は、慎重な意図を持つ人間の管理者を想定しています。 高い特権を持つ制約のないエージェントでは、予期しない管理タスクが実行され、影響が大きくなります (ユーザーの削除やセキュリティ設定の変更など)。

このため、Microsoft Entra ID では、エージェント ID で実行できる操作が制限されます。 たとえば、Microsoft Entra は、エージェントに多くの高い特権ロールまたはアクセス許可が付与されないようにブロックします。 ユーザーと管理者は、エージェントに対するこれらの強力なアクセス許可に同意することはできません。 この設計では、エージェントは最小限の特権で動作する必要があることを認識しています。 エージェントが機密性の高い特権を受け取らないようにすることで、システムは AI エージェントがアクセスをエスカレートするリスクを最小限に抑えます。 許可されているロールとアクセス許可の一覧は、時間の経過と同時に進化します。

### Microsoft Entra のエージェント識別子に対するロール割り当て

承認の観点から見ると、エージェント ID は、アプリケーションや追加のセーフガードを持つユーザーのように多少動作します。 各エージェント ID には、Microsoft Entra ID のサービス プリンシパルまたはユーザーが含まれており、特定の Microsoft Entra ロールを割り当てることができます。

たとえば、エージェントの ID に Microsoft Entra ロールを割り当てて管理者特権を付与できますが、エージェントに対して多くの高い特権を持つディレクトリ ロールがブロックされます。 グローバル管理者、特権ロール管理者、ユーザー管理者などのロールをエージェント ID に割り当てることはできません。 エージェントには、下位の特権ロール (閲覧者ロールなど) のみを割り当てることができます。 エージェント ID をロール割り当て可能なグループのメンバーにすることはできません。

Microsoft は、エージェント自体を管理および作成するためのエージェント ID 管理者ロールとエージェント ID 開発者ロールを作成しました。

### エージェントに許可されている Microsoft Entra のロール

エージェント ID に割り当てることができる[Microsoft Entraロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)の一覧を次に示します。

- AI 管理者
- 攻撃のペイロードの作成者
- 攻撃のシミュレーションの管理者
- 属性アサインメントリーダー
- 属性定義閲覧者
- 属性ログ管理者
- 属性ログリーダー
- Azure DevOps 管理者
- Azure Information Protection 管理者
- B2C IEF ポリシー管理者
- 請求管理者
- Cloud App Security 管理者
- コンプライアンス管理者
- コンプライアンス データ管理者
- カスタマー ロックボックスのアクセス承認者
- デスクトップアナリティクス管理者
- ディレクトリの読み手
- ディレクトリ同期アカウント
- Dynamics 365管理者
- Dynamics 365 Business Central 管理者
- Edge 管理者
- Exchange 管理者
- Exchange 受信者管理者
- 拡張ディレクトリ ユーザー管理者
- 外部IDユーザーフロー管理者
- 外部 ID ユーザー フロー属性管理者
- ファブリック管理者
- グローバルリーダー
- グローバル セキュリティで保護されたアクセス ログ リーダー
- Insights 管理者
- 洞察アナリスト
- インサイトビジネスリーダー
- IoT デバイス管理者
- Kaizala 管理者
- ナレッジ管理者
- ナレッジ マネージャー
- ライセンス管理者
- メッセージ センターのプライバシーリーダー
- メッセージ センター閲覧者
- Microsoft 365 バックアップ管理者
- Microsoft 365 移行管理者
- Microsoft Entra 参加済みデバイスのローカル管理者
- Microsoft Graph データ接続管理者
- Microsoft ハードウェア保証管理者
- Microsoft ハードウェア保証スペシャリスト
- ネットワーク管理者
- Office アプリ管理者
- 組織ブランド化管理者
- 組織データ ソース管理者
- 組織メッセージ承認者
- 組織メッセージ ライター
- 人事管理者
- プレース管理者
- Power Platform 管理者
- プリンター管理者
- プリンター技術者
- Purview ワークロード コンテンツ管理者
- Purview ワークロード コンテンツ リーダー
- Purview ワークロード コンテンツ ライター
- レポートビューワー
- 検索管理者
- 検索エディター
- セキュリティリーダー
- サービス サポート管理者
- SharePoint管理者
- SharePoint 組み込み管理者
- Skype for Business管理者
- Teams 管理者
- Teams 通信管理者
- Teams 通信サポート エンジニア
- Teams 通信サポート スペシャリスト
- Teams デバイス管理者
- Teams 閲覧者
- Teams テレフォニー管理者
- テナント作成
- 使用状況の概要レポート閲覧者
- ユーザー エクスペリエンス成功マネージャー
- 仮想訪問管理者
- Viva Glintテナント管理者
- Viva Goals 管理者
- Viva Pulse 管理者
- Windows 365 管理者
- ウィンドウズ アップデート デプロイ管理者
- Yammer 管理者

カスタム ロールはエージェントに割り当てることができます。

### エージェント ID に対する Microsoft Graph のアクセス許可

OAuth2 アクセス許可の場合、エージェント ID (具体的には、エージェント ID ブループリントとエージェント ID ブループリント プリンシパル) は、他のアプリと同じ Microsoft Graph アクセス許可モデルを使用できます。 エージェントは、委任されたアクセス許可 (同意を介してユーザーに代わって動作) またはアプリケーションのアクセス許可 (管理者によって付与されたアプリ専用特権) を要求できます。

ただし、リスクの高い Microsoft Graph API アクセス許可のセットは、エージェントに対して明示的にブロックされます。 たとえば、エージェントに次のアクセス許可を付与することはできません。

| ブロックされたアクセス許可 | メモ |
| --- | --- |
| `Application.ReadWrite.All` | すべてのアプリケーションの管理を許可します。 |
| `RoleManagement.ReadWrite.All` | ユーザー、グループ、ロール、ディレクトリ設定、およびその他の重要な操作を完全に制御できます。 |
| `User.ReadWrite.All` | すべてのユーザー アカウントを完全に制御できます。 |
| `Directory.AccessAsUser.All` | サインインしているユーザーとしてディレクトリ内の情報へのアクセスを許可します。 エージェントが Microsoft Graph へのアクセス権を一掃するように要求することで、エージェントがセキュリティを回避できないようにします。管理者であっても、エージェントにこれらのアクセス許可を付与することに同意することはできません。 |

エージェント ID には、必要に応じて低い特権のアクセス許可を引き続き付与できます。 たとえば、エージェントがそのユーザーの代わりにユーザーのメールボックスまたは OneDrive ファイルを読み取る必要がある場合は、 `Mail.Read` や `Files.Read` などの委任されたアクセス許可を要求でき、ユーザー (または管理者) は同意できます。 これらはテナント全体において高い特権とは見なされず、そのユーザーのデータに限定されます。

ブロックされるのは、単一のユーザーを越える、または管理制御を伴うテナント単位の特権です。 エージェントは、制限されたスコープの原則の下で動作します。 エージェントは、通常のユーザーが同意できること、または管理者が制御されたスコープの方法で明示的に許可する操作のみを実行できます。

### Azure ロール、Microsoft Entra ロール、または Microsoft Graph のアクセス許可を使用するタイミング

エージェントが実行する必要がある内容に応じて、管理者は、スコープを適切に保つためにさまざまな方法でアクセス権を付与できます。 これには、Azure ロールの割り当て、Microsoft Entra ロール、Graph のアクセス許可、アプリケーション ロールの割り当て、 [アクセス パッケージの割り当て](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-access-packages)、グループ メンバーシップなどの OAuth アクセス許可の付与が含まれます。

#### Azure ロール

**エージェントがAzureリソースにアクセスする必要がある場合**: それらの特定のリソースにAzureロールを割り当てます。 たとえば、**Key Vault Reader** では、シークレット値ではなくボールトのメタデータを読み取ることができます。 シークレット値を読み取るには、Azure RBAC 用に構成されたボールト上の **Key Vault Secrets User** などのデータ プレーン ロールが必要です。 最も狭い必要なスコープでロールを割り当てます。 詳細については、[Key Vault の Azure 組み込みロール](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles/security#key-vault-secrets-user)および[Azure ポータルを使用した Azure ロールの割り当て](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/role-assignments-portal)を参照してください。

#### Microsoft Entra ロール

**エージェントがディレクトリ レベルのアクションを実行する必要がある場合**: 適切な、より低い特権のロールが存在しない場合にのみ、Microsoft Entra ロールを使用します。 たとえば、エージェントが基本的なディレクトリ情報を読み取る必要があるだけの場合は、ディレクトリ閲覧者の種類のロールを使用できます。 エージェントに書き込みアクセス権を付与する必要がある場合は、影響を確認し、最小限の特権ロールを選択します。 ブロックされていない適切な組み込みロールがない可能性があります。 このような場合は、(制限を理解して) 代わりに Microsoft Graph のアクセス許可に依存することを選択できます。 詳細については、「[Microsoft Entra ロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal)割り当てる」を参照してください。

#### 委任された Microsoft Graph のアクセス許可

**エージェントがユーザーに代わって動作する場合 (ユーザー中心のシナリオ)**:委任されたMicrosoft Graphアクセス許可を使用します。 これにはユーザーまたは管理者の同意が必要であり、エージェントはユーザーのアクセス権を超えることはできません。 たとえば、Alice のために会議をスケジュールするエージェントでは、委任された予定表 API アクセス許可が使用されます。 ホストされるエージェントの OBO フローでは、対話型の同意プロンプトを表示できません。ダウンストリーム呼び出しの前に同意を構成します。 サポートされている同意パスについては、「 [エージェント ID に委任されたアクセス許可を付与する](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-agent-access-microsoft-365)」を参照してください。

#### Microsoft Graph アプリケーションのアクセス許可

**エージェントがテナント全体で自律的に実行される場合 (サービス シナリオ)**: Microsoft Graph のアプリケーションのアクセス許可の使用は最小限にとどめます。 必要な特定のアプリのアクセス許可のみを付与し、高い特権ではない場合にのみ付与します。 たとえば、組織の組織図を生成するエージェントでは、すべてのプロファイルを読み取るための User.Read.All アプリのアクセス許可が必要になる場合があります。これは許容できる (ブロックリストに含まれていない) のに対し、User.ReadWrite.All は拒否されます。

アクセス許可のスコープを常に確認します。テナント全体の読み取りアクセスは特定のデータに対して問題ない場合がありますが、テナント全体の書き込みまたは制御はエージェントに対して許可されません。 管理者は、エージェントが取得するアプリのアクセス許可に明示的に同意する必要があるため、これらの要求を慎重に確認する機会があります。 詳細については、 [Microsoft ID プラットフォームでのアクセス許可と同意の概要に関するページを](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)参照してください。

### エージェント ID の継承可能なアクセス許可

マルチインスタンス エージェント ID ブループリントでは、継承可能なアクセス許可がサポートされています。そのため、管理者は、子エージェント ID で使用する適格なブループリント許可を構成できます。 この機能により、フリート全体で同意の設定を繰り返し行う必要が減ります。 単一インスタンスのブループリントにはブループリント プリンシパルがありません。代わりに、そのエージェント ID に直接アクセス許可を付与します。

継承可能なアクセス許可、必要なリソース アクセス、および直接付与がどのように連携するかの詳細については、「 [継承可能なアクセス許可](https://learn.microsoft.com/ja-jp/entra/agent-id/concept-inheritable-permissions)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/best-practices-agent-id"} -->
## Microsoft Entra エージェント IDのベスト プラクティス - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/best-practices-agent-id
- Summary: ブループリントの設計、資格情報管理、アクセス制御、監視戦略など、Microsoft Entra エージェント IDを使用した AI エージェント ID の設計、セキュリティ保護、管理に関する運用上のベスト プラクティスについて説明します。

この記事では、Microsoft Entra エージェント IDを使用して AI エージェント ID を設計、セキュリティ保護、管理するための運用上のベスト プラクティスについて説明します。 これらの推奨事項は、エージェントのデプロイ、資格情報の管理、アクセス ポリシーの適用、およびエージェント アクティビティの監視を計画する際に、情報に基づいた意思決定を行うのに役立ちます。

基本的な概念については、「[Microsoft Entra エージェント ID](https://learn.microsoft.com/ja-jp/entra/agent-id/what-is-microsoft-entra-agent-id) と [Key の概念](https://learn.microsoft.com/ja-jp/entra/agent-id/key-concepts)を参照してください。 エージェントを構築するには、[\[統合パスの選択\]](https://learn.microsoft.com/ja-jp/entra/agent-id/choose-agent-integration-path) から始めます。チュートリアルに従う前にアーキテクチャ計画を完了する必要はありません。

### エージェント ID ブループリントを設計する

[エージェント アイデンティティ ブループリント](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint)は、1 つ以上のエージェントの認証設定とセキュリティ体制を定義します。 思慮深いブループリント設計は、適切に管理されたエージェントデプロイの基盤です。

- **エージェントをデプロイする前にブループリントを計画します。** アドホック サービス プリンシパルを作成するのではなく、ブループリントで必要な設定、アクセス許可、およびメタデータを事前に定義します。 これにより、すべてのインスタンスで一貫したガバナンスされたロールアウトが保証されます。 ID モデルの構築に関するガイダンスについては、 [エージェント ID アーキテクチャの計画に関するページを参照してください](https://learn.microsoft.com/ja-jp/entra/agent-id/how-to-plan-agent-identity-architecture)。
- **個別に管理されるエージェントに個別の ID を付与します。** エージェントが独立したアクセス、アカウンタビリティ、またはライフサイクル制御を必要とする場合は、ID を分離します。 同一の論理エージェントに複数のレプリカ、プロセス、またはユーザーセッションが存在しても、それだけで新しい ID が必要になるわけではありません。 フリート プロビジョニングについては、 [エージェント ID の作成と削除に関する記事を](https://learn.microsoft.com/ja-jp/entra/agent-id/create-delete-agent-identities)参照してください。
- **作成時にスポンサーと所有者を割り当てます。** すべてのブループリントおよびエージェント ID には、エージェントの目的に対して説明責任を負う人物またはサポート対象グループである[スポンサー](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-owners-sponsors-managers)が必要です。 所有者 (技術管理者) も割り当てます。 これらの割り当てが最新であることを定期的に確認します(特に人事異動が発生した場合)。
- **説明的なメタデータを指定します。** 各ブループリントの説明、タグ、および検証済みの発行元フィールドを入力して、エージェントの目的、スコープ、所有チームを明確に文書化します。 適切なメタデータにより、検出が向上し、同僚がエージェントの役割を一目で理解するのに役立ちます。 ブループリントのセットアップの詳細については、 [エージェント ID ブループリントの作成に関するページを](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint)参照してください。
- **ポリシーのターゲット設定とアクセス許可の付与を分離します。** サポートされている場合は、ブループリント レベルのポリシー制御を使用します。 API のアクセス許可は、ブループリントで宣言されているからといって自動的には継承されません。フリートの継承には、 [継承可能なアクセス許可の同意と構成の両方が](https://learn.microsoft.com/ja-jp/entra/agent-id/concept-inheritable-permissions)必要です。 クラウドまたはローカルの単一インスタンス エージェントは、ブループリント プリンシパルなしで許可を直接受け取ります。 ポリシーの詳細については、「[エージェントの条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/agent-id)」を参照してください。
- **すべてのエージェントにエージェント ID フレームワークを使用します。** エージェント ID フレームワークの外部で、プレーンなアプリ登録またはサービス プリンシパルとして AI エージェントを作成しないでください。 サポートされている [作成チャネル](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-id-creation-channels) を常に使用して、組み込みのスポンサーアカウンタビリティとライフサイクル制御を使用してエージェント ID としてエージェントを追跡します。
- **必要な場合にのみ、エージェントのユーザー アカウントを作成します。**[エージェントのユーザー アカウント](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-users) は、メールボックスや Teams プレゼンスを必要とするエージェントなど、ユーザー オブジェクトを本当に必要とするシナリオでのみ作成する必要があります。 エージェントがアプリの資格情報だけで動作できる場合は、エージェントのユーザー アカウントは、ライセンス、グループ メンバーシップ、およびユーザー レベルのポリシーで複雑になるため、避けてください。

### AI コーディング アシスタント用のガードレール

AI コーディング アシスタントは、多くの場合、従来のワークロード ID パターンであるため、エージェントの構築を求められた場合に、既定で標準アプリ登録を作成します。 次のガードレールは常に指示に表示しておきます。

- すべてのエージェントにフリートが必要であると想定するのではなく、 [シナリオチュートリアル](https://learn.microsoft.com/ja-jp/entra/agent-id/choose-agent-integration-path)から始めます。
- エージェントと銘打った通常のアプリ登録ではなく、サポート対象の Agent ID オブジェクト タイプをプロビジョニングします。
- 管理クライアント、アップストリーム クライアント、ダウンストリーム API、およびランタイム エージェント ID は別々に保持します。
- SDK をシナリオに合わせます。クラウド エージェントには標準の Microsoft.Identity.Web API、フリートには子を明示的に選択する Microsoft.Identity.Web.AgentIdentities、ローカルのパブリック クライアントにはクライアント資格情報のない MSAL を使用します。
- 人間ユーザーの OBO と専用のエージェント ユーザー アカウントを区別します。
- テナントの有効化、オペレーターの承認、管理者の同意、およびターゲット API への付与済みアクセス許可を確認します。 クライアント ID とは別にオブジェクト ID を記録します。

次のサンプルをお使いのリポジトリの `.github/copilot-instructions.md` または`AGENTS.md` のファイルにコピーします。

```markdown
## Microsoft Entra Agent ID
- Start with the scenario tutorial at /entra/agent-id/choose-agent-integration-path. Don't impose a fleet topology on a cloud or local agent.
- Use the tutorial's supported Agent ID provisioning request, including the derived blueprint type where specified. An ordinary app registration doesn't represent an Agent ID.
- Keep management, upstream client, downstream API, and agent identities distinct. Ordinary app registrations can still be required for those non-agent roles.
- For a cloud ASP.NET Core agent, follow Microsoft.Identity.Web's standard client APIs. For a fleet, follow Microsoft.Identity.Web.AgentIdentities and select the child agent explicitly. For a local public client, follow MSAL and don't add a client credential.
- A human user's OBO request and a dedicated agent-user account are different scenarios; don't substitute WithAgentUserIdentity for human-user OBO.
- Verify tenant availability, operator authorization, management-client consent, and target API grants before claiming setup succeeded. Record object IDs separately from client IDs.
```

### 資格情報を安全に管理する

資格情報の管理は、エージェント ID を介した未承認のアクセスを防ぐために重要です。 詳細な手順については、「 [エージェント ID ブループリントの作成」を](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint)参照してください。

- **運用環境でマネージド ID または証明書を使用します。** 運用エージェントの場合は、クライアント シークレットよりも [フェデレーション ID 資格情報](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) (マネージド ID) または証明書を優先します。 マネージド ID は、格納されているシークレットを完全に排除します。 クライアント シークレットは、最初の開発またはテストにのみ使用し、公開前にローテーションします。
- **ブループリントごとに資格情報を分離します。** 関連のないブループリント間で同じ資格情報を再利用しないでください。 個別の環境 (開発、テスト、運用) がある場合は、1 つの環境での侵害が他の環境に影響しないように、個別のブループリントまたは環境固有のフェデレーション資格情報を使用します。 セットアップ手順については、「 [エージェント ID ブループリントの作成」を](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint)参照してください。
- **資格情報を安全に保存します。** 証明書の秘密キーを [Azure Key Vault](https://learn.microsoft.com/ja-jp/azure/key-vault/general/overview) または HSM に格納します。 マネージド ID に関連付けられているフェデレーション資格情報を使用する場合は、マネージド ID のスコープを制限します。 ブループリントで有効期間の長い資格情報が許可されている場合でも、証明書を少なくとも年 1 回ローテーションするローテーション スケジュールを確立します。
- **OAuth フローをエージェント のシナリオに合わせます。** エージェントの運用モデルに適した [OAuth フロー](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-oauth-protocols) を使用します。

    - ユーザー コンテキストのない自律エージェントの場合は、必要なアプリのアクセス許可のみを持つクライアント資格情報フローを使用します。
    - サインインしているユーザーの要求を受信するクラウド エージェント API の場合は、on-behalf-of (OBO) フローを使用します。 ローカル パブリック クライアントは、PKCE で承認コード フローを使用します。
    - 委任されたアクセス許可で十分な場合は、アプリのアクセス許可を付与しないでください。
- **デプロイ後にトークンの使用状況を監視します。**[サインイン ログ](https://learn.microsoft.com/ja-jp/entra/agent-id/sign-in-audit-logs-agents)を確認して、エージェントが目的の認証方法と資格情報の種類を使用していることを確認します。 各ブループリントで同意された API アクセス許可を定期的に監査して、特権の逸脱を防ぎます。

### アクセス制御を適用する

エージェント ID には、ユーザー ID と同じゼロ トラスト原則を適用します。 詳細な構成については、 [エージェントの条件付きアクセスとエージェントの](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/agent-id)[Identity Protection に関する](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-risky-agents)記事を参照してください。

- **カスタム セキュリティ属性を持つエージェントをセグメント化します。**`Environment`、`Department`、`DataSensitivity`などの組織全体の属性を定義し、エージェント ID に割り当てます。 これらの属性を条件付きアクセス ポリシー条件で使用して、運用リソースへの非運用エージェントのアクセスをブロックするなど、きめ細かい制御を大規模に適用します。 詳細については、「 [カスタム セキュリティ属性の割り当て](https://learn.microsoft.com/ja-jp/entra/identity/users/users-custom-security-attributes)」を参照してください。
- **リスクの高いエージェントを自動的にブロックします。**[Identity Protection](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-risky-agents) によって高リスク レベルのフラグが設定されたエージェント ID をブロックする条件付きアクセス ポリシーをデプロイします。 これは危険なユーザーをブロックするのと似ていて、侵害されたエージェントが直ちに遮断されるようにします。
- **エージェント固有の条件付きアクセス ポリシーを作成します。** エージェントのユーザーを対象とするポリシーに依存しないでください。 エージェントは MFA などの対話型コントロールを満たすことはできません。そのため、ID フィルター、リスクシグナル、および名前付きの場所を制御ポイントとして使用する個別のポリシーを作成します。 ポリシーを適用する前に、レポート専用モードを使用してポリシーをテストします。 詳細なガイダンスについては、「 [エージェントの条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/agent-id)」を参照してください。
- **エージェントへの影響について既存のポリシーを確認します。** 広範なポリシー ("すべてのユーザーが MFA を使用する必要がある" など) を監査して、エージェント フローを意図せずにブロックしないようにします。 エージェント ID を除外し、適切な制御を使用して専用エージェント ポリシーを作成するようにリファクタリングします。
- **最小特権のアクセス許可を実装します。**[承認ガイダンス](https://learn.microsoft.com/ja-jp/entra/agent-id/authorization-agent-id)を使用して、各エージェントに必要なアクセス許可のみを付与します。 便宜上、広範なアクセス許可を付与しないでください。 特定のスコープ、API リソース、またはサイトにアクセス許可を制限します。 アクセス許可を定期的に確認し、適切なサイズに設定します。

### エージェントのライフサイクルを管理する

効果的なガバナンスにより、エージェントが拡散するのを防ぎ、エージェントがライフサイクル全体にわたって責任を持ち続けられるようにします。 ガバナンス ツールについては、 [エージェントの ID ガバナンスと、エージェント ID の](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview)[Access パッケージに関するページを](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-access-packages)参照してください。

- **すべてのエージェントをMicrosoft Entraに登録します。** Copilot Studio、Azure、外部プラットフォームのいずれに組み込まれているかにかかわらず、すべてのエージェントをエージェント ID フレームワークを使用してMicrosoft Entraに登録します。 一元化された登録により、シャドウ AI が排除され、IT に完全な可視性が提供されます。 サポートされているメソッドについては、 [エージェント作成チャネル](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-id-creation-channels)を参照してください。
- **名前付け規則を標準化します。** エージェント ID の名前付け規則を定義して適用します 。たとえば、表示名に部門や関数のプレフィックスを付ける ( `Agent-HROnboardingBot`など)。 一貫性のある名前付けにより、エージェントはログと管理センターで認識できるようになります。
- **アクセス レビューにエージェントを含めます。** エージェント ID を含む定期的 [なアクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview) を構成します。 スポンサーは、各エージェントが引き続き必要であり、適切に構成されていることを 6 ~ 12 か月ごとに証明します。 スポンサーから確認が取れない場合は、そのエージェントの廃止を検討してください。
- **孤立したエージェントを監視します。** スポンサーの不足、古いメタデータ、または最近のアクティビティがないエージェントを特定するために、四半期ごとのレビュー プロセスを開発します。 スポンサー プランを再割り当てするか、未使用のエージェントの使用を停止します。 一元化されたビューについては、「 [エージェント ID の表示とフィルター処理」を](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-lists)参照してください。
- **標準化されたアクセスにはアクセス パッケージを使用します。** 一般的なアクセス パターンを持つエージェント (たとえば、カスタマー サポート エージェントのフリート) の場合は、 [アクセス パッケージ](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-access-packages) を使用して、直接のアクセス許可の割り当てではなく、承認ワークフローを通じて時間制限付きの監査可能なアクセス権を付与します。

### エージェント アクティビティの監視と監査

継続的な監視により、エージェントは予想される境界内で動作します。 ログの詳細については、 [エージェントのサインインと監査ログに関するページを](https://learn.microsoft.com/ja-jp/entra/agent-id/sign-in-audit-logs-agents)参照してください。

- **サインイン ログで異常を監視します。** トークン要求の急激な急増、予期しない API へのアクセス、未知の IP 範囲からのサインインなど、異常なパターンのアラートを設定します。 エージェントのサインイン ログには、各トークンの取得と、リソース、資格情報の種類、結果に関する詳細が表示されます。
- **監査ログの構成変更を追跡します。** エージェントのブループリント、資格情報の追加、アクセス許可の付与、ロールの割り当ての変更について [監査ログ](https://learn.microsoft.com/ja-jp/entra/agent-id/sign-in-audit-logs-agents) を監視します。 通常のデプロイ パイプラインの外部で発生した変更に関するアラート。
- **インシデント対応にエージェントを含めます。** セキュリティ インシデントを分析する場合は、影響を受けるリソースにエージェントがアクセスできるかどうかを確認し、インシデントウィンドウでアクティビティを確認します。 エージェント ID チェックを既存の事後分析プロセスに統合します。
- **次の項目に対して事前アラートを設定します:**

    - 資格情報の有効期限 (証明書またはシークレットが終了日に近づいている)
    - 条件付きアクセスまたは Identity Protection によってブロックされたエージェント
    - トークン取得試行の過剰な失敗
    - 予期しないアクセス許可またはロールの変更
- **コンプライアンスのためにログを保持します。** 組織のコンプライアンス フレームワークに必要な期間、ログ保持ポリシーでエージェントのアクティビティがカバーされていることを確認します。 必要に応じて、大量のエージェント ログをセキュリティで保護されたアーカイブにエクスポートします。 構成オプションについては、「 [診断設定の構成」を](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-configure-diagnostic-settings)参照してください。

### 開発と IT ワークフローの調整

エージェントをスムーズにデプロイするには、エージェントを構築する開発者と、エージェントを管理する IT 管理者の間で調整が必要です。

- **お使いの作成チャネルに対応する手順を使用します。** マネージド プラットフォームでは、ID をプロビジョニングしてくれます。 直接Microsoft Graphプロビジョニングを行う場合は、チュートリアルで必要なオブジェクトの種類、プロパティ、ヘッダーを保持し、返された各オブジェクトを確認します。 すべての [作成チャネル](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-id-creation-channels) で資格情報、同意、およびランタイムのセットアップが自動化されるとは考えないでください。
- **生産ハンドシェイクプロセスを確立します。** 新しいエージェントが運用環境に移行したら、ID 管理者にMicrosoft Entra エージェント ID設定を確認させます。ブループリントとスポンサーが正しいことを確認し、必要なアクセス許可に同意が付与されていることを確認し、条件付きアクセス ポリシーが適用されていることを確認します。 [エージェント ID の制限](https://learn.microsoft.com/ja-jp/entra/agent-id/faq)に対してグループの割り当てを確認します。エージェント ID を管理単位に追加することはできません。
- **非運用環境でテストします。** 運用環境にデプロイする前に、別の開発テナントまたはサンドボックスを使用して、エージェント認証フロー、条件付きアクセス ポリシー、およびアクセス許可の構成を検証します。
- **シークレットではないエージェント構成をコードとして扱います。** ブループリント定義、アクセス許可の構成、およびセットアップ スクリプトをソース管理にチェックしますが、トークン、シークレット、秘密キー、証明書パスワードは除外します。 これはピア レビューをサポートし、構成ドリフトを防ぐのに役立ちます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/call-api-azure-services"} -->
## .NET Azure SDKを使用してエージェントからAzure サービスを呼び出す - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-azure-services
- Summary: MicrosoftIdentityTokenCredential と.NET Azure SDKを使用して、Azure サービスをエージェントとして呼び出します。

サインインしているユーザーの委任されたアクセス権を持たない、エージェント独自の ID を使用して BLOB データを読み取る。 Azure サービスは、Azure ロールベースのアクセス制御 (Azure RBAC) によってエージェント ID を承認します。

この記事では、ASP.NET Core エージェントのトークン取得を Azure SDK クライアントで使用できるように調整します。 最も狭いリソース スコープで最小ロールを割り当てます。

### 前提条件

- [ブループリント資格情報と ASP.NET Core サービス](https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-custom#configure-the-blueprint-credential) (トークンの取得を含む)。 ワークステーションで実行するときに、ローカル証明書の構成を再利用します。 この例では、カスタム API のアプリ ロールまたは同意付与は必要ありません。
- 既存のストレージ アカウントと `agent-data` BLOB コンテナー。 例の `<storage-account>` をアカウント名に置き換えます。
- そのコンテナーまたはアカウント上の**エージェント ID のオブジェクト ID** に対する Azure データプレーン ロールの割り当てであり、ブループリントやそのマネージド ID の資格情報に対するものではありません。

エージェント プロジェクトのディレクトリから統合パッケージと Blob Storage SDK をインストールします。

```dotnetcli
dotnet add package Microsoft.Identity.Web.Azure
dotnet add package Azure.Storage.Blobs
```

### トークン資格情報を構成する

依存関係の挿入に `MicrosoftIdentityTokenCredential` を登録します。

`Program.cs`に`builder.Build()`する前に、次の登録を追加し、`using` ディレクティブをファイルの先頭にあるディレクティブとマージします。

```csharp
using Microsoft.Identity.Web;

builder.Services.AddMicrosoftIdentityAzureTokenCredential();
```

この資格情報は、親ジャーニーで設定された Microsoft.Identity.Web の構成を使用します。 ホスト型環境では、マネージド ID のフェデレーション資格証明を使用します。

Warnung

セキュリティ リスクのために、エージェント ID ブループリントの運用環境では、クライアント シークレットをクライアント資格情報として使用しないでください。 代わりに、マネージド ID またはクライアント証明書を使用 [するフェデレーション ID 資格情報 (FIC)](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-config-app-trust-managed-identity) などのより安全な認証方法を使用してください。 これらの方法により、アプリケーション構成内に機密性の高いシークレットを直接格納する必要がなくなり、セキュリティが強化されます。

### エージェントとしてAzure Blob Storageを呼び出す

`MicrosoftIdentityTokenCredential`を挿入し、親ジャーニーで構成された共有クライアント ID を使用してアプリ専用トークンを要求します。

完全な `Program.cs`ではなく、サービス コンポーネントを次に示します。 クラスを`AgentStorageService.cs`に配置し、`builder.Build()`する前に`builder.Services.AddScoped<AgentStorageService>()`に登録し、承認されたアプリケーション操作から`ListBlobsAsync()`を呼び出します。 このアプリ専用操作をトリガーするすべてのエンドポイントで、親ジャーニーの `AgentUser` ポリシーを保持します。

```csharp
using Azure.Storage.Blobs;
using Microsoft.Identity.Web;

public sealed class AgentStorageService
{
    private readonly MicrosoftIdentityTokenCredential _credential;

    public AgentStorageService(MicrosoftIdentityTokenCredential credential)
    {
        _credential = credential;
    }

    public async Task<IReadOnlyList<string>> ListBlobsAsync()
    {
        _credential.Options.RequestAppToken = true;

        var serviceClient = new BlobServiceClient(
            new Uri("https://<storage-account>.blob.core.windows.net"),
            _credential);
        var container = serviceClient.GetBlobContainerClient("agent-data");
        var names = new List<string>();

        await foreach (var blob in container.GetBlobsAsync())
        {
            names.Add(blob.Name);
        }

        return names;
    }
}
```

`RequestAppToken = true` は、自律型でアプリ限定のアクセスを選択します。 ユーザー委任Azure呼び出しの場合は、[[Azure サービスをユーザーとして呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-call-azure-api-as-user)] を使用します。

エージェント ID には、 **ストレージ BLOB データ閲覧者**などの適切なデータ プレーン ロールが必要です。 **閲覧者**などの管理プレーン ロールでは、BLOB データへのアクセスは許可されません。

他のAzure SDK クライアント (Azure Key Vault クライアントなど) と同じ資格情報を使用します。 エンドポイントとロールを、ターゲット サービスに必要な値に置き換えます。

テスト BLOB を含むコンテナーの場合、 `ListBlobsAsync()` はその名前を返す必要があります。空のコンテナーは空のリストを返します。 ストレージ `403` では、成功したトークンの取得とは別に、エージェントのデータ プレーン ロールとターゲット リソースを確認する必要があります。 不足している BLOB データ アクセスを解消するために管理プレーン ロールを付与しないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/call-api-custom"} -->
## ASP.NET Coreを使用してカスタム API をエージェントとして呼び出す - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-custom
- Summary: アプリ専用トークンを取得し、カスタム API を呼び出す ASP.NET Core エージェントを構成します。

クラウド エージェントがサインイン ユーザーのアクセスではなく、自身のアクセス許可でカスタム API を呼び出す場合は、アプリ専用アクセスを使用します。 このチュートリアルでは、許可されているユーザーがエージェントをトリガーし、Microsoft.Identity.Web がダウンストリーム呼び出しのアプリ専用トークンを取得します。

資格情報を構成し、アクセス権を付与し、保護された API 応答を確認します。 エージェントを呼び出すユーザーのアクセス許可と、ダウンストリーム API を呼び出すエージェントのアクセス許可は個別のチェックです。

### 前提条件

- 既存の ASP.NET Core Web API プロジェクトとそのターゲット フレームワーク用の .NET SDK。 例は、.NET 10 と Microsoft.Identity.Web 4.17.0 でテストしました。これらはテスト済みバージョンであり、サポートされている最小バージョンではありません。
- [エージェントの ID 作成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-single-instance-agent)を完了します。これには、テナントの有効化、管理者の承認、記録されたクライアント ID とオブジェクト ID が含まれます。
- ブループリントに登録されている資格情報: ローカル テスト用の証明書、または Azure ホストのマネージド ID フェデレーション資格情報。
- アプリケーションのアクセス許可 (アプリ ロール) に加えて、そのアプリケーション ID URI と HTTPS エンドポイントを公開するカスタム API。 API はアクセス トークンを検証し、そのロールを適用する必要があります。
- ダウンストリーム アプリケーションのアクセス許可を付与する管理者。 カスタム API に対する標準的なテナント全体の同意については、 **クラウド アプリケーション管理者**、 **アプリケーション管理者**、または **AI 管理者** が同意を付与できます。 代わりに、Microsoft Graph アプリケーションのアクセス許可には、**特権ロールの管理者**が必要です。 このプレビューに適用されるロールを Microsoft 担当者に確認してください。 [テナント全体での管理者の同期の許可](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/grant-admin-consent)に関するページを参照してください。
- 割り当てを確認するための `Application.Read.All` を持つ承認済みの Microsoft Graph 管理クライアント。 委任されたアクセスの場合、サインインしているユーザーには、**ディレクトリ閲覧者**などのサポートされているロールも必要です。 この読み取りアクセス許可では、ランタイム アクセスは許可されません。
- [エージェント API に対するユーザー認証](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-authenticate-users)を通じて構成された呼び出し元。`Agent.User` が構成および検証され、[エージェントへのアクセスの制御](https://learn.microsoft.com/ja-jp/entra/agent-id/control-user-access-agents#define-app-roles)を通じて割り当てられています。 その手順では、両方のロール定義ステップを完了します。 サンプルでは `RequireRole("Agent.User")` を保持します。ダウンストリームの同意では呼び出し元は承認されません。

### パッケージをインストールする

既存のプロジェクトがない場合は、`dotnet new webapi --framework net10.0 --name AgentApi`でプロジェクトを作成し、`cd AgentApi`を実行します。 このガイダンスを既存のプロジェクトに追加するときは、既存のターゲット フレームワークを維持します。

Web API のプロジェクト ファイルを含むディレクトリから次のコマンドを実行します。

```dotnetcli
dotnet add package Microsoft.Identity.Web --version 4.17.0
```

### ブループリント認証情報を設定する

API を実行する場所の構成を使用します。 両方ではなく、1 つの資格情報ソースを構成します。

## [ローカル ワークステーション](#tab/local)
#### ローカル開発用の認証情報を設定する

エージェント プロジェクトの `appsettings.json` で、`AzureAd:Instance` を `https://login.microsoftonline.com/` に設定し、`AzureAd:TenantId` をテナント ID に設定し、`AzureAd:ClientId` をセットアップ時に記録されたクライアント ID に設定します。

[セットアップ中に登録された証明書を使用します](https://learn.microsoft.com/ja-jp/entra/agent-id/create-single-instance-agent#add-a-certificate-for-confidential-clients)。 Microsoft Graphにアップロードされた公開証明書だけでなく、秘密キーを含む対応する PFX が必要です。

`appsettings.Development.json`では、この`ClientCredentials`配列を使用します。 マネージド ID 資格情報を追加したり、PFX ファイルをコミットしたりしないでください。

```json
{
  "AzureAd": {
    "ClientCredentials": [
      {
        "SourceType": "Path",
        "CertificateDiskPath": "<absolute-path-to-local-pfx>"
      }
    ]
  }
}
```

アプリを起動する PowerShell ターミナルで、 `$env:ASPNETCORE_ENVIRONMENT = "Development"` を設定し、 `$env:AzureAd__ClientCredentials__0__CertificatePassword = Read-Host "PFX password" -MaskInput`設定します。 `-MaskInput`には PowerShell 7 を使用します。 環境変数は、JSON ファイルまたはシェル履歴にパスワードを配置せずにパスワードを提供します。 アプリを停止した後、`Remove-Item Env:\AzureAd__ClientCredentials__0__CertificatePassword` を使用してクリアします。 運用環境では、このローカル ファイル構成を使用しないでください。

## [Azure ホスト](#tab/azure)
この構成は、指定したユーザー割り当てマネージド ID が割り当てられ、そのフェデレーション資格情報がブループリントで構成されたAzure ホストで使用します。 ワークステーションの資格情報は含まれません。

`ClientId`を、`appsettings.json`のセットアップ時に記録されたクライアント ID に設定します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "<tenant-id>",
    "ClientId": "<agent-client-id>",
    "ClientCredentials": [
      {
        "SourceType": "SignedAssertionFromManagedIdentity",
        "ManagedIdentityClientId": "<managed-identity-client-id>"
      }
    ]
  }
}
```

---

Warnung

セキュリティ リスクのために、エージェント ID ブループリントの運用環境では、クライアント シークレットをクライアント資格情報として使用しないでください。 代わりに、マネージド ID またはクライアント証明書を使用 [するフェデレーション ID 資格情報 (FIC)](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-config-app-trust-managed-identity) などのより安全な認証方法を使用してください。 これらの方法により、アプリケーション構成内に機密性の高いシークレットを直接格納する必要がなくなり、セキュリティが強化されます。

### アプリケーションのアクセス許可を付与する

作成手順で説明されているように、ブループリントの `requiredResourceAccess`で API のアプリ ロールを宣言します。 アクセス許可を宣言しても、その権限が付与されるわけではありません。

カスタム API の構成済みアプリケーション ID URI の後に、同意要求とトークン要求の両方で `/.default` を使用します。 既定の URI 形式は `api://<custom-api-client-id>`ですが、API で定義されている場合は、代わりにカスタム URI を使用する必要があります。

1. 管理者にブラウザーで次の URL を開いてサインインさせ、要求されたアクセス許可を確認させます。 プレースホルダーを置き換え、クエリ パラメーター値を URL エンコードし、行を 1 つの URL に結合します。 エージェントが無人でのみ実行されている場合でも、ブループリントに登録されている `web` リダイレクト URI を使用します。 一意の `state` 値を生成し、それを保持してコールバックを検証します。

    ```http
    GET https://login.microsoftonline.com/<tenant-id>/v2.0/adminconsent
        ?client_id=<agent-client-id>
        &scope=<custom-api-application-id-uri>/.default
        &redirect_uri=<registered-web-redirect-uri>
        &state=<state>
    ```
2. 返された `state` を送信した値と一致させます。 `admin_consent=True` が存在し、`error` パラメーターが返されていないことを確認します。 エラーコールバックには、`admin_consent=True`も含まれます。 予想されるテナントを確認しますが、コールバックのテナント値を使用して呼び出し元を認証または承認しないでください。 応答の形式については、「[Microsoft ID プラットフォームに対する管理者の同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-admin-consent)」を参照してください。
3. [Microsoft Graph Explorer を](https://developer.microsoft.com/graph/graph-explorer)開き、承認された管理アカウントを使用して同じテナントにサインインします。 **[アクセス許可の変更]** を使用して `Application.Read.All`を要求し、必要に応じて許可されている管理者に同意を付与してもらいます。 **GET** と **v1.0** を選択し、次のリクエストを実行します。 Graph Explorer は、その管理アクセス トークンを提供します。エージェントのダウンストリーム トークンを使用しないでください。

    ```http
    GET https://graph.microsoft.com/v1.0/servicePrincipals/<agent-identity-object-id>/appRoleAssignments
    ```

    共有 OAuth クライアント ID やブループリントのオブジェクト ID ではなく、`<agent-identity-object-id>` の作成時に記録されたエージェント ID の `id` を使用します。 `@odata.nextLink`値に従います。 `principalId`がエージェント ID のオブジェクト ID であり、`resourceId`がカスタム API のサービス プリンシパル オブジェクト ID であり、`appRoleId`が目的のロールであることを確認します。 必要な読み取りアクセス許可と委任されたユーザー ロールについては、「 [appRoleAssignments の一覧表示](https://learn.microsoft.com/ja-jp/graph/api/serviceprincipal-list-approleassignments)」を参照してください。

新しい割り当てが表示されるまで、しばらく待ちます。 それでも見つからない場合は、トークンを要求する前に、承認されたアクセス許可とテナントを確認してください。

### ASP.NET Coreの構成

`Program.cs` で、Microsoft.Identity.Web、HTTP クライアント、および受信 `AgentUser` 承認ポリシーを登録します。 このパスでは、 `AddAgentIdentities` や `WithAgentIdentity`を使用せずに、通常の機密クライアント トークンの取得を使用します。 着信呼び出し元のトークンは、エージェント API 用です。ダウンストリーム アプリ専用トークンはカスタム API 用です。

```csharp
using System.Net.Http.Headers;
using Microsoft.Identity.Abstractions;
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

builder.Services
    .AddMicrosoftIdentityWebApiAuthentication(builder.Configuration)
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();

builder.Services.AddHttpClient();
builder.Services.AddAuthorization(options =>
{
    options.AddPolicy(
        "AgentUser",
        policy => policy.RequireRole("Agent.User"));
});

var app = builder.Build();

app.UseAuthentication();
app.UseAuthorization();

// Map the custom API endpoint before app.Run().
app.Run();
```

### API を呼び出す

`IAuthorizationHeaderProvider.CreateAuthorizationHeaderForAppAsync` を使用してください。 カスタム API の `.default` スコープを文字列として渡します。 `<custom-api-application-id-uri>`を同意に使用したのと同じ URI に置き換え、`https://api.contoso.com/data`を API エンドポイントに置き換えます。 プロバイダーは、構成されたクライアント ID と資格情報を直接使用します。

`app.Run()` の前に、`Program.cs` 内のコメントに次のエンドポイントを挿入します。 必要な `using` ディレクティブは既にファイルの先頭にあります。 エンドポイントはアプリ専用の Authorization ヘッダーを取得し、カスタム API に送信します。

```csharp
app.MapGet("/custom-api", async (
    IAuthorizationHeaderProvider authorizationHeaderProvider,
    IHttpClientFactory httpClientFactory) =>
{
    string authorizationHeader = await authorizationHeaderProvider
        .CreateAuthorizationHeaderForAppAsync(
            "<custom-api-application-id-uri>/.default");

    HttpClient client = httpClientFactory.CreateClient();
    client.DefaultRequestHeaders.Authorization =
        AuthenticationHeaderValue.Parse(authorizationHeader);

    using HttpResponseMessage response =
        await client.GetAsync("https://api.contoso.com/data");
    response.EnsureSuccessStatusCode();

    return Results.Content(
        await response.Content.ReadAsStringAsync(),
        response.Content.Headers.ContentType?.ToString());
})
.RequireAuthorization("AgentUser");
```

返される認可ヘッダーには、`Bearer` スキームが含まれます。 運用エンドポイントからトークンまたは認可ヘッダーを返さないでください。

このサンプルでは、 `Agent.User` ロールを持つ認証済みの呼び出し元が必要です。 呼び出し元がアプリ専用操作をトリガーできるようにする前に、 [エージェントの受信アクセス ポリシー](https://learn.microsoft.com/ja-jp/entra/agent-id/control-user-access-agents) を使用してその割り当てを構成します。

エンドポイントに必要なアプリケーションのアクセス許可のみを要求します。 アプリ ロールの定義と付与に関するガイダンスについては、 [アプリケーション ロール](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps)を参照してください。

### API アクセスを確認する

成功したトークン応答では、API に承認は確立されません。

1. 構成済みの blueprint 資格情報を利用できる環境で、そのプロジェクト ディレクトリでプロジェクトを実行します。 マネージド ID の構成には、指定したマネージド ID とフェデレーションが構成されている Azure ホストが必要です。ローカル ワークステーションの資格情報は提供されません。

    ```dotnetcli
    dotnet run --urls https://localhost:5001
    ```

    ワークステーションの場合は、まず「ローカル開発資格情報を構成する」を完了してください。 `dotnet dev-certs https --trust` で必要に応じて、ASP.NET Core 開発証明書を信頼します。これにより、対話型の確認が必要な場合があります。 証明書の検証を無効にしないでください。 未認証の `401` 応答だけを対象とした無人のローカル スモーク テストでは、代わりに `dotnet run --urls http://localhost:5001` で開始し、トークンなしでその HTTP URL にアクセスできます。 HTTP 経由でアクセス トークンを送信しないでください。
2. [エージェント API にユーザーを認証する](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-authenticate-users)のアップストリーム クライアントを使用して、必要な委任スコープと  ロールを持つ`Agent.User`アクセス トークンを取得します。 割り当てを変更した後、新しいトークンを要求します。 ソース管理またはシェル履歴に記録せずに、テスト シェルで `AGENT_API_ACCESS_TOKEN` 環境変数として使用できるようにします。 ID トークン、Graph 管理トークン、またはダウンストリーム カスタム API トークンに置き換えないでください。
3. 別の PowerShell ターミナルで、エージェント エンドポイントを呼び出します。

    ```powershell
    $response = Invoke-WebRequest `
        -Uri "https://localhost:5001/custom-api" `
        -Headers @{ Authorization = "Bearer $env:AGENT_API_ACCESS_TOKEN" }
    $response.StatusCode
    $response.Content
    ```

    `200 OK` を返す API エンドポイントの場合は、`200` とその応答本文が想定されます。 エージェントは、カスタム API を受信ユーザーとしてではなく、エージェント自身として呼び出します。 ダウンストリームの非成功ステータスにより、`EnsureSuccessStatusCode` が失敗します。このサンプルでは、ダウンストリーム エラーが一致する受信状態コードに変換されません。
4. Authorization ヘッダーなしで要求を繰り返します。エージェントからの `401 Unauthorized` が想定されます。 有効なエージェント API トークンであっても `Agent.User` が欠けていると、テナントがそのトークンを発行した場合、`403 Forbidden` が想定されます。 割り当てが必要な場合、テナントは最初にトークンの発行を拒否する可能性があります。
5. ダウンストリーム API で、署名、発行者、audience、有効期間、および必要なアプリ ロールが検証されていることを確認します。 検証済みトークンの `oid` を、ブループリントのオブジェクト ID ではなくエージェント ID のオブジェクト ID と比較し、その `roles` クレームを確認します。 [ダウンストリーム API で Agent ID トークンを検証する](https://learn.microsoft.com/ja-jp/entra/agent-id/how-to-validate-agent-tokens-downstream-api) を参照してください。 成功したトークン応答だけでは、これらのチェックを証明できません。
6. 本番環境の権限付与を削除するのではなく、別個のテスト用 ID またはフィクスチャを使用して、必要なロールを持たないトークンをダウンストリーム API が拒否することをテストします。 その API では拒否されることを想定し、その状態をエージェントの例外応答から推測しないでください。

アクセス トークン、証明書アサーション、秘密キーをログに記録しないでください。 トラブルシューティング時に相関 ID と要求時刻を記録します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/call-api-microsoft-graph"} -->
## エージェントとしてASP.NET CoreでMicrosoft Graphを呼び出す - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-microsoft-graph
- Summary: エージェント ID のアプリ専用トークンを使用してMicrosoft Graphを呼び出す GraphServiceClient を構成します。

受信呼び出し元の委任されたアクセス権ではなく、エージェントのアプリケーションのアクセス許可を持つディレクトリ ユーザーを一覧表示します。

この記事では、エージェント API が呼び出し元を個別に承認している間に、エージェントのMicrosoft Graph トークンを取得するように`GraphServiceClient`を構成します。

### 前提条件

- その操作に必要な Microsoft Graph アプリケーションのアクセス許可。
- 管理者の同意を得てエージェント ID に付与されたアプリケーションのアクセス許可。 [エージェント ID に Microsoft Graph のアプリケーション権限を付与する](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-application-permissions-agent-identity)を参照してください。
- [ブループリント資格情報および ASP.NET Coreサービス](https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-custom#configure-the-blueprint-credential) (トークンの取得や `AgentUser` インバウンド認証ポリシーなど)。 ワークステーションのテスト用にローカル証明書の構成を再利用します。 このMicrosoft Graph例では、そのチュートリアルのカスタム API アプリ ロールや同意付与は必要ありません。

### Microsoft Graphの追加

統合パッケージをインストールします:

```dotnetcli
dotnet add package Microsoft.Identity.Web.GraphServiceClient
```

親記事で構成したサービスに `GraphServiceClient` を登録します。 アプリ専用アクセスの場合は、`https://graph.microsoft.com/v1.0` を `options.Scopes` に設定し、`["https://graph.microsoft.com/.default"]` を `builder.Services.AddMicrosoftGraph` に設定して `options.BaseUrl` を呼び出します。 構成されたクライアント ID を直接使用します。 `WithAgentIdentity`を追加しないでください。

エージェント API の`builder.Build()`で`Program.cs`の前に、この登録を配置します。

```csharp
builder.Services.AddMicrosoftGraph(options =>
{
    options.BaseUrl = "https://graph.microsoft.com/v1.0";
    options.Scopes = ["https://graph.microsoft.com/.default"];
});
```

### Microsoft Graph を呼び出す

`RequestAppToken`を `true` に設定すると、`GraphServiceClient` はエージェント ID 用のアプリ専用トークンを取得します。

次の `using` ディレクティブを `Program.cs`の先頭にあるディレクティブとマージし、その単一の `app.Run()`の前にエンドポイントを挿入します。 カスタム API エンドポイントは省略できます。

```csharp
using Microsoft.Graph;
using Microsoft.Identity.Web;

app.MapGet("/graph-users", async (GraphServiceClient graphClient) =>
{
    var users = await graphClient.Users.GetAsync(request =>
        request.Options.WithAuthenticationOptions(options =>
        {
            options.RequestAppToken = true;
        }));

    return Results.Ok(users?.Value);
})
.RequireAuthorization("AgentUser");
```

クライアントは、親記事で設定された共有クライアント ID とブループリント資格情報を使用します。 エージェント ID のオーバーライドを追加しないでください。 この例では、 `User.Read.All`などのユーザーを一覧表示できるアプリケーションのアクセス許可が必要です。 呼び出しに必要なアクセス許可のみを付与します。

### Graph 呼び出しを確認する

親体験の [API アクセス テスト](https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-custom#verify-api-access)に従い、 `/custom-api` を `/graph-users`に置き換えます。 エージェントに必要な Graph アプリケーションのアクセス許可がある場合は、`200` とユーザーの JSON コレクションが返されることを想定します。 このエンドポイントは最初のページを返しますが、ディレクトリ内のすべてのユーザーが含まれるとは限りません。

インバウンド トークンがない場合は、`401` となることを想定します。 それ以外は有効だが `Agent.User` が欠けたトークンでは、テナントがそのトークンを発行した場合、`403` になることが想定されます。 下流の Graph でエラーが発生すると、エージェントから同じ状態が返されるのではなく、サンプルが例外をスローします。 エージェント ID に対する Graph の同意を、呼び出し元のロールの割り当てとは別に確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/client-id-metadata-documents"} -->
## Microsoft Entra IDのクライアント ID メタデータ ドキュメント - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/client-id-metadata-documents
- Summary: クライアント ID メタデータ ドキュメントを使用して、OAuth クライアントが事前にクライアントを登録せずに Microsoft Entra ID に対して自身を識別できるようにする方法について説明します。

クライアント ID メタデータ ドキュメント (CIMD) は、OAuth クライアントをEntra IDに登録する新しい方法です。 CIMD は主に、リモート MCP サーバーに接続する必要がある AI エージェントによって使用されます。

Important

Microsoft Entra IDでのクライアント ID メタデータ ドキュメントのサポートは、パブリック プレビュー段階にあります。 このプレビュー版はサービス レベル アグリーメントなしで提供されています。運用環境のワークロードに使用することはお勧めできません。 一部の機能はサポートされていないか、機能が制限されている可能性があります。 詳細については、「 [オンライン サービスのユニバーサル ライセンス条項](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all)」を参照してください。

### CIMD を選ぶ理由

AI エージェントは、さまざまな MCP サーバーを使用して作業を実行できます。 これらの MCP サーバーの一部は、Entra の OAuth サーバー (WorkIQ、Azure Storage MCP、エンタープライズで構築された MCP サーバーなど) によって保護される場合があります。 その他のサーバーは、別の OAuth サーバー (GitHub、Workday、Slack など) によって保護される場合があります。 汎用 AI エージェントの場合、使用するすべての MCP サーバーを知る方法は実用的ではありません。そのため、AI エージェントが検出するすべての OAuth サーバーを知るのは現実的ではありません。 AI エージェントには、OAuth サーバーに動的に登録し、クライアント ID を取得する方法が必要です。

クライアント ID メタデータ ドキュメント (CIMD) を使用すると、OAuth クライアントは、事前に登録されたクライアント ID ではなく、OAuth `client_id` 値として HTTPS URL を使用して自身を識別できます。 そのパブリック URL の JSON ドキュメントには、リダイレクト URI やクライアント資格情報などのクライアントの OAuth メタデータが含まれています。 これにより、Entra IDなどの OAuth サーバーで JSON ドキュメントをフェッチし、それを使用してアクセス トークンをクライアントに安全に発行できます。

CIMD は、クライアントが、以前の関係がない多数の承認サーバーに接続する必要がある場合に便利です。 たとえば、AI エージェントは、実行時にリモート モデル コンテキスト プロトコル (MCP) サーバーを検出でき、各サーバーが異なる承認サーバーを使用する場合があります。 すべてのクライアントをすべての承認サーバーに登録する必要があることはスケーラブルではありません。

CIMD は、 [OAuth クライアント ID メタデータ ドキュメント仕様](https://datatracker.ietf.org/doc/draft-ietf-oauth-client-id-metadata-document/)によって定義されます。

### CIMD のしくみ

一般的な CIMD 承認フローには、次の手順があります。

[Image: MCP クライアントを MCP サーバーに接続しているユーザーを示すスイムレーン図。クライアントはMicrosoft Entra IDを検出し、CIMD URL をクライアント ID として使用して承認要求を送信し、Entra はメタデータ ドキュメントを取得して検証します。Entra は、必要に応じて同意を取得し、必要に応じてエージェント ID を作成し、クライアントが MCP サーバーの呼び出しに使用するアクセス トークンを発行します。]

1. MCP クライアントは、MCP サーバーが承認サーバーとしてMicrosoft Entra IDを使用していることを検出します。
2. クライアントは承認サーバーメタデータを読み取り、CIMD がサポートされていることを判断します。
3. クライアントが承認要求を送信します。 その `client_id` は、メタデータ ドキュメントの HTTPS URL です。
4. Microsoft Entra IDは、要求された`client_id`とドキュメントの`client_id`との完全一致を含め、ドキュメントを取得し、その内容を検証します。
5. Microsoft Entra IDは、標準ドキュメント URL から安定したアプリ ID を取得し、テナント内で一致するエージェント ID を検索します。
6. ID が存在しない場合は、テナント ポリシーによって、同意を通じて作成できるかどうかが決まります。 管理者は、代わりに CIMD クライアントを事前に追加できます。
7. Microsoft Entra IDは、要求されたリダイレクト URI とアクセス許可を検証し、必要な同意を取得し、対象ユーザー制限のアクセス トークンを発行します。
8. クライアントは、MCP サーバーにトークンを提示します。

CIMD URL は、クライアントの永続的な ID です。 ドキュメントを別の URL に移動すると、別の ID が作成され、古い ID に付与されたアクセス許可は保持されません。

### Microsoft Entra が CIMD クライアントを表す方法

Microsoft Entra IDは、クライアントが承認される各テナントの[エージェント ID](https://learn.microsoft.com/ja-jp/entra/agent-id/what-are-agent-identities) として CIMD クライアントを表します。

CIMD に基づくエージェント ID:

- 正規の CIMD URL から派生したアプリ ID を持っています。
- CIMD URL を変更できない識別子として格納します。
- 各テナントに読み取り専用エージェント ID ブループリントがあり、ブループリント サービス プリンシパルはありません。
- OAuth 構成の信頼できるソースとして外部メタデータ ドキュメントを使用します。
- エージェント ID インベントリ、監査ログ、サインイン ログに表示されます。

メタデータは外部ドキュメントに残るため、Entra アプリケーション オブジェクトに格納されている OAuth 構成を検査する機能では CIMD クライアントが評価されない場合があります。 CIMD を導入する前に 、ガバナンスに関する考慮事項 を確認してください。

### CIMD を使用する場合

実装者は、可能な場合は常にクライアントの Entra への事前登録を優先する必要があります。 大量または戦略的な統合の場合、従来の登録済みクライアント ID は、最も安定した ID と最も広範な Entra 機能を提供します。 CIMD は、次のすべての条件が適用される場合にのみ使用する必要があります。

- クライアントは、多数の独立して運用される承認サーバーに接続する必要があります。
- 承認サーバーでは、クライアントを合理的に事前登録できません。
- クライアントは、ユーザーが関与する委任された OAuth フローを使用します。
- クライアントは、公開 HTTPS URL 上で安定したメタデータを発行できます。
- クライアントは、この記事で説明されている制限を受け入れます。

実行時に多数のリモート サーバーを検出する MCP クライアントが主なシナリオです。

### CIMD 対応クライアント

次の表に、Entra の CIMD サポートに対してテストおよび検証されたクライアントの一覧を示します。

| Client | クライアント ID メタデータ ドキュメント | プレビューの互換性 |
| --- | --- | --- |
| クロード符号 | https://claude.ai/oauth/claude-code-client-metadata | Supported. |
| Claude | https://claude.ai/oauth/mcp-oauth-client-metadata | Supported. |
| コーデックス | https://chatgpt.com/oauth/codex/client.json | Supported. |
| ChatGPT | https://chatgpt.com/oauth/client.json | サポートされていません。 その機密クライアント認証フローは、Microsoft Entra プレビューではサポートされていません。 |
| Visual Studio Code | https://vscode.dev/oauth/client-metadata.json | サポートされていません。 Microsoft のファースト パーティ クライアントは CIMD を使用しません。 |
| GitHub Copilot | https://github.com/copilot/desktop/client-metadata.json | サポートされていません。 Microsoft のファースト パーティ クライアントは CIMD を使用しません。 |
| 公式の MCP SDK を使用して構築されたカスタム クライアント | 制御するドメインの安定した HTTPS URL でメタデータ ドキュメントをホストします。 | Supported. |
| カスタム クライアントの実装 | 制御するドメインの安定した HTTPS URL でメタデータ ドキュメントをホストします。 | Supported. |

### CIMD 対応 MCP サーバー

次の表は、CIMD のサポートが確認されている Microsoft MCP サーバーの網羅的ではない一覧です。

| MCP サーバー | リモート MCP サーバー URL | CIMD テストの状態 |
| --- | --- | --- |
| エンタープライズビルドのカスタム MCP サーバー | -- | サポートされています。 [このガイドを参照してください](https://learn.microsoft.com/ja-jp/entra/agent-id/secure-mcp-server-with-entra-id)。 |
| [IT 管理者向け Microsoft MCP](https://github.com/microsoft/EnterpriseMCP) | `https://mcp.svc.cloud.microsoft/admin` | まだサポートされていません。 |
| [Azure管理 MCP (ARM)](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/management/azure-resource-manager-mcp-quickstart) | `https://mcp.management.azure.com` | まだサポートされていません。 |
| [Azure DevOps MCP](https://learn.microsoft.com/ja-jp/azure/devops/mcp-server/remote-mcp-server) | `https://mcp.dev.azure.com/{organization}` | まだサポートされていません。 |
| [ワークIQ MCP](https://learn.microsoft.com/ja-jp/microsoft-365/copilot/extensibility/work-iq/mcp/quickstart/github-copilot-cli) | `https://workiq.svc.cloud.microsoft/mcp` | まだサポートされていません。 |
| [Fabric IQ MCP](https://learn.microsoft.com/ja-jp/fabric/iq/connectors/fabric-iq-mcp) | `https://fabriciq.svc.cloud.microsoft/v1/mcp/fabriciq` | まだサポートされていません。 |
| [Foundry MCP](https://learn.microsoft.com/ja-jp/azure/foundry/mcp/get-started) | `https://mcp.ai.azure.com` | まだサポートされていません。 |
| [Microsoft Sentinel MCP](https://learn.microsoft.com/ja-jp/azure/sentinel/datalake/sentinel-mcp-tools-overview) | `https://sentinel.microsoft.com/mcp/data-exploration` | まだサポートされていません。 |
| [Dataverse MCP](https://learn.microsoft.com/ja-jp/power-apps/maker/data-platform/data-platform-mcp) | `https://{dataverseOrgName}.crm.dynamics.com/api/mcp` | まだサポートされていません。 |

### サポートされている機能と制限事項

次の表は、CIMD を基盤とするエージェント ID の機能と制限事項をまとめたものです。

| Capability | CIMD のサポート |
| --- | --- |
| サインインしているユーザーによる OAuth 承認コード フロー | サポート |
| 更新トークン | サポート |
| Proof Key for Code Exchange (PKCE) | サポート |
| クライアントの資格情報フロー | サポートしていません |
| デバイス コード フロー | サポート |
| OAuth リソースまたはトークンの対象ユーザーとして機能する | サポートしていません |
| ユーザーのサインイン用の ID トークンまたは SAML トークン | サポートしていません |
| 共有クライアント シークレット | サポートしていません |
| 機密クライアント認証 (以下を含む) `private_key_jwt` | プレビュー期間中はサポートされていません。メタデータ ドキュメント内のキーが処理されない |
| CIMD を使用する Microsoft のファースト パーティ クライアント | サポートされていません。既存のファースト パーティ登録プロセスを使用してください |
| Publisher検証またはMicrosoft 365認定 | サポートしていません |
| 1 つのブループリントを共有する複数のエージェント ID | サポートしていません |
| エージェント ユーザー アカウント | サポートしていません |
| Windows Web アカウント マネージャー (WAM) | サポートしていません |
| 従来のクライアント ID との間のインプレース変換 | サポートしていません |

### セキュリティ モデル

CIMD は、クライアントが URL を制御することを証明します。 クライアントが信頼できる、または組織のデータへのアクセスを受け取る必要があることを証明するものではありません。

Microsoft Entra IDは、次の保護を適用します。

- **HTTPS のみの識別子:** CIMD クライアント ID は、パスを含む HTTPS URL である必要があります。 URL では、ユーザー情報とフラグメントは許可されません。
- **正確な ID 一致:** ドキュメント内の `client_id` は、クライアント ID として使用される URL と正確に一致している必要があります。
- **リダイレクトの完全一致:** 認可要求内のリダイレクト URI は、ドキュメント内のいずれかの URI と完全に一致している必要があります。
- **同意ポリシーの適用:** 既存のテナント同意ポリシーは、ユーザーがクライアントを追加できるかどうか、および付与できる委任されたアクセス許可を決定します。
- **アプリ専用トークンなし:** CIMD クライアントは、クライアント資格情報の付与を使用できません。
- **対象の制限:** Microsoft Entra ID は、対象が CIMD クライアントであるトークンを発行しません。

### CIMD を使用したクライアントの同意とアクセス許可

Entra では、CIMD を使用するクライアントを未確認として扱い、既存のテナント同意ポリシーを尊重します。 つまり、次の規則が適用されます。

| テナント設定 | ユーザーが同意できる内容 |
| --- | --- |
| 既定の同意ポリシー | ユーザーは CIMD クライアントにサインインできます。 これにより、テナントにエージェント ID が作成されます。 ユーザーは、Microsoft Graph の `openid` や `User.Read` などの非常に限られた OAuth スコープ セットのみを CIMD クライアントに付与できます。 [リスクベースのステップアップ](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-risk-based-step-up-consent) により、ユーザーは CIMD クライアントに他のアクセス許可を付与できなくなります。 |
| ユーザーの同意を許可しない | Entra Admin Center の [ユーザーの同意を **許可しない** ] 設定でユーザーの同意を無効にしたテナントでは、ユーザーは CIMD クライアントに同意できません。 つまり、CIMD クライアントをテナントに追加することも、CIMD クライアントに OAuth スコープを付与することもできません。 |
| その他の同意ポリシー | [同意ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/manage-app-consent-policies)を使用することで、テナントはユーザーが CIMD クライアントに同意することを許可できます。 管理者は、ユーザーの同意を許可する条件をきめ細かく制御できます。 |

### CIMD の管理者コントロール

テナントは、[同意ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/manage-app-consent-policies)によって、ユーザーが CIMD クライアントを追加したり、新しいアクセス許可を付与したりすることを防ぐことができます。 次のいずれかの方法を使用します。

- Entra 管理センターの **[ユーザーの同意を許可しない]** 設定を使用して、すべてのユーザーの同意をブロックします。
- 検証済みの発行元からのアプリに対してのみユーザーの同意を許可します。

これらのポリシーのいずれかを使用すると、管理者以外のユーザーが CIMD クライアントをテナントに追加できなくなります。 [アプリの同意ポリシーの管理](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/manage-app-consent-policies)を参照して、テナントで同意ポリシーを構成します。

CIMD を使用して特定のエージェントまたはクライアントの使用を有効にするには、管理者は CIMD URL を指定することで、エージェント ID をテナントに個別に追加できます。 これは、Entra 管理センターまたは Microsoft Graph API を使用して行うことができます。 [CIMD クライアントの管理](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-client-id-metadata-document-clients)を参照してください。

### ガバナンスに関する考慮事項

CIMD を使用する前に、次の考慮事項を考慮してください。

- クライアント所有者はメタデータ ドキュメントを制御し、その内容を変更できます。
- ドキュメント URL は、Microsoft Entra ID では不変です。 URL の変更には、新しい ID と新しい同意付与が必要です。
- アプリケーション オブジェクトに格納されている構成を検査するアプリ管理ポリシーやその他のコントロールでは、CIMD ドキュメントにのみ残っているメタデータは扱われません。
- CIMD クライアントは、発行元の検証やMicrosoft 365認定をサポートしていません。
- Entra では、CIMD URL のテナントマネージド ドメインの許可リストまたはブロックリストは提供されません。
- ドキュメント URL またはそのドメインの制御を失うと、そのクライアント ID を信頼するすべてのテナントに影響する可能性があります。

最小限の特権で委任されたアクセス許可を常に使用し、機密性の高いアクセスを必要とするクライアントを事前に承認し、サインインを監視し、不要になった ID を削除します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/concept-agent-id-design-patterns"} -->
## Microsoft Entra エージェント ID の設計パターン - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/concept-agent-id-design-patterns
- Summary: ブループリント、エージェント ID、エージェントのユーザー アカウントなど、AI エージェント アーキテクチャを Microsoft Entra エージェント ID にマップする方法について説明します。

Microsoft Entra エージェント ID には、新しい ID コンストラクトと、既存の認証と承認のパターンに関する新しい考え方が導入されています。 これらのコンストラクトがどのように一緒に適合するかを理解するには、一般的な AI エージェントのデプロイ パターンと、それらが Microsoft Entra エージェント ID にどのようにマップされるかを確認すると便利です。

この記事では、一般的な AI エージェントのデプロイ パターンと、それらが Microsoft Entra エージェント ID にどのようにマップされるかについて説明します。 この記事では、まず、主要な ID の概念を確認し、アクセス許可と信頼の境界について説明した後、一般的なデプロイ パターンについて説明します。

作成するブループリントとエージェント ID の数に関する詳細な決定ガイダンスについては、「 [エージェント ID アーキテクチャの計画](https://learn.microsoft.com/ja-jp/entra/agent-id/how-to-plan-agent-identity-architecture)」を参照してください。

### 主な概念

Microsoft Entra エージェント ID の基盤となるコンポーネントを次に示します。 初めて使用する場合は、この記事に進む前に [、Microsoft Entra エージェント ID の主要な概念](https://learn.microsoft.com/ja-jp/entra/agent-id/key-concepts) から始めてください。

#### アイデンティティ コンストラクト

この記事で説明するパターン全体で、次の ID コンストラクトが使用されます。

- **[エージェント ID ブループリント](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint)**: 1 つ以上のエージェント ID のテンプレートと認証基盤。 資格情報とポリシーが保持され、そこから作成されたすべてのエージェント ID に適用されます。
- **[エージェント ID ブループリント プリンシパル](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint#agent-identity-blueprint-principals)**: マルチインスタンス ブループリントがテナントに追加されたときに作成されたMicrosoft Entra オブジェクト。 トークンを取得し、エージェント ID を作成し、ブループリントに代わって監査ログに表示されます。 単一インスタンスのブループリントには、このプリンシパルがありません。
- **[エージェント ID](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-identities)**: ダウンストリーム リソースに対する独自のアクセス許可を持つ、特定の AI エージェントのランタイム ID。
- **[エージェントのユーザー アカウント](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-users)**: エージェント ID とペアになったオプションの 1:1 アカウント。エージェントがユーザー オブジェクトを必要とするシステムにアクセスする必要がある場合にのみ必要です。

#### アクセス許可モデル

ブループリント レベルのアクセス許可とエージェント ID レベルのアクセス許可は、さまざまな目的に役立ちます。

- **フリート ブループリントのアクセス許可** は、明示的に構成された継承と同意によって共通のベースラインを提供できます。 単一インスタンス エージェントにはブループリント プリンシパルがなく、アクセス許可を直接受け取ります。
- **エージェント ID のアクセス許可は、** 特定のエージェントに対する差別化されたアクセス許可を表します。 これらのアクセス許可は、同じシステム内の異なるエージェントがダウンストリーム リソースへの異なるアクセスを必要とする場合に使用します。

詳細については、「[Microsoft Entra エージェント ID で](https://learn.microsoft.com/ja-jp/entra/agent-id/configure-inheritable-permissions-blueprints)ブループリントと承認[の継承可能なアクセス許可を構成する」](https://learn.microsoft.com/ja-jp/entra/agent-id/authorization-agent-id)を参照してください。

#### 信頼境界

**信頼境界**とは、1 つの侵害が境界全体に影響すると見なされる共有リスク サーフェスを指します。 個別のサービス アカウント、シークレット、およびネットワーク セグメントを持つ個別のプラットフォームで実行されているエージェントは、信頼境界を共有しません。

信頼境界はアプリケーションの脅威モデリングの決定であり、Microsoft Entra エージェント ID によって定義されるものではありません。

### デプロイ パターン

次のパターンは、実際のエージェントのデプロイに基づいています。 各エージェント アーキテクチャ、その ID 構造、および関連するアクセス許可とガバナンスに関する考慮事項について説明します。

#### ローコード シングルトン エージェント

特定のタスクを支援する 1 つのエージェント。通常は、Microsoft Copilot Studio のような低コードまたはコードなしのプラットフォーム上に構築されます。 エージェントは、常にサインインしているユーザーの代わりに動作するか (対話型)、または常にそれ自体 (自律的) として機能します。

**構造:** 1 つのブループリント → 1 つのエージェント ID

このデプロイ パターン自体が、ブループリントの [インスタンス モード](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint#instance-modes-preview)を決定するものではありません。 単一インスタンスのブループリントと 1 つの子 ID を持つマルチインスタンス ブループリントの両方に 1 つのエージェント ID がありますが、クライアント ID、トークンの取得、およびアクセス許可の継承は異なります。

単一のエージェント ID を持つブループリントは冗長に見えるかもしれませんが、このブループリントはエージェントに一貫した条件付きアクセス ポリシー、監視、ガバナンス、監査エントリを提供します。これは、マルチエージェント システムに必要なインフラストラクチャと同じで、最小限のセットアップで実現します。

**アクセス許可:** エージェント ID に直接アクセス許可を付与します。 ブループリントの継承可能なアクセス許可は、通常、シングルトン ケースでは必要ありません。

**エージェントのユーザー アカウント:** エージェントがExchange、Teams、またはユーザー オブジェクトを必要とする別のシステムにアクセスする必要がある場合を除き、必須ではありません。

#### ドメイン ワーカー (シーケンシャル マルチエージェント)

複数のエージェントが緊密に結合されたシーケンシャル ワークフローで連携し、共通のドメイン目標に対応します。 通常、エージェントはコードベースを共有し、同じランタイム環境 (たとえば、同じ Kubernetes 名前空間またはコンテナー) で実行され、同じセキュリティ体制を持ちます。 各エージェントには、個別の責任があり、ダウンストリーム リソースへのアクセスが異なります。 このパターンは、マルチエージェント設計の [シーケンシャル オーケストレーション](https://learn.microsoft.com/ja-jp/azure/architecture/ai-ml/guide/ai-agent-design-patterns#sequential-orchestration-example) にマップされます。

**構造:** 1 つのブループリント→複数のエージェント ID (エージェント ロールごとに 1 つ)

ここでは、すべてのエージェントが同じ信頼境界を共有するため、1 つのブループリントを使用することが適切です。 各エージェントは、監査ログとサインイン ログでアクションを特定のエージェントに属性付けできるように、独自のエージェント ID を取得し、各エージェントがダウンストリーム リソースに対して異なるアクセス許可を保持できるようにします。

*例: 小売製品管理システムには、店舗在庫、製品比較、仕入先在庫の 3 つのエージェントがあります。 3 つすべてが同じ Kubernetes 名前空間で実行され、同じチームによってビルドされます。 3 つのエージェント ID を持つ 1 つのブループリントを使用し、それぞれが独自のリソースをスコープとするアクセス許可を持ちます。*

**アクセス許可:** ブループリントで共有ベースラインのアクセス許可を継承可能として設定します。 ロール固有のアクセス許可を各エージェント ID に直接割り当てます。

**エージェントのユーザー アカウント:** 通常、ドメイン ワーカー エージェントには必要ありません。

#### ドメイン ワーカーとの同時オーケストレーター

オーケストレーター エージェントは、受信タスクに基づいて異なるドメイン ワーカーを動的にアクティブ化します。 ドメイン ワーカーは、異なるプラットフォームで実行され、異なるチームによって運用され、信頼境界を越える場合があります。 このパターンは、マルチエージェント設計の [同時実行オーケストレーション](https://learn.microsoft.com/ja-jp/azure/architecture/ai-ml/guide/ai-agent-design-patterns#concurrent-orchestration) にマップされます。

**構成:**

- ブループリント A → オーケストレーター エージェント アイデンティティ
- ブループリント B → ドメイン ワーカー エージェント 用の ID (ロールごとに 1 つ、信頼境界を越えるグループ)
- ブループリント C →別のドメイン ワーカー グループ (別のチームまたはプラットフォームによって運用されている場合)

ドメイン ワーカーは信頼の境界を越えるため (個別のランタイム、シークレット、またはチーム)、個別のブループリントが必要です。 ブループリントの資格情報は、その信頼ドメインに特化しているため、あるドメインにおける侵害がピアエージェントに影響を与えることはありません。

**エフェメラル エージェント ID:** このパターンのバリアントでは、エフェメラル エージェント ID が使用されます。 オーケストレーターは、特定の対話 (メンテナンス サブシステムとの調整など) を容易にするために実行時に一時エージェント ID を作成し、ブループリントから継承されたアクセス許可を付与し、セッションの終了時に ID を削除します。 これにより、ブラスト半径がタスクの期間に制限されます。

注

エフェメラル エージェント ID の作成は実行時に行われます。これにより、非決定的な待機時間が発生します。 待機時間が影響を受けやすいシナリオで、このトレードオフを評価します。

**アクセス許可:** オーケストレーターと各ドメイン ワーカー グループには、それぞれのブループリントとエージェント ID をスコープとする独自のアクセス許可セットがあります。

**エージェントのユーザー アカウント:** 特定のドメイン ワーカーがユーザー オブジェクト依存リソースにアクセスする必要がある場合を除き、通常はオーケストレーターまたはドメイン ワーカー レベルでは必要ありません。

#### ユーザーごとのエージェント (small-n)

ユーザーまたは組織単位ごとに個別のエージェント ID が作成されます。 たとえば、SOC アナリスト エージェントには、クラウド環境ごとに 1 つのインスタンスがある場合や、監査エージェントに部門ごとに 1 つのインスタンスがある場合があります。 エージェント ID の数は、ディレクトリ ユーザーごとに 1 つではなく、中程度 (数十から数百) です。

**構造:** 1 つのブループリント → ユーザー、部門、または環境ごとに 1 つのエージェント ID

このパターンは、各エージェント インスタンスに異なるアクセス許可、異なる監査境界、または独立したライフサイクルが必要な場合に適しています (たとえば、部門のエージェントを他のユーザーに影響を与えずに無効にすることができます)。

**アクセス許可:** 各エージェント ID には、そのユーザーまたは組織単位をスコープとするアクセス許可が保持されます。 ブループリントから継承可能なアクセス許可は最小ベースラインを設定し、各エージェント ID には必要に応じて追加のアクセス許可が付与されます。

**エージェントのユーザー アカウント:** 各エージェントがユーザーまたは部門の名前付き担当者 (たとえば、担当地域に代わって電子メールを受信する専用のセールス エージェント) として機能する場合は、各エージェント ID をエージェントのユーザー アカウントとペアリングすることを検討してください。

#### デジタルワーカー(完全自律エージェント)

完全に自律的なエージェントは、デジタル従業員として機能し、通常は人の従業員のために予約されたリソース (Exchange メールボックス、OneDrive 共有、Teams プレゼンス) でプロビジョニングされます。 これはエージェントの自律性の最高レベルです。

**構造体:** 1 つのブループリント→ 1 つのエージェント ID→ 1 つのエージェントのユーザー アカウント

各デジタル ワーカーには、独自のエージェントのユーザー アカウントが必要です。 エージェント ID とエージェントのユーザー アカウントの間の 1 対 1 の関係は固定されています。複数のエージェント ID 間でエージェントのユーザー アカウントを共有することはできません。

*例: 電子メールに応答し、組織図に人間のマネージャーが割り当てられる、実際のメールボックスを持つ AI 営業担当者 (グローバル アドレス一覧にリストされています)。*

**アクセス許可:**エージェントのユーザー アカウントに、必要な特定のExchange、Teams、およびOneDriveアクセス許可を付与します。 委任されたアクセスについては、「 [委任されたアクセス許可の同意を要求する](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-agent-access-microsoft-365)」を参照してください。 アプリケーションへのアクセスについては、[Microsoft ID プラットフォームの「アクセス許可と同意」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)。

**エージェントのユーザー アカウント:** 必須。 デジタル ワーカー エージェント ID ごとに 1 つのエージェントのユーザー アカウントを作成します。

### 回避するパターン

#### スケールアウト レプリカに個別のエージェント ID は必要ありません

同じエージェント コード (スケールアウト) の複数のインスタンスを実行する場合、個別のエージェント ID は必要ありません。 スケールアウトはランタイムの問題です。ブループリントはエージェント ID としてトークンを取得し、エージェントの複数のインスタンスはすべて同じ ID で同時に実行できます。 レプリカごとに個別のエージェント ID を作成すると、監査、アクセス制御、またはアカウンタビリティの利点なしに、ディレクトリ オブジェクトと管理オーバーヘッドが追加されます。

#### メモリとコンテキストの管理では、個別のエージェント ID は必要ありません

エージェント メモリは通常、共有データ ストア (Azure Cache for Redis や Azure AI 検索 など) であり、取得時にセッション ID でデータがフィルター処理されます。 そのデータ ストアへのアクセスは、セッションごとに個別の ID ではなく、エージェント ID のアクセス許可によって制御されます。 メモリ分離用にエージェント ID を分離すると、セキュリティ上の利点なしに複雑さが増します。

#### ディレクトリでスケールされたオブジェクトごとのエージェント ID を使用しない

現在、大量の会議、ドキュメント、または一時オブジェクトごとに 1 つのエージェント ID を作成することは、ディレクトリ レベルの ID では実用的ではありません。 高フラックスのシナリオでは、共有エージェント ID を使用し、アプリケーション 層のセッションまたはコンテキスト識別子に依存して相互作用を区別します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/concept-agent-identity-deletion"} -->
## エージェント ID の削除のしくみについて説明します - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/concept-agent-identity-deletion
- Summary: Microsoft Graph がエージェント ID オブジェクトの削除に関するドキュメントでどのように記述しているか、また、どの関連オブジェクトの動作について確認が必要となるかについて説明します。

Microsoft Graph は、エージェント ID とアプリケーション オブジェクトの論理削除と復旧についてドキュメントを作成します。 そのパブリック削除 API 参照では、エージェント ID ブループリントまたはブループリント プリンシパルを削除しても、子エージェント ID または関連するエージェント ユーザー アカウントも削除されるかどうかは指定されていません。 Microsoftがお客様のシナリオでの動作を確認しない限り、カスケードに依存しないでください。

アプリケーションの論理的な削除の一般的な動作については、「 [アプリケーションの削除と回復に関する FAQ」](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/delete-recover-faq)を参照してください。 この記事では、個々の Graph オブジェクトに関して説明されている動作と、これらの API 参照で指定されていない関連オブジェクトの動作を分離します。

### オブジェクトの関係性

| オブジェクト | ディレクトリ オブジェクトの種類 | 文書化されたリレーションシップまたは操作 |
| --- | --- | --- |
| エージェント ID ブループリント | アプリケーション | Graph アプリケーション削除 API を使用して、アプリケーション オブジェクトを削除します。 |
| エージェント ID 設計図の主例 | サービス プリンシパル | Graph servicePrincipal delete API を使用してサービス プリンシパルを削除します。 |
| エージェント識別子 | `agentIdentity` サービス プリンシパル | `agentIdentityBlueprintId` プロパティは、そのブループリントを識別します。 Graph agentIdentity delete API を使用してエージェント ID を削除します。 |
| エージェント ユーザー | `agentUser`、特殊なユーザー サブタイプ | [agentUser リソース](https://learn.microsoft.com/ja-jp/graph/api/resources/agentuser?view=graph-rest-beta&preserve-view=true)には、親エージェント ID との 1 対 1 のリレーションシップがあります。 agentIdentity 削除 API では、関連付けられているエージェント ユーザーに対する処理は指定されていません。 そのオブジェクトを個別に確認します。 |

### 無効化と削除

ブループリントを削除する前に、無効にすることが適切なアクションかどうかを検討してください。

- **無効**: ブループリントのプリンシパルまたはそのエージェントの ID による認証を阻止しますが、オブジェクト自体はそのまま残します。 これは、エージェント アクティビティを一時的に停止したり、問題を調査したりする場合に使用します。 詳細については、[エージェント ID の無効化](https://learn.microsoft.com/ja-jp/entra/agent-id/disable-agent-identities)を参照してください。
- **削除**: アドレス指定された特定の Graph オブジェクトの削除要求を送信します。 [アプリケーション削除 API](https://learn.microsoft.com/ja-jp/graph/api/application-delete) は、削除されたアプリケーションに 30 日間の復旧期間があることを説明しています。 [agentIdentity 削除 API](https://learn.microsoft.com/ja-jp/graph/api/agentidentity-delete?view=graph-rest-beta&preserve-view=true) には、削除されたエージェント ID に対して同じ期間が記載されています。

### 関連オブジェクトのクリーンアップと復元

削除するオブジェクトに一致する API を使用します。

- `DELETE /applications/{applicationObjectId}`を使用してブループリント アプリケーションを削除します。
- `DELETE /servicePrincipals/{servicePrincipalId}`を使用してブループリント プリンシパルを削除します。
- `DELETE /servicePrincipals/{id}/microsoft.graph.agentIdentity`を使用して 1 つのエージェント ID を削除します。

パブリック Graph API リファレンスでは、指定されたオブジェクトの削除について記載しています。 ブループリント アプリケーションまたはプリンシパルを削除すると、子エージェント ID または関連するエージェント ユーザーのクリーンアップがトリガーされるかどうかは指定されません。 [Graph 復元 API](https://learn.microsoft.com/ja-jp/graph/api/directory-deleteditems-restore) は、アプリケーションを復元しても、関連付けられているサービス プリンシパルが自動的に復元されないように指定します。そのプリンシパルを個別に復元します。 API 参照では、クリーンアップのタイミング、内部クリーンアップ アクター、または親の復元を復元するか、子オブジェクトへの変更を元に戻すかは指定されていません。

削除する前に、回復が必要になる可能性があるオブジェクト ID を記録します。 操作の後、各関連オブジェクトを個別に確認します。 オブジェクトが論理的に削除された場合は、そのオブジェクトを独自の ID で復元します。ブループリントまたはそのプリンシパルを復元すると、関連オブジェクトが復元されるとは想定しないでください。

復元手順については、 [エージェント ID オブジェクトの削除と復元に関する記事を](https://learn.microsoft.com/ja-jp/entra/agent-id/howto-delete-agent-identity)参照してください。

### 監査ログ

記録されたディレクトリ操作を調査するには、テナントの[Microsoft Entra監査ログ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-audit-logs)を確認します。 Graph 削除 API 参照では、関連オブジェクトの特定の内部クリーンアップ アクターまたは監査シーケンスは指定されません。

### 割当の考慮事項

公開されている Graph API のドキュメントには、エージェント ID とアプリケーションに関する論理削除と、30 日間の復旧期間について記載されています。 エージェント ID 固有のクォータ、ブループリントあたりのエージェント ID の最大数、継承可能なリソース アプリの最大数、または削除後いつクォータが再び利用可能になるかは指定していません。 容量計画の前に、現在のMicrosoft Entraサービスの制限を確認し、エージェント ID 固有の制限を確認してください。 論理的な削除によってすぐにクォータが解放されるとは想定しないでください。

一般的なディレクトリ制限については、[Microsoft Entraサービスの制限と制限に関する説明を](https://learn.microsoft.com/ja-jp/entra/identity/users/directory-service-limits-restrictions)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/concept-inheritable-permissions"} -->
## Microsoft Entra エージェント IDの継承可能なアクセス許可

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/concept-inheritable-permissions
- Summary: Microsoft Entra エージェント IDのエージェント ID ブループリントに必要なリソース アクセス宣言と継承可能なアクセス許可の違いについて説明します。

エージェント ID ブループリントを構築するときに、必要 *なリソース アクセス* と *継承可能な*アクセス許可という 2 つの主要なアクセス許可関連の構成があります。 これらの構成は連携して、エージェントに必要なもの、同意時に管理者が確認する内容、およびエージェント ID へのアクセス許可のフローを定義します。

これらの構成と、それらの構成が承認に与える影響の関係を理解することは、エージェントブループリントを設計する開発者と、エージェントを組織にオンボードする管理者の両方にとって不可欠です。

### 必要なリソース アクセス

アクセス許可の継承は、マルチインスタンス ブループリントとブループリント プリンシパルを使用するフリートに適用されます。 クラウドまたはローカルの単一インスタンス エージェントにはブループリント プリンシパルがなく、[アクセス許可が直接付与されます](https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-single-instance-agent)。 必要なリソース アクセスを宣言することはできますが、これらの宣言だけではアクセスは許可されません。

必要なリソース アクセスは、エージェント ID ブループリントの API の初期宣言と、ブループリントの子エージェント ID が動作するために必要なアクセス許可です。 これは、一連のターゲット リソース アプリケーションと、エージェントが要求する特定の委任されたスコープとアプリケーション ロールとして表されます。

必要なリソース アクセスは、エージェントの静的同意アクセス許可の一覧として機能します。 テナント管理者がエージェントの承認を確認すると、この一覧によって同意の決定が明示的かつレビュー可能になります。 *「このエージェントは何を機能させる必要があるか」という質問に*答えます。

動的同意では、アクセス許可が明示的に要求され、リソース アプリが継承可能として構成されている場合でも、継承されるアクセス許可を付与できます。 ただし、動的に要求されたアクセス許可は、必要なリソース アクセスでも宣言されていない限り、前もって表示されません。

必要なリソース アクセスの主な特性:

- エージェントが初期エクスペリエンスに必要とするアクセス許可のベースライン セットを宣言します。
- 同意とオンボード プロセス中にテナント管理者に表示されます。
- 権限付与ではなく宣言です。 承認には管理者の同意が必要です。

### 継承可能なアクセス許可

継承可能なアクセス許可は、エージェント ID ブループリントで構成されたリソース アプリの一覧であり、そのブループリントから作成されたエージェント ID によって自動的に継承できるアクセス許可を定義します。 管理者がエージェント ID ブループリント プリンシパルにアクセス許可を付与し、それらのアクセス許可が継承可能としてリストされているリソース アプリからのアクセス許可である場合、組織内のそのブループリントから作成されたすべての現在および将来のエージェント ID は、トークンを使用してそれらのアクセス許可を自動的に受け取ります。

継承可能なアクセス許可は、一般的なデプロイの課題に対処します。複数の環境または部署間で同じエージェントの複数のインスタンスがある場合、管理者がすべてのエージェント ID に対して同じアクセス許可に対して再同意することを望まない。 継承可能なアクセス許可を使用すると、管理者はブループリント レベルで 1 回承認し、その承認が自動的に適用されます。

#### 継承の 2 つの条件

エージェント ID によって権限を継承するには、次の *両方* の条件を満たす必要があります。

- **リソース スコープ、ロール、またはその両方は、**エージェント ID ブループリントの継承可能なアクセス許可の構成に一覧表示されている必要があります。
- **アクセス許可は、次の方法で付与する必要があります**。
    - *必要なリソース アクセス*を使用した静的同意、または
    - 同意要求で明示的に宣言されたアクセス許可を持つ動的同意。

いずれかの条件がない場合、継承は行われません。

#### 継承可能なアクセス許可に含まれるもの

継承可能なアクセス許可では、次の両方がサポートされます。

- **委任されたスコープ**: エージェントの委任されたアプリケーションアクセス許可アクセス トークン `scp` 要求に表示されます。
- **アプリケーション ロール**: エージェントのアプリケーションアクセス許可トークン `roles`要求に表示されます。

#### 継承パターン

リソース アプリごとに次のパターンがサポートされています。

| パターン | 説明 |
| --- | --- |
| **すべて許可** | 指定したリソース アプリで使用可能なすべての委任されたスコープまたはアプリケーション ロールを継承します。 ブループリント プリンシパルに対して新しく付与されたスコープまたはロールが自動的に含まれます。 |
| **なし** | 指定したリソース アプリのスコープまたはロールを継承しません。 このパターンを使用して、スコープやロールの継承を個別に明示的に無効にします。 |

スコープとロールは、同じリソース アプリで個別に構成できます。 たとえば、ロールを継承しないときにすべてのスコープを継承したり、その逆を行ったりすることができます。

### 宣言、許可、継承

必要なリソース アクセスと継承可能なアクセス許可は *構成*です。単独で承認を付与することはありません。 宣言された内容、付与された内容、継承された内容の違いを理解することが重要です。

| レイヤー | それは何か | 誰が制御する | 影響 |
| --- | --- | --- | --- |
| **必要なリソースへのアクセス** | エージェントが機能するために必要な API とアクセス許可の一覧 | 開発者 (ブループリント上) | 同意レビュー中に管理者に表示されます。 アクセス権は付与されません。 |
| **継承可能なアクセス許可** | 継承の対象となるリソース アプリの一覧 | 開発者 (ブループリント上) | エージェント ID へのアクセス許可フローを持つリソース アプリを定義します。 アクセス権は付与されません。 |
| **ブループリント プリンシパルに対する同意** | テナントの管理者によってブループリントプリンシパルに与えられる権限 | テナント管理者 | 承認を付与します。 リソース アプリも継承可能として一覧表示されている場合、アクセス許可はすべてのエージェント ID に送信されます。 |
| **エージェント ID に対するユーザーまたはエージェントの同意** | 特定のエージェント ID に直接付与されるアクセス許可 | テナント管理者 | その特定のエージェント ID に対してのみ承認を付与します。 |
| **トークンの有効なアクセス許可** | 継承された＋直接付与された権限が統合されたセット | プラットフォーム (トークン発行時) | エージェント ID が実行時に実際に実行できること。 |

Note

継承されたアクセス許可は、Microsoft Entra 管理センターまたは Microsoft Graph を介したエージェント ID に対するアクセス許可として表示されません。 これらは、実行時にトークンの内容でのみ監視できます。 プラットフォームは、トークンの発行中に継承されたアクセス許可と直接付与されたアクセス許可を統合します。

### アクセス許可構成の早見表

次のクイック ルールを使用します。

- ブループリント レベルでの静的承認は、必要なリソース アクセスにアクセス許可が含まれているかどうかに依存します。
- ブループリント レベルでの動的同意は、アクセス許可が必要なリソース アクセスに含まれていないが、アクセス許可を明示的に要求する必要がある場合でも機能します。
- エージェント ID への継承は、リソース アプリが継承可能として構成されているかどうかによって異なります。
- 事前の可視性は、アクセス許可が必要なリソースへのアクセスにあるかどうかによって異なります。

#### 静的同意 (ブループリント プリンシパル)

| 必要なリソースアクセスの許可はありますか？ | リソース アプリは継承可能ですか? | エージェント ID によって継承されますか? | 管理者にすぐに見える形で表示されますか？ |
| --- | --- | --- | --- |
| Yes | Yes | Yes | Yes |
| Yes | No | No | Yes |
| No | Yes | No | No |
| No | No | No | No |

#### 動的同意 (ブループリントの基本方針、明示的に求められた許可)

| 必要なリソースアクセスの許可はありますか？ | リソース アプリは継承可能ですか? | エージェント ID によって継承されますか? | 管理者にすぐに見える形で表示されますか？ |
| --- | --- | --- | --- |
| Yes | Yes | Yes | Yes |
| Yes | No | No | Yes |
| No | Yes | Yes | No |
| No | No | No | No |

エージェント ID に対する直接の同意は、すべてのケースで引き続き使用できますが、これらの許可は、その特定のエージェント ID にのみ適用されます。

### ベスト プラクティス

エージェント ブループリントに必要なリソース アクセスと継承可能なアクセス許可を構成する場合は、セキュリティ、使いやすさ、および将来のスケーラビリティのバランスを取ります。

- **事前アクセス許可を最小限に抑えます。** 必要なリソース アクセスにエージェントのコア機能に不可欠なリソース アクセスのみを含めます。 インストール時に不要なアクセス許可を要求すると、摩擦が増し、テナント管理者との信頼が低下します。
- **将来のアクセス許可を事前に宣言します。** 継承可能なアクセス許可の一覧で、今後のエージェント機能に必要になる可能性があるリソース アプリを指定します。 この透明性により、管理者は将来の同意要求を予測でき、環境間での展開がよりスムーズになります。
- **再利用可能な場合は、継承可能なアクセス許可を使用します。** 継承可能なアクセス許可を使用して、管理者がブループリント レベルで 1 回同意を付与し、その承認が、複数のデプロイや環境全体を含むすべてのエージェント ID に自動的に適用されるようにします。 アクセス許可が必要な場合は、リソース アプリを継承可能にして、管理者が各エージェント ID に個別に付与する必要がないようにすることをお勧めします。
- **ガバナンスをシンプルで予測可能な状態に保ちます。** 必要なアクセス許可と後で要求される可能性のあるアクセス許可を明示的に定義することで、組織は明確なアクセス制御を維持し、予期しないアクセス許可のエスカレーションを回避するのに役立ちます。
- **セキュリティへの影響を確認します。** 継承可能なアクセス許可が過剰なアクセスを許可したり、必要以上に機密性の高いリソースを公開したりしないようにします。 コンプライアンスを維持し、リスクを最小限に抑えるために、アクセス許可リストを定期的に監査します。

### シナリオの例

次のシナリオは、さまざまなアクセス許可構成がさまざまな展開ニーズにどのように対応するかを示しています。

#### シナリオ 1: エージェントには、後でアクセス許可を必要とするオプションの機能があります

Priya は、ナレッジ ベースからの質問に回答する IT ヘルプ デスク エージェントを構築しています。 Priya は、顧客が後でインシデントの作成や Teams への投稿などのオプションのアクションを有効にすることを期待しています。 Priya は、必要なリソース アクセスを空または最小限のままにします。 彼女は、継承可能なアクセス許可の一覧でエージェントが使用するリソース アプリを定義します。 会社がアクション機能を有効にすると、管理者はブループリント プリンシパルに対して必要なアクセス許可を 1 回付与し、その承認はすべてのデプロイで再利用されます。

#### シナリオ 2: エージェントには、継承可能なアクセス許可が必要です

Mateo は、ユーザー プロファイルの読み取りとタスクの作成にMicrosoft Graphアクセスする必要がある新しい雇用オンボーディング エージェントを構築しています。 Mateo は、必要なリソース アクセスのベースライン Graph アクセス許可を一覧表示し、Graph リソース アプリを継承可能なアクセス許可の一覧に追加します。 彼の会社がエージェントを複数の部署にロールアウトすると、管理者レビューは一貫しています。毎回同じアクセス許可が要求され、継承可能な指定によって、繰り返しの承認作業が減ります。

#### シナリオ 3: エージェントには継承できないアクセス許可が必要

Lin は、機密性の高いタスクを実行するために小規模な管理者チームによって使用される特権運用エージェントを構築しています。 エージェントには、すぐに高い特権のアクセス許可が必要です。 Lin は、必要なリソース アクセスにこれらを含めますが、継承可能なアクセス許可の一覧には意図的に追加しません。 彼女の会社では、各インストールに対して新たな明示的な管理者の決定が必要です。これにより、高特権アクセスの権限の蔓延が減少します。

#### シナリオ 4: エージェントには、組織ごとに異なるアクセス許可が必要です

Aisha は、コンプライアンス証拠コレクター エージェントを構築しています。 一部のテナントでは、Microsoft 365監査ソースからプルする必要があります。また、SharePoint サイトからプルする必要があるテナントもあります。 Aisha は、必要なリソース アクセスで小さなコア セットを定義し、継承可能なアクセス許可の一覧に使用可能なリソースの完全なメニューを一覧表示します。 各組織は、アーキテクチャに一致するアクセス許可のみを付与し、継承可能なアプローチにより、ロールアウト中に繰り返される承認が減ります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/configure-client-id-metadata-document"} -->
## クライアント ID メタデータ ドキュメントを使用するようにクライアントを構成する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/configure-client-id-metadata-document
- Summary: OAuth または MCP クライアントをMicrosoft Entra IDに接続するときに、クライアント ID メタデータ ドキュメントを発行し、その URL をクライアント ID として使用します。

クライアント ID メタデータ ドキュメント (CIMD) を使用すると、OAuth クライアントはパブリック HTTPS URL を `client_id`として使用できます。 この記事では、CIMD ドキュメントを発行し、それを使用してMicrosoft Entra IDから委任されたアクセス トークンを要求する方法について説明します。

Important

Microsoft Entra IDでのクライアント ID メタデータ ドキュメントのサポートは、パブリック プレビュー段階にあります。 このプレビュー版はサービス レベル アグリーメントなしで提供されています。運用環境のワークロードに使用することはお勧めできません。 一部の機能はサポートされていないか、機能が制限されている可能性があります。 詳細については、「 [オンライン サービスのユニバーサル ライセンス条項](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all)」を参照してください。

CIMD を実装する前に、[Microsoft Entra IDのクライアント ID メタデータ ドキュメント](https://learn.microsoft.com/ja-jp/entra/agent-id/client-id-metadata-documents)を確認して、サポートされているシナリオ、セキュリティ モデル、および制限事項を理解してください。

### Prerequisites

この手順を完了するには、以下が必要です。

- 承認コード フローと PKCE をサポートする OAuth クライアント。
- JSON ドキュメントを公開できる安定した公開 HTTPS エンドポイント。
- Microsoft Entra IDでセキュリティ保護された MCP サーバー。 MCP サーバーを準備するをご覧ください。
- CIMD サポートが利用可能なMicrosoft Entra テナント。
- ユーザーの同意が利用できない場合に [CIMD クライアントを追加し、委任されたアクセス許可を付与](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-client-id-metadata-document-clients#add-via-admin-center) できるテナント管理者。 サインインをテストする前に、管理者にドキュメントの URL、ターゲット リソース、および要求されたスコープを渡します。

### MCP サーバーを準備する

CIMD クライアントは、サーバーの保護されたリソース メタデータとMicrosoft Entra IDから、MCP サーバーに関するすべての情報を学習します。 [Microsoft Entra ID で MCP サーバーを保護する](https://learn.microsoft.com/ja-jp/entra/agent-id/secure-mcp-server-with-entra-id) に従ってサーバーを設定します。 この記事では、サーバーの登録、委任されたスコープの公開、保護されたリソース メタデータの公開、アクセス トークンの検証について説明します。

`https://mcp.contoso.com/mcp`など、末尾にスラッシュがない空でないパスで MCP エンドポイントをホストします。 ホスト ルートを使用しないでください。一部の MCP クライアントではスラッシュが追加され、リソース識別子が一致しなくなったため、トークンの取得が失敗します。 Microsoft Entra IDでは、アプリケーション ID URI の末尾のスラッシュは受け入れられません。

次に、次の設定を確認します。 この記事の例では、`https://mcp.contoso.com/mcp` にある MCP サーバーを使用して、`mcp.access` スコープを公開してい ます。

| Setting | 必須の値 | Example |
| --- | --- | --- |
| サーバーのアプリ登録のアプリケーション ID URI | 空でないパスを持ち、末尾にスラッシュがないサーバーの正規エンドポイント URL。 | `https://mcp.contoso.com/mcp` |
| 保護されたリソース メタデータ内の `resource` | アプリケーション ID URI と同じ値。 クライアントは、 `resource` パラメーターでこの値を送信します。v2 アクセス トークンの `aud` は、リソース アプリケーションのクライアント ID GUID です。 | `https://mcp.contoso.com/mcp` |
| 保護されたリソース メタデータ内の `authorization_servers` | テナントの Microsoft Entra 承認サーバー URL、またはマルチテナント サーバーの `organizations`。 | `https://login.microsoftonline.com/{tenant}/oauth21/2026-08` |
| 保護されたリソース メタデータ内の `scopes_supported` | クライアントが要求する完全修飾委任スコープ。 | `https://mcp.contoso.com/mcp/mcp.access` |

サーバーがそのメタデータを公開していることを確認します。

```http
GET https://mcp.contoso.com/.well-known/oauth-protected-resource
```

応答には、前の表の `resource`、 `authorization_servers`、および `scopes_supported` の値が含まれている必要があります。

### メタデータ ドキュメントを発行する

クライアント ID として使用する予定の URL で JSON ドキュメントを発行します。 例:

```http
GET https://client.contoso.com/oauth/client-metadata.json
Content-Type: application/json
```

```json
{
  "client_id": "https://client.contoso.com/oauth/client-metadata.json",
  "client_name": "Contoso Agent",
  "client_uri": "https://client.contoso.com",
  "logo_uri": "https://client.contoso.com/logo.png",
  "redirect_uris": [
    "https://client.contoso.com/oauth/callback"
  ],
  "grant_types": [
    "authorization_code",
    "refresh_token"
  ],
  "response_types": [
    "code"
  ],
  "token_endpoint_auth_method": "none"
}
```

次の要件に従ってください:

- 空でないパスを含む HTTPS URL を使用します。
- ドキュメントを提供する正確な URL に`client_id`を設定します。
- URL を短く安定した状態に保ちます。 同意と管理のエクスペリエンスに表示される場合があります。
- クライアントが使用する可能性があるすべてのリダイレクト URI を一覧表示します。 Microsoft Entra IDでは、正確な文字列一致が使用されます。
- HTTPS のリダイレクトURIを使用します。 ループバック リダイレクト URI は、該当する OAuth 仕様で許可されているローカル のネイティブ クライアント シナリオに使用できます。
- Microsoft Entra ID がドキュメントを取得する際、HTTP リダイレクトに依存しないでください。
- 成功した HTTP 状態と有効な JSON 応答を返します。
- `token_endpoint_auth_method` を `none` に設定します。 プレビュー期間中は、クライアント シークレットまたは秘密キー クライアント アサーションを使用しないでください。

ドキュメント形式は、 [OAuth クライアント ID メタデータ ドキュメント仕様](https://datatracker.ietf.org/doc/draft-ietf-oauth-client-id-metadata-document/)によって定義されます。

Caution

ドキュメントの URL とそのドメインは、有効期間が長いセキュリティ資産として扱います。 ドキュメントを別の URL に移動すると、Microsoft Entra ID ではそれを別のクライアントとして扱います。 既存の同意付与は転送されません。

### 認可サーバーの対応を確認する

URL をクライアント ID として送信する前に、対象テナントの認可サーバーが CIMD に対応していることを確認します。

1. 承認サーバーを特定します。 MCP サーバーの場合は、 `WWW-Authenticate` ヘッダーでアドバタイズされた URL から保護されたリソース メタデータをフェッチし、 `authorization_servers` 値を読み取ります。 次の例では、 `/mcp` エンドポイントとは別に、サーバーの配信元でメタデータをホストします。

    ```http
    GET https://mcp.contoso.com/.well-known/oauth-protected-resource
    ```

    ```json
    {
      "resource": "https://mcp.contoso.com/mcp",
      "authorization_servers": ["https://login.microsoftonline.com/{tenant}/oauth21/2026-08"]
    }
    ```

    他の保護されたリソースの場合は、 `https://login.microsoftonline.com/{tenant}/oauth21/2026-08`を使用します。ここで、 `{tenant}` が `common`、テナント ID、または組織の検証済みドメインです。
2. 認可サーバーの URL に `/.well-known/openid-configuration` を追加して、認可サーバーのメタデータを取得します。

    ```http
    GET https://login.microsoftonline.com/{tenant}/oauth21/2026-08/.well-known/openid-configuration
    ```
3. 応答に `client_id_metadata_document_supported` プロパティがあるか確認します。 CIMD 対応の認可サーバーは、`true` を返します:

    ```json
    {
      "client_id_metadata_document_supported": true
    }
    ```

プロパティが見つからない場合や `false` である場合は、CIMD クライアント ID を送信しないでください。 登録済みのクライアント ID または承認サーバーがサポートする別の登録方法にフォールバックします。

### 認可リクエストを送信する

`client_id`をメタデータ ドキュメントの URL に設定します。 MCP サーバーの場合は、保護されたリソース URL も `resource` パラメーターに含めます。

```http
GET https://login.microsoftonline.com/{tenant}/oauth21/2026-08/authorize
    ?client_id=https%3A%2F%2Fclient.contoso.com%2Foauth%2Fclient-metadata.json
    &response_type=code
    &redirect_uri=https%3A%2F%2Fclient.contoso.com%2Foauth%2Fcallback
    &scope=offline_access%20https%3A%2F%2Fmcp.contoso.com%2Fmcp%2Fmcp.access
    &resource=https%3A%2F%2Fmcp.contoso.com%2Fmcp
    &code_challenge={PKCE_challenge}
    &code_challenge_method=S256
    &state={opaque_value}
```

Replace:

- `{tenant}` を組織のテナント識別子または確認済みドメインに置き換えます。
- S256 チャレンジがコード検証機能から生成された `{PKCE_challenge}`。
- `{opaque_value}` 承認応答が返されたときにクライアントが検証する値を指定します。
- MCP サーバーによって公開されているリソース値とスコープ値。

Microsoft Entra ID はメタデータ ドキュメントを取得して検証します。 要求された `redirect_uri` は、 `redirect_uris`のいずれかの値と完全に一致する必要があります。

テナント ポリシーと、管理者がクライアントを事前に追加したかどうかによっては、ユーザーは以下を実行できる可能性があります。

- 管理者がテナント内のすべてのユーザーに必要なスコープを既に付与しているため、新しいプロンプトを表示せずに続行します。
- テナントの同意ポリシーで許可されている特定の委任されたアクセス許可に同意します。
- 管理者の承認が必要であることを通知される。
- クライアントを追加できないようにする。

### 承認コードを引き換える

Microsoft Entra ID から認可コードが返されたら、`state` 値を検証し、バージョン付きの検出ドキュメントによって返された `token_endpoint` で認可コードを引き換えます。

```http
POST https://login.microsoftonline.com/{tenant}/oauth21/2026-08/token
Content-Type: application/x-www-form-urlencoded

client_id=https%3A%2F%2Fclient.contoso.com%2Foauth%2Fclient-metadata.json&
grant_type=authorization_code&
code={authorization_code}&
redirect_uri=https%3A%2F%2Fclient.contoso.com%2Foauth%2Fcallback&
code_verifier={PKCE_code_verifier}&
scope=https%3A%2F%2Fmcp.contoso.com%2Fmcp%2Fmcp.access&
resource=https%3A%2F%2Fmcp.contoso.com%2Fmcp
```

### 一般的なエラーのトラブルシューティング

| Failure | 確認すべきこと |
| --- | --- |
| メタデータ ドキュメントを取得できません | URL が HTTPS 経由でパブリックに到達可能であり、成功した応答を直接返し、リダイレクトしないことを確認します。 |
| クライアント ID が拒否されました | リクエストされた `client_id`、取得 URL、およびドキュメントの `client_id` が一致していることを確認します。 |
| リダイレクト URI は拒否されます | 要求されたリダイレクト URI を、スキーム、ホスト、パス、ポート、大文字と小文字、末尾のスラッシュなど、ドキュメントと比較します。 |
| ホスト ルートまたは末尾のスラッシュ リソース URL でトークンの取得が失敗する | MCP エンドポイントを、末尾のスラッシュなしで `/mcp` などのパスでホストします。 アプリケーション ID URI、メタデータ `resource`、OAuth `resource` パラメーターには、その正確な URL を使用します。 |
| ユーザーがクライアントを承認できない | 割り当てられた同意ポリシー、リスクベースのステップアップ同意、および要求されたアクセス許可に管理者の同意が必要かどうかを確認します。 厳密な体制では、管理者はすべてのユーザーにスコープを付与します。 この緩和されたポスチャのもと、管理記事に記載されている CIMD ポリシーおよびリスク ベースの段階的強化構成に従ってください。 |
| CIMD が検出されないか、または URL クライアント ID が認証サーバーによって拒否される | バージョン管理された `/oauth21/2026-08` の検出ドキュメントと、そこに記載されているエンドポイントを使用します。 `client_id_metadata_document_supported` が `true` であることを確認します。 |
| MCP サーバーは、トークンの取得後に HTTP 401 を返します | サーバー側の署名、有効期間、テナント、発行者、audience の検証を確認します。 バージョン管理された探索識別子をトークンのテナント固有の `/v2.0` 発行者と同じにしないでください。 |
| トークンの対象が間違っている | MCP サーバーの正規 URL を `resource` として送信し、そのリソースによって公開されるスコープを要求します。 |
| URL を持つクライアントが既に存在する | 既存のテナントローカル ID を再利用します。 1 つのテナントに存在できる正規 URL の CIMD ベースの ID は 1 つだけです。 |
| URL 変更後にクライアントが動作を停止しました | 元の URL を復元するか、新しい URL を新しい ID としてオンボードし、再度同意を取得します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/configure-inheritable-permissions-blueprints"} -->
## エージェント ID ブループリントの継承可能なアクセス許可を構成する

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/configure-inheritable-permissions-blueprints
- Summary: Microsoft Graphベータ API を使用して、エージェント ID ブループリントの委任されたアクセス許可スコープの継承を構成する方法について説明します。

エージェント ID ブループリントで継承可能なアクセス許可を構成して、エージェント ID によって継承できる委任されたスコープを指定します。 スコープは、リソース アプリが継承可能として構成され、スコープがブループリント プリンシパルに付与されている場合にのみ継承の対象となります。

継承可能なアクセス許可と必要なリソース アクセスと直接アクセス許可の付与との関係の概念の背景については、「 [継承可能なアクセス許可と必要なリソース アクセス](https://learn.microsoft.com/ja-jp/entra/agent-id/concept-inheritable-permissions)」を参照してください。

### 前提条件

- 既存のエージェント ID ブループリント。
- Microsoft Graph要求の場合、エントリを追加する`AgentIdentityBlueprint.Create`アクセス許可と、エントリを更新または削除するための`AgentIdentityBlueprint.ReadWrite.All`。
- 所有者以外のユーザーによる委任要求については、エージェント ID 管理者ロールを使用します。 ブループリント所有者は、自分のブループリントを管理できます。

### 継承可能なアクセス許可のしくみ

パブリック Microsoft Graph ベータ `inheritablePermission` リソースは、`inheritableScopes`を通じて委任されたスコープの継承を文書化します。 より広範なエージェント ID アクセス許可モデルでは、アプリケーション ロールの継承も記述されていますが、パブリック Graph 参照では、アプリケーション ロールのプロパティまたはペイロードは定義されません。 アプリケーション ロールの継承に依存する前に、サポートされているGraph API コントラクトを確認します。

継承条件と宣言と許可の区別については、「[継承可能なアクセス許可と必要なリソース アクセス](https://learn.microsoft.com/ja-jp/entra/agent-id/concept-inheritable-permissions)と[Microsoft Graph `inheritablePermission` リソース](https://learn.microsoft.com/ja-jp/graph/api/resources/inheritablepermission?view=graph-rest-beta&preserve-view=true)」を参照してください。

### 継承パターン

Graph ベータ API では、委任されたアクセス許可スコープに対して次のパターンがサポートされています。

| パターン | グラフの種類 | 説明 |
| --- | --- | --- |
| 許可されているすべてのスコープ | `allAllowedScopes` | リソース アプリによって発行されたすべての委任されたスコープを継承の対象にします。 |
| 列挙されたスコープ | `enumeratedScopes` | 一覧表示されている委任されたスコープのみを継承の対象にします。 |
| スコープなし | `noScopes` | リソース アプリの委任されたスコープの継承を無効にします。 |

### 継承可能なアクセス許可の制限事項

パブリック Microsoft Graph参照では、ブループリントのリソース アプリまたは`inheritablePermissions` エントリの最大数は指定されていません。 Microsoftが公開または確認しない限り、数値制限に依存しないでください。

また、パブリック Graph リファレンスでは、継承のためにアプリケーション ロールがどのように構成されているかも説明されていません。 この記事の API の例は、委任されたスコープに限定されています。

各ブループリントで構成されたスコープと、そのブループリントのプリンシパルに対する権限付与を定期的に確認してください。 不要になったアクセス許可を削除します。

### スコープの継承を構成する (Microsoft Graph を使用)

これらの例では、Microsoft Graphベータ API を使用します。 ベータ API は変更される可能性があり、運用アプリケーションではサポートされていません。 詳細については、Microsoft Graphの[作成](https://learn.microsoft.com/ja-jp/graph/api/agentidentityblueprint-post-inheritablepermissions?view=graph-rest-beta&preserve-view=true)、[更新](https://learn.microsoft.com/ja-jp/graph/api/inheritablepermission-update?view=graph-rest-beta&preserve-view=true)、[および削除](https://learn.microsoft.com/ja-jp/graph/api/agentidentityblueprint-delete-inheritablepermissions?view=graph-rest-beta&preserve-view=true)の操作を参照してください。

`inheritablePermissions` アプリケーション リソースの `agentIdentityBlueprint` ナビゲーション プロパティを使用します。 各エントリは、1 つのリソース アプリのスコープの継承を指定します。 `resourceAppId`を指定するときは、リソース アプリのアプリケーション ID を GUID 形式で使用します。

#### Microsoft Graphのすべての委任されたスコープを追加する

```http
POST https://graph.microsoft.com/beta/applications/bc057821-f236-49d6-9f2c-1ebf43e9437a/microsoft.graph.agentIdentityBlueprint/inheritablePermissions
Content-Type: application/json

{
  "resourceAppId": "00000003-0000-0000-c000-000000000000",
  "inheritableScopes": {
    "@odata.type": "microsoft.graph.allAllowedScopes"
  }
}
```

要求は `201 Created`を返します。 応答には、構成されたリソース アプリと継承パターンが含まれます。

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "resourceAppId": "00000003-0000-0000-c000-000000000000",
  "inheritableScopes": {
    "@odata.type": "microsoft.graph.allAllowedScopes",
    "kind": "allAllowed"
  }
}
```

#### リソース アプリの列挙スコープを追加する

選択した委任されたスコープのみを許可するには、 `enumeratedScopes` パターンを使用します。

```http
POST https://graph.microsoft.com/beta/applications/bc057821-f236-49d6-9f2c-1ebf43e9437a/microsoft.graph.agentIdentityBlueprint/inheritablePermissions
Content-Type: application/json

{
  "resourceAppId": "00000003-0000-0000-c000-000000000000",
  "inheritableScopes": {
    "@odata.type": "microsoft.graph.enumeratedScopes",
    "scopes": [
      "User.Read",
      "Mail.Read"
    ]
  }
}
```

#### 複数のリソース アプリのスコープを追加する

アプリケーション ID を `resourceAppId`として使用して、リソース アプリごとに個別のエントリを作成します。 たとえば、別の要求では、ID を SharePoint Online リソースのアプリ ID に変更します:

```http
POST https://graph.microsoft.com/beta/applications/bc057821-f236-49d6-9f2c-1ebf43e9437a/microsoft.graph.agentIdentityBlueprint/inheritablePermissions
Content-Type: application/json

{
  "resourceAppId": "00000003-0000-0ff1-ce00-000000000000",
  "inheritableScopes": {
    "@odata.type": "microsoft.graph.allAllowedScopes"
  }
}
```

#### スコープの継承を無効にする

`PATCH`を使用して既存のエントリを更新します。 次の例では、Microsoft Graphの委任されたスコープの継承を無効にします。

```http
PATCH https://graph.microsoft.com/beta/applications/bc057821-f236-49d6-9f2c-1ebf43e9437a/microsoft.graph.agentIdentityBlueprint/inheritablePermissions/00000003-0000-0000-c000-000000000000
Content-Type: application/json

{
  "inheritableScopes": {
    "@odata.type": "microsoft.graph.noScopes"
  }
}
```

更新操作は、成功すると `204 No Content` を返します。 エントリを削除するには、 `DELETE`を使用します。

```http
DELETE https://graph.microsoft.com/beta/applications/bc057821-f236-49d6-9f2c-1ebf43e9437a/microsoft.graph.agentIdentityBlueprint/inheritablePermissions/00000003-0000-0000-c000-000000000000
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/control-user-access-agents"} -->
## アプリ ロールを使用してエージェントへのアクセスを制御する

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/control-user-access-agents
- Summary: アプリ ロールを使用して、どのユーザー、グループ、アプリケーションがエージェントにアクセスできるかを制御します。

アプリのロールによって、エージェントにアクセスできるユーザーと、実行できる操作が定義されます。 これを使用して、承認されたユーザー、グループ、またはクライアント アプリケーションにエージェント操作を制限します。

この記事では、受信アクセス ロールを定義し、呼び出し元に割り当てて、エージェント API で適用します。 ロールを定義する場所は、エージェントが単一インスタンスのブループリントとフリートのどちらを使用するかによって異なります。

### 前提条件

- ブループリントとそのエージェント API サービス プリンシパル。
- ロール構成用の承認されたMicrosoft Graph管理クライアント。 委任された単一インスタンス管理の場合、サインインしているユーザーはエージェント ID を所有しているか、 **エージェント ID 管理者** ロールを持っている必要があります。 該当する API アクセス許可については、 [servicePrincipal の更新](https://learn.microsoft.com/ja-jp/graph/api/serviceprincipal-update?view=graph-rest-beta&preserve-view=true) に関する記事を参照してください。
- ユーザーとグループのアプリ ロールの割り当てを管理するには、**アプリケーション管理者**または**クラウド アプリケーション管理者**である必要があります。
- `AppRoleAssignment.ReadWrite.All` およびプログラムによる割り当てに対して適切な読み取りアクセス許可。

単一インスタンス クラウド体験の場合、API のサービス プリンシパルは、ブループリント プリンシパルではなく **エージェント ID** です。 この記事の要求で `<agent-api-service-principal-object-id>` として、そのオブジェクト ID を使用します。 単一インスタンスのブループリントにはブループリント プリンシパルがありません。 高度なフリート ジャーニーでは、代わりにフリートの **ブループリント プリンシパル** を使用してください。その割り当てはフリート全体に適用されます。

### アプリ ロールを定義する

インスタンス モードの定義の場所を選択します。

| インスタンス モード | 次の受信ロールを定義する | 次に対してロールを割り当てる |
| --- | --- | --- |
| 単一インスタンス | ブループリント アプリケーションとエージェント ID サービス プリンシパル。同じロール GUID と値を使用します。 | エージェント ID サービス プリンシパル。 |
| Fleet | ブループリント アプリケーション。 | フリート API を表すブループリント プリンシパル。 |

すべてのユーザーが同じアクセス レベルを持っている場合は、1 つのロールを使用します。 たとえば、標準タスクには `Agent.User` を使用し、管理タスクを公開する場合にのみ `Agent.Admin` を追加します。 認可ポリシーで確認されるため、ロールの値は安定した状態に保ちます。

#### ブループリントでロールを宣言する

ブループリント アプリケーションの `appRoles` コレクションで `Agent.User` を定義します。 単一インスタンス エージェントの場合は、次のセクションも完了して、その Agent ID で同じロールを利用可能にします。

最初にブループリントの既存の `appRoles` を確認します。 次の要求は、既存のロールのないブループリント用です。 既存のコレクションの場合は、保持する既存のロール定義を含めてください。`appRoles` を更新すると、コレクション全体が置き換えられます。 リクエストから読み取り専用の `origin` フィールドを省略してください。

`<agent-user-role-id>`を新しい GUID に置き換え、割り当て手順用に保存します。

```http
PATCH https://graph.microsoft.com/beta/applications/<blueprint-object-id>
Content-Type: application/json
Authorization: Bearer <management-access-token>

{
  "@odata.type": "#microsoft.graph.agentIdentityBlueprint",
  "appRoles": [
    {
      "id": "<agent-user-role-id>",
      "allowedMemberTypes": ["User"],
      "description": "Use standard agent features",
      "displayName": "Agent user",
      "isEnabled": true,
      "value": "Agent.User"
    }
  ]
}
```

#### 単一インスタンス ユーザー アクセス

単一インスタンスのエージェントの場合は、同じユーザー ロールをエージェント ID の `appRoles` コレクションに直接公開します。 2番目のロール GUID ではなく、ブループリント宣言と同じ **GUID と値** を使用します。 ブループリント専用の宣言では、エージェント ID に対する割り当でロールは利用できません。 サービス プリンシパルのみの定義では、この手順で使用するブループリント構成は完了しません。

エージェント ID の既存のロールを最初に読み取り、その定義を更新時に保持します。 既存のロールがないエージェント ID の場合は、次を送信します。

```http
PATCH https://graph.microsoft.com/beta/servicePrincipals/<agent-api-service-principal-object-id>
Content-Type: application/json
Authorization: Bearer <management-access-token>

{
  "appRoles": [
    {
      "id": "<agent-user-role-id>",
      "allowedMemberTypes": ["User"],
      "description": "Use standard agent features",
      "displayName": "Agent user",
      "isEnabled": true,
      "value": "Agent.User"
    }
  ]
}
```

これは、アクセス許可の継承やダウンストリーム API の付与ではなく、2 つの個別のオブジェクトに対するロール構成です。 単一インスタンス エージェントのブループリント プリンシパルを作成しないでください。

サービス プリンシパル定義は、ユーザーとグループに対して `User` をサポートします。 この要求に `Application` を追加しないでください。クライアント アプリケーションに割り当て可能なロールは、アプリケーション オブジェクトで定義する必要があります。 この単一インスタンス手順では、アプリケーション専用の呼び出し元ではなく、受信ユーザー アクセスについて説明します。 [appRole リソースリファレンスを参照してください](https://learn.microsoft.com/ja-jp/graph/api/resources/approle)。

#### フリート アクセス

フリートの場合は、単一インスタンスのサービス プリンシパル更新なしでブループリント宣言を使用します。 ユーザーまたはグループの場合は `Application` に、クライアント アプリケーションの場合は `User` に `allowedMemberTypes` を含めます。 アプリケーションレベルの手順については、「[アプリケーションにアプリ ロールを追加する](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps)」を参照してください。 受信割り当てのリソースとして、子エージェント ID ではなくブループリント プリンシパルを使用します。

### リソース プリンシパルのロールを確認する

ロールを要求または割り当てる前に、 `GET https://graph.microsoft.com/beta/applications/<blueprint-object-id>?$select=appRoles` を使用してブループリントを読み戻し、 `GET https://graph.microsoft.com/v1.0/servicePrincipals/<agent-api-service-principal-object-id>?$select=appRoles`を使用してエージェント API プリンシパルを読み戻します。 エージェントのランタイム トークンではなく、承認された管理クライアントを使用します。

プリンシパルの `appRoles` にロールの正確な `id` と `value` が含まれていること、`isEnabled` が `true` であること、および `allowedMemberTypes` に目的のアサインされた人のタイプが含まれていることを確認します。

割り当てが `Permission being assigned was not found on application`返される場合は、リソース プリンシパルのロール定義と、割り当ての `resourceId` と `appRoleId`を確認します。 単一インスタンス エージェントの場合は、ブループリントに対してのみロールを定義した場合、上記の直接定義を完了します。 ブループリント プリンシパルを作成したり、別のリソースを置き換えたり、API のロール チェックを削除したりしないでください。 目的のプリンシパルがロールを公開している場合にのみ続行します。

### アプリ ロールの割り当てを要求する

エージェント API サービス プリンシパルに `appRoleAssignmentRequired` を設定します。 プロパティが `true` の場合、Microsoft Entra ID は、割り当てられたユーザーとアプリケーションにのみエージェント API のアクセス トークンを発行します。

```http
PATCH https://graph.microsoft.com/v1.0/servicePrincipals/<agent-api-service-principal-object-id>
Content-Type: application/json
Authorization: Bearer <access-token>

{
  "appRoleAssignmentRequired": true
}
```

詳細については、[Microsoft Graph更新 API リファレンスを参照してください](https://learn.microsoft.com/ja-jp/graph/api/serviceprincipal-update)。

### アプリ ロールを割り当てる

エージェント API サービス プリンシパルに対してユーザーにアプリ ロールを割り当てます。

```http
POST https://graph.microsoft.com/v1.0/users/<user-object-id>/appRoleAssignments
Content-Type: application/json
Authorization: Bearer <access-token>

{
  "principalId": "<user-object-id>",
  "resourceId": "<agent-api-service-principal-object-id>",
  "appRoleId": "<app-role-id>"
}
```

`Agent.User` を `<app-role-id>` として定義したときに保存された GUID を使用します。 グループの場合は、グループのアプリ ロールの割り当てを使用して割り当てを作成します。 `Application`を許可するフリート ロールの場合は、そのクライアントのサービス プリンシパルを使用してクライアント アプリケーションの割り当てを作成します。 いずれの場合も、エージェント API サービス プリンシパルのオブジェクト ID を `resourceId` として使用します。

### エージェント API でアプリ ロールを適用する

割り当てられたユーザーまたはアプリケーションがエージェント API のアクセス トークンを取得すると、Microsoft Entra IDは、割り当てられたアプリ ロールの値をトークンの`roles`要求に含めます。 エージェント API は、要求された操作を許可する前に、そのクレームを確認します。

[認証とトークンの検証を構成](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-authenticate-users)した後、アプリ ロールを必要とする承認ポリシーを追加します。

`Program.cs`で、`builder.Services.AddAuthorization`の前にポリシー登録を`builder.Build()`にマージします。 認証ミドルウェアと承認ミドルウェアの後、`app.Run()` の前にエンドポイントのマッピングを配置します。このフラグメントの 2 つの部分は、完全なアプリケーションでは隣接していません。

```csharp
builder.Services.AddAuthorization(options =>
{
    options.AddPolicy(
        "AgentUser",
        policy => policy.RequireRole("Agent.User"));
});

app.MapPost("/tasks", () => Results.Accepted())
    .RequireAuthorization("AgentUser");
```

`AddAuthorization`は、ASP.NET Core認可サービスを登録します。 `RequireRole` は、認証済みの ID が `Agent.User` ロールに属しているかどうかを確認します。 Microsoft.Identity.Web は、アクセス トークンの `roles` クレーム内の Microsoft Entra アプリ ロールを認識します。

認証に関する記事に示されているように、ミドルウェア パイプライン内で `UseAuthorization` の前に `UseAuthentication` を呼び出します。 割り当てを変更した後、新しいアクセス トークンを要求します。 トラブルシューティングを行うときは、エージェント API サービス プリンシパルとトークンの `roles` クレームに対する割り当てを確認します。

エージェント API 用の新しいトークンと、割り当て済みの `Agent.User` ロールを使用すると、サンプル `POST /tasks` は `202 Accepted` を返します。 トークンがない場合は、`401` が返されることを想定してください。なお、それ以外は有効でもそのロールを持たないトークンは、テナントによって発行された場合、`403` で拒否されます。 割り当てが必要な場合、Microsoft Entra IDは、要求が API に到達する前にサインインまたはトークンの発行を拒否することがあります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/create-blueprint"} -->
## エージェント ID ブループリントを作成する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint
- Summary: Microsoft Graph API と PowerShell を使用して、1 つ以上のエージェント ID のエージェント ID ブループリントを作成する方法について説明します。

フリートのランタイムがエージェント ID を作成し、それらのトークンを要求するために使用する登録情報を設定します。 ユーザーやクライアント アプリケーションがフリートを呼び出す場合は、所有者とスポンサーを割り当て、実行時の資格情報を構成し、インバウンド スコープを公開する必要があります。

この手順は、個別に管理されるエージェントをホストするプラットフォームを対象としています。 クラウド エージェントまたはエンドユーザー デバイスにインストールされたエージェントの場合は、代わりに[エージェントの ID を作成する](https://learn.microsoft.com/ja-jp/entra/agent-id/create-single-instance-agent)を使用してください。

次のいずれかの方法を使用して、フリートのブループリントを作成します。

- **Microsoft Entra 管理センター** — ブループリントとそのプリンシパルを作成するクイック セットアップには、ウィザードを使用します。
- **Microsoft Graph APIまたは PowerShell** - 資格情報、識別子 URI、スコープ、ブループリント プリンシパルなど、ブループリントをプログラムで作成して完全に構成します。

### 前提条件

エージェント ID ブループリントを作成するには、次のものが必要です。

- [特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)ロールは、Microsoft Graphアプリケーションのアクセス許可を付与するために必要な最小限の特権ロールです。
- [クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)または[アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator)は、Microsoft Graph の委任されたアクセス許可を付与するために必要です。
- 組織全体で**エージェント ブループリントを作成できるユーザー**設定が**はい**に設定されている場合、テナント内のすべてのユーザーがエージェント ID ブループリントとそのエージェント ID ブループリント プリンシパルを作成できます。 それ以外の場合、 [エージェント ID 開発者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-developer) ロールと [エージェント ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-administrator) ロールの両方で、エージェント ID ブループリントとエージェント ID ブループリント プリンシパルを作成できます。
- フェデレーション ID 資格情報、クライアント シークレット、または証明書を構成するには、エージェント ID ブループリントの所有者であるか、 [エージェント ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-administrator) ロールを持っている必要があります。 所有者は、資格情報を管理するために管理者ロールを必要としません。
- PowerShell を使用する場合は、バージョン 7 が必要です。

注

エージェント ID ブループリントまたはエージェント ID ブループリント プリンシパルの所有者は、Microsoft Entra エージェント IDロールなしで、そのブループリントのエージェント ID を作成できます。 マネージド フリート作成エクスペリエンスでは、ブループリントとそれに関連付けられているプリンシパルの所有者として作成者を割り当てます。 プログラムを使用して作成するには、手順の所有者の割り当てに明示的に従います。 単一インスタンスのブループリントにはブループリント プリンシパルがありません。

### 環境を準備する

ブループリントを作成する前に、Microsoft Graph を呼び出すクライアントを承認します。

オブジェクトを作成するオペレーターと、管理クライアントの権限を承認する管理者を特定します。 ランタイム API アクセスは別の許可です。ブループリントのセットアップを完了しても、エージェントがMicrosoft Graphまたはダウンストリーム API を呼び出す権限は与えられません。

#### クライアントがエージェント ID ブループリントを作成することを承認する

この記事では、Microsoft Graph PowerShell または別のクライアントを使用して、エージェント ID ブループリントを作成します。 エージェント ID ブループリントを作成して構成し、エージェント ID ブループリント プリンシパルを作成するには、このクライアントを承認する必要があります。 クライアントには、次のMicrosoft Graphアクセス許可が必要です。

- [AgentIdentityBlueprint.Create](https://learn.microsoft.com/ja-jp/graph/api/agentidentityblueprint-post?view=graph-rest-v1.0&preserve-view=true) の委任されたアクセス許可
- [AgentIdentityBlueprint.AddRemoveCreds.All](https://learn.microsoft.com/ja-jp/graph/api/agentidentityblueprint-addpassword?view=graph-rest-v1.0&preserve-view=true) 委任されたアクセス許可
- [AgentIdentityBlueprint.UpdateAuthProperties.All](https://learn.microsoft.com/ja-jp/graph/api/agentidentityblueprint-update?view=graph-rest-v1.0&preserve-view=true&tabs=http)(委任されたアクセス許可)
- [AgentIdentityBlueprintPrincipal.Create](https://learn.microsoft.com/ja-jp/graph/api/agentidentityblueprintprincipal-post?view=graph-rest-v1.0&preserve-view=true) の委任されたアクセス許可

このガイドの手順では、委任されたすべてのアクセス許可を使用しますが、必要なシナリオではアプリケーションのアクセス許可を使用できます。

エージェントのランタイム クライアント ID ではなく、テナントに登録されている別のパブリック管理アプリを使用します。 [管理クライアントを設定](https://learn.microsoft.com/ja-jp/entra/agent-id/create-single-instance-agent#set-up-the-management-client)に従いますが、この手順では上記の 4 つの委任されたアクセス許可および`User.Read`を要求します。 リンクされたセクションでは、パブリック クライアント リダイレクト URI、管理者の同意、およびブラウザーサインイン フォールバックWindowsについて説明します。シングルインスタンス プレビューの有効化要件は、このフリート手順には適用されません。

`Get-MgUser`、`Microsoft.Graph.Authentication`、および`Microsoft.Graph.Users`を使用するには、`Connect-MgGraph`と`Invoke-MgGraphRequest`をインストールします。 後のセクションでアプリケーション コマンドレットを使用する前に、 `Microsoft.Graph.Applications` をインストールします。

Microsoft Graph PowerShell に必要なすべてのスコープに接続するには、次のコマンドを実行します。

```powershell
Connect-MgGraph -ClientId "<management-app-client-id>" -Scopes "AgentIdentityBlueprint.Create", "AgentIdentityBlueprint.AddRemoveCreds.All", "AgentIdentityBlueprint.UpdateAuthProperties.All", "AgentIdentityBlueprintPrincipal.Create", "User.Read" -TenantId "<your-tenant-id>" -ContextScope Process
```

続行する前に、 `Get-MgContext` を確認してください。 そのアカウント、テナント、クライアント ID、およびスコープは、この管理設定と一致する必要があります。 コンテキストが空であるか、スコープがない場合は、オブジェクトの作成を再試行するのではなく、サインインまたは同意に関する問題を解決してください。 後で接続する場合は、同じ `-ClientId` とテナントを保持します。

[識別子ワークシート](https://learn.microsoft.com/ja-jp/entra/agent-id/key-concepts#record-the-identifiers-for-your-scenario)を使用して、オブジェクト ID をクライアント ID から分離します。

### エージェント ID ブループリントを作成する

エージェント ID ブループリントには、エージェントの責任を負うユーザーまたは [サポートされているグループ](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-owners-sponsors-managers#sponsors) であるスポンサーが必要です。 所有者が推奨されます。これは、エージェント ID ブループリントに変更を加えることができるユーザーまたはサービス プリンシパルです。 詳細については、「Microsoft Entra エージェント ID の管理関係」を参照してください。

#### Microsoft Entra 管理センターを使用する

エージェント ID ブループリントは、Microsoft Entra 管理センターで直接作成できます。 管理センター ウィザードでは、エージェント ID ブループリントとそのブループリント プリンシパルの両方が自動的に作成されます。

注

管理センター ウィザードによってブループリント名が設定され、所有者とスポンサーが割り当てられます。 資格情報、識別子 URI、スコープ、またはアクセス許可を構成するには、Microsoft Graph APIまたは PowerShell を使用するか、管理センターのブループリントの詳細ページを使用して作成後に構成します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**エージェント**&gt;**エージェント設計図**に移動してください。
3. **新しいエージェント ブループリント (プレビュー)**を選択します。
4. [ **基本** ] タブの [ **エージェント ブループリント名** ] フィールドに名前を入力し、[ **次へ**] を選択します。

    [Image: [基本] タブと [エージェント ブループリント名] フィールドが表示されているエージェント ブループリントの作成ウィザードのスクリーンショット。]
5. [ **所有者とスポンサー** ] タブで、必要に応じてブループリントの所有者とスポンサーを変更または追加します。

    - [ **所有者** ] フィールドの横にある鉛筆アイコンを選択して、ブループリントを管理できるユーザーを変更または追加します。
    - **ブループリントをスポンサー**できるユーザーを変更または追加するには、[スポンサー] フィールドの横にある鉛筆アイコンを選択します。

    注

    スポンサーには、ユーザー、動的メンバーシップ グループ、またはMicrosoft 365 グループを指定できます。 セキュリティ グループとロール割り当て可能なグループは、スポンサーとしてサポートされていません。
6. **次へ**を選択します。
7. 設定を確認し、[ **作成**] を選択します。
8. [ **完了]** を選択してウィザードを終了するか **、エージェント ブループリントに移動してブループリント** の詳細ページを表示するか、その他の設定を構成します。

エージェント ID ブループリントの管理の詳細については、「 [エージェント ID ブループリントの管理」を](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-blueprint)参照してください。

#### プログラムで作成する

コードを使用してエージェント ID ブループリントを作成するには、Microsoft Graph APIまたは PowerShell を使用します。

次の Microsoft Graph v1.0 リクエストでは、フリート チュートリアルで必要な既定のマルチインスタンス設定を使用しています。 その既定値のままにしてください。[インスタンス モード](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint#instance-modes-preview)は作成後に変更できません。

## [Microsoft Graph API](#tab/microsoft-graph-api)
この手順では、エージェント ID ブループリントを作成し、所有者とスポンサーを割り当て、次の詳細が必要です。

- `AgentIdentityBlueprint.Create` アクセス許可。
- OData-Version ヘッダーは 4.0 に設定する必要があります。
- 要求本文の例の所有者フィールドとスポンサー フィールドのユーザー ID。 スポンサーは必須ですが、所有者は省略可能です。

```http
POST https://graph.microsoft.com/v1.0/applications/
OData-Version: 4.0
Content-Type: application/json
Authorization: Bearer <token>

{
  "@odata.type": "Microsoft.Graph.AgentIdentityBlueprint",
  "displayName": "My Agent Identity Blueprint",
  "sponsors@odata.bind": [
    "https://graph.microsoft.com/v1.0/users/<id>"
  ],
  "owners@odata.bind": [
    "https://graph.microsoft.com/v1.0/users/<id>"
  ]
}

```

`201 Created`応答から、`id` (アプリケーション更新のブループリント オブジェクト ID) と`appId` (認証とプリンシパルの作成用のクライアント ID) の両方を記録します。

## [Microsoft Graph PowerShell](#tab/powershell)
この手順では、現在のユーザーを所有者およびスポンサーとして使用してエージェント ID ブループリント アプリケーションを作成し、次の個別のタスクを含めます。

- `AgentIdentityBlueprint.Create`スコープと`User.Read`スコープを使用してテナントに接続します。
- エージェント ID ブループリントのスポンサーおよび所有者として現在のユーザーを追加します。
- エージェント ID ブループリント アプリケーションを作成します。

```powershell
Connect-MgGraph -ClientId "<management-app-client-id>" -Scopes "AgentIdentityBlueprint.Create","User.Read" -TenantId "<your-tenant-id>" -ContextScope Process

$currentUser = Get-MgContext | Select-Object -ExpandProperty Account
$user = Get-MgUser -UserId $currentUser

Write-Host "Current user: $($user.DisplayName) ($($user.Id))"
Write-Host "Sponsor user: $($user.DisplayName) ($($user.Id))"

$body = @{
    "@odata.type" = "Microsoft.Graph.AgentIdentityBlueprint"
    "displayName" = "My Agent Identity Blueprint"
    "sponsors@odata.bind" = @("https://graph.microsoft.com/v1.0/users/$($user.Id)")
    "owners@odata.bind" = @("https://graph.microsoft.com/v1.0/users/$($user.Id)")
} | ConvertTo-Json -Depth 5

$response = Invoke-MgGraphRequest `
    -Method POST `
    -Uri "https://graph.microsoft.com/v1.0/applications/microsoft.graph.agentIdentityBlueprint" `
    -Headers @{ "OData-Version" = "4.0" } `
    -Body $body `
    -ContentType "application/json"

$response

```

出力からの `id` と `appId` の両方を記録します。 ブループリント オブジェクト `id` は `/applications/{id}` を指定します。`appId` は OAuth クライアントを識別し、そのブループリント プリンシパルを作成するために使用されます。

---

### エージェント ID ブループリントの資格情報を構成する

機密クライアントのブループリントの場合は、アクセス トークンを要求するために[クライアント資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)を追加します。 運用環境へのデプロイメントでは、フェデレーテッド ID 資格情報 (FIC) として[マネージド アイデンティティ](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) を使用することをお勧めします。 マネージド ID を使用すると、資格情報を管理することなく、Microsoft Entraトークンを取得できます。 詳細については、「[Azure リソースの管理 ID](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)」を参照してください。

エンドユーザー端末にエージェントがインストールされている状態で、ブループリント資格情報を配布しないでください。 そのシナリオでは、[「Microsoft Entra IDを使用してローカル エージェントを認証する」](https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-local-agent)のパブリック クライアント セットアップに従います。

`keyCredentials`や`passwordCredentials`など、他の種類のアプリ資格情報はサポートされていますが、運用環境ではお勧めしません。 これらは、ローカルでの開発とテスト、またはマネージド ID が機能しない場合に便利ですが、これらのオプションはセキュリティのベスト プラクティスと一致しません。 詳細については、「 [アプリケーションプロパティのセキュリティのベスト プラクティス」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/security-best-practices-for-app-registration#credentials-including-certificates-and-secrets)参照してください。

マネージド ID を使用するには、仮想マシンやAzure App ServiceなどのAzure サービスでコードを実行する必要があることに注意してください。 ローカルでの開発とテストには、 クライアント シークレットまたは証明書を使用します。

## [Microsoft Graph API](#tab/microsoft-graph-api)
この要求を送信するには:

- `AgentIdentityBlueprint.AddRemoveCreds.All` アクセス許可が必要です。
- `<agent-blueprint-id>` というプレースホルダーを、ブループリント アプリケーションのオブジェクト `id` に置き換えてください。アプリケーション (クライアント) `appId` ではありません。
- `<managed-identity-principal-id>` プレースホルダーをマネージド ID の ID に置き換えます。

次の要求を使用して、資格情報としてマネージド ID を追加します。

```http
POST https://graph.microsoft.com/v1.0/applications/<agent-blueprint-id>/federatedIdentityCredentials
OData-Version: 4.0
Content-Type: application/json
Authorization: Bearer <token>

{
    "name": "my-managed-identity",
    "issuer": "https://login.microsoftonline.com/<your-tenant-id>/v2.0",
    "subject": "<managed-identity-principal-id>",
    "audiences": [
        "api://AzureADTokenExchange"
    ]
}
```

## [Microsoft Graph PowerShell](#tab/powershell)
この手順には、次の個別のタスクが含まれています。

- `AgentIdentityBlueprint.AddRemoveCreds.All` スコープを使用してテナントに接続します。
- ブループリント アプリケーションに、マネージド ID を資格情報として追加します。 この手順では、ブループリント プリンシパルは必要ありません。また、cloud-agent チュートリアルで作成されたブループリントにも適用されます。

`$applicationId` を、ブループリント アプリケーションのオブジェクト `id` に設定してください (アプリケーション (クライアント) `appId` ではありません)。

```powershell
Install-Module Microsoft.Graph.Applications -Scope CurrentUser -Force

Connect-MgGraph -ClientId "<management-app-client-id>" -Scopes "AgentIdentityBlueprint.AddRemoveCreds.All" -TenantId "<your-tenant-id>" -ContextScope Process

$applicationId = "<agent-blueprint-id>"

$federatedCredential = @{
  Name             = "my-managed-identity"
  Issuer           = "https://login.microsoftonline.com/<your-tenant-id>/v2.0"
  Subject          = "<managed-identity-principal-id>"
  Audiences         = @("api://AzureADTokenExchange")
}

New-MgApplicationFederatedIdentityCredential `
  -ApplicationId $applicationId `
  -BodyParameter $federatedCredential
```

---

#### その他のアプリ資格情報

マネージド ID が機能しないシナリオや、テスト用にブループリントをローカルで作成する場合は、次の手順を使用して資格情報を追加します。

## [Microsoft Graph API](#tab/microsoft-graph-api)
この要求を送信するには、まず、委任されたアクセス許可 `AgentIdentityBlueprint.AddRemoveCreds.All`を持つアクセス トークンを取得します。 `<future-expiration-in-UTC>`を、テナントの資格情報の有効期間ポリシーに準拠する ISO 8601 形式の将来の UTC 時刻に置き換えます。

```http
POST https://graph.microsoft.com/v1.0/applications/<agent-blueprint-id>/addPassword
Content-Type: application/json
Authorization: Bearer <token>

{
  "passwordCredential": {
    "displayName": "My Secret",
    "endDateTime": "<future-expiration-in-UTC>"
  }
}
```

## [Microsoft Graph PowerShell](#tab/powershell)
```powershell
Connect-MgGraph -ClientId "<management-app-client-id>" -Scopes "AgentIdentityBlueprint.AddRemoveCreds.All" -TenantId "<your-tenant-id>" -ContextScope Process

$applicationId = "<agent-blueprint-application-id>"

# Define the secret properties
$displayName = "My Secret"
$endDate = (Get-Date).AddYears(1).ToString("o")  # 1 year from now, in ISO 8601 format

# Construct the password credential
$passwordCredential = @{
    displayName = $displayName
    endDateTime = $endDate
}

# Add the password (client secret)
$response = Add-MgApplicationPassword -ApplicationId $applicationId -PasswordCredential $passwordCredential

# Output the generated secret (only returned once!)
Write-Host "Secret Text: $($response.secretText)"
```

---

注

テナントには、クライアント シークレットの最大有効期間を制限する資格情報ライフサイクル ポリシーがある場合があります。 資格情報の有効期間に関するエラーが発生した場合は、組織のポリシーに合わせて `endDateTime` 値を減らします。

必ず、生成された `passwordCredential` 値を安全に格納してください。 最初の作成後は表示できません。 資格情報としてクライアント証明書を使用することもできます。 [証明書資格情報の追加を](https://learn.microsoft.com/ja-jp/graph/api/application-addkey?tabs=http#example-3-add-a-certificate-credential-to-an-application)参照してください。

ブループリントで作成されたエージェントが対話型エージェントをサポートする場合は、エージェントがユーザーの代わりに動作する場合、エージェント フロントエンドがアクセス トークンをエージェント バックエンドに渡すことができるように、ブループリントでスコープを公開する必要があります。 その後、このトークンをエージェント バックエンドが使用して、ユーザーに代わって動作するアクセス トークンを取得できます。

### 識別子 URI とスコープを構成する

クライアントがエージェント API のアクセス トークンを要求できるように、識別子 URI と委任されたスコープを公開します。 `api://` のURI では、ブループリントのオブジェクト ID を使用してアプリケーションを指定し、そのクライアント ID も指定してください。

## [Microsoft Graph API](#tab/microsoft-graph-api)
この要求を送信するには:

- アクセス許可 `AgentIdentityBlueprint.UpdateAuthProperties.All`が必要です。
- `<agent-blueprint-object-id>` を、`/applications/` パスに対応するブループリント アプリケーションのオブジェクト `id` に置き換えます。
- `api://` URI 内の `<agent-blueprint-app-id>` を、ブループリントのアプリケーション (クライアント) `appId` に置き換えます。
- グローバルユニーク識別子 (GUID) が必要です。 PowerShell で、 `[guid]::NewGuid()` を実行するか、オンライン GUID ジェネレーターを使用します。 生成された GUID をコピーし、それを使用して `<generate-a-guid>` プレースホルダーを置き換えます。

次の例では、既存のスコープを持たない新しいブループリントを構成します。 既存のブループリントの場合は、最初に `identifierUris` と `api.oauth2PermissionScopes` を読み取り、更新時に既存のエントリを保持します。 これらのコレクションは、追加されずに置き換えられます。 cloud-agent チュートリアルからここに到着した場合は、その管理クライアントを使用して HTTP 要求を送信してください。その同意済みの `AgentIdentityBlueprint.ReadWrite.All` アクセス許可も更新を許可します。

```http
PATCH https://graph.microsoft.com/v1.0/applications/<agent-blueprint-object-id>
OData-Version: 4.0
Content-Type: application/json
Authorization: Bearer <token>

{
    "identifierUris": ["api://<agent-blueprint-app-id>"],
    "api": {
      "requestedAccessTokenVersion": 2,
      "oauth2PermissionScopes": [
        {
          "adminConsentDescription": "Allow the application to access the agent on behalf of the signed-in user.",
          "adminConsentDisplayName": "Access agent",
          "id": "<generate-a-guid>",
          "isEnabled": true,
          "type": "User",
          "value": "access_agent"
        }
      ]
  }
}
```

呼び出しが成功すると、204 応答が生成されます。

## [Microsoft Graph PowerShell](#tab/powershell)
この手順には、次の個別のタスクが含まれています。

- まだインストールしていない場合は、必要なモジュールをインストールします。
- `AgentIdentityBlueprint.UpdateAuthProperties.All` スコープを使用してテナントに接続します。
- 新しいエージェント ID ブループリントの URI とスコープを構成します。

```powershell
Connect-MgGraph -ClientId "<management-app-client-id>" -Scopes "AgentIdentityBlueprint.UpdateAuthProperties.All" -TenantId "<your-tenant-id>" -ContextScope Process

$blueprintObjectId = "<agent-blueprint-object-id>"
$blueprintAppId = "<agent-blueprint-app-id>"
$IdentifierUri = "api://$blueprintAppId"
$ScopeId = [guid]::NewGuid()

# Construct the OAuth2 permission scope
$scope = @{
    adminConsentDescription = "Allow the application to access the agent on behalf of the signed-in user."
    adminConsentDisplayName = "Access agent"
    id = $ScopeId
    isEnabled = $true
    type = "User"
    value = "access_agent"
}

Update-MgApplication -ApplicationId $blueprintObjectId `
    -IdentifierUris @($IdentifierUri) `
    -Api @{ requestedAccessTokenVersion = 2; oauth2PermissionScopes = @($scope) }
```

---

### エージェント ブループリントの主要部分を作成する

この手順では、エージェント ID ブループリントのプリンシパルを作成します。 詳細については、「 [エージェント ID、サービス プリンシパル、およびアプリケーション」を](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-service-principals)参照してください。

Important

マルチインスタンス ブループリントの場合にのみ、このセクションを完了してください。 単一インスタンスのブループリントでは、エージェント ID のブループリント プリンシパルは作成されません。

## [Microsoft Graph API](#tab/microsoft-graph-api)
`<agent-blueprint-app-id>` プレースホルダーを、前の手順の結果からコピーした`appId`に置き換えます。

```http
POST https://graph.microsoft.com/v1.0/serviceprincipals/microsoft.graph.agentIdentityBlueprintPrincipal
OData-Version: 4.0
Content-Type: application/json
Authorization: Bearer <token>

{
  "appId": "<agent-blueprint-app-id>"
}
```

## [Microsoft Graph PowerShell](#tab/powershell)
エージェント ID ブループリントを作成したら、その `appId`を使用してエージェント ID ブループリント プリンシパルを作成します。

```powershell
Connect-MgGraph -ClientId "<management-app-client-id>" -Scopes "AgentIdentityBlueprintPrincipal.Create" -TenantId "<your-tenant-id>" -ContextScope Process
$body = @{
    appId = "<agent-blueprint-app-id>"
}
Invoke-MgGraphRequest -Method POST `
        -Uri "https://graph.microsoft.com/v1.0/serviceprincipals/microsoft.graph.agentIdentityBlueprintPrincipal" `
        -Headers @{ "OData-Version" = "4.0" } `
        -Body ($body | ConvertTo-Json)
```

---

返されたプリンシパルの `id` をブループリントの `id` と `appId`とは別に保存します。 子 ID を作成する前に、その `appId` がブループリントのクライアント ID と一致することを確認します。 管理センター ウィザードを使用した場合は、このプリンシパルが既に作成されています。別のものを作成しないでください。

これでブループリントとプリンシパルがプロビジョニングされました。 次の手順では、 [エージェント ID を作成します](https://learn.microsoft.com/ja-jp/entra/agent-id/create-delete-agent-identities)。 トークンの取得とターゲット API への承認された呼び出しは、後の検証手順です。管理センターでの可視性だけでは、ランタイム アクセスは証明されません。

### エージェント 365 レジストリにエージェントを登録する

エージェント ID ブループリントを作成したら、[Agent 365 レジストリ](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/agent-registry)に登録して、管理者がMicrosoft 365 管理センターからエージェントを検出、管理、管理できるようにします。 このセクションでは、エージェント 365 レジストリに現在表示されていない可能性がある既存のエージェント ID ブループリントを追加する手順についても説明します。

#### Microsoft 365 エージェント SDKを使用する (推奨)

[Microsoft 365 エージェント SDK](https://learn.microsoft.com/ja-jp/microsoft-365/agents-sdk/) が一般公開され、エージェントをビルドしてプロビジョニングするための推奨される方法です。 SDK はエージェント 365 レジストリでのエージェント ID の作成と登録を処理するため、エージェント ID は個別の登録コードなしで表示されます。 新しいエージェント プロジェクトを開始する場合、または既存のコードを移行できる場合は、SDK を使用して、これらの API 呼び出しを自分で調整しないようにします。

#### エージェント 365 CLI を使用する

[エージェント 365 CLI](https://learn.microsoft.com/ja-jp/microsoft-agent-365/developer/reference/cli/setup) は、エージェントの登録など、セットアップを自動的に処理するもう 1 つのオプションです。 [推奨される実行順序](https://learn.microsoft.com/ja-jp/microsoft-agent-365/developer/reference/cli/setup#recommended-execution-order)を使用して、セットアップ手順に従います。 次のコマンドを使用します。

```http
a365 setup all
```

登録に失敗した場合は、プロセス全体を実行しなくても、登録手順だけを再実行できます。 次のコマンドを使用します。

```http
a365 setup all --agent-registration-only
```

#### エージェント レジストリ API を直接呼び出す

Microsoft Graph APIを使用してエージェント ID ブループリントをプログラムで作成する必要がある場合 (たとえば、すぐに変更できない既存の ID 発行ワークフローがあるため)、Agent Registry API エージェント ID ブループリントを作成して、対応するエージェント カードを投稿する必要があります。 この手順では、エージェント カードがエージェント 365 レジストリに登録され、管理者が表示されます。

1. 前のセクションに示すように、Microsoft Graph APIを使用してエージェント ID ブループリントを作成します。
2. すぐにエージェント レジストリ API の呼び出しに従って、管理者が管理する必要があるメタデータなど、対応するエージェント カードを投稿します。
3. いずれかの呼び出しで一時的な障害が発生しても環境が回復可能な状態になるように、再試行セーフな方法で 2 つの呼び出しパターンを処理します。

要求スキーマと応答スキーマ、必要なアクセス許可、コード サンプルについては、 [Agent Registry API リファレンスを参照してください](https://learn.microsoft.com/ja-jp/microsoft-365/copilot/extensibility/api/admin-settings/agent-registration/overview)。

Tip

エージェント 365 レジストリに表示されない既存のエージェント ID ブループリントがある場合は、エージェント レジストリ API を使用してそれらを登録します。 エージェント ID ブループリントを一括で使用する場合は、バッチ エンドポイントを使用します。 詳細については、「 [エージェント レジストリと Microsoft Agent 365 の統合](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-registry-convergence)」を参照してください。

#### エージェント 365 レジストリにない既存のエージェント ID ブループリント

以前にMicrosoft Entra エージェント ID Graph APIを使用して作成されたが、エージェント 365 レジストリには現在表示されていないエージェント ID ブループリントの場合は、エージェント レジストリ API を使用してそれらを登録できます。 この手順により、エージェント 365 レジストリに確実に表示されます。

### エージェント ID ブループリントを削除する

エージェントが使用停止になったら、関連付けられているエージェント ID ブループリントを削除します。 ブループリントを削除すると、すべての子エージェント ID とエージェントのユーザー アカウントの自動クリーンアップがトリガーされます。 詳しい削除と復元の手順については、「 [エージェント ID オブジェクトの削除と復元」を](https://learn.microsoft.com/ja-jp/entra/agent-id/howto-delete-agent-identity)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/create-delete-agent-identities"} -->
## Microsoft エージェント ID プラットフォームでエージェント ID を作成する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/create-delete-agent-identities
- Summary: Microsoft Graph API とさまざまな認証ライブラリを使用して、テナント内の AI エージェントを表すエージェント ID を作成する方法について説明します。

エージェント ID ブループリントを作成した後、次の手順は、テナント内の AI エージェントを表す 1 つ以上の [エージェント ID を](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-identities) 作成することです。 エージェント ID の作成は、通常、新しい AI エージェントをプロビジョニングするときに実行されます。

この手順では、マルチインスタンス ブループリントを使用して子 ID をプロビジョニングします。 ブループリントで単一インスタンス モードを使用する場合は、代わりに [単一インスタンス エージェント ID の作成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-single-instance-agent#provision-the-agent-identity) に従ってください。 その ID はブループリントのクライアント ID を共有し、以下のブループリント プリンシパルのプロビジョニング パスは使用されません。

エージェント ID は、次の 2 つの方法で作成できます。

- **Microsoft Entra 管理センター** — 管理センター ウィザードを使用して、ID をすばやく個別に作成します。
- **Microsoft Graph API** — エージェント ID をプログラムで作成できる Web サービスを構築します。これは、大規模な自動プロビジョニングに適しています。

テスト目的でエージェント ID をすばやく作成する場合は、[このMicrosoft Entra PowerShell モジュールを使用してエージェント ID を作成および使用することを検討してください](https://aka.ms/agentidpowershell)。

### 前提条件

エージェント ID を作成するには、次のものが必要です。

- [エージェント ID ブループリント](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint)。 作成プロセスからエージェント ID ブループリント アプリ ID を記録します。
- エージェント ID 作成ロジックをホストする Web サービスまたはアプリケーション (ローカルで実行されているか、Azureにデプロイされている)。 この前提条件は、エージェント ID をプログラムで作成する場合にのみ適用されます。

トークン要求の `client_id` としてブループリント アプリ ID を使用します。 作成の呼び出しで返されたエージェント ID 情報 `id` を、削除要求で使用するために保存します。 識別子の意味については、[シナリオの識別子を記録する](https://learn.microsoft.com/ja-jp/entra/agent-id/key-concepts#record-the-identifiers-for-your-scenario)を参照してください。

### Microsoft Entra 管理センターを使用する

既存のブループリントを選択し、所有者とスポンサーを割り当てることで、Microsoft Entra 管理センターでエージェント ID を直接作成できます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**Agents**&gt;**Agent ids** に移動します。
3. [ **新しいエージェント ID (プレビュー)]を**選択します。
4. [基本] タブで、次の **操作** を行います。

    - [ **エージェント ブループリント**] で、エージェント ID を作成するブループリントを選択します。
    - **[エージェント ID 名**] フィールドに名前を入力し、[**次へ**] を選択します。

        [Image: ブループリントの選択フィールドと名前フィールドを含む [基本] タブを示すエージェント ID の作成ウィザードのスクリーンショット。]
5. [ **所有者とスポンサー** ] タブで、必要に応じて ID の所有者とスポンサーを追加します。

    - [ **所有者** ] フィールドの横にある鉛筆アイコンを選択して、このエージェント ID を管理できるユーザーを変更または追加します。
    - **[スポンサー**] フィールドの横にある鉛筆アイコンを選択して、このエージェント ID をスポンサーできるユーザーを変更または追加します。

    Note

    スポンサーには、ユーザー、動的メンバーシップ グループ、またはMicrosoft 365 グループを指定できます。 セキュリティ グループとロール割り当て可能なグループは、スポンサーとしてサポートされていません。
6. **次へ**を選択します。
7. 設定を確認し、[ **作成**] を選択します。
8. [ **完了]** を選択してウィザードを終了するか、 **エージェント ID に移動して** ID の詳細ページを表示するか、その他の設定を構成します。

次の手順では、Microsoft Graph APIとMicrosoft.Identity.Webを使用してプログラム的にエージェント ID を作成する方法について説明します。 最初にアクセス トークンを取得してから、作成 API を呼び出します。

## [Microsoft Graph API](#tab/microsoft-graph-api)
#### エージェント ID ブループリントを使用してアクセス トークンを取得する

エージェント ID ブループリントを使用して、各エージェント ID を作成します。 エージェント ID ブループリントを使用して、Microsoft Entraからアクセス トークンを要求します。

マネージド ID を資格情報として使用する場合は、まずマネージド ID を使用してアクセス トークンを取得する必要があります。 マネージド ID トークンは、コンピューティング環境でローカルに公開されている IP アドレスから要求できます。 詳細については、 [マネージド ID のドキュメントを参照してください](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/)。

```
GET http://169.254.169.254/metadata/identity/oauth2/token?api-version=2019-08-01&resource=api://AzureADTokenExchange/.default
Metadata: True
```

マネージド ID のトークンを取得したら、エージェント ID ブループリントのトークンを要求します。

```
POST https://login.microsoftonline.com/<your-tenant-id>/oauth2/v2.0/token
Content-Type: application/x-www-form-urlencoded

client_id=<agent-blueprint-id>
scope=https://graph.microsoft.com/.default
client_assertion_type=urn:ietf:params:oauth:client-assertion-type:jwt-bearer
client_assertion=<msi-token>
grant_type=client_credentials
```

`client_secret` パラメーターは、クライアント シークレットがローカル開発で使用されている場合に、`client_assertion`と`client_assertion_type`の代わりに使用することもできます。

## [Microsoft.Identity.Web](#tab/microsoft-identity-web)
Microsoft.Identity.Web をインストールするには:

```ps
dotnet add package Microsoft.Identity.Web
```

*Microsoft.Identity.Web* には、アクセス トークンを自動的に要求し、送信 HTTP 要求にアタッチするインターフェイスが含まれています。 *Microsoft.Identity.Web* を使用する場合、次の手順に進むことができます。

---

### エージェント ID を作成する

前の手順で取得したアクセス トークンを使用して、テナントにエージェント ID を作成できるようになりました。 エージェント ID の作成は、ユーザーが新しいエージェントを作成するためのボタンを選択するなど、さまざまなイベントやトリガーに応答して発生する可能性があります。 エージェントごとに 1 つのエージェント ID を作成することをお勧めしますが、ニーズに応じて異なるアプローチを選択することもできます。

## [Microsoft Graph API](#tab/microsoft-graph-api)
@odata.typeを使用するときは、常に OData-Version ヘッダーを含めます。

```
POST https://graph.microsoft.com/beta/servicePrincipals/microsoft.graph.agentIdentity
OData-Version: 4.0
Content-Type: application/json
Authorization: Bearer <token>
{
	"displayName": "My Agent Identity",
	"agentIdentityBlueprintId": "<my-agent-blueprint-id>",
	"sponsors@odata.bind": [
		"https://graph.microsoft.com/v1.0/users/<id>",
		"https://graph.microsoft.com/v1.0/groups/<group-id>"
	]
}
```

Note

スポンサーとしてグループを割り当てる場合、 [サポートされているグループの種類](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-owners-sponsors-managers#sponsors) のみが受け入れられます。 グループは所有者としてサポートされていません。

## [Microsoft.Identity.Web](#tab/microsoft-identity-web)
*Microsoft.Identity.Web*を使用して、エージェント ID を作成する Microsoft Graph API 要求を実行するには、次の MISE 構成ファイルを追加します。

Warnung

セキュリティ リスクのために、エージェント ID ブループリントの運用環境では、クライアント シークレットをクライアント資格情報として使用しないでください。 代わりに、マネージド ID またはクライアント証明書を使用 [するフェデレーション ID 資格情報 (FIC)](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-config-app-trust-managed-identity) などのより安全な認証方法を使用してください。 これらの方法により、アプリケーション構成内に機密性の高いシークレットを直接格納する必要がなくなり、セキュリティが強化されます。

```json
{
  "AzureAd": {
	"Instance": "https://login.microsoftonline.com/",
	"TenantId": "<your-tenant-id>",
	"ClientId": "<my-agent-blueprint-id>",
	"Scopes": "access_agent",
	"ClientCredentials": [
		{
			"SourceType": "ClientSecret",
			"ClientSecret": "your-client-secret"
		}
	]
  },

  "DownstreamApis": {
	"agent-identity": {
	  "BaseUrl": "https://graph.microsoft.com",
	  "RelativePath": "/beta/servicePrincipals/microsoft.graph.agentIdentity",
	  "Scopes": ["00000003-0000-0000-c000-000000000000/.default"],
	  "RequestAppToken": true
	}
  }
}
```

ASP.NET Core アプリ (*Program.cs*) のコードは次の例です。 更新エンドポイントには、認証された呼び出し元が必要です。 これらのエンドポイントを公開する前に、対象の管理者または所有者へのアクセスを制限する承認ポリシーを構成します。正確なポリシーは、アプリケーションによって異なります。

```csharp
using System.Text.Json.Serialization;
using Microsoft.Identity.Abstractions;
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.Resource;

var builder = WebApplication.CreateBuilder(args);

// Add services to the container.
builder.Services.AddMicrosoftIdentityWebApiAuthentication(builder.Configuration)
    .EnableTokenAcquisitionToCallDownstreamApi()
    .AddInMemoryTokenCaches();
var app = builder.Build();

app.UseHttpsRedirection();
app.UseAuthentication();
app.UseAuthorization();

// Create an Agent identity
app.MapPost("/agent-identities", async (HttpContext httpContext) =>
{
    try
    {
        // Get the service to call the downstream API (preconfigured in the appsettings.json file)
        IDownstreamApi downstreamApi = httpContext.RequestServices.GetRequiredService<IDownstreamApi>();

        // Call the downstream API with a POST request to create an Agent Identity
        var jsonResult = await downstreamApi.PostForAppAsync<AgentIdentity, AgentIdentity>(
            "agent-identity",
            new AgentIdentity
            {
                displayName = "My agent identity",
                agentIdentityBlueprintId = "<my-agent-blueprint-id>",
                sponsorsOdataBind = new[] { "https://graph.microsoft.com/v1.0/users/<id>" }
            });
        return jsonResult?.id;
    }
    catch (Exception ex)
    {
        return ex.Message;
    }
}).RequireAuthorization();

app.Run();

// Type declarations must follow the top-level statements.
public class AgentIdentity
{
    [JsonPropertyName("@odata.type")]
    public string @odata_type { get; set; } = "#Microsoft.Graph.AgentIdentity";

    [JsonPropertyName("displayName")]
    public string? displayName { get; set; }

    [JsonPropertyName("agentIdentityBlueprintId")]
    public string? agentIdentityBlueprintId { get; set; }

    [JsonPropertyName("id")]
    public string? id { get; set; }

    [JsonPropertyName("sponsors@odata.bind")]
    public string[]? sponsorsOdataBind { get; set; }

    [JsonPropertyName("owners@odata.bind")]
    public string[]? ownersOdataBind { get; set; }
}
```

---

### エージェント ID を削除する

エージェントの割り当てが解除または破棄されると、サービスは関連するエージェント ID も削除する必要があります。

## [Microsoft Graph API](#tab/microsoft-graph-api)
```http
DELETE https://graph.microsoft.com/beta/servicePrincipals/<agent-identity-id>/microsoft.graph.agentIdentity
OData-Version: 4.0
Content-Type: application/json
Authorization: Bearer <token>
```

## [Microsoft.Identity.Web](#tab/microsoft-identity-web)
```csharp
// Delete an Agent identity
app.MapDelete("/agent-identities/{id}", async (HttpContext httpContext, string id) =>
{
	// Get the service to call the downstream API (preconfigured in the appsettings.json file)
	IDownstreamApi downstreamApi = httpContext.RequestServices.GetRequiredService<IDownstreamApi>();

	// Call the downstream API with a DELETE request to remove an Agent Identity
	var jsonResult = await downstreamApi.DeleteForAppAsync<string, string>(
		"agent-identity",
		null!,
		options =>
		{
			options.RelativePath += $"/{id}"; // Specify the ID of the agent identity to delete
		});
	return jsonResult;
}).RequireAuthorization();
```

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/create-single-instance-agent"} -->
## エージェントの ID 情報を作成する (プレビュー)

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/create-single-instance-agent
- Summary: Microsoft Graph を使用して、登録、リダイレクト URI、資格情報、API アクセス許可の宣言を含むエージェントの ID を設定します。

Microsoft Entra ID を使用して認証し、API へのアクセスを要求できるよう、エージェントを登録します。 このセットアップでは、エージェントの 1 つの ID が作成され、そのインストールまたはレプリカによって共有されます。

この手順では、Microsoft Graphベータ版を使用します。 クラウド エージェントの場合は、そのランタイムの資格情報を構成します。 エンド ユーザー デバイスにインストールされているエージェントの場合は、資格情報なしでパブリック クライアント リダイレクト構成を使用します。 呼び出しのチュートリアルには、必要なセクションが記載されています。

Important

単一インスタンス エージェント ID はプレビュー段階です。 このプレビュー版はサービス レベル アグリーメントなしで提供されています。運用環境のワークロードに使用することはお勧めできません。 一部の機能はサポートされていないか、機能が制限されている可能性があります。 詳細については、「 [オンライン サービスのユニバーサル ライセンス条項](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all)」を参照してください。

### Prerequisites

- Microsoft Graphでのシングルインスタンス プロビジョニングが有効になっているMicrosoft Entra テナント。 開始する前に、Microsoft担当者にプレビューの可用性とテナントの有効化を確認してください。 セットアップ後にトークンを要求する際は、シングル インスタンス認証が有効になっていることも確認してください。プロビジョニングと認証は個別に有効化されます。
- エージェント ID のブループリントとエージェント ID を作成および更新する権限を持つアカウント (例: [Agent ID Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-administrator))。
- 委任されたMicrosoft Graphアクセス許可の`AgentIdentityBlueprint.ReadWrite.All`と`AgentIdentity.ReadWrite.All`に対する管理者の同意、または管理クライアントを設定するためのアクセス許可を持つ、独立したシングルテナントパブリック管理アプリ。
- 管理アプリの Graph アクセス許可に同意を付与できる管理者。
- ブループリントのスポンサーとして割り当てることができるユーザーのオブジェクト ID。 この例では、そのユーザーを所有者として割り当てます。
- 対話型サインインの場合、クライアントの種類に適したリダイレクト URI。 ブラウザー ベースの管理者による同意の場合、エージェントが実行時にクライアント資格情報のみを使用している場合でも、`web` リダイレクト URI が必要です。
- ローカルでの機密クライアントのテストには、X.509 証明書とその秘密キー用のセキュリティで保護されたストレージが必要です。 Azureホステッド エージェントでは、代わりにマネージド ID フェデレーション資格情報を使用できます。 パブリックのみのクライアントにはクレデンシャルは必要ありません。
- API へのアクセスには、リソース アプリケーションのクライアント ID、エージェントが必要とする委任されたアクセス許可またはアプリロールの ID が必要です。

以下で説明するように、Microsoft Graph PowerShell を使用して HTTP の例を実行するか、JSON 要求本文とヘッダーを送信できる REST クライアントを使用します。 REST クライアントで、各 Graph 要求の `Authorization` ヘッダーにベアラー トークンとして管理トークンを送信します。 管理要求にはエージェントのランタイム アクセス トークンを使用しないでください。

#### 管理者のハンドオフを確認する

オブジェクトを作成する前に、次の引き継ぎについて合意してください。 管理の同意とエージェントのランタイム API の同意は個別の承認です。

| 誰 | アクション | 準備完了後 |
| --- | --- | --- |
| テナント管理者とMicrosoft担当者。 | プレビュー プロビジョニングと認証の両方が有効になっていることを確認します。 | テナントは、このセットアップの登録とトークン要求をサポートします。 |
| 権限のある管理者。 | 上記の管理クライアントの 2 つの Graph アクセス許可を承認します。 | オペレーターは、両方の同意済みスコープがある状態でそのクライアントにサインインできます。 |
| 開発者または承認されたオペレーター。 | 以下の登録手順を完了します。 | ブループリントのオブジェクト ID、エージェント ID、共有クライアント ID が記録されます。 |
| API 所有者と同意管理者。 | API 識別子を指定し、呼び出し元のチュートリアルで必要とされるアクセス許可を承認します。 | 必要なランタイム許可は、最初の API 呼び出しの前に検証されます。 |

管理者にテナント ID、管理クライアント ID、および要求された API アクセス許可を送信してください。 セットアップ手順と共に [識別子ワークシート](https://learn.microsoft.com/ja-jp/entra/agent-id/key-concepts#record-the-identifiers-for-your-scenario) を保持します。

ローカルの HTTPS チュートリアルに従っている場合は、ブラウザーのサインイン前に、開発用 HTTPS 証明書がコンピューターで信頼されていることを確認します。 TLS 検証を無効にするのではなく、組織の信頼プロセスに従います。

### 管理クライアントを設定する

管理クライアントは、管理者または権限のあるオペレーターをサインインさせ、エージェントの登録を作成します。 エージェントのランタイム ID とは別です。 既存のAzure CLIサインインでは、この管理コンテキストは確立されません。

1. 同じテナントに[アプリケーションを登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)します。 [ **この組織のディレクトリ内のアカウントのみ] を選択します**。 **認証**セクションで、リダイレクト URI (`http://localhost`) を指定して、**モバイルとデスクトップ アプリケーション**のプラットフォームを追加します。
2. **[API のアクセス許可**] で、次の**Microsoft Graph &gt;の委任されたアクセス許可**を追加します：

    - `AgentIdentityBlueprint.ReadWrite.All`。
    - `AgentIdentity.ReadWrite.All`。
3. これらのアクセス許可について、アクセス許可を持つ管理者に承認を依頼してください。 管理者の同意については、[Microsoft ID プラットフォームのアクセス許可と同意に関するページを](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)参照してください。
4. Microsoft Graph PowerShell 認証モジュールをインストールし、管理アプリでサインインします。 `Connect-MgGraph` は、ログイン中のユーザーのためにブラウザーを開きます:

    ```powershell
    Install-Module Microsoft.Graph.Authentication -Scope CurrentUser
    
    Connect-MgGraph `
      -ClientId "<management-app-client-id>" `
      -TenantId "<tenant-id>" `
      -Scopes "AgentIdentityBlueprint.ReadWrite.All", "AgentIdentity.ReadWrite.All" `
      -ContextScope Process
    
    $context = Get-MgContext
    if (-not $context -or -not $context.Account) {
        throw "Microsoft Graph sign-in didn't establish a delegated management context. Stop before creating objects."
    }
    $context | Select-Object Account, TenantId, ClientId, Scopes
    ```

    `Account`、`TenantId`、および`ClientId`が目的のオペレーター、テナント、および管理アプリを識別し、`Scopes`に両方のアクセス許可が含まれていることを確認します。 スコープが見つからない場合、または同意が再度要求された場合は、停止し、承認された管理者にアプリの登録と同意を確認してから続行してください。

Windows で、 がサインイン前に `Connect-MgGraph` で失敗した場合は、カスタム管理クライアントの[ドキュメントに記載されているブラウザー サインイン オプション](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.authentication/set-mggraphoption)を使用します。

```powershell
Set-MgGraphOption -DisableLoginByWAM $true
```

同じ `Connect-MgGraph` コマンドをもう一度実行してください。 これにより、テナントのアクセス要件ではなく、認証 UI が変更されます。承認されたオペレーターとしてサインインを完了し、コンプライアンス拒否をバイパスしないでください。 この設定は、PowerShell セッション間で保持されます。 この変更の前に WAM が有効になっていた場合は、完了したら `Set-MgGraphOption -DisableLoginByWAM $false` で復元してください。

`Invoke-MgGraphRequest`を使用して、アクセス トークンをコピーまたは表示せずに HTTP の例を実行します。 たとえば、[ **ブループリントの作成** ] から JSON 本文を `$body` にコピーし、スポンサー プレースホルダーを置き換えます。

```powershell
$body = @'
<JSON-request-body>
'@

$blueprint = Invoke-MgGraphRequest -Method POST `
    -Uri "https://graph.microsoft.com/beta/applications" `
    -Headers @{ "OData-Version" = "4.0" } `
    -ContentType "application/json" -Body $body

$blueprintObjectId = $blueprint.id
$agentClientId = $blueprint.appId
```

後続のリクエストでは、各 HTTP 例に示されているメソッド、完全な URI、ヘッダー、および JSON 本文を使用します。 GET 要求では `-Body` を省略します。 モジュールは認証ヘッダーを提供します。 コマンド構文については、「 [Invoke-MgGraphRequest](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.authentication/invoke-mggraphrequest)」を参照してください。

登録または同意が拒否された場合は、テナント管理者にこのセットアップを完了するよう依頼してください。 認可エラーを回避するために、エージェントにこれらの管理アクセス許可を付与しないでください。

### ブループリントを作成する

ブループリントは、エージェントの認証設定と資格情報を保持する登録です。

1. `true` を `isSingleInstance` に設定して、ブループリントを作成します。 `<sponsor-user-object-id>`をスポンサーのオブジェクト ID に置き換えます。 スポンサーが必要です。所有者の割り当ては省略可能です。

    このチュートリアルでは `isSingleInstance: true` をそのまま使用します。これは、インストールやレプリカを含むエージェント用の ID を 1 つ作成します。 このプロパティは、作成後に変更することはできません。

    ```http
    POST https://graph.microsoft.com/beta/applications
    OData-Version: 4.0
    Content-Type: application/json
    
    {
      "@odata.type": "Microsoft.Graph.AgentIdentityBlueprint",
      "displayName": "Contoso Operations Agent",
      "signInAudience": "AzureADMyOrg",
      "isSingleInstance": true,
      "sponsors@odata.bind": [
        "https://graph.microsoft.com/v1.0/users/<sponsor-user-object-id>"
      ],
      "owners@odata.bind": [
        "https://graph.microsoft.com/v1.0/users/<sponsor-user-object-id>"
      ]
    }
    ```
2. `201 Created`応答から、次の値を保存します。

    - `id`: ブループリントのオブジェクト ID。Microsoft Graphでアドレス指定するために使用されます。
    - `appId`: OAuth 要求で使用されるアプリケーション (クライアント) ID。

この例では、 `signInAudience` が `AzureADMyOrg` に設定されたシングルテナント ブループリントを作成します。

### エージェント ID をプロビジョニングする

ブループリント登録とは別に ID を作成します。 以下の要求に直接従ってください。このセットアップでは、ブループリント プリンシパルは必要ありません。

1. エージェント ID を作成します。 `agentIdentityBlueprintId` を、ブルー プリントの **オブジェクト ID** に設定してください。`appId` ではありません。

    ```http
    POST https://graph.microsoft.com/beta/servicePrincipals/microsoft.graph.agentIdentity
    OData-Version: 4.0
    Content-Type: application/json
    
    {
      "displayName": "Contoso Operations Agent",
      "agentIdentityBlueprintId": "<blueprint-object-id>",
      "sponsors@odata.bind": [
        "https://graph.microsoft.com/v1.0/users/<sponsor-user-object-id>"
      ]
    }
    ```
2. `id` 応答から identity の `201 Created` を保存します。 これはエージェント ID のオブジェクト ID であり、ブループリント オブジェクト ID または OAuth クライアント ID ではありません。
3. 結果を確認するために、その式を確認します。

    ```http
    GET https://graph.microsoft.com/beta/servicePrincipals/<agent-identity-object-id>?$select=id,appId,displayName,agentIdentityBlueprintId,instanceMode
    ```

    返される値を確認します。

    | プロパティ | 予測値 |
    | --- | --- |
    | `@odata.type` | `#microsoft.graph.agentIdentity`。 |
    | `appId` | ブループリントの `appId`。 |
    | `agentIdentityBlueprintId` | ブループリントのオブジェクト ID。 |
    | `instanceMode` | `singleInstance`。 |

インストール、プロセス、またはユーザー セッションごとに新しい ID をプロビジョニングしないでください。 同じクライアント ID を使用します。

### リダイレクト URI の設定

認可コード フローの場合は、クライアントに一致するプラットフォームにリダイレクト URI を登録します。 機密クライアントは `web`を使用し、パブリック クライアントは `publicClient`を使用します。

[ブラウザーベースの管理者の同意手順](https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-single-instance-agent#grant-application-permissions)では、実行時にクライアント資格情報のみを使用するエージェントの場合でも、`web`リダイレクト URI も必要です。 リダイレクトは、クライアント資格情報トークン要求ではなく、同意コールバックを処理します。 認証コードによるフローも、ブラウザー ベースの管理者同意も必要ない場合にのみ、このセクションをスキップしてください。

1. 現在のリダイレクト構成を確認します。

    ```http
    GET https://graph.microsoft.com/beta/applications/<blueprint-object-id>?$select=id,appId,web,publicClient
    ```
2. 適切なリダイレクト コレクションを更新します。 以下の例では、両方のクライアント タイプを示しています。エージェントが使用するプラットフォームのみを含めてください。 引き続き必要なすべての既存のリダイレクト URI を保持します。

    ```http
    PATCH https://graph.microsoft.com/beta/applications/<blueprint-object-id>
    OData-Version: 4.0
    Content-Type: application/json
    
    {
      "@odata.type": "#microsoft.graph.agentIdentityBlueprint",
      "web": {
        "redirectUris": [
          "https://agent.contoso.com/signin"
        ]
      },
      "publicClient": {
        "redirectUris": [
          "http://localhost"
        ]
      }
    }
    ```

    正常に更新されると、 `204 No Content`が返されます。 リダイレクト URI のコレクションは、追加されるのではなく置き換えられます。 URI を保持せずに、この例を既存の構成にコピーしないでください。

同じブループリントで両方のプラットフォームを登録できます。 各認証要求は、そのクライアント タイプに対応するリダイレクト URI を使用します。 機密コンポーネントが同じブループリントで証明書を使用している場合でも、パブリック クライアントは資格情報を送信しません。 これらの承認コード シナリオを切り替えるために `isFallbackPublicClient` を変更しないでください。

### 機密クライアントの証明書を追加する

ローカルのコンフィデンシャル クライアント テストの場合は、ブループリントに公開証明書のみを登録します。 ランタイムは、認証用の秘密キーを保持します。

パブリックのみのクライアントの場合は、このセクションをスキップします。 マネージド ID フェデレーションを使用するAzureホスト型エージェントの場合は、代わりに[フェデレーション資格情報を構成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#configure-credentials-for-the-agent-identity-blueprint)してから、**API アクセス許可の宣言に進みます**。

Windows開発マシンの場合は、[自己署名証明書を作成](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-create-self-signed-certificate)し、そのパブリック証明書とパスワードで保護された PFX をエクスポートできます。 PFX はソース ツリーの外部に保持します。 PFX または PEM ファイルのヘッダーとフッターではなく、以下の `key` には Base64 でエンコードされた DER パブリック証明書を使用します。 例:

```powershell
$publicCertificate = Get-PfxCertificate -FilePath "<absolute-path-to-public-cer>"
$publicCertificateBase64 = [Convert]::ToBase64String($publicCertificate.RawData)
```

登録の要求に `$publicCertificateBase64` を貼り付けます。 パブリック値は資格情報ではありません。資格情報となるのは PFX とそのパスワードです。 Windows以外の開発または運用の場合は、組織の証明書の発行と秘密キーのストレージ プロセスを使用します。

1. 現在の証明書コレクションを読み取る:

    ```http
    GET https://graph.microsoft.com/beta/applications/<blueprint-object-id>?$select=id,appId,keyCredentials
    ```
2. 引き続き必要な既存の鍵資格情報は保持したまま、公開証明書を追加してください。 次の要求は、既存の証明書のない初期登録を示しています。

    ```http
    PATCH https://graph.microsoft.com/beta/applications/<blueprint-object-id>
    OData-Version: 4.0
    Content-Type: application/json
    
    {
      "@odata.type": "#microsoft.graph.agentIdentityBlueprint",
      "keyCredentials": [
        {
          "type": "AsymmetricX509Cert",
          "usage": "Verify",
          "key": "<base64-encoded-DER-certificate>",
          "displayName": "Contoso Operations Agent certificate"
        }
      ]
    }
    ```

    正常に更新されると、 `204 No Content`が返されます。 秘密キーをアップロードしたり、公開クライアントと共に配布したりしないでください。

証明書の形式とクライアント アサーションのガイダンスについては、[Microsoft ID プラットフォーム の証明書資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials)をご覧ください。

### API のアクセス許可を宣言する

エージェントに必要なアクセス許可のみを宣言します。 委任されたアクセス許可には `Scope` を使用し、アプリケーションのアクセス許可には `Role` を使用します。 `resourceAccess`の値は、アクセス許可名ではなく、リソース アプリケーションによって公開されるアクセス許可 ID です。

1. 現在の宣言を読み取ります。

    ```http
    GET https://graph.microsoft.com/beta/applications/<blueprint-object-id>?$select=id,appId,requiredResourceAccess
    ```
2. リソースとアクセス許可エントリを追加し、必要な既存の宣言を保持します。 この例では、1 つの委任されたアクセス許可と 1 つのアプリケーション アクセス許可を示しています。エージェントに不要な場合は、いずれかのエントリを削除します。

    ```http
    PATCH https://graph.microsoft.com/beta/applications/<blueprint-object-id>
    OData-Version: 4.0
    Content-Type: application/json
    
    {
      "@odata.type": "#microsoft.graph.agentIdentityBlueprint",
      "requiredResourceAccess": [
        {
          "resourceAppId": "<resource-app-id>",
          "resourceAccess": [
            {
              "id": "<delegated-permission-id>",
              "type": "Scope"
            },
            {
              "id": "<app-role-id>",
              "type": "Role"
            }
          ]
        }
      ]
    }
    ```

    正常に更新されると、 `204 No Content`が返されます。

これらの宣言では、アクセス権は付与されません。 ユーザーまたは管理者の同意により委任されたアクセス許可が付与され、管理者がアプリケーションのアクセス許可を付与します。 許可はエージェント ID に直接属します。

エージェントがフロントエンド アプリケーションからの呼び出しも受け取る場合は、 [ブループリントで識別子 URI と委任されたスコープを公開します](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#configure-identifier-uri-and-scope)。 既存の API スコープを保持し、 `requestedAccessTokenVersion` を `2`に設定します。 フロントエンドは、そのスコープを要求して、対象者が共有クライアント ID であるトークンを取得します。

### Graph リクエストのトラブルシューティング

要求が失敗した場合は、アクセス許可を変更するか、操作を再試行する前に、HTTP 状態と Graph エラー応答を調べます。

| Response | チェック |
| --- | --- |
| `400 Bad Request` | `error.code`と`error.message`を読む。 エンドポイントの要求スキーマ、必要なスポンサー参照、オブジェクト ID、およびプロパティ値を確認します。 |
| `401 Unauthorized` | Microsoft Graph の有効なアクセストークンを取得し、それを `Authorization` ヘッダーに含めて送信します。 |
| `403 Forbidden` | 管理アプリに必要な委任されたアクセス許可と管理者の同意があり、サインインしているユーザーが操作の承認を受け、テナントがプレビューに対して有効になっていることを確認します。 |

詳細については、[Microsoft Graph のエラー応答](https://learn.microsoft.com/ja-jp/graph/errors)を参照してください。 管理者またはMicrosoftサポートに問い合わせる場合は、HTTP 状態、エラー コード、`request-id`応答ヘッダーを含めます。 アクセス トークンやその他の資格情報は含めないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/disable-agent-identities"} -->
## テナントでエージェント ID を無効にする - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/disable-agent-identities
- Summary: 条件付きアクセス ポリシーと作成制限を使用して、Microsoft Entra ID テナントのエージェント ID を無効にする方法について説明します。

テナント内のエージェント ID を監視する IT 管理者は、問題を調査したりエージェントの使用状況を確認したりするために、エージェントアクティビティを一時的に停止することが必要になる場合があります。 必要に応じて、テナントのエージェント ID とエージェント ID ブループリントを無効にすることができます。 どちらのアクションにも、先に進む前に理解しておく必要がある影響があります。

また、組織がテナントでエージェント ID の作成または使用を制限する必要がある場合は、条件付きアクセス ポリシーを構成し、エージェントの作成アクセス許可を削除することもできます。 これらのプロセスは、エージェント ID を無効にする別のアプローチとして機能します。 この記事では、エージェント ID の無効化に関連するシナリオについて説明します。

### AI エージェントによって使用される ID の種類

Microsoft Entra テナントには、Microsoft Entra エージェント ID の有無に関係なく AI エージェントが含まれている場合があります。

- **エージェント ID を持つエージェント**: Microsoft Entra エージェント ID で作成されたエージェント、または Microsoft Copilot Studio、Azure AI Foundry、Security Copilot などのシステムの最新バージョンを使用して作成されたエージェントには、エージェント ID が付与されます。 エージェント ID には、明確な分類、豊富なメタデータ、AI エージェントの固有のセキュリティ課題に対処するように設計された機能があります。
- **エージェント ID を持たないエージェント**: 以前のバージョンの Copilot Studio および Azure AI Foundry で作成されたエージェントは、テナント内のクラシック アプリケーション / サービス プリンシパルとして作成された可能性があります。 これらのアプリケーション/サービス プリンシパルには、AI エージェントとして示すタグ値が含まれる場合がありますが、Microsoft Entra エージェント ID はありません。 これらは、テナント内の他のすべてのアプリケーション/サービス プリンシパルと同じポリシー、ガバナンス、およびプロセスの対象となります。

### エージェント ID の無効化に関する考慮事項

テナント内でエージェント ID やエージェント ID ブループリントを無効にすると、単に新しい AI エージェントの作成や使用が停止されるだけでなく、それ以上の影響が生じる可能性があります。 続行する前に、次の考慮事項を評価します。

- 貴社内で動作中の既存のエージェントが失敗する恐れがあります。
- エージェント ID を利用できることを前提とする Microsoft 製品エクスペリエンス (たとえば、Copilot Studio エージェント、Security Copilot シナリオ エージェント、Microsoft Entra 条件付きアクセス 最適化エージェント) は、失敗するか、エージェント固有の追跡機能と制御機能を備えていない標準のサービス プリンシパルにフォールバックする可能性があります。
- すべてのテナントでマルチテナント エージェント ID ブループリントを無効にし、ブループリントに他のテナントで作成されたプリンシパルと子 ID がある場合、それらのテナント内の関連エージェントが正常に動作しなくなったり、機能が失われる可能性があります。

### エージェント ID の作成とアクティビティの監視

エージェント ID またはエージェント ID ブループリントを無効にする前に、それらの ID に関連付けられているアクティビティの種類に注意する必要があります。 エージェント ID アクティビティは、元のベース ID の種類でログに記録されます。 たとえば、エージェント ID の作成は *サービス プリンシパルの追加* として表示され、エージェント ID ブループリントの追加は監査ログに *アプリケーションの追加* として表示されます。

監査イベントにエージェント ID が関係するかどうかを識別するには、`agentType`フィールドと`initiatedBy` フィールドの`targetResources` プロパティを確認します。 `notAgentic`以外の値は、エージェントの関与を示します。

`agentSignIn` リソースの種類は、サインイン イベントをエージェントとして識別および分類する説明情報を提供します。 この値を使用すると、エージェント ID が認証イベントに関係する ID のサブタイプだった時期を判断できます。

詳細については、[エージェントのサインイン ログを](https://learn.microsoft.com/ja-jp/entra/agent-id/sign-in-audit-logs-agents)参照してください

### エージェント ID を無効にする方法

エージェント アクティビティを確認したら、シナリオに合ったアプローチを選択します。 Microsoft Entra 管理センター内のエージェントを無効にすると、オブジェクト スコープで、他のユーザーに影響を与えることなく、特定のブループリントまたはエージェント ID を対象とします。 条件付きアクセス ポリシーは、エージェント ID やブループリントを変更することなく、幅広いカテゴリの ID のトークン発行をブロックするテナント全体の適用です。 2 つのアプローチを組み合わせることができます。 テナントに条件付きアクセス ポリシーを適用するには、Microsoft Entra ID P1 ライセンスが必要です。

条件付きアクセス ポリシーでは、エージェント ID の認証とトークンの発行をブロックできます。 ポリシーを適用すると、既存のエージェント ID と新しいエージェント ID が認証されなくなりますが、テナントでのエージェント ID の作成は妨げられることはありません。

ポリシーを適用する前に [、これらのポリシーをレポート専用モード](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-report-only) で実行して、その影響を理解することをお勧めします。

**次の場合に、Microsoft Entra 管理センターのエージェントを無効にします。**

- エージェント ID がトークンを受信して認証されないようにするが、エージェント ID とそのメタデータをテナントに保持する必要がある。

**条件付きアクセス ポリシーの使用が可能なタイミング;**

- 個々のオブジェクトを変更せずに、作成しなかったものも含め、テナント全体のすべてのエージェント ID が認証されないようにする必要があります。
    - ポリシー 1: エージェント ID 認証をブロックします。
- エージェント ID オブジェクト自体を無効にせずに、ユーザーに代わって動作するエージェントがトークンを受け取らないようにする (委任されたアクションを実行しているエージェントなど)
    - ポリシー 2: エージェントのユーザー アカウント認証をブロック
- エージェント間および自律フローは影響を受けずに、人間のユーザーがエージェントにサインインしたり、エージェントのアクションをトリガーしたりできないようにする必要がある
    - ポリシー 3: エージェントへのユーザーのログインをブロックする。
- コンプライアンスまたはインシデント対応のために、すべてのエージェント認証に対して一時的で元に戻せるテナント全体の保留を適用し、最初にレポート専用モードで 3 つのポリシーをすべて適用してから、それらを適用する必要があります。

### Microsoft Entra 管理センターでエージェント ID とエージェント ID ブループリントを無効にする

エージェント ID を無効にするには:

1. 少なくとも [Microsoft Entra 管理センター](https://entra.microsoft.com)[Agent ID Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-administrator) としてサインインします。
2. **Entra ID**&gt;**Agents**&gt;**Agent ids** に移動します。
3. 無効にするエージェント ID を選択し、[ **無効]** を選択します。

エージェント ID ブループリントを無効にするには:

1. 少なくとも [Microsoft Entra 管理センター](https://entra.microsoft.com)[Agent ID Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-administrator) としてサインインします。
2. **Entra ID**&gt;**エージェント**&gt;**エージェント設計図**に移動してください。
3. 無効にするエージェント ID ブループリントを選択し、[ **無効]** を選択します。

すべてのテナントでエージェント ID ブループリントを無効にするには:

1. 少なくとも [Microsoft Entra 管理センター](https://entra.microsoft.com)[Agent ID Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-administrator) としてサインインします。
2. **Entra ID**&gt;**エージェント**&gt;**エージェント設計図**に移動してください。
3. グローバルに無効にする対象のエージェント ID ブループリントを選択し、[**無効**] メニューを選択して、**［すべてのテナントで無効にする］** を選択します。

### エージェント アクティビティを無効にする条件付きアクセス ポリシーを作成する

トークンの発行をブロックしたり、ユーザーがエージェントにサインインできないようにしたりするために使用できるポリシー テンプレートは 3 つあります。 これらのポリシーは、Microsoft Entra 管理センターまたは Microsoft Graph APIを使用して作成できます。 これらのポリシーを適用する前に、まずレポート専用モードでこれらのポリシーを適用して、その影響を理解することをお勧めします。

- 条件付きアクセスを使用してエージェント ID へのトークン発行をブロックする &gt; ポリシー 1: エージェント ID 認証をブロックする
- 条件付きアクセス &gt; ポリシー 2 を使用してエージェントのユーザー アカウントへのトークン発行をブロックする: エージェントのユーザー アカウント認証をブロックする
- 条件付きアクセスを使用してエージェントへのユーザーのサインインをブロックする &gt; ポリシー 3: エージェントへのユーザーのサインインをブロックする

#### ポリシー 1: エージェント ID 認証をブロックする

次の手順は、エージェント ID を使用して要求されたアクセス トークンの発行をブロックする条件付きアクセス ポリシーを作成するのに役立ちます。

## [Microsoft Entra 管理センター](#tab/microsoft-entra-admin-center)
1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[条件付きアクセス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator)としてサインインします。
2. **Entra ID**&gt;**Conditional Access**&gt;**Policies** に移動します。
3. **[新しいポリシー]** を選択します。
4. ポリシーの名前を設定してください。 ポリシーの名前に対する意味のある標準を組織で作成することをお勧めします。
5. [ **割り当て]** で、[ **ユーザー、エージェント、またはワークロード ID] を選択します**。
    1. 「**含める**」で、「**すべてのエージェント ID**」を選択します。
    2. [ **除外**] で [なし] を選択 **します。**
6. **ターゲット リソース**&gt;**リソース（以前のクラウド アプリ）**&gt;にある**Include**で、**すべてのリソース（以前の「すべてのクラウド アプリ」）**を選択します。
7. **アクセス制御**&gt;**付与**の配下。
    1. **[ブロック]** を選択します。
    2. **[選択]**
8. 設定を確認し、 **[ポリシーの有効化]** を **[レポート専用]** に設定します。
9. **[作成]** を選択して、ポリシーを作成します。

## [Microsoft Graph API](#tab/microsoft-graph-api)
Microsoft Graph API を使用して **Block エージェント ID 認証** ポリシーを作成するための JSON の例:

```http
POST https://graph.microsoft.com/beta/identity/conditionalAccess/policies
Content-type: application/json

{
    "displayName": "Block all agent identities from accessing resources",
    "conditions": {
        "clientApplications": {
            "includeAgentIdServicePrincipals": [
                "All"
            ],
            "excludeAgentIdServicePrincipals": [],
            "agentIdServicePrincipalFilter": null
        },
        "applications": {
            "includeApplications": [
                "All"
            ],
            "excludeApplications": []
        }
    },
    "grantControls": {
        "operator": "AND",
        "builtInControls": [
            "block"
        ]
    },
    "state": "enabledForReportingButNotEnforced"
}
```

---

#### ポリシー 2: エージェントのユーザー アカウント認証をブロックする

次の手順は、エージェントのユーザー アカウントを使用して要求されたアクセス トークンの発行をブロックする条件付きアクセス ポリシーを作成するのに役立ちます。

## [Microsoft Entra 管理センター](#tab/microsoft-entra-admin-center)
1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[条件付きアクセス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator)としてサインインします。
2. **Entra ID**&gt;**Conditional Access**&gt;**Policies** に移動します。
3. **[新しいポリシー]** を選択します。
4. ポリシーの名前を設定してください。 ポリシーの名前に対する意味のある標準を組織で作成することをお勧めします。
5. [ **割り当て]** で、[ **ユーザー、エージェント、またはワークロード ID] を選択します**。
    1. [**含める**&gt;**エージェントを選択**&gt;**ユーザーとして機能するエージェント**&gt;すべてのユーザーとして機能するエージェントを**選択します**]
6. **ターゲット リソース**&gt;**リソース（以前のクラウド アプリ）**&gt;にある**Include**で、**すべてのリソース（以前の「すべてのクラウド アプリ」）**を選択します。
7. **アクセス制御**&gt;**付与**の配下。
    1. **アクセスをブロック**を選択します。
    2. **[選択]**
8. 設定を確認し、 **[ポリシーの有効化]** を **[レポート専用]** に設定します。
9. **[作成]** を選択して、ポリシーを作成します。

## [Microsoft Graph API](#tab/microsoft-graph-api)
Microsoft Graph API を使用して **Block エージェントのユーザー アカウント認証** ポリシーを作成するための JSON の例:

```http
POST https://graph.microsoft.com/beta/identity/conditionalAccess/policies
Content-type: application/json

{
    "displayName": "Block all agent users from accessing resources",
    "conditions": {
        "users": {
            "includeUsers": [
                "AllAgentIdUsers"
            ]
        },
        "applications": {
            "includeApplications": [
                "All"
            ]
        }
    },
    "grantControls": {
        "operator": "AND",
        "builtInControls": [
            "block"
        ]
    },
    "state": "enabledForReportingButNotEnforced"
}
```

---

#### ポリシー 3: エージェントへのユーザーのサインインをブロックする

次の手順は、条件付きアクセス ポリシーを作成して、人間のユーザーから要求されたときにエージェント リソースへのアクセス トークンの発行をブロックするのに役立ちます。 これにより、人間のユーザーはエージェントにサインインすることも、エージェントがその代わりにアクションを実行することもできなくなります。

## [Microsoft Entra 管理センター](#tab/microsoft-entra-admin-center)
1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[条件付きアクセス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator)としてサインインします。
2. **Entra ID**&gt;**Conditional Access**&gt;**Policies** に移動します。
3. **[新しいポリシー]** を選択します。
4. ポリシーの名前を設定してください。 ポリシーの名前に対する意味のある標準を組織で作成することをお勧めします。
5. [ **割り当て]** で、[ **ユーザー、エージェント、またはワークロード ID] を選択します**。
    1. [**含める**] で、[**すべてのユーザー**] を選択します
    2. **[除外]**で、次のようにします。
        1. **[なし]** を選択します
6. **ターゲット リソース**&gt;**リソース (以前のクラウド アプリ)**&gt;**で** **すべてのエージェント リソース**を選択します。
7. **アクセス制御**&gt;**付与**の配下。
    1. **[ブロック]** を選択します。
    2. **[選択]**
8. 設定を確認し、 **[ポリシーの有効化]** を **[レポート専用]** に設定します。
9. **[作成]** を選択して、ポリシーを作成します。

## [Microsoft Graph API](#tab/microsoft-graph-api)
Microsoft Graph API を使用した **エージェントへのサインインをブロックする** ポリシー作成用の JSON の例:

```http
POST https://graph.microsoft.com/beta/identity/conditionalAccess/policies
Content-type: application/json

{
    "displayName": "Block all users from accessing agent resources",
    "conditions": {
        "users": {
            "includeUsers": [
                "All"
            ]
        },
        "applications": {
            "includeApplications": [
                "AllAgentIdResources"
            ],
            "excludeApplications": []
        }
    },
    "grantControls": {
        "operator": "AND",
        "builtInControls": [
            "block"
        ]
    },
    "state": "enabledForReportingButNotEnforced"
}
```

---

### (省略可能)エージェント ID の作成をブロックする

条件付きアクセス ポリシーは、新しく作成されたエージェント ID を含め、テナント内のすべてのエージェント ID の使用を防ぐのに十分です。 テナントでエージェント ID が作成されないようにするには、このセクションの手順に従います。

エージェント ID は、さまざまなチャネルを介してテナントに入ることができます。 詳細については、 [エージェント ID 作成チャネルを](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-id-creation-channels)参照してください。 エージェント ID の作成は、次の方法でブロックできます。

- Microsoft Entra 管理センターおよびその他のMicrosoft Entra エクスペリエンスでのエージェント ID の作成をブロックします。
- 独立系ソフトウェア ベンダー (ISV) からのエージェント ID の取得をブロックします。
- Microsoft製品とサービスによるエージェント ID の作成をブロックします。

#### Microsoft Entra IDでのエージェント ID の作成をブロックする

ユーザーが Microsoft Entra 管理センター やその他のMicrosoft Entra エクスペリエンスでエージェント ID を作成できないようにするには、

1. **エージェント ID 管理者またはエージェント ID** **開発者**の組み込みロールに対する適格またはアクティブな割り当てを削除します。
2. エージェント ID の作成を許可するサービス プリンシパルに付与されている *oauth2PermissionGrants* または *appRoleAssignment* を削除します。 特定のアクセス許可については、次の表を参照してください。

| 許可 | タイプ |
| --- | --- |
| `AgentIdentity.Create.All` | アプリケーションのアクセス許可 |
| `AgentIdentityBlueprint.Create` | 委任されたアクセス許可とアプリケーションアクセス許可 |
| `AgentIdentityBlueprint.ReadWrite.All` | 委任されたアクセス許可とアプリケーションアクセス許可 |
| `AgentIdentityBlueprintPrincipal.Create` | 委任されたアクセス許可とアプリケーションアクセス許可 |
| `AgentIdentityBlueprintPrincipal.ReadWrite.All` | 委任されたアクセス許可とアプリケーションアクセス許可 |
| `AgentIdUser.ReadWrite.IdentityParentedBy` | 委任されたアクセス許可とアプリケーションアクセス許可 |
| `AgentIdUser.ReadWrite.All` | 委任されたアクセス許可とアプリケーションアクセス許可 |
| `User.ReadWrite.All` | 委任された権限とアプリケーション権限。 これらのアクセス許可は、人間のユーザー アカウントを管理するためにも使用できます。 このアクセス許可を削除すると、システムは人間のユーザーを管理するためのアクセス権を失います。 |

これらのアクセス許可の詳細については、 [Microsoft Graph のアクセス許可リファレンスを参照](https://learn.microsoft.com/ja-jp/graph/permissions-reference) してください。

#### ISV からのエージェント ID の取得をブロックする

ユーザーが ISV エージェント ID ブループリントに同意してエージェント ID を作成できないようにするには、Microsoft Entra [settings を使用して、アプリケーションに同意するユーザー機能を無効にします](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-user-consent)。 アプリケーションに同意を付与する機能にも影響を与えずに、ユーザーがエージェント ID に同意を許可できないようにする方法はありません。 ユーザーの同意を無効にすることは広範であり、ユーザーの同意フローに依存する正当な非エージェント SaaS アプリのオンボードや、既存の非エージェント アプリへのアクセス許可の付与もブロックされます。

この影響が大きすぎる場合は、ユーザーの同意を有効のままにし、代わりに 条件付きアクセス ブロック ポリシー に依存して、承認されていない ISV エージェント ID のトークンを防ぎます。

#### Microsoft製品とサービスによるエージェント ID の作成をブロックする

Microsoft製品とサービスがテナントにエージェント ID を作成できないようにするには、各Microsoft製品で使用可能な設定を使用する必要があります。

##### Security Copilot

Security Copilotによってエージェント ID の作成を無効にするには、すべてのセキュリティ コンピューティング ユニット (SCU) 容量を削除してSecurity Copilotをシャットダウンします。 これにより、エージェントと Security Copilot 自体の両方がブロックされます。 詳細については、 [Security Copilot のドキュメントを参照してください](https://learn.microsoft.com/ja-jp/copilot/security/)。 次のロールを持つユーザーは、SCU 容量を作成することで、Security Copilot を有効に戻すことができます。

- 請求管理者
- Microsoft Entra コンプライアンス管理者
- グローバル管理者
- Intune 管理者
- セキュリティ管理者
- Purview コンプライアンス管理者
- Purview データ ガバナンス管理者
- Purview Organization Management。

Security Copilot の使用を有効にし、エージェントの作成をブロックするには、ブロックするエージェントの種類に応じて次の方法を使用できます。

- Microsoft エージェント (Microsoft Entra 条件付きアクセス エージェントなど) をブロックするには、関連するロールを持つユーザーに、各エージェントを有効にしないように要求します。 現在エージェントを有効にできるロールは次のとおりです。
    - セキュリティ管理者
    - アイデンティティガバナンス管理者
    - ライフサイクル ワークフロー管理者
    - セキュリティ コパイロット 貢献者
- サード パーティのエージェント (Microsoft が所有していないエージェント) をブロックするには、Security Copilot ワークスペースの所有者/共同作成者ロールからすべてのユーザーを削除します。

##### Copilot Studio

Copilot Studioの使用とエージェント ID の作成を無効にするには、ライセンス、RBAC、またはデータ ポリシーを使用してエージェントの作成を制限できます。

- ライセンス：
    - ユーザーが Copilot Studio の無料試用版にサインアップできないようにします。
    - Copilot Studio ライセンスをユーザーに割り当てないでください。
- RBAC:
    - ユーザーが無料試用版にサインアップできないようにします。これにより、試用版環境が作成されなくなります。
    - Copilot Studio 環境を作成するには、Power Platform 管理者ロールが必要です。 環境へのアクセスと、新しい環境を作成する機能を削除します。
- データ ポリシー:
    - エージェントが公開されないようにポリシーを適用して、誰もエージェントとチャットできないようにします。 これにより、エージェントの作成はブロック **されません** 。

[データ ポリシーの使用を推奨](https://learn.microsoft.com/ja-jp/microsoft-copilot-studio/security-faq#can-i-disable-microsoft-copilot-studio-agent-creation-in-my-organization)する詳細については、Copilot Studio のドキュメントを参照してください。

##### Azure AI Foundry

エージェント ID の作成を無効にし、ユーザーがAzure AI Foundryでプロジェクトとエージェントを作成できないようにするには、無料試用版または従量課金制を使用してAzureサブスクリプションを作成するユーザー機能を無効にします。 これにより、次の設定が適用されます。

- サブスクリプションを作成できるのは、課金管理者ロールまたはアカウント管理者ロールだけです。
- サブスクリプション内で Foundry プロジェクトを作成できるのは、Azure AI アカウント所有者ロールだけです。
- プロジェクト内で、ユーザーはエージェントを作成するための Azure AI ユーザー ロールを持っている必要があります。

これらのロールをユーザーに割り当てない場合、ユーザーはエージェントまたはエージェント ID を作成できません。

詳細については、 [Azure AI Foundry のドキュメントを参照してください](https://learn.microsoft.com/ja-jp/azure/ai-foundry/concepts/rbac-azure-ai-foundry)。

##### Microsoft Teams

Microsoft Teamsを使用してエージェント ID の作成を無効にするには、Teams 管理センターの設定を使用します。

- ユーザーが Teams にアプリやエージェントを追加できないようにします。
- Microsoft アプリ、サード パーティ製アプリ、またはカスタム アプリを使用してピボットします。
- 必要に応じて、特定のユーザー/グループに対して特定のアプリ/エージェントを有効にします。

詳細については、 [Teams 管理センターのドキュメントを参照してください](https://learn.microsoft.com/ja-jp/microsoftteams/manage-apps)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/discovered-agents"} -->
## 検出されたエージェントのエージェント ID (プレビュー)

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/discovered-agents
- Summary: Microsoft Defender と Microsoft Agent 365 に接続されたプラットフォームが AI エージェントを検出する方法と、識別子によってサポートされている種類のエージェントに対する可視性とランタイム ガバナンスを実現する方法について説明します。

組織が大規模に AI エージェントをデプロイすると、エージェントは従業員のデバイスとサードパーティのクラウド プラットフォームで動作します。 Microsoft Entra エージェント IDにオンボードしたものもあれば、オンボードしていないものもあります。 管理者は、これらのエージェントを監視して管理する必要があります。

Microsoft Defenderはローカル エージェントを検出し、Microsoft Agent 365 は接続されたプラットフォームを介してクラウド エージェントを検出して特定します。 Microsoft Entraは、[サポートされているエージェントの種類と検出シナリオに対してエージェント識別子を](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-support-matrix#ai-agent-discovery-support)割り当てます。 この記事では、検出されたエージェントの概要、エージェント識別子を取得するタイミング、および識別子が可能にするガバナンスについて説明します。

Note

検出されたエージェントのエージェント識別子は現在プレビュー段階です。 機能とサポートされているプラットフォームは、一般公開前に変更される可能性があります。

現在、ローカル エージェント識別子の対象範囲は、Microsoft Entra に参加しているデバイスでサポートされているエージェントの種類に制限されています。 Microsoft Defenderによって検出されたすべてのエージェントに、まだMicrosoft Entraエージェント識別子が付与されているわけではありません。

### 検出されたエージェントとは何ですか?

AI エージェントは、従業員のデバイスや、アマゾン ウェブ サービス (AWS) や Google Cloud などのサードパーティのクラウド プラットフォームなど、多くの場所で実行されます。 これらのエージェントの一部は、Microsoft Agent 365 SDK など、既存のパスを介してMicrosoft Entraにオンボードされていません。 代わりに、ある個人の資格情報を使用して、SharePoint Online などの Microsoft Entra で保護されたリソースにアクセスすることがあります。 または、API キー、サービス アカウント、または別のクラウド プロバイダーの ID を使用して、Microsoft Entraと統合されていないリソースにアクセスすることもできます。

*検出されたエージェント*は、[Microsoft Defender detection](https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents)または[Microsoft Agent 365 connected platforms](https://learn.microsoft.com/ja-jp/microsoft-agent-365/admin/connected-platforms)を通じて見つかった AI エージェントです。 この用語は、エージェントがMicrosoft Entraエージェント ID を持っているかどうかではなく、エージェントがどのように検出されたかを表します。

サポートされているエージェントの種類および検出シナリオについては、Microsoft Entraは安定した一意のエージェント識別子を自動的に割り当てます。 検出だけでは、識別子が割り当てられるという保証はありません。 ローカル エージェントの場合、識別子の割り当てには現在、Microsoft Entra に参加しているデバイスでサポートされているエージェントの種類が必要です。

識別子は ID ではなく、エージェントはそれをサインインに使用しません。 Microsoft Security製品は、同じエージェントを一貫して認識するためにこれを使用します。 サポートされている検出シナリオで識別子を受け取るために、エージェントのコードまたは構成を変更する必要はありません。

### 検出されたエージェントにエージェント識別子が必要なのはなぜですか?

Microsoft エージェント 365 では、ローカルおよびサード パーティのクラウド エージェントが **すべてのエージェント** ビューに表示され、そのアクティビティを確認できます。 可視性とは、ガバナンスが開始される場所ですが、それが終了する場所ではありません。 リスクを軽減し、一貫したゼロ トラスト制御を適用するには、エージェントの実行中に実行できる操作を制御する必要もあります。

Microsoft Entra エージェント IDにエージェントをオンボードするには、[Microsoft Agent 365 SDK](https://learn.microsoft.com/ja-jp/microsoft-agent-365/developer/) または [Microsoft Entra ID Auth SDK (サイドカー)](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/installation) を使用したビルドなど、開発者の作業が必要です。 組織内で検出されたエージェントの中には、その統合を通過しないものもあります。 サポートされている検出のシナリオでは、エージェント識別子を使用すると、そのオンボーディングを必要とせずにガバナンスを実現できます。

エージェント識別子は、Microsoft Security製品に各エージェントを参照する共通の方法を提供します。 サポートされているシナリオでは、次のことができます。

- 個人ではなく、活動とリスクを特定のエージェントに帰属させます。
- エージェント レベルで監査を行い、エージェントが実行したアクション、実行日時、およびリソースを追跡できるようにします。
- リスクベースの条件付きアクセスやネットワーク制御などのランタイム ポリシーをエージェントに適用します。
- Microsoft Agent 365 内の 1 か所から、Microsoft Entra エージェント ID の有無にかかわらず、エージェントを管理します。

識別子だけでは、すべてのガバナンス制御が有効になるわけではありません。 使用可能な制御は、エージェントのプラットフォーム、リソースへのアクセス方法、構成する検出および適用製品によって異なります。

### エージェントがどのように検出され、識別子が割り当てられるのか？

エージェントの検出方法は、エージェントの実行場所によって異なります。 ローカル エージェントは、Microsoft Defender for Endpointによって検出されます。 クラウド エージェントは、Microsoft Agent 365 が接続されたプラットフォームを介してインポートするときに検出されます。

Microsoft Entraは、サポートされているエージェントの種類と検出シナリオに対してのみ識別子を自動的に割り当てます。 ローカル エージェントの場合、現在の対象範囲は、Microsoft Entra 参加済みデバイスで[サポートされているエージェントの種類](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-support-matrix#ai-agent-discovery-support)に制限されます。

| エージェントの種類 | これを実行しています。 | どのように検出されるか |
| --- | --- | --- |
| ローカル エージェント | マネージド Windows デバイス上で、デスクトップ アプリなど。 | Microsoft Defender for Endpoint |
| サードパーティのクラウド エージェント | Amazon Bedrock や Google Cloud などのサードパーティのクラウド プラットフォーム。 | Microsoft Agent 365 接続プラットフォーム。 |

#### ローカル エージェント

ローカル エージェントは、ユーザーのデバイスで直接実行されます。 Microsoft Defender for Endpointは、マネージド デバイスで実行されている AI エージェントを検出し、エージェント インベントリに追加します。 Microsoft Entra参加済みデバイスでサポートされているエージェントの種類の場合、Microsoft Entraは、エージェント インスタンス、デバイス、およびそれを実行するユーザーに関連付けられている識別子を割り当てます。 Defender によって検出されたすべてのエージェントに、まだ識別子があるわけではありません。

たとえば、Contoso の従業員である Sarah は、マネージド Microsoft Entra参加済みのノート PC でサポートされているGitHub Copilot インスタンスを実行します。 Microsoft Entraは、そのデバイス上のそのインスタンスに、Sarah に対するエージェント識別子を割り当てます。 そのインスタンスを介して実行されるエージェントは、同じ識別子を使用します。

#### サード パーティのクラウド エージェント

サードパーティのクラウド エージェントは、Microsoft外のプラットフォームで構築およびホストされます。 接続されたプラットフォーム エクスペリエンスを介してサポートされているプラットフォームを Microsoft Agent 365 に接続すると、Microsoft Agent 365 はそのプラットフォームのエージェントをエージェント インベントリにインポートします。 この検出では、セキュリティシグナルではなく、接続されたプラットフォーム統合が使用されます。 サポートされているクラウド エージェントの種類の場合、Microsoft Entraはソース プラットフォーム上のエージェントの元の識別子にリンクされた識別子を割り当てます。そのため、同じエージェントが一貫して認識されます。

### エージェント識別子でできること

エージェント識別子を使用すると、Microsoft Security製品はエージェントの実行中にエージェント固有のポリシーを適用できます。 次の表は、識別子を持つサポートされているエージェントの種類に関するプレビューのランタイム ガバナンス シナリオをまとめたものです。 検出だけでは、これらのコントロールは有効になりません。

| エージェントの種類 | Scenario | ランタイムガバナンス |
| --- | --- | --- |
| ローカル エージェント | ユーザーの資格情報を使用してMicrosoft Entra保護されたリソースにアクセスします。 | リスクベースの条件付きアクセス。 |
| ローカル エージェント | Microsoft Entraと統合されていないリソースにアクセスします。 | Global Secure Access と条件付きアクセスの動的制御 (現在、プライベート プレビュー段階)。 |
| Amazon Bedrock エージェント | Microsoft Entraと統合されていないリソースにアクセスします。 | Global Secure Access (現在、プライベート プレビュー段階)。 |
| 他のサードパーティ プラットフォーム上のエージェント | 任意のアクセス シナリオ。 | まだ使用できません。 |

#### ローカル エージェント ランタイムのガバナンス

エージェント識別子を持つMicrosoft Entra参加済みデバイスでサポートされているローカル エージェントの種類の場合、リソースがMicrosoft Entraに統合されているかどうかによって強制が異なります。

##### ユーザー資格情報を使用してMicrosoft Entraで保護されたリソースにアクセスする

このシナリオでは、サポートされているローカル エージェントに識別子が割り当てられている必要があります。 また、使用可能な制御は、認証フロー、ターゲット リソース、およびそれらを適用する製品の構成によっても異なります。 識別子だけでは、これらのコントロールは有効になりません。

Note

このシナリオは現在、GitHub Copilotとクロードでサポートされています。

コーディング アシスタントなどのローカル エージェントは、多くの場合、ユーザーとしてサインインして、SharePoint Online などのリソースにアクセスします。 エージェント識別子がない場合、エージェントの要求はユーザー自身のアクティビティのようになります。

エージェント識別子を使用すると、Microsoft Entraは、検出されたエージェントからのサインインを認識し、結果のアクセス トークンにエージェントとしてタグを付けます。 サポートされているシナリオでは、このタグを使用すると次のことができます。

- リスクベースの条件付きアクセスを適用します。
- エージェントにデータ損失防止 (DLP) コントロールを適用して、ユーザーがアクセスを許可されている機密データを共有または移動できないようにします。
- 他のアプリからユーザーをサインアウトせずにエージェントをブロックすることで、エージェントのリスクに対応します。
- どのアクティビティがエージェント由来で、どのアクティビティがユーザー由来であるかをサインイン ログで確認します。

エージェントを対象とするポリシーは、エージェントのアクティビティにのみ適用されます。 ユーザー自身のアクセス権は変更されません。

エージェント アクセス ポリシーの背景については、「[エージェントの条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/agent-id)」を参照してください。

##### Microsoft Entraと統合されていないリソースへのアクセス

ローカル エージェントは、サード パーティのサービスとしてのソフトウェア (SaaS) アプリやパブリック API など、Microsoft Entraが保護していないリソースにもアクセスします。 この場合、適用はネットワーク上で行われます。

デバイス上のGlobal Secure Access クライアントは、検出されたエージェントからのトラフィックを識別します。 その後、グローバル セキュア アクセスは、トラフィックの許可、ブロック、検査など、そのエージェントに対して定義したネットワーク ポリシーを適用します。 条件付きアクセスの動的制御 (現在プライベート プレビュー段階) と組み合わせることで、これらのポリシーはエージェントのリスク レベルに適応するため、リスクの高いエージェントを自動的に制限できます。

ネットワーク アクセス制御の背景については、[Global Secure Access によるユニバーサル条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/global-secure-access/concept-universal-conditional-access)に関するページを参照してください。

#### サード パーティのクラウド エージェント ランタイム ガバナンス

サードパーティのクラウド エージェントのランタイム ガバナンスは、接続されているプラットフォームによって異なります。

##### Amazon Bedrock エージェントのランタイム ガバナンス

Amazon Bedrock 上に構築されたエージェントは、Microsoft Entraと統合されていない外部サービスとリソースを呼び出す場合があります。 接続されたプラットフォーム エクスペリエンスを使用して Amazon Bedrock を Microsoft Agent 365 に接続すると、サポートされている種類のインポートされたエージェントはエージェント識別子を取得します。 Global Secure Access AI Connector (現在プライベート プレビュー段階) では、この識別子を使用してエージェントのトラフィックを認識し、実行時にネットワーク ポリシーを適用します。

エージェントのネットワーク制御の背景については、[エージェント向け Secure Web and AI Gateway](https://learn.microsoft.com/ja-jp/entra/global-secure-access/concept-secure-web-ai-gateway-agents)を参照してください。

##### その他のサード パーティ製クラウド プラットフォーム

接続されたプラットフォームから検出されたサポート対象のエージェントの種類に対して、Microsoft Entraはエージェント識別子を割り当てます。 この識別子は、ランタイム ガバナンスの基礎を築きます。 Amazon Bedrock 以外のプラットフォームでは、ランタイム ポリシーの強制適用はまだ使用できません。

### ライセンス要件

検出とガバナンスの機能には、適用可能なMicrosoft製品ライセンスが必要です。 エージェント識別子は、Microsoft Defender、Microsoft Agent 365、条件付きアクセス、またはグローバル セキュリティで保護されたアクセスのライセンス要件に代わることはありません。

Microsoft Entra エージェント IDは、エージェント ID とエージェント ID ブループリントを作成および管理するためのプラットフォームを提供する、Microsoft Entra内の製品です。 エージェント ID は、すべてのMicrosoft Entraユーザーが使用できます。

[Microsoft Agent 365](https://learn.microsoft.com/ja-jp/microsoft-agent-365/overview) を使用すると、エージェントはMicrosoft 365サービスとエンタープライズ ワークフロー全体で動作できます。これには、ユーザーごとに **Microsoft Agent 365** ライセンスが必要です。 価格の詳細については、「[Microsoft Agent 365 のプランと価格](https://www.microsoft.com/microsoft-agent-365#plans-and-pricing)を参照してください。

Microsoftセキュリティ機能をエージェントに拡張するには、Microsoft 365 E7 が必要です。 エージェント 365 は Microsoft 365 E7 に含まれており、Microsoft E5/A5/Business Premium (または Microsoft Defender スイート + Microsoft Purview スイート) のアドオンとして使用できます。 詳細については、 [最新の Agent 365 製品条項を参照してください](https://www.microsoft.com/licensing/terms/productoffering/Agent365/EAEAS#clause-2755-h3-1)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/error-codes"} -->
## Microsoft エージェント ID プラットフォーム エラー コード

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/error-codes
- Summary: エージェント ID、エージェント ブループリント、およびエージェント ID のエラー コードについて説明します。

この記事では、エージェント ID オブジェクトのMicrosoft Graphエラーについて説明します。 OAuth サインイン エラーとローカル ツールエラーでは異なる診断が使用されるため、ディレクトリ オブジェクトやそのアクセス許可を変更する前に以下のルートを使用してください。

### 障害が発生しているレイヤーを特定する

| Failure | ここから始める |
| --- | --- |
| ローカル ブラウザー、WAM、または Microsoft Graph サインイン コンテキストの欠落。 | [管理クライアントのサインイン](https://learn.microsoft.com/ja-jp/entra/agent-id/create-single-instance-agent#set-up-the-management-client)。 空の `Get-MgContext` は認証に成功しません。 |
| `AADSTS` を含む OAuth 応答、またはトークン取得の失敗。 | [Microsoft ID プラットフォーム エラー コード](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes). テナント、クライアント ID、対象ユーザー、およびそのシナリオで必要な同意を確認してください。 |
| オブジェクトのプロビジョニングまたは更新中の Microsoft Graph HTTP エラー。 | この記事の表および[Microsoft Graph のエラー応答](https://learn.microsoft.com/ja-jp/graph/errors)。 |
| API は、トークンの取得後に `401` または `403` を返します。 | API のトークンの検証と承認の要件。 トークン要求が成功したからといって、その対象ユーザー、スコープ、ロール、またはリソース アクセスが API 操作と一致していることの証明にはなりません。 |

失敗した Graph 要求の場合は、HTTP 状態、 `error.code`、 `error.message`、要求タイムスタンプ、および `request-id` 応答ヘッダーを保持します。 失敗した操作とテナントを記録しますが、サポート要求にトークン、シークレット、秘密キーは含めないでください。 再試行する前に [、オブジェクト ID とクライアント ID を](https://learn.microsoft.com/ja-jp/entra/agent-id/key-concepts#record-the-identifiers-for-your-scenario) 区別します。 すべての `403` を伝達遅延として扱ったり、拒否の原因を診断せずに広範なアクセス許可を付与したりしないでください。

### アプリケーションでのエラー コードの処理

[OAuth2.0 仕様](https://tools.ietf.org/html/rfc6749#section-5.2)では、エラー応答の`error`部分を使用して認証中にエラーを処理する方法に関するガイダンスが提供されます。 エラー コードの処理と可能な`error` フィールド値の詳細については、[Microsoft ID プラットフォーム および OAuth 2.0 エラー コードのドキュメント](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes#handling-error-codes-in-your-application)を参照してください。

### クォータと制限エラー

これらのエラーは、テナント クォータまたはエージェント ID ブループリントまたはエージェント ID の最大数を超えた場合に発生します。

| エラー コード | 説明 |
| --- | --- |
| `Agent_Directory_QuotaExceeded` | エージェント ID ブループリントまたはエージェント ID がリソース クォータ (既定では、テナント全体のリソース クォータの 80%) に達しました。 このエラーは、ディレクトリ オブジェクトの合計使用量が個別の作成しきい値 (既定では 95%) に達した場合にも発生します。 さらに作成するには、関連する使用量を減らすか、より高いディレクトリ オブジェクト クォータを要求してください。 |
| `AgentBlueprint_LimitExceeded` | アクティブなアイテムや論理的に削除されたアイテムを含め、許可されているエージェント ID ブループリントの最大数に達しました。 さらに作成するには、不要なブループリントを完全に削除する必要があります。 |
| `AgentIdentity_LimitExceeded` | アクティブなエントリや論理的に削除されたエントリを含め、許可されているエージェント ID の最大数に達しました。 さらに追加するには、不要なエージェント ID を完全に削除する必要があります。 |

### エージェント ID ブループリント エラー

これらのエラーは、エージェント ID ブループリントでサポートされていないプロパティまたは API バージョンが要求に含まれている場合に発生します。

| エラー コード | 説明 |
| --- | --- |
| `AgentBlueprint_IncompatibleProperty` | 要求で指定されたプロパティは、エージェント ID ブループリントと互換性がありません。設定できません。 |
| `AgentBlueprint_IncompatibleProperty_NullPropertyName` | 要求内のプロパティはエージェント ID ブループリントと互換性がありません。設定できません。 |
| `AgentBlueprint_NotSupportedOnApiVersion` | エージェント ID ブループリントは、この要求で使用される API バージョンではサポートされていません。 |

### エージェント ID ブループリントの主要なエラー

これらのエラーは、エージェント ID ブループリント プリンシパルがサポートしていないプロパティ、API バージョン、または親リソースが要求に含まれている場合に発生します。

| エラー コード | 説明 |
| --- | --- |
| `AgentBlueprintPrincipal_AgentIdentity_IncompatibleProperty` | 要求で指定されたプロパティはエージェント ID と互換性がありません。設定できません。 |
| `AgentBlueprintPrincipal_IncompatibleProperty` | 要求で指定されたプロパティは、エージェント ID ブループリント プリンシパルと互換性がありません。設定できません。 |
| `AgentBlueprintPrincipal_NotSupportedOnApiVersion` | エージェント ID ブループリント プリンシパルは、この要求で使用される API バージョンではサポートされていません。 |
| `AgentBlueprintPrincipal_RequireAgentBlueprint` | エージェント ID ブループリント プリンシパルは、エージェント ブループリントに対してのみ作成できます。 |

### エージェント ID エラー

これらのエラーは、要求が不足しているブループリント プリンシパル、互換性のない親の種類、またはエージェント ID のサポートされていない資格情報または API バージョンを参照している場合に発生します。

| エラー コード | 説明 |
| --- | --- |
| `AgentIdentity_AgentBlueprintPrincipalDoesNotExist` | フリートの場合は、 [ブループリント プリンシパルを作成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#create-an-agent-blueprint-principal) し、その `appId` がブループリントと一致することを確認します。 単一インスタンス エージェントの場合は、プリンシパルを作成しないでください。では、ブループリント オブジェクト ID を参照する [単一インスタンス プロビジョニング要求](https://learn.microsoft.com/ja-jp/entra/agent-id/create-single-instance-agent#provision-the-agent-identity)を使用します。 |
| `AgentIdentity_CredentialsNotSupported` | エージェント ID では資格情報はサポートされていません。 すべての資格情報をエージェント ID ブループリントに追加する必要があります。 |
| `AgentIdentity_IncompatibleParentType` | 指定されたアプリケーション (AppId) がエージェント ブループリントではありません。 *AgentIdentityBlueprintId* は、有効なエージェント ID ブループリントの *AppId* に設定する必要があります。 |
| `AgentIdentity_NotSupportedOnApiVersion` | エージェント ID は、この要求で使用される API バージョンではサポートされていません。 |

### エージェント ID の作成エラー

これらのエラーは、呼び出し元プリンシパルが要求されたエージェント ID の作成を許可されていない場合に発生します。

| エラー コード | 説明 |
| --- | --- |
| `Error_AgentBlueprintCannotCreateAssociatedIdentity` | エージェント ID ブループリントでは、別のエージェント ID ブループリントに関連付けられているエージェント ID を作成できません。 このエージェント ID を作成するには、エージェント ID に関連付けられているエージェント ID ブループリントを使用するか、エージェント ID を作成するために必要なロール/アクセス許可を持つ別のプリンシパルで操作を実行します。 |
| `Error_AgentIdentitiesCreatingAgentIdentitiesNotAllowed` | エージェント ID は、他のエージェント ID を作成できません。 エージェント ID を作成するには、関連付けられているエージェント ID ブループリント プリンシパルまたは非エージェント ブループリント サービス プリンシパルを、必要なアクセス許可と共に使用します。 |
| `Error_AgentIdentitySelfCreateRequired` | アプリケーションは、エージェント ID を自身の下にのみ作成できます。 指定された *AgentIdentityBlueprintId* が、呼び出し元アプリケーションの *AppId と*一致しません。 |

### ヘルプを取得する

ご質問がある場合、またはお探しの内容が見つからない場合は、「 [開発者向けのサポートとヘルプ オプション](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-support-help-options) 」を参照して、ヘルプを受けるその他の方法について学習してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/faq"} -->
## Microsoft Entra エージェント IDについてよく寄せられる質問 (FAQ)

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/faq
- Summary: Microsoft Entra エージェント IDとMicrosoft Entra エージェント ID プラットフォームに関する一般的な質問と回答。

Microsoft Entra エージェント ID は、Microsoft Entra 機能を AI エージェントに拡張する ID とセキュリティ フレームワークです。 組織が支援型、自律型、ユーザー型のエージェントをデプロイする場合、これらの非人間的な ID を認証、承認、管理、保護するための専用の ID コンストラクトが必要です。 Microsoft Entra エージェント ID は、エンタープライズ規模でエージェント ID を管理するための統合プラットフォームを提供することで、これらのニーズに対応します。

### エージェント ID とブループリント

#### エージェント ID のみを返すように Microsoft Graph API クエリをフィルター処理するにはどうすればよいですか?

Microsoft Graph `/ownedObjects`、`/deletedItems`、`/owners` などのエージェント ID を含むリレーションシップをサポートする API では、エンティティの種類によるフィルター処理はサポートされていません。 既存の API を使用し、 `odata.type` プロパティを使用してクライアント側で結果をフィルター処理して、応答内のエージェント ID オブジェクトを識別します。

#### エージェント ID またはブループリントが削除されると、エージェントのユーザー アカウントはどうなりますか?

ブループリントまたはそのブループリント プリンシパルを削除すると、子エージェント ID とその専用ユーザー アカウントの非同期カスケード クリーンアップが開始されます。 これらは、30 日間の復旧期間を含む論理的な削除です。 [エージェント ID の削除](https://learn.microsoft.com/ja-jp/entra/agent-id/concept-agent-identity-deletion)と[エージェント ID オブジェクトの削除と復元に関する記事を](https://learn.microsoft.com/ja-jp/entra/agent-id/howto-delete-agent-identity)参照してください。

1 つの子エージェント ID を削除すると、その親ブループリントを削除するのと同じ連鎖動作があると想定しないでください。 ペアのユーザー アカウントを個別に確認します。 アカウントが残っていて不要になった場合は、 [エージェントユーザーの削除手順](https://learn.microsoft.com/ja-jp/entra/agent-id/create-delete-agent-user-account)に従います。

#### エージェント ID オブジェクトを作成するときに、Microsoft の順次Graph API要求が失敗する理由

Microsoft Graph API を使用してエージェント ID オブジェクトを連続して作成すると、`400 Bad Request: Object with id {id} not found` などのエラーで要求が失敗する可能性があります。 この動作をトリガーする一般的なシーケンスは次のとおりです。

- エージェント ID ブループリントを作成した後、すぐにブループリント プリンシパルを作成します。
- ブループリント プリンシパルを作成した後、すぐにブループリントを使用してエージェント ID を作成します。
- エージェント ID を作成した後、すぐにエージェントのユーザー アカウントを作成します。

これらのエラーは、アプリ専用のアクセス許可を使用する場合に一般的です。 委任されたアクセス許可を可能な限り使用し、指数バックオフを含む再試行ロジックを要求に追加します。

#### テナントあたりのエージェント ID ブループリントの数に制限はありますか?

エージェント ID ブループリントには、次の制限が適用されます。

- アプリ専用のアクセス許可を使用するMicrosoft以外の管理プラットフォームは、ブループリントあたり 250 個のエージェント ID に制限されます。 委任された呼び出しとMicrosoft所有プラットフォーム (Foundry、Copilot Studio) は、この上限の対象になりません。
- 管理者以外のユーザーは、Microsoft Entra IDで既存の 250 個の所有オブジェクトの制限を受けます。これは、すべてのMicrosoft Entraリソースの種類に適用されます。
- 既定では、ブループリントはテナントの全体的なリソース クォータの 80% 以下を占めることができます。 詳細については、**Microsoft Entra サービスの制限事項**の[リソース](https://learn.microsoft.com/ja-jp/entra/identity/users/directory-service-limits-restrictions)行を参照してください。

#### 管理者がテナントでエージェント ID ブループリントを承認するタイミングを確認するにはどうすればよいですか?

エージェント ID ブループリントの承認のための組み込みの通知メカニズムはありません。 テナント管理者がエージェントのエージェント ID ブループリントを作成または承認した場合、Microsoft EntraまたはMicrosoft Graphを通じて通知されません。

ブループリントが特定のテナントで承認されているかどうかを確認するには、アプリケーションに関連付けられているブループリント プリンシパル オブジェクトについて Microsoft Graph APIにクエリを実行します。 管理者がまだブループリントを承認していない場合、クエリはそのテナントの結果を返しません。

#### Microsoft Entra 管理センター内のエージェント ID オブジェクトを削除または復元できますか?

No. エージェント ID オブジェクトの削除と復元は、Microsoft Entra 管理センターではサポートされていません。 代わりに、Microsoft Graph API または Microsoft Entra PowerShell を使用してください。

#### 完全に削除されたエージェント ID を回復できますか?

No. 完全に削除されたオブジェクトは復元できません。 論理的に削除されたオブジェクトは、30 日以内に復元できます。そのウィンドウの後、完全な削除は自動的に行われ、元に戻すことはできません。

#### エージェント ID ブループリント プリンシパルを完全に削除して、すぐにクォータを解放することはできますか?

No. エージェント ID ブループリント プリンシパルの完全な削除はブロックされます。 使用するクォータを解放するには、30 日間の保有期間が期限切れになるまで待ちます。

### ロール、アクセス許可、およびグループ

#### 管理単位にエージェント ID を追加できますか?

エージェント ID、エージェント ID ブループリント、およびエージェント ID ブループリント プリンシパルを管理単位に追加することはできません。 エージェント ID の `owners` プロパティを使用して、特定のオブジェクトを管理できるユーザーを制限します。

#### エージェントのユーザー アカウントの写真を更新できますか?

*エージェント ID 管理者*ロールには、エージェントのユーザー アカウントの写真を更新するアクセス許可がありません。 このタスクには *ユーザー管理者* ロールを使用します。

#### 動的グループを使用してエージェントのユーザー アカウントを管理できますか?

エージェントのユーザー アカウントは、動的グループを含むMicrosoft Entra グループに追加でき、それらのグループに付与されたアクセス権を継承できます。

#### エージェント ID に割り当てることができないMicrosoft Entraロールとグループはどれですか?

高い特権を持つディレクトリ ロールは、グローバル管理者、特権ロール管理者、ユーザー管理者などのエージェント ID に対してブロックされます。 割り当てることができるのは、閲覧者ロールなどの低い特権のロールのみです。 エージェント ID をロール割り当て可能なグループのメンバーにすることはできません。

### 認証と同意

#### エージェント ID はシングル サインオン (SSO) を使用して Web アプリにサインインできますか?

エージェント ID は、Microsoft Entra IDサインイン ページにサインインできません。つまり、OpenID Connect または SAML プロトコルでシングル サインオンを使用することはできません。 利用可能なウェブAPIを利用して、エージェントを職場のアプリやサービスと統合しましょう。

#### 管理者の同意ワークフローは、Microsoft Entra エージェント IDアクセス許可要求に対して機能しますか?

Microsoft Entra ID [admin 同意ワークフロー](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-admin-consent-workflow)は、エージェント ID によって要求されたアクセス許可に対して正しく機能しません。 ユーザーは、Microsoft Entra テナント管理者に連絡して、エージェント ID に直接アクセス許可を付与するよう要求する必要があります。

#### ユーザーの同意がリスクベースのステップアップによってブロックされた場合はどうすればよいですか?

エージェント ID の同意フローには、リスクベースのステップアップが適用されます。 ユーザーの同意がブロックされている場合、回避策はありません。 ユーザーは、同意を続行する前にフラグ付きリスクを解決する必要があります。

#### 管理者は、エージェントの高い特権Microsoft Graphアクセス許可に同意できますか?

No. `Application.ReadWrite.All`、`RoleManagement.ReadWrite.All`、`User.ReadWrite.All`、`Directory.AccessAsUser.All`など、一連のリスクの高いMicrosoft Graphアクセス許可はエージェントに対してブロックされ、Microsoft GraphまたはMicrosoft Entra 管理センターを通じて付与することはできません。 これらのアクセス許可の要求は拒否されます。 エージェントは引き続き、ユーザーまたは管理者が同意する、より低い特権のスコープ付きアクセス許可を受け取ることができます。

### 監視とログ

#### 監査ログでエージェント ID アクティビティを識別するにはどうすればよいですか?

監査ログでは、既定では、エージェント ID と他のMicrosoft Entra ID の種類は区別されません。

- エージェント ID、ブループリント、ブループリント プリンシパルに対する操作は、 *ApplicationManagement* カテゴリに記録されます。
- エージェントのユーザー アカウントに対する操作は、 *ユーザー管理* カテゴリに記録されます。
- エージェント ID によって開始される操作は、サービス プリンシパルとして表示されます。
- エージェントのユーザー アカウントによって開始された操作は、ユーザーとして表示されます。

エージェント ID 関連のアクティビティを識別するには、監査ログのオブジェクト ID を使用してMicrosoft Graphクエリを実行し、エンティティの種類を決定します。 サインイン ログの関連付け ID を使用して、アクティビティに関係するアクターまたはサブジェクトの ID を特定することもできます。

#### Microsoft Graph アクティビティ ログでエージェント ID を識別するにはどうすればよいですか?

Microsoft Graphアクティビティ ログでは、現在、エージェント ID が他の ID の種類と分離されていません。

- エージェントのアイデンティティからのリクエストはアプリケーションとしてログされ、エージェントのアイデンティティは *appID* の列に含まれています。
- エージェントのユーザー アカウントからの要求は、 *UserID* 列のエージェント ユーザー ID を持つユーザーとしてログに記録されます。

Microsoft Entraサインイン ログと結合して、エンティティの種類を決定します。

### 開発リソース

#### Microsoft Entra エージェント IDシナリオで使用できる SDK またはライブラリはありますか?

使用する SDK は、シナリオによって異なります。

まず、プラットフォーム、言語、ホスティング モデルの [統合パスを選択](https://learn.microsoft.com/ja-jp/entra/agent-id/choose-agent-integration-path) します。 API を呼び出すためだけにフリートまたは専用のエージェント ユーザー アカウントは必要ありません。

クラウド ASP.NET Core エージェントの場合は、「[クラウド チュートリアル](https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-custom)」に記載されている標準の Microsoft.Identity.Web API を使用します。 フリートを使用するホスティング プラットフォームの場合は、「[フリート チュートリアル](https://learn.microsoft.com/ja-jp/entra/agent-id/plan-agent-fleet)」に記載されている Microsoft.Identity.Web.AgentIdentities と明示的な子 ID の選択を使用します。 ローカル パブリック クライアントの場合は、クライアント資格情報なしで [MSAL](https://learn.microsoft.com/ja-jp/entra/agent-id/authenticate-local-agent) を使用します。

Microsoft Entra ID認証 SDK (サイドカー) は、アプリケーションと共に実行されるコンテナー化された Web サービスとして、Microsoft Entra認証とトークン管理機能を提供します。 エージェントがコンテナー化された環境 (Kubernetes、Docker、Azure コンテナー サービスなど) で実行されている場合、またはエージェントが.NETに組み込まれていないときに、言語に依存しない HTTP インターフェイスが必要な場合に使用します。 .NET アプリケーションの場合は、Microsoft。Identity.Web では、同等のインプロセス統合が提供されます。 詳細については、「[Microsoft Entra ID認証 SDK (サイドカー)](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/overview)」を参照してください。

Microsoft Graph API は、他のオプションがシナリオに合わない場合にエージェント ID 管理を提供します。 詳細については、「エージェント ID ブループリントの[Microsoft Graph API](https://learn.microsoft.com/ja-jp/graph/api/resources/agentidentityblueprint)」を参照してください。

Microsoft 365 チャネルとサービスが必要なエージェントについては、[Microsoft Agent 365 開発者向けドキュメントを参照してください](https://learn.microsoft.com/ja-jp/microsoft-agent-365/developer/)。 そのプロビジョニングとランタイム統合は、Auth SDK サイドカーとは別です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/govern-agent-access-azure-postgresql"} -->
## Azure Database for PostgreSQL フレキシブル サーバー内のデータへのエージェント アクセスを管理する

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/govern-agent-access-azure-postgresql
- Summary: Azure Database for PostgreSQL データベースにアクセスするエージェントに対して、Microsoft Entra エージェント ID の ID ガバナンスと条件付きアクセスを使用する方法について説明します。

Microsoft Entra エージェント ID では、エージェント ID とアプリケーションへのアクセスを管理するための一元化されたツール セットが提供されます。 このガイドでは、サンプル アプリケーションである [Azure Database for PostgreSQL](https://azure.microsoft.com/products/postgresql/) 内のデータへのアクセスを必要とする、Microsoft Entra エージェント ID を持つエージェントを管理する方法について説明します。 Azure Database for PostgreSQLは、サービス プリンシパルとエージェント ID の認証と承認のためのMicrosoft Entraと統合されます。 詳細については、[Azure Database for PostgreSQL フレキシブル サーバーでの Microsoft Entra ID 認証の使用](https://learn.microsoft.com/ja-jp/azure/postgresql/security/security-entra-configure)を参照してください。

このチュートリアルでは、AI エージェントが独自の Entra エージェント ID エンティティを使用して認証され、データベースとの対話が承認されるように、Microsoft Entra と Azure Database for PostgreSQL を構成します。 **Microsoft Entraエンタイトルメント管理**アクセス パッケージを構成して、データベース内のテーブルへのアクセスをエージェントに許可するセキュリティ グループ メンバーシップを設定します。 これにより、追加のエージェントは、独自の ID を維持しながら、データベース セキュリティ プリンシパルに変更を加えることなく、このエージェントと同じアクセスを取得できます。

### 前提条件

Microsoft Entra エージェント IDは、エージェント ID とエージェント ID ブループリントを作成および管理するためのプラットフォームを提供する、Microsoft Entra内の製品です。 エージェント ID は、すべてのMicrosoft Entraユーザーが使用できます。

[Microsoft Agent 365](https://learn.microsoft.com/ja-jp/microsoft-agent-365/overview) を使用すると、エージェントは Microsoft 365 サービスおよびエンタープライズ ワークフロー全体にわたって動作できます。そのため、各ユーザーに **Microsoft Agent 365** ライセンスが必要です。 価格の詳細については、「[Microsoft Agent 365 のプランと価格](https://www.microsoft.com/microsoft-agent-365#plans-and-pricing)を参照してください。

Microsoftセキュリティ機能をエージェントに拡張するには、Microsoft 365 E7 が必要です。 エージェント 365 は Microsoft 365 E7 に含まれており、Microsoft E5/A5/Business Premium (または Microsoft Defender スイート + Microsoft Purview スイート) のアドオンとして使用できます。 詳細については、 [最新の Agent 365 製品条項を参照してください](https://www.microsoft.com/licensing/terms/productoffering/Agent365/EAEAS#clause-2755-h3-1)。

Azure サブスクリプション内に Azure Database for PostgreSQL サーバーを用意する必要があり、自分が管理者であるデータベースも必要です。 まだお持ちでない場合は、「[クイック スタート: Azure Database for PostgreSQLフレキシブル サーバーを作成する](https://learn.microsoft.com/ja-jp/azure/postgresql/configure-maintain/quickstart-create-server)」を参照してください。

また、Microsoft Entra エージェント ID を持つエージェントも必要です。

### Architecture

[Image: エージェント、Microsoft Entra コンポーネント、および Azure Database for PostgreSQL の関係を示す図。]

#### 認証のやり取り

エージェントは、2 段階のトークン交換フローを使用して、Microsoft Entra エージェント IDから派生したAzure Database for PostgreSQLの有効期間が短いアクセス トークンを取得します。 エージェントがデータベースを使用する必要がある場合は、

1. エージェントは、ブループリント資格情報とエージェント ID を指定して、エージェント ブループリントとしてMicrosoft Entraに対して認証を行います。
2. エージェントは、Microsoft Entra 認証エンドポイントで、Azure Database スコープのアクセス トークンを取得します。
3. エージェントは、セキュリティ グループ名とそのアクセス トークンを、認証に使用する資格情報として Azure Database for PostgreSQL サーバーに送信します。
4. Azure Database for PostgreSQL は、トークン内のエージェント ID がグループのメンバーであることを検証し、その結果、サーバーのデータベース内でそのグループによって指定されたプリンシパルとして機能することが承認されます。

### Azure Database for PostgreSQLのMicrosoft Entra認証と承認を有効にする

このセクションでは、エージェントが Microsoft Entra エージェント ID を使用してデータベースに対して認証できるようにし、データベース内の `employees` という名前のテーブルの読み取りを承認するセキュリティ グループを作成します。

#### PostgreSQL データ セットから読み取るための承認用のセキュリティ グループを作成する

1. Microsoft Entra管理センターで、[**Microsoft Entra ID**] に移動し、[**グループ**] を選択して、[**新しいグループ**] を選択します。
2. **[グループの種類]** を **[セキュリティ]** に設定します。
3. `pg-employees-readers`を、たとえばのように入力します。 名前は短くしてください。PostgreSQL 内でそのまま使用します。
4. エンタイトルメント管理を使用してメンバーシップを割り当てるため、メンバーシップの種類は **[割り当て済み]** のままにします。 メンバーはまだ追加しないでください。
5. **作成**を選択します。
6. 作成後、グループを開き、名前とオブジェクト ID をメモします。これらは、PostgreSQL データベースでプリンシパルとロールの割り当てを作成するときに使用します。

#### Azure Database for PostgreSQL でMicrosoft Entra認証を有効にする

データベースで Microsoft Entra 認証を有効にしていない場合は、エージェントが Microsoft Entra エージェント ID を使用できるように、有効にしてください。 Microsoft Entra認証を既に構成している場合は、次のセクションに進んでください。

1. [Azure ポータル](https://portal.azure.com)で、**Azure Database for PostgreSQL** リソースを開きます。
2. 左側のメニューで、[ **セキュリティ**&gt;**認証**] に移動します。
3. [**Microsoft Entra認証**] で、[**有効にする]** をオンに切り替えます。
4. [ **Microsoft Entra Admins の追加]** を選択します。
5. 自分のアカウント (またはデータベース管理者のグループ) を検索して選択します。 このアカウントには、スーパーユーザー相当の Entra ID として PostgreSQL 内で操作を実行する機能があります。
6. **保存** を選択します。

Important

Entra 認証を有効にしても、パスワード認証は無効になりません。 Entra のみの接続を適用する場合は、追加でサーバー パラメーター `azure.enable_passwordless_auth=on` (プレビュー) を設定するか、ローカル `postgres` スーパーユーザー パスワードを削除し、Entra ID のみを使用するようにします。

#### データベースにテーブルを作成する

構成した Entra 管理者アカウントを使用して、Azure Database for PostgreQL サーバーに接続します。

接続したら、 `employees` テーブルがあることを確認します。 PostgreSQL データベースにその名前のテーブルがない場合は、PostgreSQL に接続し、そのテーブルを作成してください。

#### そのデータベースから読み取るためのセキュリティ グループ用のデータベース ロールを作成する

前に作成したセキュリティ グループ用の PostgreSQL プリンシパルを作成し、`employees` テーブルに対する SELECT アクセスを付与します。

```sql
-- Create a role whose name matches the Entra security group name exactly (case-sensitive)
SELECT pgaadauth_create_principal('pg-employees-readers', false, false);

-- Grant the group role read access to the employees table
GRANT SELECT ON TABLE employees TO "pg-employees-readers";
```

Note

`pgaadauth_create_principal` は、Entra 認証が有効になっている場合に Azure Database for PostgreSQL によって自動的に読み込まれる `pgaadauth` 拡張機能によって提供されるヘルパー関数です。 2 番目のパラメーターは、ロールがスーパーユーザーかどうかを制御します。エージェント ID には常に `false` を設定します。 3 番目のパラメーターは、ロール自体でログインを有効にするかどうかを制御します。(グループ ロールではなく) 個々のMicrosoft Entra ID プリンシパルがログインするため、`false`に設定します。

次に、ロールと許可が存在することを確認します。

```sql
-- List Entra-authenticated roles
SELECT * FROM pgaadauth_list_principals(false);

-- Confirm the table grant
\dp employees
```

`pg-employees-readers` テーブルに対する `r` (SELECT) 権限を持つ `employees` が一覧表示されます。

### セキュリティ グループにエージェント ID を割り当てるアクセス パッケージを作成する

エンタイトルメント管理を使用すると、セキュリティ グループのメンバーシップをバンドルする *アクセス パッケージ* を定義し、エージェント ID を含む ID がアクセスを要求する方法を説明するポリシーをアタッチできます。

#### アクセス パッケージを格納するカタログを作成する

1. Entra 管理センターで、 **Identity Governance**&gt;**Entitlement management**&gt;**Catalogs** に移動します。
2. **[新規カタログ]** を作成するために選択します。
3. それに `AI Agents` という名前を付け、説明を入力します。 **[有効]** を **[はい]** に設定します。 **作成**を選択します。
4. 新しいカタログを開き、[**リソース**] &gt;**[リソースの追加]** を選択します。
5. **[グループとチーム]** を選択し、`pg-employees-readers` を見つけて選択して、**[追加]** を選択します。

#### アクセス パッケージを作成する

1. カタログで、**[アクセス パッケージ]** に変更します。
2. **[新しいアクセス パッケージ]** を選択します。
3. [基本] タブで、次の **操作**を行います。
    - **名前**: `Employee Database Readers`
    - **カタログ**: `AI Agents`
    - **[次へ: リソース ロール]** を選択します。
4. ［**リソース ロール**］タブ:
    - **[グループとチーム]** を選択し、`pg-employees-readers` を選びます。
    - ロールを **[メンバー]** に設定します。
    - **[Next: Requests](次へ: 要求)** を選択します。
5. **[要求]**タブで、次の操作を実行します。
    - **アクセスを要求できるユーザー** で、**なし (管理者の直接割り当てのみ)** を選択します。 この最初のポリシーでは、人間の管理者がどのエージェント ID にアクセスを許可するかを制御します。エージェントが自ら要求することはありません。
    - [ **次へ: 要求者情報**]、[省略可能な質問をスキップする]、[ **次へ: ライフサイクル**] の順に選択します。
6. **ライフサイクル**タブで:
    - **Access パッケージの割り当ての有効期限**を適切な期間 (180 日など) に設定してください。
    - [**次へ: ルール**]、[**次へ: 確認と作成**] の順に選択します。
7. **作成**を選択します。

### Microsoft Entraにエージェント ブループリントとエージェント ID を登録する

このセクションでは、Microsoft Entraでエージェントを表すオブジェクトを作成します。

1. **エージェント ID 開発者**ロールまたは**エージェント ID 管理者**ロールのユーザーとして Entra 管理センターにサインインしていることを確認します。
2. **[エージェント]**、**[エージェント ブループリント]** の順に移動し、**[新しいエージェント ブループリント (プレビュー)]** を選択します。
3. エージェントに `EmployeeAgentIdentity` などの名前を付け、スポンサーを確認してください。
4. ブループリントが作成されたら、ブループリントに移動し、**[資格情報 (プレビュー)]**、**[クライアント シークレット]**、**[新しいクライアント シークレット]** の順に選択します。
5. 表示されたクライアント シークレットの値を記録します。
6. **概要 (プレビュー)** タブに移動し、ブループリント アプリ ID とブループリント プリンシパル オブジェクト ID を記録します。
7. **[リンク されたエージェント ID (プレビュー)]** タブに移動し、エージェント ID を選択します。 オブジェクト ID を記録します。

識別子の意味については、[「シナリオの識別子を記録する」](https://learn.microsoft.com/ja-jp/entra/agent-id/key-concepts#record-the-identifiers-for-your-scenario)を参照してください。

Microsoft Entra でのエージェント ID の作成方法に関するその他のオプションの詳細については、[「エージェント ID の作成方法」](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-id-creation-channels)を参照してください。

### Microsoft Entra エンタイトルメント管理を使用してエージェント ID を承認する

エージェント ID をアクセス パッケージに直接割り当てることで、エージェントを承認できます。

1. Entra 管理センターで、 **Identity Governance**&gt;**Entitlement management**&gt;**Access パッケージ**に移動します。
2. 先ほど作成した **Employee Database Readers** アクセス パッケージを開きます。
3. [**割り当て]**&gt;**[新しい割り当て]** を選択します。
4. [ **ポリシーの選択**] で、 **初期ポリシー** (または作成した管理者割り当てポリシー) を選択します。
5. **[ユーザーまたはサービス プリンシパルの選択]** で、`EmployeeAgentIdentity` を検索して選択します。
6. ライフサイクル ポリシーと一致する割り当ての終了日を設定します。
7. **追加**を選択します。

割り当て要求が処理された後 (通常は数分以内)、 `EmployeeAgentIdentity` は `pg-employees-readers` セキュリティ グループのメンバーになります。

Note

Microsoft Entra管理センターでグループ メンバーシップを確認するには、**Microsoft Entra ID**&gt;**Groups** に変更し、**pg-employees-readers** を選択して**メンバー**を表示します。

### エージェントがデータベースに接続する

エージェントの ID がセキュリティ グループのメンバーになったので、Azure Database for PostgreSQL サーバーに接続すると、サーバーはその ID を検証し、以降の SQL 呼び出しではその認可を確認できます。 データベースに接続するために、エージェントは最初にリソースとしてデータベースのトークンを取得します。

[Image: エージェントの自律アプリ トークン取得フローのトークン シーケンスを示す図。]

1. エージェントはブループリントとして Microsoft Entra に対して認証し、エージェント ID を示します。

    このステップでは、エージェントはブループリント資格情報とエージェント ID の ID を指定し、中間トークンを受け取ります。 その他の認証オプションの詳細については、「 [エージェント自律アプリの OAuth フロー - アプリ専用プロトコル](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-autonomous-app-oauth-flow)」を参照してください。

    ```
    POST https://login.microsoftonline.com/<tenant-id>/oauth2/v2.0/token
    Content-Type: application/x-www-form-urlencoded
    
    grant_type=client_credentials
    &scope=api%3A%2F%2FAzureADTokenExchange%2F.default
    &client_id=<blueprint-client-id>
    &client_secret=<blueprint-client-secret>
    &Fmi_Path=<agent-id>
    ```

    この手順では、Microsoft Entra ID は次を確認します:

    - ブループリントの認証情報は有効です。
    - ブループリント プリンシパルに割り当てられた条件付きアクセス ポリシーが満たされています。
    - `Fmi_Path`値は、テナント内の既知のエージェント ID に解決されます。
2. チェックが成功した場合、Microsoft Entra IDは中間トークンを含む応答をエージェントに提供します。

    このトークンは、有効期間が短い JWT (中間トークン) で構成され、`api://AzureADTokenExchange` 向けに発行されます。
3. エージェントは、Microsoft Entra ID から PostgreSQL アクセス トークンを取得します。

    この手順では、エージェントは中間トークンを、Azure Database for PostgreSQL に提示できるアクセス トークンと交換します。

    ```
    POST https://login.microsoftonline.com/<tenant-id>/oauth2/v2.0/token
    Content-Type: application/x-www-form-urlencoded
    
    grant_type=client_credentials
    &client_id=<agent-id>
    &scope=https%3A%2F%2Fossrdbms-aad.database.windows.net%2F.default
    &client_assertion_type=urn%3Aietf%3Aparams%3Aoauth%3Aclient-assertion-type%3Ajwt-bearer
    &client_assertion=<intermediate-token>
    ```

    この手順では、Microsoft Entra ID は次を確認します:

    - 中間トークン署名とaudienceは有効です。
    - `client_id` は、エージェント ID 登録と一致します。
    - `EmployeeAgentIdentity` サービス プリンシパルに割り当てられている条件付きアクセス ポリシーは、ここで評価されます。 要求がネットワークまたはリスク ポリシーに違反している場合、Entra は `conditional_access_failed` を返し、エージェントは接続できません。
    - エージェント ID がブロックまたは無効にされていません。
4. チェックが成功した場合、Microsoft Entra IDはリソースのトークンを含む応答を提供します。

    応答には、`https://ossrdbms-aad.database.windows.net` 対象に対して発行された有効期間の短い JWT アクセス トークンが含まれます。
5. エージェントがデータベースに接続します。

    接続時に、エージェントはユーザー名としてグループ名を使用し、アクセス トークンを PostgreSQL ユーザー パスワードとして使用します。 次に PostgreSQL は以下を実行します。

    1. Entra の公開キーを使用してトークン署名を検証します。
    2. トークンのaudienceが `https://ossrdbms-aad.database.windows.net`であることを確認します。
6. エージェントがデータベースに要求を送信します。

    `groups` クレームに含まれるセッションには `pg-employees-readers` が含まれていたため、そのセッションにはそのロールに関連付けられた特権があります。これには `employees` テーブルに対する `SELECT` も含まれます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/grant-agent-access-microsoft-365"} -->
## エージェント ID に委任されたアクセス許可を付与する

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/grant-agent-access-microsoft-365
- Summary: サインインしているユーザーの代わりに API を呼び出すためにエージェントによって使用される OAuth スコープに対して同意を要求または付与します。

委任されたアクセス許可は、OAuth スコープとも呼ばれ、エージェントがサインインしているユーザーの代わりにダウンストリーム API を呼び出すようにします。 各スコープは、エージェントがそのユーザーのアクセス権で実行できる操作を定義します。 同意は、ユーザーまたは管理者がエージェント ID の要求されたスコープを承認したかどうかを記録します。

エージェントは、OAuth On-Behalf-Of (OBO) フローを使用してダウンストリーム アクセス トークンを取得する前に同意する必要があります。 現在のタスクに必要なスコープのみを要求します。 エージェントがそれらを必要とする機能を導入した場合は、後で他の範囲を追加します。

この記事では、同意方法を選択し、エージェントが必要とするスコープを要求または付与します。

### 同意の方法を選択する

エージェント ID に委任されたアクセス許可を付与するには、次の 3 つの方法があります。

| Method | 同意の付与者 | 次の場合に使用します。 |
| --- | --- | --- |
| 認可要求 | ユーザー (自分用) | アクセス許可によりユーザーの同意が許可され、ユーザーが存在します。 |
| 管理者の同意エンドポイント | 組織の管理者 | アクセス許可には管理者の同意が必要です。または、組織がエージェントを事前に承認します。 |
| Microsoft Graph | 組織または 1 人のユーザーに対する管理者または自動化 | エージェントをプロビジョニングするときなど、プログラムによって同意を付与します。 |

方法 1 と方法 2 では、エージェント ID のクライアント ID を使用します。方法 3 では、そのサービス プリンシパル オブジェクト ID を使用します。 識別子の意味については、[「シナリオの識別子を記録する」](https://learn.microsoft.com/ja-jp/entra/agent-id/key-concepts#record-the-identifiers-for-your-scenario)を参照してください。

スコープと同意の概要については、[OAuth 2.0 スコープと OpenID Connect のスコープ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scopes-oidc)と[Microsoft ID プラットフォーム におけるアクセス許可と同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)に関するページを参照してください。

### 委任アクセス許可を選択する

エージェントが実行する操作から始めて、それらをサポートする最小特権の委任されたアクセス許可を特定します。

- Microsoft Graphの場合は、[Microsoft Graphアクセス許可のリファレンス](https://learn.microsoft.com/ja-jp/graph/permissions-reference)を使用します。
- カスタム API の場合は、API 所有者によって公開されるスコープを使用します。
- 各アクセス許可でユーザーの同意が許可されているか、管理者の同意が必要かを確認します。

ダウンストリーム API には、アクセス トークンの `scp` クレームに、付与されている委任されたアクセス許可が含まれます。

### 方法 1: 認可要求でユーザーの同意を要求する

サインインしているユーザーを承認エンドポイントに誘導し、自身の代わりに同意してもらいます。 OAuth クライアントとしてエージェント ID クライアント ID を使用します。 単一インスタンス エージェントの場合、ブループリントと共有されます。フリートの場合は、ブループリントではなく、選択したエージェントのクライアント ID を使用します。

ブループリントには、Web リダイレクト URI が登録されている必要があります。 同意のみの承認要求では、 `response_type=none`が使用されます。 アクセス トークンを返さずに同意を記録します。

```text
https://login.microsoftonline.com/<tenant-id>/oauth2/v2.0/authorize
?client_id=<agent-identity-client-id>
&response_type=none
&redirect_uri=<registered-redirect-uri>
&response_mode=query
&scope=https%3A%2F%2Fgraph.microsoft.com%2FUser.Read
&state=<opaque-state-value>
```

サンプル スコープを、エージェントが必要とする完全修飾ダウンストリーム スコープに置き換えます。 リクエスト偽造を防ぐために、ブラウザーがリダイレクト URI に戻ったときに `state` を検証します。

承認要求パラメーターについては、 [OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)を参照してください。

### 方法 2: 管理者の同意エンドポイントで管理者の同意を要求する

管理者は、次の場合に、組織全体に委任されたアクセス許可を付与できます。

- アクセス許可には管理者の同意が必要です。
- ユーザーの同意は、テナントで無効になっているか、制限されています。
- 組織は、ユーザーがアクセスする前にエージェントを事前に承認したいと考えています。

管理者を管理者の同意エンドポイントに誘導します。

```text
https://login.microsoftonline.com/<tenant-id>/v2.0/adminconsent
?client_id=<agent-identity-client-id>
&redirect_uri=<registered-redirect-uri>
&scope=https%3A%2F%2Fgraph.microsoft.com%2FUser.Read%20https%3A%2F%2Fgraph.microsoft.com%2FMail.Read
&state=<opaque-state-value>
```

| Parameter | 説明 |
| --- | --- |
| `client_id` | エージェント ID のクライアント ID。 単一インスタンス エージェントの場合、これはブループリントと共有されます。 フリートの場合は、ブループリント クライアント ID を使用しないでください。 |
| `redirect_uri` | ブループリント アプリ登録に登録されたリダイレクト URI。 |
| `scope` | スペース区切り、パーセントエンコードされた完全修飾ダウンストリーム スコープ。 |
| `state` | 要求偽造を防ぐために、戻ってきたときに検証される不透明な値。 |

管理者が認証と承認を完了すると、Microsoft Entra はリダイレクト URI へリダイレクトします。 応答を処理する前に、`state` を検証してください。

### 方法 3: Microsoft Graph に同意を付与する

エージェント ID のテナント全体の管理者の同意を記録する `oauth2PermissionGrant` を作成します。

```http
POST https://graph.microsoft.com/v1.0/oauth2PermissionGrants
Content-Type: application/json
Authorization: Bearer <admin-token>

{
  "clientId": "<agent-identity-service-principal-object-id>",
  "consentType": "AllPrincipals",
  "resourceId": "<resource-api-service-principal-object-id>",
  "scope": "User.Read Mail.Read"
}
```

| プロパティ | 説明 |
| --- | --- |
| `clientId` | エージェント ID のサービス プリンシパルのオブジェクト ID。 |
| `consentType` | `AllPrincipals` を使用して、テナント全体に対する管理者の同意を行います。 シングル ユーザーの同意には、`Principal` と共に `principalId` を使用します。 |
| `resourceId` | テナント内のリソース API のサービス プリンシパルのオブジェクト ID。 |
| `scope` | スペース区切りのスコープ名 (URL ではありません)。 たとえば、「 `User.Read Mail.Read` 」のように入力します。 |

リソース API のサービス プリンシパル オブジェクト ID を検索するには、そのアプリ ID でクエリを実行します。

```http
GET https://graph.microsoft.com/v1.0/servicePrincipals?$filter=appId eq '<resource-app-id>'&$select=id,displayName
```

Microsoft Graph アプリ ID は常に `00000003-0000-0000-c000-000000000000` です。 カスタム API の場合は、アプリ登録のアプリケーション (クライアント) ID を使用します。

要求が成功すると、 `201 Created`が返されます。 重複を作成するのではなく、`PATCH` を使用して既存のグラントを更新します。

### 同意を確認する

同意の変更後に、新しいダウンストリーム アクセス トークンを要求します。 その `scp` クレームに、操作に必要な委任されたスコープが含まれていることを確認します。

OBO から同意関連のエラーが返された場合は、次のことを確認します。

- 要求されたスコープは、ダウンストリーム API によって公開される委任されたアクセス許可と一致します。
- ユーザーまたは管理者がそのスコープをエージェント ID に付与しました。
- 認可リクエストでは、エージェント ID クライアント ID (単一インスタンス エージェントの共有クライアント ID) を使用しました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/grant-application-permissions-agent-identity"} -->
## Microsoft Graph のアプリケーションのアクセス許可をエージェント ID に付与する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/grant-application-permissions-agent-identity
- Summary: 承認要求、管理者の同意エンドポイント、またはMicrosoft Graphを使用して、エージェント ID にアプリケーションのアクセス許可を付与します。

アプリケーションのアクセス許可により、エージェントは、サインインしたユーザーを介さずに、エージェント自身として Microsoft Graph を呼び出すことができます。 すべてのアクセス許可については、管理者の承認が必要です。 ユーザーはこれらに同意することができません。

エージェント ID にアプリケーションのアクセス許可を付与するには、次の 3 つの方法があります。

| Method | 同意の付与者 | 次の場合に使用します。 |
| --- | --- | --- |
| 承認要求 | エージェントの同意フローを介してサインインする管理者 | エージェントまたはそのセットアップ エクスペリエンスは、管理者に対話形式でプロンプトを表示します。 |
| 管理者の同意エンドポイント | 組織の管理者 | 管理者にエージェントを承認するためのリンクを送信します。 |
| Microsoft Graph | 管理者または自動化 | エージェントをプロビジョニングするときなど、プログラムによってアクセス許可を付与します。 |

Note

Azure サービスの場合は、エージェント ID に、アプリケーションのアクセス許可ではなく、ターゲット リソースに対するAzure RBAC ロールを付与します。 [ASP.NET Core でエージェントとして Azure サービスを呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-azure-services)を参照してください。

### Prerequisites

- ブループリントから作成されたエージェント ID。 メソッド 1 と 2 のクライアント ID と、メソッド 3 のサービス プリンシパル オブジェクト ID を記録します。 識別子の意味については、[「シナリオの識別子を記録する」](https://learn.microsoft.com/ja-jp/entra/agent-id/key-concepts#record-the-identifiers-for-your-scenario)を参照してください。
- 管理者の同意を付与するには、グローバル管理者または特権ロール管理者ロールが必要です。
- メソッド 1 および 2 の場合、ブループリントに登録された Web リダイレクト URI が必要です。
- 方法 3 では、`AppRoleAssignment.ReadWrite.All` と `Application.Read.All` を備えた Microsoft Graph 管理クライアントが必要です。 委任されたアクセスの場合、サインインした管理者は、Microsoft Graph アプリ ロールを割り当てるために **特権ロール管理者** も必要です。 [アプリ ロールの割り当て API のアクセス許可](https://learn.microsoft.com/ja-jp/graph/api/serviceprincipal-post-approleassignments#permissions)を参照してください。

### 方法 1: 認可要求で管理者の同意を要求する

管理者を認可エンドポイントに誘導します。 OAuth クライアントとしてエージェント ID クライアント ID を使用します。 単一インスタンス エージェントの場合、ブループリントと共有されます。フリートの場合は、ブループリントではなく、選択したエージェントのクライアント ID を使用します。 `role` パラメーターを使用して、必要な各アクセス許可を指定します。 同意のみの要求は `response_type=none`を使用するため、トークンを返さずに同意を記録します。

```text
https://login.microsoftonline.com/<tenant-id>/oauth2/v2.0/authorize
?client_id=<agent-identity-client-id>
&response_type=none
&redirect_uri=<registered-redirect-uri>
&response_mode=query
&role=User.Read.All
&role=Mail.Read
&state=<opaque-state-value>
```

管理者はサインインし、組織のアクセス許可を承認します。 要求フォージェリを防ぐために、ブラウザーがリダイレクト URI に戻ったときに `state` を検証します。

### 方法 2: 管理者の同意エンドポイントで管理者の同意を要求する

管理者を管理者の同意エンドポイントに誘導します。 `role` パラメーターを使用して、必要な各アクセス許可を指定します。

```text
https://login.microsoftonline.com/<tenant-id>/v2.0/adminconsent
?client_id=<agent-identity-client-id>
&role=User.Read.All
&redirect_uri=<registered-redirect-uri>
&state=<opaque-state-value>
```

1 つの要求で複数のアクセス許可を要求するには、`role` パラメーターを繰り返して指定します。

```text
https://login.microsoftonline.com/<tenant-id>/v2.0/adminconsent
?client_id=<agent-identity-client-id>
&role=User.Read.All
&role=Mail.Read
&redirect_uri=<registered-redirect-uri>
&state=<opaque-state-value>
```

| Parameter | Description |
| --- | --- |
| `client_id` | エージェント ID のクライアント ID。 単一インスタンス エージェントの場合、これはブループリントと共有されます。 フリートの場合は、ブループリント クライアント ID を使用しないでください。 |
| `role` | 許可するアクセス許可の名前 ( `User.Read.All`など)。 各アクセス許可に対して繰り返します。 |
| `redirect_uri` | ブループリント アプリ登録に登録されたリダイレクト URI。 |
| `state` | 要求フォージェリを防ぐために、返送時に検証される不透明な値。 |

管理者が認証と承認を完了すると、Microsoft Entra はリダイレクト URI へリダイレクトします。 応答を処理する前に、 `state` を検証します。

### 方法 3: Microsoft Graphを使用してアプリケーションのアクセス許可を割り当てる

エージェント ID のサービス プリンシパルにアプリ ロールの割り当てを直接作成します。

エージェントのランタイム資格情報ではなく、管理クライアントのアクセス トークンを使用します。 下流の API を呼び出すためだけに、エージェントにこれらのディレクトリ管理アクセス許可を付与してはいけません。

```http
POST https://graph.microsoft.com/v1.0/servicePrincipals/<agent-identity-id>/appRoleAssignments
Content-Type: application/json
Authorization: Bearer <admin-token>

{
  "principalId": "<agent-identity-id>",
  "resourceId": "<microsoft-graph-service-principal-object-id>",
  "appRoleId": "<app-role-id>"
}
```

| プロパティ | Description |
| --- | --- |
| `principalId` | エージェントの ID。 |
| `resourceId` | テナント内のMicrosoft Graphサービス プリンシパルのオブジェクト ID。 |
| `appRoleId` | 付与する特定のアプリケーション アクセス許可の GUID。 |

1 回の要求につき 1 つのアクセス許可を付与します。

**Microsoft Graph サービス プリンシパル オブジェクト ID を見つけます。**

```http
GET https://graph.microsoft.com/v1.0/servicePrincipals?$filter=appId eq '00000003-0000-0000-c000-000000000000'&$select=id,displayName
```

**特定のアクセス許可のアプリ ロール ID を確認します:**

```http
GET https://graph.microsoft.com/v1.0/servicePrincipals?$filter=appId eq '00000003-0000-0000-c000-000000000000'&$select=appRoles
```

応答内で、`User.Read.All` の中から、`value` がアクセス許可名（たとえば `appRoles`）と一致するエントリを見つけます。 その`id`を`appRoleId`として使用します。

### 割り当てを確認する

アクセス許可を付与した後、各アプリ ロールの割り当てが作成されたことを確認します。

```http
GET https://graph.microsoft.com/v1.0/servicePrincipals/<agent-identity-id>/appRoleAssignments
```

応答の各エントリは、付与された 1 つのアプリケーションアクセス許可を表します。 エージェント ID は、`roles` を指定してトークンを要求し、トークンの `https://graph.microsoft.com/.default` クレームで付与されたロールを受け取ることができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/how-to-plan-agent-identity-architecture"} -->
## エージェント ID アーキテクチャを計画する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/how-to-plan-agent-identity-architecture
- Summary: この決定ガイドを使用して、Microsoft Entra エージェント ID で AI エージェントに適した ID の種類、操作パターン、ブループリントとエージェントの ID 構造を選択します。

AI エージェントを Microsoft Entra エージェント ID と統合する前に、一連の設計上の決定を行う必要があります。 このガイドでは、次の順序で各決定について説明します。

1. エージェント**に必要な ID の種類**。
2. トークンの取得方法や動作するコンテキストなど、エージェントが使用する**操作パターン**。
3. システム**に必要なブループリントの数**。
4. ブループリントごとに作成する**エージェント ID の数**。

以前の選択肢は後で形成されるため、これらの決定を順番に行います。 一部の単一エージェントデプロイでは、最初の 2 つの手順のみが必要な場合があります。 これらの決定が実際のエージェント アーキテクチャにどのようにマップされるかの例については、「 [エージェント ID の設計パターン」を](https://learn.microsoft.com/ja-jp/entra/agent-id/concept-agent-id-design-patterns)参照してください。

### 手順 1: ID の種類を選択する

Microsoft Entra ID には、AI エージェントで使用できる ID の種類がいくつか用意されています。 ほとんどの AI エージェントでは、 **エージェント ID** が適切な選択肢です。 エージェントが **ユーザー** オブジェクトを必要とするシステムにアクセスする必要がある場合は、エージェント ID に加えてエージェントのユーザー アカウントを構成します。 サービス プリンシパルと通常のユーザー アカウントは、AI エージェントには推奨されません。

| IDの種類 | 次の場合に使用... | 主な特性 |
| --- | --- | --- |
| **エージェント ID** | ...エージェントは、自身に代わって、またはユーザーの代理として機能します | 強制されたスポンサーシップ、個別の監査ログエントリー、ブループリントによって管理される資格情報 |
| **エージェントのユーザー アカウント** | ...エージェントは、Exchange メールボックスや Teams チャネルなどのユーザー オブジェクトを必要とするリソースにアクセスする必要があります | ユーザー アカウントは、エージェントの識別情報と1対1でペアになっており、ユーザー プリンシパル名 (UPN)、管理者、その他のユーザー プロパティを持つ |
| **サービス プリンシパル** (エージェント ワークロードには推奨されません) | ...ワークロードは、自律的な意思決定を行うことなく、スクリプト化された予測可能な操作を実行します | エージェント固有のガバナンス、透明性制御、またはライフサイクル管理を使用しないクラシック アプリケーション ID |

#### サービス プリンシパルではないのはなぜですか?

サービス プリンシパルは、確定的な静的ワークロード用に設計されています。 Microsoft Entra エージェント ID には、次のようなサービス プリンシパルでは使用できないエージェント固有の機能が用意されています。

- サインイン ログと監査ログに明示的なエントリを含む専用 ID の種類。汎用サービス プリンシパルでは実現が困難な追跡可能性と透明性を提供します。
- 特定の高い特権の承認に対するプラットフォーム レベルの制限。これにより、侵害されたエージェントの爆発半径が減少します。
- エージェント ID の作成時に、必ず責任あるビジネス所有者が割り当てられるように、スポンサーが強制されました。
- ブループリントで管理される資格情報とライフサイクル: エージェント ID の作成、ローテーション、削除は、個別ではなく、親ブループリントを通じて行います。
- 実行時に作成され、ブループリントを通じて既に継承可能なアクセス許可が付与され、タスク完了時に削除されるエフェメラルなエージェントIDのサポート。

詳細な比較については、 [エージェント ID、サービス プリンシパル、アプリケーションに関する記事を](https://learn.microsoft.com/ja-jp/entra/agent-id/identity-platform/agent-service-principals)参照してください。

#### 通常のユーザー アカウントではないのはなぜですか?

AI エージェントには通常の Microsoft Entra ユーザー アカウントを使用しないでください。 ユーザー アカウントは人間のサインイン パターン用に設計されており、エージェントに割り当てると、すべてのゼロ トラスト適用レイヤーで問題が発生します。

- 準拠しているデバイス要件、多要素認証、使用条件などの**条件付きアクセス** ポリシーは、エージェントに対して失敗します。これらのコントロールは人間の操作用に設計されているためです。
- **Microsoft Entra ID 保護** は、人間のサインイン動作に合わせて調整された機械学習を使用します。 ユーザー アカウントを介して AI エージェント トラフィックをルーティングすると、人間とエージェントの両方の検出が低下します。
- joiner-mover-leaver ワークフロー、アクセス パッケージ、アクセス レビューなどの **ID ガバナンス** プロセスは、エージェントのライフサイクル パターン用に設計されていないため、エージェント アクセスが誤って削除される可能性があります。
- エージェントは、人間の従業員と共にグローバル アドレス一覧、Teams、SharePoint に表示され、AI エージェントと人の区別が困難になります。

#### エージェントにアプリを登録しない

ワークロード ID の作成に慣れている場合は、たとえば、`az ad app create`、`New-MgApplication`、`New-AzADApplication`、`POST /applications` Microsoft Graph要求を実行するなどして、エージェントのアプリ登録またはサービス プリンシパルを作成することが本能になります。 AI エージェントに対しては、この操作を行わないでください。 この方法で作成された ID は標準アプリケーションです。スポンサーがなく、エージェント固有の監査エントリも、ブループリントで管理されたライフサイクルもありません。 Microsoft Entra はそれをエージェントとして管理しているわけではなく、「エージェント ID」とラベル付けしても、それがエージェント ID になるわけではありません。

代わりに、エージェント ID ブループリントを作成し、そこからエージェント ID を作成します。 エージェント ID は、アプリケーション登録 API ではなく、ブループリントを使用して作成された個別のMicrosoft Entra オブジェクトの種類 (`#Microsoft.Graph.AgentIdentity`) です。

| この代わりに (標準アプリの登録) | これを行う (エージェント ID) |
| --- | --- |
| `az ad app create` | [エージェント ID ブループリント](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint)を作成し、そこからエージェント ID を作成する |
| `New-MgApplication` または `New-AzADApplication` | **エージェント ID 開発者ロールまたはエージェント ID** 管理者ロールでサポートされている[作成チャネル](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-id-creation-channels)**を**使用する |
| `POST https://graph.microsoft.com/v1.0/applications` | `AgentIdentityBlueprint.Create`付与してから、[ブループリントとエージェント ID を作成します](https://learn.microsoft.com/ja-jp/entra/agent-id/create-delete-agent-identities) |

.NETでは、`builder.Services.AddAgentIdentities()`を呼び出し、`WithAgentIdentity(...)`でトークンを取得する`Microsoft.Identity.Web.AgentIdentities` パッケージを使用します。 [エージェントからのカスタム API の呼び出しを](https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-custom)参照してください。

完全な比較については、「 [エージェント ID、サービス プリンシパル、アプリケーション」を](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-service-principals)参照してください。

### 手順 2: 操作パターンを選択する

エージェントの操作パターンによって、トークンを取得する方法と、トークンが動作するコンテキストが決まります。 Microsoft Entra エージェント ID では、自律型と対話型の 2 つの主要なパターンがサポートされています。

| 特徴 | 自主的な | インタラクティブ |
| --- | --- | --- |
| **ユーザー コンテキスト** | ユーザーが存在しない | ユーザーがサインインしている |
| **権限の種類** | アプリケーションのアクセス許可 | 委任権限 |
| **同意モデル** | 管理者の同意が必要 | ユーザーまたは管理者の同意 |
| **トークンのサブジェクト** | エージェント識別子 | ユーザー (エージェントをアクターとして使用) |
| **一般的なシナリオ** | バックグラウンド処理、スケジュールされたタスク、システム間 | チャット アシスタント、ユーザー向けの副操縦士、ユーザー データに作用するエージェント |
| **アクセス スコープ** | テナント全体の広範なアクセス | サインインしているユーザーのデータにスコープが設定されている |

エージェントが次の場合、**自律的**を選択します。

- バックグラウンド タスクまたはスケジュールされたタスクを実行します。
- 複数のユーザー間でデータを処理します。
- ユーザーが存在せずにシステム間操作を実行します。

エージェントが次の場合、**対話型** を選択します。

- サインインしているユーザーの代わりに動作します。
- メール、予定表、ファイルなど、そのユーザーのデータにアクセスする必要があります。
- ユーザー自身のアクセス許可の境界を尊重する必要があります。

一部のエージェントには両方が必要です。 たとえば、エージェントは自律パターンを使用して夜間のバックグラウンド同期を実行し、対話型パターンを使用してユーザー チャット メッセージにも応答する場合があります。 この場合は、両方の OAuth フローを実装し、操作に基づいて適切なトークンを選択します。

- 自律エージェントについては、「 [自律エージェントのエージェント トークンを要求する」を](https://learn.microsoft.com/ja-jp/entra/agent-id/identity-platform/autonomous-agent-request-tokens)参照してください。
- 対話型エージェントについては、「 [対話型エージェントでのユーザーの認証](https://learn.microsoft.com/ja-jp/entra/agent-id/interactive-agent-authentication-authorization-flow)」を参照してください。

### 手順 3: エージェント ID ブループリントの数を決定する

エージェント ID ブループリントは、そこから作成されたすべてのエージェント ID の認証を管理します。 ブループリントは、これらのエージェント ID に代わってトークンを取得するために使用される資格情報を保持します。 この機能により、ブループリントの侵害は、その下のすべてのエージェント ID に影響を与える可能性があります。 セキュリティ境界に基づいて、エージェント ID ブループリントの数を選択します。

**既定値: 信頼境界ごとに 1 つのブループリントを使用します。**

信頼境界は、1 つの侵害が境界全体に影響すると見なされる共有リスク サーフェスです。 ランタイム、シークレット、ファイル システム、およびネットワークを共有するエージェントは、信頼境界を共有し、ブループリントを共有できます。

| 決定要因 | 同じ信頼境界→1つのブループリント | 複数のブループリント→異なる信頼境界 |
| --- | --- | --- |
| **認証資料** | すべてのエージェントで同じ資格情報を共有できます。資格情報のローテーションまたは侵害がすべてのエージェントに一緒に影響を与える | 資格情報は暗号化で分離する必要があります。資格情報の侵害をピア エージェントに分散してはならない |
| **セキュリティ境界** | エージェントは、同じ信頼境界 (同じランタイム、シークレット、ファイル システム、ネットワーク) で実行されます | エージェントが信頼ドメインの境界を越える: 別々の環境、ランタイム、または分離ドメイン |

次の要因は、ブループリントを追加する理由 *ではありません* 。

- **認証のブロック**: ブループリントを追加せずに、1 つのエージェント ID を無効にしたり、条件付きアクセス ポリシーでターゲットにしたりできます。
- **監査の分離**: 各エージェント ID は、親ブループリントの下に独自のサインインと監査ログ エントリを生成します。
- **スケールアウトまたはレプリカ**: 同じエージェントの複数のインスタンスを実行する場合、複数のブループリントは必要ありません。
- **メモリまたはコンテキストの分離**: エージェント メモリは通常、取得時にセッション ID でフィルター処理された共有データ ストアであり、個別のブループリントは必要ありません。

ブループリントの詳細については、「 [エージェント ID](https://learn.microsoft.com/ja-jp/entra/agent-id/identity-platform/agent-blueprint) ブループリント」を参照してください。

### 手順 4: ブループリントごとにエージェント ID の数を決定する

**既定値: 論理エージェントごとに 1 つのエージェント ID を使用します。** エージェントごとに個別の ID を使用すると、監査証跡、トレース、およびアクセス制御の最も忠実度が高くなります。

| 決定要因 | 複数のエージェント ID | 単一エージェントアイデンティティ |
| --- | --- | --- |
| **監査と帰属** | 調査、コンプライアンス、またはアカウンタビリティのために、アクションは特定のエージェントに起因する必要があります | "the system" として行動することで十分です。どのエージェントが行動したかを区別する必要はありません。 |
| **ライフサイクルの独立性** | エージェントは個別に作成、削除、または無効化される | エージェントが 1 つのユニットとして作成、削除、および管理される |
| **役割の分離** | エージェントには個別の責任があります。 たとえば、在庫検索、製品比較、仕入先データなどです。 | エージェントは交換可能 |

次の要因は、エージェント ID を追加する理由 *ではありません* 。

- **水平方向のスケールアウト**: 同じエージェント コードのレプリカまたはインスタンスを実行する場合、個別の ID は必要ありません。 スケールアウトは実行時の問題であり、ID の問題ではありません。
- **メモリ プールとコンテキスト管理**: エージェント メモリは、通常、取得時にセッション ID でフィルター処理された共有データ ストアです。 メモリまたはコンテキストの分離には、個別の ID は必要ありません。

複数のエージェント ID が適切なマルチエージェント アーキテクチャには、個別のエージェント ロールを持つシーケンシャル パイプラインと、特殊なドメイン ワーカーとの同時オーケストレーションを含めることができます。 詳細については、「 [AI エージェントのオーケストレーション パターン](https://learn.microsoft.com/ja-jp/azure/architecture/ai-ml/guide/ai-agent-design-patterns)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/how-to-validate-agent-tokens-downstream-api"} -->
## Microsoft Entra IDを使用して Web API をセキュリティで保護する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/how-to-validate-agent-tokens-downstream-api
- Summary: Web API を構成して、エージェント ID のアクセス トークンの有効性を検証し、エージェントとユーザーからの要求を承認します。

下流の API は、トークンによって表されるエージェント ID、ユーザー、またはアクセス許可を信頼する前に、すべてのアクセストークンの有効性を検証する必要があります。 アプリケーション コードでトークンを解析する代わりに、サポートされている認証ミドルウェアまたはトークン検証ライブラリを使用します。

この記事では、Microsoft Identity Platform v2.0 のアクセス トークンについて解説します。

API 登録では、各エンドポイントに必要な委任されたスコープまたはアプリケーション ロールを公開する必要があり、呼び出し元のクライアントまたはエージェントには対応する許可が必要です。 組み立て済みのローカル委任テストについては、[ユーザーとしてカスタム API を呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-call-custom-api-as-user)の手順に従ってください。 アプリのみの呼び出し元のセットアップと同意については、「 [カスタム API をエージェントとして呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-custom)」に従います。

### トークンの検証を構成する

API を次のように構成します:

- Microsoft Entra テナントまたは承認済みの発行者セット。
- この API のアプリケーション ID URI、またはクライアント ID を想定される対象として指定します。
- Microsoft ID プラットフォームにおける署名キーの検出。
- 各操作で必要な委任されたスコープまたはアプリケーション ロール。

ASP.NET Core では、Microsoft.Identity.Web を使用します。 その他のフレームワークでは、Microsoft がサポートしている JWT 検証ライブラリを使用します。

完全な登録とフレームワークのガイダンスについては、 [保護された Web API アプリの構成に関するページを](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-protected-web-api-app-configuration)参照してください。

### ASP.NET Core API を構成する

Microsoft.Identity.Web をインストールします:

```dotnetcli
dotnet add package Microsoft.Identity.Web
```

テナントと API の登録を構成します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "<tenant-id>",
    "ClientId": "<downstream-api-client-id>"
  }
}
```

トークンの検証を登録し、委任されたエンドポイントとアプリ専用エンドポイントを保護します:

```csharp
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.Resource;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddMicrosoftIdentityWebApiAuthentication(
    builder.Configuration);

builder.Services.AddAuthorization(options =>
{
    options.AddPolicy(
        "AgentApplication",
        policy => policy.RequireRole("Agent.Access"));
});

var app = builder.Build();

app.UseAuthentication();
app.UseAuthorization();

app.MapGet("/data-for-user", (HttpContext context) =>
{
    context.VerifyUserHasAnyAcceptedScope("access_as_user");
    return Results.Ok();
})
.RequireAuthorization();

app.MapGet("/data-for-agent", () => Results.Ok())
    .RequireAuthorization("AgentApplication");

app.Run();
```

`access_as_user`を、API によって公開される委任されたスコープに置き換えます。 `Agent.Access`をエージェント ID に割り当てられたアプリケーション ロールに置き換えます。

`AddMicrosoftIdentityWebApiAuthentication` は、トークンの署名、発行者、対象者、有効期間を検証します。 `VerifyUserHasAnyAcceptedScope` は、委任された `scp` クレームを適用します。 `RequireRole` は、`roles` クレームでアプリケーションのアクセス許可を強制します。

より完全な承認パターンについては、 [保護された Web API でのスコープとアプリ ロールの確認に関するページを](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-protected-web-api-verification-scope-app-roles)参照してください。

エージェントの受信トークンではなく、 **このダウンストリーム API** に対して発行されたトークンを使用して各エンドポイントをテストします。 必要なスコープまたはロールを使用して、サンプルは `200 OK`を返します。 トークンがない場合や、audience が誤っている場合は、`401`を想定してください。 この API に対して有効なトークンであっても、必要なスコープやロールが含まれていない場合は、要求が拒否される可能性があります。 トークンの取得には、リンクされたチュートリアルを使用します。トークンを検査するためにトークンを返したりログに記録したりしないでください。

### トークンを検証する

これらのチェックがすべて成功しない限り、要求を拒否します。

1. **署名:**トークンは、信頼されたMicrosoft Entra署名キーによって署名されます。
2. **発行者:**`iss` クレームは、API によって受け入れられる発行者と一致します。
3. **対象:**`aud` のクレームは、この API を識別します。
4. **有効期間:** トークンは有効な時間枠内にあります。
5. **テナント:**`tid` のクレームは、API のテナント ポリシーによって許可されます。
6. **クライアント:** 「承認済み当事者」のクレームは、API が呼び出し元を制限する場合に、許可されたクライアントまたはブループリントを特定します。
7. **エージェント ID:** シナリオで想定されているエージェント ID の関係するクレームを含む、エージェント固有のクレームが存在しており、有効です。
8. **アクセス許可:** 委任要求には必要な `scp` 値が含まれ、アプリ専用の要求には必要な `roles` 値が含まれます。

エージェント ID クレームが存在するという理由だけで、要求を承認しないでください。 他のMicrosoft Entraアクセス トークンに使用されるのと同じ発行者、対象者、有効期間、およびアクセス許可チェックを適用します。

### アクセスの種類を区別する

| アクセスの種類 | ユーザー コンテキスト | アクセス許可のクレーム | API 認可 |
| --- | --- | --- | --- |
| エージェント自身として動作する | None | `roles` | 必要なアプリケーション ロールとエージェント ID を確認します。 |
| サインインしているユーザーの代理で動作するエージェント | サインインしているユーザー | `scp` | スコープ、ユーザー承認、およびエージェント ID を確認します。 |
| 自身のユーザー アカウントとして動作するエージェント | エージェントのユーザー アカウント | `scp` | 範囲、アカウントの権限、エージェント ID の関係を確認します。 |

### 返される承認のエラー

- トークンが見つからないか無効な場合に `401 Unauthorized` を返します。
- トークンは有効だが、必要なアクセス許可またはリソースへのアクセス権限がない場合は、`403 Forbidden` を返します。

トークンや機密性の高いクレーム値をログに含めないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/howto-delete-agent-identity"} -->
## エージェント ID オブジェクトの削除と復元 - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/howto-delete-agent-identity
- Summary: Microsoft Entraでエージェント ID ブループリントを削除し、論理的に削除されたエージェント ID オブジェクトを復元する方法について説明します。

Microsoft Graphアプリケーション ID オブジェクトとエージェント ID オブジェクトの論理的な削除と回復について説明します。 そのパブリック削除 API 参照では、ブループリントまたはブループリント プリンシパルを削除しても、子エージェント ID または関連するエージェント ユーザー アカウントも削除されるかどうかは指定されていません。 Microsoftがあなたのシナリオでの動作を確認しない限り、カスケードに依存しないでください。

ドキュメントに記載された動作と未解決の関連オブジェクトの動作の詳細については、[エージェント ID の削除](https://learn.microsoft.com/ja-jp/entra/agent-id/concept-agent-identity-deletion)を参照してください。

### 前提条件

エージェント ID オブジェクトを削除および復元するには、次のものが必要です。

- [エージェント ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-administrator) は、エージェント ID オブジェクトを表示および管理するために必要です。
- [クラウドアプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)が、ブループリント アプリケーションとそのサービス プリンシパルを削除します。
- ブループリント アプリケーションとサービス プリンシパルに対するMicrosoft Graph操作の`Application.ReadWrite.All`アクセス許可。
- エージェント ID に対するMicrosoft Graph削除操作と復元操作に対する`AgentIdentity.DeleteRestore.All`アクセス許可。
- 論理的に削除されたエージェント ID 管理主体を完全に削除するための `AgentIdentityBlueprintPrincipal.ReadWrite.All` アクセス許可、または論理的に削除されたブループリント プリンシパルを完全に削除するための `AgentIdentity.ReadWrite.All`。
- 論理的に削除されたブループリント プリンシパルを復元するための `AgentIdentityBlueprintPrincipal.DeleteRestore.All` アクセス許可。
- 関連付けられたエージェント ユーザーを削除または復元するための `AgentIdUser.ReadWrite.IdentityParentedBy` アクセス許可。

### ブループリントを削除する

エージェント ID オブジェクトの削除は、Microsoft Entra 管理センターではサポートされていません。 Microsoft Graph API または powerShell Microsoft Entraを使用して、ブループリントとエージェント ID を削除します。

ブループリント アプリケーションとブループリント プリンシパルは、個別の削除エンドポイントを持つ個別のディレクトリ オブジェクトです。 削除対象のオブジェクトのエンドポイントを使用し、その後、他のオブジェクトと関連するエージェントの ID を個別に確認します。

Note

アプリケーションを削除すると、削除済みアイテム コンテナーに移動され、30 日以内に復元できます。 [agentIdentity 削除 API](https://learn.microsoft.com/ja-jp/graph/api/agentidentity-delete?view=graph-rest-beta&preserve-view=true) では、エージェント ID に対して同じ復旧期間が文書化されます。 Graph 削除 API 参照では、ブループリント アプリケーションまたはプリンシパルを削除しても、子エージェント ID または関連するエージェント ユーザー アカウントも削除されるかどうかは指定されていません。

## [Microsoft Graph API](#tab/microsoft-graph-api)
ブループリント アプリケーションを削除するには:

```http
DELETE https://graph.microsoft.com/v1.0/applications/{blueprint-app-object-id}
```

ブループリントのプリンシパルを削除する方法:

```http
DELETE https://graph.microsoft.com/v1.0/servicePrincipals/{blueprint-principal-object-id}
```

Note

アクセス許可と現在の動作については、Microsoft Graph の [delete application](https://learn.microsoft.com/ja-jp/graph/api/application-delete) 参照と [delete servicePrincipal](https://learn.microsoft.com/ja-jp/graph/api/serviceprincipal-delete) 参照を参照してください。

## [Microsoft Entra PowerShell](#tab/microsoft-entra-powershell)
ブループリント アプリケーションを削除するには:

```powershell
Connect-Entra -Scopes 'Application.ReadWrite.All'
Remove-EntraApplication -ObjectId '<blueprint-app-object-id>'
```

ブループリントのプリンシパルのみを削除するには、次の手順に従ってください。

```powershell
Connect-Entra -Scopes 'Application.ReadWrite.All'
Remove-EntraServicePrincipal -ObjectId '<blueprint-principal-object-id>'
```

---

パブリック Graph API参照では、アドレス指定されたオブジェクトの削除について説明しますが、子エージェント ID または関連するエージェント ユーザー アカウントの連鎖動作は指定していません。 削除する前にオブジェクト ID を記録し、後で個別に状態を確認します。 詳細については、「[エージェント ID の削除](https://learn.microsoft.com/ja-jp/entra/agent-id/concept-agent-identity-deletion)」を参照してください。

重要

ブループリント アプリケーションまたはプリンシパルを復元すると、関連オブジェクトが復元されると想定しないでください。 子エージェント ID または関連付けられているユーザー アカウントが論理的に削除された場合は、そのオブジェクトを個別に復元または管理します。

### エージェント ID を削除する

agentIdentity 固有の Graph 操作を使用して、1 つのエージェント ID を削除します。 API はオブジェクトを一時コンテナーに移動し、その一時コンテナー内で 30 日以内に復元できます。

```http
DELETE https://graph.microsoft.com/beta/servicePrincipals/{agent-identity-object-id}/microsoft.graph.agentIdentity
```

API のアクセス許可と現在の動作については、「[Delete agentIdentity](https://learn.microsoft.com/ja-jp/graph/api/agentidentity-delete?view=graph-rest-beta&preserve-view=true)」を参照してください。

### ブループリント プリンシパルを復元する

論理的に削除されたブループリント プリンシパルは、30 日以内に復元できます。 アプリケーションを復元しても、関連付けられているサービス プリンシパルは自動的に復元されないため、ブループリント プリンシパルを個別に復元します。 エージェント ID オブジェクトの復元は、Microsoft Entra 管理センターではサポートされていません。 Microsoft Graph API または Microsoft Entra PowerShell を使用します。 詳細については、「 [削除済みアイテムの復元](https://learn.microsoft.com/ja-jp/graph/api/directory-deleteditems-restore)」を参照してください。

## [Microsoft Graph API](#tab/microsoft-graph-api)
```http
POST https://graph.microsoft.com/v1.0/directory/deletedItems/{blueprint-principal-object-id}/restore
```

## [Microsoft Entra PowerShell](#tab/microsoft-entra-powershell)
```powershell
Connect-Entra -Scopes 'AgentIdentityBlueprintPrincipal.DeleteRestore.All'
Restore-EntraDeletedDirectoryObject -Id '<blueprint-principal-object-id>'
```

---

### 子エージェント ID を復元する

エージェント ID が論理削除された場合は、そのオブジェクト ID を使用して復元します。

Note

Microsoft Graph `/directory/deletedItems` エンドポイントは、エージェント ID の種類によるフィルター処理をサポートしていません。 既知のオブジェクト ID、アプリ ID、または表示名を使用して、削除されたサービス プリンシパルのクエリを実行し、クライアント側で結果をフィルター処理して、正しいエージェント ID を識別します。

## [Microsoft Graph API](#tab/microsoft-graph-api)
1. 論理的に削除されたサービス プリンシパルを一覧表示して、影響を受けるエージェント ID を見つけます。

    ```http
    GET https://graph.microsoft.com/v1.0/directory/deletedItems/microsoft.graph.servicePrincipal
    ```
2. クライアント側の結果をフィルター処理して、ブループリントにリンクされているエージェント ID を特定し、それぞれを復元します。

    ```http
    POST https://graph.microsoft.com/v1.0/directory/deletedItems/{agent-identity-object-id}/restore
    ```

## [Microsoft Entra PowerShell](#tab/microsoft-entra-powershell)
```powershell
Connect-Entra -Scopes 'Application.ReadWrite.All'

# List deleted service principals and identify agent identities
Get-EntraDeletedServicePrincipal

# Restore each agent identity individually
Restore-EntraDeletedDirectoryObject -Id '<agent-identity-object-id>'
```

---

### エージェント ID オブジェクトを完全に削除する

Graph APIリファレンスでは、エージェント ID 固有のクォータや、削除後にいつ再び利用可能になるかは示されていません。 容量計画の前に、現在のMicrosoft Entraサービスの制限を確認します。

Caution

完全に削除されたオブジェクトは復元できません。 オブジェクトが不要になったと確信している場合にのみ、オブジェクトを完全に削除します。

## [Microsoft Graph API](#tab/microsoft-graph-api)
論理的に削除されたエージェント ID を完全に削除します。

```http
DELETE https://graph.microsoft.com/v1.0/directory/deletedItems/{agent-identity-object-id}
```

論理的に削除されたブループリント プリンシパルを完全に削除します。

```http
DELETE https://graph.microsoft.com/v1.0/directory/deletedItems/{blueprint-principal-object-id}
```

論理的に削除されたブループリント アプリケーションを完全に削除します。

```http
DELETE https://graph.microsoft.com/v1.0/directory/deletedItems/{blueprint-app-object-id}
```

## [Microsoft Entra PowerShell](#tab/microsoft-entra-powershell)
論理的に削除されたエージェント ID を完全に削除します。

```powershell
Connect-Entra -Scopes 'AgentIdentity.ReadWrite.All'
Remove-EntraDeletedDirectoryObject -DirectoryObjectId '<agent-identity-object-id>'
```

論理的に削除されたブループリント プリンシパルを完全に削除します。

```powershell
Connect-Entra -Scopes 'AgentIdentityBlueprintPrincipal.ReadWrite.All'
Remove-EntraDeletedDirectoryObject -DirectoryObjectId '<blueprint-principal-object-id>'
```

論理的に削除されたブループリント アプリケーションを完全に削除します。

```powershell
Connect-Entra -Scopes 'Application.ReadWrite.All'
Remove-EntraDeletedDirectoryObject -DirectoryObjectId '<blueprint-app-object-id>'
```

---

### エージェントのユーザー アカウント

agentIdentity 削除 API では、関連付けられているエージェント ユーザーのアカウントに対する処理は指定されていません。 ユーザー オブジェクトを個別に確認します。 アカウントが不要になっていることを確認した場合は、個別に削除してください。

## [Microsoft Graph API](#tab/microsoft-graph-api)
```http
DELETE https://graph.microsoft.com/beta/users/microsoft.graph.agentUser/{agent-user-object-id}
```

API のアクセス許可と現在の動作については、「 [agentUser の削除](https://learn.microsoft.com/ja-jp/graph/api/agentuser-delete?view=graph-rest-beta&preserve-view=true)」を参照してください。

## [Microsoft Entra PowerShell](#tab/microsoft-entra-powershell)
```powershell
Connect-Entra -Scopes 'AgentIdUser.ReadWrite.IdentityParentedBy'
Remove-EntraUser -UserId '<agent-user-object-id>'
```

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/integrate-aws-agent"} -->
## Microsoft Entra エージェント IDで AWS ワークロード ID を使用する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/integrate-aws-agent
- Summary: AWS トークンを使用してエージェント ID トークンを取得し、保護された API を呼び出します。

アマゾン ウェブ サービス (AWS) でホストされているエージェントが Microsoft Entra で保護されているリソースにエージェント自身としてアクセスする場合、ワークロード ID フェデレーションを使用します。 AWS セキュリティ トークン サービス (STS) は、有効期間の短い JSON Web トークン (JWT) を発行します。 Microsoft Entra ID では、そのトークンをエージェント ID ブループリントのフェデレーション資格証明として受け入れます。

このパスでは、アプリ専用アクセスがサポートされます。 ユーザーを認証したり、On-Behalf-Of フローを実行したりすることはありません。

### Prerequisites

- [エージェント ID ブループリント](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint)と[エージェント ID](https://learn.microsoft.com/ja-jp/entra/agent-id/create-delete-agent-identities)。
- ホストされるワークロードの AWS IAM ロール。
- AWS IAM アウトバウンド ID フェデレーションを有効にし、IAM ロールを更新するためのアクセス許可。
- エージェント ID に割り当てられたアプリケーションのアクセス許可、アプリ ロール、またはリソース ロール。
- この例の現在の `boto3`および`requests` パッケージを持つ Python 3。
- AWS ワークロード ロールとして認証された実行環境。 そこで `boto3` が、関連のない開発者 ID ではなくそのロールを使用するように、この例を実行します。

### AWS アウトバウンド ID フェデレーションを有効にする

AWSアカウントに対して機能を有効にします:

```azurecli
aws iam enable-outbound-web-identity-federation
```

AWS によって返されたアカウント固有の発行者 URL を記録します。 `GetWebIdentityToken` API にはリージョン STS エンドポイントが必要であり、グローバル エンドポイント経由では使用できません。

Microsoft Entra ID 向けのトークンのみを要求するアクセス許可をワークロード ロールに付与します。

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "sts:GetWebIdentityToken",
      "Resource": "*",
      "Condition": {
        "ForAllValues:StringEquals": {
          "sts:IdentityTokenAudience": "api://AzureADTokenExchange"
        },
        "NumericLessThanEquals": {
          "sts:DurationSeconds": 300
        }
      }
    }
  ]
}
```

AWS に関する詳細な手順については、「[アウトバウンド ID フェデレーションの使用開始](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_getting_started.html)」を参照してください。

### AWS ID をブループリントに追加する

フェデレーション資格情報をエージェント ID ブループリントに追加します。

1. Microsoft Entra 管理センターでブループリントを開きます。
2. [**資格情報**&gt;**フェデレーション資格情報**&gt;**資格情報の追加**を選択します。
3. **[その他の発行者]** を選択します。
4. AWS アカウント固有の発行者 URL を入力します。
5. IAM ロール ARN をサブジェクトとして入力します (例: `arn:aws:iam::<account-id>:role/<role-name>`)。
6. audience として `api://AzureADTokenExchange` を入力します。
7. 資格情報を追加します。

発行者、サブジェクト、および対象は、AWS トークン内の `iss`、`sub`、および `aud` クレームと正確に一致する必要があります。 ワイルドカードはサポートされていません。 詳細については、「[エージェント ID ブループリントにフェデレーション資格証明を追加する](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-blueprint#add-a-federated-credential)」および「[AWS 送信トークン要求](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_token_claims.html)」を参照してください。

### エージェント ID へのアクセスを許可する

エージェント ID に、ターゲット API に必要なアプリケーションのアクセス許可またはリソース ロールを付与します。 フェデレーション資格証明によって認証されるのはブループリントのみで。ダウンストリーム リソースへのアクセスは承認されません。

カスタム API の場合は、アプリケーション ロールを公開して割り当てます。 Azure リソースの場合は、エージェント ID に必要なAzure ロールを割り当てます。

### AWS トークンをExchangeする

依存関係の例をインストールします。

```bash
pip install --upgrade boto3 requests
```

次の例では、AWS トークンを取得し、それをエージェント ID リソース トークンと交換し、保護された API を呼び出します。

```python
import boto3
import requests

TENANT_ID = "<tenant-id>"
BLUEPRINT_CLIENT_ID = "<agent-identity-blueprint-client-id>"
AGENT_ID_CLIENT_ID = "<agent-identity-client-id>"
RESOURCE_SCOPE = "api://<resource-client-id>/.default"
RESOURCE_URL = "https://api.contoso.com/data"

token_endpoint = (
    f"https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/token"
)

def exchange_token(client_id, scope, assertion, fmi_path=None):
    data = {
        "client_id": client_id,
        "scope": scope,
        "grant_type": "client_credentials",
        "client_assertion_type":
            "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
        "client_assertion": assertion,
    }
    if fmi_path:
        data["fmi_path"] = fmi_path

    response = requests.post(token_endpoint, data=data, timeout=30)
    response.raise_for_status()
    return response.json()["access_token"]

sts = boto3.client("sts", region_name="<aws-region>")
aws_token = sts.get_web_identity_token(
    Audience=["api://AzureADTokenExchange"],
    SigningAlgorithm="RS256",
    DurationSeconds=300,
)["WebIdentityToken"]

blueprint_token = exchange_token(
    BLUEPRINT_CLIENT_ID,
    "api://AzureADTokenExchange/.default",
    aws_token,
    AGENT_ID_CLIENT_ID,
)

resource_token = exchange_token(
    AGENT_ID_CLIENT_ID,
    RESOURCE_SCOPE,
    blueprint_token,
)

resource_response = requests.get(
    RESOURCE_URL,
    headers={"Authorization": f"Bearer {resource_token}"},
    timeout=30,
)
resource_response.raise_for_status()
```

AWS アサーション、ブループリント トークン、またはリソース トークンをログに記録しないでください。 AWS トークンは保存せず、やり取りのたびに新しいものを要求するようにしてください。

リソース呼び出しで、API の予想される成功応答が返されることを確認します。 AWS トークン要求が失敗した場合は、ワークロードロール、リージョン STS エンドポイント、および送信フェデレーションアクセス許可を確認します。 Microsoft Entra でのやり取りに失敗した場合は、ブループリントのフェデレーション資格証明と選択したエージェント ID を確認します。 リソース呼び出しのみが失敗する場合は、リソース スコープとエージェント ID に割り当てられているアクセス許可を確認します。フェデレーションが成功しても API アクセスは許可されません。

エージェント ID の交換については、 [エージェント自律アプリの OAuth フロー](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-autonomous-app-oauth-flow)を参照してください。 AWS トークン API については、 [GetWebIdentityToken](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetWebIdentityToken.html) を参照してください。

### テスト アクセスのクリーンアップ

この統合が必要なくなったら、テスト専用リソースのアクセス許可とフェデレーション資格証明を削除します。 ロールのアクセス許可を削除するか、アカウント全体の送信フェデレーションを無効にする前に、AWS アカウント所有者と調整します。他のワークロードはそれらに依存する可能性があります。 残りのエージェントによってそれらのリソースが使用されていない場合にのみ、エージェント ID またはブループリントを削除します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/integrate-aws-bedrock-agent"} -->
## Microsoft Entra エージェント IDを使用して Amazon Bedrock エージェントをセキュリティで保護する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/integrate-aws-bedrock-agent
- Summary: Microsoft Entra ID認証 SDK サイドカーを使用して、Amazon Bedrock エージェントに ID を追加します。 次に、保護された API を呼び出します。

この記事では、Microsoft Entra ID Auth SDK サイドカーを [Amazon Bedrock](https://aws.amazon.com/bedrock/) エージェントで使用する方法について説明します。 サイドカーは、Microsoft Entraブループリント資格情報を保持し、ダウンストリーム アクセス トークンを取得してキャッシュし、承認ヘッダーをエージェントに返します。 エージェントは Bedrock に対して選択した AWS 資格情報を保持し、保護された API への要求に認証ヘッダーを付与します。

### 前提条件

開始する前に、以下の項目があることを確認します:

- Microsoft Entra のテナント。
- Microsoft Entra と任意の Azure デプロイ リソース用の Azure サブスクリプション。
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (macOS/Windows) または Docker Engine with Compose v2 (Linux)。
- [PowerShell 7 以降](https://learn.microsoft.com/ja-jp/powershell/scripting/install/installing-powershell)。
- [Azure CLI](https://learn.microsoft.com/ja-jp/cli/azure/install-azure-cli)。
- [AWS CLI v2](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)。
- Anthropic Claude 3 Haiku (またはお好みのモデル) に対して Bedrock モデル アクセスが有効になっている AWS アカウント。 AWS Bedrock コンソールの**モデル アクセス**&gt;内の**管理モデルアクセス**で、アクセスを有効にします。
- 初回の Microsoft Entra のセットアップと同意には、**グローバル管理者** ロールが必要です。 [Privileged Identity Management (PIM)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure) を使用して、必要な場合にのみこのロールをアクティブ化します。

### サンプル リポジトリを複製する

1. リポジトリを複製し、AWS サンプルディレクトリに移動します。

    ```bash
    git clone https://github.com/microsoft/entra-agentid-samples.git
    cd entra-agentid-samples/sidecar/aws
    ```

### アーキテクチャを確認する

Microsoft Entra ID認証 SDK サイドカーは、エージェントとMicrosoft Entra IDの間のトークン ブローカーです。 エージェントはサイドカーから `Authorization` ヘッダーを要求し、そのヘッダーをダウンストリーム API に渡します。 Bedrock 認証は分離されたままです。エージェント コンテナーは、モデル推論用に構成した AWS 資格情報を使用します。

[Image: Bedrock エージェント、サイドカー、Microsoft Entra ID、Weather API の間のトークン フローを示す図。]

このサンプルでは、Docker ブリッジ ネットワーク上で次の 3 つのコンテナーを実行します。

- **`llm-agent-aws`:** チャット UI と、推論のために Amazon Bedrock (Claude) を呼び出す LangGraph ReAct エージェントを備えた Flask アプリ。 ポート 3001 で公開されます。
- **`agent-id-sidecar-aws`:**  公式の Microsoft Entra ID 認証 SDK (サイドカー) コンテナー。 トークンを取得してキャッシュします。 ホスト ポートなし。Docker ネットワーク内からのみ到達可能です。
- **`weather-api-aws`:** すべての要求でエージェントの JWT (署名、発行者、有効期限、対象ユーザー) を検証し、気象データを返すダウンストリーム API。

要求は次のステップを通過します。

1. `http://localhost:3001`のチャット UI にクエリを入力します。
2. Flask アプリは、LangGraph ReAct エージェントを介して AWS Bedrock (Claude) にクエリを送信します。
3. Claude は気象データが必要だと判断すると、 `get_weather` ツールを呼び出します。
4. このツールは、 `GET /AuthorizationHeader?AgentIdentity={agentId}`を呼び出してサイドカーに承認ヘッダーを要求します。
5. サイドカーは、クライアント資格情報を使用してMicrosoft Entra IDに対して認証を行います。 OBO の場合は、サインインしているユーザーのトークンも交換します。
6. Microsoft Entra ID はダウンストリーム アクセス トークン (TR) をサイドカーに返します。
7. サイドカーは、認可ヘッダーをエージェントに返します。
8. エージェントは、Weather API に認可ヘッダーを渡します。
9. weather API は TR を検証し、天気 JSON 応答を返します。

#### トークン フローを理解する

ID 交換には、次の 3 つのトークンが関係します。

| トークン | 発行先 | の場合 | どのように |
| --- | --- | --- | --- |
| **Tc** | サインインしているユーザー | OBO フローのみ | ブラウザーで MSAL.js する |
| **T1** | ブループリント アプリ | 両方のフロー | サイドカー (クライアント資格情報) |
| **TR** | ダウンストリーム API のエージェント識別情報 | 両方のフロー | サイドカー アプリ専用 (自律型) または OBO 交換 |

自律フローでは、サイドカーはクライアント資格情報を使用して T1 を取得し、ダウンストリーム API にスコープされた TR と交換します。 OBO フローでは、サイドカーも Tc (ユーザーのトークン) を受け取り、OBO 交換を実行して、サインインしているユーザーの代わりに動作する TR を取得します。

このセットアップでは、チャット UI (ポート 3001) のみがホストに公開されます。 サイドカーと気象 API は Docker ネットワーク内でのみ到達可能であり、明確なセキュリティ境界が確立されます。

### 実行モードと ID フローを選択する

このサンプルでは、2 つの実行モードと、組み合わせることができる 2 つの ID フローがサポートされています。

| - | **自律型**(アプリのみ) | **OBO**(ユーザーの代理) |
| --- | --- | --- |
| **直接** (LLM なし) | 高速デモ手順。 トークンがフェッチされ、気象 API が直接呼び出されます。 | 同じですが、認証されたサイドカー エンドポイントをユーザー トークンと共に使用します。 |
| **Bedrock + LangChain** | LangGraph ReAct エージェントは、 `get_weather`を呼び出すタイミングを決定します。 | 同じですが、エージェントはツールの実行時にユーザー トークンを渡します。 |

**直接**モードを使用して、AWS Bedrock アクセスを必要とせずに、トークン フローをエンドツーエンドで確認します。 エージェントエクスペリエンス全体を実現するために **Bedrock** モードに切り替えます。

### AWS 認証レベルを選択する

このサンプルでは、Amazon Bedrock に対して認証する 3 つの方法がサポートされています。 環境に一致するレベルを選択します。

- **一時的な STS 資格情報:** AWS SSO を使用したローカル開発に最適です。 `AWS_ACCESS_KEY_ID` ファイルで`AWS_SECRET_ACCESS_KEY`、`AWS_SESSION_TOKEN`、および`.env`を設定します。 これらの資格情報は、約 1 時間後に有効期限が切れます。
- **Bedrock API キー:** デモやワークショップに最適です。 `AWS_BEARER_TOKEN_BEDROCK` ファイルに`.env`を設定します。 Bedrock のみにスコープされ、構成可能な有効期間があります。
- **OIDC フェデレーション:** 格納されている AWS シークレットの代わりにワークロード ID フェデレーションを使用します。 Azure Container Appsデプロイでは、`AWS_ROLE_ARN`、`AWS_WEB_IDENTITY_TOKEN_FILE`、およびトークン更新コンテナーが構成されます。

ヒント

Azureと AWS の間のワークロード ID フェデレーションを使用するデプロイについては、[Azure Container Appsデプロイ ガイド](https://github.com/microsoft/entra-agentid-samples/blob/dev/deploy/azure/container-apps/aws/README.md)を参照してください。 これは別のデプロイ パスです。 ローカルの Docker Compose 設定を変更せずに再利用するのではなく、構成と検証の手順に従います。

### Bedrock モデルを選択する

このサンプルは、Bedrock で最も安価なAnthropic モデルであり、ツール呼び出しをサポートしているため、既定では `us.anthropic.claude-3-haiku-20240307-v1:0` になります。 `us.` プレフィックスは、米国リージョン間をルーティングして可用性を高めるリージョン間推論プロファイルを示します。

サポートされているその他のモデル:

| モデル ID | 1K 入力トークンあたりのコスト | Notes |
| --- | --- | --- |
| `us.anthropic.claude-3-haiku-20240307-v1:0` | $0.00025 | 既定値。 高速、最も安い、ツールの呼び出しをサポートしています。 |
| `us.anthropic.claude-3-5-haiku-20241022-v1:0` | $0.0008 | \*\* より新しく、よりスマートで、手頃な価格のまま。 |
| `us.anthropic.claude-3-5-sonnet-20241022-v2:0` | $0.003 | 最高の品質/コスト比。 |

`BEDROCK_MODEL_ID` ファイルで`.env`を設定して、既定値をオーバーライドします。 呼び出す前に、 **AWS Bedrock コンソール**&gt;**Model アクセス** で各モデルを有効にする必要があります。

### Microsoft Entra オブジェクトを作成する (初回セットアップ)

以前のセットアップを再利用する場合は、 環境変数の構成にスキップする前に、ブループリント、エージェント ID、必要なアクセス許可、サイドカー資格情報がまだ有効であることを確認します。 設定された `BLUEPRINT_APP_ID` だけでは、準備完了とは言えません。 OBO を使用する予定の場合は、SPA の構成も確認してください。

テナントごとに次のコマンドを 1 回実行して、OBO サインインに使用されるエージェント ID ブループリント、エージェント ID、および SPA アプリを作成します。

1. 「エージェント ID ブループリントの作成」および「エージェント ID の作成」の PowerShell ワークフローに従って、自律フローの [エージェント ID ブループリント](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint) と [エージェント ID を作成します](https://learn.microsoft.com/ja-jp/entra/agent-id/create-delete-agent-identities)。 最後に、次の情報が表示されます。

    - **`TENANT_ID`:**  お客様の Microsoft Entra テナント ID。
    - **`BLUEPRINT_APP_ID`:** ブループリント アプリ登録のクライアント ID。
    - **`BLUEPRINT_CLIENT_SECRET`:** ローカル開発にサイドカーで使用するクライアント シークレット。
    - **`AGENT_CLIENT_ID`:** ブループリントから作成されたエージェント ID のクライアント ID。
2. (省略可能)SPA アプリを作成し、OBO を構成します。 この手順は、OBO ID フローを使用する場合にのみ必要です。

    次のスクリプトを実行して SPA アプリの登録を作成し、ブループリントで OBO アクセス許可を構成します。 スクリプトは SPA リダイレクト URI を登録し、必要な委任されたアクセス許可を付与します。

    **Bash:**

    ```bash
    bash ../../scripts/setup-obo-client-app.sh
    bash ../../scripts/setup-obo-blueprint.sh
    ```

    **PowerShell**:

    ```powershell
    pwsh ../../scripts/setup-obo-client-app.ps1
    pwsh ../../scripts/setup-obo-blueprint.ps1 `
        -TenantId        '<TENANT_ID>' `
        -BlueprintAppId  '<BLUEPRINT_APP_ID>' `
        -AgentAppId      '<AGENT_CLIENT_ID>' `
        -ClientSpaAppId  '<CLIENT_SPA_APP_ID>'
    ```

このサンプルの SPA リダイレクト URI は `http://localhost:3001` です (ポート 3001、3003 ではありません)。 この URI が登録されていることを確認します。

### 環境変数を構成する

サイドカーは、`AzureAd__ClientCredentials__0__SourceType`の`docker-compose.yml`設定を使用して、複数の資格情報の種類をサポートします。

- **`ClientSecret`:** ローカル開発のみ。 サンプルには、この型が含まれています。
- **`SignedAssertionFromManagedIdentity`:**  Azureにデプロイされます。 ゼロ シークレット。運用環境に推奨されます。
- **`KeyVault`:**  Azure Key Vaultからの証明書。
- **`StoreWithThumbprint`:** ローカル コンピューター ストアの証明書。

1. 含まれているテンプレートからローカル `.env` 構成ファイルを作成します。 ローカル開発では、このファイルはサイドカーに Microsoft Entra 資格情報を、エージェント コンテナーに AWS 資格情報を提供します。

    **Bash:**

    ```bash
    cp .env.example .env
    ```

    **PowerShell**:

    ```powershell
    Copy-Item .env.example .env
    ```
2. `.env` ファイルに次の変数を設定します。

    - **`TENANT_ID`:** お使いの Microsoft Entra テナント ID。
    - **`BLUEPRINT_APP_ID`:** ブループリント アプリ登録のクライアント ID。 サイドカーはこのアプリとして認証を行います。
    - **`BLUEPRINT_CLIENT_SECRET`:** ローカル開発にサイドカーで保持されるブループリント クライアント シークレット。
    - **`AGENT_CLIENT_ID`:** お使いのエージェント ID のクライアント ID。 エージェントは、それを `AgentIdentity` クエリ パラメーターに渡します。
    - **`CLIENT_SPA_APP_ID`:** MSAL.js でブラウザー サインインに使用される SPA アプリ ID (OBO のみ)。
    - **`AWS_REGION`:**`us-east-2` などの Bedrock 用の AWS リージョン。
    - **`BEDROCK_MODEL_ID`:** モデルID。 既定値: `us.anthropic.claude-3-haiku-20240307-v1:0`。
    - **`VALIDATE_TOKEN_SIGNATURE`:** 既定値は `true` です。 weather API で JWKS 署名の検証をスキップするには、 `false` に設定します (デバッグのみ)。
3. 選択したレベルに基づいて AWS 資格情報を追加します。

    - **階層 A (STS):**`AWS_ACCESS_KEY_ID`、`AWS_SECRET_ACCESS_KEY`、および`AWS_SESSION_TOKEN`を設定します。
    - **レベル B (API キー):**`AWS_BEARER_TOKEN_BEDROCK`を設定します。
    - **レベル C (OIDC):**`.env`ではなく、プラットフォームのアプリ設定を使用して構成されます。

ヒント

以前のセッションの `.env` が既にある場合は、AWS の資格情報を更新するだけで済みます (STS トークンは約 1 時間後に期限切れになります)。 直接スキップして スタックを開始します。

### スタックを開始する

1. Docker Desktop (または Docker エンジン) がコンピューター上で実行されていることを確認します。
2. コンテナー イメージをビルドし、デタッチ モードで 3 つのサービス (エージェント、サイドカー、天気 API) をすべて開始します。

    ```bash
    docker compose up --build -d
    ```
3. 状態エンドポイントのクエリを実行して、すべてのコンテナーが正常に開始されたことを確認します。 応答は、エージェントが AWS Bedrock に到達できるかどうかを報告します。

    **Bash:**

    ```bash
    curl http://localhost:3001/api/status
    ```

    **PowerShell**:

    ```powershell
    Invoke-RestMethod http://localhost:3001/api/status
    ```

    `bedrock_available: true`を示す応答が表示されます (AWS 資格情報なしで Direct モードを使用している場合は`false`)。

Important

`.env`を更新する場合 (たとえば、期限切れの STS 資格情報を更新する場合)、`docker compose restart`環境変数は再読み込みされません。 `docker compose up -d --force-recreate llm-agent-aws` を代わりに使用します。

### チャット UI を使用してクエリを送信する

1. ブラウザーで `http://localhost:3001` を開きます。
2. ヘッダー バーを使用してデモを構成します。

    - **実行モード:**`Direct` (LLM をスキップ) または `Bedrock` (Claude の LangChain ReAct エージェント)。
    - **ID フロー:**`Autonomous` (アプリ専用トークン) または `OBO` (サインインしているユーザーに対して機能します)。

    最初のチェックでは、 **Direct** with **Autonomous** を使用して、Bedrock とブラウザーのサインインとは別にサイドカーと保護された API をテストします。 成功したら、必要なシナリオに対して Bedrock または OBO を選択します。
3. **OBO** を選択した場合は、MSAL.js ポップアップで **[サインイン**] を選択して認証します。
4. *"Weather in Dallas?"* のようなクエリを入力し、[**送信**] を選択します。
5. 右側の **[ID トレース** ] パネルで、すべてのトークン交換と API 呼び出しの詳細な内訳を確認します。 パネルには、デコードされた要求を含む各トークン (Tc、T1、TR) の色分けされた JWT カードが表示されます。

保護された気象 API 呼び出しが成功し、気象データが返されることを確認してから続行します。 実行中のコンテナーまたは `bedrock_available: true` は、サイドカー トークンの取得も API 承認も検証しません。 トークンを保持するトレースはローカルに保持し、スクリーンショットやサポート要求には含めないでください。

### 一般的な問題のトラブルシューティング

想定どおりに動作しない場合は、次の表で一般的な問題と修正プログラムを確認してください。

| 現象 | 考えられる原因 | 固定 |
| --- | --- | --- |
| `/api/status` shows `bedrock_available: false` | AWS の資格情報が見つからないか期限切れであるか、モデルアクセスが許可されていません。 | `docker logs llm-agent-aws` を確認します。 `aws sso login`を使用して STS 資格情報を更新します。 Bedrock コンソールでモデルを有効にします。 |
| Bedrock からの `ExpiredTokenException` | STS セッション トークン (階層 A) の有効期限が切れています。 | 新しい資格情報を `.env`に貼り付け、 `docker compose up -d --force-recreate llm-agent-aws`実行します。 |
| `AccessDeniedException` on `InvokeModel` | IAM プリンシパルに `bedrock:InvokeModel` アクセス許可がない、またはモデルアクセスが有効になっていません。 | モデルと推論プロファイルの ARN に `bedrock:InvokeModel` を付与します。 |
| `ValidationException: invalid model identifier` | リージョンでモデルがホストされていないか、 `us.` 推論プロファイルの代わりにベア モデル ID を使用しました。 | `us.`プレフィックス付きの推論プロファイル ID (たとえば、`us.anthropic.claude-3-haiku-20240307-v1:0`) を使用します。 |
| Weather API が返す `401 Unauthorized` | トークン テナントの不一致、期限切れのシークレット、または署名の確認に失敗しました。 | `TENANT_ID`がブループリントのテナントと一致するかどうかを確認します。 サイドカー ログを確認します。 |
| ツールを呼び出さずに LLM が応答する | クエリがツールの形を明確にしていなかったか、モデルがツール呼び出しをサポートしていません。 | Claude 3 Haiku 以降を使用します。 要求を *" &lt;市外の天気&gt;?"* と表現します。 |
| OBO サインイン ポップアップがブロックされました | ブラウザー ポップアップ ブロック。 | `localhost:3001`のポップアップを許可します。 |
| OBO 中にサイドカーからの `4xx` | `CLIENT_SPA_APP_ID` が見つからないか、SPA リダイレクト URI が一致しません。 | `setup-obo-client-app`を再実行します。 `http://localhost:3001` が SPA のリダイレクト URI にあることを確認します。 |

トラブルシューティングの手順に従っても問題が解決しない場合は、コンテナー ログを直接調べます。 各サービスは、独自のコンテナーにログを記録します。

```bash
docker logs llm-agent-aws          # Agent app: Bedrock calls, tool invocations
docker logs agent-id-sidecar-aws   # Sidecar: token acquisition, credential errors
docker logs weather-api-aws        # Weather API: JWT validation, request handling
```

### リソースをクリーンアップする

テストが完了したら、ローカル コンテナーを停止してシステム リソースを解放します。 再起動を高速化するためにイメージを保持するかどうかに基づいて、次のいずれかのクリーンアップ オプションを選択します。

Important

`docker compose down` は、ローカル Docker コンテナーのみを削除します。 Microsoft Entra オブジェクト (エージェント ブループリント、エージェント ID、SPA アプリの登録) はテナント側の状態であり、保持されます。 不要になった場合は、Microsoft Entra 管理センターで手動で削除します。

他のサンプルまたはエージェントで使用されていないことを確認した後、このテスト用に作成されたオブジェクトのみを削除します。 資格情報が不要になったら、ローカル `.env` ファイルを削除してください。

```bash
# Stop containers but keep volumes and images for faster restarts
docker compose down

# Remove everything including volumes and images
docker compose down -v --rmi all
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/integrate-copilot-studio-agent"} -->
## Copilot StudioでMicrosoft Entra エージェント IDを使用する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/integrate-copilot-studio-agent
- Summary: Copilot Studio が新しいエージェント用に作成する Agent ID を見つけて管理します。

Microsoft Copilot Studioは新しいエージェントごとにMicrosoft Entra エージェント IDを自動的に作成します。 Copilot Studioは、ブループリント、エージェント ID、プラットフォームの資格情報を管理します。 ID を登録したり、トークンの取得を実装したりすることはありません。

エージェント ID の自動作成は新しいエージェント用に組み込まれており、オフにすることはできません。 統合の展開前に作成されたエージェントは、移行が完了するまで、従来のアプリ登録を引き続き使用できます。

### エージェントを作成する

[Copilot Studio でエージェントを作成および削除する](https://learn.microsoft.com/ja-jp/microsoft-copilot-studio/authoring-first-bot)に従って、エージェントを作成します。 Copilot Studioは、エージェントのライフサイクルの一部としてエージェント ID を作成します。

最初のエージェント ID が作成されると、Copilot Studio により **Microsoft Copilot Studio エージェント ID のブループリント** がテナントに追加されます。 Copilot Studioは、この共有ブループリントとその資格情報を管理します。

Copilot Studio エージェント用に別のブループリントまたはエージェント ID を作成しないでください。

### エージェント ID を検索する

1. Copilot Studio でエージェントを開きます。
2. **設定**&gt;**詳細**の順に移動します。
3. **メタデータ** を展開します。
4. **Entra エージェント ID**の GUID をコピーします。
5. GUID を使用して、[Microsoft Entra 管理センター](https://entra.microsoft.com)内のエージェント ID を見つけます。

現在のライフサイクル、メタデータ、および削除の動作については、[Copilot Studioでの Entra エージェント ID の管理に関する](https://learn.microsoft.com/ja-jp/microsoft-copilot-studio/admin-use-entra-agent-identities)ページを参照してください。

### コネクタのアクセス許可を確認する

エージェントを発行すると、Copilot Studioは Power Platform コネクタの API アクセス許可をエージェント ID にアタッチします。 Microsoft Entra IDでこれらのアクセス許可を確認し、エージェントのコネクタとデータ ポリシーを目的のシナリオに合わせて維持します。

Copilot Studioは、コネクタのランタイムとプラットフォームの資格情報を管理します。 エージェント ID に資格情報を追加しないでください。

### 既存のエージェントを処理する

古いエージェントでは、引き続きアプリ登録 ID が使用される場合があります。 プラットフォームの移行を待機するか、セルフサービス移行プロセスを使用できます。

現在の移行オプションについては、「[Copilot Studio エージェントをMicrosoft Entra エージェント IDに移行する」](https://learn.microsoft.com/ja-jp/microsoft-copilot-studio/govern-migrate-api-entra-agent-identity)を参照してください。 このドキュメントの計画ガイダンスについては、[Microsoft Entra エージェント ID を使用して Copilot Studio エージェントを再作成する](https://learn.microsoft.com/ja-jp/entra/agent-id/migrate-copilot-studio-agents-to-agent-id)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/integrate-google-cloud-agent"} -->
## Microsoft Entra エージェント ID で Google Cloud ワークロード ID を使用する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/integrate-google-cloud-agent
- Summary: Google トークンを使用して Agent ID トークンを取得し、保護された API を呼び出します。

Google Cloud でホストされているエージェントがMicrosoft Entraで保護されたリソースをそれ自体として呼び出す場合は、ワークロード ID フェデレーションを使用します。 Google は、ワークロードのサービス アカウント用に、有効期間の短い OpenID Connect ID トークンを発行します。 Microsoft Entra ID では、そのトークンをエージェント ID ブループリントのフェデレーション資格証明として受け入れます。

このパスでは、アプリ専用アクセスがサポートされます。 ユーザーを認証したり、On-Behalf-Of フローを実行したりすることはありません。

### Prerequisites

- [エージェント ID のブループリント](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint)と[エージェント ID](https://learn.microsoft.com/ja-jp/entra/agent-id/create-delete-agent-identities)。
- ワークロードにアタッチされている Google クラウド サービス アカウント。
- サービス アカウントの一意の数値 ID。
- エージェント ID に割り当てられたアプリケーション アクセス許可、アプリ ロール、またはリソース ロール。
- 例では `requests` パッケージ付きの Python 3 を使用します。
- メタデータ サーバーが使用可能な、サポートされている Google Cloud ワークロード。 構成されていないローカル ワークステーションではなく、目的のサービス アカウントをアタッチして、そのワークロードで例を実行します。

### ブループリントに Google ID を追加する

フェデレーション資格情報をエージェント ID のブループリントに追加します。

1. Microsoft Entra 管理センターでブループリントを開きます。
2. [**資格情報**&gt;**フェデレーション資格情報**&gt;**資格情報の追加**を選択します。
3. **[その他の発行者]** を選択します。
4. 発行者として「 `https://accounts.google.com` 」と入力します。
5. サービス アカウントの一意の数値 ID を件名として入力します。
6. audience として `api://AzureADTokenExchange` を入力します。
7. 資格情報を追加する。

値は Google トークンと完全に一致している必要があります。

| フェデレーテッド資格情報 | Google トークン クレーム | Value |
| --- | --- | --- |
| Issuer | `iss` | `https://accounts.google.com` |
| Subject | `sub` | サービス アカウントの一意の ID |
| オーディエンス | `aud` | `api://AzureADTokenExchange` |

Microsoft の手順の詳細については、[Google Cloud ワークロードの ID を Microsoft Entra ID とフェデレーションする](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-google-cloud)を参照してください。 ブループリントの手順については、「 [エージェント ID ブループリントにフェデレーション資格情報を追加する」を](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-blueprint#add-a-federated-credential)参照してください。

### エージェント ID へのアクセスを許可する

エージェント ID に、ターゲット API に必要なアプリケーションのアクセス許可またはリソース ロールを付与します。 Google サービス アカウントとエージェント ID は別々の ID のままです。 フェデレーション資格証明により、Google ID がブループリントの認証を行い、対象リソースがエージェント ID を承認します。

### Google トークンをExchangeする

サンプル依存関係をインストールする:

```bash
pip install requests
```

次の例では、メタデータ サーバーに Google ID トークンを要求し、エージェント ID リソース トークンと交換して、保護された API を呼び出します。

```python
import requests

TENANT_ID = "<tenant-id>"
BLUEPRINT_CLIENT_ID = "<agent-identity-blueprint-client-id>"
AGENT_ID_CLIENT_ID = "<agent-identity-client-id>"
RESOURCE_SCOPE = "api://<resource-client-id>/.default"
RESOURCE_URL = "https://api.contoso.com/data"

token_endpoint = (
    f"https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/token"
)

def exchange_token(client_id, scope, assertion, fmi_path=None):
    data = {
        "client_id": client_id,
        "scope": scope,
        "grant_type": "client_credentials",
        "client_assertion_type":
            "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
        "client_assertion": assertion,
    }
    if fmi_path:
        data["fmi_path"] = fmi_path

    response = requests.post(token_endpoint, data=data, timeout=30)
    response.raise_for_status()
    return response.json()["access_token"]

metadata_response = requests.get(
    "http://metadata.google.internal/computeMetadata/v1/instance/"
    "service-accounts/default/identity",
    params={"audience": "api://AzureADTokenExchange"},
    headers={"Metadata-Flavor": "Google"},
    timeout=10,
)
metadata_response.raise_for_status()
google_token = metadata_response.text

blueprint_token = exchange_token(
    BLUEPRINT_CLIENT_ID,
    "api://AzureADTokenExchange/.default",
    google_token,
    AGENT_ID_CLIENT_ID,
)

resource_token = exchange_token(
    AGENT_ID_CLIENT_ID,
    RESOURCE_SCOPE,
    blueprint_token,
)

resource_response = requests.get(
    RESOURCE_URL,
    headers={"Authorization": f"Bearer {resource_token}"},
    timeout=30,
)
resource_response.raise_for_status()
```

メタデータ サーバーは、サービス アカウントがアタッチされているサポートされている Google Cloud ワークロードでのみ使用できます。 Google アサーション、ブループリント トークン、またはリソース トークンをログに記録しないでください。

リソース呼び出しで、API の予想される成功応答が返されることを確認します。 メタデータの取得に失敗した場合は、ホスティング環境とアタッチされたサービス アカウントを確認します。 Microsoft Entra Exchange でエラーが発生した場合は、構成された発行者、数値サービス アカウントのサブジェクト、対象を、必要な信頼設定値と照合してください。 リソース呼び出しのみが失敗した場合は、Google サービス アカウントのアクセス許可を変更するのではなく、そのスコープとエージェント ID に付与されているアクセス許可を確認します。

Google トークンの手順については、[「メタデータ サーバーから ID トークンを取得する」](https://cloud.google.com/docs/authentication/get-id-token#metadata-server)を参照してください。 エージェント ID の交換については、 [エージェント自律アプリの OAuth フロー](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-autonomous-app-oauth-flow)を参照してください。

### テスト アクセスのクリーンアップ

テストが完了したら、テスト専用リソースのアクセス許可とブループリントのフェデレーション資格情報を削除します。 エージェント ID またはブループリントは、残りのエージェントに必要がない場合にのみ削除します。 このクリーンアップの一環として、共有 Google サービス アカウントを削除したり、他のワークロードからデタッチしたりしないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/integrate-microsoft-foundry-agent"} -->
## Microsoft Foundry でMicrosoft Entra エージェント IDを使用する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/integrate-microsoft-foundry-agent
- Summary: 新しい Microsoft Foundry エージェントには、搭載されているエージェント ID を使用してください。

Microsoft Foundry には、Microsoft Entra エージェント IDのサポートが組み込まれています。 Foundry は、エージェント ID ブループリント、エージェント ID、プラットフォーム資格情報を作成して管理します。 クライアント シークレットを追加したり、エージェント ID トークン交換を実装したりすることはありません。

この統合を有効にするには、現在の Foundry エージェントのオブジェクトモデルを使用します。 レガシ モデルを使用するエージェントは、共有プロジェクト ID またはエージェント アプリケーション ID を引き続き使用します。

### Prerequisites

- [Microsoft Foundry プロジェクト](https://learn.microsoft.com/ja-jp/azure/foundry/how-to/create-projects)。
- プロジェクトでエージェントを作成するためのアクセス許可。
- エージェント ID に各ダウンストリーム リソースへのアクセスを許可するアクセス許可。

### エージェント ID を使用してエージェントを作成する

現在の Foundry エージェント モデルを使用して新しいエージェントを作成します。 新しいエージェントは次を受け取ります。

- 独自のエージェント ID のブループリント。
- 既定のインスタンスの一意のエージェント ID。
- 安定したエージェント エンドポイント。
- Foundry がトークン交換に使用する、プラットフォームで管理されるフェデレーション ID 資格情報。

[Microsoft Foundry エージェントの構成と共有](https://learn.microsoft.com/ja-jp/azure/foundry/agents/how-to/configure-agent)を参照して、エージェントを作成して構成します。

プロジェクトにレガシ エージェントが含まれている場合は、同じ定義から新しいエージェントを作成します。 Foundry では、一意のエージェント ID がレガシ エージェントにその場で追加されることはありません。 オプトインと移行の手順については、「[エージェント アプリケーションから新しい Microsoft Foundry エージェント モデルへの移行](https://learn.microsoft.com/ja-jp/azure/foundry/agents/how-to/migrate-agent-applications#migration-paths)」を参照してください。

### エージェント ID を確認する

エージェントを取得または検査し、 `instance_identity` が null ではないことを確認します。 null 以外の値は、現在のモデルで作成されたエージェントを識別します。

Foundry は、ブループリント認証情報とランタイム トークンの交換を管理します。 Foundry で管理されるブループリント用に別の認証情報を作成しないでください。

Foundry によって作成されるオブジェクトの詳細については、「[Microsoft Foundry のエージェント ID の概念](https://learn.microsoft.com/ja-jp/azure/foundry/agents/concepts/agent-identity#how-foundry-provisions-identities)」を参照してください。

### リソースへのアクセスを許可する

新しいエージェント ID には、最初からリソース権限はありません。 ツール呼び出しで使用されるエージェント ID へのアクセス権を付与します。

- Azure リソースの場合は、最小限の特権を持つAzure ロールを最も狭い実用的なスコープで割り当てます。
- カスタム API の場合は、必要なアプリケーションのアクセス許可またはアプリ ロールを割り当てます。
- 委任されたアクセスの場合は、サポート対象のユーザー委任接続を構成し、同意を得ます。

Azure ロールの割り当てにプリンシパル ID が必要な場合は、クライアント ID ではなくエージェント ID のオブジェクト ID を使用します。

サポートされているツールと承認モデルについては、「[Microsoft Foundry のアクセス許可とアクセス境界](https://learn.microsoft.com/ja-jp/azure/foundry/agents/concepts/agent-identity#permissions-and-access-boundaries)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/integrate-n8n-agent"} -->
## Microsoft Entra エージェント IDを使用して n8n エージェントをセキュリティで保護する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/integrate-n8n-agent
- Summary: Azure Container Apps に n8n をデプロイする。 次に、エージェント ID を使用して、Microsoft Graph またはその MCP サーバーを呼び出します。

この記事では、Azure Container Apps に [n8n](https://n8n.io/) をデプロイして、Microsoft Entra エージェント ID を使用するサンプル ワークフローを構成する方法について説明します。 Azure Developer CLI (`azd`) は、インフラストラクチャをプロビジョニングし、Microsoft Entra オブジェクトを作成して、n8n を構成します。

この統合では、Microsoft Entra ID認証 SDK サイドカーは使用されません。 [n8n-nodes-entraagentid](https://www.npmjs.com/package/@astaykov/n8n-nodes-entraagentid) コミュニティノードは n8n 内部で実行されます。 n8n 資格情報ストアからブループリント資格情報を読み取り、アクセス トークンを取得してキャッシュし、ダウンストリーム ワークフロー ノードで使用できるようにします。 このサンプルには、Microsoft Graphと Microsoft Graph MCP Server for Enterprise の自律 (アプリ専用) フローと代理 (OBO) フローが含まれています。

メモ

このサンプルでは、n8n 内の `n8n-nodes-entraagentid` コミュニティ ノードの使用を示します。 運用環境のAzureに n8n をデプロイするためのガイダンスではありません。

### 前提条件

開始する前に、以下の項目があることを確認します:

- Azure OpenAI (GPT-4o または同様のモデル)、Azure Database for PostgreSQL フレキシブル サーバー、および Azure Container Apps 用のクォータがある Azure サブスクリプション。
- オブジェクトの作成と管理者の同意の手順には、Microsoft Entra テナントの**グローバル管理者**ロールが必要です。 [Privileged Identity Management (PIM)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure) を使用して、必要な場合にのみこのロールをアクティブ化します。

**Azure Cloud Shell** (推奨) には、Azure CLI、Azure Developer CLI (`azd`)、PowerShell 7、Git など、必要なものがすべて最初からインストールされています。

Cloud Shellではなくローカルで実行している場合は、続行する前に次のツールをインストールしてください。

- [Azure Developer CLI (`azd`)](https://learn.microsoft.com/ja-jp/azure/developer/azure-developer-cli/install-azd) v1.9 以降。
- [Azure CLI (`az`)](https://learn.microsoft.com/ja-jp/cli/azure/install-azure-cli) v2.60 以降。
- [PowerShell 7.4 以降](https://learn.microsoft.com/ja-jp/powershell/scripting/install/installing-powershell)。
- [Microsoft.Entra PowerShell モジュール](https://learn.microsoft.com/ja-jp/powershell/entra-powershell/) v1.2 以降。
- Git。

デプロイ コマンドでサブスクリプション内のリソースを作成および管理できるように、Azure CLIと Azure Developer CLI の両方を認証します。

```bash
az login
azd auth login
```

### 複製とデプロイ

デプロイ全体は、Azureインフラストラクチャをプロビジョニングし、n8n を自動的に構成する 1 つの `azd up` コマンドを使用して実行されます。 n8n をデプロイするには、次の手順に従います。

1. [Azure Cloud Shell](https://shell.azure.com) を開き、**PowerShell** を選択します。
2. リポジトリを複製し、デプロイを開始します。

    ```bash
    git clone https://github.com/astaykov/n8n-aca.git && cd n8n-aca && azd auth login && azd up
    ```

    Azure Cloud Shellでは、`azd auth login` はデバイス コードを表示します。 表示された URL を開き、認証するコードを入力し、 `azd up` 自動的に続行します。
3. メッセージが表示されたら、次の値を指定します。

    - **環境名:** 任意の名前（たとえば `my-n8n`）。 このデプロイを分離するために使用されます。
    - **Azure サブスクリプション**: サブスクリプションのデプロイ先を選択します。
    - **Azure場所:** リージョン (たとえば、`northeurope`) を選択します。
    - **n8n 管理者の電子メール:** n8n 所有者アカウントの電子メール。
    - **n8n 管理者パスワード:** n8n オーナー アカウントのパスワード (最小 8 文字、大文字と小文字を含む、数字)。
4. プロビジョニング後のフェーズでは、自動化によって 2 回目のサインインが実行されます。 デバイス コードが表示されます。 URL を開き、コードを入力します。 セットアップと同意の操作に必要なグローバル管理者アカウントでサインインします。 次に、`azd up` ポストプロビジョニング フック:

    1. エージェント ID ブループリント、エージェント ID、およびエージェント ユーザーを作成します。
    2. Microsoft Graph MCP Server for Enterprise を有効にします。
    3. n8n の準備が整うのを待ちます。
    4. 所有者アカウントを作成します。
    5. `@astaykov/n8n-nodes-entraagentid` コミュニティ ノードをインストールします。
    6. n8n オートメーション用の API キーを生成します。
    7. 5 つの資格情報を実際の値で作成します。
    8. 3 つのデモ ワークフローをインポートしてアクティブ化します。

デプロイが完了すると、スクリプトによって n8n URL と構成内容の概要が出力されます。 テナント ID はAzureサインインから自動検出されるため、手動で構成する必要はありません。

#### 最初のワークフローを確認する

表示された n8n URL を開き、構成した所有者アカウントでサインインします。 **autonomous agent token を使用した HTTP リクエスト**から始めます。これは、付属のアプリ専用の Microsoft Graph ワークフローです。 MCP または対話型サインインをテストに追加する前に、それを実行して、Graph から正常な応答が返っていることを実行結果で確認します。

到達可能な n8n ページでは、エージェント ID アクセスではなく、ホスティングが検証されます。 ワークフローが失敗した場合は、失敗したノードを使用して、トークン取得と Graph 要求のどちらで失敗したかを切り分けます。 Graph の認可エラーが発生した場合は、エージェント ID に付与されたアプリケーションのアクセス許可と管理者の同意を確認してください。 この自律型の資格情報を使用して、委任専用 MCP サーバーをテストしないでください。

### デプロイされたリソースを調べる

デプロイでは、Azureリソース、Microsoft Entra ID オブジェクト、およびサンプル ワークフローをサポートするために連携する n8n 構成資産が作成されます。

#### Azure インフラストラクチャ リソースを確認する

デプロイでは、次の Azure リソースが作成されます。

- **Container Apps 環境:** n8n とテスト SPA をホストします。
- **n8n Container App:** HTTPS イングレスを使用して公式の `n8nio/n8n` イメージを実行します。
- **静的 Web アプリ:** OBO Webhook フローの SPA をテストします。
- **PostgreSQL フレキシブル サーバー:** ワークフロー、資格情報、実行履歴の永続ストア (Burstable B1ms)。
- **ストレージ アカウントとファイル共有:** 永続的な `/home/node/.n8n` ディレクトリ。 コミュニティ ノードと構成は再起動後も存続します。
- **Azure OpenAI:** AI エージェントのワークフローで使用される GPT モデルのデプロイ。
- **Log Analytics ワークスペース:** 診断と監視。

#### Microsoft Entra ID オブジェクトを確認する

自動化では、これらのオブジェクトが 1 回作成され、後続の実行時に再利用されます。

- **エージェント ID ブループリント:** コミュニティ ノードがエージェント ID のトークンを要求するために使用する資格情報を備えたアプリ登録。
- **エージェント ID サービス プリンシパル:**自律的なMicrosoft Graph呼び出しのアプリ専用トークンによって表されるサービス プリンシパル。
- **エージェント ユーザー アカウント:** OBO フローの委任されたトークンによって表されるクラウドのみのユーザー ID。
- **シングル ページ アプリ (SPA) アプリの登録:** リダイレクト URI と Blueprint API のアクセス許可で事前構成された Webhook デモ用のクライアント アプリ。

#### n8n 資格情報とワークフローを確認する

プロビジョニング後フックは、n8n を自動的に構成します。

**構成された認証情報:**

- **EntraAgentID - Autonomous:** コミュニティ ノードがアプリ専用の Microsoft Graph アクセス トークンを取得するために使用するブループリント資格情報。
- **EntraAgentID - エージェント ユーザー OBO:** エージェント ユーザーの委任されたアクセス トークンを取得するためにコミュニティ ノードによって使用される資格情報の構成。
- **Azure OpenAI:** AI エージェント ワークフロー用にデプロイされた GPT モデルへの接続。
- **認証マネージャーの資格情報:** ダウンストリーム HTTP 要求および MCP ワークフロー ノードで使用されるアクセス トークン転送構成。

**インポートされたワークフロー:**

- **Agent ID Auth Manager - MCP Enterprise を使用するエージェント ユーザー:** エージェント ユーザーの委任型の MCP トークンを取得し、サブワークフローに渡します。
- **自律エージェント トークンを使用した HTTP 要求:**アプリ専用トークンを使用してMicrosoft Graphを直接呼び出す自律エージェントを示します。
- **Webhook - 対話型エージェント (代理):** SPA からベアラー トークンを受信し、認証マネージャーを呼び出し、サインインしているユーザーの代わりに Graph MCP サーバー経由で応答する Webhook エントリ ポイント。

#### トークン フローを理解する

n8n デプロイでは、次の 2 つのトークン フロー パターンがサポートされています。

- **自律型 (アプリのみ):** コミュニティ ノードは n8n の資格情報ストアからブループリントの資格情報を読み取り、エージェント ID サービス プリンシパルを表すアプリ専用トークンを取得します。 HTTP 要求ノードは、Microsoft Graphを呼び出すときに、承認ヘッダー内のトークンを渡します。 ユーザー コンテキストは関係しません。
- **MCP を使用した On-Behalf-of (OBO):** ブラウザー ベースの SPA は、サインインしているユーザーのトークンを取得し、ベアラー トークンとして n8n webhook に渡します。 Auth Manager ワークフローは、そのトークンとブループリントの資格情報をコミュニティ ノードに渡します。コミュニティ ノードは OBO 交換を行います。 認証マネージャーは、結果として得られる委任トークンを MCP サブワークフローに渡します。このサブワークフローは、Microsoft Graph MCP Server for Enterprise を呼び出す際にそのトークンを含めます。

どちらのパターンでも、n8n はブループリント認証情報を格納します。 コミュニティ ノードは、各ワークフロー実行内で AES-256-GCM 暗号化を使用してアクセス トークンを取得し、キャッシュします。 ダウンストリーム ノードは、リソース呼び出し用のトークンを受け取りますが、ブループリント資格情報は受け取りません。

### テスト SPA をデプロイする (省略可能)

テスト SPA は、ブラウザーからの OBO Webhook フローを示す静的 JavaScript アプリです。

1. 最初のプロビジョニングが完了した後にデプロイします。

    ```bash
    azd deploy spa
    ```

### MCP サーバーのスコープについて

このセットアップでは、次の委任された `MCP.*` スコープがエージェント ID サービス プリンシパルに付与されます。 これらのスコープは、対応するMicrosoft Graphを反映します (たとえば、`MCP.User.Read.All` は `User.Read.All` に対応します)。

- `MCP.User.Read.All`: すべてのユーザーの情報を読み取る。
- `MCP.Organization.Read.All`: テナント組織の情報を読み取る。
- `MCP.Group.Read.All`: すべてのグループを読み取る。
- `MCP.GroupMember.Read.All`: グループ メンバーシップを読み取ります。
- `MCP.Application.Read.All`: アプリの登録とサービス プリンシパルを読み取ります。
- `MCP.AuditLog.Read.All`: サインイン ログと監査ログを読み取ります。
- `MCP.Reports.Read.All`: Microsoft 365 の使用状況レポートを読み取る。
- `MCP.Policy.Read.All`: 条件付きアクセス ポリシーを読み取ります。
- `MCP.Domain.Read.All`: 検証済みドメインを読み取ります。
- `MCP.Device.Read.All`: Microsoft Entra登録済みデバイスを読み取る。

さらにスコープを追加するには、`$MCP_SCOPES`で`scripts/Setup-EntraAgentId.ps1`配列を編集し、`azd provision`再実行します。

メモ

MCP サーバーは、委任されたアクセス許可フローのみをサポートします。 アプリ専用のMicrosoft Graph呼び出しには自律資格情報を使用します。

### 展開を再実行して更新する

デプロイでは既存のリソースが再利用され、サンプル構成が再適用されます。

- Bicepは、既に存在Azureリソースをスキップします。
- `azd` 環境では、最初の実行後Microsoft Entraオブジェクト ID (ブループリント、エージェント ID、エージェント ユーザー、ブループリント シークレット) が保存され、後続の実行時に再利用されます。
- n8n 構成 (資格情報、ワークフロー) は、実行ごとに新しく適用され、破損した状態を修復できます。

再実行する前に、ワークフローのカスタマイズをバックアップしておき、プロビジョニング後のフックを確認してください。資格情報とワークフローが再適用されるためです。 再実行は、失敗したトークン交換やアクセス許可の付与漏れの原因を診断する代用にはなりません。

インフラストラクチャを変更せずにプロビジョニング後のスクリプトだけを再実行するには、プロビジョニングをもう一度実行します。 Bicep テンプレートは、インフラストラクチャの変更を検出せず、デプロイ フックのみを実行します。

```bash
azd provision   # Bicep detects no changes, runs hooks only
```

### スクリプトを手動で実行する (省略可能)

必要に応じて、構成スクリプトを個別に実行できます。

- **完全なエンド ツー エンド (Microsoft Entra と n8n):**

    ```powershell
    .\scripts\Run-All.ps1 `
        -TenantId  "<your-tenant-id>" `
        -N8nUrl    "https://ca-n8n-<token>.<region>.azurecontainerapps.io"
    ```
- **n8n 構成のみ (Entra のセットアップをスキップ):**

    ```powershell
    .\scripts\Configure-N8n.ps1 `
        -N8nUrl          "https://ca-n8n-<token>.<region>.azurecontainerapps.io" `
        -OwnerEmail      "admin@contoso.com" `
        -OwnerPassword   "MyStr0ngPassword!"
    ```
- **Entra のセットアップのみ:**

    ```powershell
    .\scripts\Setup-EntraAgentId.ps1 `
        -TenantId  "<your-tenant-id>" `
        -N8nUrl    "https://ca-n8n-<token>.<region>.azurecontainerapps.io"
    ```

### リソースをクリーンアップする

デプロイによって作成されたすべてのAzure リソースを削除し、保持されているデプロイ状態を消去します。

```bash
azd down --purge
```

メモ

`azd down` コマンドはAzureリソースを削除しますが、ブループリント、エージェント ID、エージェント ユーザー アカウントなどのMicrosoft Entraオブジェクトは削除しません。 不要になった場合は、Microsoft Entra 管理センターでこれらのオブジェクトを手動で削除します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/key-concepts"} -->
## Microsoft Entra エージェント IDの基本的な概念 - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/key-concepts
- Summary: AI 認証におけるエージェント ID の役割を確認します。 一意の識別子、トークンの使用状況、およびシステムへのセキュリティで保護されたアクセスを可能にする方法について説明します。

エージェント ID を使用すると、AI エージェントは API やその他のリソースに対して認証を行うことができます。 そのエージェント ID のブループリントには認証設定と資格情報が格納されており、エージェント ID はリソースへのアクセス権を取得します。 たとえば、保護された API を読み取るエージェントには、ブループリント、エージェント ID、およびその API を呼び出すためのアクセス許可が必要です。

この記事では、それらのオブジェクト、それらを管理する担当者、セットアップ時に記録する識別子について説明します。 ここで説明されているすべてのオブジェクトを作成する必要はありません。シナリオに適した[エージェント統合パスを選択する](https://learn.microsoft.com/ja-jp/entra/agent-id/choose-agent-integration-path)に記載の手順に従ってください。

エージェント ID ブループリントは、1 つ以上のエージェント ID の構成を定義します。 マルチインスタンス モードでは、個別の子 ID 用のテンプレートが提供されます。 単一インスタンス モードでは、ブループリントとその 1 つのエージェント ID が 1 つの OAuth クライアント ID を共有し、ブループリントのプリンシパルは存在しません。

### コア ID の概念

次の概念は、Microsoft Entra エージェント IDとMicrosoft エージェント ID プラットフォームの基礎を形成します。

#### エージェント識別子

エージェント ID は、AI エージェントがシステムに対する認証とリソースへのアクセスに使用するプライマリ ID です。 資格情報は、必要な場合、ID ではなくそのブループリント上で構成されます。 マルチインスタンス エージェント ID は、ブループリントのなりすましを通じて認証を行います。 単一インスタンスのエージェント ID は、共有クライアント ID を使用してトークンを直接要求します。パブリック クライアントはクライアント資格情報を送信しません。 詳細については、「 [エージェント ID」を](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-identities)参照してください。

#### エージェント ID ブループリント

エージェント ID ブループリントは、1 つ以上のエージェント ID の認証設定とその他の構成を定義するMicrosoft Entra ID内のオブジェクトです。 [インスタンス モード](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint#instance-modes-preview)によって、同一性関係とトークンの取得パターンが決まります。 ブループリントに適用されるポリシーと設定 (条件付きアクセスなど) は、そのエージェント ID に対して有効になります。 詳細については、「 [エージェント ID ブループリント」を](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint)参照してください。

#### エージェント ID 設計図の主例

マルチインスタンス ブループリントには、テナント内の対応するブループリント プリンシパルが必要です。 マネージド作成エクスペリエンスでは両方のオブジェクトを作成できますが、Microsoft Graphを使用してブループリントを作成しても、そのプリンシパルは作成されません。 自分でプロビジョニングするときは、[エージェント ブループリント プリンシパルを作成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-blueprint#create-an-agent-blueprint-principal) に従います。 このオブジェクトは、テナント内のブループリントの存在を記録し、トークンを取得して監査ログに表示できるようにします。 単一インスタンスのブループリントにはブループリント プリンシパルがありません。

#### 従来のサービス プリンシパル (AI エージェントには推奨されません)

従来のサービス プリンシパルは、静的で確定的なワークロード用に設計されていました。 サービス プリンシパルには AI エージェントが必要とするガバナンス インフラストラクチャがないため、Microsoft Entra エージェント ID が存在します。 強制されたスポンサーシップ、エージェント対応の監査エントリ、ブループリントで管理されたライフサイクルはありません。 詳細については、「 [エージェント ID、サービス プリンシパル、およびアプリケーション」を](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-service-principals)参照してください。

#### 通常のユーザー アカウント (AI エージェントには推奨されません)

通常のMicrosoft Entraユーザー アカウントは、人間のサインイン パターン用に設計されています。 AI エージェントに割り当てると、すべてのゼロ トラスト適用レイヤーでエラーが発生します。人間向けに構築された条件付きアクセス ポリシーがエージェントに正しく適用されず、ID 保護の検出が低下し、ID ガバナンス プロセスによってエージェント のアクセスが誤って削除される可能性があります。 詳細については、「 [エージェント ID アーキテクチャの計画」を参照してください](https://learn.microsoft.com/ja-jp/entra/agent-id/how-to-plan-agent-identity-architecture)。

### エージェント操作パターン

エージェント ID プラットフォームでは、エージェントの動作と認証方法に関する次のパターンがサポートされており、それぞれが異なるユース ケースとセキュリティ要件に対応しています。

#### 対話型エージェント

対話型エージェントは、サインインしているユーザーの代わりに、多くの場合、チャット インターフェイスを介してタスクを実行します。 たとえば、顧客データの分析やサポートに関する質問への回答などがあります。 委任されたアクセス許可によるアクセスは、クライアントに付与されたアクセス許可とユーザー自身のアクセスの範囲に制限されます。 ローカル パブリック クライアントは、PKCE で承認コード フローを使用します。 ユーザー トークンを受け取るホステッド エージェント API は、On-Behalf-of (OBO) フローを使用してダウンストリーム API をそのユーザーとして呼び出します。

#### 自律エージェント

自律エージェントは、人間のユーザーの ID ではなく、独自の ID を使用して独立して動作します。 これらのエージェントはバックグラウンドで実行され、セキュリティ操作のネットワーク ログの監視、自動スケーリングによるインフラストラクチャデプロイの管理、スケジュールされたメンテナンス タスクの処理など、人間の介入なしに意思決定を行い、アクションを実行します。 自律エージェントは、エージェント ID とクライアント資格情報フローを使用して、Microsoft Entra ID プラットフォームで直接認証します。

#### エージェントのユーザー アカウント

エージェントのユーザーアカウントは、エージェントIDと1対1に対応するオプションのアカウントです。 永続的な ID や、メールボックス、予定表、Teams チャネル、ドキュメントなどの組織リソースへのアクセスなど、人間のユーザー特性を持つ機能です。 エージェントのユーザー アカウントは、エージェントがユーザー オブジェクトを必要とするシステムにアクセスする必要がある場合にのみ使用します。 エージェントのユーザー アカウントはエージェント ID を置き換えません。両方が存在している必要があります。 詳細については、「 [エージェントのユーザー アカウント」](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-users)を参照してください。

### エージェントの所有者、スポンサー、およびマネージャー

エージェント ID プラットフォームでは、技術的な管理とビジネスアカウンタビリティを分離する管理モデルが導入され、過剰なアクセス許可なしで運用管理とコンプライアンスの監視が保証されます。 エージェントの管理ロールには、所有者、マネージャー、およびスポンサーが含まれます。

- **所有者は** 、エージェントの技術管理者として機能し、運用面と構成面を処理します。
- **スポンサー**は、エージェントのビジネス上の責任を担い、技術的な管理アクセスなしでライフサイクルの決定を行います。
- **マネージャーは、** エージェントのユーザー アカウントの雇用マネージャーまたは運用所有者として指定されている人間のユーザーです。

詳細については、「[エージェント ID の管理関係 (所有者、スポンサー、およびマネージャー)](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-owners-sponsors-managers)」を参照してください。

### Microsoft Entra ID 認証 SDK (サイドカー)

Microsoft Entra ID認証 SDK (サイドカー) は、Microsoft ID プラットフォームに登録されているエージェントのトークンの取得、検証、およびセキュリティで保護されたダウンストリーム API 呼び出しを処理するコンテナー化された Web サービスです。 アプリケーションと共にコンパニオン コンテナーとして実行されるため、ID ロジックを専用サービスにオフロードできます。 詳細については、「[Microsoft Entra ID認証 SDK (サイドカー)](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/overview)」を参照してください。

### シナリオの識別子を記録する

セットアップを完了する際に、これらの値を記録します。 チュートリアルに必要な行だけを使用してください。これらのテーブルにあるすべてのオブジェクトを作成する必要はありません。 アプリケーション (クライアント) ID は、OAuth クライアントまたはリソースを識別します。 オブジェクト ID は、1 つのテナント内の 1 つのディレクトリ オブジェクトを識別します。 両方が GUID の場合でも、これらは相互に置き換え可能ではありません。

#### テナントと管理クライアント

管理クライアントは、選択されたテナント内のマネージド IDをプロビジョニングして構成します。 そのクライアント ID は、エージェントのランタイム クライアント ID ではありません。

| エージェント ID 識別子 | 識別子のソース | 必須の操作またはフィールド |
| --- | --- | --- |
| テナント ID | ディレクトリの **テナント ID**。 | 管理要求の対象となる機関とテナント。 |
| 管理クライアント ID | 個別の管理アプリの **アプリケーション (クライアント) ID**。 | `Connect-MgGraph -ClientId`。 これはエージェントのランタイム クライアント ID ではありません。 |

#### ブループリントとエージェントの ID

ディレクトリ操作にはオブジェクト ID を使用し、OAuth 要求にはクライアント ID を使用します。 単一インスタンス のプロビジョニングでは、ブループリント オブジェクト ID が使用されます。fleet プロビジョニングでは、そのクライアント ID が使用されます。

| エージェント ID 識別子 | 識別子ソース | 必須の操作またはフィールド |
| --- | --- | --- |
| ブループリント オブジェクト ID | ブループリント作成の応答内のの `id`。 | Microsoft Graph `/applications/{id}` の更新 (資格情報、リダイレクト URI、スコープなど)。 単一インスタンスのプロビジョニングでも、`agentIdentityBlueprintId` にはこの値が使用されます。 |
| ブループリント クライアント ID | ブループリント作成の応答内のの `appId`。 | ブループリント認証とその `api://` 識別子 URI。 フリート プロビジョニングは、`agentIdentityBlueprintId` にこの値を使用します。 |
| ブループリント プリンシパル オブジェクト ID | ブループリントのプリンシパル作成応答内の `id`。 フリート シナリオのみ。 | 構成されたアクセス許可の継承を含む、ブループリントのテナント サービス プリンシパルに対する操作。 単一インスタンス エージェントに対してこのオブジェクトを作成しないでください。 |
| エージェント オブジェクト ID | エージェント ID 作成の応答内の `id`。 | Microsoft Graph `/servicePrincipals/{id}`、割り当て、および`oauth2PermissionGrants.clientId`。 その grant フィールドという名前にもかかわらず、OAuth クライアント ID ではなく、エージェントのサービス プリンシパル オブジェクト ID を受け取ります。 |
| エージェント クライアント ID | エージェントの ID に関する `appId`。 | ランタイム OAuth リクエスト。 クラウドまたはローカルの単一インスタンス エージェントは、そのブループリントのクライアント ID を共有します。フリート ID には個別のクライアント ID があります。 |

#### リソースとアクセス許可

リソース クライアント ID は API を識別します。 アクセス許可には、そのサービス プリンシパル オブジェクト ID が割り当てられ、スコープとロールの GUID によって、そのリソース内のアクセス許可が特定されます。

| エージェント ID 識別子 | 識別子のソース | 必須の操作またはフィールド |
| --- | --- | --- |
| リソース クライアント ID | ダウンストリーム API アプリケーションの `appId`。 | トークンの対象、スコープ URI、および `requiredResourceAccess.resourceAppId`。 |
| リソース サービス プリンシパル オブジェクト ID | 許可先テナントにおける、その API のサービス プリンシパルの `id`。 | アクセス許可付与における `resourceId`。 リソース クライアント ID に置き換えないでください。 |
| 委譲されたスコープ ID と値 | API の `oauth2PermissionScopes[].id` と `.value`。 | GUID はアクセス許可宣言に含まれます。値 ( `read_data` など) はスコープ要求または委任された許可に含まれます。 |
| アプリのロール ID | リソースの `appRoles[].id`。 | アプリケーションのアクセス許可の宣言とアプリ ロールの割り当て。 |

#### 人間のユーザーと専用エージェント ユーザー

どちらの値もディレクトリ オブジェクト ID であり、クライアント ID ではありません。 専用エージェント ユーザー アカウントは、OBO 要求において人間のユーザーに取って代わるものではありません。

| エージェント ID 識別子 | 識別子のソース | 必須の操作またはフィールド |
| --- | --- | --- |
| 人間のユーザー オブジェクト ID | サインインしているユーザーのディレクトリ `id`。 | 手順でユーザーが必要な場合のユーザー固有の同意と所有権またはスポンサーシップ。 |
| エージェント ユーザー オブジェクト ID | `id` は、オプションの専用エージェント ユーザーを作成するときに返されます。 | 人間ユーザーの OBO リクエストではなく、専用エージェント ユーザーの操作。 |

資格情報はこのワークシートとは別に保管します。 ソース管理または共有のトラブルシューティング ノートにアクセス トークン、クライアント シークレット、秘密キー、または PFX パスワードを記録しないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/manage-agent-blueprint"} -->
## Microsoft Entra 管理センターでエージェント ID ブループリントを管理する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-blueprint
- Summary: アクセス許可の表示、資格情報の管理、所有者とスポンサーの構成など、Microsoft Entra 管理センターでエージェント ID ブループリントを管理する方法について説明します。

Microsoft Entra 管理センターを使用すると、テナント内のすべてのエージェント ID ブループリント プリンシパルを表示できます。 資格情報、アクセス許可、所有者など、ブループリント プリンシパルの検索、フィルター処理、並べ替え、管理を行うことができます。

### エージェント ID ブループリントの一覧に移動します

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**エージェント**&gt;**エージェント設計図**に移動してください。
3. ブループリント プリンシパルを選択し、その管理ページを開いてください。

### ブループリントの検索とフィルター処理

1. 検索ボックスにブループリント プリンシパルの **名前** または **オブジェクト ID を** 入力します。
2. **ブループリント アプリケーション ID** でブループリントを検索するには、[**フィルターの追加]** を選択し、**ブループリント アプリ ID** フィルターを追加します。
3. さまざまな条件に基づいてフィルターを使用して、一覧をさらに絞り込むことができます。

### 表示オプションを選択する

ビューをカスタマイズするには、[ **列の選択** ] を選択して、表示する列を構成します。 使用できる列は次のとおりです。

| 列名 | 説明 | 並べ替え可能 | フィルター可能 | 特記事項 |
| --- | --- | --- | --- | --- |
| **氏名** | エージェント ID ブループリント プリンシパルの表示名 | ✓ | ✓ | プライマリ検索フィールド。クリックすると、エージェント ID ブループリント プリンシパルの詳細が表示されます |
| **エージェント ID** | エージェント ブループリント プリンシパルによって作成された子エージェント ID の数 | ✗ | ✗ | これを選択すると、そのエージェント ID ブループリント プリンシパルのリンクされた子エージェント ID の一覧が表示されます |
| **ステータス** | 現在の操作状態 (アクティブまたは無効) | ✓ | ✓ |  |
| **ブループリント アプリケーション ID** | このエージェント ID ブループリント プリンシパルの一部であるエージェント ID ブループリントの一意の識別子 | ✗ | ✓ |  |
| **オブジェクト ID** | エージェント ブループリント プリンシパルの一意識別子 | ✗ | ✓ |  |

### リンク されたエージェント ID を表示する

ブループリントから作成されたエージェント ID を表示します。

1. ブループリントの管理ページで、左側のメニューから **[リンク されたエージェント ID] を** 選択します。
2. この一覧には、リンクされた各 ID とその **名前**、 **状態**、 **アクセスの表示** リンク、 **所有者とスポンサーが表示されます**。
3. ID 名を選択して、その詳細ページに移動します。
4. **[フィルターの追加]** を使用して、一覧を絞り込みます。

### 付与されたアクセス許可を表示する

同意のタイプごとに編成されたブループリント主体に割り当てられたアクセス許可を確認します。

1. ブループリントの管理ページで、[**アクセス**] で [**付与されたアクセス許可**] を選択します。
2. 管理者の **同意** タブを選択して管理者の同意によって付与されたアクセス許可を表示するか、[ **ユーザーの同意** ] タブを選択して、ユーザーの同意によって付与されたアクセス許可を表示します。
3. この一覧には、各アクセス許可エントリの **API 名**、 **要求値**、 **アクセス許可**、 **種類**、 **付与方法**、および **付与者が** 表示されます。

### マニフェストを表示する

エージェント ID ブループリントの生の JSON マニフェストを表示または編集するには、ブループリントの管理ページの **[開発者設定**] で **[マニフェスト**] を選択します。

Note

マニフェスト エディターは現在プレビュー段階です。

### 資格情報を管理する

エージェント ID が認証に使用する資格情報を構成します。 資格情報ページには、資格情報の種類ごとに 3 つのタブがあります。

[Image: 証明書、クライアント シークレット、フェデレーション資格情報の 3 つのタブを示すブループリント資格情報ページのスクリーンショット。]

Important

ゼロ トラスト原則に最も適合するには、クライアント シークレットの代わりにフェデレーション資格情報または証明書を使用します。

#### 証明書のアップロード

1. ブループリントの管理ページで、[**開発者設定**] の [**資格情報]** を選択します。
2. **証明書** タブを選択します。
3. **[証明書のアップロード]** を選択します。
4. 証明書ファイルを参照して選択し、必要に応じて説明を追加します。
5. **追加**を選択します。

#### クライアント シークレットの作成

1. ブループリントの管理ページで、[**開発者設定**] の [**資格情報]** を選択します。
2. [ **クライアント シークレット** ] タブを選択します。
3. **新しいクライアント シークレット** を選択します。
4. シークレットの **説明** を入力します。
5. **[有効期限]**の期間を選択してください。 カスタム有効期限の場合は、 **開始日** と **終了日** を設定します。
6. **追加**を選択します。
7. **シークレット値**をすぐにコピーします。 ページを離れると、値は再び表示されません。

Note

テナント ポリシーでは、クライアント シークレットの最大有効期間が制限される場合があります。

#### フェデレーション資格情報を追加する

フェデレーション資格情報では、ワークロード ID フェデレーションを使用して、シークレットを格納せずにMicrosoft Entraと外部 ID プロバイダー間の信頼を確立します。 これらのシナリオとワークロード ID フェデレーションのしくみの詳細については、「 [ワークロード ID](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation) フェデレーション」を参照してください。

エージェント ID ブループリント プリンシパルのフェデレーション資格情報を追加するには、次の手順を実行します。

1. ブループリントの管理ページで、[**開発者設定**] の [**資格情報]** を選択します。
2. [ **フェデレーション資格情報** ] タブを選択します。
3. **資格情報の追加**を選択します。
4. **フェデレーション資格情報シナリオ**で、シナリオを選んでください。
    - **マネージド ID** — テナント間でトークンを取得し、リソースにアクセスするようにマネージド ID を構成します。
    - **GitHub Actions Azure リソースのデプロイ** — トークンを取得してAzureにデプロイするようにGitHub ワークフローを構成します。
    - **Kbernetes Azure リソースにアクセスする** — トークンを取得してリソースAzureアクセスするように Kubernetes サービス アカウントを構成します。
    - **その他の発行者** - 外部 OpenID Connect プロバイダーによって管理される ID を構成します。
5. 選択したシナリオに対して、必須フィールドを入力してください。
6. **追加**を選択します。

### 所有者とスポンサーを管理する

所有者とスポンサーは、ブループリントのガバナンスを確立するのに役立ちます。 左側のメニューの **[所有者とスポンサー** ] ページから、エージェント ブループリントとエージェント ブループリント プリンシパルの両方の所有権を管理できます。

所有者とスポンサーの追加、削除、管理の詳細な手順については、 [エージェント ID とブループリントの所有者とスポンサーの追加と管理](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-owners-sponsors-agents)に関するページを参照してください。

### 監査ログとサインイン ログを表示する

ブループリントの管理ページから、エージェント ブループリント プリンシパルとブループリント自体の両方のログを表示できます。

#### エージェント ブループリント プリンシパルの活動

エージェント ブループリント プリンシパルは、監査ログとサインイン ログの両方をサポートします。

- ブループリント プリンシパルに対して実行された管理アクションを表示するには、左側のメニューの **[エージェント ブループリント プリンシパル アクティビティ**] で [**監査ログ**] を選択します。
- ブループリント プリンシパルのサインイン アクティビティを表示するには、左側のメニューの **[エージェント ブループリント プリンシパル アクティビティ**] の下にある **[サインイン ログ**] を選択します。 詳細については、エージェントの [サインイン ログの表示を](https://learn.microsoft.com/ja-jp/entra/agent-id/sign-in-audit-logs-agents)参照してください。

#### エージェント ブループリント活動

エージェント ブループリントでは、監査ログのみがサポートされます。

- ブループリント構成に関連する管理アクションを表示するには、左側のメニューの **[エージェント ブループリント アクティビティ**] で [**監査ログ**] を選択します。

### エージェント ID ブループリント プリンシパルを無効にする

エージェント ID ブループリント プリンシパルを無効にするには、ブループリントの概要ページの上部にあるコマンド バーの **[無効]** ボタンを選択します。 このブループリントから作成された既存のエージェント ID が **認証できなくなる**ことを示す確認ダイアログが表示されます。 アクションを続行するには確認が必要です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/manage-agent-identities-admin"} -->
## 組織内のエージェント ID を管理する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-identities-admin
- Summary: 組織全体でエージェント ID を管理する方法について説明します。 Microsoft Entra 管理センターと条件付きアクセスを使用して、エージェントの表示、無効化、管理、監視を行います。

Microsoft Entra エージェント IDでは、組織全体でエージェント ID を管理するための一元化されたツール セットが提供されます。 エージェント ID は、Microsoft Entra IDの個別の ID の種類であり、エージェントのワークロードに合わせて調整された分類、メタデータ、およびセキュリティ制御を備えた AI エージェント向けに設計されています。

この記事では、エージェントの表示と無効化から、アクセスの管理、アクティビティの監視、セキュリティ リスクへの対応まで、主要なエージェント管理タスクについて説明します。 テナント全体のエージェント監視を担当する管理者であるか、特定のエージェントを管理するスポンサーであるかに関係なく、このガイドでは、組織内のエージェント ID を効果的に管理するために必要な情報を提供します。

### 前提条件

管理タスクが異なると、異なるロールとライセンスが必要になります。 次の表は、エージェント ID 管理の各領域に必要なロールをまとめたものです。

| Task | 必要なロール | メモ |
| --- | --- | --- |
| エージェント ID の表示 | Microsoft Entra ユーザー アカウント | 表示に管理者ロールは必要ありません。 |
| エージェント ID の管理 | エージェント ID 管理者またはクラウド アプリケーション管理者 | エージェント ID の所有者は、これらのロールを持たない独自のエージェントを管理できます。 |
| エージェントブループリントを作成する | エージェント ID 開発者 | ユーザーは、ブループリントとそのサービス プリンシパルの所有者として追加されます。 |
| 条件付きアクセス ポリシーを構成する | 条件付きアクセス管理者 | Microsoft Entra ID の P1 ライセンスが必要です。 |
| ID 保護リスク レポートを表示する | セキュリティ管理者、セキュリティ オペレーター、またはセキュリティ閲覧者 | プレビュー期間中Microsoft Entra ID P2 ライセンスが必要です。 |
| ライフサイクル ワークフローの構成 | ライフサイクル ワークフロー管理者 |  |

### エージェント ID の表示

Microsoft Entra 管理センターでは、テナント内のすべてのエージェント ID を表示するための一元化されたインターフェイスが提供されます。 列の検索、フィルター処理、並べ替え、カスタマイズを行って、特定のエージェントを見つけることができます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**Agents**&gt;**Agent ids** に移動します。
3. 名前、説明、状態、所有者、スポンサー、付与されたアクセス許可、サインイン ログなど、エージェント ID を選択して詳細を表示します。

特定のエージェントを検索するには、検索ボックスに **名前** または **オブジェクト ID を** 入力するか、 **ブループリント アプリ ID** フィルターを追加します。 [列の選択] ボタンを選択すると、表示される **列** をカスタマイズできます。 使用可能な列には、 **名前**、 **作成日**、 **状態**、 **オブジェクト ID**、 **アクセスの表示**、 **ブループリント アプリ ID**、 **所有者とスポンサー**、 **およびエージェント ID の使用**が含まれます。

このビューからのエージェントのフィルター処理、列のカスタマイズ、および表示の詳細な手順については、「 [テナント内のエージェント ID の表示とフィルター処理」を参照してください](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-lists)。

### エージェント ID ブループリントの管理

エージェント ID ブループリントは、個々のエージェント ID の作成元となる親定義です。 管理センターでは、すべてのブループリント プリンシパルの表示、アクセス許可の管理、アクティビティの監視を行うことができます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**エージェント**&gt;**エージェント設計図**に移動してください。
3. 任意のエージェントのアイデンティティ設計プリンシパルを選択して管理します。

ブループリントの管理ページでは、次のことができます。

- **リンク されたエージェント ID の表示**: このブループリントから作成されたすべての子エージェント ID を表示します。
- **ブループリント アクセスの管理**: ブループリントに割り当てられたアクセス許可を表示、管理、取り消します。
- **所有者とスポンサーの管理**: 所有者は技術的な管理を処理しますが、スポンサーはエージェントの目的とライフサイクルの決定に対して責任を負います。
- **監査ログの表示**: セキュリティとコンプライアンスの管理上の変更を追跡します。
- **サインイン ログの表示**: 認証イベントを監視します。
- **ブループリントを無効にする**: コマンド バーで **[無効]** を選択します。

詳細な手順については、 [テナント内のエージェント ID ブループリントの表示と管理に関するページを参照してください](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-blueprint)。

### ブループリントの継承可能なアクセス許可を構成する

継承可能なアクセス許可を設定することで、ブループリントのプリンシパルに付与されたアクセス許可を、そのエージェント ID でも利用できるようになります。 現在のMicrosoft Graphベータ参照では、`inheritableScopes`を通じた委任されたスコープの継承が文書化されています。 より広範なエージェント ID アクセス許可モデルでは、アプリケーション ロールの継承も記述されていますが、パブリック Graph 参照では、アプリケーション ロールのプロパティまたはペイロードは定義されません。 アプリケーション ロールの継承に依存する前に、Graph のサポートを確認します。

継承するには、リソース アプリを継承可能として構成し、アクセス許可をブループリント プリンシパルに付与する必要があります。 必要なリソース アクセスは、同意レビューに対して要求されたアクセス許可を宣言します。それ自体ではアクセス権は付与されません。 静的な同意を得る場合は、Required resource access にアクセス許可を含めます。 動的な同意を得る場合は、明示的にアクセス許可を要求します。 詳細については、[継承可能なアクセス許可と必要なリソース アクセス](https://learn.microsoft.com/ja-jp/entra/agent-id/concept-inheritable-permissions)と[Microsoft Graph `inheritablePermission` リソース](https://learn.microsoft.com/ja-jp/graph/api/resources/inheritablepermission?view=graph-rest-beta&preserve-view=true)に関するページを参照してください。

リソース アプリごとに 2 つの継承パターンがサポートされています。

| パターン | 説明 |
| --- | --- |
| **列挙されたスコープ** | 明示的に一覧表示されているスコープのみを継承します。 きめ細かい制御に使用します。 |
| **許可されているすべてのスコープ** | リソース アプリで使用可能なすべての委任されたスコープを継承します。 ブループリントに新しく付与されたスコープは自動的に含まれます。 |

基本的なアクセス許可のみを使用して列挙されたスコープから始めて、必要に応じて展開します。 この方法は、最小限の特権の原則に従い、エージェントが実際に使用するアクセス許可を簡単に監査できるようにします。

現在の API 制約とプラットフォームの制限については、「 [継承可能なアクセス許可の制限](https://learn.microsoft.com/ja-jp/entra/agent-id/configure-inheritable-permissions-blueprints#inheritable-permissions-limitations)」を参照してください。

継承可能なアクセス許可は、Microsoft Graphを使用して、`inheritablePermissions` アプリケーション リソースの `agentIdentityBlueprint` ナビゲーション プロパティを使用して構成されます。 詳細な API の例 (追加、更新、削除) については、「 [エージェント ID ブループリントの継承可能なアクセス許可を構成する」を](https://learn.microsoft.com/ja-jp/entra/agent-id/configure-inheritable-permissions-blueprints)参照してください。

### リソースへのエージェント アクセスを制御する

条件付きアクセス ポリシーは、エージェント ID 認証のテナント全体の制御を提供します。 これらのポリシーを使用して、すべてのエージェント ID をブロックしたり、特定のエージェントのみを許可したり、ID 保護シグナルに基づいて危険なエージェントをブロックしたりすることができます。

エージェント ID の条件付きアクセスに関する重要なポイント:

- ポリシーは、**すべてのエージェント ID** または**ブロック**許可コントロールを持つ**すべてのエージェント ユーザー**にスコープを設定できます。
- ポリシーは、組織全体のエージェント アクセスを防ぐために **、すべてのリソース** を対象にすることができます。
- **エージェントのリスク状態** (高、中、低) を使用すると、ID Protection からのリスクシグナルに基づいてエージェントをブロックできます。
- ポリシーでは、適用前に安全な評価を行う **レポート専用モード** がサポートされています。

Important

条件付きアクセスの適用は、エージェント ID またはエージェントのユーザー アカウントが任意のリソースのトークンを要求するときに適用されます。 エージェント ID ブループリントが、エージェント ID またはエージェントのユーザー アカウントを作成するためのトークンを取得する場合は適用 **されません** 。

詳細なポリシー構成、詳細なチュートリアル、ビジネス シナリオの例については、「 [エージェント ID の条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/agent-id)」を参照してください。

### エージェントのアクティビティを監視する

#### サインインログと監査ログ

エージェントのIDアクティビティは、Microsoft Entraの監査ログとサインインログにキャプチャされます。

- **監査ログは** 、エージェント関連のイベントを、発生元のベース ID の種類で記録します。 たとえば、エージェント ID ユーザーの作成は "ユーザーの作成" 監査アクティビティとして表示され、エージェント ID の作成は "サービス プリンシパルの作成" として表示されます。
- **サインイン ログ** には、エージェントとそのサインイン動作に関するプロパティを提供する `agentSignIn` リソースの種類が含まれます。

エージェントのサインイン ログを表示するには:

1. 少なくとも [Reports Reader](https://entra.microsoft.com) として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#reports-reader) にサインインします。
2. Entra IDモニタリング & ヘルスサインインログ に移動します。
3. 次のフィルターを使用します。
    - **エージェントの種類**: **エージェント ID ユーザー**、**エージェント アイデンティティ**、**エージェント アイデンティティ ブループリント**、または **エージェントではない**から選択します。
    - **エージェントである**: **いいえ**または**はい**を選択します。

このMicrosoft Graph例では、エージェント ID のサービス プリンシパル サインイン イベントのみを取得します。 エージェントに関連付けられているすべてのサインインの種類が返されるわけではありません。他のログの種類とフィルター オプションについては、[Microsoft Entra エージェント IDログ](https://learn.microsoft.com/ja-jp/entra/agent-id/sign-in-audit-logs-agents)を参照してください。

```http
GET https://graph.microsoft.com/beta/auditLogs/signIns?$filter=signInEventTypes/any(t: t eq 'servicePrincipal') and agent/agentType eq 'AgentIdentity'
```

ログの種類とアクセス方法の詳細については、「[Microsoft Entra エージェント ID logs](https://learn.microsoft.com/ja-jp/entra/agent-id/sign-in-audit-logs-agents)」を参照してください。

### エージェントのリスクを検出して軽減する

#### エージェントのアイデンティティ保護

Microsoft Entra ID 保護は、エージェント ID の異常な動作を監視します。 未知のリソース アクセス、サインインの急増、アクセス試行の失敗など、6 種類のオフライン リスクが検出されます。 管理者は、 **危険なエージェント レポート** を確認し、侵害の確認、安全な確認、リスクの無視、エージェントの無効化などの対応アクションを実行できます。

注

エージェントの ID 保護には、プレビュー中に Microsoft Entra ID P2 ライセンスが必要です。

エージェントが侵害されたことを確認すると、リスク レベルが **[高**] に設定されます。 高いエージェント リスクでブロックするように構成された条件付きアクセス ポリシーがある場合、エージェントはリソースへのアクセスを自動的にブロックされます。

完全なリスク検出テーブル、応答アクション、Graph APIの詳細、およびレポートのチュートリアルについては、「[Identity Protection for agents](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-risky-agents)」を参照してください。

#### エージェントのセキュリティ インシデントへの対応

エージェント アクティビティがリスク検出またはセキュリティの問題をトリガーする場合は、次の順序に従います。

1. **検出**: Microsoft Entra 管理センターの**危険なエージェント レポート**を確認します。 リスク検出は、最大 90 日間表示できます。 詳細には、エージェントの表示名、リスクの状態、リスク レベル、エージェントの種類、スポンサーが含まれます。
2. **対応**: すぐにアクションを実行します:
    - **侵害を確認**する: リスク レベルを高に設定し、エージェント リスクが高い場合にブロックするように構成されたリスクベースの条件付きアクセス ポリシーをトリガーします。
    - **無効**: Microsoft Entra ID と接続済みアプリ全体でのすべてのサインインを禁止します。
3. **調査**: リスク検出の詳細、サインイン ログ、監査ログを確認して、スコープと影響を把握します。
4. **回復**: 調査結果に基づいて:
    - 誤検知の場合: リスクを無視し、エージェントを再度有効にします。
    - 真の侵害の場合: 再び有効にする前に資格情報をローテーションするか、エージェント ID を廃止します。

リスクの種類、検出メカニズム、および応答アクションの詳細については、「 [エージェントの Identity Protection](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-risky-agents)」を参照してください。

### エージェント ID とスポンサーの監視を管理する

#### スポンサーの責任

各エージェント ID には、ライフサイクルとアクセスの決定を担当する責任のある人間のスポンサーが必要です。 主要なガバナンス動作は次のとおりです。

- **スポンサーの自動移管**: スポンサーが組織を離れる場合、Microsoft Entra IDはスポンサーのマネージャーにスポンサーシップを自動的に再割り当てします。
- **有効期限の通知**: スポンサーは、アクセス パッケージの割り当ての有効期限が近づくと通知を受け取ります。 スポンサーは、延長を要求するか (新しい承認サイクルをトリガーします)、割り当ての有効期限を切らせることができます。
- **アクセス要求経路**: アクセス パッケージは、エージェント独自のプログラムによる要求、エージェントの代理のスポンサー、管理者の直接割り当ての 3 つの経路を通じて要求できます。

アクセス パッケージは、セキュリティ グループ メンバーシップ、アプリケーション OAuth API のアクセス許可 (Microsoft Graph アプリケーションのアクセス許可を含む)、およびMicrosoft Entraロールを付与できます。

アクセス パッケージの構成やスポンサー ポリシーを含む完全なガバナンスの概要については、 [エージェント ID の管理に関するページを](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview)参照してください。

#### ライフサイクル ワークフローを使用してスポンサー通知を自動化する

ライフサイクル ワークフローは、エージェント ID スポンサーシップに対して 2 つの自動化されたタスクを提供します。

- スポンサー プランの変更に関するメールをマネージャーに送信する
- スポンサーの変更に関するメールを共同主催者に送信する

どちらのタスクも **mover および leaver** カテゴリ のタスクです。これらは、結合者テンプレートではなく、mover または leaver ワークフロー テンプレートの下でのみトリガーされます。 これにより、エージェントのスポンサーがロールを変更したり、組織を離れたりしたときのスポンサーシップの継続性が保証されます。

詳細なワークフロー構成については、「ライフサイクル ワークフロー」の [エージェント ID スポンサー タスクを](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-sponsor-tasks)参照してください。

### 大規模なエージェント管理を自動化する

多数のエージェント ID を管理している組織では、次のオプションを使用できます。

- **複数選択の無効化**: 管理センターでは、一度に複数のエージェント ID を選択し、[ **すべてのエージェント ID** ] ページからそれらを一括で無効にすることができます。
- **Microsoft Graph API**: エージェント ID エンドポイントは、プログラムによる管理をサポートします。 たとえば、ID Protection では、プログラムによるリスク監視のために `riskyAgents` コレクションと `agentRiskDetections` コレクションが公開されます。

### エージェント ID を無効または制限する

組織は、必要なスコープに応じて、3 つのレベルでエージェント ID の使用を制御できます。

| Scope | 動作内容 | 詳細情報 |
| --- | --- | --- |
| **個々のエージェント** | 特定のエージェント ID を無効にして、アクセスとトークンの発行をブロックします。 管理者は管理センターを使用します。所有者とスポンサーは、マイ アカウント ポータルを使用します。 | [テナント内のエージェント ID を表示およびフィルター処理](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-lists)する ·[エンド ユーザー エクスペリエンスでエージェントを管理](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-identities-end-user)する |
| **ブループリント レベルの** | 管理ページからエージェント ID ブループリントを無効にします。 これにより、そのブループリントから新しいエージェント ID が作成されなくなり、既存の ID がブロックされます。 | [テナント内のエージェント ID ブループリントを表示および管理する](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-blueprint) |
| **テナント全体** | 条件付きアクセス ポリシーを使用してすべてのエージェント ID 認証をブロックし、オプションで製品固有の制御 (Microsoft Entra ID、Security Copilot、Copilot Studio、Azure AI Foundry、Microsoft Teams) を通じて新しいエージェント ID の作成をブロックします。 | [テナントでエージェント ID を無効にする](https://learn.microsoft.com/ja-jp/entra/agent-id/disable-agent-identities) |

任意のスコープで無効なエージェント ID を再度有効にすると、アクセスとトークンの発行が復元されます。

注意事項

エージェント ID をグローバルに無効にすると、既存のエージェントが失敗し、Microsoft製品エクスペリエンスが低下し、チームが透明性の低いアプリケーションまたはサービス プリンシパル ID を使用するようにプッシュされる可能性があります。 適用する前に影響を評価します。 部分的なアプローチの場合は、条件付きアクセス ポリシーを使用して、すべてのエージェント ID ではなく特定のエージェントをブロックします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/manage-agent-identities-end-user"} -->
## エンド ユーザー エクスペリエンスでエージェントを管理する

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-identities-end-user
- Summary: Microsoft Entra内のエンド ユーザー エクスペリエンスでエージェント ID を管理する方法について説明します。 所有またはスポンサーのエージェントを簡単に表示、制御、およびアクションを実行できます。

Microsoft Entra の [エージェントの管理] 機能を使用すると、所有またはスポンサーしているエージェント ID を表示および管理できます。 [エージェント ID 情報](https://learn.microsoft.com/ja-jp/entra/agent-id/what-are-agent-identities) は、ユーザーまたはチームに代わって動作する、ボットや自動化されたプロセスなどの特別な ID です。 エージェントの管理機能を使用すると、担当するエージェントを簡単に確認し、その詳細を確認し、それらに対するアクセスを有効、無効、または要求するためのアクションを実行できます。

注

この記事は、エージェント ID の所有者とスポンサーを対象としています。 [ **エージェントの管理** ] メニューは、少なくとも 1 つのエージェント ID を所有またはスポンサーしているユーザーにのみ表示されます。 管理者によるテナント全体の管理については、 [組織内のエージェント ID の管理に関するページを参照してください](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-identities-admin)。

### エージェント ID の所有者またはスポンサーとしてエージェントを管理する

1. My [Account エンド ユーザー ポータル](https://myaccount.microsoft.com/) に、少なくとも 1 つのエージェント ID の所有者またはスポンサーとしてサインインします。
2. 新しいホームページにまだオプトインしていない場合は、バナーで [ **新しいバージョンを使用** ] を選択します。

    注

    新しいホーム ページを既に使用している場合は、バナーに "新しいバージョンのアカウント ホームページを使用しています" というメッセージと [ **以前のバージョンを使用** する] ボタンが表示されます。
3. 左側のメニューで、[ **エージェントの管理**] を選択します。

    注

    このメニュー項目は、少なくとも 1 つのエージェント ID の所有者またはスポンサーである場合にのみ表示されます。
4. **[スポンサーするエージェント]** タブまたは [**所有しているエージェント]** タブを選択して、エージェントを表示します。 [Image: マイ アカウント ポータルの [マネージド エージェント] ページのスクリーンショット。]
5. エージェントを選択すると、その詳細が表示されます。 [Image: エージェントの管理ビューのスクリーンショット。]

### エージェントを有効または無効にする

1. エージェントを無効にするには、一覧からエージェントを選択し、[ **エージェントの無効化]** を選択します。 これにより、ユーザーはアクセスできなくなり、トークンが発行されなくなります。 これは、管理センターからエージェントを無効にした場合と同じ効果があります。

    注

    スポンサーはエージェントを再度有効にすることはできません。 スポンサーが無効にしたエージェントを再度有効にするように所有者または管理者に依頼します。
2. エージェントを再度有効にするには、所有者または管理者が無効なエージェントを選択し、**[エージェントの有効化]** を選択します。 これにより、ユーザーはエージェントにアクセスでき、エージェントにトークンを発行できるようになります。

### エージェント ID に代わってアクセス パッケージを要求する

エージェント ID の所有者またはスポンサーは、次の手順を実行して、そのエージェント ID のアクセス パッケージを要求できます。

1. https://myaccess.microsoft.com でマイ アクセス ポータルにサインインします。
2. [マイ アクセス ポータル] ページで、**[アクセス パッケージ]** を選択します。
3. [アクセス パッケージ] ページで、エージェント ID を要求するアクセス パッケージを見つけて、[ **要求**] を選択します。
4. [Request]\(要求\) ウィンドウの [ **Request details**]\(要求の詳細\) で、[ **Requesting for Sponsored agent]\(スポンサー付きエージェントの要求** \) または **[所有しているエージェントの要求**] を選択します。
5. エージェント ID を選択し、[ **続行**] を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/manage-agents-without-identity"} -->
## エージェント ID を持たないエージェントを管理する

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agents-without-identity
- Summary: この記事では、Microsoft Entra ID にエージェント ID が関連付けられていないレジストリ専用エージェントを管理する方法について説明します。

管理者は、セキュリティと運用効率の両方について、エージェントを 360 度表示する必要があります。 一部のエージェントは、エージェント ID ブループリント プリンシパルとエージェント ID、またはサービス プリンシパルとして Microsoft Entra で表されます。 エージェント レジストリに登録されているが、Microsoft Entra エージェント ID が関連付けられていないエージェントも存在することも珍しくありません。 これらのエージェントは、レジストリのみのエージェントと呼ばれます。 これらは、オンボード中であるか、エージェントの ID プロバイダーとして Microsoft Entra エージェント ID を使用せずにレジストリに登録されている可能性があります。

### レジストリ情報

Microsoft Agent 365 でのエージェント レジストリとその収束に関する現在の情報については、「[Microsoft Agent 365 を使用したエージェント レジストリの収束](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-registry-convergence)」を参照してください。

### エージェント ID なしでエージェントに移動する

エージェント ID のページなしでエージェントにアクセスするには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. 左側のナビゲーション ウィンドウで、**Entra ID**&gt;**Agents**&gt;**Agent レジストリ (プレビュー)** を選択します。
3. 特定のエージェントのエージェント カードの詳細を表示するには、[ **詳細を表示** ] リンクを選択します。 次のようなエージェントのカードの詳細が表示されます。

    - **名前**: エージェントの名前。
    - **レジストリ ID**: レジストリ内のエージェントの一意の識別子。
    - **プラットフォーム**: エージェントを作成したプラットフォーム。
    - **スキル**: エージェントの機能や能力。
    - **ロゴ**: エージェントのロゴ。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/manage-client-id-metadata-document-clients"} -->
## Microsoft Entra IDで CIMD クライアントを管理する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/manage-client-id-metadata-document-clients
- Summary: Microsoft Entra IDでクライアント ID メタデータ ドキュメント クライアントを追加、承認、検索、監視、および削除します。

Microsoft Entra IDは、クライアント ID メタデータ ドキュメント (CIMD) を介して検出されたクライアントをテナント内のエージェント ID として表します。 信頼できる CIMD クライアントを事前に追加し、委任されたアクセス許可を付与し、そのアクティビティを監視し、他のエージェント ID に使用されるのと同じ管理サーフェイスを使用して無効または削除することができます。

Important

Microsoft Entra IDでのクライアント ID メタデータ ドキュメントのサポートは、パブリック プレビュー段階にあります。 このプレビュー版はサービス レベル アグリーメントなしで提供されています。運用環境のワークロードに使用することはお勧めできません。 一部の機能はサポートされていないか、機能が制限されている可能性があります。 詳細については、「 [オンライン サービスのユニバーサル ライセンス条項](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all)」を参照してください。

CIMD シナリオを有効にする前に、制限事項やガバナンスに関する考慮事項を含め、[Microsoft Entra IDのクライアント ID メタデータ ドキュメント](https://learn.microsoft.com/ja-jp/entra/agent-id/client-id-metadata-documents)を確認してください。

**この記事では**

- テナントのポスチャを選択する
    - 既定のポスチャを理解する
    - 厳密なポスチャを構成する
    - オープンポスチャを構成する
- CIMD クライアントを追加する
    - 管理センターを使用して追加する
    - Microsoft Graph経由で追加する
- CIMD クライアントを一覧表示する
    - 管理センターを使用して一覧表示する
    - Microsoft Graphを使用して一覧表示する
- CIMD クライアントの監視

### テナントの体制を選択する

テナントの同意ポリシーは、ユーザーが CIMD クライアントをテナントに追加できるかどうか、および付与できる委任されたアクセス許可を決定します。 既定の動作を確認し、組織に対して厳格なまたはオープンな方針を選択します。 組織の規定により、新規クライアントがデータにアクセスする前に審査が必要となる場合は、厳格なポスチャをとることを推奨します。

| 姿勢 | Behavior | 以下の場合を考えてみましょう |
| --- | --- | --- |
| Default | ユーザーは CIMD クライアントを追加し、`openid`やMicrosoft Graph `User.Read`などの限定されたスコープ セットを付与できます。 リスクベースのステップアップの同意には、他のアクセス許可に対する管理者の承認が必要です。 | 組織では、基本スコープのセルフサービス オンボーディングを許可しますが、追加のアクセス許可を得るには管理者の承認が必要です。 |
| 厳格 | 管理者は、同意、管理センター、またはMicrosoft Graphを通じて承認された各 CIMD クライアントを追加し、すべてのユーザーに必要な OAuth スコープを付与します。 ユーザーによる、新しい CIMD クライアントまたは追加のスコープの承認は行われません。 | 組織では、セキュリティまたはアプリケーションのオンボーディング レビューが必要です。 |
| Open | 管理者は、未確認のクライアントを含む、選択した OAuth アクセス許可に対してユーザーの同意を有効にし、リスクベースのステップアップ同意を無効にします。 このポリシーは、その条件に一致する CIMD クライアントと CIMD 以外のクライアントに適用されます。 各ユーザーは、自身のアクセスについて同意するものとします。 | 組織は、審査済みの権限範囲内で未確認のクライアントのセルフサービス オンボーディングを受け入れます。 |

Warning

ユーザーが OAuth スコープのすべての CIMD クライアントに同意することを許可しないでください。 CIMD ドキュメントは誰でも公開できます。URL を制御しても信頼性は確立されません。 無制限の同意は、テナントを同意フィッシング攻撃や組織データへの不正アクセスのリスクにさらします。 オープン体制では、ユーザーの同意を特定のレビューされたアクセス許可に制限する必要があります。 その同意ポリシーでは、未確認のアプリを含む、CIMD 以外のクライアントとの照合も許可されます。CIMD クライアントに限定することはできません。

#### 既定の状態を理解する

既定の同意ポリシーでは、ユーザーは任意の CIMD クライアントにサインインし、テナントにエージェント ID を作成できます。 `openid`やMicrosoft Graph `User.Read`など、限られた OAuth スコープのセットのみを付与できます。 リスクベースのステップアップ同意は既定で有効になっており、ユーザーが管理者の承認なしに CIMD クライアントに他のアクセス許可を付与できないようにします。

#### 厳密なポスチャを構成する

ユーザーが CIMD クライアントをテナントに追加できないようにするには、テナントの同意設定を更新して、未確認のアプリに対するユーザーの同意をブロックします。 Entra は CIMD クライアントを検証されていないアプリとして扱います。 次の 2 つの方法のいずれかを使用します。

- **同意の設定:**[グローバル管理者](https://entra.microsoft.com)として**Microsoft Entra 管理センター**にサインインします。 **Entra ID**&gt;**エンタープライズ アプリ**&gt;**同意と権限**&gt;**ユーザー同意設定**の順に選択します。 [ **ユーザーの同意を許可しない**] を選択し、[ **保存]** を選択します。 これにより、検証済みアプリを含むすべてのアプリに対するユーザーの同意がブロックされます。 [ユーザーの同意の構成](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-user-consent)を参照してください。
- **同意ポリシー:** **特権ロール管理者**として、`clientApplicationsFromVerifiedPublisherOnly`が`true`であることを必須とするカスタム ユーザー同意ポリシーを構成して割り当てます。 CIMD クライアントを発行元検証できないため、CIMD やその他の未確認のアプリに対するユーザーの同意がブロックされ、ポリシーの他の条件を満たす検証済みアプリが許可されます。 [アプリの同意ポリシーの管理](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/manage-app-consent-policies)を参照してください。

割り当てられたすべてのユーザー同意ポリシーを確認します。検証済み発行元の要件では、未確認のアプリを許可する別のポリシーはオーバーライドされません。 これらの設定では、既存の同意許可を取り消したり、既存の ID を削除したりすることはありません。 以前に承認されたアクセスを停止する必要がある場合は、既存の許可を個別に確認して取り消します。

#### オープン ポスチャを設定する

ユーザーが CIMD クライアントをテナントに追加し、追加したクライアントに特定のアクセス許可を付与できるようにするには、テナントの同意ポリシーを更新します。

1. **カスタム同意ポリシーを定義します。** 同意の対象を特定のリソース アプリケーションに限定し、ユーザーの同意を必要とする委任されたアクセス許可について見直しを行いました。 CIMD クライアントが条件を満たせるように、`clientApplicationsFromVerifiedPublisherOnly` を `false` に設定します。 [アプリの同意ポリシーを管理する](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/manage-app-consent-policies)を参照してください。
2. **ポリシーをすべてのユーザーに適用します。**[ユーザーの同意を構成](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-user-consent)の手順を使用して、既定のユーザー ロールに割り当てます。 割り当てられているその他のポリシーを確認し、設定した制限を迂回してしまうような、広範なユーザーアクセス許可を削除してください。
3. **リスクベースのステップアップ同意をオフにします。** ポリシーの制限を確認した後、[リスクベースのステップアップ同意を構成する](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-risk-based-step-up-consent)を参照して、非基本的な CIMD アクセス許可に対してそれ以外の場合は管理者の承認を必要とするチェックを無効にします。

Warning

オープンな状態を選択すると、悪意のあるクライアントからの同意フィッシング攻撃のリスクがユーザーに発生する可能性があります。 この同意ポリシーは、未認証のアプリを含め、CIMD 以外のクライアントとのマッチングにも適用されます。 リスクベースのステップアップ同意を無効にすると、テナント全体が対象となり、リスクの高い同意要求に対する管理者の自動ステップアップが削除されます。 無制限のユーザーの同意と組み合わせないでください。

### CIMD クライアントを追加する

厳格なポスチャでは、ユーザーが接続する前にクライアントを検証し、そのエージェント ID を作成します。

#### 管理センターを使用して追加する

開始する前に、クライアント所有者から CIMD URL を取得します。 **グローバル管理者**、エージェント **ID 管理者**、**AI 管理者**などのエージェント ID を作成できるロールを持つ、Microsoft Entra テナントのアカウントを使用します。

ユーザーが接続する前に信頼されたクライアントを追加するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**Agents**&gt;**Agent ids** に移動します。
3. **エージェント ID の追加** を選択します。
4. クライアントの CIMD URL を入力して続行します。
5. 作成プロセスを完了します。
6. [保護されたリソースに必要な委任されたアクセス許可のみを付与します](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-agent-access-microsoft-365)。

#### Microsoft Graph経由で追加する

開始する前に、クライアント所有者から CIMD URL を取得します。 **グローバル管理者**、エージェント **ID 管理者**、**AI 管理者**などのエージェント ID を作成できるロールを持つ、Microsoft Entra テナントのアカウントを使用します。

Microsoft Graphベータ エンドポイントを使用して、テナントローカル エージェント ID を作成できます。 管理者が作成した ID には、少なくとも 1 つの所有者またはスポンサーが必要です。 この例では、ターゲット テナントからスポンサー ユーザーをバインドします。 `<sponsor-user-object-id>` をユーザーのオブジェクト ID GUID に置き換えます。

```http
POST https://graph.microsoft.com/beta/servicePrincipals/microsoft.graph.agentIdentity
Authorization: Bearer {token}
Content-Type: application/json

{
  "displayName": "Contoso Agent",
  "clientIdMetadataDocumentUrl": "https://client.contoso.com/oauth/client-metadata.json",
  "sponsors@odata.bind": [
    "https://graph.microsoft.com/v1.0/users/<sponsor-user-object-id>"
  ]
}
```

成功した応答は次のようになります。

```json
{
  "@odata.type": "#microsoft.graph.agentIdentity",
  "id": "11111111-2222-3333-4444-555555555555",
  "agentIdentityBlueprintId": "aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
  "displayName": "Contoso Agent",
  "clientIdMetadataDocumentUrl": "https://client.contoso.com/oauth/client-metadata.json",
  "hasClientIdMetadataDocument": true
}
```

### CIMD クライアントを一覧表示する

CIMD クライアントは、テナント内の他のエージェント ID と共に表示されます。 管理センターを使用して ID を閲覧するか、Microsoft Graph を使用して CIMD 専用のリストを取得します。

#### 管理センターを使用して一覧表示する

調べるテナントのMicrosoft Entraユーザー アカウントでサインインします。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**Agents**&gt;**Agent ids** に移動します。
3. フィルター **クライアント ID メタデータ ドキュメントがある** を追加します。
4. ID を選択して、その詳細、所有者、スポンサー、付与されたアクセス許可、サインイン ログを確認します。

#### Microsoft Graphを使用して一覧表示する

CIMD をバックエンドとするすべてのエージェント ID を一覧表示するには、高度なクエリを使用します:

```http
GET https://graph.microsoft.com/beta/servicePrincipals/microsoft.graph.agentIdentity?$filter=hasClientIdMetadataDocument eq true&$count=true
Authorization: Bearer {token}
ConsistencyLevel: eventual
```

正規の CIMD URL で ID を検索するには:

```http
GET https://graph.microsoft.com/beta/servicePrincipals/microsoft.graph.agentIdentity?$filter=clientIdMetadataDocumentUrl eq 'https://client.contoso.com/oauth/client-metadata.json'&$count=true
Authorization: Bearer {token}
ConsistencyLevel: eventual
```

どちらのフィルターにも、 `$count=true` と `ConsistencyLevel: eventual` 要求ヘッダーが必要です。

### CIMD クライアントの監視

CIMD ベースの ID は、Microsoft Entra のサインイン ログと監査ログにエージェント ID として表示されます。

モニター:

- 成功および失敗したサインイン。
- クライアントを承認または使用するユーザー。
- クライアントがアクセスするリソースと委任されたスコープ。
- 作成、更新、無効化、削除、同意付与イベント。
- クライアントの動作またはリダイレクト先の予期しない変更。

ログに表示されるアプリ ID は CIMD URL から派生します。 クライアントにはホーム アプリケーション テナントがありません。 詳細については、 [Microsoft Entra エージェント ID ログ](https://learn.microsoft.com/ja-jp/entra/agent-id/sign-in-audit-logs-agents)を参照してください。

**関連コンテンツ**

- [Microsoft Entra IDのクライアント ID メタデータ ドキュメント](https://learn.microsoft.com/ja-jp/entra/agent-id/client-id-metadata-documents)
- [クライアント ID メタデータ ドキュメントを使用するようにクライアントを構成する](https://learn.microsoft.com/ja-jp/entra/agent-id/configure-client-id-metadata-document)
- [組織内のエージェント ID を管理する](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent-identities-admin)
- [Microsoft Entra エージェント ID のログ](https://learn.microsoft.com/ja-jp/entra/agent-id/sign-in-audit-logs-agents)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/manage-owners-sponsors-agents"} -->
## エージェント ID とブループリントの所有者とスポンサーを追加および管理する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/manage-owners-sponsors-agents
- Summary: Microsoft Entra 管理センターでエージェント ID ブループリントとエージェント ID の所有者とスポンサーを追加および管理する方法について説明します。

所有者とスポンサーは、Microsoft Entra IDのエージェント ID ブループリントとエージェント ID に対して個別のガバナンス ロールを果たします。 所有者は、エージェントの構成と操作を管理できる技術管理者です。 スポンサーは、エージェントの目的、ライフサイクルの決定、アクセス レビューに対して責任を負うビジネス所有者です。

この記事では、Microsoft Entra 管理センターを使用して所有者とスポンサーを追加および削除する手順について説明します。 所有者とスポンサーの役割と責任の詳細については、 [所有者、スポンサー、およびマネージャーを](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-owners-sponsors-managers)参照してください。

### 前提条件

所有者とスポンサーを管理するには、以下のいずれかに該当している必要があります:

- [エージェント ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-administrator)；または
- 管理するエージェント ID ブループリントまたはエージェント ID の既存の所有者。

### エージェント ブループリントに所有者またはスポンサーを追加する

エージェント ID ブループリントの所有者とスポンサーを管理する場合は、それぞれのタブを使用して、エージェント ID ブループリントまたはエージェント ブループリント プリンシパルに割り当てることができます。

Note

スポンサーとして動的メンバーシップ グループを使用する場合、スポンサープランの承認チェックが成功するまでに、メンバーシップ ルールの変更またはユーザー プロパティの変更後最大 24 時間かかる場合があります。 エージェント ID またはブループリントのスポンサーとして動的グループを割り当てるときは、それに応じて計画します。

[Image: 所有者とスポンサーの役割の一覧を示すブループリントの [所有者とスポンサー] ページのスクリーンショット。]

1. エージェント ID ブループリントの[Agent ID 管理者](https://entra.microsoft.com)または所有者として、[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-administrator) にサインインします。
2. **Entra ID**&gt;**エージェント**&gt;**エージェント設計図**に移動してください。
3. 管理するブループリントを選択します。
4. [ **アクセス** ] で [ **所有者とスポンサー**] を選択します。
5. 管理する対象に応じて、[ **エージェント ブループリント** ] タブまたは [ **エージェント ブループリント プリンシパル** ] タブを選択します。
6. 追加する方法に応じて、[ **追加**&gt;**所有者の追加** ] または [ **スポンサー**の追加] を選択します。
7. 追加するユーザーとグループ (スポンサーのみ) を検索して選択します。
8. **追加**を選択します。

### エージェント ID に所有者またはスポンサーを追加する

個々のエージェント ID に所有者とスポンサーを追加するプロセスは、ブループリントに似ています。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[Agent ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-administrator)またはエージェント ID の所有者としてサインインします。
2. **Entra ID**&gt;**Agents**&gt;**Agent ids** に移動します。
3. 管理するエージェント ID を選択します。
4. [ **アクセス** ] で [ **所有者とスポンサー**] を選択します。
5. **追加**&gt;**所有者を追加**または**スポンサーを追加**を選択します。
6. 追加するユーザーとグループ (スポンサーのみ) を検索して選択します。
7. **追加**を選択します。

### 所有者またはスポンサーを削除する

#### ブループリントから削除する

1. エージェント ID ブループリントの[Agent ID 管理者](https://entra.microsoft.com)または所有者として、[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-administrator) にサインインします。
2. **Entra ID**&gt;**エージェント**&gt;**エージェント設計図**に移動してください。
3. 管理するブループリントを選択します。
4. 左側のメニューから **[所有者とスポンサー** ] を選択します。
5. 管理する対象に応じて、[ **エージェント ブループリント** ] タブまたは [ **エージェント ブループリント プリンシパル** ] タブを選択します。
6. 削除する所有者またはスポンサーの横にあるチェック ボックスをオンにします。
7. **削除**を選択します。

#### エージェント ID から削除する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[Agent ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-administrator)またはエージェント ID の所有者としてサインインします。
2. **Entra ID**&gt;**Agents**&gt;**Agent ids** に移動します。
3. 管理するエージェント ID を選択します。
4. [ **アクセス** ] で [ **所有者とスポンサー**] を選択します。
5. 削除する所有者またはスポンサーの横にあるチェック ボックスをオンにします。
6. **削除**を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/microsoft-entra-sdk-for-agent-identities"} -->
## Microsoft Entra ID認証 SDK サイドカーを構成する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/microsoft-entra-sdk-for-agent-identities
- Summary: トークンを取得して API を呼び出すために、Microsoft Entra ID認証 SDK サイドカーを設定します。

Microsoft Entra ID認証 SDK サイドカーは、エージェントの認証とトークンの取得を処理するコンパニオン サービスです。 これにより、クラウド エージェントは、自身として、またはサインインしているユーザーに代わって API を呼び出すことができます。

この記事では、サイドカー コンテナー、そのブループリント資格情報、およびダウンストリーム API アクセスを構成します。

### 前提条件

- [エージェントの ID 作成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-single-instance-agent)を完了します。これには、テナントの有効化、管理者の承認、記録されたクライアント ID とオブジェクト ID が含まれます。
- ブループリントで構成された資格情報。
- 各下流の API に対して、エージェント ID に付与されたアクセス許可。
- エージェントとサイドカーの共有ネットワーク名前空間 (同じポッド内のコンテナーなど)。

### サイドカー コンテナーを追加する

同じネットワーク名前空間でエージェントとサイドカーを実行し、 `localhost`を介してサイドカーを呼び出します。 実稼働サイドカー ビルドでは、呼び出し元をループバックに制限します。プライベート Docker ブリッジと `sidecar` DNS 名では十分ではありません。 同じ Kubernetes ポッドまたは Azure Container Apps アプリ内のコンテナーは、この境界を共有します。 Docker Compose で、エージェントには `network_mode: "service:sidecar"` を使用します。 サイドカー ポートを発行しないでください。

コンテナーを実行する場所に応じた資格情報の構成を使用します。

- **ローカル ワークステーション:** サンプル コンテナーの起動と開発用資格情報については、[ローカル開発用にサイドカーを実行](https://learn.microsoft.com/ja-jp/entra/agent-id/sidecar-local-development) を参照してください。 上記のネットワーク境界と、以下の API プロファイルおよびオーバーライド設定を適用します。
- **ホストAzure:** マネージド ID をホストに割り当て、ブループリントでフェデレーション資格情報を構成した後で、次の構成を使用します。 ワークステーションの資格情報は提供されません。

Docker Compose フラグメントは、共有ネットワーク レイアウトを示し、資格情報としてユーザー割り当てマネージド ID を使用します：

`AzureAd:ClientCredentials:0:SourceType`を`SignedAssertionFromManagedIdentity`に設定し、`AzureAd:ClientCredentials:0:ManagedIdentityClientId`をユーザー割り当てマネージド ID のクライアント ID に設定します。 これは、 `AzureAd:ClientId`の共有エージェント クライアント ID とは異なる値です。 コンテナーの環境変数では、これらの設定パスにおいて `:` の代わりに `__` が使用されます。

これらの値を構成する前に、[シナリオ識別子ワークシート](https://learn.microsoft.com/ja-jp/entra/agent-id/key-concepts#record-the-identifiers-for-your-scenario)に、シナリオのテナント、設計図、エージェント ID、API 識別子を記録してください。

```yml
services:
  sidecar:
    image: mcr.microsoft.com/entra-sdk/auth-sidecar:1.1.3-azurelinux3.0-distroless
    environment:
      AzureAd__Instance: https://login.microsoftonline.com/
      AzureAd__TenantId: <tenant-id>
      AzureAd__ClientId: <agent-client-id>
      AzureAd__ClientCredentials__0__SourceType: SignedAssertionFromManagedIdentity
      AzureAd__ClientCredentials__0__ManagedIdentityClientId: <managed-identity-client-id>
      ASPNETCORE_URLS: http://localhost:5000

  agent:
    image: <agent-image>
    network_mode: "service:sidecar"
    environment:
      SIDECAR_URL: http://localhost:5000
```

`<agent-image>`をお使いのエージェントのイメージに置き換えます。 この例では、Linux サイドカーを `1.1.3-azurelinux3.0-distroless`にピン留めします。 Windowsの場合は、[Auth SDK サイドカー コンテナー イメージ タグ](https://mcr.microsoft.com/v2/entra-sdk/auth-sidecar/tags/list)から一致するWindowsタグを使用します。

コンテナーがオーケストレーターからワークロード ID トークンを受け取る場合は、代わりに `SignedAssertionFilePath` を使用します。 `ClientSecret`は、ローカル開発にのみ使用します。 ブループリント資格情報をエージェント コンテナーに配置しないでください。

その他の資格情報ソースについては、[Microsoft.Identity.Web 資格情報の説明](https://aka.ms/ms-id-web/credential-description)を参照してください。

### ダウンストリームの API を構成する

各ダウンストリーム API に短い名前を付けます。 そのベース URL、スコープ、トークンの種類を構成します。 たとえば、このプロファイルは、Microsoft Graphのアプリ専用トークンを要求します。

```json
{
  "DownstreamApis": {
    "graph-app": {
      "BaseUrl": "https://graph.microsoft.com/v1.0/",
      "Scopes": [
        "https://graph.microsoft.com/.default"
      ],
      "RequestAppToken": true
    }
  }
}
```

名前が `{apiName}` ルート値になります。 この例では `graph-app`を使用するため、エージェントは `/AuthorizationHeaderUnauthenticated/graph-app`を要求します。

リソースごとの記事では、各 API の構成方法について解説しています。 コンテナーを環境変数で構成するには、JSON パス内の各 `:` を `__`に置き換えます。 例:

```yml
environment:
  DownstreamApis__graph-app__BaseUrl: https://graph.microsoft.com/v1.0/
  DownstreamApis__graph-app__Scopes__0: https://graph.microsoft.com/.default
  DownstreamApis__graph-app__RequestAppToken: "true"
```

### identity オーバーライドを無効のままにする

セットアップ時に記録されたクライアント ID を直接使用します。 `AgentIdentity`、`AgentUserId`、または `AgentUsername` は指定しないでください。これらを指定すると、この記事で説明しているクラウド エージェントのセットアップではなく、別の ID フローが選択されます。

エージェントが使用するエンドポイントでは、オーバーライドを無効のままにしておきます。

```json
{
  "Sidecar": {
    "AllowOverrides": {
      "GetAuthorizationHeader": false,
      "GetAuthorizationHeaderUnauthenticated": false,
      "CallDownstreamApi": false,
      "CallDownstreamApiUnauthenticated": false
    }
  }
}
```

オーバーライドが無効になっている場合でも、共有ループバック境界を介してのみサイドカーにアクセスできるようにします。 認証されていないエンドポイントは、構成された資格情報を使用してアプリ専用トークンを取得できます。

### サイドカーを確認する

共有ネットワーク名前空間内のエージェントコンテナーから、`http://localhost:5000/healthz` を要求します:

```http
GET /healthz
```

エンドポイントは、サイドカーが要求を受け入れているかどうかを報告します。 資格情報、同意、またはダウンストリーム API アクセスは検証されません。 トークンの取得と、下流の呼び出しを別々にテストします。 パブリックなヘルス エンドポイントとして公開しないでください。

### エンドポイントを選択する

| Operation | エンドポイント |
| --- | --- |
| インバウンド アクセス トークンを検証して、そのクレームを返す | `GET /Validate` |
| 受信ユーザー トークンを使用して承認ヘッダーを取得する | `GET /AuthorizationHeader/{apiName}` |
| 受信ユーザー トークンなしで承認ヘッダーを取得する | `GET /AuthorizationHeaderUnauthenticated/{apiName}` |
| サイドカーに、構成されたダウンストリーム API を呼び出させる | `POST /DownstreamApi/{apiName}` |
| サイドカーに、構成済みのダウンストリーム API を、インバウンド ユーザー トークンなしで呼び出す | `POST /DownstreamApiUnauthenticated/{apiName}` |

ID クエリパラメーターを指定せずに、指定された下流の API プロファイルを使用します。 たとえば、アプリのみのアクセスには `/AuthorizationHeaderUnauthenticated/graph-app` を、OBO 用のインバウンド ユーザー トークンを使用する場合は `/AuthorizationHeader/graph` を要求してください。

authorization ヘッダーを持つエンドポイントは、`authorizationHeader` という値を返します。 資格情報として扱い、ログに記録しないでください。

エンドポイントのプロファイル名は、 `DownstreamApis`の下の名前と一致する必要があります。 上記の構成では `graph-app`が定義されているため、 `/AuthorizationHeaderUnauthenticated/graph-app` は有効です。 `graph` プロファイルは定義しません。 OBO で `/AuthorizationHeader/graph` を使用するには、`graph` に示すように、別の委任された  プロファイルを構成します。 エンドポイント パスは、トークンを提供する ID を選択します。プロファイル名によって API 構成が選択されます。

要求と応答の詳細については、 [Auth SDK サイドカー エンドポイントリファレンスを参照してください](https://learn.microsoft.com/ja-jp/entra/msidweb/agent-id-sdk/endpoints)。 未構成のプロファイル名は `400 Bad Request`を返します。ルート名を修正するか、一致する `DownstreamApis` エントリを追加します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/migrate-copilot-studio-agents-to-agent-id"} -->
## Microsoft Entra エージェント ID を使用して Copilot Studio エージェントを再作成する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/migrate-copilot-studio-agents-to-agent-id
- Summary: Microsoft Entra エージェント IDを使用してMicrosoft Copilot Studio エージェントの手動再作成を計画し、置換を検証し、レガシ ID を安全に廃止します。

Microsoft Copilot Studioで作成された古いエージェントの中には、エージェント ID ではなく、プラットフォームで管理されたサービス プリンシパルを使用して認証されるものもあります。 新しいエージェントはエージェント ID を自動的に受け取ります。 現在のライフサイクルの動作については、「[Copilot Studio で Microsoft Entra Agent ID を管理する](https://learn.microsoft.com/ja-jp/microsoft-copilot-studio/admin-use-entra-agent-identities)」を参照してください。

これらのサービス プリンシパルを使用すると、エージェントはAzure Bot Service、Microsoft Teams、Bot Framework のスキルと通信できますが、Microsoft Entraこれらのサービス プリンシパルは、AI エージェントとしてではなく、標準アプリケーションとして扱われます。 Microsoft Entra エージェント IDを採用すると、条件付きアクセス ポリシー、一元化された監査ログ、ライフサイクル管理など、エージェント固有のガバナンスが提供されます。

この記事では、Microsoft Entra エージェント ID を使用して Copilot Studio エージェントを再作成し、従来のサービス プリンシパルを廃止する手動のプロセスについて説明します。 Copilot Studioはエージェント コード、資格情報、デプロイ ライフサイクルを管理するため、このプロセスはカスタム構築エージェントとは異なります。 コードと ID の構成を所有しているエージェントについては、「 [カスタム アプリの登録をエージェント ID に移行する」を](https://learn.microsoft.com/ja-jp/entra/agent-id/migrate-custom-app-registrations-to-agent-id)参照してください。

### 前提条件

Important

手動レクリエーションを選択する前に、現在の[Copilot Studio移行オプションを確認します](https://learn.microsoft.com/ja-jp/microsoft-copilot-studio/govern-migrate-api-entra-agent-identity)。 この記事では、プラットフォームのセルフサービス移行手順ではなく、別の再作成と廃止のプロセスについて説明します。 手動再作成では、新しい ID とチャネル参照を使用して新しいエージェントが作成されます。置き換えを検証するまで、レガシ エージェントを使用可能な状態に保ちます。

開始する前に、次の要件を満たしていることを確認してください。

- 従来のサービス プリンシパルを使用し、プラットフォームの移行オプションを確認した後に手動で再作成するために選択した 1 つ以上のCopilot Studio エージェント。
- **Copilot Studio管理センター**および**Microsoft Entra 管理センター**にアクセスします。
- エージェント ID を管理するための、Microsoft Entra の**Agent ID Developer**または**Agent ID Administrator**ロール。
- 該当する Copilot Studio 環境で置換エージェントを作成および構成するためのアクセス許可。
- [Microsoft Entra エージェント IDの主要な概念に関する](https://learn.microsoft.com/ja-jp/entra/agent-id/key-concepts)知識。

#### ライセンス要件

Microsoft Entra エージェント IDは、エージェント ID とエージェント ID ブループリントを作成および管理するためのプラットフォームを提供する、Microsoft Entra内の製品です。 エージェント ID は、すべてのMicrosoft Entraユーザーが使用できます。

[Microsoft Agent 365](https://learn.microsoft.com/ja-jp/microsoft-agent-365/overview) を使用すると、エージェントはMicrosoft 365サービスとエンタープライズ ワークフロー全体で動作できます。これには、ユーザーごとに **Microsoft Agent 365** ライセンスが必要です。 価格の詳細については、「[Microsoft Agent 365 のプランと価格](https://www.microsoft.com/microsoft-agent-365#plans-and-pricing)を参照してください。

Microsoftセキュリティ機能をエージェントに拡張するには、Microsoft 365 E7 が必要です。 エージェント 365 は Microsoft 365 E7 に含まれており、Microsoft E5/A5/Business Premium (または Microsoft Defender スイート + Microsoft Purview スイート) のアドオンとして使用できます。 詳細については、 [最新の Agent 365 製品条項を参照してください](https://www.microsoft.com/licensing/terms/productoffering/Agent365/EAEAS#clause-2755-h3-1)。

### Microsoft Entra エージェント IDを採用する理由

レガシ サービス プリンシパルを使用するエージェントCopilot Studioは、Microsoft Entra エージェント IDが提供するガバナンス機能を利用しません。 Microsoft Entra エージェント IDを採用することで、組織は次の情報を取得します。

エージェント ID は、ユーザーとワークロードと同じガバナンス モデルの下にエージェントを取り込みます。 エージェント ID に移動すると、次の情報が提供されます。

**アクセスの制御**

- **条件付きアクセスの適用。** ユーザーの場合と同様に、条件付きアクセス ポリシーとコントロールをエージェントとアクセスするリソースに直接適用します。

**エージェント ガバナンス**

- **ライフサイクル管理。** Microsoft Entra ID ガバナンスはエージェント アクセス ライフサイクル ポリシーを管理できるため、エージェントは古いアクセス許可を蓄積しません。
- **マルチクラウドの可視性。** Azure、オンプレミス、およびその他のクラウド環境全体で動作するエージェントは、1 つの ID プレーンを介して管理されます。

**可視性と監査**

- **エージェント固有の監査証跡。** 監査とサインインのログでは、エージェントの行動とそれによってアクセスされるリソースを、一般的なアプリ登録ではなく、特定のエージェントの身元に関連付けます。 このアプローチにより、調査と属性が簡単になります。
- **エージェント レジストリの可視性。** エージェントは組織のエージェント レジストリに表示され、盲点ではなく完全なインベントリが提供されます。

**リスクと保護**

- **ID 保護の対象範囲。** ID Protection は、異常なエージェントの動作を監視し、リスクベースの検出と自動修復を提供します。

### Copilot Studio エージェントとカスタム エージェントの違い

Copilot Studio エージェントには、カスタム エージェントとは異なるアプローチが必要です。

| Aspect | カスタム アプリの登録 | Copilot Studio |
| --- | --- | --- |
| **だれがコードを制御するか** | 自分 (開発者) | Copilot Studio プラットフォーム |
| **SP を作成したのは誰ですか** | あなたは、Azure ポータルまたはGraph APIを通じて | Copilot Studio、エージェントを発行する際に自動的に |
| **資格情報の管理** | FIC、マネージド ID、またはクライアント シークレットを構成する | Copilot Studioは、ユーザーに代わって資格情報を管理します |
| **Microsoft Entra エージェント ID アクション** | Graph APIを使用してブループリントとエージェント ID を作成し、コードを更新する | Microsoft Entra エージェント ID統合を有効にして新しいエージェントを作成し、手動で再構成する |
| **ロールバック戦略** | 古いアプリの登録を使用するようにコードを元に戻す | 新しいエージェントが完全に検証されるまで、レガシ エージェントをアクティブのままにします |

Copilot Studioは ID ライフサイクルを管理するため、カスタム エージェントの場合と同様に、ブループリントとエージェント ID を直接作成しないでください。 ここで説明する手動の再作成パスについては、Copilot Studioで新しいエージェントを作成し、そのチャネルと接続を再構成してから、レガシ エージェントの使用を停止します。 既存のエージェントのサポート対象となる移行については、プラットフォームのドキュメントを参照してください。

### プロセス フェーズを確認する

再作成および非推奨化のプロセスは4つのフェーズで構成されており、各フェーズは前のフェーズを踏まえて進行します。

| 段階 | ゴール | 主要出力 |
| --- | --- | --- |
| **検出** | テナント内のCopilot Studioエージェント関連のすべてのサービス プリンシパルをインベントリします。 | ID メタデータ、エージェント マッピング、サインイン アクティビティ、チャネルデプロイを含むレポートまたはダッシュボード。 |
| **分類する** | 各エージェントを使用レベル別に分類します。 | 優先順位付きのアクション プラン: どのエージェントをクリーンアップするか、どのエージェントを Microsoft Entra エージェント ID を使用して再作成するか、どのエージェントをそのまま残すか。 |
| **再作成** | Microsoft Entra エージェント ID統合を有効にして新しいエージェントを作成し、手動で再構成します。 | Microsoft Entra エージェント IDネイティブなエージェント ID を使用して動作する新しいエージェント。 |
| **検証と廃止** | 新しいエージェントがエンドツーエンドで動作することを確認してから、レガシ エージェントとサービス プリンシパルをセーフガードで廃止します。 | 従来のサービス プリンシパルを削除し、エージェントは Microsoft Entra エージェント ID 上で完全に動作するようになりました。 |

### フェーズ 1: Copilot Studio エージェントを検出する

Copilot Studioエージェントは、サービス プリンシパルに特定のフィンガープリントを残します。 次のシグナルを使用して識別します。

- **タグ パターン:** Copilot Studioは、プロビジョニング中に特定のタグ パターンをサービス プリンシパルに適用します。 最も信頼性の高い検出信号は、 `AgentCreatedBy:CopilotStudio` タグです。 その他の一貫性のあるタグには、`AgenticApp`、`AIAgentBuilder`、`AgenticInstance`、サービス プリンシパルをCopilot Studioの特定のエージェントにリンクする `power-virtual-agents-{agent-id}` タグがあります。
- **Copilot Studio管理センター:** 検出されたサービス プリンシパルを**Copilot Studio管理センター**と相互参照して、関連するエージェント名と ID、最終公開日、およびエージェントの状態を検索します。

Copilot Studioは、エージェントの代わりに認証されるように、エージェントのアプリ登録でプラットフォームで管理される資格情報 (フェデレーション ID 資格情報) を構成します。 Copilot Studioはこれらの資格情報を管理します。 それらを直接検査または管理する必要はありません。

Copilot Studioサービス プリンシパルごとに、次の情報をキャプチャします。

- **ID メタデータ:** 表示名、アプリケーション ID、オブジェクト ID、作成日。
- **エージェント マッピング:** Copilot Studio内の対応するエージェント名と ID。
- **最終更新日:** エージェントが最後に発行または更新された日時。
- **エージェントの状態:** アクティブ、非アクティブ、または下書き。
- **API のアクセス許可:** 委任されたアクセス許可とアプリケーションのアクセス許可が付与されます。
- **接続参照:** エージェントが使用するコネクタとデータ ソース。
- **チャネルのデプロイ:** エージェントが公開されている Teams、Web チャット、またはその他のチャネル。
- **ダウンストリームの依存関係:** エージェントのサービス プリンシパルに依存するワークフロー、Power Automate フロー、またはその他のリソース。

テレメトリ (エージェント セッション数、最後の会話日)、Power Platform 管理センター (環境レベルの展開状態)、Microsoft 365使用状況分析など、より多くのデータ Copilot Studio ソースを使用して検出を強化できます。

### フェーズ 2: Copilot Studio エージェントを分類する

各Copilot Studio エージェントを使用レベルで分類し、移行アプローチを決定します。

| 使用状況 | シグナル | 推奨されるアクション |
| --- | --- | --- |
| **Low** | 30日以上ログインを行っていない、アクティブな会話がない、下書きまたは未公開状態のエージェント。 | クリーンアップ対象の候補。 エージェントとそのサービス プリンシパルを直接使用停止する。移行は必要ありません。 |
| **Medium** | 最近の会話アクティビティ、重要でないビジネス機能、識別可能な所有者。 | Microsoft Entra エージェント ID を使用した再作成の対象。 標準検証を使用してフェーズ 3 を進めます。 |
| **高** | アクティブな日常会話、エージェントに依存する運用ビジネス ワークフロー、Teams または顧客向けチャネルと統合されます。 | 手動レクリエーションを選択する前に、サポートされているプラットフォーム移行オプションと 運用クリティカルなエージェント のセーフガードを確認します。 |

30 日間のサインインしきい値は、Microsoft Entraの既定の保持期間に基づいています。 組織が (Microsoft Sentinel または別の SIEM を通じて) 監査ログの保持期間を延長している場合は、それに応じてしきい値を調整します。

#### 運用に重要なエージェント

使用率が高いCopilot Studioエージェントの場合は、手動による再作成を検討する前に、現在のプラットフォーム移行オプションを確認してください。 手動での再作成は、運用エージェントにとって重大なリスクを伴います。 カットオーバーとロールバックの計画が承認され、置換が検証されるまで、既存のエージェントをアクティブのままにします。

使用率の高いCopilot Studioエージェントに固有のリスクは次のとおりです。

- **チャネルの中断:** Teams チャネルの構成、Web チャットの埋め込み、その他のデプロイでは、既存のサービス プリンシパルのアプリケーション ID が参照されます。 新しいエージェントを作成すると、新しい ID が生成されます。これには、すべてのチャネルデプロイを再構成する必要があります。
- **コネクタの再承認:**古いサービス プリンシパルに関連付けられている接続参照は、新しいMicrosoft Entra エージェント IDで再認証する必要があります。
- **フローの依存関係:** 移行中に、エージェントのサービス プリンシパルを参照している Power Automate フローやその他の連携機能が動作しなくなります。
- **構成の移植性なし:** エージェントのトピック、ナレッジ ソース、および設定は、新しいエージェントで手動で再作成する必要があります。

### フェーズ 3: Microsoft Entra エージェント IDを使用してエージェントを再作成する

Warnung

この手動で再作成する手順では新しいエージェントが作成され、既存のエージェントをその場で変換するものではありません。 構成、チャネル、および内部 ID は自動的に引き継がされません。

**中程度の使用量**の Copilot Studio エージェントについては、次の 7 段階の再作成手順を実行してください。

#### 手順 1: エージェントを特定する

置き換えるサービス プリンシパル (SP) のCopilot Studioで、対応するエージェントを見つけます。 SP の表示名とアプリケーション ID を、**Copilot Studio 管理センター**のエージェントの一覧と一致させます。

#### 手順 2: 現在の構成を文書化する

変更を加える前に、次のドキュメントを参照してください。

- 既存の SP に対するすべての API アクセス許可。
- 接続参照とその承認状態。
- チャネル展開 (Teams、Web チャットなど)。
- Power Automate プロセスまたはその他のダウンストリーム統合。
- カスタム コネクタの構成。

このドキュメントをチェックリストとして使用して、新しいエージェントのすべての項目を再確立します。

#### 手順 3: 再作成の判断を確認する

サポートされているプラットフォームの移行ではなく、手動での再作成が適切であることをエージェント所有者に確認します。 代替システムの構成を行う前に、テスト用チャネルとロールバック手順について合意しておきます。 新しいCopilot Studio エージェントはエージェント ID を自動的に受け取ります。オプトイン設定を探したり、別のブループリントを作成したりしないでください。

#### 手順 4: Microsoft Entra エージェント IDを使用して新しいエージェントを作成する

Copilot Studio で、新しいエージェントを作成します。 この新しいエージェントは、プロビジョニング中にネイティブ エージェント ID を受け取ります。 エージェントのトピック、ナレッジ ソース、および構成を、レガシ エージェントと一致するように再作成します。

Note

既存のエージェントを再発行または再登録すると、Microsoft Entra エージェント ID は作成されません。 Microsoft Entra エージェント IDネイティブ エージェント ID を取得するには、新しいエージェントを作成する必要があります。

#### 手順 5: 新しいエージェント ID を検証する

Microsoft Entra 管理センター の Agents 領域に新しいエージェント ID が正しく表示されていることを確認します。 確認：

- エージェント ID は、正しいブループリントにリンクされています。
- 表示名とメタデータは、エージェントと一致します。
- スポンサー (所有者) が正しく割り当てられている。

#### 手順 6: アクセス許可、接続、チャネルを再構成する

レガシ エージェントと一致するように新しいエージェントを手動で構成します。

- API のアクセス許可を割り当てます。
- 接続参照を承認します。
- コネクタ アクセスを構成します。
- チャネル展開 (Teams、Web チャットなど) を設定します。
- **適切な所有者とスポンサーを割り当てる:** 新しいエージェントを作成すると、既定では作成者が所有者になります。 所有権を確認して更新し、適切な個人またはグループがガバナンス目的でエージェントのスポンサーとして指定されていることを確認します。

Important

チャネル構成 (Teams アプリ マニフェスト、Web チャット埋め込みコード) は、エージェントのアプリケーション ID を参照します。 すべてのチャネル統合を更新して、新しいエージェントのIDを参照するようにする必要があります。

#### 手順 7: 運用環境で再作成されたエージェントを監視する

レガシ エージェントの使用停止に進む前に、新しいエージェントを **10 ~ 14 日間** 監視します。 この期間中は、次のことを確認します。

- エージェントの会話が正しく機能します。
- 接続されているすべてのデータ ソースが期待どおりに応答します。
- Microsoft Entra のサインイン ログに認証エラーは表示されません。
- チャネル統合 (Teams、Web チャット) は期待どおりに動作します。

### フェーズ 4: 検証と使用停止

エージェントを再作成した後、新しい ID をエンド ツー エンドで検証し、このフェーズのセーフガードを使用してレガシ サービス プリンシパルを使用停止します。

#### 使用停止前に再作成されたエージェントを検証する

次のチェックリストを使用して、レガシ ID を使用停止する前に、新しいエージェントが正しく機能していることを確認します。

| チェック | 確認方法 | 期待される結果 |
| --- | --- | --- |
| **エージェントの会話** | 構成されているすべてのチャネルを介してテスト メッセージを送信します。 | エージェントは認証エラーなしで正しく応答します。 |
| **接続参照** | 接続されている各データ ソースを使用するアクションをトリガーします。 | すべてのデータ ソースから期待される結果が返されます。 |
| **サインイン ログ** | **Microsoft Entra 管理センター**&gt;**サインイン ログで**、新しいエージェント ID でフィルター処理します。 | 正常な状態の新しいエージェント ID のサインイン イベントが表示されます。 |
| **監査ログ** | **Microsoft Entra 管理センター**&gt;**Audit ログ**。 | エージェント ID 作成イベントがログに記録されます。 |
| **チャネルのデプロイ** | 各チャネル (Teams、Web チャットなど) をテストします。 | エージェントは到達可能であり、すべてのチャネルで機能します。 |
| **Power Automate フロー** | エージェントを参照するすべてのフローをトリガーします。 | フローは、新しい ID で正常に実行されます。 |

#### 並列実行（使用量が中程度のエージェントに推奨）

可能であれば、完全に切り替える前に、古いエージェントと新しいエージェントを並行して稼働させてください。 並列検証を実行するには、次の手順に従います。

1. エージェント ID を持つ新しいエージェントの検証中は、古いエージェントを公開し、機能したままにしておきます。
2. ユーザーまたはテスト チャネルのサブセットを新しいエージェントに転送します。
3. 10 日から 14 日間のエラー、会話の失敗、アクセス許可の問題の両方を監視します。
4. 新しいエージェントが完全に検証されたら、使用停止に進みます。

#### セーフガードの廃止

レガシ SP を使用停止する前に、次の手順を実行します。

- **削除前スナップショット:** SP のメタデータ、アクセス許可、監査履歴をエクスポートします。 このエクスポートは、何かが見逃された場合にロールバック参照を提供します。
- **段階的なバッチ:**複数のCopilot Studio SP を使用停止にする場合は、小さなバッチ (ウェーブあたり 20 から 50 SP) で削除します。
- **最初にソフト削除する:** Microsoft Entra のソフト削除機能 (30 日間のごみ箱) を使用してから、ハード削除します。

#### レガシー エージェントとサービス プリンシパルを廃止する

Warnung

Copilot Studioでエージェントを最初に発行または削除せずにアプリの登録を削除すると、エージェントの認証が中断されます。 Microsoft Entra ID に触れる前に、必ずCopilot Studioでエージェントを使用停止にしてください。

レガシ サービス プリンシパルの利用を停止するには、次の手順に従います。

1. **Copilot Studioでエージェントの発行を取り消すか、削除します。** この手順により、プラットフォームがエージェントに代わって認証を停止します。
2. 古いアプリの登録から API アクセス許可を削除します。
3. プラットフォーム管理の資格情報については、[Copilot Studio の ID ライフサイクルに関するガイダンス](https://learn.microsoft.com/ja-jp/microsoft-copilot-studio/admin-use-entra-agent-identities)に従ってください。 プラットフォームのライフサイクルとは別に、これらの資格情報を変更しないでください。
4. アプリの登録を削除すると、30日間のソフト削除状態に入ります。
5. 30 日後、必要に応じて、完全な削除またはハード削除を確認します。

### 一般的な問題のトラブルシューティング

次の表は、再作成および非推奨化のプロセス中に発生する可能性がある一般的な問題と、その解決方法を示しています。

| 現象 | 考えられる原因 | Resolution |
| --- | --- | --- |
| エージェントの作成後、新しいエージェント ID が **Microsoft Entra 管理センター** に表示されない | その ID は見つかっておらず、プロビジョニングについて調査が必要です。 | Copilot Studio で **[Settings]**&gt;**[Advanced]**&gt;**[Metadata]**&gt;**[Entra エージェント ID]** を確認し、その ID を使用して ID 情報を見つけます。 ID が見つからない場合は、別の代替 ID を作成する前に、Copilot Studio のサポートまでお問い合わせください。 |
| 切り替え後にエージェントが応答を停止する | チャネル構成では、引き続き古い SP のアプリケーション ID が参照されます。 | 新しいエージェントの ID を参照するようにチャネル構成を更新します。 Teams アプリ マニフェストと Web チャット埋め込みコードを確認します。 |
| 接続参照エラー | コネクタは古い SP に対して承認されており、新しい ID で再認証する必要があります。 | 新しいエージェントの ID を使用して、Copilot Studio内の各接続参照を再認証します。 |
| Power Automate のフローが失敗しました | フローは、古い SP のアプリケーション ID またはサービス プリンシパルを参照します。 | 新しいエージェントの ID を使用するようにフロー接続とトリガーを更新します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/migrate-custom-app-registrations-to-agent-id"} -->
## カスタム アプリ登録をエージェント ID に移行する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/migrate-custom-app-registrations-to-agent-id
- Summary: エージェント固有のガバナンスとセキュリティのために、AI エージェントを標準のMicrosoft Entra アプリ登録からエージェント ID に移行する方法について説明します。

標準のMicrosoft Entraアプリの登録またはサービス プリンシパルを使用して AI エージェントを構築した場合、エージェントは他のアプリケーションと同様に認証されます。 条件付きアクセス ポリシー、一元化された監査ログ、エージェント ID が提供するライフサイクル管理などのエージェント固有のガバナンス機能は利用されません。

この記事では、コードと ID 構成を所有するエージェントをエージェント ID に移行する方法について説明します。 エージェント ID リソース (ブループリントとエージェント ID) を作成し、アプリケーション コードを更新し、古い ID を使用停止にします。 Microsoft Copilot Studioを使用して作成されたエージェントについては、「[エージェント ID にCopilot Studioエージェントを移行する](https://learn.microsoft.com/ja-jp/entra/agent-id/migrate-copilot-studio-agents-to-agent-id)を参照してください。

### 前提条件

- 認証にアプリ登録またはサービス プリンシパルを使用する既存の AI エージェント。
- ブループリントとエージェント ID を作成するための **Agent ID Developer** または **Agent ID Administrator** ロール。
- **特権ロール管理者**ロール（Microsoft Graph アプリケーションのアクセス許可を付与するため）
- 手順 2 で使用する Microsoft Graph v1.0 API とベータ版のエージェント ID エンドポイントへのアクセス。
- エージェント ID の主要概念に関する知識。 詳細については、「 [エージェント ID の概念」を](https://learn.microsoft.com/ja-jp/entra/agent-id/key-concepts)参照してください。

#### ライセンス要件

Microsoft Entra エージェント IDは、エージェント ID とエージェント ID ブループリントを作成および管理するためのプラットフォームを提供する、Microsoft Entra内の製品です。 エージェント ID は、すべてのMicrosoft Entraユーザーが使用できます。

[Microsoft Agent 365](https://learn.microsoft.com/ja-jp/microsoft-agent-365/overview) を使用すると、エージェントはMicrosoft 365サービスとエンタープライズ ワークフロー全体で動作できます。これには、ユーザーごとに **Microsoft Agent 365** ライセンスが必要です。 価格の詳細については、「[Microsoft Agent 365 のプランと価格](https://www.microsoft.com/microsoft-agent-365#plans-and-pricing)を参照してください。

Microsoftセキュリティ機能をエージェントに拡張するには、Microsoft 365 E7 が必要です。 エージェント 365 は Microsoft 365 E7 に含まれており、Microsoft E5/A5/Business Premium (または Microsoft Defender スイート + Microsoft Purview スイート) のアドオンとして使用できます。 詳細については、 [最新の Agent 365 製品条項を参照してください](https://www.microsoft.com/licensing/terms/productoffering/Agent365/EAEAS#clause-2755-h3-1)。

### 移行の利点を確認する

Microsoft Entra エージェント IDでは、AI エージェントの認証と承認のための特殊な ID コンストラクトが提供されます。 エージェント ID ブループリントはガバナンス テンプレートとして機能し、エージェント ID は、エージェントが認証、トークンの取得、リソースへのアクセスに使用するランタイム プリンシパルです。 エージェント ID に移行すると、次の情報が得られます。

エージェント ID は、ユーザーとワークロードと同じガバナンス モデルの下にエージェントを取り込みます。 エージェント ID に移動すると、次の情報が提供されます。

**アクセスの制御**

- **条件付きアクセスの適用。** ユーザーの場合と同様に、条件付きアクセス ポリシーとコントロールをエージェントとアクセスするリソースに直接適用します。

**エージェント ガバナンス**

- **ライフサイクル管理。** Microsoft Entra ID ガバナンスはエージェント アクセス ライフサイクル ポリシーを管理できるため、エージェントは古いアクセス許可を蓄積しません。
- **マルチクラウドの可視性。** Azure、オンプレミス、およびその他のクラウド環境全体で動作するエージェントは、1 つの ID プレーンを介して管理されます。

**可視性と監査**

- **エージェント固有の監査証跡。** 監査とサインインのログでは、エージェントの行動とそれによってアクセスされるリソースを、一般的なアプリ登録ではなく、特定のエージェントの身元に関連付けます。 このアプローチにより、調査と属性が簡単になります。
- **エージェント レジストリの可視性。** エージェントは組織のエージェント レジストリに表示され、盲点ではなく完全なインベントリが提供されます。

**リスクと保護**

- **ID 保護の対象範囲。** ID Protection は、異常なエージェントの動作を監視し、リスクベースの検出と自動修復を提供します。

### 移行フェーズを確認する

エージェント ID への移行は、単一ステップの切り替えではなく、段階的なプロセスです。 このガイドでは、プロセスを 4 つのフェーズに編成し、それぞれ前のフェーズの出力を基にしています。 段階的なモデルにより、アクティブなワークロードをサポートする可能性のあるサービス プリンシパルが早期に削除されるのを防ぐことができます。 移行または使用停止アクションの前に、適切な検出と分類が行われます。

| 段階 | ゴール | 主要出力 |
| --- | --- | --- |
| **検出** | テナント内のすべてのエージェント関連の ID (サービス プリンシパル、アプリの登録、およびその使用状況シグナル) のインベントリを作成します。 | 各エージェントの ID メタデータ、サインイン アクティビティ、アクセス許可、所有権、ビルダーの配信元を含む構造化されたレポートまたはダッシュボード。 |
| **分類** | 使用レベルと配信元ごとに各 ID を分類します。 | 優先順位付けされたアクション プラン: クリーンアップするID、移行するID、そのまま残すID。 |
| **移行** | エージェント ID リソース (ブループリント + エージェント ID) を作成し、それらを使用するようにエージェントを更新します。 | エージェント ID で実行され、アクセス許可と資格情報が一致する新しいエージェント ID の ID。 |
| **検証と使用停止** | 新しい ID がエンドツーエンドで機能することを確認し、必要に応じて並列実行を行い、安全措置を講じてレガシ ID を廃止します。 | レガシIDが削除され、エージェントはエージェントIDに完全に依存しています。 |

### フェーズ 1: 既存のアプリ登録を検出する

何かを移行する前に、テナント内のエージェント関連 ID の完全なインベントリを作成します。 組織全体のスイープから始めてすべての移行候補を見つけ、次に個々のエージェントに絞り込んで、移行中に必要な構成の詳細をキャプチャします。

#### 組織レベルのインベントリを作成する

AI エージェントを表す可能性のあるすべてのサービス プリンシパルについてテナントをスキャンします。 目標は、使用状況シグナルを表示し、次のフェーズで各 ID を分類するのに役立つ構造化されたレポートを作成することです。

候補のサービス プリンシパルごとに、次の情報をキャプチャします。

- **ID メタデータ:** 表示名、アプリケーション ID、オブジェクト ID、作成日、テナント。
- **所有者情報:** 割り当てられた所有者、所有チームまたは部門 (使用可能な場合)。
- **サインイン アクティビティ:** 最後の対話型サインインと非対話型サインイン、30 日、90 日、180 日間のサインイン回数。
- **監査ログ シグナル:** サービス プリンシパルを作成したソース システム、作成イベント、最近の変更、またはアクセス許可の変更。
- **タグ分析:** サービス プリンシパルに適用されたタグ。ビルダー固有のタグ パターンが含まれているかどうかを確認します。
- **API のアクセス許可:** 委任されたアクセス許可と付与されたアプリケーションのアクセス許可、管理者の同意状態、アクセス許可の機密性レベル。
- **その他の ID 構成:** 使用される資格情報、OAuth フロー、カスタム属性、RBAC ロールの割り当て、リダイレクト URI、およびダウンストリームの依存関係。 エージェント ID として ID を正しく再作成するには、移行中にこれらの構成の詳細が必要です。

ヒント

構成の詳細のほとんどは、Microsoft Graphを使用してプログラムでプルできます。 `GET /applications`エンドポイントと`GET /servicePrincipals` エンドポイントを使用して、アクセス許可、資格情報、所有権などをプルします。 アプリケーションで使用される OAuth フローとダウンストリームの依存関係については、アプリケーション コードを確認します。

#### ログとアクセス許可の分析を使用してエージェントを識別する

タグを持たないサービス プリンシパルの場合は、動作シグナルと構成シグナルを使用して、可能性の高いエージェント ID を識別します。 1つの信号は確定的でない。 シグナルをまとめて確認し、各候補の証拠を文書化します。 組織がスコア付け方法を定義して検証しない限り、数値信頼度スコアを割り当てないでください。

| シグナル カテゴリ | 注目すべきポイント | エージェントを示す理由 |
| --- | --- | --- |
| **API のアクセス許可** | Bot Framework、Azure OpenAI、Azure AI Services、または Cognitive Services API を対象とするアプリケーションのアクセス許可。 | エージェントは、これらの API を機能させる必要があります。従来のアプリケーションでは、それらを一緒に要求することはめったにありません。 |
| **リダイレクト URI** | `token.botframework.com`、`botframework.com`、またはAzure Bot Serviceエンドポイントを指す URI。 | これらの URI は、会話エージェントによって排他的に使用される Bot Framework コールバック URL です。 |
| **サインイン パターン** | 頻度が高く、ユーザー コンテキストが関連付けられていない非対話型サインインまたはサービス プリンシパル サインイン。 | エージェントは自律的に認証されます。通常、人間向けのアプリには対話型サインイン アクティビティがあります。 |
| **トークンの対象者** | `https://api.botframework.com`、Azure OpenAI エンドポイント、または AI サービス エンドポイントに対して要求されたトークン。 | トークンの対象ユーザーは、サービス プリンシパルが呼び出しているリソースを明らかにします。 |
| **リソース グループの関連付け** | Bot Service、Azure OpenAI、または AI Search リソースを含むリソース グループにリンクされているサービス プリンシパル。 | AI インフラストラクチャとの併配置は、サービス プリンシパルがエージェント ワークロードにサービスを提供するよう提案します。 |
| **名前付け規則** | `agent`、`bot`、`copilot`、`assistant`、`orchestrator`などの用語を含む表示名。 | 決定論的ではありませんが、名前付けパターンは、他のシグナルと組み合わせた場合に、エージェントワークロードと強く相関します。 |

ヒューリスティック検出を運用可能にするには、Microsoft Graphを使用してサービス プリンシパルのサインイン ログとアクセス許可付与をプログラムで照会します。 (Microsoft Sentinelまたは別の SIEM を使用して) ログリテンション期間が延長されたテナントの場合は、Microsoft Entraの既定の 30 日間のサインインリテンション期間を超えて分析ウィンドウを展開し、信号の精度を向上させます。

ヒューリスティック検出では、確認済みのエージェントではなく、候補が生成されます。 分類に進む前に、すべての一致を確認してください。 Azure OpenAI を呼び出すが自律的なエージェントではないバックエンド マイクロサービスなど、誤検知が予想されます。

#### 組織のナレッジ ソースを使用してエージェントを検出する

自動化されたメソッドでは、すべてのエージェントが見つからない場合があります。特に、汎用 API アクセス許可を持ち、名前付け規則の重複がないカスタム構築エージェントは、タグベースのヒューリスティック スキャンでは見えません。 そのため、次の点を考慮する必要があります。

**CMDB と資産インベントリの調整**

検出されたサービス プリンシパルを、組織の構成管理データベースまたはアプリケーション ポートフォリオ レジストリに対して相互参照します。 CMDB の "AI エージェント"、"チャットボット"、または "仮想アシスタント" ワークロードの種類として登録されているアプリケーションは、対応するサービス プリンシパルと照合し、移行インベントリに追加する必要があります。

**開発者による自己申告**

多数のアプリ登録があるテナントの場合は、移行インベントリをアプリケーション所有者に発行し、サービス プリンシパルが AI エージェントを表しているかどうかを証明するように依頼します。 このアプローチでは、アプリケーション所有者がワークロードの種類に関する明確な知識を持っているため、自動スキャンで実現できる領域を超えて検出をスケーリングします。 自己証明を期限とエスカレーション パスと組み合わせて、完了を促進します。

#### 推奨される検出シーケンス

次のメソッドを順番に実行します。

1. **タグベースのスキャン:** タグ付けされたすべてのエージェントを自動的に識別します。 これらのエージェントは、確認された候補です。
2. **ヒューリスティック分析:** 残りのタグなしサービス プリンシパルをスキャンして、動作シグナルを検出します。 複数の裏付けとなるシグナルを持つ候補に、レビュー対象としてフラグを付けます。
3. **CMDB 照合:** 残っているサービス プリンシパルを資産台帳と照合し、一見して分かりにくい名前で登録されているエージェントを特定します。
4. **開発者による確認:** 未照合の残りのリストをアプリケーションの所有者に公開し、最終的な分類を依頼します。

### フェーズ 2: 移行用のエージェント ID を分類する

検出レポートを使用して、各サービス プリンシパルを使用レベル別に分類し、移行の進め方を決定します。

| 使用状況 | シグナル | 推奨されるアクション |
| --- | --- | --- |
| **Low** | 30 日以上のサインイン アクティビティなし、所有者の割り当てなし、アクティブな使用での API アクセス許可なし。 | クリーンアップ対象の候補。 移行をスキップして、直接サービスを終了します（フェーズ 4）。 |
| **Medium** | 最近のサインイン アクティビティ、運用以外のアクセス許可、識別可能な所有者。 | 移行の候補。 標準検証を使用してフェーズ 3 ~ 4 を進めます。 |
| **高** | 頻繁なサインイン、運用 API のアクセス許可、SP に依存するアクティブなワークフロー。 | 移行には細心の注意を払ってください。 拡張並列実行 (フェーズ 4)、ロールバック 計画、利害関係者のサインオフが必要です。 |

30 日間のサインインしきい値は、Microsoft Entraの既定の保持期間に基づいています。 組織がMicrosoft Sentinelまたは別の SIEM を通じて監査ログのリテンション期間を保持している場合は、それに応じてしきい値を調整します。

### フェーズ 3: アプリの登録をエージェント ID に移行する

このフェーズでは、ID が標準のアプリ登録またはサービス プリンシパルとして作成されたエージェントの技術的な移行手順について説明します。 新しいエージェント ID リソースを作成し、2 段階のトークン取得モデルを使用するようにアプリケーション コードを更新します。 手順 1 から 3 は、Microsoft Entra テナントを対象とします。 手順 4 では、アプリケーション コードの変更を対象とします。

Important

既存のアプリ登録またはサービス プリンシパルをエージェント ID に変換するインプレース変換はありません。 移行するには、既存の ID と共に新しいエージェント ID を作成し、それを使用するようにエージェントを移行する必要があります。

以下のブループリントとエージェントごとのプロビジョニング手順は、フリート パターンに従います。 デプロイで 1 つの構成済み ID を持つ 1 つのエージェントを実行する場合は、ID のセットアップに [単一インスタンス エージェントを作成](https://learn.microsoft.com/ja-jp/entra/agent-id/create-single-instance-agent) するを使用し、単一インスタンス API のチュートリアルに従います。 エージェント ID の中から選択する共有ランタイムの場合は、フリートのセットアップと要求ごとの ID の選択をまとめて扱います。 [\[シナリオの識別子を記録する\]](https://learn.microsoft.com/ja-jp/entra/agent-id/key-concepts#record-the-identifiers-for-your-scenario) を使用して、古い識別子と新しい識別子を個別に記録します。

#### 手順 1: エージェント ID ブループリントを作成する

この手順を完了するには、ブループリントとエージェント ID を作成するために必要なのは、**Agent ID Developer** ロールまたは **Agent ID Administrator** ロールです。また、Microsoft Graph アプリケーションのアクセス許可を付与するには、**Privileged Role Administrator** ロールが必要です。

ブループリントは、エージェントのガバナンス テンプレートです。 その下に作成されたすべてのエージェント ID が継承する資格情報とアクセス許可ポリシーを定義します。

Microsoft Graphを使用してブループリントを作成します。

```http
POST https://graph.microsoft.com/v1.0/applications/microsoft.graph.agentIdentityBlueprint
Content-Type: application/json

{
    "@odata.type": "Microsoft.Graph.AgentIdentityBlueprint",
    "displayName": "My Agent Blueprint",
    "sponsors@odata.bind": [
        "https://graph.microsoft.com/v1.0/users/<sponsor-user-id>"
    ],
    "owners@odata.bind": [
        "https://graph.microsoft.com/v1.0/users/<owner-user-id>"
    ]
}
```

または PowerShell を使用する:

```powershell
$body = @{
    "@odata.type" = "Microsoft.Graph.AgentIdentityBlueprint"
    "displayName" = "My Agent Blueprint"
    "sponsors@odata.bind" = @("https://graph.microsoft.com/v1.0/users/<sponsor-user-id>")
    "owners@odata.bind" = @("https://graph.microsoft.com/v1.0/users/<owner-user-id>")
} | ConvertTo-Json -Depth 5

Invoke-MgGraphRequest `
    -Method POST `
    -Uri "https://graph.microsoft.com/v1.0/applications/microsoft.graph.agentIdentityBlueprint" `
    -Headers @{ "OData-Version" = "4.0" } `
    -Body $body `
    -ContentType "application/json"
```

Important

個々のエージェント ID ではなく、ブループリントで資格情報を作成します。 エージェント ID を作成する前に、ブループリントでフェデレーション ID 資格情報を構成します。

##### ブループリントで資格情報を構成する

エージェント ID は、推奨される資格情報の種類としてフェデレーション ID 資格情報 (FIC) を使用します。 マネージド ID は、シークレット管理を排除するため、運用環境のデプロイに推奨されるオプションです。 運用環境では、クライアント シークレットと証明書もサポートされています。 移行作業を減らすには、既存のアプリ登録で使用するのと同じ資格情報の種類を再利用することを検討してください。

推奨される資格情報は、ホスティング環境によって異なります。

| ホスティング環境 | 推奨される資格情報 | Notes |
| --- | --- | --- |
| Azure (App Service、AKS、Container Apps、VM) | ユーザー指定のマネージド ID | 運用環境で最も安全です。 シークレット管理は必要ありません。 |
| 非Azure クラウド (AWS、GCP) | 外部 IDP を使用したフェデレーション ID 資格情報 | クラウド プロバイダーとのワークロード ID フェデレーションを構成します。 |
| オンプレミスまたはローカル開発 | クライアント シークレットまたは証明書 | 運用環境のオンプレミスデプロイでは、クライアント シークレットよりも証明書をお勧めします。 ローカル テストにのみクライアント シークレットを使用します。 |

資格情報を構成したら、ブループリントのサービス プリンシパルを作成します。 ブループリントでエージェント ID を作成する前に、サービス プリンシパルが必要です。

```http
POST https://graph.microsoft.com/v1.0/servicePrincipals
Content-Type: application/json

{
    "appId": "<blueprint-app-id>"
}
```

#### 手順 2: エージェント ID を作成する

この手順を完了するには、 **エージェント ID の開発者** ロールまたは **エージェント ID 管理者ロールが** 必要です。

エージェント ID は、エージェントが使用するランタイム プリンシパルです。 ブループリントの下に作成し、 **スポンサー** (必須)、人間のユーザー、またはエージェントの責任を負うグループを割り当てます。 管理目的で **所有者** を割り当てることをお勧めします。

```http
POST https://graph.microsoft.com/beta/serviceprincipals/Microsoft.Graph.AgentIdentity
OData-Version: 4.0
Content-Type: application/json

{
    "displayName": "Customer Service Agent - Production",
    "agentIdentityBlueprintId": "<blueprint-app-id>",
    "sponsors@odata.bind": [
        "https://graph.microsoft.com/v1.0/users/<sponsor-user-id>"
    ]
}
```

応答からエージェント ID のクライアント ID を記録します。 この値は、アプリケーション コードを更新するときに必要です。

#### 手順 3: アクセス許可を構成する

元のアプリ登録からエージェント ID に API アクセス許可をレプリケートします。 この手順を完了するには、管理者の同意を必要とするアプリケーションのアクセス許可を付与する **特権ロール管理者** ロールが必要です。 次の 2 つのオプションがあります。

- **直接割り当て:** エージェント ID に直接アクセス許可を割り当てます。 このオプションは、各エージェント ID に異なるアクセス許可が必要な場合に使用します。
- **継承されたアクセス許可:** ブループリントに対するアクセス許可を構成し、継承を有効にします。 このオプションは、ブループリントの下にあるすべてのエージェント ID が同じアクセス許可を共有する場合に使用します。

Microsoft Graph アプリケーションのアクセス許可を複製するには、`appRoles` API を使用して、同じ  をエージェントのサービス プリンシパルに付与します。 委任されたアクセス許可の場合は、`oauth2PermissionGrants` API の作成を使用して、必要なを追加します。 必要なアプリケーションのアクセス許可に対して管理者の同意が付与されていることを確認します。

##### OBO サポートの構成 (対話型エージェントのみ)

フリートがユーザーの代理として動作するために On-Behalf-of (OBO) フローを使用している場合は、ブループリントで受信スコープを公開し、フロントエンド アプリケーションを更新して、前のリソースのスコープではなくそのスコープを要求します。 その後、[ユーザーの要求を認証してルーティング](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-fleet-authenticate-users)し、[ルーティング先のエージェントの IDを 用いて、そのユーザーとして API を呼び出します](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-fleet-call-apis-as-user)。 単一インスタンス パスについては、フリートの blueprint-audience 構成をコピーする代わりに、[ASP.NET Core を使用してユーザーとしてカスタム API を呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-call-custom-api-as-user) に従ってください。

元のアプリの登録に RBAC ロールの割り当てがAzureされている場合は、新しいエージェント ID のサービス プリンシパルに同じロールを割り当てて、実行時に必要なAzure リソースにアクセスできるようにします。

```powershell
New-AzRoleAssignment `
    -ObjectId "<agent-identity-service-principal-id>" `
    -RoleDefinitionName "Contributor" `
    -Scope "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

#### 手順 4: アプリケーション コードを更新する

エージェント ID は、2 段階のトークン取得モデルを使用します。 エージェントは、最初にブループリントの資格情報を使用してブートストラップ トークンを取得してから、エージェント固有のトークンと交換します。 コードの更新の詳細については、次のシナリオを参照してください。

- アプリのみでのトークン取得手順の完全な解説については、[ASP.NET Core を使用してエージェントとしてカスタム API を呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-custom)を参照してください。
- [ASP.NET Core を使用してユーザーとしてカスタム API を呼び出し](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-call-custom-api-as-user)、対話型エージェントのガイダンス、コード サンプル、トークンの構成について確認してください。 これらのエージェントのトークン フローは、ユーザー トークンがユーザー コンテキストを持つエージェント トークンと交換される OBO 交換を追加します。

これら 2 つのチュートリアルでは、構成された 1 つのエージェント ID を使用します。 フリートの場合は、[フリート内でエージェントとして API を呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-fleet-call-apis-as-agent)か、または[フリート内でユーザーとして API を呼び出す](https://learn.microsoft.com/ja-jp/entra/agent-id/aspnet-core-fleet-call-apis-as-user)して、各操作でランタイムのディレクトリから適切なエージェント ID を選択します。

### フェーズ 4: 検証と使用停止

エージェント ID を移行した後、古い ID を使用停止にする前に、新しいエージェント ID が正しく動作することを検証します。

#### 移行されたエージェント ID を検証する

| チェック | 確認方法 | 期待される結果 |
| --- | --- | --- |
| **トークンの取得** | エージェントを実行し、トークンの応答を調べます。 | エージェントは、2 段階のフローを使用してトークンを正常に取得します。 認証エラーはありません。 |
| **API アクセス** | エージェントが行うすべての API 呼び出しを実行します。 | すべてのダウンストリーム API は、期待される結果を返します。 401/403 エラーはありません。 |
| **サインイン ログ** | **Microsoft Entra 管理センター**&gt;**サインイン ログで**、新しいエージェント ID でフィルター処理します。 | 正常な状態の新しいエージェント ID のサインイン イベントが表示されます。 |
| **監査ログ** | **Microsoft Entra 管理センター**&gt;**Audit ログ**。 | エージェント ID の作成イベントとアクセス許可の割り当てイベントがログに記録されます。 |
| **条件付きアクセス** | リソースを対象とする CA ポリシーを確認します。 | CA ポリシーは、新しいエージェント ID を正しく評価します。 予期しないブロックはありません。 |

#### 古い ID と新しい ID を並列で実行する

使用率が高いエージェントの場合は、切り替える前に、古い ID と新しい ID を並べて実行します。

1. 新しいエージェント ID で構成されたエージェントの並列インスタンスをデプロイします。
2. 少量のトラフィックを慎重に新しいインスタンスにルーティングします。 ワークロードのリスクとロールバックの容量に基づいて、初期のシェアを選択してください。
3. 両方のインスタンスでエラー、待機時間の違い、アクセス許可の問題を監視します。
4. テレメトリを確認し、ロールアウト条件を満たした後、トラフィックを徐々に増やします。 ワークロードに基づいて監視期間を設定します。
5. 100% のトラフィックが新しい ID で実行されたら、使用停止に進みます。

機能フラグまたはトラフィック分割インフラストラクチャを使用してロールアウトを制御します。 この方法では、問題が発生した場合にすぐに古い ID に戻すことができます。

#### セーフガードの廃止

新しいエージェント ID を検証し、運用トラフィックを伝達したら、古い ID を使用停止します。 リスクを最小限に抑えるには、次のセーフガードに従います。

- **削除前スナップショット:** 削除する前に、サービス プリンシパルのメタデータ、アクセス許可、監査履歴をエクスポートします。 このエクスポートは、検証中に何かが見逃された場合にロールバック参照を提供します。
- **段階的なバッチ:** 複数の ID を廃止する場合は、確認しやすいように、少しずつ削除してください。 想定されるプラットフォームの制限ではなく、テストされたロールバック容量に基づいて各ウェーブ サイズを設定します。
- **最初に論理的に削除する:**Microsoft Entraの論理的な削除機能 (アプリケーションの場合は 30 日間のごみ箱) を使用してから、ハード削除します。 この手順により、復旧期間が提供されます。

#### 元のアプリの登録を使用停止する

古い ID を使用停止にするには、次の手順に従います。

1. 古いアプリの登録から API アクセス許可を削除します。
2. 古いサービス プリンシパルのAzure RBACロールの割り当てを取り消します。
3. 古いアプリの登録時にクライアント シークレットと証明書を削除またはローテーションします。
4. アプリの登録を削除すると、30日間のソフト削除状態に入ります。
5. 30 日後に、アプリの登録が完全に削除されるか、必要に応じてハード削除されていることを確認します。

### 一般的な問題のトラブルシューティング

次の表に、移行中に発生する可能性がある一般的な問題とその解決方法を示します。

| 現象 | 考えられる原因 | Resolution |
| --- | --- | --- |
| トークンの交換に失敗しました`invalid_grant` | ブループリントのフェデレーション ID 資格情報が正しく構成されていないか、マネージド ID が正しくリンクされていません。 | FIC のサブジェクト、発行者、および対象ユーザーがホスティング環境と一致するかどうかを確認します。 マネージド ID に正しい割り当てがあることを確認します。 |
| 対象ユーザーの不一致エラー | トークン要求では、間違った対象ユーザーが指定されているか、ブループリントの対象ユーザーがターゲット リソースと一致しません。 | トークン要求の対象ユーザーが、呼び出しているリソースと一致していることを確認します。 Microsoft Graphの場合は、`https://graph.microsoft.com/.default` を使用します。 |
| `403 Forbidden` API 呼び出し時 | API のアクセス許可が、古いアプリの登録からエージェント ID に正しくレプリケートされませんでした。 | 両方の ID のアクセス許可を比較します。 アプリケーションのアクセス許可に対して管理者の同意が付与されていることを確認します。 |
| OBO フローが失敗する | エージェント ID が委任されたアクセス許可用に構成されていないか、ユーザー トークンに必要なスコープが含まれていません。 | 委任されたアクセス許可が割り当てられているかどうかを確認します。 ユーザー トークンに、OBO 交換に必要なエージェントのスコープが含まれていることを確認します。 |
| `400 Bad Request: Object not found`（ブループリントの作成後） | 書き込み後の読み出し一貫性の遅延。 ブループリントまたはエージェント ID は、後続の API 呼び出しではまだ使用できません。 | ブループリントを作成してから 30 ~ 60 秒待ってから、エージェント ID またはサービス プリンシパルを作成します。 指数バックオフを使用して再試行ロジックを実装します。 |
| エージェント ID が Microsoft Entra 管理センター | API を使用して作成されたエージェント ID がポータルに表示されるまでに数分かかる場合があります。 | 待機して更新します。 それでも ID が表示されない場合は、Graph APIを通じて正常に作成されたことを確認します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/plan-agent-fleet"} -->
## 共有ランタイム上でエージェントのフリートを計画する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/plan-agent-fleet
- Summary: 共有クラウド ランタイム上でホストされる多数のエージェント向けの認証を、各エージェントに対して 1 つのブループリントと 1 つのエージェント ID を使用して設計する方法について説明します。

エージェント群とは、共有のクラウドランタイム上で実行されるエージェントのまとまりです。 たとえば、チームまたは顧客が独自のエージェントをデプロイできるプラットフォームでは、各新しいエージェントが同じコンピューティングとコード ベースでホストされます。 フリート内の各エージェントにはそれぞれ独自の[エージェント ID](https://learn.microsoft.com/ja-jp/entra/agent-id/what-are-agent-identities)が付与されるため、サインイン、アクセス許可、監査記録は他のエージェントのものとは分離して管理されます。

ランタイムは、単一の[エージェント ID ブループリント](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint)資格情報を保持し、それを使用して、そのブループリントから作成された任意のエージェント ID に対するトークンを取得します。 ランタイムは、トークン要求ごとに使用するエージェント ID を選択します。

### 単一のエージェントとフリートのいずれかを選ぶ

| Consideration | 単一エージェント | エージェントフリート |
| --- | --- | --- |
| デプロイごとのエージェント数 | 1 | 多数あり、実行時に追加/削除される |
| エージェント ID が作成される際 | 開発者または管理者によって、エージェントがデプロイされる前に | 各エージェントが、ランタイムまたは Agent 365 によってデプロイされるとき |
| エージェント ID の取得元 | Configuration | 各要求での検索 |
| アクセス権の付与方法 | エージェント ID に対して、エージェントがデプロイされる前に | 各エージェント ID について、エージェントのプロビジョニング時 |
| Guidance | [ASP.NET Core を使ったクラウドエージェントの構築](https://learn.microsoft.com/ja-jp/entra/agent-id/call-api-custom)または [Auth SDK サイドカー](https://learn.microsoft.com/ja-jp/entra/agent-id/authentication-with-auth-sdk-sidecar) | この記事とその後に続くフリートの記事 |

フリート ランタイムは、操作ごとにエージェントの ID を選択します。 この手順を通して、フリートの例に従います。クラウド エージェントのチュートリアルでは、構成済みの ID を 1 つ使用し、フリートで必要な要求ごとの ID の選択を省略します。

### Components

| コンポーネント | Purpose | Cardinality |
| --- | --- | --- |
| エージェント ID ブループリント | フリートのアクセス許可、インバウンドの範囲、アプリのロールを定義します。 エージェント ID を作成および削除します。 | フリートごとに 1 つ、またはエージェントの種類ごとに 1 つ |
| Blueprint 資格情報 | ランタイムをブループリントとして認証します。 運用環境では、マネージド ID のフェデレーション資格証明を使用します。 | ブループリントごとに 1 つ |
| エージェント識別子 | 1 つのエージェントを表します。 API の呼び出しに使用されるアクセス トークンを受け取ります。 | エージェントごとに 1 つ |
| エージェントのユーザー アカウント | エージェントに、メールボックスや Teams メンバーシップなどのMicrosoft 365ワークロード用のユーザー オブジェクトを提供します。 | オプション(エージェント ID ごとに最大 1 つ) |
| エージェント ディレクトリ | 各エージェントを、そのエージェント ID およびエージェントのユーザー アカウントに紐付けるランタイムのストア。 | フリートごとに 1 つ |
| プロビジョニング サービス | エージェントのデプロイと廃止時に ID を作成および削除します。 | フリートごとに 1 つ |
| トークンブローカー | 特定のエージェント ID のトークンを取得します。 ランタイム プロセス内の *Microsoft.Identity.Web*、または Auth SDK のサイドカー。 | ランタイムごとに 1 つ以上 |

### エージェントのライフサイクル

1. **デプロイします。** ユーザーまたはパイプラインは、新しいエージェントをランタイムにデプロイします。
2. **提供。** プロビジョニング サービスは、ブループリントからエージェント ID を作成します。 エージェントに Microsoft 365 のユーザー機能が必要な場合は、エージェントのユーザー アカウントも作成されます。 エージェント ディレクトリに両方の ID が記録され、エージェント ID には、このエージェントに必要なアクセス権が付与されます。
3. **実行。** 各操作について、ランタイムはエージェント ディレクトリ内のエージェントの ID を検索し、トークン ブローカーに渡します。
4. **廃止。** プロビジョニング サービスは、エージェントのユーザー アカウントとエージェント ID を削除し、エージェント ディレクトリ エントリを削除します。

### エージェントのプロビジョニング方法を選択する

| Option | どのように機能するのか | 次の場合に使用します。 |
| --- | --- | --- |
| ランタイムが ID をプロビジョニングする | プロビジョニング サービスはブループリントとして認証を行い、エージェント ID とエージェントのユーザー アカウントを作成および削除するためにMicrosoft Graphを呼び出します。 | ランタイムはエージェントのデプロイを制御します。 |
| Agent 365 は ID をプロビジョニングします | Agent 365 は、エージェントがプロビジョニングされる際に、そのエージェントの ID を作成します。 ランタイムは、エージェントの識別子 ID を含むエージェントのプロビジョニング イベントを監視し、それをエージェント ディレクトリに記録します。 | エージェントは、Microsoft 365エクスペリエンスを通じて作成されます。 詳細については、[Agent 365 の開発者向けドキュメント](https://learn.microsoft.com/ja-jp/microsoft-agent-365/developer/)を参照してください。 |

どちらのオプションでも、同じエージェント ディレクトリ エントリが生成されます。 残りのフリート ガイダンスは、どちらのオプションにも適用されます。

### 各要求でエージェント ID を選択する

ブループリント資格情報は、ブループリントから作成されたすべてのエージェント ID のトークンを取得できます。 したがって、エージェント ID を選択するランタイム コードはセキュリティ境界です。

- ランタイムが制御するキー (独自のエージェント ID など) を使用して、エージェント ディレクトリからエージェント ID を解決します。
- 要求、プロンプト、またはツールの出力から、エージェント ID、クライアント ID、またはエージェントのユーザー アカウント ID を受け入れないでください。
- トークンを要求する前に、呼び出し元がターゲット エージェントの使用を許可されていることを確認します。

### 信頼の境界を計画する

- **資格情報をエージェント コードから遠ざけます。** ブループリント資格情報はランタイムまたはサイドカーで保持し、エージェント作成者やモデルが制御するコード内には決して保持しません。
- **トークン ブローカーを分離します。** エージェントが信頼されていないコードまたは顧客が指定したコードを実行する場合は、そのコードでトークン ブローカーを直接呼び出さないでください。 ブローカーに到達できるプロセスは、フリート内の任意のエージェントのトークンを要求できます。
- **プロビジョニングとトークンの取得を分離します。** プロビジョニング サービスは、ID を作成および削除できるブループリント トークンを使用します。 エージェント コードがこれらのトークンを要求できないように、独自のアクセス パスで実行します。
- **ブラスト半径を制限します。** エージェントのグループが異なる信頼ゾーンで実行されている場合、または異なる顧客に属している場合は、複数のブループリントを使用します。

### 制限に関する計画

ブループリント プリンシパルは、最大 250 個のエージェント ID を作成できます。 大規模なフリートの場合は、より多くのブループリントを作成し、プロビジョニング時に各エージェントをブループリントに割り当てます。 エージェント ディレクトリ エントリにブループリントを記録します。 詳細については、「[エージェント ID ブループリント プリンシパル](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-id-creation-channels#agent-identity-blueprint-principals)」を参照してください。

以下の実装記事では、ランタイム構成ごとに 1 つのブループリントを使用します。 複数のブループリントに拡張する場合は、各エージェントの一致するブループリント構成と資格情報も解決します。エージェント ID のみを選択しても、別のブループリントは選択されません。 その設計では、サンプル ディレクトリ レコードを拡張する必要があります。

### 各エージェントへのアクセスを許可する

各エージェント ID に、そのエージェントに必要なアクセス権のみを付与します。 プロビジョニングの一環として、または直後に、アプリケーションのアクセス許可、委任されたアクセス許可、Azureロールの割り当て、および他のリソースへのアクセスをエージェント ID に直接付与します。 エージェントごとの許可では、各エージェントのアクセスが個別に保持されるため、残りのフリートに影響を与えることなく、1 つのエージェントのアクセスを確認、変更、または取り消すことができます。 アクセス権を付与する方法については、「[アプリケーションのアクセス許可を付与する](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-application-permissions-agent-identity)」および「[委任されたアクセス許可を付与する](https://learn.microsoft.com/ja-jp/entra/agent-id/grant-agent-access-microsoft-365)」を参照してください。

フリート内のすべてのエージェントに必要なアクセス許可については、便利な方法として [継承可能なアクセス許可](https://learn.microsoft.com/ja-jp/entra/agent-id/concept-inheritable-permissions) を使用できます。 管理者は、ブループリント プリンシパルに対してこれらのアクセス許可を 1 回付与し、ブループリントから作成されたすべてのエージェント ID がそのトークンでそれらを受け取ります。 継承されたアクセス許可はエージェント ID に表示されないため、エージェントごとの許可の監査が容易になります。

### エージェントへのユーザー要求のルーティング

ユーザーは、ブループリントの `access_agent` スコープ用のアクセス トークンを使用してフリート エージェントを呼び出します。 フリート内のすべてのエージェントがそのオーディエンスを共有するため、トークンはユーザーが誰であるかを証明しますが、エージェントを識別しません。 ランタイムには、以下が必要となります:

1. ルート セグメントなど、要求からターゲット エージェントを決定します。
2. ユーザーがそのエージェントの使用を許可されていることを確認します。 ブループリントのアプリ ロールはフリート全体に適用されるため、ランタイムでエージェントごとのアクセス制御を強制します。
3. On-Behalf-Of (OBO) トークン要求には、ターゲット エージェントの ID を使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/secure-mcp-server-with-entra-id"} -->
## Microsoft Entra IDを使用して MCP サーバーをセキュリティで保護する - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/secure-mcp-server-with-entra-id
- Summary: MCP サーバーを保護し、クライアント アクセス トークンを確認する方法を学びます。

MCP サーバーは、OAuth 2.0 で保護されたリソースです。 Microsoft Entra ID でサーバーを API として登録し、保護リソースのメタデータを公開し、MCP 要求を処理する前に各アクセス トークンを検証します。

このガイダンスでは、Microsoft ID プラットフォーム v2.0 アクセス トークンのみがサポートされます。

### 前提条件

- Microsoft Entra のテナント。
- パスが空でなく、末尾にスラッシュがない HTTPS エンドポイント ( `https://mcp.contoso.com/mcp`など)。
- アプリ登録の作成および同意の取得に関するアクセス許可。
- OAuth protected-resource メタデータをサポートする MCP クライアント。

### MCP サーバーを登録する

1. MCP サーバーへのアプリケーションを登録します。
2. アプリケーション ID URI を MCP サーバーの正規エンドポイント URL（例: `https://mcp.contoso.com/mcp`）に設定します。
3. MCP クライアントで必要な委任されたスコープを公開します。
4. サーバーがアプリ専用アクセスをサポートしている場合にのみ、アプリケーション ロールを定義します。
5. テナント ID、アプリケーション クライアント ID、およびアプリケーション ID URI を記録します。

サーバーが公開するツールとリソースに必要なアクセス許可のみを付与します。

### 保護されたリソースのメタデータを発行する

`https://mcp.contoso.com/.well-known/oauth-protected-resource` に、`<server-origin>/.well-known/oauth-protected-resource` などのメタデータ ドキュメントを公開し、その URL を `WWW-Authenticate` ヘッダーで告知します。 このメタデータ URL は、 `https://mcp.contoso.com/mcp`の MCP エンドポイントとは別です。 OAuth protected-resource Discovery をサポートする MCP クライアントは、トークンを要求する前に、このドキュメントをフェッチして承認サーバーとサポートされているスコープを検索します。

次の例は、Microsoft Entraベースの MCP サーバーの最小ドキュメントを示しています。

```json
{
  "resource": "https://mcp.contoso.com/mcp",
  "authorization_servers": [
    "https://login.microsoftonline.com/<tenant-id>/oauth21/2026-08"
  ],
  "scopes_supported": [
    "https://mcp.contoso.com/mcp/mcp.access"
  ],
  "bearer_methods_supported": [
    "header"
  ]
}
```

- **`resource`** — アプリケーション ID URI として登録された正規の MCP サーバー URL。 この値は、クライアントの OAuth `resource` パラメーターと一致する必要があります。 v2 アクセス トークンの場合、トークンの `aud` はリソース アプリケーションのクライアント ID GUID であり、この URL ではありません。
- **`authorization_servers`** — OAuth 2.1 プロファイル識別子 ( `https://login.microsoftonline.com/<tenant>/oauth21/2026-08`) を使用します。
    - 1 つのテナントの場合は、テナント ID を使用します。 どの組織でも、 `organizations`を使用します。 外部テナントの場合は、 `https://<tenant-id>.ciamlogin.com/<tenant-id>/oauth21/2026-08`を使用します。
    - 識別子のみを入力します。 スラッシュ`/.well-known/...`、クエリ文字列、またはフラグメントを追加しないでください。
    - そのメタデータには、MCP クライアントがサインイン前に確認する PKCE サポートが含まれています。
- **`scopes_supported`** — MCP サーバーによって公開される完全修飾委任されたスコープ:登録済みのアプリケーション ID URI と正確なスコープ名。 たとえば、 `https://mcp.contoso.com/mcp` と `mcp.access` は `https://mcp.contoso.com/mcp/mcp.access`を生成します。 クライアントがサーバーを呼び出すために必要なスコープのみを一覧表示します。
- **`bearer_methods_supported`** — `Authorization`に設定すると、クライアントは`["header"]`リクエスト ヘッダーでトークンを送信する必要があることを示します。

MCP クライアントは、この識別子からサインイン エンドポイントを見つけます。 Microsoft Entra IDは、MCP クライアントがチェックするすべての URL で同じメタデータを返します。 プロトコルのバージョンを比較するには、 [OAuth と OpenID Connect プロトコルのバージョンに関する説明を](https://learn.microsoft.com/ja-jp/entra/identity-platform/oauth-oidc-protocol-versions)参照してください。

完全なメタデータ形式と検出フローについては、[MCP 認可仕様](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization)を参照してください。

認証されていない要求で、`WWW-Authenticate` ヘッダーがメタデータ ドキュメントを指し、必要な完全修飾スコープを一覧表示する`401`応答を返します。

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: Bearer resource_metadata="https://mcp.contoso.com/.well-known/oauth-protected-resource", scope="https://mcp.contoso.com/mcp/mcp.access"
```

### アクセス トークンを検証する

保護された MCP 要求に対してアクセス トークンを要求します。 トークンの署名、発行者、対象者、有効期間、テナント、クライアント、およびアクセス許可を検証します。 サポートされているライブラリを常に使用して、アクセス トークンを検証します。

MCP サーバーに発行された v2 トークンの場合、次のクレームが発行されます。

| Value | 予測値 |
| --- | --- |
| `iss` | `https://login.microsoftonline.com/<issuing-tenant-id>/v2.0` |
| `aud` | リソース アプリケーションのクライアント ID GUID |
| `scp` | 大文字と小文字を区別する短いスコープ値 (例: `mcp.access`) |

OAuth 2.1 プロファイルでは、アクセス トークンは変更されません。 トークンのバージョンは [アプリ マニフェスト](https://learn.microsoft.com/ja-jp/graph/api/resources/apiapplication) (`requestedAccessTokenVersion`) で構成されているバージョンと一致するため、v2.0 トークンの `iss` は引き続き `/v2.0`で終了します。

完全な検証チェックリストについては、[「ダウンストリーム API でのエージェント ID トークンの検証」](https://learn.microsoft.com/ja-jp/entra/agent-id/how-to-validate-agent-tokens-downstream-api)を参照してください。

### ASP.NET Coreでトークン検証を構成する

Microsoft.Identity.Web をインストールします:

```dotnetcli
dotnet add package Microsoft.Identity.Web
```

テナントと MCP サーバーの登録を構成します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "<tenant-id>",
    "ClientId": "<mcp-server-client-id>"
  }
}
```

トークンの検証を登録し、MCP の委任されたスコープまたはアプリケーション ロールのポリシーを定義します。

```csharp
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddMicrosoftIdentityWebApiAuthentication(
    builder.Configuration);

builder.Services.AddAuthorization(options =>
{
    options.AddPolicy("McpAccess", policy =>
    {
        policy.RequireAuthenticatedUser();
        policy.RequireAssertion(context =>
            context.User.IsInRole("Mcp.Access")
            || context.User.FindAll("scp").Any(claim =>
                claim.Value
                    .Split(' ', StringSplitOptions.RemoveEmptyEntries)
                    .Contains("mcp.access", StringComparer.Ordinal)));
    });
});

var app = builder.Build();

app.UseAuthentication();
app.UseAuthorization();

app.MapPost("/mcp", () => Results.Ok())
    .RequireAuthorization("McpAccess");

app.Run();
```

`mcp.access`を、MCP サーバーによって公開される委任されたスコープに置き換えます。 `Mcp.Access` をそのアプリケーションのロールに置き換えます。 2 つ目の`/mcp` ルートを追加するのではなく、MCP サーバー フレームワークによってマップされたエンドポイントに`McpAccess` ポリシーを適用します。

`Results.Ok()` ハンドラーは、MCP 実装ではなく、認可プレースホルダーです。 フレームワークのエンドポイントにポリシーを適用した後、承認されたクライアントが目的の MCP ツールまたはリソース操作を実行できることを確認します。 また、トークンがない場合と、必要なアクセス許可を持たない有効なトークンの場合もテストしてください。プレースホルダーだけの HTTP の成功応答では、MCP の相互運用性を検証したことにはなりません。

認証ミドルウェアは、トークンがない場合、または無効な場合は `401 Unauthorized` を返します。 有効なトークンに必要な委任されたスコープとアプリケーション ロールの両方がない場合、承認ポリシーは `403 Forbidden` を返します。

完全なフレームワークと認可に関するガイダンスについては、「[保護された Web API アプリを構成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-protected-web-api-app-configuration)」および「[保護された Web API でスコープとアプリ ロールを確認する](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-protected-web-api-verification-scope-app-roles)」を参照してください。

### クライアントを接続する

クライアントは、保護されたリソース メタデータを検出し、Microsoft Entra IDを介してサインインまたは認証を行い、MCP サーバーのトークンを要求して、要求の `Authorization` ヘッダーにトークンを送信します。

以下のクライアント ID モデルのいずれかを使用します。

- 登録済みのエージェント ID。
- 事前登録が実用的でない場合の [クライアント ID メタデータ ドキュメント](https://learn.microsoft.com/ja-jp/entra/agent-id/client-id-metadata-documents) の URL。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/agent-id/security-for-ai-overview"} -->
## AI 用 Microsoft Entra セキュリティの概要 - Microsoft Entra Agent ID

- Source: https://learn.microsoft.com/ja-jp/entra/agent-id/security-for-ai-overview
- Summary: Microsoft Entra が、認証、ガバナンス、ゼロ トラスト ポリシーの適用を通じて、AI エージェント、アプリケーション、サービスに対して ID ベースのセキュリティ制御を提供する方法について説明します。

AI エージェント (環境を認識し、意思決定を行い、アクションを実行する自律的なソフトウェア システム) は、組織の機能を拡張しますが、従来のアプリケーション セキュリティとは異なるセキュリティ上の課題が生じます。 これらの機能には、AI ワークロードを認証し、アクセス ポリシーを適用し、非人間 ID に対するガバナンスを提供する ID ベースのセキュリティ制御が必要です。

Microsoft Entra は、AI システムをセキュリティで保護するための ID コントロール プレーンを提供します。 ID 機能を AI エージェント、アプリケーション、サービスに拡張して、組織が人間と非人間の ID に対して一貫した認証、承認、およびガバナンス制御を適用できるようにします。

この記事では、AI システムで ID ベースのセキュリティが必要な理由、これらの課題に対処する主要な Microsoft Entra 機能、および各領域の詳細なドキュメントへのリンクについて説明します。

### AI システムに ID ベースのセキュリティが必要な理由

組織はますます多様なタスクに対して AI エージェントをデプロイしており、各デプロイ モデルには個別のセキュリティ上の課題があります。

#### 対話型エージェント

対話型エージェントは、サインインしているユーザーの代わりに、多くの場合、チャット インターフェイスを介してタスクを実行します。 たとえば、顧客データの分析やサポートに関する質問への回答などがあります。 委任されたアクセス許可によるアクセスは、クライアントに付与されたアクセス許可とユーザー自身のアクセスの範囲に制限されます。 ローカル パブリック クライアントは、PKCE で承認コード フローを使用します。 ユーザー トークンを受け取るホステッド エージェント API は、On-Behalf-of (OBO) フローを使用してダウンストリーム API をそのユーザーとして呼び出します。

#### 自律エージェント

自律エージェントは、人間のユーザーの ID ではなく、独自の ID を使用して独立して動作します。 これらのエージェントはバックグラウンドで実行され、セキュリティ操作のネットワーク ログの監視、自動スケーリングによるインフラストラクチャデプロイの管理、スケジュールされたメンテナンス タスクの処理など、人間の介入なしに意思決定を行い、アクションを実行します。 自律エージェントは、エージェント ID とクライアント資格情報フローを使用して、Microsoft Entra ID プラットフォームで直接認証します。

#### エージェントのユーザー アカウント

エージェントのユーザーアカウントは、エージェントIDと1対1に対応するオプションのアカウントです。 永続的な ID や、メールボックス、予定表、Teams チャネル、ドキュメントなどの組織リソースへのアクセスなど、人間のユーザー特性を持つ機能です。 エージェントのユーザー アカウントは、エージェントがユーザー オブジェクトを必要とするシステムにアクセスする必要がある場合にのみ使用します。 エージェントのユーザー アカウントはエージェント ID を置き換えません。両方が存在している必要があります。 詳細については、「 [エージェントのユーザー アカウント」](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-users)を参照してください。

#### セキュリティに関する課題

事前に定義されたロジックを実行するアプリケーションとは異なり、AI エージェントは動的な決定を行い、トレーニング データ、入力、環境条件に基づいて動作を適応させます。 このアダプティブ動作により、組織の攻撃対象領域が拡大します。

- **外部アクセシビリティ**: 多くの AI エージェントは、外部ユーザー、サードパーティ システム、またはパブリック インターネットと対話します。 この露出により、敵対者がエージェントを侵害し、組織のシステムにアクセスするための経路が生じる可能性があります。
- **アクセス許可のエスカレーション リスク**: エージェントは、多くの場合、機能を確保するために広範なアクセス許可でプロビジョニングされます。 財務データを分析するエージェントは、すべての財務記録、経費報告書、ベンダー契約へのアクセスを受け取る可能性があります。これは、特定のタスクに必要な範囲よりも広くなります。
- **自律的な意思決定**: 自律的な意思決定を行う侵害されたエージェントは、有害なアクションを実行する可能性があります。 購入機関を持つサプライ チェーン エージェントは、承認されていない注文を行う可能性があります。 インフラストラクチャ管理エージェントは、重要なシステムを削除する可能性があります。
- **プロンプトインジェクション攻撃**: AI エージェントは、従来のアプリケーションには影響しない攻撃に対して脆弱です。 プロンプトインジェクション攻撃は、エージェントによって処理されたデータに悪意のある命令を挿入することによって、エージェントの動作を操作します。
- **エージェント間の伝播**: 他のエージェントと相互作用するエージェントは、侵害を拡大させる可能性があります。 オーケストレーション エージェントが侵害された場合、他のエージェントをターゲットにして悪意のあるアクションを実行する可能性があります。

また、組織は、AI システムがガバナンス フレームワーク内で動作し、プライバシー規制に準拠し、エージェントのアクションと意思決定を文書化する監査証跡を維持することを示す必要があります。

#### エージェントの過剰展開

エージェントの急増は、適切な可視性、管理、またはライフサイクル制御なしで組織全体のエージェントを制御不能に拡張する、"エージェントスプロール" と呼ばれるガバナンスの課題を生み出します。 ビジネス ユニットが正式な IT 監視 (シャドウ AI) なしでエージェントを作成し、一時的な目的で作成されたエージェントが無期限に運用環境に残り、エージェントのアクセス許可が実際の要件を超え、レビューされない場合、エージェントのスプロールが発生します。

制御されていないエージェントのスプロールは、所有権が不明な特権を持つエージェントからのセキュリティ リスクの増加、監査者が AI システムに対するガバナンスを期待する場合のコンプライアンスの課題、および組織が侵害されたエージェントを迅速に特定できない場合のインシデント対応の困難につながります。

#### エージェントのセキュリティ シナリオ

エージェントのセキュリティの課題は、エージェントの目的とデプロイのコンテキストによって異なります。

| シナリオ | 説明 | セキュリティの課題 | リスク |
| --- | --- | --- | --- |
| **ユーザー主導エージェント** | エージェントは、ユーザーの代わりに、ユーザー機能とアクセス権を継承して行動します。 | エージェントが継承されたアクセス許可を誤って使用できないようにする。ユーザー制御を維持し、アクセス失効を有効にします。 | 侵害されたエージェントは、ファイルへのアクセス、通信の送信、データの操作など、承認されていないアクションをユーザーとして実行する可能性があります。 |
| **自律エージェント** | エージェントは、ユーザーとは関係なく、独自の ID とアクセス許可で動作します。 | 目的のタスクに必要なアクセス許可のみを付与します。エージェントが承認されたスコープを超えないようにします。 | 侵害されたエージェントは、制約なく動作したり、承認されていない注文を行ったり、データを変更したり、機密情報にアクセスしたりする可能性があります。 |
| **エージェントのユーザー アカウント** | エージェントのユーザー アカウントを使用すると、エージェントは永続的な ID、メールボックス、コラボレーション システムへのアクセスを持つ人間のユーザーとして機能できます。 | 適切なアクセス許可スコープを維持する。侵害されたエージェントがチーム アクセスを使用してマルウェアを拡散したり、意思決定を操作したりするのを防ぎます。 | 侵害されたエージェントは、ドキュメントにアクセスしたり、偽りの理由で会議に参加したり、信頼されているチームメンバーになりすまして通信を送信したりする可能性があります。 |
| **エージェント間** | エージェントは、タスクを特殊なエージェントに委任するオーケストレーション エージェントなど、他のエージェントと対話します。 | 認証済みエージェント通信を確立する。エージェントが正当なエージェントとのみ対話することを保証する。操作の監査証跡を維持します。 | セキュリティで保護されていない通信により、敵対者は悪意のあるエージェントを挿入したり、エージェントの対話を傍受または操作したりすることができます。 |

### AI エージェントの ID をセキュリティで保護する

AI エージェントには、従来のアプリケーション ID とは異なる専用の ID コンストラクトが必要です。 [Microsoft Entra エージェント ID](https://learn.microsoft.com/ja-jp/entra/agent-id/what-is-microsoft-entra-agent-id)は、AI エージェント用に設計された ID とセキュリティ フレームワークを提供します。

[Image: Microsoft Entra エージェント IDを使用した AI ランドスケープのセキュリティの図。]

Microsoft Entra エージェント ID を使用すると、組織は次のことが可能になります。

- **エージェントの登録と管理**: エージェント ID ブループリントをテンプレートとして作成し、親子関係を持つ個々のインスタンスとしてエージェント ID を作成および管理し、一元化されたメタデータ管理とセキュリティ コレクションへの自動編成を可能にします。
- **セキュリティで保護されたスケーラブルな ID を割り当てる**: [Microsoft Entra エージェント ID プラットフォーム](https://learn.microsoft.com/ja-jp/entra/agent-id/what-is-agent-id-platform)は、エージェントの認証と承認の基盤を提供します。 [Microsoft Agent 365 レジストリ](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-registry-convergence)は、より広範なエージェント インベントリとメタデータ エクスペリエンスを提供します。
- **ID アクティビティのログと監視**: Microsoft Entraサインインとディレクトリ監査ログを使用して、認証と ID 管理の操作を調査します。 エージェントとそのダウンストリーム サービスを個別にインストルメント化して、アプリケーションのアクションと結果を観察します。 [エージェントのサインインログと監査ログを参照](https://learn.microsoft.com/ja-jp/entra/agent-id/sign-in-audit-logs-agents)してください。

アプリケーション ID とユーザー ID との違いなど、ID コンストラクトとしてのエージェント ID の詳細については、「 [エージェント ID とは」を](https://learn.microsoft.com/ja-jp/entra/agent-id/what-are-agent-identities)参照してください。

### ゼロ トラストを使用して AI アクセスを制御する

Microsoft Entra は、条件付きアクセスと Identity Protection を使用して、ゼロ トラスト ID コントロールを AI ID に適用します。

#### エージェントの条件付きアクセス

条件付きアクセスを使用すると、リソースへのアクセスを許可する前に、エージェントのコンテキストとリスクを評価するアダプティブ ポリシーを定義して適用できます。

- 支援、自律、およびエージェントのユーザー アカウントの種類にまたがって、すべてのエージェント パターンに対してアダプティブ アクセス制御ポリシーを適用します。
- エージェント ID リスクなどのリアルタイムシグナルを使用して、リソースへのエージェント アクセスを制御します。Microsoft マネージド ポリシーは、リスクの高いエージェントをブロックすることでセキュリティで保護されたベースラインを提供します。
- カスタム セキュリティ属性を使用して条件付きアクセス ポリシーを大規模に展開しながら、個々のエージェントのきめ細かい制御をサポートします。

詳細については、「 [エージェントの条件付きアクセス」を](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/agent-id)参照してください。

#### エージェントのアイデンティティ保護

Microsoft Entra ID 保護 は、エージェントを含む異常なアクティビティにフラグを設定することで、脅威を検出してブロックします。

- 通常とは異なるアクティビティや未承認のアクティビティなど、エージェント自身のアクションに基づいて、ユーザー リスクから派生したエージェント ID リスクを検出します。
- 条件付きアクセスにリスクシグナルを提供して、リスクベースのポリシーとセッション管理制御を適用します。
- 事前に構成されたポリシーで侵害されたエージェントを自動的に修復し、エージェントの発見可能性とアクセスに関するリスクシグナルを提供します。

詳細については、「[エージェントの Identity Protection](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-risky-agents)」を参照してください。

### AI の ID とアクセス許可を管理する

組織がより多くの AI エージェントをデプロイするにつれて、エージェントの拡散を防ぎ、コンプライアンスを維持するために ID ガバナンスが重要になります。 Microsoft Entra ID ガバナンスは、ライフサイクル管理、アクセス レビュー、エンタイトルメント管理をエージェント ID に拡張します。

- デプロイから有効期限まで、エージェント ID を大規模に管理します。
- 各エージェント ID に対してスポンサーと所有者が割り当てられ、維持されていることを確認し、孤立したエージェント ID を防ぎます。
- リソースへのエージェント アクセスは、アクセス パッケージを通じて意図的、監査可能、および期限付きであることを強制します。
- [ブループリント レベル](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint)でサポートされているポリシーとガバナンスの制御を適用します。 API アクセス許可の継承は別です。フリートでは同意と [明示的な継承構成](https://learn.microsoft.com/ja-jp/entra/agent-id/concept-inheritable-permissions)が必要ですが、単一インスタンス エージェントは直接許可を受け取ります。
- Microsoft Entra 管理センターと [Microsoft Graph](https://learn.microsoft.com/ja-jp/graph/api/resources/agentidentity) での一元的な検出と管理を通じて、すべてのエージェント ID の完全なインベントリを維持し、シャドウ AI を防ぎ、登録と資格情報の管理から非アクティブ化と使用停止まで、組織全体のライフサイクルにわたってエージェントを追跡できるようにします。

詳細については、「 [エージェントの ID ガバナンス」を](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview)参照してください。

Microsoft Entra ID ガバナンスの一般的な概要については、「 [Microsoft Entra ID ガバナンスとは」を](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-overview)参照してください。

### AI サービスと自動化をセキュリティで保護する

多くの AI ワークロードは、対話型エージェントとしてではなく、アプリケーション、サービス、または自動化パイプラインとして実行されます。 これらのワークロードでは、エンタープライズ リソースにアクセスするために、セキュリティで保護された資格情報のない認証が必要です。

Microsoft Entra ワークロード ID は、ソフトウェア ワークロードの ID とアクセス管理を提供します。 組織は、マネージド ID とフェデレーション資格情報を使用して、シークレットを管理せずに AI サービスを認証できます。

詳細については、「[ワークロード ID とは](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-overview)」を参照してください。

### セキュリティで保護された生成 AI アーキテクチャ

エンタープライズ生成 AI アーキテクチャでは、クライアント アプリケーションから AI モデル、およびアクセスするデータ ソースまで、すべてのレイヤーで ID 制御が必要です。 Microsoft Entra は、これらのアーキテクチャ コンポーネント全体に認証、承認、ガバナンスの制御を適用します。

グローバル セキュア アクセスによるネットワーク レベルの制御では、ユーザーとエージェント間で一貫したネットワーク セキュリティ ポリシーが適用されます。

- 監査と脅威の検出のためにリモート ツールにエージェント ネットワーク アクティビティをログに記録し、Web 分類を適用して API と MCP サーバーへのアクセスを制御します。
- ファイルの種類のポリシーを使用してファイルのアップロードとダウンロードを制限してリスクを最小限に抑え、脅威インテリジェンスベースのフィルター処理を使用して悪意のある宛先を自動的にブロックおよびアラートします。
- 悪意のある命令によってエージェントの動作を操作しようとするプロンプトインジェクション攻撃を検出してブロックします。

詳細については、 [エージェントの Web ゲートウェイと AI ゲートウェイのセキュリティ保護に関するページを](https://learn.microsoft.com/ja-jp/entra/global-secure-access/concept-secure-web-ai-gateway-agents)参照してください。
<!-- /MSL-PAGE -->
