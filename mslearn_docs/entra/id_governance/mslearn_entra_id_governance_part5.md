# Microsoft Learn — Microsoft Entra / ID ガバナンス (PIM・アクセスレビュー等) (part 5)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 4

---

<!-- MSL-PAGE {"url":"entra/id-governance/what-is-provisioning"} -->
## Microsoft Entra ID を使ったプロビジョニングとは - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/what-is-provisioning
- Service: entra-id-governance
- Article date: 2024-12-30
- Summary: ID プロビジョニングと ILM のシナリオについて概要を説明します。

プロビジョニングとプロビジョニング解除は、複数のシステム間でデジタル ID の一貫性を確保するプロセスです。 これらのプロセスは通常、[ID ライフサイクル管理](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/govern-the-employee-lifecycle)の一部として使用されます。

**プロビジョニング**は、特定の条件に基づいて、対象のシステムに ID を作成するプロセスです。 **プロビジョニング解除**は、条件を満たさなくなった ID を対象のシステムから削除するプロセスです。 **同期**は、ソース オブジェクトとターゲット オブジェクトがほぼ一致するように、プロビジョニングされたオブジェクトを最新の状態に維持するプロセスです。

たとえば、新しい従業員が組織に加わると、その従業員は人事システムに入力されます。 その時点で、人事**から** Microsoft Entra ID **への**プロビジョニングを行うと、Microsoft Entra ID の対応するユーザー アカウントを作成できます。 その新しい従業員のアカウントは、Microsoft Entra ID に対してクエリを実行するアプリケーションで確認できます。 Microsoft Entra ID を使用しないアプリケーションがある場合は、 Microsoft Entra ID から をプロビジョニングして、それらのアプリケーションのデータベースを すると、ユーザーがアクセスする必要があるすべてのアプリケーションにユーザーがアクセスできるようになります。 このプロセスによって、ユーザーは出社したその日から仕事に着手し、必要なアプリケーションやシステムにアクセスすることができます。 同様に、部署や雇用状態などのプロパティが人事システムで変更されると、人事システムから Microsoft Entra ID への更新の同期によって一貫性が確保されます。 さらに、この同期は他のアプリケーションとターゲット データベースにも拡張されます。

プロビジョニングの自動化に関して、Microsoft Entra ID には現在 3 つの領域が用意されています。 以下のとおりです:

- ディレクトリを除く外部の信頼できる記録システムから Microsoft Entra ID へのプロビジョニング (**人事主導のプロビジョニング**を使用)
- Microsoft Entra ID からアプリケーションへのプロビジョニング (**アプリのプロビジョニング**を使用)
- Microsoft Entra ID と Active Directory Domain Services の間のプロビジョニング (**ディレクトリ間のプロビジョニング**を使用)

[Image: ID ライフサイクル管理の図。]

### 人事主導のプロビジョニング

[Image: 人事のプロビジョニングの図。]

人事から Microsoft Entra ID へのプロビジョニングには、人事システム内の情報に基づいてオブジェクトを作成することが含まれます。これは通常、各従業員を表すユーザー ID ですが、部署などの構造を表す別のオブジェクトである場合もあります。

最も一般的なシナリオは、新しい従業員が会社に加わったときの、それらの従業員の人事システムへの入力です。 その場合は、Microsoft Entra ID で新しいユーザーとして自動的にプロビジョニングされるため、新規採用のたびに管理者が関与する必要はありません。 一般に、人事からのプロビジョニングでは、次のシナリオに対応できます。

- **新しい従業員の採用** - 新しい従業員が人事システムに追加された場合は、ユーザー アカウントが Active Directory、Microsoft Entra ID のほか、必要に応じて Microsoft Entra ID でサポートされているプリケーションのディレクトリ内に自動的に作成され、電子メール アドレスが人事システムに書き戻されます。
- **従業員属性とプロファイルの更新** - その人事システムで従業員レコード (名前、タイトル、マネージャーなど) が更新されると、ユーザー アカウントは Active Directory、Microsoft Entra ID、および必要に応じて Microsoft Entra ID でサポートされるその他のアプリケーションで自動的に更新されます。
- **従業員の退職** - 人事システムで従業員が退職状態になると自動的に、ユーザー アカウントがサインインできないようブロックされるか、Active Directory と Microsoft Entra ID、およびその他のアプリケーションから削除されます。
- **従業員の再雇用** - 従業員がクラウド人事システムで再雇用された場合は、その以前のアカウントを自動的に再アクティブ化または (設定に応じて) 再プロビジョニングできます。

Microsoft Entra ID を使用した人事主導のプロビジョニングには、3 つのデプロイ方法があります。

1. Workday または SuccessFactors の単一サブスクリプションを所有していて、Active Directory を使用しない組織向け
2. Workday または SuccessFactors の単一サブスクリプションを所有していて、Active Directory と Microsoft Entra ID の両方を使用する組織向け
3. 複数の人事システムを持つ組織、または SAP HCM、Oracle E-Business Suite、PeopleSoft などのオンプレミスの人事システムの場合

詳細については、「[人事主導のプロビジョニングとは](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/what-is-hr-driven-provisioning)」を参照してください。

### アプリのプロビジョニング

[Image: アプリのプロビジョニングのフローを示す図。]

Microsoft Entra ID における**[アプリのプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)**という用語は、Microsoft Entra ID や Active Directory とは異なる独自のデータ ストアを有するアプリケーションに関して、ユーザーがアクセスする必要のあるアプリケーションに、ユーザー ID のコピーを自動的に作成することを意味します。 アプリのプロビジョニングには、ユーザー ID の作成に加えて、ユーザーの状態または役割が変化したときに、ユーザー ID をメンテナンスしたりそれらのアプリから削除したりすることも含まれます。 一般的なシナリオとしては、[Dropbox](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/dropboxforbusiness-provisioning-tutorial)、[Salesforce](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/salesforce-provisioning-tutorial)、[ServiceNow](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/servicenow-provisioning-tutorial) といったアプリケーションへの Microsoft Entra ユーザーのプロビジョニングが挙げられます。これらのアプリケーションにはいずれも、Microsoft Entra ID とは異なる独自のユーザー リポジトリがあります。

また、Microsoft Entra ID では、ファイアウォールを開くことなく、オンプレミスまたは仮想マシンでホストされているアプリケーションへのユーザーのプロビジョニングがサポートされています。 アプリケーションで [SCIM](https://aka.ms/scimoverview) がサポートされている場合、またはレガシ アプリケーションに接続するために SCIM ゲートウェイを構築済みの場合は、Microsoft Entra プロビジョニング エージェントを使用してアプリケーションに[直接接続](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-scim-provisioning)し、プロビジョニングとプロビジョニング解除を自動化できます。 SCIM をサポートしておらず、[LDAP](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) ユーザー ストアまたは [SQL](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-sql-connector-configure) データベースに依存しているレガシ アプリケーションや、[SOAP または REST API](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-web-services-connector) を持つレガシアプリケーションがある場合、Microsoft Entra ID ではそれらもサポートできます。

詳細については、「[アプリのプロビジョニングとは](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning)」を参照してください。

### ディレクトリ間のプロビジョニング

[Image: ディレクトリ間のプロビジョニングを示す図]

多くの組織は Active Directory と Microsoft Entra ID の両方を利用していて、なおかつ、Active Directory に接続されたアプリケーション (オンプレミスのファイル サーバーなど) を所有している場合があります。

これまで、多くの組織では人事主導のプロビジョニングをオンプレミスでデプロイしているため、すべての従業員のユーザー ID が Active Directory に既に存在する可能性があります。 ディレクトリ間のプロビジョニングの最も一般的なシナリオは、Active Directory に既に存在するユーザーを Microsoft Entra ID にプロビジョニングすることです。 このプロビジョニングは、通常、Microsoft Entra Connect 同期または Microsoft Entra Connect クラウド プロビジョニングによって実現されます。

また、組織が Microsoft Entra ID からオンプレミスのシステムへのプロビジョニングを希望する場合もあります。 たとえば、組織は Microsoft Entra ディレクトリにゲストを含めることができますが、それらのゲストは、アプリ プロキシ経由でオンプレミスの Windows 統合認証 (WIA) ベースの Web アプリケーションにアクセスする必要があります。 このシナリオでは、Microsoft Entra ID 内のそれらのユーザーのために、オンプレミスの AD アカウントをプロビジョニングする必要があります。

詳細については、「[ディレクトリ間のプロビジョニングとは](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/what-is-inter-directory-provisioning)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/workflow-custom-triggers"} -->
## ライフサイクル ワークフローでカスタム属性トリガーを使用する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/workflow-custom-triggers
- Service: entra-id-governance / lifecycle-workflows
- Article date: 2026-03-12
- Summary: この記事では、ライフサイクル ワークフローのワークフロー内でカスタム属性トリガーを属性変更トリガーとして使用する方法について説明します。

ライフサイクル ワークフローを使用すると、ワークフローの実行条件を満たすユーザーに対してワークフローを自動的に実行できます。 ワークフローのトリガーに使用できる既定の属性は多数ありますが、既定では提供されていない特定の属性に基づいてワークフローをトリガーする必要がある場合があります。 カスタム属性トリガーを使用すると、ユーザーが次の条件に基づいて組織内で移動するタイミングに基づいて、ユーザーに対して実行するワークフローをトリガーできます。

- [カスタム セキュリティ属性 (CSA)](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-workflow-custom-security-attribute)
- ディレクトリ拡張属性
- オンプレミス拡張機能の属性 (1 から 15)
- EmployeeOrgData 属性

### [前提条件]

この機能を使用するには、Microsoft Entra ID ガバナンスまたは Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、 [Microsoft Entra ID ガバナンス のライセンスの基礎を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### Microsoft Entra 管理センターを使用して新しいワークフローでカスタム属性トリガーを使用する

新しいワークフローでカスタム属性トリガーを使用するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)および[属性割り当て管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#attribute-assignment-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフ サイクル ワークフロー**&gt;**ワークフローの作成**に移動します。
3. [ワークフロー] ページで、スコープの一部としてカスタム セキュリティ属性を使用するワークフロー テンプレートを選択します。
4. 表示名、説明、管理スコープなどの基本情報を入力します。
5. [ **トリガーの種類** ] で[ **属性の変更]** を選択します。
6. [属性] で、実行するワークフローをトリガーする属性トリガーを選択します。
7. ワークフローの構成を完了し、保存します。

    注

    属性の変更は、スケジュールされたワークフローでのみ検出されます。

### Microsoft Entra 管理センターを使用して既存のワークフロー トリガーにカスタム属性を追加する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)および[属性割り当て管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#attribute-assignment-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**のワークフローを参照してください**。
3. トリガーにカスタム属性を追加するワークフローを選択します。
4. [ワークフローの概要] ページで、[実行条件 選択します。
5. [ **トリガーの詳細**] で、ワークフローのトリガーに使用するカスタム属性でトリガーを更新します。
6. **保存** を選択します。

### カスタム属性トリガーに関する考慮事項

現在、属性の変更を取得し、ワークフローの実行をスケジュールするには、ワークフローとワークフロー スケジュールを有効にする必要があります。 ライフサイクル ワークフローが属性の変更のチェックを開始すると、これらのカスタム属性に対して変更の取得にかかる時間が遅れる可能性があります。 変更は数分以内に取得する必要がありますが、ユーザー属性の変更後にさらに遅延を追加するアップストリーム プロセスがあります。次に例を示します。

- カスタム属性の変更が基になるサービスによって更新されるまでに最大 4 時間かかる場合があります。ただし、カスタム属性の変更が反映されると、ライフサイクル ワークフローは数秒以内に変更を取得する必要があります。
- ライフサイクル ワークフローによって変更が取得されると、ワークフロースコープを満たすユーザーのスケジュールに従って、次のターゲット実行でワークフローの実行が行われます。

### 属性とカスタム属性の処理のタイミング

次の図は、ワークフロー トリガーで通常の属性とカスタム属性を使用する場合の処理時間の潜在的な違いを示しています。

[Image: ワークフロー実行での通常の属性処理タイミングとカスタム属性処理タイミングの比較のスクリーンショット。]

例 A では、部門属性が変更されたときにワークフローが実行されるようにスケジュールされ、午後 12 時、次のターゲット実行は午後 1 時と午後 2 時に実行されます。

- 午後 12 時 10 分に、ユーザー部門が変更されます
- 午後 12 時 15 分に、ユーザーがワークフローのスコープ内にあると検出されます
- 午後 1 時の実行では、ユーザーはワークフローによって処理されます

例 B では、TestCustomSecurityAttribute1 属性が変更されたときにワークフローが実行されるようにスケジュールされ、午後 12 時、次のターゲット実行は午後 1 時と午後 2 時に実行されます。

- 午後 12 時 10 分に、ユーザーの TestCustomSecurityAttribute1 属性が変更されます
- 午後 3 時 55 分に変更がライフサイクル ワークフローに渡されます
- 午後 4 時に、ユーザーはワークフローのスコープ内にあることが検出されます (午後 4 時の実行には遅すぎます)。
- 午後 5 時の実行では、ユーザーはワークフローによって処理されます

ライフサイクル ワークフロー内でのカスタム属性トリガーの使用に関してよく寄せられる質問については、「 [ライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/workflows-faqs)に関する FAQ」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/workflow-sensitivity-labels"} -->
## ライフサイクル ワークフローの感度ラベル - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/workflow-sensitivity-labels
- Service: entra-id-governance / lifecycle-workflows
- Article date: 2026-03-12
- Summary: この記事では、ワークフローの秘密度ラベルと、タスクの作成プロセス中にそれらを表示する方法について説明します。

環境内のデータの保守と分類は、セキュリティで保護された環境を維持する上で重要な部分です。 Microsoft Purview Information Protection の秘密度ラベルを使用すると、組織のデータを分類および保護しながら、ユーザーの生産性と共同作業を行う能力が損なわれないようにすることができます。 ライフサイクル ワークフローの秘密度ラベルを使用すると、管理者はワークフローの作成時および編集中にグループとチームの秘密度ラベルをすばやく表示できます。

次のタスクでは、秘密度ラベルの表示がサポートされています。

- [ユーザーをグループに追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#add-user-to-groups)
- [ユーザーを Teams に追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#add-user-to-teams)
- [選択したグループからユーザーを削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#remove-user-from-selected-groups)
- [選択したチームからユーザーを削除する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#remove-user-from-selected-teams)

### ライセンス要件

この機能を使用するには、Microsoft Entra ID ガバナンスまたは Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、 [Microsoft Entra ID ガバナンス のライセンスの基礎を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### [前提条件]

ライフサイクル ワークフローに必要な Microsoft Entra ライセンスと共に、以下も必要です。

- [作成されたセンシティビティラベル](https://learn.microsoft.com/ja-jp/purview/create-sensitivity-labels?tabs=classic-label-scheme#create-and-configure-sensitivity-labels)
- [ライフサイクル ワークフローで使用するグループまたはチームに適用される秘密度ラベル](https://learn.microsoft.com/ja-jp/purview/sensitivity-labels-teams-groups-sites#using-sensitivity-labels-for-microsoft-teams-microsoft-365-groups-and-sharepoint-sites)

### ワークフローの作成時に割り当てられた秘密度ラベルを表示する

ワークフローの作成時にライフサイクル ワークフローを使用してグループとチームの秘密度ラベルを表示するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフ サイクル ワークフロー**&gt;**ワークフローの作成**に移動します。
3. **[ワークフローの選択]** ページで、使用するワークフロー テンプレートを選択します。
4. ワークフローの基本情報、トリガーの種類、スコープの詳細を追加します。
5. [タスク] ページで、秘密度ラベルの表示に使用するタスクを追加します。 タスクの可用性は、ワークフローを作成するために選択したテンプレートに基づいています。 ワークフロー テンプレートの詳細については、「 [ライフサイクル ワークフローのテンプレートとカテゴリ](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates)」を参照してください。
6. グループ関連のタスクをワークフローに追加した後、タスクを選択し、[グループの **選択**] を選択します。 [Image: ワークフローでグループを選択するスクリーンショット。]
7. リスト ウィンドウでは、選択できるグループまたはチームの一覧と、その秘密度ラベルを表示できます。 [Image: 秘密度ラベルと共にワークフローにグループを追加するスクリーンショット。]
8. グループまたはチームをタスクに追加した後、[ **次へ** ] を選択してレビュー画面に移動し、[ **作成]** を選択してワークフローを作成します。

### 既存のワークフロー タスクに割り当てられた秘密度ラベルを表示する

ワークフローの既存のタスク内で使用されるグループとチームの秘密度ラベルは、次の手順を実行して表示できます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**のワークフローを参照してください**。
3. 表示するタスクを含むワークフローを選択します。
4. ワークフローの概要画面で、[タスク] を選択 **します**。
5. 感度に関連する特定のタスクを表示するには、タスク画面でそれを選択します。
6. タスクの概要画面で、グループまたはチームの選択オプションを選択します。
7. リスト画面では、現在タスクに割り当てられているグループ、タスクに追加できるグループまたはチームの一覧、および秘密度ラベルを確認できます。 [Image: 既存のワークフローのタスク内のチームと秘密度ラベルのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/workflows-faqs"} -->
## ライフサイクル ワークフローの FAQ - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/workflows-faqs
- Service: entra-id-governance / lifecycle-workflows
- Article date: 2026-03-12
- Summary: ライフサイクル ワークフローについてよく寄せられる質問。

この記事では、 [ライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/what-are-lifecycle-workflows)に関してよく寄せられる質問に対する回答を紹介します。 このページは変更頻度が高く、継続的に回答が追加されているため、頻繁に参照してください。

### よく寄せられる質問

#### ゲスト用のカスタム ワークフローを作成できますか?

はい。テナント内のメンバーまたはゲスト用にカスタム ワークフローを構成できます。 ワークフローは、すべての種類の外部ゲスト、外部メンバー、内部ゲスト、内部メンバーに対して実行できます。

#### "ライフサイクル ワークフロー" ではなく "ライフサイクル管理" が表示されるのはなぜですか?

ごく一部お客様で、監査ログとエンタープライズ アプリケーションに、ライフサイクル ワークフローが以前の名前のライフサイクル管理で引き続き表示できます。

#### WorkDay などのアプリをプロビジョニングするときに、employeeHireDate をマップする必要がありますか?

はい。employeeHireDate などの主要なユーザー プロパティは、WorkDay などの人事アプリからのユーザー プロビジョニングのためにサポートされています。 これらのプロパティをライフサイクル ワークフローで使うには、値が設定されていることを確認するために、プロビジョニング プロセスでそれらをマップする必要があります。 次のスクリーンショットはマッピングの一例です。

[Image: ライフサイクル ワークフローでマッピングを完了する方法の例を示すスクリーンショット。]

ライフサイクル ワークフローでの employee 属性の同期の詳細については、「[ライフサイクル ワークフローの属性を同期する方法](https://learn.microsoft.com/ja-jp/entra/id-governance/how-to-lifecycle-workflow-sync-attributes)」を参照してください

#### タスクの詳細とパラメーター、更新対象の属性を確認するにはどうすればよいですか?

タスクによっては、既存の属性が更新されます。ただし、現在はその具体的な内容を公表していません。 このようなタスクは、他の Microsoft Entra 機能に関連する属性を更新するものなので、それらのドキュメントで情報を確認できます。一時的なアクセス パスについては、[こちら](https://learn.microsoft.com/ja-jp/graph/api/resources/temporaryaccesspassauthenticationmethod)に掲載されている適切な属性に説明を加えています。

#### 新しいタスクを作成することはできますか? また、その方法を教えてください。 たとえば、他の Graph API や Webhook をトリガーする場合はどうですか？

現在、タスク テンプレートでサポートされているタスク セット以外に、新しいタスクを作成する機能はサポートしていません。 これを実現する別の方法として、ロジック アプリを設定し、その URL を使ってライフサイクル ワークフローにロジック アプリ タスクを作成することもできます。 詳細については、「[カスタム タスク拡張機能に基づいて Logic Apps をトリガーする](https://learn.microsoft.com/ja-jp/entra/id-governance/trigger-custom-task)」を参照してください。

#### プロパティ一覧にカスタム セキュリティ属性が表示されない理由は何ですか?

非アクティブ化されたカスタム セキュリティ属性はリストに表示されないため、テナントにアクティブなカスタム セキュリティ属性があることを確認します。 また、カスタム セキュリティ属性を表示するには、[属性割り当て管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#attribute-assignment-administrator)または[属性割り当て閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#attribute-assignment-reader)ロールが必要です。

#### 「このルールには無効なプロパティが含まれています」とはどういう意味ですか。 既存のワークフローのルール式に赤い x アイコンがあるとき、何を意味していますか?

赤いアイコンは、このカスタム セキュリティ属性がアクティブではなくなったため、ルールが無効であることを示します。 ルールが無効であるため、ワークフローは処理されません。 非アクティブ化されたカスタム セキュリティ属性式をワークフローのルールから削除する必要があります。

#### ユーザーがワークフロー トリガーの一部であるカスタム セキュリティ属性を割り当てられましたが、なぜこのユーザーに対してワークフローが実行されなかったのですか?

ライフサイクル ワークフローでは、大文字と小文字の区別など、指定した値に一致するカスタム セキュリティ属性がユーザーに割り当てられていることを確認します。 カスタム セキュリティ属性値が正確に一致していることを確認します。

#### ライフサイクル ワークフローではどのように複数の値を持つカスタム セキュリティ属性を扱うのですか?

複数の値を持つカスタム セキュリティ属性がユーザーに割り当てられ、いずれかの値がルール式で指定された値と一致する場合、ユーザーはスコープに一致します。

#### 属性変更トリガーにカスタム属性が一覧表示されないのはなぜですか?

ドロップダウン リストに予期される属性を表示するには、次のことを確認する必要があります。

- 属性を構成してアクティブにする必要があります
- カスタム セキュリティ属性の場合は、適切なアクセス許可があります

#### カスタム属性トリガーを使用するワークフローは、変更の処理に常に 4 時間かかりますか?

いいえ。変更処理時間は、テナントの変更アクティビティ、タイミング、ボリュームによって異なる場合があり、上限は 4 時間と予想されます。 時間の短縮を期待し、可能な限りタイミングの最適化に取り組んでいます。

#### カスタム属性をトリガーとして使用する複数のワークフローがある場合はどうなりますか?

複数のワークフローがトリガーと同じカスタム属性を使用している場合、その変更が処理されると、それらのワークフローが同時に処理されます。 複数のワークフローが異なるカスタム属性をトリガーとして使用しているが、カスタム属性の更新が同時に発生した場合、それらのワークフローは同時に処理されます。 属性の更新が異なると、ワークフローの処理が異なる場合があります。
<!-- /MSL-PAGE -->
